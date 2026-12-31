#!/usr/bin/env python3
"""
Renders tabara_bica_2027/deck2/deck2.html via Playwright Chromium to:
  1. tabara_bica_2027/deck2/Deck2_Soare_Pamant_Luna_Faze_Eclipse.pdf (1920x1080px, selectable vector text)
  2. tabara_bica_2027/deck2/slides_png/slide_01.png .. slide_NN.png (1920x1080px)

Asserts zero console errors, zero broken images, zero KaTeX errors, and zero unrendered math.
"""

import http.server
import socketserver
import threading
from pathlib import Path
from playwright.sync_api import sync_playwright

REPO_ROOT = Path(__file__).resolve().parents[2]
DECK_DIR = Path(__file__).resolve().parent
PDF_PATH = DECK_DIR / "Deck2_Soare_Pamant_Luna_Faze_Eclipse.pdf"
PNG_DIR = DECK_DIR / "slides_png"


class QuietHandler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(REPO_ROOT), **kwargs)

    def log_message(self, format, *args):
        pass


def main():
    PNG_DIR.mkdir(parents=True, exist_ok=True)
    # Remove stale PNGs if slide count changes
    for old in PNG_DIR.glob("slide_*.png"):
        old.unlink()

    httpd = socketserver.TCPServer(("127.0.0.1", 0), QuietHandler)
    port = httpd.server_address[1]
    t = threading.Thread(target=httpd.serve_forever, daemon=True)
    t.start()

    url = f"http://127.0.0.1:{port}/tabara_bica_2027/deck2/deck2.html"
    console_errors = []
    failed_requests = []

    try:
        with sync_playwright() as p:
            browser = p.chromium.launch(
                executable_path="/usr/bin/google-chrome",
                headless=True,
                args=["--no-sandbox", "--font-render-hinting=none"],
            )
            context = browser.new_context(
                viewport={"width": 1920, "height": 1080},
                device_scale_factor=1,
            )
            page = context.new_page()
            page.on("console", lambda msg: console_errors.append(msg.text) if msg.type == "error" else None)
            page.on("pageerror", lambda err: console_errors.append(str(err)))
            page.on("requestfailed", lambda req: failed_requests.append(f"{req.url}: {req.failure}"))

            page.goto(url, wait_until="networkidle", timeout=60000)
            page.wait_for_function("() => window.__DECK_READY === true || !!window.__DECK_ERROR", timeout=30000)

            err = page.evaluate("() => window.__DECK_ERROR || null")
            if err:
                raise RuntimeError(f"Deck script error: {err}")

            page.wait_for_timeout(600)

            audit = page.evaluate("""() => {
                const imgs = Array.from(document.images).map(i => ({
                    src: i.getAttribute('src'),
                    ok: i.complete && i.naturalWidth > 0,
                    w: i.naturalWidth,
                    h: i.naturalHeight
                }));
                const katexErrs = document.querySelectorAll('.katex-error').length;
                const katexCount = document.querySelectorAll('.katex').length;
                const slides = document.querySelectorAll('section.slide').length;
                const fonts = Array.from(document.fonts).filter(f => f.status === 'loaded').map(f => f.family);
                const unrendered = [];
                const overflows = [];
                document.querySelectorAll('section.slide').forEach((s, idx) => {
                    const clone = s.cloneNode(true);
                    clone.querySelectorAll('.katex, svg').forEach(el => el.remove());
                    const txt = clone.innerText || '';
                    if (txt.includes('$') || txt.includes('\\\\')) {
                        unrendered.push({slide: idx + 1, sample: txt.slice(0, 140)});
                    }
                    // Check if any direct content overflows bottom of 1080px slide
                    if (s.scrollHeight > 1082 || s.scrollWidth > 1922) {
                        overflows.push({slide: idx + 1, sw: s.scrollWidth, sh: s.scrollHeight});
                    }
                });
                return { imgs, katexErrs, katexCount, slides, fonts: [...new Set(fonts)], unrendered, overflows };
            }""")

            print(f"Slides: {audit['slides']} | KaTeX nodes: {audit['katexCount']} | KaTeX errors: {audit['katexErrs']}")
            print(f"Loaded font families: {audit['fonts']}")
            seen = set()
            for im in audit["imgs"]:
                key = (im["src"], im["w"], im["h"], im["ok"])
                if key not in seen:
                    seen.add(key)
                    status = "OK" if im["ok"] else "BROKEN"
                    print(f"  IMG [{status}] {im['src']} ({im['w']}x{im['h']})")
                if not im["ok"]:
                    raise RuntimeError(f"Broken image: {im['src']}")

            if audit["overflows"]:
                print(f"WARNING — Overflow detected on slides: {audit['overflows']}")
            if audit["katexErrs"] > 0:
                raise RuntimeError(f"Found {audit['katexErrs']} KaTeX errors")
            if audit["unrendered"]:
                raise RuntimeError(f"Unrendered math detected: {audit['unrendered']}")
            if console_errors:
                raise RuntimeError(f"Console errors: {console_errors}")
            if failed_requests:
                raise RuntimeError(f"Failed requests: {failed_requests}")

            for idx in range(1, audit["slides"] + 1):
                el = page.locator(f"#slide-{idx:02d}")
                out_png = PNG_DIR / f"slide_{idx:02d}.png"
                el.screenshot(path=str(out_png))
            print(f"Rendered {audit['slides']} PNGs -> {PNG_DIR}")

            page.emulate_media(media="print")
            page.pdf(
                path=str(PDF_PATH),
                width="1920px",
                height="1080px",
                margin={"top": "0px", "right": "0px", "bottom": "0px", "left": "0px"},
                print_background=True,
                prefer_css_page_size=True,
            )
            print(f"Exported PDF -> {PDF_PATH} ({PDF_PATH.stat().st_size / (1024*1024):.2f} MB)")

            browser.close()
    finally:
        httpd.shutdown()


if __name__ == "__main__":
    main()
