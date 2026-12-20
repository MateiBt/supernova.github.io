#!/usr/bin/env python3
"""Standalone audio assembly, faster-whisper alignment, and loudness pipeline
for the 'Vega and Altair' 2D animated Instagram Reel.

Features:
  - Uses ONLY the 3 uploaded voice clips (va_voice_1/2/3 in .mp3/.wav/.m4a)
    located in scripts/vega_altair_reel/audio/. Never falls back to edge-tts.
  - Verifies clip order 1 -> 2 -> 3 via faster-whisper (auto-reordering if swapped).
  - Gently trims dead edge silence (-48 dB, preserving soft breaths and quiet endings),
    loudness-matches all 3 clips individually (loudnorm=I=-15:TP=-1.5:LRA=11),
    and stitches Parts 1 -> 2 -> 3 with calm cinematic pauses:
      0.45s after Part 1, 0.55s after Part 2, and 2.20s trailing silence.
  - Runs faster-whisper (small.en, compute_type="int8", word_timestamps=True) on
    voice_master.wav and reconciles timestamps against the exact canonical transcript.
  - Prepares music_stem.wav from scripts/vega_altair_reel/audio/vega_altair_music.*
    (44.1 kHz stereo WAV, skipping any near-silent vinyl intro so the warm score is
    present from second 0, 0.8s fade-in, 2.0s fade-out, normalized to -22.5 LUFS).
    If no custom music file is present, synthesizes a delicate felt-piano + soft
    ambient pad instrumental in D minor / F major (68 BPM, warm harmonics <= 4500 Hz).
  - Mixes voice_master.wav + music_stem.wav with amix=inputs=2:duration=longest:normalize=0
    and gentle -1.0 dB alimiter (NO harsh ducking).
  - Enforces ffmpeg -af volumedetect on all 4 stems and asserts music_stem.wav
    mean volume is between -25.5 dB and -19.0 dB.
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
from itertools import permutations
from pathlib import Path
from typing import Any

import numpy as np
from faster_whisper import WhisperModel

SCRIPT_DIR = Path(__file__).resolve().parent
REPO_ROOT = SCRIPT_DIR.parent.parent
AUDIO_DIR = SCRIPT_DIR / "audio"

SAMPLE_RATE = 44100
PAUSE_AFTER_PART1_SEC = 0.45
PAUSE_AFTER_PART2_SEC = 0.55
OUTRO_TAIL_SEC = 2.20
MUSIC_FADE_IN_SEC = 0.80
MUSIC_FADE_OUT_SEC = 2.00
WHISPER_MODEL_NAME = "small.en"

VOICE_TARGET_LUFS = -15.0
MUSIC_TARGET_LUFS = -22.5

SUPPORTED_AUDIO_EXTS = (".mp3", ".wav", ".m4a")

CANONICAL_PARTS: list[str] = [
    (
        "In an old astronomy story, two stars—Vega and Altair—sit on opposite sides of the Milky Way "
        "and only meet once a year. We were a bit like that. I was in Bucharest. She was in Jakarta. "
        "The only hour we were both awake was my midnight and her early morning, leaving each other "
        "solutions and half-finished star charts across the screen."
    ),
    (
        "We made one quiet deal: neither of us cared about a medal—we just both wanted to make the "
        "international team the same summer, so we could finally stand under the same sky. "
        "Junior year, I made the team. She missed her national cutoff by a single sign error. "
        "Senior year, she made it. I missed mine by half a point."
    ),
    (
        "We never did stand in the same city. Even now, if you step outside in August, "
        "Vega is on one side of the Milky Way and Altair is on the other—thirty-four degrees apart, "
        "and almost fifteen light-years between them. Some years you cross the bridge. "
        "Some years you just keep looking up."
    ),
]

PART_SIGNATURES: list[list[str]] = [
    ["astronomy", "story", "vega", "milky", "bucharest", "jakarta"],
    ["quiet", "deal", "medal", "international", "junior", "senior"],
    ["never", "city", "august", "degrees", "bridge", "looking"],
]

WHISPER_INITIAL_PROMPT = (
    "In an old astronomy story, two stars, Vega and Altair, sit on opposite sides of the Milky Way "
    "and only meet once a year. We were a bit like that. I was in Bucharest. She was in Jakarta. "
    "The only hour we were both awake was my midnight and her early morning, leaving each other "
    "solutions and half-finished star charts across the screen. "
    "We made one quiet deal: neither of us cared about a medal, we just both wanted to make the "
    "international team the same summer, so we could finally stand under the same sky. "
    "Junior year, I made the team. She missed her national cutoff by a single sign error. "
    "Senior year, she made it. I missed mine by half a point. "
    "We never did stand in the same city. Even now, if you step outside in August, "
    "Vega is on one side of the Milky Way and Altair is on the other, thirty-four degrees apart, "
    "and almost fifteen light-years between them. Some years you cross the bridge. "
    "Some years you just keep looking up."
)

# Equivalency map used only for aligning Whisper tokens to canonical script words
ALIGN_EQUIV: dict[str, str] = {
    "altar": "altair",
    "alta": "altair",
    "altere": "altair",
    "alair": "altair",
    "altair": "altair",
    "vega": "vega",
    "vegas": "vega",
    "bucharest": "bucharest",
    "bukarest": "bucharest",
    "jakarta": "jakarta",
    "jacarta": "jakarta",
    "1": "one",
    "one": "one",
    "2": "two",
    "two": "two",
    "15": "fifteen",
    "fifteen": "fifteen",
    "34": "thirtyfour",
    "thirtyfour": "thirtyfour",
    "halffinished": "halffinished",
    "lightyears": "lightyears",
    "cutoff": "cutoff",
    "sign": "sign",
    "sine": "sign",
    "medal": "medal",
    "metal": "medal",
}


def resolve_voice_files() -> list[Path]:
    """Locate the 3 uploaded voice clips (va_voice_1/2/3 in .mp3, .wav, or .m4a)."""
    found: list[Path] = []
    for idx in (1, 2, 3):
        match: Path | None = None
        for ext in SUPPORTED_AUDIO_EXTS:
            cand = AUDIO_DIR / f"va_voice_{idx}{ext}"
            if cand.exists():
                match = cand
                break
        if match is None:
            raise FileNotFoundError(
                f"Required uploaded voice file missing: {AUDIO_DIR / f'va_voice_{idx}.(mp3|wav|m4a)'}. "
                "This pipeline uses ONLY the 3 uploaded voice clips (no edge-tts fallback)."
            )
        found.append(match)
    return found


def resolve_music_file() -> Path | None:
    """Locate optional uploaded custom music file in scripts/vega_altair_reel/audio/."""
    for stem in ("vega_altair_music", "vega_altair_ig_music"):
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
    """Verify the 3 uploaded voice clips match Part 1 -> 2 -> 3 order using faster-whisper."""
    clip_scores: list[tuple[Path, list[int], str]] = []
    for vp in voice_files:
        audio16 = _load_16k_mono_f32(vp)
        segs, _ = model.transcribe(audio16[: 12 * 16000], word_timestamps=False, vad_filter=False)
        opening = " ".join(s.text.strip() for s in segs)
        toks = [_norm_token(w) for w in opening.split()[:26]]
        scores = [sum(1 for sig in sig_list if sig in toks) for sig_list in PART_SIGNATURES]
        clip_scores.append((vp, scores, opening))
        print(f"[audio] Clip check {vp.name}: '{opening[:90]}' -> match scores {scores}")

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
        print("[audio] Confirmed voice clips va_voice_1 -> 2 -> 3 match canonical script order.")
    return ordered


def preprocess_and_stitch_voice(ordered_clips: list[Path], out_dir: Path) -> tuple[Path, list[float]]:
    """Trim dead edge silence (-48 dB), loudness-match each clip (-15 LUFS),
    and join Parts 1 -> 2 -> 3 with 0.45s / 0.55s pauses + 2.20s trailing sky hold.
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
        f"aevalsrc=0:channel_layout=stereo:sample_rate={SAMPLE_RATE}:duration={PAUSE_AFTER_PART2_SEC}[gap2];"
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
    """Split canonical 3-part transcript into clean display tokens + alignment keys."""
    tokens: list[dict[str, Any]] = []
    for part_idx, part_text in enumerate(CANONICAL_PARTS, start=1):
        # Preserve em-dashes as soft phrase breaks by turning them into spaces for word timing
        # while keeping hyphens inside words (half-finished, thirty-four, light-years) intact.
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
    """Normalize Whisper word tokens (splitting spaces/em-dashes if bundled)."""
    out: list[dict[str, Any]] = []
    for w in raw_words:
        txt = w["text"].strip()
        st = float(w["start"])
        en = float(w["end"])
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
    """Merge common Whisper splits ('half'+'finished', 'thirty'+'four', 'light'+'years', 'cut'+'off', 'al'+'tair')."""
    pair_merges = {
        ("half", "finished"): ("half-finished", "halffinished"),
        ("thirty", "four"): ("thirty-four", "thirtyfour"),
        ("light", "years"): ("light-years", "lightyears"),
        ("cut", "off"): ("cutoff", "cutoff"),
        ("al", "tair"): ("Altair", "altair"),
        ("al", "tar"): ("Altair", "altair"),
        ("al", "tare"): ("Altair", "altair"),
        ("al", "ter"): ("Altair", "altair"),
        ("al", "tear"): ("Altair", "altair"),
        ("buka", "rest"): ("Bucharest", "bucharest"),
        ("ja", "karta"): ("Jakarta", "jakarta"),
    }
    merged: list[dict[str, Any]] = []
    i = 0
    n = len(w_tokens)
    while i < n:
        cur = w_tokens[i]
        if i + 1 < n:
            a = re.sub(r"[^a-z0-9]+", "", cur["text"].lower())
            b = re.sub(r"[^a-z0-9]+", "", w_tokens[i + 1]["text"].lower())
            if (a, b) in pair_merges:
                disp, key = pair_merges[(a, b)]
                merged.append(
                    {
                        "text": disp,
                        "key": key,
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
    """Derive exact 5-scene 'Vega and Altair' choreography cues from reconciled timestamps."""
    # Scene 1: The Two Stars
    t_vega_s1, i_v1 = find_phrase_time(words, ["vega", "and", "altair"])
    t_altair_s1, i_a1 = find_phrase_time(words, ["altair"], i_v1)
    t_milky_s1, i_mw1 = find_phrase_time(words, ["milky", "way"], i_a1)
    t_once_year, i_oy = find_phrase_time(words, ["only", "meet", "once"], i_mw1)

    # Scene 2: Two Desks, Two Time Zones
    t_s2_desks, i_s2 = find_phrase_time(words, ["we", "were", "a", "bit"], i_oy)
    t_bucharest, i_buc = find_phrase_time(words, ["bucharest"], i_s2)
    t_jakarta, i_jak = find_phrase_time(words, ["jakarta"], i_buc)
    t_only_hour, i_hr = find_phrase_time(words, ["the", "only", "hour"], i_jak)
    t_solutions, i_sol = find_phrase_time(words, ["leaving", "each", "other"], i_hr)
    t_star_charts, i_sc = find_phrase_time(words, ["star", "charts"], i_sol)

    # Scene 3: The Quiet Deal
    t_s3_deal, i_s3 = find_phrase_time(words, ["we", "made", "one", "quiet"], i_sc)
    t_no_medal, i_med = find_phrase_time(words, ["neither", "of", "us"], i_s3)
    t_intl_team, i_intl = find_phrase_time(words, ["international", "team"], i_med)
    t_same_sky, i_sky = find_phrase_time(words, ["stand", "under", "the", "same", "sky"], i_intl)

    # Scene 4: Two Misses
    t_s4_misses, i_s4 = find_phrase_time(words, ["junior", "year"], i_sky)
    t_junior_made, i_jm = find_phrase_time(words, ["i", "made", "the", "team"], i_s4)
    t_cutoff_miss, i_cm = find_phrase_time(words, ["she", "missed", "her", "national"], i_jm)
    t_sign_error, i_se = find_phrase_time(words, ["single", "sign", "error"], i_cm)
    t_senior_year, i_sy = find_phrase_time(words, ["senior", "year"], i_se)
    t_senior_made, i_sm = find_phrase_time(words, ["she", "made", "it"], i_sy)
    t_missed_mine, i_mm = find_phrase_time(words, ["i", "missed", "mine"], i_sm)
    t_half_point, i_hp = find_phrase_time(words, ["half", "a", "point"], i_mm)

    # Scene 5: August Sky & Final Hold
    t_s5_august, i_s5 = find_phrase_time(words, ["we", "never", "did", "stand"], i_hp)
    t_step_outside, i_aug = find_phrase_time(words, ["step", "outside", "in", "august"], i_s5)
    t_vega_s5, i_v5 = find_phrase_time(words, ["vega"], i_aug)
    t_altair_s5, i_a5 = find_phrase_time(words, ["altair"], i_v5)
    t_34_deg, i_deg = find_phrase_time(words, ["thirtyfour", "degrees"], i_a5)
    t_15_ly, i_ly = find_phrase_time(words, ["fifteen", "lightyears"], i_deg)
    t_cross_bridge, i_br = find_phrase_time(words, ["some", "years", "you", "cross"], i_ly)
    t_keep_looking, i_kl = find_phrase_time(words, ["some", "years", "you", "just", "keep"], i_br)

    last_word_end = float(words[-1]["end"])
    t_final_hold = round(min(last_word_end + 0.12, total_duration - OUTRO_TAIL_SEC + 0.25), 3)

    return {
        "scene1_start": 0.0,
        "cue_vega_s1": round(t_vega_s1, 3),
        "cue_altair_s1": round(t_altair_s1, 3),
        "cue_milky_s1": round(t_milky_s1, 3),
        "cue_once_year": round(t_once_year, 3),
        "scene2_desks": round(t_s2_desks, 3),
        "cue_bucharest": round(t_bucharest, 3),
        "cue_jakarta": round(t_jakarta, 3),
        "cue_only_hour": round(t_only_hour, 3),
        "cue_solutions": round(t_solutions, 3),
        "cue_star_charts": round(t_star_charts, 3),
        "scene3_deal": round(t_s3_deal, 3),
        "cue_no_medal": round(t_no_medal, 3),
        "cue_intl_team": round(t_intl_team, 3),
        "cue_same_sky": round(t_same_sky, 3),
        "scene4_misses": round(t_s4_misses, 3),
        "cue_junior_made": round(t_junior_made, 3),
        "cue_cutoff_miss": round(t_cutoff_miss, 3),
        "cue_sign_error": round(t_sign_error, 3),
        "cue_senior_year": round(t_senior_year, 3),
        "cue_senior_made": round(t_senior_made, 3),
        "cue_missed_mine": round(t_missed_mine, 3),
        "cue_half_point": round(t_half_point, 3),
        "scene5_august": round(t_s5_august, 3),
        "cue_step_outside": round(t_step_outside, 3),
        "cue_vega_s5": round(t_vega_s5, 3),
        "cue_altair_s5": round(t_altair_s5, 3),
        "cue_34_deg": round(t_34_deg, 3),
        "cue_15_ly": round(t_15_ly, 3),
        "cue_cross_bridge": round(t_cross_bridge, 3),
        "cue_keep_looking": round(t_keep_looking, 3),
        "cue_final_hold": round(t_final_hold, 3),
        "last_word_end": round(last_word_end, 3),
        "total_duration": round(total_duration, 3),
    }


def _find_music_entry_offset(music_path: Path, target_duration: float) -> float:
    """Detect if an ambient track opens with a long near-silent intro (>10 dB below
    its main body) and return a musical start offset right before the warm main theme
    so the piano/ambient chords are gently present from second 0.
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

    # Only skip if there's a long quiet intro (> 2.5s) AND enough track remains to avoid awkward cuts
    if first_body_sec >= 2.5 and (total_sec - first_body_sec) >= min(target_duration * 0.75, 45.0):
        # Back up 0.6s so the phrase swells gracefully into the 0.8s fade-in
        offset = max(0.0, first_body_sec - 0.6)
        print(
            f"[music] Detected {first_body_sec:.1f}s quiet intro (body={body_db:.1f} dB); "
            f"starting cleanly at {offset:.2f}s"
        )
        return offset

    return 0.0


def prepare_uploaded_music_stem(music_path: Path, target_duration: float, out_wav: Path) -> Path:
    """Decode uploaded music -> 44.1 kHz stereo WAV, loop/trim smoothly to voice_master length,
    apply 0.8s fade-in and 2.0s fade-out, and normalize to -22.5 LUFS.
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
    return out_wav


def synthesize_felt_piano_fallback(target_duration: float, out_wav: Path) -> Path:
    """Fallback synthesizer when no custom music track is present:
    minimalist felt-piano + soft ambient pad in D minor / F major (68 BPM,
    clear warm midrange harmonics up to 4500 Hz, gentle algorithmic reverb).
    """
    print(f"[music] No custom music track found — synthesizing minimalist felt-piano in D minor ({target_duration:.1f}s)...")
    n_samples = int(math.ceil((target_duration + 3.0) * SAMPLE_RATE))
    t_all = np.arange(n_samples, dtype=np.float64) / SAMPLE_RATE
    left = np.zeros(n_samples, dtype=np.float64)
    right = np.zeros(n_samples, dtype=np.float64)

    def midi_to_hz(m: float) -> float:
        return 440.0 * (2.0 ** ((m - 69.0) / 12.0))

    # 68 BPM -> eighth note = 60 / 68 / 2 = 0.44118s; 4-bar chord cycle: Dm9 -> Bbmaj7 -> Fmaj7 -> Csus4/A7sus
    beat = 60.0 / 68.0
    progression = [
        # (pad_midis, arpeggio_midis_8_steps)
        ([50, 57, 62, 65], [50, 57, 64, 65, 69, 65, 64, 57]),  # Dm9
        ([46, 53, 58, 62], [46, 53, 58, 62, 65, 62, 58, 53]),  # Bbmaj7
        ([48, 53, 57, 64], [53, 57, 60, 64, 69, 64, 60, 57]),  # Fmaj7
        ([45, 52, 57, 60], [48, 55, 60, 64, 67, 64, 60, 55]),  # C / Am
    ]

    bar_sec = 4.0 * beat
    n_bars = int(math.ceil(target_duration / bar_sec)) + 1

    # Soft stereo felt-piano voice with warm overtones up to ~4500 Hz
    for bar_idx in range(n_bars):
        pad_notes, arp_notes = progression[bar_idx % len(progression)]
        bar_t0 = bar_idx * bar_sec

        # Warm ambient pad swell per bar
        pad_len = int(min(n_samples - int(bar_t0 * SAMPLE_RATE), int((bar_sec + 1.5) * SAMPLE_RATE)))
        if pad_len > 0:
            i0 = int(bar_t0 * SAMPLE_RATE)
            tp = np.arange(pad_len, dtype=np.float64) / SAMPLE_RATE
            env = np.sin(np.pi * np.clip(tp / (bar_sec + 1.4), 0.0, 1.0)) ** 1.4
            pad_l = np.zeros(pad_len, dtype=np.float64)
            pad_r = np.zeros(pad_len, dtype=np.float64)
            for idx_n, m in enumerate(pad_notes):
                f0 = midi_to_hz(m)
                det = 1.0 + (idx_n - 1.5) * 0.0014
                pad_l += 0.055 * (np.sin(2 * np.pi * f0 * tp) + 0.28 * np.sin(2 * np.pi * 2 * f0 * tp))
                pad_r += 0.055 * (np.sin(2 * np.pi * f0 * det * tp) + 0.28 * np.sin(2 * np.pi * 2 * f0 * det * tp))
            left[i0 : i0 + pad_len] += pad_l * env
            right[i0 : i0 + pad_len] += pad_r * env

        # Felt piano arpeggio
        for step_idx, m in enumerate(arp_notes):
            note_t0 = bar_t0 + step_idx * (beat * 0.5)
            if note_t0 >= target_duration + 0.2:
                break
            i0 = int(note_t0 * SAMPLE_RATE)
            note_dur = min(3.4, (n_samples - i0) / SAMPLE_RATE)
            if note_dur <= 0.05:
                continue
            nl = int(note_dur * SAMPLE_RATE)
            tn = np.arange(nl, dtype=np.float64) / SAMPLE_RATE
            f0 = midi_to_hz(m)

            # Warm felt-hammer attack & resonant decay
            attack = 1.0 - np.exp(-tn / 0.014)
            body = np.zeros(nl, dtype=np.float64)
            harmonics = [(1, 1.0, 1.35), (2, 0.42, 1.8), (3, 0.18, 2.4), (4, 0.08, 3.2), (5, 0.035, 4.0)]
            for h_num, amp, dec in harmonics:
                if f0 * h_num > 4500.0:
                    continue
                body += amp * np.sin(2 * np.pi * f0 * h_num * tn) * np.exp(-tn * dec)

            vel = 0.24 if step_idx % 4 == 0 else 0.16
            pan = 0.5 + 0.18 * math.sin(step_idx * 0.9 + bar_idx)
            sig = body * attack * vel
            left[i0 : i0 + nl] += sig * (1.0 - pan * 0.35)
            right[i0 : i0 + nl] += sig * (0.65 + pan * 0.35)

    # Gentle stereo multi-tap reverb tail
    rev_l = left.copy()
    rev_r = right.copy()
    for delay_ms, gain in [(73, 0.28), (139, 0.21), (227, 0.15), (347, 0.10), (491, 0.06)]:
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
    music_stem: Path,
    mix_full: Path,
    mix_ig: Path,
    total_duration: float,
) -> dict[str, dict[str, float]]:
    """Mix voice_master + music_stem with amix normalize=0 + gentle -1.0 dB alimiter
    and enforce mandatory ffmpeg volumedetect loudness gate.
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

    shutil.copy2(voice_master, mix_ig)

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
    assert -25.5 <= music_mean <= -19.0, (
        f"LOUDNESS GATE FAILED: music_stem.wav mean_volume ({music_mean:.1f} dB) "
        "is outside required [-25.5 dB, -19.0 dB] range!"
    )
    print(f"[audio] LOUDNESS GATE PASSED: music_stem.wav mean_volume = {music_mean:.1f} dB (within [-25.5, -19.0] dB)\n")
    return readouts


def build_audio(out_dir: Path) -> dict[str, Any]:
    out_dir.mkdir(parents=True, exist_ok=True)
    timeline_json = out_dir / "timeline.json"
    music_stem = out_dir / "music_stem.wav"
    mix_full = out_dir / "mix_full.wav"
    mix_ig = out_dir / "mix_ig_music.wav"

    voice_files = resolve_voice_files()
    music_file = resolve_music_file()
    if music_file is not None:
        print(f"[audio] Using uploaded music track: {music_file.relative_to(REPO_ROOT)}")
    else:
        print("[audio] No custom music track uploaded; will synthesize minimalist felt-piano + pad.")

    print(f"[whisper] Loading faster-whisper model '{WHISPER_MODEL_NAME}' (cpu, int8)...")
    model = WhisperModel(WHISPER_MODEL_NAME, device="cpu", compute_type="int8")

    # 1. Verify clip order 1 -> 2 -> 3
    ordered_clips = verify_and_order_voice_clips(model, voice_files)

    # 2. Trim (-48 dB), loudness-match (-15 LUFS), stitch with 0.45s / 0.55s pauses + 2.2s tail
    voice_master, part_durations = preprocess_and_stitch_voice(ordered_clips, out_dir)
    total_duration = _probe_duration(voice_master)
    print(f"[audio] Stitched voice_master.wav: {total_duration:.3f}s")

    # 3. Whisper word-level alignment + canonical reconciliation
    words, raw_whisper_words = transcribe_and_reconcile(model, voice_master, total_duration)
    cues = resolve_story_cues(words, total_duration)

    # 4. Prepare music stem (-22.5 LUFS)
    if music_file is not None:
        prepare_uploaded_music_stem(music_file, total_duration, music_stem)
        music_source_desc = str(music_file.relative_to(REPO_ROOT))
    else:
        synthesize_felt_piano_fallback(total_duration, music_stem)
        music_source_desc = "synthesized:felt_piano_d_minor_68bpm"

    # 5. Mix & enforce mandatory volumedetect loudness gate
    volumedetect = mix_full_and_verify(voice_master, music_stem, mix_full, mix_ig, total_duration)

    payload: dict[str, Any] = {
        "title": "Vega and Altair",
        "voice_clips": [str(p.relative_to(REPO_ROOT)) for p in ordered_clips],
        "music_source": music_source_desc,
        "whisper_model": WHISPER_MODEL_NAME,
        "pauses_sec": {
            "after_part_1": PAUSE_AFTER_PART1_SEC,
            "after_part_2": PAUSE_AFTER_PART2_SEC,
            "outro_tail": OUTRO_TAIL_SEC,
        },
        "part_durations": [round(d, 3) for d in part_durations],
        "total_duration": round(total_duration, 3),
        "volumedetect": volumedetect,
        "cues": cues,
        "words": words,
        "raw_whisper_word_count": len(raw_whisper_words),
    }
    timeline_json.write_text(json.dumps(payload, indent=2), encoding="utf-8")

    print(f"[audio] Saved timeline & cues -> {timeline_json}")
    print(f"[audio] Scene cues: {json.dumps(cues, indent=2)}")
    return payload


def main() -> None:
    parser = argparse.ArgumentParser(description="Build 'Vega and Altair' audio masters & Whisper timeline.")
    parser.add_argument("--out-dir", type=Path, default=SCRIPT_DIR / "_build", help="Output build directory")
    args = parser.parse_args()
    build_audio(args.out_dir)


if __name__ == "__main__":
    main()
