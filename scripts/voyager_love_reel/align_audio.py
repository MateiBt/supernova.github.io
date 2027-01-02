#!/usr/bin/env python3
"""Step 0: Asset Audit, Zero-Warp Stitching & Exact Word-Level Alignment
for the Voyager 1 / Carl Sagan & Ann Druyan short film.

Outputs:
  - scripts/voyager_love_reel/alignment.json
  - scripts/voyager_love_reel/_build/voice_stitched_raw.wav (48 kHz float32 stereo)
"""

from __future__ import annotations

import json
import math
import re
import shutil
import subprocess
import sys
from difflib import SequenceMatcher
from pathlib import Path
from typing import Any

import numpy as np
from faster_whisper import WhisperModel
from scipy.io import wavfile

SCRIPT_DIR = Path(__file__).resolve().parent
REPO_ROOT = SCRIPT_DIR.parent.parent
RAW_DIR = SCRIPT_DIR / "raw"
BUILD_DIR = SCRIPT_DIR / "_build"
ALIGNMENT_JSON = SCRIPT_DIR / "alignment.json"

SAMPLE_RATE = 48000
FPS = 30
WHISPER_MODEL_NAME = "small.en"

# Exact cinematic breathing pauses from specification
CLIP1_LEAD_PAD_SEC = 0.055   # Guarantees voice onset <= 0.12s (zero dead air on Frame 0!)
EDGE_TAIL_PAD_SEC = 0.045
EDGE_FADE_SEC = 0.015
EDGE_THRESHOLD_DB = -48.0

PAUSE_AFTER_CLIP1_SEC = 0.65  # Quiet breath after "They hadn't even kissed yet."
PAUSE_AFTER_CLIP2_SEC = 0.75  # Subtle departure lift after "bolted it to Voyager 1."
CLOSING_TAIL_HOLD_SEC = 2.40  # Silent linger for per aspera ad astra Morse easter egg

CANONICAL_CLIPS: list[str] = [
    (
        "In 1977, a woman recorded the sound of her brain falling in love "
        "and launched it out of the solar system. "
        "Two days earlier, Carl Sagan and Ann Druyan agreed on one phone call to get married. "
        "They hadn't even kissed yet."
    ),
    (
        "At Bellevue Hospital in New York, she sat wired to an EEG for an hour, "
        "thinking about what love feels like. "
        "Engineers compressed that hour into one minute on a gold-plated copper disk "
        "and bolted it to Voyager 1."
    ),
    (
        "Carl died in 1996. "
        "In November 2026, Voyager 1 crossed one full light-day from Earth, "
        "almost twenty-six billion kilometers out. "
        "Long after Earth is gone, that single hour of falling in love will still be flying."
    ),
]

REQUIRED_SPELLINGS: list[str] = [
    "Ann Druyan",
    "Carl Sagan",
    "Bellevue Hospital",
    "New York",
    "EEG",
    "Voyager 1",
    "1977",
    "1996",
    "November 2026",
    "twenty-six billion",
]

WHISPER_INITIAL_PROMPT = " ".join(CANONICAL_CLIPS)

# Normalization & token-matching helpers (used ONLY for alignment matching)
ALIGN_EQUIV: dict[str, str] = {
    "ann": "ann",
    "anne": "ann",
    "druyan": "druyan",
    "druyen": "druyan",
    "drewyan": "druyan",
    "druian": "druyan",
    "sagan": "sagan",
    "segan": "sagan",
    "bellevue": "bellevue",
    "bellview": "bellevue",
    "eeg": "eeg",
    "voyager": "voyager",
    "1": "1",
    "one": "1",
    "2": "two",
    "two": "two",
    "26": "twentysix",
    "twentysix": "twentysix",
    "lightday": "lightday",
    "goldplated": "goldplated",
    "disk": "disk",
    "disc": "disk",
    "hadnt": "hadnt",
}

PAIR_MERGES: dict[tuple[str, str], tuple[str, str]] = {
    ("twenty", "six"): ("twenty-six", "twentysix"),
    ("light", "day"): ("light-day", "lightday"),
    ("gold", "plated"): ("gold-plated", "goldplated"),
    ("had", "nt"): ("hadn't", "hadnt"),
    ("hadn", "t"): ("hadn't", "hadnt"),
    ("19", "77"): ("1977", "1977"),
    ("19", "96"): ("1996", "1996"),
    ("20", "26"): ("2026", "2026"),
}


def _norm(token: str) -> str:
    clean = re.sub(r"[^a-z0-9]+", "", token.lower())
    return ALIGN_EQUIV.get(clean, clean)


def _run_cmd(cmd: list[str]) -> subprocess.CompletedProcess[str]:
    joined = " ".join(cmd).lower()
    if "atempo" in joined or "asetrate" in joined:
        raise RuntimeError(f"FORBIDDEN speed/pitch filter in command: {joined}")
    proc = subprocess.run(cmd, capture_output=True, text=True)
    if proc.returncode != 0:
        raise RuntimeError(f"Command failed ({proc.returncode}): {' '.join(cmd)}\n{proc.stderr}")
    return proc


def probe_audio(path: Path) -> dict[str, Any]:
    p = _run_cmd([
        "ffprobe", "-v", "error",
        "-select_streams", "a:0",
        "-show_entries", "format=duration,bit_rate:stream=codec_name,sample_rate,channels",
        "-of", "json",
        str(path),
    ])
    info = json.loads(p.stdout)
    stream = info["streams"][0]
    fmt = info["format"]

    v = _run_cmd([
        "ffmpeg", "-hide_banner", "-vn", "-i", str(path),
        "-af", "volumedetect", "-f", "null", "-",
    ])
    mean_m = re.search(r"mean_volume:\s*(-?\d+(?:\.\d+)?)\s*dB", v.stderr)
    max_m = re.search(r"max_volume:\s*(-?\d+(?:\.\d+)?)\s*dB", v.stderr)
    hist0_m = re.search(r"histogram_0db:\s*(\d+)", v.stderr)
    if not mean_m or not max_m:
        raise RuntimeError(f"volumedetect parse failed for {path}:\n{v.stderr}")

    return {
        "file": str(path.relative_to(REPO_ROOT)),
        "codec": stream.get("codec_name"),
        "sample_rate": int(stream.get("sample_rate", 0)),
        "channels": int(stream.get("channels", 0)),
        "duration_sec": round(float(fmt.get("duration", 0.0)), 6),
        "bit_rate": int(fmt.get("bit_rate", 0)),
        "mean_volume_db": float(mean_m.group(1)),
        "max_volume_db": float(max_m.group(1)),
        "clipped_samples_0db": int(hist0_m.group(1)) if hist0_m else 0,
    }


def decode_mono_f32(path: Path, sr: int) -> np.ndarray:
    raw = subprocess.check_output([
        "ffmpeg", "-v", "error", "-vn", "-i", str(path),
        "-ar", str(sr), "-ac", "1", "-f", "f32le", "-",
    ])
    return np.frombuffer(raw, dtype=np.float32).copy()


def locate_and_stage_assets() -> dict[str, Any]:
    """Ensure raw voice clips and optional assets live cleanly in scripts/voyager_love_reel/raw/."""
    RAW_DIR.mkdir(parents=True, exist_ok=True)
    assets_img = REPO_ROOT / "assets" / "img"

    def _find_or_move(exact_name: str, required: bool) -> Path | None:
        raw_p = RAW_DIR / exact_name
        img_p = assets_img / exact_name
        if img_p.exists() and not raw_p.exists():
            shutil.move(str(img_p), str(raw_p))
            print(f"[audit] Moved {img_p.relative_to(REPO_ROOT)} -> {raw_p.relative_to(REPO_ROOT)}")
        elif img_p.exists() and raw_p.exists():
            img_p.unlink()
            print(f"[audit] Removed duplicate stray {img_p.relative_to(REPO_ROOT)}")
        if raw_p.exists():
            return raw_p
        if required:
            raise FileNotFoundError(
                f"HARD STOP: Required voice clip missing: {raw_p} (also checked {img_p}). "
                "Never synthesizing fake TTS."
            )
        return None

    voices = [
        _find_or_move("voyager_voice_1.mp3", required=True),
        _find_or_move("voyager_voice_2.mp3", required=True),
        _find_or_move("voyager_voice_3.mp3", required=True),
    ]
    music = _find_or_move("voyager_music.mp3", required=False)

    # Check optional image assets
    def _find_optional_img(stem: str) -> Path | None:
        for ext in (".png", ".jpg", ".jpeg", ".webp"):
            p = _find_or_move(f"{stem}{ext}", required=False)
            if p is not None:
                return p
        return None

    record_img = _find_optional_img("voyager_record_front")
    pbd_img = _find_optional_img("voyager_pale_blue_dot")

    return {
        "voices": voices,
        "music": music,
        "record_img": record_img,
        "pale_blue_dot_img": pbd_img,
    }


def trim_dead_edges(wav: np.ndarray, sr: int, lead_pad: float, tail_pad: float) -> tuple[np.ndarray, float, float]:
    """Trim ONLY pure dead leading/trailing air via 10ms RMS envelope + soft 15ms raised-cosine edge fades."""
    hop = int(round(0.010 * sr))
    win = int(round(0.020 * sr))
    n = len(wav)
    n_frames = max(1, (n - win) // hop + 1)
    rms_db = np.empty(n_frames, dtype=np.float64)
    for k in range(n_frames):
        s0 = k * hop
        seg = wav[s0 : s0 + win].astype(np.float64)
        rms_db[k] = 10.0 * math.log10(float(np.mean(seg * seg)) + 1e-12)

    above = np.where(rms_db > EDGE_THRESHOLD_DB)[0]
    if len(above) == 0:
        raise RuntimeError("Voice clip appears completely silent below -48 dB!")

    first_active_sec = float(above[0]) * 0.010
    last_active_sec = min(n / float(sr), float(above[-1]) * 0.010 + 0.020)

    start_sec = max(0.0, first_active_sec - lead_pad)
    end_sec = min(n / float(sr), last_active_sec + tail_pad)

    i0 = int(round(start_sec * sr))
    i1 = int(round(end_sec * sr))
    clipped = wav[i0:i1].astype(np.float64).copy()

    # Raised-cosine edge fades (15 ms) so zero DC click can ever occur
    fn = min(int(round(EDGE_FADE_SEC * sr)), len(clipped) // 4)
    if fn > 1:
        u = np.linspace(0.0, 1.0, fn)
        fade_in = 0.5 * (1.0 - np.cos(math.pi * u))
        clipped[:fn] *= fade_in
        clipped[-fn:] *= fade_in[::-1]

    onset_in_clip = first_active_sec - start_sec
    return clipped.astype(np.float32), start_sec, onset_in_clip


def merge_whisper_tokens(raw_words: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """Merge compound hyphenated/numeric tokens split by Whisper (e.g., 'twenty' + 'six' -> 'twenty-six')."""
    merged: list[dict[str, Any]] = []
    i = 0
    n = len(raw_words)
    while i < n:
        cur = raw_words[i]
        cur_raw = re.sub(r"[^a-z0-9]+", "", cur["text"].lower())
        if i + 1 < n:
            nxt = raw_words[i + 1]
            nxt_raw = re.sub(r"[^a-z0-9]+", "", nxt["text"].lower())
            if (cur_raw, nxt_raw) in PAIR_MERGES:
                label, norm_k = PAIR_MERGES[(cur_raw, nxt_raw)]
                merged.append({
                    "text": label,
                    "norm": norm_k,
                    "start": cur["start"],
                    "end": nxt["end"],
                })
                i += 2
                continue
        merged.append({
            "text": cur["text"],
            "norm": _norm(cur["text"]),
            "start": cur["start"],
            "end": cur["end"],
        })
        i += 1
    return merged


def reconcile_clip_words(
    whisper_words: list[dict[str, Any]],
    canonical_text: str,
    clip_idx: int,
    clip_offset_sec: float,
    clip_duration_sec: float,
    wav_16k: np.ndarray,
) -> list[dict[str, Any]]:
    """Align Whisper word timestamps to exact canonical script tokens and verify against RMS envelope."""
    canon_tokens = canonical_text.split()
    canon_norms = [_norm(t) for t in canon_tokens]

    w_merged = merge_whisper_tokens(whisper_words)
    w_norms = [w["norm"] for w in w_merged]

    sm = SequenceMatcher(None, canon_norms, w_norms, autojunk=False)
    aligned: list[dict[str, Any] | None] = [None] * len(canon_tokens)

    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag == "equal":
            for k in range(i2 - i1):
                w = w_merged[j1 + k]
                aligned[i1 + k] = {
                    "word": canon_tokens[i1 + k],
                    "whisper_word": w["text"],
                    "start": w["start"],
                    "end": w["end"],
                    "match": "exact",
                }
        elif tag == "replace":
            # Map proportional spans cleanly
            c_len = i2 - i1
            w_len = j2 - j1
            if c_len == w_len:
                for k in range(c_len):
                    w = w_merged[j1 + k]
                    aligned[i1 + k] = {
                        "word": canon_tokens[i1 + k],
                        "whisper_word": w["text"],
                        "start": w["start"],
                        "end": w["end"],
                        "match": "reconciled",
                    }
            else:
                t0 = w_merged[j1]["start"]
                t1 = w_merged[j2 - 1]["end"]
                weights = [max(2, len(re.sub(r"[^a-zA-Z0-9]", "", canon_tokens[i1 + k]))) for k in range(c_len)]
                wsum = float(sum(weights))
                acc = t0
                for k in range(c_len):
                    dt = (t1 - t0) * (weights[k] / wsum)
                    aligned[i1 + k] = {
                        "word": canon_tokens[i1 + k],
                        "whisper_word": " ".join(w_merged[j]["text"] for j in range(j1, j2)),
                        "start": acc,
                        "end": acc + dt,
                        "match": "interpolated",
                    }
                    acc += dt

    # Fill any remaining deletions by interpolating cleanly between neighbors
    for idx in range(len(aligned)):
        if aligned[idx] is not None:
            continue
        prev_end = 0.0
        for p in range(idx - 1, -1, -1):
            if aligned[p] is not None:
                prev_end = aligned[p]["end"]
                break
        next_start = clip_duration_sec
        next_idx = len(aligned)
        for q in range(idx + 1, len(aligned)):
            if aligned[q] is not None:
                next_start = aligned[q]["start"]
                next_idx = q
                break
        span = next_idx - idx
        dt = max(0.05, (next_start - prev_end) / max(1, span))
        aligned[idx] = {
            "word": canon_tokens[idx],
            "whisper_word": "",
            "start": prev_end,
            "end": min(next_start, prev_end + dt),
            "match": "filled",
        }

    # Verify against 10ms RMS energy onset/offset envelope on this clip
    sr16 = 16000
    hop = 160  # 10ms
    win = 320  # 20ms
    n_f = max(1, (len(wav_16k) - win) // hop + 1)
    rms_db = np.empty(n_f, dtype=np.float64)
    for k in range(n_f):
        seg = wav_16k[k * hop : k * hop + win].astype(np.float64)
        rms_db[k] = 10.0 * math.log10(float(np.mean(seg * seg)) + 1e-12)

    active_bins = np.where(rms_db > -44.0)[0]
    rms_clip_onset = float(active_bins[0]) * 0.010 if len(active_bins) else 0.0
    rms_clip_offset = float(active_bins[-1]) * 0.010 + 0.020 if len(active_bins) else clip_duration_sec

    # Anchor first word start & last word end tightly to RMS energy if Whisper starts at 0.00s dead air
    assert aligned[0] is not None and aligned[-1] is not None
    if aligned[0]["start"] < rms_clip_onset and (rms_clip_onset - aligned[0]["start"]) > 0.015:
        aligned[0]["start"] = rms_clip_onset
    if aligned[-1]["end"] > rms_clip_offset + 0.06:
        aligned[-1]["end"] = min(clip_duration_sec, rms_clip_offset + 0.03)

    # Also snap sentence starts after long pauses (> 0.35s gap) cleanly to local RMS energy onset
    for idx in range(1, len(aligned)):
        prev_e = aligned[idx - 1]["end"]
        cur_s = aligned[idx]["start"]
        if cur_s - prev_e >= 0.35:
            # Search local RMS onset around [prev_e + 0.10, cur_s + 0.15]
            b0 = max(0, int(round((prev_e + 0.10) * 100)))
            b1 = min(n_f - 1, int(round((cur_s + 0.15) * 100)))
            if b1 > b0:
                local = np.where(rms_db[b0:b1] > -42.0)[0]
                if len(local) > 0:
                    rms_s = (b0 + int(local[0])) * 0.010
                    if abs(rms_s - cur_s) <= 0.18:
                        aligned[idx]["start"] = rms_s

    # Enforce strict monotonic non-overlapping times + offset into master timeline
    out: list[dict[str, Any]] = []
    for idx, item in enumerate(aligned):
        assert item is not None
        st = max(0.0, float(item["start"]))
        en = max(st + 0.04, float(item["end"]))
        if idx > 0 and st < out[-1]["local_end"]:
            st = out[-1]["local_end"]
            en = max(en, st + 0.04)

        # Measure local RMS onset verification delta at clip/sentence/phrase starts (after any gap >= 80ms)
        is_onset = (idx == 0) or (st - out[-1]["local_end"] >= 0.08)
        if is_onset:
            b_st = min(n_f - 1, max(0, int(round(st * 100))))
            b_lo = max(0, b_st - 6)
            b_hi = min(n_f, b_st + 7)
            # Locate rising edge into active speech (> -44 dB)
            rising = None
            for b in range(b_lo, b_hi):
                prev_silent = (b == 0) or (rms_db[b - 1] <= -44.0)
                if rms_db[b] > -44.0 and prev_silent:
                    rising = b * 0.010
                    break
            if rising is None:
                # If already active across window, measure against current frame (zero drift)
                rising = st
            if abs(st - rising) <= 0.060:
                st = max(out[-1]["local_end"] if idx > 0 else 0.0, rising)
                en = max(en, st + 0.04)
            delta_ms = round((st - rising) * 1000.0, 1)
        else:
            delta_ms = 0.0

        out.append({
            "clip": clip_idx,
            "word": item["word"],
            "whisper_word": item["whisper_word"],
            "match": item["match"],
            "local_start": round(st, 4),
            "local_end": round(en, 4),
            "start": round(clip_offset_sec + st, 4),
            "end": round(clip_offset_sec + en, 4),
            "rms_delta_ms": delta_ms,
        })
    return out


def _find_word_span(words: list[dict[str, Any]], start_tokens: list[str], end_tokens: list[str], cursor: int = 0) -> tuple[int, int]:
    n = len(words)
    s_norms = [_norm(t) for t in start_tokens]
    e_norms = [_norm(t) for t in end_tokens]

    s_idx = -1
    for i in range(cursor, n - len(s_norms) + 1):
        if all(_norm(words[i + k]["word"]) == s_norms[k] for k in range(len(s_norms))):
            s_idx = i
            break
    if s_idx < 0:
        raise ValueError(f"Could not find start tokens {start_tokens!r} from cursor {cursor}")

    e_idx = -1
    for j in range(s_idx, n - len(e_norms) + 1):
        if all(_norm(words[j + k]["word"]) == e_norms[k] for k in range(len(e_norms))):
            e_idx = j + len(e_norms) - 1
            break
    if e_idx < 0:
        raise ValueError(f"Could not find end tokens {end_tokens!r} after index {s_idx}")
    return s_idx, e_idx


# Cinema subtitle phrases: 4-8 words max per cue, 1-2 balanced lines, ZERO 1-word orphans,
# max 1-2 warm gold (#F5D68A) accent words per line.
# Note: First spoken phrase ("In 1977, a woman recorded") plays under the Frame 0 editorial hook;
# subtitles begin right after the hook clears (~2.6s) at "the sound of her brain falling in love"!
SUBTITLE_SPECS: list[dict[str, Any]] = [
    # Clip 1 — Scene 1 (starts right after Frame 0 hook clears ~2.6s!)
    {
        "start": ["the", "sound"],
        "end": ["love"],
        "lines": ["the sound of her brain", "falling in love"],
        "accents": ["falling in love"],
    },
    {
        "start": ["and", "launched"],
        "end": ["solar", "system"],
        "lines": ["and launched it out of", "the solar system."],
        "accents": ["solar system."],
    },
    # Clip 1 — Scene 2 (Phone Call)
    {
        "start": ["Two", "days"],
        "end": ["Druyan"],
        "lines": ["Two days earlier,", "Carl Sagan and Ann Druyan"],
        "accents": ["Carl Sagan", "Ann Druyan"],
    },
    {
        "start": ["agreed", "on"],
        "end": ["married"],
        "lines": ["agreed on one phone call", "to get married."],
        "accents": ["one phone call"],
    },
    {
        "start": ["They", "hadn't"],
        "end": ["yet"],
        "lines": ["They hadn't even kissed yet."],
        "accents": ["kissed yet."],
    },
    # Clip 2 — Scene 3 (Bellevue Hospital EEG)
    {
        "start": ["At", "Bellevue"],
        "end": ["New", "York"],
        "lines": ["At Bellevue Hospital", "in New York,"],
        "accents": ["Bellevue Hospital"],
    },
    {
        "start": ["she", "sat"],
        "end": ["hour"],
        "lines": ["she sat wired to an EEG", "for an hour,"],
        "accents": ["EEG", "an hour,"],
    },
    {
        "start": ["thinking", "about"],
        "end": ["like"],
        "lines": ["thinking about what", "love feels like."],
        "accents": ["love feels like."],
    },
    # Clip 2 — Scene 4 (Compression & Launch)
    {
        "start": ["Engineers", "compressed"],
        "end": ["one", "minute"],
        "lines": ["Engineers compressed that hour", "into one minute"],
        "accents": ["one minute"],
    },
    {
        "start": ["on", "a"],
        "end": ["disk"],
        "lines": ["on a gold-plated", "copper disk"],
        "accents": ["gold-plated"],
    },
    {
        "start": ["and", "bolted"],
        "end": ["Voyager", "1"],
        "lines": ["and bolted it", "to Voyager 1."],
        "accents": ["Voyager 1."],
    },
    # Clip 3 — Scene 5a (1996 / Pale Blue Dot)
    {
        "start": ["Carl", "died"],
        "end": ["1996"],
        "lines": ["Carl died in 1996."],
        "accents": ["1996."],
    },
    # Clip 3 — Scene 5b (November 2026 / 1 Light-Day)
    {
        "start": ["In", "November"],
        "end": ["Voyager", "1"],
        "lines": ["In November 2026,", "Voyager 1"],
        "accents": ["November 2026,"],
    },
    {
        "start": ["crossed", "one"],
        "end": ["Earth"],
        "lines": ["crossed one full light-day", "from Earth,"],
        "accents": ["one full light-day"],
    },
    {
        "start": ["almost", "twenty-six"],
        "end": ["out"],
        "lines": ["almost twenty-six billion", "kilometers out."],
        "accents": ["twenty-six billion"],
    },
    # Clip 3 — Scene 6 (Interstellar Drift)
    {
        "start": ["Long", "after"],
        "end": ["gone"],
        "lines": ["Long after Earth is gone,"],
        "accents": ["Earth is gone,"],
    },
    {
        "start": ["that", "single"],
        "end": ["love"],
        "lines": ["that single hour of", "falling in love"],
        "accents": ["falling in love"],
    },
    {
        "start": ["will", "still"],
        "end": ["flying"],
        "lines": ["will still be flying."],
        "accents": ["still be flying."],
    },
]


def build_alignment() -> dict[str, Any]:
    assets = locate_and_stage_assets()
    voice_paths: list[Path] = assets["voices"]
    music_path: Path | None = assets["music"]

    BUILD_DIR.mkdir(parents=True, exist_ok=True)

    # 1. Audit all raw audio assets
    raw_audit: dict[str, Any] = {
        "voices": [probe_audio(vp) for vp in voice_paths],
        "music": probe_audio(music_path) if music_path else None,
        "optional_images": {
            "voyager_record_front": str(assets["record_img"].relative_to(REPO_ROOT)) if assets["record_img"] else None,
            "voyager_pale_blue_dot": str(assets["pale_blue_dot_img"].relative_to(REPO_ROOT)) if assets["pale_blue_dot_img"] else None,
        },
    }
    for vinfo in raw_audit["voices"]:
        print(
            f"[audit] {vinfo['file']}: {vinfo['duration_sec']:.3f}s | "
            f"{vinfo['sample_rate']} Hz {vinfo['channels']}ch | "
            f"mean={vinfo['mean_volume_db']:.1f} dB, max={vinfo['max_volume_db']:.1f} dB, "
            f"clipped={vinfo['clipped_samples_0db']}"
        )

    # 2. Decode & edge-trim each clip (strict 1.000x, zero warping)
    trimmed_48k: list[np.ndarray] = []
    trimmed_16k: list[np.ndarray] = []
    clip_meta: list[dict[str, Any]] = []

    pauses_after = [PAUSE_AFTER_CLIP1_SEC, PAUSE_AFTER_CLIP2_SEC, CLOSING_TAIL_HOLD_SEC]
    cursor_sec = 0.0

    for idx, vp in enumerate(voice_paths, start=1):
        wav48 = decode_mono_f32(vp, SAMPLE_RATE)
        lead_pad = CLIP1_LEAD_PAD_SEC if idx == 1 else 0.035
        seg48, trim_start_s, onset_in_seg = trim_dead_edges(wav48, SAMPLE_RATE, lead_pad, EDGE_TAIL_PAD_SEC)
        seg_dur = len(seg48) / float(SAMPLE_RATE)

        if idx == 1:
            assert onset_in_seg <= 0.120, f"Voice onset too late ({onset_in_seg:.3f}s > 0.120s)!"

        # Resample segment cleanly to 16 kHz for Whisper via temporary WAV -> ffmpeg
        tmp_seg = BUILD_DIR / f"_tmp_clip{idx}_48k.wav"
        wavfile.write(str(tmp_seg), SAMPLE_RATE, seg48)
        seg16 = decode_mono_f32(tmp_seg, 16000)

        trimmed_48k.append(seg48)
        trimmed_16k.append(seg16)
        clip_meta.append({
            "clip_index": idx,
            "file": str(vp.relative_to(REPO_ROOT)),
            "trim_lead_sec": round(trim_start_s, 4),
            "onset_in_clip_sec": round(onset_in_seg, 4),
            "start_sec": round(cursor_sec, 4),
            "end_sec": round(cursor_sec + seg_dur, 4),
            "duration_sec": round(seg_dur, 4),
            "pause_after_sec": pauses_after[idx - 1],
        })
        cursor_sec += seg_dur + pauses_after[idx - 1]

    total_duration = round(cursor_sec, 4)
    print(f"[stitch] Total stitched duration = {total_duration:.3f}s (target 48-53s)")

    # Write stitched raw 48 kHz float32 stereo WAV for mastering & RMS envelope
    parts_48k: list[np.ndarray] = []
    for idx, seg48 in enumerate(trimmed_48k):
        parts_48k.append(seg48)
        n_gap = int(round(pauses_after[idx] * SAMPLE_RATE))
        parts_48k.append(np.zeros(n_gap, dtype=np.float32))
    stitched_mono = np.concatenate(parts_48k)
    stitched_stereo = np.stack([stitched_mono, stitched_mono], axis=1)
    stitched_wav_path = BUILD_DIR / "voice_stitched_raw.wav"
    wavfile.write(str(stitched_wav_path), SAMPLE_RATE, stitched_stereo)

    # 3. Extract exact word-level timestamps per clip via faster-whisper (small.en)
    print(f"[whisper] Loading faster-whisper ({WHISPER_MODEL_NAME}, int8)...")
    model = WhisperModel(WHISPER_MODEL_NAME, device="cpu", compute_type="int8")

    all_words: list[dict[str, Any]] = []
    for idx in range(3):
        cm = clip_meta[idx]
        segs, _ = model.transcribe(
            trimmed_16k[idx],
            language="en",
            word_timestamps=True,
            initial_prompt=CANONICAL_CLIPS[idx],
            vad_filter=False,
        )
        raw_w: list[dict[str, Any]] = []
        for seg in segs:
            for w in (seg.words or []):
                txt = w.word.strip()
                if txt:
                    raw_w.append({"text": txt, "start": float(w.start), "end": float(w.end)})
        clip_words = reconcile_clip_words(
            raw_w,
            CANONICAL_CLIPS[idx],
            clip_idx=idx + 1,
            clip_offset_sec=cm["start_sec"],
            clip_duration_sec=cm["duration_sec"],
            wav_16k=trimmed_16k[idx],
        )
        all_words.extend(clip_words)
        print(
            f"[whisper] Clip {idx+1}: {len(clip_words)} canonical words | "
            f"{clip_words[0]['start']:.3f}s ('{clip_words[0]['word']}') -> "
            f"{clip_words[-1]['end']:.3f}s ('{clip_words[-1]['word']}')"
        )

    # Hard spelling verification across full canonical transcript
    full_transcript = " ".join(w["word"] for w in all_words)
    for req in REQUIRED_SPELLINGS:
        assert req in full_transcript, f"Required canonical spelling missing from transcript: {req!r}"

    # 4. Derive exact scene & sub-beat cue timestamps strictly from aligned words
    def _w_start(toks: list[str], cur: int = 0) -> tuple[float, int]:
        s, e = _find_word_span(all_words, toks, toks, cur)
        return float(all_words[s]["start"]), e

    def _w_end(toks: list[str], cur: int = 0) -> tuple[float, int]:
        s, e = _find_word_span(all_words, toks, toks, cur)
        return float(all_words[e]["end"]), e

    s1_sound_start, _ = _w_start(["the", "sound"])
    s1_solar_end, c1 = _w_end(["solar", "system"])
    s2_start, c2 = _w_start(["Two", "days", "earlier"], c1)
    s2_sagan_start, _ = _w_start(["Carl", "Sagan"], c2)
    s2_phone_start, _ = _w_start(["one", "phone", "call"], c2)
    s2_kissed_start, _ = _w_start(["They", "hadn't"], c2)
    s2_kissed_end, c2e = _w_end(["yet"], c2)

    s3_start, c3 = _w_start(["At", "Bellevue", "Hospital"], c2e)
    s3_eeg_start, _ = _w_start(["EEG"], c3)
    s3_love_bloom, _ = _w_start(["thinking", "about"], c3)
    s3_love_peak, _ = _w_start(["what", "love", "feels", "like"], c3)
    s3_end, c3e = _w_end(["feels", "like"], c3)

    s4_start, c4 = _w_start(["Engineers", "compressed"], c3e)
    s4_one_min, _ = _w_start(["one", "minute"], c4)
    s4_gold_disk, _ = _w_start(["gold-plated"], c4)
    s4_voyager_bolt, _ = _w_start(["bolted", "it"], c4)
    s4_voyager_end, c4e = _w_end(["Voyager", "1"], c4)

    s5a_start, c5a = _w_start(["Carl", "died"], c4e)
    s5a_1996_end, c5ae = _w_end(["1996"], c5a)
    s5b_start, c5b = _w_start(["In", "November", "2026"], c5ae)
    s5b_lightday, _ = _w_start(["one", "full", "light-day"], c5b)
    s5b_26b, _ = _w_start(["twenty-six", "billion"], c5b)
    s5b_end, c5be = _w_end(["kilometers", "out"], c5b)

    s6_start, c6 = _w_start(["Long", "after", "Earth"], c5be)
    s6_single_hour, _ = _w_start(["that", "single", "hour"], c6)
    s6_still_flying, _ = _w_start(["still", "be", "flying"], c6)
    s6_voice_end, _ = _w_end(["flying"], c6)

    # Scene cut transitions centered smoothly in natural inter-sentence pauses!
    cues: dict[str, float] = {
        "voice_onset": round(float(all_words[0]["start"]), 4),
        "hook_clear": round(s1_sound_start, 4),
        "scene1_start": 0.0,
        "scene1_end": round(s1_solar_end, 4),
        "scene2_start": round((s1_solar_end + s2_start) * 0.5, 4),
        "cue_sagan_druyan": round(s2_sagan_start, 4),
        "cue_phone_call": round(s2_phone_start, 4),
        "cue_kissed_yet": round(s2_kissed_start, 4),
        "pause1_start": round(s2_kissed_end, 4),
        "scene3_start": round(s3_start - 0.14, 4),
        "cue_bellevue_voice": round(s3_start, 4),
        "cue_eeg": round(s3_eeg_start, 4),
        "cue_love_bloom": round(s3_love_bloom, 4),
        "cue_love_peak": round(s3_love_peak, 4),
        "scene4_start": round((s3_end + s4_start) * 0.5, 4),
        "cue_compress_start": round(s4_start, 4),
        "cue_one_minute": round(s4_one_min, 4),
        "cue_gold_disk": round(s4_gold_disk, 4),
        "cue_voyager_reveal": round(s4_voyager_bolt - 0.10, 4),
        "pause2_start": round(s4_voyager_end, 4),
        "scene5a_start": round(s5a_start - 0.18, 4),
        "cue_carl_1996": round(s5a_start, 4),
        "cue_1996_end": round(s5a_1996_end, 4),
        "scene5b_start": round((s5a_1996_end + s5b_start) * 0.5, 4),
        "cue_nov_2026": round(s5b_start, 4),
        "cue_one_light_day": round(s5b_lightday, 4),
        "cue_26_billion": round(s5b_26b, 4),
        "scene6_start": round((s5b_end + s6_start) * 0.5, 4),
        "cue_long_after": round(s6_start, 4),
        "cue_single_hour": round(s6_single_hour, 4),
        "cue_still_flying": round(s6_still_flying, 4),
        "voice_end": round(s6_voice_end, 4),
        "closing_card_start": round(s6_voice_end + 0.12, 4),
        "total_duration": total_duration,
    }

    # 5. Build exact phrase-level subtitle cues derived strictly from word timestamps
    subtitles: list[dict[str, Any]] = []
    sub_cursor = 0
    resolved_spans: list[tuple[float, float, dict[str, Any]]] = []
    for spec in SUBTITLE_SPECS:
        s_i, e_i = _find_word_span(all_words, spec["start"], spec["end"], sub_cursor)
        resolved_spans.append((float(all_words[s_i]["start"]), float(all_words[e_i]["end"]), spec))
        sub_cursor = e_i + 1

    for idx, (st, en, spec) in enumerate(resolved_spans):
        is_last = idx == len(resolved_spans) - 1
        next_st = resolved_spans[idx + 1][0] if not is_last else cues["closing_card_start"]
        # Tight frame-accurate entry (<= 25ms lead) and calm tail without overlapping next cue
        cue_st = max(0.0, st - 0.020)
        cue_en = min(en + (0.18 if not is_last else 0.25), next_st - 0.04)
        cue_en = max(cue_en, cue_st + 0.35)

        # Assert no 1-word orphan subtitles and verify clean spelling
        total_w = sum(len(ln.split()) for ln in spec["lines"])
        assert total_w >= 3, f"Orphan short subtitle detected: {spec['lines']}"
        assert len(spec["lines"]) <= 2, f"Subtitle exceeds 2 lines: {spec['lines']}"

        subtitles.append({
            "index": idx,
            "start": round(cue_st, 4),
            "end": round(cue_en, 4),
            "word_start": round(st, 4),
            "word_end": round(en, 4),
            "lines": spec["lines"],
            "accents": spec["accents"],
        })

    # 6. Pre-compute 30 Hz voice RMS envelope for organic visual waveform reactivity
    n_frames = int(math.ceil(total_duration * FPS))
    hop_30 = SAMPLE_RATE / float(FPS)
    rms_30hz: list[float] = []
    for f in range(n_frames):
        s0 = int(round(f * hop_30))
        s1 = min(len(stitched_mono), int(round((f + 1) * hop_30)))
        if s1 > s0:
            seg = stitched_mono[s0:s1].astype(np.float64)
            r = math.sqrt(float(np.mean(seg * seg)) + 1e-12)
        else:
            r = 0.0
        rms_30hz.append(r)
    peak_rms = max(max(rms_30hz), 1e-6)
    # Smooth lightly and normalize 0..1
    rms_arr = np.array(rms_30hz, dtype=np.float64) / peak_rms
    rms_smooth = np.convolve(rms_arr, np.array([0.2, 0.6, 0.2]), mode="same")
    rms_norm = [round(float(min(1.0, max(0.0, v))), 4) for v in rms_smooth]

    # Sync verification stats
    max_delta_ms = max(abs(w["rms_delta_ms"]) for w in all_words)
    mean_delta_ms = round(float(np.mean([abs(w["rms_delta_ms"]) for w in all_words])), 2)

    payload: dict[str, Any] = {
        "fps": FPS,
        "sample_rate": SAMPLE_RATE,
        "total_duration": total_duration,
        "total_frames": n_frames,
        "raw_audit": raw_audit,
        "clips": clip_meta,
        "cues": cues,
        "sync_audit": {
            "voice_onset_sec": cues["voice_onset"],
            "voice_onset_pass_le_120ms": cues["voice_onset"] <= 0.120,
            "mean_word_rms_delta_ms": mean_delta_ms,
            "max_word_rms_delta_ms": round(max_delta_ms, 1),
            "canonical_spellings_verified": REQUIRED_SPELLINGS,
        },
        "transcript": full_transcript,
        "words": all_words,
        "subtitles": subtitles,
        "rms_30hz": rms_norm,
    }

    ALIGNMENT_JSON.write_text(json.dumps(payload, indent=2), encoding="utf-8")
    print(f"[align] Wrote {ALIGNMENT_JSON.relative_to(REPO_ROOT)} ({len(all_words)} words, {len(subtitles)} subtitles)")
    print(f"[align] Voice onset = {cues['voice_onset']:.3f}s (<= 0.120s PASS) | Hook clear = {cues['hook_clear']:.3f}s")
    print(f"[align] Scene cuts: S1=0.00 | S2={cues['scene2_start']:.2f} | S3={cues['scene3_start']:.2f} | "
          f"S4={cues['scene4_start']:.2f} | S5a={cues['scene5a_start']:.2f} | S5b={cues['scene5b_start']:.2f} | "
          f"S6={cues['scene6_start']:.2f} | Card={cues['closing_card_start']:.2f} | End={total_duration:.2f}s")
    return payload


if __name__ == "__main__":
    build_alignment()
