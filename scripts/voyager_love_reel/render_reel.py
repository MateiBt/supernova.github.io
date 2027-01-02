#!/usr/bin/env python3
"""End-to-End 9:16 Vertical Short Film Renderer, Cover Exporter & QA Sheet Generator
for "Voyager 1 — Carl Sagan & Ann Druyan (1977)".

Exports 4 exact deliverables to exports/reels/:
  1. exports/reels/voyager_love_full.mp4      (1080x1920, 30 FPS, H.264 High, Voice + DSP + Ducked Music)
  2. exports/reels/voyager_love_ig_native.mp4 (1080x1920, 30 FPS, -c:v copy, Voice + DSP ONLY)
  3. exports/reels/voyager_love_cover.png     (1080x1920 photogenic cover strictly in x=110..890, y=470..1320)
  4. exports/reels/voyager_love_qa_sheet.png  (12 extracted MP4 frames w/ red dashed IG safe-zone + 1080x1350 4:5 cover crop)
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
import subprocess
import sys
import threading
import time
from concurrent.futures import ProcessPoolExecutor, as_completed
from pathlib import Path
from typing import Any

import numpy as np
from PIL import Image, ImageDraw, ImageFont

SCRIPT_DIR = Path(__file__).resolve().parent
REPO_ROOT = SCRIPT_DIR.parent.parent
BUILD_DIR = SCRIPT_DIR / "_build"
EXPORTS_DIR = REPO_ROOT / "exports" / "reels"
ALIGNMENT_JSON = SCRIPT_DIR / "alignment.json"

OUT_FULL_MP4 = EXPORTS_DIR / "voyager_love_full.mp4"
OUT_IG_MP4 = EXPORTS_DIR / "voyager_love_ig_native.mp4"
OUT_COVER_PNG = EXPORTS_DIR / "voyager_love_cover.png"
OUT_QA_SHEET = EXPORTS_DIR / "voyager_love_qa_sheet.png"

WIDTH = 1080
HEIGHT = 1920
FPS = 30
RECYCLE_EVERY = 150


class _QuietHandler(http.server.SimpleHTTPRequestHandler):
    def log_message(self, format: str, *args: Any) -> None:  # noqa: A002
        pass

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


def _render_frame_chunk(
    worker_id: int,
    frame_indices: list[int],
    scene_url: str,
    alignment: dict[str, Any],
    frames_dir: str,
    fps: int = FPS,
    recycle_every: int = RECYCLE_EVERY,
) -> dict[str, Any]:
    """Deterministic Playwright Chromium 2D Canvas frame worker with periodic browser recycle."""
    from playwright.sync_api import sync_playwright

    out_dir = Path(frames_dir)
    errors: list[str] = []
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
            page.on("pageerror", lambda err: errors.append(f"pageerror: {err}"))
            page.on(
                "console",
                lambda msg: errors.append(f"console.{msg.type}: {msg.text}") if msg.type == "error" else None,
            )

            page.goto(f"{scene_url}?render=1", wait_until="load", timeout=40_000)
            page.wait_for_function("() => window.__SCENE_READY__ === true", timeout=25_000)
            page.evaluate("(tl) => { window.__TIMELINE__ = tl; }", alignment)

            for frame_num in batch:
                t_sec = frame_num / float(fps)
                out_path = out_dir / f"frame_{frame_num:05d}.png"
                b64 = page.evaluate(
                    """(t) => {
                        window.renderFrame(t, window.__TIMELINE__);
                        return document.getElementById('stage').toDataURL('image/png').split(',')[1];
                    }""",
                    t_sec,
                )
                out_path.write_bytes(base64.b64decode(b64))
                rendered += 1

                if rendered % 120 == 0 or rendered == len(frame_indices):
                    elapsed = time.monotonic() - t0
                    print(
                        f"[worker {worker_id}] {rendered}/{len(frame_indices)} frames "
                        f"({rendered / max(elapsed, 1e-6):.2f} fps)",
                        flush=True,
                    )
            browser.close()

    return {
        "worker_id": worker_id,
        "count": len(frame_indices),
        "elapsed": round(time.monotonic() - t0, 2),
        "errors": errors,
    }


def render_cover(scene_url: str, out_cover_png: Path) -> None:
    """Render dedicated 1080x1920 photogenic cover PNG."""
    from playwright.sync_api import sync_playwright

    out_cover_png.parent.mkdir(parents=True, exist_ok=True)
    errors: list[str] = []

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True, args=["--disable-dev-shm-usage", "--no-sandbox"])
        page = browser.new_page(viewport={"width": WIDTH, "height": HEIGHT}, device_scale_factor=1)
        page.on("pageerror", lambda err: errors.append(f"pageerror: {err}"))
        page.on(
            "console",
            lambda msg: errors.append(f"console.{msg.type}: {msg.text}") if msg.type == "error" else None,
        )
        page.goto(f"{scene_url}?mode=cover", wait_until="load", timeout=40_000)
        page.wait_for_function("() => window.__SCENE_READY__ === true", timeout=25_000)
        b64 = page.evaluate(
            """() => {
                window.renderCover();
                return document.getElementById('stage').toDataURL('image/png').split(',')[1];
            }"""
        )
        out_cover_png.write_bytes(base64.b64decode(b64))
        browser.close()

    if errors:
        raise RuntimeError("Console errors during cover render:\n" + "\n".join(errors))
    print(f"[cover] Rendered {out_cover_png.relative_to(REPO_ROOT)} ({out_cover_png.stat().st_size / 1024:.1f} KB)")


def verify_frame0_bright(frame0_png: Path) -> dict[str, float]:
    """Hard gate: Frame 0 (t=0.000s) MUST be bright, high-contrast, with ZERO black fade-in."""
    arr = np.asarray(Image.open(frame0_png).convert("RGB"), dtype=np.float64)
    # Check both upper headline ROI (y=410..630) and Golden Record + EEG ROI (y=820..1360)
    head_roi = arr[410:630, 120:880, :]
    hero_roi = arr[820:1360, 180:820, :]
    stats = {
        "headline_p98": round(float(np.percentile(head_roi, 98)), 1),
        "hero_mean": round(float(hero_roi.mean()), 1),
        "hero_std": round(float(hero_roi.std()), 1),
        "hero_p95": round(float(np.percentile(hero_roi, 95)), 1),
    }
    print(f"[frame0-gate] t=0.000s stats: {stats}")
    assert stats["headline_p98"] >= 180.0, f"Frame 0 headline faded/dim! {stats}"
    assert stats["hero_mean"] >= 26.0 and stats["hero_p95"] >= 140.0, f"Frame 0 Golden Record dim/black! {stats}"
    return stats


def compile_dual_mp4s(
    frames_dir: Path,
    mix_full_wav: Path,
    mix_ig_wav: Path,
    out_full_mp4: Path,
    out_ig_mp4: Path,
) -> None:
    """Single H.264 High Profile encode + stream-copied IG native mux."""
    out_full_mp4.parent.mkdir(parents=True, exist_ok=True)
    out_ig_mp4.parent.mkdir(parents=True, exist_ok=True)

    cmd_full = [
        "ffmpeg", "-y", "-hide_banner",
        "-framerate", str(FPS),
        "-i", str(frames_dir / "frame_%05d.png"),
        "-i", str(mix_full_wav),
        "-c:v", "libx264",
        "-profile:v", "high",
        "-level:v", "4.1",
        "-pix_fmt", "yuv420p",
        "-r", str(FPS),
        "-crf", "18",
        "-preset", "medium",
        "-movflags", "+faststart",
        "-c:a", "aac",
        "-profile:a", "aac_low",
        "-ar", "48000",
        "-b:a", "224k",
        "-shortest",
        str(out_full_mp4),
    ]
    print(f"[ffmpeg] Encoding {out_full_mp4.name} (1080x1920 30fps H.264 High CRF 18 + AAC-LC 224k)...")
    p1 = subprocess.run(cmd_full, capture_output=True, text=True)
    if p1.returncode != 0:
        raise RuntimeError(f"FFmpeg full encode failed:\n{p1.stderr}")
    print(f"[ffmpeg] Encoded {out_full_mp4.name} ({out_full_mp4.stat().st_size / (1024*1024):.2f} MB)")

    cmd_ig = [
        "ffmpeg", "-y", "-hide_banner",
        "-i", str(out_full_mp4),
        "-i", str(mix_ig_wav),
        "-map", "0:v:0",
        "-map", "1:a:0",
        "-c:v", "copy",
        "-c:a", "aac",
        "-profile:a", "aac_low",
        "-ar", "48000",
        "-b:a", "224k",
        "-movflags", "+faststart",
        "-shortest",
        str(out_ig_mp4),
    ]
    print(f"[ffmpeg] Muxing {out_ig_mp4.name} (-c:v copy + Voice & subtle DSP ONLY)...")
    p2 = subprocess.run(cmd_ig, capture_output=True, text=True)
    if p2.returncode != 0:
        raise RuntimeError(f"FFmpeg IG mux failed:\n{p2.stderr}")
    print(f"[ffmpeg] Muxed {out_ig_mp4.name} ({out_ig_mp4.stat().st_size / (1024*1024):.2f} MB)")


def _draw_dashed_rect(
    draw: ImageDraw.ImageDraw,
    box: tuple[int, int, int, int],
    color: tuple[int, int, int, int],
    width: int = 3,
    dash: int = 14,
    gap: int = 10,
) -> None:
    x0, y0, x1, y1 = box
    # Top & bottom edges
    for y in (y0, y1):
        x = x0
        while x < x1:
            draw.line([(x, y), (min(x + dash, x1), y)], fill=color, width=width)
            x += dash + gap
    # Left & right edges
    for x in (x0, x1):
        y = y0
        while y < y1:
            draw.line([(x, y), (x, min(y + dash, y1))], fill=color, width=width)
            y += dash + gap


def get_qa_timestamps(cues: dict[str, float]) -> list[tuple[str, float]]:
    """Return 12 mandatory key-transition + evenly distributed timestamps derived strictly from alignment.json."""
    total = float(cues["total_duration"])
    return [
        ("01 FRAME 0 HOOK", 0.000),
        ("02 S1 SUBTITLE", min(float(cues["hook_clear"]) + 1.15, float(cues["scene2_start"]) - 0.5)),
        ("03 S2 ITHACA-NYC", float(cues["cue_sagan_druyan"]) + 0.65),
        ("04 S2 ENGAGED", float(cues["cue_kissed_yet"]) + 0.55),
        ("05 S3 BELLEVUE EEG", float(cues["cue_bellevue_voice"]) + 1.15),
        ("06 S3 LOVE BLOOM", float(cues["cue_love_peak"]) + 0.65),
        ("07 S4 60:00->01:00", float(cues["cue_one_minute"]) + 0.45),
        ("08 S4 VOYAGER + U238", float(cues["cue_voyager_reveal"]) + 1.05),
        ("09 S5A PALE BLUE DOT", (float(cues["cue_carl_1996"]) + float(cues["cue_1996_end"])) * 0.5 + 0.10),
        ("10 S5B 1.00 LIGHT-DAY", float(cues["cue_26_billion"]) + 0.95),
        ("11 S6 INTERSTELLAR", float(cues["cue_single_hour"]) + 0.85),
        ("12 S6 MORSE CLOSING", min(float(cues["closing_card_start"]) + 1.45, total - 0.35)),
    ]


def build_qa_sheet(
    mp4_path: Path | None,
    preview_frames: dict[int, Path] | None,
    cover_png: Path,
    cues: dict[str, float],
    out_qa_png: Path,
) -> None:
    """Build composite voyager_love_qa_sheet.png containing:
      - 12 key frames (4 cols x 3 rows) with RED DASHED IG safe-zone rects (x=90..900, y=320..1460)
      - 1 exact 1080x1350 4:5 profile-grid crop of voyager_love_cover.png (y=285..1635)
        with a simulated 110x110px top-right Reel badge box and cover safe-zone guide (x=110..890, y=470..1340).
    """
    samples = get_qa_timestamps(cues)
    tmp_qa = BUILD_DIR / "_qa_extracted"
    tmp_qa.mkdir(parents=True, exist_ok=True)

    try:
        font_hdr = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf", 22)
        font_lbl = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf", 18)
        font_sm = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf", 15)
    except Exception:
        font_hdr = font_lbl = font_sm = ImageFont.load_default()

    # Load or extract all 12 frames at native 1080x1920, draw red dashed IG safe-zone ONLY on QA copy, then scale cleanly
    tile_w, tile_h = 360, 640  # exact 9:16 (1/3 scale of 1080x1920)
    pad = 22
    lbl_h = 34
    cols, rows = 4, 3

    grid_w = cols * tile_w + (cols + 1) * pad
    grid_h = rows * (tile_h + lbl_h) + (rows + 1) * pad

    # Right column: 1080x1350 4:5 cover crop displayed cleanly at 720x900 (2/3 scale, ultra-legible!)
    cov_disp_w, cov_disp_h = 720, 900
    header_h = 72
    total_w = grid_w + cov_disp_w + pad * 2
    total_h = header_h + max(grid_h, cov_disp_h + 180) + pad

    sheet = Image.new("RGB", (total_w, total_h), (10, 12, 18))
    sdraw = ImageDraw.Draw(sheet)

    src_note = mp4_path.name if mp4_path else "PRE-ENCODE PREVIEW"
    sdraw.text(
        (pad, 22),
        f"VOYAGER 1 LOVE REEL — QA SHEET ({src_note}) | RED DASHED: IG SAFE ZONE x=90..900, y=320..1460 | RIGHT: 4:5 COVER CROP",
        fill=(245, 214, 138),
        font=font_hdr,
    )

    for idx, (label, t_sec) in enumerate(samples):
        if mp4_path is not None:
            fr_png = tmp_qa / f"qa_{idx:02d}.png"
            subprocess.run(
                [
                    "ffmpeg", "-y", "-hide_banner",
                    "-ss", f"{t_sec:.3f}",
                    "-i", str(mp4_path),
                    "-frames:v", "1",
                    str(fr_png),
                ],
                capture_output=True, text=True, check=True,
            )
            im = Image.open(fr_png).convert("RGBA")
        else:
            assert preview_frames is not None
            f_num = int(round(t_sec * FPS))
            im = Image.open(preview_frames[f_num]).convert("RGBA")

        assert im.size == (WIDTH, HEIGHT), f"Unexpected frame size {im.size}"
        ov = Image.new("RGBA", im.size, (0, 0, 0, 0))
        od = ImageDraw.Draw(ov)
        # Red dashed IG UI safe-zone rectangle (x=90..900, y=320..1460) ONLY on QA sheet copy!
        _draw_dashed_rect(od, (90, 320, 900, 1460), (255, 72, 72, 235), width=5, dash=20, gap=14)
        # Subtle right-rail & bottom-bar translucent hazard strips for instant visual inspection
        od.rectangle([(901, 0), (1080, 1920)], fill=(255, 50, 50, 26))
        od.rectangle([(0, 1461), (1080, 1920)], fill=(255, 50, 50, 26))
        od.rectangle([(0, 0), (1080, 319)], fill=(255, 50, 50, 22))
        comp = Image.alpha_composite(im, ov).convert("RGB")
        thumb = comp.resize((tile_w, tile_h), Image.Resampling.LANCZOS)

        r = idx // cols
        c = idx % cols
        x = pad + c * (tile_w + pad)
        y = header_h + pad + r * (tile_h + lbl_h + pad)
        sheet.paste(thumb, (x, y))
        sdraw.text((x + 4, y + tile_h + 6), f"{label}  (t={t_sec:.2f}s)", fill=(235, 238, 245), font=font_lbl)

    # Exact 1080x1350 4:5 profile-grid crop of voyager_love_cover.png (y = 285..1635)
    cov_full = Image.open(cover_png).convert("RGBA")
    assert cov_full.size == (WIDTH, HEIGHT), f"Cover must be 1080x1920, got {cov_full.size}"
    crop_top, crop_bot = 285, 1635
    cov_crop = cov_full.crop((0, crop_top, WIDTH, crop_bot))
    assert cov_crop.size == (1080, 1350)

    cov_ov = Image.new("RGBA", cov_crop.size, (0, 0, 0, 0))
    cd = ImageDraw.Draw(cov_ov)
    # Cover safe-zone box mapped into crop coords: x=110..890, y=(470-285)..(1340-285) = 185..1055
    _draw_dashed_rect(cd, (110, 470 - crop_top, 890, 1340 - crop_top), (255, 72, 72, 235), width=5, dash=20, gap=14)

    # Simulated 110x110px top-right IG Reel badge box inside the 1080x1350 crop!
    bx0, by0, bx1, by1 = 1080 - 110, 0, 1080, 110
    cd.rectangle([(bx0, by0), (bx1, by1)], fill=(255, 58, 86, 135), outline=(255, 120, 140, 255), width=4)
    cd.rounded_rectangle([(bx0 + 26, by0 + 28), (bx1 - 26, by1 - 28)], radius=10, outline=(255, 255, 255, 245), width=4)
    cd.line([(bx0 + 26, by0 + 46), (bx1 - 26, by1 - 64)], fill=(255, 255, 255, 245), width=3)

    cov_marked = Image.alpha_composite(cov_crop, cov_ov).convert("RGB")
    cov_thumb = cov_marked.resize((cov_disp_w, cov_disp_h), Image.Resampling.LANCZOS)

    cx = grid_w + pad
    cy = header_h + pad
    sheet.paste(cov_thumb, (cx, cy))
    sdraw.text((cx, cy + cov_disp_h + 14), "COVER 4:5 PROFILE GRID CROP (1080x1350, y=285..1635)", fill=(245, 214, 138), font=font_lbl)
    sdraw.text((cx, cy + cov_disp_h + 44), "Red dashed: Cover safe box x=110..890, y=470..1340", fill=(255, 130, 130), font=font_sm)
    sdraw.text((cx, cy + cov_disp_h + 70), "Top-right red box: Simulated 110x110px IG Reel badge", fill=(255, 130, 130), font=font_sm)

    # Also paste a smaller full 9:16 cover preview beneath the 4:5 crop to inspect full-frame balance!
    full_cov_w, full_cov_h = 360, 640
    cov_full_thumb = cov_full.convert("RGB").resize((full_cov_w, full_cov_h), Image.Resampling.LANCZOS)
    sheet.paste(cov_full_thumb, (cx + (cov_disp_w - full_cov_w) // 2, cy + cov_disp_h + 115))
    sdraw.text(
        (cx + (cov_disp_w - full_cov_w) // 2 + 24, cy + cov_disp_h + 115 + full_cov_h + 10),
        "FULL 9:16 COVER (1080x1920, CLEAN)",
        fill=(185, 198, 218),
        font=font_sm,
    )

    out_qa_png.parent.mkdir(parents=True, exist_ok=True)
    sheet.save(out_qa_png, compress_level=4)
    print(f"[qa] Built composite QA sheet -> {out_qa_png.relative_to(REPO_ROOT)} ({sheet.size[0]}x{sheet.size[1]}, {out_qa_png.stat().st_size / 1024:.1f} KB)")


def verify_final_exports(expected_duration: float) -> dict[str, Any]:
    """Hard post-encode verification gate via ffprobe + volumedetect on both MP4s + cover PNG."""
    def _probe(path: Path) -> dict[str, Any]:
        p = subprocess.run(
            ["ffprobe", "-v", "error", "-show_format", "-show_streams", "-of", "json", str(path)],
            capture_output=True, text=True, check=True,
        )
        return json.loads(p.stdout)

    def _vol(path: Path) -> dict[str, float]:
        p = subprocess.run(
            ["ffmpeg", "-hide_banner", "-i", str(path), "-af", "volumedetect", "-f", "null", "-"],
            capture_output=True, text=True, check=True,
        )
        m_mean = re.search(r"mean_volume:\s*([-0-9.]+)\s*dB", p.stderr)
        m_max = re.search(r"max_volume:\s*([-0-9.]+)\s*dB", p.stderr)
        assert m_mean and m_max, f"volumedetect failed for {path}:\n{p.stderr}"
        return {"mean_volume_db": float(m_mean.group(1)), "max_volume_db": float(m_max.group(1))}

    summary: dict[str, Any] = {}
    for key, mp4 in [("voyager_love_full", OUT_FULL_MP4), ("voyager_love_ig_native", OUT_IG_MP4)]:
        info = _probe(mp4)
        vs = [s for s in info["streams"] if s["codec_type"] == "video"]
        as_ = [s for s in info["streams"] if s["codec_type"] == "audio"]
        assert len(vs) == 1 and len(as_) == 1, f"{mp4.name}: expected 1 video + 1 audio stream"
        v, a = vs[0], as_[0]
        assert int(v["width"]) == WIDTH and int(v["height"]) == HEIGHT
        assert v["codec_name"] == "h264" and v["pix_fmt"] == "yuv420p"
        assert "High" in str(v.get("profile", "")), f"Expected H.264 High profile, got {v.get('profile')}"
        assert a["codec_name"] == "aac" and int(a["sample_rate"]) == 48000
        a_kbps = int(a.get("bit_rate", 0)) / 1000.0
        assert a_kbps >= 192.0, f"AAC bitrate below hard gate 192 kbps: {a_kbps:.1f} kbps"
        dur = float(info["format"]["duration"])
        assert abs(dur - expected_duration) <= 0.20, f"Duration drift: {dur:.3f}s vs {expected_duration:.3f}s"

        vd = _vol(mp4)
        assert vd["max_volume_db"] <= -1.0, f"HARD GATE FAIL {mp4.name}: max_volume {vd['max_volume_db']} > -1.0 dB"
        assert -19.0 <= vd["mean_volume_db"] <= -12.0, (
            f"HARD GATE FAIL {mp4.name}: mean_volume {vd['mean_volume_db']} outside [-19, -12] dB"
        )

        summary[key] = {
            "file": str(mp4.relative_to(REPO_ROOT)),
            "size_mb": round(mp4.stat().st_size / (1024 * 1024), 2),
            "width": int(v["width"]),
            "height": int(v["height"]),
            "fps": v.get("r_frame_rate"),
            "video_codec": f"{v['codec_name']} ({v.get('profile')})",
            "pix_fmt": v["pix_fmt"],
            "nb_frames": int(v.get("nb_frames", 0)),
            "duration_sec": round(dur, 3),
            "audio_codec": f"{a['codec_name']} ({a.get('profile')})",
            "audio_sample_rate": int(a["sample_rate"]),
            "audio_channels": int(a["channels"]),
            "audio_kbps": round(a_kbps, 1),
            "volumedetect": vd,
        }
        print(
            f"[verify] {mp4.name}: {v['width']}x{v['height']} @ {v.get('r_frame_rate')} | "
            f"{v['codec_name']} {v.get('profile')} {v['pix_fmt']} | {dur:.3f}s ({summary[key]['size_mb']} MB) | "
            f"AAC {a['sample_rate']}Hz {a_kbps:.0f}k | mean={vd['mean_volume_db']:.1f} dB, max={vd['max_volume_db']:.1f} dB PASS"
        )

    cov = Image.open(OUT_COVER_PNG)
    assert cov.size == (WIDTH, HEIGHT)
    summary["voyager_love_cover"] = {
        "file": str(OUT_COVER_PNG.relative_to(REPO_ROOT)),
        "width": cov.size[0],
        "height": cov.size[1],
        "size_kb": round(OUT_COVER_PNG.stat().st_size / 1024, 1),
    }

    qa = Image.open(OUT_QA_SHEET)
    summary["voyager_love_qa_sheet"] = {
        "file": str(OUT_QA_SHEET.relative_to(REPO_ROOT)),
        "width": qa.size[0],
        "height": qa.size[1],
        "size_kb": round(OUT_QA_SHEET.stat().st_size / 1024, 1),
    }

    (BUILD_DIR / "export_verify.json").write_text(json.dumps(summary, indent=2), encoding="utf-8")
    return summary


def main() -> None:
    parser = argparse.ArgumentParser(description="Render Voyager 1 Love Story vertical Reel, Cover & QA Sheet.")
    parser.add_argument("--workers", type=int, default=4, help="Parallel Playwright Chromium workers")
    parser.add_argument("--skip-audio", action="store_true", help="Reuse existing alignment.json and mastered WAVs")
    parser.add_argument("--preview-only", action="store_true", help="Render only 12 key preview frames + cover + QA sheet")
    parser.add_argument("--resume", action="store_true", help="Skip already rendered PNG frames")
    parser.add_argument("--keep-temp", action="store_true", help="Keep _build temporary frames/WAVs after render")
    args = parser.parse_args()

    sys.path.insert(0, str(SCRIPT_DIR))
    mix_full_wav = BUILD_DIR / "mix_full.wav"
    mix_ig_wav = BUILD_DIR / "mix_ig_native.wav"

    if not (args.skip_audio and ALIGNMENT_JSON.exists() and mix_full_wav.exists() and mix_ig_wav.exists()):
        import align_audio
        import build_audio
        align_audio.build_alignment()
        build_audio.build_audio()

    alignment = json.loads(ALIGNMENT_JSON.read_text(encoding="utf-8"))
    cues = alignment["cues"]
    total_duration = float(cues["total_duration"])
    total_frames = int(math.ceil(total_duration * FPS))

    httpd, port = start_static_server(SCRIPT_DIR)
    scene_url = f"http://127.0.0.1:{port}/scene.html"

    try:
        # 1. Render dedicated photogenic 1080x1920 cover
        render_cover(scene_url, OUT_COVER_PNG)

        # 2. Optional fast 12-frame visual preview before full render
        if args.preview_only:
            prev_dir = BUILD_DIR / "preview_frames"
            prev_dir.mkdir(parents=True, exist_ok=True)
            samples = get_qa_timestamps(cues)
            frame_nums = sorted({int(round(t * FPS)) for _, t in samples})
            res = _render_frame_chunk(0, frame_nums, scene_url, alignment, str(prev_dir), FPS)
            if res["errors"]:
                raise RuntimeError("Preview console errors:\n" + "\n".join(res["errors"]))
            verify_frame0_bright(prev_dir / "frame_00000.png")
            fmap = {fn: prev_dir / f"frame_{fn:05d}.png" for fn in frame_nums}
            build_qa_sheet(None, fmap, OUT_COVER_PNG, cues, OUT_QA_SHEET)
            return

        # 3. Full 30 FPS deterministic render across parallel Playwright Chromium workers
        frames_dir = BUILD_DIR / "frames"
        if not args.resume and frames_dir.exists():
            shutil.rmtree(frames_dir)
        frames_dir.mkdir(parents=True, exist_ok=True)

        pending = [
            f for f in range(total_frames)
            if not (args.resume and (frames_dir / f"frame_{f:05d}.png").exists() and (frames_dir / f"frame_{f:05d}.png").stat().st_size > 1000)
        ]
        n_workers = max(1, min(args.workers, os.cpu_count() or 2))
        print(f"[render] Rendering {len(pending)}/{total_frames} frames ({total_duration:.3f}s @ {FPS} FPS) across {n_workers} workers...")

        chunks: list[list[int]] = [[] for _ in range(n_workers)]
        for i, fn in enumerate(pending):
            chunks[i % n_workers].append(fn)

        t0 = time.monotonic()
        all_errors: list[str] = []
        if pending:
            with ProcessPoolExecutor(max_workers=n_workers) as pool:
                futs = [
                    pool.submit(_render_frame_chunk, wid, ch, scene_url, alignment, str(frames_dir), FPS, RECYCLE_EVERY)
                    for wid, ch in enumerate(chunks) if ch
                ]
                for fut in as_completed(futs):
                    res = fut.result()
                    all_errors.extend(res["errors"])

        if all_errors:
            raise RuntimeError("Console/page errors during frame render:\n" + "\n".join(all_errors[:10]))

        print(f"[render] Finished {total_frames} frames in {time.monotonic() - t0:.1f}s")
        verify_frame0_bright(frames_dir / "frame_00000.png")

        # 4. Compile dual MP4 deliverables
        compile_dual_mp4s(frames_dir, mix_full_wav, mix_ig_wav, OUT_FULL_MP4, OUT_IG_MP4)

        # 5. Build mandatory QA sheet extracted directly from final voyager_love_full.mp4
        build_qa_sheet(OUT_FULL_MP4, None, OUT_COVER_PNG, cues, OUT_QA_SHEET)

        # 6. Enforce all ffprobe + volumedetect hard gates
        verify_final_exports(total_duration)

    finally:
        httpd.shutdown()
        httpd.server_close()

    if not args.keep_temp and BUILD_DIR.exists():
        # Remove bulky PNG frames after full render while keeping lightweight audit JSON if desired
        frames_d = BUILD_DIR / "frames"
        if frames_d.exists():
            shutil.rmtree(frames_d)


if __name__ == "__main__":
    main()
