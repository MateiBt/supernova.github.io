#!/usr/bin/env python3
"""Build v2 audio pipeline for Supernova Guide '@larpniverse'-style Instagram Reel.

Features:
  - Custom voice override: uses scripts/roblox_reels/custom_voice.mp3 if present;
    otherwise generates tight conversational deadpan narration via edge-tts
    (en-US-BrianNeural, rate=+16%, pitch=-2Hz) with trimmed pauses and close-mic
    vocal EQ + compression + loudness normalization.
  - Dedicated realistic breathless athletic exhale SFX ('huss_sfx.wav') with
    bandpass aspirate 'HSS!' burst + low chest-grunt formant thump + natural
    pitch/timing jitter spliced at exact [HUSSx6] and [HUSSx3] beats.
  - Warm nostalgic dreamcore lo-fi Rhodes chord bed (Fmaj7 -> Em7 -> Dm7 -> Cmaj7
    at 88 BPM) with tape pitch-wobble, 1800Hz warm lowpass, soft muted drums,
    and subtle vinyl warmth mixed ~16 dB underneath narration.
  - Dual master export:
      * mix_full.wav     : Narration + HUSS exhale SFX + dreamcore lo-fi music bed
      * mix_ig_music.wav : Narration + HUSS exhale SFX ONLY (for native IG music)
      * timestamps.json  : Exact word + HUSS exhale timestamps and scene cues
"""

from __future__ import annotations

import argparse
import asyncio
import json
import math
import re
import subprocess
import wave
from pathlib import Path
from typing import Any

import edge_tts
import numpy as np

SCRIPT_DIR = Path(__file__).resolve().parent
CUSTOM_VOICE_PATH = SCRIPT_DIR / "custom_voice.mp3"

VOICE = "en-US-BrianNeural"
RATE = "+30%"
PITCH = "-2Hz"
SAMPLE_RATE = 44100

# 7-beat tight viral storyline (~36-40s total):
# Spoken segments interleaved with rhythmic breathless [HUSSx6] and [HUSSx3] bursts.
STORY_BLOCKS: list[dict[str, Any]] = [
    {
        "id": "beat1_hook",
        "type": "speech",
        "text": "In this town, everybody goes out partying... except me.",
        "pad_after": 0.06,
    },
    {
        "id": "huss_drop_6",
        "type": "huss",
        "count": 6,
        "sets": [3, 3],
        "pad_after": 0.14,
    },
    {
        "id": "beat3_town",
        "type": "speech",
        "text": (
            "You see, every single night there's a party somewhere. "
            "Pool parties, pizza parties... even a birthday party for the mayor's goldfish. "
            "Nobody actually knows how to study."
        ),
        "pad_after": 0.08,
    },
    {
        "id": "beat4_blind_sky",
        "type": "speech",
        "text": (
            "Even the smart kids just stare at thousand-page textbooks and pray. "
            "Not me. I shut off the lights, strip away every constellation line, "
            "and drill blind star maps on a 3D sky until I can call out coordinates in two seconds."
        ),
        "pad_after": 0.06,
    },
    {
        "id": "huss_method1",
        "type": "huss",
        "count": 3,
        "sets": [3],
        "pad_after": 0.12,
    },
    {
        "id": "beat5_vault_duels",
        "type": "speech",
        "text": (
            "Every single sign error I make goes straight into my Mistake Vault—"
            "one day, seven days, thirty days—until I literally cannot miss it again. "
            "Then I queue 1v1 sky duels."
        ),
        "pad_after": 0.06,
    },
    {
        "id": "huss_method2",
        "type": "huss",
        "count": 3,
        "sets": [3],
        "pad_after": 0.14,
    },
    {
        "id": "beat6_olympiad_kevin",
        "type": "speech",
        "text": (
            "Six months later, Olympiad day hits. "
            "Question one drops, half the room freezes, and I finish forty minutes early. "
            "Afterwards, my friend Kevin finally asks: Bro, how did you get this good?"
        ),
        "pad_after": 0.08,
    },
    {
        "id": "beat7_reveal",
        "type": "speech",
        "text": (
            "I look him dead in the eye and say: "
            "While you were at the goldfish's birthday party... I was on Supernova Guide."
        ),
        "pad_after": 0.08,
    },
    {
        "id": "huss_outro",
        "type": "huss",
        "count": 3,
        "sets": [3],
        "pad_after": 0.55,
    },
]


def _norm_token(word: str) -> str:
    return re.sub(r"[^a-z0-9']+", "", word.lower())


def _write_wav_stereo(path: Path, stereo: np.ndarray, sr: int = SAMPLE_RATE) -> None:
    pcm16 = np.clip(stereo * 32767.0, -32768, 32767).astype(np.int16)
    with wave.open(str(path), "wb") as wf:
        wf.setnchannels(2)
        wf.setsampwidth(2)
        wf.setframerate(sr)
        wf.writeframes(pcm16.tobytes())


def _read_wav_stereo(path: Path) -> np.ndarray:
    with wave.open(str(path), "rb") as wf:
        ch = wf.getnchannels()
        raw = wf.readframes(wf.getnframes())
    data = np.frombuffer(raw, dtype=np.int16).astype(np.float64) / 32768.0
    if ch == 1:
        return np.stack([data, data], axis=1)
    return data.reshape(-1, ch)[:, :2]


def _fft_lowpass(sig: np.ndarray, cutoff_hz: float, sr: int, order: float = 4.0) -> np.ndarray:
    freqs = np.fft.rfftfreq(len(sig), d=1.0 / sr)
    spec = np.fft.rfft(sig)
    h = 1.0 / np.sqrt(1.0 + (freqs / cutoff_hz) ** order)
    return np.fft.irfft(spec * h, n=len(sig))


def _fft_bandpass(sig: np.ndarray, low_hz: float, high_hz: float, sr: int, order: float = 4.0) -> np.ndarray:
    freqs = np.fft.rfftfreq(len(sig), d=1.0 / sr)
    spec = np.fft.rfft(sig)
    h_hi = 1.0 / np.sqrt(1.0 + (freqs / high_hz) ** order)
    h_lo = np.where(
        freqs > 1.0,
        1.0 / np.sqrt(1.0 + (low_hz / np.maximum(freqs, 1e-6)) ** order),
        0.0,
    )
    return np.fft.irfft(spec * h_hi * h_lo, n=len(sig))


def _fft_peaking(sig: np.ndarray, center_hz: float, q: float, gain_linear: float, sr: int) -> np.ndarray:
    freqs = np.fft.rfftfreq(len(sig), d=1.0 / sr)
    spec = np.fft.rfft(sig)
    bw = center_hz / max(q, 0.2)
    bell = np.exp(-0.5 * ((freqs - center_hz) / max(bw, 1.0)) ** 2)
    h = 1.0 + (gain_linear - 1.0) * bell
    return np.fft.irfft(spec * h, n=len(sig))


def synthesize_single_huss(
    rng: np.random.Generator,
    intensity: float = 1.0,
    sr: int = SAMPLE_RATE,
) -> np.ndarray:
    """Synthesize one sharp, realistic breathless athletic exhale ('HSS!') stereo sample.

    Layers:
      1. Aspirate bandpass noise burst (900Hz-3200Hz) with crisp 25ms attack & 110ms decay
         plus subtle vocal-tract fricative resonance around 1750Hz / 2700Hz.
      2. Subtle low chest-grunt formant thump (140Hz -> 95Hz pitch drop) on onset.
      3. Slight ±4% natural pitch/formant jitter so consecutive hits feel human & punchy.
    """
    dur = 0.22
    n = int(dur * sr)
    t = np.arange(n, dtype=np.float64) / sr

    pitch_jitter = float(rng.uniform(0.96, 1.04))

    # Layer 1: Tight aspirate breath burst ("HSS!")
    raw_noise = rng.standard_normal(n)
    # Shape white noise with bandpass 900-3200Hz (jittered ±4%)
    breath = _fft_bandpass(raw_noise, 900.0 * pitch_jitter, 3200.0 * pitch_jitter, sr, order=6.0)
    # Oral breath constriction resonances ("h-ss")
    breath = _fft_peaking(breath, 1720.0 * pitch_jitter, q=2.6, gain_linear=2.1, sr=sr)
    breath = _fft_peaking(breath, 2750.0 * pitch_jitter, q=3.0, gain_linear=1.6, sr=sr)
    breath /= max(np.max(np.abs(breath)), 1e-6)

    # Rapid 25ms attack & snappy 110ms decay envelope
    atk = np.clip(t / 0.025, 0.0, 1.0) ** 0.7
    dec = np.exp(-np.maximum(t - 0.022, 0.0) / 0.058)
    tail_cut = np.clip((dur - t) / 0.018, 0.0, 1.0)
    breath_env = atk * dec * tail_cut

    # Layer 2: Subtle chest-grunt formant thump (140Hz -> 95Hz)
    f0 = (95.0 + 45.0 * np.exp(-t / 0.048)) * pitch_jitter
    ph = 2.0 * np.pi * np.cumsum(f0) / sr
    # Warm glottal harmonic pulse
    glottal = (
        0.60 * np.sin(ph)
        + 0.30 * np.sin(2.0 * ph + 0.25)
        + 0.14 * np.sin(3.0 * ph + 0.5)
    )
    glottal = _fft_lowpass(np.tanh(glottal * 1.9), 480.0 * pitch_jitter, sr, order=4.0)
    glottal /= max(np.max(np.abs(glottal)), 1e-6)
    grunt_env = np.clip(t / 0.012, 0.0, 1.0) * np.exp(-t / 0.042) * tail_cut

    # Layer 3: Subtle lips/diaphragm transient click right at onset
    pop = np.sin(2.0 * np.pi * 240.0 * pitch_jitter * t) * np.exp(-t / 0.008)

    mono = (0.76 * breath * breath_env + 0.38 * glottal * grunt_env + 0.12 * pop) * intensity
    mono = np.tanh(mono * 1.35) * 0.88

    # Tiny stereo breath micro-spread (left/right subtle decorrelation)
    raw_noise_r = rng.standard_normal(n)
    breath_r = _fft_bandpass(raw_noise_r, 940.0 * pitch_jitter, 3250.0 * pitch_jitter, sr, order=6.0)
    breath_r /= max(np.max(np.abs(breath_r)), 1e-6)
    left = mono + 0.08 * breath * breath_env * intensity
    right = mono + 0.08 * breath_r * breath_env * intensity
    return np.stack([left, right], axis=1)


def build_huss_burst(
    sets: list[int],
    rng: np.random.Generator,
    sr: int = SAMPLE_RATE,
) -> tuple[np.ndarray, list[dict[str, Any]]]:
    """Generate a rhythmic [HUSSx3] or [HUSSx6] burst and return audio + hit metadata."""
    hit_spacing = 0.25  # ~0.25s per rapid athletic exhale
    set_pause = 0.16    # brief crisp breath-reset between the two triples in [HUSSx6]

    hit_times: list[float] = []
    hit_intensities: list[float] = []
    cursor = 0.02
    for s_idx, count in enumerate(sets):
        for k in range(count):
            jitter = float(rng.uniform(-0.010, 0.010))
            t_hit = max(0.0, cursor + jitter)
            hit_times.append(t_hit)
            # Slight accent on 3rd hit of each triple
            accent = 1.08 if k == count - 1 else (0.96 + 0.04 * k)
            hit_intensities.append(accent)
            cursor += hit_spacing
        if s_idx < len(sets) - 1:
            cursor += set_pause

    total_dur = cursor + 0.10
    buf = np.zeros((int(math.ceil(total_dur * sr)), 2), dtype=np.float64)
    events: list[dict[str, Any]] = []

    for idx, (ht, inten) in enumerate(zip(hit_times, hit_intensities)):
        sample = synthesize_single_huss(rng, intensity=inten, sr=sr)
        s0 = int(round(ht * sr))
        s1 = min(len(buf), s0 + len(sample))
        buf[s0:s1] += sample[: s1 - s0]
        events.append(
            {
                "text": "HUSS!",
                "is_huss": True,
                "huss_index_in_burst": idx,
                "burst_size": sum(sets),
                "start": round(ht, 4),
                "end": round(ht + 0.22, 4),
                "duration": 0.22,
            }
        )

    return np.clip(buf, -0.98, 0.98), events


async def _synthesize_tts_segment(
    text: str, mp3_path: Path
) -> list[dict[str, Any]]:
    communicate = edge_tts.Communicate(
        text,
        voice=VOICE,
        rate=RATE,
        pitch=PITCH,
        boundary="WordBoundary",
    )
    words: list[dict[str, Any]] = []
    audio_bytes = bytearray()

    async for chunk in communicate.stream():
        ctype = chunk["type"]
        if ctype == "audio":
            audio_bytes.extend(chunk["data"])
        elif ctype == "WordBoundary":
            start_sec = chunk["offset"] / 10_000_000.0
            dur_sec = chunk["duration"] / 10_000_000.0
            words.append(
                {
                    "text": chunk["text"],
                    "start": round(start_sec, 4),
                    "end": round(start_sec + dur_sec, 4),
                    "duration": round(dur_sec, 4),
                }
            )

    mp3_path.write_bytes(bytes(audio_bytes))
    return words


def _decode_and_process_voice(in_audio: Path, out_wav: Path) -> None:
    """Apply close-mic creator vocal chain (highpass=90, warmth/presence EQ, compression, loudnorm)."""
    af = (
        "highpass=f=90,"
        "equalizer=f=210:t=q:w=1.0:g=1.6,"
        "equalizer=f=3100:t=q:w=1.2:g=2.4,"
        "acompressor=threshold=-20dB:ratio=3.0:attack=5:release=95:makeup=3dB,"
        "loudnorm=I=-15:TP=-1.5:LRA=7"
    )
    cmd = [
        "ffmpeg",
        "-y",
        "-i",
        str(in_audio),
        "-af",
        af,
        "-ar",
        str(SAMPLE_RATE),
        "-ac",
        "2",
        "-c:a",
        "pcm_s16le",
        str(out_wav),
    ]
    subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.PIPE)


def _trim_segment_audio(
    stereo: np.ndarray, words: list[dict[str, Any]], sr: int = SAMPLE_RATE
) -> tuple[np.ndarray, list[dict[str, Any]]]:
    """Trim leading/trailing silence AND tighten long internal TTS pauses (>0.13s -> 0.055s)
    with smooth crossfades so narration has crisp creator pacing with zero robotic pauses.
    """
    if not words:
        return stereo, words

    max_gap = 0.13
    target_gap = 0.055
    xfade_n = int(0.008 * sr)

    first_start = float(words[0]["start"])
    trim_start = max(0.0, first_start - 0.025)
    total_len = len(stereo)

    # Identify contiguous speech spans split only where inter-word silence > max_gap
    spans: list[tuple[int, int]] = []
    span_start_idx = 0
    for idx in range(len(words) - 1):
        gap = float(words[idx + 1]["start"]) - float(words[idx]["end"])
        if gap > max_gap:
            spans.append((span_start_idx, idx))
            span_start_idx = idx + 1
    spans.append((span_start_idx, len(words) - 1))

    out_pieces: list[np.ndarray] = []
    remapped_words: list[dict[str, Any]] = []
    out_cursor_sec = 0.0

    for sp_i, (w_first, w_last) in enumerate(spans):
        seg_s = max(0.0, float(words[w_first]["start"]) - (0.025 if sp_i == 0 else 0.018))
        seg_e = min(total_len / sr, float(words[w_last]["end"]) + (0.055 if sp_i == len(spans) - 1 else 0.028))
        s0 = int(round(seg_s * sr))
        s1 = int(round(seg_e * sr))
        chunk = stereo[s0:s1].copy()

        fn = min(xfade_n, len(chunk) // 4)
        if fn > 1:
            ramp = np.linspace(0.0, 1.0, fn)[:, None]
            chunk[:fn] *= ramp
            chunk[-fn:] *= ramp[::-1]

        for wi in range(w_first, w_last + 1):
            w = words[wi]
            new_st = out_cursor_sec + max(0.0, float(w["start"]) - seg_s)
            new_en = out_cursor_sec + max(0.0, float(w["end"]) - seg_s)
            remapped_words.append(
                {
                    "text": w["text"],
                    "start": round(new_st, 4),
                    "end": round(new_en, 4),
                    "duration": w["duration"],
                }
            )

        out_pieces.append(chunk)
        out_cursor_sec += len(chunk) / sr

        if sp_i < len(spans) - 1:
            gap_n = int(round(target_gap * sr))
            out_pieces.append(np.zeros((gap_n, 2), dtype=np.float64))
            out_cursor_sec += gap_n / sr

    out_audio = np.concatenate(out_pieces, axis=0) if out_pieces else stereo
    return out_audio, remapped_words


def _build_from_custom_voice(
    custom_mp3: Path, out_dir: Path, rng: np.random.Generator
) -> tuple[np.ndarray, list[dict[str, Any]], dict[str, list[float]]]:
    """Support user-recorded scripts/roblox_reels/custom_voice.mp3 override."""
    proc_wav = out_dir / "custom_voice_proc.wav"
    _decode_and_process_voice(custom_mp3, proc_wav)
    voice_audio = _read_wav_stereo(proc_wav)
    voice_dur = len(voice_audio) / SAMPLE_RATE

    # Proportionally map all spoken words across custom_voice.mp3 duration
    speech_words: list[str] = []
    for blk in STORY_BLOCKS:
        if blk["type"] == "speech":
            speech_words.extend(blk["text"].split())
    n_w = max(len(speech_words), 1)
    step = voice_dur / n_w
    words: list[dict[str, Any]] = []
    for idx, tok in enumerate(speech_words):
        words.append(
            {
                "text": tok,
                "start": round(idx * step, 4),
                "end": round((idx + 0.9) * step, 4),
                "duration": round(0.9 * step, 4),
            }
        )

    # Layer subtle HUSS exhale SFX at proportional beat boundaries
    huss_map: dict[str, list[float]] = {
        "huss_drop_6": [round(voice_dur * 0.08 + i * 0.28, 3) for i in range(6)],
        "huss_method1": [round(voice_dur * 0.48 + i * 0.28, 3) for i in range(3)],
        "huss_method2": [round(voice_dur * 0.68 + i * 0.28, 3) for i in range(3)],
        "huss_outro": [round(voice_dur * 0.94 + i * 0.28, 3) for i in range(3)],
    }
    out = np.zeros((int(math.ceil((voice_dur + 1.2) * SAMPLE_RATE)), 2), dtype=np.float64)
    out[: len(voice_audio)] = voice_audio
    for _, times in huss_map.items():
        for ht in times:
            s = synthesize_single_huss(rng, intensity=0.95)
            i0 = int(round(ht * SAMPLE_RATE))
            i1 = min(len(out), i0 + len(s))
            out[i0:i1] += s[: i1 - i0] * 0.9
    return np.clip(out, -0.96, 0.96), words, huss_map


def find_phrase_time(
    words: list[dict[str, Any]],
    phrase: list[str],
    after_idx: int = 0,
) -> tuple[float, int]:
    target = [_norm_token(p) for p in phrase]
    n = len(target)
    for i in range(after_idx, len(words) - n + 1):
        ok = True
        for j in range(n):
            if words[i + j].get("is_huss"):
                ok = False
                break
            tok = _norm_token(words[i + j]["text"])
            if tok != target[j] and not tok.startswith(target[j]):
                ok = False
                break
        if ok:
            return float(words[i]["start"]), i
    raise ValueError(f"Could not locate phrase {phrase!r} after index {after_idx}")


def resolve_cues(
    words: list[dict[str, Any]],
    huss_groups: dict[str, list[float]],
    block_starts: dict[str, float],
    total_duration: float,
) -> dict[str, Any]:
    """Derive exact 7-beat scene cuts and visual-gag cues from word & HUSS timestamps."""
    t_except, i_except = find_phrase_time(words, ["except", "me"])
    t_pool, i_pool = find_phrase_time(words, ["pool", "parties"], i_except)
    t_goldfish, i_goldfish = find_phrase_time(words, ["goldfish"], i_pool)
    t_nobody, i_nobody = find_phrase_time(words, ["nobody"], i_goldfish)

    t_textbook, i_textbook = find_phrase_time(words, ["even", "the", "smart"], i_nobody)
    t_not_me, i_not_me = find_phrase_time(words, ["not", "me"], i_textbook)
    t_lights, i_lights = find_phrase_time(words, ["shut", "off", "the", "lights"], i_not_me)
    t_blind, i_blind = find_phrase_time(words, ["blind", "star"], i_lights)
    t_two_sec, i_two_sec = find_phrase_time(words, ["two", "seconds"], i_blind)

    t_vault, i_vault = find_phrase_time(words, ["every", "single", "sign"], i_two_sec)
    t_one_day, i_one_day = find_phrase_time(words, ["one", "day"], i_vault)
    t_duels, i_duels = find_phrase_time(words, ["then", "i", "queue"], i_one_day)

    t_olympiad, i_olympiad = find_phrase_time(words, ["six", "months", "later"], i_duels)
    t_q1, i_q1 = find_phrase_time(words, ["question", "one", "drops"], i_olympiad)
    t_finish, i_finish = find_phrase_time(words, ["finish", "forty"], i_q1)
    t_kevin, i_kevin = find_phrase_time(words, ["afterwards"], i_finish)

    t_dead_eye, i_dead_eye = find_phrase_time(words, ["i", "look", "him"], i_kevin)
    t_cb_goldfish, i_cb_gf = find_phrase_time(words, ["goldfish"], i_dead_eye)
    t_supernova, _ = find_phrase_time(words, ["supernova", "guide"], i_cb_gf)

    h6 = huss_groups.get("huss_drop_6", [])
    hm1 = huss_groups.get("huss_method1", [])
    hm2 = huss_groups.get("huss_method2", [])
    hout = huss_groups.get("huss_outro", [])
    all_huss = sorted(h6 + hm1 + hm2 + hout)

    return {
        "beat1_start": 0.0,
        "cue_except_me": round(t_except, 3),
        "beat2_huss_start": round(block_starts.get("huss_drop_6", h6[0] if h6 else t_except + 0.55), 3),
        "huss_drop_6": [round(x, 3) for x in h6],
        "beat3_start": round(block_starts.get("beat3_town", t_pool - 1.5), 3),
        "cue_pool_pizza": round(t_pool, 3),
        "cue_goldfish": round(max(t_goldfish - 0.55, t_pool + 1.1), 3),
        "cue_nobody_study": round(t_nobody, 3),
        "beat4_start": round(t_textbook, 3),
        "cue_not_me": round(t_not_me, 3),
        "cue_lights_off": round(t_lights, 3),
        "cue_blind_sky": round(t_blind, 3),
        "cue_two_sec": round(t_two_sec, 3),
        "huss_method1": [round(x, 3) for x in hm1],
        "beat5_vault": round(t_vault, 3),
        "cue_one_day": round(t_one_day, 3),
        "beat5_duels": round(t_duels, 3),
        "huss_method2": [round(x, 3) for x in hm2],
        "beat6_olympiad": round(t_olympiad, 3),
        "cue_q1_drop": round(t_q1, 3),
        "cue_finish_early": round(t_finish, 3),
        "beat6_kevin": round(t_kevin, 3),
        "beat7_reveal": round(t_dead_eye, 3),
        "cue_goldfish_callback": round(t_cb_goldfish - 0.15, 3),
        "cue_title_card": round(t_supernova - 0.08, 3),
        "huss_outro": [round(x, 3) for x in hout],
        "all_huss": [round(x, 3) for x in all_huss],
        "total_duration": round(total_duration, 3),
    }


def generate_dreamcore_lofi_bed(total_duration: float, out_wav: Path) -> None:
    """Synthesize a warm, nostalgic, slightly wobbly dreamcore lo-fi Rhodes bed
    inspired by TEMPOREX 'Numbers' (Fmaj7 -> Em7 -> Dm7 -> Cmaj7 at 88 BPM).
    """
    sr = SAMPLE_RATE
    n_samples = int(math.ceil((total_duration + 0.25) * sr))
    t = np.arange(n_samples, dtype=np.float64) / sr

    bpm = 88.0
    beat_sec = 60.0 / bpm
    bar_sec = beat_sec * 4.0

    # Nostalgic dreamcore progression: Fmaj7 -> Em7 -> Dm7 -> Cmaj7
    chords = [
        {"bass": 87.31, "notes": [174.61, 220.00, 261.63, 329.63, 392.00], "mel": [(0.0, 523.25), (1.5, 440.00), (3.0, 392.00)]},
        {"bass": 82.41, "notes": [164.81, 196.00, 246.94, 293.66, 392.00], "mel": [(0.0, 493.88), (2.0, 392.00), (3.5, 440.00)]},
        {"bass": 73.42, "notes": [146.83, 174.61, 220.00, 261.63, 329.63], "mel": [(0.0, 440.00), (1.5, 392.00), (2.5, 329.63)]},
        {"bass": 65.41, "notes": [130.81, 164.81, 196.00, 246.94, 329.63], "mel": [(0.0, 392.00), (2.0, 329.63), (3.0, 293.66)]},
    ]

    l_buf = np.zeros(n_samples, dtype=np.float64)
    r_buf = np.zeros(n_samples, dtype=np.float64)
    rng = np.random.default_rng(8802)

    def add_rhodes_note(start_t: float, freq: float, dur: float, amp: float, pan: float = 0.0) -> None:
        s0 = int(round(start_t * sr))
        if s0 >= n_samples:
            return
        n = min(int(round(dur * sr)), n_samples - s0)
        if n <= 8:
            return
        lt = np.arange(n, dtype=np.float64) / sr
        # Fender Rhodes tone: warm sine body + soft decaying electric tine harmonics
        body = np.sin(2.0 * np.pi * freq * lt)
        tine2 = 0.24 * np.sin(2.0 * np.pi * (freq * 2.0) * lt) * np.exp(-lt * 4.5)
        tine3 = 0.09 * np.sin(2.0 * np.pi * (freq * 3.0) * lt + 0.4) * np.exp(-lt * 9.5)
        tine_bell = 0.04 * np.sin(2.0 * np.pi * (freq * 7.0) * lt) * np.exp(-lt * 26.0)
        # Soft tremolo + warm note decay
        trem = 0.90 + 0.10 * np.sin(2.0 * np.pi * 3.2 * lt)
        env = (1.0 - np.exp(-lt / 0.012)) * np.exp(-lt / (dur * 0.62)) * np.clip((dur - lt) / 0.06, 0.0, 1.0)
        sig = (body + tine2 + tine3 + tine_bell) * trem * env * amp
        l_buf[s0 : s0 + n] += sig * (1.0 - 0.28 * pan)
        r_buf[s0 : s0 + n] += sig * (1.0 + 0.28 * pan)

    def add_soft_kick(start_t: float, amp: float = 0.34) -> None:
        s0 = int(round(start_t * sr))
        n = min(int(0.22 * sr), n_samples - s0)
        if n <= 8:
            return
        lt = np.arange(n, dtype=np.float64) / sr
        freq = 48.0 + 52.0 * np.exp(-lt * 28.0)
        ph = 2.0 * np.pi * np.cumsum(freq) / sr
        env = (1.0 - np.exp(-lt / 0.004)) * np.exp(-lt * 13.0)
        hit = np.sin(ph) * env * amp
        l_buf[s0 : s0 + n] += hit
        r_buf[s0 : s0 + n] += hit

    def add_soft_rim(start_t: float, amp: float = 0.14) -> None:
        s0 = int(round(start_t * sr))
        n = min(int(0.08 * sr), n_samples - s0)
        if n <= 8:
            return
        lt = np.arange(n, dtype=np.float64) / sr
        click = np.sin(2.0 * np.pi * 760.0 * lt) * np.exp(-lt * 75.0)
        brush = rng.standard_normal(n) * np.exp(-lt * 42.0) * 0.35
        hit = (click + brush) * amp
        l_buf[s0 : s0 + n] += hit * 1.1
        r_buf[s0 : s0 + n] += hit * 0.9

    def add_soft_shaker(start_t: float, amp: float = 0.045) -> None:
        s0 = int(round(start_t * sr))
        n = min(int(0.045 * sr), n_samples - s0)
        if n <= 8:
            return
        lt = np.arange(n, dtype=np.float64) / sr
        sh = rng.standard_normal(n) * np.exp(-lt * 65.0) * amp
        l_buf[s0 : s0 + n] += sh * 0.85
        r_buf[s0 : s0 + n] += sh * 1.15

    n_bars = int(math.ceil(total_duration / bar_sec)) + 1
    for bar in range(n_bars):
        bar_t = bar * bar_sec
        ch = chords[bar % len(chords)]

        # Warm sustained Rhodes chord on beat 1 (human strummed)
        for ni, nf in enumerate(ch["notes"]):
            pan = -0.45 + 0.22 * ni
            add_rhodes_note(bar_t + ni * 0.014, nf, bar_sec * 0.92, amp=0.14, pan=pan)
        # Gentle syncopated dreamcore chord kiss on the "and" of beat 2 (beat 2.5)
        for ni, nf in enumerate(ch["notes"][:4]):
            pan = 0.35 - 0.20 * ni
            add_rhodes_note(bar_t + 2.5 * beat_sec + ni * 0.012, nf, beat_sec * 1.55, amp=0.085, pan=pan)

        # Warm round sub-bass root note (beat 1 & gentle anticipation on beat 3.5)
        add_rhodes_note(bar_t, ch["bass"], beat_sec * 2.4, amp=0.22, pan=0.0)
        add_rhodes_note(bar_t + 2.5 * beat_sec, ch["bass"], beat_sec * 1.5, amp=0.16, pan=0.0)

        # Delicate dreamcore top bell melody (nostalgic 'Numbers' twinkle)
        for b_off, mf in ch["mel"]:
            add_rhodes_note(bar_t + b_off * beat_sec, mf, beat_sec * 1.35, amp=0.055, pan=0.32 if b_off % 2 == 0 else -0.32)

        # Soft muted lo-fi beat pulse (beats 1, 2.5 kick; beats 2, 4 soft rimshot; 8th shaker)
        add_soft_kick(bar_t + 0.0 * beat_sec, amp=0.26)
        add_soft_kick(bar_t + 2.5 * beat_sec, amp=0.20)
        add_soft_rim(bar_t + 1.0 * beat_sec, amp=0.12)
        add_soft_rim(bar_t + 3.0 * beat_sec, amp=0.12)
        for half in range(8):
            add_soft_shaker(bar_t + half * 0.5 * beat_sec, amp=0.032 if half % 2 == 0 else 0.022)

    # Apply genuine cassette tape pitch-wobble (0.4Hz gentle wow + subtle 5.2Hz flutter)
    # Time-warp sample index smoothly via linear interpolation
    wow_sec = (0.0022 / (2.0 * np.pi * 0.40)) * np.sin(2.0 * np.pi * 0.40 * t)
    flutter_sec = (0.0005 / (2.0 * np.pi * 5.2)) * np.sin(2.0 * np.pi * 5.2 * t + 1.1)
    idx_warp = np.clip((t + wow_sec + flutter_sec) * sr, 0.0, n_samples - 1.0)
    base_idx = np.arange(n_samples, dtype=np.float64)
    l_wob = np.interp(idx_warp, base_idx, l_buf)
    r_wob = np.interp(idx_warp, base_idx, r_buf)

    # Warm vintage low-pass filtering at 1800 Hz
    l_warm = _fft_lowpass(l_wob, 1800.0, sr, order=4.0)
    r_warm = _fft_lowpass(r_wob, 1800.0, sr, order=4.0)

    # Subtle vinyl warmth (soft filtered dust floor + rare tiny warm ticks)
    vinyl = _fft_bandpass(rng.standard_normal(n_samples), 240.0, 2600.0, sr, order=2.0) * 0.0065
    n_ticks = int(total_duration * 2.5)
    tick_pos = rng.integers(0, n_samples - 40, size=max(n_ticks, 1))
    for tp in tick_pos:
        vinyl[tp : tp + 6] += rng.uniform(-0.025, 0.025)

    # Master gentle tape saturation + smooth fade-in / fade-out
    out_n = int(math.ceil(total_duration * sr))
    tt = t[:out_n]
    fade = np.clip(tt / 0.30, 0.0, 1.0) * np.clip((total_duration - tt) / 0.75, 0.0, 1.0)
    mix_l = np.tanh((l_warm[:out_n] + vinyl[:out_n]) * 1.1) * 0.78 * fade
    mix_r = np.tanh((r_warm[:out_n] + vinyl[:out_n]) * 1.1) * 0.78 * fade

    _write_wav_stereo(out_wav, np.stack([mix_l, mix_r], axis=1), sr)


def mix_full_master(
    voice_huss_wav: Path,
    music_wav: Path,
    out_full_wav: Path,
    total_duration: float,
) -> None:
    """Mix dreamcore lo-fi bed cleanly ~16 dB under narration + HUSS SFX."""
    # -16 dB ~= volume 0.158; light sidechain ducking keeps narration razor clear
    filter_complex = (
        f"[0:a]aformat=sample_rates={SAMPLE_RATE}:channel_layouts=stereo,"
        f"apad=whole_dur={total_duration:.3f},asplit=2[vo_main][vo_sc];"
        f"[1:a]aformat=sample_rates={SAMPLE_RATE}:channel_layouts=stereo,"
        "volume=-16dB[bg_quiet];"
        "[bg_quiet][vo_sc]sidechaincompress=threshold=0.04:ratio=2.4:attack=20:release=260[bg_ducked];"
        "[vo_main][bg_ducked]amix=inputs=2:duration=first:normalize=0,"
        "alimiter=limit=0.94[outa]"
    )
    cmd = [
        "ffmpeg",
        "-y",
        "-i",
        str(voice_huss_wav),
        "-i",
        str(music_wav),
        "-filter_complex",
        filter_complex,
        "-map",
        "[outa]",
        "-t",
        f"{total_duration:.3f}",
        "-ar",
        str(SAMPLE_RATE),
        "-ac",
        "2",
        "-c:a",
        "pcm_s16le",
        str(out_full_wav),
    ]
    subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.PIPE)


def build_audio(out_dir: Path) -> dict[str, Any]:
    out_dir.mkdir(parents=True, exist_ok=True)
    seg_dir = out_dir / "segments"
    seg_dir.mkdir(parents=True, exist_ok=True)

    huss_sfx_wav = out_dir / "huss_sfx.wav"
    music_wav = out_dir / "dreamcore_lofi.wav"
    mix_ig_wav = out_dir / "mix_ig_music.wav"
    mix_full_wav = out_dir / "mix_full.wav"
    ts_json = out_dir / "timestamps.json"

    rng = np.random.default_rng(202602)

    # Save standalone reference breathless HUSS triple SFX sample
    ref_huss, _ = build_huss_burst([3], np.random.default_rng(77))
    _write_wav_stereo(huss_sfx_wav, ref_huss)

    block_starts: dict[str, float] = {}
    huss_groups: dict[str, list[float]] = {}
    all_words: list[dict[str, Any]] = []

    if CUSTOM_VOICE_PATH.exists():
        print(f"[audio] Using custom voice override: {CUSTOM_VOICE_PATH}")
        ig_stereo, all_words, huss_groups = _build_from_custom_voice(CUSTOM_VOICE_PATH, out_dir, rng)
        total_duration = len(ig_stereo) / SAMPLE_RATE
        _write_wav_stereo(mix_ig_wav, ig_stereo)
    else:
        print(f"[audio] Synthesizing tight conversational narration ({VOICE}, rate={RATE}, pitch={PITCH})...")
        pieces: list[np.ndarray] = []
        cursor = 0.04  # tiny clean initial breath before frame 1
        pieces.append(np.zeros((int(round(cursor * SAMPLE_RATE)), 2), dtype=np.float64))

        for blk in STORY_BLOCKS:
            bid = blk["id"]
            block_starts[bid] = round(cursor, 4)

            if blk["type"] == "speech":
                raw_mp3 = seg_dir / f"{bid}.mp3"
                proc_wav = seg_dir / f"{bid}.wav"
                seg_words = asyncio.run(_synthesize_tts_segment(blk["text"], raw_mp3))
                _decode_and_process_voice(raw_mp3, proc_wav)
                seg_audio = _read_wav_stereo(proc_wav)
                seg_audio, seg_words = _trim_segment_audio(seg_audio, seg_words)

                for w in seg_words:
                    all_words.append(
                        {
                            "text": w["text"],
                            "start": round(cursor + float(w["start"]), 4),
                            "end": round(cursor + float(w["end"]), 4),
                            "duration": w["duration"],
                            "block": bid,
                        }
                    )
                pieces.append(seg_audio)
                cursor += len(seg_audio) / SAMPLE_RATE

            elif blk["type"] == "huss":
                burst_audio, burst_events = build_huss_burst(blk["sets"], rng)
                # Balance HUSS exhale energy slightly punchy against close-mic voice
                burst_audio = burst_audio * 0.78
                h_times: list[float] = []
                for ev in burst_events:
                    st = round(cursor + float(ev["start"]), 4)
                    en = round(cursor + float(ev["end"]), 4)
                    h_times.append(st)
                    all_words.append(
                        {
                            "text": "HUSS!",
                            "is_huss": True,
                            "huss_index_in_burst": ev["huss_index_in_burst"],
                            "burst_size": ev["burst_size"],
                            "start": st,
                            "end": en,
                            "duration": ev["duration"],
                            "block": bid,
                        }
                    )
                huss_groups[bid] = h_times
                pieces.append(burst_audio)
                cursor += len(burst_audio) / SAMPLE_RATE

            pad = float(blk.get("pad_after", 0.06))
            if pad > 0:
                pad_n = int(round(pad * SAMPLE_RATE))
                pieces.append(np.zeros((pad_n, 2), dtype=np.float64))
                cursor += pad_n / SAMPLE_RATE

        ig_stereo = np.concatenate(pieces, axis=0)
        # Normalize clean IG track cleanly to -1.3 dB peak for crisp mobile playback
        peak = float(np.max(np.abs(ig_stereo)))
        if peak > 1e-4:
            ig_stereo = ig_stereo * (0.86 / peak)
        total_duration = len(ig_stereo) / SAMPLE_RATE
        _write_wav_stereo(mix_ig_wav, ig_stereo)

    cues = resolve_cues(all_words, huss_groups, block_starts, total_duration)
    print(f"[audio] Captured {len(all_words)} timeline tokens, total duration = {total_duration:.2f}s")
    print("[audio] Resolved v2 cue timestamps:")
    for k, v in cues.items():
        if k != "all_huss":
            print(f"        {k:22s}: {v}")

    print("[audio] Synthesizing warm dreamcore lo-fi Rhodes bed (88 BPM Fmaj7-Em7-Dm7-Cmaj7)...")
    generate_dreamcore_lofi_bed(total_duration, music_wav)

    print("[audio] Mixing dual masters (mix_full.wav + mix_ig_music.wav)...")
    mix_full_master(mix_ig_wav, music_wav, mix_full_wav, total_duration)

    payload = {
        "version": "v2",
        "voice": "custom_voice.mp3" if CUSTOM_VOICE_PATH.exists() else VOICE,
        "rate": RATE,
        "pitch": PITCH,
        "words": all_words,
        "cues": cues,
        "files": {
            "huss_sfx": str(huss_sfx_wav),
            "music": str(music_wav),
            "mix_full": str(mix_full_wav),
            "mix_ig_music": str(mix_ig_wav),
        },
    }
    ts_json.write_text(json.dumps(payload, indent=2), encoding="utf-8")
    print(f"[audio] Wrote {ts_json}, {mix_full_wav}, and {mix_ig_wav}")
    return payload


def main() -> None:
    parser = argparse.ArgumentParser(description="Build v2 audio, breathless HUSS SFX, dreamcore lo-fi bed, and timestamps.")
    parser.add_argument(
        "--out-dir",
        type=Path,
        default=SCRIPT_DIR / "_build",
        help="Directory for intermediate audio and timestamps.json",
    )
    args = parser.parse_args()
    build_audio(args.out_dir)


if __name__ == "__main__":
    main()
