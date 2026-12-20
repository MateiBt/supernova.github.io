#!/usr/bin/env python3
"""End-to-end 9:16 vertical Instagram Reel renderer for
'The Escape Portal Trap' (The POTD War — Cosmological Event Horizon).

Pipeline:
  1. Builds stitched real-voice master + subtle 58->34 Hz sub-pulse + audible music stem,
     faster-whisper canonical word timeline (timeline.json), and enforces the mandatory
     volumedetect loudness gate via build_audio.py.
  2. Generates calm, cinema-style phrase-level .ass subtitles (4-7 words per line,
     max 2 lines, Inter SemiBold, warm off-white #F5F7FA, soft subtle drop shadow,
     MarginV=360, 100ms fade-in/out) highlighting ONLY 'speed of light',
     'distance of four', 'forever', 'is three', 'The POTD War', and 'limit is three?'
     in pale cyan (#8BE9FF) or starlight gold (#FFE29A).
  3. Exports dedicated 1080x1920 cover PNG (exports/reels/potd_war_cover.png) centered
     inside the middle 1080x1350 (4:5) profile grid safe zone.
  4. Renders 1080x1920 2D Canvas frames deterministically at 30 FPS across parallel
     headless Playwright Chromium workers (--disable-dev-shm-usage, worker recycling
     every 150 frames, --resume support).
  5. Compiles BOTH finished MP4 deliverables from a single H.264 video encode:
       * exports/reels/potd_war_full.mp4      (Voice + Audible Music + Sub-Pulse, CRF 19)
       * exports/reels/potd_war_ig_music.mp4  (Voice + Sub-Pulse ONLY, video stream-copied)
  6. Cleans up temporary PNG frames and intermediate build artifacts.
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
DEFAULT_FULL_MP4 = REPO_ROOT / "exports" / "reels" / "potd_war_full.mp4"
DEFAULT_IG_MP4 = REPO_ROOT / "exports" / "reels" / "potd_war_ig_music.mp4"
DEFAULT_COVER_PNG = REPO_ROOT / "exports" / "reels" / "potd_war_cover.png"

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
CINEMA_PHRASES: list[tuple[list[str], list[str], list[str]]] = [
    (["imagine", "waking"], ["universe"], ["Imagine waking up trapped", "in an empty universe,"]),
    (["and", "the", "only"], ["out"], ["and the only way out"]),
    (["is", "a", "glowing"], ["you"], ["is a glowing white portal", "right in front of you."]),
    (["to", "make", "it"], ["fair"], ["To make it fair,"]),
    (["youre", "given"], ["light"], ["you're given a ship that flies", "at the exact speed of light."]),
    (["so", "youd", "think"], ["free"], ["So you'd think you're already free."]),
    (["except", "the", "universe"], ["empty"], ["Except the universe isn't actually empty."]),
    (["its", "filled"], ["fluid"], ["It's filled with an invisible fluid"]),
    (["that", "forces"], ["stretch"], ["that forces space itself to stretch"]),
    (["faster", "and", "faster"], ["second"], ["faster and faster every second."]),
    (["the", "portal", "starts"], ["four"], ["The portal starts", "at a distance of four."]),
    (["you", "floor"], ["light"], ["You floor the engine", "at the speed of light,"]),
    (["and", "you", "fly"], ["forever"], ["and you fly forever,"]),
    (["until", "the", "literal"], ["time"], ["until the literal end of time."]),
    (["and", "when", "you"], ["math"], ["And when you solve the math,"]),
    (["the", "farthest", "light"], ["three"], ["the farthest light", "can ever reach is three."]),
    (["they", "never", "locked"], ["door"], ["They never locked the door."]),
    (["they", "just", "let"], ["forever"], ["They just let empty space", "push it past your horizon forever."]),
    (["that", "was", "a"], ["exam"], ["That was a real problem", "from our final exam,"]),
    (["the", "potd", "war"], ["war"], ["The POTD War."]),
    (["could", "you", "prove"], ["three"], ["Could you prove why", "the limit is three?"]),
]

# Single-pass regex highlighting ONLY the 6 approved cinema terms without nesting
HIGHLIGHT_REGEX = re.compile(
    r"(limit is three\?|The POTD War|speed of light|distance of four|forever|is three)"
)
HIGHLIGHT_COLORS: dict[str, str] = {
    "speed of light": ASS_CYAN,
    "distance of four": ASS_CYAN,
    "forever": ASS_CYAN,
    "is three": ASS_GOLD,
    "The POTD War": ASS_GOLD,
    "limit is three?": ASS_GOLD,
}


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
    """Highlight ONLY the 6 approved cinema phrases in starlight gold or pale cyan."""
    escaped = _escape_ass(line)
    return HIGHLIGHT_REGEX.sub(
        lambda m: f"{HIGHLIGHT_COLORS[m.group(1)]}{m.group(1)}{ASS_BASE}",
        escaped,
    )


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
    """Build quiet cinema-style phrase-level .ass subtitles (Inter SemiBold, MarginV=360, 100ms fade)."""
    header = """[Script Info]
Title: The Escape Portal Trap — The POTD War
ScriptType: v4.00+
WrapStyle: 2
ScaledBorderAndShadow: yes
PlayResX: 1080
PlayResY: 1920

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Cinema,Inter SemiBold,44,&H00FAF7F5,&H009AE2FF,&HB0040610,&H6403050C,0,0,0,0,100,100,0.4,0,1,0.8,2.6,2,84,84,360,1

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

    final_hold_start = float(cues.get("cue_final_hold", float(cues["total_duration"]) - 1.8))
    events: list[str] = []
    for idx, (st, en, lines) in enumerate(resolved):
        next_st = resolved[idx + 1][0] if idx + 1 < len(resolved) else final_hold_start + 0.25
        cue_st = max(0.0, st - 0.04)
        cue_en = min(en + 0.22, next_st - 0.05)
        cue_en = max(cue_en, cue_st + 0.35)

        styled_lines = [_apply_selective_highlights(ln) for ln in lines]
        body = r"\N".join(styled_lines)
        fx = r"{\fad(100,100)\blur0.7}"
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


def render_cover_image(scene_url: str, out_cover_png: Path) -> None:
    """Render dedicated 1080x1920 cover PNG centered in the 4:5 profile safe zone."""
    from playwright.sync_api import sync_playwright

    out_cover_png.parent.mkdir(parents=True, exist_ok=True)
    errors: list[str] = []
    cover_url = f"{scene_url}&mode=cover"

    with sync_playwright() as p:
        browser = p.chromium.launch(
            headless=True,
            args=["--disable-dev-shm-usage", "--no-sandbox"],
        )
        page = browser.new_page(viewport={"width": WIDTH, "height": HEIGHT}, device_scale_factor=1)
        page.on("pageerror", lambda err: errors.append(f"pageerror: {err}"))
        page.on(
            "console",
            lambda msg: errors.append(f"console.{msg.type}: {msg.text}") if msg.type == "error" else None,
        )
        page.goto(cover_url, wait_until="load", timeout=30_000)
        page.wait_for_function("() => window.__SCENE_READY__ === true", timeout=20_000)
        b64 = page.evaluate(
            """() => {
                window.renderCover();
                return document.getElementById('stage').toDataURL('image/png').split(',')[1];
            }"""
        )
        browser.close()

    if errors:
        raise RuntimeError("Console errors during cover render:\n" + "\n".join(errors))

    out_cover_png.write_bytes(base64.b64decode(b64))
    print(f"[cover] Rendered 1080x1920 cover PNG -> {out_cover_png} ({out_cover_png.stat().st_size / 1024:.1f} KB)")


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
    print(f"[ffmpeg] Compiling {out_full_mp4.name} (1080x1920 H.264 CRF 19 + Voice, Music & Sub-Pulse)...")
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
    print(f"[ffmpeg] Muxing {out_ig_mp4.name} (stream-copied video + Voice & Sub-Pulse ONLY)...")
    p2 = subprocess.run(cmd_ig, capture_output=True, text=True)
    if p2.returncode != 0:
        print(p2.stderr, file=sys.stderr)
        raise RuntimeError(f"ffmpeg IG mux failed (rc={p2.returncode})")
    print(f"[ffmpeg] Compiled {out_ig_mp4} ({out_ig_mp4.stat().st_size / (1024 * 1024):.2f} MB)")


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Render 'The Escape Portal Trap' (POTD War) 9:16 Instagram Reels (full + IG-music + cover)."
    )
    parser.add_argument("--out-full", type=Path, default=DEFAULT_FULL_MP4, help="Full mix output MP4 path")
    parser.add_argument("--out-ig", type=Path, default=DEFAULT_IG_MP4, help="IG voice+pulse output MP4 path")
    parser.add_argument("--out-cover", type=Path, default=DEFAULT_COVER_PNG, help="Dedicated 1080x1920 cover PNG path")
    parser.add_argument("--workers", type=int, default=4, help="Parallel Playwright Chromium workers")
    parser.add_argument("--format", choices=["png", "jpg"], default="png", help="Intermediate frame format")
    parser.add_argument("--skip-audio", action="store_true", help="Reuse existing _build/timeline.json & audio")
    parser.add_argument("--resume", action="store_true", help="Skip already-rendered non-empty frames")
    parser.add_argument("--keep-temp", action="store_true", help="Keep temporary frames and _build artifacts")
    parser.add_argument("--cover-only", action="store_true", help="Render only the cover PNG")
    parser.add_argument(
        "--preview-times",
        type=str,
        default="",
        help="Optional comma-separated seconds to render diagnostic PNG previews (+ cover) only",
    )
    args = parser.parse_args()

    work_dir = SCRIPT_DIR / "_build"
    frames_dir = work_dir / "frames"
    timeline_json = work_dir / "timeline.json"
    mix_full_wav = work_dir / "mix_full.wav"
    mix_ig_wav = work_dir / "mix_ig_music.wav"
    ass_path = work_dir / "captions.ass"

    httpd, port = start_static_server(SCRIPT_DIR)
    scene_url = f"http://127.0.0.1:{port}/scene.html?render=1"

    try:
        if args.cover_only:
            render_cover_image(scene_url, args.out_cover)
            return

        # Step 1: Real-voice stitching, Whisper alignment, sub-pulse, music mix & loudness gate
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

        # Step 3: Dedicated 1080x1920 cover PNG
        render_cover_image(scene_url, args.out_cover)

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
