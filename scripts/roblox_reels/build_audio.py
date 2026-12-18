#!/usr/bin/env python3
"""Build narrator voiceover (edge-tts), exact word timestamps, cue map, and
sidechain-ducked dark synth/phonk bassline mix for the Supernova Guide Reel.

Outputs (inside --out-dir, default scripts/roblox_reels/_build):
  - voiceover.mp3     Raw edge-tts narration
  - bg_music.wav      Synthesized dark pulsing synth/phonk bassline
  - mixed_audio.wav   Sidechain-ducked final mix (44.1kHz stereo)
  - timestamps.json   Word-level timestamps + resolved scene/beat cue map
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

VOICE = "en-US-AndrewNeural"
RATE = "+14%"
SAMPLE_RATE = 44100

SCRIPT_TEXT = (
    "In this town, everybody says they love space. "
    "Every Friday they go out partying, snap one blurry photo of the Moon, "
    "and call themselves astrophysicists. "
    "Everyone... except me. "
    "The study kids aren't much better—wasting hours on dead websites "
    "and blurry 2012 PDFs with missing answer keys. "
    "Not me. "
    "At midnight, I lock my door, kill the lights, and open Supernova Guide. "
    "Huss. Huss. Huss. "
    "No constellation lines. No coordinate grids. "
    "Just me at 3 AM four inches from a 3D planetarium, "
    "calculating Right Ascension in my head over a four-pixel dot—"
    "Betelgeuse or Bellatrix? "
    "Huss. Huss. Huss. "
    "Next I grind 1v1 ranked sky duels, feed every sign error into my Mistake Vault, "
    "and tear through sixteen modules—spherical trig, orbital mechanics, cosmology. "
    "Huss. Huss. Huss. "
    "Six months later, Olympiad day hits. "
    "Question one drops and the whole hall freezes. "
    "One kid cries into his calculator. "
    "Me? I finish early and walk out with international gold. "
    "Now the whole town begs for my secret. "
    "I don't even look back. "
    "I just whisper... supernovaguide.com. "
    "Huss. Huss. Huss."
)


def _norm_token(word: str) -> str:
    return re.sub(r"[^a-z0-9.]+", "", word.lower())


def find_phrase_time(
    words: list[dict[str, Any]],
    phrase: list[str],
    after_idx: int = 0,
) -> tuple[float, int]:
    """Find the first occurrence of a sequence of normalized tokens starting at after_idx."""
    target = [_norm_token(p) for p in phrase]
    n = len(target)
    for i in range(after_idx, len(words) - n + 1):
        match = True
        for j in range(n):
            tok = _norm_token(words[i + j]["text"])
            if tok != target[j] and not tok.startswith(target[j]):
                match = False
                break
        if match:
            return float(words[i]["start"]), i
    raise ValueError(
        f"Could not locate phrase {phrase!r} after index {after_idx} in word timestamps."
    )


def find_huss_groups(words: list[dict[str, Any]]) -> list[list[float]]:
    """Locate every 'Huss. Huss. Huss.' triple and return their start timestamps."""
    huss_indices = [i for i, w in enumerate(words) if _norm_token(w["text"]) == "huss"]
    groups: list[list[float]] = []
    idx = 0
    while idx < len(huss_indices):
        group = [float(words[huss_indices[idx]]["start"])]
        idx += 1
        while (
            idx < len(huss_indices)
            and len(group) < 3
            and huss_indices[idx] - huss_indices[idx - 1] <= 2
        ):
            group.append(float(words[huss_indices[idx]]["start"]))
            idx += 1
        groups.append(group)
    return groups


def resolve_cues(words: list[dict[str, Any]], audio_duration: float) -> dict[str, Any]:
    """Derive exact scene cut and animation cue timestamps from spoken words."""
    t_moon, i_moon = find_phrase_time(words, ["blurry", "photo"])
    t_except, i_except = find_phrase_time(words, ["except", "me"], i_moon)
    t_study, i_study = find_phrase_time(words, ["the", "study", "kids"], i_except)
    t_not_me, i_not_me = find_phrase_time(words, ["not", "me"], i_study)
    t_midnight, i_midnight = find_phrase_time(words, ["at", "midnight"], i_not_me)
    t_door, i_door = find_phrase_time(words, ["lock", "my", "door"], i_midnight)
    t_lights, i_lights = find_phrase_time(words, ["kill", "the", "lights"], i_door)
    t_open_sg, i_open_sg = find_phrase_time(words, ["open", "supernova"], i_lights)

    t_scene3, i_scene3 = find_phrase_time(words, ["no", "constellation"], i_open_sg)
    t_3am, i_3am = find_phrase_time(words, ["3 am"], i_scene3)
    t_betel, i_betel = find_phrase_time(words, ["betelgeuse"], i_3am)

    t_duels, i_duels = find_phrase_time(words, ["next", "i", "grind"], i_betel)
    t_vault, i_vault = find_phrase_time(words, ["feed", "every", "sign"], i_duels)
    t_modules, i_modules = find_phrase_time(words, ["tear", "through", "sixteen"], i_vault)

    t_scene5, i_scene5 = find_phrase_time(words, ["six", "months", "later"], i_modules)
    t_q1_drop, i_q1_drop = find_phrase_time(words, ["question", "one", "drops"], i_scene5)
    t_cries, i_cries = find_phrase_time(words, ["one", "kid", "cries"], i_q1_drop)
    t_gold, i_gold = find_phrase_time(words, ["me", "i", "finish"], i_cries)
    t_intl_gold, _ = find_phrase_time(words, ["international", "gold"], i_gold)

    t_scene6, i_scene6 = find_phrase_time(words, ["now", "the", "whole", "town"], i_gold)
    t_whisper, i_whisper = find_phrase_time(words, ["just", "whisper"], i_scene6)

    # edge-tts may tokenize 'supernovaguide.com' as one token or split at '.'
    t_url = None
    for i in range(i_whisper, len(words)):
        tok = _norm_token(words[i]["text"])
        if "supernovaguide" in tok or tok == "supernova":
            t_url = float(words[i]["start"])
            break
    if t_url is None:
        t_url = t_whisper + 0.55

    huss_groups = find_huss_groups(words)
    if len(huss_groups) < 4:
        raise ValueError(f"Expected 4 'Huss' groups, found {len(huss_groups)}: {huss_groups}")

    total_duration = round(audio_duration + 0.90, 3)

    return {
        "scene1_start": 0.0,
        "cue_moon_photo": round(t_moon, 3),
        "cue_except_me": round(t_except, 3),
        "scene2_start": round(t_study, 3),
        "cue_not_me": round(t_not_me, 3),
        "cue_midnight": round(t_midnight, 3),
        "cue_door_slam": round(t_door, 3),
        "cue_lights_off": round(t_lights, 3),
        "cue_open_supernova": round(t_open_sg, 3),
        "huss_1": [round(t, 3) for t in huss_groups[0]],
        "scene3_start": round(t_scene3, 3),
        "cue_3am": round(t_3am, 3),
        "cue_betelgeuse": round(t_betel, 3),
        "huss_2": [round(t, 3) for t in huss_groups[1]],
        "scene4_duels": round(t_duels, 3),
        "scene4_vault": round(t_vault, 3),
        "scene4_modules": round(t_modules, 3),
        "huss_3": [round(t, 3) for t in huss_groups[2]],
        "scene5_start": round(t_scene5, 3),
        "cue_question_drops": round(t_q1_drop, 3),
        "cue_kid_cries": round(t_cries, 3),
        "cue_gold_podium": round(t_gold, 3),
        "cue_intl_gold": round(t_intl_gold, 3),
        "scene6_start": round(t_scene6, 3),
        "cue_whisper": round(t_whisper, 3),
        "cue_title_card": round(t_url, 3),
        "huss_4": [round(t, 3) for t in huss_groups[3]],
        "all_huss": [round(t, 3) for grp in huss_groups for t in grp],
        "voice_duration": round(audio_duration, 3),
        "total_duration": total_duration,
    }


async def synthesize_voiceover(
    text: str, mp3_path: Path
) -> list[dict[str, Any]]:
    """Run edge-tts with WordBoundary events and save narration MP3."""
    communicate = edge_tts.Communicate(
        text,
        voice=VOICE,
        rate=RATE,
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


def probe_duration(media_path: Path) -> float:
    out = subprocess.check_output(
        [
            "ffprobe",
            "-v",
            "error",
            "-show_entries",
            "format=duration",
            "-of",
            "default=noprint_wrappers=1:nokey=1",
            str(media_path),
        ],
        text=True,
    ).strip()
    return float(out)


def _one_pole_lowpass(sig: np.ndarray, cutoff_hz: float, sr: int) -> np.ndarray:
    """Fast vectorized FFT-based smooth lowpass filter for clean dark synth warmth."""
    freqs = np.fft.rfftfreq(len(sig), d=1.0 / sr)
    spec = np.fft.rfft(sig)
    # 2nd-order smooth Butterworth-like rolloff
    h = 1.0 / np.sqrt(1.0 + (freqs / cutoff_hz) ** 4)
    return np.fft.irfft(spec * h, n=len(sig))


def _bandpass(sig: np.ndarray, low_hz: float, high_hz: float, sr: int) -> np.ndarray:
    freqs = np.fft.rfftfreq(len(sig), d=1.0 / sr)
    spec = np.fft.rfft(sig)
    h_hi = 1.0 / np.sqrt(1.0 + (freqs / high_hz) ** 4)
    h_lo = np.where(freqs > 1.0, 1.0 / np.sqrt(1.0 + (low_hz / np.maximum(freqs, 1e-6)) ** 4), 0.0)
    return np.fft.irfft(spec * h_hi * h_lo, n=len(sig))


def generate_dark_phonk_track(
    cues: dict[str, Any], out_wav: Path
) -> None:
    """Synthesize a dark pulsing synth/phonk bassline that intensifies at 'except me'."""
    sr = SAMPLE_RATE
    total_dur = float(cues["total_duration"])
    n_samples = int(math.ceil(total_dur * sr))
    t = np.arange(n_samples, dtype=np.float64) / sr

    drop_t = float(cues["cue_except_me"])
    title_t = float(cues["cue_title_card"])
    gold_t = float(cues["cue_gold_podium"])

    bpm = 126.0
    beat_sec = 60.0 / bpm
    step_sec = beat_sec / 4.0  # 16th-note grid

    # Smooth intensity envelope: subtle before "except me", brief 0.18s tension dip,
    # then full dark phonk drive after drop_t.
    pre_env = np.clip(1.0 - np.clip((t - (drop_t - 0.22)) / 0.14, 0.0, 1.0), 0.0, 1.0)
    drop_env = np.clip((t - (drop_t - 0.02)) / 0.06, 0.0, 1.0)

    # 1. Moody sub-drone & atmospheric dark pad (D minor: D1=36.71, D2=73.42, A2=110.0, F2=87.31)
    pad_l = (
        0.22 * np.sin(2.0 * np.pi * 73.42 * t)
        + 0.12 * np.sin(2.0 * np.pi * 110.0 * t + 0.3)
        + 0.08 * np.sin(2.0 * np.pi * 87.31 * t + 1.1)
    )
    pad_r = (
        0.22 * np.sin(2.0 * np.pi * 73.65 * t)
        + 0.12 * np.sin(2.0 * np.pi * 109.7 * t + 0.7)
        + 0.08 * np.sin(2.0 * np.pi * 87.55 * t + 0.2)
    )
    # Slow breathing LFO
    lfo = 0.65 + 0.35 * np.sin(2.0 * np.pi * (bpm / 60.0 / 4.0) * t)
    pad_l = pad_l * lfo * (0.28 * pre_env + 0.22 * drop_env)
    pad_r = pad_r * lfo * (0.28 * pre_env + 0.22 * drop_env)

    # 2. Driving Reese / Phonk 808 Bassline (intensifies heavily after drop_t)
    # 4-bar D minor progression: D1 -> D1 -> Bb0(or Bb1) -> C1(or A1)
    bar_sec = beat_sec * 4.0
    bass_notes_hz = [36.71, 36.71, 29.14 * 2.0, 32.70 * 2.0]  # D1, D1, Bb1, C2
    # Align rhythm phase to drop_t so beat 1 lands squarely on "except me"
    t_rel = t - drop_t
    bar_idx = np.floor(np.maximum(t_rel, 0.0) / bar_sec).astype(np.int64) % len(bass_notes_hz)
    f0 = np.array(bass_notes_hz, dtype=np.float64)[bar_idx]
    # Integrate phase smoothly so note transitions don't click
    phase_sub = 2.0 * np.pi * np.cumsum(f0) / sr
    phase_saw1 = 2.0 * np.pi * np.cumsum(f0 * 2.004) / sr
    phase_saw2 = 2.0 * np.pi * np.cumsum(f0 * 1.996) / sr

    saw1 = 2.0 * ((phase_saw1 / (2.0 * np.pi)) % 1.0) - 1.0
    saw2 = 2.0 * ((phase_saw2 / (2.0 * np.pi)) % 1.0) - 1.0
    reese_raw = 0.55 * np.sin(phase_sub) + 0.35 * (0.5 * (saw1 + saw2))
    # Subtle warm phonk saturation + lowpass so it hugs the sub/low-mid without cluttering voice
    reese_sat = np.tanh(reese_raw * 2.2)
    reese_warm = _one_pole_lowpass(reese_sat, 240.0, sr)

    # Pulsing eighth-note sidechain pump groove
    eighth_phase = ((t_rel % (beat_sec * 0.5)) / (beat_sec * 0.5))
    bass_pump = 0.48 + 0.52 * np.clip(eighth_phase / 0.35, 0.0, 1.0)
    bass_track = reese_warm * bass_pump * (0.14 * pre_env + 0.62 * drop_env)

    # 3. Percussion + Dark Phonk Cowbell motif (post-drop)
    perc_l = np.zeros(n_samples, dtype=np.float64)
    perc_r = np.zeros(n_samples, dtype=np.float64)
    cowbell_l = np.zeros(n_samples, dtype=np.float64)
    cowbell_r = np.zeros(n_samples, dtype=np.float64)

    rng = np.random.default_rng(42)

    def add_kick(start_t: float, amp: float = 0.65) -> None:
        s0 = int(start_t * sr)
        dur_s = int(0.24 * sr)
        if s0 < 0 or s0 >= n_samples:
            return
        s1 = min(n_samples, s0 + dur_s)
        lt = np.arange(s1 - s0, dtype=np.float64) / sr
        freq = 44.0 + 105.0 * np.exp(-lt * 34.0)
        ph = 2.0 * np.pi * np.cumsum(freq) / sr
        env = np.exp(-lt * 13.5) * (1.0 - np.exp(-lt * 600.0))
        hit = np.tanh(np.sin(ph) * 1.9) * env * amp
        perc_l[s0:s1] += hit
        perc_r[s0:s1] += hit

    def add_hat(start_t: float, amp: float = 0.09, open_hat: bool = False) -> None:
        s0 = int(start_t * sr)
        dur_s = int((0.11 if open_hat else 0.04) * sr)
        if s0 < 0 or s0 >= n_samples:
            return
        s1 = min(n_samples, s0 + dur_s)
        lt = np.arange(s1 - s0, dtype=np.float64) / sr
        noise = rng.standard_normal(s1 - s0)
        # Cheap crisp high-pass via first difference
        hp = np.diff(noise, prepend=0.0)
        env = np.exp(-lt * (24.0 if open_hat else 78.0))
        hit = hp * env * amp
        perc_l[s0:s1] += hit * 0.9
        perc_r[s0:s1] += hit * 1.1

    def add_snare(start_t: float, amp: float = 0.22) -> None:
        s0 = int(start_t * sr)
        dur_s = int(0.16 * sr)
        if s0 < 0 or s0 >= n_samples:
            return
        s1 = min(n_samples, s0 + dur_s)
        lt = np.arange(s1 - s0, dtype=np.float64) / sr
        noise = rng.standard_normal(s1 - s0)
        body = np.sin(2.0 * np.pi * 185.0 * lt) * np.exp(-lt * 32.0)
        snap = noise * np.exp(-lt * 26.0)
        hit = (0.55 * body + 0.45 * snap) * amp
        perc_l[s0:s1] += hit * 1.03
        perc_r[s0:s1] += hit * 0.97

    def add_cowbell(start_t: float, freq_hz: float, amp: float = 0.13, pan: float = 0.0) -> None:
        s0 = int(start_t * sr)
        dur_s = int(0.19 * sr)
        if s0 < 0 or s0 >= n_samples:
            return
        s1 = min(n_samples, s0 + dur_s)
        lt = np.arange(s1 - s0, dtype=np.float64) / sr
        # Classic 808 phonk cowbell ratio (~1.48x second square harmonic)
        sq1 = np.sign(np.sin(2.0 * np.pi * freq_hz * lt))
        sq2 = np.sign(np.sin(2.0 * np.pi * (freq_hz * 1.482) * lt))
        env = np.exp(-lt * 22.0) * (1.0 - np.exp(-lt * 450.0))
        sig = (0.6 * sq1 + 0.4 * sq2) * env * amp
        cowbell_l[s0:s1] += sig * (1.0 - 0.25 * pan)
        cowbell_r[s0:s1] += sig * (1.0 + 0.25 * pan)

    def add_sub_impact(start_t: float, amp: float = 0.55) -> None:
        s0 = int(start_t * sr)
        dur_s = int(0.45 * sr)
        if s0 < 0 or s0 >= n_samples:
            return
        s1 = min(n_samples, s0 + dur_s)
        lt = np.arange(s1 - s0, dtype=np.float64) / sr
        freq = 34.0 + 62.0 * np.exp(-lt * 11.0)
        ph = 2.0 * np.pi * np.cumsum(freq) / sr
        env = np.exp(-lt * 5.2) * (1.0 - np.exp(-lt * 300.0))
        hit = np.tanh(np.sin(ph) * 2.1) * env * amp
        perc_l[s0:s1] += hit
        perc_r[s0:s1] += hit

    # Subtle intro pulse before drop
    intro_beat = 0.0
    while intro_beat < drop_t - 0.25:
        add_kick(intro_beat, amp=0.18)
        intro_beat += beat_sec * 2.0

    # Post-drop phonk beat pattern (16-step bar)
    # Kick: steps 0, 6, 10 (classic phonk bounce)
    # Snare: steps 4, 12
    # Hats: every 2 steps + 16th roll on step 15
    # Cowbell dark D minor melody (D5=587.3, F5=698.5, A5=880.0, G5=784.0, E5=659.3, C5=523.3)
    cowbell_pattern = {
        0: 587.33,
        3: 698.46,
        6: 880.00,
        8: 783.99,
        11: 698.46,
        14: 659.25,
    }
    cowbell_pattern_alt = {
        0: 587.33,
        3: 698.46,
        6: 783.99,
        8: 698.46,
        10: 659.25,
        14: 523.25,
    }

    total_steps = int(math.ceil((total_dur - drop_t) / step_sec))
    for step in range(total_steps):
        st = drop_t + step * step_sec
        if st >= total_dur - 0.35:
            break
        s_in_bar = step % 16
        bar_num = step // 16
        # Slightly pull back drums during final whisper/title card so voice hits hard
        section_gain = 0.65 if st >= title_t else 1.0

        if s_in_bar in (0, 6, 10):
            add_kick(st, amp=0.62 * section_gain)
        if s_in_bar in (4, 12):
            add_snare(st, amp=0.20 * section_gain)
        if s_in_bar % 2 == 0:
            add_hat(st, amp=0.075 * section_gain, open_hat=(s_in_bar == 14))
        elif s_in_bar in (13, 15):
            add_hat(st, amp=0.055 * section_gain, open_hat=False)

        pat = cowbell_pattern if (bar_num % 2 == 0) else cowbell_pattern_alt
        if s_in_bar in pat and st < title_t:
            pan = -0.35 if (s_in_bar % 4 == 0) else 0.35
            add_cowbell(st, pat[s_in_bar], amp=0.105 * section_gain, pan=pan)

    # Filter cowbell to keep it dark/moody (never piercing over speech)
    cowbell_l = _bandpass(cowbell_l, 380.0, 2100.0, sr)
    cowbell_r = _bandpass(cowbell_r, 380.0, 2100.0, sr)

    # Add synced cinematic sub-impacts on key moments & every "Huss"
    add_sub_impact(drop_t, amp=0.65)
    add_sub_impact(float(cues["cue_door_slam"]), amp=0.52)
    add_sub_impact(float(cues["cue_question_drops"]), amp=0.60)
    add_sub_impact(gold_t, amp=0.45)
    for ht in cues["all_huss"]:
        add_sub_impact(float(ht), amp=0.46)

    # Subtle triumphant high shimmer pad during gold medal moment
    gold_env = np.clip((t - gold_t) / 0.35, 0.0, 1.0) * np.clip(
        1.0 - (t - float(cues["scene6_start"])) / 0.45, 0.0, 1.0
    )
    gold_pad = (
        0.045 * np.sin(2.0 * np.pi * 293.66 * t)
        + 0.035 * np.sin(2.0 * np.pi * 440.0 * t)
        + 0.025 * np.sin(2.0 * np.pi * 587.33 * t)
    ) * gold_env

    mix_l = pad_l + bass_track + perc_l + cowbell_l + gold_pad
    mix_r = pad_r + bass_track + perc_r + cowbell_r + gold_pad

    # Master smooth fade-in / fade-out and soft limiting
    fade_in = np.clip(t / 0.25, 0.0, 1.0)
    fade_out = np.clip((total_dur - t) / 0.70, 0.0, 1.0)
    env_master = fade_in * fade_out

    mix_l = np.tanh(mix_l * 1.15) * 0.85 * env_master
    mix_r = np.tanh(mix_r * 1.15) * 0.85 * env_master

    stereo = np.stack([mix_l, mix_r], axis=1)
    pcm16 = np.clip(stereo * 32767.0, -32768, 32767).astype(np.int16)

    with wave.open(str(out_wav), "wb") as wf:
        wf.setnchannels(2)
        wf.setsampwidth(2)
        wf.setframerate(sr)
        wf.writeframes(pcm16.tobytes())


def mix_voice_and_music(
    voice_mp3: Path,
    music_wav: Path,
    mixed_wav: Path,
    total_duration: float,
) -> None:
    """Mix narrator voiceover over dark synth track with sidechain ducking."""
    # Voice gets slight high-pass + crisp presence boost + gentle limiter,
    # music is sidechain-compressed by the voice so narration stays razor sharp.
    filter_complex = (
        f"[0:a]aformat=sample_rates={SAMPLE_RATE}:channel_layouts=stereo,"
        "highpass=f=75,equalizer=f=2800:t=q:w=1.2:g=2.2,"
        "acompressor=threshold=-18dB:ratio=2.5:attack=8:release=110:makeup=2dB,"
        f"apad=whole_dur={total_duration:.3f},asplit=2[vo_main][vo_sc];"
        f"[1:a]aformat=sample_rates={SAMPLE_RATE}:channel_layouts=stereo,"
        "volume=0.34[bg_lvl];"
        "[bg_lvl][vo_sc]sidechaincompress=threshold=0.025:ratio=4.5:attack=12:release=220[bg_ducked];"
        "[vo_main][bg_ducked]amix=inputs=2:duration=first:normalize=0,"
        "volume=1.55,alimiter=limit=0.92[outa]"
    )
    cmd = [
        "ffmpeg",
        "-y",
        "-i",
        str(voice_mp3),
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
        str(mixed_wav),
    ]
    subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.PIPE)


def build_audio(out_dir: Path) -> dict[str, Any]:
    out_dir.mkdir(parents=True, exist_ok=True)
    voice_mp3 = out_dir / "voiceover.mp3"
    music_wav = out_dir / "bg_music.wav"
    mixed_wav = out_dir / "mixed_audio.wav"
    ts_json = out_dir / "timestamps.json"

    print(f"[audio] Synthesizing narration ({VOICE}, rate={RATE})...")
    words = asyncio.run(synthesize_voiceover(SCRIPT_TEXT, voice_mp3))
    voice_dur = probe_duration(voice_mp3)
    print(f"[audio] Captured {len(words)} word boundaries, voiceover duration = {voice_dur:.3f}s")

    cues = resolve_cues(words, voice_dur)
    print("[audio] Resolved cue timestamps:")
    for k, v in cues.items():
        if k != "all_huss":
            print(f"        {k:20s}: {v}")

    print("[audio] Generating dark pulsing synth/phonk bassline...")
    generate_dark_phonk_track(cues, music_wav)

    print("[audio] Mixing voiceover + sidechain-ducked bassline via ffmpeg...")
    mix_voice_and_music(voice_mp3, music_wav, mixed_wav, float(cues["total_duration"]))

    payload = {
        "voice": VOICE,
        "rate": RATE,
        "script": SCRIPT_TEXT,
        "words": words,
        "cues": cues,
        "files": {
            "voiceover": str(voice_mp3),
            "music": str(music_wav),
            "mixed": str(mixed_wav),
        },
    }
    ts_json.write_text(json.dumps(payload, indent=2), encoding="utf-8")
    print(f"[audio] Wrote {ts_json} and {mixed_wav}")
    return payload


def main() -> None:
    parser = argparse.ArgumentParser(description="Build narration audio, timestamps, and dark synth mix.")
    parser.add_argument(
        "--out-dir",
        type=Path,
        default=Path(__file__).resolve().parent / "_build",
        help="Directory for intermediate audio and timestamps.json",
    )
    args = parser.parse_args()
    build_audio(args.out_dir)


if __name__ == "__main__":
    main()
