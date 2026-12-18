#!/usr/bin/env python3
"""End-to-end 9:16 vertical Instagram Reel renderer for 'The Astronomy Girl'.

Pipeline:
  1. Builds stitched real Fish Audio voice + existing custom_music.mp3 masters,
     faster-whisper word-level canonical timeline (timeline.json), and enforces
     the mandatory volumedetect loudness verification gate via build_audio.py.
  2. Generates bold centered word-by-word Montserrat Black kinetic .ass captions
     (MarginV=420, thick black stroke, #35E6FF cyan / #FFCF5C gold / #FFC1CC rose
     highlights) synced to the reconciled Whisper timestamps.
  3. Renders 1080x1920 frames deterministically at 30 FPS across parallel
     headless Playwright Chromium workers (--disable-dev-shm-usage, worker
     recycling every 150 frames, --resume support).
  4. Compiles BOTH finished MP4 deliverables from a single H.264 video encode:
       * exports/reels/astronomy_girl_full.mp4      (Voice + Audible Music)
       * exports/reels/astronomy_girl_ig_music.mp4  (Voice ONLY, video stream-copied)
  5. Cleans up temporary PNG frames and intermediate build artifacts.
"""

from __future__ import annotations

import argparse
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
DEFAULT_FULL_MP4 = REPO_ROOT / "exports" / "reels" / "astronomy_girl_full.mp4"
DEFAULT_IG_MP4 = REPO_ROOT / "exports" / "reels" / "astronomy_girl_ig_music.mp4"

FPS = 30
WIDTH = 1080
HEIGHT = 1920

# ASS BGR color tags (&HBBGGRR&):
#   #35E6FF cyan  -> &HFFE635&
#   #FFCF5C gold  -> &H5CCFFF&
#   #FFC1CC rose  -> &HCCC1FF&
#   #FFFFFF white -> &HFFFFFF&
ASS_CYAN = r"{\c&HFFE635&}"
ASS_GOLD = r"{\c&H5CCFFF&}"
ASS_ROSE = r"{\c&HCCC1FF&}"
ASS_WHITE = r"{\c&HFFFFFF&}"

# Multi-word hero phrases kept together for punchy reel captions
HERO_PHRASES: list[tuple[list[str], str, str]] = [
    (["prettiest", "girl"], "PRETTIEST GIRL", ASS_ROSE),
    (["seven", "days"], "SEVEN DAYS", ASS_GOLD),
    (["supernova", "guide"], "SUPERNOVA GUIDE", ASS_CYAN),
    (["free", "site"], "FREE SITE", ASS_CYAN),
    (["six", "constellations"], "SIX CONSTELLATIONS", ASS_CYAN),
    (["orions", "shoulder"], "ORION'S SHOULDER", ASS_GOLD),
    (["bus", "home"], "BUS HOME", ASS_ROSE),
]

# Single-word hero highlights (normalized token -> (display_text, color_tag))
HERO_SINGLE_WORDS: dict[str, tuple[str, str]] = {
    "jupiter": ("JUPITER", ASS_GOLD),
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


def _format_word(raw: str) -> str:
    return raw.upper()


def _match_hero_phrase(words: list[dict[str, Any]], idx: int) -> tuple[int, str, str] | None:
    for pattern, display_text, color_tag in HERO_PHRASES:
        plen = len(pattern)
        if idx + plen > len(words):
            continue
        ok = True
        for k in range(plen):
            if _norm(words[idx + k]["text"]) != pattern[k]:
                ok = False
                break
        if ok:
            return plen, display_text, color_tag
    return None


def build_ass_subtitles(
    words: list[dict[str, Any]],
    cues: dict[str, Any],
    ass_path: Path,
) -> None:
    """Build bold centered word-by-word Montserrat Black kinetic .ass captions (MarginV=420)."""
    header = """[Script Info]
Title: Supernova Guide - The Astronomy Girl
ScriptType: v4.00+
WrapStyle: 2
ScaledBorderAndShadow: yes
PlayResX: 1080
PlayResY: 1920

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Kinetic,Montserrat Black,80,&H00FFFFFF,&H00FFE635,&H00000000,&H9A000000,-1,0,0,0,100,100,1.5,0,1,9,3,2,64,64,420,1
Style: Hero,Montserrat Black,84,&H00FFE635,&H00FFFFFF,&H00000000,&HA8000000,-1,0,0,0,100,100,1.8,0,1,10,4,2,56,56,420,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
    events: list[str] = []
    n = len(words)
    end_card_start = float(cues["cue_end_card"])
    total_dur = float(cues["total_duration"])

    i = 0
    while i < n:
        w = words[i]

        # 1. Multi-word hero phrases
        hero_match = _match_hero_phrase(words, i)
        if hero_match is not None:
            plen, disp_txt, color_tag = hero_match
            st = float(words[i]["start"])
            last_end = float(words[i + plen - 1]["end"])
            nxt_st = float(words[i + plen]["start"]) if i + plen < n else end_card_start
            en = min(last_end + 0.14, nxt_st)
            en = max(en, st + 0.12)
            anim = r"{\fscx118\fscy118\t(0,110,\fscx100\fscy100)}"
            events.append(
                f"Dialogue: 0,{_fmt_ass_time(st)},{_fmt_ass_time(en)},Hero,,0,0,0,,{anim}{color_tag}{_escape_ass(disp_txt)}"
            )
            i += plen
            continue

        # 2. Single-word hero highlights (JUPITER)
        ntok = _norm(w["text"])
        if ntok in HERO_SINGLE_WORDS:
            disp_txt, color_tag = HERO_SINGLE_WORDS[ntok]
            st = float(w["start"])
            nxt_st = float(words[i + 1]["start"]) if i + 1 < n else end_card_start
            en = min(float(w["end"]) + 0.14, nxt_st)
            en = max(en, st + 0.12)
            anim = r"{\fscx120\fscy120\t(0,100,\fscx100\fscy100)}"
            events.append(
                f"Dialogue: 0,{_fmt_ass_time(st)},{_fmt_ass_time(en)},Hero,,0,0,0,,{anim}{color_tag}{_escape_ass(disp_txt)}"
            )
            i += 1
            continue

        # 3. Crisp word-by-word (1-2 short words max) kinetic captions
        chunk = [w]
        i += 1
        if (
            len(_norm(chunk[0]["text"])) <= 3
            and i < n
            and _match_hero_phrase(words, i) is None
            and _norm(words[i]["text"]) not in HERO_SINGLE_WORDS
            and (float(words[i]["start"]) - float(chunk[0]["end"])) < 0.12
            and len(chunk[0]["text"]) + len(words[i]["text"]) + 1 <= 15
        ):
            chunk.append(words[i])
            i += 1

        st = float(chunk[0]["start"])
        last_end = float(chunk[-1]["end"])
        nxt_st = float(words[i]["start"]) if i < n else end_card_start
        en = min(last_end + 0.10, nxt_st)
        en = max(en, st + 0.08)

        rendered = " ".join(_escape_ass(_format_word(x["text"])) for x in chunk)
        anim = r"{\fscx112\fscy112\t(0,85,\fscx100\fscy100)}"
        events.append(
            f"Dialogue: 0,{_fmt_ass_time(st)},{_fmt_ass_time(en)},Kinetic,,0,0,0,,{anim}{ASS_WHITE}{rendered}"
        )

    # Final cyan brand URL highlight on the end card outro
    if total_dur - end_card_start >= 0.25:
        cta_st = end_card_start + 0.04
        cta_en = max(cta_st + 0.25, total_dur - 0.04)
        anim = r"{\fs70\fscx112\fscy112\t(0,120,\fscx100\fscy100)}"
        events.append(
            f"Dialogue: 0,{_fmt_ass_time(cta_st)},{_fmt_ass_time(cta_en)},Hero,,0,0,0,,{anim}{ASS_CYAN}supernovaguide.com"
        )

    ass_path.write_text(header + "\n".join(events) + "\n", encoding="utf-8")
    print(f"[captions] Generated {len(events)} word-by-word kinetic ASS cues -> {ass_path}")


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
    """Playwright worker: renders assigned frame indices deterministically with periodic browser recycle."""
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
                    "--use-gl=angle",
                    "--use-angle=swiftshader",
                    "--enable-webgl",
                    "--ignore-gpu-blocklist",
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
                page.evaluate("([t, tl]) => window.renderFrame(t, tl)", [t_sec, timeline])
                out_path = out_dir / f"frame_{frame_num:05d}.{img_ext}"
                if img_ext == "jpg":
                    page.screenshot(path=str(out_path), type="jpeg", quality=95)
                else:
                    page.screenshot(path=str(out_path), type="png")
                rendered += 1

                if rendered % 100 == 0 or rendered == len(frame_indices):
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
    """Single H.264 encode (CRF 20, yuv420p, +faststart, aac 192k) + video stream-copy mux for IG version."""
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
        "20",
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
    print(f"[ffmpeg] Compiling {out_full_mp4.name} (1080x1920 H.264 + Voice & Audible Music)...")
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
    parser = argparse.ArgumentParser(description="Render 'The Astronomy Girl' 9:16 Instagram Reels (full + IG-music).")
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

    # Step 1: Real-voice stitching, Whisper alignment, audible music mixing & loudness gate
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

    # Step 2: Word-by-word kinetic ASS captions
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

        # Step 4: Dual MP4 compile (single H.264 encode + video stream-copy mux)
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
