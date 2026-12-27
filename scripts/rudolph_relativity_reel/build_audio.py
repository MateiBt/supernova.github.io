#!/usr/bin/env python3
"""Audio discovery, Whisper alignment, subtle Doppler physics SFX, and loudness mastering
pipeline for the 'Rudolph at 0.6c' Christmas Relativity Instagram Reel (Night 4 tie-in).

Pipeline:
  0. Auto-discovers uploaded voice (`rudolph_voice_1.*`) and music (`rudolph_music.*`,
     `rudolph_*music*.*`, `*cornfield*.*`, `*carol*.*`, or newly uploaded non-voice audio)
     across `scripts/rudolph_relativity_reel/audio/`, `assets/img/`, and `git log -n 5 --name-status`.
     Moves stray audio copies cleanly out of `assets/img/` into `scripts/rudolph_relativity_reel/audio/`.
  1. Uses ONLY the uploaded `rudolph_voice_1.*` voice clip (NO edge-tts fallback).
     Gently trims dead edge silence (`silenceremove` at `-48 dB`), normalizes via two-pass
     EBU R128 (`loudnorm=I=-15:TP=-1.5:LRA=11`), and appends a `2.2s` trailing hold -> `voice_master.wav`.
  2. Runs `faster-whisper` (`small.en`, `compute_type="int8"`, `word_timestamps=True`) on
     `voice_master.wav` and reconciles timestamps against the exact canonical transcript.
  3. Synthesizes two clean, restrained physics SFX (zero harsh noise / zero clipping):
       - Sub-Pulse (`-19 dB` peak): warm sine drop `60 Hz -> 35 Hz`, `0.45s` decay,
         synced to "three hundred twenty-five."
       - Relativistic Doppler Flyby Swoosh (`-20 dB` peak): airy sweeping bandpass noise
         + subtle phase-continuous harmonic pitch sweep `1100 Hz -> 220 Hz` over `0.65s`,
         stereo-panned left-to-right, synced to "passes your house?"
     Mixes both FX into `voice_plus_fx.wav` (-15.0 LUFS, used for IG-music export) and `mix_full.wav`.
  4. Prepares `music_stem.wav` (44.1 kHz stereo WAV, trimmed leading silence, `0.3s` fade-in,
     `1.8s` fade-out, normalized to `-22.5 LUFS`; falls back to `scripts/potd_war_reel/audio/`
     or synthesized D-minor 76 BPM Interstellar-style felt-piano + warm string pad if absent).
  5. Mixes via `amix=inputs=2:duration=longest:normalize=0` + gentle `-1.0 dB` `alimiter`.
  6. Enforces mandatory `ffmpeg -af volumedetect` verification across all 4 stems and asserts
     `music_stem.wav` mean volume is within `[-25.5 dB, -19.0 dB]`.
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

OUTRO_TAIL_SEC = 1.10
PAUSE_DETECT_THRESHOLD_DB = -46.0
PAUSE_TRIM_TRIGGER_SEC = 0.30
PAUSE_TARGET_SEC = 0.15
PRE_WAIT_PAUSE_TARGET_SEC = 0.35
ATEMPO_MIN = 1.26
ATEMPO_MAX = 1.32
TARGET_SPEECH_SEC = 20.50

VOICE_TARGET_LUFS = -15.0
MUSIC_TARGET_LUFS = -22.5
MUSIC_FADE_IN_SEC = 0.30
MUSIC_FADE_OUT_SEC = 1.40
WHISPER_MODEL_NAME = "small.en"

CANONICAL_TRANSCRIPT = (
    "If Santa flew at sixty percent the speed of light, "
    "Rudolph's red nose wouldn't even look red. "
    "As the sleigh races toward you, relativity squeezes those six hundred fifty "
    "nanometer light waves right in half, down to three hundred twenty-five. "
    "That's ultraviolet. Completely invisible. "
    "Wait: what color does it turn after he passes your house? "
    "Comment it before scrolling."
)

ALIGN_EQUIV: dict[str, str] = {
    "60": "sixty",
    "percent": "percent",
    "rudolphs": "rudolphs",
    "rudolph": "rudolphs",
    "wouldnt": "wouldnt",
    "thats": "thats",
    "nanometer": "nanometer",
    "nanometers": "nanometer",
    "nm": "nanometer",
    "twentyfive": "twentyfive",
    "ultraviolet": "ultraviolet",
    "uv": "ultraviolet",
    "color": "color",
    "colour": "color",
    "sleigh": "sleigh",
    "slay": "sleigh",
    "toward": "toward",
    "towards": "toward",
    "wait": "wait",
}

SPLIT_COMPOUNDS: dict[str, list[tuple[str, str]]] = {
    "60%": [("sixty", "sixty"), ("percent", "percent")],
    "60percent": [("sixty", "sixty"), ("percent", "percent")],
    "650": [("six", "six"), ("hundred", "hundred"), ("fifty", "fifty")],
    "650nm": [
        ("six", "six"),
        ("hundred", "hundred"),
        ("fifty", "fifty"),
        ("nanometer", "nanometer"),
    ],
    "325": [("three", "three"), ("hundred", "hundred"), ("twenty-five", "twentyfive")],
    "325nm": [
        ("three", "three"),
        ("hundred", "hundred"),
        ("twenty-five", "twentyfive"),
        ("nanometer", "nanometer"),
    ],
    "twenty-five": [("twenty-five", "twentyfive")],
    "twentyfive": [("twenty-five", "twentyfive")],
}

PAIR_MERGES: dict[tuple[str, str], tuple[str, str]] = {
    ("twenty", "five"): ("twenty-five", "twentyfive"),
    ("ultra", "violet"): ("ultraviolet", "ultraviolet"),
    ("nano", "meter"): ("nanometer", "nanometer"),
    ("nano", "meters"): ("nanometer", "nanometer"),
    ("would", "not"): ("wouldn't", "wouldnt"),
    ("that", "is"): ("That's", "thats"),
}

CUES_SPEC: list[tuple[str, list[str]]] = [
    ("cue_sixty_percent", ["sixty", "percent"]),
    ("cue_rudolphs_nose", ["Rudolph's", "red", "nose"]),
    ("cue_wouldnt_look_red", ["wouldn't", "even", "look", "red"]),
    ("cue_as_the_sleigh", ["As", "the", "sleigh"]),
    ("cue_relativity_squeezes", ["relativity", "squeezes"]),
    ("cue_650_nm", ["six", "hundred", "fifty"]),
    ("cue_right_in_half", ["right", "in", "half"]),
    ("cue_325", ["three", "hundred", "twenty-five"]),
    ("cue_ultraviolet", ["That's", "ultraviolet"]),
    ("cue_invisible", ["Completely", "invisible"]),
    ("cue_wait", ["Wait"]),
    ("cue_what_color", ["what", "color"]),
    ("cue_passes_house", ["passes", "your", "house"]),
    ("cue_comment", ["Comment", "it"]),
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
    """Move stray audio from assets/img/ cleanly into scripts/rudolph_relativity_reel/audio/,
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
            print(f"[audio] Removed duplicate stray upload {src.relative_to(REPO_ROOT)} (already staged at {dest.relative_to(REPO_ROOT)})")
        else:
            shutil.move(str(src), str(dest))
            print(f"[audio] Moved stray audio asset {src.relative_to(REPO_ROOT)} -> {dest.relative_to(REPO_ROOT)}")
        return dest

    if src.parent.resolve() == AUDIO_DIR.resolve():
        return src

    # Fallback audio from another folder (read-only copy without modifying other reel dirs)
    return src


def discover_and_stage_audio() -> tuple[Path, Path | None]:
    """Step 0: Discover rudolph_voice_1.* and music across audio/, assets/img/, and recent git commits."""
    AUDIO_DIR.mkdir(parents=True, exist_ok=True)
    assets_img = REPO_ROOT / "assets" / "img"
    git_recent = _scan_git_recent_audio()

    # 1. Discover required voice clip: rudolph_voice_1.(mp3|wav|m4a)
    voice_path: Path | None = None
    for folder in (AUDIO_DIR, assets_img):
        if not folder.exists():
            continue
        for ext in SUPPORTED_AUDIO_EXTS:
            cand = folder / f"rudolph_voice_1{ext}"
            if cand.exists():
                voice_path = _stage_to_audio_dir(cand, cand.name)
                break
        if voice_path is not None:
            break

    if voice_path is None:
        for cand in git_recent:
            if cand.stem.lower() == "rudolph_voice_1":
                voice_path = _stage_to_audio_dir(cand, cand.name)
                break

    if voice_path is None:
        raise FileNotFoundError(
            "Required uploaded voice file `rudolph_voice_1.(mp3|wav|m4a)` not found in "
            f"{AUDIO_DIR}, assets/img/, or recent git commits. (NO edge-tts fallback permitted.)"
        )

    # Clean any stray duplicate rudolph_voice_1.* remaining in assets/img/
    if assets_img.exists():
        for ext in SUPPORTED_AUDIO_EXTS:
            dup = assets_img / f"rudolph_voice_1{ext}"
            if dup.exists() and dup.resolve() != voice_path.resolve():
                dup.unlink()
                print(f"[audio] Cleaned duplicate stray voice file {dup.relative_to(REPO_ROOT)}")

    # 2. Discover music clip
    music_path: Path | None = None
    music_patterns = [
        "rudolph_music.*",
        "rudolph*music*.*",
        "*cornfield*.*",
        "*carol*.*",
    ]

    # 2a. Already staged in scripts/rudolph_relativity_reel/audio/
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

    # 2b. Stray upload in assets/img/ matching patterns or any non-voice audio file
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
            # Any newly uploaded non-voice audio in assets/img/
            for cand in sorted(assets_img.iterdir()):
                if (
                    cand.is_file()
                    and cand.suffix.lower() in SUPPORTED_AUDIO_EXTS
                    and "voice" not in cand.stem.lower()
                ):
                    stray_candidates.append(cand)
        if stray_candidates:
            chosen = stray_candidates[0]
            target_name = f"rudolph_music{chosen.suffix.lower()}"
            music_path = _stage_to_audio_dir(chosen, target_name)

    # 2c. Recent git commits (non-voice audio inside assets/img/ or rudolph folder)
    if music_path is None:
        for cand in git_recent:
            if (
                cand.resolve() != voice_path.resolve()
                and "voice" not in cand.stem.lower()
                and (
                    cand.parent.resolve() == assets_img.resolve()
                    or "rudolph" in cand.name.lower()
                    or "cornfield" in cand.name.lower()
                    or "carol" in cand.name.lower()
                )
            ):
                target_name = f"rudolph_music{cand.suffix.lower()}"
                music_path = _stage_to_audio_dir(cand, target_name)
                break

    # 2d. Fallback: check scripts/potd_war_reel/audio/ (read-only)
    if music_path is None:
        potd_war_audio = REPO_ROOT / "scripts" / "potd_war_reel" / "audio"
        if potd_war_audio.exists():
            for cand in sorted(potd_war_audio.iterdir()):
                if cand.is_file() and cand.suffix.lower() in SUPPORTED_AUDIO_EXTS and "music" in cand.stem.lower():
                    music_path = cand
                    print(f"[audio] Reusing fallback music track: {cand.relative_to(REPO_ROOT)}")
                    break

    return voice_path, music_path


def _find_raw_wait_time(model: WhisperModel, wav_path: Path) -> float | None:
    """Locate the end time of 'Wait' in the raw trimmed clip (immune to Whisper absorbing
    the preceding pause into w.start) so the silent beat right before 'Wait:' is preserved.
    """
    audio16 = _load_16k_mono_f32(wav_path)
    segs, _ = model.transcribe(
        audio16,
        word_timestamps=True,
        vad_filter=False,
        initial_prompt=CANONICAL_TRANSCRIPT,
    )
    for seg in segs:
        if not seg.words:
            continue
        for w in seg.words:
            if _norm_token(w.word) == "wait":
                return float(w.end)
    return None


def _tighten_internal_pauses(
    in_wav: Path,
    out_wav: Path,
    raw_wait_end_sec: float | None,
) -> tuple[float, list[dict[str, Any]]]:
    """Trim internal dead pauses > 0.30s down to exact post-atempo targets (0.15s standard,
    0.35s right before 'Wait:') with 18ms raised-cosine crossfades, and compute optimal
    pitch-preserving atempo within [1.26, 1.32] to hit 19.5s - 21.0s spoken narration.
    """
    with wave.open(str(in_wav), "rb") as wf:
        sr = wf.getframerate()
        ch = wf.getnchannels()
        sw = wf.getsampwidth()
        raw_pcm = np.frombuffer(wf.readframes(wf.getnframes()), dtype=np.int16).astype(np.float64) / 32768.0
    stereo = np.stack([raw_pcm, raw_pcm], axis=1) if ch == 1 else raw_pcm.reshape(-1, ch)[:, :2]
    n_samples = len(stereo)
    mono = stereo.mean(axis=1)

    hop = int(round(0.010 * sr))  # 10ms RMS analysis bins
    n_bins = n_samples // hop
    frames = mono[: n_bins * hop].reshape(n_bins, hop)
    rms_db = 10.0 * np.log10(np.mean(frames * frames, axis=1) + 1e-12)
    is_silent = rms_db < PAUSE_DETECT_THRESHOLD_DB

    # Find contiguous internal silent runs strictly inside the clip (excluding leading/trailing edges)
    pauses: list[tuple[float, float]] = []
    i = 0
    while i < n_bins:
        if not is_silent[i]:
            i += 1
            continue
        j = i
        while j < n_bins and is_silent[j]:
            j += 1
        st_sec = i * 0.010
        en_sec = j * 0.010
        dur = en_sec - st_sec
        if i > 2 and j < n_bins - 2 and dur > PAUSE_TRIM_TRIGGER_SEC:
            pauses.append((st_sec, en_sec))
        i = j

    # Identify the pause sitting immediately before "Wait:" (latest pause ending <= raw_wait_end_sec)
    pre_wait_idx = -1
    if raw_wait_end_sec is not None and pauses:
        best_dist = 1e9
        for idx, (st_sec, en_sec) in enumerate(pauses):
            if en_sec <= raw_wait_end_sec + 0.05:
                dist = raw_wait_end_sec - en_sec
                if 0.0 <= dist <= 0.75 and dist < best_dist:
                    best_dist = dist
                    pre_wait_idx = idx

    # Compute exact atempo in [ATEMPO_MIN, ATEMPO_MAX] so post-tempo speech hits ~TARGET_SPEECH_SEC
    raw_total_sec = n_samples / float(sr)
    sum_pause_raw = sum(en - st for st, en in pauses)
    active_dur = raw_total_sec - sum_pause_raw
    pause_targets_final = [
        PRE_WAIT_PAUSE_TARGET_SEC if idx == pre_wait_idx else PAUSE_TARGET_SEC
        for idx in range(len(pauses))
    ]
    sum_pause_final = sum(pause_targets_final)
    solved_atempo = active_dur / max(TARGET_SPEECH_SEC - sum_pause_final, 12.0)
    atempo = max(ATEMPO_MIN, min(ATEMPO_MAX, round(solved_atempo, 3)))

    # Splice each oversized pause cleanly down to (target_final * atempo) using 18ms raised-cosine crossfade
    xfade_n = int(round(0.018 * sr))
    segments: list[np.ndarray] = []
    cursor = 0
    pause_log: list[dict[str, Any]] = []

    for idx, ((st_sec, en_sec), target_final) in enumerate(zip(pauses, pause_targets_final)):
        keep_raw = min(en_sec - st_sec, target_final * atempo)
        cut_raw = (en_sec - st_sec) - keep_raw
        if cut_raw <= 0.02:
            continue
        # Preserve half the kept silence at the left edge (natural decay) and half at right edge (breath)
        cut_start_sec = st_sec + keep_raw * 0.50
        cut_end_sec = en_sec - keep_raw * 0.50
        c0 = max(cursor, int(round(cut_start_sec * sr)))
        c1 = min(n_samples, int(round(cut_end_sec * sr)))
        if c1 <= c0 + xfade_n:
            continue
        segments.append(stereo[cursor:c0])
        cursor = c1
        pause_log.append(
            {
                "raw_start": round(st_sec, 3),
                "raw_end": round(en_sec, 3),
                "raw_dur": round(en_sec - st_sec, 3),
                "final_dur": round(target_final, 3),
                "is_pre_wait": idx == pre_wait_idx,
            }
        )
    segments.append(stereo[cursor:])

    # Concatenate segments with smooth raised-cosine crossfades (zero clicks)
    if len(segments) == 1:
        tight = segments[0]
    else:
        pieces: list[np.ndarray] = [segments[0]]
        for nxt in segments[1:]:
            prev = pieces[-1]
            ov = min(xfade_n, len(prev) // 2, len(nxt) // 2)
            if ov > 4:
                u = np.linspace(0.0, 1.0, ov, dtype=np.float64)[:, None]
                fade_out = 0.5 * (1.0 + np.cos(np.pi * u))
                fade_in = 1.0 - fade_out
                blended = prev[-ov:] * fade_out + nxt[:ov] * fade_in
                pieces[-1] = prev[:-ov]
                pieces.append(blended)
                pieces.append(nxt[ov:])
            else:
                pieces.append(nxt)
        tight = np.concatenate(pieces, axis=0)

    pcm16 = np.clip(np.round(tight * 32767.0), -32768, 32767).astype(np.int16)
    with wave.open(str(out_wav), "wb") as wf:
        wf.setnchannels(2)
        wf.setsampwidth(sw)
        wf.setframerate(sr)
        wf.writeframes(pcm16.tobytes())

    print(
        f"[audio] Tightened {len(pause_log)} internal pauses (>0.30s -> 0.15s, pre-Wait -> 0.35s): "
        f"{raw_total_sec:.3f}s -> {len(tight)/sr:.3f}s pre-tempo | solved atempo={atempo:.3f}"
    )
    for pl in pause_log:
        tag = " [PRE-WAIT BEAT]" if pl["is_pre_wait"] else ""
        print(f"        pause {pl['raw_start']:.2f}s..{pl['raw_end']:.2f}s ({pl['raw_dur']:.2f}s) -> {pl['final_dur']:.2f}s{tag}")
    return atempo, pause_log


def build_voice_master(
    model: WhisperModel,
    voice_clip: Path,
    out_dir: Path,
) -> tuple[Path, float, float, float, list[dict[str, Any]]]:
    """Trim dead edge silence, tighten internal pauses (>0.30s -> 0.15s, pre-Wait -> 0.35s),
    apply pitch-preserving atempo (1.26-1.32x), normalize to -15 LUFS, and append 1.10s hold.
    """
    raw_trimmed_wav = out_dir / "voice_raw_trimmed.wav"
    edge_trim = (
        "silenceremove=start_periods=1:start_threshold=-48dB:start_silence=0.03,"
        "areverse,"
        "silenceremove=start_periods=1:start_threshold=-46dB:start_silence=0.04,"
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
            edge_trim,
            "-ar",
            str(SAMPLE_RATE),
            "-ac",
            "2",
            "-c:a",
            "pcm_s16le",
            str(raw_trimmed_wav),
        ]
    )

    raw_wait_sec = _find_raw_wait_time(model, raw_trimmed_wav)
    print(f"[audio] Raw 'Wait:' onset located at {raw_wait_sec:.3f}s" if raw_wait_sec else "[audio] 'Wait:' not found in pre-scan")

    pauses_trimmed_wav = out_dir / "voice_pauses_trimmed.wav"
    atempo, pause_log = _tighten_internal_pauses(raw_trimmed_wav, pauses_trimmed_wav, raw_wait_sec)

    part_wav = out_dir / "voice_tempo_norm.wav"
    _two_pass_loudnorm(
        pauses_trimmed_wav,
        part_wav,
        target_i=VOICE_TARGET_LUFS,
        target_tp=-1.5,
        target_lra=11.0,
        pre_filter=(
            f"atempo={atempo:.4f},"
            "areverse,silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.03,areverse"
        ),
    )
    speech_dur = _probe_duration(part_wav)
    vd_speech = measure_volumedetect(part_wav)
    print(
        f"[audio] Tightened & tempo-scaled voice ({voice_clip.name}, atempo={atempo:.3f}): "
        f"{speech_dur:.3f}s | mean={vd_speech['mean_volume_db']:.1f} dB, max={vd_speech['max_volume_db']:.1f} dB"
    )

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
    raw_trimmed_wav.unlink(missing_ok=True)
    pauses_trimmed_wav.unlink(missing_ok=True)
    part_wav.unlink(missing_ok=True)

    total_dur = _probe_duration(voice_master)
    print(f"[audio] Built voice_master.wav ({total_dur:.3f}s = {speech_dur:.3f}s voice + {OUTRO_TAIL_SEC:.2f}s hold)")
    assert 19.5 <= speech_dur <= 21.0, f"Spoken narration {speech_dur:.3f}s outside required [19.5, 21.0]s!"
    assert 21.0 <= total_dur <= 22.5, f"Total duration {total_dur:.3f}s outside required [21.0, 22.5]s!"
    return voice_master, speech_dur, total_dur, atempo, pause_log


def _norm_token(word: str) -> str:
    cleaned = re.sub(r"[^a-z0-9]+", "", word.lower())
    return ALIGN_EQUIV.get(cleaned, cleaned)


def _tokenize_canonical(text: str) -> list[dict[str, str]]:
    out: list[dict[str, str]] = []
    for raw in text.split():
        disp = raw.strip()
        if not disp:
            continue
        out.append({"text": disp, "key": _norm_token(disp)})
    return out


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
            clean_alnum = re.sub(r"[^a-z0-9%-]+", "", raw_lc)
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
            else:
                # Also handle hyphenated words like "twenty-five" if Whisper outputs it
                key = _norm_token(piece)
                if key:
                    expanded.append({"text": piece, "key": key, "start": p_st, "end": p_en})

    # Collapse split pairs (e.g., "twenty" + "five" -> "twenty-five", "ultra" + "violet" -> "ultraviolet")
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
                step = max(span_en - span_st, 0.06 * c_len) / c_len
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
        next_t = aligned[run_end]["start"] if run_end < n else max(prev_t + 0.3, speech_duration)
        span = max(next_t - prev_t, 0.08 * (run_end - run_start))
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
        en = max(st + 0.05, float(ts["end"]))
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
            reconciled[idx]["end"] = round(reconciled[idx]["start"] + 0.06, 4)
            reconciled[idx]["duration"] = round(reconciled[idx]["end"] - reconciled[idx]["start"], 4)

    return reconciled


def refine_word_onsets(words: list[dict[str, Any]], voice_master: Path) -> list[dict[str, Any]]:
    """Refine zero-width / post-pause Whisper onset glitches using 10ms RMS energy."""
    with wave.open(str(voice_master), "rb") as wf:
        sr = wf.getframerate()
        ch = wf.getnchannels()
        pcm = np.frombuffer(wf.readframes(wf.getnframes()), dtype=np.int16).astype(np.float64) / 32768.0
    mono = pcm.reshape(-1, ch).mean(axis=1) if ch > 1 else pcm

    hop = int(round(0.010 * sr))
    n_bins = len(mono) // hop
    frames = mono[: n_bins * hop].reshape(n_bins, hop)
    rms_db = 10.0 * np.log10(np.mean(frames * frames, axis=1) + 1e-12)

    def _find_burst(t_lo: float, t_hi: float, thresh_db: float = -36.0) -> tuple[float, float] | None:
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

        # Zero-width word immediately after a pause (e.g., "Comment" after "house?")
        if (
            dur <= 0.08
            and i + 1 < n
            and abs(float(w["start"]) - next_start) <= 0.04
            and (float(w["start"]) - prev_end) > 0.25
        ):
            b_lo = max(0, int(round((prev_end + 0.04) / 0.010)))
            b_hi = min(n_bins, int(round((float(words[i + 1]["end"]) - 0.04) / 0.010)))
            new_st = None
            if b_hi > b_lo + 10:
                seg = rms_db[b_lo:b_hi]
                silent = np.where(seg < -44.0)[0]
                if len(silent) >= 5:
                    last_sil = int(silent[-1])
                    voiced_after = np.where(seg[last_sil:] > -35.0)[0]
                    if len(voiced_after) >= 2:
                        cand_st = (b_lo + last_sil + int(voiced_after[0])) * 0.010
                        if cand_st < float(words[i + 1]["end"]) - 0.14:
                            new_st = cand_st
            if new_st is not None:
                w["start"] = round(new_st, 4)
                split_t = round(max(new_st + 0.24, min(next_start + 0.14, float(words[i + 1]["end"]) - 0.12)), 4)
                w["end"] = split_t
                w["duration"] = round(w["end"] - w["start"], 4)
                words[i + 1]["start"] = split_t
                words[i + 1]["duration"] = round(float(words[i + 1]["end"]) - split_t, 4)
                continue

        # If a short word absorbs a long preceding pause, pull its start forward to voiced energy
        if len(_norm_token(str(w["text"]))) <= 4 and dur >= 0.45:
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
                        if new_st > float(w["start"]) + 0.12 and new_st < float(w["end"]) - 0.06:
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


def transcribe_and_align(
    model: WhisperModel,
    voice_master: Path,
    speech_duration: float,
    total_duration: float,
) -> tuple[list[dict[str, Any]], list[dict[str, Any]], dict[str, float]]:
    print(f"[whisper] Aligning tightened {voice_master.name} with faster-whisper '{WHISPER_MODEL_NAME}' (cpu, int8)...")
    audio16 = _load_16k_mono_f32(voice_master)
    segs, info = model.transcribe(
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
    cues["cue_final_hold"] = round(min(last_word_end + 0.12, total_duration - OUTRO_TAIL_SEC + 0.25), 3)
    cues["speech_duration"] = round(speech_duration, 3)
    cues["total_duration"] = round(total_duration, 3)
    return words, whisper_words, cues


def _generate_sub_pulse(sr: int, dur_sec: float = 0.45, f_start: float = 60.0, f_end: float = 35.0, peak_db: float = -19.0) -> np.ndarray:
    """Warm, tight low-frequency sine drop (60 Hz -> 35 Hz, 0.45s decay, -19 dB peak)."""
    n = int(round(dur_sec * sr))
    t = np.arange(n, dtype=np.float64) / sr
    tau_f = dur_sec * 0.34
    inst_freq = f_end + (f_start - f_end) * np.exp(-t / tau_f)
    phase = 2.0 * np.pi * np.cumsum(inst_freq) / sr

    atk_sec = 0.014
    attack = np.where(t < atk_sec, np.sin(0.5 * np.pi * (t / atk_sec)) ** 2, 1.0)
    tail_taper = np.cos(0.5 * np.pi * np.clip(t / dur_sec, 0.0, 1.0)) ** 1.15
    env = attack * np.exp(-t / (dur_sec * 0.38)) * tail_taper

    raw = (np.sin(phase) + 0.075 * np.sin(2.0 * phase) * np.exp(-t / 0.10)) * env
    peak_amp = 10.0 ** (peak_db / 20.0)
    mono = raw * (peak_amp / (float(np.max(np.abs(raw))) + 1e-12))
    return np.stack([mono, mono], axis=1)


def _svf_bandpass_sweep(x: np.ndarray, freq_hz: np.ndarray, q: float, sr: int) -> np.ndarray:
    """Zero-delay-feedback (Cytomic) 2-pole time-varying bandpass filter for silky noise sweeps."""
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


def _generate_doppler_swoosh(
    sr: int,
    dur_sec: float = 0.65,
    f_high: float = 1100.0,
    f_low: float = 220.0,
    peak_db: float = -20.0,
) -> np.ndarray:
    """Smooth, airy filtered noise + subtle harmonic pitch-sweep descending cleanly
    from 1100 Hz -> 220 Hz over 0.65s, stereo-panned left-to-right (-20 dB peak).
    """
    n = int(round(dur_sec * sr))
    u = np.linspace(0.0, 1.0, n, dtype=np.float64)

    # Smooth relativistic flyby S-curve from 1100 Hz -> 220 Hz (steepest across closest approach)
    raw_s = 0.5 * (1.0 - np.tanh((u - 0.44) / 0.25))
    s_norm = (raw_s - raw_s[-1]) / max(raw_s[0] - raw_s[-1], 1e-12)
    # Blend linear-in-log-frequency S-curve for natural musical pitch glide
    inst_freq = f_low * ((f_high / f_low) ** s_norm)

    # 1. Airy Doppler-filtered noise bed (deterministic seed, zero harshness)
    rng = np.random.default_rng(20261224)
    white = rng.standard_normal(n)
    air_main = _svf_bandpass_sweep(white, inst_freq, q=2.4, sr=sr)
    air_shimmer = _svf_bandpass_sweep(rng.standard_normal(n), inst_freq * 1.65, q=3.0, sr=sr)
    air = air_main / (np.max(np.abs(air_main)) + 1e-12) + 0.28 * (
        air_shimmer / (np.max(np.abs(air_shimmer)) + 1e-12)
    )
    air /= np.max(np.abs(air)) + 1e-12

    # 2. Subtle phase-continuous harmonic Doppler glide
    phase = 2.0 * np.pi * np.cumsum(inst_freq) / sr
    harmonic = (
        0.65 * np.sin(phase)
        + 0.25 * np.sin(0.5 * phase)
        + 0.14 * np.sin(2.0 * phase) * (0.35 + 0.65 * s_norm)
    )
    harmonic /= np.max(np.abs(harmonic)) + 1e-12

    # Smooth whoosh envelope peaking near flyby center (u ≈ 0.42), exact zero at edges
    env = (np.sin(np.pi * u) ** 1.45) * (0.45 + 0.55 * np.exp(-((u - 0.42) / 0.28) ** 2))
    # Gentle edge cosine guards (25ms)
    edge_n = int(round(0.025 * sr))
    if edge_n > 1 and 2 * edge_n < n:
        ramp = 0.5 * (1.0 - np.cos(np.pi * np.linspace(0.0, 1.0, edge_n)))
        env[:edge_n] *= ramp
        env[-edge_n:] *= ramp[::-1]

    mono = (0.64 * air + 0.36 * harmonic) * env

    # Equal-power left-to-right stereo pan (0.10 -> 0.90)
    smooth_u = u * u * (3.0 - 2.0 * u)
    pan_angle = (0.10 + 0.80 * smooth_u) * (0.5 * np.pi)
    left = mono * np.cos(pan_angle)
    right = mono * np.sin(pan_angle)
    stereo = np.stack([left, right], axis=1)

    peak_amp = 10.0 ** (peak_db / 20.0)
    stereo *= peak_amp / (float(np.max(np.abs(stereo))) + 1e-12)
    return stereo


def synthesize_and_mix_physics_fx(
    voice_master: Path,
    voice_plus_fx: Path,
    cues: dict[str, float],
) -> dict[str, Any]:
    """Mix Sub-Pulse (-19 dB at 'three hundred twenty-five') and Doppler Flyby Swoosh
    (-20 dB at 'passes your house?') into voice_master.wav -> voice_plus_fx.wav (-15.0 LUFS).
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

    # 1. Sub-Pulse synced to "three hundred twenty-five."
    t_sub = max(0.0, float(cues["cue_325"]) - 0.02)
    sub_fx = _generate_sub_pulse(sr, dur_sec=0.45, f_start=60.0, f_end=35.0, peak_db=-19.0)
    _overlay(stereo, sub_fx, t_sub)

    # 2. Relativistic Doppler Flyby Swoosh synced to "passes your house?"
    t_swoosh = max(0.0, float(cues["cue_passes_house"]) - 0.06)
    swoosh_fx = _generate_doppler_swoosh(sr, dur_sec=0.65, f_high=1100.0, f_low=220.0, peak_db=-20.0)
    _overlay(stereo, swoosh_fx, t_swoosh)

    # Soft safety ceiling before mastering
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
        f"[fx] Sub-Pulse (60->35 Hz, 0.45s, -19 dB) at t={t_sub:.3f}s | "
        f"Doppler Swoosh (1100->220 Hz, 0.65s L->R, -20 dB) at t={t_swoosh:.3f}s"
    )
    return {
        "sub_pulse": {
            "trigger_sec": round(t_sub, 4),
            "freq_start_hz": 60.0,
            "freq_end_hz": 35.0,
            "duration_sec": 0.45,
            "peak_db": -19.0,
        },
        "doppler_swoosh": {
            "trigger_sec": round(t_swoosh, 4),
            "freq_start_hz": 1100.0,
            "freq_end_hz": 220.0,
            "duration_sec": 0.65,
            "pan": "left_to_right",
            "peak_db": -20.0,
        },
    }


def _find_music_entry_offset(music_path: Path, target_duration: float) -> float:
    """Skip long quiet intros so the music bed enters warmly at t = 0.00s."""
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
    hits = np.where(win_db >= body_db - 7.0)[0]
    if len(hits) == 0:
        return 0.0
    first_body_sec = int(hits[0]) * 0.5
    if first_body_sec >= 2.0 and (total_sec - first_body_sec) >= min(target_duration * 0.8, 35.0):
        offset = max(0.0, first_body_sec - 0.30)
        print(f"[music] Detected {first_body_sec:.1f}s quiet intro; entering cleanly at {offset:.2f}s")
        return offset
    return 0.0


def prepare_uploaded_music_stem(music_path: Path, target_duration: float, out_wav: Path) -> Path:
    """Decode music -> 44.1 kHz stereo WAV, trim leading dead silence, loop/trim to full duration
    with 0.3s fade-in and 1.8s fade-out, and normalize to -22.5 LUFS.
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


def synthesize_interstellar_piano_fallback(target_duration: float, out_wav: Path) -> Path:
    """Fallback synthesizer: atmospheric Interstellar-style felt-piano arpeggio + warm string pad
    in D minor, 76 BPM, harmonics up to 4500 Hz.
    """
    print(f"[music] Synthesizing Interstellar-style D-minor 76 BPM felt-piano + string pad ({target_duration:.1f}s)...")
    n_samples = int(math.ceil((target_duration + 3.0) * SAMPLE_RATE))
    left = np.zeros(n_samples, dtype=np.float64)
    right = np.zeros(n_samples, dtype=np.float64)

    def midi_to_hz(m: float) -> float:
        return 440.0 * (2.0 ** ((m - 69.0) / 12.0))

    beat = 60.0 / 76.0
    progression = [
        ([50, 57, 62, 65], [62, 69, 65, 69, 64, 69, 65, 69]),  # Dm
        ([46, 53, 58, 62], [58, 65, 62, 65, 60, 65, 62, 65]),  # Bbmaj7
        ([48, 55, 60, 64], [60, 67, 64, 67, 62, 67, 64, 67]),  # Csus/add9
        ([45, 52, 57, 64], [57, 64, 60, 64, 59, 64, 60, 64]),  # Am
    ]
    bar_sec = 4.0 * beat
    n_bars = int(math.ceil(target_duration / bar_sec)) + 1

    for bar_idx in range(n_bars):
        pad_notes, arp_notes = progression[bar_idx % len(progression)]
        bar_t0 = bar_idx * bar_sec
        pad_len = int(min(n_samples - int(bar_t0 * SAMPLE_RATE), int((bar_sec + 1.2) * SAMPLE_RATE)))
        if pad_len > 0:
            i0 = int(bar_t0 * SAMPLE_RATE)
            tp = np.arange(pad_len, dtype=np.float64) / SAMPLE_RATE
            env = np.sin(np.pi * np.clip(tp / (bar_sec + 1.15), 0.0, 1.0)) ** 1.3
            pad_l = np.zeros(pad_len, dtype=np.float64)
            pad_r = np.zeros(pad_len, dtype=np.float64)
            for idx_n, m in enumerate(pad_notes):
                f0 = midi_to_hz(m)
                det = 1.0 + (idx_n - 1.5) * 0.0016
                pad_l += 0.055 * (np.sin(2 * np.pi * f0 * tp) + 0.30 * np.sin(2 * np.pi * 2 * f0 * tp))
                pad_r += 0.055 * (np.sin(2 * np.pi * f0 * det * tp) + 0.30 * np.sin(2 * np.pi * 2 * f0 * det * tp))
            left[i0 : i0 + pad_len] += pad_l * env
            right[i0 : i0 + pad_len] += pad_r * env

        for step_idx, m in enumerate(arp_notes):
            note_t0 = bar_t0 + step_idx * (beat * 0.5)
            if note_t0 >= target_duration + 0.2:
                break
            i0 = int(note_t0 * SAMPLE_RATE)
            note_dur = min(2.8, (n_samples - i0) / SAMPLE_RATE)
            if note_dur <= 0.05:
                continue
            nl = int(note_dur * SAMPLE_RATE)
            tn = np.arange(nl, dtype=np.float64) / SAMPLE_RATE
            f0 = midi_to_hz(m)
            attack = 1.0 - np.exp(-tn / 0.012)
            body = np.zeros(nl, dtype=np.float64)
            for h_num, amp, dec in [(1, 1.0, 1.4), (2, 0.45, 1.9), (3, 0.20, 2.5), (4, 0.09, 3.2), (5, 0.04, 4.0)]:
                if f0 * h_num > 4500.0:
                    continue
                body += amp * np.sin(2 * np.pi * f0 * h_num * tn) * np.exp(-tn * dec)
            vel = 0.24 if step_idx % 4 == 0 else 0.17
            pan = 0.5 + 0.18 * math.sin(step_idx * 0.85 + bar_idx)
            sig = body * attack * vel
            left[i0 : i0 + nl] += sig * (1.0 - pan * 0.35)
            right[i0 : i0 + nl] += sig * (0.65 + pan * 0.35)

    rev_l = left.copy()
    rev_r = right.copy()
    for delay_ms, gain in [(67, 0.25), (131, 0.19), (211, 0.14), (331, 0.09)]:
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
    voice_master: Path,
    voice_plus_fx: Path,
    music_stem: Path,
    mix_full: Path,
    total_duration: float,
) -> dict[str, dict[str, float]]:
    """Mix voice_plus_fx + music_stem with amix normalize=0 + -1.0 dB alimiter
    and enforce mandatory ffmpeg volumedetect loudness gate across all 4 stems.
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

    print("\n[audio] === MANDATORY VOLUMEDETECT LOUDNESS VERIFICATION GATE ===")
    for name, vals in readouts.items():
        print(
            f"  {name:18s} -> mean_volume: {vals['mean_volume_db']:6.1f} dB | "
            f"max_volume: {vals['max_volume_db']:5.1f} dB"
        )

    music_mean = readouts["music_stem.wav"]["mean_volume_db"]
    assert -25.5 <= music_mean <= -19.0, (
        f"LOUDNESS GATE FAILED: music_stem.wav mean_volume ({music_mean:.1f} dB) "
        "is outside required [-25.5 dB, -19.0 dB] range!"
    )
    print(
        f"[audio] LOUDNESS GATE PASSED: music_stem.wav mean_volume = {music_mean:.1f} dB "
        "(within [-25.5, -19.0] dB)\n"
    )
    return readouts


def build_audio(out_dir: Path) -> dict[str, Any]:
    out_dir.mkdir(parents=True, exist_ok=True)
    voice_clip, music_file = discover_and_stage_audio()
    print(f"[audio] Voice source: {voice_clip.relative_to(REPO_ROOT)}")
    if music_file is not None:
        print(f"[audio] Music source: {music_file.relative_to(REPO_ROOT)}")
    else:
        print("[audio] No music file found; synthesizing D-minor 76 BPM Interstellar-style felt-piano + pad.")

    print(f"[whisper] Loading faster-whisper '{WHISPER_MODEL_NAME}' (cpu, int8)...")
    model = WhisperModel(WHISPER_MODEL_NAME, device="cpu", compute_type="int8")

    voice_master, speech_dur, total_dur, atempo, pause_log = build_voice_master(model, voice_clip, out_dir)
    words, raw_whisper_words, cues = transcribe_and_align(model, voice_master, speech_dur, total_dur)

    voice_plus_fx = out_dir / "voice_plus_fx.wav"
    fx_info = synthesize_and_mix_physics_fx(voice_master, voice_plus_fx, cues)

    music_stem = out_dir / "music_stem.wav"
    if music_file is not None:
        prepare_uploaded_music_stem(music_file, total_dur, music_stem)
        music_source_desc = str(music_file.relative_to(REPO_ROOT))
    else:
        synthesize_interstellar_piano_fallback(total_dur, music_stem)
        music_source_desc = "synthesized:interstellar_felt_piano_dm_76bpm"

    mix_full = out_dir / "mix_full.wav"
    volumedetect = mix_full_and_verify(voice_master, voice_plus_fx, music_stem, mix_full, total_dur)

    payload: dict[str, Any] = {
        "reel_id": "rudolph_06c",
        "title": "If Santa Flew at 0.6c, Rudolph's Nose Would Turn Invisible",
        "voice_source": str(voice_clip.relative_to(REPO_ROOT)),
        "music_source": music_source_desc,
        "whisper_model": WHISPER_MODEL_NAME,
        "atempo": round(atempo, 4),
        "pauses_trimmed": pause_log,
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
    parser = argparse.ArgumentParser(description="Build Rudolph 0.6c Relativity Reel audio masters & Whisper timeline.")
    parser.add_argument("--out-dir", type=Path, default=SCRIPT_DIR / "_build", help="Output build directory")
    args = parser.parse_args()
    build_audio(args.out_dir)


if __name__ == "__main__":
    main()
