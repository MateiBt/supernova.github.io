#!/usr/bin/env python3
"""Standalone 1080x1920 30 FPS Instagram Reel renderer for 'Problem 1a vs. Problem 1b'.

Outputs:
  - exports/reels/problem_1a_1b_full.mp4      (1080x1920, 30 FPS, 225 frames, H.264 CRF 18 + AAC 192k)
  - exports/reels/problem_1a_1b_ig_music.mp4  (stream-copied H.264 video, silent track `-an`)
  - exports/reels/problem_1a_1b_cover.png     (1080x1920 split cover framed inside 4:5 safe zone)

Features:
  - Deterministic headless Playwright Chromium compositor (`--disable-dev-shm-usage`).
  - Zero-console-error gate + automated Instagram Reels safe-zone DOM bounding-box audit.
  - Built-in audio synthesis (`build_audio.py`) + FFmpeg `ffprobe` & `volumedetect` verification.
  - Automatic cleanup of temporary PNG frames and `_build/` artifacts.
"""

from __future__ import annotations

import argparse
import functools
import http.server
import json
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

WIDTH = 1080
HEIGHT = 1920
FPS = 30
TOTAL_FRAMES = 225
DURATION_SEC = TOTAL_FRAMES / float(FPS)  # 7.50s

# Instagram Reels UI Safe Zone bounds (px)
SAFE_LEFT = 80
SAFE_RIGHT = 920
SAFE_TOP = 220
SAFE_BOTTOM = 1520

# 4:5 Profile Grid Safe Zone vertical bounds on 1080x1920 cover (middle 1080x1350 -> y = 285..1635)
COVER_4X5_TOP = 285
COVER_4X5_BOTTOM = 1635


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


def audit_safe_zones(scene_url: str) -> None:
    """Verify every visible DOM text/KaTeX element obeys Instagram Reels & 4:5 cover safe zones."""
    from playwright.sync_api import sync_playwright

    errors: list[str] = []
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

        # 1. Audit Reel safe zones at Phase A (t=0.0s) and full Phase B (t=6.5s)
        page.goto(f"{scene_url}?render=1", wait_until="load", timeout=30_000)
        page.wait_for_function("() => window.__SCENE_READY__ === true", timeout=20_000)

        checks = [
            (0.0, ["#brand-mark", ".pill-1a", "#copy-1a", "#eq-1a-card"]),
            (6.5, ["#brand-mark", ".pill-1b", "#copy-1b", "#badge-1", "#badge-2", "#badge-3", "#badge-4", "#kicker-1b"]),
        ]
        violations: list[str] = []
        for t_sec, selectors in checks:
            page.evaluate("(t) => window.renderFrame(t)", t_sec)
            rects = page.evaluate(
                """(sels) => sels.map(sel => {
                    const el = document.querySelector(sel);
                    if (!el) return { sel, missing: true };
                    const r = el.getBoundingClientRect();
                    return { sel, left: r.left, right: r.right, top: r.top, bottom: r.bottom, w: r.width, h: r.height };
                })""",
                selectors,
            )
            for r in rects:
                if r.get("missing"):
                    violations.append(f"t={t_sec}s: missing element {r['sel']}")
                    continue
                # #brand-mark uses full safe width text-align:right; check its right bound & vertical bounds
                left_ok = True if r["sel"] == "#brand-mark" else (r["left"] >= SAFE_LEFT - 1)
                if not (
                    left_ok
                    and r["right"] <= SAFE_RIGHT + 1
                    and r["top"] >= SAFE_TOP - 1
                    and r["bottom"] <= SAFE_BOTTOM + 1
                ):
                    violations.append(
                        f"t={t_sec}s {r['sel']} out of Reels safe zone [{SAFE_LEFT}..{SAFE_RIGHT}, {SAFE_TOP}..{SAFE_BOTTOM}]: "
                        f"rect=({r['left']:.1f}..{r['right']:.1f}, {r['top']:.1f}..{r['bottom']:.1f})"
                    )
                else:
                    print(
                        f"[safe-zone] t={t_sec:.1f}s {r['sel']:12s} OK "
                        f"x=[{r['left']:.0f}..{r['right']:.0f}] y=[{r['top']:.0f}..{r['bottom']:.0f}]"
                    )

        # 2. Audit Cover 4:5 profile grid safe zone (y = 285..1635)
        page.evaluate("() => window.renderCover()")
        cov_sels = [
            ".cover-pill-top",
            ".cover-eq-top",
            ".cover-vs-badge",
            ".cover-pill-bottom",
            "#cov-eq-1",
            "#cov-eq-2",
            "#cov-eq-3",
            "#cov-eq-4",
            ".cover-footer",
        ]
        cov_rects = page.evaluate(
            """(sels) => sels.map(sel => {
                const el = document.querySelector(sel);
                if (!el) return { sel, missing: true };
                const r = el.getBoundingClientRect();
                return { sel, left: r.left, right: r.right, top: r.top, bottom: r.bottom };
            })""",
            cov_sels,
        )
        for r in cov_rects:
            if r.get("missing"):
                violations.append(f"cover: missing element {r['sel']}")
                continue
            if not (r["top"] >= COVER_4X5_TOP and r["bottom"] <= COVER_4X5_BOTTOM and r["left"] >= 0 and r["right"] <= WIDTH):
                violations.append(
                    f"cover {r['sel']} outside 4:5 safe zone y=[{COVER_4X5_TOP}..{COVER_4X5_BOTTOM}]: "
                    f"rect=({r['left']:.1f}..{r['right']:.1f}, {r['top']:.1f}..{r['bottom']:.1f})"
                )
            else:
                print(
                    f"[safe-zone] cover   {r['sel']:18s} OK "
                    f"x=[{r['left']:.0f}..{r['right']:.0f}] y=[{r['top']:.0f}..{r['bottom']:.0f}]"
                )

        browser.close()

    if errors:
        raise RuntimeError("Console/page errors during safe-zone audit:\n" + "\n".join(errors))
    if violations:
        raise RuntimeError("Safe-zone violations detected:\n" + "\n".join(violations))


def render_cover_image(scene_url: str, out_cover_png: Path) -> None:
    """Render dedicated 1080x1920 cover PNG centered in the 4:5 profile grid safe zone."""
    from playwright.sync_api import sync_playwright

    out_cover_png.parent.mkdir(parents=True, exist_ok=True)
    errors: list[str] = []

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
        page.goto(f"{scene_url}?mode=cover", wait_until="load", timeout=30_000)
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
    frames_dir: str,
) -> dict[str, Any]:
    """Playwright worker: deterministically renders Canvas + KaTeX frames at 1080x1920."""
    from playwright.sync_api import sync_playwright

    out_dir = Path(frames_dir)
    console_errors: list[str] = []
    t0 = time.monotonic()

    with sync_playwright() as p:
        browser = p.chromium.launch(
            headless=True,
            args=["--disable-dev-shm-usage", "--no-sandbox"],
        )
        page = browser.new_page(viewport={"width": WIDTH, "height": HEIGHT}, device_scale_factor=1)
        page.on("pageerror", lambda err: console_errors.append(f"pageerror: {err}"))
        page.on(
            "console",
            lambda msg: console_errors.append(f"console.{msg.type}: {msg.text}") if msg.type == "error" else None,
        )
        page.goto(f"{scene_url}?render=1", wait_until="load", timeout=30_000)
        page.wait_for_function("() => window.__SCENE_READY__ === true", timeout=20_000)

        for idx, frame_num in enumerate(frame_indices, start=1):
            t_sec = frame_num / float(FPS)
            out_path = out_dir / f"frame_{frame_num:05d}.png"
            page.evaluate("(t) => window.renderFrame(t)", t_sec)
            page.screenshot(path=str(out_path), type="png", animations="disabled")
            if idx % 30 == 0 or idx == len(frame_indices):
                elapsed = time.monotonic() - t0
                print(
                    f"[worker {worker_id}] {idx}/{len(frame_indices)} frames ({idx / max(elapsed, 1e-6):.2f} fps)",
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
    out_full_mp4: Path,
    out_ig_mp4: Path,
) -> None:
    """Encode problem_1a_1b_full.mp4 (H.264 CRF 18 + AAC 192k) and stream-copy silent IG version."""
    out_full_mp4.parent.mkdir(parents=True, exist_ok=True)
    out_ig_mp4.parent.mkdir(parents=True, exist_ok=True)

    cmd_full = [
        "ffmpeg",
        "-y",
        "-hide_banner",
        "-framerate",
        str(FPS),
        "-i",
        str(frames_dir / "frame_%05d.png"),
        "-i",
        str(mix_full_wav),
        "-c:v",
        "libx264",
        "-pix_fmt",
        "yuv420p",
        "-crf",
        "18",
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
    print(f"[ffmpeg] Encoding {out_full_mp4.name} (1080x1920 30 FPS H.264 CRF 18 + AAC 192k)...")
    p1 = subprocess.run(cmd_full, capture_output=True, text=True)
    if p1.returncode != 0:
        print(p1.stderr, file=sys.stderr)
        raise RuntimeError(f"ffmpeg full encode failed (rc={p1.returncode})")
    print(f"[ffmpeg] Compiled {out_full_mp4} ({out_full_mp4.stat().st_size / (1024 * 1024):.2f} MB)")

    cmd_ig = [
        "ffmpeg",
        "-y",
        "-hide_banner",
        "-i",
        str(out_full_mp4),
        "-c:v",
        "copy",
        "-an",
        "-movflags",
        "+faststart",
        str(out_ig_mp4),
    ]
    print(f"[ffmpeg] Stream-copying silent IG version {out_ig_mp4.name} (-c:v copy -an)...")
    p2 = subprocess.run(cmd_ig, capture_output=True, text=True)
    if p2.returncode != 0:
        print(p2.stderr, file=sys.stderr)
        raise RuntimeError(f"ffmpeg IG stream-copy failed (rc={p2.returncode})")
    print(f"[ffmpeg] Compiled {out_ig_mp4} ({out_ig_mp4.stat().st_size / (1024 * 1024):.2f} MB)")


def verify_exports(out_full_mp4: Path, out_ig_mp4: Path, out_cover_png: Path) -> None:
    """Verify MP4 geometry, frame count, stream layout, and audio loudness gate."""
    def _probe(path: Path) -> dict[str, Any]:
        p = subprocess.run(
            ["ffprobe", "-v", "error", "-show_format", "-show_streams", "-of", "json", str(path)],
            capture_output=True,
            text=True,
            check=True,
        )
        return json.loads(p.stdout)

    # 1. Verify full MP4
    info_full = _probe(out_full_mp4)
    v_streams = [s for s in info_full["streams"] if s["codec_type"] == "video"]
    a_streams = [s for s in info_full["streams"] if s["codec_type"] == "audio"]
    assert len(v_streams) == 1 and len(a_streams) == 1, "Full MP4 must have 1 video + 1 audio stream"
    vs = v_streams[0]
    assert int(vs["width"]) == WIDTH and int(vs["height"]) == HEIGHT, f"Unexpected dimensions: {vs['width']}x{vs['height']}"
    assert int(vs["nb_frames"]) == TOTAL_FRAMES, f"Expected {TOTAL_FRAMES} frames, got {vs['nb_frames']}"
    assert vs["pix_fmt"] == "yuv420p", f"Expected yuv420p, got {vs['pix_fmt']}"
    dur_full = float(info_full["format"]["duration"])
    assert abs(dur_full - DURATION_SEC) <= 0.08, f"Unexpected full MP4 duration: {dur_full:.3f}s"

    # Loudness verify on encoded AAC audio in full MP4
    vd = subprocess.run(
        ["ffmpeg", "-hide_banner", "-i", str(out_full_mp4), "-af", "volumedetect", "-f", "null", "-"],
        capture_output=True,
        text=True,
        check=True,
    )
    m_mean = re.search(r"mean_volume:\s*([-0-9.]+)\s*dB", vd.stderr)
    m_max = re.search(r"max_volume:\s*([-0-9.]+)\s*dB", vd.stderr)
    assert m_mean and m_max, f"volumedetect failed:\n{vd.stderr}"
    mean_db, max_db = float(m_mean.group(1)), float(m_max.group(1))
    print(f"[verify] {out_full_mp4.name}: {WIDTH}x{HEIGHT}, {vs['nb_frames']} frames, {dur_full:.3f}s, mean={mean_db:.2f} dB, max={max_db:.2f} dB")
    assert -17.0 <= mean_db <= -12.0, f"Full MP4 mean_volume {mean_db:.2f} dB outside [-17.0, -12.0] dB"
    assert max_db <= -1.0, f"Full MP4 max_volume {max_db:.2f} dB exceeds -1.0 dB"

    # 2. Verify silent IG MP4
    info_ig = _probe(out_ig_mp4)
    v_ig = [s for s in info_ig["streams"] if s["codec_type"] == "video"]
    a_ig = [s for s in info_ig["streams"] if s["codec_type"] == "audio"]
    assert len(v_ig) == 1 and len(a_ig) == 0, "IG MP4 must have 1 video stream and 0 audio streams"
    assert int(v_ig[0]["width"]) == WIDTH and int(v_ig[0]["height"]) == HEIGHT
    assert int(v_ig[0]["nb_frames"]) == TOTAL_FRAMES
    dur_ig = float(info_ig["format"]["duration"])
    print(f"[verify] {out_ig_mp4.name}: {WIDTH}x{HEIGHT}, {v_ig[0]['nb_frames']} frames, {dur_ig:.3f}s, audio=silent (0 streams)")

    # 3. Verify cover PNG
    info_cov = _probe(out_cover_png)
    cv = info_cov["streams"][0]
    assert int(cv["width"]) == WIDTH and int(cv["height"]) == HEIGHT
    print(f"[verify] {out_cover_png.name}: {cv['width']}x{cv['height']} PNG OK")


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Render 7.5s Problem 1a vs. Problem 1b seamless-loop Instagram Reel & Cover."
    )
    parser.add_argument("--workers", type=int, default=4, help="Parallel Playwright Chromium workers")
    parser.add_argument("--keep-temp", action="store_true", help="Keep temporary _build frames and WAV")
    parser.add_argument(
        "--preview-frames",
        type=str,
        default="",
        help="Optional comma-separated frame numbers to render only diagnostic PNGs (+ cover)",
    )
    parser.add_argument(
        "--qa-dir",
        type=Path,
        default=None,
        help="Optional external directory to copy key QA frames (0,82,86,140,195,224) before temp cleanup",
    )
    args = parser.parse_args()

    sys.path.insert(0, str(SCRIPT_DIR))
    import build_audio  # type: ignore

    out_full = EXPORTS_DIR / "problem_1a_1b_full.mp4"
    out_ig = EXPORTS_DIR / "problem_1a_1b_ig_music.mp4"
    out_cover = EXPORTS_DIR / "problem_1a_1b_cover.png"

    work_dir = SCRIPT_DIR / "_build"
    frames_dir = work_dir / "frames"

    httpd, port = start_static_server(SCRIPT_DIR)
    scene_url = f"http://127.0.0.1:{port}/scene.html"

    try:
        # 1. Automated DOM Safe-Zone & Zero-Console-Error Audit
        audit_safe_zones(scene_url)

        # 2. Render Dedicated 1080x1920 Split Cover
        render_cover_image(scene_url, out_cover)

        if args.preview_frames.strip():
            preview_dir = args.qa_dir or (work_dir / "preview_frames")
            preview_dir.mkdir(parents=True, exist_ok=True)
            f_nums = [int(x.strip()) for x in args.preview_frames.split(",") if x.strip()]
            res = _render_frame_chunk(0, f_nums, scene_url, str(preview_dir))
            if res["errors"]:
                raise RuntimeError("Console errors during preview render:\n" + "\n".join(res["errors"]))
            print(f"[preview] Rendered frames {f_nums} in {res['elapsed']}s -> {preview_dir}")
            return

        # 3. Synthesize & Master 7.50s Calm-to-Drop Audio
        mix_full_wav = build_audio.build_audio(work_dir)

        # 4. Render all 225 frames at 1080x1920 (30 FPS)
        if frames_dir.exists():
            shutil.rmtree(frames_dir)
        frames_dir.mkdir(parents=True, exist_ok=True)

        n_workers = max(1, min(args.workers, os.cpu_count() or 2))
        all_frames = list(range(TOTAL_FRAMES))
        chunks: list[list[int]] = [[] for _ in range(n_workers)]
        for idx, f in enumerate(all_frames):
            chunks[idx % n_workers].append(f)

        print(f"[render] Rendering {TOTAL_FRAMES} frames ({DURATION_SEC:.2f}s @ {FPS} FPS) across {n_workers} Chromium workers...")
        t_start = time.monotonic()
        all_errors: list[str] = []
        with ProcessPoolExecutor(max_workers=n_workers) as pool:
            futs = [
                pool.submit(_render_frame_chunk, wid, chunk, scene_url, str(frames_dir))
                for wid, chunk in enumerate(chunks)
                if chunk
            ]
            for fut in as_completed(futs):
                res = fut.result()
                all_errors.extend(res["errors"])

        if all_errors:
            raise RuntimeError("Console errors during rendering:\n" + "\n".join(all_errors[:10]))

        missing = [f for f in all_frames if not (frames_dir / f"frame_{f:05d}.png").exists()]
        if missing:
            raise RuntimeError(f"Missing {len(missing)} rendered frames: {missing[:5]}")
        print(f"[render] All {TOTAL_FRAMES} frames rendered in {time.monotonic() - t_start:.1f}s")

        # Optional: copy QA inspection frames outside the repo before cleanup
        if args.qa_dir is not None:
            args.qa_dir.mkdir(parents=True, exist_ok=True)
            for f in (0, 82, 86, 140, 195, 224):
                shutil.copy2(frames_dir / f"frame_{f:05d}.png", args.qa_dir / f"frame_{f:05d}.png")
            print(f"[qa] Copied key inspection frames to {args.qa_dir}")

        # 5. Compile Dual MP4s
        compile_dual_mp4s(frames_dir, mix_full_wav, out_full, out_ig)

        # 6. Verify MP4s, Cover & Loudness Gate
        verify_exports(out_full, out_ig, out_cover)

    finally:
        httpd.shutdown()
        httpd.server_close()

    # 7. Clean up temporary PNG frames and intermediate build directory
    if not args.keep_temp and work_dir.exists():
        shutil.rmtree(work_dir)
        print(f"[cleanup] Removed temporary build directory {work_dir}")


if __name__ == "__main__":
    main()
