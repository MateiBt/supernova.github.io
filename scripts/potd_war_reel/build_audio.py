#!/usr/bin/env python3
"""Standalone audio assembly, faster-whisper alignment, sub-pulse synthesis,
and loudness pipeline for 'The Escape Portal Trap' (The POTD War — Cosmological Event Horizon).

Features:
  - Uses ONLY the 2 uploaded voice clips (pw_voice_1/2 in .mp3/.wav/.m4a)
    located in scripts/potd_war_reel/audio/. Never falls back to edge-tts.
  - Verifies clip order 1 -> 2 via faster-whisper (auto-reordering if swapped).
  - Gently trims dead edge silence (-48 dB so soft breaths stay intact),
    loudness-matches both clips individually (loudnorm=I=-15:TP=-1.5:LRA=11),
    and joins Part 1 -> Part 2 with a tight, tense 0.32s beat pause plus 1.80s
    trailing silence -> voice_master.wav.
  - Runs faster-whisper (small.en, compute_type="int8", word_timestamps=True) on
    voice_master.wav and reconciles timestamps against the exact canonical transcript.
  - Synthesizes ONE clean, restrained low-frequency sine sub-drop
    (58 Hz -> 34 Hz, 0.65s smooth decay, -18 dB peak, zero noise/distortion)
    timed cleanly to the exact Whisper timestamp of the first "three." reveal,
    mixed into voice_plus_pulse.wav (normalized to -15.0 LUFS) for both
    mix_ig_music.wav and mix_full.wav.
  - Prepares music_stem.wav from scripts/potd_war_reel/audio/potd_war_music.*
    (44.1 kHz stereo WAV, skipping initial dead silence / quiet intro so the music
    is immediately present, 0.3s fade-in, 1.8s fade-out, normalized to -22.5 LUFS).
    If no custom music file is present, synthesizes an atmospheric Interstellar-style
    minimalist dark ambient arpeggio + warm string pad (D minor, 74 BPM, harmonics <= 4500 Hz).
  - Mixes voice_plus_pulse.wav + music_stem.wav with amix=inputs=2:duration=longest:normalize=0
    and gentle -1.0 dB alimiter (NO harsh sidechain ducking).
  - Runs ffmpeg -af volumedetect on voice_plus_pulse.wav, music_stem.wav,
    mix_full.wav, and mix_ig_music.wav and asserts music_stem.wav mean volume
    is between -25.5 dB and -19.0 dB.
"""

from __future__ import annotations

import argparse
import json
import math
import re
import shutil
import subprocess
import wave
from difflib import SequenceMatcher
from pathlib import Path
from typing import Any

import numpy as np
from faster_whisper import WhisperModel

SCRIPT_DIR = Path(__file__).resolve().parent
REPO_ROOT = SCRIPT_DIR.parent.parent
AUDIO_DIR = SCRIPT_DIR / "audio"

SAMPLE_RATE = 44100
PAUSE_AFTER_PART1_SEC = 0.32
OUTRO_TAIL_SEC = 1.80
MUSIC_FADE_IN_SEC = 0.30
MUSIC_FADE_OUT_SEC = 1.80
WHISPER_MODEL_NAME = "small.en"

VOICE_TARGET_LUFS = -15.0
MUSIC_TARGET_LUFS = -22.5

# Subtle cinematic sub-drop specification
SUB_PULSE_F0_HZ = 58.0
SUB_PULSE_F1_HZ = 34.0
SUB_PULSE_DURATION_SEC = 0.65
SUB_PULSE_PEAK_DB = -18.0

SUPPORTED_AUDIO_EXTS = (".mp3", ".wav", ".m4a")

CANONICAL_PARTS: list[str] = [
    (
        "Imagine waking up trapped in an empty universe, and the only way out is a glowing white portal "
        "right in front of you. To make it fair, you're given a ship that flies at the exact speed of light. "
        "So you'd think you're already free. Except the universe isn't actually empty. It's filled with an "
        "invisible fluid that forces space itself to stretch faster and faster every second."
    ),
    (
        "The portal starts at a distance of four. You floor the engine at the speed of light, and you fly "
        "forever, until the literal end of time. And when you solve the math, the farthest light can ever "
        "reach is three. They never locked the door. They just let empty space push it past your horizon "
        "forever. That was a real problem from our final exam, The POTD War. Could you prove why the limit is three?"
    ),
]

PART_SIGNATURES: list[list[str]] = [
    ["imagine", "waking", "trapped", "universe", "glowing", "portal", "ship", "fluid"],
    ["portal", "distance", "four", "floor", "engine", "solve", "three", "horizon", "potd"],
]

WHISPER_INITIAL_PROMPT = (
    "Imagine waking up trapped in an empty universe, and the only way out is a glowing white portal "
    "right in front of you. To make it fair, you're given a ship that flies at the exact speed of light. "
    "So you'd think you're already free. Except the universe isn't actually empty. It's filled with an "
    "invisible fluid that forces space itself to stretch faster and faster every second. "
    "The portal starts at a distance of four. You floor the engine at the speed of light, and you fly "
    "forever, until the literal end of time. And when you solve the math, the farthest light can ever "
    "reach is three. They never locked the door. They just let empty space push it past your horizon "
    "forever. That was a real problem from our final exam, The POTD War. Could you prove why the limit is three?"
)

# Equivalency map used only for aligning Whisper tokens to canonical script words
ALIGN_EQUIV: dict[str, str] = {
    "4": "four",
    "for": "four",
    "fore": "four",
    "four": "four",
    "3": "three",
    "three": "three",
    "tree": "three",
    "potd": "potd",
    "potty": "potd",
    "podd": "potd",
    "pod": "potd",
    "pot": "potd",
    "ptd": "potd",
    "potc": "potd",
    "botd": "potd",
    "youre": "youre",
    "your": "youre",
    "youd": "youd",
    "isnt": "isnt",
    "its": "its",
    "furthest": "farthest",
    "farthest": "farthest",
    "forever": "forever",
    "horizon": "horizon",
    "portal": "portal",
    "war": "war",
    "wore": "war",
}


def resolve_voice_files() -> list[Path]:
    """Locate the 2 uploaded voice clips (pw_voice_1/2 in .mp3, .wav, or .m4a)."""
    found: list[Path] = []
    for idx in (1, 2):
        match: Path | None = None
        for ext in SUPPORTED_AUDIO_EXTS:
            cand = AUDIO_DIR / f"pw_voice_{idx}{ext}"
            if cand.exists():
                match = cand
                break
        if match is None:
            raise FileNotFoundError(
                f"Required uploaded voice file missing: {AUDIO_DIR / f'pw_voice_{idx}.(mp3|wav|m4a)'}. "
                "This pipeline uses ONLY the 2 uploaded voice clips (no edge-tts fallback)."
            )
        found.append(match)
    return found


def resolve_music_file() -> Path | None:
    """Locate optional uploaded custom music file in scripts/potd_war_reel/audio/."""
    for stem in ("potd_war_music", "potd_war_ig_music"):
        for ext in SUPPORTED_AUDIO_EXTS:
            cand = AUDIO_DIR / f"{stem}{ext}"
            if cand.exists():
                return cand
    return None


def _run_ffmpeg(cmd: list[str]) -> subprocess.CompletedProcess[str]:
    proc = subprocess.run(cmd, capture_output=True, text=True)
    if proc.returncode != 0:
        raise RuntimeError(f"FFmpeg failed ({proc.returncode}): {' '.join(cmd)}\n{proc.stderr}")
    return proc


def _probe_duration(path: Path) -> float:
    out = subprocess.check_output(
        [
            "ffprobe",
            "-v",
            "error",
            "-show_entries",
            "format=duration",
            "-of",
            "default=noprint_wrappers=1:nokey=1",
            str(path),
        ],
        text=True,
    ).strip()
    return float(out)


def _load_16k_mono_f32(path: Path) -> np.ndarray:
    """Decode audio via ffmpeg to 16 kHz mono float32 (stripping video/cover art)."""
    raw = subprocess.check_output(
        [
            "ffmpeg",
            "-v",
            "error",
            "-vn",
            "-i",
            str(path),
            "-ar",
            "16000",
            "-ac",
            "1",
            "-f",
            "f32le",
            "-",
        ]
    )
    return np.frombuffer(raw, dtype=np.float32)


def measure_volumedetect(path: Path) -> dict[str, float]:
    """Run ffmpeg -af volumedetect and return mean_volume_db and max_volume_db."""
    proc = _run_ffmpeg(
        [
            "ffmpeg",
            "-hide_banner",
            "-vn",
            "-i",
            str(path),
            "-af",
            "volumedetect",
            "-f",
            "null",
            "-",
        ]
    )
    mean_m = re.search(r"mean_volume:\s*(-?\d+(?:\.\d+)?)\s*dB", proc.stderr)
    max_m = re.search(r"max_volume:\s*(-?\d+(?:\.\d+)?)\s*dB", proc.stderr)
    if not mean_m or not max_m:
        raise RuntimeError(f"Could not parse volumedetect output for {path}:\n{proc.stderr}")
    return {
        "mean_volume_db": float(mean_m.group(1)),
        "max_volume_db": float(max_m.group(1)),
    }


def _two_pass_loudnorm(
    in_path: Path,
    out_wav: Path,
    target_i: float,
    target_tp: float = -1.5,
    target_lra: float = 11.0,
    pre_filter: str = "",
    post_filter: str = "",
    extra_input_args: list[str] | None = None,
    trim_duration: float | None = None,
) -> dict[str, Any]:
    """Run deterministic two-pass EBU R128 loudnorm with linear=true."""
    in_args = list(extra_input_args or [])
    base_filters = [f for f in [pre_filter] if f]
    if trim_duration is not None:
        base_filters.append(f"atrim=0:{trim_duration:.6f}")
        base_filters.append("asetpts=PTS-STARTPTS")

    p1_chain = ",".join(
        base_filters + [f"loudnorm=I={target_i}:TP={target_tp}:LRA={target_lra}:print_format=json"]
    )
    p1 = _run_ffmpeg(
        [
            "ffmpeg",
            "-hide_banner",
            "-vn",
            *in_args,
            "-i",
            str(in_path),
            "-af",
            p1_chain,
            "-f",
            "null",
            "-",
        ]
    )
    json_matches = re.findall(r"\{[^{}]*\"input_i\"[^{}]*\}", p1.stderr, flags=re.S)
    if not json_matches:
        raise RuntimeError(f"loudnorm pass 1 JSON not found for {in_path}:\n{p1.stderr}")
    stats = json.loads(json_matches[-1])

    ln_pass2 = (
        f"loudnorm=I={target_i}:TP={target_tp}:LRA={target_lra}:"
        f"measured_I={stats['input_i']}:measured_TP={stats['input_tp']}:"
        f"measured_LRA={stats['input_lra']}:measured_thresh={stats['input_thresh']}:"
        f"offset={stats['target_offset']}:linear=true"
    )
    p2_filters = base_filters + [ln_pass2]
    if post_filter:
        p2_filters.append(post_filter)

    _run_ffmpeg(
        [
            "ffmpeg",
            "-y",
            "-hide_banner",
            "-vn",
            *in_args,
            "-i",
            str(in_path),
            "-af",
            ",".join(p2_filters),
            "-ar",
            str(SAMPLE_RATE),
            "-ac",
            "2",
            "-c:a",
            "pcm_s16le",
            str(out_wav),
        ]
    )
    return stats


def _norm_token(word: str) -> str:
    cleaned = re.sub(r"[^a-z0-9]+", "", word.lower())
    return ALIGN_EQUIV.get(cleaned, cleaned)


def verify_and_order_voice_clips(model: WhisperModel, voice_files: list[Path]) -> list[Path]:
    """Verify the 2 uploaded voice clips match Part 1 -> Part 2 order using faster-whisper."""
    clip_scores: list[tuple[Path, list[int], str]] = []
    for vp in voice_files:
        audio16 = _load_16k_mono_f32(vp)
        segs, _ = model.transcribe(audio16[: 14 * 16000], word_timestamps=False, vad_filter=False)
        opening = " ".join(s.text.strip() for s in segs)
        toks = [_norm_token(w) for w in opening.split()[:30]]
        scores = [sum(1 for sig in sig_list if sig in toks) for sig_list in PART_SIGNATURES]
        clip_scores.append((vp, scores, opening))
        print(f"[audio] Clip check {vp.name}: '{opening[:95]}' -> match scores {scores}")

    score_01 = clip_scores[0][1][0] + clip_scores[1][1][1]
    score_10 = clip_scores[1][1][0] + clip_scores[0][1][1]
    if score_10 > score_01:
        ordered = [clip_scores[1][0], clip_scores[0][0]]
        print(f"[audio] Auto-reordered voice clips to match script: {[p.name for p in ordered]}")
    else:
        ordered = [clip_scores[0][0], clip_scores[1][0]]
        print("[audio] Confirmed voice clips pw_voice_1 -> pw_voice_2 match canonical script order.")
    return ordered


def preprocess_and_stitch_voice(ordered_clips: list[Path], out_dir: Path) -> tuple[Path, list[float]]:
    """Trim dead edge silence (-48 dB preserving soft breaths), loudness-match each clip (-15 LUFS),
    and join Part 1 -> Part 2 with a tight 0.32s beat pause + 1.80s trailing silence.
    """
    seg_dir = out_dir / "voice_parts"
    seg_dir.mkdir(parents=True, exist_ok=True)

    trimmed_parts: list[Path] = []
    part_durations: list[float] = []

    # Gentle edge-silence trim at -48 dB preserving soft breaths (50ms) and quiet endings (90ms)
    trim_filter = (
        "silenceremove=start_periods=1:start_threshold=-48dB:start_silence=0.05,"
        "areverse,"
        "silenceremove=start_periods=1:start_threshold=-48dB:start_silence=0.09,"
        "areverse"
    )

    for idx, clip in enumerate(ordered_clips, start=1):
        part_wav = seg_dir / f"part_{idx}.wav"
        _two_pass_loudnorm(
            clip,
            part_wav,
            target_i=VOICE_TARGET_LUFS,
            target_tp=-1.5,
            target_lra=11.0,
            pre_filter=trim_filter,
        )
        dur = _probe_duration(part_wav)
        part_durations.append(dur)
        trimmed_parts.append(part_wav)
        vd = measure_volumedetect(part_wav)
        print(
            f"[audio] Part {idx} ({clip.name}): {dur:.3f}s | "
            f"mean={vd['mean_volume_db']:.1f} dB, max={vd['max_volume_db']:.1f} dB"
        )

    stitched_raw = seg_dir / "voice_stitched_raw.wav"
    filter_complex = (
        f"aevalsrc=0:channel_layout=stereo:sample_rate={SAMPLE_RATE}:duration={PAUSE_AFTER_PART1_SEC}[gap1];"
        f"aevalsrc=0:channel_layout=stereo:sample_rate={SAMPLE_RATE}:duration={OUTRO_TAIL_SEC}[tail];"
        "[0:a][gap1][1:a][tail]concat=n=4:v=0:a=1[vout]"
    )
    _run_ffmpeg(
        [
            "ffmpeg",
            "-y",
            "-hide_banner",
            "-i",
            str(trimmed_parts[0]),
            "-i",
            str(trimmed_parts[1]),
            "-filter_complex",
            filter_complex,
            "-map",
            "[vout]",
            "-ar",
            str(SAMPLE_RATE),
            "-ac",
            "2",
            "-c:a",
            "pcm_s16le",
            str(stitched_raw),
        ]
    )

    voice_master = out_dir / "voice_master.wav"
    _two_pass_loudnorm(
        stitched_raw,
        voice_master,
        target_i=VOICE_TARGET_LUFS,
        target_tp=-1.5,
        target_lra=11.0,
    )
    return voice_master, part_durations


def tokenize_canonical_script() -> list[dict[str, Any]]:
    """Split canonical 2-part transcript into clean display tokens + alignment keys."""
    tokens: list[dict[str, Any]] = []
    for part_idx, part_text in enumerate(CANONICAL_PARTS, start=1):
        expanded = part_text.replace("—", " ")
        raw_words = [w.strip() for w in expanded.split() if w.strip()]
        for rw in raw_words:
            disp = rw.strip('"')
            if not disp:
                continue
            tokens.append(
                {
                    "text": disp,
                    "key": _norm_token(disp),
                    "part": part_idx,
                }
            )
    return tokens


def _expand_whisper_words(raw_words: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """Normalize Whisper word tokens (splitting spaces/em-dashes/periods in acronyms like P.O.T.D.)."""
    out: list[dict[str, Any]] = []
    for w in raw_words:
        txt = w["text"].strip()
        st = float(w["start"])
        en = float(w["end"])
        # Handle bundled acronym like "P.O.T.D." directly
        compact = re.sub(r"[^a-z0-9]+", "", txt.lower())
        if compact == "potd":
            out.append({"text": "POTD", "key": "potd", "start": st, "end": en})
            continue
        sub = [p for p in re.split(r"[\s—]+", txt) if p]
        if len(sub) <= 1:
            key = _norm_token(txt)
            if key:
                out.append({"text": txt, "key": key, "start": st, "end": en})
        else:
            step = (en - st) / len(sub)
            for k, part in enumerate(sub):
                key = _norm_token(part)
                if key:
                    out.append(
                        {
                            "text": part,
                            "key": key,
                            "start": st + k * step,
                            "end": st + (k + 1) * step,
                        }
                    )
    return out


def _collapse_compound_whisper_tokens(w_tokens: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """Merge multi-token Whisper splits such as 'P'+'O'+'T'+'D', 'POT'+'D', 'you'+'re', 'is'+'nt', 'for'+'ever'."""
    def raw_clean(tok: dict[str, Any]) -> str:
        return re.sub(r"[^a-z0-9]+", "", tok["text"].lower())

    quad_merges = {
        ("p", "o", "t", "d"): ("POTD", "potd"),
        ("p", "o", "t", "t"): ("POTD", "potd"),
    }
    triple_merges = {
        ("p", "o", "td"): ("POTD", "potd"),
        ("po", "t", "d"): ("POTD", "potd"),
        ("p", "ot", "d"): ("POTD", "potd"),
        ("p", "o", "d"): ("POTD", "potd"),
    }
    pair_merges = {
        ("pot", "d"): ("POTD", "potd"),
        ("pot", "t"): ("POTD", "potd"),
        ("po", "td"): ("POTD", "potd"),
        ("pod", "d"): ("POTD", "potd"),
        ("p", "otd"): ("POTD", "potd"),
        ("you", "re"): ("you're", "youre"),
        ("you", "d"): ("you'd", "youd"),
        ("is", "nt"): ("isn't", "isnt"),
        ("it", "s"): ("it's", "its"),
        ("for", "ever"): ("forever", "forever"),
        ("far", "thest"): ("farthest", "farthest"),
    }

    merged: list[dict[str, Any]] = []
    i = 0
    n = len(w_tokens)
    while i < n:
        if i + 3 < n:
            q = (
                raw_clean(w_tokens[i]),
                raw_clean(w_tokens[i + 1]),
                raw_clean(w_tokens[i + 2]),
                raw_clean(w_tokens[i + 3]),
            )
            if q in quad_merges:
                disp, key = quad_merges[q]
                merged.append(
                    {
                        "text": disp,
                        "key": key,
                        "start": w_tokens[i]["start"],
                        "end": w_tokens[i + 3]["end"],
                    }
                )
                i += 4
                continue
        if i + 2 < n:
            tr = (
                raw_clean(w_tokens[i]),
                raw_clean(w_tokens[i + 1]),
                raw_clean(w_tokens[i + 2]),
            )
            if tr in triple_merges:
                disp, key = triple_merges[tr]
                merged.append(
                    {
                        "text": disp,
                        "key": key,
                        "start": w_tokens[i]["start"],
                        "end": w_tokens[i + 2]["end"],
                    }
                )
                i += 3
                continue
        if i + 1 < n:
            pr = (raw_clean(w_tokens[i]), raw_clean(w_tokens[i + 1]))
            if pr in pair_merges:
                disp, key = pair_merges[pr]
                merged.append(
                    {
                        "text": disp,
                        "key": key,
                        "start": w_tokens[i]["start"],
                        "end": w_tokens[i + 1]["end"],
                    }
                )
                i += 2
                continue
        merged.append(w_tokens[i])
        i += 1
    return merged


def align_whisper_to_canonical(
    canonical: list[dict[str, Any]],
    whisper_raw: list[dict[str, Any]],
    total_duration: float,
) -> list[dict[str, Any]]:
    """Reconcile faster-whisper word timestamps onto the exact canonical transcript."""
    w_tokens = _collapse_compound_whisper_tokens(_expand_whisper_words(whisper_raw))
    c_keys = [c["key"] for c in canonical]
    w_keys = [w["key"] for w in w_tokens]

    sm = SequenceMatcher(None, c_keys, w_keys, autojunk=False)
    aligned: list[dict[str, Any] | None] = [None] * len(canonical)

    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag == "equal":
            for k in range(i2 - i1):
                wt = w_tokens[j1 + k]
                aligned[i1 + k] = {
                    "start": wt["start"],
                    "end": wt["end"],
                    "whisper_text": wt["text"],
                }
        elif tag == "replace":
            c_len = i2 - i1
            w_len = j2 - j1
            span_st = w_tokens[j1]["start"]
            span_en = w_tokens[j2 - 1]["end"]
            if c_len == w_len:
                for k in range(c_len):
                    wt = w_tokens[j1 + k]
                    aligned[i1 + k] = {
                        "start": wt["start"],
                        "end": wt["end"],
                        "whisper_text": wt["text"],
                    }
            else:
                step = max(span_en - span_st, 0.06 * c_len) / c_len
                w_joined = " ".join(w_tokens[j]["text"] for j in range(j1, j2))
                for k in range(c_len):
                    aligned[i1 + k] = {
                        "start": span_st + k * step,
                        "end": span_st + (k + 1) * step,
                        "whisper_text": w_joined,
                    }
        elif tag == "delete":
            pass

    n = len(canonical)
    i = 0
    while i < n:
        if aligned[i] is not None:
            i += 1
            continue
        run_start = i
        while i < n and aligned[i] is None:
            i += 1
        run_end = i
        prev_t = aligned[run_start - 1]["end"] if run_start > 0 else 0.0
        next_t = aligned[run_end]["start"] if run_end < n else max(prev_t + 0.3, total_duration - OUTRO_TAIL_SEC)
        span = max(next_t - prev_t, 0.08 * (run_end - run_start))
        step = span / (run_end - run_start)
        for k in range(run_end - run_start):
            aligned[run_start + k] = {
                "start": prev_t + k * step,
                "end": prev_t + (k + 1) * step,
                "whisper_text": "<interpolated>",
            }

    reconciled: list[dict[str, Any]] = []
    for c_tok, ts in zip(canonical, aligned):
        assert ts is not None
        st = max(0.0, float(ts["start"]))
        en = max(st + 0.05, float(ts["end"]))
        reconciled.append(
            {
                "text": c_tok["text"],
                "start": round(st, 4),
                "end": round(en, 4),
                "duration": round(en - st, 4),
                "part": c_tok["part"],
            }
        )

    for idx in range(1, len(reconciled)):
        if reconciled[idx]["start"] < reconciled[idx - 1]["start"]:
            reconciled[idx]["start"] = round(reconciled[idx - 1]["start"] + 0.02, 4)
        if reconciled[idx]["end"] <= reconciled[idx]["start"]:
            reconciled[idx]["end"] = round(reconciled[idx]["start"] + 0.06, 4)
            reconciled[idx]["duration"] = round(reconciled[idx]["end"] - reconciled[idx]["start"], 4)

    return reconciled


def refine_short_word_onsets(words: list[dict[str, Any]], voice_master: Path) -> list[dict[str, Any]]:
    """Use 10ms RMS energy envelope of voice_master.wav to fix Whisper zero-width/pause artifacts."""
    with wave.open(str(voice_master), "rb") as wf:
        sr = wf.getframerate()
        ch = wf.getnchannels()
        pcm = np.frombuffer(wf.readframes(wf.getnframes()), dtype=np.int16).astype(np.float64) / 32768.0
    mono = pcm.reshape(-1, ch).mean(axis=1) if ch > 1 else pcm

    hop = int(round(0.010 * sr))
    n_bins = len(mono) // hop
    frames = mono[: n_bins * hop].reshape(n_bins, hop)
    rms_db = 10.0 * np.log10(np.mean(frames * frames, axis=1) + 1e-12)

    def find_burst(t_lo: float, t_hi: float, thresh_db: float = -36.0) -> tuple[float, float] | None:
        b0 = max(0, int(math.floor(t_lo / 0.010)))
        b1 = min(n_bins, int(math.ceil(t_hi / 0.010)))
        if b1 <= b0 + 2:
            return None
        active = np.where(rms_db[b0:b1] > thresh_db)[0]
        if len(active) < 2:
            return None
        return (b0 + int(active[0])) * 0.010, (b0 + int(active[-1]) + 1) * 0.010

    n = len(words)
    for i in range(n):
        w = words[i]
        dur = float(w["end"]) - float(w["start"])
        prev_end = float(words[i - 1]["end"]) if i > 0 else 0.0
        next_start = float(words[i + 1]["start"]) if i + 1 < n else float(w["end"]) + 0.4

        if dur <= 0.08 and i + 1 < n and abs(float(w["start"]) - next_start) <= 0.04 and (float(w["start"]) - prev_end) > 0.25:
            burst = find_burst(prev_end + 0.05, next_start + 0.12, thresh_db=-34.0)
            if burst is not None:
                b_lo = int(round(burst[0] / 0.010))
                b_hi = min(n_bins, int(round((next_start + 0.25) / 0.010)))
                dip_bins = np.where(rms_db[b_lo:b_hi] < -40.0)[0]
                if len(dip_bins) > 0:
                    dip_t = (b_lo + int(dip_bins[0])) * 0.010
                    if dip_t - burst[0] >= 0.12:
                        w["start"] = round(burst[0], 4)
                        w["end"] = round(dip_t, 4)
                        w["duration"] = round(w["end"] - w["start"], 4)
                        nxt_burst = find_burst(dip_t + 0.02, float(words[i + 1]["end"]), thresh_db=-36.0)
                        if nxt_burst is not None and nxt_burst[0] > float(words[i + 1]["start"]):
                            words[i + 1]["start"] = round(nxt_burst[0], 4)
                            words[i + 1]["duration"] = round(words[i + 1]["end"] - words[i + 1]["start"], 4)
                        continue
                w["start"] = round(burst[0], 4)
                w["end"] = round(max(burst[0] + 0.18, next_start - 0.02), 4)
                w["duration"] = round(w["end"] - w["start"], 4)

        elif len(_norm_token(str(w["text"]))) <= 3 and dur >= 0.42:
            b_lo = max(0, int(round(float(w["start"]) / 0.010)))
            b_hi = min(n_bins, int(round(float(w["end"]) / 0.010)))
            if b_hi > b_lo + 15:
                seg = rms_db[b_lo:b_hi]
                silent = np.where(seg < -44.0)[0]
                if len(silent) >= 8:
                    last_sil = int(silent[-1])
                    voiced_after = np.where(seg[last_sil:] > -35.0)[0]
                    if len(voiced_after) >= 2:
                        new_st = (b_lo + last_sil + int(voiced_after[0])) * 0.010
                        if new_st > float(w["start"]) + 0.12 and new_st < float(w["end"]) - 0.05:
                            w["start"] = round(new_st, 4)
                            w["duration"] = round(float(w["end"]) - float(w["start"]), 4)

    for i in range(1, n):
        if words[i]["start"] < words[i - 1]["start"]:
            words[i]["start"] = round(words[i - 1]["start"] + 0.02, 4)
        if words[i - 1]["end"] > words[i]["start"]:
            words[i - 1]["end"] = words[i]["start"]
            words[i - 1]["duration"] = round(words[i - 1]["end"] - words[i - 1]["start"], 4)
        if words[i]["end"] <= words[i]["start"]:
            words[i]["end"] = round(words[i]["start"] + 0.08, 4)
            words[i]["duration"] = round(words[i]["end"] - words[i]["start"], 4)
    return words


def transcribe_and_reconcile(
    model: WhisperModel, voice_master: Path, total_duration: float
) -> tuple[list[dict[str, Any]], list[dict[str, Any]]]:
    """Run faster-whisper with word_timestamps=True on voice_master.wav and reconcile to canonical script."""
    print(f"[whisper] Transcribing {voice_master.name} with faster-whisper ({WHISPER_MODEL_NAME}, int8)...")
    audio16 = _load_16k_mono_f32(voice_master)
    segs, info = model.transcribe(
        audio16,
        word_timestamps=True,
        vad_filter=False,
        initial_prompt=WHISPER_INITIAL_PROMPT,
    )
    whisper_words: list[dict[str, Any]] = []
    for seg in segs:
        if not seg.words:
            continue
        for w in seg.words:
            txt = w.word.strip()
            if not txt:
                continue
            whisper_words.append(
                {
                    "text": txt,
                    "start": round(float(w.start), 4),
                    "end": round(float(w.end), 4),
                }
            )
    print(f"[whisper] Extracted {len(whisper_words)} raw word timestamps (audio={info.duration:.2f}s)")
    raw_preview = " ".join(w["text"] for w in whisper_words)
    print(f"[whisper] Raw transcript: {raw_preview}")

    canonical = tokenize_canonical_script()
    reconciled = align_whisper_to_canonical(canonical, whisper_words, total_duration)
    reconciled = refine_short_word_onsets(reconciled, voice_master)
    print(f"[whisper] Reconciled & onset-refined {len(reconciled)} canonical words cleanly.")
    return reconciled, whisper_words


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
            tok = _norm_token(words[i + j]["text"])
            if tok != target[j] and not tok.startswith(target[j]):
                ok = False
                break
        if ok:
            return float(words[i]["start"]), i
    raise ValueError(f"Could not locate phrase {phrase!r} after index {after_idx}")


def resolve_story_cues(words: list[dict[str, Any]], total_duration: float) -> dict[str, Any]:
    """Derive exact 5-beat 'The Escape Portal Trap' choreography cues from reconciled timestamps."""
    # Beat 1: The Portal & Light-Speed Ship
    t_portal, i_p = find_phrase_time(words, ["glowing", "white", "portal"])
    t_ship, i_sh = find_phrase_time(words, ["given", "a", "ship"], i_p)
    t_light1, i_l1 = find_phrase_time(words, ["exact", "speed", "of", "light"], i_sh)
    t_free, i_fr = find_phrase_time(words, ["already", "free"], i_l1)

    # Beat 2: The Invisible Fluid
    t_b2_fluid, i_b2 = find_phrase_time(words, ["except", "the", "universe"], i_fr)
    t_inv_fluid, i_if = find_phrase_time(words, ["invisible", "fluid"], i_b2)
    t_stretch, i_st = find_phrase_time(words, ["space", "itself", "to", "stretch"], i_if)
    t_faster, i_fa = find_phrase_time(words, ["faster", "and", "faster"], i_st)

    # Beat 3: Distance 4, Flying Forever
    t_b3_flight, i_b3 = find_phrase_time(words, ["the", "portal", "starts"], i_fa)
    t_dist4, i_d4 = find_phrase_time(words, ["distance", "of", "four"], i_b3)
    t_floor, i_fl = find_phrase_time(words, ["floor", "the", "engine"], i_d4)
    t_light2, i_l2 = find_phrase_time(words, ["speed", "of", "light"], i_fl)
    t_forever1, i_fv = find_phrase_time(words, ["fly", "forever"], i_l2)
    t_end_time, i_et = find_phrase_time(words, ["literal", "end", "of", "time"], i_fv)

    # Beat 4: The Horizon Wall at 3
    t_b4_horizon, i_b4 = find_phrase_time(words, ["and", "when", "you", "solve"], i_et)
    t_farthest, i_far = find_phrase_time(words, ["farthest", "light"], i_b4)
    t_is_three_phrase, i_is3 = find_phrase_time(words, ["is", "three"], i_far)
    t_first_three, i_th1 = find_phrase_time(words, ["three"], i_is3)
    t_never_locked, i_nl = find_phrase_time(words, ["they", "never", "locked"], i_th1)
    t_push_horizon, i_ph = find_phrase_time(words, ["push", "it", "past", "your", "horizon"], i_nl)

    # Beat 5: Quiet Exam Reveal & Comment Hook
    t_b5_exam, i_b5 = find_phrase_time(words, ["that", "was", "a", "real"], i_ph)
    t_potd_war, i_pw = find_phrase_time(words, ["the", "potd", "war"], i_b5)
    t_prove, i_pr = find_phrase_time(words, ["could", "you", "prove"], i_pw)
    t_final_three, _ = find_phrase_time(words, ["three"], i_pr)

    last_word_end = float(words[-1]["end"])
    t_final_hold = round(min(last_word_end + 0.08, total_duration - OUTRO_TAIL_SEC + 0.15), 3)

    return {
        "beat1_start": 0.0,
        "cue_portal": round(t_portal, 3),
        "cue_ship": round(t_ship, 3),
        "cue_speed_light_1": round(t_light1, 3),
        "cue_already_free": round(t_free, 3),
        "beat2_fluid": round(t_b2_fluid, 3),
        "cue_invisible_fluid": round(t_inv_fluid, 3),
        "cue_stretch": round(t_stretch, 3),
        "cue_faster_faster": round(t_faster, 3),
        "beat3_flight": round(t_b3_flight, 3),
        "cue_distance_four": round(t_dist4, 3),
        "cue_floor_engine": round(t_floor, 3),
        "cue_speed_light_2": round(t_light2, 3),
        "cue_fly_forever": round(t_forever1, 3),
        "cue_end_of_time": round(t_end_time, 3),
        "beat4_horizon": round(t_b4_horizon, 3),
        "cue_farthest_light": round(t_farthest, 3),
        "cue_is_three_phrase": round(t_is_three_phrase, 3),
        "cue_is_three": round(t_first_three, 4),
        "cue_never_locked": round(t_never_locked, 3),
        "cue_push_horizon": round(t_push_horizon, 3),
        "beat5_exam": round(t_b5_exam, 3),
        "cue_potd_war": round(t_potd_war, 3),
        "cue_prove_limit": round(t_prove, 3),
        "cue_final_three": round(t_final_three, 3),
        "cue_final_hold": round(t_final_hold, 3),
        "last_word_end": round(last_word_end, 3),
        "total_duration": round(total_duration, 3),
    }


def add_subtle_sub_pulse(
    voice_master: Path,
    pulse_time_sec: float,
    out_wav: Path,
) -> dict[str, float]:
    """Generate ONE clean, restrained low-frequency sine sub-drop
    (58 Hz -> 34 Hz, 0.65s smooth decay, -18 dB peak, zero noise/distortion)
    timed cleanly to the exact Whisper timestamp of the first 'three.' reveal,
    mix into voice_master.wav, and normalize voice_plus_pulse.wav to -15.0 LUFS.
    """
    with wave.open(str(voice_master), "rb") as wf:
        sr = wf.getframerate()
        ch = wf.getnchannels()
        n_frames = wf.getnframes()
        raw_bytes = wf.readframes(n_frames)

    if sr != SAMPLE_RATE or ch != 2:
        raise RuntimeError(f"Expected {SAMPLE_RATE} Hz stereo voice_master.wav, got {sr} Hz {ch} ch")

    stereo = (
        np.frombuffer(raw_bytes, dtype=np.int16)
        .astype(np.float64)
        .reshape(-1, 2)
        / 32768.0
    )

    pulse_samples = int(round(SUB_PULSE_DURATION_SEC * sr))
    t = np.arange(pulse_samples, dtype=np.float64) / sr

    # Exact continuous exponential frequency glide: f(t) = f0 * (f1/f0)^(t/D)
    # Integrated analytically for zero phase discontinuity / zero distortion.
    ratio = SUB_PULSE_F1_HZ / SUB_PULSE_F0_HZ
    phase = 2.0 * np.pi * SUB_PULSE_F0_HZ * (SUB_PULSE_DURATION_SEC / math.log(ratio)) * (
        np.power(ratio, t / SUB_PULSE_DURATION_SEC) - 1.0
    )
    sine = np.sin(phase)

    # Smooth click-free 18ms half-cosine attack + smooth exponential/cosine decay to exact zero
    attack_sec = 0.018
    attack = np.where(t < attack_sec, 0.5 * (1.0 - np.cos(np.pi * t / attack_sec)), 1.0)
    exp_decay = np.exp(-np.maximum(0.0, t - attack_sec) / 0.24)
    tail_start = SUB_PULSE_DURATION_SEC - 0.18
    tail_t = np.clip((t - tail_start) / 0.18, 0.0, 1.0)
    tail_window = 0.5 * (1.0 + np.cos(np.pi * tail_t))
    env = attack * exp_decay * tail_window

    pulse = sine * env
    peak_amp = 10.0 ** (SUB_PULSE_PEAK_DB / 20.0)
    pulse = pulse / (float(np.max(np.abs(pulse))) + 1e-12) * peak_amp

    # Start 15ms ahead so the 18ms attack crests right on the exact Whisper onset of "three."
    onset_sec = max(0.0, pulse_time_sec - 0.015)
    idx0 = int(round(onset_sec * sr))
    idx1 = min(n_frames, idx0 + pulse_samples)
    seg_len = max(0, idx1 - idx0)
    if seg_len > 0:
        stereo[idx0:idx1, 0] += pulse[:seg_len]
        stereo[idx0:idx1, 1] += pulse[:seg_len]

    # Soft safety clamp before two-pass loudnorm (voice_master already has -1.5 dBTP headroom)
    stereo = np.clip(stereo, -0.995, 0.995)

    raw_plus = out_wav.parent / "voice_plus_pulse_raw.wav"
    pcm = np.round(stereo * 32767.0).astype(np.int16)
    with wave.open(str(raw_plus), "wb") as wf:
        wf.setnchannels(2)
        wf.setsampwidth(2)
        wf.setframerate(sr)
        wf.writeframes(pcm.tobytes())

    _two_pass_loudnorm(
        raw_plus,
        out_wav,
        target_i=VOICE_TARGET_LUFS,
        target_tp=-1.5,
        target_lra=11.0,
    )
    raw_plus.unlink(missing_ok=True)

    print(
        f"[audio] Mixed subtle sine sub-pulse ({SUB_PULSE_F0_HZ:.0f}->{SUB_PULSE_F1_HZ:.0f} Hz, "
        f"{SUB_PULSE_DURATION_SEC:.2f}s, {SUB_PULSE_PEAK_DB:.1f} dB peak) at t={pulse_time_sec:.3f}s "
        f"-> {out_wav.name} (normalized to {VOICE_TARGET_LUFS:.1f} LUFS)"
    )
    return {
        "target_word_time_sec": round(pulse_time_sec, 4),
        "onset_sec": round(onset_sec, 4),
        "f0_hz": SUB_PULSE_F0_HZ,
        "f1_hz": SUB_PULSE_F1_HZ,
        "duration_sec": SUB_PULSE_DURATION_SEC,
        "peak_db": SUB_PULSE_PEAK_DB,
    }


def _find_music_entry_offset(music_path: Path, target_duration: float) -> float:
    """Detect if an ambient track opens with dead silence or a long near-silent intro
    (>6 dB below its main thematic body) and return a clean musical entry offset
    so the ambient piano/strings are unmistakably present from the opening seconds
    and sustain cleanly across the full reel without extreme dynamic jumps.
    """
    x = _load_16k_mono_f32(music_path)
    total_sec = len(x) / 16000.0
    hop = 8000  # 0.5s windows
    n_win = len(x) // hop
    if n_win < 8:
        return 0.0
    frames = x[: n_win * hop].reshape(n_win, hop)
    win_db = 20.0 * np.log10(np.sqrt(np.mean(frames * frames, axis=1)) + 1e-12)

    active = win_db[win_db > -45.0]
    if len(active) < 6:
        return 0.0
    body_db = float(np.percentile(active, 65))

    # Find first window within 6 dB of the main body level
    body_hits = np.where(win_db >= body_db - 6.0)[0]
    if len(body_hits) == 0:
        return 0.0
    first_body_sec = int(body_hits[0]) * 0.5

    # Skip quiet intro if > 2.5s and plenty of track remains
    if first_body_sec >= 2.5 and (total_sec - first_body_sec) >= min(target_duration * 0.80, 48.0):
        # If the very first body window is a sharp transient impact (>5 dB hotter than the next 3s),
        # step gently past the impact spike by 1.0s so the reel opens on the lush steady piano theme
        # rather than a sudden transient jolt over the narrator's first word.
        hit_idx = int(body_hits[0])
        after_slice = win_db[hit_idx + 2 : min(n_win, hit_idx + 10)]
        if len(after_slice) >= 4 and win_db[hit_idx] > float(np.median(after_slice)) + 5.0:
            offset = first_body_sec + 1.0
        else:
            offset = max(0.0, first_body_sec - 0.3)
        print(
            f"[music] Detected {first_body_sec:.1f}s quiet intro (body={body_db:.1f} dB); "
            f"starting cleanly at {offset:.2f}s"
        )
        return offset

    return 0.0


def prepare_uploaded_music_stem(music_path: Path, target_duration: float, out_wav: Path) -> tuple[Path, float]:
    """Decode uploaded music -> 44.1 kHz stereo WAV, skip initial silence/quiet intro,
    loop/trim smoothly to voice_master length, apply 0.3s fade-in and 1.8s fade-out,
    and normalize to -22.5 LUFS.
    """
    start_offset = _find_music_entry_offset(music_path, target_duration)
    clean_wav = out_wav.parent / "music_decoded_tmp.wav"
    decode_cmd = [
        "ffmpeg",
        "-y",
        "-hide_banner",
        "-vn",
    ]
    if start_offset > 0.0:
        decode_cmd.extend(["-ss", f"{start_offset:.3f}"])
    decode_cmd.extend(
        [
            "-i",
            str(music_path),
            "-af",
            "silenceremove=start_periods=1:start_threshold=-48dB:start_silence=0.03",
            "-ar",
            str(SAMPLE_RATE),
            "-ac",
            "2",
            "-c:a",
            "pcm_s16le",
            str(clean_wav),
        ]
    )
    _run_ffmpeg(decode_cmd)

    fade_start = max(0.0, target_duration - MUSIC_FADE_OUT_SEC)
    faded_tmp = out_wav.parent / "music_faded_tmp.wav"
    _run_ffmpeg(
        [
            "ffmpeg",
            "-y",
            "-hide_banner",
            "-stream_loop",
            "-1",
            "-i",
            str(clean_wav),
            "-af",
            (
                f"atrim=0:{target_duration:.6f},asetpts=PTS-STARTPTS,"
                f"afade=t=in:st=0:d={MUSIC_FADE_IN_SEC:.3f}:curve=qsin,"
                f"afade=t=out:st={fade_start:.4f}:d={MUSIC_FADE_OUT_SEC:.3f}:curve=qsin"
            ),
            "-ar",
            str(SAMPLE_RATE),
            "-ac",
            "2",
            "-c:a",
            "pcm_s16le",
            str(faded_tmp),
        ]
    )

    _two_pass_loudnorm(
        faded_tmp,
        out_wav,
        target_i=MUSIC_TARGET_LUFS,
        target_tp=-2.0,
        target_lra=11.0,
    )
    clean_wav.unlink(missing_ok=True)
    faded_tmp.unlink(missing_ok=True)
    return out_wav, start_offset


def synthesize_interstellar_fallback(target_duration: float, out_wav: Path) -> Path:
    """Fallback synthesizer when no custom music track is present:
    Interstellar-style minimalist dark ambient arpeggio + warm string pad
    in D minor (74 BPM, clear harmonics up to 4500 Hz).
    """
    print(
        f"[music] No custom music track found — synthesizing Interstellar-style "
        f"D-minor arpeggio + warm string pad at 74 BPM ({target_duration:.1f}s)..."
    )
    n_samples = int(math.ceil((target_duration + 3.0) * SAMPLE_RATE))
    left = np.zeros(n_samples, dtype=np.float64)
    right = np.zeros(n_samples, dtype=np.float64)

    def midi_to_hz(m: float) -> float:
        return 440.0 * (2.0 ** ((m - 69.0) / 12.0))

    # 74 BPM in 6/8 pulsing cosmic ostinato (classic Zimmer/Interstellar cycling motif in D minor)
    beat = 60.0 / 74.0
    step_sec = beat / 3.0  # crisp triplet pulse
    bar_sec = 4.0 * beat
    n_bars = int(math.ceil(target_duration / bar_sec)) + 1

    # D minor -> Bbmaj7 -> Fsus2 -> C/A pedal (iconic poignant space tension)
    progression = [
        # (string_pad_midis, 12_step_arpeggio_midis)
        ([38, 50, 57, 62, 69], [62, 69, 64, 69, 65, 69, 64, 69, 62, 69, 60, 69]),  # Dm(add9)
        ([34, 46, 53, 58, 69], [58, 69, 62, 69, 65, 69, 62, 69, 58, 69, 60, 69]),  # Bbmaj7
        ([41, 48, 53, 60, 69], [60, 69, 62, 69, 64, 69, 65, 69, 64, 69, 62, 69]),  # F(add9)
        ([33, 45, 52, 57, 64], [57, 64, 60, 64, 62, 64, 64, 69, 62, 64, 60, 64]),  # Am7/C
    ]

    for bar_idx in range(n_bars):
        pad_notes, arp_notes = progression[bar_idx % len(progression)]
        bar_t0 = bar_idx * bar_sec
        intensity = 0.72 + 0.28 * min(1.0, bar_t0 / max(target_duration * 0.75, 1.0))

        # Warm cinematic string/organ pad swell
        pad_len = int(min(n_samples - int(bar_t0 * SAMPLE_RATE), int((bar_sec + 1.4) * SAMPLE_RATE)))
        if pad_len > 0:
            i0 = int(bar_t0 * SAMPLE_RATE)
            tp = np.arange(pad_len, dtype=np.float64) / SAMPLE_RATE
            env = (np.sin(np.pi * np.clip(tp / (bar_sec + 1.3), 0.0, 1.0)) ** 1.25) * intensity
            pad_l = np.zeros(pad_len, dtype=np.float64)
            pad_r = np.zeros(pad_len, dtype=np.float64)
            for idx_n, m in enumerate(pad_notes):
                f0 = midi_to_hz(m)
                det = 1.0 + (idx_n - 2.0) * 0.0018
                for h_num, amp in ((1, 1.0), (2, 0.36), (3, 0.14), (4, 0.06)):
                    if f0 * h_num > 4500.0:
                        continue
                    pad_l += 0.042 * amp * np.sin(2 * np.pi * f0 * h_num * tp)
                    pad_r += 0.042 * amp * np.sin(2 * np.pi * f0 * det * h_num * tp)
            left[i0 : i0 + pad_len] += pad_l * env
            right[i0 : i0 + pad_len] += pad_r * env

        # Minimalist resonant piano/celesta arpeggio
        for step_idx, m in enumerate(arp_notes):
            note_t0 = bar_t0 + step_idx * step_sec
            if note_t0 >= target_duration + 0.2:
                break
            i0 = int(note_t0 * SAMPLE_RATE)
            note_dur = min(2.6, (n_samples - i0) / SAMPLE_RATE)
            if note_dur <= 0.05:
                continue
            nl = int(note_dur * SAMPLE_RATE)
            tn = np.arange(nl, dtype=np.float64) / SAMPLE_RATE
            f0 = midi_to_hz(m)

            attack = 1.0 - np.exp(-tn / 0.011)
            body = np.zeros(nl, dtype=np.float64)
            for h_num, amp, dec in ((1, 1.0, 1.5), (2, 0.44, 2.0), (3, 0.20, 2.7), (4, 0.09, 3.4), (5, 0.04, 4.2)):
                if f0 * h_num > 4500.0:
                    continue
                body += amp * np.sin(2 * np.pi * f0 * h_num * tn) * np.exp(-tn * dec)

            vel = (0.24 if step_idx % 6 == 0 else 0.17) * intensity
            pan = 0.5 + 0.22 * math.sin(step_idx * 0.8 + bar_idx)
            sig = body * attack * vel
            left[i0 : i0 + nl] += sig * (1.0 - pan * 0.35)
            right[i0 : i0 + nl] += sig * (0.65 + pan * 0.35)

    # Cathedral multi-tap stereo reverb
    rev_l = left.copy()
    rev_r = right.copy()
    for delay_ms, gain in [(67, 0.30), (131, 0.22), (223, 0.16), (349, 0.11), (503, 0.07)]:
        d = int(delay_ms * SAMPLE_RATE / 1000)
        if d < n_samples:
            rev_l[d:] += gain * right[:-d]
            rev_r[d:] += gain * left[:-d]

    out_len = int(round(target_duration * SAMPLE_RATE))
    stereo = np.stack([rev_l[:out_len], rev_r[:out_len]], axis=1)
    peak = float(np.max(np.abs(stereo))) + 1e-9
    stereo = np.clip(stereo / peak * 0.72, -1.0, 1.0)

    raw_synth = out_wav.parent / "music_synth_tmp.wav"
    pcm = (stereo * 32767.0).astype(np.int16)
    with wave.open(str(raw_synth), "wb") as wf:
        wf.setnchannels(2)
        wf.setsampwidth(2)
        wf.setframerate(SAMPLE_RATE)
        wf.writeframes(pcm.tobytes())

    fade_start = max(0.0, target_duration - MUSIC_FADE_OUT_SEC)
    _two_pass_loudnorm(
        raw_synth,
        out_wav,
        target_i=MUSIC_TARGET_LUFS,
        target_tp=-2.0,
        target_lra=11.0,
        pre_filter=(
            f"afade=t=in:st=0:d={MUSIC_FADE_IN_SEC:.3f}:curve=qsin,"
            f"afade=t=out:st={fade_start:.4f}:d={MUSIC_FADE_OUT_SEC:.3f}:curve=qsin"
        ),
    )
    raw_synth.unlink(missing_ok=True)
    return out_wav


def mix_full_and_verify(
    voice_plus_pulse: Path,
    music_stem: Path,
    mix_full: Path,
    mix_ig: Path,
    total_duration: float,
) -> dict[str, dict[str, float]]:
    """Mix voice_plus_pulse + music_stem with amix normalize=0 + gentle -1.0 dB alimiter
    and enforce mandatory ffmpeg volumedetect loudness gate on all 4 stems.
    """
    filter_complex = (
        f"[0:a]aformat=sample_rates={SAMPLE_RATE}:channel_layouts=stereo[v];"
        f"[1:a]aformat=sample_rates={SAMPLE_RATE}:channel_layouts=stereo[m];"
        "[v][m]amix=inputs=2:duration=longest:normalize=0,"
        "alimiter=limit=-1.0dB:level=disabled[outa]"
    )
    _run_ffmpeg(
        [
            "ffmpeg",
            "-y",
            "-hide_banner",
            "-i",
            str(voice_plus_pulse),
            "-i",
            str(music_stem),
            "-filter_complex",
            filter_complex,
            "-map",
            "[outa]",
            "-t",
            f"{total_duration:.4f}",
            "-ar",
            str(SAMPLE_RATE),
            "-ac",
            "2",
            "-c:a",
            "pcm_s16le",
            str(mix_full),
        ]
    )

    shutil.copy2(voice_plus_pulse, mix_ig)

    readouts = {
        "voice_plus_pulse.wav": measure_volumedetect(voice_plus_pulse),
        "music_stem.wav": measure_volumedetect(music_stem),
        "mix_full.wav": measure_volumedetect(mix_full),
        "mix_ig_music.wav": measure_volumedetect(mix_ig),
    }

    print("\n[audio] === MANDATORY VOLUMEDETECT LOUDNESS VERIFICATION GATE ===")
    for name, vals in readouts.items():
        print(f"  {name:22s} -> mean_volume: {vals['mean_volume_db']:6.1f} dB | max_volume: {vals['max_volume_db']:5.1f} dB")

    music_mean = readouts["music_stem.wav"]["mean_volume_db"]
    assert -25.5 <= music_mean <= -19.0, (
        f"LOUDNESS GATE FAILED: music_stem.wav mean_volume ({music_mean:.1f} dB) "
        "is outside required [-25.5 dB, -19.0 dB] range!"
    )
    print(f"[audio] LOUDNESS GATE PASSED: music_stem.wav mean_volume = {music_mean:.1f} dB (within [-25.5, -19.0] dB)\n")
    return readouts


def build_audio(out_dir: Path) -> dict[str, Any]:
    out_dir.mkdir(parents=True, exist_ok=True)
    timeline_json = out_dir / "timeline.json"
    voice_plus_pulse = out_dir / "voice_plus_pulse.wav"
    music_stem = out_dir / "music_stem.wav"
    mix_full = out_dir / "mix_full.wav"
    mix_ig = out_dir / "mix_ig_music.wav"

    voice_files = resolve_voice_files()
    music_file = resolve_music_file()
    if music_file is not None:
        print(f"[audio] Using uploaded music track: {music_file.relative_to(REPO_ROOT)}")
    else:
        print("[audio] No custom music track uploaded; will synthesize Interstellar-style D-minor arpeggio + pad.")

    print(f"[whisper] Loading faster-whisper model '{WHISPER_MODEL_NAME}' (cpu, int8)...")
    model = WhisperModel(WHISPER_MODEL_NAME, device="cpu", compute_type="int8")

    # 1. Verify clip order 1 -> 2
    ordered_clips = verify_and_order_voice_clips(model, voice_files)

    # 2. Trim (-48 dB), loudness-match (-15 LUFS), stitch with 0.32s pause + 1.80s tail
    voice_master, part_durations = preprocess_and_stitch_voice(ordered_clips, out_dir)
    total_duration = _probe_duration(voice_master)
    print(f"[audio] Stitched voice_master.wav: {total_duration:.3f}s")

    # 3. Whisper word-level alignment + canonical reconciliation
    words, raw_whisper_words = transcribe_and_reconcile(model, voice_master, total_duration)
    cues = resolve_story_cues(words, total_duration)

    # 4. Synthesize subtle 58->34 Hz sub-pulse timed to exact first "three." reveal -> voice_plus_pulse.wav (-15 LUFS)
    sub_pulse_info = add_subtle_sub_pulse(voice_master, float(cues["cue_is_three"]), voice_plus_pulse)

    # 5. Prepare music stem (-22.5 LUFS)
    music_offset_sec = 0.0
    if music_file is not None:
        _, music_offset_sec = prepare_uploaded_music_stem(music_file, total_duration, music_stem)
        music_source_desc = str(music_file.relative_to(REPO_ROOT))
    else:
        synthesize_interstellar_fallback(total_duration, music_stem)
        music_source_desc = "synthesized:interstellar_arpeggio_d_minor_74bpm"

    # 6. Mix & enforce mandatory volumedetect loudness gate on all 4 stems
    volumedetect = mix_full_and_verify(voice_plus_pulse, music_stem, mix_full, mix_ig, total_duration)

    payload: dict[str, Any] = {
        "title": "The Escape Portal Trap — The POTD War",
        "voice_clips": [str(p.relative_to(REPO_ROOT)) for p in ordered_clips],
        "music_source": music_source_desc,
        "music_entry_offset_sec": round(music_offset_sec, 3),
        "whisper_model": WHISPER_MODEL_NAME,
        "pauses_sec": {
            "after_part_1": PAUSE_AFTER_PART1_SEC,
            "outro_tail": OUTRO_TAIL_SEC,
        },
        "part_durations": [round(d, 3) for d in part_durations],
        "total_duration": round(total_duration, 3),
        "sub_pulse": sub_pulse_info,
        "volumedetect": volumedetect,
        "cues": cues,
        "words": words,
        "raw_whisper_word_count": len(raw_whisper_words),
    }
    timeline_json.write_text(json.dumps(payload, indent=2), encoding="utf-8")

    print(f"[audio] Saved timeline & cues -> {timeline_json}")
    print(f"[audio] Story cues: {json.dumps(cues, indent=2)}")
    return payload


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Build 'The Escape Portal Trap' audio masters, sub-pulse & Whisper timeline."
    )
    parser.add_argument("--out-dir", type=Path, default=SCRIPT_DIR / "_build", help="Output build directory")
    args = parser.parse_args()
    build_audio(args.out_dir)


if __name__ == "__main__":
    main()
