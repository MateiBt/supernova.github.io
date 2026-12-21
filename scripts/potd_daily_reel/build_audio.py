#!/usr/bin/env python3
"""Reusable Daily POTD Video Series audio assembly, faster-whisper alignment,
warm transition chime synthesis, and loudness pipeline.

Designed so future daily episodes (#63 -> #64, etc.) simply pass
`--episode potd_063` with a matching `episodes/<id>.json` config and voice clips
while reusing the permanent series track `audio/potd_daily_music.<ext>` ("Idea 22").

Pipeline:
  - Uses ONLY the episode's real uploaded voice clips and the uploaded series music
    track (NEVER falls back to edge-tts or synthetic replacement).
  - Verifies clip order via faster-whisper (auto-reordering if swapped).
  - Gently trims dead edge silence (-48 dB preserving soft breaths), individually
    loudness-matches clips (loudnorm=I=-15:TP=-1.5:LRA=11), and joins parts with
    configured inter-part pause (0.30s) + trailing hold (2.20s) -> voice_master.wav.
  - Runs faster-whisper (small.en, compute_type="int8", word_timestamps=True) on
    voice_master.wav and reconciles timestamps against the episode's canonical script.
  - Synthesizes ONE subtle, warm muted harmonic bell/chime (528 Hz + 792 Hz soft sine,
    15ms attack, 0.55s smooth exponential decay, -21 dB peak) timed to the transition
    cue ("Today, sixty-three is live") and mixes it into voice_plus_chime.wav (-15 LUFS).
  - Prepares music_stem.wav from audio/potd_daily_music.* (44.1 kHz stereo WAV,
    trimming initial dead silence, 0.3s fade-in, 2.0s fade-out, normalized to -23.0 LUFS).
  - Mixes voice_plus_chime.wav + music_stem.wav with amix=inputs=2:duration=longest:normalize=0
    + gentle -1.0 dB alimiter (NO harsh sidechain ducking).
  - Runs ffmpeg -af volumedetect on voice_plus_chime.wav, music_stem.wav, mix_full.wav,
    and mix_ig_music.wav and asserts music_stem.wav mean volume is inside [-26.0, -19.5] dB.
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
EPISODES_DIR = SCRIPT_DIR / "episodes"

DEFAULT_EPISODE = "potd_062"
SAMPLE_RATE = 44100
WHISPER_MODEL_NAME = "small.en"
VOICE_TARGET_LUFS = -15.0
SUPPORTED_AUDIO_EXTS = (".mp3", ".wav", ".m4a")

# Equivalency map used only for aligning Whisper tokens to canonical script words
ALIGN_EQUIV: dict[str, str] = {
    # Proper nouns & astronomy terminology
    "tromso": "tromso",
    "troms": "tromso",
    "tromsø": "tromso",
    "tromsa": "tromso",
    "tromsoe": "tromso",
    "tromzo": "tromso",
    "tromsö": "tromso",
    "arcminute": "arcminutes",
    "arcminutes": "arcminutes",
    "blazar": "blazar",
    "blaser": "blazar",
    "blazer": "blazar",
    "blazers": "blazar",
    "blazars": "blazar",
    "supernova": "supernova",
    "leaderboard": "leaderboard",
    "midnightsun": "midnightsun",
    # Digits -> spelled words
    "0": "zero",
    "1": "one",
    "2": "two",
    "3": "three",
    "4": "four",
    "5": "five",
    "6": "six",
    "7": "seven",
    "8": "eight",
    "9": "nine",
    "16": "sixteen",
    "34": "thirtyfour",
    "50": "fifty",
    "62": "sixtytwo",
    "63": "sixtythree",
    "65": "sixtyfive",
    "66": "sixtysix",
    "73": "seventhree",
    "earths": "earths",
    "suns": "suns",
}

DIGIT_WORDS = {
    "0": "zero",
    "1": "one",
    "2": "two",
    "3": "three",
    "4": "four",
    "5": "five",
    "6": "six",
    "7": "seven",
    "8": "eight",
    "9": "nine",
}

NUM_WORDS = {
    "16": "sixteen",
    "34": "thirty-four",
    "50": "fifty",
    "62": "sixty-two",
    "63": "sixty-three",
    "65": "sixty-five",
    "66": "sixty-six",
}


def load_episode_config(episode_id: str) -> dict[str, Any]:
    cfg_path = EPISODES_DIR / f"{episode_id}.json"
    if not cfg_path.exists():
        raise FileNotFoundError(f"Episode config not found: {cfg_path}")
    return json.loads(cfg_path.read_text(encoding="utf-8"))


def resolve_voice_files(cfg: dict[str, Any]) -> list[Path]:
    """Locate the episode's uploaded voice clips in scripts/potd_daily_reel/audio/."""
    found: list[Path] = []
    for stem in cfg["voice_stems"]:
        match: Path | None = None
        for ext in SUPPORTED_AUDIO_EXTS:
            cand = AUDIO_DIR / f"{stem}{ext}"
            if cand.exists():
                match = cand
                break
        if match is None:
            raise FileNotFoundError(
                f"Required uploaded voice file missing: {AUDIO_DIR / f'{stem}.(mp3|wav|m4a)'}. "
                "This series pipeline uses ONLY uploaded human voice clips (no edge-tts fallback)."
            )
        found.append(match)
    return found


def resolve_music_file(cfg: dict[str, Any]) -> Path:
    """Locate the permanent Daily POTD series music track (Idea 22)."""
    stem = cfg.get("music_stem", "potd_daily_music")
    for ext in SUPPORTED_AUDIO_EXTS:
        cand = AUDIO_DIR / f"{stem}{ext}"
        if cand.exists():
            return cand
    raise FileNotFoundError(
        f"Required series music track missing: {AUDIO_DIR / f'{stem}.(mp3|wav|m4a)'}. "
        "Place the Idea 22 series music track in scripts/potd_daily_reel/audio/."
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
) -> dict[str, Any]:
    """Run deterministic two-pass EBU R128 loudnorm with linear=true."""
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


def _norm_token(word: str) -> str:
    # Fold Scandinavian ø -> o so Tromsø matches Tromso seamlessly
    folded = word.lower().replace("ø", "o").replace("ö", "o")
    cleaned = re.sub(r"[^a-z0-9]+", "", folded)
    return ALIGN_EQUIV.get(cleaned, cleaned)


def verify_and_order_voice_clips(
    model: WhisperModel,
    voice_files: list[Path],
    part_signatures: list[list[str]],
) -> list[Path]:
    """Verify uploaded voice clips match canonical Part 1 -> Part N order using faster-whisper."""
    n = len(voice_files)
    clip_scores: list[tuple[Path, list[int], str]] = []
    for vp in voice_files:
        audio16 = _load_16k_mono_f32(vp)
        segs, _ = model.transcribe(audio16[: 18 * 16000], word_timestamps=False, vad_filter=False)
        opening = " ".join(s.text.strip() for s in segs)
        toks = [_norm_token(w) for w in opening.split()[:40]]
        scores = [sum(1 for sig in sig_list if sig in toks) for sig_list in part_signatures]
        clip_scores.append((vp, scores, opening))
        print(f"[audio] Clip check {vp.name}: '{opening[:95]}' -> match scores {scores}")

    best_perm = tuple(range(n))
    best_total = -1
    for perm in permutations(range(n)):
        tot = sum(clip_scores[perm[part_idx]][1][part_idx] for part_idx in range(n))
        if tot > best_total:
            best_total = tot
            best_perm = perm

    ordered = [clip_scores[idx][0] for idx in best_perm]
    if best_perm != tuple(range(n)):
        print(f"[audio] Auto-reordered voice clips to match script: {[p.name for p in ordered]}")
    else:
        print(f"[audio] Confirmed voice clips {[p.name for p in ordered]} match canonical script order.")
    return ordered


def preprocess_and_stitch_voice(
    ordered_clips: list[Path],
    pause_between_sec: float,
    outro_tail_sec: float,
    out_dir: Path,
) -> tuple[Path, list[float]]:
    """Trim dead edge silence (-48 dB preserving soft breaths), loudness-match each clip (-15 LUFS),
    and stitch parts with calm pause + trailing hold -> voice_master.wav.
    """
    seg_dir = out_dir / "voice_parts"
    seg_dir.mkdir(parents=True, exist_ok=True)

    trimmed_parts: list[Path] = []
    part_durations: list[float] = []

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
    cmd = ["ffmpeg", "-y", "-hide_banner"]
    for p in trimmed_parts:
        cmd.extend(["-i", str(p)])

    filter_parts: list[str] = []
    concat_inputs: list[str] = []
    for idx in range(len(trimmed_parts)):
        concat_inputs.append(f"[{idx}:a]")
        if idx < len(trimmed_parts) - 1:
            filter_parts.append(
                f"aevalsrc=0:channel_layout=stereo:sample_rate={SAMPLE_RATE}:duration={pause_between_sec}[gap{idx}]"
            )
            concat_inputs.append(f"[gap{idx}]")
    filter_parts.append(
        f"aevalsrc=0:channel_layout=stereo:sample_rate={SAMPLE_RATE}:duration={outro_tail_sec}[tail]"
    )
    concat_inputs.append("[tail]")
    filter_parts.append(f"{''.join(concat_inputs)}concat=n={len(concat_inputs)}:v=0:a=1[vout]")

    cmd.extend(
        [
            "-filter_complex",
            ";".join(filter_parts),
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
    _run_ffmpeg(cmd)

    voice_master = out_dir / "voice_master.wav"
    _two_pass_loudnorm(
        stitched_raw,
        voice_master,
        target_i=VOICE_TARGET_LUFS,
        target_tp=-1.5,
        target_lra=11.0,
    )
    return voice_master, part_durations


def tokenize_canonical_script(canonical_parts: list[str]) -> list[dict[str, Any]]:
    """Split canonical multi-part transcript into clean display tokens + alignment keys."""
    tokens: list[dict[str, Any]] = []
    for part_idx, part_text in enumerate(canonical_parts, start=1):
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


def _expand_decimal_or_number_token(txt: str) -> list[str]:
    """Expand Whisper numeric tokens like '65.73', '66.7', '50.1', '16.6' into canonical spoken words."""
    clean = txt.strip(",.:;?!°'\"")
    m = re.fullmatch(r"(\d+)\.(\d+)", clean)
    if m:
        whole, frac = m.group(1), m.group(2)
        words = [NUM_WORDS.get(whole, whole), "point"]
        for ch in frac:
            words.append(DIGIT_WORDS.get(ch, ch))
        return words
    if clean in NUM_WORDS:
        return [NUM_WORDS[clean]]
    return [txt]


def _expand_whisper_words(raw_words: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """Normalize Whisper word tokens (splitting spaces/decimals/em-dashes cleanly)."""
    out: list[dict[str, Any]] = []
    for w in raw_words:
        txt = w["text"].strip()
        st = float(w["start"])
        en = float(w["end"])
        pieces: list[str] = []
        for chunk in re.split(r"[\s—]+", txt):
            if not chunk:
                continue
            pieces.extend(_expand_decimal_or_number_token(chunk))
        if len(pieces) <= 1:
            if pieces:
                key = _norm_token(pieces[0])
                if key:
                    out.append({"text": pieces[0], "key": key, "start": st, "end": en})
        else:
            step = (en - st) / len(pieces)
            for k, part in enumerate(pieces):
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
    """Merge common Whisper splits ('arc'+'minutes', 'Super'+'Nova', 'thirty'+'four', 'sixty'+'five', 'midnight'+'sun', etc.)."""
    def raw_clean(tok: dict[str, Any]) -> str:
        folded = tok["text"].lower().replace("ø", "o").replace("ö", "o")
        return re.sub(r"[^a-z0-9]+", "", folded)

    pair_merges = {
        ("arc", "minutes"): ("arcminutes", "arcminutes"),
        ("arc", "minute"): ("arcminutes", "arcminutes"),
        ("super", "nova"): ("Supernova", "supernova"),
        ("leader", "board"): ("leaderboard", "leaderboard"),
        ("thirty", "four"): ("thirty-four", "thirtyfour"),
        ("sixty", "five"): ("sixty-five", "sixtyfive"),
        ("sixty", "six"): ("sixty-six", "sixtysix"),
        ("sixty", "two"): ("sixty-two", "sixtytwo"),
        ("sixty", "three"): ("sixty-three", "sixtythree"),
        ("trom", "so"): ("Tromsø", "tromso"),
        ("earth", "s"): ("Earth's", "earths"),
        ("sun", "s"): ("Sun's", "suns"),
    }

    merged: list[dict[str, Any]] = []
    i = 0
    n = len(w_tokens)
    while i < n:
        if i + 1 < n:
            a = raw_clean(w_tokens[i])
            b = raw_clean(w_tokens[i + 1])
            # Only merge midnight+sun when followed by 'line' (canonical "midnight-sun line")
            if (a, b) == ("midnight", "sun") and i + 2 < n and raw_clean(w_tokens[i + 2]) == "line":
                merged.append(
                    {
                        "text": "midnight-sun",
                        "key": "midnightsun",
                        "start": w_tokens[i]["start"],
                        "end": w_tokens[i + 1]["end"],
                    }
                )
                i += 2
                continue
            if (a, b) in pair_merges:
                disp, key = pair_merges[(a, b)]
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
    outro_tail_sec: float,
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
        next_t = aligned[run_end]["start"] if run_end < n else max(prev_t + 0.3, total_duration - outro_tail_sec)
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
    model: WhisperModel,
    voice_master: Path,
    canonical_parts: list[str],
    total_duration: float,
    outro_tail_sec: float,
) -> tuple[list[dict[str, Any]], list[dict[str, Any]]]:
    """Run faster-whisper with word_timestamps=True on voice_master.wav and reconcile to canonical script."""
    print(f"[whisper] Transcribing {voice_master.name} with faster-whisper ({WHISPER_MODEL_NAME}, int8)...")
    audio16 = _load_16k_mono_f32(voice_master)
    initial_prompt = " ".join(canonical_parts)
    segs, info = model.transcribe(
        audio16,
        word_timestamps=True,
        vad_filter=False,
        initial_prompt=initial_prompt,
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
    print(f"[whisper] Raw transcript: {' '.join(w['text'] for w in whisper_words)}")

    canonical = tokenize_canonical_script(canonical_parts)
    reconciled = align_whisper_to_canonical(canonical, whisper_words, total_duration, outro_tail_sec)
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


def resolve_story_cues(
    words: list[dict[str, Any]],
    cue_specs: list[list[Any]],
    total_duration: float,
    outro_tail_sec: float,
) -> dict[str, Any]:
    """Derive exact episode cues sequentially from reconciled canonical word timestamps."""
    cues: dict[str, Any] = {"beat1_start": 0.0}
    cursor = 0
    for key, phrase in cue_specs:
        t_sec, idx = find_phrase_time(words, phrase, cursor)
        cues[key] = round(t_sec, 4)
        cursor = idx

    last_word_end = float(words[-1]["end"])
    cues["cue_final_hold"] = round(min(last_word_end + 0.08, total_duration - outro_tail_sec + 0.15), 3)
    cues["last_word_end"] = round(last_word_end, 3)
    cues["total_duration"] = round(total_duration, 3)
    return cues


def add_soft_transition_chime(
    voice_master: Path,
    chime_time_sec: float,
    chime_cfg: dict[str, Any],
    out_wav: Path,
) -> dict[str, Any]:
    """Generate ONE subtle, warm muted harmonic bell/chime (528 Hz + 792 Hz soft sine,
    15ms attack, 0.55s smooth exponential decay, -21 dB peak) timed cleanly to the
    live-challenge transition cue, mixed into voice_plus_chime.wav (-15.0 LUFS).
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

    freqs = [float(f) for f in chime_cfg.get("freqs_hz", [528.0, 792.0])]
    weights = [float(w) for w in chime_cfg.get("weights", [0.78, 0.22])]
    attack_sec = float(chime_cfg.get("attack_sec", 0.015))
    dur_sec = float(chime_cfg.get("duration_sec", 0.55))
    decay_tau = float(chime_cfg.get("decay_tau_sec", 0.165))
    peak_db = float(chime_cfg.get("peak_db", -21.0))

    n_chime = int(round(dur_sec * sr))
    t = np.arange(n_chime, dtype=np.float64) / sr

    # Pure warm harmonic sine bell (fundamental + gentle fifth overtone that decays slightly faster)
    tone = np.zeros(n_chime, dtype=np.float64)
    for k, (f_hz, wt) in enumerate(zip(freqs, weights)):
        overtone_decay = np.exp(-np.maximum(0.0, t - attack_sec) / (decay_tau * (1.0 if k == 0 else 0.72)))
        tone += wt * np.sin(2.0 * np.pi * f_hz * t) * overtone_decay

    attack = np.where(t < attack_sec, 0.5 * (1.0 - np.cos(np.pi * t / attack_sec)), 1.0)
    tail_start = max(attack_sec, dur_sec - 0.12)
    tail_t = np.clip((t - tail_start) / max(0.01, dur_sec - tail_start), 0.0, 1.0)
    tail_window = 0.5 * (1.0 + np.cos(np.pi * tail_t))

    chime = tone * attack * tail_window
    peak_amp = 10.0 ** (peak_db / 20.0)
    chime = chime / (float(np.max(np.abs(chime))) + 1e-12) * peak_amp

    # Place 15ms ahead so the 15ms attack blooms right on the onset of "Today, sixty-three is live"
    onset_sec = max(0.0, chime_time_sec - attack_sec)
    idx0 = int(round(onset_sec * sr))
    idx1 = min(n_frames, idx0 + n_chime)
    seg_len = max(0, idx1 - idx0)
    if seg_len > 0:
        stereo[idx0:idx1, 0] += chime[:seg_len]
        stereo[idx0:idx1, 1] += chime[:seg_len]

    stereo = np.clip(stereo, -0.995, 0.995)

    raw_plus = out_wav.parent / "voice_plus_chime_raw.wav"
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
        f"[audio] Mixed soft transition chime ({'+'.join(str(int(f)) for f in freqs)} Hz, "
        f"{attack_sec*1000:.0f}ms attack, {dur_sec:.2f}s decay, {peak_db:.1f} dB peak) "
        f"at t={chime_time_sec:.3f}s -> {out_wav.name} (normalized to {VOICE_TARGET_LUFS:.1f} LUFS)"
    )
    return {
        "target_cue_time_sec": round(chime_time_sec, 4),
        "onset_sec": round(onset_sec, 4),
        "freqs_hz": freqs,
        "attack_sec": attack_sec,
        "duration_sec": dur_sec,
        "peak_db": peak_db,
    }


def prepare_series_music_stem(
    music_path: Path,
    target_duration: float,
    music_cfg: dict[str, Any],
    out_wav: Path,
) -> Path:
    """Decode uploaded series music track ('Idea 22') -> 44.1 kHz stereo WAV,
    trim initial dead silence, loop/trim smoothly to match full duration with
    fade-in (0.3s) and fade-out (2.0s), and normalize to -23.0 LUFS.
    """
    target_lufs = float(music_cfg.get("target_lufs", -23.0))
    fade_in = float(music_cfg.get("fade_in_sec", 0.30))
    fade_out = float(music_cfg.get("fade_out_sec", 2.00))

    clean_wav = out_wav.parent / "music_decoded_tmp.wav"
    _run_ffmpeg(
        [
            "ffmpeg",
            "-y",
            "-hide_banner",
            "-vn",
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

    fade_start = max(0.0, target_duration - fade_out)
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
                f"afade=t=in:st=0:d={fade_in:.3f}:curve=qsin,"
                f"afade=t=out:st={fade_start:.4f}:d={fade_out:.3f}:curve=qsin"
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
        target_i=target_lufs,
        target_tp=-2.0,
        target_lra=11.0,
    )
    clean_wav.unlink(missing_ok=True)
    faded_tmp.unlink(missing_ok=True)
    return out_wav


def mix_full_and_verify(
    voice_plus_chime: Path,
    music_stem: Path,
    mix_full: Path,
    mix_ig: Path,
    total_duration: float,
    music_cfg: dict[str, Any],
) -> dict[str, dict[str, float]]:
    """Mix voice_plus_chime + music_stem with amix normalize=0 + gentle -1.0 dB alimiter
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
            str(voice_plus_chime),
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

    shutil.copy2(voice_plus_chime, mix_ig)

    readouts = {
        "voice_plus_chime.wav": measure_volumedetect(voice_plus_chime),
        "music_stem.wav": measure_volumedetect(music_stem),
        "mix_full.wav": measure_volumedetect(mix_full),
        "mix_ig_music.wav": measure_volumedetect(mix_ig),
    }

    print("\n[audio] === MANDATORY VOLUMEDETECT LOUDNESS VERIFICATION GATE ===")
    for name, vals in readouts.items():
        print(f"  {name:22s} -> mean_volume: {vals['mean_volume_db']:6.1f} dB | max_volume: {vals['max_volume_db']:5.1f} dB")

    min_db = float(music_cfg.get("volumedetect_min_db", -26.0))
    max_db = float(music_cfg.get("volumedetect_max_db", -19.5))
    music_mean = readouts["music_stem.wav"]["mean_volume_db"]
    assert min_db <= music_mean <= max_db, (
        f"LOUDNESS GATE FAILED: music_stem.wav mean_volume ({music_mean:.1f} dB) "
        f"is outside required [{min_db:.1f} dB, {max_db:.1f} dB] range!"
    )
    print(f"[audio] LOUDNESS GATE PASSED: music_stem.wav mean_volume = {music_mean:.1f} dB (within [{min_db:.1f}, {max_db:.1f}] dB)\n")
    return readouts


def build_audio(out_dir: Path, episode_id: str = DEFAULT_EPISODE) -> dict[str, Any]:
    cfg = load_episode_config(episode_id)
    out_dir.mkdir(parents=True, exist_ok=True)
    timeline_json = out_dir / "timeline.json"
    voice_plus_chime = out_dir / "voice_plus_chime.wav"
    music_stem = out_dir / "music_stem.wav"
    mix_full = out_dir / "mix_full.wav"
    mix_ig = out_dir / "mix_ig_music.wav"

    voice_files = resolve_voice_files(cfg)
    music_file = resolve_music_file(cfg)
    print(f"[audio] Episode '{episode_id}': using uploaded series track {music_file.relative_to(REPO_ROOT)}")

    print(f"[whisper] Loading faster-whisper model '{WHISPER_MODEL_NAME}' (cpu, int8)...")
    model = WhisperModel(WHISPER_MODEL_NAME, device="cpu", compute_type="int8")

    # 1. Verify clip order
    ordered_clips = verify_and_order_voice_clips(model, voice_files, cfg["part_signatures"])

    # 2. Trim (-48 dB), loudness-match (-15 LUFS), stitch with calm pause + trailing hold
    pause_between = float(cfg["pauses_sec"]["between_parts"])
    outro_tail = float(cfg["pauses_sec"]["outro_tail"])
    voice_master, part_durations = preprocess_and_stitch_voice(ordered_clips, pause_between, outro_tail, out_dir)
    total_duration = _probe_duration(voice_master)
    print(f"[audio] Stitched voice_master.wav: {total_duration:.3f}s")

    # 3. Whisper word-level alignment + canonical reconciliation
    words, raw_whisper_words = transcribe_and_reconcile(
        model, voice_master, cfg["canonical_parts"], total_duration, outro_tail
    )
    cues = resolve_story_cues(words, cfg["story_cues"], total_duration, outro_tail)

    # 4. Synthesize subtle warm harmonic chime timed to live-challenge transition cue -> voice_plus_chime.wav (-15 LUFS)
    chime_cfg = cfg["chime"]
    chime_time = float(cues[chime_cfg["cue_key"]])
    chime_info = add_soft_transition_chime(voice_master, chime_time, chime_cfg, voice_plus_chime)

    # 5. Prepare Idea 22 series music stem (-23.0 LUFS)
    music_cfg = cfg["music"]
    prepare_series_music_stem(music_file, total_duration, music_cfg, music_stem)

    # 6. Mix & enforce mandatory volumedetect loudness gate across all 4 stems
    volumedetect = mix_full_and_verify(
        voice_plus_chime, music_stem, mix_full, mix_ig, total_duration, music_cfg
    )

    payload: dict[str, Any] = {
        "episode_id": episode_id,
        "title": cfg["title"],
        "voice_clips": [str(p.relative_to(REPO_ROOT)) for p in ordered_clips],
        "music_source": str(music_file.relative_to(REPO_ROOT)),
        "whisper_model": WHISPER_MODEL_NAME,
        "pauses_sec": cfg["pauses_sec"],
        "part_durations": [round(d, 3) for d in part_durations],
        "total_duration": round(total_duration, 3),
        "chime": chime_info,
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
        description="Build Daily POTD Video Series audio masters, transition chime & Whisper timeline."
    )
    parser.add_argument("--episode", type=str, default=DEFAULT_EPISODE, help="Episode ID (episodes/<id>.json)")
    parser.add_argument("--out-dir", type=Path, default=None, help="Output build directory")
    args = parser.parse_args()
    out_dir = args.out_dir or (SCRIPT_DIR / "_build" / args.episode)
    build_audio(out_dir, episode_id=args.episode)


if __name__ == "__main__":
    main()
