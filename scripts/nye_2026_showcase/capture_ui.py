#!/usr/bin/env python3
"""
Capture 3 crisp 2x Retina dark-mode UI previews (960x560 viewport -> 1920x1120 PNG)
directly from the live local repository using headless Playwright Chromium with
SwiftShader WebGL enabled.

Uses temporary in-memory DOM evaluation only (never modifies any repository file).
"""

from __future__ import annotations

import functools
import http.server
import socketserver
import threading
from pathlib import Path

from playwright.sync_api import sync_playwright

SCRIPT_DIR = Path(__file__).resolve().parent
REPO_ROOT = SCRIPT_DIR.parent.parent
CAPTURES_DIR = SCRIPT_DIR / "captures"

VIEWPORT_W = 960
VIEWPORT_H = 560


class _QuietHandler(http.server.SimpleHTTPRequestHandler):
    def log_message(self, format: str, *args) -> None:
        pass


def _start_local_server(root: Path):
    handler = functools.partial(_QuietHandler, directory=str(root))
    httpd = socketserver.TCPServer(("127.0.0.1", 0), handler)
    port = httpd.server_address[1]
    thread = threading.Thread(target=httpd.serve_forever, daemon=True)
    thread.start()
    return httpd, port


def capture_all() -> dict[str, Path]:
    CAPTURES_DIR.mkdir(parents=True, exist_ok=True)
    httpd, port = _start_local_server(REPO_ROOT)
    base_url = f"http://127.0.0.1:{port}"
    captured: dict[str, Path] = {}

    try:
        with sync_playwright() as p:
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
            ctx = browser.new_context(
                viewport={"width": VIEWPORT_W, "height": VIEWPORT_H},
                device_scale_factor=2,
            )

            # -----------------------------------------------------------------
            # 1. cap_planetarium.png — 3D Celestial Sphere, Starfield & HUD
            # -----------------------------------------------------------------
            page = ctx.new_page()
            page.goto(f"{base_url}/planetarium.html", wait_until="domcontentloaded", timeout=20000)
            page.wait_for_timeout(2800)
            page.evaluate(
                """() => {
                    for (const id of ['guest-drill-banner', 'guest-arena-banner', 'session-summary-overlay']) {
                        const el = document.getElementById(id);
                        if (el) el.style.display = 'none';
                    }
                    const style = document.createElement('style');
                    style.textContent = `
                        .top-bar, .planetarium-topbar, .hud-topbar, header.sky-topbar { gap: 6px !important; }
                        #goto-search-input { width: 138px !important; }
                        .hud-clock-pill, .utc-clock, #hud-utc-clock { font-size: 11px !important; padding: 6px 9px !important; }
                        .mode-tabs button, .hud-mode-btn { padding: 6px 9px !important; font-size: 11.5px !important; }
                    `;
                    document.head.appendChild(style);
                }"""
            )
            page.wait_for_timeout(700)
            out_planet = CAPTURES_DIR / "cap_planetarium.png"
            page.screenshot(path=str(out_planet), type="png")
            captured["planetarium"] = out_planet
            print(f"Captured {out_planet.name}", flush=True)
            page.close()

            # -----------------------------------------------------------------
            # 2. cap_problems.png — Dark-Mode Olympiad Problem Card + MathJax + Diagram
            #    Unlocked whitelisted sample q17_18_usaaao_2022 on stellar_parameters.html
            # -----------------------------------------------------------------
            page = ctx.new_page()
            page.goto(
                f"{base_url}/practice/stellar_parameters.html",
                wait_until="domcontentloaded",
                timeout=20000,
            )
            page.wait_for_timeout(2800)
            prob_info = page.evaluate(
                """async () => {
                    document.querySelectorAll('*').forEach(el => {
                        if (el.classList && [...el.classList].some(c => c.includes('guest'))) {
                            el.style.display = 'none';
                        }
                    });
                    if (window.MathJax && MathJax.typesetPromise) {
                        try { await MathJax.typesetPromise(); } catch (e) {}
                    }
                    const card = [...document.querySelectorAll('.problem-card')].find(
                        c => !c.classList.contains('sn-problem-locked')
                    );
                    if (card) {
                        // Slightly compact image height so both heading, MathJax & figure fit crisply in 560px
                        card.querySelectorAll('img').forEach(img => {
                            img.style.maxHeight = '210px';
                            img.style.width = 'auto';
                        });
                        card.scrollIntoView({ block: 'start' });
                        const scroller = document.querySelector('.dashboard-main, main') || document.scrollingElement;
                        if (scroller) scroller.scrollTop = Math.max(0, scroller.scrollTop - 16);
                    }
                    return {
                        found: !!card,
                        imgs: card ? [...card.querySelectorAll('img')].map(i => i.getAttribute('src')) : [],
                        title: card ? card.innerText.slice(0, 120).replace(/\\n/g, ' ') : ''
                    };
                }"""
            )
            print("stellar_parameters probe:", prob_info, flush=True)
            page.wait_for_timeout(900)
            out_prob = CAPTURES_DIR / "cap_problems.png"
            page.screenshot(path=str(out_prob), type="png")
            captured["problems"] = out_prob
            print(f"Captured {out_prob.name}", flush=True)
            page.close()

            # -----------------------------------------------------------------
            # 3. cap_workbench.png — Interactive Plotting & Data Analysis Workbench
            #    (solar-lab.html live interactive physics curve & telemetry bench)
            # -----------------------------------------------------------------
            page = ctx.new_page()
            page.goto(f"{base_url}/solar-lab.html", wait_until="domcontentloaded", timeout=20000)
            page.wait_for_timeout(2800)
            wb_info = page.evaluate(
                """() => {
                    const scroller = document.querySelector('.dashboard-main') || document.querySelector('main') || document.scrollingElement;
                    // Scroll cleanly to the Annual Yield Curve card top
                    const cards = [...document.querySelectorAll('.sim-card, .plot-card, section, div')];
                    const plotCard = cards.find(c =>
                        c.querySelector('canvas') &&
                        c.innerText &&
                        c.innerText.includes('Annual Yield Curve') &&
                        c.offsetHeight < 540
                    );
                    if (plotCard && scroller) {
                        const rect = plotCard.getBoundingClientRect();
                        const sRect = scroller.getBoundingClientRect();
                        scroller.scrollTop += (rect.top - sRect.top) - 22;
                    } else if (scroller) {
                        scroller.scrollTop = 1265;
                    }
                    return { scrollTop: scroller ? scroller.scrollTop : 0, foundCard: !!plotCard };
                }"""
            )
            print("solar-lab workbench probe:", wb_info, flush=True)
            page.wait_for_timeout(700)
            out_wb = CAPTURES_DIR / "cap_workbench.png"
            page.screenshot(path=str(out_wb), type="png")
            captured["workbench"] = out_wb
            print(f"Captured {out_wb.name}", flush=True)
            page.close()

            ctx.close()
            browser.close()
    finally:
        httpd.shutdown()
        httpd.server_close()

    return captured


if __name__ == "__main__":
    capture_all()
