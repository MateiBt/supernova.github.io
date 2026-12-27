#!/usr/bin/env python3
"""Audio auto-discovery, natural 18-19.5s pacing guard, faster-whisper alignment,
subtle solar-plasma physics SFX synthesis, and loudness mastering pipeline for the
"Sunlight Doesn't Take 8 Minutes. It Takes 100,000 Years." Instagram Reel.

Pipeline:
  0. Auto-discovers uploaded voice (`sun_photon_voice_1.(mp3|wav|m4a)` including
     accidental double extensions like `.mp3.mp3`) and music (`sun_photon_music.*`,
     `*paris*.*`, `*memory*.*`, `*time*.*`, or newly added non-voice audio) across
     `scripts/sun_photon_reel/audio/`, `assets/img/`, and `git log -n 5 --name-status`.
     Moves stray uploads cleanly out of `assets/img/` into `scripts/sun_photon_reel/audio/`.
  1. Uses ONLY the uploaded `sun_photon_voice_1.*` voice clip (NO edge-tts fallback).
     - Trims dead edge silence (`silenceremove` threshold `-48 dB`).
     - Tightens internal silences > 0.38s down to 0.20s with clickless 18ms cosine
       crossfades, while preserving a crisp 0.35s dramatic beat right before "Wait".
     - Applies natural pitch-preserving `atempo` only if speech duration D > 18.2s so
       spoken narration lands cleanly in [16.5s, 18.2s] (natural ~155-162 WPM cadence).
     - Two-pass EBU R128 loudness-normalizes to -15.0 LUFS (`TP=-1.5`, `LRA=11`) and
       appends a tight 1.20s trailing hold -> `voice_master.wav` (strictly 17.8s-19.6s).
  2. Runs `faster-whisper` (`small.en`, `compute_type="int8"`, `word_timestamps=True`)
     on `voice_master.wav` and reconciles timestamps against the canonical transcript.
  3. Synthesizes 3 clean, zero-distortion physics SFX in Python:
     - Impact Sub-Drop (-18 dB peak): tight sine drop 62 Hz -> 34 Hz (0.42s) synced to
       first "hundred thousand years."
     - Rapid Plasma Scatter Ticks (-24 dB peak, crystalline): rapid glassy micro-pings
       (1400-2400 Hz, 15ms decay, subtle stereo scatter) fluttering under
       "bounces through plasma in a chaotic random walk".
     - Twist Snap (-18 dB peak): crisp reverse swell + muted percussive snap (0.22s)
       synced precisely to "Wait".
     Mixes all 3 SFX into `voice_plus_fx.wav` (-15.0 LUFS, for IG-music export) and `mix_full.wav`.
  4. Prepares `music_stem.wav` (44.1 kHz stereo WAV, skips quiet intro, 0.20s fade-in,
     1.10s fade-out, normalized to -21.8 LUFS; falls back to synthesized hypnotic 118 BPM
     D-minor dark-electronic pulse + analog synth arpeggio up to 4600 Hz if absent).
  5. Mixes via `amix=inputs=2:duration=longest:normalize=0` + `-1.0 dB` `alimiter`.
  6. Verifies all 4 stems with `ffmpeg -af volumedetect` and asserts:
     - `music_stem.wav` mean_volume in [-24.5 dB, -18.8 dB]
     - `total_duration` <= 19.8s (strictly within 17.8s - 19.6s).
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

OUTRO_TAIL_SEC = 1.20
PAUSE_DETECT_THRESHOLD_DB = -42.0
PAUSE_TRIM_TRIGGER_SEC = 0.38
PAUSE_TARGET_SEC = 0.20
PRE_WAIT_PAUSE_TARGET_SEC = 0.35

SPEECH_MIN_SEC = 16.50
SPEECH_MAX_SEC = 18.20
SPEECH_TARGET_NATURAL_SEC = 17.80
SPEECH_TARGET_COMPRESS_SEC = 18.00
TOTAL_MIN_SEC = 17.80
TOTAL_MAX_SEC = 19.60
HARD_MAX_TOTAL_SEC = 19.80

VOICE_TARGET_LUFS = -15.0
MUSIC_TARGET_LUFS = -21.8
MUSIC_FADE_IN_SEC = 0.20
MUSIC_FADE_OUT_SEC = 1.10
WHISPER_MODEL_NAME = "small.en"

CANONICAL_TRANSCRIPT = (
    "Sunlight doesn't take eight minutes to reach Earth. "
    "It takes a hundred thousand years. "
    "Yes, the surface to Earth is eight minutes twenty. "
    "But deep inside the Sun's core, light bounces through plasma in a chaotic "
    "random walk for a hundred thousand years just to escape. "
    "Wait — is that even the same photon, or a textbook myth? "
    "Argue below."
)

ALIGN_EQUIV: dict[str, str] = {
    "8": "eight",
    "eight": "eight",
    "20": "twenty",
    "twenty": "twenty",
    "doesnt": "doesnt",
    "suns": "suns",
    "sun": "suns",
    "hundred": "hundred",
    "thousand": "thousand",
    "chaotic": "chaotic",
    "photon": "photon",
    "photons": "photon",
    "textbook": "textbook",
    "myth": "myth",
    "argue": "argue",
    "below": "below",
    "wait": "wait",
    "earth": "earth",
}

SPLIT_COMPOUNDS: dict[str, list[tuple[str, str]]] = {
    "100000": [("a", "a"), ("hundred", "hundred"), ("thousand", "thousand")],
    "100,000": [("a", "a"), ("hundred", "hundred"), ("thousand", "thousand")],
    "100k": [("a", "a"), ("hundred", "hundred"), ("thousand", "thousand")],
    "820": [("eight", "eight"), ("twenty", "twenty")],
}

PAIR_MERGES: dict[tuple[str, str], tuple[str, str]] = {
    ("does", "not"): ("doesn't", "doesnt"),
    ("does", "nt"): ("doesn't", "doesnt"),
    ("sun", "s"): ("Sun's", "suns"),
    ("text", "book"): ("textbook", "textbook"),
    ("sun", "light"): ("Sunlight", "sunlight"),
}

CUES_SPEC: list[tuple[str, list[str]]] = [
    ("cue_sunlight", ["Sunlight"]),
    ("cue_eight_minutes", ["eight", "minutes"]),
    ("cue_reach_earth", ["to", "reach", "Earth"]),
    ("cue_it_takes", ["It", "takes"]),
    ("cue_hundred_thousand_1", ["hundred", "thousand", "years"]),
    ("cue_yes_surface", ["Yes", "the", "surface"]),
    ("cue_eight_twenty", ["eight", "minutes", "twenty"]),
    ("cue_deep_inside", ["But", "deep", "inside"]),
    ("cue_suns_core", ["Sun's", "core"]),
    ("cue_light_bounces", ["light", "bounces"]),
    ("cue_bounces_plasma", ["bounces", "through", "plasma"]),
    ("cue_chaotic", ["chaotic"]),
    ("cue_random_walk", ["random", "walk"]),
    ("cue_hundred_thousand_2", ["hundred", "thousand", "years"]),
    ("cue_escape", ["just", "to", "escape"]),
    ("cue_wait", ["Wait"]),
    ("cue_same_photon", ["same", "photon"]),
    ("cue_textbook_myth", ["textbook", "myth"]),
    ("cue_argue_below", ["Argue", "below"]),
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
    """Move stray audio from assets/img/ cleanly into scripts/sun_photon_reel/audio/,
    or return directly if already staged in audio/.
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
            print(f"[audio] Moved stray audio asset {src.relative_to(REPO_ROOT)} -> {dest.relative_to(REPO_ROOT)}")
        return dest

    if src.parent.resolve() == AUDIO_DIR.resolve():
        if src.name != dest_name:
            shutil.move(str(src), str(dest))
            print(f"[audio] Normalized filename {src.name} -> {dest.name}")
            return dest
        return src

    return src


def _is_voice_candidate(p: Path) -> bool:
    """Match sun_photon_voice_1.(mp3|wav|m4a) including accidental double extension like .mp3.mp3."""
    if not p.is_file() or p.suffix.lower() not in SUPPORTED_AUDIO_EXTS:
        return False
    name_lc = p.name.lower()
    return name_lc.startswith("sun_photon_voice_1.")


def discover_and_stage_audio() -> tuple[Path, Path | None]:
    """Step 0: Auto-discover sun_photon_voice_1.* and music across audio/, assets/img/, and recent git log."""
    AUDIO_DIR.mkdir(parents=True, exist_ok=True)
    assets_img = REPO_ROOT / "assets" / "img"
    git_recent = _scan_git_recent_audio()

    # 1. Discover required voice clip: sun_photon_voice_1.(mp3|wav|m4a) (also supports .mp3.mp3)
    voice_path: Path | None = None
    for folder in (AUDIO_DIR, assets_img):
        if not folder.exists():
            continue
        for cand in sorted(folder.iterdir()):
            if _is_voice_candidate(cand):
                clean_name = f"sun_photon_voice_1{cand.suffix.lower()}"
                voice_path = _stage_to_audio_dir(cand, clean_name)
                break
        if voice_path is not None:
            break

    if voice_path is None:
        for cand in git_recent:
            if _is_voice_candidate(cand):
                clean_name = f"sun_photon_voice_1{cand.suffix.lower()}"
                voice_path = _stage_to_audio_dir(cand, clean_name)
                break

    if voice_path is None:
        raise FileNotFoundError(
            "Required uploaded voice file `sun_photon_voice_1.(mp3|wav|m4a)` not found in "
            f"{AUDIO_DIR}, assets/img/, or recent git commits. (NO edge-tts fallback permitted.)"
        )

    # Clean any duplicate stray voice files remaining in assets/img/
    if assets_img.exists():
        for cand in sorted(assets_img.iterdir()):
            if _is_voice_candidate(cand) and cand.resolve() != voice_path.resolve():
                cand.unlink()
                print(f"[audio] Cleaned duplicate stray voice file {cand.relative_to(REPO_ROOT)}")

    # 2. Discover music clip
    music_path: Path | None = None
    music_patterns = [
        "sun_photon_music.*",
        "sun_photon*music*.*",
        "*paris*.*",
        "*memory*.*",
        "*time*.*",
    ]

    # 2a. Already staged in scripts/sun_photon_reel/audio/
    for pat in music_patterns:
        for cand in sorted(AUDIO_DIR.iterdir()):
            if (
                cand.is_file()
                and cand.suffix.lower() in SUPPORTED_AUDIO_EXTS
                and cand.resolve() != voice_path.resolve()
                and "voice" not in cand.stem.lower()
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
            for cand in sorted(assets_img.iterdir()):
                if (
                    cand.is_file()
                    and cand.suffix.lower() in SUPPORTED_AUDIO_EXTS
                    and "voice" not in cand.stem.lower()
                ):
                    stray_candidates.append(cand)
        if stray_candidates:
            chosen = stray_candidates[0]
            target_name = f"sun_photon_music{chosen.suffix.lower()}"
            music_path = _stage_to_audio_dir(chosen, target_name)

    # 2c. Recent git commits (non-voice audio inside assets/img/ or sun_photon folder)
    if music_path is None:
        for cand in git_recent:
            if (
                cand.resolve() != voice_path.resolve()
                and "voice" not in cand.stem.lower()
                and (
                    cand.parent.resolve() == assets_img.resolve()
                    or "sun_photon" in cand.name.lower()
                    or "paris" in cand.name.lower()
                    or "memory" in cand.name.lower()
                    or "time" in cand.name.lower()
                )
            ):
                target_name = f"sun_photon_music{cand.suffix.lower()}"
                music_path = _stage_to_audio_dir(cand, target_name)
                break

    # Clean any stray duplicate sun_photon_music.* left in assets/img/
    if assets_img.exists() and music_path is not None:
        for cand in sorted(assets_img.iterdir()):
            if (
                cand.is_file()
                and cand.suffix.lower() in SUPPORTED_AUDIO_EXTS
                and "voice" not in cand.stem.lower()
                and cand.resolve() != music_path.resolve()
                and any(fnmatch.fnmatch(cand.name.lower(), p) for p in music_patterns)
            ):
                cand.unlink()
                print(f"[audio] Cleaned duplicate stray music file {cand.relative_to(REPO_ROOT)}")

    return voice_path, music_path


def _norm_token(word: str) -> str:
    cleaned = re.sub(r"[^a-z0-9]+", "", word.lower())
    return ALIGN_EQUIV.get(cleaned, cleaned)


def _find_raw_wait_time(model: WhisperModel, wav_path: Path) -> float | None:
    """Locate the end time of 'Wait' in the edge-trimmed raw voice clip so the
    0.35s dramatic pause right before 'Wait' is strictly preserved.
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


def _tighten_internal_pauses_and_solve_tempo(
    in_wav: Path,
    out_wav: Path,
    raw_wait_end_sec: float | None,
) -> tuple[float, float, list[dict[str, Any]]]:
    """Trim internal silences > 0.38s down to 0.20s (while preserving a crisp 0.35s
    dramatic beat right before 'Wait') with clickless 18ms raised-cosine crossfades.
    Then solve the minimum pitch-preserving `atempo` so spoken narration lands naturally
    in [16.5s, 18.2s] (atempo=1.00 if D <= 18.2s; min(1.16, D/17.8) if D <= 20.6s;
    gentle natural cadence up to 1.34x if raw voiceover exceeds 20.6s so total duration
    stays strictly within 17.8s - 19.6s / <= 19.8s).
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

    # Find contiguous internal silent runs > 0.38s strictly inside the clip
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

    # Identify the pause immediately before "Wait" (latest pause ending <= raw_wait_end_sec)
    pre_wait_idx = -1
    if raw_wait_end_sec is not None and pauses:
        best_dist = 1e9
        for idx, (st_sec, en_sec) in enumerate(pauses):
            if en_sec <= raw_wait_end_sec + 0.05:
                dist = raw_wait_end_sec - en_sec
                if 0.0 <= dist <= 0.75 and dist < best_dist:
                    best_dist = dist
                    pre_wait_idx = idx

    raw_total_sec = n_samples / float(sr)
    sum_pause_raw = sum(en - st for st, en in pauses)
    active_dur = raw_total_sec - sum_pause_raw

    pause_targets_final = [
        PRE_WAIT_PAUSE_TARGET_SEC if idx == pre_wait_idx else PAUSE_TARGET_SEC
        for idx in range(len(pauses))
    ]
    sum_pause_final = sum(pause_targets_final)
    est_trimmed_1x = active_dur + sum_pause_final

    if est_trimmed_1x <= SPEECH_MAX_SEC:
        atempo = 1.00
    elif est_trimmed_1x <= 20.65:
        atempo = round(min(1.16, est_trimmed_1x / SPEECH_TARGET_NATURAL_SEC), 4)
    else:
        # Deliberate slow recording (> 20.65s): solve minimum pitch-preserving atempo
        # so spoken narration hits ~18.00s (~160 WPM natural pace) and total <= 19.6s.
        atempo = round(min(1.34, active_dur / max(SPEECH_TARGET_COMPRESS_SEC - sum_pause_final, 14.0)), 4)

    # Splice each oversized pause down to (target_final * atempo) so AFTER atempo
    # it equals exact target_final (0.20s general, 0.35s right before "Wait").
    xfade_n = int(round(0.018 * sr))
    segments: list[np.ndarray] = []
    cursor = 0
    pause_log: list[dict[str, Any]] = []

    for idx, ((st_sec, en_sec), target_final) in enumerate(zip(pauses, pause_targets_final)):
        keep_raw = min(en_sec - st_sec, target_final * atempo)
        cut_raw = (en_sec - st_sec) - keep_raw
        if cut_raw <= 0.015:
            pause_log.append(
                {
                    "raw_start": round(st_sec, 3),
                    "raw_end": round(en_sec, 3),
                    "raw_dur": round(en_sec - st_sec, 3),
                    "final_dur": round((en_sec - st_sec) / atempo, 3),
                    "is_pre_wait": idx == pre_wait_idx,
                    "trimmed": False,
                }
            )
            continue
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
                "trimmed": True,
            }
        )
    segments.append(stereo[cursor:])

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

    pre_tempo_dur = len(tight) / float(sr)
    print(
        f"[audio] Pause guard (>0.38s -> 0.20s, pre-Wait -> 0.35s): "
        f"{raw_total_sec:.3f}s -> {pre_tempo_dur:.3f}s pre-tempo | solved atempo={atempo:.4f}"
    )
    for pl in pause_log:
        tag = " [PRE-WAIT 0.35s BEAT]" if pl["is_pre_wait"] else ""
        print(
            f"        pause {pl['raw_start']:.2f}s..{pl['raw_end']:.2f}s ({pl['raw_dur']:.2f}s) "
            f"-> {pl['final_dur']:.2f}s final{tag}"
        )
    return pre_tempo_dur, atempo, pause_log


def build_voice_master(
    model: WhisperModel,
    voice_clip: Path,
    out_dir: Path,
) -> tuple[Path, float, float, float, float, list[dict[str, Any]]]:
    """Trim dead edges (-48 dB), tighten pauses > 0.38s -> 0.20s (pre-Wait -> 0.35s),
    apply natural pitch-preserving atempo if needed, normalize to -15 LUFS, and append 1.20s hold.
    """
    raw_trimmed_wav = out_dir / "voice_raw_trimmed.wav"
    edge_trim = (
        "silenceremove=start_periods=1:start_threshold=-48dB:start_silence=0.03,"
        "areverse,"
        "silenceremove=start_periods=1:start_threshold=-48dB:start_silence=0.04,"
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
    print(
        f"[audio] Raw 'Wait' end located at {raw_wait_sec:.3f}s"
        if raw_wait_sec is not None
        else "[audio] 'Wait' not found in pre-scan"
    )

    pauses_trimmed_wav = out_dir / "voice_pauses_trimmed.wav"
    pre_tempo_dur, atempo, pause_log = _tighten_internal_pauses_and_solve_tempo(
        raw_trimmed_wav, pauses_trimmed_wav, raw_wait_sec
    )

    part_wav = out_dir / "voice_tempo_norm.wav"
    pre_chain_parts: list[str] = []
    if abs(atempo - 1.0) > 1e-4:
        pre_chain_parts.append(f"atempo={atempo:.4f}")
    pre_chain_parts.append(
        "areverse,silenceremove=start_periods=1:start_threshold=-46dB:start_silence=0.03,areverse"
    )
    _two_pass_loudnorm(
        pauses_trimmed_wav,
        part_wav,
        target_i=VOICE_TARGET_LUFS,
        target_tp=-1.5,
        target_lra=11.0,
        pre_filter=",".join(pre_chain_parts),
    )
    speech_dur = _probe_duration(part_wav)
    vd_speech = measure_volumedetect(part_wav)
    print(
        f"[audio] Mastered voice ({voice_clip.name}, atempo={atempo:.4f}): "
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
    print(
        f"[audio] Built voice_master.wav ({total_dur:.3f}s = {speech_dur:.3f}s speech + {OUTRO_TAIL_SEC:.2f}s hold)"
    )
    assert SPEECH_MIN_SEC <= speech_dur <= SPEECH_MAX_SEC, (
        f"Spoken narration {speech_dur:.3f}s outside required [{SPEECH_MIN_SEC}, {SPEECH_MAX_SEC}]s!"
    )
    assert TOTAL_MIN_SEC <= total_dur <= TOTAL_MAX_SEC, (
        f"Total duration {total_dur:.3f}s outside required [{TOTAL_MIN_SEC}, {TOTAL_MAX_SEC}]s!"
    )
    return voice_master, pre_tempo_dur, speech_dur, total_dur, atempo, pause_log


def _tokenize_canonical(text: str) -> list[dict[str, str]]:
    """Tokenize canonical transcript, ignoring standalone punctuation like '—'."""
    out: list[dict[str, str]] = []
    for raw in text.split():
        disp = raw.strip()
        if not disp:
            continue
        key = _norm_token(disp)
        if not key:
            continue
        out.append({"text": disp, "key": key})
    return out


def _expand_whisper_words(raw_words: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """Normalize Whisper tokens (handling '100' + ',000' -> 'a hundred thousand', '8' -> 'eight', '20' -> 'twenty')."""
    # Pre-pass: combine Whisper's split number pair ("100", ",000") cleanly
    collapsed: list[dict[str, Any]] = []
    i = 0
    n_raw = len(raw_words)
    while i < n_raw:
        cur = raw_words[i]
        cur_txt = cur["text"].strip()
        cur_num = re.sub(r"[^a-z0-9]+", "", cur_txt.lower())
        if i + 1 < n_raw:
            nxt = raw_words[i + 1]
            nxt_txt = nxt["text"].strip()
            nxt_num = re.sub(r"[^a-z0-9]+", "", nxt_txt.lower())
            if cur_num == "100" and nxt_num == "000":
                prev_was_a = bool(collapsed and _norm_token(collapsed[-1]["text"]) == "a")
                st = float(cur["start"])
                mid = float(cur["end"])
                en = float(nxt["end"])
                if prev_was_a:
                    collapsed.append({"text": "hundred", "start": st, "end": mid})
                    collapsed.append({"text": "thousand", "start": mid, "end": en})
                else:
                    # "100" absorbed "a hundred" — split 22% for "a", 78% for "hundred"
                    split_t = st + 0.22 * max(mid - st, 0.12)
                    collapsed.append({"text": "a", "start": st, "end": split_t})
                    collapsed.append({"text": "hundred", "start": split_t, "end": mid})
                    collapsed.append({"text": "thousand", "start": mid, "end": en})
                i += 2
                continue
        collapsed.append(cur)
        i += 1

    expanded: list[dict[str, Any]] = []
    for w in collapsed:
        txt = w["text"].strip()
        st = float(w["start"])
        en = float(w["end"])
        sub = [p for p in re.split(r"[\s—]+", txt) if p]
        step = max(en - st, 0.04 * max(1, len(sub))) / max(1, len(sub))
        for idx, piece in enumerate(sub):
            p_st = st + idx * step
            p_en = st + (idx + 1) * step
            raw_lc = piece.lower().strip(".,!?:;\"'")
            clean_alnum = re.sub(r"[^a-z0-9,%-]+", "", raw_lc)
            if clean_alnum in SPLIT_COMPOUNDS:
                comps = SPLIT_COMPOUNDS[clean_alnum]
                # Avoid doubling "a" if already immediately preceded by "a"
                if comps[0][1] == "a" and expanded and expanded[-1]["key"] == "a":
                    comps = comps[1:]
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

    n = len(words)
    for i in range(n):
        w = words[i]
        dur = float(w["end"]) - float(w["start"])
        # If a word absorbed a leading silent pause (e.g., "Wait" or "Argue"), pull start forward to voiced energy
        if dur >= 0.32:
            b_lo = max(0, int(round(float(w["start"]) / 0.010)))
            b_hi = min(n_bins, int(round(float(w["end"]) / 0.010)))
            if b_hi > b_lo + 12:
                seg = rms_db[b_lo:b_hi]
                # Check if start begins in silence (< -42 dB) for at least 60ms
                if np.all(seg[:6] < -42.0):
                    voiced = np.where(seg > -34.0)[0]
                    if len(voiced) >= 2:
                        new_st = (b_lo + int(voiced[0])) * 0.010
                        if new_st > float(w["start"]) + 0.05 and new_st < float(w["end"]) - 0.10:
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
    model: WhisperModel,
    voice_master: Path,
    speech_duration: float,
    total_duration: float,
) -> tuple[list[dict[str, Any]], list[dict[str, Any]], dict[str, float]]:
    print(f"[whisper] Aligning {voice_master.name} with faster-whisper '{WHISPER_MODEL_NAME}' (cpu, int8)...")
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
        cursor = found_idx + 1

    last_word_end = float(words[-1]["end"])
    cues["last_word_end"] = round(last_word_end, 3)
    cues["cue_final_hold"] = round(min(last_word_end + 0.08, total_duration - OUTRO_TAIL_SEC + 0.15), 3)
    cues["speech_duration"] = round(speech_duration, 3)
    cues["total_duration"] = round(total_duration, 3)
    return words, whisper_words, cues


def _generate_sub_drop(
    sr: int,
    dur_sec: float = 0.42,
    f_start: float = 62.0,
    f_end: float = 34.0,
    peak_db: float = -18.0,
) -> np.ndarray:
    """Impact Sub-Drop (-18 dB peak): tight low-frequency sine drop (62 Hz -> 34 Hz, 0.42s)."""
    n = int(round(dur_sec * sr))
    t = np.arange(n, dtype=np.float64) / sr
    tau_f = dur_sec * 0.32
    inst_freq = f_end + (f_start - f_end) * np.exp(-t / tau_f)
    phase = 2.0 * np.pi * np.cumsum(inst_freq) / sr

    atk_sec = 0.012
    attack = np.where(t < atk_sec, np.sin(0.5 * np.pi * (t / atk_sec)) ** 2, 1.0)
    tail_taper = np.cos(0.5 * np.pi * np.clip(t / dur_sec, 0.0, 1.0)) ** 1.2
    env = attack * np.exp(-t / (dur_sec * 0.38)) * tail_taper

    raw = (np.sin(phase) + 0.07 * np.sin(2.0 * phase) * np.exp(-t / 0.09)) * env
    peak_amp = 10.0 ** (peak_db / 20.0)
    mono = raw * (peak_amp / (float(np.max(np.abs(raw))) + 1e-12))
    return np.stack([mono, mono], axis=1)


def _generate_plasma_scatter_ticks(
    sr: int,
    span_sec: float,
    peak_db: float = -24.0,
) -> tuple[np.ndarray, list[float]]:
    """Rapid Plasma Scatter Ticks (-24 dB peak, subtle & crystalline):
    Soft, rapid high-frequency random-walk micro-pings (1400-2400 Hz, 15ms glassy decay)
    fluttering quietly with subtle organic stereo scatter.
    """
    n_total = int(round((span_sec + 0.08) * sr))
    buf = np.zeros((n_total, 2), dtype=np.float64)
    rng = np.random.default_rng(20261225)

    # Generate organic random-walk inter-ping timings (~9-11 ticks/sec across the phrase)
    t_cur = 0.03
    tick_times: list[float] = []
    while t_cur < span_sec - 0.04:
        tick_times.append(round(t_cur, 4))
        t_cur += float(rng.uniform(0.075, 0.145))

    ping_dur = 0.048  # 48ms total window with 15ms exponential glassy decay
    ping_n = int(round(ping_dur * sr))
    tp = np.arange(ping_n, dtype=np.float64) / sr
    atk_n = max(4, int(round(0.002 * sr)))
    atk_env = np.ones(ping_n, dtype=np.float64)
    atk_env[:atk_n] = np.sin(0.5 * np.pi * np.linspace(0.0, 1.0, atk_n)) ** 2
    decay_env = np.exp(-tp / 0.015) * np.cos(0.5 * np.pi * np.clip(tp / ping_dur, 0.0, 1.0))
    ping_env = atk_env * decay_env

    for idx, t0 in enumerate(tick_times):
        freq = float(rng.uniform(1400.0, 2400.0))
        # Subtle crystalline harmonic shimmer (pure fundamental + gentle fifth/octave glass tail)
        sig = (
            np.sin(2.0 * np.pi * freq * tp)
            + 0.20 * np.sin(2.0 * np.pi * (freq * 1.498) * tp) * np.exp(-tp / 0.010)
            + 0.10 * np.sin(2.0 * np.pi * (freq * 2.0) * tp) * np.exp(-tp / 0.007)
        ) * ping_env
        # Gentle phrase swell envelope (soft entry & soft exit)
        u = t0 / max(span_sec, 1e-6)
        phrase_gain = math.sin(math.pi * max(0.05, min(0.95, u))) ** 0.55
        vel = float(rng.uniform(0.65, 1.0)) * phrase_gain
        pan = float(rng.uniform(0.24, 0.76)) * (0.5 * math.pi)
        i0 = int(round(t0 * sr))
        i1 = min(n_total, i0 + ping_n)
        seg_len = i1 - i0
        if seg_len > 0:
            buf[i0:i1, 0] += sig[:seg_len] * vel * math.cos(pan)
            buf[i0:i1, 1] += sig[:seg_len] * vel * math.sin(pan)

    peak_amp = 10.0 ** (peak_db / 20.0)
    mx = float(np.max(np.abs(buf))) + 1e-12
    buf *= peak_amp / mx
    return buf, tick_times


def _svf_bandpass(x: np.ndarray, freq_hz: np.ndarray, q: float, sr: int) -> np.ndarray:
    """Zero-delay-feedback 2-pole time-varying bandpass filter for silky swells."""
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


def _generate_twist_snap(
    sr: int,
    dur_sec: float = 0.22,
    swell_sec: float = 0.16,
    peak_db: float = -18.0,
) -> np.ndarray:
    """Twist Snap (-18 dB peak): crisp reverse swell (0.16s leading into 'Wait') +
    muted percussive hit (0.06s snap on 'Wait'), total 0.22s, zero harsh distortion.
    """
    n_total = int(round(dur_sec * sr))
    n_swell = int(round(swell_sec * sr))
    n_hit = n_total - n_swell
    buf = np.zeros((n_total, 2), dtype=np.float64)
    rng = np.random.default_rng(20261226)

    # 1. Reverse airy/tonal swell rising smoothly into the snap
    u_sw = np.linspace(0.0, 1.0, n_swell, dtype=np.float64)
    sw_freq = 280.0 * ((1450.0 / 280.0) ** (u_sw ** 1.35))
    sw_noise = _svf_bandpass(rng.standard_normal(n_swell), sw_freq, q=2.6, sr=sr)
    sw_noise /= np.max(np.abs(sw_noise)) + 1e-12
    sw_phase = 2.0 * np.pi * np.cumsum(sw_freq * 0.5) / sr
    sw_tone = np.sin(sw_phase)
    sw_env = (u_sw ** 2.4) * (1.0 - np.exp(-u_sw / 0.08))
    # Tiny 4ms taper right at peak edge before percussive snap takes over
    taper_n = max(4, int(round(0.004 * sr)))
    sw_env[-taper_n:] *= np.linspace(1.0, 0.25, taper_n)
    swell_mono = (0.72 * sw_noise + 0.28 * sw_tone) * sw_env * 0.62
    buf[:n_swell, 0] += swell_mono * 0.96
    buf[:n_swell, 1] += swell_mono * 1.04

    # 2. Crisp muted percussive hit (tight pitch-dropped body + filtered woody transient)
    t_h = np.arange(n_hit, dtype=np.float64) / sr
    atk_h = np.where(t_h < 0.0025, np.sin(0.5 * np.pi * (t_h / 0.0025)) ** 2, 1.0)
    tail_h = np.cos(0.5 * np.pi * np.clip(t_h / max(n_hit / sr, 1e-6), 0.0, 1.0))

    # Muted body thump (210 Hz -> 88 Hz)
    body_f = 88.0 + 122.0 * np.exp(-t_h / 0.011)
    body_p = 2.0 * np.pi * np.cumsum(body_f) / sr
    body = np.sin(body_p) * np.exp(-t_h / 0.022)

    # Crisp muted snap transient (bandpassed noise centered at 1850 Hz, 9ms decay)
    click_raw = _svf_bandpass(rng.standard_normal(n_hit), np.full(n_hit, 1850.0), q=1.8, sr=sr)
    click_raw /= np.max(np.abs(click_raw)) + 1e-12
    click = click_raw * np.exp(-t_h / 0.009)

    hit_mono = (0.64 * body + 0.42 * click) * atk_h * tail_h
    buf[n_swell:, 0] += hit_mono
    buf[n_swell:, 1] += hit_mono

    peak_amp = 10.0 ** (peak_db / 20.0)
    buf *= peak_amp / (float(np.max(np.abs(buf))) + 1e-12)
    return buf


def synthesize_and_mix_physics_fx(
    voice_master: Path,
    voice_plus_fx: Path,
    cues: dict[str, float],
) -> dict[str, Any]:
    """Mix all 3 solar-physics SFX into voice_master.wav -> voice_plus_fx.wav (-15.0 LUFS)."""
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

    # 1. Impact Sub-Drop (-18 dB peak, 62 -> 34 Hz, 0.42s) synced to first "hundred thousand years."
    t_sub = max(0.0, float(cues["cue_hundred_thousand_1"]) - 0.02)
    sub_fx = _generate_sub_drop(sr, dur_sec=0.42, f_start=62.0, f_end=34.0, peak_db=-18.0)
    _overlay(stereo, sub_fx, t_sub)

    # 2. Rapid Plasma Scatter Ticks (-24 dB peak, 1400-2400 Hz, 15ms glassy decay)
    #    fluttering under "bounces through plasma in a chaotic random walk"
    t_scatter_start = float(cues["cue_bounces_plasma"])
    t_scatter_end = float(cues["cue_random_walk_end"])
    scatter_span = max(0.8, t_scatter_end - t_scatter_start)
    scatter_fx, rel_ticks = _generate_plasma_scatter_ticks(sr, span_sec=scatter_span, peak_db=-24.0)
    _overlay(stereo, scatter_fx, t_scatter_start)

    # 3. Twist Snap (-18 dB peak, 0.22s = 0.16s reverse swell into 0.06s snap hit right on "Wait")
    swell_sec = 0.16
    t_wait = float(cues["cue_wait"])
    t_snap_start = max(0.0, t_wait - swell_sec)
    snap_fx = _generate_twist_snap(sr, dur_sec=0.22, swell_sec=swell_sec, peak_db=-18.0)
    _overlay(stereo, snap_fx, t_snap_start)

    # Soft ceiling guard before loudness mastering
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
        f"[fx] Impact Sub-Drop (62->34 Hz, 0.42s, -18 dB) at t={t_sub:.3f}s\n"
        f"[fx] Plasma Scatter Ticks ({len(rel_ticks)} glassy pings, 1400-2400 Hz, -24 dB) "
        f"from t={t_scatter_start:.3f}s..{t_scatter_end:.3f}s\n"
        f"[fx] Twist Snap (reverse swell + hit, 0.22s, -18 dB) landing on 'Wait' at t={t_wait:.3f}s"
    )
    return {
        "sub_drop": {
            "trigger_sec": round(t_sub, 4),
            "freq_start_hz": 62.0,
            "freq_end_hz": 34.0,
            "duration_sec": 0.42,
            "peak_db": -18.0,
        },
        "plasma_scatter_ticks": {
            "start_sec": round(t_scatter_start, 4),
            "end_sec": round(t_scatter_end, 4),
            "tick_count": len(rel_ticks),
            "freq_range_hz": [1400.0, 2400.0],
            "decay_ms": 15.0,
            "peak_db": -24.0,
        },
        "twist_snap": {
            "swell_start_sec": round(t_snap_start, 4),
            "hit_sec": round(t_wait, 4),
            "duration_sec": 0.22,
            "peak_db": -18.0,
        },
    }


def _find_music_entry_offset(music_path: Path, target_duration: float) -> float:
    """Skip quiet ambient intros so the music enters immediately with full pulse at t = 0.00s."""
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
    # Enter where track reaches full driving body energy (within 3.5 dB of p65)
    hits = np.where(win_db >= body_db - 3.5)[0]
    if len(hits) == 0:
        return 0.0
    first_body_sec = int(hits[0]) * 0.5
    if first_body_sec >= 1.5 and (total_sec - first_body_sec) >= max(target_duration + 2.0, 25.0):
        offset = max(0.0, first_body_sec - 0.20)
        print(
            f"[music] Detected {first_body_sec:.1f}s quiet intro (p65={body_db:.1f} dB); "
            f"entering smoothly at {offset:.2f}s"
        )
        return offset
    return 0.0


def prepare_uploaded_music_stem(music_path: Path, target_duration: float, out_wav: Path) -> Path:
    """Decode music -> 44.1 kHz stereo WAV, skip quiet intro, trim/loop to total duration
    with 0.20s fade-in and 1.10s fade-out, and normalize to -21.8 LUFS.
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


def synthesize_dark_electronic_fallback(target_duration: float, out_wav: Path) -> Path:
    """Fallback synthesizer (only if no music file was uploaded):
    Hypnotic, driving 118 BPM dark-electronic pulse + warm analog synth arpeggio
    in D minor with clear midrange harmonics up to 4600 Hz.
    """
    print(f"[music] Synthesizing 118 BPM D-minor dark-electronic pulse + analog arpeggio ({target_duration:.1f}s)...")
    n_samples = int(math.ceil((target_duration + 2.0) * SAMPLE_RATE))
    left = np.zeros(n_samples, dtype=np.float64)
    right = np.zeros(n_samples, dtype=np.float64)

    def midi_to_hz(m: float) -> float:
        return 440.0 * (2.0 ** ((m - 69.0) / 12.0))

    beat = 60.0 / 118.0
    step16 = beat / 4.0
    chords = [
        (38, [50, 57, 62, 65, 69, 65, 62, 57]),  # Dm
        (34, [46, 53, 58, 62, 65, 62, 58, 53]),  # Bb
        (36, [48, 55, 60, 64, 67, 64, 60, 55]),  # C
        (33, [45, 52, 57, 60, 64, 60, 57, 52]),  # Am
    ]
    bar_sec = 4.0 * beat
    n_bars = int(math.ceil(target_duration / bar_sec)) + 1

    for bar_idx in range(n_bars):
        bass_midi, arp = chords[bar_idx % len(chords)]
        bar_t0 = bar_idx * bar_sec

        # Driving 8th-note sub/analog bass pulse
        for eighth in range(8):
            t0 = bar_t0 + eighth * (beat * 0.5)
            if t0 >= target_duration + 0.2:
                break
            i0 = int(t0 * SAMPLE_RATE)
            nl = min(n_samples - i0, int(beat * 0.48 * SAMPLE_RATE))
            if nl <= 10:
                continue
            tn = np.arange(nl, dtype=np.float64) / SAMPLE_RATE
            f0 = midi_to_hz(bass_midi)
            env = (1.0 - np.exp(-tn / 0.008)) * np.exp(-tn / 0.16)
            sig = (
                0.70 * np.sin(2.0 * np.pi * f0 * tn)
                + 0.32 * np.sin(2.0 * np.pi * 2.0 * f0 * tn)
                + 0.16 * np.sin(2.0 * np.pi * 3.0 * f0 * tn)
            ) * env * 0.26
            left[i0 : i0 + nl] += sig
            right[i0 : i0 + nl] += sig

        # Analog synth 16th-note arpeggio (harmonics up to 4600 Hz)
        for s_idx in range(16):
            t0 = bar_t0 + s_idx * step16
            if t0 >= target_duration + 0.2:
                break
            m = arp[s_idx % len(arp)]
            i0 = int(t0 * SAMPLE_RATE)
            nl = min(n_samples - i0, int(0.45 * SAMPLE_RATE))
            if nl <= 10:
                continue
            tn = np.arange(nl, dtype=np.float64) / SAMPLE_RATE
            f0 = midi_to_hz(m)
            env = (1.0 - np.exp(-tn / 0.006)) * np.exp(-tn / 0.13)
            body = np.zeros(nl, dtype=np.float64)
            for h_num, amp in [(1, 1.0), (2, 0.50), (3, 0.28), (4, 0.16), (5, 0.09), (6, 0.05)]:
                if f0 * h_num <= 4600.0:
                    body += amp * np.sin(2.0 * np.pi * f0 * h_num * tn) * np.exp(-tn * (1.5 + 0.7 * h_num))
            pan = 0.5 + 0.26 * math.sin(s_idx * 0.75 + bar_idx)
            sig = body * env * (0.20 if s_idx % 4 == 0 else 0.14)
            left[i0 : i0 + nl] += sig * (1.0 - pan * 0.4)
            right[i0 : i0 + nl] += sig * (0.6 + pan * 0.4)

    out_len = int(round(target_duration * SAMPLE_RATE))
    stereo = np.stack([left[:out_len], right[:out_len]], axis=1)
    peak = float(np.max(np.abs(stereo))) + 1e-9
    stereo = np.clip(stereo / peak * 0.76, -1.0, 1.0)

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
    """Mix voice_plus_fx + music_stem via amix normalize=0 + -1.0 dB alimiter
    and enforce mandatory ffmpeg volumedetect loudness & duration gates.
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

    print("\n[audio] === MANDATORY VOLUMEDETECT LOUDNESS & DURATION GATE ===")
    for name, vals in readouts.items():
        print(
            f"  {name:18s} -> mean_volume: {vals['mean_volume_db']:6.1f} dB | "
            f"max_volume: {vals['max_volume_db']:5.1f} dB"
        )

    music_mean = readouts["music_stem.wav"]["mean_volume_db"]
    assert -24.5 <= music_mean <= -18.8, (
        f"LOUDNESS GATE FAILED: music_stem.wav mean_volume ({music_mean:.1f} dB) "
        "is outside required [-24.5 dB, -18.8 dB] range!"
    )
    mix_dur = _probe_duration(mix_full)
    assert mix_dur <= HARD_MAX_TOTAL_SEC, (
        f"DURATION GATE FAILED: mix_full.wav duration ({mix_dur:.3f}s) exceeds {HARD_MAX_TOTAL_SEC}s!"
    )
    print(
        f"[audio] GATE PASSED: music_stem.wav mean_volume = {music_mean:.1f} dB "
        f"(within [-24.5, -18.8] dB) | total_duration = {mix_dur:.3f}s (<= {HARD_MAX_TOTAL_SEC}s)\n"
    )
    return readouts


def build_audio(out_dir: Path) -> dict[str, Any]:
    out_dir.mkdir(parents=True, exist_ok=True)
    voice_clip, music_file = discover_and_stage_audio()
    print(f"[audio] Voice source: {voice_clip.relative_to(REPO_ROOT)}")
    if music_file is not None:
        print(f"[audio] Music source: {music_file.relative_to(REPO_ROOT)}")
    else:
        print("[audio] No music file found; synthesizing 118 BPM D-minor dark-electronic fallback.")

    print(f"[whisper] Loading faster-whisper '{WHISPER_MODEL_NAME}' (cpu, int8)...")
    model = WhisperModel(WHISPER_MODEL_NAME, device="cpu", compute_type="int8")

    voice_master, pre_tempo_dur, speech_dur, total_dur, atempo, pause_log = build_voice_master(
        model, voice_clip, out_dir
    )
    words, raw_whisper_words, cues = transcribe_and_align(model, voice_master, speech_dur, total_dur)

    voice_plus_fx = out_dir / "voice_plus_fx.wav"
    fx_info = synthesize_and_mix_physics_fx(voice_master, voice_plus_fx, cues)

    music_stem = out_dir / "music_stem.wav"
    if music_file is not None:
        prepare_uploaded_music_stem(music_file, total_dur, music_stem)
        music_source_desc = str(music_file.relative_to(REPO_ROOT))
    else:
        synthesize_dark_electronic_fallback(total_dur, music_stem)
        music_source_desc = "synthesized:dark_electronic_dm_118bpm"

    mix_full = out_dir / "mix_full.wav"
    volumedetect = mix_full_and_verify(voice_master, voice_plus_fx, music_stem, mix_full, total_dur)

    payload: dict[str, Any] = {
        "reel_id": "sun_photon",
        "title": "Sunlight Doesn't Take 8 Minutes. It Takes 100,000 Years.",
        "voice_source": str(voice_clip.relative_to(REPO_ROOT)),
        "music_source": music_source_desc,
        "whisper_model": WHISPER_MODEL_NAME,
        "pre_tempo_speech_duration": round(pre_tempo_dur, 3),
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
    parser = argparse.ArgumentParser(
        description="Build Sun Photon 100,000-Year Reel audio masters & Whisper timeline."
    )
    parser.add_argument("--out-dir", type=Path, default=SCRIPT_DIR / "_build", help="Output build directory")
    args = parser.parse_args()
    build_audio(args.out_dir)


if __name__ == "__main__":
    main()
