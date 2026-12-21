#!/usr/bin/env python3
"""Reusable audio assembly, faster-whisper alignment, subtle tension pulse,
and loudness mastering pipeline for the 'Five Seats' 3-Part Narrative Reel Series.

Designed for all 3 episodes via per-episode JSON config (`episodes/part1.json`, ...):
  - Auto-discovers uploaded voice & music clips across `scripts/five_seats_series/audio/`,
    `assets/img/`, and recent `git log -n 5 --name-status` entries; automatically moves
    stray audio files out of `assets/img/` cleanly into `scripts/five_seats_series/audio/`.
  - Uses ONLY uploaded voice clips (never falls back to edge-tts).
  - Verifies clip order via faster-whisper (auto-reordering if swapped).
  - Gently trims dead edge silence (-48 dB, preserving soft breaths), loudness-matches
    each clip individually (loudnorm=I=-15:TP=-1.5:LRA=11), and joins clips with exact
    configured inter-part pause(s) + trailing hold -> `voice_master.wav`.
  - Runs faster-whisper (`small.en` or `base.en`, `compute_type="int8"`, `word_timestamps=True`)
    on `voice_master.wav` and reconciles timestamps against the canonical transcript.
  - Synthesizes ONE restrained low-frequency sub-thump (55 Hz -> 36 Hz, 0.45s smooth decay,
    -20 dB peak, zero clipping) timed precisely to the episode's freeze cue, mixing subtly
    into BOTH `voice_plus_fx.wav` (IG music track) and `mix_full.wav`.
  - Prepares `music_stem.wav` (44.1 kHz stereo WAV, skipping initial silence if any,
    0.3s fade-in, 2.0s fade-out, normalized to -22.5 LUFS), falling back to repo music
    or warm nocturnal D-minor felt-piano + pad synthesis if no music file exists.
  - Mixes `voice_plus_fx.wav` + `music_stem.wav` via `amix=inputs=2:duration=longest:normalize=0`
    + gentle `-1.0 dB` `alimiter`.
  - Verifies with `ffmpeg -af volumedetect` across all 4 stems (`voice_master.wav`,
    `voice_plus_fx.wav`, `music_stem.wav`, `mix_full.wav`) and asserts `music_stem.wav`
    mean volume is within [-25.5 dB, -19.0 dB].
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

SAMPLE_RATE = 44100
SUPPORTED_AUDIO_EXTS = (".mp3", ".wav", ".m4a")


def load_episode_config(episode: str) -> dict[str, Any]:
    """Load an episode JSON config by ID (e.g. 'part1') or explicit path."""
    cand = Path(episode)
    if not cand.exists():
        cand = EPISODES_DIR / f"{episode}.json"
    if not cand.exists():
        raise FileNotFoundError(f"Episode config not found: {episode!r} (looked in {EPISODES_DIR})")
    return json.loads(cand.read_text(encoding="utf-8"))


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
    """Decode audio via ffmpeg to 16 kHz mono float32 (stripping cover art/video)."""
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


def _scan_git_recent_paths() -> list[Path]:
    """Inspect `git log -n 5 --name-status` for recently uploaded audio paths."""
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
    for line in out.splitlines():
        parts = line.strip().split("\t")
        if len(parts) >= 2:
            rel = parts[-1].strip()
            p = REPO_ROOT / rel
            if p.exists() and p.suffix.lower() in SUPPORTED_AUDIO_EXTS:
                found.append(p)
    return found


def _discover_and_stage_audio_stem(stem: str, git_candidates: list[Path]) -> Path | None:
    """Locate an audio stem in audio/, assets/img/, or recent git commits.
    If found in assets/img/ (or outside audio/), move cleanly into scripts/five_seats_series/audio/.
    """
    AUDIO_DIR.mkdir(parents=True, exist_ok=True)

    # 1. Preferred location: scripts/five_seats_series/audio/
    for ext in SUPPORTED_AUDIO_EXTS:
        cand = AUDIO_DIR / f"{stem}{ext}"
        if cand.exists():
            return cand

    # 2. Stray upload location: assets/img/
    assets_img = REPO_ROOT / "assets" / "img"
    for ext in SUPPORTED_AUDIO_EXTS:
        stray = assets_img / f"{stem}{ext}"
        if stray.exists():
            dest = AUDIO_DIR / stray.name
            shutil.move(str(stray), str(dest))
            print(f"[audio] Moved stray audio asset {stray.relative_to(REPO_ROOT)} -> {dest.relative_to(REPO_ROOT)}")
            return dest

    # 3. Recent git commits (e.g. uploaded in another folder)
    for cand in git_candidates:
        if cand.stem.lower() == stem.lower() and cand.exists():
            dest = AUDIO_DIR / cand.name
            if cand.resolve() != dest.resolve():
                if cand.parent == assets_img:
                    shutil.move(str(cand), str(dest))
                    print(f"[audio] Moved {cand.relative_to(REPO_ROOT)} -> {dest.relative_to(REPO_ROOT)}")
                else:
                    shutil.copy2(str(cand), str(dest))
                    print(f"[audio] Staged {cand.relative_to(REPO_ROOT)} -> {dest.relative_to(REPO_ROOT)}")
            return dest

    return None


def resolve_episode_audio(cfg: dict[str, Any]) -> tuple[list[Path], Path | None]:
    """Discover and stage voice clips + optional music track for an episode."""
    audio_cfg = cfg["audio"]
    git_cands = _scan_git_recent_paths()

    voice_files: list[Path] = []
    for stem in audio_cfg["voice_stems"]:
        found = _discover_and_stage_audio_stem(stem, git_cands)
        if found is None:
            raise FileNotFoundError(
                f"Required uploaded voice file missing for stem '{stem}' "
                f"(searched {AUDIO_DIR}, assets/img/, and recent git commits). "
                "This pipeline uses ONLY uploaded voice clips (NO edge-tts fallback)."
            )
        voice_files.append(found)

    music_file: Path | None = None
    for m_stem in audio_cfg.get("music_stems", []):
        found = _discover_and_stage_audio_stem(m_stem, git_cands)
        if found is not None:
            music_file = found
            break

    if music_file is None:
        for rel in audio_cfg.get("music_fallback_files", []):
            fb = REPO_ROOT / rel
            if fb.exists():
                music_file = fb
                print(f"[audio] Reusing fallback repo music track: {fb.relative_to(REPO_ROOT)}")
                break

    return voice_files, music_file


def _norm_token(word: str, align_equiv: dict[str, str]) -> str:
    cleaned = re.sub(r"[^a-z0-9]+", "", word.lower())
    return align_equiv.get(cleaned, cleaned)


def verify_and_order_voice_clips(
    model: WhisperModel,
    voice_files: list[Path],
    part_signatures: list[list[str]],
    align_equiv: dict[str, str],
) -> list[Path]:
    """Verify uploaded voice clips match canonical Part 1 -> N order using faster-whisper."""
    n = len(voice_files)
    if n <= 1 or len(part_signatures) != n:
        return voice_files

    clip_scores: list[tuple[Path, list[int], str]] = []
    for vp in voice_files:
        audio16 = _load_16k_mono_f32(vp)
        segs, _ = model.transcribe(audio16[: 15 * 16000], word_timestamps=False, vad_filter=False)
        opening = " ".join(s.text.strip() for s in segs)
        toks = [_norm_token(w, align_equiv) for w in opening.split()[:34]]
        # Also include adjacent bigrams collapsed (e.g. blind+sky -> blindsky)
        joined = set(toks)
        for i in range(len(toks) - 1):
            joined.add(toks[i] + toks[i + 1])
        scores = [sum(1 for sig in sig_list if sig in joined) for sig_list in part_signatures]
        clip_scores.append((vp, scores, opening))
        print(f"[audio] Clip check {vp.name}: '{opening[:96]}' -> match scores {scores}")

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
        print(f"[audio] Confirmed voice clip order: {[p.name for p in ordered]}")
    return ordered


def preprocess_and_stitch_voice(
    ordered_clips: list[Path],
    out_dir: Path,
    audio_cfg: dict[str, Any],
) -> tuple[Path, list[float]]:
    """Trim dead edge silence (-48 dB), loudness-match each clip (-15 LUFS),
    and join clips with configured inter-part pause(s) + trailing hold.
    """
    seg_dir = out_dir / "voice_parts"
    seg_dir.mkdir(parents=True, exist_ok=True)

    target_lufs = float(audio_cfg.get("voice_target_lufs", -15.0))
    sil_db = int(audio_cfg.get("silence_threshold_db", -48))
    pauses = [float(x) for x in audio_cfg.get("part_pauses_sec", [0.32] * max(0, len(ordered_clips) - 1))]
    outro_tail = float(audio_cfg.get("outro_tail_sec", 2.20))

    # Gentle edge-silence trim preserving soft breaths (45ms start, 85ms end)
    trim_filter = (
        f"silenceremove=start_periods=1:start_threshold={sil_db}dB:start_silence=0.045,"
        "areverse,"
        f"silenceremove=start_periods=1:start_threshold={sil_db}dB:start_silence=0.085,"
        "areverse"
    )

    trimmed_parts: list[Path] = []
    part_durations: list[float] = []

    for idx, clip in enumerate(ordered_clips, start=1):
        part_wav = seg_dir / f"part_{idx}.wav"
        _two_pass_loudnorm(
            clip,
            part_wav,
            target_i=target_lufs,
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
    filter_lines: list[str] = []
    concat_inputs: list[str] = []
    for idx in range(len(trimmed_parts)):
        concat_inputs.append(f"[{idx}:a]")
        if idx < len(trimmed_parts) - 1:
            gap_dur = pauses[idx] if idx < len(pauses) else 0.32
            filter_lines.append(
                f"aevalsrc=0:channel_layout=stereo:sample_rate={SAMPLE_RATE}:duration={gap_dur:.4f}[gap{idx}]"
            )
            concat_inputs.append(f"[gap{idx}]")

    filter_lines.append(
        f"aevalsrc=0:channel_layout=stereo:sample_rate={SAMPLE_RATE}:duration={outro_tail:.4f}[tail]"
    )
    concat_inputs.append("[tail]")
    filter_lines.append(f"{''.join(concat_inputs)}concat=n={len(concat_inputs)}:v=0:a=1[vout]")

    cmd = ["ffmpeg", "-y", "-hide_banner"]
    for tp in trimmed_parts:
        cmd.extend(["-i", str(tp)])
    cmd.extend(
        [
            "-filter_complex",
            ";".join(filter_lines),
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
        target_i=target_lufs,
        target_tp=-1.5,
        target_lra=11.0,
    )
    return voice_master, part_durations


def tokenize_canonical_script(
    parts: list[str], align_equiv: dict[str, str]
) -> list[dict[str, Any]]:
    """Split canonical transcript parts into clean display tokens + alignment keys."""
    tokens: list[dict[str, Any]] = []
    for part_idx, part_text in enumerate(parts, start=1):
        expanded = part_text.replace("—", " ")
        raw_words = [w.strip() for w in expanded.split() if w.strip()]
        for rw in raw_words:
            disp = rw.strip('"')
            if not disp:
                continue
            tokens.append(
                {
                    "text": disp,
                    "key": _norm_token(disp, align_equiv),
                    "part": part_idx,
                }
            )
    return tokens


def _expand_whisper_words(
    raw_words: list[dict[str, Any]],
    align_equiv: dict[str, str],
    split_compounds: dict[str, list[list[str]]],
) -> list[dict[str, Any]]:
    """Normalize Whisper word tokens (splitting spaces, em-dashes, and compounds like '3am')."""
    out: list[dict[str, Any]] = []
    for w in raw_words:
        txt = w["text"].strip()
        st = float(w["start"])
        en = float(w["end"])
        sub = [p for p in re.split(r"[\s—]+", txt) if p]
        if len(sub) <= 1:
            raw_clean = re.sub(r"[^a-z0-9]+", "", txt.lower())
            if raw_clean in split_compounds:
                pieces = split_compounds[raw_clean]
                step = max(en - st, 0.06 * len(pieces)) / len(pieces)
                for k, (p_disp, p_key) in enumerate(pieces):
                    out.append(
                        {
                            "text": p_disp,
                            "key": p_key,
                            "start": st + k * step,
                            "end": st + (k + 1) * step,
                        }
                    )
            else:
                key = _norm_token(txt, align_equiv)
                if key:
                    out.append({"text": txt, "key": key, "start": st, "end": en})
        else:
            step = max(en - st, 0.05 * len(sub)) / len(sub)
            for k, part in enumerate(sub):
                key = _norm_token(part, align_equiv)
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


def _collapse_compound_whisper_tokens(
    w_tokens: list[dict[str, Any]],
    pair_merges_cfg: list[list[list[str]]],
) -> list[dict[str, Any]]:
    """Merge common Whisper token splits (e.g. 'blind'+'sky' -> 'blind-sky', 'a'+'m' -> 'AM')."""
    pair_merges: dict[tuple[str, str], tuple[str, str]] = {}
    for pair_src, pair_dst in pair_merges_cfg:
        pair_merges[(pair_src[0].lower(), pair_src[1].lower())] = (pair_dst[0], pair_dst[1])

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
    outro_tail: float,
    align_equiv: dict[str, str],
    pair_merges_cfg: list[list[list[str]]],
    split_compounds: dict[str, list[list[str]]],
) -> list[dict[str, Any]]:
    """Reconcile faster-whisper word timestamps onto the exact canonical transcript."""
    w_tokens = _collapse_compound_whisper_tokens(
        _expand_whisper_words(whisper_raw, align_equiv, split_compounds),
        pair_merges_cfg,
    )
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
        next_t = aligned[run_end]["start"] if run_end < n else max(prev_t + 0.3, total_duration - outro_tail)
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


def refine_short_word_onsets(
    words: list[dict[str, Any]], voice_master: Path, align_equiv: dict[str, str]
) -> list[dict[str, Any]]:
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

        if (
            dur <= 0.08
            and i + 1 < n
            and abs(float(w["start"]) - next_start) <= 0.04
            and (float(w["start"]) - prev_end) > 0.25
        ):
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

        elif len(_norm_token(str(w["text"]), align_equiv)) <= 3 and dur >= 0.42:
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
    total_duration: float,
    cfg: dict[str, Any],
) -> tuple[list[dict[str, Any]], list[dict[str, Any]]]:
    """Run faster-whisper with word_timestamps=True on voice_master.wav and reconcile."""
    tr_cfg = cfg["transcript"]
    audio_cfg = cfg["audio"]
    whisper_model_name = audio_cfg.get("whisper_model", "small.en")
    align_equiv = tr_cfg.get("align_equiv", {})
    initial_prompt = " ".join(tr_cfg["parts"])

    print(f"[whisper] Transcribing {voice_master.name} with faster-whisper ({whisper_model_name}, int8)...")
    audio16 = _load_16k_mono_f32(voice_master)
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

    canonical = tokenize_canonical_script(tr_cfg["parts"], align_equiv)
    reconciled = align_whisper_to_canonical(
        canonical,
        whisper_words,
        total_duration,
        float(audio_cfg.get("outro_tail_sec", 2.20)),
        align_equiv,
        tr_cfg.get("pair_merges", []),
        tr_cfg.get("split_compounds", {}),
    )
    reconciled = refine_short_word_onsets(reconciled, voice_master, align_equiv)
    print(f"[whisper] Reconciled & onset-refined {len(reconciled)} canonical words cleanly.")
    return reconciled, whisper_words


def find_phrase_time(
    words: list[dict[str, Any]],
    phrase: list[str],
    align_equiv: dict[str, str],
    after_idx: int = 0,
) -> tuple[float, int]:
    target = [_norm_token(p, align_equiv) for p in phrase]
    n = len(target)
    for i in range(after_idx, len(words) - n + 1):
        ok = True
        for j in range(n):
            tok = _norm_token(words[i + j]["text"], align_equiv)
            if tok != target[j] and not tok.startswith(target[j]):
                ok = False
                break
        if ok:
            return float(words[i]["start"]), i
    raise ValueError(f"Could not locate phrase {phrase!r} after index {after_idx}")


def resolve_story_cues(
    words: list[dict[str, Any]],
    total_duration: float,
    cfg: dict[str, Any],
) -> dict[str, Any]:
    """Derive exact episode beat & choreography cues from reconciled word timestamps."""
    align_equiv = cfg["transcript"].get("align_equiv", {})
    outro_tail = float(cfg["audio"].get("outro_tail_sec", 2.20))

    cues: dict[str, Any] = {"beat1_start": 0.0}
    cursor = 0
    for spec in cfg.get("cues", []):
        t_val, idx = find_phrase_time(words, spec["phrase"], align_equiv, after_idx=cursor)
        cues[spec["key"]] = round(t_val, 3)
        cursor = idx

    last_word_end = float(words[-1]["end"])
    t_final_hold = round(min(last_word_end + 0.12, total_duration - outro_tail + 0.25), 3)
    cues["cue_final_hold"] = t_final_hold
    cues["last_word_end"] = round(last_word_end, 3)
    cues["total_duration"] = round(total_duration, 3)
    return cues


def synthesize_and_mix_tension_pulse(
    voice_master: Path,
    voice_plus_fx: Path,
    cues: dict[str, Any],
    audio_cfg: dict[str, Any],
) -> dict[str, Any]:
    """Synthesize ONE restrained, quiet low-frequency sub-thump (55 Hz -> 36 Hz,
    0.45s smooth decay, -20 dB peak, zero harsh clipping) timed to the freeze cue,
    and mix subtly into `voice_plus_fx.wav` normalized to -15.0 LUFS.
    """
    pulse_cfg = audio_cfg.get("tension_pulse", {})
    if not pulse_cfg.get("enabled", False):
        shutil.copy2(voice_master, voice_plus_fx)
        return {"enabled": False}

    cue_key = str(pulse_cfg.get("cue_key", "cue_froze"))
    trigger_sec = max(0.0, float(cues[cue_key]) + float(pulse_cfg.get("offset_sec", -0.02)))
    f_start = float(pulse_cfg.get("freq_start_hz", 55.0))
    f_end = float(pulse_cfg.get("freq_end_hz", 36.0))
    dur_sec = float(pulse_cfg.get("duration_sec", 0.45))
    peak_db = float(pulse_cfg.get("peak_db", -20.0))

    with wave.open(str(voice_master), "rb") as wf:
        sr = wf.getframerate()
        ch = wf.getnchannels()
        sw = wf.getsampwidth()
        n_frames = wf.getnframes()
        raw_pcm = np.frombuffer(wf.readframes(n_frames), dtype=np.int16).astype(np.float64) / 32768.0
    if ch == 1:
        stereo = np.stack([raw_pcm, raw_pcm], axis=1)
    else:
        stereo = raw_pcm.reshape(-1, ch)[:, :2].copy()

    n_pulse = int(round(dur_sec * sr))
    t = np.arange(n_pulse, dtype=np.float64) / sr

    # Smooth exponential pitch drop 55 Hz -> 36 Hz with exact phase integration
    tau_f = dur_sec * 0.34
    inst_freq = f_end + (f_start - f_end) * np.exp(-t / tau_f)
    phase = 2.0 * np.pi * np.cumsum(inst_freq) / sr

    # Ultra-smooth click-free attack (14ms raised-sine) + warm decay to exact zero
    atk_sec = 0.014
    attack = np.where(t < atk_sec, np.sin(0.5 * np.pi * (t / atk_sec)) ** 2, 1.0)
    tail_taper = np.cos(0.5 * np.pi * np.clip(t / dur_sec, 0.0, 1.0)) ** 1.15
    decay = np.exp(-t / (dur_sec * 0.38)) * tail_taper
    env = attack * decay

    # Clean sub-bass fundamental + whisper of warm 2nd harmonic (-22 dB relative) for subtle phone clarity
    raw_wave = (np.sin(phase) + 0.08 * np.sin(2.0 * phase) * np.exp(-t / 0.10)) * env
    peak_amp = 10.0 ** (peak_db / 20.0)
    pulse = raw_wave * (peak_amp / (float(np.max(np.abs(raw_wave))) + 1e-12))

    i0 = int(round(trigger_sec * sr))
    i1 = min(len(stereo), i0 + n_pulse)
    if i1 > i0:
        seg_len = i1 - i0
        stereo[i0:i1, 0] += pulse[:seg_len]
        stereo[i0:i1, 1] += pulse[:seg_len]

    # Soft safety clip guard before mastering (zero harsh clipping)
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

    target_lufs = float(audio_cfg.get("voice_target_lufs", -15.0))
    _two_pass_loudnorm(
        raw_fx_wav,
        voice_plus_fx,
        target_i=target_lufs,
        target_tp=-1.5,
        target_lra=11.0,
    )
    raw_fx_wav.unlink(missing_ok=True)
    print(
        f"[fx] Synthesized subtle sub-thump ({f_start:.0f}Hz->{f_end:.0f}Hz, {dur_sec:.2f}s, "
        f"peak={peak_db:.1f} dB) at t={trigger_sec:.3f}s (cue={cue_key}) -> {voice_plus_fx.name}"
    )
    return {
        "enabled": True,
        "cue_key": cue_key,
        "trigger_sec": round(trigger_sec, 4),
        "freq_start_hz": f_start,
        "freq_end_hz": f_end,
        "duration_sec": dur_sec,
        "peak_db": peak_db,
    }


def _find_music_entry_offset(music_path: Path, target_duration: float) -> float:
    """Skip long near-silent intros (>10 dB below main body) so music starts warmly from second 0."""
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
    body_hits = np.where(win_db >= body_db - 6.0)[0]
    if len(body_hits) == 0:
        return 0.0
    first_body_sec = int(body_hits[0]) * 0.5

    if first_body_sec >= 2.0 and (total_sec - first_body_sec) >= min(target_duration * 0.75, 35.0):
        offset = max(0.0, first_body_sec - 0.35)
        print(
            f"[music] Detected {first_body_sec:.1f}s quiet intro (body={body_db:.1f} dB); "
            f"starting cleanly at {offset:.2f}s"
        )
        return offset

    return 0.0


def prepare_uploaded_music_stem(
    music_path: Path,
    target_duration: float,
    out_wav: Path,
    audio_cfg: dict[str, Any],
) -> Path:
    """Decode music -> 44.1 kHz stereo WAV, skip initial silence, loop/trim smoothly to
    total_duration with 0.3s fade-in and 2.0s fade-out, and normalize to -22.5 LUFS.
    """
    fade_in = float(audio_cfg.get("music_fade_in_sec", 0.30))
    fade_out = float(audio_cfg.get("music_fade_out_sec", 2.00))
    target_lufs = float(audio_cfg.get("music_target_lufs", -22.5))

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


def synthesize_felt_piano_fallback(
    target_duration: float, out_wav: Path, audio_cfg: dict[str, Any]
) -> Path:
    """Fallback synthesizer: warm nocturnal minimalist felt-piano + soft ambient pad
    in D minor, 68 BPM, clear midrange harmonics up to 4500 Hz.
    """
    fade_in = float(audio_cfg.get("music_fade_in_sec", 0.30))
    fade_out = float(audio_cfg.get("music_fade_out_sec", 2.00))
    target_lufs = float(audio_cfg.get("music_target_lufs", -22.5))

    print(f"[music] Synthesizing nocturnal felt-piano + pad in D minor, 68 BPM ({target_duration:.1f}s)...")
    n_samples = int(math.ceil((target_duration + 3.0) * SAMPLE_RATE))
    left = np.zeros(n_samples, dtype=np.float64)
    right = np.zeros(n_samples, dtype=np.float64)

    def midi_to_hz(m: float) -> float:
        return 440.0 * (2.0 ** ((m - 69.0) / 12.0))

    beat = 60.0 / 68.0
    progression = [
        ([50, 57, 62, 65], [50, 57, 64, 65, 69, 65, 64, 57]),  # Dm9
        ([46, 53, 58, 62], [46, 53, 58, 62, 65, 62, 58, 53]),  # Bbmaj7
        ([48, 53, 57, 64], [53, 57, 60, 64, 69, 64, 60, 57]),  # Fmaj7
        ([45, 52, 57, 60], [45, 52, 57, 60, 64, 60, 57, 52]),  # Am7
    ]

    bar_sec = 4.0 * beat
    n_bars = int(math.ceil(target_duration / bar_sec)) + 1

    for bar_idx in range(n_bars):
        pad_notes, arp_notes = progression[bar_idx % len(progression)]
        bar_t0 = bar_idx * bar_sec
        pad_len = int(min(n_samples - int(bar_t0 * SAMPLE_RATE), int((bar_sec + 1.4) * SAMPLE_RATE)))
        if pad_len > 0:
            i0 = int(bar_t0 * SAMPLE_RATE)
            tp = np.arange(pad_len, dtype=np.float64) / SAMPLE_RATE
            env = np.sin(np.pi * np.clip(tp / (bar_sec + 1.3), 0.0, 1.0)) ** 1.35
            pad_l = np.zeros(pad_len, dtype=np.float64)
            pad_r = np.zeros(pad_len, dtype=np.float64)
            for idx_n, m in enumerate(pad_notes):
                f0 = midi_to_hz(m)
                det = 1.0 + (idx_n - 1.5) * 0.0014
                pad_l += 0.055 * (np.sin(2 * np.pi * f0 * tp) + 0.28 * np.sin(2 * np.pi * 2 * f0 * tp))
                pad_r += 0.055 * (np.sin(2 * np.pi * f0 * det * tp) + 0.28 * np.sin(2 * np.pi * 2 * f0 * det * tp))
            left[i0 : i0 + pad_len] += pad_l * env
            right[i0 : i0 + pad_len] += pad_r * env

        for step_idx, m in enumerate(arp_notes):
            note_t0 = bar_t0 + step_idx * (beat * 0.5)
            if note_t0 >= target_duration + 0.2:
                break
            i0 = int(note_t0 * SAMPLE_RATE)
            note_dur = min(3.2, (n_samples - i0) / SAMPLE_RATE)
            if note_dur <= 0.05:
                continue
            nl = int(note_dur * SAMPLE_RATE)
            tn = np.arange(nl, dtype=np.float64) / SAMPLE_RATE
            f0 = midi_to_hz(m)
            attack = 1.0 - np.exp(-tn / 0.015)
            body = np.zeros(nl, dtype=np.float64)
            for h_num, amp, dec in [(1, 1.0, 1.35), (2, 0.42, 1.8), (3, 0.18, 2.4), (4, 0.08, 3.2), (5, 0.035, 4.0)]:
                if f0 * h_num > 4500.0:
                    continue
                body += amp * np.sin(2 * np.pi * f0 * h_num * tn) * np.exp(-tn * dec)
            vel = 0.24 if step_idx % 4 == 0 else 0.16
            pan = 0.5 + 0.16 * math.sin(step_idx * 0.9 + bar_idx)
            sig = body * attack * vel
            left[i0 : i0 + nl] += sig * (1.0 - pan * 0.35)
            right[i0 : i0 + nl] += sig * (0.65 + pan * 0.35)

    rev_l = left.copy()
    rev_r = right.copy()
    for delay_ms, gain in [(73, 0.26), (139, 0.20), (227, 0.14), (347, 0.09)]:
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

    fade_start = max(0.0, target_duration - fade_out)
    _two_pass_loudnorm(
        raw_synth,
        out_wav,
        target_i=target_lufs,
        target_tp=-2.0,
        target_lra=11.0,
        pre_filter=(
            f"afade=t=in:st=0:d={fade_in:.3f}:curve=qsin,"
            f"afade=t=out:st={fade_start:.4f}:d={fade_out:.3f}:curve=qsin"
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
    """Mix voice_plus_fx + music_stem with amix normalize=0 + gentle -1.0 dB alimiter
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


def build_audio(episode: str, out_dir: Path) -> dict[str, Any]:
    cfg = load_episode_config(episode)
    audio_cfg = cfg["audio"]
    tr_cfg = cfg["transcript"]

    out_dir.mkdir(parents=True, exist_ok=True)
    timeline_json = out_dir / "timeline.json"
    voice_plus_fx = out_dir / "voice_plus_fx.wav"
    music_stem = out_dir / "music_stem.wav"
    mix_full = out_dir / "mix_full.wav"

    voice_files, music_file = resolve_episode_audio(cfg)
    if music_file is not None:
        print(f"[audio] Using music track: {music_file.relative_to(REPO_ROOT)}")
    else:
        print("[audio] No music track found; will synthesize nocturnal felt-piano + pad.")

    whisper_model_name = audio_cfg.get("whisper_model", "small.en")
    print(f"[whisper] Loading faster-whisper model '{whisper_model_name}' (cpu, int8)...")
    model = WhisperModel(whisper_model_name, device="cpu", compute_type="int8")

    # 1. Verify clip order
    ordered_clips = verify_and_order_voice_clips(
        model,
        voice_files,
        tr_cfg.get("part_signatures", []),
        tr_cfg.get("align_equiv", {}),
    )

    # 2. Trim (-48 dB), loudness-match (-15 LUFS), stitch with tense pause + 2.2s tail
    voice_master, part_durations = preprocess_and_stitch_voice(ordered_clips, out_dir, audio_cfg)
    total_duration = _probe_duration(voice_master)
    print(f"[audio] Stitched voice_master.wav: {total_duration:.3f}s")

    # 3. Whisper word-level alignment + canonical reconciliation + story cues
    words, raw_whisper_words = transcribe_and_reconcile(model, voice_master, total_duration, cfg)
    cues = resolve_story_cues(words, total_duration, cfg)

    # 4. Synthesize subtle tension pulse at freeze cue -> voice_plus_fx.wav (-15.0 LUFS)
    pulse_info = synthesize_and_mix_tension_pulse(voice_master, voice_plus_fx, cues, audio_cfg)

    # 5. Prepare music stem (-22.5 LUFS)
    if music_file is not None:
        prepare_uploaded_music_stem(music_file, total_duration, music_stem, audio_cfg)
        music_source_desc = str(music_file.relative_to(REPO_ROOT))
    else:
        synthesize_felt_piano_fallback(total_duration, music_stem, audio_cfg)
        music_source_desc = "synthesized:felt_piano_d_minor_68bpm"

    # 6. Mix voice_plus_fx + music_stem (normalize=0 + -1.0 dB alimiter) & enforce gate
    volumedetect = mix_full_and_verify(voice_master, voice_plus_fx, music_stem, mix_full, total_duration)

    payload: dict[str, Any] = {
        "episode_id": cfg["episode_id"],
        "series_title": cfg["series_title"],
        "episode_number": cfg["episode_number"],
        "episode_total": cfg["episode_total"],
        "episode_title": cfg["episode_title"],
        "badge_label": cfg["badge_label"],
        "headline": cfg["headline"],
        "voice_clips": [str(p.relative_to(REPO_ROOT)) for p in ordered_clips],
        "music_source": music_source_desc,
        "whisper_model": whisper_model_name,
        "part_durations": [round(d, 3) for d in part_durations],
        "part_pauses_sec": audio_cfg.get("part_pauses_sec", []),
        "outro_tail_sec": audio_cfg.get("outro_tail_sec", 2.2),
        "total_duration": round(total_duration, 3),
        "tension_pulse": pulse_info,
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
    parser = argparse.ArgumentParser(description="Build Five Seats episode audio masters & Whisper timeline.")
    parser.add_argument("--episode", type=str, default="part1", help="Episode ID or JSON config path")
    parser.add_argument("--out-dir", type=Path, default=None, help="Output build directory")
    args = parser.parse_args()
    out_dir = args.out_dir or (SCRIPT_DIR / "_build" / args.episode)
    build_audio(args.episode, out_dir)


if __name__ == "__main__":
    main()
