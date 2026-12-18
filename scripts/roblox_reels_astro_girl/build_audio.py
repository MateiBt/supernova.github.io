#!/usr/bin/env python3
"""Build standalone audio pipeline for 'The Astronomy Girl' Supernova Guide Reel.

Features:
  - Uses ONLY the 3 real Fish Audio voice clips in scripts/roblox_reels_astro_girl/audio/
    (ag_voice_1.mp3, ag_voice_2.mp3, ag_voice_3.mp3) and the existing custom_music.mp3
    track. Never falls back to edge-tts and never adds synthesized/external meme SFX.
  - Verifies clip order 1 -> 2 -> 3 via faster-whisper (auto-reordering if swapped).
  - Conservatively trims dead leading/trailing silence (-45 dB), two-pass
    loudness-matches each clip to -14 LUFS (TP=-1.5, LRA=11), joins Parts 1 -> 2 -> 3
    with natural 0.20s inter-part pauses + 0.90s trailing end-card tail -> voice_master.wav.
  - Runs faster-whisper (small.en, int8, word_timestamps=True) on voice_master.wav
    and reconciles word timestamps against the exact canonical 3-part transcript so
    captions never misspell Supernova Guide, Orion's, Jupiter, or Kevin.
  - Prepares music_stem.wav from custom_music.mp3 (44.1 kHz stereo, initial silence
    skipped, looped/trimmed to voice_master duration, 1.2s end fade-out, normalized
    to -22.5 LUFS) and mixes with amix=inputs=2:duration=longest:normalize=0 +
    gentle -1.0 dB alimiter (no heavy sidechain ducking).
  - Enforces mandatory ffmpeg volumedetect loudness verification on all 4 WAVs and
    asserts music_stem.wav mean volume is between -25.0 dB and -19.0 dB.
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

VOICE_FILES = [
    AUDIO_DIR / "ag_voice_1.mp3",
    AUDIO_DIR / "ag_voice_2.mp3",
    AUDIO_DIR / "ag_voice_3.mp3",
]

MUSIC_CANDIDATES = [
    REPO_ROOT / "scripts" / "roblox_reels" / "audio" / "custom_music.mp3",
    AUDIO_DIR / "custom_music.mp3",
    REPO_ROOT / "assets" / "img" / "custom_music.mp3",
]

SAMPLE_RATE = 44100
INTER_PART_PAUSE_SEC = 0.20
OUTRO_TAIL_SEC = 0.90
MUSIC_FADE_OUT_SEC = 1.20
WHISPER_MODEL_NAME = "small.en"

CANONICAL_PARTS: list[str] = [
    (
        "In this town, the prettiest girl in school only dates guys who actually understand space. "
        "One guy bought a massive telescope he didn't know how to aim. "
        "Another wrote a cheesy poem about the Moon. "
        "She ignored both of them. "
        "Then my friend Kevin pointed at a streetlamp and confidently called it Jupiter. "
        "She walked away mid-sentence."
    ),
    (
        "The school stargazing trip was in seven days, and I knew almost nothing. "
        "So every night after school, I skipped hanging out and opened Supernova Guide—"
        "a free site with real star maps, clear astronomy notes, and daily problems that actually make sense. "
        "My friends banged on my door waving pizza. "
        "I didn't even get up."
    ),
    (
        "Friday night finally came. "
        "The clouds cleared, and every guy who had been bragging all week went dead silent. "
        "I looked up, named six constellations without touching my phone, "
        "and explained why the red star on Orion's shoulder is about to explode. "
        "She smiled and asked if I wanted to sit next to her on the bus home. "
        "Kevin still thinks that streetlamp is Jupiter."
    ),
]

PART_SIGNATURES: list[list[str]] = [
    ["in", "this", "town", "prettiest", "girl", "space"],
    ["school", "stargazing", "trip", "seven", "days", "nothing"],
    ["friday", "night", "finally", "came", "clouds", "cleared"],
]

WHISPER_INITIAL_PROMPT = (
    "In this town, the prettiest girl in school only dates guys who actually understand space. "
    "One guy bought a massive telescope. Another wrote a cheesy poem about the Moon. "
    "Then my friend Kevin pointed at a streetlamp and confidently called it Jupiter. "
    "She walked away mid-sentence. The school stargazing trip was in seven days. "
    "Opened Supernova Guide, a free site with real star maps, clear astronomy notes, and daily problems. "
    "My friends banged on my door waving pizza. Friday night finally came. "
    "Named six constellations without touching my phone, and explained why the red star "
    "on Orion's shoulder is about to explode. On the bus home. Kevin still thinks that streetlamp is Jupiter."
)

# Equivalency map used only for aligning Whisper tokens to canonical script words
ALIGN_EQUIV: dict[str, str] = {
    "1": "one",
    "one": "one",
    "6": "six",
    "six": "six",
    "7": "seven",
    "seven": "seven",
    "didnt": "didnt",
    "didnot": "didnt",
    "orions": "orions",
    "orion": "orions",
    "oryans": "orions",
    "ryans": "orions",
    "supernova": "supernova",
    "streetlamp": "streetlamp",
    "stargazing": "stargazing",
    "midsentence": "midsentence",
    "jupiter": "jupiter",
    "kevin": "kevin",
    "moon": "moon",
}


def resolve_music_file() -> Path:
    """Locate existing custom_music.mp3 without duplicating or synthesizing audio."""
    for candidate in MUSIC_CANDIDATES:
        if candidate.exists():
            return candidate
    raise FileNotFoundError(
        "Required existing custom_music.mp3 not found in any expected location: "
        + ", ".join(str(p) for p in MUSIC_CANDIDATES)
    )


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
    """Decode audio via ffmpeg to 16 kHz mono float32 (avoids PyAV codec quirks)."""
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
    """Verify the 3 uploaded voice clips match Part 1 -> 2 -> 3 order using faster-whisper."""
    for vp in VOICE_FILES:
        if not vp.exists():
            raise FileNotFoundError(
                f"Required uploaded voice file missing: {vp}. "
                "This pipeline uses ONLY the 3 real Fish Audio clips (no edge-tts fallback)."
            )

    clip_scores: list[tuple[Path, list[int], str]] = []
    for vp in VOICE_FILES:
        audio16 = _load_16k_mono_f32(vp)
        segs, _ = model.transcribe(audio16[: 8 * 16000], word_timestamps=False, vad_filter=False)
        opening = " ".join(s.text.strip() for s in segs)
        toks = [_norm_token(w) for w in opening.split()[:16]]
        scores = [sum(1 for sig in sig_list if sig in toks) for sig_list in PART_SIGNATURES]
        clip_scores.append((vp, scores, opening))
        print(f"[audio] Clip check {vp.name}: '{opening[:80]}' -> match scores {scores}")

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
        print("[audio] Confirmed voice clips ag_voice_1 -> 2 -> 3 match canonical script order.")
    return ordered


def preprocess_and_stitch_voice(ordered_clips: list[Path], out_dir: Path) -> tuple[Path, list[float]]:
    """Trim edge silence (-45 dB), loudness-match each clip (-14 LUFS), concat with 0.20s pauses + 0.90s tail."""
    seg_dir = out_dir / "voice_parts"
    seg_dir.mkdir(parents=True, exist_ok=True)

    trimmed_parts: list[Path] = []
    part_durations: list[float] = []

    # Conservative start/end silence removal at -45 dB (preserves 40ms pre-breath & 60ms release)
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
    """Merge common Whisper splits ('super'+'nova', 'street'+'lamp', 'star'+'gazing', 'mid'+'sentence', 'didn'+'t', 'orion'+'s')."""
    pair_merges = {
        ("super", "nova"): ("Supernova", "supernova"),
        ("street", "lamp"): ("streetlamp", "streetlamp"),
        ("star", "gazing"): ("stargazing", "stargazing"),
        ("mid", "sentence"): ("mid-sentence", "midsentence"),
        ("didn", "t"): ("didn't", "didnt"),
        ("did", "nt"): ("didn't", "didnt"),
        ("orion", "s"): ("Orion's", "orions"),
        ("orions", "s"): ("Orion's", "orions"),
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
    """Use 10ms RMS energy envelope of voice_master.wav to fix Whisper zero-width artifacts."""
    with wave.open(str(voice_master), "rb") as wf:
        sr = wf.getframerate()
        ch = wf.getnchannels()
        pcm = np.frombuffer(wf.readframes(wf.getnframes()), dtype=np.int16).astype(np.float64) / 32768.0
    mono = pcm.reshape(-1, ch).mean(axis=1) if ch > 1 else pcm

    hop = int(round(0.010 * sr))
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

        if dur <= 0.08 and i + 1 < n and abs(float(w["start"]) - next_start) <= 0.04 and (float(w["start"]) - prev_end) > 0.25:
            burst = find_burst(prev_end + 0.05, next_start + 0.12, thresh_db=-32.0)
            if burst is not None:
                b_lo = int(round(burst[0] / 0.010))
                b_hi = min(n_bins, int(round((next_start + 0.25) / 0.010)))
                dip_bins = np.where(rms_db[b_lo:b_hi] < -38.0)[0]
                if len(dip_bins) > 0:
                    dip_t = (b_lo + int(dip_bins[0])) * 0.010
                    if dip_t - burst[0] >= 0.12:
                        w["start"] = round(burst[0], 4)
                        w["end"] = round(dip_t, 4)
                        w["duration"] = round(w["end"] - w["start"], 4)
                        nxt_burst = find_burst(dip_t + 0.02, float(words[i + 1]["end"]), thresh_db=-34.0)
                        if nxt_burst is not None and nxt_burst[0] > float(words[i + 1]["start"]):
                            words[i + 1]["start"] = round(nxt_burst[0], 4)
                            words[i + 1]["duration"] = round(words[i + 1]["end"] - words[i + 1]["start"], 4)
                        continue
                w["start"] = round(burst[0], 4)
                w["end"] = round(max(burst[0] + 0.18, next_start - 0.02), 4)
                w["duration"] = round(w["end"] - w["start"], 4)

        # Case B: Short word (e.g. "I") whose Whisper span absorbed a preceding sentence silence
        elif len(_norm_token(str(w["text"]))) <= 3 and dur >= 0.38:
            b_lo = max(0, int(round(float(w["start"]) / 0.010)))
            b_hi = min(n_bins, int(round(float(w["end"]) / 0.010)))
            if b_hi > b_lo + 15:
                seg = rms_db[b_lo:b_hi]
                silent = np.where(seg < -42.0)[0]
                if len(silent) >= 8:
                    # Find last contiguous silent bin before speech resumes near the word end
                    last_sil = int(silent[-1])
                    voiced_after = np.where(seg[last_sil:] > -32.0)[0]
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
    """Derive exact 5-scene 'The Astronomy Girl' choreography cues from reconciled timestamps."""
    # Scene 1: School Courtyard & Failed Suitors (Part 1A)
    t_telescope, i_tele = find_phrase_time(words, ["one", "guy", "bought"])
    t_poem, i_poem = find_phrase_time(words, ["another", "wrote"], i_tele)
    t_ignored, i_ign = find_phrase_time(words, ["she", "ignored"], i_poem)

    # Scene 2: Kevin vs. The Streetlamp (Part 1B)
    t_s2_kevin, i_kev = find_phrase_time(words, ["then", "my", "friend", "kevin"], i_ign)
    t_jupiter_call, i_jup = find_phrase_time(words, ["confidently", "called", "it", "jupiter"], i_kev)
    t_walked_away, i_walk = find_phrase_time(words, ["she", "walked", "away"], i_jup)

    # Scene 3: The 7-Day Lock-In on Supernova Guide (Part 2)
    t_s3_lockin, i_s3 = find_phrase_time(words, ["the", "school", "stargazing"], i_walk)
    t_opened_sg, i_sg = find_phrase_time(words, ["opened", "supernova", "guide"], i_s3)
    t_pizza_bang, i_piz = find_phrase_time(words, ["my", "friends", "banged"], i_sg)
    t_didnt_get_up, i_still = find_phrase_time(words, ["i", "didnt", "even"], i_piz)

    # Scene 4: Friday Night Stargazing Trip & Bus Payoff (Part 3A)
    t_s4_hillside, i_s4 = find_phrase_time(words, ["friday", "night", "finally"], i_still)
    t_clouds_cleared, i_cl = find_phrase_time(words, ["the", "clouds", "cleared"], i_s4)
    t_dead_silent, i_ds = find_phrase_time(words, ["went", "dead", "silent"], i_cl)
    t_six_const, i_con = find_phrase_time(words, ["i", "looked", "up"], i_ds)
    t_orion, i_ori = find_phrase_time(words, ["and", "explained", "why"], i_con)
    t_she_smiled, i_smi = find_phrase_time(words, ["she", "smiled"], i_ori)
    t_bus_home, i_bus = find_phrase_time(words, ["bus", "home"], i_smi)

    # Scene 5: Final Kevin Callback & End Card (Part 3B + 0.9s outro)
    t_s5_kevin, i_k2 = find_phrase_time(words, ["kevin", "still", "thinks"], i_bus)
    last_word_end = float(words[-1]["end"])
    # End card snaps in cleanly right after Kevin's final "Jupiter." finishes!
    t_end_card = round(min(last_word_end + 0.16, total_duration - 0.90), 3)

    return {
        "scene1_start": 0.0,
        "cue_telescope": round(t_telescope, 3),
        "cue_poem": round(t_poem, 3),
        "cue_ignored": round(t_ignored, 3),
        "scene2_kevin": round(t_s2_kevin, 3),
        "cue_kevin_jupiter": round(t_jupiter_call, 3),
        "cue_walked_away": round(t_walked_away, 3),
        "scene3_lockin": round(t_s3_lockin, 3),
        "cue_opened_sg": round(t_opened_sg, 3),
        "cue_pizza_bang": round(t_pizza_bang, 3),
        "cue_didnt_get_up": round(t_didnt_get_up, 3),
        "scene4_hillside": round(t_s4_hillside, 3),
        "cue_clouds_cleared": round(t_clouds_cleared, 3),
        "cue_dead_silent": round(t_dead_silent, 3),
        "cue_six_constellations": round(t_six_const, 3),
        "cue_orion_shoulder": round(t_orion, 3),
        "cue_she_smiled": round(t_she_smiled, 3),
        "cue_bus_home": round(t_bus_home, 3),
        "scene5_kevin_callback": round(t_s5_kevin, 3),
        "cue_end_card": round(t_end_card, 3),
        "last_word_end": round(last_word_end, 3),
        "total_duration": round(total_duration, 3),
    }


def prepare_music_stem(music_mp3: Path, target_duration: float, out_wav: Path) -> Path:
    """Decode custom_music.mp3 -> 44.1 kHz stereo WAV, skip initial silence, loop/trim,
    apply 1.2s end fade-out, and normalize to -22.5 LUFS.
    """
    if not music_mp3.exists():
        raise FileNotFoundError(
            f"Required music file missing: {music_mp3}. No synthesized music fallback is allowed."
        )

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
    """Mix voice_master + music_stem with amix normalize=0 + -1.0 dB alimiter and enforce loudness gate."""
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

    # Voice-only deliverable for Instagram native Reels music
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
    assert -25.0 <= music_mean <= -19.0, (
        f"LOUDNESS GATE FAILED: music_stem.wav mean_volume ({music_mean:.1f} dB) "
        "is outside required [-25.0 dB, -19.0 dB] range!"
    )
    print(f"[audio] LOUDNESS GATE PASSED: music_stem.wav mean_volume = {music_mean:.1f} dB (within [-25.0, -19.0] dB)\n")
    return readouts


def build_audio(out_dir: Path) -> dict[str, Any]:
    out_dir.mkdir(parents=True, exist_ok=True)
    timeline_json = out_dir / "timeline.json"
    music_stem = out_dir / "music_stem.wav"
    mix_full = out_dir / "mix_full.wav"
    mix_ig = out_dir / "mix_ig_music.wav"

    music_file = resolve_music_file()
    print(f"[audio] Using existing music track: {music_file.relative_to(REPO_ROOT)}")

    print(f"[whisper] Loading faster-whisper model '{WHISPER_MODEL_NAME}' (cpu, int8)...")
    model = WhisperModel(WHISPER_MODEL_NAME, device="cpu", compute_type="int8")

    # 1. Verify clip order 1 -> 2 -> 3
    ordered_clips = verify_and_order_voice_clips(model)

    # 2. Trim, individually loudness-match (-14 LUFS), stitch with 0.20s pauses + 0.90s tail
    voice_master, part_durations = preprocess_and_stitch_voice(ordered_clips, out_dir)
    total_duration = _probe_duration(voice_master)
    print(f"[audio] Stitched voice_master.wav: {total_duration:.3f}s")

    # 3. Whisper word-level alignment + canonical reconciliation
    words, raw_whisper_words = transcribe_and_reconcile(model, voice_master, total_duration)
    cues = resolve_story_cues(words, total_duration)

    # 4. Prepare existing custom_music.mp3 -> music_stem.wav (-22.5 LUFS)
    prepare_music_stem(music_file, total_duration, music_stem)

    # 5. Mix & enforce mandatory volumedetect loudness gate
    volumedetect = mix_full_and_verify(voice_master, music_stem, mix_full, mix_ig, total_duration)

    payload: dict[str, Any] = {
        "title": "The Astronomy Girl",
        "voice_clips": [str(p.relative_to(REPO_ROOT)) for p in ordered_clips],
        "music_source": str(music_file.relative_to(REPO_ROOT)),
        "whisper_model": WHISPER_MODEL_NAME,
        "inter_part_pause_sec": INTER_PART_PAUSE_SEC,
        "outro_tail_sec": OUTRO_TAIL_SEC,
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
    parser = argparse.ArgumentParser(description="Build 'The Astronomy Girl' audio masters & Whisper timeline.")
    parser.add_argument("--out-dir", type=Path, default=SCRIPT_DIR / "_build", help="Output build directory")
    args = parser.parse_args()
    build_audio(args.out_dir)


if __name__ == "__main__":
    main()
