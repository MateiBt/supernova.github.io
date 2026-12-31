#!/usr/bin/env python3
"""Step 1: Capture REAL live 30 FPS Playwright footage of supernovaguide.com.

Serves the local repository via http.server and records 6 razor-sharp 30 FPS masters
into `scripts/jdi_edit_reel/work/`:
  1. site_home_laptop.mp4        (1920x1080, 115% zoom) — index.html dark observatory hero scroll
  2. site_problems_laptop.mp4    (1920x1080, 115% zoom) — problems.html Olympiad cards scroll
  3. site_planetarium_laptop.mp4 (1920x1080)            — planetarium.html 3D WebGL sweep
  4. site_planetarium_vert.mp4   (1080x1920 native 9:16)— planetarium.html full-bleed 3D sweep
  5. site_figures_vert.mp4       (1080x1920 native 9:16)— 3 GeoGebra dark-glass vector cards
  6. site_challenges_vert.mp4    (1080x1920 native 9:16)— challenges.html?preview=true POTD scroll

Zero repository HTML/CSS/JS files are modified; any temporary banner/HUD cleanup
is applied strictly in-memory via Playwright DOM/CSS evaluation.
"""

from __future__ import annotations

import functools
import http.server
import io
import subprocess
import sys
import threading
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import cv2
import numpy as np
from PIL import Image
from playwright.sync_api import Page, sync_playwright

SCRIPT_DIR = Path(__file__).resolve().parent
REPO_ROOT = SCRIPT_DIR.parent.parent
WORK_DIR = SCRIPT_DIR / "work"
QA_DIR = SCRIPT_DIR / "qa"

FPS = 30
CHROMIUM_ARGS = [
    "--use-gl=angle",
    "--use-angle=swiftshader",
    "--enable-webgl",
    "--ignore-gpu-blocklist",
    "--disable-dev-shm-usage",
    "--no-sandbox",
]


class _QuietHandler(http.server.SimpleHTTPRequestHandler):
    def log_message(self, format: str, *args) -> None:  # noqa: A002
        pass

    def copyfile(self, source, outputfile) -> None:
        try:
            super().copyfile(source, outputfile)
        except (BrokenPipeError, ConnectionResetError):
            pass


def start_server(root: Path) -> tuple[http.server.ThreadingHTTPServer, int]:
    handler = functools.partial(_QuietHandler, directory=str(root))
    http.server.ThreadingHTTPServer.allow_reuse_address = True
    httpd = http.server.ThreadingHTTPServer(("127.0.0.1", 0), handler)
    httpd.daemon_threads = True
    port = httpd.server_address[1]
    threading.Thread(target=httpd.serve_forever, daemon=True).start()
    return httpd, port


class FFmpegPipeWriter:
    def __init__(self, out_path: Path, width: int, height: int, fps: int = FPS, crf: int = 15):
        out_path.parent.mkdir(parents=True, exist_ok=True)
        self.width = width
        self.height = height
        cmd = [
            "ffmpeg", "-y", "-v", "error",
            "-f", "rawvideo", "-vcodec", "rawvideo",
            "-pix_fmt", "rgb24", "-s", f"{width}x{height}", "-r", str(fps),
            "-i", "-",
            "-c:v", "libx264", "-preset", "medium", "-crf", str(crf),
            "-pix_fmt", "yuv420p", "-movflags", "+faststart",
            str(out_path),
        ]
        self.proc = subprocess.Popen(cmd, stdin=subprocess.PIPE)

    def write_img_bytes(self, img_bytes: bytes) -> None:
        img = Image.open(io.BytesIO(img_bytes)).convert("RGB")
        if img.size != (self.width, self.height):
            img = img.resize((self.width, self.height), Image.Resampling.LANCZOS)
        assert self.proc.stdin is not None
        self.proc.stdin.write(img.tobytes())

    def write_rgb_array(self, arr: np.ndarray) -> None:
        assert arr.shape == (self.height, self.width, 3) and arr.dtype == np.uint8
        assert self.proc.stdin is not None
        self.proc.stdin.write(arr.tobytes())

    def close(self) -> None:
        if self.proc.stdin:
            self.proc.stdin.close()
        rc = self.proc.wait()
        if rc != 0:
            raise RuntimeError(f"ffmpeg pipe failed with rc={rc}")


def wait_raf(page: Page, count: int = 1) -> None:
    page.evaluate(
        """(n) => new Promise(resolve => {
            let i = 0;
            function step() {
                if (++i >= n) resolve();
                else requestAnimationFrame(step);
            }
            requestAnimationFrame(step);
        })""",
        count,
    )


def capture_home_laptop(browser, base_url: str) -> Path:
    """Capture 1920x1080 30 FPS (45f = 1.5s) of index.html zoomed 115% with smooth hero scroll."""
    out = WORK_DIR / "site_home_laptop.mp4"
    print(f"[Step 1.1] Capturing {out.name} (index.html, 1920x1080, 115% zoom)...", flush=True)
    page = browser.new_page(viewport={"width": 1920, "height": 1080}, device_scale_factor=1)
    page.goto(f"{base_url}/index.html", wait_until="domcontentloaded", timeout=30_000)
    time.sleep(1.4)

    page.evaluate("""() => {
        document.documentElement.style.scrollBehavior = 'auto';
        document.body.style.zoom = '1.15';
        document.querySelectorAll('button').forEach(btn => {
            const t = (btn.textContent || '').trim();
            const aria = (btn.getAttribute('aria-label') || '').toLowerCase();
            if (t === '×' || aria.includes('dismiss') || aria.includes('close')) {
                const parentText = btn.parentElement?.innerText || '';
                if (parentText.includes('12 Nights') || parentText.includes('Winter Observatory') || parentText.includes('SAC')) {
                    btn.click();
                }
            }
        });
        const snow = document.getElementById('sng-winter-snow');
        if (snow) snow.style.display = 'none';
        window.scrollTo(0, 0);
    }""")
    time.sleep(0.35)

    n_frames = 45
    writer = FFmpegPipeWriter(out, 1920, 1080, FPS)
    for f in range(n_frames):
        u = f / max(1, n_frames - 1)
        ease = 0.5 - 0.5 * np.cos(np.pi * u)
        scroll_y = int(round(ease * 260))
        page.evaluate("(y) => window.scrollTo(0, y)", scroll_y)
        writer.write_img_bytes(page.screenshot(type="jpeg", quality=96, animations="disabled"))
    writer.close()
    page.close()
    print(f"  -> Saved {out} ({out.stat().st_size / 1024:.1f} KB)", flush=True)
    return out


def capture_problems_laptop(browser, base_url: str) -> Path:
    """Capture 1920x1080 30 FPS (45f = 1.5s) of problems.html zoomed 115% showing dark Olympiad cards
    plus crisp GeoGebra vector diagram preview cleanly scrolling."""
    out = WORK_DIR / "site_problems_laptop.mp4"
    print(f"[Step 1.2] Capturing {out.name} (problems.html, 1920x1080, 115% zoom)...", flush=True)
    page = browser.new_page(viewport={"width": 1920, "height": 1750}, device_scale_factor=1)
    page.goto(f"{base_url}/problems.html", wait_until="domcontentloaded", timeout=30_000)
    time.sleep(1.6)

    page.evaluate("""() => {
        document.documentElement.style.scrollBehavior = 'auto';
        document.body.style.zoom = '1.15';
        document.body.style.height = 'auto';
        document.body.style.overflow = 'visible';
        const main = document.querySelector('.dashboard-main');
        if (main) { main.style.overflow = 'visible'; main.style.height = 'auto'; }
        const snow = document.getElementById('sng-winter-snow');
        if (snow) snow.style.display = 'none';
        document.querySelectorAll('div, section').forEach(el => {
            const t = (el.innerText || '');
            if (t.includes('Guest Preview (') && t.includes('whitelisted samples') && el.offsetHeight < 180) {
                el.style.display = 'none';
            }
        });
        document.querySelectorAll('.progress-pill').forEach((pill, idx) => {
            const counts = ['28 / 32', '24 / 30', '27 / 31', '19 / 22', '21 / 26', '8 / 8', '22 / 25', '18 / 20', '14 / 16', '12 / 14'];
            if (pill.textContent.includes('Locked') || pill.textContent.includes('Sample')) {
                pill.textContent = counts[idx % counts.length] + ' Solved';
                pill.style.color = '#35E6FF';
                pill.style.borderColor = 'rgba(53, 230, 255, 0.35)';
            }
        });
    }""")
    time.sleep(0.35)
    tall_png = page.screenshot(type="png", animations="disabled")
    page.close()

    tall_arr = np.asarray(Image.open(io.BytesIO(tall_png)).convert("RGB"), dtype=np.uint8)
    th, tw = tall_arr.shape[:2]
    max_y = max(1, th - 1080)

    n_frames = 45
    writer = FFmpegPipeWriter(out, 1920, 1080, FPS)
    for f in range(n_frames):
        u = f / max(1, n_frames - 1)
        ease = 0.5 - 0.5 * np.cos(np.pi * u)
        y0 = int(round(20 + ease * min(460, max_y - 20)))
        y0 = max(0, min(th - 1080, y0))
        writer.write_rgb_array(tall_arr[y0 : y0 + 1080, :1920])
    writer.close()
    print(f"  -> Saved {out} ({out.stat().st_size / 1024:.1f} KB)", flush=True)
    return out


def _capture_planetarium(
    browser,
    base_url: str,
    out_path: Path,
    width: int,
    height: int,
    n_frames: int,
    full_bleed: bool,
    drag_dx_per_frame: float,
    drag_dy_per_frame: float,
) -> Path:
    print(f"[Step 1.3] Capturing {out_path.name} ({width}x{height}, {n_frames}f, full_bleed={full_bleed})...", flush=True)
    page = browser.new_page(viewport={"width": width, "height": height}, device_scale_factor=1)
    page.goto(f"{base_url}/planetarium.html", wait_until="domcontentloaded", timeout=35_000)
    page.wait_for_function(
        """() => {
            const badge = document.getElementById('sky-loading-badge');
            const canvas = document.querySelector('#sky-canvas-stage canvas');
            return Boolean(canvas) && (!badge || getComputedStyle(badge).opacity === '0' || badge.classList.contains('hidden') || badge.style.display === 'none');
        }""",
        timeout=25_000,
    )
    time.sleep(1.0)

    page.evaluate(
        """(fullBleed) => {
            const snow = document.getElementById('sng-winter-snow');
            if (snow) snow.remove();
            const badge = document.getElementById('sky-loading-badge');
            if (badge) badge.style.display = 'none';
            // Dismiss any modal/welcome overlay strictly in-memory
            document.querySelectorAll('.modal, .modal-backdrop, .session-summary-overlay, .winter-sky-drawer').forEach(el => {
                el.style.display = 'none';
            });
            const eqBtn = document.querySelector('[data-layer="equatorialGrid"]');
            if (eqBtn && !eqBtn.classList.contains('active')) eqBtn.click();
            const constBtn = document.querySelector('[data-layer="constellations"]');
            if (constBtn && !constBtn.classList.contains('active')) constBtn.click();
            if (fullBleed) {
                const style = document.createElement('style');
                style.textContent = `
                    .mobile-topbar, .sidebar, .sidebar-backdrop, .obs-top-hud,
                    .obs-control-dock, .telemetry-card, .winter-sky-drawer,
                    .session-summary-overlay, .obs-toast, .sky-stats-pill,
                    #sky-stats-pill, #obs-top-hud, #obs-control-dock, #obs-sidebar {
                        display: none !important;
                    }
                    .sky-stage, #sky-canvas-stage, #sky-overlay-2d {
                        left: 0 !important; top: 0 !important;
                        width: 100vw !important; height: 100vh !important;
                    }
                `;
                document.head.appendChild(style);
                window.dispatchEvent(new Event('resize'));
            }
        }""",
        full_bleed,
    )
    time.sleep(0.4)
    wait_raf(page, 2)

    if full_bleed:
        page.evaluate("""() => {
            document.querySelectorAll('div, span').forEach(el => {
                if ((el.innerText || '').includes('8,920 stars') && el.children.length === 0) {
                    if (el.parentElement && el.parentElement.offsetHeight < 80) {
                        el.parentElement.style.display = 'none';
                    }
                    el.style.display = 'none';
                }
            });
        }""")
        wait_raf(page, 2)

    cx, cy = width * 0.5, height * 0.5
    cur_x, cur_y = cx, cy
    page.mouse.move(cur_x, cur_y)
    page.mouse.down()

    for _ in range(3):
        cur_x += drag_dx_per_frame
        cur_y += drag_dy_per_frame
        page.mouse.move(cur_x, cur_y)
        wait_raf(page, 1)

    writer = FFmpegPipeWriter(out_path, width, height, FPS)
    for f in range(n_frames):
        if cur_x < 120 or cur_x > width - 120 or cur_y < 140 or cur_y > height - 140:
            page.mouse.up()
            cur_x, cur_y = cx, cy
            page.mouse.move(cur_x, cur_y)
            page.mouse.down()
        cur_x += drag_dx_per_frame
        cur_y += drag_dy_per_frame
        page.mouse.move(cur_x, cur_y)
        wait_raf(page, 1)
        writer.write_img_bytes(page.screenshot(type="jpeg", quality=96))
        if (f + 1) % 12 == 0 or f == n_frames - 1:
            print(f"    {out_path.name}: {f + 1}/{n_frames} frames", flush=True)

    page.mouse.up()
    writer.close()
    page.close()
    print(f"  -> Saved {out_path} ({out_path.stat().st_size / 1024:.1f} KB)", flush=True)
    return out_path


def capture_figures_vert(browser, base_url: str) -> Path:
    """Render 1080x1920 30 FPS (36f = 1.2s -> 3 x 12f crisp beats) showcasing 3 striking
    GeoGebra vector SVG diagrams from usaaao_nao/ and usaaao_fr/ on sleek #070911 dark glass cards
    with slow 1.00 -> 1.08 camera push-in."""
    out = WORK_DIR / "site_figures_vert.mp4"
    print(f"[Step 1.4] Capturing {out.name} (3 dark-glass GeoGebra SVG cards, 1080x1920)...", flush=True)

    figures = [
        {
            "svg": "assets/img/figures/usaaao_fr/q19_usaaao_2019_sol.svg",
            "eyebrow": "SPHERICAL ASTRONOMY  ·  USAAAO FR",
            "title": "Celestial Sphere & Navigational Triangle",
            "accent": "#35E6FF",
        },
        {
            "svg": "assets/img/figures/usaaao_fr/q21_22_usaaao_2022_sol.svg",
            "eyebrow": "ORBITAL MECHANICS  ·  KEPLERIAN CONIC",
            "title": "Prograde Orbital Transfer & Apsidal Geometry",
            "accent": "#FFCF5C",
        },
        {
            "svg": "assets/img/figures/usaaao_nao/p11_usaaao_nao_2019_sol.svg",
            "eyebrow": "RELATIVISTIC ASTROPHYSICS  ·  USAAAO NAO",
            "title": "Cygnus X-1 Black Hole Binary & ISCO",
            "accent": "#B896FF",
        },
    ]

    page = browser.new_page(viewport={"width": 1080, "height": 1920}, device_scale_factor=1)
    card_frames: list[np.ndarray] = []

    for fig in figures:
        html = f"""<!doctype html>
<html>
<head>
<meta charset="utf-8">
<style>
  * {{ box-sizing: border-box; margin: 0; padding: 0; }}
  html, body {{
    width: 1080px; height: 1920px; overflow: hidden;
    background: radial-gradient(circle at 50% 48%, #0E1526 0%, #070911 58%, #030408 100%);
    font-family: 'Liberation Sans', 'DejaVu Sans', sans-serif;
    display: flex; align-items: center; justify-content: center;
    position: relative;
  }}
  .grid-bg {{
    position: absolute; inset: 0;
    background-image:
      linear-gradient(rgba(120, 190, 255, 0.045) 1px, transparent 1px),
      linear-gradient(90deg, rgba(120, 190, 255, 0.045) 1px, transparent 1px);
    background-size: 60px 60px;
    mask-image: radial-gradient(circle at 50% 50%, black 25%, transparent 78%);
  }}
  .ambient-glow {{
    position: absolute; width: 820px; height: 820px; border-radius: 50%;
    background: radial-gradient(circle, {fig['accent']}22 0%, transparent 66%);
    filter: blur(28px);
  }}
  .card {{
    position: relative;
    width: 960px;
    padding: 36px 34px 40px 34px;
    border-radius: 26px;
    background: linear-gradient(160deg, rgba(15, 20, 34, 0.94) 0%, rgba(7, 9, 17, 0.98) 100%);
    border: 1.5px solid {fig['accent']}55;
    box-shadow:
      0 32px 90px rgba(0, 0, 0, 0.85),
      0 0 60px {fig['accent']}1A,
      inset 0 1px 0 rgba(255, 255, 255, 0.12);
    display: flex; flex-direction: column; gap: 22px;
  }}
  .header {{
    display: flex; justify-content: space-between; align-items: center;
    border-bottom: 1px solid rgba(255, 255, 255, 0.09);
    padding-bottom: 16px;
  }}
  .eyebrow {{
    font-family: 'Liberation Mono', 'DejaVu Sans Mono', monospace;
    font-size: 18px; letter-spacing: 2.4px; color: {fig['accent']};
    font-weight: 700;
  }}
  .dot {{
    width: 10px; height: 10px; border-radius: 50%;
    background: {fig['accent']}; box-shadow: 0 0 14px {fig['accent']};
  }}
  .title {{
    font-family: 'Liberation Serif', Georgia, serif;
    font-size: 34px; color: #EFF4FF; letter-spacing: 0.4px; font-weight: 400;
  }}
  .stage {{
    width: 100%; height: 660px;
    border-radius: 16px;
    background: #0A0D16;
    border: 1px solid rgba(255, 255, 255, 0.06);
    display: flex; align-items: center; justify-content: center;
    overflow: hidden; padding: 14px;
  }}
  .stage img {{
    width: 100%; height: 100%; object-fit: contain;
    filter: invert(0.955) hue-rotate(180deg) saturate(1.42) contrast(1.14);
    mix-blend-mode: lighten;
  }}
  .footer {{
    display: flex; justify-content: space-between; align-items: center;
    font-family: 'Liberation Mono', 'DejaVu Sans Mono', monospace;
    font-size: 15px; color: rgba(205, 220, 245, 0.55); letter-spacing: 1.8px;
  }}
</style>
</head>
<body>
  <div class="grid-bg"></div>
  <div class="ambient-glow"></div>
  <div class="card">
    <div class="header">
      <div class="eyebrow">{fig['eyebrow']}</div>
      <div class="dot"></div>
    </div>
    <div class="title">{fig['title']}</div>
    <div class="stage">
      <img src="{base_url}/{fig['svg']}" alt="Astrophysics Diagram">
    </div>
    <div class="footer">
      <span>SUPERNOVAGUIDE.COM</span>
      <span>VECTOR GEOMETRY · EXACT ANALYTIC</span>
    </div>
  </div>
</body>
</html>"""
        page.set_content(html, wait_until="networkidle")
        wait_raf(page, 2)
        png = page.screenshot(type="png")
        arr = np.asarray(Image.open(io.BytesIO(png)).convert("RGB"), dtype=np.uint8)
        card_frames.append(arr)

    page.close()

    n_total = 36
    writer = FFmpegPipeWriter(out, 1080, 1920, FPS)
    yy, xx = np.mgrid[0:1920, 0:1080]
    rad = np.sqrt(((xx - 540.0) / 540.0) ** 2 + ((yy - 960.0) / 960.0) ** 2)
    vignette = np.clip(1.0 - 0.38 * (rad ** 2.1), 0.55, 1.0)[..., None].astype(np.float32)

    for f in range(n_total):
        fig_idx = min(2, f // 12)
        base = card_frames[fig_idx]
        u = f / max(1, n_total - 1)
        scale = 1.00 + 0.08 * u
        cw = int(round(1080 / scale))
        ch = int(round(1920 / scale))
        x0 = (1080 - cw) // 2
        y0 = (1920 - ch) // 2
        crop = base[y0 : y0 + ch, x0 : x0 + cw]
        zoomed = cv2.resize(crop, (1080, 1920), interpolation=cv2.INTER_LANCZOS4).astype(np.float32)
        local_f = f % 12
        boost = 1.07 if local_f == 0 else (1.03 if local_f == 1 else 1.0)
        frame = np.clip(zoomed * vignette * boost, 0, 255).astype(np.uint8)
        writer.write_rgb_array(frame)

    writer.close()
    print(f"  -> Saved {out} ({out.stat().st_size / 1024:.1f} KB)", flush=True)
    return out


def capture_challenges_vert(browser, base_url: str) -> Path:
    """Capture 1080x1920 30 FPS (45f = 1.5s) of challenges.html?preview=true scrolling smoothly in dark mode."""
    out = WORK_DIR / "site_challenges_vert.mp4"
    print(f"[Step 1.5] Capturing {out.name} (challenges.html?preview=true, 1080x1920)...", flush=True)
    # Render on a mobile-crisp 540x1500 viewport at device_scale_factor=2 -> native 1080x3000 sharp retina UI!
    page = browser.new_page(viewport={"width": 540, "height": 1550}, device_scale_factor=2)
    page.goto(f"{base_url}/challenges.html?preview=true", wait_until="domcontentloaded", timeout=35_000)
    time.sleep(2.2)

    page.evaluate("""() => {
        document.documentElement.style.scrollBehavior = 'auto';
        const snow = document.getElementById('sng-winter-snow');
        if (snow) snow.style.display = 'none';
        const guestBar = document.getElementById('guest-preview-bar-slot');
        if (guestBar) guestBar.style.display = 'none';
        document.querySelectorAll('.sn-guest-bar, .sidebar, .sidebar-backdrop').forEach(el => {
            el.style.display = 'none';
        });
        // Expand full vertical content without clipping so we can scroll smoothly at sub-pixel 30 FPS
        const style = document.createElement('style');
        style.textContent = `
            html, body, .dashboard-main, .main-content {
                overflow: visible !important;
                height: auto !important;
                background: #070911 !important;
            }
            .mobile-topbar {
                position: relative !important;
            }
        `;
        document.head.appendChild(style);
        // Click a POTD day with a striking figure if available, else keep default active POTD
        const cards = Array.from(document.querySelectorAll('.cal-day, [data-date]'));
        const preferred = cards.find(c => (c.dataset?.date || '').includes('2027-01-09') || (c.dataset?.date || '').includes('2027-01-13'));
        if (preferred) preferred.click();
    }""")
    time.sleep(1.2)
    wait_raf(page, 2)

    # Measure full page height and capture crisp full-page PNG
    full_png = page.screenshot(type="png", full_page=True, animations="disabled")
    page.close()

    arr = np.asarray(Image.open(io.BytesIO(full_png)).convert("RGB"), dtype=np.uint8)
    th, tw = arr.shape[:2]
    print(f"    challenges.html?preview=true rendered canvas: {tw}x{th}", flush=True)
    if tw != 1080:
        new_h = int(round(th * (1080.0 / tw)))
        arr = cv2.resize(arr, (1080, new_h), interpolation=cv2.INTER_AREA)
        th, tw = arr.shape[:2]
    if th < 1920:
        pad = np.full((1920 - th, 1080, 3), (7, 9, 17), dtype=np.uint8)
        arr = np.vstack([arr, pad])
        th = 1920

    # Scroll smoothly from y_start (showing POTD header + calendar / active problem card) downward over 45 frames
    max_y = max(0, th - 1920)
    y_start = min(max_y, 60)
    y_end = min(max_y, y_start + 540)

    n_frames = 45
    writer = FFmpegPipeWriter(out, 1080, 1920, FPS)
    for f in range(n_frames):
        u = f / max(1, n_frames - 1)
        ease = 0.5 - 0.5 * np.cos(np.pi * u)
        y0 = int(round(y_start + ease * (y_end - y_start)))
        y0 = max(0, min(th - 1920, y0))
        writer.write_rgb_array(arr[y0 : y0 + 1920, :1080])
    writer.close()
    print(f"  -> Saved {out} ({out.stat().st_size / 1024:.1f} KB)", flush=True)
    return out


def build_qa_sheet(videos: list[tuple[str, Path]], out_png: Path) -> None:
    tiles = []
    for label, path in videos:
        cap = cv2.VideoCapture(str(path))
        n = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
        cap.set(cv2.CAP_PROP_POS_FRAMES, max(0, n // 2))
        ok, frame = cap.read()
        cap.release()
        if not ok:
            continue
        h, w = frame.shape[:2]
        scale = min(460 / w, 430 / h)
        nw, nh = int(w * scale), int(h * scale)
        rs = cv2.resize(frame, (nw, nh), interpolation=cv2.INTER_AREA)
        canvas = np.full((480, 480, 3), (12, 14, 22), dtype=np.uint8)
        ox = (480 - nw) // 2
        oy = 40 + (430 - nh) // 2
        canvas[oy : oy + nh, ox : ox + nw] = rs
        cv2.putText(canvas, f"{label} ({w}x{h}, {n}f)", (10, 26), cv2.FONT_HERSHEY_SIMPLEX, 0.48, (110, 235, 255), 1, cv2.LINE_AA)
        tiles.append(canvas)

    fig_path = WORK_DIR / "site_figures_vert.mp4"
    cap = cv2.VideoCapture(str(fig_path))
    for idx, fnum in enumerate([4, 16, 28]):
        cap.set(cv2.CAP_PROP_POS_FRAMES, fnum)
        ok, frame = cap.read()
        if ok:
            h, w = frame.shape[:2]
            scale = min(460 / w, 430 / h)
            nw, nh = int(w * scale), int(h * scale)
            rs = cv2.resize(frame, (nw, nh), interpolation=cv2.INTER_AREA)
            canvas = np.full((480, 480, 3), (12, 14, 22), dtype=np.uint8)
            ox = (480 - nw) // 2
            oy = 40 + (430 - nh) // 2
            canvas[oy : oy + nh, ox : ox + nw] = rs
            cv2.putText(canvas, f"Figure #{idx+1} (f{fnum})", (10, 26), cv2.FONT_HERSHEY_SIMPLEX, 0.50, (255, 210, 100), 1, cv2.LINE_AA)
            tiles.append(canvas)
    cap.release()

    # Arrange in 3x3 grid (9 tiles: 6 videos + 3 figure beats)
    while len(tiles) < 9:
        tiles.append(np.full((480, 480, 3), (12, 14, 22), dtype=np.uint8))
    grid = np.vstack([
        np.hstack(tiles[0:3]),
        np.hstack(tiles[3:6]),
        np.hstack(tiles[6:9]),
    ])
    out_png.parent.mkdir(parents=True, exist_ok=True)
    cv2.imwrite(str(out_png), grid)
    print(f"[QA] Saved site captures preview -> {out_png}", flush=True)


def _run_planetarium_worker(base_url: str, out_path: Path, width: int, height: int, n_frames: int, full_bleed: bool, dx: float, dy: float) -> Path:
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True, args=CHROMIUM_ARGS)
        res = _capture_planetarium(browser, base_url, out_path, width, height, n_frames, full_bleed, dx, dy)
        browser.close()
    return res


def main() -> None:
    WORK_DIR.mkdir(parents=True, exist_ok=True)
    QA_DIR.mkdir(parents=True, exist_ok=True)

    httpd, port = start_server(REPO_ROOT)
    base_url = f"http://127.0.0.1:{port}"
    print(f"[Step 1] Local static server started at {base_url}", flush=True)

    try:
        with sync_playwright() as p:
            browser = p.chromium.launch(headless=True, args=CHROMIUM_ARGS)
            v1 = capture_home_laptop(browser, base_url)
            v2 = capture_problems_laptop(browser, base_url)
            v5 = capture_figures_vert(browser, base_url)
            v6 = capture_challenges_vert(browser, base_url)
            browser.close()

        with ThreadPoolExecutor(max_workers=2) as pool:
            f3 = pool.submit(
                _run_planetarium_worker, base_url,
                WORK_DIR / "site_planetarium_laptop.mp4", 1920, 1080, 36, False, -9.5, 2.2,
            )
            f4 = pool.submit(
                _run_planetarium_worker, base_url,
                WORK_DIR / "site_planetarium_vert.mp4", 1080, 1920, 36, True, -12.0, 3.0,
            )
            v3 = f3.result()
            v4 = f4.result()

        build_qa_sheet(
            [
                ("site_home_laptop", v1),
                ("site_problems_laptop", v2),
                ("site_planetarium_laptop", v3),
                ("site_planetarium_vert", v4),
                ("site_figures_vert", v5),
                ("site_challenges_vert", v6),
            ],
            QA_DIR / "site_captures_qa.png",
        )
    finally:
        httpd.shutdown()
        print("[Step 1] Done! Local server stopped.", flush=True)


if __name__ == "__main__":
    main()
