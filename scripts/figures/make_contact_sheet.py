#!/usr/bin/env python3
"""
Wave F1 Contact Sheet Generator.

Renders every Wave F1 POTM & POTW SVG (plus the preserved Bucket A W5 figure)
via headless Chromium at 2x resolution and arranges them in a clean 12-row x 2-column
paired grid (Statement vs. Solution) at docs/contact_sheet_wave_f1.png.

Optionally emits zoomed 4-row page slices (--slices-dir <dir>) for detailed QA review.
"""

from __future__ import annotations

import argparse
import tempfile
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont
from playwright.sync_api import sync_playwright

REPO_ROOT = Path(__file__).resolve().parents[2]
ROT_DIR = REPO_ROOT / "assets" / "img" / "figures" / "rotations"
DEFAULT_OUT = REPO_ROOT / "docs" / "contact_sheet_wave_f1.png"

ROWS = [
    ("potm_2026_m1", "POTM 1 — Chimera Flash (AGB He-Shell)", "potm_2026_m1_desc.svg", "potm_2026_m1_sol.svg"),
    ("potm_2026_m2", "POTM 2 — Optimal Solar Collector Tilt", "potm_2026_m2_desc.svg", "potm_2026_m2_sol.svg"),
    ("potw_2026_w1", "POTW W1 — Planets & Ecliptic Coplanarity", "potw_2026_w1_desc.svg", "potw_2026_w1_sol.svg"),
    ("potw_2026_w2", "POTW W2 — Solar Sail Telescope Equilibrium", "potw_2026_w2_desc.svg", "potw_2026_w2_sol.svg"),
    ("potw_2026_w3", "POTW W3 — Circumbinary Apsidal Precession", "potw_2026_w3_desc.svg", "potw_2026_w3_sol.svg"),
    ("potw_2026_w4", "POTW W4 — Saturn's Polar Hexagon Jet", "potw_2026_w4_desc.svg", "potw_2026_w4_sol.svg"),
    ("potw_2026_w5", "POTW W5 — Yarkovsky Asteroid Family V-Shape", "__BUCKET_A__:assets/img/potw/yarkovsky_v_shape_family.png", "potw_2026_w5_sol.svg"),
    ("potw_2026_w6", "POTW W6 — Kerr BH–NS Tidal Disruption", "potw_2026_w6_desc.svg", "potw_2026_w6_sol.svg"),
    ("potw_2026_w7", "POTW W7 — Perseus Cluster Acoustic Bubbles", "potw_2026_w7_desc.svg", "potw_2026_w7_sol.svg"),
    ("potw_2026_w8", "POTW W8 — Roche-Lobe Binary Mass Transfer", "potw_2026_w8_desc.svg", "potw_2026_w8_sol.svg"),
    ("potw_2026_w9", "POTW W9 — Cosmological Sound Horizon", None, "potw_2026_w9_sol.svg"),
    ("potw_2026_w10", "POTW W10 — Dynamical Friction & Inspiral", "potw_2026_w10_desc.svg", "potw_2026_w10_sol.svg"),
]


def load_fonts():
    try:
        return (
            ImageFont.truetype("/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf", 25),
            ImageFont.truetype("/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf", 15),
            ImageFont.truetype("/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf", 14),
        )
    except OSError:
        d = ImageFont.load_default()
        return d, d, d


def rasterize_all_svgs(svg_paths: list[Path], out_dir: Path, scale: float = 2.0) -> dict[Path, Path]:
    mapping: dict[Path, Path] = {}
    with sync_playwright() as pw:
        browser = pw.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox"])
        page = browser.new_page(viewport={"width": 1600, "height": 1200}, device_scale_factor=scale)
        for sp in svg_paths:
            svg_txt = sp.read_text(encoding="utf-8")
            page.set_content(f"<!doctype html><html><body style='margin:0;padding:0;background:#fff'>{svg_txt}</body></html>")
            out_png = out_dir / f"{sp.stem}.png"
            page.locator("svg").first.screenshot(path=str(out_png))
            mapping[sp] = out_png
        browser.close()
    return mapping


def fit_tile(img: Image.Image, target_w: int, target_h: int) -> Image.Image:
    canvas = Image.new("RGB", (target_w, target_h), (255, 255, 255))
    im = img.convert("RGB")
    scale = min((target_w - 16) / im.width, (target_h - 16) / im.height)
    nw, nh = max(1, int(im.width * scale)), max(1, int(im.height * scale))
    resized = im.resize((nw, nh), Image.Resampling.LANCZOS)
    canvas.paste(resized, ((target_w - nw) // 2, (target_h - nh) // 2))
    return canvas


def build_sheet(rows_subset, png_map: dict[Path, Path], title_text: str) -> Image.Image:
    font_title, font_sub, font_meta = load_fonts()
    tile_w, tile_h = 780, 440
    hdr_h = 68
    sub_h = 34
    pad = 22
    total_w = pad * 3 + tile_w * 2
    total_h = hdr_h + len(rows_subset) * (sub_h + tile_h + pad) + pad

    sheet = Image.new("RGB", (total_w, total_h), (244, 246, 250))
    draw = ImageDraw.Draw(sheet)
    draw.text((pad, 18), title_text, fill=(20, 24, 34), font=font_title)

    y = hdr_h
    for uid, label, left_spec, right_spec in rows_subset:
        # Left header
        if left_spec is None:
            left_hdr = f"{label}  |  Statement (Text-Only)"
            left_color = (110, 118, 132)
        elif left_spec.startswith("__BUCKET_A__:"):
            rel = left_spec.split(":", 1)[1]
            left_hdr = f"{label}  |  Bucket A Preserved ({Path(rel).name})"
            left_color = (30, 122, 70)
        else:
            sp = ROT_DIR / left_spec
            kb = sp.stat().st_size / 1024.0
            left_hdr = f"{label}  |  {left_spec} ({kb:.1f} KB)"
            left_color = (35, 42, 56)

        sp_r = ROT_DIR / right_spec
        kb_r = sp_r.stat().st_size / 1024.0
        right_hdr = f"Solution  |  {right_spec} ({kb_r:.1f} KB)"

        draw.text((pad, y + 8), left_hdr, fill=left_color, font=font_sub)
        draw.text((pad * 2 + tile_w, y + 8), right_hdr, fill=(25, 92, 168), font=font_sub)
        y += sub_h

        # Left tile
        if left_spec is None:
            left_tile = Image.new("RGB", (tile_w, tile_h), (250, 251, 253))
            td = ImageDraw.Draw(left_tile)
            msg1 = "Intentional Text-Only Problem Statement"
            msg2 = "Setup is self-contained prose; diagram placed in Solution only."
            td.text((tile_w // 2 - 165, tile_h // 2 - 20), msg1, fill=(100, 108, 122), font=font_sub)
            td.text((tile_w // 2 - 205, tile_h // 2 + 10), msg2, fill=(130, 138, 150), font=font_meta)
            border_l = (205, 212, 222)
        elif left_spec.startswith("__BUCKET_A__:"):
            orig_p = REPO_ROOT / left_spec.split(":", 1)[1]
            left_tile = fit_tile(Image.open(orig_p), tile_w, tile_h)
            border_l = (30, 135, 75)
        else:
            left_tile = fit_tile(Image.open(png_map[ROT_DIR / left_spec]), tile_w, tile_h)
            border_l = (190, 198, 210)

        right_tile = fit_tile(Image.open(png_map[sp_r]), tile_w, tile_h)

        sheet.paste(left_tile, (pad, y))
        sheet.paste(right_tile, (pad * 2 + tile_w, y))
        draw.rectangle([pad, y, pad + tile_w, y + tile_h], outline=border_l, width=2)
        draw.rectangle([pad * 2 + tile_w, y, pad * 2 + tile_w * 2, y + tile_h], outline=(29, 99, 184), width=2)
        y += tile_h + pad

    return sheet


def main() -> int:
    parser = argparse.ArgumentParser(description="Build Wave F1 visual contact sheet PNG.")
    parser.add_argument("--out", type=Path, default=DEFAULT_OUT)
    parser.add_argument("--slices-dir", type=Path, default=None, help="Optional dir for 4-row high-res QA slices.")
    args = parser.parse_args()

    svg_paths: list[Path] = []
    for _uid, _label, left_spec, right_spec in ROWS:
        if left_spec and not left_spec.startswith("__BUCKET_A__:"):
            svg_paths.append(ROT_DIR / left_spec)
        svg_paths.append(ROT_DIR / right_spec)

    with tempfile.TemporaryDirectory() as tmp:
        png_map = rasterize_all_svgs(svg_paths, Path(tmp), scale=2.0)

        full_sheet = build_sheet(
            ROWS,
            png_map,
            "Wave F1 Contact Sheet — Flagship POTM (2) & POTW (10) Vector Figures (22 SVGs + 1 Bucket A Preserved)",
        )
        args.out.parent.mkdir(parents=True, exist_ok=True)
        full_sheet.save(args.out, format="PNG", optimize=True)
        print(f"Saved contact sheet -> {args.out} ({full_sheet.width}x{full_sheet.height}, {args.out.stat().st_size / 1024:.0f} KB)")

        if args.slices_dir is not None:
            args.slices_dir.mkdir(parents=True, exist_ok=True)
            for idx in range(0, len(ROWS), 4):
                chunk = ROWS[idx : idx + 4]
                sl = build_sheet(chunk, png_map, f"Wave F1 QA Slice {idx // 4 + 1}/3 (Rows {idx + 1}-{idx + len(chunk)})")
                sp_out = args.slices_dir / f"wave_f1_slice_{idx // 4 + 1}.png"
                sl.save(sp_out, format="PNG", optimize=True)
                print(f"Saved QA slice -> {sp_out} ({sl.width}x{sl.height})")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
