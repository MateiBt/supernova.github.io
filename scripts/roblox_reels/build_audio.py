#!/usr/bin/env python3
"""Build v3 audio pipeline for Supernova Guide Instagram Reel using real user audio.

Features:
  - Uses ONLY the 3 real Fish Audio voice clips in scripts/roblox_reels/audio/
    (custom_voice_1.mp3, custom_voice_2.mp3, custom_voice_3.mp3) and the real
    custom_music.mp3 track. Never falls back to edge-tts or synthesized SFX/music.
  - Verifies clip order 1 -> 2 -> 3 via faster-whisper (auto-reordering if swapped).
  - Conservatively trims dead leading/trailing silence (-45 dB), two-pass
    loudness-matches each clip to -14 LUFS, joins 1 -> 2 -> 3 with 0.18s natural
    pauses + 0.8s trailing end-card tail -> voice_master.wav (-14.0 LUFS).
  - Runs faster-whisper (small.en, int8, word_timestamps=True) on voice_master.wav
    and reconciles word timestamps against the exact canonical 3-part transcript
    so domain spelling (Betelgeuse, Bellatrix, Huss., 1v1, Supernova Guide) is 100% exact.
  - Prepares music_stem.wav from custom_music.mp3 (44.1 kHz stereo, initial silence
    skipped, trimmed/looped to voice_master duration, 1.2s end fade-out, normalized
    to -22.5 LUFS) and mixes with amix=inputs=2:duration=longest:normalize=0 +
    gentle -1.0 dB alimiter (no aggressive sidechain ducking).
  - Enforces mandatory ffmpeg volumedetect loudness gate on all 4 WAVs and fails
    if music_stem.wav mean volume is outside [-25.0 dB, -19.0 dB] (or < -28.0 dB).
"""

from __future__ import annotations

import argparse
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

SCRIPT_DIR = Path(__file__).resolve().parent
AUDIO_DIR = SCRIPT_DIR / "audio"

VOICE_FILES = [
    AUDIO_DIR / "custom_voice_1.mp3",
    AUDIO_DIR / "custom_voice_2.mp3",
    AUDIO_DIR / "custom_voice_3.mp3",
]
MUSIC_FILE = AUDIO_DIR / "custom_music.mp3"

SAMPLE_RATE = 44100
INTER_PART_PAUSE_SEC = 0.18
OUTRO_TAIL_SEC = 0.80
MUSIC_FADE_OUT_SEC = 1.20
WHISPER_MODEL_NAME = "small.en"

CANONICAL_PARTS: list[str] = [
    (
        "In this town, everybody says they love space. "
        "Every Friday they go out partying, snap one blurry photo of the Moon, "
        "and call themselves astrophysicists. Everyone... except me. "
        "Huss. Huss. Huss. "
        "Even the study kids waste hours on blurry 2012 PDFs with missing answer keys. "
        "Not me. At 3 AM, I kill the lights and drill blind star maps on a 3D planetarium—"
        "four inches from a four-pixel dot: Betelgeuse or Bellatrix? "
        "Huss. Huss. Huss."
    ),
    (
        "Every single sign error I make goes straight into my Mistake Vault—"
        "one day, seven days, thirty days—until I literally cannot miss it again. "
        "Then I queue 1v1 ranked sky duels. "
        "Huss. Huss. Huss. "
        "Six months later, Olympiad day hits. "
        "Question one drops, the whole hall freezes, and one kid cries into his calculator. "
        "Me? I finish forty minutes early and walk out with international gold."
    ),
    (
        "Afterwards, my friend Kevin—who was still posting blurry Moon pics—"
        "finally asks: 'Bro, how did you get this good?' "
        "I don't even blink. I just say: 'Supernova Guide.' "
        "Huss. Huss. Huss."
    ),
]

PART_SIGNATURES: list[list[str]] = [
    ["in", "this", "town", "everybody"],
    ["every", "single", "sign", "error"],
    ["afterwards", "my", "friend", "kevin"],
]

WHISPER_INITIAL_PROMPT = (
    "In this town, everybody says they love space. Everyone except me. "
    "Huss. Huss. Huss. Blurry 2012 PDFs with missing answer keys. At 3 AM, "
    "3D planetarium, four-pixel dot: Betelgeuse or Bellatrix? Mistake Vault. "
    "1v1 ranked sky duels. Olympiad day hits. International gold. "
    "Afterwards, my friend Kevin. Supernova Guide. Huss. Huss. Huss."
)

# Equivalency map used only for aligning Whisper transcripts to canonical tokens
ALIGN_EQUIV: dict[str, str] = {
    "beetlejuice": "betelgeuse",
    "betelgeuse": "betelgeuse",
    "bellatrix": "bellatrix",
    "hus": "huss",
    "huss": "huss",
    "hass": "huss",
    "hush": "huss",
    "huh": "huss",
    "hoss": "huss",
    "cue": "queue",
    "queue": "queue",
    "4": "four",
    "four": "four",
    "40": "forty",
    "forty": "forty",
    "1": "one",
    "one": "one",
    "3": "3",
    "three": "3",
    "7": "seven",
    "seven": "seven",
    "30": "thirty",
    "thirty": "thirty",
    "6": "six",
    "six": "six",
    "am": "am",
    "a.m": "am",
    "1v1": "1v1",
    "1v": "1v1",
    "3d": "3d",
    "pdfs": "pdfs",
    "pdf": "pdfs",
    "super": "supernova",
    "nova": "supernova",
}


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
    """Decode audio via ffmpeg to 16 kHz mono float32 (bypasses PyAV version quirks)."""
    raw = subprocess.check_output(
        [
            "ffmpeg",
            "-v",
            "error",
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

    # Pass 1: measure loudness on the exact signal (before loudnorm)
    p1_chain = ",".join(
        base_filters + [f"loudnorm=I={target_i}:TP={target_tp}:LRA={target_lra}:print_format=json"]
    )
    p1 = _run_ffmpeg(
        [
            "ffmpeg",
            "-hide_banner",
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


def verify_and_order_voice_clips(model: WhisperModel) -> list[Path]:
    """Verify the 3 voice clips match Part 1 -> 2 -> 3 order using faster-whisper."""
    for vp in VOICE_FILES:
        if not vp.exists():
            raise FileNotFoundError(
                f"Required uploaded voice file missing: {vp}. "
                "v3 uses ONLY the user's real Fish Audio clips (no edge-tts fallback)."
            )

    clip_scores: list[tuple[Path, list[int], str]] = []
    for vp in VOICE_FILES:
        audio16 = _load_16k_mono_f32(vp)
        # Only need the first 8 seconds to verify opening sentence
        segs, _ = model.transcribe(audio16[: 8 * 16000], word_timestamps=False, vad_filter=False)
        opening = " ".join(s.text.strip() for s in segs)
        toks = [_norm_token(w) for w in opening.split()[:12]]
        scores = [sum(1 for sig in sig_list if sig in toks) for sig_list in PART_SIGNATURES]
        clip_scores.append((vp, scores, opening))
        print(f"[audio] Clip check {vp.name}: '{opening[:72]}...' -> match scores {scores}")

    # Assign best permutation of the 3 clips to Parts 0, 1, 2
    from itertools import permutations

    best_perm = (0, 1, 2)
    best_total = -1
    for perm in permutations((0, 1, 2)):
        tot = sum(clip_scores[perm[part_idx]][1][part_idx] for part_idx in range(3))
        if tot > best_total:
            best_total = tot
            best_perm = perm

    ordered = [clip_scores[idx][0] for idx in best_perm]
    if best_perm != (0, 1, 2):
        print(f"[audio] Auto-reordered voice clips to match script: {[p.name for p in ordered]}")
    else:
        print("[audio] Confirmed voice clips 1 -> 2 -> 3 match canonical script order.")
    return ordered


def preprocess_and_stitch_voice(ordered_clips: list[Path], out_dir: Path) -> tuple[Path, list[float]]:
    """Trim dead silence (-45 dB), loudness-match each clip (-14 LUFS), concat with 0.18s pauses + 0.8s tail."""
    seg_dir = out_dir / "voice_parts"
    seg_dir.mkdir(parents=True, exist_ok=True)

    trimmed_parts: list[Path] = []
    part_durations: list[float] = []

    # Conservative start/end silence removal at -45 dB (keeps 40ms pre-breath & 60ms tail)
    trim_filter = (
        "silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.04,"
        "areverse,"
        "silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.06,"
        "areverse"
    )

    for idx, clip in enumerate(ordered_clips, start=1):
        part_wav = seg_dir / f"part_{idx}.wav"
        _two_pass_loudnorm(
            clip,
            part_wav,
            target_i=-14.0,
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

    # Concatenate parts 1 -> 2 -> 3 with 0.18s natural silence between parts + 0.8s end-card tail
    stitched_raw = seg_dir / "voice_stitched_raw.wav"
    filter_complex = (
        f"aevalsrc=0:channel_layout=stereo:sample_rate={SAMPLE_RATE}:duration={INTER_PART_PAUSE_SEC}[gap1];"
        f"aevalsrc=0:channel_layout=stereo:sample_rate={SAMPLE_RATE}:duration={INTER_PART_PAUSE_SEC}[gap2];"
        f"aevalsrc=0:channel_layout=stereo:sample_rate={SAMPLE_RATE}:duration={OUTRO_TAIL_SEC}[tail];"
        "[0:a][gap1][1:a][gap2][2:a][tail]concat=n=6:v=0:a=1[vout]"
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
            "-i",
            str(trimmed_parts[2]),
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

    # Final two-pass normalization of voice_master.wav to exactly -14.0 LUFS
    voice_master = out_dir / "voice_master.wav"
    _two_pass_loudnorm(
        stitched_raw,
        voice_master,
        target_i=-14.0,
        target_tp=-1.5,
        target_lra=11.0,
    )
    return voice_master, part_durations


def tokenize_canonical_script() -> list[dict[str, Any]]:
    """Split canonical 3-part transcript into clean display tokens + alignment keys."""
    tokens: list[dict[str, Any]] = []
    huss_group_num = 0
    huss_in_group = 0

    for part_idx, part_text in enumerate(CANONICAL_PARTS, start=1):
        # Treat em-dash as word boundary (preserving natural caption pacing)
        expanded = part_text.replace("—", " ")
        raw_words = [w.strip() for w in expanded.split() if w.strip()]
        for rw in raw_words:
            # Strip enclosing single quotes used for dialogue quotation marks
            disp = rw.strip("'")
            # Keep possessive apostrophes / contractions intact (don't)
            if not disp:
                continue
            key = _norm_token(disp)
            is_huss = key == "huss"
            h_group = None
            h_idx = None
            if is_huss:
                if huss_in_group == 0:
                    huss_group_num += 1
                h_group = f"huss_{huss_group_num}"
                h_idx = huss_in_group
                huss_in_group = (huss_in_group + 1) % 3
                disp = "Huss."
            else:
                huss_in_group = 0

            tokens.append(
                {
                    "text": disp,
                    "key": key,
                    "part": part_idx,
                    "is_huss": is_huss,
                    "huss_group": h_group,
                    "huss_index_in_burst": h_idx,
                }
            )
    return tokens


def _expand_whisper_words(raw_words: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """Normalize Whisper word tokens (splitting hyphenated/multi-part compounds if needed)."""
    out: list[dict[str, Any]] = []
    for w in raw_words:
        txt = w["text"].strip()
        st = float(w["start"])
        en = float(w["end"])
        # Handle "3 a.m." or "four-pixel" or "1v1" cleanly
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
    """Merge common Whisper splits ('4' + 'pixel' -> 'fourpixel', 'one'+'v'+'one' -> '1v1', 'super'+'nova' -> 'supernova')."""
    merged: list[dict[str, Any]] = []
    i = 0
    n = len(w_tokens)
    while i < n:
        cur = w_tokens[i]
        # Merge "one" + "v" + "one" -> "1v1"
        if (
            i + 2 < n
            and cur["key"] in ("one", "1")
            and w_tokens[i + 1]["key"] in ("v", "vs", "versus")
            and w_tokens[i + 2]["key"] in ("one", "1")
        ):
            merged.append(
                {
                    "text": "1v1",
                    "key": "1v1",
                    "start": cur["start"],
                    "end": w_tokens[i + 2]["end"],
                }
            )
            i += 3
            continue
        # Merge "four" + "pixel" -> "fourpixel" (matches canonical "four-pixel")
        if i + 1 < n and cur["key"] == "four" and w_tokens[i + 1]["key"] == "pixel":
            merged.append(
                {
                    "text": "four-pixel",
                    "key": "fourpixel",
                    "start": cur["start"],
                    "end": w_tokens[i + 1]["end"],
                }
            )
            i += 2
            continue
        # Merge "super" + "nova" -> "supernova"
        if (
            i + 1 < n
            and _norm_token(cur["text"]) == "supernova"
            and re.sub(r"[^a-z]+", "", cur["text"].lower()) == "super"
            and re.sub(r"[^a-z]+", "", w_tokens[i + 1]["text"].lower()) == "nova"
        ):
            merged.append(
                {
                    "text": "Supernova",
                    "key": "supernova",
                    "start": cur["start"],
                    "end": w_tokens[i + 1]["end"],
                }
            )
            i += 2
            continue
        # Merge "a" + "m" -> "am"
        if (
            i + 1 < n
            and re.sub(r"[^a-z]+", "", cur["text"].lower()) == "a"
            and re.sub(r"[^a-z]+", "", w_tokens[i + 1]["text"].lower()) == "m"
        ):
            merged.append(
                {
                    "text": "AM",
                    "key": "am",
                    "start": cur["start"],
                    "end": w_tokens[i + 1]["end"],
                }
            )
            i += 2
            continue
        merged.append(cur)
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
                # Proportionally distribute matched Whisper time span across canonical words
                step = max(span_en - span_st, 0.06 * c_len) / c_len
                w_joined = " ".join(w_tokens[j]["text"] for j in range(j1, j2))
                for k in range(c_len):
                    aligned[i1 + k] = {
                        "start": span_st + k * step,
                        "end": span_st + (k + 1) * step,
                        "whisper_text": w_joined,
                    }
        elif tag == "delete":
            # Canonical tokens missing in Whisper -> leave None for neighbor interpolation
            pass

    # Interpolate any missing canonical slots cleanly between anchored neighbors
    n = len(canonical)
    i = 0
    while i < n:
        if aligned[i] is not None:
            i += 1
            continue
        run_start = i
        while i < n and aligned[i] is None:
            i += 1
        run_end = i  # exclusive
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
        entry: dict[str, Any] = {
            "text": c_tok["text"],
            "start": round(st, 4),
            "end": round(en, 4),
            "duration": round(en - st, 4),
            "part": c_tok["part"],
        }
        if c_tok["is_huss"]:
            entry["is_huss"] = True
            entry["huss_group"] = c_tok["huss_group"]
            entry["huss_index_in_burst"] = c_tok["huss_index_in_burst"]
        reconciled.append(entry)

    # Guarantee monotonic start times
    for idx in range(1, len(reconciled)):
        if reconciled[idx]["start"] < reconciled[idx - 1]["start"]:
            reconciled[idx]["start"] = round(reconciled[idx - 1]["start"] + 0.02, 4)
        if reconciled[idx]["end"] <= reconciled[idx]["start"]:
            reconciled[idx]["end"] = round(reconciled[idx]["start"] + 0.06, 4)
            reconciled[idx]["duration"] = round(reconciled[idx]["end"] - reconciled[idx]["start"], 4)

    # Refine any zero/tiny-duration Whisper word boundaries (<0.09s) using the actual
    # waveform RMS envelope so words like "Everyone..." or crisp "Huss." onsets never
    # collapse onto the next word's start timestamp.
    return reconciled


def refine_short_word_onsets(words: list[dict[str, Any]], voice_master: Path) -> list[dict[str, Any]]:
    """Use 10ms RMS energy envelope of voice_master.wav to refine Whisper zero-width artifacts."""
    import wave

    with wave.open(str(voice_master), "rb") as wf:
        sr = wf.getframerate()
        ch = wf.getnchannels()
        pcm = np.frombuffer(wf.readframes(wf.getnframes()), dtype=np.int16).astype(np.float64) / 32768.0
    mono = pcm.reshape(-1, ch).mean(axis=1) if ch > 1 else pcm

    hop = int(round(0.010 * sr))  # 10ms resolution
    n_bins = len(mono) // hop
    frames = mono[: n_bins * hop].reshape(n_bins, hop)
    rms_db = 10.0 * np.log10(np.mean(frames * frames, axis=1) + 1e-12)

    def find_burst(t_lo: float, t_hi: float, thresh_db: float = -34.0) -> tuple[float, float] | None:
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

        # Case A: Whisper collapsed word onto next word's start (e.g. "Everyone" right before "except")
        if dur <= 0.08 and i + 1 < n and abs(float(w["start"]) - next_start) <= 0.04 and (float(w["start"]) - prev_end) > 0.25:
            # Find actual speech burst inside [prev_end + 0.05, next_start + 0.12]
            burst = find_burst(prev_end + 0.05, next_start + 0.12, thresh_db=-32.0)
            if burst is not None:
                # Look for an internal silence dip separating this word from next word
                b_lo = int(round(burst[0] / 0.010))
                b_hi = min(n_bins, int(round((next_start + 0.25) / 0.010)))
                dip_bins = np.where(rms_db[b_lo:b_hi] < -38.0)[0]
                if len(dip_bins) > 0:
                    dip_t = (b_lo + int(dip_bins[0])) * 0.010
                    if dip_t - burst[0] >= 0.12:
                        w["start"] = round(burst[0], 4)
                        w["end"] = round(dip_t, 4)
                        w["duration"] = round(w["end"] - w["start"], 4)
                        # Push next word start right after the dip if it was stuck earlier
                        nxt_burst = find_burst(dip_t + 0.02, float(words[i + 1]["end"]), thresh_db=-34.0)
                        if nxt_burst is not None and nxt_burst[0] > float(words[i + 1]["start"]):
                            words[i + 1]["start"] = round(nxt_burst[0], 4)
                            words[i + 1]["duration"] = round(words[i + 1]["end"] - words[i + 1]["start"], 4)
                        continue
                # Fallback: split span cleanly
                w["start"] = round(burst[0], 4)
                w["end"] = round(max(burst[0] + 0.18, next_start - 0.02), 4)
                w["duration"] = round(w["end"] - w["start"], 4)

        # Case B: Sharp Huss hit whose Whisper onset lagged slightly behind the vocal burst
        elif w.get("is_huss") and dur <= 0.10:
            win_lo = max(prev_end + 0.04, float(w["start"]) - 0.22)
            win_hi = min(next_start - 0.02, float(w["end"]) + 0.18)
            burst = find_burst(win_lo, win_hi, thresh_db=-30.0)
            if burst is not None and (burst[1] - burst[0]) >= 0.08:
                w["start"] = round(burst[0], 4)
                w["end"] = round(min(next_start - 0.02, max(burst[1], burst[0] + 0.16)), 4)
                w["duration"] = round(w["end"] - w["start"], 4)

    # Ensure strictly non-overlapping monotonic start times
    for i in range(1, n):
        if words[i]["start"] < words[i - 1]["start"]:
            words[i]["start"] = round(words[i - 1]["start"] + 0.02, 4)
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


def resolve_v3_cues(words: list[dict[str, Any]], total_duration: float) -> dict[str, Any]:
    """Derive exact 5-scene hybrid choreography cues & all 4 Huss triples from reconciled timestamps."""
    huss_groups: dict[str, list[float]] = {"huss_1": [], "huss_2": [], "huss_3": [], "huss_4": []}
    for w in words:
        if w.get("is_huss"):
            grp = str(w.get("huss_group"))
            huss_groups.setdefault(grp, []).append(round(float(w["start"]), 3))

    for gname in ("huss_1", "huss_2", "huss_3", "huss_4"):
        if len(huss_groups.get(gname, [])) != 3:
            raise RuntimeError(f"Expected 3 hits in {gname}, got {huss_groups.get(gname)}")

    # Scene 1: Blurry Moon Party + "except me" + 1st Huss triple at cyan Supernova desk
    t_moon_photo, i_moon = find_phrase_time(words, ["snap", "one", "blurry"])
    t_except_me, i_except = find_phrase_time(words, ["except", "me"], i_moon)

    # Scene 2: 2012 PDFs -> Not me -> At 3 AM -> kill the lights -> Betelgeuse or Bellatrix -> 2nd Huss triple
    t_s2_pdfs, i_pdfs = find_phrase_time(words, ["even", "the", "study"], i_except)
    t_not_me, i_not_me = find_phrase_time(words, ["not", "me"], i_pdfs)
    t_3am, i_3am = find_phrase_time(words, ["at", "3", "am"], i_not_me)
    t_kill_lights, i_kill = find_phrase_time(words, ["kill", "the", "lights"], i_3am)
    t_betel, i_betel = find_phrase_time(words, ["betelgeuse"], i_kill)

    # Scene 3: Mistake Vault (1d/7d/30d) + 1v1 Ranked Sky Duels + 3rd Huss triple
    t_s3_vault, i_vault = find_phrase_time(words, ["every", "single", "sign"], i_betel)
    t_one_day, i_1d = find_phrase_time(words, ["one", "day"], i_vault)
    t_1v1, i_1v1 = find_phrase_time(words, ["then", "i", "queue"], i_1d)

    # Scene 4: Olympiad Hall -> Question one drops -> crying calculator -> finish early -> International Gold
    t_s4_oly, i_oly = find_phrase_time(words, ["six", "months", "later"], i_1v1)
    t_q1_drop, i_q1 = find_phrase_time(words, ["question", "one", "drops"], i_oly)
    t_cries, i_cries = find_phrase_time(words, ["one", "kid", "cries"], i_q1)
    t_me_early, i_early = find_phrase_time(words, ["me"], i_cries)
    t_intl_gold, i_gold = find_phrase_time(words, ["walk", "out", "with"], i_early)

    # Scene 5: Hallway Kevin (holding blurry Moon photo phone!) -> I don't even blink -> Supernova Guide -> 4th Huss triple
    t_s5_kevin, i_kev = find_phrase_time(words, ["afterwards"], i_gold)
    t_moon_pics, i_mp = find_phrase_time(words, ["blurry", "moon", "pics"], i_kev)
    t_no_blink, i_nb = find_phrase_time(words, ["i", "dont", "even", "blink"], i_mp)
    t_supernova, _ = find_phrase_time(words, ["supernova", "guide"], i_nb)

    all_huss = sorted(
        huss_groups["huss_1"]
        + huss_groups["huss_2"]
        + huss_groups["huss_3"]
        + huss_groups["huss_4"]
    )

    return {
        "scene1_start": 0.0,
        "cue_moon_photo": round(t_moon_photo, 3),
        "cue_except_me": round(t_except_me, 3),
        "cue_huss_1_desk": round(huss_groups["huss_1"][0] - 0.05, 3),
        "huss_1": huss_groups["huss_1"],
        "scene2_pdfs": round(t_s2_pdfs, 3),
        "cue_not_me": round(t_not_me, 3),
        "cue_3am": round(t_3am, 3),
        "cue_kill_lights": round(t_kill_lights, 3),
        "cue_betelgeuse": round(t_betel, 3),
        "huss_2": huss_groups["huss_2"],
        "scene3_vault": round(t_s3_vault, 3),
        "cue_one_day": round(t_one_day, 3),
        "cue_1v1": round(t_1v1, 3),
        "huss_3": huss_groups["huss_3"],
        "scene4_olympiad": round(t_s4_oly, 3),
        "cue_q1_drop": round(t_q1_drop, 3),
        "cue_cries": round(t_cries, 3),
        "cue_finish_early": round(t_me_early, 3),
        "cue_intl_gold": round(t_intl_gold, 3),
        "scene5_kevin": round(t_s5_kevin, 3),
        "cue_kevin_moon_pics": round(t_moon_pics, 3),
        "cue_no_blink": round(t_no_blink, 3),
        "cue_title_card": round(t_supernova - 0.06, 3),
        "huss_4": huss_groups["huss_4"],
        "all_huss": all_huss,
        "total_duration": round(total_duration, 3),
    }


def prepare_music_stem(music_mp3: Path, target_duration: float, out_wav: Path) -> Path:
    """Decode custom_music.mp3 -> 44.1 kHz stereo WAV, skip initial silence, loop/trim,
    normalize to -22.5 LUFS, and apply smooth 1.2s end fade-out.
    """
    if not music_mp3.exists():
        raise FileNotFoundError(
            f"Required uploaded music file missing: {music_mp3}. "
            "v3 uses ONLY the user's real custom_music.mp3 (no synthesized track)."
        )

    # First strip initial dead silence cleanly into an intermediate wav, then loop if needed
    stripped_wav = out_wav.parent / "music_stripped_tmp.wav"
    _run_ffmpeg(
        [
            "ffmpeg",
            "-y",
            "-hide_banner",
            "-i",
            str(music_mp3),
            "-af",
            "silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.02",
            "-ar",
            str(SAMPLE_RATE),
            "-ac",
            "2",
            "-c:a",
            "pcm_s16le",
            str(stripped_wav),
        ]
    )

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
            str(stripped_wav),
            "-af",
            f"atrim=0:{target_duration:.6f},asetpts=PTS-STARTPTS,"
            f"afade=t=in:st=0:d=0.18,afade=t=out:st={fade_start:.4f}:d={MUSIC_FADE_OUT_SEC:.4f}",
            "-ar",
            str(SAMPLE_RATE),
            "-ac",
            "2",
            "-c:a",
            "pcm_s16le",
            str(faded_tmp),
        ]
    )

    # Two-pass linear EBU R128 normalization to -22.5 LUFS (applied cleanly to faded stem)
    _two_pass_loudnorm(
        faded_tmp,
        out_wav,
        target_i=-22.5,
        target_tp=-2.0,
        target_lra=11.0,
    )
    stripped_wav.unlink(missing_ok=True)
    faded_tmp.unlink(missing_ok=True)
    return out_wav


def mix_full_and_verify(
    voice_master: Path,
    music_stem: Path,
    mix_full: Path,
    mix_ig: Path,
    total_duration: float,
) -> dict[str, dict[str, float]]:
    """Mix voice_master + music_stem with normalize=0 + gentle -1.0 dB alimiter and enforce loudness gate."""
    # CRITICAL: amix normalize=0 so FFmpeg does NOT halve input levels; NO aggressive sidechain ducking!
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
            str(voice_master),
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

    # IG native-audio deliverable: pure Fish Audio voice ONLY
    shutil.copy2(voice_master, mix_ig)

    # Mandatory Mixing & Loudness Verification Gate
    readouts = {
        "voice_master.wav": measure_volumedetect(voice_master),
        "music_stem.wav": measure_volumedetect(music_stem),
        "mix_full.wav": measure_volumedetect(mix_full),
        "mix_ig_music.wav": measure_volumedetect(mix_ig),
    }

    print("\n[audio] === MANDATORY VOLUMEDETECT LOUDNESS VERIFICATION GATE ===")
    for name, vals in readouts.items():
        print(f"  {name:18s} -> mean_volume: {vals['mean_volume_db']:6.1f} dB | max_volume: {vals['max_volume_db']:5.1f} dB")

    music_mean = readouts["music_stem.wav"]["mean_volume_db"]
    if music_mean < -28.0:
        raise RuntimeError(
            f"LOUDNESS GATE FAILED: music_stem.wav mean_volume ({music_mean:.1f} dB) is quieter than -28.0 dB!"
        )
    if not (-25.0 <= music_mean <= -19.0):
        raise RuntimeError(
            f"LOUDNESS GATE FAILED: music_stem.wav mean_volume ({music_mean:.1f} dB) is outside [-25.0 dB, -19.0 dB]!"
        )
    print(f"[audio] LOUDNESS GATE PASSED: music_stem.wav mean_volume = {music_mean:.1f} dB (within [-25.0, -19.0] dB)\n")
    return readouts


def build_audio(out_dir: Path) -> dict[str, Any]:
    out_dir.mkdir(parents=True, exist_ok=True)
    ts_json = out_dir / "timestamps.json"
    music_stem = out_dir / "music_stem.wav"
    mix_full = out_dir / "mix_full.wav"
    mix_ig = out_dir / "mix_ig_music.wav"

    print(f"[whisper] Loading faster-whisper model '{WHISPER_MODEL_NAME}' (cpu, int8)...")
    model = WhisperModel(WHISPER_MODEL_NAME, device="cpu", compute_type="int8")

    # 0. Verify clip order 1 -> 2 -> 3
    ordered_clips = verify_and_order_voice_clips(model)

    # 1. Trim, loudness-match individually, concatenate 1 -> 2 -> 3 -> voice_master.wav (-14.0 LUFS)
    voice_master, part_durations = preprocess_and_stitch_voice(ordered_clips, out_dir)
    total_duration = _probe_duration(voice_master)
    print(f"[audio] Stitched voice_master.wav: {total_duration:.3f}s")

    # 2. Whisper word-level alignment + canonical reconciliation
    words, raw_whisper_words = transcribe_and_reconcile(model, voice_master, total_duration)
    cues = resolve_v3_cues(words, total_duration)

    # 3. Prepare real custom_music.mp3 -> music_stem.wav (-22.5 LUFS)
    prepare_music_stem(MUSIC_FILE, total_duration, music_stem)

    # 4. Mix & enforce mandatory volumedetect gate
    volumedetect = mix_full_and_verify(voice_master, music_stem, mix_full, mix_ig, total_duration)

    payload: dict[str, Any] = {
        "version": "v3",
        "voice_clips": [str(p.relative_to(SCRIPT_DIR)) for p in ordered_clips],
        "music_source": str(MUSIC_FILE.relative_to(SCRIPT_DIR)),
        "whisper_model": WHISPER_MODEL_NAME,
        "part_durations": [round(d, 3) for d in part_durations],
        "total_duration": round(total_duration, 3),
        "volumedetect": volumedetect,
        "cues": cues,
        "words": words,
        "raw_whisper_word_count": len(raw_whisper_words),
    }
    ts_json.write_text(json.dumps(payload, indent=2), encoding="utf-8")

    print(f"[audio] Saved timestamps & cues -> {ts_json}")
    print(f"[audio] Scene cues: {json.dumps(cues, indent=2)}")
    return payload


def main() -> None:
    parser = argparse.ArgumentParser(description="Build v3 real-voice + real-music audio masters & Whisper sync.")
    parser.add_argument("--out-dir", type=Path, default=SCRIPT_DIR / "_build", help="Output directory")
    args = parser.parse_args()
    build_audio(args.out_dir)


if __name__ == "__main__":
    main()
