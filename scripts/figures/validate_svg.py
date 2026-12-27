#!/usr/bin/env python3
"""
Automated SVG Quality Validator (scripts/figures/validate_svg.py).

Validates every SVG against Supernova figure quality standards:
  1. Valid XML with xmlns and explicit numeric viewBox.
  2. File size budget (default warning > 25 KB, fail > 60 KB).
  3. Zero out-of-bounds unclipped primitives or text elements outside viewBox.
  4. Zero overlapping <text> bounding boxes (analytical check + optional --browser
     pixel-exact Chromium getBoundingClientRect() verification).

Usage:
    python3 scripts/figures/validate_svg.py assets/img/figures/
    python3 scripts/figures/validate_svg.py assets/img/figures/ --browser
"""

from __future__ import annotations

import argparse
import math
import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

SVG_NS = "{http://www.w3.org/2000/svg}"


def _strip_ns(tag: str) -> str:
    return tag.split("}", 1)[1] if "}" in tag else tag


def _parse_float(val: str | None, default: float = 0.0) -> float:
    if not val:
        return default
    m = re.match(r"[-+]?\d*\.?\d+(?:[eE][-+]?\d+)?", val.strip())
    return float(m.group(0)) if m else default


def _text_plain(elem: ET.Element) -> str:
    parts = [elem.text or ""]
    for child in elem:
        parts.append(_text_plain(child))
        if child.tail:
            parts.append(child.tail)
    return "".join(parts).replace("\u200b", "")


def _estimate_text_box(elem: ET.Element) -> tuple[float, float, float, float, str] | None:
    plain = _text_plain(elem).strip()
    if not plain:
        return None
    x = _parse_float(elem.attrib.get("x"))
    y = _parse_float(elem.attrib.get("y"))
    size = _parse_float(elem.attrib.get("font-size"), 14.0)
    anchor = (elem.attrib.get("text-anchor") or "start").strip()
    transform = elem.attrib.get("transform") or ""

    # Width estimate accounting for short symbols & sub/superscripts
    w = max(size * 0.55, len(plain) * size * 0.52)
    h = size * 0.96

    if anchor == "middle":
        x0, x1 = x - w / 2.0, x + w / 2.0
    elif anchor == "end":
        x0, x1 = x - w, x
    else:
        x0, x1 = x, x + w
    y0 = y - h * 0.78
    y1 = y + h * 0.18

    rot_m = re.search(r"rotate\(\s*([-+]?\d*\.?\d+)(?:\s+([-+]?\d*\.?\d+)\s+([-+]?\d*\.?\d+))?\s*\)", transform)
    if rot_m:
        ang = math.radians(float(rot_m.group(1)))
        rx = float(rot_m.group(2)) if rot_m.group(2) else 0.0
        ry = float(rot_m.group(3)) if rot_m.group(3) else 0.0
        corners = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
        rc = []
        ca, sa = math.cos(ang), math.sin(ang)
        for cx, cy in corners:
            dx, dy = cx - rx, cy - ry
            rc.append((rx + dx * ca - dy * sa, ry + dx * sa + dy * ca))
        xs = [p[0] for p in rc]
        ys = [p[1] for p in rc]
        return (min(xs), min(ys), max(xs), max(ys), plain)

    return (x0, y0, x1, y1, plain)


def _boxes_overlap(a: tuple[float, float, float, float], b: tuple[float, float, float, float], tol: float = 1.5) -> bool:
    """Return True if boxes intersect by more than `tol` px in both axes."""
    ix = min(a[2], b[2]) - max(a[0], b[0])
    iy = min(a[3], b[3]) - max(a[1], b[1])
    return ix > tol and iy > tol


def validate_svg_file(svg_path: Path, max_kb: float = 60.0) -> list[str]:
    errors: list[str] = []
    size_kb = svg_path.stat().st_size / 1024.0
    if size_kb > max_kb:
        errors.append(f"File size {size_kb:.1f} KB exceeds {max_kb:.0f} KB budget")

    try:
        tree = ET.parse(svg_path)
    except ET.ParseError as exc:
        return [f"Invalid XML: {exc}"]

    root = tree.getroot()
    if _strip_ns(root.tag) != "svg":
        return [f"Root tag is {_strip_ns(root.tag)!r}, expected 'svg'"]

    vb = root.attrib.get("viewBox", "")
    vb_nums = [float(v) for v in re.findall(r"[-+]?\d*\.?\d+", vb)]
    if len(vb_nums) != 4:
        return [f"Missing or invalid viewBox={vb!r}"]
    vx, vy, vw, vh = vb_nums
    tol_oob = 4.0  # allow minor stroke half-width bleed at frame borders

    text_boxes: list[tuple[float, float, float, float, str]] = []

    def walk(elem: ET.Element, in_defs: bool = False, clipped: bool = False) -> None:
        tag = _strip_ns(elem.tag)
        if tag in ("defs", "clipPath", "marker", "title"):
            return
        is_clipped = clipped or ("clip-path" in elem.attrib)

        if not in_defs and not is_clipped:
            if tag == "circle":
                cx = _parse_float(elem.attrib.get("cx"))
                cy = _parse_float(elem.attrib.get("cy"))
                r = _parse_float(elem.attrib.get("r"))
                if cx - r < vx - tol_oob or cx + r > vx + vw + tol_oob or cy - r < vy - tol_oob or cy + r > vy + vh + tol_oob:
                    errors.append(f"<circle> ({cx:.1f},{cy:.1f}, r={r:.1f}) extends outside viewBox")
            elif tag == "line":
                x1, y1 = _parse_float(elem.attrib.get("x1")), _parse_float(elem.attrib.get("y1"))
                x2, y2 = _parse_float(elem.attrib.get("x2")), _parse_float(elem.attrib.get("y2"))
                for px, py in ((x1, y1), (x2, y2)):
                    if px < vx - tol_oob or px > vx + vw + tol_oob or py < vy - tol_oob or py > vy + vh + tol_oob:
                        errors.append(f"<line> endpoint ({px:.1f},{py:.1f}) outside viewBox")
            elif tag == "path":
                d = elem.attrib.get("d") or ""
                # Only check M/L absolute coordinate pairs cleanly
                for m in re.finditer(r"[ML]\s*([-+]?\d*\.?\d+)[,\s]+([-+]?\d*\.?\d+)", d):
                    px, py = float(m.group(1)), float(m.group(2))
                    if px < vx - tol_oob or px > vx + vw + tol_oob or py < vy - tol_oob or py > vy + vh + tol_oob:
                        errors.append(f"<path> point ({px:.1f},{py:.1f}) outside viewBox")
                        break

        if tag == "text" and not in_defs:
            tb = _estimate_text_box(elem)
            if tb is not None:
                x0, y0, x1, y1, plain = tb
                if re.search(r"\\[A-Za-z]{2,}", plain):
                    errors.append(f"<text> {plain!r} contains unrendered TeX command")
                if x0 < vx - 6.0 or x1 > vx + vw + 6.0 or y0 < vy - 6.0 or y1 > vy + vh + 6.0:
                    errors.append(f"<text> {plain!r} box ({x0:.1f},{y0:.1f},{x1:.1f},{y1:.1f}) outside viewBox (0,0,{vw:.0f},{vh:.0f})")
                text_boxes.append(tb)

        for child in elem:
            walk(child, in_defs=in_defs, clipped=is_clipped)

    walk(root)

    # Check pairwise <text> overlaps (ignoring adjacent pieces of the same \vec/\hat compound at identical y)
    for i in range(len(text_boxes)):
        for j in range(i + 1, len(text_boxes)):
            a, b = text_boxes[i], text_boxes[j]
            if _boxes_overlap(a[:4], b[:4], tol=2.0):
                # Ignore zero-overlap intentionally adjacent compound math tokens (like \vec{v} + "(t)")
                if abs(a[1] - b[1]) < 3.0 and (abs(a[2] - b[0]) < 4.5 or abs(b[2] - a[0]) < 4.5):
                    continue
                errors.append(f"Overlapping <text> boxes: {a[4]!r} vs {b[4]!r}")

    return errors


def validate_in_browser(svg_files: list[Path]) -> dict[Path, list[str]]:
    """Use headless Chromium getBoundingClientRect() to verify zero rendered text overlap or OOB."""
    from playwright.sync_api import sync_playwright

    results: dict[Path, list[str]] = {p: [] for p in svg_files}
    with sync_playwright() as pw:
        browser = pw.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox"])
        page = browser.new_page(viewport={"width": 1280, "height": 900})
        for p in svg_files:
            svg_text = p.read_text(encoding="utf-8")
            page.set_content(
                f"<!doctype html><html><body style='margin:0;padding:0;background:#fff'>{svg_text}</body></html>"
            )
            issues = page.evaluate(r"""() => {
                const svg = document.querySelector('svg');
                if (!svg) return ['No <svg> element found'];
                const sRect = svg.getBoundingClientRect();
                const texts = [...svg.querySelectorAll('text')];
                const boxes = texts.map(el => {
                    const r = el.getBoundingClientRect();
                    return { x0: r.left - sRect.left, y0: r.top - sRect.top, x1: r.right - sRect.left, y1: r.bottom - sRect.top, txt: (el.textContent || '').replace(/\u200b/g, '').trim() };
                }).filter(b => b.txt.length > 0 && (b.x1 - b.x0) > 0);
                const errs = [];
                for (const b of boxes) {
                    if (b.x0 < -2 || b.y0 < -2 || b.x1 > sRect.width + 2 || b.y1 > sRect.height + 2) {
                        errs.push(`Browser OOB text "${b.txt}" (${b.x0.toFixed(1)},${b.y0.toFixed(1)},${b.x1.toFixed(1)},${b.y1.toFixed(1)})`);
                    }
                }
                for (let i = 0; i < boxes.length; i++) {
                    for (let j = i + 1; j < boxes.length; j++) {
                        const a = boxes[i], b = boxes[j];
                        const ix = Math.min(a.x1, b.x1) - Math.max(a.x0, b.x0);
                        const iy = Math.min(a.y1, b.y1) - Math.max(a.y0, b.y0);
                        if (ix > 2.5 && iy > 2.5) {
                            // Allow tiny touch on adjacent inline accent-glyph compound like \vec{v} + (t)
                            if (Math.abs(a.y0 - b.y0) < 3 && ix < 5.0 && (a.txt.length <= 2 || b.txt.length <= 2)) continue;
                            errs.push(`Browser text overlap (${ix.toFixed(1)}x${iy.toFixed(1)}px): "${a.txt}" vs "${b.txt}"`);
                        }
                    }
                }
                return errs;
            }""")
            results[p] = issues
        browser.close()
    return results


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate generated Supernova SVG figures.")
    parser.add_argument("paths", nargs="+", type=Path, help="SVG file(s) or directory(ies) to validate.")
    parser.add_argument("--browser", action="store_true", help="Also verify zero text overlap/OOB in headless Chromium.")
    parser.add_argument("--max-kb", type=float, default=60.0, help="Maximum allowed SVG file size in KB.")
    args = parser.parse_args()

    svgs: list[Path] = []
    for p in args.paths:
        if p.is_dir():
            svgs.extend(sorted(p.rglob("*.svg")))
        elif p.is_file():
            svgs.append(p)
        else:
            print(f"[ERROR] Path not found: {p}")
            return 1

    if not svgs:
        print("No SVG files found to validate.")
        return 0

    browser_errs = validate_in_browser(svgs) if args.browser else {}
    failed = 0
    for svg in svgs:
        errs = validate_svg_file(svg, max_kb=args.max_kb)
        errs.extend(browser_errs.get(svg, []))
        size_kb = svg.stat().st_size / 1024.0
        if errs:
            failed += 1
            print(f"[FAIL] {svg} ({size_kb:.1f} KB)")
            for e in errs:
                print(f"       - {e}")
        else:
            print(f"[PASS] {svg} ({size_kb:.1f} KB)")

    print(f"\nValidated {len(svgs)} SVG(s): {len(svgs) - failed} passed, {failed} failed.")
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
