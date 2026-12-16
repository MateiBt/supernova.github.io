#!/usr/bin/env python3
"""End-to-end 9:16 vertical Instagram Reel renderer for Supernova Guide.

Pipeline:
  1. Synthesizes voiceover, word timestamps, cue map, and dark synth/phonk mix
     via build_audio.py.
  2. Generates exact word-synced kinetic .ass subtitles (MarginV=420, cyan/gold
     keyword highlights).
  3. Renders 1080x1920 frames deterministically at 30 FPS using parallel headless
     Playwright Chromium workers driving scene.html's window.renderFrame().
  4. Compiles frames + mixed audio + burned-in .ass captions into
     exports/reels/in_this_town_01.mp4 via ffmpeg (H.264 yuv420p CRF 20 + AAC 192k).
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
DEFAULT_OUT_MP4 = REPO_ROOT / "exports" / "reels" / "in_this_town_01.mp4"

FPS = 30
WIDTH = 1080
HEIGHT = 1920

# ASS BGR color tags:
#   #35E6FF cyan -> &HFFE635&
#   #FFCF5C gold -> &H5CCFFF&
#   #FFFFFF white -> &HFFFFFF&
ASS_CYAN = r"{\c&HFFE635&}"
ASS_GOLD = r"{\c&H5CCFFF&}"
ASS_WHITE = r"{\c&HFFFFFF&}"


def _norm(s: str) -> str:
    return re.sub(r"[^a-z0-9.]+", "", s.lower())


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


def _format_display_word(raw: str) -> str:
    low = raw.lower()
    if "supernovaguide.com" in low:
        return "supernovaguide.com"
    if low == "1v1":
        return "1v1"
    if low == "pdfs":
        return "PDFs"
    if low == "3d":
        return "3D"
    return raw.upper()


def _style_chunk_text(tokens: list[str]) -> str:
    """Apply cyan (#35E6FF) and gold (#FFCF5C) highlights to hero words/phrases."""
    disp = [_format_display_word(t) for t in tokens]
    joined_norm = " ".join(_norm(t) for t in tokens)

    # Full-line hero overrides
    if joined_norm == "except me":
        return f"{ASS_CYAN}EXCEPT ME{ASS_WHITE}"
    if joined_norm == "not me":
        return f"{ASS_CYAN}NOT ME.{ASS_WHITE}"
    if "supernovaguide.com" in joined_norm:
        return f"{ASS_CYAN}supernovaguide.com{ASS_WHITE}"
    if joined_norm == "international gold":
        return f"{ASS_GOLD}INTERNATIONAL GOLD{ASS_WHITE}"

    # Token-level styling inside normal phrases
    styled: list[str] = []
    i = 0
    while i < len(tokens):
        n0 = _norm(tokens[i])
        n1 = _norm(tokens[i + 1]) if i + 1 < len(tokens) else ""

        if n0 == "except" and n1 == "me":
            styled.append(f"{ASS_CYAN}EXCEPT ME{ASS_WHITE}")
            i += 2
            continue
        if n0 == "international" and n1 == "gold":
            styled.append(f"{ASS_GOLD}INTERNATIONAL GOLD{ASS_WHITE}")
            i += 2
            continue
        if n0 == "supernova" and n1 == "guide":
            styled.append(f"{ASS_CYAN}SUPERNOVA GUIDE{ASS_WHITE}")
            i += 2
            continue
        if n0 == "mistake" and n1 == "vault":
            styled.append(f"{ASS_CYAN}MISTAKE VAULT{ASS_WHITE}")
            i += 2
            continue
        if n0 == "3am":
            styled.append(f"{ASS_GOLD}3 AM{ASS_WHITE}")
            i += 1
            continue
        if "supernovaguide.com" in n0:
            styled.append(f"{ASS_CYAN}supernovaguide.com{ASS_WHITE}")
            i += 1
            continue
        if n0 in ("betelgeuse", "bellatrix"):
            styled.append(f"{ASS_GOLD}{_escape_ass(disp[i])}{ASS_WHITE}")
            i += 1
            continue
        if n0 == "1v1":
            styled.append(f"{ASS_CYAN}1v1{ASS_WHITE}")
            i += 1
            continue
        styled.append(_escape_ass(disp[i]))
        i += 1

    return " ".join(styled)


def build_ass_subtitles(
    words: list[dict[str, Any]],
    cues: dict[str, Any],
    ass_path: Path,
) -> None:
    """Build bold kinetic .ass captions in the Instagram-safe lower-middle zone (MarginV=420)."""
    header = """[Script Info]
Title: Supernova Guide - In This Town
ScriptType: v4.00+
WrapStyle: 2
ScaledBorderAndShadow: yes
PlayResX: 1080
PlayResY: 1920

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Kinetic,Montserrat Black,74,&H00FFFFFF,&H00FFE635,&H00000000,&H96000000,-1,0,0,0,100,100,1.5,0,1,8,3,2,72,72,420,1
Style: Hero,Montserrat Black,88,&H00FFE635,&H00FFFFFF,&H00000000,&HA0000000,-1,0,0,0,100,100,2.0,0,1,9,4,2,64,64,420,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
    events: list[str] = []

    # Group words into tight kinetic chunks (2-4 words), isolating hero beats & Huss triples
    i = 0
    n = len(words)
    while i < n:
        tok = _norm(words[i]["text"])

        # Special progressive kinetic punch for "Huss. Huss. Huss."
        if tok == "huss":
            h_group = [words[i]]
            j = i + 1
            while j < n and len(h_group) < 3 and _norm(words[j]["text"]) == "huss":
                h_group.append(words[j])
                j += 1
            for k, hw in enumerate(h_group):
                st = float(hw["start"])
                if k + 1 < len(h_group):
                    en = float(h_group[k + 1]["start"])
                else:
                    next_start = float(words[j]["start"]) if j < n else float(cues["total_duration"]) - 0.15
                    en = min(max(float(hw["end"]) + 0.35, st + 0.65), next_start)
                text_str = " ".join(["HUSS."] * (k + 1))
                anim = r"{\fscx122\fscy122\t(0,115,\fscx100\fscy100)}"
                events.append(
                    f"Dialogue: 0,{_fmt_ass_time(st)},{_fmt_ass_time(en)},Hero,,0,0,0,,{anim}{ASS_CYAN}{text_str}"
                )
            i = j
            continue

        # Isolate dedicated hero beats for maximum visual punch
        nxt = _norm(words[i + 1]["text"]) if i + 1 < n else ""
        if (tok == "except" and nxt == "me") or (tok == "not" and nxt == "me") or (tok == "international" and nxt == "gold"):
            chunk = [words[i], words[i + 1]]
            i += 2
            st = float(chunk[0]["start"])
            en = float(chunk[-1]["end"]) + 0.14
            if i < n:
                en = min(en, float(words[i]["start"]))
            style_name = "Hero"
            anim = r"{\fscx120\fscy120\t(0,120,\fscx100\fscy100)}"
            rendered = _style_chunk_text([w["text"] for w in chunk])
            events.append(
                f"Dialogue: 0,{_fmt_ass_time(st)},{_fmt_ass_time(en)},{style_name},,0,0,0,,{anim}{rendered}"
            )
            continue

        if "supernovaguide.com" in tok:
            w0 = words[i]
            i += 1
            st = float(w0["start"])
            en = float(words[i]["start"]) if i < n else float(cues["total_duration"]) - 0.15
            anim = r"{\fscx118\fscy118\t(0,140,\fscx100\fscy100)}"
            events.append(
                f"Dialogue: 0,{_fmt_ass_time(st)},{_fmt_ass_time(en)},Hero,,0,0,0,,{anim}{ASS_CYAN}supernovaguide.com"
            )
            continue

        # Regular kinetic phrase chunking (2-4 words, stop before pause or hero phrase)
        chunk = [words[i]]
        i += 1
        while i < n and len(chunk) < 4:
            cur_tok = _norm(words[i]["text"])
            cur_nxt = _norm(words[i + 1]["text"]) if i + 1 < n else ""
            gap = float(words[i]["start"]) - float(chunk[-1]["end"])

            # Break before pauses, Huss beats, or hero beats
            if gap > 0.24:
                break
            if cur_tok == "huss" or "supernovaguide.com" in cur_tok:
                break
            if (cur_tok == "except" and cur_nxt == "me") or (cur_tok == "not" and cur_nxt == "me") or (cur_tok == "international" and cur_nxt == "gold"):
                break
            # Keep character length punchy so lines stay 1-2 short rows max
            projected_chars = sum(len(w["text"]) + 1 for w in chunk) + len(words[i]["text"])
            if projected_chars > 24 and len(chunk) >= 2:
                break

            chunk.append(words[i])
            i += 1

        st = float(chunk[0]["start"])
        en = float(chunk[-1]["end"]) + 0.12
        if i < n:
            en = min(en, float(words[i]["start"]))
        else:
            en = min(en, float(cues["total_duration"]) - 0.1)

        anim = r"{\fscx110\fscy110\t(0,95,\fscx100\fscy100)}"
        rendered = _style_chunk_text([w["text"] for w in chunk])
        events.append(
            f"Dialogue: 0,{_fmt_ass_time(st)},{_fmt_ass_time(en)},Kinetic,,0,0,0,,{anim}{rendered}"
        )

    ass_path.write_text(header + "\n".join(events) + "\n", encoding="utf-8")
    print(f"[captions] Generated {len(events)} kinetic ASS cues -> {ass_path}")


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
    cues: dict[str, Any],
    frames_dir: str,
    fps: int,
    img_ext: str = "jpg",
    recycle_every: int = 150,
) -> dict[str, Any]:
    """Playwright worker: renders assigned frame indices deterministically to image files."""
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
                page.evaluate("([t, c]) => window.renderFrame(t, c)", [t_sec, cues])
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
                        f"[worker {worker_id}] {rendered}/{len(frame_indices)} frames "
                        f"({fps_eff:.2f} fps)",
                        flush=True,
                    )

            browser.close()

    return {
        "worker_id": worker_id,
        "count": len(frame_indices),
        "elapsed": round(time.monotonic() - t0, 2),
        "errors": console_errors,
    }


def compile_mp4(
    frames_dir: Path,
    mixed_audio: Path,
    ass_path: Path,
    out_mp4: Path,
    fps: int,
    img_ext: str = "jpg",
) -> None:
    """Encode frame sequence + mixed audio + burned-in .ass captions to H.264/AAC MP4."""
    out_mp4.parent.mkdir(parents=True, exist_ok=True)
    # Escape colons/backslashes for ffmpeg filtergraph path syntax
    ass_escaped = str(ass_path.resolve()).replace("\\", "\\\\").replace(":", "\\:")

    cmd = [
        "ffmpeg",
        "-y",
        "-framerate",
        str(fps),
        "-i",
        str(frames_dir / f"frame_%05d.{img_ext}"),
        "-i",
        str(mixed_audio),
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
        str(out_mp4),
    ]
    print("[ffmpeg] Compiling final 1080x1920 H.264 + AAC Instagram Reel...")
    proc = subprocess.run(cmd, capture_output=True, text=True)
    if proc.returncode != 0:
        print(proc.stderr, file=sys.stderr)
        raise RuntimeError(f"ffmpeg failed with exit code {proc.returncode}")
    size_mb = out_mp4.stat().st_size / (1024 * 1024)
    print(f"[ffmpeg] Compiled {out_mp4} ({size_mb:.2f} MB)")


def main() -> None:
    parser = argparse.ArgumentParser(description="Render 9:16 Roblox-style Supernova Guide Instagram Reel.")
    parser.add_argument("--out", type=Path, default=DEFAULT_OUT_MP4, help="Output MP4 path")
    parser.add_argument("--workers", type=int, default=4, help="Parallel Playwright Chromium workers")
    parser.add_argument("--format", choices=["jpg", "png"], default="jpg", help="Intermediate frame format")
    parser.add_argument("--skip-audio", action="store_true", help="Reuse existing _build/timestamps.json & mixed_audio.wav")
    parser.add_argument("--resume", action="store_true", help="Skip already-rendered non-empty frames in _build/frames")
    parser.add_argument("--keep-temp", action="store_true", help="Keep temporary frames and _build artifacts")
    parser.add_argument(
        "--preview-times",
        type=str,
        default="",
        help="Optional comma-separated seconds to render only diagnostic preview PNGs (skips MP4 encode)",
    )
    args = parser.parse_args()

    work_dir = SCRIPT_DIR / "_build"
    frames_dir = work_dir / "frames"
    ts_json = work_dir / "timestamps.json"
    mixed_wav = work_dir / "mixed_audio.wav"
    ass_path = work_dir / "captions.ass"

    # Step 1: Build audio & dynamic word timestamps
    if args.skip_audio and ts_json.exists() and mixed_wav.exists():
        print(f"[render] Reusing existing audio and timestamps from {work_dir}")
        payload = json.loads(ts_json.read_text(encoding="utf-8"))
    else:
        sys.path.insert(0, str(SCRIPT_DIR))
        import build_audio  # type: ignore

        payload = build_audio.build_audio(work_dir)

    words = payload["words"]
    cues = payload["cues"]
    total_duration = float(cues["total_duration"])

    # Step 2: Generate synced kinetic ASS subtitles
    build_ass_subtitles(words, cues, ass_path)

    # Start local HTTP server for scene.html + vendor/three.min.js
    httpd, port = start_static_server(SCRIPT_DIR)
    scene_url = f"http://127.0.0.1:{port}/scene.html?render=1"

    try:
        # Optional quick preview mode for visual frame checks
        if args.preview_times.strip():
            preview_dir = work_dir / "preview_frames"
            preview_dir.mkdir(parents=True, exist_ok=True)
            times = [float(x.strip()) for x in args.preview_times.split(",") if x.strip()]
            frame_nums = [int(round(t * FPS)) for t in times]
            res = _render_frame_chunk(0, frame_nums, scene_url, cues, str(preview_dir), FPS, "png")
            if res["errors"]:
                raise RuntimeError(f"Console/page errors during preview: {res['errors']}")
            print(f"[preview] Rendered {len(frame_nums)} preview frames in {res['elapsed']}s -> {preview_dir}")
            return

        # Step 3: Render all 30 FPS frames deterministically across parallel workers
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

        # Interleave pending frames evenly across workers so scene cost balances cleanly
        chunks: list[list[int]] = [[] for _ in range(n_workers)]
        for idx, f in enumerate(pending_frames):
            chunks[idx % n_workers].append(f)

        t_start = time.monotonic()
        all_errors: list[str] = []
        if pending_frames:
            with ProcessPoolExecutor(max_workers=n_workers) as pool:
                futs = [
                    pool.submit(_render_frame_chunk, wid, chunk, scene_url, cues, str(frames_dir), FPS, img_ext)
                    for wid, chunk in enumerate(chunks)
                    if chunk
                ]
                for fut in as_completed(futs):
                    res = fut.result()
                    all_errors.extend(res["errors"])

        render_elapsed = time.monotonic() - t_start
        if all_errors:
            raise RuntimeError("Console errors detected during rendering:\n" + "\n".join(all_errors[:10]))

        # Verify zero dropped frames
        missing = [f for f in range(total_frames) if not (frames_dir / f"frame_{f:05d}.{img_ext}").exists()]
        if missing:
            raise RuntimeError(f"Missing {len(missing)} frames, first few: {missing[:5]}")

        print(
            f"[render] All {total_frames} frames ready ({len(pending_frames)} rendered in {render_elapsed:.1f}s)"
        )

        # Step 4: Compile final MP4 with burned-in kinetic captions
        compile_mp4(frames_dir, mixed_wav, ass_path, args.out, FPS, img_ext)

    finally:
        httpd.shutdown()
        httpd.server_close()

    # Step 5: Clean up temporary frames and intermediate build files
    if not args.keep_temp and work_dir.exists():
        shutil.rmtree(work_dir)
        print(f"[cleanup] Removed temporary build directory {work_dir}")


if __name__ == "__main__":
    main()
