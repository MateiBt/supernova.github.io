#!/usr/bin/env python3
"""Strict Zero-Crack Audio Pipeline for:
    "Ep. 1 · Stolen Astronomy: Cecilia Payne (1925)"

Pipeline:
  0. Auto-discovers uploaded `payne_voice_1.*`, `payne_voice_2.*`, and `payne_music.*`
     (including `payne_story*music*.*`, `*experience*.*`, `*idea*.*`, `*snowfall*.*`)
     across `scripts/payne_spectrum_reel/audio/`, `assets/img/`, and `git log -n 5 --name-status`.
     Moves discovered files cleanly into `scripts/payne_spectrum_reel/audio/` and cleans
     stray copies from `assets/img/`.
  1. STRICT ZERO-CRACK VOICE MASTER (`voice_master.wav`, 48 kHz):
     - Uses ONLY uploaded `payne_voice_1.*` and `payne_voice_2.*` (NEVER edge-tts).
     - NEVER applies `atempo`, `asetrate`, or ANY speed/pitch stretching (strict 1.000x).
     - NEVER runs mid-sentence `silenceremove` (`stop_periods=-1`).
     - Decodes cleanly to 48000 Hz 32-bit float PCM WAV (`pcm_f32le`).
     - Trims ONLY pure leading/trailing dead air (`threshold = -52 dB`, preserving 40ms soft
       padding + 15ms raised-cosine fade-in/out on clip edges so zero clicks occur).
     - Loudness-matches each clip individually (`loudnorm=I=-15:TP=-1.5:LRA=11`, linear 2-pass),
       then concatenates with a natural 0.35s dramatic breath gap between Clip 1 and Clip 2,
       plus a 1.40s emotional trailing hold at the end -> `voice_master.wav`.
  2. Runs `faster-whisper` (`small.en`, `compute_type="int8"`, `word_timestamps=True`) on
     `voice_master.wav` and reconciles timestamps against the exact canonical transcript.
  3. Synthesizes 4 refined, warm, click-free Cinematic SFX in Python DSP at 48 kHz:
     - Prism Split Shimmer (-17 dB peak, at t = 0.35s)
     - Spectral Lock Hum (-21 dB peak, on "temperature hides hydrogen")
     - Red-Stamp / Strike Thud (-16 dB peak, on "called it impossible" AND "almost certainly not real")
     - Vindication Swell (-18 dB peak, on "Then history checked the math")
     Mixes SFX cleanly into BOTH `voice_plus_fx.wav` (-15.0 LUFS) and `mix_full.wav`.
  4. Prepares `music_stem.wav` (-23.0 LUFS, 48 kHz stereo):
     - Decodes uploaded `payne_music.*`, skips quiet dead intro, aligns emotional orchestral
       swell onto "Then history checked the math", applies 0.30s fade-in and 1.50s fade-out.
     - (Fallback minimalist D-minor solo piano + warm cello/pad synth if no music file present.)
  5. Mixes via `amix=inputs=2:duration=longest:normalize=0` + `-1.0 dB` `alimiter`.
  6. Audits all 4 stems with `ffmpeg -af volumedetect` and asserts zero clipping
     (`max_volume <= -0.8 dB`), `music_stem.wav` mean in `[-26.0, -19.5] dB`, and
     strictly zero `atempo` / speed warping.
"""

from __future__ import annotations

import argparse
import fnmatch
import json
import math
import re
import shutil
import subprocess
from difflib import SequenceMatcher
from pathlib import Path
from typing import Any

import numpy as np
from faster_whisper import WhisperModel
from scipy import signal as scipy_signal
from scipy.io import wavfile

SCRIPT_DIR = Path(__file__).resolve().parent
REPO_ROOT = SCRIPT_DIR.parent.parent
AUDIO_DIR = SCRIPT_DIR / "audio"

SAMPLE_RATE = 48000
SUPPORTED_AUDIO_EXTS = (".mp3", ".wav", ".m4a")

# Strict anti-crack constants (NEVER warped, NEVER mid-sentence silenced)
PLAYBACK_SPEED = 1.000
ATEMPO_APPLIED = False
MID_SENTENCE_SILENCEREMOVE_APPLIED = False

EDGE_TRIM_THRESHOLD_DB = -52.0
EDGE_TRIM_PAD_SEC = 0.040
EDGE_FADE_SEC = 0.015
CLIP_GAP_SEC = 0.35
OUTRO_HOLD_SEC = 1.40

VOICE_TARGET_LUFS = -15.0
MUSIC_TARGET_LUFS = -23.0
MUSIC_FADE_IN_SEC = 0.30
MUSIC_FADE_OUT_SEC = 1.50
WHISPER_MODEL_NAME = "small.en"

CANONICAL_TRANSCRIPT = (
    "In 1925, a 25-year-old student proved what stars are made of — "
    "and America's top astronomer told her to erase it. "
    "Everyone swore stars were iron and rock, because metal lines looked loudest in starlight. "
    "Cecilia Payne proved temperature hides hydrogen — stars are mostly hydrogen and helium. "
    "Her reviewer, Henry Norris Russell, called it impossible. "
    "To save her career, she wrote in her thesis that her result was almost certainly not real. "
    "Four years later, Russell got her exact answer — and got the credit for decades. "
    "Then history checked the math. "
    "Astronomers named it the most brilliant thesis ever written — and gave her the Russell Prize. "
    "People can take your answer. They can't fake who did the math."
)

ALIGN_EQUIV: dict[str, str] = {
    "1925": "1925",
    "nineteen": "nineteen",
    "twenty": "twenty",
    "five": "five",
    "25": "25",
    "25yearold": "25yearold",
    "twentyfiveyearold": "25yearold",
    "americas": "americas",
    "america": "americas",
    "cecilia": "cecilia",
    "cecelia": "cecilia",
    "payne": "payne",
    "pain": "payne",
    "pane": "payne",
    "norris": "norris",
    "russell": "russell",
    "russel": "russell",
    "russells": "russell",
    "cant": "cant",
    "cannot": "cant",
    "four": "four",
    "4": "four",
    "thesis": "thesis",
    "helium": "helium",
    "hydrogen": "hydrogen",
    "starlight": "starlight",
    "loudest": "loudest",
}

SPLIT_COMPOUNDS: dict[str, list[tuple[str, str]]] = {
    "star-light": [("starlight", "starlight")],
}

PAIR_MERGES: dict[tuple[str, str], tuple[str, str]] = {
    ("nineteen", "twentyfive"): ("1925", "1925"),
    ("25", "year"): ("25-year", "25year"),
    ("25year", "old"): ("25-year-old", "25yearold"),
    ("twenty", "five"): ("25", "25"),
    ("america", "s"): ("America's", "americas"),
    ("can", "t"): ("can't", "cant"),
    ("star", "light"): ("starlight", "starlight"),
}

CUES_SPEC: list[tuple[str, list[str]]] = [
    ("cue_1925", ["In", "1925"]),
    ("cue_student", ["25-year-old", "student"]),
    ("cue_stars_made", ["stars", "are", "made", "of"]),
    ("cue_top_astronomer", ["America's", "top", "astronomer"]),
    ("cue_erase_it", ["erase", "it"]),
    ("cue_everyone_swore", ["Everyone", "swore"]),
    ("cue_iron_rock", ["iron", "and", "rock"]),
    ("cue_metal_lines", ["metal", "lines"]),
    ("cue_loudest", ["loudest", "in", "starlight"]),
    ("cue_cecilia_payne", ["Cecilia", "Payne"]),
    ("cue_temp_hides_h", ["temperature", "hides", "hydrogen"]),
    ("cue_mostly_h_he", ["mostly", "hydrogen", "and", "helium"]),
    ("cue_reviewer", ["Her", "reviewer"]),
    ("cue_russell_name", ["Henry", "Norris", "Russell"]),
    ("cue_impossible", ["called", "it", "impossible"]),
    ("cue_save_career", ["To", "save", "her", "career"]),
    ("cue_wrote_thesis", ["wrote", "in", "her", "thesis"]),
    ("cue_not_real", ["almost", "certainly", "not", "real"]),
    ("cue_four_years", ["Four", "years", "later"]),
    ("cue_russell_answer", ["Russell", "got", "her", "exact", "answer"]),
    ("cue_credit_decades", ["credit", "for", "decades"]),
    ("cue_history_checked", ["Then", "history", "checked", "the", "math"]),
    ("cue_astronomers_named", ["Astronomers", "named", "it"]),
    ("cue_most_brilliant", ["most", "brilliant", "thesis", "ever", "written"]),
    ("cue_russell_prize", ["gave", "her", "the", "Russell", "Prize"]),
    ("cue_take_answer", ["People", "can", "take", "your", "answer"]),
    ("cue_cant_fake_math", ["They", "can't", "fake", "who", "did", "the", "math"]),
]


def _run_ffmpeg(cmd: list[str]) -> subprocess.CompletedProcess[str]:
    # Hard guardrail: guarantee `atempo`, `asetrate`, or mid-sentence `silenceremove` NEVER run
    joined = " ".join(cmd).lower()
    if "atempo" in joined or "asetrate" in joined:
        raise RuntimeError(f"FORBIDDEN speed/pitch filter detected in ffmpeg command: {joined}")
    if "silenceremove" in joined and "stop_periods=-1" in joined:
        raise RuntimeError(f"FORBIDDEN mid-sentence silenceremove detected in ffmpeg command: {joined}")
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


def _read_wav_f64(path: Path) -> tuple[np.ndarray, int]:
    """Read PCM float32/int16/int32 WAV cleanly into float64 stereo array [N, 2]."""
    sr, data = wavfile.read(str(path))
    if data.dtype == np.float32 or data.dtype == np.float64:
        arr = data.astype(np.float64)
    elif data.dtype == np.int16:
        arr = data.astype(np.float64) / 32768.0
    elif data.dtype == np.int32:
        arr = data.astype(np.float64) / 2147483648.0
    else:
        raise ValueError(f"Unsupported WAV dtype {data.dtype} in {path}")
    if arr.ndim == 1:
        arr = np.stack([arr, arr], axis=1)
    elif arr.shape[1] > 2:
        arr = arr[:, :2]
    return arr.copy(), int(sr)


def _write_wav_f32(path: Path, stereo: np.ndarray, sr: int = SAMPLE_RATE) -> None:
    """Write clean 32-bit IEEE float stereo WAV at 48 kHz."""
    arr = np.asarray(stereo, dtype=np.float32)
    if arr.ndim == 1:
        arr = np.stack([arr, arr], axis=1)
    wavfile.write(str(path), sr, arr)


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
    """2-pass linear EBU R128 loudness normalization at 48 kHz float32 PCM (zero dynamic pumping)."""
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
            "pcm_f32le",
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
    """Move discovered audio cleanly into `scripts/payne_spectrum_reel/audio/` and clean `assets/img/`."""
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


def _is_voice_slot(p: Path, slot: int) -> bool:
    if not p.is_file() or p.suffix.lower() not in SUPPORTED_AUDIO_EXTS:
        return False
    return p.name.lower().startswith(f"payne_voice_{slot}.")


def discover_and_stage_audio() -> tuple[list[Path], Path | None]:
    """Step 0: Auto-discover payne_voice_1.*, payne_voice_2.*, and optional music
    across scripts/payne_spectrum_reel/audio/, assets/img/, and git log -n 5.
    """
    AUDIO_DIR.mkdir(parents=True, exist_ok=True)
    assets_img = REPO_ROOT / "assets" / "img"
    git_recent = _scan_git_recent_audio()

    voice_paths: list[Path] = []
    for slot in (1, 2):
        found: Path | None = None
        for folder in (AUDIO_DIR, assets_img):
            if not folder.exists():
                continue
            for cand in sorted(folder.iterdir()):
                if _is_voice_slot(cand, slot):
                    clean_name = f"payne_voice_{slot}{cand.suffix.lower()}"
                    found = _stage_to_audio_dir(cand, clean_name)
                    break
            if found is not None:
                break
        if found is None:
            for cand in git_recent:
                if _is_voice_slot(cand, slot):
                    clean_name = f"payne_voice_{slot}{cand.suffix.lower()}"
                    found = _stage_to_audio_dir(cand, clean_name)
                    break
        if found is None:
            raise FileNotFoundError(
                f"Required uploaded voice file `payne_voice_{slot}.(mp3|wav|m4a)` not found in "
                f"{AUDIO_DIR}, assets/img/, or recent git commits. (NEVER falling back to edge-tts.)"
            )
        voice_paths.append(found)

    # Clean duplicate stray voice files remaining in assets/img/
    if assets_img.exists():
        staged_resolved = {vp.resolve() for vp in voice_paths}
        for cand in sorted(assets_img.iterdir()):
            if (_is_voice_slot(cand, 1) or _is_voice_slot(cand, 2)) and cand.resolve() not in staged_resolved:
                cand.unlink()
                print(f"[audio] Cleaned duplicate stray voice file {cand.relative_to(REPO_ROOT)}")

    # Discover optional music clip
    music_path: Path | None = None
    music_patterns = [
        "payne_music.*",
        "payne*music*.*",
        "*experience*.*",
        "*idea*.*",
        "*snowfall*.*",
    ]

    for pat in music_patterns:
        for cand in sorted(AUDIO_DIR.iterdir()):
            if (
                cand.is_file()
                and cand.suffix.lower() in SUPPORTED_AUDIO_EXTS
                and "voice" not in cand.stem.lower()
                and fnmatch.fnmatch(cand.name.lower(), pat)
            ):
                music_path = cand
                break
        if music_path is not None:
            break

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
            target_name = f"payne_music{chosen.suffix.lower()}"
            music_path = _stage_to_audio_dir(chosen, target_name)

    if music_path is None:
        for cand in git_recent:
            if (
                cand.is_file()
                and "voice" not in cand.stem.lower()
                and (
                    cand.parent.resolve() == assets_img.resolve()
                    or any(fnmatch.fnmatch(cand.name.lower(), p) for p in music_patterns)
                )
            ):
                target_name = f"payne_music{cand.suffix.lower()}"
                music_path = _stage_to_audio_dir(cand, target_name)
                break

    # Remove any duplicate stray music files left in assets/img/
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

    return voice_paths, music_path


def _decode_and_trim_edges(src: Path, out_wav: Path) -> dict[str, Any]:
    """Decode voice clip to 48 kHz float32 WAV and trim ONLY pure leading/trailing dead air
    (threshold = -52 dB, keeping 40ms soft padding + 15ms cosine fade-in/out on clip edges).
    NEVER touches internal breaths, pauses, speed, or pitch.
    """
    raw_wav = out_wav.with_name(out_wav.stem + "_raw48k.wav")
    _run_ffmpeg(
        [
            "ffmpeg",
            "-y",
            "-hide_banner",
            "-vn",
            "-i",
            str(src),
            "-ar",
            str(SAMPLE_RATE),
            "-ac",
            "2",
            "-c:a",
            "pcm_f32le",
            str(raw_wav),
        ]
    )
    stereo, sr = _read_wav_f64(raw_wav)
    assert sr == SAMPLE_RATE
    raw_dur = len(stereo) / float(sr)

    mono = stereo.mean(axis=1)
    hop = int(round(0.005 * sr))  # 5ms analysis frames
    n_frames = len(mono) // hop
    if n_frames > 0:
        frames = mono[: n_frames * hop].reshape(n_frames, hop)
        rms_db = 10.0 * np.log10(np.mean(frames * frames, axis=1) + 1e-14)
        active = np.where(rms_db > EDGE_TRIM_THRESHOLD_DB)[0]
    else:
        active = np.array([], dtype=np.int64)

    pad_n = int(round(EDGE_TRIM_PAD_SEC * sr))
    if len(active) > 0:
        start_i = max(0, int(active[0]) * hop - pad_n)
        end_i = min(len(stereo), (int(active[-1]) + 1) * hop + pad_n)
    else:
        start_i = 0
        end_i = len(stereo)

    trimmed = stereo[start_i:end_i].copy()

    # Apply 15ms raised-cosine fade-in and fade-out at clip edges -> guaranteed zero clicks
    fade_n = min(int(round(EDGE_FADE_SEC * sr)), len(trimmed) // 4)
    if fade_n > 2:
        u = np.linspace(0.0, 1.0, fade_n, dtype=np.float64)[:, None]
        fade_in = 0.5 * (1.0 - np.cos(np.pi * u))
        fade_out = 0.5 * (1.0 + np.cos(np.pi * u))
        trimmed[:fade_n] *= fade_in
        trimmed[-fade_n:] *= fade_out

    _write_wav_f32(out_wav, trimmed, sr)
    raw_wav.unlink(missing_ok=True)
    return {
        "source": src.name,
        "raw_duration": round(raw_dur, 4),
        "trim_start_sec": round(start_i / float(sr), 4),
        "trim_end_sec": round(end_i / float(sr), 4),
        "trimmed_duration": round(len(trimmed) / float(sr), 4),
    }


def build_voice_master(voice_clips: list[Path], out_dir: Path) -> tuple[Path, dict[str, Any]]:
    """Build strict 1.000x zero-crack `voice_master.wav` (48 kHz float32 WAV)."""
    assert len(voice_clips) == 2, f"Expected 2 voice clips, got {len(voice_clips)}"
    out_dir.mkdir(parents=True, exist_ok=True)

    clip_infos: list[dict[str, Any]] = []
    norm_arrays: list[np.ndarray] = []

    for idx, src in enumerate(voice_clips, start=1):
        trimmed_wav = out_dir / f"_clip{idx}_trimmed.wav"
        norm_wav = out_dir / f"_clip{idx}_loudnorm.wav"
        info = _decode_and_trim_edges(src, trimmed_wav)
        # Match loudness individually FIRST (linear 2-pass loudnorm, I=-15, TP=-1.5, LRA=11)
        ln_stats = _two_pass_loudnorm(
            trimmed_wav,
            norm_wav,
            target_i=VOICE_TARGET_LUFS,
            target_tp=-1.5,
            target_lra=11.0,
        )
        arr, sr = _read_wav_f64(norm_wav)
        assert sr == SAMPLE_RATE
        # Re-apply micro 8ms edge safety fade after loudnorm so concatenation across silence is 100% click-free
        fn = min(int(round(0.008 * sr)), len(arr) // 4)
        if fn > 2:
            u = np.linspace(0.0, 1.0, fn, dtype=np.float64)[:, None]
            arr[:fn] *= 0.5 * (1.0 - np.cos(np.pi * u))
            arr[-fn:] *= 0.5 * (1.0 + np.cos(np.pi * u))
        norm_arrays.append(arr)
        info["loudnorm_input_i"] = ln_stats.get("input_i")
        info["final_duration"] = round(len(arr) / float(sr), 4)
        clip_infos.append(info)
        print(
            f"[voice] Clip {idx} ({src.name}): raw={info['raw_duration']:.3f}s -> "
            f"edge-trimmed={info['trimmed_duration']:.3f}s -> loudnorm(-15 LUFS, 1.000x)"
        )

    gap = np.zeros((int(round(CLIP_GAP_SEC * SAMPLE_RATE)), 2), dtype=np.float64)
    outro = np.zeros((int(round(OUTRO_HOLD_SEC * SAMPLE_RATE)), 2), dtype=np.float64)
    master = np.concatenate([norm_arrays[0], gap, norm_arrays[1], outro], axis=0)

    voice_master_wav = out_dir / "voice_master.wav"
    _write_wav_f32(voice_master_wav, master, SAMPLE_RATE)

    clip1_dur = len(norm_arrays[0]) / float(SAMPLE_RATE)
    clip2_start = clip1_dur + CLIP_GAP_SEC
    spoken_dur = clip2_start + len(norm_arrays[1]) / float(SAMPLE_RATE)
    total_dur = len(master) / float(SAMPLE_RATE)

    meta = {
        "playback_speed": PLAYBACK_SPEED,
        "atempo_applied": ATEMPO_APPLIED,
        "mid_sentence_silenceremove": MID_SENTENCE_SILENCEREMOVE_APPLIED,
        "sample_rate": SAMPLE_RATE,
        "clip_gap_sec": CLIP_GAP_SEC,
        "outro_hold_sec": OUTRO_HOLD_SEC,
        "clip1_end_sec": round(clip1_dur, 4),
        "clip2_start_sec": round(clip2_start, 4),
        "spoken_duration_sec": round(spoken_dur, 4),
        "total_duration_sec": round(total_dur, 4),
        "clips": clip_infos,
    }
    print(
        f"[voice] Built zero-warp voice_master.wav: {total_dur:.3f}s total "
        f"(clip1={clip1_dur:.3f}s + {CLIP_GAP_SEC:.2f}s gap + clip2={len(norm_arrays[1])/SAMPLE_RATE:.3f}s + {OUTRO_HOLD_SEC:.2f}s hold)"
    )
    return voice_master_wav, meta


def _norm_token(word: str) -> str:
    cleaned = re.sub(r"[^a-z0-9]+", "", word.lower())
    return ALIGN_EQUIV.get(cleaned, cleaned)


def _canonical_tokens(text: str) -> list[tuple[str, str]]:
    raw = [w for w in text.split() if re.search(r"[A-Za-z0-9]", w)]
    return [(w, _norm_token(w)) for w in raw]


def _normalize_whisper_words(raw_words: list[dict[str, Any]]) -> list[dict[str, Any]]:
    expanded: list[dict[str, Any]] = []
    for w in raw_words:
        txt = w["text"].strip()
        if not txt:
            continue
        low = re.sub(r"^[^a-zA-Z0-9]+|[^a-zA-Z0-9]+$", "", txt.lower())
        st, en = float(w["start"]), float(w["end"])
        if low in SPLIT_COMPOUNDS:
            pieces = SPLIT_COMPOUNDS[low]
            dt = max(0.01, (en - st) / len(pieces))
            for k, (ptxt, pnorm) in enumerate(pieces):
                expanded.append({"text": ptxt, "norm": pnorm, "start": st + k * dt, "end": st + (k + 1) * dt})
            continue
        n = _norm_token(txt)
        if n:
            expanded.append({"text": txt, "norm": n, "start": st, "end": en})

    # Two passes of pair merges (handles e.g. "25" + "year" + "old" -> "25-year-old")
    for _ in range(2):
        merged: list[dict[str, Any]] = []
        i = 0
        while i < len(expanded):
            if i + 1 < len(expanded):
                pair = (expanded[i]["norm"], expanded[i + 1]["norm"])
                if pair in PAIR_MERGES:
                    mtxt, mnorm = PAIR_MERGES[pair]
                    merged.append(
                        {
                            "text": mtxt,
                            "norm": mnorm,
                            "start": expanded[i]["start"],
                            "end": expanded[i + 1]["end"],
                        }
                    )
                    i += 2
                    continue
            merged.append(expanded[i])
            i += 1
        expanded = merged
    return expanded


def align_canonical_transcript(
    model: WhisperModel,
    voice_master_wav: Path,
    spoken_duration: float,
    clip2_start: float,
) -> tuple[list[dict[str, Any]], dict[str, Any]]:
    """Run faster-whisper with word timestamps and reconcile to exact canonical transcript."""
    audio16 = _load_16k_mono_f32(voice_master_wav)
    segs, info = model.transcribe(
        audio16,
        word_timestamps=True,
        vad_filter=False,
        initial_prompt=CANONICAL_TRANSCRIPT,
    )
    raw_words: list[dict[str, Any]] = []
    for seg in segs:
        for w in seg.words or []:
            raw_words.append({"text": w.word.strip(), "start": float(w.start), "end": float(w.end)})

    print(f"[whisper] Transcribed {len(raw_words)} raw tokens (lang={info.language}, prob={info.language_probability:.2f})")
    print("[whisper] Raw text:", " ".join(w["text"] for w in raw_words))

    w_norm = _normalize_whisper_words(raw_words)
    canon = _canonical_tokens(CANONICAL_TRANSCRIPT)
    c_norms = [n for _, n in canon]
    w_norms = [w["norm"] for w in w_norm]

    sm = SequenceMatcher(None, c_norms, w_norms, autojunk=False)
    aligned: list[dict[str, Any] | None] = [None] * len(canon)

    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag == "equal":
            for k in range(i2 - i1):
                w = w_norm[j1 + k]
                aligned[i1 + k] = {
                    "text": canon[i1 + k][0],
                    "norm": canon[i1 + k][1],
                    "start": round(w["start"], 4),
                    "end": round(w["end"], 4),
                    "matched": True,
                }
        elif tag == "replace" and (j2 > j1):
            span_st = w_norm[j1]["start"]
            span_en = w_norm[j2 - 1]["end"]
            n_c = i2 - i1
            weights = [max(2, len(canon[i1 + k][1])) for k in range(n_c)]
            w_sum = float(sum(weights))
            cur = span_st
            for k in range(n_c):
                dur = max(0.03, (span_en - span_st) * (weights[k] / w_sum))
                aligned[i1 + k] = {
                    "text": canon[i1 + k][0],
                    "norm": canon[i1 + k][1],
                    "start": round(cur, 4),
                    "end": round(min(span_en, cur + dur), 4),
                    "matched": False,
                }
                cur += dur

    # Interpolate any remaining unmatched runs smoothly between neighbors
    n = len(aligned)
    i = 0
    while i < n:
        if aligned[i] is not None:
            i += 1
            continue
        j = i
        while j < n and aligned[j] is None:
            j += 1
        t0 = aligned[i - 1]["end"] if i > 0 and aligned[i - 1] is not None else 0.04
        t1 = aligned[j]["start"] if j < n and aligned[j] is not None else spoken_duration
        if t1 <= t0 + 0.04 * (j - i):
            t1 = t0 + 0.14 * (j - i)
        dt = (t1 - t0) / (j - i)
        for k in range(j - i):
            aligned[i + k] = {
                "text": canon[i + k][0],
                "norm": canon[i + k][1],
                "start": round(t0 + k * dt, 4),
                "end": round(t0 + (k + 1) * dt, 4),
                "matched": False,
            }
        i = j

    # Prevent Whisper from stretching the opening word of Clip 2 ("To save her career") across the 0.35s breath gap
    for idx in range(1, len(aligned) - 1):
        cur_item = aligned[idx]
        nxt_item = aligned[idx + 1]
        if cur_item and nxt_item and cur_item["norm"] == "to" and nxt_item["norm"] == "save":
            if float(cur_item["start"]) < clip2_start < float(cur_item["end"]) + 0.15:
                cur_item["start"] = round(clip2_start, 4)
                cur_item["end"] = round(max(clip2_start + 0.08, float(cur_item["end"])), 4)
            break

    words_final: list[dict[str, Any]] = []
    prev_t = 0.0
    for idx, item in enumerate(aligned):
        assert item is not None
        st = max(prev_t, float(item["start"]))
        en = max(st + 0.03, float(item["end"]))
        prev_t = st
        words_final.append(
            {
                "index": idx,
                "text": item["text"],
                "start": round(st, 4),
                "end": round(en, 4),
                "matched": bool(item["matched"]),
            }
        )

    matched_cnt = sum(1 for w in words_final if w["matched"])
    print(f"[whisper] Reconciled {len(words_final)} canonical words ({matched_cnt}/{len(words_final)} exact matches)")

    # Locate sequential narrative cues
    cues: dict[str, Any] = {}
    cursor = 0
    for cue_name, toks in CUES_SPEC:
        tnorms = [_norm_token(t) for t in toks]
        found_idx = -1
        for k in range(cursor, len(words_final) - len(tnorms) + 1):
            if all(_norm_token(words_final[k + m]["text"]) == tnorms[m] for m in range(len(tnorms))):
                found_idx = k
                break
        if found_idx < 0:
            raise RuntimeError(f"Could not find cue {cue_name} tokens {toks!r} from word {cursor}")
        end_idx = found_idx + len(tnorms) - 1
        cues[cue_name] = round(words_final[found_idx]["start"], 4)
        cues[f"{cue_name}_end"] = round(words_final[end_idx]["end"], 4)
        cursor = found_idx + 1

    # Also expose razor-sharp accent word timestamps for visual/SFX hits
    for w in words_final:
        if _norm_token(w["text"]) == "impossible":
            cues["cue_impossible_word"] = w["start"]
        elif _norm_token(w["text"]) == "not" and w["start"] > 30.0:
            cues["cue_not_real_word"] = w["start"]

    cues["first_word_start"] = words_final[0]["start"]
    cues["last_word_end"] = words_final[-1]["end"]
    return words_final, cues


def _peak_normalize_db(sig: np.ndarray, target_peak_db: float) -> np.ndarray:
    peak = float(np.max(np.abs(sig)))
    if peak < 1e-12:
        return sig
    target_lin = 10.0 ** (target_peak_db / 20.0)
    return sig * (target_lin / peak)


def _place_stereo(bus: np.ndarray, clip: np.ndarray, start_sec: float, sr: int = SAMPLE_RATE) -> None:
    i0 = int(round(start_sec * sr))
    if i0 < 0:
        clip = clip[-i0:]
        i0 = 0
    if i0 >= len(bus) or len(clip) == 0:
        return
    i1 = min(len(bus), i0 + len(clip))
    bus[i0:i1] += clip[: i1 - i0]


def _make_prism_split_shimmer(sr: int = SAMPLE_RATE) -> np.ndarray:
    """1. Prism Split Shimmer (-17 dB peak): Soft crystalline harmonic chord sweep +
    warm glassy resonance as the 3D star splits into a glowing rainbow spectrum.
    """
    dur = 1.45
    n = int(round(dur * sr))
    t = np.arange(n, dtype=np.float64) / sr

    # Warm crystalline Dsus2 / Dmaj9 shimmer harmonics (clean, airy, zero harshness)
    notes = [
        (293.66, 0.34, 0.00, 0.90),  # D4
        (440.00, 0.42, 0.03, 0.85),  # A4
        (587.33, 0.48, 0.06, 0.82),  # D5
        (659.25, 0.36, 0.10, 0.78),  # E5
        (880.00, 0.32, 0.14, 0.72),  # A5
        (1174.66, 0.22, 0.18, 0.65), # D6
        (1318.51, 0.14, 0.22, 0.58), # E6
    ]
    left = np.zeros(n, dtype=np.float64)
    right = np.zeros(n, dtype=np.float64)
    for idx, (freq, amp, delay, decay_tau) in enumerate(notes):
        dt = np.maximum(0.0, t - delay)
        active = (t >= delay).astype(np.float64)
        env = active * (1.0 - np.exp(-dt / 0.045)) * np.exp(-dt / decay_tau)
        # Subtle crystalline stereo shimmer detuning & gentle upward prism glide
        glide = 1.0 + 0.008 * np.exp(-dt / 0.18)
        ph_l = 2.0 * np.pi * np.cumsum((freq * glide - 0.85) / sr)
        ph_r = 2.0 * np.pi * np.cumsum((freq * glide + 0.85) / sr)
        tone_l = np.sin(ph_l) + 0.18 * np.sin(2.0 * ph_l)
        tone_r = np.sin(ph_r) + 0.18 * np.sin(2.0 * ph_r)
        pan = 0.5 + 0.26 * math.sin(idx * 1.15)
        left += amp * env * tone_l * (1.0 - pan * 0.35)
        right += amp * env * tone_r * (0.65 + pan * 0.35)

    # Warm glassy bandpass air sweep (filtered gentle pink-ish air, no harsh hiss)
    rng = np.random.default_rng(192501)
    noise = rng.standard_normal(n)
    b_bp, a_bp = scipy_signal.butter(3, [950.0 / (sr / 2.0), 3400.0 / (sr / 2.0)], btype="band")
    glass_air = scipy_signal.filtfilt(b_bp, a_bp, noise)
    air_env = (1.0 - np.exp(-t / 0.09)) * np.exp(-t / 0.38) * np.sin(np.pi * np.clip(t / dur, 0.0, 1.0))
    left += 0.12 * glass_air * air_env
    right += 0.12 * np.roll(glass_air, 140) * air_env

    stereo = np.stack([left, right], axis=1)
    # Gentle low-pass at 5.2 kHz for silky warm filmic sheen
    b_lp, a_lp = scipy_signal.butter(2, 5200.0 / (sr / 2.0), btype="low")
    stereo[:, 0] = scipy_signal.filtfilt(b_lp, a_lp, stereo[:, 0])
    stereo[:, 1] = scipy_signal.filtfilt(b_lp, a_lp, stereo[:, 1])

    # Smooth fade edges
    fn = int(round(0.020 * sr))
    stereo[:fn] *= np.linspace(0.0, 1.0, fn)[:, None]
    stereo[-fn:] *= np.linspace(1.0, 0.0, fn)[:, None]
    return _peak_normalize_db(stereo, -17.0)


def _make_spectral_lock_hum(sr: int = SAMPLE_RATE) -> np.ndarray:
    """2. Spectral Lock Hum (-21 dB peak): Warm low-mid crystalline swell as hidden
    Hydrogen Balmer lines illuminate across the spectrum.
    """
    dur = 1.85
    n = int(round(dur * sr))
    t = np.arange(n, dtype=np.float64) / sr

    # Velvety symmetric bloom envelope
    u = t / dur
    env = np.sin(np.pi * np.clip(u, 0.0, 1.0)) ** 1.65
    # Warm low-mid harmonic resonance (D3 + A3 + D4 + subtle F#4/A4 lock shimmer)
    freqs = [
        (146.83, 0.55, 0.30),
        (220.00, 0.48, 0.45),
        (293.66, 0.42, 0.60),
        (440.00, 0.28, 0.72),
        (587.33, 0.18, 0.80),
    ]
    left = np.zeros(n, dtype=np.float64)
    right = np.zeros(n, dtype=np.float64)
    for freq, amp, detune in freqs:
        vib = 1.0 + 0.0018 * np.sin(2.0 * np.pi * 2.2 * t)
        ph_l = 2.0 * np.pi * np.cumsum((freq * vib - detune) / sr)
        ph_r = 2.0 * np.pi * np.cumsum((freq * vib + detune) / sr)
        left += amp * np.sin(ph_l)
        right += amp * np.sin(ph_r)

    stereo = np.stack([left, right], axis=1) * env[:, None]
    b_lp, a_lp = scipy_signal.butter(2, 2400.0 / (sr / 2.0), btype="low")
    stereo[:, 0] = scipy_signal.filtfilt(b_lp, a_lp, stereo[:, 0])
    stereo[:, 1] = scipy_signal.filtfilt(b_lp, a_lp, stereo[:, 1])
    return _peak_normalize_db(stereo, -21.0)


def _make_red_stamp_thud(sr: int = SAMPLE_RATE) -> np.ndarray:
    """3. Red-Stamp / Strike Thud (-16 dB peak): Deep, muffled cinema drum thud
    (68 Hz -> 34 Hz, 180ms main body, zero clipping, warm felt impact).
    """
    dur = 0.28
    n = int(round(dur * sr))
    t = np.arange(n, dtype=np.float64) / sr

    # Smooth exponential pitch drop 68 Hz -> 34 Hz over 180ms
    f_t = 34.0 + 34.0 * np.exp(-t / 0.055)
    phase = 2.0 * np.pi * np.cumsum(f_t / sr)

    # Felt-mallet attack (10ms smooth rise, zero click!) + 180ms deep damped decay
    attack = 1.0 - np.exp(-t / 0.007)
    decay = np.exp(-t / 0.068)
    body = (np.sin(phase) + 0.26 * np.sin(2.0 * phase + 0.4)) * attack * decay

    # Subtle muffled wood/paper stamp transient (strictly low-passed < 280 Hz)
    rng = np.random.default_rng(192503)
    burst = rng.standard_normal(n) * np.exp(-t / 0.016) * (1.0 - np.exp(-t / 0.003))
    b_muf, a_muf = scipy_signal.butter(3, 280.0 / (sr / 2.0), btype="low")
    muffled_hit = scipy_signal.lfilter(b_muf, a_muf, burst)

    mono = body + 0.45 * muffled_hit
    # Gentle low-pass at 340 Hz to guarantee warm muffled cinema drum tone
    b_lp, a_lp = scipy_signal.butter(2, 340.0 / (sr / 2.0), btype="low")
    mono = scipy_signal.lfilter(b_lp, a_lp, mono)
    # Soft fade-out tail
    tail_n = int(round(0.030 * sr))
    mono[-tail_n:] *= np.linspace(1.0, 0.0, tail_n)

    stereo = np.stack([mono, mono], axis=1)
    return _peak_normalize_db(stereo, -16.0)


def _make_vindication_swell(sr: int = SAMPLE_RATE) -> np.ndarray:
    """4. Vindication Swell (-18 dB peak): Subtle breathy reverse-piano swell lifting
    into the golden finale on "Then history checked the math".
    """
    dur = 1.95
    peak_pos = 0.92  # Reverse-piano climax lands right at 0.92s into clip
    n = int(round(dur * sr))
    n_rev = int(round(peak_pos * sr))
    n_tail = n - n_rev

    # Part A: Reverse-piano harmonic bloom (build exponential attack by time-reversing a natural piano decay!)
    t_fwd = np.arange(n_rev, dtype=np.float64) / sr
    chord_rev = [
        (146.83, 0.36, 0.24),  # D3
        (220.00, 0.44, 0.22),  # A3
        (293.66, 0.50, 0.20),  # D4
        (369.99, 0.34, 0.19),  # F#4 (subtle golden Picardy lift!)
        (440.00, 0.38, 0.18),  # A4
        (587.33, 0.26, 0.16),  # D5
    ]
    rev_l = np.zeros(n_rev, dtype=np.float64)
    rev_r = np.zeros(n_rev, dtype=np.float64)
    for freq, amp, tau in chord_rev:
        # Forward damped piano tone with soft hammer overtones, then reversed!
        tone_l = (
            np.sin(2.0 * np.pi * (freq - 0.5) * t_fwd)
            + 0.32 * np.sin(2.0 * np.pi * 2.0 * (freq - 0.5) * t_fwd) * np.exp(-t_fwd / 0.14)
            + 0.12 * np.sin(2.0 * np.pi * 3.0 * (freq - 0.5) * t_fwd) * np.exp(-t_fwd / 0.08)
        ) * np.exp(-t_fwd / tau)
        tone_r = (
            np.sin(2.0 * np.pi * (freq + 0.5) * t_fwd)
            + 0.32 * np.sin(2.0 * np.pi * 2.0 * (freq + 0.5) * t_fwd) * np.exp(-t_fwd / 0.14)
            + 0.12 * np.sin(2.0 * np.pi * 3.0 * (freq + 0.5) * t_fwd) * np.exp(-t_fwd / 0.08)
        ) * np.exp(-t_fwd / tau)
        rev_l += amp * tone_l
        rev_r += amp * tone_r

    # Reverse in time so energy blooms organically into the downbeat!
    rev_l = rev_l[::-1]
    rev_r = rev_r[::-1]
    # Add soft breathy filtered air sweep into the downbeat
    rng = np.random.default_rng(192504)
    air_raw = rng.standard_normal(n_rev)
    b_air, a_air = scipy_signal.butter(3, [420.0 / (sr / 2.0), 1950.0 / (sr / 2.0)], btype="band")
    air = scipy_signal.filtfilt(b_air, a_air, air_raw)
    air_env = (np.linspace(0.0, 1.0, n_rev) ** 2.4) * np.exp(-np.maximum(0.0, np.linspace(0.0, 1.0, n_rev) - 0.96) * 18.0)
    rev_l += 0.14 * air * air_env
    rev_r += 0.14 * np.roll(air, 110) * air_env

    # Part B: Warm golden piano release bloom right on downbeat
    t_tail = np.arange(n_tail, dtype=np.float64) / sr
    tail_l = np.zeros(n_tail, dtype=np.float64)
    tail_r = np.zeros(n_tail, dtype=np.float64)
    for freq, amp, _ in chord_rev:
        env = np.exp(-t_tail / 0.42)
        tail_l += amp * 0.85 * np.sin(2.0 * np.pi * (freq - 0.5) * t_tail) * env
        tail_r += amp * 0.85 * np.sin(2.0 * np.pi * (freq + 0.5) * t_tail) * env

    # Smooth crossfade join at peak_pos (30ms overlap blend)
    xf = int(round(0.030 * sr))
    u = np.linspace(0.0, 1.0, xf)
    fo = 0.5 * (1.0 + np.cos(np.pi * u))
    fi = 1.0 - fo
    left = np.concatenate([rev_l[:-xf], rev_l[-xf:] * fo + tail_l[:xf] * fi, tail_l[xf:]])
    right = np.concatenate([rev_r[:-xf], rev_r[-xf:] * fo + tail_r[:xf] * fi, tail_r[xf:]])

    stereo = np.stack([left, right], axis=1)
    b_lp, a_lp = scipy_signal.butter(2, 3800.0 / (sr / 2.0), btype="low")
    stereo[:, 0] = scipy_signal.filtfilt(b_lp, a_lp, stereo[:, 0])
    stereo[:, 1] = scipy_signal.filtfilt(b_lp, a_lp, stereo[:, 1])

    fn = int(round(0.030 * sr))
    stereo[:fn] *= np.linspace(0.0, 1.0, fn)[:, None]
    stereo[-fn:] *= np.linspace(1.0, 0.0, fn)[:, None]
    return _peak_normalize_db(stereo, -18.0)


def synthesize_sfx_bus(cues: dict[str, Any], total_duration: float, out_dir: Path) -> tuple[Path, list[dict[str, Any]]]:
    """Synthesize all 4 warm cinematic SFX layers at 48 kHz and save `sfx_bus.wav`."""
    n_total = int(round(total_duration * SAMPLE_RATE))
    bus = np.zeros((n_total, 2), dtype=np.float64)
    events: list[dict[str, Any]] = []

    # 1. Prism Split Shimmer (-17 dB peak, at t = 0.35s)
    shimmer = _make_prism_split_shimmer(SAMPLE_RATE)
    t_prism = 0.35
    _place_stereo(bus, shimmer, t_prism)
    events.append({"name": "prism_split_shimmer", "time_sec": t_prism, "peak_db": -17.0})

    # 2. Spectral Lock Hum (-21 dB peak, on "temperature hides hydrogen")
    hum = _make_spectral_lock_hum(SAMPLE_RATE)
    t_hum = max(0.0, float(cues["cue_temp_hides_h"]) - 0.06)
    _place_stereo(bus, hum, t_hum)
    events.append({"name": "spectral_lock_hum", "time_sec": round(t_hum, 4), "peak_db": -21.0})

    # 3. Red-Stamp / Strike Thud (-16 dB peak, on "called it impossible" AND "almost certainly not real")
    thud = _make_red_stamp_thud(SAMPLE_RATE)
    t_imp = float(cues.get("cue_impossible_word", cues["cue_impossible"]))
    t_not_real = float(cues.get("cue_not_real_word", cues["cue_not_real"]))
    _place_stereo(bus, thud, t_imp)
    _place_stereo(bus, thud, t_not_real)
    events.append({"name": "red_stamp_thud_impossible", "time_sec": round(t_imp, 4), "peak_db": -16.0})
    events.append({"name": "red_stamp_thud_not_real", "time_sec": round(t_not_real, 4), "peak_db": -16.0})

    # 4. Vindication Swell (-18 dB peak, climax right on "Then history checked the math")
    swell = _make_vindication_swell(SAMPLE_RATE)
    # Climax inside swell is at 0.92s -> start 0.85s before cue_history_checked so it lifts right into the words!
    t_swell_climax = float(cues["cue_history_checked"])
    t_swell_start = max(0.0, t_swell_climax - 0.85)
    _place_stereo(bus, swell, t_swell_start)
    events.append(
        {
            "name": "vindication_swell",
            "start_sec": round(t_swell_start, 4),
            "climax_sec": round(t_swell_climax, 4),
            "peak_db": -18.0,
        }
    )

    # Hard safety soft-clip protection (never reaches clipping even if two cues overlap)
    peak = float(np.max(np.abs(bus)))
    if peak > 0.70:
        bus *= 0.70 / peak

    sfx_wav = out_dir / "sfx_bus.wav"
    _write_wav_f32(sfx_wav, bus, SAMPLE_RATE)
    print(f"[sfx] Synthesized {len(events)} warm cinematic SFX cues at 48 kHz -> {sfx_wav.name}")
    return sfx_wav, events


def _synthesize_fallback_music(total_duration: float, cue_vindication: float, out_wav: Path) -> None:
    """Emotional minimalist D-minor solo piano + warm cello/pad progression fallback."""
    n = int(round(total_duration * SAMPLE_RATE))
    t = np.arange(n, dtype=np.float64) / SAMPLE_RATE
    left = np.zeros(n, dtype=np.float64)
    right = np.zeros(n, dtype=np.float64)

    # Progression: Dm -> Bb -> F -> C (64 BPM / 3.75s per bar), lifting softly on vindication
    bar_dur = 3.75
    chords = [
        (73.42, [146.83, 220.00, 293.66, 349.23, 440.00]),  # Dm
        (58.27, [116.54, 174.61, 233.08, 293.66, 349.23]),  # Bb
        (87.31, [174.61, 220.00, 261.63, 349.23, 440.00]),  # F
        (65.41, [130.81, 196.00, 261.63, 329.63, 392.00]),  # C
    ]
    n_bars = int(math.ceil(total_duration / bar_dur))
    for b in range(n_bars):
        b_start = b * bar_dur
        bass_f, notes = chords[b % len(chords)]
        # Emotional arc: hushed during rejection, warmer swell after vindication
        is_vind = (b_start + bar_dur * 0.5) >= cue_vindication
        dyn = 1.25 if is_vind else 0.78

        # Warm cello/pad bed
        i0 = int(round(b_start * SAMPLE_RATE))
        i1 = min(n, int(round((b_start + bar_dur + 0.4) * SAMPLE_RATE)))
        if i1 > i0:
            tb = np.arange(i1 - i0, dtype=np.float64) / SAMPLE_RATE
            pad_env = np.sin(np.pi * np.clip(tb / (bar_dur + 0.4), 0.0, 1.0)) ** 1.3
            cello = (
                0.50 * np.sin(2.0 * np.pi * bass_f * tb)
                + 0.25 * np.sin(2.0 * np.pi * bass_f * 2.0 * tb)
                + 0.14 * np.sin(2.0 * np.pi * notes[1] * tb)
            ) * pad_env * dyn * 0.32
            left[i0:i1] += cello
            right[i0:i1] += cello

        # Minimalist solo piano arpeggio pulses
        steps = 8
        step_dt = bar_dur / steps
        pattern = [0, 2, 3, 2, 1, 2, 4, 2]
        for s in range(steps):
            st_t = b_start + s * step_dt
            if st_t >= total_duration:
                break
            pf = notes[pattern[s]]
            ni0 = int(round(st_t * SAMPLE_RATE))
            ni1 = min(n, ni0 + int(round(1.9 * SAMPLE_RATE)))
            if ni1 <= ni0:
                continue
            tn = np.arange(ni1 - ni0, dtype=np.float64) / SAMPLE_RATE
            env = (1.0 - np.exp(-tn / 0.008)) * np.exp(-tn / 0.72) * dyn * 0.26
            tone = (
                np.sin(2.0 * np.pi * pf * tn)
                + 0.28 * np.sin(2.0 * np.pi * 2.0 * pf * tn) * np.exp(-tn / 0.28)
                + 0.09 * np.sin(2.0 * np.pi * 3.0 * pf * tn) * np.exp(-tn / 0.14)
            ) * env
            pan = 0.42 + 0.16 * (s / steps)
            left[ni0:ni1] += tone * (1.0 - pan * 0.25)
            right[ni0:ni1] += tone * (0.75 + pan * 0.25)

    stereo = np.stack([left, right], axis=1)
    b_lp, a_lp = scipy_signal.butter(2, 3200.0 / (SAMPLE_RATE / 2.0), btype="low")
    stereo[:, 0] = scipy_signal.filtfilt(b_lp, a_lp, stereo[:, 0])
    stereo[:, 1] = scipy_signal.filtfilt(b_lp, a_lp, stereo[:, 1])

    fi_n = int(round(MUSIC_FADE_IN_SEC * SAMPLE_RATE))
    fo_n = int(round(MUSIC_FADE_OUT_SEC * SAMPLE_RATE))
    stereo[:fi_n] *= np.linspace(0.0, 1.0, fi_n)[:, None]
    stereo[-fo_n:] *= np.linspace(1.0, 0.0, fo_n)[:, None]
    _write_wav_f32(out_wav, stereo, SAMPLE_RATE)


def _find_music_start_offset(music_path: Path, total_duration: float, cue_vindication: float) -> tuple[float, str]:
    """Skip quiet dead intro, and if a full-length cinematic track (e.g. Experience) has a strong
    orchestral swell later in the track, align that swell right onto `cue_vindication`!
    """
    y16 = _load_16k_mono_f32(music_path)
    sr = 16000
    dur = len(y16) / float(sr)

    # 1. Locate end of quiet dead intro (> -42 dB over 50ms window)
    hop = int(0.05 * sr)
    n_bins = len(y16) // hop
    rms_50 = 10.0 * np.log10(np.mean(y16[: n_bins * hop].reshape(n_bins, hop) ** 2, axis=1) + 1e-12)
    above = np.where(rms_50 > -42.0)[0]
    intro_end = float(above[0] * 0.05) if len(above) > 0 else 0.0

    # 2. If track is long enough (> total_duration + 60s), scan for the prominent emotional swell
    #    where 4-second RMS jumps significantly (>= 3.0 dB) so climax hits "Then history checked the math"!
    if dur >= total_duration + 60.0:
        step = int(0.5 * sr)
        n_half = len(y16) // step
        rms_half = 10.0 * np.log10(np.mean(y16[: n_half * step].reshape(n_half, step) ** 2, axis=1) + 1e-12)
        best_t = None
        best_jump = 0.0
        # Search window where aligning climax to cue_vindication keeps start >= intro_end and end <= dur - 2s
        min_climax = intro_end + cue_vindication + 2.0
        max_climax = min(dur - (total_duration - cue_vindication) - 2.0, 165.0)
        for k in range(int(min_climax * 2), max(int(min_climax * 2), int(max_climax * 2))):
            before = float(np.mean(rms_half[max(0, k - 8) : k]))
            after = float(np.mean(rms_half[k : min(n_half, k + 8)]))
            jump = after - before
            # Favor strong emotional swell (e.g. -16 dB -> -11 dB in Experience at 124.0s)
            if jump > best_jump and after > -15.0:
                best_jump = jump
                best_t = k * 0.5
        if best_t is not None and best_jump >= 2.8:
            offset = max(intro_end, best_t - cue_vindication)
            return round(offset, 3), f"aligned orchestral swell ({best_t:.1f}s, +{best_jump:.1f} dB) to vindication ({cue_vindication:.2f}s)"

    return round(intro_end, 3), f"skipped quiet dead intro ({intro_end:.2f}s)"


def build_music_stem(
    music_path: Path | None,
    total_duration: float,
    cue_vindication: float,
    out_dir: Path,
) -> tuple[Path, dict[str, Any]]:
    """Prepare 48 kHz stereo `music_stem.wav` normalized cleanly to -23.0 LUFS."""
    raw_music_wav = out_dir / "_music_cut_48k.wav"
    music_stem_wav = out_dir / "music_stem.wav"

    if music_path is not None and music_path.exists():
        offset_sec, align_note = _find_music_start_offset(music_path, total_duration, cue_vindication)
        src_dur = _probe_duration(music_path)
        fade_out_start = max(0.0, total_duration - MUSIC_FADE_OUT_SEC)

        af_chain = (
            f"afade=t=in:st=0:d={MUSIC_FADE_IN_SEC:.3f}:curve=qsin,"
            f"afade=t=out:st={fade_out_start:.3f}:d={MUSIC_FADE_OUT_SEC:.3f}:curve=qsin"
        )
        cmd = ["ffmpeg", "-y", "-hide_banner", "-vn"]
        if src_dur - offset_sec < total_duration + 0.5:
            cmd += ["-stream_loop", "-1"]
        cmd += [
            "-ss",
            f"{offset_sec:.3f}",
            "-i",
            str(music_path),
            "-t",
            f"{total_duration:.4f}",
            "-af",
            af_chain,
            "-ar",
            str(SAMPLE_RATE),
            "-ac",
            "2",
            "-c:a",
            "pcm_f32le",
            str(raw_music_wav),
        ]
        _run_ffmpeg(cmd)
        source_desc = f"uploaded:{music_path.name} ({align_note}, offset={offset_sec:.3f}s)"
        print(f"[music] Prepared uploaded track {music_path.name} ({align_note}, start={offset_sec:.3f}s)")
    else:
        _synthesize_fallback_music(total_duration, cue_vindication, raw_music_wav)
        source_desc = "synthesized:d_minor_piano_cello_fallback"
        print("[music] No uploaded music found; synthesized minimalist D-minor solo piano + warm cello fallback")

    # Normalize cleanly to -23.0 LUFS (~8 dB under -15 LUFS voice)
    ln_stats = _two_pass_loudnorm(
        raw_music_wav,
        music_stem_wav,
        target_i=MUSIC_TARGET_LUFS,
        target_tp=-2.0,
        target_lra=11.0,
    )
    vd = measure_volumedetect(music_stem_wav)

    # Ensure mean_volume sits squarely inside [-26.0, -19.5] dB even for wide-dynamic classical tracks
    if vd["mean_volume_db"] < -25.8 or vd["mean_volume_db"] > -19.7:
        target_mean = -23.0
        delta_db = max(-3.0, min(3.0, target_mean - vd["mean_volume_db"]))
        adj_wav = out_dir / "_music_adj.wav"
        _run_ffmpeg(
            [
                "ffmpeg",
                "-y",
                "-hide_banner",
                "-i",
                str(music_stem_wav),
                "-af",
                f"volume={delta_db:.2f}dB,alimiter=limit=-1.5dB:attack=5:release=60:level=disabled",
                "-ar",
                str(SAMPLE_RATE),
                "-ac",
                "2",
                "-c:a",
                "pcm_f32le",
                str(adj_wav),
            ]
        )
        shutil.move(str(adj_wav), str(music_stem_wav))
        vd = measure_volumedetect(music_stem_wav)
        print(f"[music] Applied gentle {delta_db:+.2f} dB balance trim -> mean={vd['mean_volume_db']:.1f} dB")

    return music_stem_wav, {
        "source": source_desc,
        "target_lufs": MUSIC_TARGET_LUFS,
        "measured_input_i": ln_stats.get("input_i"),
        "volumedetect": vd,
    }


def build_audio(out_dir: Path | None = None) -> dict[str, Any]:
    """Run complete zero-warp audio pipeline and return timeline + audit payload."""
    work_dir = out_dir or (SCRIPT_DIR / "_build")
    work_dir.mkdir(parents=True, exist_ok=True)

    # Step 0: Auto-discover & stage uploaded clips (cleans assets/img/)
    voice_clips, music_path = discover_and_stage_audio()
    print(f"[audio] Staged voice clips: {[p.name for p in voice_clips]}")
    print(f"[audio] Staged music track: {music_path.name if music_path else 'None (will synthesize fallback)'}")

    # Step 1: Strict 1.000x zero-crack voice_master.wav
    voice_master_wav, voice_meta = build_voice_master(voice_clips, work_dir)
    total_duration = float(voice_meta["total_duration_sec"])
    spoken_duration = float(voice_meta["spoken_duration_sec"])

    # Step 2: faster-whisper word-level alignment reconciled against canonical transcript
    print(f"[whisper] Loading faster-whisper '{WHISPER_MODEL_NAME}' (cpu, int8)...")
    model = WhisperModel(WHISPER_MODEL_NAME, device="cpu", compute_type="int8")
    words, cues = align_canonical_transcript(
        model,
        voice_master_wav,
        spoken_duration,
        float(voice_meta["clip2_start_sec"]),
    )
    cues["clip1_end"] = voice_meta["clip1_end_sec"]
    cues["clip2_start"] = voice_meta["clip2_start_sec"]
    cues["spoken_duration"] = spoken_duration
    cues["total_duration"] = total_duration

    # Step 3: Warm 48 kHz Cinematic SFX synthesis + voice_plus_fx.wav (-15.0 LUFS)
    sfx_wav, sfx_events = synthesize_sfx_bus(cues, total_duration, work_dir)
    raw_vfx_wav = work_dir / "_voice_plus_fx_raw.wav"
    voice_plus_fx_wav = work_dir / "voice_plus_fx.wav"
    _run_ffmpeg(
        [
            "ffmpeg",
            "-y",
            "-hide_banner",
            "-i",
            str(voice_master_wav),
            "-i",
            str(sfx_wav),
            "-filter_complex",
            "[0:a][1:a]amix=inputs=2:duration=longest:normalize=0",
            "-ar",
            str(SAMPLE_RATE),
            "-ac",
            "2",
            "-c:a",
            "pcm_f32le",
            str(raw_vfx_wav),
        ]
    )
    _two_pass_loudnorm(
        raw_vfx_wav,
        voice_plus_fx_wav,
        target_i=VOICE_TARGET_LUFS,
        target_tp=-1.5,
        target_lra=11.0,
    )

    # Step 4: Background music_stem.wav (-23.0 LUFS)
    music_stem_wav, music_meta = build_music_stem(
        music_path,
        total_duration,
        float(cues["cue_history_checked"]),
        work_dir,
    )

    # Step 5: Final mix_full.wav via amix=inputs=2:duration=longest:normalize=0 + -1.0 dB alimiter
    mix_full_wav = work_dir / "mix_full.wav"
    _run_ffmpeg(
        [
            "ffmpeg",
            "-y",
            "-hide_banner",
            "-i",
            str(voice_plus_fx_wav),
            "-i",
            str(music_stem_wav),
            "-filter_complex",
            "[0:a][1:a]amix=inputs=2:duration=longest:normalize=0,alimiter=limit=-1.0dB:attack=5:release=60:level=disabled",
            "-ar",
            str(SAMPLE_RATE),
            "-ac",
            "2",
            "-c:a",
            "pcm_f32le",
            str(mix_full_wav),
        ]
    )

    # Step 6: Mandatory volumedetect audit across ALL 4 stems
    stems = {
        "voice_master": voice_master_wav,
        "voice_plus_fx": voice_plus_fx_wav,
        "music_stem": music_stem_wav,
        "mix_full": mix_full_wav,
    }
    audit: dict[str, Any] = {
        "playback_speed": PLAYBACK_SPEED,
        "atempo_applied": ATEMPO_APPLIED,
        "mid_sentence_silenceremove": MID_SENTENCE_SILENCEREMOVE_APPLIED,
        "sample_rate": SAMPLE_RATE,
        "stems": {},
    }
    print("\n=== AUDIO VOLUMEDETECT AUDIT (48 kHz, ZERO-WARP 1.000x) ===")
    for name, wav_p in stems.items():
        vd = measure_volumedetect(wav_p)
        dur = _probe_duration(wav_p)
        audit["stems"][name] = {
            "path": str(wav_p.name),
            "duration_sec": round(dur, 4),
            "mean_volume_db": vd["mean_volume_db"],
            "max_volume_db": vd["max_volume_db"],
        }
        print(
            f"  {name:15s}: dur={dur:6.3f}s | mean={vd['mean_volume_db']:6.1f} dB | max={vd['max_volume_db']:6.1f} dB"
        )
        assert vd["max_volume_db"] <= -0.8, (
            f"CLIPPING DETECTED on {name}: max_volume={vd['max_volume_db']:.2f} dB > -0.8 dB"
        )

    music_mean = audit["stems"]["music_stem"]["mean_volume_db"]
    assert -26.0 <= music_mean <= -19.5, (
        f"music_stem.wav mean_volume={music_mean:.2f} dB outside required [-26.0, -19.5] dB!"
    )
    assert audit["atempo_applied"] is False and audit["playback_speed"] == 1.0
    assert audit["mid_sentence_silenceremove"] is False
    print("[audit] ALL 4 STEMS PASSED: zero clipping (<= -0.8 dB), music mean in [-26.0, -19.5] dB, strict 1.000x zero-warp!")

    # Clean up intermediate temporary files
    for tmp in work_dir.glob("_*.wav"):
        tmp.unlink(missing_ok=True)

    payload: dict[str, Any] = {
        "title": "Ep. 1 · Stolen Astronomy: Cecilia Payne (1925)",
        "transcript": CANONICAL_TRANSCRIPT,
        "voice": voice_meta,
        "music": music_meta,
        "sfx": sfx_events,
        "cues": cues,
        "words": words,
        "audit": audit,
    }
    timeline_path = work_dir / "timeline.json"
    timeline_path.write_text(json.dumps(payload, indent=2), encoding="utf-8")
    print(f"[audio] Saved reconciled timeline & audit -> {timeline_path}")
    return payload


def main() -> None:
    parser = argparse.ArgumentParser(description="Build strict zero-crack audio & timeline for Cecilia Payne Reel.")
    parser.add_argument("--out-dir", type=Path, default=SCRIPT_DIR / "_build", help="Output build directory")
    args = parser.parse_args()
    build_audio(args.out_dir)


if __name__ == "__main__":
    main()
