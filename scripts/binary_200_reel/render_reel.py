#!/usr/bin/env python3
"""Standalone 1080x1920 60 FPS Instagram Reel renderer (15.20s) for:
"Launching 200 Planets Around a Binary Star — Only 1 Survives"

Pipeline:
  1. Loads locked RK4 simulation outputs (`events.json`, `sim_payload.json`) and
     15.20s mastered audio (`audio/mix_full.wav`, `audio/mix_ig_music.wav`).
  2. Serves `scene.html` over loopback HTTP and runs DOM bounding-box safe-zone
     audits (strictly inside x = 80..920, y = 360..1480) across Cover, Pre-Launch,
     PLUTO, 67 Wobble, Team Wipeout Toast, Near-Miss, and Share-Bait Finale.
  3. Renders dedicated 1080x1920 cover PNG (`exports/reels/binary_200_cover.png`)
     matching the bright t = 0.00s "PICK YOUR COLOR." lock-in frame (zero winner
     spoilers!).
  4. Renders all 912 frames (15.20s @ 60 FPS) across parallel Playwright Chromium
     workers (`--disable-dev-shm-usage`, `--no-sandbox`, recycled every 150 frames).
  5. Single H.264 encode (`libx264`, `yuv420p`, `crf 17`, `+faststart`, `aac 192k`)
     for `exports/reels/binary_200_full.mp4`, and `-c:v copy` mux for
     `exports/reels/binary_200_ig_music.mp4`.
  6. Runs `ffprobe` (duration in 15.0..15.4s) + `volumedetect` (zero clipping),
     exports visual QA keyframes + 4:5 grid-crop overlays, and cleans up temp PNGs.
"""

from __future__ import annotations

import argparse
import functools
import http.server
import json
import os
import shutil
import subprocess
import sys
import threading
import time
from concurrent.futures import ProcessPoolExecutor, as_completed
from pathlib import Path
from typing import Any

from PIL import Image, ImageDraw, ImageFont

SCRIPT_DIR = Path(__file__).resolve().parent
REPO_ROOT = SCRIPT_DIR.parent.parent
EXPORTS_DIR = REPO_ROOT / "exports" / "reels"

OUT_FULL_DEFAULT = EXPORTS_DIR / "binary_200_full.mp4"
OUT_IG_DEFAULT = EXPORTS_DIR / "binary_200_ig_music.mp4"
OUT_COVER_DEFAULT = EXPORTS_DIR / "binary_200_cover.png"

WIDTH = 1080
HEIGHT = 1920
RECYCLE_EVERY = 150
PRELAUNCH_SEC = 1.70


class _QuietHandler(http.server.SimpleHTTPRequestHandler):
    def log_message(self, format: str, *args: Any) -> None:
        return

    def copyfile(self, source: Any, outputfile: Any) -> None:
        try:
            super().copyfile(source, outputfile)
        except (BrokenPipeError, ConnectionResetError):
            pass


def start_static_server(directory: Path) -> tuple[http.server.ThreadingHTTPServer, int]:
    handler = functools.partial(_QuietHandler, directory=str(directory))
    http.server.ThreadingHTTPServer.allow_reuse_address = True
    httpd = http.server.ThreadingHTTPServer(("127.0.0.1", 0), handler)
    httpd.daemon_threads = True
    port = httpd.server_address[1]
    thread = threading.Thread(target=httpd.serve_forever, daemon=True)
    thread.start()
    return httpd, port


def find_first_wipeout_vid_sec(meta: dict[str, Any]) -> float:
    winner_tid = int(meta["easter_eggs"]["winner"]["team_id"])
    times: list[float] = []
    for tid in range(4):
        if tid == winner_tid:
            continue
        evs = [e for e in meta["events"] if int(e["team_id"]) == tid]
        if evs:
            times.append(max(float(e["time_sec"]) for e in evs) + PRELAUNCH_SEC)
    return min(times) if times else 7.70


def audit_and_render_cover(
    scene_url: str,
    meta: dict[str, Any],
    out_cover_png: Path,
) -> dict[str, Any]:
    """Render bright t=0.00s PICK YOUR COLOR cover PNG and audit safe zones across every state."""
    from playwright.sync_api import sync_playwright

    out_cover_png.parent.mkdir(parents=True, exist_ok=True)
    errors: list[str] = []
    audits: dict[str, Any] = {}

    eggs = meta["easter_eggs"]
    first_wipe_vid = find_first_wipeout_vid_sec(meta)

    check_times = [
        ("frame0_prelaunch", 0.0),
        ("countdown_3", 0.25),
        ("pluto_impact", float(eggs["pluto"]["impact_sec"]) + PRELAUNCH_SEC + 0.08),
        ("beat_67", float(eggs["beat_67"]["time_sec"]) + PRELAUNCH_SEC + 0.14),
        ("first_wipeout_toast", first_wipe_vid + 0.20),
        ("near_miss", float(eggs["near_miss"]["time_sec"]) + PRELAUNCH_SEC + 0.10),
        ("winner_share_bait", 14.20),
    ]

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

        # 1. Dedicated Cover PNG matching bright t=0.00s PICK YOUR COLOR frame
        page.goto(f"{scene_url}?mode=cover", wait_until="load", timeout=30_000)
        page.wait_for_function("() => window.__SCENE_READY__ === true", timeout=20_000)
        page.evaluate(
            """() => new Promise(resolve => {
                window.renderCover();
                requestAnimationFrame(() => requestAnimationFrame(resolve));
            })"""
        )
        audits["cover"] = page.evaluate("() => window.auditSafeZone()")
        page.screenshot(path=str(out_cover_png), type="png", animations="disabled")

        # 2. Safe-zone audits across all key timestamps + 5-frame benchmark
        for name, ts in check_times:
            page.evaluate("(t) => window.renderFrame(t)", ts)
            audits[name] = page.evaluate("() => window.auditSafeZone()")

        tmp_bench = out_cover_png.parent / "_bench_tmp.png"
        t_cap0 = time.monotonic()
        for k in range(5):
            page.evaluate("(t) => window.renderFrame(t)", k * 2.5)
            page.screenshot(path=str(tmp_bench), type="png", animations="disabled")
        per_frame_sec = (time.monotonic() - t_cap0) / 5.0
        tmp_bench.unlink(missing_ok=True)
        browser.close()

    if errors:
        raise RuntimeError("Console errors during cover/audit:\n" + "\n".join(errors))

    for state_name, res in audits.items():
        if not res["ok"]:
            raise RuntimeError(f"Safe-zone audit FAILED for {state_name}: {json.dumps(res, indent=2)}")

    print(
        f"[cover] Rendered {out_cover_png} ({out_cover_png.stat().st_size / 1024:.1f} KB) | "
        f"all {len(audits)} safe-zone audits PASSED | bench={per_frame_sec*1000:.1f} ms/frame"
    )
    return {"audits": audits, "per_frame_sec": per_frame_sec}


def _render_chunk(
    worker_id: int,
    frame_indices: list[int],
    scene_url: str,
    frames_dir: str,
    fps: int,
    recycle_every: int = RECYCLE_EVERY,
) -> dict[str, Any]:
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
                args=["--disable-dev-shm-usage", "--no-sandbox"],
            )
            page = browser.new_page(viewport={"width": WIDTH, "height": HEIGHT}, device_scale_factor=1)
            page.on("pageerror", lambda err: console_errors.append(f"pageerror: {err}"))
            page.on(
                "console",
                lambda msg: console_errors.append(f"console.{msg.type}: {msg.text}")
                if msg.type == "error"
                else None,
            )

            page.goto(f"{scene_url}?t=0", wait_until="load", timeout=30_000)
            page.wait_for_function("() => window.__SCENE_READY__ === true", timeout=20_000)

            for frame_num in batch:
                t_sec = frame_num / float(fps)
                out_path = out_dir / f"frame_{frame_num:05d}.png"
                page.evaluate("(t) => window.renderFrame(t)", t_sec)
                page.screenshot(path=str(out_path), type="png", animations="disabled")
                rendered += 1
                if rendered % 75 == 0 or rendered == len(frame_indices):
                    elapsed = time.monotonic() - t0
                    print(
                        f"[worker {worker_id}] {rendered}/{len(frame_indices)} frames ({rendered / max(elapsed, 1e-6):.2f} fps)",
                        flush=True,
                    )

            browser.close()

    return {
        "worker_id": worker_id,
        "count": len(frame_indices),
        "elapsed": round(time.monotonic() - t0, 2),
        "errors": console_errors,
    }


def encode_dual_mp4s(
    frames_dir: Path,
    mix_full_wav: Path,
    mix_ig_wav: Path,
    out_full_mp4: Path,
    out_ig_mp4: Path,
    fps: int,
) -> None:
    out_full_mp4.parent.mkdir(parents=True, exist_ok=True)
    out_ig_mp4.parent.mkdir(parents=True, exist_ok=True)

    cmd_full = [
        "ffmpeg",
        "-y",
        "-hide_banner",
        "-framerate",
        str(fps),
        "-i",
        str(frames_dir / "frame_%05d.png"),
        "-i",
        str(mix_full_wav),
        "-c:v",
        "libx264",
        "-pix_fmt",
        "yuv420p",
        "-crf",
        "17",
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
    print(f"[ffmpeg] Encoding {out_full_mp4.name} ({WIDTH}x{HEIGHT} @ {fps}fps, CRF 17, full musical mix)...")
    p1 = subprocess.run(cmd_full, capture_output=True, text=True)
    if p1.returncode != 0:
        print(p1.stderr, file=sys.stderr)
        raise RuntimeError(f"ffmpeg full encode failed: {p1.returncode}")

    cmd_ig = [
        "ffmpeg",
        "-y",
        "-hide_banner",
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
        "-movflags",
        "+faststart",
        "-c:a",
        "aac",
        "-b:a",
        "192k",
        "-shortest",
        str(out_ig_mp4),
    ]
    print(f"[ffmpeg] Muxing {out_ig_mp4.name} (stream-copied video + pure SFX mix)...")
    p2 = subprocess.run(cmd_ig, capture_output=True, text=True)
    if p2.returncode != 0:
        print(p2.stderr, file=sys.stderr)
        raise RuntimeError(f"ffmpeg IG mux failed: {p2.returncode}")


def verify_mp4(mp4_path: Path) -> dict[str, Any]:
    """Run ffprobe + volumedetect and assert strict 15.0..15.4s duration & zero clipping."""
    p_fp = subprocess.run(
        [
            "ffprobe",
            "-v",
            "error",
            "-show_entries",
            "format=duration,size:stream=codec_type,codec_name,width,height,r_frame_rate,pix_fmt,sample_rate",
            "-of",
            "json",
            str(mp4_path),
        ],
        capture_output=True,
        text=True,
        check=True,
    )
    info = json.loads(p_fp.stdout)
    dur = float(info["format"]["duration"])
    size_mb = int(info["format"]["size"]) / (1024 * 1024)

    p_vd = subprocess.run(
        ["ffmpeg", "-hide_banner", "-i", str(mp4_path), "-af", "volumedetect", "-f", "null", "-"],
        capture_output=True,
        text=True,
        check=True,
    )
    max_vol = -99.0
    mean_vol = -99.0
    for line in p_vd.stderr.splitlines():
        if "max_volume:" in line:
            max_vol = float(line.split("max_volume:")[1].split("dB")[0].strip())
        elif "mean_volume:" in line:
            mean_vol = float(line.split("mean_volume:")[1].split("dB")[0].strip())

    if not (15.0 <= dur <= 15.4):
        raise RuntimeError(f"{mp4_path.name} duration {dur:.2f}s outside [15.0s, 15.4s]!")
    if max_vol > -0.3:
        raise RuntimeError(f"{mp4_path.name} audio clipping! max_volume={max_vol} dB")

    return {
        "file": mp4_path.name,
        "duration_sec": round(dur, 3),
        "size_mb": round(size_mb, 2),
        "max_volume_db": max_vol,
        "mean_volume_db": mean_vol,
        "streams": info["streams"],
    }


def make_grid_overlay(src_png: Path, dst_png: Path, label: str) -> None:
    """Draw 4:5 profile grid crop lines (y=285..1635) + safe zone (y=360..1480, x=80..920)."""
    img = Image.open(src_png).convert("RGBA")
    overlay = Image.new("RGBA", img.size, (0, 0, 0, 0))
    draw = ImageDraw.Draw(overlay)

    draw.rectangle([(0, 0), (WIDTH, 285)], fill=(255, 50, 80, 72))
    draw.rectangle([(0, 1635), (WIDTH, HEIGHT)], fill=(255, 50, 80, 72))
    draw.rectangle([(920, 285), (WIDTH, 1635)], fill=(255, 190, 60, 38))

    draw.line([(0, 285), (WIDTH, 285)], fill=(255, 80, 100, 255), width=4)
    draw.line([(0, 1635), (WIDTH, 1635)], fill=(255, 80, 100, 255), width=4)
    draw.rectangle([(80, 360), (920, 1480)], outline=(53, 230, 255, 220), width=3)

    try:
        font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf", 22)
    except Exception:
        font = ImageFont.load_default()

    draw.text((24, 248), f"4:5 IG PROFILE GRID TOP CROP (y=285) — {label}", fill=(255, 120, 140, 255), font=font)
    draw.text((24, 1648), "4:5 IG PROFILE GRID BOTTOM CROP (y=1635)", fill=(255, 120, 140, 255), font=font)
    draw.text((92, 326), "STRICT SAFE ZONE: x=80..920, y=360..1480", fill=(53, 230, 255, 255), font=font)

    out = Image.alpha_composite(img, overlay).convert("RGB")
    dst_png.parent.mkdir(parents=True, exist_ok=True)
    out.save(dst_png)


def export_qa_stills(
    frames_dir: Path,
    cover_png: Path,
    meta: dict[str, Any],
    fps: int,
    total_duration: float,
    qa_dir: Path,
) -> list[str]:
    """Copy keyframe PNGs + create 4:5 grid-crop overlay previews for visual QA."""
    qa_dir.mkdir(parents=True, exist_ok=True)
    eggs = meta["easter_eggs"]
    n_frames = int(round(total_duration * fps))
    first_wipe = find_first_wipeout_vid_sec(meta)

    picks = [
        ("01_frame0_pick_color.png", 0),
        ("02_countdown_3.png", min(n_frames - 1, int(round(0.25 * fps)))),
        ("03_pluto_impact.png", min(n_frames - 1, int(round((float(eggs["pluto"]["impact_sec"]) + PRELAUNCH_SEC + 0.08) * fps)))),
        ("04_beat_67_seesaw.png", min(n_frames - 1, int(round((float(eggs["beat_67"]["time_sec"]) + PRELAUNCH_SEC + 0.14) * fps)))),
        ("05_gold_eliminated.png", min(n_frames - 1, int(round((first_wipe + 0.22) * fps)))),
        ("06_near_miss.png", min(n_frames - 1, int(round((float(eggs["near_miss"]["time_sec"]) + PRELAUNCH_SEC + 0.10) * fps)))),
        ("07_winner_share_bait.png", min(n_frames - 1, int(round(14.20 * fps)))),
    ]

    exported: list[str] = []
    for name, f_idx in picks:
        src = frames_dir / f"frame_{f_idx:05d}.png"
        dst = qa_dir / name
        if src.exists():
            shutil.copy2(src, dst)
            exported.append(str(dst))

    make_grid_overlay(cover_png, qa_dir / "08_grid_overlay_cover.png", "COVER (PICK YOUR COLOR)")
    exported.append(str(qa_dir / "08_grid_overlay_cover.png"))

    f_win = frames_dir / f"frame_{min(n_frames - 1, int(round(14.20 * fps))):05d}.png"
    if f_win.exists():
        make_grid_overlay(f_win, qa_dir / "09_grid_overlay_winner.png", "WINNER SHARE-BAIT")
        exported.append(str(qa_dir / "09_grid_overlay_winner.png"))

    return exported


def main() -> None:
    parser = argparse.ArgumentParser(description="Render 15.20s 200-planet binary-star Instagram Reel")
    parser.add_argument("--fps", type=int, default=60, choices=[30, 60], help="Target FPS (default 60)")
    parser.add_argument("--workers", type=int, default=min(4, os.cpu_count() or 2), help="Parallel Playwright workers")
    parser.add_argument("--qa-dir", type=str, default="", help="Optional directory to save QA keyframes & overlays")
    args = parser.parse_args()

    events_path = SCRIPT_DIR / "events.json"
    payload_path = SCRIPT_DIR / "sim_payload.json"
    mix_full_wav = SCRIPT_DIR / "audio" / "mix_full.wav"
    mix_ig_wav = SCRIPT_DIR / "audio" / "mix_ig_music.wav"

    if not events_path.exists() or not payload_path.exists():
        raise FileNotFoundError("Missing simulation outputs. Run simulate.py first.")
    if not mix_full_wav.exists() or not mix_ig_wav.exists():
        raise FileNotFoundError("Missing mastered audio. Run build_audio.py first.")

    meta = json.loads(events_path.read_text(encoding="utf-8"))
    total_duration = round(PRELAUNCH_SEC + float(meta["duration_sec"]), 4)  # 15.20s

    httpd, port = start_static_server(SCRIPT_DIR)
    scene_url = f"http://127.0.0.1:{port}/scene.html"
    frames_dir = SCRIPT_DIR / "_frames_tmp"

    try:
        bench = audit_and_render_cover(scene_url, meta, OUT_COVER_DEFAULT)
        fps = args.fps
        est_60_sec = (total_duration * 60 * bench["per_frame_sec"]) / max(1, args.workers) * 1.18
        if fps == 60 and est_60_sec > 330.0:
            print(f"[fps] Projected 60 FPS runtime {est_60_sec:.0f}s > 330s; falling back to 30 FPS.")
            fps = 30
        else:
            print(f"[fps] Locking {fps} FPS ({int(round(total_duration * fps))} frames, projected ~{est_60_sec:.0f}s across {args.workers} workers)")

        n_frames = int(round(total_duration * fps))
        if frames_dir.exists():
            shutil.rmtree(frames_dir)
        frames_dir.mkdir(parents=True, exist_ok=True)

        chunks: list[list[int]] = [[] for _ in range(args.workers)]
        for fi in range(n_frames):
            chunks[fi % args.workers].append(fi)

        t_ren0 = time.monotonic()
        all_errors: list[str] = []
        with ProcessPoolExecutor(max_workers=args.workers) as pool:
            futs = [
                pool.submit(_render_chunk, wid, chunk, scene_url, str(frames_dir), fps)
                for wid, chunk in enumerate(chunks)
                if chunk
            ]
            for fut in as_completed(futs):
                res = fut.result()
                all_errors.extend(res["errors"])
                print(f"[render] Worker {res['worker_id']} finished {res['count']} frames in {res['elapsed']}s")

        if all_errors:
            raise RuntimeError("Console errors during frame render:\n" + "\n".join(all_errors[:10]))

        print(f"[render] Rendered all {n_frames} frames @ {fps} FPS in {time.monotonic() - t_ren0:.1f}s")

        encode_dual_mp4s(frames_dir, mix_full_wav, mix_ig_wav, OUT_FULL_DEFAULT, OUT_IG_DEFAULT, fps)

        if args.qa_dir:
            qa_exported = export_qa_stills(frames_dir, OUT_COVER_DEFAULT, meta, fps, total_duration, Path(args.qa_dir))
            print(f"[qa] Exported {len(qa_exported)} QA images to {args.qa_dir}")

        v_full = verify_mp4(OUT_FULL_DEFAULT)
        v_ig = verify_mp4(OUT_IG_DEFAULT)
        print("\n=== VERIFICATION REPORT ===")
        print(json.dumps({"fps": fps, "full": v_full, "ig_music": v_ig, "cover": str(OUT_COVER_DEFAULT)}, indent=2))
    finally:
        httpd.shutdown()
        if frames_dir.exists():
            shutil.rmtree(frames_dir)
            print("[cleanup] Removed temporary frame PNG directory.")


if __name__ == "__main__":
    main()
