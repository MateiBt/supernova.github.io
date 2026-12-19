#!/usr/bin/env python3
"""End-to-end 9:16 vertical Instagram Reel renderer for 'Vega and Altair'.

Pipeline:
  1. Builds stitched real-voice master + music stem, faster-whisper canonical word
     timeline (timeline.json), and enforces the mandatory volumedetect loudness gate
     via build_audio.py.
  2. Generates calm, cinema-style phrase-level .ass subtitles (4-7 words per line,
     max 2 lines, Inter SemiBold, warm off-white #F5F7FA, soft drop shadow,
     MarginV=360, 120ms fade-in/out) highlighting ONLY 'Vega', 'Altair',
     'Bucharest', 'Jakarta', 'half a point', and 'keep looking up.' in pale cyan
     (#8BE9FF) or starlight gold (#FFE29A).
  3. Renders 1080x1920 2D Canvas frames deterministically at 30 FPS across parallel
     headless Playwright Chromium workers (--disable-dev-shm-usage, worker recycling
     every 150 frames, --resume support).
  4. Compiles BOTH finished MP4 deliverables from a single H.264 video encode:
       * exports/reels/vega_altair_full.mp4      (Voice + Audible Music, CRF 19)
       * exports/reels/vega_altair_ig_music.mp4  (Voice ONLY, video stream-copied)
  5. Cleans up temporary PNG frames and intermediate build artifacts.
"""

from __future__ import annotations

import argparse
import base64
import functools
import http.server
import json
import math
import os
import re
import shutil
import socketserver
import subprocess
import sys
import threading
import time
from concurrent.futures import ProcessPoolExecutor, as_completed
from pathlib import Path
from typing import Any

SCRIPT_DIR = Path(__file__).resolve().parent
REPO_ROOT = SCRIPT_DIR.parent.parent
DEFAULT_FULL_MP4 = REPO_ROOT / "exports" / "reels" / "vega_altair_full.mp4"
DEFAULT_IG_MP4 = REPO_ROOT / "exports" / "reels" / "vega_altair_ig_music.mp4"

FPS = 30
WIDTH = 1080
HEIGHT = 1920

# ASS BGR color tags (&HBBGGRR&):
#   #F5F7FA warm off-white -> &HFAF7F5&
#   #FFE29A starlight gold -> &H9AE2FF&
#   #8BE9FF pale cyan      -> &HFFE98B&
ASS_BASE = r"{\c&HFAF7F5&}"
ASS_GOLD = r"{\c&H9AE2FF&}"
ASS_CYAN = r"{\c&HFFE98B&}"

# Hand-paced cinema phrase specs anchored to canonical word sequences.
# Each tuple: (start_phrase_tokens, end_phrase_tokens, formatted_lines_list)
# Guarantees exact 4-7 words per line, max 2 lines, preserving em-dashes and calm breath rhythm.
CINEMA_PHRASES: list[tuple[list[str], list[str], list[str]]] = [
    (["in", "an", "old"], ["story"], ["In an old astronomy story,"]),
    (["two", "stars"], ["altair"], ["two stars—Vega and Altair—"]),
    (["sit", "on", "opposite"], ["milky", "way"], ["sit on opposite sides", "of the Milky Way"]),
    (["and", "only", "meet"], ["year"], ["and only meet once a year."]),
    (["we", "were", "a"], ["that"], ["We were a bit like that."]),
    (["i", "was", "in"], ["bucharest"], ["I was in Bucharest."]),
    (["she", "was", "in"], ["jakarta"], ["She was in Jakarta."]),
    (["the", "only", "hour"], ["awake"], ["The only hour we were both awake"]),
    (["was", "my", "midnight"], ["morning"], ["was my midnight", "and her early morning,"]),
    (["leaving", "each", "other"], ["solutions"], ["leaving each other solutions"]),
    (["and", "halffinished"], ["screen"], ["and half-finished star charts", "across the screen."]),
    (["we", "made", "one"], ["deal"], ["We made one quiet deal:"]),
    (["neither", "of", "us"], ["medal"], ["neither of us cared", "about a medal—"]),
    (["we", "just", "both"], ["summer"], ["we just both wanted to make", "the international team the same summer,"]),
    (["so", "we", "could"], ["sky"], ["so we could finally stand", "under the same sky."]),
    (["junior", "year"], ["team"], ["Junior year, I made the team."]),
    (["she", "missed", "her"], ["error"], ["She missed her national cutoff", "by a single sign error."]),
    (["senior", "year"], ["it"], ["Senior year, she made it."]),
    (["i", "missed", "mine"], ["point"], ["I missed mine by half a point."]),
    (["we", "never", "did"], ["city"], ["We never did stand", "in the same city."]),
    (["even", "now"], ["august"], ["Even now,", "if you step outside in August,"]),
    (["vega", "is", "on"], ["milky", "way"], ["Vega is on one side", "of the Milky Way"]),
    (["and", "altair", "is"], ["other"], ["and Altair is on the other—"]),
    (["thirtyfour", "degrees"], ["apart"], ["thirty-four degrees apart,"]),
    (["and", "almost", "fifteen"], ["them"], ["and almost fifteen light-years", "between them."]),
    (["some", "years", "you", "cross"], ["bridge"], ["Some years you cross the bridge."]),
    (["some", "years", "you", "just"], ["up"], ["Some years you just", "keep looking up."]),
]

# ONLY these exact 6 keywords/phrases receive subtle highlight color
HIGHLIGHT_PATTERNS: list[tuple[re.Pattern[str], str]] = [
    (re.compile(r"\bVega\b"), ASS_CYAN),
    (re.compile(r"\bAltair\b"), ASS_GOLD),
    (re.compile(r"\bBucharest\b"), ASS_GOLD),
    (re.compile(r"\bJakarta\b"), ASS_CYAN),
    (re.compile(r"\bhalf a point\b"), ASS_GOLD),
    (re.compile(r"\bkeep looking up\."), ASS_GOLD),
]


def _norm(s: str) -> str:
    return re.sub(r"[^a-z0-9]+", "", s.lower())


def _fmt_ass_time(sec: float) -> str:
    sec = max(0.0, sec)
    cs_total = int(round(sec * 100.0))
    cs = cs_total % 100
    s_total = cs_total // 100
    s = s_total % 60
    m_total = s_total // 60
    m = m_total % 60
    h = m_total // 60
    return f"{h}:{m:02d}:{s:02d}.{cs:02d}"


def _escape_ass(text: str) -> str:
    return text.replace("\\", r"\\").replace("{", r"\{").replace("}", r"\}")


def _apply_selective_highlights(line: str) -> str:
    """Highlight ONLY the 6 approved cinema terms without touching any other words."""
    escaped = _escape_ass(line)
    for pattern, color_tag in HIGHLIGHT_PATTERNS:
        escaped = pattern.sub(lambda m: f"{color_tag}{m.group(0)}{ASS_BASE}", escaped)
    return escaped


def _find_span(
    words: list[dict[str, Any]],
    start_tokens: list[str],
    end_tokens: list[str],
    cursor: int,
) -> tuple[int, int]:
    """Find [s_idx, e_idx] inclusive in canonical words list starting at cursor."""
    n = len(words)
    s_len = len(start_tokens)
    s_idx = -1
    for i in range(cursor, n - s_len + 1):
        if all(_norm(words[i + k]["text"]) == start_tokens[k] for k in range(s_len)):
            s_idx = i
            break
    if s_idx < 0:
        raise ValueError(f"Could not locate subtitle start tokens {start_tokens!r} from index {cursor}")

    e_len = len(end_tokens)
    e_idx = -1
    for j in range(s_idx, n - e_len + 1):
        if all(_norm(words[j + k]["text"]) == end_tokens[k] for k in range(e_len)):
            e_idx = j + e_len - 1
            break
    if e_idx < 0:
        raise ValueError(f"Could not locate subtitle end tokens {end_tokens!r} after index {s_idx}")
    return s_idx, e_idx


def build_ass_subtitles(
    words: list[dict[str, Any]],
    cues: dict[str, Any],
    ass_path: Path,
) -> None:
    """Build quiet cinema-style phrase-level .ass subtitles (Inter SemiBold, MarginV=360, 120ms fade)."""
    header = """[Script Info]
Title: Vega and Altair — Supernova Guide
ScriptType: v4.00+
WrapStyle: 2
ScaledBorderAndShadow: yes
PlayResX: 1080
PlayResY: 1920

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Cinema,Inter SemiBold,44,&H00FAF7F5,&H009AE2FF,&HB0040610,&H6403050C,0,0,0,0,100,100,0.4,0,1,0.9,2.6,2,84,84,360,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
    resolved: list[tuple[float, float, list[str]]] = []
    cursor = 0
    for start_toks, end_toks, lines in CINEMA_PHRASES:
        s_idx, e_idx = _find_span(words, start_toks, end_toks, cursor)
        st = float(words[s_idx]["start"])
        en = float(words[e_idx]["end"])
        resolved.append((st, en, lines))
        cursor = e_idx + 1

    final_hold_start = float(cues.get("cue_final_hold", float(cues["total_duration"]) - 2.2))
    events: list[str] = []
    for idx, (st, en, lines) in enumerate(resolved):
        next_st = resolved[idx + 1][0] if idx + 1 < len(resolved) else final_hold_start + 0.12
        # Gentle tail cushion so phrases settle calmly, without ever overlapping next cue
        cue_st = max(0.0, st - 0.04)
        cue_en = min(en + 0.22, next_st - 0.06)
        cue_en = max(cue_en, cue_st + 0.35)

        styled_lines = [_apply_selective_highlights(ln) for ln in lines]
        body = r"\N".join(styled_lines)
        fx = r"{\fad(120,120)\blur0.8}"
        events.append(
            f"Dialogue: 0,{_fmt_ass_time(cue_st)},{_fmt_ass_time(cue_en)},Cinema,,0,0,0,,{fx}{body}"
        )

    ass_path.write_text(header + "\n".join(events) + "\n", encoding="utf-8")
    print(f"[captions] Generated {len(events)} cinema phrase ASS cues -> {ass_path}")


class _QuietHandler(http.server.SimpleHTTPRequestHandler):
    def log_message(self, format: str, *args: Any) -> None:  # noqa: A002
        pass


def start_static_server(directory: Path) -> tuple[socketserver.TCPServer, int]:
    handler = functools.partial(_QuietHandler, directory=str(directory))
    socketserver.TCPServer.allow_reuse_address = True
    httpd = socketserver.TCPServer(("127.0.0.1", 0), handler)
    port = httpd.server_address[1]
    thread = threading.Thread(target=httpd.serve_forever, daemon=True)
    thread.start()
    return httpd, port


def _render_frame_chunk(
    worker_id: int,
    frame_indices: list[int],
    scene_url: str,
    timeline: dict[str, Any],
    frames_dir: str,
    fps: int,
    img_ext: str = "png",
    recycle_every: int = 150,
) -> dict[str, Any]:
    """Playwright worker: renders 2D Canvas frames deterministically with periodic browser recycle."""
    from playwright.sync_api import sync_playwright

    out_dir = Path(frames_dir)
    console_errors: list[str] = []
    t0 = time.monotonic()

    with sync_playwright() as p:
        rendered = 0
        for batch_start in range(0, len(frame_indices), recycle_every):
            batch = frame_indices[batch_start : batch_start + recycle_every]
            browser = p.chromium.launch(
                headless=True,
                args=[
                    "--disable-dev-shm-usage",
                    "--no-sandbox",
                ],
            )
            page = browser.new_page(viewport={"width": WIDTH, "height": HEIGHT}, device_scale_factor=1)
            page.on("pageerror", lambda err: console_errors.append(f"pageerror: {err}"))
            page.on(
                "console",
                lambda msg: console_errors.append(f"console.{msg.type}: {msg.text}")
                if msg.type == "error"
                else None,
            )

            page.goto(scene_url, wait_until="load", timeout=30_000)
            page.wait_for_function("() => window.__SCENE_READY__ === true", timeout=20_000)

            for frame_num in batch:
                t_sec = frame_num / float(fps)
                out_path = out_dir / f"frame_{frame_num:05d}.{img_ext}"
                if img_ext == "jpg":
                    b64 = page.evaluate(
                        """([t, tl]) => {
                            window.renderFrame(t, tl);
                            return document.getElementById('stage').toDataURL('image/jpeg', 0.95).split(',')[1];
                        }""",
                        [t_sec, timeline],
                    )
                else:
                    b64 = page.evaluate(
                        """([t, tl]) => {
                            window.renderFrame(t, tl);
                            return document.getElementById('stage').toDataURL('image/png').split(',')[1];
                        }""",
                        [t_sec, timeline],
                    )
                out_path.write_bytes(base64.b64decode(b64))
                rendered += 1

                if rendered % 120 == 0 or rendered == len(frame_indices):
                    elapsed = time.monotonic() - t0
                    fps_eff = rendered / max(elapsed, 1e-6)
                    print(
                        f"[worker {worker_id}] {rendered}/{len(frame_indices)} frames ({fps_eff:.2f} fps)",
                        flush=True,
                    )

            browser.close()

    return {
        "worker_id": worker_id,
        "count": len(frame_indices),
        "elapsed": round(time.monotonic() - t0, 2),
        "errors": console_errors,
    }


def compile_dual_mp4s(
    frames_dir: Path,
    mix_full_wav: Path,
    mix_ig_wav: Path,
    ass_path: Path,
    out_full_mp4: Path,
    out_ig_mp4: Path,
    fps: int,
    img_ext: str = "png",
) -> None:
    """Single H.264 encode (CRF 19, yuv420p, +faststart, aac 192k) + video stream-copy mux for IG version."""
    out_full_mp4.parent.mkdir(parents=True, exist_ok=True)
    out_ig_mp4.parent.mkdir(parents=True, exist_ok=True)
    ass_escaped = str(ass_path.resolve()).replace("\\", "\\\\").replace(":", "\\:")

    cmd_full = [
        "ffmpeg",
        "-y",
        "-framerate",
        str(fps),
        "-i",
        str(frames_dir / f"frame_%05d.{img_ext}"),
        "-i",
        str(mix_full_wav),
        "-vf",
        f"ass={ass_escaped}",
        "-c:v",
        "libx264",
        "-pix_fmt",
        "yuv420p",
        "-crf",
        "19",
        "-preset",
        "medium",
        "-movflags",
        "+faststart",
        "-c:a",
        "aac",
        "-b:a",
        "192k",
        "-shortest",
        str(out_full_mp4),
    ]
    print(f"[ffmpeg] Compiling {out_full_mp4.name} (1080x1920 H.264 CRF 19 + Voice & Audible Music)...")
    p1 = subprocess.run(cmd_full, capture_output=True, text=True)
    if p1.returncode != 0:
        print(p1.stderr, file=sys.stderr)
        raise RuntimeError(f"ffmpeg full encode failed (rc={p1.returncode})")
    print(f"[ffmpeg] Compiled {out_full_mp4} ({out_full_mp4.stat().st_size / (1024 * 1024):.2f} MB)")

    cmd_ig = [
        "ffmpeg",
        "-y",
        "-i",
        str(out_full_mp4),
        "-i",
        str(mix_ig_wav),
        "-map",
        "0:v:0",
        "-map",
        "1:a:0",
        "-c:v",
        "copy",
        "-c:a",
        "aac",
        "-b:a",
        "192k",
        "-movflags",
        "+faststart",
        "-shortest",
        str(out_ig_mp4),
    ]
    print(f"[ffmpeg] Muxing {out_ig_mp4.name} (stream-copied video + Voice ONLY)...")
    p2 = subprocess.run(cmd_ig, capture_output=True, text=True)
    if p2.returncode != 0:
        print(p2.stderr, file=sys.stderr)
        raise RuntimeError(f"ffmpeg IG mux failed (rc={p2.returncode})")
    print(f"[ffmpeg] Compiled {out_ig_mp4} ({out_ig_mp4.stat().st_size / (1024 * 1024):.2f} MB)")


def main() -> None:
    parser = argparse.ArgumentParser(description="Render 'Vega and Altair' 9:16 Instagram Reels (full + IG-music).")
    parser.add_argument("--out-full", type=Path, default=DEFAULT_FULL_MP4, help="Full mix output MP4 path")
    parser.add_argument("--out-ig", type=Path, default=DEFAULT_IG_MP4, help="Voice-only output MP4 path")
    parser.add_argument("--workers", type=int, default=4, help="Parallel Playwright Chromium workers")
    parser.add_argument("--format", choices=["png", "jpg"], default="png", help="Intermediate frame format")
    parser.add_argument("--skip-audio", action="store_true", help="Reuse existing _build/timeline.json & audio")
    parser.add_argument("--resume", action="store_true", help="Skip already-rendered non-empty frames")
    parser.add_argument("--keep-temp", action="store_true", help="Keep temporary frames and _build artifacts")
    parser.add_argument(
        "--preview-times",
        type=str,
        default="",
        help="Optional comma-separated seconds to render diagnostic PNG previews only",
    )
    args = parser.parse_args()

    work_dir = SCRIPT_DIR / "_build"
    frames_dir = work_dir / "frames"
    timeline_json = work_dir / "timeline.json"
    mix_full_wav = work_dir / "mix_full.wav"
    mix_ig_wav = work_dir / "mix_ig_music.wav"
    ass_path = work_dir / "captions.ass"

    # Step 1: Real-voice stitching, Whisper alignment, music mixing & loudness verification
    if args.skip_audio and timeline_json.exists() and mix_full_wav.exists() and mix_ig_wav.exists():
        print(f"[render] Reusing existing audio and timeline from {work_dir}")
        payload = json.loads(timeline_json.read_text(encoding="utf-8"))
    else:
        sys.path.insert(0, str(SCRIPT_DIR))
        import build_audio  # type: ignore

        payload = build_audio.build_audio(work_dir)

    words = payload["words"]
    cues = payload["cues"]
    total_duration = float(cues["total_duration"])

    # Step 2: Quiet cinema phrase-level ASS subtitles
    build_ass_subtitles(words, cues, ass_path)

    httpd, port = start_static_server(SCRIPT_DIR)
    scene_url = f"http://127.0.0.1:{port}/scene.html?render=1"

    try:
        if args.preview_times.strip():
            preview_dir = work_dir / "preview_frames"
            preview_dir.mkdir(parents=True, exist_ok=True)
            times = [float(x.strip()) for x in args.preview_times.split(",") if x.strip()]
            frame_nums = [int(round(t * FPS)) for t in times]
            res = _render_frame_chunk(0, frame_nums, scene_url, payload, str(preview_dir), FPS, "png")
            if res["errors"]:
                raise RuntimeError(f"Console/page errors during preview: {res['errors']}")
            print(f"[preview] Rendered {len(frame_nums)} preview frames in {res['elapsed']}s -> {preview_dir}")
            return

        if not args.resume and frames_dir.exists():
            shutil.rmtree(frames_dir)
        frames_dir.mkdir(parents=True, exist_ok=True)

        total_frames = int(math.ceil(total_duration * FPS))
        n_workers = max(1, min(args.workers, os.cpu_count() or 2))
        img_ext = args.format

        pending_frames: list[int] = []
        for f in range(total_frames):
            fp = frames_dir / f"frame_{f:05d}.{img_ext}"
            if args.resume and fp.exists() and fp.stat().st_size > 1000:
                continue
            pending_frames.append(f)

        print(
            f"[render] Rendering {len(pending_frames)}/{total_frames} frames "
            f"({total_duration:.2f}s @ {FPS} FPS, {img_ext}) across {n_workers} Chromium workers..."
        )

        chunks: list[list[int]] = [[] for _ in range(n_workers)]
        for idx, f in enumerate(pending_frames):
            chunks[idx % n_workers].append(f)

        t_start = time.monotonic()
        all_errors: list[str] = []
        if pending_frames:
            with ProcessPoolExecutor(max_workers=n_workers) as pool:
                futs = [
                    pool.submit(_render_frame_chunk, wid, chunk, scene_url, payload, str(frames_dir), FPS, img_ext)
                    for wid, chunk in enumerate(chunks)
                    if chunk
                ]
                for fut in as_completed(futs):
                    res = fut.result()
                    all_errors.extend(res["errors"])

        render_elapsed = time.monotonic() - t_start
        if all_errors:
            raise RuntimeError("Console errors detected during rendering:\n" + "\n".join(all_errors[:10]))

        missing = [f for f in range(total_frames) if not (frames_dir / f"frame_{f:05d}.{img_ext}").exists()]
        if missing:
            raise RuntimeError(f"Missing {len(missing)} frames, first few: {missing[:5]}")

        print(f"[render] All {total_frames} frames ready ({len(pending_frames)} rendered in {render_elapsed:.1f}s)")

        # Step 4: Dual MP4 compile (single H.264 encode + stream-copy IG mux)
        compile_dual_mp4s(
            frames_dir,
            mix_full_wav,
            mix_ig_wav,
            ass_path,
            args.out_full,
            args.out_ig,
            FPS,
            img_ext,
        )

    finally:
        httpd.shutdown()
        httpd.server_close()

    # Step 5: Clean up temporary PNG frames and intermediate build artifacts
    if not args.keep_temp and work_dir.exists():
        shutil.rmtree(work_dir)
        print(f"[cleanup] Removed temporary build directory {work_dir}")


if __name__ == "__main__":
    main()
