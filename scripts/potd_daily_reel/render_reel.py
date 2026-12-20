#!/usr/bin/env python3
"""Reusable Daily POTD Video Series 9:16 Instagram Reel renderer.

Designed for effortless daily iteration: pass `--episode potd_063` (with a new
`episodes/potd_063.json` + scene HTML and voice clips in `audio/`) to reuse the
exact same audio pipeline, Idea 22 series theme, ASS subtitle generator,
30 FPS Playwright Chromium compositor (capturing both 2D Canvas and live KaTeX
LaTeX equations), cover exporter, and dual-MP4 compiler.

Outputs for `--episode potd_062`:
  - exports/reels/potd_062_full.mp4      (Voice + Idea 22 Music + Transition Chime, CRF 19)
  - exports/reels/potd_062_ig_music.mp4  (Voice + Transition Chime ONLY, video stream-copied)
  - exports/reels/potd_062_cover.png     (1080x1920 cover centered inside 4:5 safe zone)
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
EXPORTS_DIR = REPO_ROOT / "exports" / "reels"

DEFAULT_EPISODE = "potd_062"
FPS = 30
WIDTH = 1080
HEIGHT = 1920

# ASS BGR color tags (&HBBGGRR&) matching the Daily POTD Observatory palette:
#   #F5F7FA warm off-white   -> &HFAF7F5&
#   #FFCF5C solar amber/gold -> &H5CCFFF&
#   #35E6FF crisp cyan       -> &HFFE635&
#   #FF6B81 soft crimson     -> &H816BFF&
ASS_BASE = r"{\c&HFAF7F5&}"
ASS_PALETTE: dict[str, str] = {
    "gold": r"{\c&H5CCFFF&}",
    "cyan": r"{\c&HFFE635&}",
    "crimson": r"{\c&H816BFF&}",
}


def _norm(s: str) -> str:
    folded = s.lower().replace("ø", "o").replace("ö", "o")
    return re.sub(r"[^a-z0-9]+", "", folded)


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


def _build_highlight_fn(highlights: list[dict[str, str]]):
    if not highlights:
        return _escape_ass
    # Sort longest-first so nested phrases never collide
    sorted_hl = sorted(highlights, key=lambda h: len(h["text"]), reverse=True)
    color_map = {h["text"]: ASS_PALETTE.get(h["color"], ASS_PALETTE["gold"]) for h in sorted_hl}
    pattern = re.compile("(" + "|".join(re.escape(h["text"]) for h in sorted_hl) + ")")

    def apply(line: str) -> str:
        escaped = _escape_ass(line)
        return pattern.sub(lambda m: f"{color_map[m.group(1)]}{m.group(1)}{ASS_BASE}", escaped)

    return apply


def _find_span(
    words: list[dict[str, Any]],
    start_tokens: list[str],
    end_tokens: list[str],
    cursor: int,
) -> tuple[int, int]:
    """Find [s_idx, e_idx] inclusive in canonical words list starting at cursor."""
    n = len(words)
    s_norm = [_norm(t) for t in start_tokens]
    e_norm = [_norm(t) for t in end_tokens]

    s_len = len(s_norm)
    s_idx = -1
    for i in range(cursor, n - s_len + 1):
        if all(_norm(words[i + k]["text"]) == s_norm[k] for k in range(s_len)):
            s_idx = i
            break
    if s_idx < 0:
        raise ValueError(f"Could not locate subtitle start tokens {start_tokens!r} from index {cursor}")

    e_len = len(e_norm)
    e_idx = -1
    for j in range(s_idx, n - e_len + 1):
        if all(_norm(words[j + k]["text"]) == e_norm[k] for k in range(e_len)):
            e_idx = j + e_len - 1
            break
    if e_idx < 0:
        raise ValueError(f"Could not locate subtitle end tokens {end_tokens!r} after index {s_idx}")
    return s_idx, e_idx


def build_ass_subtitles(
    cfg: dict[str, Any],
    words: list[dict[str, Any]],
    cues: dict[str, Any],
    ass_path: Path,
) -> None:
    """Build calm phrase-level cinema .ass subtitles from the episode config."""
    sub_cfg = cfg["subtitles"]
    margin_v = int(sub_cfg.get("margin_v", 340))
    fade_ms = int(sub_cfg.get("fade_ms", 100))
    apply_highlights = _build_highlight_fn(sub_cfg.get("highlights", []))

    header = f"""[Script Info]
Title: {cfg['title']}
ScriptType: v4.00+
WrapStyle: 2
ScaledBorderAndShadow: yes
PlayResX: 1080
PlayResY: 1920

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Cinema,Inter SemiBold,43,&H00FAF7F5,&H005CCFFF,&HB0060812,&H6804060E,0,0,0,0,100,100,0.35,0,1,0.85,2.6,2,84,84,{margin_v},1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
    resolved: list[tuple[float, float, list[str]]] = []
    cursor = 0
    for phrase in sub_cfg["phrases"]:
        s_idx, e_idx = _find_span(words, phrase["start"], phrase["end"], cursor)
        st = float(words[s_idx]["start"])
        en = float(words[e_idx]["end"])
        resolved.append((st, en, phrase["lines"]))
        cursor = e_idx + 1

    final_hold_start = float(cues.get("cue_final_hold", float(cues["total_duration"]) - 2.2))
    events: list[str] = []
    for idx, (st, en, lines) in enumerate(resolved):
        next_st = resolved[idx + 1][0] if idx + 1 < len(resolved) else final_hold_start + 0.30
        cue_st = max(0.0, st - 0.04)
        cue_en = min(en + 0.22, next_st - 0.05)
        cue_en = max(cue_en, cue_st + 0.35)

        styled_lines = [apply_highlights(ln) for ln in lines]
        body = r"\N".join(styled_lines)
        fx = rf"{{\fad({fade_ms},{fade_ms})\blur0.7}}"
        events.append(
            f"Dialogue: 0,{_fmt_ass_time(cue_st)},{_fmt_ass_time(cue_en)},Cinema,,0,0,0,,{fx}{body}"
        )

    ass_path.write_text(header + "\n".join(events) + "\n", encoding="utf-8")
    print(f"[captions] Generated {len(events)} cinema phrase ASS cues (MarginV={margin_v}) -> {ass_path}")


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
    """Render dedicated 1080x1920 cover PNG (Canvas + KaTeX DOM) centered in 4:5 safe zone."""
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
        page.evaluate(
            """() => new Promise(resolve => {
                window.renderCover();
                requestAnimationFrame(() => requestAnimationFrame(resolve));
            })"""
        )
        page.screenshot(path=str(out_cover_png), type="png", animations="disabled")
        browser.close()

    if errors:
        raise RuntimeError("Console errors during cover render:\n" + "\n".join(errors))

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
    """Playwright worker: renders composite 2D Canvas + KaTeX DOM frames deterministically
    with periodic browser recycling (--disable-dev-shm-usage).
    """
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

            # Inject timeline once per browser page to avoid re-serializing JSON every frame
            page.evaluate("(tl) => { window.__TIMELINE__ = tl; }", timeline)

            for frame_num in batch:
                t_sec = frame_num / float(fps)
                out_path = out_dir / f"frame_{frame_num:05d}.{img_ext}"
                page.evaluate("(t) => window.renderFrame(t, window.__TIMELINE__)", t_sec)
                if img_ext == "jpg":
                    page.screenshot(path=str(out_path), type="jpeg", quality=95, animations="disabled")
                else:
                    page.screenshot(path=str(out_path), type="png", animations="disabled")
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
    print(f"[ffmpeg] Compiling {out_full_mp4.name} (1080x1920 H.264 CRF 19 + Voice, Idea 22 & Chime)...")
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
    print(f"[ffmpeg] Muxing {out_ig_mp4.name} (stream-copied video + Voice & Chime ONLY)...")
    p2 = subprocess.run(cmd_ig, capture_output=True, text=True)
    if p2.returncode != 0:
        print(p2.stderr, file=sys.stderr)
        raise RuntimeError(f"ffmpeg IG mux failed (rc={p2.returncode})")
    print(f"[ffmpeg] Compiled {out_ig_mp4} ({out_ig_mp4.stat().st_size / (1024 * 1024):.2f} MB)")


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Render a Daily POTD Video Series 9:16 Instagram Reel (full + IG-music + cover)."
    )
    parser.add_argument("--episode", type=str, default=DEFAULT_EPISODE, help="Episode ID (episodes/<id>.json)")
    parser.add_argument("--out-full", type=Path, default=None, help="Full mix output MP4 path")
    parser.add_argument("--out-ig", type=Path, default=None, help="IG voice+chime output MP4 path")
    parser.add_argument("--out-cover", type=Path, default=None, help="Dedicated 1080x1920 cover PNG path")
    parser.add_argument("--workers", type=int, default=4, help="Parallel Playwright Chromium workers")
    parser.add_argument("--format", choices=["png", "jpg"], default="png", help="Intermediate frame format")
    parser.add_argument("--skip-audio", action="store_true", help="Reuse existing _build/<episode>/timeline.json & audio")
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

    sys.path.insert(0, str(SCRIPT_DIR))
    import build_audio  # type: ignore

    cfg = build_audio.load_episode_config(args.episode)
    slug = cfg.get("output_slug", args.episode)
    out_full = args.out_full or (EXPORTS_DIR / f"{slug}_full.mp4")
    out_ig = args.out_ig or (EXPORTS_DIR / f"{slug}_ig_music.mp4")
    out_cover = args.out_cover or (EXPORTS_DIR / f"{slug}_cover.png")

    work_dir = SCRIPT_DIR / "_build" / args.episode
    frames_dir = work_dir / "frames"
    timeline_json = work_dir / "timeline.json"
    mix_full_wav = work_dir / "mix_full.wav"
    mix_ig_wav = work_dir / "mix_ig_music.wav"
    ass_path = work_dir / "captions.ass"

    scene_rel = cfg.get("scene_file", "scene.html")
    httpd, port = start_static_server(SCRIPT_DIR)
    scene_url = f"http://127.0.0.1:{port}/{scene_rel}?render=1&episode={args.episode}"

    try:
        if args.cover_only:
            render_cover_image(scene_url, out_cover)
            return

        # Step 1: Audio stitching, Whisper alignment, chime, Idea 22 bed & loudness gate
        if args.skip_audio and timeline_json.exists() and mix_full_wav.exists() and mix_ig_wav.exists():
            print(f"[render] Reusing existing audio and timeline from {work_dir}")
            payload = json.loads(timeline_json.read_text(encoding="utf-8"))
        else:
            payload = build_audio.build_audio(work_dir, episode_id=args.episode)

        words = payload["words"]
        cues = payload["cues"]
        total_duration = float(cues["total_duration"])

        # Step 2: Calm cinema phrase-level ASS subtitles
        build_ass_subtitles(cfg, words, cues, ass_path)

        # Step 3: Dedicated 1080x1920 cover PNG
        render_cover_image(scene_url, out_cover)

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
            out_full,
            out_ig,
            FPS,
            img_ext,
        )

    finally:
        httpd.shutdown()
        httpd.server_close()

    # Step 5: Clean up temporary PNG frames and intermediate build directory
    build_root = SCRIPT_DIR / "_build"
    if not args.keep_temp and build_root.exists():
        shutil.rmtree(build_root)
        print(f"[cleanup] Removed temporary build directory {build_root}")


if __name__ == "__main__":
    main()
