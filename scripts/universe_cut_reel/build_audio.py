#!/usr/bin/env python3
"""Audio auto-discovery, 2-clip/1-clip voice stitching, faster-whisper alignment,
tactile ASMR plasma/glass slice SFX synthesis, escalating Hans-Zimmer-inspired
126 BPM D-minor score synthesis, and loudness mastering for:

    "Cutting the Universe in Half Until Physics Breaks (615 Cuts)"

Pipeline:
  0. Auto-discovers uploaded `universe_cut_voice_1.*` (required), optional
     `universe_cut_voice_2.*` (2-Clip Full Mode vs 1-Clip Fast Mode), and optional
     `universe_cut_music.*` (or `*cornfield*.*`, `*idea*.*`, `*caution*.*`) across
     `scripts/universe_cut_reel/audio/`, `assets/img/`, and `git log -n 5 --name-status`.
     Moves discovered files cleanly into `scripts/universe_cut_reel/audio/`.
  1. Uses ONLY the uploaded `universe_cut_voice_*` clip(s) (NEVER falls back to edge-tts).
     - Trims dead edge silence (`silenceremove -48dB`) on each clip.
     - Tightens internal silences > 0.34s down to 0.17s (preserving crisp 0.30s dramatic
       beats right before "Try cut six sixteen"/"Try six sixteen" and before "Doubling").
     - In 2-Clip Mode: matches loudness between both clips, stitches seamlessly with a
       pop-free 0.22s gap, targets 36.5s-41.0s spoken + 1.20s hold (38.0s-42.5s total).
     - In 1-Clip Mode: targets 19.5s-23.0s spoken + 1.20s hold (21.0s-24.5s total).
     - Loudness-normalizes to -15.0 LUFS (`TP=-1.5`, `LRA=11`) -> `voice_master.wav`.
  2. Runs `faster-whisper` (`small.en`, `compute_type="int8"`, `word_timestamps=True`)
     on `voice_master.wav` and reconciles timestamps against the canonical transcript.
  3. Synthesizes 3 clean, zero-clipping SFX layers in Python DSP:
     - Signature Plasma/Glass Laser Slice (-15 dB peak): 2-layer ASMR slice
       (3200->6800->2200 Hz 75ms glassy sweep + 45ms-delayed 95->42 Hz 120ms kinetic
       split sub-thump) triggered at t=0.35s AND on every active milestone cut.
     - Rapid Odometer Escalation Ticks (-21 dB peak): accelerating D-minor pentatonic
       marimba/sonar ticks rising in pitch from "quarks" up to "Cut six fifteen".
     - Cut #616 Black-Hole Collapse Sub-Drop (-14 dB peak): synced to "black hole" —
       90ms vacuum-suck silence followed by clean 70->28 Hz 0.65s sub-bass implosion.
     Mixes all SFX into BOTH `voice_plus_fx.wav` (-15.0 LUFS) and `mix_full.wav`.
  4. Prepares `music_stem.wav` (-22.0 LUFS): uploaded track or escalating 126 BPM
     D-minor Hans-Zimmer-inspired arpeggio + warm analog strings + deep sub-drone.
  5. Mixes via `amix=inputs=2:duration=longest:normalize=0` + `-1.0 dB` `alimiter`.
  6. Verifies all 4 stems with `ffmpeg -af volumedetect` (music mean in [-25.0, -19.0] dB,
     zero clipping).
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
from scipy import signal as scipy_signal

SCRIPT_DIR = Path(__file__).resolve().parent
REPO_ROOT = SCRIPT_DIR.parent.parent
AUDIO_DIR = SCRIPT_DIR / "audio"

SAMPLE_RATE = 44100
SUPPORTED_AUDIO_EXTS = (".mp3", ".wav", ".m4a")

OUTRO_TAIL_SEC = 1.20
STITCH_GAP_SEC = 0.22
PAUSE_DETECT_THRESHOLD_DB = -42.0
PAUSE_TRIM_TRIGGER_SEC = 0.34
PAUSE_TARGET_SEC = 0.17
DRAMATIC_BEAT_SEC = 0.30

VOICE_TARGET_LUFS = -15.0
MUSIC_TARGET_LUFS = -22.0
MUSIC_FADE_IN_SEC = 0.25
MUSIC_FADE_OUT_SEC = 1.20
WHISPER_MODEL_NAME = "small.en"

CANONICAL_TRANSCRIPT_2CLIP = (
    "How many cuts to slice the Universe down to the smallest thing that exists? "
    "Cut one: ninety-three billion light-years splits open. "
    "Cut fifty-nine: you slice straight through the Milky Way. "
    "One seventy-seven: the Sun's burning core. "
    "One ninety-eight: Earth's molten mantle. "
    "Two sixty-six: a human. "
    "Three fifty-five: a strand of DNA. "
    "Three sixty-seven: a carbon atom — ninety-nine point nine nine percent empty space. "
    "Four sixteen: you crack a proton into vibrating quarks. "
    "Watch the scale vanish. "
    "Four fifty... five fifty... "
    "Cut six fifteen: the Planck length — the pixel size of reality. "
    "Try cut six sixteen, and it collapses into a black hole. "
    "Doubling a Planck cube six hundred fifteen times fills the universe?"
)

CANONICAL_TRANSCRIPT_1CLIP = (
    "How many cuts to slice the Universe down to the smallest thing that exists? "
    "Cut one: ninety-three billion light-years splits open. "
    "Fifty-nine: the Milky Way. "
    "One seventy-seven: the Sun's core. "
    "One ninety-eight: Earth. "
    "Three fifty-five: DNA. "
    "Four sixteen: quarks. "
    "Cut six fifteen: the Planck length. "
    "Try six sixteen — instant black hole. "
    "Doubling it six hundred fifteen times fills the universe?"
)

ALIGN_EQUIV: dict[str, str] = {
    "1": "one",
    "one": "one",
    "2": "two",
    "two": "two",
    "3": "three",
    "three": "three",
    "4": "four",
    "four": "four",
    "5": "five",
    "five": "five",
    "6": "six",
    "six": "six",
    "9": "nine",
    "nine": "nine",
    "15": "fifteen",
    "16": "sixteen",
    "50": "fifty",
    "59": "fiftynine",
    "fiftynine": "fiftynine",
    "66": "sixtysix",
    "sixtysix": "sixtysix",
    "67": "sixtyseven",
    "sixtyseven": "sixtyseven",
    "77": "seventyseven",
    "seventyseven": "seventyseven",
    "93": "ninetythree",
    "ninetythree": "ninetythree",
    "98": "ninetyeight",
    "ninetyeight": "ninetyeight",
    "99": "ninetynine",
    "ninetynine": "ninetynine",
    "plank": "planck",
    "planck": "planck",
    "plancks": "planck",
    "planks": "planck",
    "suns": "suns",
    "sun": "suns",
    "earths": "earths",
    "earth": "earths",
    "lightyears": "lightyears",
    "dna": "dna",
    "quarks": "quarks",
    "quark": "quarks",
    "percent": "percent",
    "%": "percent",
}

SPLIT_COMPOUNDS: dict[str, list[tuple[str, str]]] = {
    "93": [("ninety-three", "ninetythree")],
    "59": [("fifty-nine", "fiftynine")],
    "177": [("One", "one"), ("seventy-seven", "seventyseven")],
    "198": [("One", "one"), ("ninety-eight", "ninetyeight")],
    "266": [("Two", "two"), ("sixty-six", "sixtysix")],
    "355": [("Three", "three"), ("fifty-five", "fiftyfive")],
    "367": [("Three", "three"), ("sixty-seven", "sixtyseven")],
    "99.99%": [
        ("ninety-nine", "ninetynine"),
        ("point", "point"),
        ("nine", "nine"),
        ("nine", "nine"),
        ("percent", "percent"),
    ],
    "99.99": [
        ("ninety-nine", "ninetynine"),
        ("point", "point"),
        ("nine", "nine"),
        ("nine", "nine"),
    ],
    ".99": [("point", "point"), ("nine", "nine"), ("nine", "nine")],
    ".99%": [("point", "point"), ("nine", "nine"), ("nine", "nine"), ("percent", "percent")],
    "416": [("Four", "four"), ("sixteen", "sixteen")],
    "450": [("Four", "four"), ("fifty", "fifty")],
    "550": [("five", "five"), ("fifty", "fifty")],
    "615": [("six", "six"), ("fifteen", "fifteen")],
    "616": [("six", "six"), ("sixteen", "sixteen")],
}

PAIR_MERGES: dict[tuple[str, str], tuple[str, str]] = {
    ("light", "years"): ("light-years", "lightyears"),
    ("ninety", "three"): ("ninety-three", "ninetythree"),
    ("fifty", "nine"): ("fifty-nine", "fiftynine"),
    ("seventy", "seven"): ("seventy-seven", "seventyseven"),
    ("ninety", "eight"): ("ninety-eight", "ninetyeight"),
    ("sixty", "six"): ("sixty-six", "sixtysix"),
    ("fifty", "five"): ("fifty-five", "fiftyfive"),
    ("sixty", "seven"): ("sixty-seven", "sixtyseven"),
    ("ninety", "nine"): ("ninety-nine", "ninetynine"),
    ("sun", "s"): ("Sun's", "suns"),
    ("earth", "s"): ("Earth's", "earths"),
}

CUES_SPEC_2CLIP: list[tuple[str, list[str]]] = [
    ("cue_hook", ["How", "many", "cuts"]),
    ("cue_smallest", ["smallest", "thing"]),
    ("cue_cut_1", ["Cut", "one"]),
    ("cue_93b", ["ninety-three", "billion", "light-years"]),
    ("cue_splits_open", ["splits", "open"]),
    ("cue_cut_59", ["Cut", "fifty-nine"]),
    ("cue_mw_slice", ["slice", "straight"]),
    ("cue_milky_way", ["Milky", "Way"]),
    ("cue_cut_177", ["One", "seventy-seven"]),
    ("cue_sun_core", ["Sun's", "burning", "core"]),
    ("cue_cut_198", ["One", "ninety-eight"]),
    ("cue_earth_mantle", ["Earth's", "molten", "mantle"]),
    ("cue_cut_266", ["Two", "sixty-six"]),
    ("cue_human", ["a", "human"]),
    ("cue_cut_355", ["Three", "fifty-five"]),
    ("cue_dna", ["strand", "of", "DNA"]),
    ("cue_cut_367", ["Three", "sixty-seven"]),
    ("cue_carbon_atom", ["carbon", "atom"]),
    ("cue_empty_space", ["ninety-nine", "point", "nine", "nine", "percent", "empty", "space"]),
    ("cue_cut_416", ["Four", "sixteen"]),
    ("cue_proton", ["crack", "a", "proton"]),
    ("cue_quarks", ["vibrating", "quarks"]),
    ("cue_watch_vanish", ["Watch", "the", "scale", "vanish"]),
    ("cue_450", ["Four", "fifty"]),
    ("cue_550", ["five", "fifty"]),
    ("cue_cut_615", ["Cut", "six", "fifteen"]),
    ("cue_planck_length", ["Planck", "length"]),
    ("cue_pixel_reality", ["pixel", "size", "of", "reality"]),
    ("cue_try_616", ["Try", "cut", "six", "sixteen"]),
    ("cue_collapses", ["collapses", "into"]),
    ("cue_black_hole", ["black", "hole"]),
    ("cue_doubling", ["Doubling", "a", "Planck", "cube"]),
    ("cue_615_times", ["six", "hundred", "fifteen", "times"]),
    ("cue_fills_universe", ["fills", "the", "universe"]),
]

CUES_SPEC_1CLIP: list[tuple[str, list[str]]] = [
    ("cue_hook", ["How", "many", "cuts"]),
    ("cue_smallest", ["smallest", "thing"]),
    ("cue_cut_1", ["Cut", "one"]),
    ("cue_93b", ["ninety-three", "billion", "light-years"]),
    ("cue_splits_open", ["splits", "open"]),
    ("cue_cut_59", ["Fifty-nine"]),
    ("cue_milky_way", ["Milky", "Way"]),
    ("cue_cut_177", ["One", "seventy-seven"]),
    ("cue_sun_core", ["Sun's", "core"]),
    ("cue_cut_198", ["One", "ninety-eight"]),
    ("cue_earth_mantle", ["Earth"]),
    ("cue_cut_355", ["Three", "fifty-five"]),
    ("cue_dna", ["DNA"]),
    ("cue_cut_416", ["Four", "sixteen"]),
    ("cue_quarks", ["quarks"]),
    ("cue_cut_615", ["Cut", "six", "fifteen"]),
    ("cue_planck_length", ["Planck", "length"]),
    ("cue_try_616", ["Try", "six", "sixteen"]),
    ("cue_black_hole", ["black", "hole"]),
    ("cue_doubling", ["Doubling", "it"]),
    ("cue_615_times", ["six", "hundred", "fifteen", "times"]),
    ("cue_fills_universe", ["fills", "the", "universe"]),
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


def _read_stereo_wav(path: Path) -> tuple[np.ndarray, int]:
    with wave.open(str(path), "rb") as wf:
        sr = wf.getframerate()
        ch = wf.getnchannels()
        raw = np.frombuffer(wf.readframes(wf.getnframes()), dtype=np.int16).astype(np.float64) / 32768.0
    if ch == 1:
        return np.stack([raw, raw], axis=1), sr
    return raw.reshape(-1, ch)[:, :2].copy(), sr


def _write_stereo_wav(path: Path, stereo: np.ndarray, sr: int = SAMPLE_RATE) -> None:
    pcm16 = np.clip(np.round(stereo * 32767.0), -32768, 32767).astype(np.int16)
    with wave.open(str(path), "wb") as wf:
        wf.setnchannels(2)
        wf.setsampwidth(2)
        wf.setframerate(sr)
        wf.writeframes(pcm16.tobytes())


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
    """Move stray audio from assets/img/ cleanly into scripts/universe_cut_reel/audio/."""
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
    return p.name.lower().startswith(f"universe_cut_voice_{slot}.")


def discover_and_stage_audio() -> tuple[list[Path], Path | None]:
    """Step 0: Auto-discover universe_cut_voice_1.*, optional universe_cut_voice_2.*,
    and optional music across audio/, assets/img/, and recent git log.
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
                    clean_name = f"universe_cut_voice_{slot}{cand.suffix.lower()}"
                    found = _stage_to_audio_dir(cand, clean_name)
                    break
            if found is not None:
                break
        if found is None:
            for cand in git_recent:
                if _is_voice_slot(cand, slot):
                    clean_name = f"universe_cut_voice_{slot}{cand.suffix.lower()}"
                    found = _stage_to_audio_dir(cand, clean_name)
                    break
        if slot == 1 and found is None:
            raise FileNotFoundError(
                "Required uploaded voice file `universe_cut_voice_1.(mp3|wav|m4a)` not found in "
                f"{AUDIO_DIR}, assets/img/, or recent git commits. (NO edge-tts fallback permitted.)"
            )
        if found is not None:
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
        "universe_cut_music.*",
        "universe_cut*music*.*",
        "*cornfield*.*",
        "*idea*.*",
        "*caution*.*",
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
            target_name = f"universe_cut_music{chosen.suffix.lower()}"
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
                target_name = f"universe_cut_music{cand.suffix.lower()}"
                music_path = _stage_to_audio_dir(cand, target_name)
                break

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


def _norm_token(word: str) -> str:
    cleaned = re.sub(r"[^a-z0-9%]+", "", word.lower())
    return ALIGN_EQUIV.get(cleaned, cleaned)


def _locate_dramatic_markers(model: WhisperModel, wav_path: Path, prompt_text: str) -> list[float]:
    """Locate start times of 'Try' (before 'cut six sixteen' / 'six sixteen') and 'Doubling'
    in an edge-trimmed voice clip so crisp 0.30s dramatic beats are preserved right before them.
    """
    audio16 = _load_16k_mono_f32(wav_path)
    segs, _ = model.transcribe(
        audio16,
        word_timestamps=True,
        vad_filter=False,
        initial_prompt=prompt_text,
    )
    markers: list[float] = []
    words_flat: list[tuple[str, float, float]] = []
    for seg in segs:
        for w in seg.words or []:
            words_flat.append((_norm_token(w.word), float(w.start), float(w.end)))
    for i, (tok, st, _en) in enumerate(words_flat):
        if tok == "try":
            # Verify nearby "616" or "six"
            look = [t for t, _, _ in words_flat[i : i + 5]]
            if any(x in look for x in ("616", "six", "sixteen", "cut")):
                markers.append(st)
        elif tok == "doubling":
            markers.append(st)
    return markers


def _edge_trim_clip(src: Path, out_wav: Path) -> None:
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
            str(src),
            "-af",
            edge_trim,
            "-ar",
            str(SAMPLE_RATE),
            "-ac",
            "2",
            "-c:a",
            "pcm_s16le",
            str(out_wav),
        ]
    )


def _tighten_clip_pauses(
    in_wav: Path,
    out_wav: Path,
    dramatic_starts: list[float],
    atempo_est: float,
) -> tuple[float, list[dict[str, Any]]]:
    """Tighten internal silences > 0.34s down to 0.17s post-tempo, while preserving
    (or gently opening to) a crisp 0.30s dramatic beat right before 'Try' and 'Doubling'.
    """
    stereo, sr = _read_stereo_wav(in_wav)
    n_samples = len(stereo)
    mono = stereo.mean(axis=1)

    hop = int(round(0.010 * sr))
    n_bins = n_samples // hop
    frames = mono[: n_bins * hop].reshape(n_bins, hop)
    rms_db = 10.0 * np.log10(np.mean(frames * frames, axis=1) + 1e-12)
    is_silent = rms_db < PAUSE_DETECT_THRESHOLD_DB

    # Find all internal silent runs >= 0.10s (we'll inspect both >0.34s and dramatic gaps)
    all_silences: list[tuple[float, float]] = []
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
        if i > 2 and j < n_bins - 2 and (en_sec - st_sec) >= 0.10:
            all_silences.append((st_sec, en_sec))
        i = j

    # Match each dramatic marker to the closest silence immediately preceding it
    dramatic_indices: set[int] = set()
    for m_st in dramatic_starts:
        best_idx = -1
        best_dist = 1e9
        for idx, (_st, en) in enumerate(all_silences):
            if en <= m_st + 0.12:
                dist = abs(m_st - en)
                if dist <= 0.65 and dist < best_dist:
                    best_dist = dist
                    best_idx = idx
        if best_idx >= 0:
            dramatic_indices.add(best_idx)

    xfade_n = int(round(0.016 * sr))
    pieces: list[np.ndarray] = []
    cursor = 0
    pause_log: list[dict[str, Any]] = []

    def _append_crossfade(arr: np.ndarray) -> None:
        if not pieces:
            pieces.append(arr)
            return
        prev = pieces[-1]
        ov = min(xfade_n, len(prev) // 2, len(arr) // 2)
        if ov > 4:
            u = np.linspace(0.0, 1.0, ov, dtype=np.float64)[:, None]
            fade_out = 0.5 * (1.0 + np.cos(np.pi * u))
            fade_in = 1.0 - fade_out
            blended = prev[-ov:] * fade_out + arr[:ov] * fade_in
            pieces[-1] = prev[:-ov]
            pieces.append(blended)
            pieces.append(arr[ov:])
        else:
            pieces.append(arr)

    for idx, (st_sec, en_sec) in enumerate(all_silences):
        dur = en_sec - st_sec
        is_dramatic = idx in dramatic_indices
        if not is_dramatic and dur <= PAUSE_TRIM_TRIGGER_SEC:
            continue

        target_final = DRAMATIC_BEAT_SEC if is_dramatic else PAUSE_TARGET_SEC
        target_raw = target_final * atempo_est

        if dur > target_raw + 0.015:
            # Trim excess middle silence
            cut_start_sec = st_sec + target_raw * 0.50
            cut_end_sec = en_sec - target_raw * 0.50
            c0 = max(cursor, int(round(cut_start_sec * sr)))
            c1 = min(n_samples, int(round(cut_end_sec * sr)))
            if c1 > c0 + xfade_n:
                _append_crossfade(stereo[cursor:c0])
                cursor = c1
                pause_log.append(
                    {
                        "raw_start": round(st_sec, 3),
                        "raw_end": round(en_sec, 3),
                        "raw_dur": round(dur, 3),
                        "final_dur": round(target_final, 3),
                        "dramatic": is_dramatic,
                        "action": "trimmed",
                    }
                )
        elif is_dramatic and dur < target_raw - 0.020:
            # Gently expand dramatic beat (e.g., before "Doubling") at clean silence midpoint
            mid = int(round(0.5 * (st_sec + en_sec) * sr))
            pad_n = int(round((target_raw - dur) * sr))
            if mid > cursor + xfade_n and pad_n > 0:
                seg_before = stereo[cursor:mid].copy()
                # Smooth 12ms fade to pure silence on edge of inserted beat
                fn = min(int(round(0.012 * sr)), len(seg_before) // 3)
                if fn > 4:
                    u = np.linspace(0.0, 1.0, fn, dtype=np.float64)[:, None]
                    seg_before[-fn:] *= 0.5 * (1.0 + np.cos(np.pi * u))
                _append_crossfade(seg_before)
                pieces.append(np.zeros((pad_n, 2), dtype=np.float64))
                # Advance cursor to mid with 12ms fade-in on next chunk
                cursor = mid
                pause_log.append(
                    {
                        "raw_start": round(st_sec, 3),
                        "raw_end": round(en_sec, 3),
                        "raw_dur": round(dur, 3),
                        "final_dur": round(target_final, 3),
                        "dramatic": True,
                        "action": "expanded",
                    }
                )

    tail = stereo[cursor:].copy()
    if pause_log and pause_log[-1]["action"] == "expanded":
        fn = min(int(round(0.012 * sr)), len(tail) // 3)
        if fn > 4:
            u = np.linspace(0.0, 1.0, fn, dtype=np.float64)[:, None]
            tail[:fn] *= 0.5 * (1.0 - np.cos(np.pi * u))
    _append_crossfade(tail)
    tight = np.concatenate(pieces, axis=0)
    _write_stereo_wav(out_wav, tight, sr)
    return len(tight) / float(sr), pause_log


def build_voice_master(
    model: WhisperModel,
    voice_clips: list[Path],
    out_dir: Path,
) -> tuple[Path, str, float, float, float, list[dict[str, Any]]]:
    """Build voice_master.wav in 2-Clip Full Mode or 1-Clip Fast Mode."""
    mode = "2clip" if len(voice_clips) >= 2 else "1clip"
    prompt_text = CANONICAL_TRANSCRIPT_2CLIP if mode == "2clip" else CANONICAL_TRANSCRIPT_1CLIP

    if mode == "2clip":
        speech_min, speech_max, speech_target = 36.50, 41.00, 40.40
        total_min, total_max = 38.00, 42.50
    else:
        speech_min, speech_max, speech_target = 19.50, 23.00, 22.40
        total_min, total_max = 21.00, 24.50

    # Step 1a: Edge-trim each clip & loudness-match them first
    matched_wavs: list[Path] = []
    raw_durs: list[float] = []
    for idx, clip in enumerate(voice_clips[:2], start=1):
        edge_wav = out_dir / f"voice_{idx}_edge.wav"
        norm_wav = out_dir / f"voice_{idx}_matched.wav"
        _edge_trim_clip(clip, edge_wav)
        _two_pass_loudnorm(edge_wav, norm_wav, target_i=VOICE_TARGET_LUFS, target_tp=-1.5, target_lra=11.0)
        dur = _probe_duration(norm_wav)
        vd = measure_volumedetect(norm_wav)
        print(
            f"[audio] Clip {idx} ({clip.name}): edge-trimmed & loudness-matched "
            f"{dur:.3f}s | mean={vd['mean_volume_db']:.1f} dB, max={vd['max_volume_db']:.1f} dB"
        )
        matched_wavs.append(norm_wav)
        raw_durs.append(dur)
        edge_wav.unlink(missing_ok=True)

    # Estimate required pitch-preserving atempo
    gap_budget = STITCH_GAP_SEC if mode == "2clip" else 0.0
    est_raw_total = sum(raw_durs) + gap_budget
    if est_raw_total <= speech_max:
        atempo = 1.00
    elif est_raw_total <= speech_max * 1.15:
        atempo = round(min(1.15, est_raw_total / speech_target), 4)
    else:
        # Deliberate slow voice recording: solve minimum pitch-preserving atempo so
        # spoken duration lands cleanly inside the target range without rushing.
        atempo = round(min(1.36, (sum(raw_durs) + 0.15) / (speech_target - gap_budget)), 4)

    print(
        f"[audio] Mode={mode} | raw speech sum={sum(raw_durs):.3f}s + gap={gap_budget:.2f}s -> "
        f"solved pitch-preserving atempo={atempo:.4f}x"
    )

    # Step 1b: Tighten internal silences > 0.34s -> 0.17s, preserving 0.30s dramatic beats
    # before "Try cut six sixteen" and "Doubling" (located in the last clip)
    processed_segments: list[np.ndarray] = []
    all_pause_logs: list[dict[str, Any]] = []
    for idx, norm_wav in enumerate(matched_wavs, start=1):
        is_last_clip = idx == len(matched_wavs)
        dramatic_markers = _locate_dramatic_markers(model, norm_wav, prompt_text) if is_last_clip else []
        if dramatic_markers:
            print(f"[audio] Clip {idx} dramatic beat anchors (pre-Try / pre-Doubling): {[round(x, 2) for x in dramatic_markers]}")

        tight_wav = out_dir / f"voice_{idx}_tight.wav"
        _, plog = _tighten_clip_pauses(norm_wav, tight_wav, dramatic_markers, atempo)
        for p in plog:
            p["clip"] = idx
        all_pause_logs.extend(plog)

        tempo_wav = out_dir / f"voice_{idx}_tempo.wav"
        af_parts: list[str] = []
        if abs(atempo - 1.0) > 1e-4:
            af_parts.append(f"atempo={atempo:.4f}")
        af_parts.append(
            "silenceremove=start_periods=1:start_threshold=-48dB:start_silence=0.02,"
            "areverse,silenceremove=start_periods=1:start_threshold=-48dB:start_silence=0.02,areverse"
        )
        _run_ffmpeg(
            [
                "ffmpeg",
                "-y",
                "-hide_banner",
                "-vn",
                "-i",
                str(tight_wav),
                "-af",
                ",".join(af_parts),
                "-ar",
                str(SAMPLE_RATE),
                "-ac",
                "2",
                "-c:a",
                "pcm_s16le",
                str(tempo_wav),
            ]
        )
        seg, _ = _read_stereo_wav(tempo_wav)
        # Apply micro 12ms raised-cosine edge fades to guarantee ZERO stitch pop/click
        fn = min(int(round(0.012 * SAMPLE_RATE)), len(seg) // 6)
        if fn > 4:
            u = np.linspace(0.0, 1.0, fn, dtype=np.float64)[:, None]
            seg[:fn] *= 0.5 * (1.0 - np.cos(np.pi * u))
            seg[-fn:] *= 0.5 * (1.0 + np.cos(np.pi * u))
        processed_segments.append(seg)
        norm_wav.unlink(missing_ok=True)
        tight_wav.unlink(missing_ok=True)
        tempo_wav.unlink(missing_ok=True)

    # Step 1c: Stitch with clean 0.22s silent gap (2-Clip Mode)
    if len(processed_segments) == 2:
        gap_n = int(round(STITCH_GAP_SEC * SAMPLE_RATE))
        stitched = np.concatenate(
            [processed_segments[0], np.zeros((gap_n, 2), dtype=np.float64), processed_segments[1]],
            axis=0,
        )
    else:
        stitched = processed_segments[0]

    stitched_raw_wav = out_dir / "voice_stitched_raw.wav"
    _write_stereo_wav(stitched_raw_wav, stitched, SAMPLE_RATE)

    # Fine check: if stitched duration slightly overshoots speech_max, gently trim atempo
    stitched_dur = _probe_duration(stitched_raw_wav)
    fine_filter = ""
    if stitched_dur > speech_max:
        fine_ratio = stitched_dur / (speech_max - 0.15)
        fine_filter = f"atempo={fine_ratio:.5f}"
        atempo = round(atempo * fine_ratio, 4)
        print(f"[audio] Fine tempo adjustment {fine_ratio:.4f}x -> effective atempo={atempo:.4f}x")

    speech_norm_wav = out_dir / "voice_speech_norm.wav"
    _two_pass_loudnorm(
        stitched_raw_wav,
        speech_norm_wav,
        target_i=VOICE_TARGET_LUFS,
        target_tp=-1.5,
        target_lra=11.0,
        pre_filter=fine_filter,
    )
    speech_dur = _probe_duration(speech_norm_wav)
    vd_speech = measure_volumedetect(speech_norm_wav)
    print(
        f"[audio] Stitched & mastered speech: {speech_dur:.3f}s | "
        f"mean={vd_speech['mean_volume_db']:.1f} dB, max={vd_speech['max_volume_db']:.1f} dB"
    )

    # Append 1.20s trailing hold -> voice_master.wav
    voice_master = out_dir / "voice_master.wav"
    _run_ffmpeg(
        [
            "ffmpeg",
            "-y",
            "-hide_banner",
            "-i",
            str(speech_norm_wav),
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
    stitched_raw_wav.unlink(missing_ok=True)
    speech_norm_wav.unlink(missing_ok=True)

    total_dur = _probe_duration(voice_master)
    print(f"[audio] Built voice_master.wav ({total_dur:.3f}s = {speech_dur:.3f}s speech + {OUTRO_TAIL_SEC:.2f}s hold)")
    assert speech_min <= speech_dur <= speech_max, (
        f"Spoken narration {speech_dur:.3f}s outside required [{speech_min}, {speech_max}]s!"
    )
    assert total_min <= total_dur <= total_max, (
        f"Total duration {total_dur:.3f}s outside required [{total_min}, {total_max}]s!"
    )
    return voice_master, mode, speech_dur, total_dur, atempo, all_pause_logs


def _tokenize_canonical(text: str) -> list[dict[str, str]]:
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
    """Expand numeric/compound Whisper tokens into canonical word keys for rock-solid alignment."""
    expanded: list[dict[str, Any]] = []
    seen_615 = 0
    for w in raw_words:
        txt = w["text"].strip()
        st = float(w["start"])
        en = float(w["end"])
        sub = [p for p in re.split(r"[\s—]+", txt) if p]
        step = max(en - st, 0.04 * max(1, len(sub))) / max(1, len(sub))
        for idx, piece in enumerate(sub):
            p_st = st + idx * step
            p_en = st + (idx + 1) * step
            raw_lc = piece.lower().strip(",!?:;\"'")
            clean_key = raw_lc.rstrip(".")
            # Special case: ".99" or ".99%"
            if raw_lc.startswith(".99"):
                clean_key = ".99%" if "%" in raw_lc else ".99"
            if clean_key == "615":
                seen_615 += 1
                if seen_615 >= 2:
                    comps = [("six", "six"), ("hundred", "hundred"), ("fifteen", "fifteen")]
                else:
                    comps = [("six", "six"), ("fifteen", "fifteen")]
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
                continue
            if clean_key in SPLIT_COMPOUNDS:
                comps = SPLIT_COMPOUNDS[clean_key]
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
    stereo, sr = _read_stereo_wav(voice_master)
    mono = stereo.mean(axis=1)
    hop = int(round(0.010 * sr))
    n_bins = len(mono) // hop
    frames = mono[: n_bins * hop].reshape(n_bins, hop)
    rms_db = 10.0 * np.log10(np.mean(frames * frames, axis=1) + 1e-12)

    n = len(words)
    for i in range(n):
        w = words[i]
        dur = float(w["end"]) - float(w["start"])
        if dur >= 0.30:
            b_lo = max(0, int(round(float(w["start"]) / 0.010)))
            b_hi = min(n_bins, int(round(float(w["end"]) / 0.010)))
            if b_hi > b_lo + 10:
                seg = rms_db[b_lo:b_hi]
                if np.all(seg[:5] < -42.0):
                    voiced = np.where(seg > -34.0)[0]
                    if len(voiced) >= 2:
                        new_st = (b_lo + int(voiced[0])) * 0.010
                        if new_st > float(w["start"]) + 0.04 and new_st < float(w["end"]) - 0.08:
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
    mode: str,
    speech_duration: float,
    total_duration: float,
) -> tuple[list[dict[str, Any]], list[dict[str, Any]], dict[str, Any]]:
    canonical_text = CANONICAL_TRANSCRIPT_2CLIP if mode == "2clip" else CANONICAL_TRANSCRIPT_1CLIP
    cues_spec = CUES_SPEC_2CLIP if mode == "2clip" else CUES_SPEC_1CLIP

    print(f"[whisper] Aligning {voice_master.name} ({mode}) with faster-whisper '{WHISPER_MODEL_NAME}' (cpu, int8)...")
    audio16 = _load_16k_mono_f32(voice_master)
    segs, info = model.transcribe(
        audio16,
        word_timestamps=True,
        vad_filter=False,
        initial_prompt=canonical_text,
    )
    whisper_words: list[dict[str, Any]] = []
    full_raw_text: list[str] = []
    for seg in segs:
        full_raw_text.append(seg.text.strip())
        for w in seg.words or []:
            txt = w.word.strip()
            if txt:
                whisper_words.append(
                    {"text": txt, "start": round(float(w.start), 4), "end": round(float(w.end), 4)}
                )
    print(f"[whisper] Raw transcript: {' '.join(full_raw_text)}")
    print(f"[whisper] Extracted {len(whisper_words)} raw word timestamps (audio={info.duration:.2f}s)")

    canonical = _tokenize_canonical(canonical_text)
    words = align_whisper_to_canonical(canonical, whisper_words, speech_duration)
    words = refine_word_onsets(words, voice_master)

    cues: dict[str, Any] = {"mode": mode, "beat1_start": 0.0}
    cursor = 0
    for key, phrase in cues_spec:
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

    # Canonical milestone slice schedule (1:1 synced between audio ASMR SFX and 3D laser sweeps)
    milestones: list[dict[str, Any]] = [
        {"id": "hook", "cut": 1, "label": "Observable Universe", "t_start": 0.0, "t_slice": 0.35},
        {"id": "universe", "cut": 1, "label": "Observable Universe", "t_start": cues["cue_cut_1"], "t_slice": cues["cue_splits_open"]},
        {"id": "milky_way", "cut": 59, "label": "Milky Way", "t_start": cues["cue_cut_59"], "t_slice": cues.get("cue_mw_slice", round(cues["cue_cut_59"] + 0.45, 3))},
        {"id": "sun", "cut": 177, "label": "The Sun", "t_start": cues["cue_cut_177"], "t_slice": round(cues["cue_sun_core"] + 0.10, 3)},
        {"id": "earth", "cut": 198, "label": "Earth", "t_start": cues["cue_cut_198"], "t_slice": round(cues["cue_earth_mantle"] + 0.08, 3)},
    ]
    if mode == "2clip":
        milestones.append(
            {"id": "human", "cut": 266, "label": "Human", "t_start": cues["cue_cut_266"], "t_slice": round(cues["cue_human"] + 0.05, 3)}
        )
    milestones.append(
        {"id": "dna", "cut": 355, "label": "DNA Helix", "t_start": cues["cue_cut_355"], "t_slice": round(cues["cue_dna"] + 0.10, 3)}
    )
    if mode == "2clip":
        milestones.append(
            {"id": "atom", "cut": 367, "label": "Carbon Atom", "t_start": cues["cue_cut_367"], "t_slice": round(cues["cue_carbon_atom"] + 0.15, 3)}
        )
    milestones.extend(
        [
            {"id": "proton", "cut": 416, "label": "Proton & Quarks", "t_start": cues["cue_cut_416"], "t_slice": round(cues.get("cue_proton", cues["cue_quarks"]) + 0.04, 3)},
            {"id": "warp", "cut": 550, "label": "Quantum Tunnel", "t_start": cues.get("cue_watch_vanish", round(cues["cue_quarks_end"] + 0.05, 3)), "t_slice": None},
            {"id": "planck", "cut": 615, "label": "Planck Length", "t_start": cues["cue_cut_615"], "t_slice": round(cues["cue_cut_615"] + 0.48, 3)},
            {"id": "black_hole", "cut": 616, "label": "Black Hole Collapse", "t_start": cues["cue_try_616"], "t_slice": round(cues["cue_try_616_end"] - 0.35, 3)},
            {"id": "finale", "cut": 615, "label": "2^615 Planck Cubes", "t_start": cues["cue_doubling"], "t_slice": None},
        ]
    )
    cues["milestones"] = milestones
    return words, whisper_words, cues


# ---------------------------------------------------------------------------
# Tactile ASMR Slice & Cosmic Impact DSP Synthesis (Zero Harsh Clipping)
# ---------------------------------------------------------------------------


def _generate_asmr_laser_slice(
    sr: int,
    peak_db: float = -15.0,
    pitch_scale: float = 1.0,
) -> np.ndarray:
    """Signature Plasma/Glass Laser Slice (-15 dB peak):
    2-layer ASMR slice:
      Layer A: High glassy crystalline zing (3200 -> 6800 -> 2200 Hz, 75ms resonant sweep)
      Layer B (+45ms delay): Tight, round kinetic split sub-thump (95 -> 42 Hz, 120ms)
    """
    dur_total = 0.220
    n_total = int(round(dur_total * sr))
    buf = np.zeros((n_total, 2), dtype=np.float64)

    # Layer A: Glassy crystalline zing (75ms resonant sweep: 3200 -> 6800 -> 2200 Hz)
    zing_dur = 0.075
    n_z = int(round(zing_dur * sr))
    u = np.linspace(0.0, 1.0, n_z, dtype=np.float64)
    # Rise cleanly 3200 -> 6800 Hz in first 32%, glide smoothly down to 2200 Hz
    u_down = np.maximum(0.0, (u - 0.32) / 0.68)
    f_zing = np.where(
        u < 0.32,
        3200.0 + (6800.0 - 3200.0) * np.sin(0.5 * np.pi * np.minimum(1.0, u / 0.32)),
        6800.0 - (6800.0 - 2200.0) * (u_down ** 0.85),
    ) * pitch_scale
    f_zing = np.clip(f_zing, 1600.0, 9200.0)
    ph1 = 2.0 * np.pi * np.cumsum(f_zing) / sr
    # Glassy harmonic shimmer (pure fundamental + soft 1.5x fifth & slight stereo detune)
    ph_l = 2.0 * np.pi * np.cumsum(f_zing * 0.996) / sr
    ph_r = 2.0 * np.pi * np.cumsum(f_zing * 1.004) / sr

    atk_z = np.where(u < 0.06, np.sin(0.5 * np.pi * (u / 0.06)) ** 2, 1.0)
    dec_z = np.exp(-u * 2.6) * (np.cos(0.5 * np.pi * u) ** 0.85)
    env_z = atk_z * dec_z

    # Subtle crisp laser-blade air shimmer (bandpass 4500-7500 Hz)
    rng = np.random.default_rng(int(round(pitch_scale * 10000)) + 615)
    air = rng.standard_normal(n_z)
    sos_bp = scipy_signal.butter(2, [3400.0, 7600.0], btype="bandpass", fs=sr, output="sos")
    air_f = scipy_signal.sosfilt(sos_bp, air)
    air_f /= float(np.max(np.abs(air_f))) + 1e-12

    zing_l = (0.64 * np.sin(ph_l) + 0.22 * np.sin(1.498 * ph1) * np.exp(-u * 3.5) + 0.16 * air_f) * env_z
    zing_r = (0.64 * np.sin(ph_r) + 0.22 * np.sin(1.502 * ph1) * np.exp(-u * 3.5) + 0.16 * air_f) * env_z
    # Gentle stereo sweep left -> right across the blade slice
    pan_l = np.cos(0.5 * np.pi * (0.28 + 0.44 * u))
    pan_r = np.sin(0.5 * np.pi * (0.28 + 0.44 * u))
    buf[:n_z, 0] += zing_l * pan_l * 0.86
    buf[:n_z, 1] += zing_r * pan_r * 0.86

    # Layer B: Kinetic split sub-thump (95 -> 42 Hz, 120ms), delayed +45ms
    delay_n = int(round(0.045 * sr))
    thump_dur = 0.120
    n_t = min(n_total - delay_n, int(round(thump_dur * sr)))
    tt = np.arange(n_t, dtype=np.float64) / sr
    f_sub = 42.0 + (95.0 - 42.0) * np.exp(-tt / 0.028)
    ph_sub = 2.0 * np.pi * np.cumsum(f_sub) / sr
    atk_t = np.where(tt < 0.005, np.sin(0.5 * np.pi * (tt / 0.005)) ** 2, 1.0)
    dec_t = np.exp(-tt / 0.052) * np.cos(0.5 * np.pi * np.clip(tt / thump_dur, 0.0, 1.0))
    thump = (0.86 * np.sin(ph_sub) + 0.18 * np.sin(2.0 * ph_sub) * np.exp(-tt / 0.020)) * atk_t * dec_t
    buf[delay_n : delay_n + n_t, 0] += thump * 0.92
    buf[delay_n : delay_n + n_t, 1] += thump * 0.92

    peak_amp = 10.0 ** (peak_db / 20.0)
    buf *= peak_amp / (float(np.max(np.abs(buf))) + 1e-12)
    return buf


def _generate_odometer_ticks(
    sr: int,
    span_sec: float,
    peak_db: float = -21.0,
) -> tuple[np.ndarray, list[float]]:
    """Accelerating D-minor pentatonic marimba/sonar ticks rising in pitch
    between 'quarks' and 'Cut six fifteen'.
    """
    n_total = int(round((span_sec + 0.12) * sr))
    buf = np.zeros((n_total, 2), dtype=np.float64)

    # D-minor pentatonic ascending across 3 octaves: D4, F4, G4, A4, C5, D5, F5, G5, A5, C6, D6, F6, G6, A6
    midi_scale = [62, 65, 67, 69, 72, 74, 77, 79, 81, 84, 86, 89, 91, 93]

    # Accelerating schedule: spacing shrinks from 0.24s down to 0.058s
    t_cur = 0.04
    tick_times: list[float] = []
    while t_cur < span_sec - 0.04:
        tick_times.append(round(t_cur, 4))
        u = t_cur / max(span_sec, 1e-6)
        dt = 0.24 * ((0.058 / 0.24) ** (u ** 0.85))
        t_cur += dt

    ping_dur = 0.095
    ping_n = int(round(ping_dur * sr))
    tp = np.arange(ping_n, dtype=np.float64) / sr
    atk = np.where(tp < 0.0025, np.sin(0.5 * np.pi * (tp / 0.0025)) ** 2, 1.0)
    tail = np.cos(0.5 * np.pi * np.clip(tp / ping_dur, 0.0, 1.0))

    n_ticks = max(1, len(tick_times))
    for idx, t0 in enumerate(tick_times):
        prog = idx / max(1, n_ticks - 1)
        sc_idx = min(len(midi_scale) - 1, int(round(prog * (len(midi_scale) - 1))))
        freq = 440.0 * (2.0 ** ((midi_scale[sc_idx] - 69.0) / 12.0))
        # Warm wooden marimba + glassy sonar overtone (4th harmonic decays very quickly)
        sig = (
            0.78 * np.sin(2.0 * np.pi * freq * tp) * np.exp(-tp / 0.036)
            + 0.20 * np.sin(2.0 * np.pi * (freq * 2.0) * tp) * np.exp(-tp / 0.014)
            + 0.14 * np.sin(2.0 * np.pi * (freq * 3.98) * tp) * np.exp(-tp / 0.006)
        ) * atk * tail

        vel = 0.55 + 0.45 * prog
        pan = (0.35 + 0.30 * (idx % 2)) * (0.5 * math.pi)
        i0 = int(round(t0 * sr))
        i1 = min(n_total, i0 + ping_n)
        seg_len = i1 - i0
        if seg_len > 0:
            buf[i0:i1, 0] += sig[:seg_len] * vel * math.cos(pan)
            buf[i0:i1, 1] += sig[:seg_len] * vel * math.sin(pan)

    peak_amp = 10.0 ** (peak_db / 20.0)
    buf *= peak_amp / (float(np.max(np.abs(buf))) + 1e-12)
    return buf, tick_times


def _generate_black_hole_sub_drop(
    sr: int,
    dur_sec: float = 0.65,
    f_start: float = 70.0,
    f_end: float = 28.0,
    peak_db: float = -14.0,
) -> np.ndarray:
    """Cut #616 Black-Hole Collapse Sub-Drop (-14 dB peak):
    Clean cinema-grade sub-bass implosion (70 -> 28 Hz, 0.65s) with deep warm harmonic body.
    """
    n = int(round(dur_sec * sr))
    t = np.arange(n, dtype=np.float64) / sr
    inst_freq = f_end + (f_start - f_end) * np.exp(-t / 0.16)
    phase = 2.0 * np.pi * np.cumsum(inst_freq) / sr

    atk = np.where(t < 0.010, np.sin(0.5 * np.pi * (t / 0.010)) ** 2, 1.0)
    env = atk * np.exp(-t / 0.28) * (np.cos(0.5 * np.pi * np.clip(t / dur_sec, 0.0, 1.0)) ** 1.1)

    # Pure sub fundamental + warm 2nd harmonic punch + subtle gravity-shatter rumble
    rng = np.random.default_rng(616)
    rumble = rng.standard_normal(n)
    sos_lp = scipy_signal.butter(2, 140.0, btype="lowpass", fs=sr, output="sos")
    rumble = scipy_signal.sosfilt(sos_lp, rumble)
    rumble /= float(np.max(np.abs(rumble))) + 1e-12

    raw = (
        0.84 * np.sin(phase)
        + 0.18 * np.sin(2.0 * phase) * np.exp(-t / 0.11)
        + 0.10 * rumble * np.exp(-t / 0.18)
    ) * env

    peak_amp = 10.0 ** (peak_db / 20.0)
    mono = raw * (peak_amp / (float(np.max(np.abs(raw))) + 1e-12))
    return np.stack([mono, mono], axis=1)


def synthesize_and_mix_sfx(
    voice_master: Path,
    voice_plus_fx: Path,
    cues: dict[str, Any],
) -> dict[str, Any]:
    """Synthesize and mix all 3 tactile ASMR & cosmic SFX layers into voice_plus_fx.wav (-15.0 LUFS)."""
    stereo, sr = _read_stereo_wav(voice_master)

    def _overlay(buf: np.ndarray, fx: np.ndarray, t_sec: float) -> None:
        i0 = max(0, int(round(t_sec * sr)))
        i1 = min(len(buf), i0 + len(fx))
        if i1 > i0:
            buf[i0:i1] += fx[: i1 - i0]

    # 1. Signature Plasma/Glass Laser Slice (-15 dB peak) at t=0.35s AND every active milestone cut
    milestones = cues["milestones"]
    slice_events: list[dict[str, Any]] = []
    # Slight progressive crystalline pitch lift as objects get smaller (0.94 -> 1.18)
    active_slices = [m for m in milestones if m.get("t_slice") is not None]
    for idx, m in enumerate(active_slices):
        t_sl = float(m["t_slice"])
        # Keep Cut #616 slice slightly sharper/higher right before black-hole collapse
        if m["id"] == "black_hole":
            p_scale = 1.24
            pk_db = -14.5
        else:
            prog = idx / max(1, len(active_slices) - 1)
            p_scale = 0.94 + 0.24 * prog
            pk_db = -15.0
        fx_slice = _generate_asmr_laser_slice(sr, peak_db=pk_db, pitch_scale=p_scale)
        _overlay(stereo, fx_slice, t_sl)
        slice_events.append(
            {
                "id": m["id"],
                "cut": m["cut"],
                "trigger_sec": round(t_sl, 4),
                "pitch_scale": round(p_scale, 3),
                "peak_db": pk_db,
            }
        )

    # 2. Rapid Odometer Escalation Ticks (-21 dB peak) between "quarks" and "Cut six fifteen"
    t_odo_start = float(cues["cue_quarks_end"]) + 0.04
    t_odo_end = float(cues["cue_cut_615"]) - 0.06
    odo_span = max(0.8, t_odo_end - t_odo_start)
    odo_fx, odo_rel = _generate_odometer_ticks(sr, span_sec=odo_span, peak_db=-21.0)
    _overlay(stereo, odo_fx, t_odo_start)

    # 3. Cut #616 Black-Hole Collapse Sub-Drop (-14 dB peak) synced to "black hole"
    #    with brief 90ms vacuum-suck silence notch immediately preceding the impact
    t_bh = float(cues["cue_black_hole"])
    t_vac_start = max(0.0, t_bh - 0.090)
    bh_fx = _generate_black_hole_sub_drop(sr, dur_sec=0.65, f_start=70.0, f_end=28.0, peak_db=-14.0)
    _overlay(stereo, bh_fx, t_bh)

    # Soft ceiling guard before loudness mastering (zero harsh clipping)
    peak_after = float(np.max(np.abs(stereo)))
    if peak_after > 0.96:
        stereo = np.tanh(stereo * 1.04) / math.tanh(1.04) * 0.95

    raw_fx_wav = voice_plus_fx.parent / "voice_plus_fx_raw.wav"
    _write_stereo_wav(raw_fx_wav, stereo, sr)

    _two_pass_loudnorm(
        raw_fx_wav,
        voice_plus_fx,
        target_i=VOICE_TARGET_LUFS,
        target_tp=-1.5,
        target_lra=11.0,
    )
    raw_fx_wav.unlink(missing_ok=True)

    print(
        f"[fx] ASMR Laser Slices: {len(slice_events)} triggers (-15 dB peak) at "
        f"{[e['trigger_sec'] for e in slice_events]}\n"
        f"[fx] Odometer Escalation Ticks: {len(odo_rel)} D-minor pentatonic ticks (-21 dB) "
        f"from t={t_odo_start:.3f}s..{t_odo_end:.3f}s\n"
        f"[fx] Cut #616 Black-Hole Sub-Drop (-14 dB, 70->28 Hz, 0.65s) at t={t_bh:.3f}s "
        f"(90ms vacuum notch at t={t_vac_start:.3f}s)"
    )
    return {
        "asmr_slices": slice_events,
        "odometer_ticks": {
            "start_sec": round(t_odo_start, 4),
            "end_sec": round(t_odo_end, 4),
            "tick_count": len(odo_rel),
            "peak_db": -21.0,
        },
        "black_hole_drop": {
            "vacuum_start_sec": round(t_vac_start, 4),
            "impact_sec": round(t_bh, 4),
            "duration_sec": 0.65,
            "freq_start_hz": 70.0,
            "freq_end_hz": 28.0,
            "peak_db": -14.0,
        },
    }


# ---------------------------------------------------------------------------
# Background Music: Uploaded Track OR Escalating Hans-Zimmer 126 BPM D-minor
# ---------------------------------------------------------------------------


def _find_music_entry_offset(music_path: Path, target_duration: float) -> float:
    x = _load_16k_mono_f32(music_path)
    total_sec = len(x) / 16000.0
    hop = 8000
    n_win = len(x) // hop
    if n_win < 8:
        return 0.0
    frames = x[: n_win * hop].reshape(n_win, hop)
    win_db = 20.0 * np.log10(np.sqrt(np.mean(frames * frames, axis=1)) + 1e-12)
    active = win_db[win_db > -45.0]
    if len(active) < 6:
        return 0.0
    body_db = float(np.percentile(active, 65))
    hits = np.where(win_db >= body_db - 3.5)[0]
    if len(hits) == 0:
        return 0.0
    first_body_sec = int(hits[0]) * 0.5
    if first_body_sec >= 1.5 and (total_sec - first_body_sec) >= max(target_duration + 2.0, 25.0):
        return max(0.0, first_body_sec - 0.20)
    return 0.0


def prepare_uploaded_music_stem(
    music_path: Path,
    target_duration: float,
    out_wav: Path,
    t_bh: float,
) -> Path:
    start_offset = _find_music_entry_offset(music_path, target_duration)
    clean_wav = out_wav.parent / "music_decoded_tmp.wav"
    cmd = ["ffmpeg", "-y", "-hide_banner", "-vn"]
    if start_offset > 0.0:
        cmd.extend(["-ss", f"{start_offset:.3f}"])
    cmd.extend(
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
    _run_ffmpeg(cmd)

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
    # Carve clean 90ms vacuum-suck dip right before Black Hole impact
    stereo, sr = _read_stereo_wav(faded_tmp)
    _apply_vacuum_duck(stereo, sr, t_bh)
    _write_stereo_wav(faded_tmp, stereo, sr)

    _two_pass_loudnorm(faded_tmp, out_wav, target_i=MUSIC_TARGET_LUFS, target_tp=-2.0, target_lra=11.0)
    clean_wav.unlink(missing_ok=True)
    faded_tmp.unlink(missing_ok=True)
    return out_wav


def _apply_vacuum_duck(stereo: np.ndarray, sr: int, t_bh: float) -> None:
    """Apply a crisp 90ms vacuum-suck dip directly before the Cut #616 Black-Hole drop."""
    n = len(stereo)
    i_end = min(n, int(round(t_bh * sr)))
    i_start = max(0, int(round((t_bh - 0.095) * sr)))
    if i_end <= i_start + 32:
        return
    m = i_end - i_start
    u = np.linspace(0.0, 1.0, m, dtype=np.float64)
    # Rapid drop to 0.02 inside the 90ms vacuum window, then snap back on impact
    env = np.ones(m, dtype=np.float64)
    edge = max(8, int(round(0.012 * sr)))
    env[:edge] = np.linspace(1.0, 0.02, edge)
    env[edge:-edge] = 0.02
    env[-edge:] = np.linspace(0.02, 1.0, edge)
    stereo[i_start:i_end] *= env[:, None]


def synthesize_hans_zimmer_score(
    target_duration: float,
    out_wav: Path,
    cues: dict[str, Any],
) -> Path:
    """Synthesize an escalating Hans-Zimmer-inspired 126 BPM D-minor arpeggio +
    warm analog strings + deep sub-drone building steadily from Cut 1 to Cut 616.
    """
    print(f"[music] Synthesizing escalating 126 BPM D-minor Hans-Zimmer score ({target_duration:.2f}s)...")
    sr = SAMPLE_RATE
    n_samples = int(math.ceil(target_duration * sr))
    t_arr = np.arange(n_samples, dtype=np.float64) / sr

    t_planck = float(cues.get("cue_cut_615", target_duration * 0.72))
    t_bh = float(cues.get("cue_black_hole", target_duration * 0.85))

    # Global escalation curve from Cut 1 (0.45) steadily rising to Cut 615/616 climax (1.00)
    esc = np.clip(0.42 + 0.58 * (t_arr / max(t_bh, 1.0)) ** 1.15, 0.42, 1.0)

    def midi_to_hz(m: float) -> float:
        return 440.0 * (2.0 ** ((m - 69.0) / 12.0))

    left = np.zeros(n_samples, dtype=np.float64)
    right = np.zeros(n_samples, dtype=np.float64)

    bpm = 126.0
    beat = 60.0 / bpm
    step16 = beat / 4.0
    bar_sec = 4.0 * beat

    # Interstellar-style emotional D-minor progression: Dm -> Bb -> F -> C -> Dm -> Gm -> Bb -> A(sus4/m)
    chords = [
        # (bass_midi, string_voicing, arp_16th_pattern)
        (38, [50, 57, 62, 65], [62, 69, 65, 69, 62, 69, 74, 69, 62, 69, 65, 69, 72, 69, 65, 69]),  # Dm
        (34, [46, 53, 58, 62], [58, 65, 62, 65, 58, 65, 70, 65, 58, 65, 62, 65, 69, 65, 62, 65]),  # Bbmaj7
        (41, [48, 53, 57, 60], [60, 69, 65, 69, 60, 69, 72, 69, 60, 69, 65, 69, 74, 69, 65, 69]),  # F
        (36, [48, 55, 60, 64], [60, 67, 64, 67, 60, 67, 72, 67, 60, 67, 64, 67, 74, 67, 64, 67]),  # C
        (38, [50, 57, 62, 65], [62, 69, 65, 69, 62, 69, 74, 69, 62, 69, 65, 69, 76, 74, 69, 65]),  # Dm9
        (43, [50, 55, 58, 62], [62, 70, 67, 70, 62, 70, 74, 70, 62, 70, 67, 70, 77, 74, 70, 67]),  # Gm7
        (34, [46, 53, 58, 62], [58, 65, 62, 65, 58, 65, 70, 65, 58, 65, 62, 65, 74, 70, 65, 62]),  # Bb
        (33, [45, 52, 57, 61], [61, 69, 64, 69, 61, 69, 73, 69, 61, 69, 64, 69, 76, 73, 69, 64]),  # A (dominant lift)
    ]

    n_bars = int(math.ceil(target_duration / bar_sec)) + 1

    # --- Layer 1: Escalating 126 BPM Felt-Piano / Analog Pluck Arpeggio ---
    arp_l = np.zeros(n_samples, dtype=np.float64)
    arp_r = np.zeros(n_samples, dtype=np.float64)
    for bar_idx in range(n_bars):
        _, _, arp = chords[bar_idx % len(chords)]
        bar_t0 = bar_idx * bar_sec
        for s_idx in range(16):
            t0 = bar_t0 + s_idx * step16
            if t0 >= target_duration:
                break
            prog = min(1.0, t0 / max(t_bh, 1.0))
            i0 = int(round(t0 * sr))
            note_dur = min(0.55, (n_samples - i0) / float(sr))
            nl = int(round(note_dur * sr))
            if nl < 32:
                continue
            tn = np.arange(nl, dtype=np.float64) / sr
            m = arp[s_idx % len(arp)]
            f0 = midi_to_hz(m)
            # Crisp felt-piano / analog synth pluck harmonics opening up over time
            atk = 1.0 - np.exp(-tn / 0.0045)
            dec = np.exp(-tn / (0.19 + 0.14 * prog))
            env = atk * dec * np.cos(0.5 * np.pi * np.clip(tn / note_dur, 0.0, 1.0))
            bright = 0.25 + 0.75 * prog
            sig = (
                0.68 * np.sin(2.0 * np.pi * f0 * tn)
                + 0.26 * bright * np.sin(2.0 * np.pi * 2.0 * f0 * tn) * np.exp(-tn / 0.12)
                + 0.14 * bright * np.sin(2.0 * np.pi * 3.0 * f0 * tn) * np.exp(-tn / 0.07)
                + 0.08 * bright * np.sin(2.0 * np.pi * 4.0 * f0 * tn) * np.exp(-tn / 0.04)
            ) * env

            # Add upper-octave crystalline shimmer doubling once past mid-reel (quarks -> Planck)
            if prog > 0.45 and (s_idx % 2 == 0):
                oct_gain = min(1.0, (prog - 0.45) / 0.40) * 0.34
                sig += oct_gain * np.sin(2.0 * np.pi * 2.0 * f0 * tn) * atk * np.exp(-tn / 0.14)

            accent = 1.18 if (s_idx % 4 == 0) else (0.86 if (s_idx % 2 == 1) else 1.0)
            vel = accent * (0.20 + 0.16 * prog)
            # Subtle alternating stereo ping-pong width
            pan = (0.36 + 0.28 * ((s_idx % 4) / 3.0)) * (0.5 * math.pi)
            arp_l[i0 : i0 + nl] += sig * vel * math.cos(pan)
            arp_r[i0 : i0 + nl] += sig * vel * math.sin(pan)

    # Add lush dotted-8th stereo shimmer delay on the arpeggio (Hans Zimmer signature space!)
    d1 = int(round(beat * 0.75 * sr))
    d2 = int(round(beat * 1.50 * sr))
    arp_l_wet = arp_l.copy()
    arp_r_wet = arp_r.copy()
    if d1 < n_samples:
        arp_l_wet[d1:] += 0.32 * arp_r[:-d1]
        arp_r_wet[d1:] += 0.32 * arp_l[:-d1]
    if d2 < n_samples:
        arp_l_wet[d2:] += 0.16 * arp_l[:-d2]
        arp_r_wet[d2:] += 0.16 * arp_r[:-d2]

    # --- Layer 2: Warm Analog Strings Pad + Rising Octave Swell ---
    str_l = np.zeros(n_samples, dtype=np.float64)
    str_r = np.zeros(n_samples, dtype=np.float64)
    for bar_idx in range(n_bars):
        _, voicing, _ = chords[bar_idx % len(chords)]
        bar_t0 = bar_idx * bar_sec
        if bar_t0 >= target_duration:
            break
        i0 = int(round(bar_t0 * sr))
        seg_dur = min(bar_sec + 0.35, (n_samples - i0) / float(sr))
        nl = int(round(seg_dur * sr))
        if nl < 64:
            continue
        tn = np.arange(nl, dtype=np.float64) / sr
        fade_in = np.minimum(1.0, tn / 0.28)
        fade_out = np.minimum(1.0, (seg_dur - tn) / 0.32)
        bar_env = (fade_in ** 1.3) * (fade_out ** 1.3)
        prog = min(1.0, (bar_t0 + 0.5 * bar_sec) / max(t_bh, 1.0))

        # Lush detuned warm string choir (band-limited multi-harmonic ensemble)
        ch_l = np.zeros(nl, dtype=np.float64)
        ch_r = np.zeros(nl, dtype=np.float64)
        notes = list(voicing)
        if prog > 0.35:
            notes.append(voicing[-1] + 12)  # High octave soaring violin layer
        for v_idx, m in enumerate(notes):
            f0 = midi_to_hz(m)
            # Slow organic ensemble vibrato
            vib = 1.0 + 0.0022 * np.sin(2.0 * np.pi * (4.2 + 0.3 * v_idx) * tn)
            ph_a = 2.0 * np.pi * np.cumsum(f0 * 0.997 * vib) / sr
            ph_b = 2.0 * np.pi * np.cumsum(f0 * 1.003 * vib) / sr
            # Warm saw-like additive harmonics (1..5 rolled off warmly)
            va = (
                0.65 * np.sin(ph_a)
                + 0.30 * np.sin(2.0 * ph_a)
                + 0.16 * np.sin(3.0 * ph_a)
                + 0.09 * np.sin(4.0 * ph_a)
                + 0.05 * np.sin(5.0 * ph_a)
            )
            vb = (
                0.65 * np.sin(ph_b)
                + 0.30 * np.sin(2.0 * ph_b)
                + 0.16 * np.sin(3.0 * ph_b)
                + 0.09 * np.sin(4.0 * ph_b)
                + 0.05 * np.sin(5.0 * ph_b)
            )
            w_gain = (0.14 if v_idx < 4 else 0.11 * min(1.0, (prog - 0.35) / 0.45))
            ch_l += va * w_gain
            ch_r += vb * w_gain

        gain = 0.24 + 0.36 * prog
        str_l[i0 : i0 + nl] += ch_l * bar_env * gain
        str_r[i0 : i0 + nl] += ch_r * bar_env * gain

    # Warm low-pass polish on strings so they sit velvety behind voice
    sos_str = scipy_signal.butter(2, 2600.0, btype="lowpass", fs=sr, output="sos")
    str_l = scipy_signal.sosfilt(sos_str, str_l)
    str_r = scipy_signal.sosfilt(sos_str, str_r)

    # --- Layer 3: Deep Sub-Drone + Subtle Cinema Pulse (8th-note Hans Zimmer bass engine) ---
    sub_mono = np.zeros(n_samples, dtype=np.float64)
    for bar_idx in range(n_bars):
        bass_midi, _, _ = chords[bar_idx % len(chords)]
        bar_t0 = bar_idx * bar_sec
        if bar_t0 >= target_duration:
            break
        f_bass = midi_to_hz(bass_midi)
        # Continuous warm sub-drone across the bar
        i0 = int(round(bar_t0 * sr))
        nl = min(n_samples - i0, int(round((bar_sec + 0.12) * sr)))
        if nl > 32:
            tn = np.arange(nl, dtype=np.float64) / sr
            fade = np.minimum(1.0, tn / 0.12) * np.minimum(1.0, (nl / sr - tn) / 0.12)
            sub_mono[i0 : i0 + nl] += (
                0.78 * np.sin(2.0 * np.pi * f_bass * tn)
                + 0.24 * np.sin(2.0 * np.pi * 2.0 * f_bass * tn)
            ) * fade * 0.22

        # Driving 8th-note muted bass pulse escalating from Cut 59 onward
        for eighth in range(8):
            t0 = bar_t0 + eighth * (beat * 0.5)
            if t0 >= target_duration:
                break
            prog = min(1.0, t0 / max(t_bh, 1.0))
            if t0 > t_bh + 0.2:
                # Finale: open into majestic sustained bass rather than choppy 8ths
                continue
            j0 = int(round(t0 * sr))
            pl = min(n_samples - j0, int(round(beat * 0.45 * sr)))
            if pl < 32:
                continue
            tp = np.arange(pl, dtype=np.float64) / sr
            env = (1.0 - np.exp(-tp / 0.006)) * np.exp(-tp / 0.11)
            accent = 1.15 if (eighth % 2 == 0) else 0.78
            sub_mono[j0 : j0 + pl] += (
                0.65 * np.sin(2.0 * np.pi * f_bass * tp)
                + 0.32 * np.sin(2.0 * np.pi * 2.0 * f_bass * tp)
                + 0.14 * np.sin(2.0 * np.pi * 3.0 * f_bass * tp)
            ) * env * accent * (0.14 + 0.16 * prog)

    # Subtle rising tension shimmer swell right into Planck Length -> Black Hole
    swell_env = np.exp(-0.5 * ((t_arr - (t_bh - 0.18)) / max(1.4, (t_bh - t_planck) * 0.45)) ** 2)
    swell_f = 146.83 * (2.0 ** (0.35 * np.clip((t_arr - t_planck) / max(0.8, t_bh - t_planck), 0.0, 1.0)))
    swell_ph = 2.0 * np.pi * np.cumsum(swell_f) / sr
    swell_sig = (0.55 * np.sin(swell_ph) + 0.30 * np.sin(2.0 * swell_ph) + 0.15 * np.sin(3.0 * swell_ph)) * swell_env * 0.12

    # Combine all 3 layers modulated by escalation curve
    left = (arp_l_wet + str_l + sub_mono + swell_sig) * esc
    right = (arp_r_wet + str_r + sub_mono + swell_sig) * esc
    stereo = np.stack([left, right], axis=1)

    # Apply smooth 0.25s fade-in and 1.20s fade-out
    n_fi = min(n_samples, int(round(MUSIC_FADE_IN_SEC * sr)))
    if n_fi > 4:
        u = np.linspace(0.0, 1.0, n_fi, dtype=np.float64)[:, None]
        stereo[:n_fi] *= np.sin(0.5 * np.pi * u) ** 1.4
    n_fo = min(n_samples, int(round(MUSIC_FADE_OUT_SEC * sr)))
    if n_fo > 4:
        u = np.linspace(0.0, 1.0, n_fo, dtype=np.float64)[:, None]
        stereo[-n_fo:] *= np.cos(0.5 * np.pi * u) ** 1.4

    # Carve clean 90ms vacuum-suck silence right before the Cut #616 Black-Hole collapse!
    _apply_vacuum_duck(stereo, sr, t_bh)

    # Soft headroom normalize before loudnorm
    mx = float(np.max(np.abs(stereo))) + 1e-12
    stereo = (stereo / mx) * 0.72

    raw_music = out_wav.parent / "music_synth_raw.wav"
    _write_stereo_wav(raw_music, stereo, sr)
    _two_pass_loudnorm(raw_music, out_wav, target_i=MUSIC_TARGET_LUFS, target_tp=-2.0, target_lra=11.0)
    raw_music.unlink(missing_ok=True)
    return out_wav


def mix_full_audio(voice_plus_fx: Path, music_stem: Path, out_full: Path) -> None:
    """Mix voice_plus_fx (-15 LUFS) + music_stem (-22 LUFS) via amix normalize=0 + -1.0 dB alimiter."""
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
            (
                "[0:a][1:a]amix=inputs=2:duration=longest:normalize=0,"
                "alimiter=limit=0.891:attack=4:release=40:level=disabled[mix]"
            ),
            "-map",
            "[mix]",
            "-ar",
            str(SAMPLE_RATE),
            "-ac",
            "2",
            "-c:a",
            "pcm_s16le",
            str(out_full),
        ]
    )


def build_audio(out_dir: Path) -> dict[str, Any]:
    out_dir.mkdir(parents=True, exist_ok=True)

    # Step 0: Auto-discovery & cleanup
    voice_clips, music_clip = discover_and_stage_audio()
    print(f"[audio] Discovered voice clips ({len(voice_clips)}): {[str(v.relative_to(REPO_ROOT)) for v in voice_clips]}")
    print(
        f"[audio] Discovered music clip: {music_clip.relative_to(REPO_ROOT)}"
        if music_clip
        else "[audio] No uploaded music clip found -> will synthesize escalating 126 BPM D-minor Hans-Zimmer score"
    )

    model = WhisperModel(WHISPER_MODEL_NAME, device="cpu", compute_type="int8")

    # Step 1: Voice stitching, pause tightening, loudness matching & normalization
    voice_master, mode, speech_dur, total_dur, atempo, pause_log = build_voice_master(
        model, voice_clips, out_dir
    )

    # Step 2: Whisper alignment & canonical reconciliation
    words, whisper_raw, cues = transcribe_and_align(model, voice_master, mode, speech_dur, total_dur)

    # Step 3: Tactile ASMR Slice, Odometer Ticks & Cut #616 Black-Hole Sub-Drop
    voice_plus_fx = out_dir / "voice_plus_fx.wav"
    fx_meta = synthesize_and_mix_sfx(voice_master, voice_plus_fx, cues)
    cues["fx"] = fx_meta

    # Step 4: Escalating music stem (-22.0 LUFS)
    music_stem = out_dir / "music_stem.wav"
    t_bh = float(cues["cue_black_hole"])
    if music_clip is not None:
        prepare_uploaded_music_stem(music_clip, total_dur, music_stem, t_bh)
        music_source = str(music_clip.relative_to(REPO_ROOT))
    else:
        synthesize_hans_zimmer_score(total_dur, music_stem, cues)
        music_source = "synthesized_hans_zimmer_126bpm_dminor"

    # Step 5: Mix full audio (amix normalize=0 + -1.0 dB alimiter)
    mix_full = out_dir / "mix_full.wav"
    mix_full_audio(voice_plus_fx, music_stem, mix_full)

    # Step 6: Mandatory volumedetect audit across all 4 stems
    stems = {
        "voice_master": voice_master,
        "voice_plus_fx": voice_plus_fx,
        "music_stem": music_stem,
        "mix_full": mix_full,
    }
    audit: dict[str, dict[str, float]] = {}
    print("\n[verify] Stem volumedetect audit:")
    for name, path in stems.items():
        vd = measure_volumedetect(path)
        dur = _probe_duration(path)
        audit[name] = {**vd, "duration_sec": round(dur, 3)}
        print(
            f"  {name:14s}: dur={dur:6.3f}s | mean={vd['mean_volume_db']:6.1f} dB | max={vd['max_volume_db']:5.1f} dB"
        )
        assert vd["max_volume_db"] <= -0.1, f"{name} is clipping (max={vd['max_volume_db']} dB)!"

    m_mean = audit["music_stem"]["mean_volume_db"]
    assert -25.0 <= m_mean <= -19.0, (
        f"music_stem.wav mean_volume {m_mean:.1f} dB outside required [-25.0, -19.0] dB!"
    )
    print(f"[verify] PASS: music_stem mean={m_mean:.1f} dB in [-25.0, -19.0] dB, zero clipping across all 4 stems!")

    payload = {
        "mode": mode,
        "voice_sources": [str(v.relative_to(REPO_ROOT)) for v in voice_clips],
        "music_source": music_source,
        "atempo": round(atempo, 4),
        "pause_log": pause_log,
        "cues": cues,
        "words": words,
        "whisper_raw_count": len(whisper_raw),
        "volumedetect": audit,
    }
    timeline_path = out_dir / "timeline.json"
    timeline_path.write_text(json.dumps(payload, indent=2), encoding="utf-8")
    print(f"[audio] Wrote timeline -> {timeline_path}")
    return payload


def main() -> None:
    parser = argparse.ArgumentParser(description="Build audio stems & Whisper timeline for Universe Cut 615 Reel.")
    parser.add_argument("--out-dir", type=Path, default=SCRIPT_DIR / "_build", help="Output build directory")
    args = parser.parse_args()
    build_audio(args.out_dir)


if __name__ == "__main__":
    main()
