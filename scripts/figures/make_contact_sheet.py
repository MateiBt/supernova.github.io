#!/usr/bin/env python3
"""
Wave F1 & Wave F2A Visual Contact Sheet Generator.

Renders every Wave F1 POTM/POTW SVG (default `--wave f1` -> `docs/contact_sheet_wave_f1.png`)
or every Wave F2A POTD Day 1–35 SVG (`--wave f2a` -> `docs/contact_sheet_wave_f2a.png`)
via headless Chromium at 2x resolution and arranges them in a clean paired grid
(Statement vs. Solution) with `dayNumber`, `uniqueId`, filename, and KB size stamped
above every tile.

Optionally emits zoomed page slices (`--slices-dir <dir>`) for full visual QA inspection.
"""

from __future__ import annotations

import argparse
import tempfile
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont
from playwright.sync_api import sync_playwright

REPO_ROOT = Path(__file__).resolve().parents[2]
FIGURES_DIR = REPO_ROOT / "assets" / "img" / "figures"
ROT_DIR = FIGURES_DIR / "rotations"
POTD_DIR = FIGURES_DIR / "potd"
DEFAULT_OUT_F1 = REPO_ROOT / "docs" / "contact_sheet_wave_f1.png"
DEFAULT_OUT_F2A = REPO_ROOT / "docs" / "contact_sheet_wave_f2a.png"
DEFAULT_OUT_F2B = REPO_ROOT / "docs" / "contact_sheet_wave_f2b.png"
DEFAULT_OUT_F2C = REPO_ROOT / "docs" / "contact_sheet_new_potd_potw.png"

ROWS_F1 = [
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

ROWS_F2A = [
    ("potd_2026_10_19", "Day 01 [potd_2026_10_19] — The Night of Two Stars", None, "potd_2026_10_19_sol.svg"),
    ("potd_2026_10_20", "Day 02 [potd_2026_10_20] — A Morning Comet", "potd_2026_10_20_desc.svg", "potd_2026_10_20_sol.svg"),
    ("potd_2026_10_21", "Day 03 [potd_2026_10_21] — The Eccentric Binary", "potd_2026_10_21_desc.svg", "potd_2026_10_21_sol.svg"),
    ("potd_2026_10_22", "Day 04 [potd_2026_10_22] — Exposure Time (3I/ATLAS)", "__BUCKET_A__:assets/img/potd/exposure_time_3i_atlas.png", "potd_2026_10_22_sol.svg"),
    ("potd_2026_10_23", "Day 05 [potd_2026_10_23] — Starlight Behind Dust", None, "potd_2026_10_23_sol.svg"),
    ("potd_2026_10_24", "Day 06 [potd_2026_10_24] — Fuel Gauge of a Massive Star", None, "potd_2026_10_24_sol.svg"),
    ("potd_2026_10_25", "Day 07 [potd_2026_10_25] — The Aberrated Star", "potd_2026_10_25_desc.svg", "potd_2026_10_25_sol.svg"),
    ("potd_2026_10_26", "Day 08 [potd_2026_10_26] — The Unequal Solar Days", "potd_2026_10_26_desc.svg", "potd_2026_10_26_sol.svg"),
    ("potd_2026_10_27", "Day 09 [potd_2026_10_27] — Planet's Retrograde Wander", "potd_2026_10_27_desc.svg", "potd_2026_10_27_sol.svg"),
    ("potd_2026_10_28", "Day 10 [potd_2026_10_28] — Colour, Luminosity & Size", "__BUCKET_D__", "__BUCKET_D__"),
    ("potd_2026_10_29", "Day 11 [potd_2026_10_29] — The Perfect Einstein Ring", "potd_2026_10_29_desc.svg", "potd_2026_10_29_sol.svg"),
    ("potd_2026_10_30", "Day 12 [potd_2026_10_30] — Recovering an Asteroid Orbit", "potd_2026_10_30_desc.svg", "potd_2026_10_30_sol.svg"),
    ("potd_2026_10_31", "Day 13 [potd_2026_10_31] — Radius & Mass of Transiting Giant", "potd_2026_10_31_desc.svg", "potd_2026_10_31_sol.svg"),
    ("potd_2026_11_01", "Day 14 [potd_2026_11_01] — Fate of MiAstroONF27", "potd_2026_11_01_desc.svg", "potd_2026_11_01_sol.svg"),
    ("potd_2026_11_02", "Day 15 [potd_2026_11_02] — Hydrostatic Balance & Virial Temp", None, "potd_2026_11_02_sol.svg"),
    ("potd_2026_11_03", "Day 16 [potd_2026_11_03] — Flat Rotation Curve & DM Halo", None, "potd_2026_11_03_sol.svg"),
    ("potd_2026_11_04", "Day 17 [potd_2026_11_04] — Hohmann Transfer & Roche Limit", "potd_2026_11_04_desc.svg", "potd_2026_11_04_sol.svg"),
    ("potd_2026_11_05", "Day 18 [potd_2026_11_05] — Feeding a Quasar (Eddington)", None, "potd_2026_11_05_sol.svg"),
    ("potd_2026_11_06", "Day 19 [potd_2026_11_06] — Strömgren Sphere & Jeans Collapse", "potd_2026_11_06_desc.svg", "potd_2026_11_06_sol.svg"),
    ("potd_2026_11_07", "Day 20 [potd_2026_11_07] — Designing a Cassegrain Observatory", "potd_2026_11_07_desc.svg", "potd_2026_11_07_sol.svg"),
    ("potd_2026_11_08", "Day 21 [potd_2026_11_08] — The MACHO Microlensing Event", "potd_2026_11_08_desc.svg", "potd_2026_11_08_sol.svg"),
    ("potd_2026_11_09", "Day 22 [potd_2026_11_09] — Braking of the Crab Pulsar", "potd_2026_11_09_desc.svg", "potd_2026_11_09_sol.svg"),
    ("potd_2026_11_10", "Day 23 [potd_2026_11_10] — Superluminal Quasar Jets", "potd_2026_11_10_desc.svg", "potd_2026_11_10_sol.svg"),
    ("potd_2026_11_11", "Day 24 [potd_2026_11_11] — Poynting–Robertson Drag & Blowout", "potd_2026_11_11_desc.svg", "potd_2026_11_11_sol.svg"),
    ("potd_2026_11_12", "Day 25 [potd_2026_11_12] — Algol's Paradox (Mass Transfer)", None, "potd_2026_11_12_sol.svg"),
    ("potd_2026_11_13", "Day 26 [potd_2026_11_13] — Sunyaev–Zel'dovich & X-Ray Mass", None, "potd_2026_11_13_sol.svg"),
    ("potd_2026_11_14", "Day 27 [potd_2026_11_14] — GW Siren BNS Inspiral & Merger", None, "potd_2026_11_14_sol.svg"),
    ("potd_2026_11_15", "Day 28 [potd_2026_11_15] — Eddington–Barbier Limb Darkening", "potd_2026_11_15_desc.svg", "potd_2026_11_15_sol.svg"),
    ("potd_2026_11_16", "Day 29 [potd_2026_11_16] — Saha Ionization & Balmer Peak", None, "potd_2026_11_16_sol.svg"),
    ("potd_2026_11_17", "Day 30 [potd_2026_11_17] — FRB Dispersion & Faraday Rotation", None, "potd_2026_11_17_sol.svg"),
    ("potd_2026_11_18", "Day 31 [potd_2026_11_18] — Synchrotron Cooling & Aging Break", None, "potd_2026_11_18_sol.svg"),
    ("potd_2026_11_19", "Day 32 [potd_2026_11_19] — Chandrasekhar White Dwarf", None, "potd_2026_11_19_sol.svg"),
    ("potd_2026_11_20", "Day 33 [potd_2026_11_20] — Solar Neutrinos & Borexino", None, "potd_2026_11_20_sol.svg"),
    ("potd_2026_11_21", "Day 34 [potd_2026_11_21] — Tidal Disruption by an SMBH", "potd_2026_11_21_desc.svg", "potd_2026_11_21_sol.svg"),
    ("potd_2026_11_22", "Day 35 [potd_2026_11_22] — Transonic Parker Solar Wind", None, "potd_2026_11_22_sol.svg"),
]

ROWS_F2B = [
    ("potd_2026_11_23", "Day 36 [potd_2026_11_23] — Oort Differential Rotation & Mass", "potd_2026_11_23_desc.svg", "potd_2026_11_23_sol.svg"),
    ("potd_2026_11_24", "Day 37 [potd_2026_11_24] — WLS Cepheid Period–Luminosity Law", None, "potd_2026_11_24_sol.svg"),
    ("potd_2026_11_25", "Day 38 [potd_2026_11_25] — Zenith Stars & Summer Triangle", "potd_2026_11_25_desc.svg", "potd_2026_11_25_sol.svg"),
    ("potd_2026_11_26", "Day 39 [potd_2026_11_26] — Hot Jupiter Transmission & Contrast", None, "potd_2026_11_26_sol.svg"),
    ("potd_2026_11_27", "Day 40 [potd_2026_11_27] — Drift Timing & Polar Alignment", "potd_2026_11_27_desc.svg", "potd_2026_11_27_sol.svg"),
    ("potd_2026_11_28", "Day 41 [potd_2026_11_28] — Detached Eclipsing SB2 Binary", "potd_2026_11_28_desc.svg", "potd_2026_11_28_sol.svg"),
    ("potd_2026_11_29", "Day 42 [potd_2026_11_29] — Flat ΛCDM Acceleration & Lookback", None, "potd_2026_11_29_sol.svg"),
    ("potd_2026_11_30", "Day 43 [potd_2026_11_30] — Star Formation & Salpeter IMF", None, "potd_2026_11_30_sol.svg"),
    ("potd_2026_12_01", "Day 44 [potd_2026_12_01] — Thermal Glow of Exoplanet & Star", None, "potd_2026_12_01_sol.svg"),
    ("potd_2026_12_02", "Day 45 [potd_2026_12_02] — Arctic Circumpolar & Midnight Sun", "potd_2026_12_02_desc.svg", "potd_2026_12_02_sol.svg"),
    ("potd_2026_12_03", "Day 46 [potd_2026_12_03] — Measuring H_0 from SNe Ia", None, "potd_2026_12_03_sol.svg"),
    ("potd_2026_12_04", "Day 47 [potd_2026_12_04] — Galilean Moons 1:2:4 Resonance", "potd_2026_12_04_desc.svg", "potd_2026_12_04_sol.svg"),
    ("potd_2026_12_05", "Day 48 [potd_2026_12_05] — CCD Plate Scale & Exposure Scaling", None, "potd_2026_12_05_sol.svg"),
    ("potd_2026_12_06", "Day 49 [potd_2026_12_06] — Open Cluster CMD & Turnoff Age", None, "potd_2026_12_06_sol.svg"),
    ("potd_2026_12_07", "Day 50 [potd_2026_12_07] — The Unexpected Impulse", "potd_2026_12_07_desc.svg", "potd_2026_12_07_sol.svg"),
    ("potd_2026_12_08", "Day 51 [potd_2026_12_08] — The Disappearing Star (Eclipse)", None, "potd_2026_12_08_sol.svg"),
    ("potd_2026_12_09", "Day 52 [potd_2026_12_09] — Looking Back in Time (EdS)", None, "potd_2026_12_09_sol.svg"),
    ("potd_2026_12_10", "Day 53 [potd_2026_12_10] — A Relativistic Messenger (Bondi k)", "potd_2026_12_10_desc.svg", "potd_2026_12_10_sol.svg"),
    ("potd_2026_12_11", "Day 54 [potd_2026_12_11] — Measuring an Impossible Star (H-R)", None, "potd_2026_12_11_sol.svg"),
    ("potd_2026_12_12", "Day 55 [potd_2026_12_12] — The Dance of Two Stars (Binary)", "potd_2026_12_12_desc.svg", "potd_2026_12_12_sol.svg"),
    ("potd_2026_12_13", "Day 56 [potd_2026_12_13] — The Clock in the Dark (Pulsar)", None, "potd_2026_12_13_sol.svg"),
    ("potd_2026_12_14", "Day 57 [potd_2026_12_14] — Diffraction-Limited Close Binary", "potd_2026_12_14_desc.svg", "potd_2026_12_14_sol.svg"),
    ("potd_2026_12_15", "Day 58 [potd_2026_12_15] — Expanding Strömgren Sphere (O6)", None, "potd_2026_12_15_sol.svg"),
    ("potd_2026_12_16", "Day 59 [potd_2026_12_16] — Warm Sub-Neptune Scale Height", None, "potd_2026_12_16_sol.svg"),
    ("potd_2026_12_17", "Day 60 [potd_2026_12_17] — Power-Law Disk & Oort Constants", None, "potd_2026_12_17_sol.svg"),
    ("potd_2026_12_18", "Day 61 [potd_2026_12_18] — Eddington Quartic & Upper Mass", None, "potd_2026_12_18_sol.svg"),
    ("potd_2026_12_19", "Day 62 [potd_2026_12_19] — Tromsø Midnight Sun & Refraction", "potd_2026_12_19_desc.svg", "potd_2026_12_19_sol.svg"),
    ("potd_2026_12_20", "Day 63 [potd_2026_12_20] — Superluminal Blazar Inversion", None, "potd_2026_12_20_sol.svg"),
    ("potd_2026_12_21", "Day 64 [potd_2026_12_21] — Thermal & Rotational Broadening", None, "potd_2026_12_21_sol.svg"),
    ("potd_2026_12_22", "Day 65 [potd_2026_12_22] — Inverse-Compton CMB & B_CMB(z)", "potd_2026_12_22_desc.svg", "potd_2026_12_22_sol.svg"),
    ("potd_2026_12_23", "Day 66 [potd_2026_12_23] — Kelvin–Helmholtz Hayashi Track", None, "potd_2026_12_23_sol.svg"),
    ("potd_2026_12_24", "Day 67 [potd_2026_12_24] — Millisecond Pulsar Shapiro Delay", "potd_2026_12_24_desc.svg", "potd_2026_12_24_sol.svg"),
    ("potd_2026_12_25", "Day 68 [potd_2026_12_25] — Hot Jupiter Darwin Stability", None, "potd_2026_12_25_sol.svg"),
    ("potd_2026_12_26", "Day 69 [potd_2026_12_26] — Bouguer Extinction Photometry", None, "potd_2026_12_26_sol.svg"),
    ("potd_2026_12_27", "Day 70 [potd_2026_12_27] — Spherical Top-Hat Cluster Collapse", None, "potd_2026_12_27_sol.svg"),
    ("potd_2026_12_28", "Day 71 [potd_2026_12_28] — Two-Element Radio Interferometer", "potd_2026_12_28_desc.svg", "potd_2026_12_28_sol.svg"),
    ("potd_2026_12_29", "Day 72 [potd_2026_12_29] — 21-cm Hyperfine H I Cloud Mass", "potd_2026_12_29_desc.svg", "potd_2026_12_29_sol.svg"),
    ("potd_2026_12_30", "Day 73 [potd_2026_12_30] — Parallax & Red Dwarf Closest App.", "potd_2026_12_30_desc.svg", "potd_2026_12_30_sol.svg"),
    ("potd_2026_12_31", "Day 74 [potd_2026_12_31] — Baade–Wesselink Cepheid Distance", None, "potd_2026_12_31_sol.svg"),
    ("potd_2027_01_01", "Day 75 [potd_2027_01_01] — SS 433 Twin-Jet Relativistic Doppler", "potd_2027_01_01_desc.svg", "potd_2027_01_01_sol.svg"),
    ("potd_2027_01_02", "Day 76 [potd_2027_01_02] — WD Gravitational Redshift & Mestel", None, "potd_2027_01_02_sol.svg"),
    ("potd_2027_01_03", "Day 77 [potd_2027_01_03] — Seyfert 1 Reverberation Mapping", "potd_2027_01_03_desc.svg", "potd_2027_01_03_sol.svg"),
]

ROWS_F2C = [
    ("potd_2027_01_04", "Day 78 [potd_2027_01_04] — Eccentric Exoplanet Transits (T9)", "potd/potd_2027_01_04_desc.svg", "potd/potd_2027_01_04_sol.svg"),
    ("potd_2027_01_05", "Day 79 [potd_2027_01_05] — Type Ia Ni-56/Co-56 Light Curve (T7)", "potd/potd_2027_01_05_desc.svg", "potd/potd_2027_01_05_sol.svg"),
    ("potd_2027_01_06", "Day 80 [potd_2027_01_06] — Epicycles & Lindblad Resonances (T10)", "potd/potd_2027_01_06_desc.svg", "potd/potd_2027_01_06_sol.svg"),
    ("potw_2026_w11", "Week 11 [potw_2026_w11] — Echelle Gratings & RV Precision (T3)", "rotations/potw_2026_w11_desc.svg", "rotations/potw_2026_w11_sol.svg"),
    ("potw_2027_w12", "Week 12 [potw_2027_w12] — Sedov–Taylor & Radiative SNR (T6)", "rotations/potw_2027_w12_desc.svg", "rotations/potw_2027_w12_sol.svg"),
]


def load_fonts():
    try:
        return (
            ImageFont.truetype("/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf", 24),
            ImageFont.truetype("/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf", 14),
            ImageFont.truetype("/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf", 13),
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
    scale = min((target_w - 14) / im.width, (target_h - 14) / im.height)
    nw, nh = max(1, int(im.width * scale)), max(1, int(im.height * scale))
    resized = im.resize((nw, nh), Image.Resampling.LANCZOS)
    canvas.paste(resized, ((target_w - nw) // 2, (target_h - nh) // 2))
    return canvas


def build_sheet(
    rows_subset,
    svg_dir: Path,
    png_map: dict[Path, Path],
    title_text: str,
    tile_w: int = 780,
    tile_h: int = 440,
) -> Image.Image:
    font_title, font_sub, font_meta = load_fonts()
    hdr_h = 64
    sub_h = 32
    pad = 20
    total_w = pad * 3 + tile_w * 2
    total_h = hdr_h + len(rows_subset) * (sub_h + tile_h + pad) + pad

    sheet = Image.new("RGB", (total_w, total_h), (244, 246, 250))
    draw = ImageDraw.Draw(sheet)
    draw.text((pad, 18), title_text, fill=(20, 24, 34), font=font_title)

    y = hdr_h
    for uid, label, left_spec, right_spec in rows_subset:
        # Left header
        if left_spec == "__BUCKET_D__":
            left_hdr = f"{label}  |  Bucket D (Pure Algebraic Ratio — Skipped)"
            left_color = (128, 134, 148)
        elif left_spec is None:
            left_hdr = f"{label}  |  Statement (Text-Only)"
            left_color = (110, 118, 132)
        elif left_spec.startswith("__BUCKET_A__:"):
            rel = left_spec.split(":", 1)[1]
            left_hdr = f"{label}  |  Bucket A Preserved ({Path(rel).name})"
            left_color = (30, 122, 70)
        else:
            sp = svg_dir / left_spec
            kb = sp.stat().st_size / 1024.0
            left_hdr = f"{label}  |  desc ({kb:.1f} KB)"
            left_color = (35, 42, 56)

        # Right header
        if right_spec == "__BUCKET_D__":
            right_hdr = f"{uid}  |  Skipped (Bucket D)"
            right_color = (128, 134, 148)
        else:
            sp_r = svg_dir / right_spec
            kb_r = sp_r.stat().st_size / 1024.0
            right_hdr = f"Solution  |  {right_spec} ({kb_r:.1f} KB)"
            right_color = (25, 92, 168)

        draw.text((pad, y + 7), left_hdr, fill=left_color, font=font_sub)
        draw.text((pad * 2 + tile_w, y + 7), right_hdr, fill=right_color, font=font_sub)
        y += sub_h

        # Left tile
        if left_spec == "__BUCKET_D__":
            left_tile = Image.new("RGB", (tile_w, tile_h), (249, 250, 252))
            td = ImageDraw.Draw(left_tile)
            td.text((tile_w // 2 - 140, tile_h // 2 - 16), "Bucket D — Intentionally Skipped", fill=(110, 118, 132), font=font_sub)
            td.text((tile_w // 2 - 205, tile_h // 2 + 12), "Pure Wien / Stefan-Boltzmann ratio problem; diagram adds zero value.", fill=(138, 144, 158), font=font_meta)
            border_l = (205, 212, 222)
        elif left_spec is None:
            left_tile = Image.new("RGB", (tile_w, tile_h), (250, 251, 253))
            td = ImageDraw.Draw(left_tile)
            td.text((tile_w // 2 - 150, tile_h // 2 - 16), "Intentional Text-Only Statement", fill=(100, 108, 122), font=font_sub)
            td.text((tile_w // 2 - 195, tile_h // 2 + 12), "Setup is self-contained prose; diagram placed in Solution only.", fill=(130, 138, 150), font=font_meta)
            border_l = (205, 212, 222)
        elif left_spec.startswith("__BUCKET_A__:"):
            orig_p = REPO_ROOT / left_spec.split(":", 1)[1]
            left_tile = fit_tile(Image.open(orig_p), tile_w, tile_h)
            border_l = (30, 135, 75)
        else:
            left_tile = fit_tile(Image.open(png_map[svg_dir / left_spec]), tile_w, tile_h)
            border_l = (190, 198, 210)

        # Right tile
        if right_spec == "__BUCKET_D__":
            right_tile = Image.new("RGB", (tile_w, tile_h), (249, 250, 252))
            td = ImageDraw.Draw(right_tile)
            td.text((tile_w // 2 - 115, tile_h // 2 - 8), "No Solution Figure (Bucket D)", fill=(118, 126, 140), font=font_sub)
            border_r = (205, 212, 222)
        else:
            right_tile = fit_tile(Image.open(png_map[svg_dir / right_spec]), tile_w, tile_h)
            border_r = (29, 99, 184)

        sheet.paste(left_tile, (pad, y))
        sheet.paste(right_tile, (pad * 2 + tile_w, y))
        draw.rectangle([pad, y, pad + tile_w, y + tile_h], outline=border_l, width=2)
        draw.rectangle([pad * 2 + tile_w, y, pad * 2 + tile_w * 2, y + tile_h], outline=border_r, width=2)
        y += tile_h + pad

    return sheet


def main() -> int:
    parser = argparse.ArgumentParser(description="Build Wave F1, F2A, F2B, or F2C visual contact sheet PNG.")
    parser.add_argument("--wave", choices=["f1", "f2a", "f2b", "f2c"], default="f1")
    parser.add_argument("--out", type=Path, default=None)
    parser.add_argument("--slices-dir", type=Path, default=None, help="Optional dir for zoomed high-res QA slices.")
    args = parser.parse_args()

    if args.wave == "f1":
        rows = ROWS_F1
        svg_dir = ROT_DIR
        out_path = args.out or DEFAULT_OUT_F1
        title = "Wave F1 Contact Sheet — Flagship POTM (2) & POTW (10) Vector Figures (22 SVGs + 1 Bucket A Preserved)"
        full_tile = (780, 440)
        slice_rows = 4
    elif args.wave == "f2a":
        rows = ROWS_F2A
        svg_dir = POTD_DIR
        out_path = args.out or DEFAULT_OUT_F2A
        title = "Wave F2A Contact Sheet — POTD Days 1–35 Vector Figures (52 SVGs + 1 Bucket A Preserved, Day 10 Bucket D Skipped)"
        full_tile = (640, 330)
        slice_rows = 5
    elif args.wave == "f2b":
        rows = ROWS_F2B
        svg_dir = POTD_DIR
        out_path = args.out or DEFAULT_OUT_F2B
        title = "Wave F2B Contact Sheet — POTD Days 36–77 Vector Figures (60 SVGs: 18 Statement + 42 Solution)"
        full_tile = (640, 330)
        slice_rows = 5
    else:
        rows = ROWS_F2C
        svg_dir = FIGURES_DIR
        out_path = args.out or DEFAULT_OUT_F2C
        title = "Wave F2C Contact Sheet — New POTDs (Days 78–80) & POTWs (Weeks 11–12) Vector Figures (10 SVGs)"
        full_tile = (780, 440)
        slice_rows = 5

    svg_paths: list[Path] = []
    for _uid, _label, left_spec, right_spec in rows:
        if left_spec and not left_spec.startswith("__BUCKET_"):
            svg_paths.append(svg_dir / left_spec)
        if right_spec and not right_spec.startswith("__BUCKET_"):
            svg_paths.append(svg_dir / right_spec)

    with tempfile.TemporaryDirectory() as tmp:
        png_map = rasterize_all_svgs(svg_paths, Path(tmp), scale=2.0)

        full_sheet = build_sheet(rows, svg_dir, png_map, title, tile_w=full_tile[0], tile_h=full_tile[1])
        out_path.parent.mkdir(parents=True, exist_ok=True)
        full_sheet.save(out_path, format="PNG", optimize=True)
        print(f"Saved contact sheet -> {out_path} ({full_sheet.width}x{full_sheet.height}, {out_path.stat().st_size / 1024:.0f} KB)")

        if args.slices_dir is not None:
            args.slices_dir.mkdir(parents=True, exist_ok=True)
            total_slices = (len(rows) + slice_rows - 1) // slice_rows
            for idx in range(0, len(rows), slice_rows):
                chunk = rows[idx : idx + slice_rows]
                s_num = idx // slice_rows + 1
                sl = build_sheet(
                    chunk, svg_dir, png_map,
                    f"Wave {args.wave.upper()} QA Slice {s_num}/{total_slices} (Rows {idx + 1}-{idx + len(chunk)})",
                    tile_w=780, tile_h=410,
                )
                sp_out = args.slices_dir / f"wave_{args.wave}_slice_{s_num}.png"
                sl.save(sp_out, format="PNG", optimize=True)
                print(f"Saved QA slice -> {sp_out} ({sl.width}x{sl.height})")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
