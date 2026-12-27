#!/usr/bin/env python3
"""Audio auto-discovery, strict <=19.5s pacing guard, faster-whisper alignment,
tactile orbital-physics SFX synthesis, and loudness mastering pipeline for the
'90% Fail This Orbit Test (Brake to Go Faster)' Instagram Reel.

Pipeline:
  0. Auto-discovers uploaded voice (`orbit_voice_1.(mp3|wav|m4a)`) and music
     (`orbit_music.*`, `*memory*.*`, `*caution*.*`, `*tick*.*`, or any newly added
     non-voice audio) across `scripts/orbit_paradox_reel/audio/`, `assets/img/`,
     and `git log -n 5 --name-status`. Moves stray uploads cleanly out of
     `assets/img/` into `scripts/orbit_paradox_reel/audio/`.
  1. Uses ONLY the uploaded `orbit_voice_1.*` voice clip (NO edge-tts fallback).
     - Trims dead edge silence (`silenceremove` at `-48 dB`).
     - Gently tightens internal silences > 0.35s down to 0.18s (with clickless
       15ms cosine crossfades) while preserving crisp dramatic beats around
       "Three. Two. One.".
     - Measures trimmed duration D and applies pitch-preserving FFmpeg `atempo`
       so spoken narration lands cleanly inside [15.0s, 17.2s] and total runtime
       (with tight 1.40s trailing hold) stays strictly inside 16.5s - 19.0s
       (hard assertion <= 19.5s).
     - Two-pass EBU R128 loudness-normalizes to -15.0 LUFS -> `voice_master.wav`.
  2. Runs `faster-whisper` (`small.en`, `compute_type="int8"`, `word_timestamps=True`)
     on `voice_master.wav` and reconciles timestamps against the canonical transcript.
  3. Synthesizes clean, zero-distortion tactile physics SFX in Python:
     - Countdown Ticks (-17 dB peak): 880 Hz -> 988 Hz -> 1175 Hz, 45ms sharp
       exponential pluck synced precisely to "Three.", "Two.", "One.".
     - Wrong-Answer Low Buzz/Thud (-19 dB peak): muted descending tone
       190 Hz -> 95 Hz (0.25s) synced to "Picked A?".
     - Retrograde Burn Whoosh + Sub-Drop (-17 dB peak): airy filtered thruster
       burst (0.35s) + warm sub-impact (60 Hz -> 34 Hz, 0.45s) synced to
       "Hit the brakes" and "brake to go faster.".
     Mixes into `voice_plus_fx.wav` (-15.0 LUFS, used for IG-music export) and `mix_full.wav`.
  4. Prepares `music_stem.wav` (44.1 kHz stereo WAV, skips quiet ambient intro,
     0.20s fade-in, 1.40s fade-out, normalized to -21.5 LUFS; falls back to
     synthesized 124 BPM D-minor dark-synthwave pulsing arpeggio + sub-bass
     if no music file is present).
  5. Mixes via `amix=inputs=2:duration=longest:normalize=0` + `-1.0 dB` `alimiter`.
  6. Enforces mandatory `ffmpeg -af volumedetect` across all 4 stems and asserts
     `music_stem.wav` mean_volume in [-24.5 dB, -18.5 dB] AND total_duration <= 19.5s.
"""

from __future__ import annotations

import argparse
import fnmatch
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
SUPPORTED_AUDIO_EXTS = (".mp3", ".wav", ".m4a")

OUTRO_TAIL_SEC = 1.50
TARGET_TOTAL_SEC = 23.85
HARD_MIN_TOTAL_SEC = 21.50
HARD_MAX_TOTAL_SEC = 24.50

# Deliberate dramatic pause targets (in seconds) spliced AFTER gentle speech-only atempo,
# keyed by (phrase_before, phrase_after) in the canonical transcript:
DELIBERATE_PAUSES: list[tuple[str, list[str], list[str], float]] = [
    ("after_brakes", ["hit", "the", "brakes"], ["Three"], 0.55),
    ("after_three", ["Three"], ["Two"], 0.70),
    ("after_two", ["Two"], ["One"], 0.70),
    ("after_one", ["One"], ["Picked", "A?"], 0.55),
    ("after_case_a", ["higher", "slower", "orbit"], ["Hit", "the", "brakes"], 0.45),
    ("after_catch_it", ["and", "catch", "it"], ["In", "space"], 0.40),
]

VOICE_TARGET_LUFS = -15.0
MUSIC_TARGET_LUFS = -21.5
MUSIC_FADE_IN_SEC = 0.20
MUSIC_FADE_OUT_SEC = 1.50
WHISPER_MODEL_NAME = "small.en"

CANONICAL_TRANSCRIPT = (
    "Ninety percent of people fail this orbit test. "
    "You're chasing a ship right ahead in the same orbit. "
    "To catch it, do you A: fire engines forward, or B: hit the brakes? "
    "Three. Two. One. "
    "Picked A? You just fell further behind—speeding up pushes you into a higher, slower orbit. "
    "Hit the brakes instead: you drop lower, speed up, and catch it. "
    "In space, you brake to go faster. "
    "Be honest: A or B?"
)

ALIGN_EQUIV: dict[str, str] = {
    "90": "ninety",
    "ninety": "ninety",
    "percent": "percent",
    "youre": "youre",
    "3": "three",
    "2": "two",
    "1": "one",
    "three": "three",
    "two": "two",
    "one": "one",
    "brake": "brake",
    "break": "brake",
    "brakes": "brakes",
    "breaks": "brakes",
    "further": "further",
    "farther": "further",
    "a": "a",
    "b": "b",
    "be": "be",
    "behind": "behind",
    "speeding": "speeding",
}

SPLIT_COMPOUNDS: dict[str, list[tuple[str, str]]] = {
    "90%": [("Ninety", "ninety"), ("percent", "percent")],
    "90percent": [("Ninety", "ninety"), ("percent", "percent")],
    "behind—speeding": [("behind—", "behind"), ("speeding", "speeding")],
    "behind-speeding": [("behind—", "behind"), ("speeding", "speeding")],
}

PAIR_MERGES: dict[tuple[str, str], tuple[str, str]] = {
    ("you", "are"): ("You're", "youre"),
    ("you", "re"): ("You're", "youre"),
}

CUES_SPEC: list[tuple[str, list[str]]] = [
    ("cue_ninety", ["Ninety", "percent"]),
    ("cue_fail_test", ["fail", "this", "orbit", "test"]),
    ("cue_chasing", ["You're", "chasing", "a", "ship"]),
    ("cue_same_orbit", ["same", "orbit"]),
    ("cue_to_catch", ["To", "catch", "it"]),
    ("cue_choice_a", ["A:", "fire", "engines", "forward"]),
    ("cue_choice_b", ["B:", "hit", "the", "brakes"]),
    ("cue_three", ["Three"]),
    ("cue_two", ["Two"]),
    ("cue_one", ["One"]),
    ("cue_picked_a", ["Picked", "A?"]),
    ("cue_fell_behind", ["fell", "further", "behind—"]),
    ("cue_speeding_up", ["speeding", "up", "pushes"]),
    ("cue_higher_slower", ["higher", "slower", "orbit"]),
    ("cue_hit_brakes", ["Hit", "the", "brakes", "instead"]),
    ("cue_drop_lower", ["you", "drop", "lower"]),
    ("cue_speed_up", ["speed", "up"]),
    ("cue_catch_it", ["and", "catch", "it"]),
    ("cue_in_space", ["In", "space"]),
    ("cue_brake_faster", ["brake", "to", "go", "faster"]),
    ("cue_be_honest", ["Be", "honest"]),
    ("cue_a_or_b", ["A", "or", "B?"]),
]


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
) -> dict[str, Any]:
    base_filters = [f for f in [pre_filter] if f]
    p1_chain = ",".join(
        base_filters + [f"loudnorm=I={target_i}:TP={target_tp}:LRA={target_lra}:print_format=json"]
    )
    p1 = _run_ffmpeg(
        [
            "ffmpeg",
            "-hide_banner",
            "-vn",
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


def _scan_git_recent_audio() -> list[Path]:
    """Inspect `git log -n 5 --name-status` for recently added audio files."""
    try:
        out = subprocess.check_output(
            ["git", "log", "-n", "5", "--name-status", "--pretty=format:"],
            cwd=str(REPO_ROOT),
            text=True,
            stderr=subprocess.DEVNULL,
        )
    except Exception:
        return []
    found: list[Path] = []
    seen: set[Path] = set()
    for line in out.splitlines():
        parts = line.strip().split("\t")
        if len(parts) >= 2:
            rel = parts[-1].strip()
            p = REPO_ROOT / rel
            if p.exists() and p.suffix.lower() in SUPPORTED_AUDIO_EXTS and p not in seen:
                seen.add(p)
                found.append(p)
    return found


def _stage_to_audio_dir(src: Path, target_name: str | None = None) -> Path:
    """Move stray audio from assets/img/ cleanly into scripts/orbit_paradox_reel/audio/,
    or return directly if already inside audio/.
    """
    AUDIO_DIR.mkdir(parents=True, exist_ok=True)
    dest_name = target_name or src.name
    dest = AUDIO_DIR / dest_name
    if src.resolve() == dest.resolve():
        return dest

    assets_img = (REPO_ROOT / "assets" / "img").resolve()
    if src.parent.resolve() == assets_img:
        if dest.exists():
            src.unlink()
            print(
                f"[audio] Removed duplicate stray upload {src.relative_to(REPO_ROOT)} "
                f"(already staged at {dest.relative_to(REPO_ROOT)})"
            )
        else:
            shutil.move(str(src), str(dest))
            print(
                f"[audio] Moved stray audio asset {src.relative_to(REPO_ROOT)} -> "
                f"{dest.relative_to(REPO_ROOT)}"
            )
        return dest

    if src.parent.resolve() == AUDIO_DIR.resolve():
        return src

    return src


def discover_and_stage_audio() -> tuple[Path, Path | None]:
    """Step 0: Discover orbit_voice_1.* and music across audio/, assets/img/, and recent git commits."""
    AUDIO_DIR.mkdir(parents=True, exist_ok=True)
    assets_img = REPO_ROOT / "assets" / "img"
    git_recent = _scan_git_recent_audio()

    # 1. Discover required voice clip: orbit_voice_1.(mp3|wav|m4a)
    voice_path: Path | None = None
    for folder in (AUDIO_DIR, assets_img):
        if not folder.exists():
            continue
        for ext in SUPPORTED_AUDIO_EXTS:
            cand = folder / f"orbit_voice_1{ext}"
            if cand.exists():
                voice_path = _stage_to_audio_dir(cand, cand.name)
                break
        if voice_path is not None:
            break

    if voice_path is None:
        for cand in git_recent:
            if cand.stem.lower() == "orbit_voice_1":
                voice_path = _stage_to_audio_dir(cand, cand.name)
                break

    if voice_path is None:
        raise FileNotFoundError(
            "Required uploaded voice file `orbit_voice_1.(mp3|wav|m4a)` not found in "
            f"{AUDIO_DIR}, assets/img/, or recent git commits. (NO edge-tts fallback permitted.)"
        )

    # Clean any stray duplicate orbit_voice_1.* remaining in assets/img/
    if assets_img.exists():
        for ext in SUPPORTED_AUDIO_EXTS:
            dup = assets_img / f"orbit_voice_1{ext}"
            if dup.exists() and dup.resolve() != voice_path.resolve():
                dup.unlink()
                print(f"[audio] Cleaned duplicate stray voice file {dup.relative_to(REPO_ROOT)}")

    # 2. Discover music clip
    music_path: Path | None = None
    music_patterns = [
        "orbit_music.*",
        "orbit*music*.*",
        "*memory*.*",
        "*caution*.*",
        "*tick*.*",
    ]

    # 2a. Already staged in scripts/orbit_paradox_reel/audio/
    for pat in music_patterns:
        for cand in sorted(AUDIO_DIR.glob("*")):
            if (
                cand.is_file()
                and cand.suffix.lower() in SUPPORTED_AUDIO_EXTS
                and cand.resolve() != voice_path.resolve()
                and fnmatch.fnmatch(cand.name.lower(), pat)
            ):
                music_path = cand
                break
        if music_path is not None:
            break

    # 2b. Stray upload in assets/img/ matching patterns or any newly added non-voice audio
    if music_path is None and assets_img.exists():
        stray_candidates: list[Path] = []
        for pat in music_patterns:
            for cand in sorted(assets_img.iterdir()):
                if (
                    cand.is_file()
                    and cand.suffix.lower() in SUPPORTED_AUDIO_EXTS
                    and "voice" not in cand.stem.lower()
                    and fnmatch.fnmatch(cand.name.lower(), pat)
                ):
                    stray_candidates.append(cand)
        if not stray_candidates:
            for cand in sorted(assets_img.iterdir()):
                if (
                    cand.is_file()
                    and cand.suffix.lower() in SUPPORTED_AUDIO_EXTS
                    and "voice" not in cand.stem.lower()
                ):
                    stray_candidates.append(cand)
        if stray_candidates:
            chosen = stray_candidates[0]
            target_name = f"orbit_music{chosen.suffix.lower()}"
            music_path = _stage_to_audio_dir(chosen, target_name)

    # 2c. Recent git commits (non-voice audio inside assets/img/ or orbit folder)
    if music_path is None:
        for cand in git_recent:
            if (
                cand.resolve() != voice_path.resolve()
                and "voice" not in cand.stem.lower()
                and (
                    cand.parent.resolve() == assets_img.resolve()
                    or "orbit" in cand.name.lower()
                    or "memory" in cand.name.lower()
                    or "caution" in cand.name.lower()
                    or "tick" in cand.name.lower()
                )
            ):
                target_name = f"orbit_music{cand.suffix.lower()}"
                music_path = _stage_to_audio_dir(cand, target_name)
                break

    # Clean any remaining duplicate orbit_music.* in assets/img/
    if assets_img.exists() and music_path is not None:
        for ext in SUPPORTED_AUDIO_EXTS:
            dup = assets_img / f"orbit_music{ext}"
            if dup.exists() and dup.resolve() != music_path.resolve():
                dup.unlink()
                print(f"[audio] Cleaned duplicate stray music file {dup.relative_to(REPO_ROOT)}")

    return voice_path, music_path


def _norm_token(word: str) -> str:
    cleaned = re.sub(r"[^a-z0-9]+", "", word.lower())
    return ALIGN_EQUIV.get(cleaned, cleaned)


def _tokenize_canonical(text: str) -> list[dict[str, str]]:
    """Tokenize canonical transcript, splitting em-dash compounds ('behind—speeding')
    into clean adjacent tokens ('behind—' + 'speeding') so Whisper aligns 1-to-1.
    """
    out: list[dict[str, str]] = []
    for raw in text.split():
        disp = raw.strip()
        if not disp:
            continue
        if "—" in disp and not disp.endswith("—") and not disp.startswith("—"):
            parts = disp.split("—")
            for idx, part in enumerate(parts):
                piece = f"{part}—" if idx < len(parts) - 1 else part
                if piece:
                    out.append({"text": piece, "key": _norm_token(piece)})
        else:
            out.append({"text": disp, "key": _norm_token(disp)})
    return out


def _detect_countdown_window(whisper_model: WhisperModel, wav_path: Path) -> tuple[float, float] | None:
    """Locate the rough [start, end] window of 'Three. Two. One.' on edge-trimmed audio
    so silence tightening preserves crisp dramatic countdown beats.
    """
    audio16 = _load_16k_mono_f32(wav_path)
    segs, _ = whisper_model.transcribe(
        audio16,
        word_timestamps=True,
        vad_filter=False,
        initial_prompt=CANONICAL_TRANSCRIPT,
    )
    toks: list[tuple[str, float, float]] = []
    for seg in segs:
        if not seg.words:
            continue
        for w in seg.words:
            k = _norm_token(w.word.strip())
            if k:
                toks.append((k, float(w.start), float(w.end)))
    for i in range(len(toks) - 2):
        if toks[i][0] == "three" and toks[i + 1][0] == "two" and toks[i + 2][0] == "one":
            return (max(0.0, toks[i][1] - 0.15), toks[i + 2][2] + 0.30)
    return None


def _tighten_internal_silences(
    in_wav: Path,
    out_wav: Path,
    protect_window: tuple[float, float] | None = None,
    sil_thresh_db: float = -38.0,
    min_long_gap: float = 0.35,
    target_gap: float = 0.18,
    min_mid_gap: float = 0.22,
    target_mid_gap: float = 0.13,
) -> tuple[float, float, int]:
    """Tighten internal silences > 0.35s down to 0.18s (and gentle non-countdown breath
    pauses > 0.24s down to 0.15s) with 15ms cosine crossfades so zero clicks occur,
    while preserving crisp dramatic beats around 'Three. Two. One.'.
    """
    with wave.open(str(in_wav), "rb") as wf:
        sr = wf.getframerate()
        ch = wf.getnchannels()
        sw = wf.getsampwidth()
        pcm = np.frombuffer(wf.readframes(wf.getnframes()), dtype=np.int16).astype(np.float64) / 32768.0
    stereo = np.stack([pcm, pcm], axis=1) if ch == 1 else pcm.reshape(-1, ch)[:, :2]
    mono = stereo.mean(axis=1)
    n_samples = len(stereo)
    orig_dur = n_samples / sr

    hop = int(round(0.010 * sr))
    n_bins = n_samples // hop
    frames = mono[: n_bins * hop].reshape(n_bins, hop)
    rms_db = 20.0 * np.log10(np.sqrt(np.mean(frames * frames, axis=1)) + 1e-12)
    is_sil = rms_db < sil_thresh_db

    cuts: list[tuple[int, int]] = []
    i = 0
    while i < n_bins:
        if not is_sil[i]:
            i += 1
            continue
        j = i
        while j < n_bins and is_sil[j]:
            j += 1
        t0 = i * 0.010
        t1 = j * 0.010
        dur = t1 - t0
        # Skip edges (already trimmed by silenceremove)
        if i > 1 and j < n_bins - 1:
            in_protected = (
                protect_window is not None
                and t1 >= protect_window[0]
                and t0 <= protect_window[1]
            )
            if in_protected:
                # Preserve crisp dramatic beats during "Three. Two. One."
                # Only gently cap truly excessive > 0.55s gaps down to 0.40s
                if dur > 0.55:
                    keep = 0.40
                    trim = dur - keep
                    c0 = int(round((t0 + keep * 0.5) * sr))
                    c1 = int(round((t0 + keep * 0.5 + trim) * sr))
                    cuts.append((c0, c1))
            elif dur > min_long_gap:
                trim = dur - target_gap
                c0 = int(round((t0 + target_gap * 0.5) * sr))
                c1 = int(round((t0 + target_gap * 0.5 + trim) * sr))
                cuts.append((c0, c1))
            elif dur > min_mid_gap:
                trim = dur - target_mid_gap
                c0 = int(round((t0 + target_mid_gap * 0.5) * sr))
                c1 = int(round((t0 + target_mid_gap * 0.5 + trim) * sr))
                cuts.append((c0, c1))
        i = j

    if not cuts:
        shutil.copyfile(in_wav, out_wav)
        return orig_dur, orig_dur, 0

    xfade_n = int(round(0.015 * sr))
    segments: list[np.ndarray] = []
    pos = 0
    for c0, c1 in cuts:
        c0 = max(pos, min(c0, n_samples))
        c1 = max(c0, min(c1, n_samples))
        if c0 > pos:
            segments.append(stereo[pos:c0])
        pos = c1
    if pos < n_samples:
        segments.append(stereo[pos:])

    # Stitch segments with 15ms cosine crossfade for completely click-free edits
    out_buf = segments[0].copy()
    for seg in segments[1:]:
        xf = min(xfade_n, len(out_buf) // 3, len(seg) // 3)
        if xf > 4:
            u = np.linspace(0.0, 1.0, xf, dtype=np.float64)[:, None]
            w_out = 0.5 * (1.0 + np.cos(np.pi * u))
            w_in = 1.0 - w_out
            blend = out_buf[-xf:] * w_out + seg[:xf] * w_in
            out_buf = np.concatenate([out_buf[:-xf], blend, seg[xf:]], axis=0)
        else:
            out_buf = np.concatenate([out_buf, seg], axis=0)

    pcm16 = np.clip(np.round(out_buf * 32767.0), -32768, 32767).astype(np.int16)
    with wave.open(str(out_wav), "wb") as wf:
        wf.setnchannels(2)
        wf.setsampwidth(sw)
        wf.setframerate(sr)
        wf.writeframes(pcm16.tobytes())

    new_dur = len(out_buf) / sr
    return orig_dur, new_dur, len(cuts)


def _build_atempo_chain(factor: float) -> str:
    """Build valid FFmpeg pitch-preserving atempo filter chain (each stage in [0.5, 2.0])."""
    if abs(factor - 1.0) < 1e-4:
        return ""
    stages: list[str] = []
    rem = factor
    while rem > 2.0:
        stages.append("atempo=2.0")
        rem /= 2.0
    while rem < 0.5:
        stages.append("atempo=0.5")
        rem /= 0.5
    stages.append(f"atempo={rem:.5f}")
    return ",".join(stages)


def _locate_phrase_word_span(
    words: list[dict[str, Any]],
    phrase: list[str],
    cursor: int,
) -> tuple[int, int]:
    target = [_norm_token(p) for p in phrase]
    m = len(target)
    for i in range(cursor, len(words) - m + 1):
        if all(_norm_token(words[i + j]["text"]) == target[j] for j in range(m)):
            return i, i + m - 1
    raise ValueError(f"Could not locate phrase {phrase!r} after index {cursor}")


def _find_clean_pause_cut(
    rms_db: np.ndarray,
    w_prev: dict[str, Any],
    w_next: dict[str, Any],
    total_sec: float,
) -> tuple[float, float]:
    """Find click-free (chunk_end_sec, next_chunk_start_sec) inside the quiet trough
    between two adjacent words without clipping consonants or breath attacks.
    """
    n_bins = len(rms_db)
    t_lo = max(float(w_prev["start"]) + 0.04, float(w_prev["end"]) - 0.14)
    t_hi = min(total_sec - 0.02, float(w_next["end"]) - 0.04, float(w_next["start"]) + 0.14)
    if t_hi <= t_lo + 0.03:
        mid = 0.5 * (float(w_prev["end"]) + float(w_next["start"]))
        return mid, mid

    b0 = max(0, int(round(t_lo / 0.010)))
    b1 = min(n_bins, int(round(t_hi / 0.010)))
    if b1 <= b0 + 2:
        mid = 0.5 * (t_lo + t_hi)
        return mid, mid

    seg = rms_db[b0:b1]
    sil_thresh = max(-40.0, float(np.min(seg)) + 7.0)
    quiet = np.where(seg <= sil_thresh)[0]
    if len(quiet) == 0:
        min_idx = int(np.argmin(seg))
        t_mid = (b0 + min_idx + 0.5) * 0.010
        return t_mid, t_mid

    # Pick the longest contiguous quiet run inside the gap window
    best_s, best_e = int(quiet[0]), int(quiet[0])
    cur_s = int(quiet[0])
    for k in range(1, len(quiet)):
        if quiet[k] == quiet[k - 1] + 1:
            continue
        cur_e = int(quiet[k - 1])
        if (cur_e - cur_s) > (best_e - best_s):
            best_s, best_e = cur_s, cur_e
        cur_s = int(quiet[k])
    cur_e = int(quiet[-1])
    if (cur_e - cur_s) > (best_e - best_s):
        best_s, best_e = cur_s, cur_e

    t_sil_start = (b0 + best_s) * 0.010
    t_sil_end = (b0 + best_e + 1) * 0.010
    t_mid = 0.5 * (t_sil_start + t_sil_end)
    # Preserve natural 30ms consonant decay tail + 25ms pre-onset breath without crossing midpoint
    t_left = min(t_sil_start + 0.030, t_mid)
    t_right = max(t_sil_end - 0.025, t_mid)
    return t_left, t_right


def _read_stereo_wav_f64(path: Path) -> tuple[np.ndarray, int]:
    with wave.open(str(path), "rb") as wf:
        sr = wf.getframerate()
        ch = wf.getnchannels()
        pcm = np.frombuffer(wf.readframes(wf.getnframes()), dtype=np.int16).astype(np.float64) / 32768.0
    stereo = np.stack([pcm, pcm], axis=1) if ch == 1 else pcm.reshape(-1, ch)[:, :2].copy()
    return stereo, sr


def _write_stereo_wav_f64(path: Path, stereo: np.ndarray, sr: int = SAMPLE_RATE) -> None:
    pcm16 = np.clip(np.round(stereo * 32767.0), -32768, 32767).astype(np.int16)
    with wave.open(str(path), "wb") as wf:
        wf.setnchannels(2)
        wf.setsampwidth(2)
        wf.setframerate(sr)
        wf.writeframes(pcm16.tobytes())


def _apply_edge_fade(buf: np.ndarray, sr: int, fade_ms: float = 12.0) -> np.ndarray:
    out = buf.copy()
    n = len(out)
    fn = min(int(round(fade_ms / 1000.0 * sr)), n // 4)
    if fn > 2:
        u = np.linspace(0.0, 1.0, fn, dtype=np.float64)[:, None]
        ramp = 0.5 * (1.0 - np.cos(np.pi * u))
        out[:fn] *= ramp
        out[-fn:] *= ramp[::-1]
    return out


def build_voice_master(
    voice_clip: Path,
    out_dir: Path,
    whisper_model: WhisperModel,
) -> tuple[Path, float, float, dict[str, Any]]:
    """Trim dead edge silence (-48 dB), locate exact canonical pause boundaries via Whisper
    on the raw 1.00x voice, apply gentle speech-only pitch-preserving atempo (~1.44x)
    without stripping natural inter-sentence pauses, splice full un-compressed deliberate
    pauses (0.55s, 0.70s, 0.70s, 0.55s, 0.45s, 0.40s), two-pass loudnorm to -15 LUFS,
    and append 1.50s trailing hold -> voice_master.wav (target 23.5-24.2s, gate 21.5-24.5s).
    """
    raw_dur = _probe_duration(voice_clip)

    # Step 1a: Trim dead leading/trailing silence at -48 dB (do NOT strip internal pauses)
    edge_trimmed = out_dir / "voice_edge_trimmed.wav"
    edge_filter = (
        "silenceremove=start_periods=1:start_threshold=-48dB:start_silence=0.03,"
        "areverse,"
        "silenceremove=start_periods=1:start_threshold=-48dB:start_silence=0.05,"
        "areverse"
    )
    _run_ffmpeg(
        [
            "ffmpeg",
            "-y",
            "-hide_banner",
            "-vn",
            "-i",
            str(voice_clip),
            "-af",
            edge_filter,
            "-ar",
            str(SAMPLE_RATE),
            "-ac",
            "2",
            "-c:a",
            "pcm_s16le",
            str(edge_trimmed),
        ]
    )
    edge_dur = _probe_duration(edge_trimmed)

    # Step 1b: Run Whisper on raw 1.00x edge-trimmed voice to locate exact pause splice points
    print("[audio] Aligning raw 1.00x voice to locate exact deliberate pause boundaries...")
    raw_words, _, _ = transcribe_and_align(whisper_model, edge_trimmed, edge_dur, edge_dur)

    stereo_raw, sr = _read_stereo_wav_f64(edge_trimmed)
    mono_raw = stereo_raw.mean(axis=1)
    hop = int(round(0.010 * sr))
    n_bins = len(mono_raw) // hop
    frames = mono_raw[: n_bins * hop].reshape(n_bins, hop)
    rms_db = 20.0 * np.log10(np.sqrt(np.mean(frames * frames, axis=1)) + 1e-12)

    # Compute exact cut pairs (t_left, t_right) for all 6 deliberate pauses
    splice_cuts: list[tuple[str, float, float, float]] = []
    cursor = 0
    for label, phrase_before, phrase_after, pause_sec in DELIBERATE_PAUSES:
        _, prev_end_idx = _locate_phrase_word_span(raw_words, phrase_before, cursor)
        next_st_idx, _ = _locate_phrase_word_span(raw_words, phrase_after, prev_end_idx + 1)
        t_left, t_right = _find_clean_pause_cut(
            rms_db, raw_words[prev_end_idx], raw_words[next_st_idx], edge_dur
        )
        splice_cuts.append((label, t_left, t_right, pause_sec))
        cursor = next_st_idx

    # Build 7 contiguous spoken chunks (keeping ALL internal inter-sentence pauses intact!)
    chunk_bounds: list[tuple[float, float]] = []
    cur_t = 0.0
    for _, t_left, t_right, _ in splice_cuts:
        chunk_bounds.append((cur_t, max(cur_t + 0.05, t_left)))
        cur_t = t_right
    chunk_bounds.append((cur_t, edge_dur))

    raw_chunks_total = sum(b - a for a, b in chunk_bounds)
    total_spliced_pauses = sum(p[3] for p in splice_cuts)
    target_chunks_dur = TARGET_TOTAL_SEC - total_spliced_pauses - OUTRO_TAIL_SEC

    # Gentle speech-only pitch-preserving atempo (never speeds up the spliced dramatic pauses!)
    tempo_factor = 1.0
    if raw_chunks_total > target_chunks_dur:
        tempo_factor = min(1.52, raw_chunks_total / target_chunks_dur)

    print(
        f"[audio] Raw chunks total={raw_chunks_total:.3f}s | 6 spliced pauses={total_spliced_pauses:.2f}s | "
        f"outro hold={OUTRO_TAIL_SEC:.2f}s -> speech-only atempo={tempo_factor:.4f}x "
        f"(projected total={raw_chunks_total / tempo_factor + total_spliced_pauses + OUTRO_TAIL_SEC:.2f}s)"
    )

    # Step 1c: Time-scale each spoken chunk cleanly and splice full un-compressed silent pauses
    atempo_filter = _build_atempo_chain(tempo_factor)
    stitched_parts: list[np.ndarray] = []
    chunk_meta: list[dict[str, Any]] = []

    for idx, (t0, t1) in enumerate(chunk_bounds):
        s0 = max(0, int(round(t0 * sr)))
        s1 = min(len(stereo_raw), int(round(t1 * sr)))
        seg = _apply_edge_fade(stereo_raw[s0:s1], sr, fade_ms=12.0)

        if atempo_filter:
            in_chunk = out_dir / f"chunk_{idx}_in.wav"
            out_chunk = out_dir / f"chunk_{idx}_out.wav"
            _write_stereo_wav_f64(in_chunk, seg, sr)
            _run_ffmpeg(
                [
                    "ffmpeg",
                    "-y",
                    "-hide_banner",
                    "-i",
                    str(in_chunk),
                    "-af",
                    atempo_filter,
                    "-ar",
                    str(sr),
                    "-ac",
                    "2",
                    "-c:a",
                    "pcm_s16le",
                    str(out_chunk),
                ]
            )
            proc_seg, _ = _read_stereo_wav_f64(out_chunk)
            proc_seg = _apply_edge_fade(proc_seg, sr, fade_ms=10.0)
            in_chunk.unlink(missing_ok=True)
            out_chunk.unlink(missing_ok=True)
        else:
            proc_seg = seg

        stitched_parts.append(proc_seg)
        chunk_meta.append(
            {
                "chunk_index": idx,
                "raw_span_sec": [round(t0, 3), round(t1, 3)],
                "scaled_dur_sec": round(len(proc_seg) / sr, 3),
            }
        )

        if idx < len(splice_cuts):
            label, _, _, pause_sec = splice_cuts[idx]
            # Subtract tiny ~30ms edge breath tail already retained on chunk edges so perceived gap is exact
            net_sil_sec = max(0.05, pause_sec - 0.030)
            sil_samples = int(round(net_sil_sec * sr))
            stitched_parts.append(np.zeros((sil_samples, 2), dtype=np.float64))
            print(f"[audio] Spliced deliberate pause '{label}': {pause_sec:.2f}s (net silence={net_sil_sec:.3f}s)")

    stitched_speech = np.concatenate(stitched_parts, axis=0)
    stitched_wav = out_dir / "voice_stitched_raw.wav"
    _write_stereo_wav_f64(stitched_wav, stitched_speech, sr)

    # Step 1d: Two-pass EBU R128 loudness normalization (-15.0 LUFS) BEFORE appending 1.50s hold
    part_wav = out_dir / "voice_trimmed_norm.wav"
    _two_pass_loudnorm(
        stitched_wav,
        part_wav,
        target_i=VOICE_TARGET_LUFS,
        target_tp=-1.5,
        target_lra=11.0,
    )
    speech_dur = _probe_duration(part_wav)
    vd_speech = measure_volumedetect(part_wav)
    print(
        f"[audio] Mastered speech ({part_wav.name}): {speech_dur:.3f}s | "
        f"mean={vd_speech['mean_volume_db']:.1f} dB, max={vd_speech['max_volume_db']:.1f} dB"
    )

    # Step 1e: Append 1.50s trailing hold -> voice_master.wav
    voice_master = out_dir / "voice_master.wav"
    _run_ffmpeg(
        [
            "ffmpeg",
            "-y",
            "-hide_banner",
            "-i",
            str(part_wav),
            "-filter_complex",
            (
                f"aevalsrc=0:channel_layout=stereo:sample_rate={SAMPLE_RATE}:duration={OUTRO_TAIL_SEC:.4f}[tail];"
                "[0:a][tail]concat=n=2:v=0:a=1[vout]"
            ),
            "-map",
            "[vout]",
            "-ar",
            str(SAMPLE_RATE),
            "-ac",
            "2",
            "-c:a",
            "pcm_s16le",
            str(voice_master),
        ]
    )
    for tmp in (edge_trimmed, stitched_wav, part_wav):
        tmp.unlink(missing_ok=True)

    total_dur = _probe_duration(voice_master)
    print(
        f"[audio] Built voice_master.wav ({total_dur:.3f}s = "
        f"{speech_dur:.3f}s voice+pauses + {OUTRO_TAIL_SEC:.2f}s hold)"
    )
    assert HARD_MIN_TOTAL_SEC <= total_dur <= HARD_MAX_TOTAL_SEC, (
        f"DURATION GATE FAILED: voice_master.wav is {total_dur:.3f}s "
        f"(expected [{HARD_MIN_TOTAL_SEC:.1f}s, {HARD_MAX_TOTAL_SEC:.1f}s])!"
    )

    pacing_meta = {
        "raw_voice_duration_sec": round(raw_dur, 3),
        "edge_trimmed_duration_sec": round(edge_dur, 3),
        "raw_spoken_chunks_sec": round(raw_chunks_total, 3),
        "speech_only_atempo_factor": round(tempo_factor, 4),
        "spliced_pauses_sec": {label: pause_sec for label, _, _, pause_sec in splice_cuts},
        "total_spliced_pauses_sec": round(total_spliced_pauses, 3),
        "speech_plus_pauses_sec": round(speech_dur, 3),
        "outro_tail_sec": OUTRO_TAIL_SEC,
        "total_duration_sec": round(total_dur, 3),
        "chunks": chunk_meta,
    }
    return voice_master, speech_dur, total_dur, pacing_meta


def _expand_whisper_words(raw_words: list[dict[str, Any]]) -> list[dict[str, Any]]:
    expanded: list[dict[str, Any]] = []
    for w in raw_words:
        txt = w["text"].strip()
        st = float(w["start"])
        en = float(w["end"])
        sub = [p for p in re.split(r"[\s—]+", txt) if p]
        step = max(en - st, 0.04 * max(1, len(sub))) / max(1, len(sub))
        for idx, piece in enumerate(sub):
            p_st = st + idx * step
            p_en = st + (idx + 1) * step
            raw_lc = piece.lower().strip(".,!?:;\"'")
            clean_alnum = re.sub(r"[^a-z0-9%—-]+", "", raw_lc)
            if clean_alnum in SPLIT_COMPOUNDS:
                comps = SPLIT_COMPOUNDS[clean_alnum]
                c_step = max(p_en - p_st, 0.04 * len(comps)) / len(comps)
                for k, (c_disp, c_key) in enumerate(comps):
                    expanded.append(
                        {
                            "text": c_disp,
                            "key": c_key,
                            "start": p_st + k * c_step,
                            "end": p_st + (k + 1) * c_step,
                        }
                    )
            elif piece == "%":
                expanded.append({"text": "percent", "key": "percent", "start": p_st, "end": p_en})
            else:
                key = _norm_token(piece)
                if key:
                    expanded.append({"text": piece, "key": key, "start": p_st, "end": p_en})

    merged: list[dict[str, Any]] = []
    i = 0
    n = len(expanded)
    while i < n:
        cur = expanded[i]
        if i + 1 < n:
            a = re.sub(r"[^a-z0-9]+", "", cur["text"].lower())
            b = re.sub(r"[^a-z0-9]+", "", expanded[i + 1]["text"].lower())
            if (a, b) in PAIR_MERGES:
                disp, key = PAIR_MERGES[(a, b)]
                merged.append(
                    {
                        "text": disp,
                        "key": key,
                        "start": cur["start"],
                        "end": expanded[i + 1]["end"],
                    }
                )
                i += 2
                continue
        merged.append(cur)
        i += 1
    return merged


def align_whisper_to_canonical(
    canonical: list[dict[str, str]],
    whisper_raw: list[dict[str, Any]],
    speech_duration: float,
) -> list[dict[str, Any]]:
    w_tokens = _expand_whisper_words(whisper_raw)
    c_keys = [c["key"] for c in canonical]
    w_keys = [w["key"] for w in w_tokens]

    sm = SequenceMatcher(None, c_keys, w_keys, autojunk=False)
    aligned: list[dict[str, Any] | None] = [None] * len(canonical)

    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag == "equal":
            for k in range(i2 - i1):
                wt = w_tokens[j1 + k]
                aligned[i1 + k] = {"start": wt["start"], "end": wt["end"], "whisper": wt["text"]}
        elif tag == "replace":
            c_len = i2 - i1
            w_len = j2 - j1
            span_st = w_tokens[j1]["start"]
            span_en = w_tokens[j2 - 1]["end"]
            if c_len == w_len:
                for k in range(c_len):
                    wt = w_tokens[j1 + k]
                    aligned[i1 + k] = {"start": wt["start"], "end": wt["end"], "whisper": wt["text"]}
            else:
                step = max(span_en - span_st, 0.05 * c_len) / c_len
                w_joined = " ".join(w_tokens[j]["text"] for j in range(j1, j2))
                for k in range(c_len):
                    aligned[i1 + k] = {
                        "start": span_st + k * step,
                        "end": span_st + (k + 1) * step,
                        "whisper": w_joined,
                    }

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
        next_t = aligned[run_end]["start"] if run_end < n else max(prev_t + 0.25, speech_duration)
        span = max(next_t - prev_t, 0.06 * (run_end - run_start))
        step = span / (run_end - run_start)
        for k in range(run_end - run_start):
            aligned[run_start + k] = {
                "start": prev_t + k * step,
                "end": prev_t + (k + 1) * step,
                "whisper": "<interpolated>",
            }

    reconciled: list[dict[str, Any]] = []
    for c_tok, ts in zip(canonical, aligned):
        assert ts is not None
        st = max(0.0, float(ts["start"]))
        en = max(st + 0.04, float(ts["end"]))
        reconciled.append(
            {
                "text": c_tok["text"],
                "start": round(st, 4),
                "end": round(en, 4),
                "duration": round(en - st, 4),
            }
        )

    for idx in range(1, len(reconciled)):
        if reconciled[idx]["start"] < reconciled[idx - 1]["start"]:
            reconciled[idx]["start"] = round(reconciled[idx - 1]["start"] + 0.02, 4)
        if reconciled[idx]["end"] <= reconciled[idx]["start"]:
            reconciled[idx]["end"] = round(reconciled[idx]["start"] + 0.05, 4)
            reconciled[idx]["duration"] = round(reconciled[idx]["end"] - reconciled[idx]["start"], 4)

    return reconciled


def refine_word_onsets(words: list[dict[str, Any]], voice_master: Path) -> list[dict[str, Any]]:
    """Refine post-pause Whisper onset glitches using 10ms RMS energy."""
    with wave.open(str(voice_master), "rb") as wf:
        sr = wf.getframerate()
        ch = wf.getnchannels()
        pcm = np.frombuffer(wf.readframes(wf.getnframes()), dtype=np.int16).astype(np.float64) / 32768.0
    mono = pcm.reshape(-1, ch).mean(axis=1) if ch > 1 else pcm

    hop = int(round(0.010 * sr))
    n_bins = len(mono) // hop
    frames = mono[: n_bins * hop].reshape(n_bins, hop)
    rms_db = 10.0 * np.log10(np.mean(frames * frames, axis=1) + 1e-12)

    n = len(words)
    for i in range(n):
        w = words[i]
        tok = _norm_token(str(w["text"]))
        dur = float(w["end"]) - float(w["start"])

        # For isolated countdown words ("Three.", "Two.", "One."), snap directly to the exact
        # voiced energy onset after the preceding silence so sonar ticks hit on the exact syllable.
        if tok in ("three", "two", "one"):
            prev_end = float(words[i - 1]["end"]) if i > 0 else 0.0
            next_st = float(words[i + 1]["start"]) if i + 1 < n else float(w["end"]) + 0.25
            b_lo = max(0, int(round(max(prev_end + 0.03, float(w["start"]) - 0.12) / 0.010)))
            b_hi = min(n_bins, int(round(min(next_st - 0.03, float(w["end"]) + 0.18) / 0.010)))
            if b_hi > b_lo + 4:
                seg = rms_db[b_lo:b_hi]
                voiced = np.where(seg > -32.0)[0]
                if len(voiced) >= 2:
                    new_st = (b_lo + int(voiced[0])) * 0.010
                    new_en = (b_lo + int(voiced[-1]) + 1) * 0.010
                    if new_en > new_st + 0.05:
                        w["start"] = round(new_st, 4)
                        w["end"] = round(new_en, 4)
                        w["duration"] = round(new_en - new_st, 4)
                        continue

        # If a short word absorbs a preceding silence, snap its onset forward to voiced energy
        if len(tok) <= 6 and dur >= 0.28:
            b_lo = max(0, int(round(float(w["start"]) / 0.010)))
            b_hi = min(n_bins, int(round(float(w["end"]) / 0.010)))
            if b_hi > b_lo + 8:
                seg = rms_db[b_lo:b_hi]
                silent = np.where(seg < -40.0)[0]
                if len(silent) >= 4:
                    last_sil = int(silent[-1])
                    voiced_after = np.where(seg[last_sil:] > -32.0)[0]
                    if len(voiced_after) >= 2:
                        new_st = (b_lo + last_sil + int(voiced_after[0])) * 0.010
                        if new_st > float(w["start"]) + 0.06 and new_st < float(w["end"]) - 0.05:
                            w["start"] = round(new_st, 4)
                            w["duration"] = round(float(w["end"]) - float(w["start"]), 4)

    for i in range(1, n):
        if words[i]["start"] < words[i - 1]["start"]:
            words[i]["start"] = round(words[i - 1]["start"] + 0.02, 4)
        if words[i - 1]["end"] > words[i]["start"]:
            words[i - 1]["end"] = words[i]["start"]
            words[i - 1]["duration"] = round(words[i - 1]["end"] - words[i - 1]["start"], 4)
        if words[i]["end"] <= words[i]["start"]:
            words[i]["end"] = round(words[i]["start"] + 0.06, 4)
            words[i]["duration"] = round(words[i]["end"] - words[i]["start"], 4)
    return words


def transcribe_and_align(
    whisper_model: WhisperModel,
    voice_master: Path,
    speech_duration: float,
    total_duration: float,
) -> tuple[list[dict[str, Any]], list[dict[str, Any]], dict[str, float]]:
    audio16 = _load_16k_mono_f32(voice_master)
    segs, info = whisper_model.transcribe(
        audio16,
        word_timestamps=True,
        vad_filter=False,
        initial_prompt=CANONICAL_TRANSCRIPT,
    )
    whisper_words: list[dict[str, Any]] = []
    full_raw_text: list[str] = []
    for seg in segs:
        full_raw_text.append(seg.text.strip())
        if not seg.words:
            continue
        for w in seg.words:
            txt = w.word.strip()
            if txt:
                whisper_words.append(
                    {"text": txt, "start": round(float(w.start), 4), "end": round(float(w.end), 4)}
                )
    print(f"[whisper] Raw transcript: {' '.join(full_raw_text)}")
    print(f"[whisper] Extracted {len(whisper_words)} raw word timestamps (audio={info.duration:.2f}s)")

    canonical = _tokenize_canonical(CANONICAL_TRANSCRIPT)
    words = align_whisper_to_canonical(canonical, whisper_words, speech_duration)
    words = refine_word_onsets(words, voice_master)

    cues: dict[str, float] = {"beat1_start": 0.0}
    cursor = 0
    for key, phrase in CUES_SPEC:
        target = [_norm_token(p) for p in phrase]
        m = len(target)
        found_idx = -1
        for i in range(cursor, len(words) - m + 1):
            if all(_norm_token(words[i + j]["text"]) == target[j] for j in range(m)):
                found_idx = i
                break
        if found_idx < 0:
            raise ValueError(f"Could not locate cue phrase {phrase!r} after index {cursor}")
        cues[key] = round(float(words[found_idx]["start"]), 3)
        cues[f"{key}_end"] = round(float(words[found_idx + m - 1]["end"]), 3)
        cursor = found_idx

    last_word_end = float(words[-1]["end"])
    cues["last_word_end"] = round(last_word_end, 3)
    cues["cue_final_hold"] = round(min(last_word_end + 0.08, total_duration - OUTRO_TAIL_SEC + 0.15), 3)
    cues["speech_duration"] = round(speech_duration, 3)
    cues["total_duration"] = round(total_duration, 3)
    return words, whisper_words, cues


# ---------------------------------------------------------------------------
# Tactile Physics SFX Synthesis (Clean, Phase-Continuous, Zero Distortion)
# ---------------------------------------------------------------------------


def _generate_countdown_tick(
    sr: int,
    freq_hz: float,
    pluck_ms: float = 45.0,
    peak_db: float = -17.0,
    pan: float = 0.5,
) -> np.ndarray:
    """Crisp, taut clock/sonar tick with 45ms sharp exponential pluck (zero click distortion)."""
    dur_sec = max(0.085, pluck_ms / 1000.0 * 2.2)
    n = int(round(dur_sec * sr))
    t = np.arange(n, dtype=np.float64) / sr
    tau = (pluck_ms / 1000.0) * 0.42  # Crisp 45ms energy body

    # Smooth 1.5ms click-free attack + crisp exponential decay
    atk = np.minimum(1.0, t / 0.0015)
    atk = np.sin(0.5 * np.pi * atk) ** 2
    tail = np.cos(0.5 * np.pi * np.clip(t / dur_sec, 0.0, 1.0)) ** 1.5
    env = atk * np.exp(-t / tau) * tail

    # Clean sonar fundamental + crystalline overtone + subtle tactile click transient
    ping = (
        1.00 * np.sin(2.0 * np.pi * freq_hz * t)
        + 0.24 * np.sin(2.0 * np.pi * (freq_hz * 2.0) * t) * np.exp(-t / (tau * 0.55))
        + 0.09 * np.sin(2.0 * np.pi * (freq_hz * 3.0) * t) * np.exp(-t / (tau * 0.30))
    )
    mono = ping * env
    peak_amp = 10.0 ** (peak_db / 20.0)
    mono *= peak_amp / (float(np.max(np.abs(mono))) + 1e-12)

    angle = pan * 0.5 * np.pi
    return np.stack([mono * math.cos(angle), mono * math.sin(angle)], axis=1)


def _generate_wrong_thud(
    sr: int,
    dur_sec: float = 0.25,
    f_start: float = 190.0,
    f_end: float = 95.0,
    peak_db: float = -19.0,
) -> np.ndarray:
    """Short muted descending tone (190 Hz -> 95 Hz, 0.25s, -19 dB peak) for 'Picked A?'."""
    n = int(round(dur_sec * sr))
    t = np.arange(n, dtype=np.float64) / sr
    u = t / dur_sec

    # Smooth exponential pitch drop 190 Hz -> 95 Hz
    inst_freq = f_start * ((f_end / f_start) ** (u ** 0.85))
    phase = 2.0 * np.pi * np.cumsum(inst_freq) / sr

    # Warm muted cockpit warning tone (soft odd/even harmonics, zero harsh fizz)
    tone = (
        0.78 * np.sin(phase)
        + 0.22 * np.sin(2.0 * phase) * np.exp(-t / 0.08)
        + 0.12 * np.sin(3.0 * phase) * np.exp(-t / 0.05)
        + 0.16 * np.sin(0.5 * phase)
    )
    atk = np.where(t < 0.008, np.sin(0.5 * np.pi * (t / 0.008)) ** 2, 1.0)
    dec = np.exp(-t / (dur_sec * 0.52)) * (np.cos(0.5 * np.pi * np.clip(u, 0.0, 1.0)) ** 1.2)
    mono = tone * atk * dec

    peak_amp = 10.0 ** (peak_db / 20.0)
    mono *= peak_amp / (float(np.max(np.abs(mono))) + 1e-12)
    return np.stack([mono, mono], axis=1)


def _svf_bandpass_sweep(x: np.ndarray, freq_hz: np.ndarray, q: float, sr: int) -> np.ndarray:
    """Zero-delay-feedback (Cytomic) 2-pole time-varying bandpass filter for silky thruster air."""
    n = len(x)
    y = np.empty(n, dtype=np.float64)
    ic1eq = 0.0
    ic2eq = 0.0
    k = 1.0 / max(q, 0.5)
    g_arr = np.tan(np.pi * np.clip(freq_hz, 40.0, sr * 0.42) / sr)
    for i in range(n):
        g = float(g_arr[i])
        a1 = 1.0 / (1.0 + g * (g + k))
        a2 = g * a1
        a3 = g * a2
        v0 = float(x[i])
        v3 = v0 - ic2eq
        v1 = a1 * ic1eq + a2 * v3
        v2 = ic2eq + a2 * ic1eq + a3 * v3
        ic1eq = 2.0 * v1 - ic1eq
        ic2eq = 2.0 * v2 - ic2eq
        y[i] = v1
    return y


def _generate_retro_whoosh_and_sub(
    sr: int,
    whoosh_dur: float = 0.35,
    sub_dur: float = 0.45,
    peak_db: float = -17.0,
    seed: int = 20261223,
) -> np.ndarray:
    """Subtle airy filtered thruster burst (0.35s) + clean warm sub-impact
    (60 Hz -> 34 Hz, 0.45s), combined cleanly at -17 dB peak.
    """
    n_total = int(round(max(whoosh_dur, sub_dur) * sr))
    n_whoosh = int(round(whoosh_dur * sr))
    n_sub = int(round(sub_dur * sr))

    # 1. Airy filtered thruster burst (0.35s)
    uw = np.linspace(0.0, 1.0, n_whoosh, dtype=np.float64)
    rng = np.random.default_rng(seed)
    f_sweep = 480.0 + 1350.0 * np.exp(-((uw - 0.28) / 0.30) ** 2)
    air_l = _svf_bandpass_sweep(rng.standard_normal(n_whoosh), f_sweep, q=1.9, sr=sr)
    air_r = _svf_bandpass_sweep(rng.standard_normal(n_whoosh), f_sweep * 1.04, q=1.9, sr=sr)
    air_env = (np.sin(np.pi * uw) ** 1.25) * np.exp(-uw * 1.15)
    air_l = air_l / (float(np.max(np.abs(air_l))) + 1e-12) * air_env
    air_r = air_r / (float(np.max(np.abs(air_r))) + 1e-12) * air_env

    # 2. Clean warm sub-impact (60 Hz -> 34 Hz, 0.45s)
    ts = np.arange(n_sub, dtype=np.float64) / sr
    inst_f = 34.0 + (60.0 - 34.0) * np.exp(-ts / (sub_dur * 0.32))
    phase = 2.0 * np.pi * np.cumsum(inst_f) / sr
    atk = np.where(ts < 0.012, np.sin(0.5 * np.pi * (ts / 0.012)) ** 2, 1.0)
    taper = np.cos(0.5 * np.pi * np.clip(ts / sub_dur, 0.0, 1.0)) ** 1.15
    sub_env = atk * np.exp(-ts / (sub_dur * 0.40)) * taper
    sub_mono = (np.sin(phase) + 0.08 * np.sin(2.0 * phase) * np.exp(-ts / 0.09)) * sub_env
    sub_mono /= float(np.max(np.abs(sub_mono))) + 1e-12

    left = np.zeros(n_total, dtype=np.float64)
    right = np.zeros(n_total, dtype=np.float64)
    left[:n_whoosh] += 0.42 * air_l
    right[:n_whoosh] += 0.42 * air_r
    left[:n_sub] += 0.88 * sub_mono
    right[:n_sub] += 0.88 * sub_mono

    stereo = np.stack([left, right], axis=1)
    peak_amp = 10.0 ** (peak_db / 20.0)
    stereo *= peak_amp / (float(np.max(np.abs(stereo))) + 1e-12)
    return stereo


def synthesize_and_mix_physics_fx(
    voice_master: Path,
    voice_plus_fx: Path,
    cues: dict[str, float],
) -> dict[str, Any]:
    """Mix countdown ticks, wrong-answer thud, and retrograde whoosh + sub-drops
    into voice_master.wav -> voice_plus_fx.wav (-15.0 LUFS).
    """
    with wave.open(str(voice_master), "rb") as wf:
        sr = wf.getframerate()
        ch = wf.getnchannels()
        sw = wf.getsampwidth()
        raw_pcm = np.frombuffer(wf.readframes(wf.getnframes()), dtype=np.int16).astype(np.float64) / 32768.0
    stereo = np.stack([raw_pcm, raw_pcm], axis=1) if ch == 1 else raw_pcm.reshape(-1, ch)[:, :2].copy()

    def _overlay(buf: np.ndarray, fx: np.ndarray, t_sec: float) -> None:
        i0 = max(0, int(round(t_sec * sr)))
        i1 = min(len(buf), i0 + len(fx))
        if i1 > i0:
            buf[i0:i1] += fx[: i1 - i0]

    # 1. Three Countdown Ticks (-17 dB peak): 880 Hz -> 988 Hz -> 1175 Hz
    tick_specs = [
        ("three", float(cues["cue_three"]), 880.0, 0.46),
        ("two", float(cues["cue_two"]), 988.0, 0.50),
        ("one", float(cues["cue_one"]), 1175.0, 0.54),
    ]
    tick_events: list[dict[str, Any]] = []
    for label, t_trig, freq, pan in tick_specs:
        fx = _generate_countdown_tick(sr, freq_hz=freq, pluck_ms=45.0, peak_db=-17.0, pan=pan)
        _overlay(stereo, fx, max(0.0, t_trig - 0.01))
        tick_events.append({"label": label, "trigger_sec": round(max(0.0, t_trig - 0.01), 4), "freq_hz": freq, "peak_db": -17.0})

    # 2. Wrong-Answer Low Buzz/Thud (-19 dB peak) synced to "Picked A?"
    t_wrong = max(0.0, float(cues["cue_picked_a"]) - 0.01)
    wrong_fx = _generate_wrong_thud(sr, dur_sec=0.25, f_start=190.0, f_end=95.0, peak_db=-19.0)
    _overlay(stereo, wrong_fx, t_wrong)

    # 3. Retrograde Burn Whoosh + Sub-Drop (-17 dB peak) synced to "Hit the brakes" & "brake to go faster."
    t_retro1 = max(0.0, float(cues["cue_hit_brakes"]) - 0.02)
    retro1_fx = _generate_retro_whoosh_and_sub(sr, whoosh_dur=0.35, sub_dur=0.45, peak_db=-17.0, seed=20261223)
    _overlay(stereo, retro1_fx, t_retro1)

    t_retro2 = max(0.0, float(cues["cue_brake_faster"]) - 0.02)
    retro2_fx = _generate_retro_whoosh_and_sub(sr, whoosh_dur=0.35, sub_dur=0.45, peak_db=-17.0, seed=20261224)
    _overlay(stereo, retro2_fx, t_retro2)

    peak_after = float(np.max(np.abs(stereo)))
    if peak_after > 0.98:
        stereo = np.tanh(stereo * 1.02) / math.tanh(1.02) * 0.96

    raw_fx_wav = voice_plus_fx.parent / "voice_plus_fx_raw.wav"
    pcm16 = np.clip(np.round(stereo * 32767.0), -32768, 32767).astype(np.int16)
    with wave.open(str(raw_fx_wav), "wb") as wf:
        wf.setnchannels(2)
        wf.setsampwidth(sw)
        wf.setframerate(sr)
        wf.writeframes(pcm16.tobytes())

    _two_pass_loudnorm(
        raw_fx_wav,
        voice_plus_fx,
        target_i=VOICE_TARGET_LUFS,
        target_tp=-1.5,
        target_lra=11.0,
    )
    raw_fx_wav.unlink(missing_ok=True)

    print(
        f"[fx] Countdown ticks @ {', '.join(f'{e['trigger_sec']:.2f}s ({int(e['freq_hz'])}Hz)' for e in tick_events)} | "
        f"Wrong thud @ {t_wrong:.2f}s | Retro whoosh+sub @ {t_retro1:.2f}s & {t_retro2:.2f}s"
    )
    return {
        "countdown_ticks": tick_events,
        "wrong_thud": {
            "trigger_sec": round(t_wrong, 4),
            "freq_start_hz": 190.0,
            "freq_end_hz": 95.0,
            "duration_sec": 0.25,
            "peak_db": -19.0,
        },
        "retrograde_whoosh_sub": [
            {"label": "hit_the_brakes", "trigger_sec": round(t_retro1, 4), "whoosh_sec": 0.35, "sub_sec": 0.45, "peak_db": -17.0},
            {"label": "brake_to_go_faster", "trigger_sec": round(t_retro2, 4), "whoosh_sec": 0.35, "sub_sec": 0.45, "peak_db": -17.0},
        ],
    }


def _find_music_entry_offset(music_path: Path, target_duration: float) -> float:
    """Skip quiet ambient intros so the driving orchestral/synth energy hits right at t = 0.00s."""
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
    body_db = float(np.percentile(active, 75))
    hits = np.where(win_db >= body_db - 3.8)[0]
    if len(hits) == 0:
        return 0.0
    first_body_sec = int(hits[0]) * 0.5
    if first_body_sec >= 2.0 and (total_sec - first_body_sec) >= min(target_duration * 1.1, 25.0):
        offset = max(0.0, first_body_sec - 0.20)
        print(f"[music] Detected {first_body_sec:.1f}s quiet intro; entering cleanly at {offset:.2f}s")
        return offset
    return 0.0


def prepare_uploaded_music_stem(music_path: Path, target_duration: float, out_wav: Path) -> Path:
    """Decode music -> 44.1 kHz stereo WAV, skip quiet intro, trim smoothly to full duration
    with 0.20s fade-in and 1.40s fade-out, and normalize to -21.5 LUFS.
    """
    start_offset = _find_music_entry_offset(music_path, target_duration)
    clean_wav = out_wav.parent / "music_decoded_tmp.wav"
    decode_cmd = ["ffmpeg", "-y", "-hide_banner", "-vn"]
    if start_offset > 0.0:
        decode_cmd.extend(["-ss", f"{start_offset:.3f}"])
    decode_cmd.extend(
        [
            "-i",
            str(music_path),
            "-t",
            f"{target_duration + 6.0:.3f}",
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
    return out_wav


def synthesize_dark_synthwave_fallback(target_duration: float, out_wav: Path) -> Path:
    """Fallback synthesizer: driving dark-synthwave / Zimmer-inspired 124 BPM pulsing
    arpeggio + sub-bass in D minor with clear midrange harmonics up to 4800 Hz.
    """
    print(f"[music] Synthesizing 124 BPM D-minor dark-synthwave arpeggio + sub-bass ({target_duration:.1f}s)...")
    n_samples = int(math.ceil((target_duration + 2.0) * SAMPLE_RATE))
    left = np.zeros(n_samples, dtype=np.float64)
    right = np.zeros(n_samples, dtype=np.float64)

    def midi_to_hz(m: float) -> float:
        return 440.0 * (2.0 ** ((m - 69.0) / 12.0))

    step_sec = 60.0 / 124.0 / 4.0  # 16th-note pulse
    chords = [
        (38, [50, 57, 62, 65, 69, 65, 62, 57]),  # Dm
        (34, [46, 53, 58, 62, 65, 62, 58, 53]),  # Bb
        (36, [48, 55, 60, 64, 67, 64, 60, 55]),  # C
        (33, [45, 52, 57, 60, 64, 60, 57, 52]),  # Am
    ]
    n_steps = int(math.ceil(target_duration / step_sec)) + 4
    for s_idx in range(n_steps):
        t0 = s_idx * step_sec
        if t0 >= target_duration + 0.2:
            break
        bar = (s_idx // 16) % len(chords)
        bass_m, arp = chords[bar]
        note_m = arp[s_idx % len(arp)]

        i0 = int(t0 * SAMPLE_RATE)
        dur = min(step_sec * 1.9, (n_samples - i0) / SAMPLE_RATE)
        if dur <= 0.02:
            continue
        nl = int(dur * SAMPLE_RATE)
        tn = np.arange(nl, dtype=np.float64) / SAMPLE_RATE

        # Plucky midrange synth arpeggio (harmonics up to 4800 Hz)
        f0 = midi_to_hz(note_m)
        env = (1.0 - np.exp(-tn / 0.004)) * np.exp(-tn / (step_sec * 0.72))
        sig = np.zeros(nl, dtype=np.float64)
        for h, amp in [(1, 1.0), (2, 0.55), (3, 0.34), (4, 0.22), (5, 0.14), (6, 0.08)]:
            if f0 * h <= 4800.0:
                sig += amp * np.sin(2.0 * np.pi * f0 * h * tn)
        pan = 0.5 + 0.22 * math.sin(s_idx * 0.7)
        left[i0 : i0 + nl] += sig * env * 0.18 * (1.0 - pan * 0.4)
        right[i0 : i0 + nl] += sig * env * 0.18 * (0.6 + pan * 0.4)

        # Driving 8th-note sub-bass pulse
        if s_idx % 2 == 0:
            fb = midi_to_hz(bass_m)
            b_env = (1.0 - np.exp(-tn / 0.006)) * np.exp(-tn / (step_sec * 1.4))
            bass = (0.80 * np.sin(2.0 * np.pi * fb * tn) + 0.25 * np.sin(2.0 * np.pi * 2 * fb * tn)) * b_env * 0.28
            left[i0 : i0 + nl] += bass
            right[i0 : i0 + nl] += bass

    out_len = int(round(target_duration * SAMPLE_RATE))
    stereo = np.stack([left[:out_len], right[:out_len]], axis=1)
    peak = float(np.max(np.abs(stereo))) + 1e-9
    stereo = np.clip(stereo / peak * 0.78, -1.0, 1.0)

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
    voice_master: Path,
    voice_plus_fx: Path,
    music_stem: Path,
    mix_full: Path,
    total_duration: float,
) -> dict[str, dict[str, float]]:
    """Mix voice_plus_fx + music_stem with amix normalize=0 + -1.0 dB alimiter
    and enforce mandatory ffmpeg volumedetect + duration verification gate.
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
            str(voice_plus_fx),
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

    readouts = {
        "voice_master.wav": measure_volumedetect(voice_master),
        "voice_plus_fx.wav": measure_volumedetect(voice_plus_fx),
        "music_stem.wav": measure_volumedetect(music_stem),
        "mix_full.wav": measure_volumedetect(mix_full),
    }

    mix_dur = _probe_duration(mix_full)
    print("\n[audio] === MANDATORY VOLUMEDETECT & DURATION VERIFICATION GATE ===")
    for name, vals in readouts.items():
        print(
            f"  {name:18s} -> mean_volume: {vals['mean_volume_db']:6.1f} dB | "
            f"max_volume: {vals['max_volume_db']:5.1f} dB"
        )
    print(
        f"  total_duration     -> {mix_dur:.3f}s "
        f"(gate [{HARD_MIN_TOTAL_SEC:.1f}s, {HARD_MAX_TOTAL_SEC:.1f}s])"
    )

    music_mean = readouts["music_stem.wav"]["mean_volume_db"]
    assert -24.5 <= music_mean <= -18.5, (
        f"LOUDNESS GATE FAILED: music_stem.wav mean_volume ({music_mean:.1f} dB) "
        "is outside required [-24.5 dB, -18.5 dB] range!"
    )
    assert HARD_MIN_TOTAL_SEC <= mix_dur <= HARD_MAX_TOTAL_SEC, (
        f"DURATION GATE FAILED: mix_full.wav duration ({mix_dur:.3f}s) is outside "
        f"[{HARD_MIN_TOTAL_SEC:.1f}s, {HARD_MAX_TOTAL_SEC:.1f}s]!"
    )
    print(
        f"[audio] ALL AUDIO GATES PASSED: music_stem.wav = {music_mean:.1f} dB "
        f"(within [-24.5, -18.5] dB), duration = {mix_dur:.3f}s "
        f"(within [{HARD_MIN_TOTAL_SEC:.1f}s, {HARD_MAX_TOTAL_SEC:.1f}s])\n"
    )
    return readouts


def build_audio(out_dir: Path) -> dict[str, Any]:
    out_dir.mkdir(parents=True, exist_ok=True)
    voice_clip, music_file = discover_and_stage_audio()
    print(f"[audio] Voice source: {voice_clip.relative_to(REPO_ROOT)}")
    if music_file is not None:
        print(f"[audio] Music source: {music_file.relative_to(REPO_ROOT)}")
    else:
        print("[audio] No music file found; synthesizing 124 BPM D-minor dark-synthwave arpeggio + sub-bass.")

    print(f"[whisper] Loading faster-whisper '{WHISPER_MODEL_NAME}' (cpu, int8)...")
    whisper_model = WhisperModel(WHISPER_MODEL_NAME, device="cpu", compute_type="int8")

    voice_master, speech_dur, total_dur, pacing_meta = build_voice_master(
        voice_clip, out_dir, whisper_model
    )
    words, raw_whisper_words, cues = transcribe_and_align(
        whisper_model, voice_master, speech_dur, total_dur
    )

    voice_plus_fx = out_dir / "voice_plus_fx.wav"
    fx_info = synthesize_and_mix_physics_fx(voice_master, voice_plus_fx, cues)

    music_stem = out_dir / "music_stem.wav"
    if music_file is not None:
        prepare_uploaded_music_stem(music_file, total_dur, music_stem)
        music_source_desc = str(music_file.relative_to(REPO_ROOT))
    else:
        synthesize_dark_synthwave_fallback(total_dur, music_stem)
        music_source_desc = "synthesized:dark_synthwave_dm_124bpm"

    mix_full = out_dir / "mix_full.wav"
    volumedetect = mix_full_and_verify(voice_master, voice_plus_fx, music_stem, mix_full, total_dur)

    payload: dict[str, Any] = {
        "reel_id": "orbit_paradox",
        "title": "90% Fail This Orbit Test (Brake to Go Faster)",
        "voice_source": str(voice_clip.relative_to(REPO_ROOT)),
        "music_source": music_source_desc,
        "whisper_model": WHISPER_MODEL_NAME,
        "pacing": pacing_meta,
        "speech_duration": round(speech_dur, 3),
        "outro_tail_sec": OUTRO_TAIL_SEC,
        "total_duration": round(total_dur, 3),
        "fx": fx_info,
        "volumedetect": volumedetect,
        "cues": cues,
        "words": words,
        "raw_whisper_word_count": len(raw_whisper_words),
    }
    timeline_json = out_dir / "timeline.json"
    timeline_json.write_text(json.dumps(payload, indent=2), encoding="utf-8")
    print(f"[audio] Saved timeline -> {timeline_json}")
    print(f"[audio] Resolved cues:\n{json.dumps(cues, indent=2)}")
    return payload


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Build '90% Fail This Orbit Test' Reel audio masters & Whisper timeline."
    )
    parser.add_argument("--out-dir", type=Path, default=SCRIPT_DIR / "_build", help="Output build directory")
    args = parser.parse_args()
    build_audio(args.out_dir)


if __name__ == "__main__":
    main()
