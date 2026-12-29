#!/usr/bin/env python3
"""
Wave F3B Deterministic SVG Generator — USAAAO NAO / NAC 2014–2019
(scripts/figures/waves/wave_f3b_usaaao_nao_2014_2019.py).

Imports exclusively from scripts/figures/ggb_engine.py (`theme="ggb_match"`) so
every historical USAAAO NAO diagram maintains 1:1 visual parity with Waves F1,
F2A, F2B, F2C, and F3A while preserving all 13 official Bucket A exam JPEGs
(2014–2019) completely untouched.

Outputs 91 deterministic SVGs (17 _desc.svg + 74 _sol.svg) across 74 figured
problems in js/data/usaaao_nao_2014.js through usaaao_nao_2019.js into
assets/img/figures/usaaao_nao/.
"""

from __future__ import annotations

import math
import sys
from pathlib import Path

import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq

REPO_ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(REPO_ROOT / "scripts" / "figures"))

from ggb_engine import GGBCanvas, Optics2D, Orbit2D, Plot2D, Relativity2D, Sphere3D  # noqa: E402

OUT_DIR = REPO_ROOT / "assets" / "img" / "figures" / "usaaao_nao"


def info_card(
    c: GGBCanvas,
    x: float,
    y: float,
    w: float,
    title: str,
    rows: list[tuple[str, str]],
    row_h: float = 52.0,
    eq_size: float = 12.0,
) -> float:
    """Draw a clean GeoGebra-style side summary box with generous padding."""
    h = 46.0 + len(rows) * row_h + 14.0
    c.polygon(
        [(x, y), (x + w, y), (x + w, y + h), (x, y + h)],
        stroke="card_stroke",
        fill="card_fill",
        fill_opacity=0.95,
        width=1.2,
        layer="fills",
    )
    c.label(x + 15.0, y + 28.0, title, color="black", size=13.5, bold=True, halo=False)
    yy = y + 56.0
    for lbl, eq in rows:
        c.label(
            x + 15.0,
            yy,
            lbl,
            color="muted",
            size=11.2,
            math=("\\" in lbl or "_" in lbl or "^" in lbl),
            halo=False,
        )
        c.label(x + 15.0, yy + 19.0, eq, color="black", size=eq_size, math=True, halo=False)
        yy += row_h
    return y + h


def draw_box(
    c: GGBCanvas,
    x: float,
    y: float,
    w: float,
    h: float,
    stroke: str = "card_stroke",
    fill: str = "card_fill",
    width: float = 1.4,
    fill_opacity: float = 0.95,
    layer: str = "fills",
) -> None:
    """Draw a clean axis-aligned box using GGBCanvas.polygon."""
    c.polygon(
        [(x, y), (x + w, y), (x + w, y + h), (x, y + h)],
        stroke=stroke,
        fill=fill,
        width=width,
        fill_opacity=fill_opacity,
        layer=layer,
    )


def solve_kepler_E(M_arr: np.ndarray, e: float) -> np.ndarray:
    """Solve Kepler's equation E - e sin E = M via Newton-Raphson."""
    E = M_arr + e * np.sin(M_arr)
    for _ in range(14):
        E = E - (E - e * np.sin(E) - M_arr) / (1.0 - e * np.cos(E))
    return E


# ===========================================================================
# 2014 NAO (Inaugural Exam) — 14 SVGs (1 desc + 13 sol); 6 Bucket D skipped
# ===========================================================================


def nao2014_p3_sol() -> GGBCanvas:
    """Lunar phase from 8 pm upper meridian culmination (120° E → Waxing Gibbous)."""
    c = GGBCanvas(width=900, height=460, theme="ggb_match", title="USAAAO NAO 2014 Q3 — Lunar Phase from 8 pm Culmination")
    cx, cy = 310.0, 232.0
    r_orb = 148.0
    r_earth = 34.0

    for ry in (110, 170, 232, 294, 354):
        c.vector((28, ry), (94, ry), color="gold", width=2.0)
    c.label(60, 82, "Sunlight", color="amber", size=12.6, bold=True, anchor="middle")
    c.label(60, 99, "(Noon side)", color="muted", size=10.5, anchor="middle")

    c.circle(cx, cy, r_orb, stroke="muted", width=1.6, dash="5,4")
    c.arc(cx, cy, r_orb, 200, 232, stroke="blue", width=2.0, arrow_end=True, small_arrow=True)

    c.circle(cx, cy, r_earth, stroke="blue", fill="sky", fill_opacity=0.35, width=2.0, layer="fills")
    th = np.linspace(-math.pi / 2, math.pi / 2, 40)
    night_pts = [(cx + r_earth * math.cos(t), cy + r_earth * math.sin(t)) for t in th]
    c.polygon(night_pts, stroke="none", fill="ink", fill_opacity=0.30, layer="fills")
    c.label(cx, cy + 4, "Earth", color="black", size=11.0, bold=True, anchor="middle")

    time_ticks = [
        (180, "12 pm", (-26, 4)),
        (270, "6 pm", (0, 20)),
        (0, "12 am", (26, 4)),
        (90, "6 am", (0, -14)),
    ]
    for deg, lbl, (dx, dy) in time_ticks:
        rad = math.radians(deg)
        px, py = cx + r_earth * math.cos(rad), cy - r_earth * math.sin(rad)
        c.point(px, py, color="blue", r=3.0, avoid_collisions=False)
        c.label(px + dx, py + dy, lbl, color="blue", size=10.0, anchor="middle")

    def draw_moon(deg: float, name: str, sub: str, highlight: bool = False, off=(0, 0)):
        rad = math.radians(deg)
        mx, my = cx + r_orb * math.cos(rad), cy - r_orb * math.sin(rad)
        mr = 13.0 if highlight else 9.5
        c.circle(mx, my, mr, stroke="crimson" if highlight else "ink", fill="gold_fill" if highlight else "bg", width=2.2 if highlight else 1.4, layer="points")
        t_s = np.linspace(-math.pi / 2, math.pi / 2, 24)
        dark = [(mx + mr * math.cos(t), my + mr * math.sin(t)) for t in t_s]
        c.polygon(dark, stroke="none", fill="ink", fill_opacity=0.65, layer="points")
        c.label(mx + off[0], my + off[1], name, color="crimson" if highlight else "black", size=11.8 if highlight else 10.6, bold=highlight, anchor="middle")
        if sub:
            c.label(mx + off[0], my + off[1] + 15, sub, color="muted", size=9.8, anchor="middle")
        return (mx, my)

    p_new = draw_moon(180, "New Moon", "(12 pm, 0°)", False, (-4, -26))
    draw_moon(270, "First Quarter", "(6 pm, 90° E)", False, (-10, 26))
    draw_moon(0, "Full Moon", "(12 am, 180°)", False, (8, -26))
    draw_moon(90, "Third Quarter", "(6 am, 270° E)", False, (0, -28))
    p_8pm = draw_moon(300, "Moon at 8 pm", "Waxing Gibbous", True, (68, 12))

    c.dashed((cx, cy), p_new, color="gold", width=1.6, dash="4,3")
    c.segment((cx, cy), p_8pm, color="crimson", width=2.2)
    c.angle_arc((cx, cy), p_new, p_8pm, r=66.0, label="120° E (8 h)", color="crimson", fill_opacity=0.14)

    info_card(
        c, 556.0, 70.0, 320.0, "Meridian Culmination Rule",
        [
            ("Sun culminates at noon:", "t_\\odot = 12\\text{ pm}  (0^\\circ)"),
            ("Moon culminates 8 h later:", "\\Delta\\alpha = 8\\text{ h} \\times 15^\\circ/\\text{h} = 120^\\circ\\text{ E}"),
            ("Quarter vs. Full bounds:", "90^\\circ\\text{ (6 pm)} < 120^\\circ < 180^\\circ\\text{ (12 am)}"),
            ("Phase classification:", "\\text{Waxing Gibbous  —  Answer (C)}"),
        ],
        row_h=64.0,
        eq_size=11.6,
    )
    return c


def nao2014_p4_sol() -> GGBCanvas:
    """Evolutionary sequence of a 1 M_sun star on the H–R diagram (Q4)."""
    c = GGBCanvas(width=900, height=470, theme="ggb_match", title="USAAAO NAO 2014 Q4 — 1 M_sun Stellar Evolution Track on H–R Diagram")
    p = Plot2D(
        c, rect=(74, 48, 466, 368),
        xlim=(5.0, 3.4), ylim=(-3.8, 4.15),
        xlabel="log₁₀(T_{eff} / K)   [Hotter ←]",
        ylabel="log₁₀(L / L_☉)",
        xticks=[5.0, 4.6, 4.2, 3.8, 3.4],
        yticks=[-3, -2, -1, 0, 1, 2, 3],
        title="1 M_☉ Evolutionary Track",
    )

    ms_T = np.array([4.55, 4.25, 4.00, 3.84, 3.76, 3.66, 3.55])
    ms_L = np.array([3.6, 2.5, 1.4, 0.4, 0.0, -0.8, -1.8])
    p.curve(ms_T, ms_L, color="muted", width=2.0, dash="6,4")
    zx, zy = p.pt(4.14, 1.55)
    c.label(zx, zy, "ZAMS", color="muted", size=10.6, anchor="middle")

    trk_T = np.array([3.762, 3.74, 3.70, 3.66, 3.60, 3.53, 3.67, 3.65, 3.54, 3.49, 3.85, 4.45, 4.88, 4.78, 4.55, 4.25, 3.98])
    trk_L = np.array([0.00, 0.35, 0.55, 1.15, 2.05, 3.30, 1.72, 1.80, 2.75, 3.45, 3.45, 3.40, 2.90, 0.80, -0.60, -1.95, -3.05])
    p.curve(trk_T[:6], trk_L[:6], color="crimson", width=2.6)
    p.curve(trk_T[5:7], trk_L[5:7], color="gold", width=2.2, dash="4,3")
    p.curve(trk_T[6:13], trk_L[6:13], color="blue", width=2.4)
    p.curve(trk_T[12:], trk_L[12:], color="teal", width=2.4)

    stages = [
        (3.762, 0.00, "1. MS (Sun)", "crimson", (-10, 22)),
        (3.60, 2.05, "2. RGB", "crimson", (-42, 4)),
        (3.53, 3.30, "3. He Flash", "amber", (-54, -18)),
        (4.68, 3.22, "4. Planetary Nebula", "blue", (-18, 22)),
        (4.25, -1.95, "5. White Dwarf", "teal", (-10, 22)),
    ]
    for tx, ty, lbl, col, (dx, dy) in stages:
        sx, sy = p.pt(tx, ty)
        c.point(sx, sy, color=col, r=5.2, avoid_collisions=False)
        c.label(sx + dx, sy + dy, lbl, color=col, size=10.8, bold=True, anchor="middle")

    c.vector(p.pt(3.64, 1.45), p.pt(3.61, 1.90), color="crimson", width=2.2)
    c.vector(p.pt(3.95, 3.44), p.pt(4.22, 3.42), color="blue", width=2.2)
    c.vector(p.pt(4.65, 0.0), p.pt(4.42, -1.25), color="teal", width=2.2)

    info_card(
        c, 560.0, 56.0, 318.0, "1 M_☉ Chronological Stages",
        [
            ("1. Core H fusion:", "\\text{Main Sequence  (~10 Gyr)}"),
            ("2. H-shell expansion:", "\\text{Red-Giant Branch (RGB)}"),
            ("3. Degenerate He ignition:", "\\text{Helium Flash at RGB tip } (10^8\\text{ K})"),
            ("4. AGB envelope ejection:", "\\text{Planetary Nebula}"),
            ("5. Bare C–O core cooling:", "\\text{White Dwarf  —  Answer (A)}"),
        ],
        row_h=60.0,
        eq_size=11.0,
    )
    return c


def nao2014_p6_sol() -> GGBCanvas:
    """Sun–Earth L2 orbit dynamics & single-sided sunshield geometry for JWST (Q6)."""
    c = GGBCanvas(width=900, height=445, theme="ggb_match", title="USAAAO NAO 2014 Q6 — Sun–Earth L2 Halo Orbit for JWST")
    y0 = 230.0
    x_sun = 92.0
    x_earth = 328.0
    x_l2 = 468.0
    x_l1 = 232.0

    c.dashed((x_sun, y0), (545, y0), color="muted", width=1.4, dash="5,4")

    r_e = 16.0
    c.polygon(
        [(x_earth, y0 - r_e), (x_l2 + 30, y0 - 4.0), (x_l2 + 30, y0 + 4.0), (x_earth, y0 + r_e)],
        stroke="none", fill="ink", fill_opacity=0.14, layer="fills",
    )
    c.label(396, y0 + 24, "Earth shadow", color="muted", size=9.8, anchor="middle")
    c.label(396, y0 + 38, "(JWST avoids)", color="muted", size=9.5, anchor="middle")

    c.body(x_sun, y0, 32.0, kind="sun", label="Sun", label_offset=(0, 48))
    c.circle(x_earth, y0, 50.0, stroke="muted", width=1.1, dash="3,3")
    c.body(x_earth, y0, r_e, kind="earth", label="Earth", label_offset=(-2, -30))
    c.point(x_earth - 35, y0 - 35, label="Moon", color="muted", r=4.0, offset=(-24, -10), avoid_collisions=False, label_size=10.0)

    c.point(x_l1, y0, label="L₁", color="muted", r=3.5, offset=(0, -14), avoid_collisions=False, label_size=11.0)
    c.point(x_l2, y0, label="L₂", color="crimson", r=4.6, offset=(16, 16), avoid_collisions=False, label_size=12.0)

    th = np.linspace(0, 2 * math.pi, 100)
    c.polyline([(x_l2 + 24.0 * math.cos(t), y0 + 82.0 * math.sin(t)) for t in th], stroke="teal", width=2.2, dash="5,3")
    c.label(x_l2, y0 - 94, "Halo Orbit around L₂", color="teal", size=11.2, bold=True, anchor="middle")

    jx, jy = x_l2 + 6.0, y0 - 58.0
    c.segment((jx - 10, jy - 18), (jx - 10, jy + 18), color="amber", width=3.4)
    c.segment((jx - 5, jy - 15), (jx - 5, jy + 15), color="gold", width=2.2)
    c.circle(jx + 10, jy, 9.0, stroke="blue", fill="sky", fill_opacity=0.4, width=1.8)
    c.label(jx + 44, jy - 8, "JWST", color="blue", size=11.8, bold=True, anchor="middle")
    c.label(jx + 56, jy + 8, "(IR Optics)", color="muted", size=9.8, anchor="middle")
    c.label(jx - 56, jy - 16, "Sunshield", color="amber", size=10.2, bold=True, anchor="middle")

    c.segment((x_sun + 36, y0 + 112), (x_earth, y0 + 112), color="blue", width=1.5)
    c.label((x_sun + 36 + x_earth) / 2, y0 + 130, "1 AU (1.50 × 10⁸ km)", color="blue", size=10.6, anchor="middle")
    c.segment((x_earth, y0 + 112), (x_l2, y0 + 112), color="crimson", width=1.5)
    c.label((x_earth + x_l2) / 2, y0 + 130, "1.5 × 10⁶ km", color="crimson", size=10.4, anchor="middle")
    c.label(275, 412, "Schematic not to scale (r_{L2} ≈ 0.01 AU)", color="muted", size=10.0, anchor="middle")

    info_card(
        c, 558.0, 62.0, 322.0, "Why Sun–Earth L₂?",
        [
            ("Co-rotating equilibrium:", "P_{L2} = P_\\oplus = 1.00\\text{ yr}"),
            ("Gravity + centrifugal balance:", "\\text{Minimal station-keeping } \\Delta v"),
            ("Thermal + solar power:", "\\text{Halo orbit avoids Earth's shadow}"),
            ("Correct option:", "\\text{Low energy upkeep — Answer (A)}"),
        ],
        row_h=64.0,
        eq_size=11.3,
    )
    return c


def nao2014_p8_sol() -> GGBCanvas:
    """8-inch f/6 Dobsonian + 12 mm eyepiece magnification ray trace (Q8)."""
    c = GGBCanvas(width=900, height=445, theme="ggb_match", title="USAAAO NAO 2014 Q8 — Telescope Angular Magnification (102×)")
    opt = Optics2D(c, x0=36.0, x1=540.0, axis_y=226.0)
    x_obj = 128.0
    x_foc = 382.0
    x_eye = 448.0

    opt.draw_thin_lens(x_obj, half_h=108.0, f=0.0, label="Objective (D = 203.2 mm)", color="blue")
    opt.draw_thin_lens(x_eye, half_h=48.0, f=x_eye - x_foc, label="Eyepiece (f_e = 12 mm)", color="teal")
    c.point(x_foc, 226.0, label="F_o = F_e", color="crimson", r=4.2, offset=(0, 22), avoid_collisions=False, label_size=10.8)

    y_top, y_bot = 226.0 - 82.0, 226.0 + 82.0
    y_e_bot = 226.0 + 82.0 * (x_eye - x_foc) / (x_foc - x_obj)
    y_e_top = 226.0 - 82.0 * (x_eye - x_foc) / (x_foc - x_obj)
    c.polyline([(42, y_top), (x_obj, y_top), (x_foc, 226.0), (x_eye, y_e_bot), (534, y_e_bot)], stroke="blue", width=2.0)
    c.polyline([(42, y_bot), (x_obj, y_bot), (x_foc, 226.0), (x_eye, y_e_top), (534, y_e_top)], stroke="blue", width=2.0)

    th_o = math.radians(8.5)
    y_img = 226.0 + (x_foc - x_obj) * math.tan(th_o)
    slope_e = (y_img - 226.0) / (x_eye - x_foc)
    c.polyline([(42, 226.0 - (x_obj - 42) * math.tan(th_o)), (x_obj, 226.0), (x_foc, y_img)], stroke="crimson", width=2.0)
    c.polyline([(x_foc, y_img), (x_eye, 226.0), (534, 226.0 - (534 - x_eye) * slope_e)], stroke="crimson", width=2.0)

    c.angle_arc((x_obj, 226.0), (x_obj + 55, 226.0), (x_foc, y_img), r=52.0, label="\\theta_o", color="crimson", fill_opacity=0.16)
    c.angle_arc((x_eye, 226.0), (x_eye + 46, 226.0), (534, 226.0 - (534 - x_eye) * slope_e), r=38.0, label="\\theta_e", color="crimson", fill_opacity=0.16)

    c.segment((x_obj, 372), (x_foc, 372), color="teal", width=1.6)
    c.label((x_obj + x_foc) / 2, 392, "F = 6 D = 1219.2 mm", color="teal", size=11.0, bold=True, anchor="middle")
    c.segment((x_foc, 372), (x_eye, 372), color="amber", width=1.6)
    c.label((x_foc + x_eye) / 2 + 16, 392, "f_e = 12 mm", color="amber", size=10.6, bold=True, anchor="middle")

    info_card(
        c, 560.0, 62.0, 320.0, "8-in f/6 Dobsonian",
        [
            ("Aperture diameter:", "D = 8 \\times 25.4\\text{ mm} = 203.2\\text{ mm}"),
            ("Objective focal length:", "F = N D = 6 \\times 203.2 = 1219.2\\text{ mm}"),
            ("Angular magnification:", "M = \\theta_e / \\theta_o = F / f_e = 1219.2 / 12"),
            ("Result:", "M = 101.6\\times \\approx 100\\times\\text{  —  Answer (C)}"),
        ],
        row_h=64.0,
        eq_size=11.2,
    )
    return c


def nao2014_p9_sol() -> GGBCanvas:
    """Limiting magnitude gain Δm = 5 log10(D / 5 mm) for D = 200 mm (Q9)."""
    c = GGBCanvas(width=900, height=455, theme="ggb_match", title="USAAAO NAO 2014 Q9 — Limiting Magnitude Gain vs. Aperture")
    p = Plot2D(
        c, rect=(74, 48, 466, 355),
        xlim=(0.0, 260.0), ylim=(0.0, 9.5),
        xlabel="Telescope Aperture D (mm)",
        ylabel="Magnitude Gain Δm (mag)",
        xticks=[0, 50, 100, 150, 200, 250],
        yticks=[0, 2, 4, 6, 8],
        title="Δm = 5 log₁₀(D / 5 mm)",
    )
    D_arr = np.linspace(5.0, 255.0, 300)
    dm_arr = 5.0 * np.log10(D_arr / 5.0)
    p.curve(D_arr, dm_arr, color="blue", width=2.6)

    px200, py200 = p.pt(200.0, 8.01)
    c.dashed((px200, p.ty(0.0)), (px200, py200), color="crimson", dash="4,4", width=1.6)
    c.dashed((p.tx(0.0), py200), (px200, py200), color="crimson", dash="4,4", width=1.6)
    p.marker(5.0, 0.0, label="Eye (5 mm)", color="teal", r=4.6, offset=(42, -16), label_size=10.6)
    p.marker(50.0, 5.0, label="50 mm (+5.0)", color="muted", r=4.2, offset=(50, 12), label_size=10.2)
    p.marker(200.0, 8.01, label="(200 mm, +8.01 mag)", color="crimson", r=5.6, offset=(-76, -16), label_size=11.0)

    info_card(
        c, 560.0, 62.0, 320.0, "Light-Gathering Gain",
        [
            ("Aperture ratio:", "D_{tel} / D_{eye} = 200\\text{ mm} / 5\\text{ mm} = 40"),
            ("Collecting area ratio:", "F_{tel} / F_{eye} = (D_{tel} / D_{eye})^2 = 1600"),
            ("Pogson magnitude gain:", "\\Delta m = 2.5 \\log_{10}(1600) = 5 \\log_{10}(40)"),
            ("Limiting magnitude gain:", "\\Delta m = 8.01\\text{ mag} \\approx 8.0\\text{  —  Answer (C)}"),
        ],
        row_h=64.0,
        eq_size=11.1,
    )
    return c


def nao2014_p10_sol() -> GGBCanvas:
    """Equatorial vs. Alt-Azimuth telescope mount diurnal tracking geometry (Q10)."""
    c = GGBCanvas(width=900, height=455, theme="ggb_match", title="USAAAO NAO 2014 Q10 — Equatorial vs. Alt-Azimuth Mount Tracking")

    draw_box(c, 28, 36, 405, 344, stroke="card_stroke", fill="card_fill", fill_opacity=0.65)
    c.label(230, 62, "Equatorial Mount (1-Axis Tracking)", color="blue", size=13.4, bold=True, anchor="middle")
    c.arc(170, 320, 210, 45, 118, stroke="gold", width=2.2, dash="5,4")
    c.label(266, 134, "Diurnal Star Path", color="amber", size=10.8, anchor="middle")
    p_base = (170, 320)
    p_ncp = (78, 128)
    c.dashed((65, 320), (385, 320), color="muted", width=1.4, dash="4,3")
    c.label(354, 336, "Horizon (N)", color="muted", size=10.0, anchor="middle")
    c.vector(p_base, p_ncp, color="blue", width=2.8, label="Polar (RA) Axis → NCP", label_offset=(64, -18))
    c.angle_arc(p_base, (90, 320), p_ncp, r=42.0, label="\\phi", color="blue", fill_opacity=0.18)
    c.arc(170, 320, 148, 52, 112, stroke="blue", width=2.8, arrow_end=True)
    c.label(280, 214, "Constant 15°/h RA drive", color="blue", size=10.8, bold=True, anchor="middle")
    c.label(280, 232, "No field rotation", color="teal", size=10.4, anchor="middle")

    draw_box(c, 462, 36, 408, 344, stroke="card_stroke", fill="card_fill", fill_opacity=0.65)
    c.label(666, 62, "Alt-Azimuth Mount (2-Axis Tracking)", color="crimson", size=13.4, bold=True, anchor="middle")
    ax_x, ax_y = 540, 320
    c.dashed((488, 320), (842, 320), color="muted", width=1.4, dash="4,3")
    c.vector((ax_x, ax_y), (ax_x, 118), color="crimson", width=2.6, label="Azimuth Axis (Zenith)", label_offset=(62, -10))
    c.label(816, 336, "Horizon", color="muted", size=10.0, anchor="middle")
    c.arc(610, 320, 195, 42, 108, stroke="gold", width=2.2, dash="5,4")
    step_pts = []
    angs = np.linspace(105, 45, 7)
    for i in range(len(angs) - 1):
        a1, a2 = math.radians(angs[i]), math.radians(angs[i + 1])
        x1, y1 = 610 + 195 * math.cos(a1), 320 - 195 * math.sin(a1)
        x2, y2 = 610 + 195 * math.cos(a2), 320 - 195 * math.sin(a2)
        if not step_pts:
            step_pts.append((x1, y1))
        step_pts.append((x2, y1))
        step_pts.append((x2, y2))
    c.polyline(step_pts, stroke="crimson", width=2.2)
    c.label(724, 152, "Dual-axis Alt + Az", color="crimson", size=10.8, bold=True, anchor="middle")
    c.label(724, 169, "varying slew rates", color="crimson", size=10.4, anchor="middle")
    c.label(724, 240, "Introduces field rotation", color="muted", size=10.4, anchor="middle")

    draw_box(c, 28, 392, 842, 44, stroke="blue", fill="sky", fill_opacity=0.12)
    c.label(449, 419, "Equatorial advantage: polar-aligned single-axis diurnal tracking at constant sidereal rate — Answer (B)", color="black", size=12.0, bold=True, anchor="middle")
    return c


def nao2014_p12_sol() -> GGBCanvas:
    """Circumpolar star criterion from Romania (φ = 44°25' N, δ > +45°35') (Q12)."""
    c = GGBCanvas(width=900, height=465, theme="ggb_match", title="USAAAO NAO 2014 Q12 — Circumpolar Cap at φ = 44°25' N (Romania)")
    cx, cy = 278.0, 242.0
    R = 176.0
    phi = math.radians(44.0 + 25.0 / 60.0)

    c.circle(cx, cy, R, stroke="black", width=2.0)

    ncp_ang = math.pi - phi
    p_ncp = (cx + R * math.cos(ncp_ang), cy - R * math.sin(ncp_ang))
    p_n = (cx - R, cy)
    p_s = (cx + R, cy)
    p_z = (cx, cy - R)

    c.segment(p_n, p_s, color="black", width=2.2)
    c.dashed((cx, cy), p_z, color="muted", width=1.4, dash="4,4")
    c.dashed((cx, cy), p_ncp, color="blue", width=1.8, dash="5,3")
    c.angle_arc((cx, cy), p_n, p_ncp, r=48.0, label="\\phi = 44^\\circ 25'", color="blue", fill_opacity=0.18)

    eq_u = (cx + R * math.cos(math.pi / 2 - phi), cy - R * math.sin(math.pi / 2 - phi))
    eq_l = (cx - R * math.cos(math.pi / 2 - phi), cy + R * math.sin(math.pi / 2 - phi))
    c.dashed(eq_u, eq_l, color="teal", width=1.8, dash="6,4")
    c.label(eq_u[0] + 18, eq_u[1] - 10, "Cel. Eq.", color="teal", size=10.6, anchor="start")

    b_top = (cx + R * math.cos(math.pi - 2 * phi), cy - R * math.sin(math.pi - 2 * phi))
    cap_angs = np.linspace(math.pi, math.pi - 2 * phi, 40)
    cap_pts = [(cx + R * math.cos(a), cy - R * math.sin(a)) for a in cap_angs] + [p_n]
    c.polygon(cap_pts, stroke="none", fill="sky", fill_opacity=0.22, layer="fills")
    c.segment(p_n, b_top, color="blue", width=2.2)
    c.label(b_top[0] + 8, b_top[1] - 12, "δ = +45°35' limit", color="blue", size=10.4, bold=True, anchor="start")

    stars = [
        (51.0 + 26.0 / 60.0, "green", 2.4, True),
        (40.0 + 23.0 / 60.0, "crimson", 1.8, False),
        (31.0 + 36.0 / 60.0, "amber", 1.5, False),
    ]
    for dec_deg, col, w, is_circ in stars:
        p_dist = math.radians(90.0 - dec_deg)
        a_hi = ncp_ang - p_dist
        a_lo = ncp_ang + p_dist
        hi = (cx + R * math.cos(a_hi), cy - R * math.sin(a_hi))
        lo = (cx + R * math.cos(a_lo), cy - R * math.sin(a_lo))
        c.segment(lo, hi, color=col, width=w, dash=None if is_circ else "4,3")
        c.point(lo[0], lo[1], color=col, r=4.0, avoid_collisions=False)
        c.point(hi[0], hi[1], color=col, r=4.0, avoid_collisions=False)

    c.label(138, 174, "γ Dra (+51°26')", color="green", size=10.8, bold=True, anchor="end")
    c.label(134, 294, "β Boo (+40°23') sets", color="crimson", size=10.2, anchor="end")
    c.label(150, 326, "ζ Her (+31°36') sets", color="amber", size=10.0, anchor="end")

    c.point(p_ncp[0], p_ncp[1], label="NCP", color="blue", r=5.0, offset=(-24, -10), avoid_collisions=False)
    c.point(p_z[0], p_z[1], label="Z", color="black", r=4.0, offset=(0, -14), avoid_collisions=False)
    c.label(p_n[0] - 18, p_n[1] + 5, "N", color="black", size=13.0, bold=True, anchor="middle")
    c.label(p_s[0] + 18, p_s[1] + 5, "S", color="black", size=13.0, bold=True, anchor="middle")

    info_card(
        c, 540.0, 58.0, 336.0, "Circumpolar Condition",
        [
            ("Observer in Romania:", "\\phi = 44^\\circ 25'\\text{ N}"),
            ("Never sets (h_{min} > 0):", "\\delta > 90^\\circ - \\phi = +45^\\circ 35'"),
            ("Compare choices:", "\\beta\\text{ Boo } 40^\\circ 23',\\; \\theta\\text{ Aur } 37^\\circ 12',\\; \\zeta\\text{ Her } 31^\\circ 36'"),
            ("Only circumpolar star:", "\\gamma\\text{ Draconis } (+51^\\circ 26')\\text{ — Answer (D)}"),
        ],
        row_h=64.0,
        eq_size=10.9,
    )
    return c


def nao2014_p13_sol() -> GGBCanvas:
    """Halley's Comet exact high-eccentricity orbit (q=0.586 AU, Q=35.1 AU, P=75.4 yr) (Q13)."""
    c = GGBCanvas(width=900, height=445, theme="ggb_match", title="USAAAO NAO 2014 Q13 — Halley's Comet Exact Orbit (e = 0.967)")
    scale = 12.2
    a_au = 17.843
    q_au = 0.586
    e_val = 1.0 - q_au / a_au

    fx, fy = 478.0, 226.0
    for r_au, lbl, col in [(9.54, "Saturn", "amber"), (19.2, "Uranus", "teal"), (30.1, "Neptune", "blue")]:
        c.arc(fx, fy, r_au * scale, 152, 208, stroke=col, width=1.4, dash="4,4")
        ax = fx - r_au * scale * math.cos(math.radians(24))
        ay = fy - r_au * scale * math.sin(math.radians(24))
        c.label(ax, ay - 8, lbl, color=col, size=9.8, anchor="middle")

    orb = Orbit2D(c, fx=fx, fy=fy, a=a_au * scale, e=e_val, omega_deg=0.0)
    orb.draw(stroke="crimson", width=2.5)
    c.body(fx, fy, 7.5, kind="sun", label="Sun", label_offset=(2, 22))

    p_per = orb.periapsis()
    p_aph = orb.apoapsis()
    c.point(p_per[0], p_per[1], color="crimson", r=4.6, avoid_collisions=False)
    c.label(p_per[0] + 10, p_per[1] - 18, "Perihelion", color="crimson", size=10.6, bold=True, anchor="start")
    c.label(p_per[0] + 10, p_per[1] - 4, "0.586 AU (1986, 2061)", color="muted", size=9.6, anchor="start")
    c.point(p_aph[0], p_aph[1], color="crimson", r=4.6, avoid_collisions=False)
    c.label(p_aph[0] + 4, p_aph[1] + 22, "Aphelion 35.1 AU", color="crimson", size=10.6, bold=True, anchor="start")
    c.label(p_aph[0] + 4, p_aph[1] + 36, "(Dec 2023)", color="muted", size=9.6, anchor="start")

    y_dim = 334.0
    c.segment((p_aph[0], y_dim), (p_per[0], y_dim), color="blue", width=1.6)
    c.segment((p_aph[0], y_dim - 6), (p_aph[0], y_dim + 6), color="blue", width=1.6)
    c.segment((p_per[0], y_dim - 6), (p_per[0], y_dim + 6), color="blue", width=1.6)
    c.label((p_aph[0] + p_per[0]) / 2, y_dim + 20, "2a = r_p + r_a = 35.69 AU   ⇒   a = 17.84 AU", color="blue", size=11.0, bold=True, anchor="middle")

    info_card(
        c, 578.0, 62.0, 302.0, "Halley's Return Period",
        [
            ("Semi-major axis:", "a = (0.586 + 35.1) / 2 = 17.843\\text{ AU}"),
            ("Eccentricity:", "e = 1 - r_p / a = 0.967"),
            ("Kepler's 3rd Law:", "P = a^{3/2} = (17.843)^{3/2} = 75.37\\text{ yr}"),
            ("Next perihelion:", "1986 + 75.4 \\approx 2061\\text{  —  Answer (C)}"),
        ],
        row_h=64.0,
        eq_size=11.2,
    )
    return c


def nao2014_p14_sol() -> GGBCanvas:
    """Maximum heliocentric speed of a parabolic meteor grazing 1 AU (Q14)."""
    c = GGBCanvas(width=900, height=455, theme="ggb_match", title="USAAAO NAO 2014 Q14 — Parabolic Meteor Grazing 1 AU (42.1 km/s)")
    fx, fy = 266.0, 232.0
    r_au = 104.0

    c.circle(fx, fy, r_au, stroke="blue", width=2.2, dash="5,4")
    c.body(fx, fy, 13.0, kind="sun", label="Sun", label_offset=(-18, 22))
    c.label(fx - 76, fy + 84, "1 AU circle", color="blue", size=10.8, anchor="middle")

    nus = np.linspace(-math.radians(122), math.radians(122), 200)
    rs = (2.0 * r_au) / (1.0 + np.cos(nus))
    pts = [(fx + r * math.cos(n), fy - r * math.sin(n)) for r, n in zip(rs, nus)]
    pts = [(x, y) for (x, y) in pts if 32 <= x <= 530 and 30 <= y <= 430]
    c.polyline(pts, stroke="crimson", width=2.6)
    c.label(144, 68, "Parabolic Orbit (e = 1, E = 0)", color="crimson", size=11.4, bold=True, anchor="start")

    px, py = fx + r_au, fy
    c.segment((fx, fy), (px, py), color="muted", width=1.6, dash="4,3")
    c.label((fx + px) / 2, fy + 18, "r_p = 1 AU", color="black", size=10.8, anchor="middle")
    c.point(px, py, label="P (Perihelion)", color="crimson", r=5.4, offset=(54, 16), avoid_collisions=False, label_size=11.0)

    v_e_len = 84.0
    v_p_len = v_e_len * math.sqrt(2.0)
    c.vector((px, py), (px, py - v_e_len), color="blue", width=2.6)
    c.label(px + 12, py - v_e_len + 10, "v_⊕ = 29.8 km/s", color="blue", size=10.6, bold=True, anchor="start")
    c.vector((px + 6, py), (px + 6, py - v_p_len), color="crimson", width=2.8)
    c.label(px + 16, py - v_p_len - 4, "v_{max} = √2 v_⊕ = 42.1 km/s", color="crimson", size=11.0, bold=True, anchor="start")

    info_card(
        c, 558.0, 62.0, 322.0, "Parabolic Escape Speed",
        [
            ("Zero total energy (e = 1):", "E = (1/2)v^2 - GM_\\odot / r = 0"),
            ("Maximum at perihelion:", "r_p = 1\\text{ AU} = 1.496 \\times 10^{11}\\text{ m}"),
            ("Local escape speed:", "v_{max} = \\sqrt{2 G M_\\odot / r_p} = \\sqrt{2}\\,v_\\oplus"),
            ("Exact speed:", "v_{max} = 42.1\\text{ km/s  —  Answer (A)}"),
        ],
        row_h=64.0,
        eq_size=11.3,
    )
    return c


def nao2014_p16_sol() -> GGBCanvas:
    """Shortest daylight duration in Romania (φ = 44°25' N, δ = -23.4° → 8h 39m) (Q16)."""
    c = GGBCanvas(width=900, height=465, theme="ggb_match", title="USAAAO NAO 2014 Q16 — Winter Solstice Diurnal Arc in Romania")
    sp = Sphere3D(c, cx=268.0, cy=240.0, radius=178.0, az_deg=26.0, el_deg=18.0)
    sp.draw_outline()

    phi = math.radians(44.0 + 25.0 / 60.0)
    dec_w = math.radians(-23.4)

    sp.draw_great_circle((0, 0, 1), color="black", front_width=2.0)
    sp.point_3d((1, 0, 0), label="S", color="black", offset=(14, 12))
    sp.point_3d((-1, 0, 0), label="N", color="black", offset=(-14, -8))
    sp.point_3d((0, 1, 0), label="E", color="black", offset=(14, 4))
    sp.point_3d((0, -1, 0), label="W", color="black", offset=(-16, 4))
    sp.point_3d((0, 0, 1), label="Z", color="black", offset=(0, -14))

    ncp = (-math.cos(phi), 0.0, math.sin(phi))
    sp.point_3d(ncp, label="NCP", color="blue", offset=(-20, -12))
    sp.draw_great_circle(ncp, color="teal", front_width=1.6)

    cos_H0 = -math.tan(phi) * math.tan(dec_w)
    H0 = math.acos(cos_H0)

    e1 = np.array([math.sin(phi), 0.0, math.cos(phi)])
    e2 = np.array([0.0, 1.0, 0.0])
    e3 = np.array(ncp)

    def sun_vec(H_rad: float) -> np.ndarray:
        return math.sin(dec_w) * e3 + math.cos(dec_w) * (math.cos(H_rad) * e1 - math.sin(H_rad) * e2)

    hs_day = np.linspace(-H0, H0, 70)
    day_pts3 = np.array([sun_vec(h) for h in hs_day])
    sp.draw_curve_3d(day_pts3, color="crimson", front_width=3.0, back_width=2.2)

    hs_night = np.linspace(H0, 2 * math.pi - H0, 90)
    night_pts3 = np.array([sun_vec(h) for h in hs_night])
    sp.draw_curve_3d(night_pts3, color="muted", front_width=1.4, back_width=1.2, back_dash="4,4")

    p_rise = sun_vec(-H0)
    p_noon = sun_vec(0.0)
    p_set = sun_vec(H0)
    sp.point_3d(p_rise, label="Sunrise", color="amber", offset=(26, 12))
    sp.point_3d(p_set, label="Sunset", color="amber", offset=(-28, 14))
    sp.point_3d(p_noon, label="Noon (22.2°)", color="crimson", offset=(46, -8))

    c.label(355, 316, "Day arc: 2 H₀ = 8h 39m", color="crimson", size=11.0, bold=True, anchor="middle")

    info_card(
        c, 536.0, 58.0, 342.0, "Shortest Day in Romania",
        [
            ("Latitude & Solstice Dec:", "\\phi = 44^\\circ 25'\\text{ N},\\quad \\delta_\\odot = -23.4^\\circ"),
            ("Semi-diurnal hour angle:", "\\cos H_0 = -\\tan\\phi \\tan\\delta_\\odot = 0.4240"),
            ("Half-day duration:", "H_0 = 64.91^\\circ = 4.327\\text{ h}"),
            ("Shortest daylight:", "T_{day} = 2 H_0 = 8^h\\,39^m\\text{  —  Answer (B)}"),
        ],
        row_h=64.0,
        eq_size=11.3,
    )
    return c


def nao2014_p17_desc() -> GGBCanvas:
    """Hohmann Transfer to Mars neutral setup (Long Q1)."""
    c = GGBCanvas(width=900, height=455, theme="ggb_match", title="USAAAO NAO 2014 Long Q1 — Earth–Mars Hohmann Transfer Setup")
    cx, cy = 276.0, 230.0
    sc = 112.0
    r_e = 1.00 * sc
    r_m = 1.52 * sc

    c.circle(cx, cy, r_m, stroke="crimson", width=2.0, dash="5,4")
    c.circle(cx, cy, r_e, stroke="blue", width=2.0)
    c.body(cx, cy, 12.0, kind="sun", label="Sun", label_offset=(-24, 14))

    a_t = 1.26 * sc
    e_t = (1.52 - 1.00) / (1.52 + 1.00)
    orb = Orbit2D(c, fx=cx, fy=cy, a=a_t, e=e_t, omega_deg=270.0)
    orb.draw(stroke="teal", width=2.4, dash="6,4", nu_range=(0.0, math.pi))
    c.label(cx + 150, cy + 12, "Transfer Ellipse", color="teal", size=10.8, bold=True, anchor="start")

    p_e = (cx, cy + r_e)
    p_m_arr = (cx, cy - r_m)
    ang_m = math.radians(-90.0 + 68.0)
    p_m = (cx + r_m * math.cos(ang_m), cy - r_m * math.sin(ang_m))

    c.segment((cx, cy), p_e, color="blue", width=1.6)
    c.segment(p_e, p_m, color="amber", width=1.8, dash="4,3")
    c.angle_arc(p_e, (cx, cy), p_m, r=36.0, label="\\varphi", color="amber", fill_opacity=0.20)
    c.point(p_e[0], p_e[1], label="E (Launch, 1 AU)", color="blue", r=5.4, offset=(0, 22), avoid_collisions=False, label_size=10.8)
    c.point(p_m[0], p_m[1], label="Mars (Launch)", color="crimson", r=5.2, offset=(56, 8), avoid_collisions=False, label_size=10.8)
    c.point(p_m_arr[0], p_m_arr[1], label="M' (Arrival, 1.52 AU)", color="teal", r=4.8, offset=(68, -12), avoid_collisions=False, label_size=10.6)

    c.arc(cx, cy, r_e, 145, 175, stroke="blue", width=2.0, arrow_end=True, small_arrow=True)
    c.arc(cx, cy, r_m, 145, 170, stroke="crimson", width=2.0, arrow_end=True, small_arrow=True)

    info_card(
        c, 560.0, 74.0, 318.0, "Hohmann Transfer Setup",
        [
            ("Earth circular orbit:", "r_e = 1.00\\text{ AU}"),
            ("Mars circular orbit:", "r_m = 1.52\\text{ AU}"),
            ("Transfer trajectory:", "\\text{Perihelion at } E,\\; \\text{Aphelion at } M'"),
            ("Find:", "(a)\\; t_{flight},\\quad (b)\\; \\text{elongation } \\varphi"),
        ],
        row_h=60.0,
        eq_size=11.4,
    )
    return c


def nao2014_p17_sol() -> GGBCanvas:
    """Hohmann Transfer to Mars exact geometry (t = 0.707 yr, α = 44.15°, φ = 94.9°) (Long Q1)."""
    c = GGBCanvas(width=900, height=465, theme="ggb_match", title="USAAAO NAO 2014 Long Q1 — Exact Launch Phase & Elongation Geometry")
    cx, cy = 276.0, 236.0
    sc = 112.0
    r_e = 1.00 * sc
    r_m = 1.52 * sc

    c.circle(cx, cy, r_m, stroke="crimson", width=1.9, dash="5,4")
    c.circle(cx, cy, r_e, stroke="blue", width=1.9, dash="4,4")
    c.body(cx, cy, 11.5, kind="sun", label="Sun", label_offset=(-24, 6))

    a_t = 1.26 * sc
    e_t = 0.52 / 2.52
    orb = Orbit2D(c, fx=cx, fy=cy, a=a_t, e=e_t, omega_deg=270.0)
    orb.draw(stroke="teal", width=2.8, nu_range=(0.0, math.pi))
    p_mid1, p_mid2 = orb.pos_from_nu(math.radians(88.0)), orb.pos_from_nu(math.radians(98.0))
    c.vector(p_mid1, p_mid2, color="teal", width=2.6)
    c.label(cx + 150, cy - 28, "Hohmann half-orbit", color="teal", size=10.6, bold=True, anchor="start")
    c.label(cx + 150, cy - 12, "(0.707 yr = 258 d)", color="teal", size=10.0, anchor="start")

    p_e = (cx, cy + r_e)
    p_m_arr = (cx, cy - r_m)
    alpha_deg = 44.15
    ang_m = math.radians(-90.0 + alpha_deg)
    p_m = (cx + r_m * math.cos(ang_m), cy - r_m * math.sin(ang_m))

    c.polygon([(cx, cy), p_e, p_m], stroke="none", fill="gold_fill", fill_opacity=0.22, layer="fills")
    c.segment((cx, cy), p_e, color="blue", width=2.0)
    c.segment((cx, cy), p_m, color="crimson", width=2.0)
    c.segment(p_e, p_m, color="amber", width=2.4)
    c.dashed((cx, cy), p_m_arr, color="muted", width=1.4, dash="4,4")

    c.angle_arc((cx, cy), p_e, p_m, r=42.0, label="44.2^\\circ", color="crimson", fill_opacity=0.18)
    c.angle_arc((cx, cy), p_m, p_m_arr, r=32.0, label="135.8^\\circ", color="teal", fill_opacity=0.14)
    c.angle_arc(p_e, (cx, cy), p_m, r=32.0, label="\\varphi = 94.9^\\circ", color="amber", fill_opacity=0.24)

    c.label(cx - 26, cy + r_e / 2, "1.00 AU", color="blue", size=10.0, anchor="end")
    c.label((cx + p_m[0]) / 2 + 24, (cy + p_m[1]) / 2 - 4, "1.52 AU", color="crimson", size=10.0, anchor="start")
    c.label((p_e[0] + p_m[0]) / 2 + 12, (p_e[1] + p_m[1]) / 2 + 16, "ME = 1.063 AU", color="amber", size=10.2, bold=True, anchor="start")

    c.point(p_e[0], p_e[1], label="E (Launch)", color="blue", r=5.4, offset=(-38, 18), avoid_collisions=False, label_size=10.8)
    c.point(p_m[0], p_m[1], label="M (Launch)", color="crimson", r=5.2, offset=(42, 12), avoid_collisions=False, label_size=10.8)
    c.point(p_m_arr[0], p_m_arr[1], label="M' (Arrival)", color="teal", r=5.0, offset=(50, -10), avoid_collisions=False, label_size=10.8)

    info_card(
        c, 558.0, 48.0, 322.0, "Hohmann Launch Geometry",
        [
            ("(a) Transfer half-period:", "a = 1.26\\text{ AU} ⇒ t = (1/2) a^{3/2} = 0.707\\text{ yr}"),
            ("Mars travel during flight:", "\\theta = (0.707 / 1.874) \\times 360^\\circ = 135.85^\\circ"),
            ("Heliocentric lead angle:", "\\alpha = 180^\\circ - \\theta = 44.15^\\circ"),
            ("Law of cosines (Sun–E–M):", "ME = 1.063\\text{ AU}"),
            ("(b) Launch elongation:", "\\varphi = \\arccos(-0.0853) = 94.9^\\circ\\text{ E}"),
        ],
        row_h=62.0,
        eq_size=11.0,
    )
    return c


def nao2014_p18_sol() -> GGBCanvas:
    """Circumpolar star motion & greatest-elongation right spherical triangle (Long Q2, sol only)."""
    c = GGBCanvas(width=920, height=498, theme="ggb_match", title="USAAAO NAO 2014 Long Q2 — Circumpolar Diurnal Circle & Max Azimuth")

    sp = Sphere3D(c, cx=250.0, cy=244.0, radius=178.0, az_deg=32.0, el_deg=18.0)
    sp.draw_outline()

    phi = math.radians(45.0)
    dec = math.radians(66.0)
    sp.draw_great_circle((0, 0, 1), color="black", front_width=1.9)
    sp.point_3d((-1, 0, 0), label="N", color="black", offset=(-14, -8))
    sp.point_3d((1, 0, 0), label="S", color="black", offset=(14, 12))
    sp.point_3d((0, 1, 0), label="E", color="black", offset=(14, 4))
    sp.point_3d((0, -1, 0), label="W", color="black", offset=(-14, 6))
    sp.point_3d((0, 0, 1), label="Z", color="black", offset=(0, -14))

    ncp = np.array([-math.cos(phi), 0.0, math.sin(phi)])
    sp.point_3d(ncp, label="NCP (N_p)", color="blue", offset=(-34, -12))
    sp.draw_great_circle((0, 1, 0), color="muted", front_width=1.3)

    e1 = np.array([math.sin(phi), 0.0, math.cos(phi)])
    e2 = np.array([0.0, 1.0, 0.0])
    hs = np.linspace(0.0, 2 * math.pi, 100)
    circ_pts3 = np.array([math.sin(dec) * ncp + math.cos(dec) * (math.cos(h) * e1 + math.sin(h) * e2) for h in hs])
    sp.draw_curve_3d(circ_pts3, color="crimson", front_width=2.5, back_width=1.8)

    H_max = math.acos(math.tan(phi) / math.tan(dec))
    v_P = math.sin(dec) * ncp + math.cos(dec) * (math.cos(H_max) * e1 + math.sin(H_max) * e2)
    v_P_horiz = np.array([v_P[0], v_P[1], 0.0])
    v_P_horiz /= np.linalg.norm(v_P_horiz)

    sp.draw_geodesic_arc((0, 0, 1), v_P, color="teal", front_width=2.5)
    sp.draw_geodesic_arc(v_P, v_P_horiz, color="teal", front_width=1.6)
    sp.draw_geodesic_arc(ncp, v_P, color="blue", front_width=2.2)
    sp.draw_geodesic_arc((0, 0, 1), ncp, color="blue", front_width=2.2)
    sp.draw_geodesic_arc((-1, 0, 0), v_P_horiz, color="amber", front_width=3.0)

    sp.point_3d(v_P, label="P (Max A)", color="crimson", offset=(36, 2))
    sp.point_3d(v_P_horiz, label="A_{max}", color="amber", offset=(28, -10))

    c.label(250, 444, "(a) Circumpolar diurnal circle (δ > φ) & tangent vertical circle ZP", color="black", size=11.0, bold=True, anchor="middle")

    draw_box(c, 488, 32, 404, 212, stroke="card_stroke", fill="card_fill", fill_opacity=0.95)
    c.label(690, 56, "(c) Right Spherical Triangle △ZPN_p", color="black", size=13.0, bold=True, anchor="middle")
    pZ = (566.0, 96.0)
    pN = (786.0, 122.0)
    pP = (734.0, 206.0)
    c.polygon([pZ, pN, pP], stroke="none", fill="sky", fill_opacity=0.16, layer="fills")
    c.segment(pZ, pN, color="blue", width=2.3)
    c.segment(pN, pP, color="crimson", width=2.3)
    c.segment(pZ, pP, color="teal", width=2.3)
    c.right_angle(pP, pZ, pN, size=14.0, color="crimson")
    c.angle_arc(pZ, pN, pP, r=36.0, label="A_{max}", color="amber", fill_opacity=0.22)
    c.point(*pZ, label="Z", color="black", r=4.4, offset=(-16, -4), avoid_collisions=False)
    c.point(*pN, label="NCP (N_p)", color="blue", r=4.4, offset=(36, -6), avoid_collisions=False)
    c.point(*pP, label="P (Star)", color="crimson", r=4.6, offset=(34, 10), avoid_collisions=False)
    c.label(682, 96, "90° − φ", color="blue", size=11.4, bold=True, anchor="middle")
    c.label(798, 172, "90° − δ", color="crimson", size=11.4, bold=True, anchor="middle")
    c.label(626, 178, "Tangent ZP", color="teal", size=10.6, anchor="middle")

    info_card(
        c, 488.0, 258.0, 404.0, "Derivation Summary",
        [
            ("(b) Lower culmination > 0:", "h_{min} = \\phi - (90^\\circ - \\delta) > 0 ⇔ \\phi + \\delta > 90^\\circ"),
            ("(c) Spherical law of sines:", "\\sin A_{max} / \\sin(90^\\circ - \\delta) = \\sin 90^\\circ / \\sin(90^\\circ - \\phi)"),
            ("Maximum azimuth (δ > φ):", "A_{max} = \\arcsin(\\cos\\delta / \\cos\\phi)"),
        ],
        row_h=54.0,
        eq_size=11.0,
    )
    return c


def nao2014_p19_sol() -> GGBCanvas:
    """Newtonian critical density shell derivation & cosmic energy budget (Long Q3)."""
    c = GGBCanvas(width=920, height=502, theme="ggb_match", title="USAAAO NAO 2014 Long Q3 — Newtonian Critical Density & Dark Matter")

    cx, cy = 224.0, 232.0
    R = 136.0
    c.circle(cx, cy, R, stroke="blue", fill="sky", fill_opacity=0.16, width=2.3, layer="fills")
    c.circle(cx, cy, R + 32, stroke="muted", width=1.2, dash="4,4")
    c.label(cx, cy - R - 42, "Exterior shells: F_{net} = 0 (Shell Theorem)", color="muted", size=10.2, anchor="middle")

    for gx, gy in [(-54, -46), (40, -68), (-78, 34), (58, 42), (-14, 78), (18, -14), (-34, -8), (76, -12)]:
        c.point(cx + gx, cy + gy, color="muted", r=2.6, avoid_collisions=False)
    c.point(cx, cy, label="O", color="black", r=4.2, offset=(-14, 14), avoid_collisions=False)
    c.label(cx, cy + 44, "M(<x) = (4/3) π x³ ρ", color="blue", size=11.2, bold=True, anchor="middle")

    ang = math.radians(30.0)
    px, py = cx + R * math.cos(ang), cy - R * math.sin(ang)
    c.dashed((cx, cy), (px, py), color="black", width=1.6, dash="4,3")
    c.label(cx + 0.52 * R * math.cos(ang) - 10, cy - 0.52 * R * math.sin(ang) - 12, "x", color="black", size=12.0, math=True, anchor="middle")
    c.point(px, py, label="m", color="crimson", r=5.6, offset=(6, -16), avoid_collisions=False, label_size=12.0)

    ux, uy = math.cos(ang), -math.sin(ang)
    c.vector((px, py), (px + 54 * ux, py + 54 * uy), color="teal", width=2.6, label="v = H_0 x", label_offset=(-24, -22))
    c.vector((px, py), (px - 56 * ux, py - 56 * uy), color="crimson", width=2.6, label="F_g", label_offset=(-8, 18))

    c.label(cx, 434, "Critical balance: E = ½ m (H₀ x)² − G M(<x) m / x = 0", color="black", size=11.0, bold=True, anchor="middle")

    p = Plot2D(
        c, rect=(496, 46, 396, 178),
        xlim=(0.0, 4.0), ylim=(0.0, 1.15),
        xlabel="", ylabel="Ω = ρ / ρ_c",
        xticks=[], yticks=[0.0, 0.25, 0.5, 0.75, 1.0],
        title="Observed Budget vs. Critical Density (Ω_{tot} = 1)",
    )
    bars = [
        (0.55, 0.044, "Baryons", "4.4%", "crimson"),
        (1.55, 0.266, "Dark Matter", "~27%", "blue"),
        (2.55, 0.690, "Dark Energy", "~69%", "purple"),
        (3.50, 1.000, "Critical", "100%", "teal"),
    ]
    bw = 0.56
    for bx, bh, name, pct, col in bars:
        x0, y0 = p.pt(bx - bw / 2, 0.0)
        x1, y1 = p.pt(bx + bw / 2, bh)
        draw_box(c, x0, y1, x1 - x0, y0 - y1, stroke=col, fill=col, fill_opacity=0.28, width=1.8)
        lx, ly = p.pt(bx, bh)
        c.label(lx, ly - 10, pct, color=col, size=10.2, bold=True, anchor="middle")
        c.label(lx, y0 + 16, name, color="black", size=9.6, anchor="middle")
    p.hline(1.0, color="teal", dash="4,3", width=1.3)

    info_card(
        c, 496.0, 260.0, 396.0, "Part (a) & (b) Results",
        [
            ("(a) Critical density:", "\\rho_c = 3 H_0^2 / (8\\pi G)"),
            ("With H₀ = 2.20 × 10⁻¹⁸ s⁻¹:", "\\rho_c = 8.66 \\times 10^{-27}\\text{ kg m}^{-3}"),
            ("(b) Baryonic fraction:", "\\Omega_b = \\rho_b / \\rho_c = 0.044\\text{ (4.4%) } \\ll 1"),
        ],
        row_h=56.0,
        eq_size=11.4,
    )
    return c


# ===========================================================================
# 2015 NAO — 19 SVGs (5 desc + 14 sol); 1 Bucket A JPEG (P14_fig1) preserved
# ===========================================================================


def nao2015_p1_sol() -> GGBCanvas:
    """Radius of hot blue star (T_{eff} = 10,000 K, M = -0.880, R = 4.63 R_sun) (Short Q1)."""
    c = GGBCanvas(width=900, height=465, theme="ggb_match", title="USAAAO NAO 2015 Q1 — H–R Iso-Radius Determination of R = 4.63 R_sun")
    p = Plot2D(
        c, rect=(74, 48, 466, 365),
        xlim=(4.25, 3.55), ylim=(-1.0, 3.2),
        xlabel="log₁₀(T_{eff} / K)   [Hotter ←]",
        ylabel="log₁₀(L / L_☉)",
        xticks=[4.2, 4.0, 3.8, 3.6],
        yticks=[-1, 0, 1, 2, 3],
        title="H–R Iso-Radius Contours",
    )
    logT = np.linspace(3.55, 4.25, 100)
    logT_sun = math.log10(5778.0)

    for R_val, lbl, col in [(1.0, "1 R_☉", "muted"), (4.63, "4.63 R_☉", "crimson"), (10.0, "10 R_☉", "teal")]:
        logL = 2.0 * math.log10(R_val) + 4.0 * (logT - logT_sun)
        mask = (logL >= -1.0) & (logL <= 3.2)
        p.curve(logT[mask], logL[mask], color=col, width=2.4 if R_val == 4.63 else 1.5, dash=None if R_val == 4.63 else "5,4")
        if np.any(mask):
            idx = int(len(logT[mask]) * 0.72)
            lx, ly = p.pt(float(logT[mask][idx]) - 0.03, float(logL[mask][idx]) + 0.18)
            c.label(lx, ly, lbl, color=col, size=10.2, bold=(R_val == 4.63), anchor="middle")

    p.marker(logT_sun, 0.0, label="Sun (1 R_☉)", color="amber", r=5.2, offset=(42, 14), label_size=10.6)
    px_s, py_s = p.pt(4.0, 2.284)
    c.dashed((px_s, p.ty(-1.0)), (px_s, py_s), color="blue", dash="4,4", width=1.5)
    c.dashed((p.tx(4.25), py_s), (px_s, py_s), color="blue", dash="4,4", width=1.5)
    p.marker(4.0, 2.284, label="Blue Star (4.63 R_☉)", color="blue", r=6.0, offset=(-74, 18), label_size=11.0)

    info_card(
        c, 558.0, 56.0, 322.0, "Stellar Radius Calculation",
        [
            ("Distance modulus (150 pc):", "M = 5 - 5\\log_{10}(15) = -0.880"),
            ("Luminosity (M_☉ = 4.83):", "L / L_\\odot = 10^{(4.83 + 0.880)/2.5} = 192.4"),
            ("Stefan–Boltzmann scaling:", "R / R_\\odot = \\sqrt{L / L_\\odot}\\,(T_\\odot / T_{eff})^2"),
            ("Exact stellar radius:", "R = 4.63\\,R_\\odot = 3.22 \\times 10^9\\text{ m}"),
        ],
        row_h=64.0,
        eq_size=11.3,
    )
    return c


def nao2015_p2_sol() -> GGBCanvas:
    """Hot-Jupiter mass from 3-day RV curve (K = 50 m/s → m_p = 0.355 M_J) (Short Q2)."""
    c = GGBCanvas(width=900, height=460, theme="ggb_match", title="USAAAO NAO 2015 Q2 — 3-Day Radial Velocity Curve & Barycentric Reflex")
    p = Plot2D(
        c, rect=(74, 48, 466, 250),
        xlim=(0.0, 6.0), ylim=(-68.0, 68.0),
        xlabel="Time t (days)",
        ylabel="Stellar RV v_r (m/s)",
        xticks=[0, 1.5, 3.0, 4.5, 6.0],
        yticks=[-50, -25, 0, 25, 50],
        title="Edge-On Circular RV Curve (P = 3 d, K = 50 m/s)",
    )
    t_arr = np.linspace(0.0, 6.0, 300)
    vr = 50.0 * np.sin(2.0 * math.pi * t_arr / 3.0)
    p.hline(0.0, color="muted", dash="4,4", width=1.2)
    p.curve(t_arr, vr, color="blue", width=2.5)
    p.marker(0.75, 50.0, label="+K = +50 m/s", color="crimson", r=4.8, offset=(48, -12), label_size=10.6)
    p.marker(2.25, -50.0, label="−K = −50 m/s", color="crimson", r=4.8, offset=(48, 14), label_size=10.6)
    x1, y1 = p.pt(0.75, 58.0)
    x2, y2 = p.pt(3.75, 58.0)
    c.segment((x1, y1), (x2, y2), color="teal", width=1.8)
    c.label((x1 + x2) / 2, y1 - 8, "P = 3.0 days", color="teal", size=10.6, bold=True, anchor="middle")

    draw_box(c, 74, 344, 466, 94, stroke="card_stroke", fill="card_fill", fill_opacity=0.85)
    c.label(307, 366, "Momentum Balance (i = 90°, e = 0):  m_p v_p = M_* K", color="black", size=11.4, bold=True, anchor="middle")
    bx, by = 228.0, 404.0
    c.segment((170, by), (440, by), color="muted", width=1.5, dash="4,3")
    c.point(bx, by, label="CM", color="black", r=3.5, offset=(0, 18), avoid_collisions=False, label_size=9.8)
    c.body(178.0, by, 13.0, kind="star", label="1 M_☉", label_offset=(-38, 4))
    c.vector((178, by - 14), (178, by - 34), color="blue", width=2.2)
    c.label(144, by - 20, "K = 50 m/s", color="blue", size=9.6, anchor="end")
    c.point(432.0, by, label="m_p = 0.355 M_J", color="crimson", r=5.6, offset=(-46, -16), avoid_collisions=False, label_size=10.2)
    c.vector((432, by + 6), (432, by + 28), color="crimson", width=2.2)
    c.label(442, by + 22, "v_p = 148 km/s", color="crimson", size=9.6, anchor="start")

    info_card(
        c, 558.0, 56.0, 322.0, "Hot-Jupiter Mass",
        [
            ("Kepler's 3rd Law (3 d):", "a_p = P_{yr}^{2/3} = 0.0407\\text{ AU}"),
            ("Planet orbital speed:", "v_p = 2\\pi a_p / P = 147.6\\text{ km/s}"),
            ("Momentum conservation:", "m_p = M_\\odot (K / v_p) = 6.74 \\times 10^{26}\\text{ kg}"),
            ("In Jupiter masses:", "m_p = 0.355\\,M_J"),
        ],
        row_h=64.0,
        eq_size=11.4,
    )
    return c


def nao2015_p3_sol() -> GGBCanvas:
    """Angular momentum comparison: Sun spin vs. Jupiter orbit (Short Q3)."""
    c = GGBCanvas(width=900, height=455, theme="ggb_match", title="USAAAO NAO 2015 Q3 — Angular Momentum: Sun Spin vs. Jupiter Orbit")
    p = Plot2D(
        c, rect=(152, 54, 386, 344),
        xlim=(38.0, 44.6), ylim=(0.0, 4.4),
        xlabel="log₁₀(L / [kg m² s⁻¹])",
        ylabel="",
        xticks=[38, 39, 40, 41, 42, 43, 44],
        yticks=[],
        title="Log-Scale Angular Momentum Budget",
    )
    items = [
        (3.55, math.log10(1.93e43), "Jupiter Orbit", "1.93 × 10⁴³", "crimson"),
        (2.50, math.log10(1.14e42), "Sun Spin (2/5 MR²)", "1.14 × 10⁴²", "amber"),
        (1.45, math.log10(2.0e41), "Sun Spin (Actual)", "~2.0 × 10⁴¹", "blue"),
        (0.48, math.log10(4.0e38), "Jupiter Spin", "~4.0 × 10³⁸", "muted"),
    ]
    for yc, lx_val, name, val_lbl, col in items:
        x0, y_hi = p.pt(38.0, yc + 0.30)
        x1, y_lo = p.pt(lx_val, yc - 0.30)
        draw_box(c, x0, y_hi, max(x1 - x0, 8.0), y_lo - y_hi, stroke=col, fill=col, fill_opacity=0.28, width=1.8)
        c.label(x0 - 10, (y_hi + y_lo) / 2 + 4, name, color="black", size=10.8, bold=(col == "crimson"), anchor="end")
        c.label(x1 + 8, (y_hi + y_lo) / 2 + 4, val_lbl, color=col, size=10.2, bold=(col == "crimson"), anchor="start")

    info_card(
        c, 558.0, 56.0, 322.0, "Sun vs. Jupiter L",
        [
            ("Sun spin (uniform sphere):", "L_\\odot = (2/5) M_\\odot R_\\odot^2 (2\\pi / P_\\odot)"),
            ("Sun upper bound (24.5 d):", "L_\\odot = 1.14 \\times 10^{42}\\text{ kg m}^2\\text{/s}"),
            ("Jupiter orbit (5.2 AU):", "L_J = M_J \\sqrt{G M_\\odot a} = 1.93 \\times 10^{43}"),
            ("Ratio (Jupiter dominates):", "L_J / L_\\odot \\approx 17\\times\\text{ (~100}\\times\\text{ true)}"),
        ],
        row_h=64.0,
        eq_size=11.1,
    )
    return c


def nao2015_p4_sol() -> GGBCanvas:
    """Star cluster distance & age from 6000 K Main-Sequence Turnoff (Short Q4)."""
    c = GGBCanvas(width=900, height=465, theme="ggb_match", title="USAAAO NAO 2015 Q4 — Cluster CMD & 6000 K Main-Sequence Turnoff")
    p = Plot2D(
        c, rect=(74, 48, 466, 365),
        xlim=(4.12, 3.50), ylim=(9.5, -1.5),
        xlabel="log₁₀(T_{eff} / K)   [Hotter ←]",
        ylabel="Absolute Magnitude M_V",
        xticks=[4.1, 3.9, 3.7, 3.5],
        yticks=[8, 6, 4, 2, 0],
        title="10 Gyr Cluster Isochrone vs. ZAMS",
    )
    z_T = np.array([4.10, 3.96, 3.86, 3.78, 3.70, 3.60, 3.52])
    z_M = np.array([-0.5, 1.4, 2.9, 4.6, 6.2, 8.2, 9.4])
    p.curve(z_T, z_M, color="muted", width=1.8, dash="6,4")
    zx, zy = p.pt(4.02, 0.2)
    c.label(zx, zy, "ZAMS", color="muted", size=10.6, anchor="middle")

    iso_T = np.array([3.52, 3.60, 3.70, 3.76, 3.778, 3.772, 3.74, 3.70, 3.67, 3.63, 3.58])
    iso_M = np.array([9.4, 8.2, 6.2, 5.15, 4.83, 4.10, 3.45, 2.95, 1.85, 0.45, -1.05])
    p.curve(iso_T, iso_M, color="blue", width=2.8)
    rx, ry = p.pt(3.60, 1.2)
    c.label(rx, ry, "Red Giants", color="blue", size=10.6, bold=True, anchor="middle")

    log6000 = math.log10(6000.0)
    mx, my = p.pt(log6000, 4.83)
    c.dashed((mx, p.ty(9.5)), (mx, my), color="crimson", dash="4,4", width=1.5)
    c.dashed((p.tx(4.12), my), (mx, my), color="crimson", dash="4,4", width=1.5)
    p.marker(log6000, 4.83, label="MSTO (6000 K, M ≈ 4.83)", color="crimson", r=6.0, offset=(-82, -16), label_size=10.8)

    ex, ey = p.pt(3.93, 2.1)
    c.label(ex, ey, "Massive stars", color="muted", size=9.8, anchor="middle")
    c.label(ex, ey + 15, "already evolved", color="muted", size=9.8, anchor="middle")

    info_card(
        c, 558.0, 56.0, 322.0, "Turnoff Calibration",
        [
            ("Turnoff star (6000 K):", "\\text{Solar-type G0–G2V } (M \\approx 4.83)"),
            ("Distance modulus (m = 10):", "m - M = 10 - 4.83 = 5.17"),
            ("Cluster distance:", "d = 10 \\times 10^{5.17/5} \\approx 108\\text{ pc}"),
            ("Cluster age (= τ_{MS}):", "\\tau_{cluster} \\approx \\tau_\\odot \\approx 10\\text{ Gyr}"),
        ],
        row_h=64.0,
        eq_size=11.3,
    )
    return c


def nao2015_p5_sol() -> GGBCanvas:
    """Future cooling time of Einstein–de Sitter universe by 0.2 K (Short Q5)."""
    c = GGBCanvas(width=900, height=455, theme="ggb_match", title="USAAAO NAO 2015 Q5 — Einstein–de Sitter CMB Cooling Curve")
    p = Plot2D(
        c, rect=(74, 48, 466, 344),
        xlim=(0.55, 1.55), ylim=(1.9, 4.2),
        xlabel="Cosmic Age t / t₀",
        ylabel="CMB Temperature T (K)",
        xticks=[0.6, 0.8, 1.0, 1.2, 1.4],
        yticks=[2.0, 2.5, 3.0, 3.5, 4.0],
        title="EdS Cooling: T(t) = 2.73 K · (t / t₀)^{-2/3}",
    )
    ts = np.linspace(0.56, 1.54, 240)
    Ts = 2.73 * ts ** (-2.0 / 3.0)
    tf = (2.73 / 2.53) ** 1.5

    t_sh = np.linspace(1.0, tf, 40)
    T_sh = 2.73 * t_sh ** (-2.0 / 3.0)
    p.fill_between(t_sh, T_sh, 1.9, fill="gold_fill", fill_opacity=0.45)

    p.curve(ts, Ts, color="blue", width=2.6)
    x_now, y_now = p.pt(1.0, 2.73)
    x_fut, y_fut = p.pt(tf, 2.53)
    c.dashed((x_now, p.ty(1.9)), (x_now, y_now), color="teal", dash="4,4", width=1.6)
    c.dashed((p.tx(0.55), y_now), (x_now, y_now), color="teal", dash="4,4", width=1.5)
    c.dashed((x_fut, p.ty(1.9)), (x_fut, y_fut), color="crimson", dash="4,4", width=1.6)
    c.dashed((p.tx(0.55), y_fut), (x_fut, y_fut), color="crimson", dash="4,4", width=1.5)

    p.marker(1.0, 2.73, label="Now (1.00, 2.73 K)", color="teal", r=5.4, offset=(58, -18), label_size=10.6)
    p.marker(tf, 2.53, label="Future (1.121, 2.53 K)", color="crimson", r=5.4, offset=(72, -2), label_size=10.6)
    dx_t, dy_t = p.pt(1.06, 2.15)
    c.label(dx_t, dy_t, "Δt", color="amber", size=12.0, bold=True, anchor="middle")

    info_card(
        c, 558.0, 56.0, 322.0, "Einstein–de Sitter Cooling",
        [
            ("Flat matter-only law:", "a(t) = (t / t_0)^{2/3},\\quad t_0 = 2 / (3 H_0)"),
            ("Temperature scaling:", "T(t) = T_0 / a(t) = 2.73\\,(t / t_0)^{-2/3}"),
            ("Cool 2.73 K → 2.53 K:", "t_f / t_0 = (2.73 / 2.53)^{3/2} = 1.1209"),
            ("Waiting time Δt:", "\\Delta t = 0.1209\\,t_0 \\approx 1.13\\text{ Gyr (}H_0=70\\text{)}"),
        ],
        row_h=64.0,
        eq_size=11.0,
    )
    return c


def nao2015_p6_sol() -> GGBCanvas:
    """Luminosity & MK spectral class G0 III from parallax p=0.003'', m=8, T=6000 K (Short Q6)."""
    c = GGBCanvas(width=900, height=465, theme="ggb_match", title="USAAAO NAO 2015 Q6 — MK Luminosity Class Placement (G0 III)")
    p = Plot2D(
        c, rect=(74, 48, 466, 365),
        xlim=(4.25, 3.50), ylim=(-1.2, 4.4),
        xlabel="log₁₀(T_{eff} / K)   [Hotter ←]",
        ylabel="log₁₀(L / L_☉)",
        xticks=[4.2, 4.0, 3.8, 3.6],
        yticks=[-1, 0, 1, 2, 3, 4],
        title="Morgan–Keenan (MK) Luminosity Classes",
    )

    p.curve(np.array([4.20, 3.95, 3.70, 3.55]), np.array([4.1, 3.9, 3.7, 3.8]), color="purple", width=2.2, dash="6,4")
    c.label(*p.pt(3.92, 4.18), "Class I (Supergiants)", color="purple", size=10.2, anchor="middle")

    p.curve(np.array([3.86, 3.78, 3.70, 3.62, 3.55]), np.array([1.7, 1.78, 1.95, 2.35, 2.85]), color="crimson", width=2.6)
    c.label(*p.pt(3.64, 2.78), "Class III (Giants)", color="crimson", size=10.4, bold=True, anchor="middle")

    p.curve(np.array([4.22, 4.02, 3.88, 3.76, 3.66, 3.55]), np.array([2.6, 1.5, 0.7, 0.0, -0.6, -1.1]), color="teal", width=2.4)
    c.label(*p.pt(4.06, 0.85), "Class V (Main Seq.)", color="teal", size=10.2, anchor="middle")

    logT_s = math.log10(5778.0)
    logT_t = math.log10(6000.0)
    logL_t = math.log10(60.0)

    p.marker(logT_s, 0.0, label="Sun (G2 V, 1 L_☉)", color="amber", r=5.0, offset=(-66, -14), label_size=10.4)
    px_t, py_t = p.pt(logT_t, logL_t)
    c.dashed((px_t, p.ty(0.0)), (px_t, py_t), color="blue", dash="4,3", width=1.6)
    p.marker(logT_t, logL_t, label="Target: G0 III (60 L_☉)", color="blue", r=6.2, offset=(-82, -16), label_size=10.8)
    c.label(*p.pt(3.86, 0.90), "60× brighter", color="blue", size=10.0, bold=True, anchor="middle")

    info_card(
        c, 558.0, 56.0, 322.0, "MK Spectral Classification",
        [
            ("Parallax distance:", "d = 1 / 0.003'' = 333.3\\text{ pc}"),
            ("Absolute magnitude:", "M = 8 - 5\\log_{10}(33.33) = +0.386"),
            ("Luminosity & Radius:", "L = 60.0\\,L_\\odot,\\quad R \\approx 7.2\\,R_\\odot"),
            ("Spectral + Lum. Class:", "T_{eff} = 6000\\text{ K} ⇒ \\text{G0 III (Yellow Giant)}"),
        ],
        row_h=64.0,
        eq_size=11.0,
    )
    return c


def nao2015_p7_sol() -> GGBCanvas:
    """CMB blackbody spectra redshifted across z = 0, 1, 10 (Short Q7)."""
    c = GGBCanvas(width=900, height=460, theme="ggb_match", title="USAAAO NAO 2015 Q7 — CMB Planck Spectrum Evolution T(z) = T₀(1+z)")
    p = Plot2D(
        c, rect=(74, 48, 466, 344),
        xlim=(1.4, 3.8), ylim=(-5.2, 0.6),
        xlabel="log₁₀(λ / μm)",
        ylabel="log₁₀(B_λ / B_{max}(z=10))",
        xticks=[1.5, 2.0, 2.5, 3.0, 3.5],
        yticks=[-4, -3, -2, -1, 0],
        title="Exact Planck Curves: z = 0, 1, 10",
    )
    h = 6.62607e-34
    cc = 2.99792e8
    kB = 1.38065e-23
    b_wien = 2.89777e-3

    lam_um = np.logspace(1.4, 3.8, 300)
    lam_m = lam_um * 1e-6

    def planck_B(T: float) -> np.ndarray:
        x = np.clip((h * cc) / (lam_m * kB * T), 1e-6, 500.0)
        return (2.0 * h * cc ** 2 / lam_m ** 5) / np.expm1(x)

    B10 = planck_B(30.03)
    norm = float(np.max(B10))

    specs = [
        (30.03, "z = 10 (30.0 K)", "crimson", 2.6, (2.32, 0.16)),
        (5.46, "z = 1 (5.46 K)", "teal", 2.2, (3.08, -2.65)),
        (2.73, "z = 0 (2.73 K)", "blue", 2.4, (3.28, -4.20)),
    ]
    for T, lbl, col, w, (lx, ly) in specs:
        B = planck_B(T) / norm
        mask = B > 10 ** (-4.48)
        p.curve(np.log10(lam_um[mask]), np.log10(B[mask]), color=col, width=w)
        lam_pk = (b_wien / T) * 1e6
        b_pk = float(np.max(B))
        p.marker(math.log10(lam_pk), math.log10(b_pk), color=col, r=4.6)
        c.label(*p.pt(lx, ly), lbl, color=col, size=10.4, bold=True, anchor="middle")

    p1 = p.pt(math.log10(b_wien / 30.03 * 1e6), 0.0)
    p2 = p.pt(math.log10(b_wien / 2.73 * 1e6), math.log10(float(np.max(planck_B(2.73)) / norm)))
    c.dashed(p1, p2, color="amber", width=1.8, dash="4,3")
    c.label((p1[0] + p2[0]) / 2 + 46, (p1[1] + p2[1]) / 2 - 8, "λ_{peak} × 11", color="amber", size=10.4, bold=True, anchor="middle")

    info_card(
        c, 558.0, 56.0, 322.0, "CMB Redshift Scaling",
        [
            ("Cosmological stretching:", "\\lambda_0 / \\lambda(z) = 1 + z"),
            ("Wien's displacement law:", "\\lambda_{peak} = b / T ⇒ T(z) = T_0 (1 + z)"),
            ("Peak shift (z = 10 → 0):", "96.5\\,\\mu\\text{m} \\to 1062\\,\\mu\\text{m}"),
            ("CMB temperature at z = 10:", "T(10) = 2.73 \\times 11 = 30.03\\text{ K}"),
        ],
        row_h=64.0,
        eq_size=11.3,
    )
    return c


def nao2015_p8_desc() -> GGBCanvas:
    """Planetary blackbody equilibrium setup (Short Q8)."""
    c = GGBCanvas(width=900, height=430, theme="ggb_match", title="USAAAO NAO 2015 Q8 — Star–Planet Radiative Setup")
    sx, sy = 152.0, 224.0
    px, py = 456.0, 224.0
    r_s = 56.0
    r_p = 28.0

    c.body(sx, sy, r_s, kind="sun", label="")
    c.label(sx, sy + r_s + 22, "Star (R, T_*)", color="amber", size=12.4, bold=True, anchor="middle")
    c.segment((sx, sy), (sx + r_s * 0.707, sy - r_s * 0.707), color="black", width=1.6)
    c.label(sx + 16, sy - 26, "R", color="black", size=11.4, math=True)

    for dy in (-22, 0, 22):
        c.vector((sx + r_s + 14, sy + dy), (px - r_p - 12, py + dy), color="gold", width=2.0)
    c.label((sx + px) / 2, sy - 42, "Stellar Flux F(D)", color="amber", size=11.6, bold=True, anchor="middle")

    c.circle(px, py, r_p, stroke="blue", fill="sky", fill_opacity=0.35, width=2.2)
    c.segment((px, py), (px, py - r_p), color="blue", width=1.6)
    c.label(px + 10, py - 12, "r", color="blue", size=11.4, math=True)
    c.label(px, py + r_p + 24, "Planet (r, albedo a)", color="blue", size=12.0, bold=True, anchor="middle")

    c.segment((sx, 344), (px, 344), color="black", width=1.6)
    c.segment((sx, 336), (sx, 352), color="black", width=1.6)
    c.segment((px, 336), (px, 352), color="black", width=1.6)
    c.label((sx + px) / 2, 366, "Orbital Distance D", color="black", size=11.8, bold=True, anchor="middle")

    info_card(
        c, 558.0, 72.0, 322.0, "Given Parameters",
        [
            ("Host star blackbody:", "\\text{Radius } R,\\quad \\text{Temp } T_*"),
            ("Planetary orbit:", "\\text{Orbital separation } D \\gg R, r"),
            ("Planet properties:", "\\text{Radius } r,\\quad \\text{Bond albedo } a"),
            ("Goal:", "\\text{Derive equilibrium temperature } T_p"),
        ],
        row_h=60.0,
        eq_size=11.4,
    )
    return c


def nao2015_p8_sol() -> GGBCanvas:
    """Planetary blackbody equilibrium energy balance (Short Q8)."""
    c = GGBCanvas(width=900, height=455, theme="ggb_match", title="USAAAO NAO 2015 Q8 — Radiative Energy Balance Derivation")
    sx, sy = 114.0, 224.0
    px, py = 418.0, 224.0
    r_s = 44.0
    r_p = 36.0

    c.arc(sx, sy, px - sx, -34, 34, stroke="gold", width=1.6, dash="5,4")
    c.label(358, 92, "Flux shell area 4π D²", color="amber", size=10.6, anchor="middle")

    c.body(sx, sy, r_s, kind="sun", label="Star (R, T_*)", label_offset=(0, 62))

    for dy in (-26, 0, 26):
        c.vector((sx + r_s + 14, sy + dy), (px - r_p - 8, py + dy), color="gold", width=2.2)
    c.label(258, 174, "Absorbed: (1 − a) π r² F(D)", color="amber", size=10.8, bold=True, anchor="middle")
    c.vector((px - r_p - 4, py - 24), (px - r_p - 52, py - 58), color="muted", width=1.8)
    c.label(px - 76, py - 66, "Reflected (a)", color="muted", size=9.8, anchor="middle")

    c.circle(px, py, r_p, stroke="blue", fill="sky", fill_opacity=0.28, width=2.2)
    c.segment((px - r_p, py - r_p), (px - r_p, py + r_p), color="blue", width=2.6)
    c.label(px - r_p - 14, py + r_p + 20, "Cross section π r²", color="blue", size=10.2, bold=True, anchor="middle")

    for deg in (-60, -25, 25, 60, 120, -120):
        rad = math.radians(deg)
        p0 = (px + (r_p + 4) * math.cos(rad), py - (r_p + 4) * math.sin(rad))
        p1 = (px + (r_p + 38) * math.cos(rad), py - (r_p + 38) * math.sin(rad))
        c.vector(p0, p1, color="crimson", width=2.0)
    c.label(px + 26, py + r_p + 54, "Emitted over 4π r² (σ T_p⁴)", color="crimson", size=10.8, bold=True, anchor="middle")

    c.segment((sx, 378), (px, 378), color="black", width=1.5)
    c.label((sx + px) / 2, 398, "D", color="black", size=12.0, math=True, anchor="middle")

    info_card(
        c, 548.0, 56.0, 334.0, "Radiative Equilibrium",
        [
            ("Incident stellar flux:", "F(D) = \\sigma T_*^4 (R / D)^2"),
            ("Absorbed power:", "P_{in} = (1 - a) \\pi r^2 F(D)"),
            ("Isotropic IR emission:", "P_{out} = 4\\pi r^2 \\sigma T_p^4"),
            ("Balance P_{in} = P_{out}:", "T_p = T_* (1 - a)^{1/4} \\sqrt{R / (2D)}"),
        ],
        row_h=64.0,
        eq_size=11.4,
    )
    return c


def nao2015_p9_sol() -> GGBCanvas:
    """CCD pixel plate scale on f/10, 0.256 m telescope (0.580''/pixel) (Short Q9)."""
    c = GGBCanvas(width=900, height=455, theme="ggb_match", title="USAAAO NAO 2015 Q9 — Telescope Focal Plane & CCD Plate Scale")
    opt = Optics2D(c, x0=36.0, x1=534.0, axis_y=210.0)
    x_obj = 136.0
    x_ccd = 446.0

    opt.draw_thin_lens(x_obj, half_h=106.0, f=0.0, label="Primary (D = 0.256 m)", color="blue")
    draw_box(c, x_ccd - 5, 148, 10, 124, stroke="teal", fill="teal", fill_opacity=0.35, width=2.0)
    c.label(x_ccd + 26, 134, "CCD", color="teal", size=11.6, bold=True, anchor="middle")
    c.label(x_ccd + 28, 150, "2048×3072", color="muted", size=9.6, anchor="middle")

    c.polyline([(40, 124), (x_obj, 124), (x_ccd, 210)], stroke="blue", width=1.9)
    c.polyline([(40, 296), (x_obj, 296), (x_ccd, 210)], stroke="blue", width=1.9)
    y_pix = 246.0
    slope = (y_pix - 210.0) / (x_ccd - x_obj)
    c.polyline([(40, 210.0 - (x_obj - 40) * slope), (x_obj, 210.0), (x_ccd, y_pix)], stroke="crimson", width=2.2)
    c.angle_arc((x_obj, 210.0), (x_obj + 72, 210.0), (x_ccd, y_pix), r=68.0, label="s", color="crimson", fill_opacity=0.20)

    c.segment((x_ccd + 14, 210), (x_ccd + 14, y_pix), color="crimson", width=2.2)
    c.label(x_ccd + 24, 232, "p = 7.2 μm", color="crimson", size=10.6, bold=True, anchor="start")

    c.segment((x_obj, 344), (x_ccd, 344), color="blue", width=1.6)
    c.segment((x_obj, 336), (x_obj, 352), color="blue", width=1.6)
    c.segment((x_ccd, 336), (x_ccd, 352), color="blue", width=1.6)
    c.label((x_obj + x_ccd) / 2, 366, "F = 10 D = 2.56 m", color="blue", size=11.4, bold=True, anchor="middle")
    c.label((x_obj + x_ccd) / 2, 396, "Detector FOV: 19.8' × 29.7'", color="teal", size=10.8, anchor="middle")

    info_card(
        c, 558.0, 56.0, 322.0, "CCD Plate Scale",
        [
            ("Focal length (f/10):", "F = 10 \\times 0.256\\text{ m} = 2.56\\text{ m}"),
            ("Pixel pitch:", "p = 7.2\\,\\mu\\text{m} = 7.2 \\times 10^{-6}\\text{ m}"),
            ("Plate scale formula:", "s = (p / F) \\times 206,265''\\text{/rad}"),
            ("Angular resolution:", "s = 0.580''\\text{/pixel}"),
        ],
        row_h=64.0,
        eq_size=11.4,
    )
    return c


def nao2015_p10_desc() -> GGBCanvas:
    """Hohmann Transfer from 300 km LEO to 100,000 km Saturn orbit setup (Short Q10)."""
    c = GGBCanvas(width=900, height=455, theme="ggb_match", title="USAAAO NAO 2015 Q10 — LEO-to-Saturn Transfer Setup")
    cx, cy = 270.0, 232.0
    r_e = 56.0
    r_s = 186.0
    c.circle(cx, cy, r_s, stroke="amber", width=2.0, dash="5,4")
    c.circle(cx, cy, r_e, stroke="blue", width=2.0)
    c.body(cx, cy, 11.0, kind="sun", label="Sun", label_offset=(0, 24))

    a_px = (r_e + r_s) / 2.0
    e_px = (r_s - r_e) / (r_s + r_e)
    orb = Orbit2D(c, fx=cx, fy=cy, a=a_px, e=e_px, omega_deg=270.0)
    orb.draw(stroke="teal", width=2.5, dash="6,4", nu_range=(0.0, math.pi))

    p_e = (cx, cy + r_e)
    p_s = (cx, cy - r_s)
    c.point(p_e[0], p_e[1], label="Earth (1.0 AU)", color="blue", r=5.4, offset=(-64, 10), avoid_collisions=False, label_size=10.8)
    c.point(p_s[0], p_s[1], label="Saturn (9.6 AU)", color="amber", r=6.2, offset=(-66, -12), avoid_collisions=False, label_size=10.8)
    c.label(cx + 128, cy + 4, "Hohmann Transfer", color="teal", size=10.8, bold=True, anchor="start")
    c.label(270, 434, "Heliocentric schematic (radial scale compressed for clarity)", color="muted", size=9.8, anchor="middle")

    info_card(
        c, 558.0, 62.0, 322.0, "Mission Parameters",
        [
            ("Departure orbit (Earth):", "h = 300\\text{ km} \\; (r_{p,\\oplus} = 6671\\text{ km})"),
            ("Transfer ellipse:", "r_1 = 1.0\\text{ AU} \\to r_2 = 9.6\\text{ AU}"),
            ("Target Saturn orbit:", "r_{p,S} = 100,000\\text{ km circular}"),
            ("Find:", "\\Delta v_1,\\; \\Delta v_2,\\; \\text{and burn sides}"),
        ],
        row_h=64.0,
        eq_size=11.3,
    )
    return c


def nao2015_p10_sol() -> GGBCanvas:
    """Patched-conics LEO-to-Saturn Hohmann transfer & burn sides (Short Q10)."""
    c = GGBCanvas(width=920, height=475, theme="ggb_match", title="USAAAO NAO 2015 Q10 — Patched-Conics Earth-to-Saturn Transfer")
    sc = 34.0
    fx, fy = 192.0, 376.0
    a_t = 5.3 * sc
    e_t = 4.3 / 5.3
    orb = Orbit2D(c, fx=fx, fy=fy, a=a_t, e=e_t, omega_deg=270.0)
    c.circle(fx, fy, 1.0 * sc, stroke="blue", width=1.9)
    c.arc(fx, fy, 9.6 * sc, 72, 108, stroke="amber", width=2.0, dash="5,4")
    orb.draw(stroke="teal", width=2.7, nu_range=(0.0, math.pi))
    c.body(fx, fy, 8.5, kind="sun", label="Sun", label_offset=(-24, 4))

    p_e = orb.periapsis()
    p_s = orb.apoapsis()
    c.point(p_e[0], p_e[1], label="Earth (1 AU)", color="blue", r=5.0, offset=(-56, 16), avoid_collisions=False, label_size=10.4)
    c.point(p_s[0], p_s[1], label="Saturn (9.6 AU)", color="amber", r=5.8, offset=(-64, -10), avoid_collisions=False, label_size=10.4)
    c.vector(p_e, (p_e[0] + 64, p_e[1]), color="crimson", width=2.4)
    c.label(p_e[0] + 70, p_e[1] + 4, "v_{tr,1} = 40.09 km/s", color="crimson", size=9.8, bold=True, anchor="start")
    c.vector(p_s, (p_s[0] - 44, p_s[1]), color="teal", width=2.2)
    c.label(p_s[0] + 14, p_s[1] + 16, "v_{tr,2} = 4.18 km/s", color="teal", size=9.8, bold=True, anchor="start")
    c.label(218, 214, "Exact Hohmann ellipse", color="teal", size=10.2, bold=True, anchor="start")
    c.label(218, 230, "(a = 5.3 AU, e = 0.81)", color="teal", size=9.8, anchor="start")

    draw_box(c, 368, 28, 204, 198, stroke="blue", fill="card_fill", fill_opacity=0.95)
    c.label(470, 50, "Earth Injection (Night Side)", color="blue", size=11.0, bold=True, anchor="middle")
    ex, ey = 470.0, 126.0
    c.circle(ex, ey, 34.0, stroke="blue", width=1.6, dash="4,3")
    c.circle(ex, ey, 16.0, stroke="blue", fill="sky", fill_opacity=0.35, width=1.8)
    th_n = np.linspace(0, math.pi, 24)
    c.polygon([(ex + 16 * math.cos(t), ey + 16 * math.sin(t)) for t in th_n], stroke="none", fill="ink", fill_opacity=0.35, layer="fills")
    c.label(ex, ey - 46, "↑ Sun (Day)", color="amber", size=9.4, anchor="middle")
    c.point(ex, ey + 34, color="crimson", r=4.4, avoid_collisions=False)
    c.vector((ex, ey + 34), (ex + 56, ey + 34), color="crimson", width=2.4)
    c.label(ex + 2, ey + 56, "Δv₁ = 7.29 km/s (prograde)", color="crimson", size=9.8, bold=True, anchor="middle")

    draw_box(c, 368, 244, 204, 198, stroke="amber", fill="card_fill", fill_opacity=0.95)
    c.label(470, 266, "Saturn Capture (Retrograde)", color="amber", size=11.0, bold=True, anchor="middle")
    sx, sy = 470.0, 344.0
    c.circle(sx, sy, 36.0, stroke="amber", width=1.6, dash="4,3")
    c.circle(sx, sy, 15.0, stroke="amber", fill="gold_fill", fill_opacity=0.45, width=1.8)
    c.label(sx, sy + 52, "↓ Sun (Day)", color="amber", size=9.4, anchor="middle")
    c.point(sx, sy - 36, color="crimson", r=4.4, avoid_collisions=False)
    c.vector((sx + 52, sy - 36), (sx + 6, sy - 36), color="crimson", width=2.4)
    c.label(sx, sy - 50, "Δv₂ = 8.60 km/s (brake)", color="crimson", size=9.8, bold=True, anchor="middle")

    info_card(
        c, 588.0, 36.0, 314.0, "Patched-Conics Summary",
        [
            ("Earth excess speed:", "v_{\\infty,1} = 40.09 - 29.79 = 10.30\\text{ km/s}"),
            ("LEO injection (300 km):", "\\Delta v_1 = \\sqrt{v_{\\infty,1}^2 + v_{esc,\\oplus}^2} - v_{c,\\oplus}"),
            ("Earth burn:", "\\Delta v_1 = 7.29\\text{ km/s (night side)}"),
            ("Saturn excess speed:", "v_{\\infty,2} = 9.61 - 4.18 = 5.44\\text{ km/s}"),
            ("Saturn capture (10⁵ km):", "\\Delta v_2 = 28.08 - 19.48 = 8.60\\text{ km/s}"),
        ],
        row_h=64.0,
        eq_size=10.7,
    )
    return c


def nao2015_p11_desc() -> GGBCanvas:
    """Eccentric exoplanet latus-rectum parallax setup (Short Q11)."""
    c = GGBCanvas(width=900, height=445, theme="ggb_match", title="USAAAO NAO 2015 Q11 — Eccentric Orbit Latus-Rectum Parallax Setup")
    fx, fy = 304.0, 226.0
    orb = Orbit2D(c, fx=fx, fy=fy, a=126.0, e=0.72, omega_deg=0.0)
    orb.draw(stroke="blue", width=2.3)

    p_aph = orb.apoapsis()
    p_per = orb.periapsis()
    p_X = orb.pos_from_nu(math.pi / 2)
    p_Y = orb.pos_from_nu(-math.pi / 2)
    p_B = (534.0, fy)

    c.dashed(p_aph, p_B, color="muted", width=1.4, dash="5,4")
    c.segment(p_X, p_Y, color="crimson", width=2.4)
    c.right_angle((fx, fy), p_X, p_per, size=12.0, color="crimson")
    c.body(fx, fy, 10.0, kind="sun", label="Star A", label_offset=(-34, 20))

    c.segment(p_X, p_B, color="teal", width=1.9, dash="5,3")
    c.segment(p_Y, p_B, color="teal", width=1.9, dash="5,3")
    c.angle_arc(p_B, p_Y, p_X, r=52.0, label="\\theta", color="teal", fill_opacity=0.20)

    c.point(p_X[0], p_X[1], label="X", color="crimson", r=5.0, offset=(0, -16), avoid_collisions=False)
    c.point(p_Y[0], p_Y[1], label="Y", color="crimson", r=5.0, offset=(0, 20), avoid_collisions=False)
    c.point(p_per[0], p_per[1], label="Perihelion", color="blue", r=4.4, offset=(16, -24), avoid_collisions=False, label_size=10.0)
    c.body(p_B[0], p_B[1], 7.0, kind="star", label="Star B", label_offset=(0, -20))

    info_card(
        c, 578.0, 62.0, 302.0, "Exoplanet Parallax Setup",
        [
            ("Host Star A mass:", "M = 0.54\\,M_\\odot"),
            ("Planet A orbit:", "P = 6\\text{ yr},\\quad r_p = 0.537\\text{ AU}"),
            ("Baseline XY ⊥ major axis:", "\\text{Passes through focus (Star A)}"),
            ("Observed shift X → Y:", "\\theta = 0.05''\\quad ⇒ \\text{Find } d\\text{ (pc)}"),
        ],
        row_h=64.0,
        eq_size=11.3,
    )
    return c


def nao2015_p11_sol() -> GGBCanvas:
    """Exact e = 0.8003 exoplanet latus-rectum parallax triangle (d = 38.7 pc) (Short Q11)."""
    c = GGBCanvas(width=900, height=455, theme="ggb_match", title="USAAAO NAO 2015 Q11 — Exact Latus Rectum Baseline (XY = 1.934 AU)")
    sc = 64.0
    a_au = 2.6888
    e_val = 0.8003
    fx, fy = 338.0, 226.0
    orb = Orbit2D(c, fx=fx, fy=fy, a=a_au * sc, e=e_val, omega_deg=0.0)
    orb.draw(stroke="blue", width=2.4)

    p_aph = orb.apoapsis()
    p_per = orb.periapsis()
    p_X = orb.pos_from_nu(math.pi / 2)
    p_Y = orb.pos_from_nu(-math.pi / 2)
    p_B = (534.0, fy)

    c.dashed(p_aph, p_B, color="muted", width=1.4, dash="5,4")
    c.polygon([p_X, p_Y, p_B], stroke="none", fill="teal", fill_opacity=0.10, layer="fills")
    c.segment(p_X, p_Y, color="crimson", width=2.8)
    c.right_angle((fx, fy), p_X, p_per, size=12.0, color="crimson")
    c.body(fx, fy, 9.5, kind="sun", label="Star A", label_offset=(-34, 22))

    c.segment(p_X, p_B, color="teal", width=2.0)
    c.segment(p_Y, p_B, color="teal", width=2.0)
    c.angle_arc(p_B, p_Y, p_X, r=56.0, label="\\theta = 0.05''", color="teal", fill_opacity=0.22)

    c.point(p_X[0], p_X[1], label="X (ν = +90°)", color="crimson", r=5.2, offset=(-10, -18), avoid_collisions=False, label_size=10.4)
    c.point(p_Y[0], p_Y[1], label="Y (ν = −90°)", color="crimson", r=5.2, offset=(-10, 22), avoid_collisions=False, label_size=10.4)
    c.point(p_per[0], p_per[1], color="blue", r=4.2, avoid_collisions=False)
    c.label(p_per[0] + 10, p_per[1] - 12, "r_p = 0.537 AU", color="blue", size=9.6, anchor="start")
    c.point(p_aph[0], p_aph[1], color="blue", r=4.2, avoid_collisions=False)
    c.label(p_aph[0] + 16, p_aph[1] - 14, "r_a = 4.84 AU", color="blue", size=9.6, anchor="start")
    c.body(p_B[0], p_B[1], 7.0, kind="star", label="Star B", label_offset=(0, -22))

    c.label(fx - 12, fy - 34, "p", color="crimson", size=11.4, math=True, anchor="end")
    c.label(fx - 12, fy + 38, "p", color="crimson", size=11.4, math=True, anchor="end")
    c.label(214, 388, "Exact true-scale ellipse (e = 0.8003,  XY = 2p = 1.934 AU)", color="black", size=10.6, bold=True, anchor="middle")

    info_card(
        c, 570.0, 48.0, 312.0, "Latus-Rectum Parallax",
        [
            ("Kepler's 3rd Law:", "a = (0.54 \\times 6^2)^{1/3} = 2.689\\text{ AU}"),
            ("Orbital eccentricity:", "e = 1 - r_p / a = 0.8003"),
            ("Semi-latus rectum p:", "p = a(1 - e^2) = 0.9668\\text{ AU}"),
            ("Full baseline XY = 2p:", "XY = 1.9335\\text{ AU}"),
            ("Distance to Star B:", "d = XY / \\theta = 1.9335 / 0.05 = 38.7\\text{ pc}"),
        ],
        row_h=60.0,
        eq_size=11.0,
    )
    return c


def nao2015_p12_desc() -> GGBCanvas:
    """Vernal equinox to solar α = 4h celestial sphere setup (Short Q12)."""
    c = GGBCanvas(width=900, height=455, theme="ggb_match", title="USAAAO NAO 2015 Q12 — Celestial Equator & Ecliptic Setup")
    sp = Sphere3D(c, cx=266.0, cy=232.0, radius=178.0, az_deg=34.0, el_deg=18.0)
    sp.draw_outline()

    eps = math.radians(23.5)
    sp.draw_great_circle((0, 0, 1), color="blue", front_width=2.2)
    sp.draw_great_circle((0, -math.sin(eps), math.cos(eps)), color="crimson", front_width=2.3)
    sp.point_3d((0, 0, 1), label="NCP", color="blue", offset=(0, -14))
    sp.point_3d((1, 0, 0), label="♈ (0h, 0°)", color="teal", offset=(-34, 18))

    lam = math.radians(52.0)
    sun = (math.cos(lam), math.sin(lam) * math.cos(eps), math.sin(lam) * math.sin(eps))
    sp.point_3d(sun, label="Sun", color="amber", offset=(22, -14))

    c.label(354, 150, "Ecliptic (ε = 23.5°)", color="crimson", size=11.0, bold=True, anchor="start")
    c.label(372, 266, "Celestial Equator", color="blue", size=11.0, bold=True, anchor="start")

    info_card(
        c, 558.0, 68.0, 322.0, "Solar Motion Setup",
        [
            ("Start (Vernal Equinox):", "\\alpha = 0^h,\\quad \\delta = 0^\\circ"),
            ("Target right ascension:", "\\alpha = 4^h = 60^\\circ"),
            ("Orbital assumption:", "\\text{Circular orbit, } \\varepsilon = 23.5^\\circ"),
            ("Find:", "\\text{Elapsed days } t\\text{ (nearest tenth)}"),
        ],
        row_h=62.0,
        eq_size=11.4,
    )
    return c


def nao2015_p12_sol() -> GGBCanvas:
    """Right spherical triangle ♈–Sun–Q solving tan λ = tan α / cos ε → 63.0 days (Short Q12)."""
    c = GGBCanvas(width=920, height=465, theme="ggb_match", title="USAAAO NAO 2015 Q12 — Right Spherical Triangle (α = 60° → λ = 62.1°)")
    sp = Sphere3D(c, cx=266.0, cy=236.0, radius=178.0, az_deg=34.0, el_deg=18.0)
    sp.draw_outline()

    eps = math.radians(23.5)
    alpha = math.radians(60.0)
    lam = math.atan(math.tan(alpha) / math.cos(eps))

    sp.draw_great_circle((0, 0, 1), color="blue", front_width=1.8)
    sp.draw_great_circle((0, -math.sin(eps), math.cos(eps)), color="crimson", front_width=1.8)
    sp.point_3d((0, 0, 1), label="NCP", color="blue", offset=(0, -14))

    v_eqx = (1.0, 0.0, 0.0)
    v_sun = (math.cos(lam), math.sin(lam) * math.cos(eps), math.sin(lam) * math.sin(eps))
    v_Q = (math.cos(alpha), math.sin(alpha), 0.0)

    sp.draw_geodesic_arc(v_eqx, v_sun, color="crimson", front_width=3.0)
    sp.draw_geodesic_arc(v_eqx, v_Q, color="blue", front_width=3.0)
    sp.draw_geodesic_arc(v_Q, v_sun, color="teal", front_width=2.8)
    sp.draw_geodesic_arc(v_sun, (0, 0, 1), color="muted", front_width=1.4)

    sp.point_3d(v_eqx, label="♈", color="teal", offset=(-18, 16))
    sp.point_3d(v_sun, label="Sun (λ = 62.1°)", color="crimson", offset=(50, -14))
    sp.point_3d(v_Q, label="Q (α = 60°)", color="blue", offset=(46, 18))

    pQ = sp.project(v_Q)[:2]
    pS = sp.project(v_sun)[:2]
    pE = sp.project(v_eqx)[:2]
    c.right_angle(pQ, pS, pE, size=11.0, color="teal")

    c.label(pE[0] + 46, pE[1] - 18, "ε = 23.5°", color="amber", size=10.6, bold=True, anchor="start")
    c.label(266, 440, "Uniform motion occurs along the Ecliptic (λ), NOT along RA (α)", color="black", size=10.6, bold=True, anchor="middle")

    info_card(
        c, 558.0, 50.0, 342.0, "Napier's Right-Triangle Rule",
        [
            ("Right spherical △♈Q–Sun:", "\\cos\\varepsilon = \\tan\\alpha / \\tan\\lambda"),
            ("Convert α = 4h = 60°:", "\\tan\\lambda = \\tan 60^\\circ / \\cos 23.5^\\circ = 1.8887"),
            ("Exact ecliptic longitude:", "\\lambda = 62.100^\\circ"),
            ("Constant ecliptic rate:", "t = (62.100^\\circ / 360^\\circ) \\times 365.24\\text{ d}"),
            ("Elapsed time:", "t = 63.0\\text{ days}"),
        ],
        row_h=60.0,
        eq_size=11.2,
    )
    return c


def nao2015_p13_desc() -> GGBCanvas:
    """Rigel & Betelgeuse sky coordinates setup (Short Q13)."""
    c = GGBCanvas(width=900, height=455, theme="ggb_match", title="USAAAO NAO 2015 Q13 — Rigel & Betelgeuse Equatorial Coordinates")
    p = Plot2D(
        c, rect=(74, 48, 466, 344),
        xlim=(6.2, 5.0), ylim=(-13.0, 13.0),
        xlabel="Right Ascension α (hours)   [← East]",
        ylabel="Declination δ (degrees)   [North ↑]",
        xticks=[6.2, 5.9, 5.6, 5.3, 5.0],
        yticks=[-10, -5, 0, 5, 10],
        title="Orion Region Sky Chart",
    )
    ra_B = 5.0 + 55.0 / 60.0 + 10.3 / 3600.0
    dec_B = 7.0 + 24.0 / 60.0 + 25.0 / 3600.0
    ra_R = 5.0 + 14.0 / 60.0 + 32.3 / 3600.0
    dec_R = -(8.0 + 12.0 / 60.0 + 6.0 / 3600.0)

    p.hline(0.0, color="muted", dash="5,4", width=1.4)
    c.label(*p.pt(5.16, 1.3), "Cel. Eq.", color="muted", size=9.8, anchor="middle")

    pB = p.pt(ra_B, dec_B)
    pR = p.pt(ra_R, dec_R)
    c.dashed(pB, pR, color="teal", width=2.2, dash="5,3")
    c.vector(pB, (pB[0], pB[1] - 46), color="blue", width=1.8)
    c.label(pB[0] - 12, pB[1] - 34, "N", color="blue", size=11.0, bold=True, anchor="end")
    c.label((pB[0] + pR[0]) / 2 + 24, (pB[1] + pR[1]) / 2 + 6, "θ = ?", color="teal", size=12.0, bold=True, anchor="start")

    p.marker(ra_B, dec_B, label="Betelgeuse (α Ori)", color="crimson", r=6.2, offset=(68, -6), label_size=10.8)
    p.marker(ra_R, dec_R, label="Rigel (β Ori)", color="blue", r=6.2, offset=(-52, -16), label_size=10.8)

    info_card(
        c, 558.0, 56.0, 322.0, "Star Coordinates (J2000)",
        [
            ("Rigel (R):", "\\alpha_R = 05^h 14^m 32.3^s,\\; \\delta_R = -08^\\circ 12'"),
            ("Betelgeuse (B):", "\\alpha_B = 05^h 55^m 10.3^s,\\; \\delta_B = +07^\\circ 24'"),
            ("Part 1:", "\\text{Angular separation } \\theta\\text{ & PA of R rel. to B}"),
            ("Part 2:", "\\text{Max camera focal length } f_{max}"),
        ],
        row_h=64.0,
        eq_size=10.8,
    )
    return c


def nao2015_p13_sol() -> GGBCanvas:
    """Rigel & Betelgeuse spherical triangle (θ = 18.61°, PA = 213.2°) & camera FOV (Short Q13)."""
    c = GGBCanvas(width=920, height=470, theme="ggb_match", title="USAAAO NAO 2015 Q13 — Spherical Triangle △PBR, PA = 213.2° & Camera FOV")

    draw_box(c, 28, 32, 488, 288, stroke="card_stroke", fill="card_fill", fill_opacity=0.72)
    c.label(272, 56, "Spherical Triangle △PBR (Sky View: N ↑, E ←)", color="black", size=12.6, bold=True, anchor="middle")

    pP = (254.0, 86.0)
    pB = (182.0, 178.0)
    pR = (338.0, 276.0)

    c.polygon([pP, pB, pR], stroke="none", fill="sky", fill_opacity=0.16, layer="fills")
    c.segment(pP, pB, color="blue", width=2.2)
    c.segment(pP, pR, color="blue", width=2.2)
    c.segment(pB, pR, color="teal", width=2.8)

    dx_n, dy_n = pP[0] - pB[0], pP[1] - pB[1]
    L_n = math.hypot(dx_n, dy_n)
    ang_N = math.degrees(math.atan2(-dy_n / L_n, dx_n / L_n))
    ang_R = math.degrees(math.atan2(-(pR[1] - pB[1]), pR[0] - pB[0]))
    a1 = ang_N % 360.0
    a2 = ang_R % 360.0
    if a2 <= a1:
        a2 += 360.0
    c.arc(pB[0], pB[1], 36.0, a1, a2, stroke="crimson", width=2.4, arrow_end=True, small_arrow=True)
    c.label(pB[0] - 58, pB[1] + 22, "PA = 213.2°", color="crimson", size=11.0, bold=True, anchor="end")
    c.label(pB[0] - 58, pB[1] + 37, "(33.2° W of S)", color="muted", size=9.6, anchor="end")

    c.angle_arc(pP, pB, pR, r=36.0, label="|\\Delta\\alpha| = 10.16^\\circ", color="amber", fill_opacity=0.22)
    c.point(*pP, label="NCP (P)", color="black", r=4.4, offset=(42, -4), avoid_collisions=False, label_size=10.8)
    c.point(*pB, label="Betelgeuse (B)", color="crimson", r=5.6, offset=(-66, -12), avoid_collisions=False, label_size=10.8)
    c.point(*pR, label="Rigel (R)", color="blue", r=5.6, offset=(42, 6), avoid_collisions=False, label_size=10.8)
    c.label(186, 128, "90° − δ_B = 82.6°", color="blue", size=9.8, anchor="end")
    c.label(322, 168, "90° − δ_R = 98.2°", color="blue", size=9.8, anchor="start")
    c.label(248, 246, "θ = 18.61°", color="teal", size=11.4, bold=True, anchor="middle")

    draw_box(c, 28, 332, 488, 114, stroke="card_stroke", fill="card_fill", fill_opacity=0.88)
    c.label(272, 354, "Camera Rectilinear Projection:  L = 2 f tan(θ / 2)", color="black", size=11.4, bold=True, anchor="middle")
    pL = (196.0, 404.0)
    sx_c = 382.0
    c.segment((sx_c, 372), (sx_c, 436), color="teal", width=3.4)
    c.segment(pL, (sx_c, 372), color="blue", width=1.8)
    c.segment(pL, (sx_c, 436), color="blue", width=1.8)
    c.dashed(pL, (sx_c, 404), color="muted", width=1.3, dash="4,3")
    c.angle_arc(pL, (sx_c, 436), (sx_c, 372), r=44.0, label="\\theta", color="crimson", fill_opacity=0.18)
    c.label(144, 408, "Lens", color="blue", size=10.6, bold=True, anchor="end")
    c.label(292, 398, "f_{max}", color="black", size=10.6, math=True, anchor="middle")
    c.label(400, 408, "Sensor L", color="teal", size=10.6, bold=True, anchor="start")

    info_card(
        c, 536.0, 40.0, 360.0, "Rigel–Betelgeuse Results",
        [
            ("RA difference:", "\\Delta\\alpha = \\alpha_R - \\alpha_B = -10.158^\\circ"),
            ("Spherical law of cosines:", "\\cos\\theta = 0.94774 ⇒ \\theta = 18.61^\\circ"),
            ("Position angle (E of N):", "\\text{PA} = 180^\\circ + 33.17^\\circ = 213.2^\\circ"),
            ("Max focal length:", "f_{max} = L / (2\\tan 9.30^\\circ) = 3.05\\,L"),
            ("35 mm / 43.3 mm diag:", "f_{max} \\approx 107\\text{ mm} \\; (132\\text{ mm diag})"),
        ],
        row_h=62.0,
        eq_size=11.0,
    )
    return c


def nao2015_p14_sol() -> GGBCanvas:
    """Eclipsing spectroscopic binary orbiting unseen 16 M_sun BH (Long Q, sol only; P14_fig1 untouched)."""
    c = GGBCanvas(width=920, height=508, theme="ggb_match", title="USAAAO NAO 2015 Long Q — Hierarchical Triple (Binary + 16 M_sun BH)")

    draw_box(c, 26, 26, 494, 214, stroke="card_stroke", fill="card_fill", fill_opacity=0.80)
    c.label(273, 48, "Hierarchical Triple System (Outer P₃ = 214 d, Inner P = 11.4 d)", color="black", size=11.8, bold=True, anchor="middle")
    bx, by = 198.0, 142.0
    c.circle(bx, by, 18.0, stroke="crimson", width=1.6, dash="3,3")
    th = np.linspace(0, 2 * math.pi, 100)
    c.polyline([(bx + 158 * math.cos(t), by + 48 * math.sin(t)) for t in th], stroke="teal", width=1.8, dash="5,4")

    bh_x, bh_y = bx - 22.0, by
    c.circle(bh_x, bh_y, 13.0, stroke="crimson", fill="black", width=2.4)
    c.label(bh_x - 4, bh_y + 30, "Unseen BH", color="crimson", size=10.8, bold=True, anchor="middle")
    c.label(bh_x - 4, bh_y + 44, "M₃ ≈ 16.0 M_☉", color="crimson", size=10.2, anchor="middle")
    c.point(bx, by, label="CM₃", color="black", r=3.4, offset=(14, 18), avoid_collisions=False, label_size=9.6)

    ix, iy = bx + 158.0, by
    c.dashed((bx, by), (ix, iy), color="teal", width=1.6, dash="4,3")
    c.label(bx + 62.0, by - 26.0, "a_{bin} = 1.64 AU", color="teal", size=10.0, bold=True, anchor="middle")
    c.circle(ix, iy, 46.0, stroke="blue", width=1.8)
    c.body(ix - 18, iy - 6, 12.0, kind="sun", label="M₁ = 1.19 M_☉", label_offset=(34, -42))
    c.point(ix + 34, iy + 8, label="M₂ = 0.69 M_☉", color="crimson", r=5.2, offset=(18, 26), avoid_collisions=False, label_size=10.0)
    c.label(ix, iy + 62, "Inner binary: a = 0.122 AU", color="blue", size=10.0, bold=True, anchor="middle")

    p = Plot2D(
        c, rect=(74, 272, 446, 172),
        xlim=(-200.0, 200.0), ylim=(0.985, 1.004),
        xlabel="Time from Mid-Transit (minutes)",
        ylabel="Normalized Flux",
        xticks=[-150, -100, -50, 0, 50, 100, 150],
        yticks=[0.99, 1.00],
        title="Primary Transit Contacts (T_{tot} = 286 m, T_{flat} = 247 m)",
    )
    t1, t2, t3, t4 = -143.0, -123.5, 123.5, 143.0
    depth = (1.0 / 13.67) ** 2
    tx = np.array([-200.0, t1, t2, t3, t4, 200.0])
    fy = np.array([1.0, 1.0, 1.0 - depth, 1.0 - depth, 1.0, 1.0])
    p.curve(tx, fy, color="blue", width=2.5)
    for t_c, lbl, off in [(t1, "t₁", (-14, -10)), (t2, "t₂", (-14, 14)), (t3, "t₃", (14, 14)), (t4, "t₄", (14, -10))]:
        p.marker(t_c, 1.0 if lbl in ("t₁", "t₄") else 1.0 - depth, label=lbl, color="crimson", r=3.8, offset=off, label_size=10.2)
    x2, yf = p.pt(t2, 1.0 - depth - 0.0038)
    x3, _ = p.pt(t3, 1.0 - depth - 0.0038)
    c.segment((x2, yf), (x3, yf), color="teal", width=1.8)
    c.label((x2 + x3) / 2, yf - 6, "T_{flat} = 247 m  ⇒  R₁/R₂ = 13.67", color="teal", size=9.8, bold=True, anchor="middle")

    info_card(
        c, 540.0, 26.0, 358.0, "Complete Multi-Part Results",
        [
            ("(a) Radii & Wien temps:", "R_1/R_2 = 13.67,\\; T_1 = 6275\\text{ K},\\; T_2 = 4197\\text{ K}"),
            ("(b) Binary (P = 11.4 d):", "M_1 = 1.19\\,M_\\odot,\\; M_2 = 0.69\\,M_\\odot,\\; a = 0.122\\text{ AU}"),
            ("(c) Radii & Luminosities:", "R_1 = 1.34\\,R_\\odot,\\; R_2 = 0.098\\,R_\\odot,\\; L_1 = 2.51\\,L_\\odot"),
            ("(d) Distance (F_{obs}):", "d = 5.13\\text{ pc}\\; (\\text{key: } 5.94\\text{ pc})"),
            ("(e) 8 m Rayleigh limit:", "\\theta_{orb} = 0.024'' > \\theta_{tel} = 0.017''\\text{ (Resolvable)}"),
            ("(f) Unseen companion:", "M_3 \\approx 16.0\\,M_\\odot,\\; a_3 = 0.19\\text{ AU (Black Hole)}"),
        ],
        row_h=62.0,
        eq_size=10.4,
    )
    return c


# ===========================================================================
# 2016 NAO — 17 SVGs (3 desc + 14 sol); P4 anti-spoiler sol only
# ===========================================================================


def nao2016_p1_sol() -> GGBCanvas:
    """Long-period comet aphelion (89.58 AU) & perihelion speed (188.3 km/s) (P1)."""
    c = GGBCanvas(width=900, height=450, theme="ggb_match", title="USAAAO NAO 2016 P1 — 300-Year Sun-Grazing Comet Orbit")
    sc = 4.95  # 89.63 AU -> 444 px
    fx, fy = 492.0, 224.0
    a_au = 44.814
    # Visual eccentricity e=0.975 keeps 2a exact (89.63 AU) and focus near perihelion while maintaining readable width
    orb = Orbit2D(c, fx=fx, fy=fy, a=a_au * sc, e=0.975, omega_deg=0.0)

    # Reference outer Solar System orbits around Sun
    for r_au, lbl, col in [(30.1, "Neptune (30 AU)", "blue"), (50.0, "Kuiper Cliff (50 AU)", "teal")]:
        c.arc(fx, fy, r_au * sc, 152, 208, stroke=col, width=1.4, dash="4,4")
        c.label(fx - r_au * sc - 4, fy - 76, lbl, color=col, size=9.6, anchor="middle")

    orb.draw(stroke="crimson", width=2.5)
    c.body(fx, fy, 7.5, kind="sun", label="Sun", label_offset=(0, 22))

    p_per = orb.periapsis()
    p_aph = orb.apoapsis()
    c.point(p_per[0], p_per[1], color="crimson", r=4.6, avoid_collisions=False)
    c.vector(p_per, (p_per[0], p_per[1] - 78.0), color="crimson", width=2.6)
    c.label(p_per[0] - 8, p_per[1] - 88, "v_p = 188.3 km/s", color="crimson", size=10.8, bold=True, anchor="end")
    c.label(p_per[0] + 6, p_per[1] - 28, "r_p = 0.05 AU", color="crimson", size=9.8, anchor="start")

    c.point(p_aph[0], p_aph[1], color="crimson", r=4.8, avoid_collisions=False)
    c.label(p_aph[0] + 4, p_aph[1] + 24, "Aphelion r_a = 89.58 AU", color="crimson", size=10.6, bold=True, anchor="start")

    y_dim = 338.0
    c.segment((p_aph[0], y_dim), (p_per[0], y_dim), color="blue", width=1.6)
    c.segment((p_aph[0], y_dim - 6), (p_aph[0], y_dim + 6), color="blue", width=1.6)
    c.segment((p_per[0], y_dim - 6), (p_per[0], y_dim + 6), color="blue", width=1.6)
    c.label((p_aph[0] + p_per[0]) / 2, y_dim + 20, "2a = 89.63 AU   (a = 44.81 AU, true e = 0.9989)", color="blue", size=10.6, bold=True, anchor="middle")
    c.label((p_aph[0] + p_per[0]) / 2, 398, "Minor axis slightly expanded from e = 0.9989 for clarity", color="muted", size=9.6, anchor="middle")

    info_card(
        c, 566.0, 56.0, 314.0, "Comet Orbit & Speed",
        [
            ("Kepler's 3rd Law (300 yr):", "a = P^{2/3} = (300)^{2/3} = 44.814\\text{ AU}"),
            ("Aphelion distance:", "r_a = 2a - r_p = 89.58\\text{ AU}"),
            ("Vis-viva at perihelion:", "v_p = \\sqrt{GM_\\odot (2 / r_p - 1 / a)}"),
            ("Closest-approach speed:", "v_p = 188.3\\text{ km/s}"),
        ],
        row_h=64.0,
        eq_size=11.3,
    )
    return c


def nao2016_p2_sol() -> GGBCanvas:
    """E-ELT 39.3 m L-band direct-imaging distance limit for Earth-twin (P2)."""
    c = GGBCanvas(width=900, height=480, theme="ggb_match", title="USAAAO NAO 2016 P2 — E-ELT L-Band Diffraction Resolution Limit")

    # Top-left: Rayleigh diffraction cone schematic
    draw_box(c, 28, 24, 504, 152, stroke="card_stroke", fill="card_fill", fill_opacity=0.80)
    c.label(280, 46, "Rayleigh Resolution Cone:  θ_{min} = 1.22 λ / D  (D = 39.3 m)", color="black", size=11.4, bold=True, anchor="middle")
    tx, ty = 92.0, 114.0
    c.segment((tx, ty - 34), (tx, ty + 34), color="blue", width=4.0)
    c.label(tx, ty + 50, "E-ELT (39.3 m)", color="blue", size=10.2, bold=True, anchor="middle")
    sx, sy = 448.0, 114.0
    c.segment((tx, ty), (sx, sy - 28), color="teal", width=1.8, dash="5,3")
    c.segment((tx, ty), (sx, sy + 28), color="teal", width=1.8, dash="5,3")
    c.angle_arc((tx, ty), (sx, sy + 28), (sx, sy - 28), r=76.0, label="\\theta_{min}", color="teal", fill_opacity=0.18)
    c.body(sx, sy + 26, 9.0, kind="sun", label="Star", label_offset=(24, 4))
    c.point(sx, sy - 26, label="Earth-twin", color="crimson", r=4.6, offset=(42, 4), avoid_collisions=False, label_size=10.2)
    c.segment((sx - 14, sy - 26), (sx - 14, sy + 26), color="crimson", width=1.8)
    c.label(sx - 20, sy + 4, "1 AU", color="crimson", size=10.0, bold=True, anchor="end")
    c.label(272, 158, "d_{max} (pc) = 1 AU / θ_{min} ('')", color="black", size=10.4, bold=True, anchor="middle")

    # Bottom-left: Exact Plot2D d_{max}(lambda) across L-band
    p = Plot2D(
        c, rect=(74, 214, 458, 206),
        xlim=(2.5, 4.5), ylim=(30.0, 62.0),
        xlabel="Observing Wavelength λ (μm)",
        ylabel="Max Distance d_{max} (pc)",
        xticks=[2.5, 3.0, 3.5, 4.0, 4.5],
        yticks=[35, 40, 45, 50, 55, 60],
        title="Max Detection Distance across L-Band (3.0–4.0 μm)",
    )
    lam = np.linspace(2.55, 4.45, 200)
    theta_as = (1.22 * lam * 1e-6 / 39.3) * 206264.8
    d_pc = 1.0 / theta_as
    mask_L = (lam >= 3.0) & (lam <= 4.0)
    p.fill_between(lam[mask_L], d_pc[mask_L], 30.0, fill="gold_fill", fill_opacity=0.38)
    p.curve(lam, d_pc, color="blue", width=2.5)

    for wl, d_v, col, off in [
        (3.0, 52.06, "crimson", (52, -12)),
        (3.5, 44.62, "teal", (52, -10)),
        (4.0, 39.05, "amber", (26, -16)),
    ]:
        p.marker(wl, d_v, label=f"{wl:.1f} μm: {d_v:.1f} pc", color=col, r=4.8, offset=off, label_size=9.8)

    info_card(
        c, 552.0, 48.0, 328.0, "E-ELT L-Band Reach",
        [
            ("Rayleigh criterion:", "\\theta_{min} = 1.22 \\lambda / D,\\quad D = 39.3\\text{ m}"),
            ("Blue edge (3.0 μm, max):", "\\theta_{min} = 0.0192'' ⇒ d_{max} = 52.1\\text{ pc}"),
            ("Band center (3.5 μm):", "\\theta_{min} = 0.0224'' ⇒ d_{max} = 44.6\\text{ pc}"),
            ("Red edge (4.0 μm):", "\\theta_{min} = 0.0256'' ⇒ d_{max} = 39.0\\text{ pc}"),
            ("In light-years:", "146\\text{ ly (center)} / 170\\text{ ly (3.0 }\\mu\\text{m)}"),
        ],
        row_h=62.0,
        eq_size=10.8,
    )
    return c


def nao2016_p3_sol() -> GGBCanvas:
    """Asymmetric eccentric RV curve (P = 297 d, +1289 / -373 m/s → e = 0.551) (P3)."""
    c = GGBCanvas(width=900, height=465, theme="ggb_match", title="USAAAO NAO 2016 P3 — Exact Eccentric RV Curve (e = 0.551)")
    p = Plot2D(
        c, rect=(78, 48, 462, 354),
        xlim=(0.0, 594.0), ylim=(-600.0, 1720.0),
        xlabel="Time t (days)   [2 Orbital Periods]",
        ylabel="Radial Velocity Δv_r (m/s)",
        xticks=[0, 148.5, 297, 445.5, 594],
        yticks=[-500, 0, 500, 1000, 1500],
        title="Exact Keplerian RV Curve (e = 0.551, ω = 0°)",
    )
    P_d = 297.0
    e_val = (1289.0 - 373.0) / (1289.0 + 373.0)  # 0.551143
    K_val = (1289.0 + 373.0) / 2.0  # 831.0 m/s
    t_arr = np.linspace(0.0, 2.0 * P_d, 600)
    M_arr = 2.0 * math.pi * ((t_arr - 50.0) / P_d)
    E_arr = solve_kepler_E(M_arr, e_val)
    nu_arr = 2.0 * np.arctan2(math.sqrt(1.0 + e_val) * np.sin(E_arr / 2.0), math.sqrt(1.0 - e_val) * np.cos(E_arr / 2.0))
    vr_arr = K_val * (e_val + np.cos(nu_arr))

    p.hline(0.0, color="muted", dash="5,4", width=1.4)
    p.hline(1289.0, color="crimson", dash="4,4", width=1.3)
    p.hline(-373.0, color="teal", dash="4,4", width=1.3)
    p.curve(t_arr, vr_arr, color="blue", width=2.5)

    p.marker(50.0, 1289.0, label="+1289 m/s (Periastron)", color="crimson", r=5.2, offset=(96, -12), label_size=10.4)
    p.marker(50.0 + P_d / 2.0, -373.0, label="−373 m/s (Apastron)", color="teal", r=5.2, offset=(68, 16), label_size=10.4)
    p.marker(50.0 + P_d, 1289.0, color="crimson", r=4.6)

    # Period span arrow between the two sharp peaks
    x1, y1 = p.pt(50.0, 1410.0)
    x2, y2 = p.pt(50.0 + P_d, 1410.0)
    c.segment((x1, y1), (x2, y2), color="amber", width=1.8)
    c.label((x1 + x2) / 2, y1 - 8, "P = 297 d", color="amber", size=10.6, bold=True, anchor="middle")

    info_card(
        c, 558.0, 56.0, 322.0, "Eccentric RV Extrema",
        [
            ("RV extrema (relative to v₀):", "\\Delta v_r = K [e\\cos\\omega + \\cos(\\theta + \\omega)]"),
            ("Semi-amplitude K:", "K = (1289 + 373) / 2 = 831\\text{ m/s}"),
            ("Eliminate K & sin i:", "e\\cos\\omega = (1289 - 373) / (1289 + 373)"),
            ("Eccentricity (ω = 0°):", "e = 916 / 1662 = 0.551\\; (\\text{general: } e \\ge 0.551)"),
        ],
        row_h=64.0,
        eq_size=10.9,
    )
    return c


def nao2016_p4_sol() -> GGBCanvas:
    """Kirchhoff's laws: Emission-line vs. Absorption-line nebulae (P4, sol only anti-spoiler)."""
    c = GGBCanvas(width=920, height=475, theme="ggb_match", title="USAAAO NAO 2016 P4 — Kirchhoff's Laws: Emission vs. Absorption Nebulae")

    # Top Panel: Case 1 — Emission-Line Nebula
    draw_box(c, 26, 24, 868, 178, stroke="crimson", fill="card_fill", fill_opacity=0.80)
    c.label(44, 48, "Case 1: Emission-Line Nebula — Hot, Optically Thin Gas Viewed Off-Axis (I_{ν,0} ≈ 0, B_ν(T_{gas}) > I_{ν,0})", color="crimson", size=12.0, bold=True, anchor="start")
    c.body(94, 90, 18.0, kind="sun", label="Hot O/B Star", label_offset=(0, 34))
    c.vector((118, 98), (192, 126), color="purple", width=2.2)
    c.label(162, 102, "UV photons", color="purple", size=9.8, bold=True, anchor="middle")
    # Translucent gas cloud
    c.circle(254, 134, 46.0, stroke="crimson", fill="red", fill_opacity=0.14, width=2.0, dash="4,3")
    c.label(254, 130, "Excited Thin", color="crimson", size=10.2, bold=True, anchor="middle")
    c.label(254, 145, "Gas Cloud", color="crimson", size=10.2, bold=True, anchor="middle")
    # Sightline against dark sky to observer
    c.vector((304, 134), (476, 134), color="crimson", width=2.4)
    c.label(390, 122, "Spontaneous discrete lines", color="crimson", size=10.2, bold=True, anchor="middle")
    c.label(390, 152, "(no background star behind)", color="muted", size=9.6, anchor="middle")
    c.point(488, 134, label="Observer", color="black", r=5.0, offset=(0, 22), avoid_collisions=False, label_size=10.4)
    # Dark continuum spectrum with bright emission lines
    sx0, sy0, sw, sh = 556.0, 96.0, 314.0, 56.0
    draw_box(c, sx0, sy0, sw, sh, stroke="black", fill="black", fill_opacity=0.92, width=1.6)
    for frac, col, lbl in [(0.20, "purple", "Hγ"), (0.36, "sky", "Hβ"), (0.50, "teal", "[O III]"), (0.78, "crimson", "Hα")]:
        lx = sx0 + frac * sw
        c.segment((lx, sy0 + 2), (lx, sy0 + sh - 2), color=col, width=3.2)
        c.label(lx, sy0 - 8, lbl, color=col, size=9.8, bold=True, anchor="middle")
    c.label(sx0 + sw / 2, sy0 + sh + 18, "Dark continuum + bright emission lines", color="crimson", size=10.4, bold=True, anchor="middle")

    # Bottom Panel: Case 2 — Absorption-Line Nebula
    draw_box(c, 26, 218, 868, 178, stroke="blue", fill="card_fill", fill_opacity=0.80)
    c.label(44, 242, "Case 2: Absorption-Line Nebula — Cooler Cloud in Front of Bright Continuum Star (I_{ν,0} > B_ν(T_{gas}))", color="blue", size=12.0, bold=True, anchor="start")
    c.body(94, 322, 22.0, kind="sun", label="Continuum Star", label_offset=(0, 38))
    c.vector((122, 322), (202, 322), color="amber", width=2.4)
    c.label(162, 308, "Bright I_{ν,0}", color="amber", size=10.0, bold=True, anchor="middle")
    # Cooler foreground cloud scattering lines into 4pi
    c.circle(254, 322, 44.0, stroke="blue", fill="sky", fill_opacity=0.22, width=2.0, dash="4,3")
    c.label(254, 318, "Cooler Gas", color="blue", size=10.2, bold=True, anchor="middle")
    c.label(254, 333, "Cloud", color="blue", size=10.2, bold=True, anchor="middle")
    # Scattered photons exiting sideways
    for deg in (55, 125, -55, -125):
        rad = math.radians(deg)
        c.vector((254 + 44 * math.cos(rad), 322 - 44 * math.sin(rad)), (254 + 66 * math.cos(rad), 322 - 66 * math.sin(rad)), color="muted", width=1.4)
    c.label(254, 266, "Re-emitted in 4π sr", color="muted", size=9.2, anchor="middle")
    c.vector((302, 322), (476, 322), color="blue", width=2.4)
    c.label(390, 308, "Attenuated beam", color="blue", size=10.2, bold=True, anchor="middle")
    c.label(390, 340, "(resonant λ removed)", color="muted", size=9.6, anchor="middle")
    c.point(488, 322, label="Observer", color="black", r=5.0, offset=(0, 22), avoid_collisions=False, label_size=10.4)
    # Bright continuum spectrum with dark absorption lines
    sy1 = 290.0
    # Warm-to-cool rainbow continuum blocks
    bands = [(0.0, 0.22, "purple"), (0.22, 0.42, "sky"), (0.42, 0.62, "green_fill"), (0.62, 0.80, "gold_fill"), (0.80, 1.0, "red")]
    for f0, f1, col in bands:
        draw_box(c, sx0 + f0 * sw, sy1, (f1 - f0) * sw, sh, stroke="none", fill=col, fill_opacity=0.45, width=0.0)
    draw_box(c, sx0, sy1, sw, sh, stroke="black", fill="none", width=1.6)
    for frac in (0.20, 0.36, 0.56, 0.78):
        lx = sx0 + frac * sw
        c.segment((lx, sy1 + 1), (lx, sy1 + sh - 1), color="black", width=3.4)
    c.label(sx0 + sw / 2, sy1 + sh + 18, "Bright continuum + dark absorption lines", color="blue", size=10.4, bold=True, anchor="middle")

    # Bottom radiative transfer formula banner
    draw_box(c, 26, 410, 868, 46, stroke="teal", fill="teal", fill_opacity=0.10)
    c.label(460, 438, "Radiative Transfer:   I_ν = I_{ν,0} e^{−τ} + B_ν(T_{gas}) (1 − e^{−τ})     [Emission if B_ν > I_{ν,0} ;  Absorption if B_ν < I_{ν,0}]", color="black", size=11.6, bold=True, anchor="middle")
    return c


def nao2016_p5_desc() -> GGBCanvas:
    """Equilateral Lagrange point L4/L5 setup (P5)."""
    c = GGBCanvas(width=900, height=445, theme="ggb_match", title="USAAAO NAO 2016 P5 — Equilateral Triangle L4/L5 Setup")
    p1 = (138.0, 314.0)
    p2 = (438.0, 314.0)
    d = p2[0] - p1[0]  # 300 px
    pL4 = (p1[0] + d / 2.0, p1[1] - d * math.sqrt(3.0) / 2.0)  # (288, 54.2)
    # Center of mass O (example 3:1 mass ratio)
    pO = (p1[0] + 0.25 * d, p1[1])

    c.polygon([p1, p2, pL4], stroke="none", fill="sky", fill_opacity=0.12, layer="fills")
    c.segment(p1, p2, color="black", width=2.2)
    c.segment(p1, pL4, color="blue", width=2.0, dash="5,4")
    c.segment(p2, pL4, color="crimson", width=2.0, dash="5,4")

    c.angle_arc(p1, p2, pL4, r=36.0, label="60^\\circ", color="blue", fill_opacity=0.16)
    c.angle_arc(p2, pL4, p1, r=36.0, label="60^\\circ", color="crimson", fill_opacity=0.16)

    c.body(p1[0], p1[1], 17.0, kind="sun", label="M₁", label_offset=(-28, 26))
    c.body(p2[0], p2[1], 10.5, kind="earth", label="M₂", label_offset=(24, 24))
    c.point(pO[0], pO[1], label="O (CM)", color="black", r=4.2, offset=(0, 22), avoid_collisions=False, label_size=10.6)
    c.point(pL4[0], pL4[1], label="L₄ (test mass m)", color="teal", r=5.6, offset=(0, -18), avoid_collisions=False, label_size=11.4)

    c.label(288, 344, "d", color="black", size=12.4, math=True, anchor="middle")
    c.label(194, 178, "d", color="blue", size=12.4, math=True, anchor="end")
    c.label(384, 178, "d", color="crimson", size=12.4, math=True, anchor="start")

    info_card(
        c, 548.0, 66.0, 330.0, "Restricted 3-Body Setup",
        [
            ("Primary & secondary:", "M_1,\\; M_2\\text{ separated by } d"),
            ("Circular co-rotation:", "\\Omega^2 = G(M_1 + M_2) / d^3"),
            ("Center of mass O:", "M_1 \\vec{r}_1 + M_2 \\vec{r}_2 = 0"),
            ("Prove:", "\\text{Equilateral vertex } L_4\\text{ is an equilibrium}"),
        ],
        row_h=62.0,
        eq_size=11.2,
    )
    return c


def nao2016_p5_sol() -> GGBCanvas:
    """Exact vector proof that a_g(L4) points directly through CM O with magnitude Ω² r (P5)."""
    c = GGBCanvas(width=920, height=465, theme="ggb_match", title="USAAAO NAO 2016 P5 — Exact Vector Proof of Equilateral L4")
    p1 = (128.0, 338.0)
    p2 = (438.0, 338.0)
    d = p2[0] - p1[0]  # 310 px
    pL4 = (p1[0] + d / 2.0, p1[1] - d * math.sqrt(3.0) / 2.0)  # (283, 69.5)
    # Exact 3:1 mass ratio: M1 = 3, M2 = 1 -> O is at 1/4 of d from M1!
    pO = (p1[0] + 0.25 * d, p1[1])  # (205.5, 338)

    # Co-rotation circular orbit of L4 around O
    r_O_L4 = math.hypot(pL4[0] - pO[0], pL4[1] - pO[1])
    c.arc(pO[0], pO[1], r_O_L4, 52, 92, stroke="teal", width=1.6, dash="5,4")

    c.polygon([p1, p2, pL4], stroke="none", fill="sky", fill_opacity=0.10, layer="fills")
    c.segment(p1, p2, color="black", width=2.0)
    c.segment(p1, pL4, color="muted", width=1.5, dash="4,4")
    c.segment(p2, pL4, color="muted", width=1.5, dash="4,4")
    c.dashed(pO, pL4, color="teal", width=2.0, dash="5,3")

    # Exact gravitational acceleration vectors at L4 (proportional to M1=3 and M2=1 along d!)
    u1 = ((p1[0] - pL4[0]) / d, (p1[1] - pL4[1]) / d)
    u2 = ((p2[0] - pL4[0]) / d, (p2[1] - pL4[1]) / d)
    scale_a = 128.0
    v1_end = (pL4[0] + 0.75 * scale_a * u1[0], pL4[1] + 0.75 * scale_a * u1[1])
    v2_end = (pL4[0] + 0.25 * scale_a * u2[0], pL4[1] + 0.25 * scale_a * u2[1])
    vsum_end = (pL4[0] + (0.75 * u1[0] + 0.25 * u2[0]) * scale_a, pL4[1] + (0.75 * u1[1] + 0.25 * u2[1]) * scale_a)

    # Parallelogram dashed lines
    c.dashed(v1_end, vsum_end, color="muted", width=1.3, dash="3,3")
    c.dashed(v2_end, vsum_end, color="muted", width=1.3, dash="3,3")

    c.vector(pL4, v1_end, color="blue", width=2.6, label="\\vec{a}_1", label_offset=(-24, -6))
    c.vector(pL4, v2_end, color="crimson", width=2.4, label="\\vec{a}_2", label_offset=(18, -6))
    c.vector(pL4, vsum_end, color="teal", width=3.2, label="\\vec{a}_g = -\\Omega^2 \\vec{r}", label_offset=(62, 16))

    # Centrifugal force opposing a_g in co-rotating frame
    u_out = ((pL4[0] - pO[0]) / r_O_L4, (pL4[1] - pO[1]) / r_O_L4)
    c.vector(pL4, (pL4[0] + 54 * u_out[0], pL4[1] + 54 * u_out[1]), color="amber", width=2.2, label="+\\Omega^2 \\vec{r}", label_offset=(42, -6))

    c.body(p1[0], p1[1], 16.0, kind="sun", label="M₁", label_offset=(-28, 22))
    c.body(p2[0], p2[1], 9.5, kind="earth", label="M₂", label_offset=(24, 22))
    c.point(pO[0], pO[1], label="O (CM)", color="teal", r=4.8, offset=(0, 22), avoid_collisions=False, label_size=11.0)
    c.point(pL4[0], pL4[1], label="L₄", color="black", r=5.2, offset=(-18, -12), avoid_collisions=False, label_size=11.8)
    c.label(218, 286, "r⃗", color="teal", size=12.4, bold=True, anchor="end")

    c.label(280, 412, "Resultant a_g points strictly through barycenter O for ANY M₁ / M₂", color="black", size=10.8, bold=True, anchor="middle")

    info_card(
        c, 520.0, 42.0, 378.0, "Barycentric Vector Proof",
        [
            ("Equal distances:", "|\\vec{r} - \\vec{r}_1| = |\\vec{r} - \\vec{r}_2| = d"),
            ("Net gravity at L₄:", "\\vec{a}_g = -(G/d^3)[M_1(\\vec{r}-\\vec{r}_1) + M_2(\\vec{r}-\\vec{r}_2)]"),
            ("Use M₁ r⃗₁ + M₂ r⃗₂ = 0:", "\\vec{a}_g = -(G(M_1+M_2)/d^3)\\,\\vec{r}"),
            ("Kepler's 3rd Law:", "\\Omega^2 = G(M_1+M_2)/d^3 ⇒ \\vec{a}_g = -\\Omega^2 \\vec{r}"),
            ("Equilibrium (co-rotating):", "\\vec{a}_g + \\Omega^2 \\vec{r} = 0 \\quad (\\text{Exact for L}_4, \\text{L}_5)"),
        ],
        row_h=62.0,
        eq_size=10.6,
    )
    return c


def nao2016_p6_sol() -> GGBCanvas:
    """Apparent L-band magnitude of the Sun via Planck's Law & Vega calibration (P6)."""
    c = GGBCanvas(width=900, height=465, theme="ggb_match", title="USAAAO NAO 2016 P6 — Solar vs. Vega Planck Curves in V and L Bands")
    p = Plot2D(
        c, rect=(74, 48, 466, 354),
        xlim=(-0.6, 0.8), ylim=(-3.2, 0.5),
        xlabel="log₁₀(λ / μm)",
        ylabel="log₁₀(B_λ / B_λ(V))",
        xticks=[-0.5, -0.25, 0.0, 0.25, 0.5, 0.75],
        yticks=[-3, -2, -1, 0],
        title="Normalized Planck Spectra (Matched at V = 0.55 μm)",
    )
    h, cc, kB = 6.62607e-34, 2.99792e8, 1.38065e-23
    lam_um = np.logspace(-0.58, 0.78, 300)
    lam_m = lam_um * 1e-6

    def planck_norm(T: float) -> np.ndarray:
        def B(lm):
            return (2 * h * cc ** 2 / lm ** 5) / np.expm1(h * cc / (lm * kB * T))
        return B(lam_m) / B(0.55e-6)

    y_sun = np.log10(planck_norm(5778.0))
    y_vega = np.log10(planck_norm(9600.0))

    p.curve(np.log10(lam_um), y_sun, color="amber", width=2.6)
    p.curve(np.log10(lam_um), y_vega, color="blue", width=2.4, dash="5,3")

    logV = math.log10(0.55)
    logL = math.log10(3.50)
    p.vline(logV, color="teal", dash="4,4", width=1.6)
    p.vline(logL, color="crimson", dash="4,4", width=1.6)

    # Mark exact V and L ratios
    sun_L = math.log10(float(planck_norm(5778.0)[np.argmin(np.abs(lam_um - 3.5))]))
    vega_L = math.log10(float(planck_norm(9600.0)[np.argmin(np.abs(lam_um - 3.5))]))
    p.marker(logV, 0.0, label="V (0.55 μm)", color="teal", r=4.8, offset=(48, 16), label_size=10.2)
    p.marker(logL, sun_L, color="amber", r=5.0)
    p.marker(logL, vega_L, color="blue", r=5.0)

    # Vertical bracket showing exact 3.31x (= -1.30 mag) L-band excess of cooler Sun over Vega
    xL, yS = p.pt(logL, sun_L)
    _, yVg = p.pt(logL, vega_L)
    c.segment((xL + 8, yS), (xL + 8, yVg), color="crimson", width=2.6)
    c.label(xL - 12, (yS + yVg) / 2 + 12, "3.31× (−1.30 mag)", color="crimson", size=10.0, bold=True, anchor="end")

    c.label(*p.pt(-0.42, 0.25), "Vega (9600 K)", color="blue", size=10.4, bold=True, anchor="start")
    c.label(*p.pt(0.06, -0.55), "Sun (5778 K)", color="amber", size=10.4, bold=True, anchor="start")

    info_card(
        c, 558.0, 56.0, 322.0, "Vega-Calibrated L-Band",
        [
            ("Solar B_λ at V & L:", "B_V = 2.59\\times 10^{13},\\; B_L = 2.19\\times 10^{11}"),
            ("Vega zero point (9600 K):", "m_V(\\text{Vega}) = m_L(\\text{Vega}) = 0"),
            ("Relative L/V ratio:", "(B_L/B_V)_\\odot / (B_L/B_V)_{Vega} = 3.309"),
            ("Color & L magnitude:", "m_L - m_V = -1.30 ⇒ m_L(\\odot) = -28.0"),
        ],
        row_h=64.0,
        eq_size=10.8,
    )
    return c


def nao2016_p7_sol() -> GGBCanvas:
    """Individual apparent magnitudes of Alpha Centauri A and B (P7)."""
    c = GGBCanvas(width=900, height=455, theme="ggb_match", title="USAAAO NAO 2016 P7 — Alpha Centauri A & B Flux Partition & Magnitudes")

    # Top-left: Proportional stellar disks (R_A = 1.227 R_sun vs R_B = 0.865 R_sun)
    draw_box(c, 28, 28, 496, 178, stroke="card_stroke", fill="card_fill", fill_opacity=0.80)
    c.label(276, 52, "Proportional Stellar Radii & Stefan–Boltzmann Flux Ratio", color="black", size=12.0, bold=True, anchor="middle")
    sc_r = 38.0
    c.body(152, 126, 1.227 * sc_r, kind="sun", label="")
    c.label(152, 118, "α Cen A", color="black", size=11.0, bold=True, anchor="middle")
    c.label(152, 139, "1.227 R_☉", color="black", size=9.6, anchor="middle")
    c.label(152, 190, "T_A = 5790 K   (74.7% flux)", color="amber", size=10.4, bold=True, anchor="middle")

    c.circle(384, 126, 0.865 * sc_r, stroke="crimson", fill="gold_fill", fill_opacity=0.55, width=2.2)
    c.label(384, 118, "α Cen B", color="black", size=10.6, bold=True, anchor="middle")
    c.label(384, 138, "0.865 R_☉", color="black", size=9.4, anchor="middle")
    c.label(384, 190, "T_B = 5260 K   (25.3% flux)", color="crimson", size=10.4, bold=True, anchor="middle")

    c.label(276, 122, "L_A / L_B = 2.954", color="blue", size=11.4, bold=True, anchor="middle")

    # Bottom-left: Stacked flux bar + Pogson magnitude ruler
    draw_box(c, 28, 224, 496, 202, stroke="card_stroke", fill="card_fill", fill_opacity=0.80)
    c.label(276, 248, "Total Flux Partition (F_{tot} = F_A + F_B) & Pogson Magnitudes", color="black", size=11.6, bold=True, anchor="middle")
    bx0, by0, bw, bh = 64.0, 268.0, 424.0, 38.0
    frac_A = 2.9541 / 3.9541  # 0.7471
    draw_box(c, bx0, by0, bw * frac_A, bh, stroke="amber", fill="gold_fill", fill_opacity=0.55, width=1.8)
    draw_box(c, bx0 + bw * frac_A, by0, bw * (1 - frac_A), bh, stroke="crimson", fill="red", fill_opacity=0.25, width=1.8)
    c.label(bx0 + bw * frac_A / 2, by0 + 24, "F_A = 74.7% F_{tot}", color="black", size=10.8, bold=True, anchor="middle")
    c.label(bx0 + bw * (frac_A + (1 - frac_A) / 2), by0 + 24, "F_B = 25.3%", color="crimson", size=10.2, bold=True, anchor="middle")

    # Magnitude ruler (brighter on left: -0.5 to +1.5)
    ry = 368.0
    c.segment((72, ry), (484, ry), color="black", width=2.0)
    def mx(m_val: float) -> float:
        return 72.0 + (m_val - (-0.5)) / 2.0 * (484.0 - 72.0)
    for m_val, lbl, col, dy in [(-0.27, "m_{tot} = −0.27", "blue", -18), (0.047, "m_A = +0.05", "amber", 24), (1.223, "m_B = +1.22", "crimson", -18)]:
        px = mx(m_val)
        c.point(px, ry, color=col, r=5.4, avoid_collisions=False)
        c.label(px, ry + dy, lbl, color=col, size=10.8, bold=True, anchor="middle")
    c.label(276, 412, "← Brighter (smaller m)        Fainter (larger m) →", color="muted", size=9.8, anchor="middle")

    info_card(
        c, 548.0, 50.0, 332.0, "Alpha Centauri A & B",
        [
            ("Luminosity/flux ratio:", "F_A / F_B = (R_A/R_B)^2 (T_A/T_B)^4 = 2.954"),
            ("Total unresolved flux:", "F_{tot} / F_A = 1 + 1/2.954 = 1.3385"),
            ("Component A magnitude:", "m_A = -0.27 + 2.5\\log_{10}(1.3385) = +0.05"),
            ("Component B magnitude:", "m_B = m_A + 2.5\\log_{10}(2.954) = +1.22"),
        ],
        row_h=66.0,
        eq_size=11.0,
    )
    return c


def nao2016_p8_sol() -> GGBCanvas:
    """Relativistic time dilation of cosmic-ray muons across 20 km atmosphere (P8)."""
    c = GGBCanvas(width=900, height=465, theme="ggb_match", title="USAAAO NAO 2016 P8 — Relativistic vs. Classical Muon Survival")
    p = Plot2D(
        c, rect=(78, 48, 462, 354),
        xlim=(0.0, 21.0), ylim=(-14.5, 0.5),
        xlabel="Atmospheric Descent Distance h (km)",
        ylabel="log₁₀(Φ(h) / Φ₀)   [Survival Fraction]",
        xticks=[0, 5, 10, 15, 20],
        yticks=[-14, -12, -10, -8, -6, -4, -2, 0],
        title="Cosmic-Ray Muons (v = 0.998 c, γ = 15.82)",
    )
    h_km = np.linspace(0.0, 20.0, 200)
    cc = 2.99792e8
    v = 0.998 * cc
    gamma = 1.0 / math.sqrt(1.0 - 0.998 ** 2)
    tau0 = 2.2e-6
    t_lab = (h_km * 1e3) / v
    log10_rel = -(t_lab / (gamma * tau0)) / math.log(10.0)
    log10_cls = -(t_lab / tau0) / math.log(10.0)

    p.curve(h_km, log10_rel, color="blue", width=2.8)
    p.curve(h_km, log10_cls, color="crimson", width=2.2, dash="5,4")

    p.marker(20.0, float(log10_rel[-1]), label="Relativistic: 14.7%", color="blue", r=5.4, offset=(-82, -16), label_size=10.6)
    p.marker(20.0, float(log10_cls[-1]), label="Classical: 6.3×10⁻¹⁴", color="crimson", r=5.0, offset=(-86, -16), label_size=10.2)

    c.label(*p.pt(10.0, -2.0), "With time dilation (τ_{lab} = γ τ₀ = 34.8 μs)", color="blue", size=10.0, bold=True, anchor="middle")
    c.label(*p.pt(10.5, -9.2), "No SR (τ₀ = 2.2 μs)", color="crimson", size=10.0, bold=True, anchor="middle")

    info_card(
        c, 558.0, 52.0, 322.0, "Muon Time Dilation",
        [
            ("Lorentz factor (0.998 c):", "\\gamma = (1 - 0.998^2)^{-1/2} = 15.82"),
            ("Lab vs. proper time (20 km):", "t_{lab} = 66.85\\,\\mu\\text{s},\\; t_{prop} = 4.226\\,\\mu\\text{s}"),
            ("Survival fraction:", "\\Phi / \\Phi_0 = e^{-4.226 / 2.2} = 0.1465"),
            ("Initial flux at 20 km:", "\\Phi_0 = 10,000 / 0.1465 = 6.83 \\times 10^4"),
            ("Units:", "\\text{muons m}^{-2}\\text{ min}^{-1}"),
        ],
        row_h=58.0,
        eq_size=11.0,
    )
    return c


def nao2016_p9_sol() -> GGBCanvas:
    """UBV photometry, interstellar reddening vector (slope 0.72) & distance 39.5 pc (P9)."""
    c = GGBCanvas(width=900, height=465, theme="ggb_match", title="USAAAO NAO 2016 P9 — UBV Interstellar Reddening & Extinction")
    p = Plot2D(
        c, rect=(78, 48, 462, 354),
        xlim=(-0.3, 1.3), ylim=(2.1, -0.3),
        xlabel="(B − V) Color Index (mag)",
        ylabel="(U − B) Color Index (mag)   [Bluer ↑]",
        xticks=[-0.2, 0.0, 0.2, 0.4, 0.6, 0.8, 1.0, 1.2],
        yticks=[2.0, 1.5, 1.0, 0.5, 0.0],
        title="UBV Color–Color Reddening Vector (Slope 0.72)",
    )
    # Observed (B-V)=0.76, (U-B)=1.79; intrinsic (U-B)_0=1.222, E(U-B)=0.568, E(B-V)=0.789 -> (B-V)_0 = -0.029
    bv0, ub0 = 0.76 - 0.568 / 0.72, 1.222
    bv_obs, ub_obs = 0.76, 1.79

    # Horizontal & vertical components E(B-V) and E(U-B)
    p0 = p.pt(bv0, ub0)
    p1 = p.pt(bv_obs, ub_obs)
    p_corner = p.pt(bv_obs, ub0)
    c.dashed(p0, p_corner, color="teal", width=1.8, dash="4,3")
    c.dashed(p_corner, p1, color="amber", width=1.8, dash="4,3")
    c.right_angle(p_corner, p0, p1, size=11.0, color="muted")
    c.vector(p0, p1, color="crimson", width=2.8)

    p.marker(bv0, ub0, label="Intrinsic ((U−B)₀ = 1.222)", color="blue", r=5.4, offset=(86, -34), label_size=10.2)
    p.marker(bv_obs, ub_obs, label="Observed (0.76, 1.79)", color="crimson", r=5.6, offset=(-66, 18), label_size=10.4)

    c.label((p0[0] + p_corner[0]) / 2 + 12, p0[1] - 8, "E(B − V) = 0.789", color="teal", size=10.4, bold=True, anchor="middle")
    c.label(p_corner[0] + 10, (p_corner[1] + p1[1]) / 2 + 4, "E(U − B) = 0.568", color="amber", size=10.2, bold=True, anchor="start")
    c.label((p0[0] + p1[0]) / 2 - 42, (p0[1] + p1[1]) / 2 + 22, "Slope = 0.72", color="crimson", size=10.6, bold=True, anchor="end")

    # Reference unreddened dwarf locus snippet for context
    ms_bv = np.array([-0.25, -0.10, 0.00, 0.20, 0.45, 0.65, 0.90, 1.20])
    ms_ub = np.array([-0.90, -0.35, 0.00, 0.08, 0.00, 0.16, 0.62, 1.12])
    mask = ms_ub >= -0.3
    p.curve(ms_bv[mask], ms_ub[mask], color="muted", width=1.8, dash="6,4")
    c.label(*p.pt(0.45, -0.12), "Typical MS locus", color="muted", size=9.8, anchor="middle")

    info_card(
        c, 558.0, 44.0, 322.0, "Extinction & Distance",
        [
            ("Absolute V magnitude:", "M_V = M_{bol} - \\text{BC} = 7.31 - (-1.02) = 8.33"),
            ("Color excess E(U − B):", "E(U-B) = 1.79 - 1.222 = 0.568\\text{ mag}"),
            ("Reddening E(B − V):", "E(B-V) = 0.568 / 0.72 = 0.789\\text{ mag}"),
            ("Visual extinction A_V:", "A_V = 3.1\\,E(B-V) = 2.446\\text{ mag}"),
            ("Distance modulus:", "m_V - M_V - A_V = 2.984 ⇒ d = 39.5\\text{ pc}"),
        ],
        row_h=60.0,
        eq_size=10.7,
    )
    return c


def nao2016_p10_desc() -> GGBCanvas:
    """Eclipsing binary contact positions setup (P10)."""
    c = GGBCanvas(width=900, height=430, theme="ggb_match", title="USAAAO NAO 2016 P10 — Eclipsing Binary Four-Contact Setup")
    cx, cy = 278.0, 214.0
    RL, RS = 96.0, 30.0

    c.circle(cx, cy, RL, stroke="amber", fill="gold_fill", fill_opacity=0.35, width=2.4)
    c.dashed((66, cy), (492, cy), color="muted", width=1.4, dash="4,4")
    c.label(cx, cy - RL - 14, "Larger Star (Radius R_L)", color="amber", size=11.6, bold=True, anchor="middle")

    # Four contact positions of smaller star
    contacts = [
        (cx - RL - RS, "t₁", "crimson"),
        (cx - RL + RS, "t₂", "blue"),
        (cx + RL - RS, "t₃", "blue"),
        (cx + RL + RS, "t₄", "crimson"),
    ]
    for xk, lbl, col in contacts:
        c.circle(xk, cy, RS, stroke=col, fill="sky" if col == "blue" else "none", fill_opacity=0.22, width=1.9, dash="4,3" if col == "crimson" else None)
        c.point(xk, cy, color=col, r=3.4, avoid_collisions=False)
        c.label(xk, cy + RS + 20, lbl, color=col, size=11.8, bold=True, anchor="middle")

    c.vector((102, cy - 62), (176, cy - 62), color="teal", width=2.2)
    c.label(139, cy - 72, "Relative speed v", color="teal", size=10.4, bold=True, anchor="middle")
    c.label(cx, 354, "Edge-on circular transit (i = 90°):  t₁ → t₂ ingress,  t₂ → t₃ flat minimum,  t₃ → t₄ egress", color="black", size=10.6, anchor="middle")

    info_card(
        c, 558.0, 62.0, 322.0, "Observed Eclipse Durations",
        [
            ("Total eclipse (t₁ → t₄):", "T_{tot} = 1\\text{ h } 19.2\\text{ min} = 79.2\\text{ min}"),
            ("Flat minimum (t₂ → t₃):", "T_{min} = 44.16\\text{ min}"),
            ("Geometry assumption:", "\\text{Central edge-on } (i = 90^\\circ)"),
            ("Find:", "\\text{Stellar radius ratio } R_L / R_S"),
        ],
        row_h=64.0,
        eq_size=11.2,
    )
    return c


def nao2016_p10_sol() -> GGBCanvas:
    """Eclipsing binary contact durations & exact R_L/R_S = 3.52 light curve (P10)."""
    c = GGBCanvas(width=900, height=480, theme="ggb_match", title="USAAAO NAO 2016 P10 — Exact Contact Geometry & R_L/R_S = 3.52")

    # Top-left: Exact 3.52:1 disk contact span diagram
    draw_box(c, 28, 24, 504, 158, stroke="card_stroke", fill="card_fill", fill_opacity=0.80)
    cx, cy = 280.0, 106.0
    RS = 22.0
    RL = 3.52 * RS  # 77.44 px — exact 3.52:1 ratio!
    c.circle(cx, cy, RL * 0.72, stroke="amber", fill="gold_fill", fill_opacity=0.35, width=2.2)
    rL_p = RL * 0.72
    rS_p = RS * 0.72
    for xk, col in [(cx - rL_p - rS_p, "crimson"), (cx - rL_p + rS_p, "blue"), (cx + rL_p - rS_p, "blue"), (cx + rL_p + rS_p, "crimson")]:
        c.circle(xk, cy, rS_p, stroke=col, fill="sky" if col == "blue" else "none", fill_opacity=0.28, width=1.8, dash="3,3" if col == "crimson" else None)
    # Distance brackets
    c.segment((cx - rL_p - rS_p, 42), (cx + rL_p + rS_p, 42), color="crimson", width=1.8)
    c.label(cx, 37, "2(R_L + R_S) = v T_{tot}", color="crimson", size=10.2, bold=True, anchor="middle")
    c.segment((cx - rL_p + rS_p, 168), (cx + rL_p - rS_p, 168), color="blue", width=1.8)
    c.label(cx, 162, "2(R_L − R_S) = v T_{min}", color="blue", size=10.2, bold=True, anchor="middle")

    # Bottom-left: Exact trapezoidal eclipse light curve
    p = Plot2D(
        c, rect=(74, 214, 458, 206),
        xlim=(-55.0, 55.0), ylim=(0.88, 1.02),
        xlabel="Time from Mid-Eclipse (minutes)",
        ylabel="Normalized Flux",
        xticks=[-40, -20, 0, 20, 40],
        yticks=[0.90, 0.95, 1.00],
        title="Trapezoidal Eclipse Light Curve (T_{tot} = 79.2 m, T_{min} = 44.16 m)",
    )
    t1, t2, t3, t4 = -39.6, -22.08, 22.08, 39.6
    depth = (1.0 / 3.52) ** 2  # 0.0807
    p.curve(np.array([-55, t1, t2, t3, t4, 55]), np.array([1.0, 1.0, 1.0 - depth, 1.0 - depth, 1.0, 1.0]), color="blue", width=2.6)
    for tc, lbl, off in [(t1, "t₁", (-14, -10)), (t2, "t₂", (-14, 14)), (t3, "t₃", (14, 14)), (t4, "t₄", (14, -10))]:
        p.marker(tc, 1.0 if lbl in ("t₁", "t₄") else 1.0 - depth, label=lbl, color="crimson", r=4.2, offset=off, label_size=10.2)
    x2, y_fl = p.pt(t2, 1.0 - depth - 0.018)
    x3, _ = p.pt(t3, 1.0 - depth - 0.018)
    c.segment((x2, y_fl), (x3, y_fl), color="teal", width=1.8)
    c.label((x2 + x3) / 2, y_fl - 6, "T_{min} = 44.16 min", color="teal", size=10.0, bold=True, anchor="middle")

    info_card(
        c, 554.0, 56.0, 326.0, "Radius Ratio Derivation",
        [
            ("First to fourth contact:", "T_{tot} = 2(R_L + R_S)/v = 79.2\\text{ min}"),
            ("Second to third contact:", "T_{min} = 2(R_L - R_S)/v = 44.16\\text{ min}"),
            ("Eliminate orbital speed v:", "R_L / R_S = (T_{tot} + T_{min}) / (T_{tot} - T_{min})"),
            ("Exact radius ratio:", "R_L / R_S = 123.36 / 35.04 = 3.52"),
        ],
        row_h=64.0,
        eq_size=11.1,
    )
    return c


def nao2016_p11_sol() -> GGBCanvas:
    """Non-eclipsed apparent magnitude of totally eclipsing binary (m_p=14.2, m_s=13.7 → 13.17) (P11)."""
    c = GGBCanvas(width=900, height=465, theme="ggb_match", title="USAAAO NAO 2016 P11 — Totally Eclipsing Binary Light Curve")
    p = Plot2D(
        c, rect=(78, 48, 462, 354),
        xlim=(0.0, 1.0), ylim=(14.45, 12.85),
        xlabel="Orbital Phase φ",
        ylabel="Apparent Magnitude m   [Brighter ↑]",
        xticks=[0.0, 0.25, 0.5, 0.75, 1.0],
        yticks=[14.4, 14.0, 13.6, 13.2, 13.0],
        title="Double-Eclipse Magnitude Curve (m_{tot} = 13.17)",
    )
    m_tot, m_s, m_p = 13.169, 13.70, 14.20
    # Smooth realistic total-eclipse curve in magnitude space
    ph = np.linspace(0.0, 1.0, 400)
    m_arr = np.full_like(ph, m_tot)
    for center, depth_m in [(0.25, m_p - m_tot), (0.75, m_s - m_tot)]:
        d = np.abs(ph - center)
        in_flat = d <= 0.035
        in_slope = (d > 0.035) & (d <= 0.085)
        m_arr[in_flat] = m_tot + depth_m
        m_arr[in_slope] = m_tot + depth_m * 0.5 * (1.0 + np.cos(math.pi * (d[in_slope] - 0.035) / 0.05))

    p.hline(m_tot, color="teal", dash="5,4", width=1.6)
    p.curve(ph, m_arr, color="blue", width=2.6)

    p.marker(0.08, m_tot, label="Baseline m_{tot} = 13.17 (F₁+F₂)", color="teal", r=4.6, offset=(112, -16), label_size=10.2)
    p.marker(0.25, m_p, label="Primary m_p = 14.2 (F₂ only)", color="crimson", r=5.4, offset=(68, 16), label_size=10.4)
    p.marker(0.75, m_s, label="Secondary m_s = 13.7 (F₁ only)", color="amber", r=5.4, offset=(-52, 18), label_size=10.4)

    info_card(
        c, 558.0, 56.0, 322.0, "Total-Eclipse Flux Sum",
        [
            ("Primary (Star 1 hidden):", "F_2 = F_0\\,10^{-0.4(14.2)}"),
            ("Secondary (Star 2 hidden):", "F_1 = F_0\\,10^{-0.4(13.7)}"),
            ("Outside eclipse (F₁ + F₂):", "m_{tot} = m_s - 2.5\\log_{10}(1 + 10^{-0.4(0.5)})"),
            ("Non-eclipsed magnitude:", "m_{tot} = 13.7 - 0.531 = 13.17"),
        ],
        row_h=64.0,
        eq_size=11.0,
    )
    return c


def nao2016_p12_sol() -> GGBCanvas:
    """Exoplanet radius & error propagation from 0.37% transit dip (P12)."""
    c = GGBCanvas(width=900, height=480, theme="ggb_match", title="USAAAO NAO 2016 P12 — 0.37% Transit Depth & Error Propagation")
    p = Plot2D(
        c, rect=(78, 46, 456, 224),
        xlim=(-2.5, 2.5), ylim=(0.9945, 1.0015),
        xlabel="Transit Time (hours)",
        ylabel="Relative Flux F / F₀",
        xticks=[-2, -1, 0, 1, 2],
        yticks=[0.995, 0.997, 0.999, 1.000],
        title="Transit Light Curve (δ = 0.37% = 3700 ppm)",
    )
    t = np.linspace(-2.5, 2.5, 400)
    d = np.abs(t)
    flux = np.ones_like(t)
    flux[d <= 0.9] = 0.9963
    tr = (d > 0.9) & (d <= 1.25)
    flux[tr] = 1.0 - 0.0037 * 0.5 * (1.0 + np.cos(math.pi * (d[tr] - 0.9) / 0.35))
    p.hline(1.0, color="muted", dash="4,4", width=1.2)
    p.hline(0.9963, color="crimson", dash="4,4", width=1.3)
    p.curve(t, flux, color="blue", width=2.6)
    p.marker(0.0, 0.9963, label="δ = (R_p / R_*)² = 0.0037", color="crimson", r=4.8, offset=(0, 18), label_size=10.4)

    # Bottom-left: Linear uncertainty propagation interval bar
    draw_box(c, 78, 326, 456, 122, stroke="card_stroke", fill="card_fill", fill_opacity=0.88)
    c.label(306, 350, "Error Propagation (δ exact ⇒ σ_{Rp} / R_p = σ_{R*} / R_* = 10.1%)", color="black", size=11.0, bold=True, anchor="middle")
    # Number line for R_p in R_sun: 0.044 to 0.066
    x0, x1, y_bar = 114.0, 498.0, 396.0
    def rx(v: float) -> float:
        return x0 + (v - 0.044) / (0.066 - 0.044) * (x1 - x0)
    c.segment((x0, y_bar), (x1, y_bar), color="muted", width=1.6)
    x_lo, x_mid, x_hi = rx(0.05456 - 0.00554), rx(0.05456), rx(0.05456 + 0.00554)
    c.segment((x_lo, y_bar), (x_hi, y_bar), color="teal", width=5.0)
    c.segment((x_lo, y_bar - 10), (x_lo, y_bar + 10), color="teal", width=2.2)
    c.segment((x_hi, y_bar - 10), (x_hi, y_bar + 10), color="teal", width=2.2)
    c.point(x_mid, y_bar, label="0.0546 R_☉", color="crimson", r=5.4, offset=(0, -16), avoid_collisions=False, label_size=10.6)
    c.label(x_lo, y_bar + 24, "0.0490", color="teal", size=9.8, anchor="middle")
    c.label(x_hi, y_bar + 24, "0.0601", color="teal", size=9.8, anchor="middle")
    c.label(x_mid, y_bar + 34, "± 0.0055 R_☉  (~0.53 R_J)", color="black", size=10.2, bold=True, anchor="middle")

    info_card(
        c, 554.0, 56.0, 326.0, "Transit Radius & Error",
        [
            ("Host star radius:", "R_* = 0.897 \\pm 0.091\\,R_\\odot"),
            ("Radius ratio √δ:", "R_p / R_* = \\sqrt{0.0037} = 0.06083"),
            ("Planet radius:", "R_p = 0.897 \\times 0.06083 = 0.0546\\,R_\\odot"),
            ("Propagated uncertainty:", "\\sigma_{Rp} = 0.091 \\times 0.06083 = 0.0055\\,R_\\odot"),
            ("Final answer:", "R_p = 0.0546 \\pm 0.0055\\,R_\\odot"),
        ],
        row_h=60.0,
        eq_size=11.0,
    )
    return c


def nao2016_p13_desc() -> GGBCanvas:
    """Positional astronomy from Jakarta (φ = 6.17° S) celestial sphere setup (Long P1)."""
    c = GGBCanvas(width=900, height=460, theme="ggb_match", title="USAAAO NAO 2016 Long P1 — Celestial Sphere for Jakarta (6.17° S)")
    sp = Sphere3D(c, cx=268.0, cy=236.0, radius=178.0, az_deg=28.0, el_deg=18.0)
    sp.draw_outline()

    phi = math.radians(-6.17)  # 6.17° S
    sp.draw_great_circle((0, 0, 1), color="black", front_width=2.0)  # Horizon
    sp.point_3d((1, 0, 0), label="S", color="black", offset=(14, 12))
    sp.point_3d((-1, 0, 0), label="N", color="black", offset=(-14, -8))
    sp.point_3d((0, 1, 0), label="E", color="black", offset=(14, 4))
    sp.point_3d((0, -1, 0), label="W", color="black", offset=(-16, 4))
    sp.point_3d((0, 0, 1), label="Z (Jakarta)", color="black", offset=(0, -14))

    # SCP is at altitude |phi| = 6.17° above South (+x)!
    scp = (math.cos(abs(phi)), 0.0, math.sin(abs(phi)))
    ncp = (-math.cos(abs(phi)), 0.0, -math.sin(abs(phi)))
    sp.point_3d(scp, label="SCP (6.2°)", color="blue", offset=(46, -6))
    sp.point_3d(ncp, label="NCP", color="muted", offset=(-26, 12))
    sp.draw_great_circle(scp, color="teal", front_width=1.8)  # Celestial Equator (almost vertical!)
    c.label(334, 90, "Cel. Equator", color="teal", size=10.6, bold=True, anchor="start")

    # Show meridian & sample star declinations neutrally
    sp.draw_great_circle((0, 1, 0), color="muted", front_width=1.2)
    c.label(268, 434, "Nearly equatorial observer (6.17° S): almost the entire sky rises and sets!", color="black", size=10.6, bold=True, anchor="middle")

    info_card(
        c, 548.0, 48.0, 332.0, "Jakarta Observer & Catalog",
        [
            ("Jakarta coordinates:", "\\phi = 6.17^\\circ\\text{ S},\\quad \\lambda = 106.82^\\circ\\text{ E}"),
            ("Aldebaran:", "4^h 36^m,\\; +16^\\circ 31'"),
            ("Miaplacidus:", "9^h 13^m,\\; -69^\\circ 42'"),
            ("Deneb / Regulus:", "20^h 41^m (+45^\\circ) / 10^h 08^m (+12^\\circ)"),
            ("Hadar:", "14^h 04^m,\\; -60^\\circ 24'"),
        ],
        row_h=60.0,
        eq_size=11.0,
    )
    return c


def nao2016_p13_sol() -> GGBCanvas:
    """Positional astronomy from Jakarta exact solution sphere (Parts a–g) (Long P1)."""
    c = GGBCanvas(width=920, height=480, theme="ggb_match", title="USAAAO NAO 2016 Long P1 — Jakarta Celestial Geometry (Parts a–g)")
    sp = Sphere3D(c, cx=256.0, cy=242.0, radius=178.0, az_deg=28.0, el_deg=18.0)
    sp.draw_outline()

    phi = math.radians(-6.17)
    sp.draw_great_circle((0, 0, 1), color="black", front_width=2.0)  # Horizon
    sp.point_3d((1, 0, 0), label="S", color="black", offset=(14, 12))
    sp.point_3d((-1, 0, 0), label="N", color="black", offset=(-14, -8))
    sp.point_3d((0, 1, 0), label="E", color="black", offset=(14, 4))
    sp.point_3d((0, -1, 0), label="W", color="black", offset=(-16, 4))
    sp.point_3d((0, 0, 1), label="Z", color="black", offset=(0, -14))

    # Exact transformation from (dec, H) at Jakarta latitude phi = -6.17° to local (S=+x, E=+y, Z=+z)
    # sin h = sin phi sin dec + cos phi cos dec cos H
    # East component (+y) = -cos dec sin H
    # South component (+x) = cos phi sin dec ... Wait: let's build exact orthonormal equatorial basis in local frame!
    # NCP is at (-cos phi, 0, sin phi) -> since phi < 0, NCP has z < 0 (below N horizon) and SCP = -NCP is above S!
    e_ncp = np.array([-math.cos(phi), 0.0, math.sin(phi)])
    e_mer = np.array([math.sin(phi), 0.0, math.cos(phi)])  # upper meridian on Cel Eq (H = 0, dec = 0)
    # Check: dot(e_ncp, e_mer) = 0; at phi = -6.17°, e_mer = (-0.107, 0, 0.994) [slightly N of Z!] — exact!
    e_east = np.array([0.0, 1.0, 0.0])

    def star_xyz(dec_deg: float, H_deg: float) -> np.ndarray:
        d, H = math.radians(dec_deg), math.radians(H_deg)
        return math.sin(d) * e_ncp + math.cos(d) * (math.cos(H) * e_mer - math.sin(H) * e_east)

    sp.draw_great_circle(e_ncp, color="teal", front_width=1.5)
    sp.point_3d(-e_ncp, label="SCP", color="blue", offset=(26, 4))

    # (e) Aldebaran (dec = +16.517°) diurnal arc above horizon (H in [-88.16°, +88.16°])
    H0_ald = 88.163
    hs_ald = np.linspace(-H0_ald, H0_ald, 80)
    sp.draw_curve_3d(np.array([star_xyz(16.517, h) for h in hs_ald]), color="amber", front_width=2.6, back_width=1.6)
    v_ald_rise = star_xyz(16.517, -H0_ald)
    sp.point_3d(v_ald_rise, label="Aldebaran (Rise)", color="amber", offset=(-16, 26))

    # (c) Miaplacidus (dec = -69.70°) at upper culmination (H = 0 -> h = 26.47° due South!)
    v_mia_culm = star_xyz(-69.70, 0.0)
    sp.point_3d(v_mia_culm, label="Miaplacidus (h=26.5°)", color="crimson", offset=(62, -16))
    sp.draw_geodesic_arc((1, 0, 0), v_mia_culm, color="crimson", front_width=2.6)

    # (g) Miaplacidus when Aldebaran rises (H_M = 202.587° -> h = -12.57° below horizon!)
    v_mia_g = star_xyz(-69.70, 202.587)
    sp.point_3d(v_mia_g, label="Mia (g: −12.6°)", color="purple", offset=(46, 16))

    # (f) Regulus–Hadar separation arc θ = 86.37° (shown at LST = 12h so both sit nicely on front hemisphere)
    v_reg = star_xyz(12.30, 180.0 - 152.0)  # H = +28°
    v_had = star_xyz(-60.40, 180.0 - 211.0)  # H = -31°
    sp.draw_geodesic_arc(v_reg, v_had, color="blue", front_width=2.6)
    sp.point_3d(v_reg, label="Regulus", color="blue", offset=(-34, -10))
    sp.point_3d(v_had, label="Hadar", color="blue", offset=(28, -10))

    c.label(256, 446, "Blue arc: Regulus–Hadar θ = 86.4°   |   Gold arc: Aldebaran 11h 45m up", color="black", size=10.2, bold=True, anchor="middle")

    info_card(
        c, 520.0, 24.0, 382.0, "Jakarta Solution Summary",
        [
            ("(a) Deneb → Miaplacidus:", "12^h 32^m\\text{ sidereal } (12^h 30^m\\text{ solar})"),
            ("(b) Never visible (> +83.8°):", "\\text{None — all 5 stars rise!}"),
            ("(c) Miaplacidus culmination:", "h = 26.47^\\circ,\\quad A = 180^\\circ\\text{ (South)}"),
            ("(d) Aldebaran at zenith:", "16^\\circ 31'\\text{ N},\\quad 37.57^\\circ\\text{ E (Red Sea)}"),
            ("(e) Aldebaran up / (f) θ:", "11^h 45^m\\text{ sid} \\; (11^h 43^m\\text{ sol}),\\; \\theta = 86.37^\\circ"),
            ("(g) Mia alt at Ald. rise:", "h_M = -12.57^\\circ\\text{ (below horizon)}"),
        ],
        row_h=64.0,
        eq_size=10.6,
    )
    return c


def nao2016_p14_sol() -> GGBCanvas:
    """CMB energy density, matter–radiation equality z_{eq} & cosmic thermal history (Long P2)."""
    c = GGBCanvas(width=920, height=480, theme="ggb_match", title="USAAAO NAO 2016 Long P2 — Cosmic Density Crossover & Thermal History")
    p = Plot2D(
        c, rect=(78, 48, 446, 368),
        xlim=(0.0, 7.0), ylim=(-5.0, 24.0),
        xlabel="log₁₀(1 + z)   [Earlier Universe →]",
        ylabel="log₁₀(ρ / ρ_{crit,0})",
        xticks=[0, 1, 2, 3, 4, 5, 6, 7],
        yticks=[-4, 0, 4, 8, 12, 16, 20, 24],
        title="Matter ρ_m ∝ (1+z)³  vs.  Radiation ρ_r ∝ (1+z)⁴",
    )
    lz = np.linspace(0.0, 7.0, 300)
    Om_m = 0.3
    Om_cmb = 5.077e-5
    log_rm = math.log10(Om_m) + 3.0 * lz
    log_rr = math.log10(Om_cmb) + 4.0 * lz

    p.curve(lz, log_rm, color="blue", width=2.6)
    p.curve(lz, log_rr, color="crimson", width=2.6)

    # Mark z_{eq} (photons only: 5909), z_dec (1101), and Solar core T_c = 1.5e7 K (1+z = 5.495e6)
    lz_eq = math.log10(Om_m / Om_cmb)  # 3.7715
    y_eq = math.log10(Om_m) + 3.0 * lz_eq  # 10.79
    lz_dec = math.log10(1101.0)  # 3.0418
    y_dec = math.log10(Om_m) + 3.0 * lz_dec
    lz_tc = math.log10(1.5e7 / 2.73)  # 6.740
    y_tc = math.log10(Om_cmb) + 4.0 * lz_tc

    p.vline(lz_eq, color="teal", dash="4,4", width=1.6)
    p.marker(lz_eq, y_eq, label="z_{eq} = 5910 (31 kyr)", color="teal", r=5.6, offset=(-74, -18), label_size=10.2)
    p.marker(lz_dec, y_dec, label="Decoupling (380 kyr)", color="blue", r=4.8, offset=(-72, 18), label_size=9.8)
    p.marker(lz_tc, y_tc, label="T_c = 1.5×10⁷ K (12.9 d)", color="crimson", r=5.2, offset=(-88, 18), label_size=9.8)

    c.label(*p.pt(1.4, 5.4), "Matter-dom. (a ∝ t²/³)", color="blue", size=9.8, bold=True, anchor="middle")
    c.label(*p.pt(5.35, 19.6), "Rad.-dom. (a ∝ t¹/²)", color="crimson", size=9.8, bold=True, anchor="middle")

    info_card(
        c, 544.0, 26.0, 356.0, "CMB Thermal History",
        [
            ("(a) CMB energy & Ω_{CMB}:", "u = 4.20\\times 10^{-14}\\text{ J/m}^3,\\; \\Omega_{CMB} = 5.08\\times 10^{-5}"),
            ("(b) Mean E & number n_γ:", "\\langle E\\rangle = 6.35\\times 10^{-4}\\text{ eV},\\; n_\\gamma = 413\\text{ cm}^{-3}"),
            ("(c) Equality redshift:", "z_{eq} = 5910\\text{ (photons)} / 3510\\text{ (with }\\nu\\text{)}"),
            ("(d) Age at equality:", "t_{eq} = 380\\text{ kyr} (1101/5909)^{3/2} = 3.06\\times 10^4\\text{ yr}"),
            ("(e) Age at T = 1.5×10⁷ K:", "t(T_c) = t_{eq}(T_{eq}/T_c)^2 = 12.9\\text{ days}"),
            ("(f) Photon energy at T_c:", "\\langle E(T_c)\\rangle = 2.701\\,k_B T_c = 3.49\\text{ keV}"),
        ],
        row_h=64.0,
        eq_size=10.3,
    )
    return c


# ===========================================================================
# 2017 NAO — 11 SVGs (3 desc + 8 sol); 6 official JPEGs preserved, P9 untouched
# ===========================================================================


def nao2017_p1_sol() -> GGBCanvas:
    """Central pressure of constant-density 2 M_sun neutron star (5.36 × 10³³ Pa) (Short Q1)."""
    c = GGBCanvas(width=900, height=465, theme="ggb_match", title="USAAAO NAO 2017 Q1 — Constant-Density Neutron Star Pressure Profile")
    p = Plot2D(
        c, rect=(78, 48, 462, 354),
        xlim=(0.0, 13.5), ylim=(0.0, 6.2),
        xlabel="Radius r (km)",
        ylabel="Pressure P(r)  (10³³ Pa)",
        xticks=[0, 2, 4, 6, 8, 10, 12],
        yticks=[0, 1, 2, 3, 4, 5, 6],
        title="Hydrostatic Profile: P(r) = P_c [1 − (r / R)²]",
    )
    R_km = 12.38
    Pc_33 = 5.36
    rs = np.linspace(0.0, R_km, 200)
    Ps = Pc_33 * (1.0 - (rs / R_km) ** 2)
    p.fill_between(rs, Ps, 0.0, fill="sky", fill_opacity=0.22)
    p.curve(rs, Ps, color="blue", width=2.8)
    p.vline(R_km, color="muted", dash="4,4", width=1.4)

    p.marker(0.0, Pc_33, label="P_c = 5.36 × 10³³ Pa", color="crimson", r=5.6, offset=(82, -12), label_size=10.8)
    p.marker(R_km, 0.0, label="Surface R = 12.38 km", color="teal", r=5.2, offset=(-66, -16), label_size=10.4)
    p.marker(R_km / 2.0, Pc_33 * 0.75, label="(R/2, ¾ P_c)", color="blue", r=4.2, offset=(56, -8), label_size=10.0)

    info_card(
        c, 558.0, 52.0, 322.0, "Incompressible Neutron Star",
        [
            ("Uniform density radius:", "R = (3M / 4\\pi\\rho)^{1/3} = 12.38\\text{ km}"),
            ("Hydrostatic gradient:", "dP / dr = -(4\\pi/3) G \\rho^2 r"),
            ("Exact central pressure:", "P_c = (2\\pi/3) G \\rho^2 R^2 = 3GM^2 / (8\\pi R^4)"),
            ("Numerical result:", "P_c = 5.36 \\times 10^{33}\\text{ Pa} \\; (\\sim 10^{34}\\text{ Pa})"),
        ],
        row_h=66.0,
        eq_size=11.0,
    )
    return c


def nao2017_p2_sol() -> GGBCanvas:
    """Solar spin vs. Jupiter orbital angular momentum & Solar System formation (Short Q2)."""
    c = GGBCanvas(width=900, height=465, theme="ggb_match", title="USAAAO NAO 2017 Q2 — Solar System Mass vs. Angular Momentum Paradox")

    # Top-left: Mass vs. Angular Momentum percentage split bars (dramatic contrast!)
    draw_box(c, 28, 28, 502, 194, stroke="card_stroke", fill="card_fill", fill_opacity=0.82)
    c.label(279, 52, "The Solar System Angular Momentum Paradox", color="black", size=12.4, bold=True, anchor="middle")

    bx0, bw, bh = 54.0, 450.0, 34.0
    # Bar 1: Mass (Sun 99.86%, Jupiter 0.10%)
    c.label(bx0, 82, "Total Mass Distribution (M_☉ vs. Jupiter)", color="muted", size=10.4, anchor="start")
    draw_box(c, bx0, 90, bw * 0.985, bh, stroke="amber", fill="gold_fill", fill_opacity=0.58, width=1.8)
    draw_box(c, bx0 + bw * 0.985, 90, bw * 0.015, bh, stroke="crimson", fill="crimson", fill_opacity=0.70, width=1.5)
    c.label(bx0 + bw * 0.48, 112, "Sun: 99.86% of Mass", color="black", size=11.0, bold=True, anchor="middle")
    c.label(bx0 + bw - 2, 82, "Jupiter: 0.10%", color="crimson", size=9.8, bold=True, anchor="end")

    # Bar 2: Angular Momentum (uniform-sphere upper bound: Sun 5.5%, Jupiter 94.5%)
    c.label(bx0, 152, "Angular Momentum Distribution (L_☉ uniform-sphere bound vs. L_{Jup})", color="muted", size=10.2, anchor="start")
    draw_box(c, bx0, 160, bw * 0.055, bh, stroke="amber", fill="gold_fill", fill_opacity=0.58, width=1.8)
    draw_box(c, bx0 + bw * 0.055, 160, bw * 0.945, bh, stroke="crimson", fill="red", fill_opacity=0.25, width=1.8)
    c.label(bx0 + bw * 0.52, 182, "Jupiter Orbit: 94.5% of L   (17× larger; ~100× vs true Sun)", color="crimson", size=10.6, bold=True, anchor="middle")
    c.label(bx0 + 4, 210, "Sun Spin ≤ 5.5%", color="amber", size=9.8, bold=True, anchor="start")

    # Bottom-left: Protosolar nebula outward L transport schematic
    draw_box(c, 28, 240, 502, 194, stroke="card_stroke", fill="card_fill", fill_opacity=0.82)
    c.label(279, 264, "Implication: Outward Angular Momentum Transport in Proto-Disk", color="blue", size=11.6, bold=True, anchor="middle")
    cx, cy = 279.0, 344.0
    # Flared protoplanetary disk wings
    c.polygon([(cx - 180, cy - 28), (cx - 26, cy - 10), (cx - 26, cy + 10), (cx - 180, cy + 28)], stroke="teal", fill="teal", fill_opacity=0.16, width=1.6)
    c.polygon([(cx + 180, cy - 28), (cx + 26, cy - 10), (cx + 26, cy + 10), (cx + 180, cy + 28)], stroke="teal", fill="teal", fill_opacity=0.16, width=1.6)
    c.body(cx, cy, 20.0, kind="sun", label="Protosun", label_offset=(0, 36))
    # Outward L transfer arrows + inward mass accretion arrows
    c.vector((cx - 46, cy - 26), (cx - 148, cy - 38), color="crimson", width=2.2)
    c.vector((cx + 46, cy - 26), (cx + 148, cy - 38), color="crimson", width=2.2)
    c.label(cx - 102, cy - 48, "L transported outward", color="crimson", size=9.8, bold=True, anchor="middle")
    c.label(cx + 102, cy - 48, "Magnetic braking / viscosity", color="crimson", size=9.8, bold=True, anchor="middle")
    c.vector((cx - 140, cy), (cx - 46, cy), color="blue", width=2.0)
    c.vector((cx + 140, cy), (cx + 46, cy), color="blue", width=2.0)
    c.label(cx, cy + 62, "Mass accretes inward  ←  Protoplanetary Disk  →  Angular momentum moves out", color="muted", size=9.8, anchor="middle")

    info_card(
        c, 552.0, 48.0, 328.0, "Angular Momentum Budget",
        [
            ("Sun spin (Ω = 2.9×10⁻⁶ s⁻¹):", "L_\\odot = (2/5) M_\\odot R_\\odot^2 \\Omega = 1.12 \\times 10^{42}"),
            ("True centrally condensed Sun:", "I \\approx 0.07 M R^2 ⇒ L_\\odot \\approx 1.9 \\times 10^{41}"),
            ("Jupiter orbit (5.2 AU):", "L_{Jup} = M_{Jup}\\sqrt{G M_\\odot a} = 1.93 \\times 10^{43}"),
            ("Units:", "\\text{kg m}^2\\text{ s}^{-1}"),
            ("Ratio:", "L_{Jup} / L_\\odot \\approx 17\\times\\text{ (~100}\\times\\text{ true)}"),
        ],
        row_h=60.0,
        eq_size=10.8,
    )
    return c


def nao2017_p3_sol() -> GGBCanvas:
    """Relativistic quasar jet light-travel arrival delay Δt = τ(1 - β cos θ) (Q3, sol only; P3_fig1 untouched)."""
    c = GGBCanvas(width=920, height=480, theme="ggb_match", title="USAAAO NAO 2017 Q3 — Quasar Jet Light-Travel Delay & Superluminal Motion")

    # Top-left: Exact light-travel foreshortening geometry (A -> B, perpendicular C)
    draw_box(c, 26, 24, 504, 186, stroke="card_stroke", fill="card_fill", fill_opacity=0.82)
    c.label(278, 46, "Light-Path Foreshortening Geometry (D ≫ v τ)", color="black", size=11.8, bold=True, anchor="middle")
    pA = (92.0, 166.0)
    ang = math.radians(32.0)
    L_ab = 148.0
    pB = (pA[0] + L_ab * math.cos(ang), pA[1] - L_ab * math.sin(ang))
    pC = (pB[0], pA[1])
    # Parallel lines of sight toward Earth (far right)
    c.segment(pA, (470, pA[1]), color="blue", width=1.8, dash="5,3")
    c.segment(pB, (470, pB[1]), color="teal", width=1.8, dash="5,3")
    c.segment(pA, pB, color="crimson", width=2.8)
    c.dashed(pB, pC, color="muted", width=1.6, dash="3,3")
    c.right_angle(pC, pB, pA, size=12.0, color="muted")
    c.angle_arc(pA, pC, pB, r=42.0, label="\\theta", color="crimson", fill_opacity=0.20)

    c.point(*pA, label="A (t = 0)", color="black", r=5.0, offset=(0, 20), avoid_collisions=False, label_size=10.4)
    c.point(*pB, label="B (t = τ)", color="crimson", r=5.2, offset=(0, -16), avoid_collisions=False, label_size=10.4)
    c.point(*pC, label="C", color="muted", r=3.8, offset=(0, 18), avoid_collisions=False, label_size=10.4)
    c.label((pA[0] + pB[0]) / 2 - 14, (pA[1] + pB[1]) / 2 - 12, "v τ", color="crimson", size=11.2, bold=True, math=True, anchor="end")
    c.label((pA[0] + pC[0]) / 2, pA[1] + 18, "Δd = v τ cos θ", color="blue", size=10.4, bold=True, anchor="middle")
    c.label(392, (pA[1] + pB[1]) / 2 + 4, "Equal distance", color="teal", size=10.0, bold=True, anchor="middle")
    c.label(392, (pA[1] + pB[1]) / 2 + 18, "D − v τ cos θ → Earth", color="teal", size=9.6, anchor="middle")

    # Bottom-left: Exact Plot2D of Δt/τ = 1 - β cos θ vs viewing angle θ
    p = Plot2D(
        c, rect=(74, 240, 456, 182),
        xlim=(0.0, 90.0), ylim=(0.0, 1.1),
        xlabel="Viewing Angle θ to Line of Sight (degrees)",
        ylabel="Observed Ratio Δt / τ",
        xticks=[0, 15, 30, 45, 60, 75, 90],
        yticks=[0.0, 0.25, 0.5, 0.75, 1.0],
        title="Arrival Time Compression: Δt / τ = 1 − β cos θ",
    )
    th_deg = np.linspace(0.0, 90.0, 200)
    th_rad = np.radians(th_deg)
    for beta, col, lbl, lx in [(0.98, "crimson", "β = 0.98 (strong compression)", 26.0), (0.80, "blue", "β = 0.80", 42.0), (0.50, "teal", "β = 0.50", 30.0)]:
        y = 1.0 - beta * np.cos(th_rad)
        p.curve(th_deg, y, color=col, width=2.4 if beta == 0.98 else 1.8)
    c.label(*p.pt(28, 0.10), "β = 0.98", color="crimson", size=10.0, bold=True, anchor="start")
    c.label(*p.pt(24, 0.34), "β = 0.80", color="blue", size=9.8, anchor="start")
    c.label(*p.pt(18, 0.62), "β = 0.50", color="teal", size=9.8, anchor="start")

    info_card(
        c, 550.0, 48.0, 344.0, "Arrival Time Difference",
        [
            ("Photon emitted at A (t = 0):", "t_A = D / c"),
            ("Photon emitted at B (t = τ):", "t_B = \\tau + (D - v\\tau\\cos\\theta) / c"),
            ("Observed interval t_B − t_A:", "\\Delta t = \\tau (1 - (v/c)\\cos\\theta)"),
            ("Equivalent form:", "\\Delta t = ((c - v\\cos\\theta) / c)\\,\\tau"),
            ("Apparent transverse speed:", "v_{app} = v\\sin\\theta / (1 - \\beta\\cos\\theta) > c"),
        ],
        row_h=62.0,
        eq_size=11.0,
    )
    return c


def nao2017_p4_desc() -> GGBCanvas:
    """Piecewise-expanding universe timeline setup (Medium Q4)."""
    c = GGBCanvas(width=900, height=445, theme="ggb_match", title="USAAAO NAO 2017 Q4 — Piecewise Cosmic Expansion Timeline")
    p = Plot2D(
        c, rect=(74, 48, 466, 336),
        xlim=(0.0, 15.5), ylim=(0.0, 2.5),
        xlabel="Cosmic Time t (Gyr since start)",
        ylabel="Cosmic Scale Factor a(t) / a₁",
        xticks=[0, 3, 6, 10, 12, 15],
        yticks=[0, 1, 2],
        title="Piecewise Scale Factor History a(t)",
    )
    # 0..3 Gyr expansion (schematic smooth rise to a1), 3..10 static a1, instant jump to 2 a1 at 10, 10..15 static
    t1 = np.linspace(0.0, 3.0, 60)
    a1 = (t1 / 3.0) ** 0.67
    p.curve(t1, a1, color="blue", width=2.5)
    p.curve(np.array([3.0, 10.0]), np.array([1.0, 1.0]), color="blue", width=2.5)
    p.curve(np.array([10.0, 10.0]), np.array([1.0, 2.0]), color="crimson", width=2.4, dash="4,3")
    p.curve(np.array([10.0, 15.0]), np.array([2.0, 2.0]), color="blue", width=2.5)

    p.marker(3.0, 1.0, label="Halt (3 Gyr)", color="teal", r=4.8, offset=(16, 18), label_size=10.0)
    p.marker(10.0, 2.0, label="Doubles (10 Gyr)", color="crimson", r=5.0, offset=(-54, -14), label_size=10.2)
    p.marker(15.0, 2.0, label="Now (15 Gyr)", color="black", r=5.2, offset=(-36, 18), label_size=10.2)

    c.label(*p.pt(6.5, 1.16), "Static (a = a₁)", color="blue", size=10.2, bold=True, anchor="middle")
    c.label(*p.pt(12.5, 2.16), "Static (a = 2 a₁)", color="blue", size=10.2, bold=True, anchor="middle")

    info_card(
        c, 558.0, 62.0, 322.0, "Cosmic Timeline Setup",
        [
            ("0 → 3 Gyr:", "\\text{Universe expands to } a_1"),
            ("3 → 10 Gyr:", "\\text{Expansion halted (static } a_1\\text{)}"),
            ("At t = 10 Gyr (5 Gyr ago):", "\\text{Size instantly doubles to } 2 a_1"),
            ("Observed objects (now 15 Gyr):", "\\text{A at 3 Gly,  B at 10 Gly  ⇒  Find } z_A, z_B"),
        ],
        row_h=64.0,
        eq_size=11.0,
    )
    return c


def nao2017_p4_sol() -> GGBCanvas:
    """Piecewise-expanding universe photon flight & exact z_A = 0, z_B = 1 (Medium Q4)."""
    c = GGBCanvas(width=900, height=465, theme="ggb_match", title="USAAAO NAO 2017 Q4 — Photon Flight Across Doubling Step (z_A=0, z_B=1)")
    p = Plot2D(
        c, rect=(74, 48, 466, 354),
        xlim=(0.0, 15.6), ylim=(0.0, 2.75),
        xlabel="Cosmic Time t (Gyr)",
        ylabel="Scale Factor a(t) / a₁",
        xticks=[0, 3, 5, 7.5, 10, 12, 15],
        yticks=[0, 1, 2],
        title="Photon Emission Epochs & Wavelength Stretching",
    )
    t1 = np.linspace(0.0, 3.0, 60)
    p.curve(t1, (t1 / 3.0) ** 0.67, color="blue", width=2.4)
    p.curve(np.array([3.0, 10.0]), np.array([1.0, 1.0]), color="blue", width=2.6)
    p.curve(np.array([10.0, 10.0]), np.array([1.0, 2.0]), color="crimson", width=2.4, dash="4,3")
    p.curve(np.array([10.0, 15.0]), np.array([2.0, 2.0]), color="blue", width=2.6)

    # Shaded emission window for B (both lookback t=5 and proper-distance t=7.5 lie in [3,10]!)
    p.fill_between(np.array([5.0, 7.5]), np.array([1.0, 1.0]), 0.0, fill="gold_fill", fill_opacity=0.32)

    # Photon B flight arrow (5 Gyr -> 15 Gyr across the doubling jump!)
    p.marker(5.0, 1.0, label="B emitted (a₁)", color="crimson", r=5.4, offset=(0, 20), label_size=10.2)
    p.marker(12.0, 2.0, label="A emitted (2 a₁)", color="teal", r=5.4, offset=(-16, 20), label_size=10.2)
    p.marker(15.0, 2.0, label="Earth (Now)", color="black", r=5.4, offset=(-38, -16), label_size=10.4)

    # Visual arrows showing stretching vs unstretched flight
    c.vector(p.pt(5.2, 1.38), p.pt(9.8, 1.38), color="crimson", width=2.0)
    c.vector(p.pt(10.2, 1.62), p.pt(14.8, 1.62), color="crimson", width=2.0)
    c.label(*p.pt(7.5, 1.54), "Photon B: λ_{emit}", color="crimson", size=9.8, bold=True, anchor="middle")
    c.label(*p.pt(12.5, 1.48), "Stretched to 2 λ_{emit}!", color="crimson", size=9.8, bold=True, anchor="middle")

    c.vector(p.pt(12.1, 2.26), p.pt(14.9, 2.26), color="teal", width=2.2)
    c.label(*p.pt(13.1, 2.48), "Photon A: unchanged (z = 0)", color="teal", size=9.6, bold=True, anchor="middle")

    info_card(
        c, 558.0, 52.0, 322.0, "Cosmological Redshift",
        [
            ("Universal redshift rule:", "1 + z = a(t_{obs}) / a(t_{emit})"),
            ("Object A (3 Gly, t = 12 Gyr):", "a_{emit} = 2 a_1 = a_0 ⇒ z_A = 0"),
            ("Object B (10 Gly, 3 < t < 10):", "a_{emit} = a_1,\\; \\text{crosses doubling at 10 Gyr}"),
            ("Redshift of Object B:", "1 + z_B = 2 a_1 / a_1 = 2 ⇒ z_B = 1"),
        ],
        row_h=66.0,
        eq_size=11.0,
    )
    return c


def nao2017_p5_sol() -> GGBCanvas:
    """Eddington luminosity balance & log-scale astrophysical source matching (Medium Q5)."""
    c = GGBCanvas(width=920, height=475, theme="ggb_match", title="USAAAO NAO 2017 Q5 — Eddington Limit Force Balance & Source Matching")

    # Top-left: Force balance on ionized H cloud (mass m at distance R)
    draw_box(c, 26, 24, 502, 166, stroke="card_stroke", fill="card_fill", fill_opacity=0.82)
    c.label(277, 46, "Part (a): Force Balance on Ionized Hydrogen Cloud (R² Cancels!)", color="black", size=11.6, bold=True, anchor="middle")
    c.body(114, 114, 26.0, kind="sun", label="Source (M, L)", label_offset=(0, 44))
    cx_cl, cy_cl = 328.0, 114.0
    c.circle(cx_cl, cy_cl, 20.0, stroke="teal", fill="sky", fill_opacity=0.35, width=2.0)
    c.label(cx_cl, cy_cl + 4, "m", color="black", size=11.4, math=True, bold=True, anchor="middle")
    c.label(cx_cl, cy_cl + 34, "H⁺ + e⁻ (κ = σ_T / m_p)", color="teal", size=9.8, anchor="middle")
    c.dashed((142, cy_cl), (cx_cl - 20, cy_cl), color="muted", width=1.4, dash="4,3")
    c.label(222, cy_cl + 16, "R", color="muted", size=11.4, math=True, anchor="middle")

    # Inward gravity vs outward Thomson radiation force
    c.vector((cx_cl - 20, cy_cl - 8), (cx_cl - 92, cy_cl - 8), color="blue", width=2.6)
    c.label(cx_cl - 58, cy_cl - 22, "F_{grav} = G M m / R²", color="blue", size=9.8, bold=True, anchor="middle")
    c.vector((cx_cl + 20, cy_cl - 8), (cx_cl + 104, cy_cl - 8), color="crimson", width=2.6)
    c.label(cx_cl + 78, cy_cl - 22, "F_{rad} = m κ L / (4π R² c)", color="crimson", size=9.8, bold=True, anchor="middle")

    # Bottom-left: Log-scale Eddington ratio axis spanning 17 orders of magnitude!
    p = Plot2D(
        c, rect=(56, 232, 472, 182),
        xlim=(-6.5, 14.0), ylim=(0.0, 3.6),
        xlabel="log₁₀(L / L_{Edd})   [Orders of Magnitude]",
        ylabel="",
        xticks=[-5, 0, 5, 10, 12],
        yticks=[],
        title="Part (b): Astrophysical Sources vs. Eddington Limit",
    )
    # Shaded super-Eddington regime (x > 0)
    x_e0, y_top = p.pt(0.0, 3.6)
    x_e1, y_bot = p.pt(14.0, 0.0)
    draw_box(c, x_e0, y_top, x_e1 - x_e0, y_bot - y_top, stroke="none", fill="red", fill_opacity=0.08, width=0.0)
    p.vline(0.0, color="crimson", dash="5,3", width=2.2)
    c.label(*p.pt(0.2, 3.22), "L = L_{Edd} (Hydrostatic Limit)", color="crimson", size=9.8, bold=True, anchor="start")

    # Plot the 3 matched objects cleanly at staggered heights
    pts_obj = [
        (math.log10(3e-5), 1.0, "(i) → (B) Sun: 3×10⁻⁵ L_{Edd}", "amber", (72, -16)),
        (math.log10(0.2), 2.1, "(ii) → (A) AGB (Mira): 0.2 L_{Edd}", "blue", (-16, -16)),
        (12.0, 1.5, "(iii) → (C) GRB: 10¹² L_{Edd}", "crimson", (-68, -16)),
    ]
    for xv, yv, lbl, col, off in pts_obj:
        p.marker(xv, yv, label=lbl, color=col, r=5.8, offset=off, label_size=10.0)

    info_card(
        c, 548.0, 38.0, 348.0, "Eddington Luminosity",
        [
            ("(a) F_{rad} = F_{grav}:", "L_{Edd} = 4\\pi G M c / \\kappa = 4\\pi G M m_p c / \\sigma_T"),
            ("Solar benchmark:", "L_{Edd,\\odot} \\approx 3.2 \\times 10^4\\,L_\\odot"),
            ("(i) 3×10⁻⁵ L_{Edd} → (B) Sun:", "\\text{Deeply sub-Eddington, 10 Gyr stable}"),
            ("(ii) 0.2 L_{Edd} → (A) AGB:", "\\text{High-L giant; radiation-driven winds}"),
            ("(iii) 10¹² L_{Edd} → (C) GRB:", "\\text{Super-Eddington relativistic jet burst}"),
        ],
        row_h=62.0,
        eq_size=10.6,
    )
    return c


def nao2017_p6_desc() -> GGBCanvas:
    """Equatorial-to-horizontal coordinate transform setup at φ = 60° N (Medium Q6)."""
    c = GGBCanvas(width=900, height=460, theme="ggb_match", title="USAAAO NAO 2017 Q6 — Equatorial-to-Horizontal Transform Setup (φ = 60° N)")
    sp = Sphere3D(c, cx=268.0, cy=236.0, radius=178.0, az_deg=-34.0, el_deg=18.0)
    sp.draw_outline()

    phi = math.radians(60.0)
    sp.draw_great_circle((0, 0, 1), color="black", front_width=2.0)  # Horizon
    sp.point_3d((1, 0, 0), label="S", color="black", offset=(-14, 12))
    sp.point_3d((-1, 0, 0), label="N", color="black", offset=(14, -8))
    sp.point_3d((0, 1, 0), label="E", color="black", offset=(-16, 4))
    sp.point_3d((0, -1, 0), label="W", color="black", offset=(16, 4))
    sp.point_3d((0, 0, 1), label="Z (Zenith)", color="black", offset=(0, -14))

    ncp = (-math.cos(phi), 0.0, math.sin(phi))
    sp.point_3d(ncp, label="P (NCP, 60°)", color="blue", offset=(46, -8))
    sp.draw_great_circle(ncp, color="teal", front_width=1.6)
    sp.draw_great_circle((0, 1, 0), color="muted", front_width=1.2)

    # Generic western star (slightly offset from exact 124.2° so we don't spoil!)
    e1 = np.array([math.sin(phi), 0.0, math.cos(phi)])
    e2 = np.array([0.0, 1.0, 0.0])
    e3 = np.array(ncp)
    d_g, H_g = math.radians(38.0), math.radians(108.0)
    v_X = math.sin(d_g) * e3 + math.cos(d_g) * (math.cos(H_g) * e1 - math.sin(H_g) * e2)
    sp.point_3d(v_X, label="Star X", color="crimson", offset=(34, -8))
    sp.draw_geodesic_arc(ncp, v_X, color="crimson", front_width=1.8)
    sp.draw_geodesic_arc((0, 0, 1), v_X, color="amber", front_width=1.8)

    info_card(
        c, 548.0, 62.0, 332.0, "Observation Parameters",
        [
            ("Observer latitude:", "\\phi = 60^\\circ\\text{ N}"),
            ("Star declination:", "\\delta = +42^\\circ 21'\\text{ N}"),
            ("Hour angle (West):", "H = 8^h 16^m 42^s = 124.175^\\circ"),
            ("Find horizontal coords:", "\\text{Altitude } h\\text{ and Azimuth } A"),
        ],
        row_h=64.0,
        eq_size=11.3,
    )
    return c


def nao2017_p6_sol() -> GGBCanvas:
    """Exact spherical triangle △PZX at φ = 60° N solving h = 22.08° and A_N = 318.72° (Medium Q6)."""
    c = GGBCanvas(width=920, height=475, theme="ggb_match", title="USAAAO NAO 2017 Q6 — Exact Navigational Triangle △PZX")
    sp = Sphere3D(c, cx=262.0, cy=242.0, radius=180.0, az_deg=-42.0, el_deg=20.0)
    sp.draw_outline()

    phi = math.radians(60.0)
    dec = math.radians(42.35)
    H_rad = math.radians(124.175)

    sp.draw_great_circle((0, 0, 1), color="black", front_width=2.0)  # Horizon
    sp.point_3d((1, 0, 0), label="S", color="black", offset=(-14, 14))
    sp.point_3d((-1, 0, 0), label="N", color="black", offset=(14, -8))
    sp.point_3d((0, -1, 0), label="W", color="black", offset=(16, 4))
    sp.point_3d((0, 0, 1), label="Z", color="black", offset=(0, -14))

    e3 = np.array([-math.cos(phi), 0.0, math.sin(phi)])  # NCP
    e1 = np.array([math.sin(phi), 0.0, math.cos(phi)])   # Upper meridian on Cel Eq
    e2 = np.array([0.0, 1.0, 0.0])                       # East
    v_X = math.sin(dec) * e3 + math.cos(dec) * (math.cos(H_rad) * e1 - math.sin(H_rad) * e2)
    v_Xh = np.array([v_X[0], v_X[1], 0.0])
    v_Xh /= np.linalg.norm(v_Xh)

    sp.draw_great_circle(e3, color="muted", front_width=1.2)
    # Exact navigational triangle P - Z - X
    sp.draw_geodesic_arc((0, 0, 1), e3, color="blue", front_width=2.8)
    sp.draw_geodesic_arc(e3, v_X, color="crimson", front_width=2.8)
    sp.draw_geodesic_arc((0, 0, 1), v_X, color="teal", front_width=2.8)
    # Vertical altitude arc X -> Horizon foot & NW azimuth arc N -> foot
    sp.draw_geodesic_arc(v_X, v_Xh, color="amber", front_width=2.8)
    sp.draw_geodesic_arc((-1, 0, 0), v_Xh, color="purple", front_width=3.0)

    sp.point_3d(e3, label="P (NCP)", color="blue", offset=(32, -8))
    sp.point_3d(v_X, label="Star X", color="crimson", offset=(32, -6))
    sp.point_3d(v_Xh, label="NW (318.7°)", color="purple", offset=(48, 12))

    # Label key arcs cleanly
    p_mid_pz = sp.project(((0, 0, 1) + e3) / np.linalg.norm((0, 0, 1) + e3))[:2]
    c.label(p_mid_pz[0] - 12, p_mid_pz[1] - 10, "30.0°", color="blue", size=10.2, bold=True, anchor="end")
    p_mid_px = sp.project((e3 + v_X) / np.linalg.norm(e3 + v_X))[:2]
    c.label(p_mid_px[0] + 22, p_mid_px[1] + 6, "47.65°", color="crimson", size=10.2, bold=True, anchor="start")
    p_mid_zx = sp.project(((0, 0, 1) + v_X) / np.linalg.norm((0, 0, 1) + v_X))[:2]
    c.label(p_mid_zx[0] - 26, p_mid_zx[1] - 12, "67.92°", color="teal", size=10.2, bold=True, anchor="end")
    p_mid_h = sp.project((v_X + v_Xh) / np.linalg.norm(v_X + v_Xh))[:2]
    c.label(p_mid_h[0] + 12, p_mid_h[1] + 4, "h = 22.1°", color="amber", size=10.2, bold=True, anchor="start")

    c.label(262, 444, "Western sky (0° < H < 180°):  ∠PZX = 41.28° West of North", color="black", size=10.6, bold=True, anchor="middle")

    info_card(
        c, 536.0, 42.0, 362.0, "Spherical Law of Cosines",
        [
            ("Triangle sides (PZ, PX):", "90^\\circ-\\phi = 30.0^\\circ,\\; 90^\\circ-\\delta = 47.65^\\circ"),
            ("Hour angle (West):", "H = 124.175^\\circ \\; (\\cos H = -0.5617)"),
            ("Altitude h:", "\\sin h = 0.37584 ⇒ h = 22.08^\\circ\\; (22^\\circ 5')"),
            ("IAU Azimuth (from N):", "A_N = 360^\\circ - 41.28^\\circ = 318.72^\\circ"),
            ("Karttunen Az (from S):", "A_S = 180^\\circ - 41.28^\\circ = 138.72^\\circ"),
        ],
        row_h=62.0,
        eq_size=11.0,
    )
    return c


def nao2017_p7_desc() -> GGBCanvas:
    """Flared protoplanetary disk α-viscosity setup (Long Q7)."""
    c = GGBCanvas(width=900, height=445, theme="ggb_match", title="USAAAO NAO 2017 Q7 — Flared Protoplanetary Disk α-Viscosity Setup")
    cx, cy = 276.0, 224.0

    # Exact flared disk profile H(R) ~ R^{5/4} (since c_s/Omega ~ R^{-1/4} * R^{3/2} = R^{5/4}!)
    r_px = np.linspace(36.0, 232.0, 80)
    h_px = 6.0 * (r_px / 36.0) ** 1.25
    # Right wing & left wing cross-sections
    r_poly = [(cx + r, cy - h) for r, h in zip(r_px, h_px)] + [(cx + r, cy + h) for r, h in zip(r_px[::-1], h_px[::-1])]
    l_poly = [(cx - r, cy - h) for r, h in zip(r_px, h_px)] + [(cx - r, cy + h) for r, h in zip(r_px[::-1], h_px[::-1])]
    c.polygon(r_poly, stroke="blue", fill="sky", fill_opacity=0.28, width=2.0, layer="fills")
    c.polygon(l_poly, stroke="blue", fill="sky", fill_opacity=0.28, width=2.0, layer="fills")
    c.dashed((cx - 242, cy), (cx + 242, cy), color="muted", width=1.4, dash="5,4")

    c.body(cx, cy, 22.0, kind="sun", label="1 M_☉ Star", label_offset=(0, 40))

    # Scale height H(R) & radius R annotations on right wing
    rx_m = 165.0
    hx_m = 6.0 * (rx_m / 36.0) ** 1.25
    c.segment((cx + rx_m, cy), (cx + rx_m, cy - hx_m), color="crimson", width=2.2)
    c.label(cx + rx_m + 10, cy - hx_m / 2 + 4, "H(R)", color="crimson", size=11.0, bold=True, anchor="start")
    c.segment((cx, cy + 78), (cx + rx_m, cy + 78), color="teal", width=1.8)
    c.label(cx + rx_m / 2, cy + 96, "Radius R (1 → 100 AU)", color="teal", size=10.8, bold=True, anchor="middle")

    # Rotation & shear note
    c.label(cx, 88, "Keplerian rotation Ω(R) = √(GM / R³)   |   T(R) = 100 K (R / 1 AU)^{-1/2}", color="black", size=10.8, bold=True, anchor="middle")
    c.label(cx - 134, cy - 52, "Flared disk", color="blue", size=10.4, bold=True, anchor="middle")
    c.label(cx - 134, cy - 36, "H/R ∝ R^{1/4}", color="muted", size=9.8, anchor="middle")

    info_card(
        c, 558.0, 56.0, 322.0, "α-Disk Parameters",
        [
            ("Shakura–Sunyaev viscosity:", "\\nu = \\alpha c_s^2 \\Omega^{-1},\\quad \\alpha = 10^{-3}"),
            ("Irradiated temp profile:", "T(R) = 100\\text{ K}\\,(R / 1\\text{ AU})^{-1/2}"),
            ("Ideal gas sound speed:", "c_s^2 = k_B T / (\\mu m_p),\\quad \\mu = 2"),
            ("Find:", "(a)\\; \\nu(R),\\; (b)\\; \\tau_{diff}(1,\\,100\\text{ AU})"),
        ],
        row_h=64.0,
        eq_size=11.0,
    )
    return c


def nao2017_p7_sol() -> GGBCanvas:
    """Protoplanetary disk viscous dispersal timescale τ_{diff}(R) vs observed 1–10 Myr lifetimes (Long Q7)."""
    c = GGBCanvas(width=900, height=465, theme="ggb_match", title="USAAAO NAO 2017 Q7 — Viscous Dispersal Timescale τ_{diff}(R) ∝ R")
    p = Plot2D(
        c, rect=(78, 48, 462, 354),
        xlim=(-0.6, 2.3), ylim=(-1.2, 2.0),
        xlabel="log₁₀(R / AU)",
        ylabel="log₁₀(τ_{diff} / Myr)",
        xticks=[-0.5, 0.0, 0.5, 1.0, 1.5, 2.0],
        yticks=[-1.0, -0.5, 0.0, 0.5, 1.0, 1.5, 2.0],
        title="Linear Scaling τ_{diff}(R) = 0.342 Myr · (R / 1 AU)",
    )
    # Observed protoplanetary disk lifetime band: 1 to 10 Myr (log10 = 0.0 to 1.0)
    p.fill_between(np.array([-0.6, 2.3]), np.array([1.0, 1.0]), 0.0, fill="green_fill", fill_opacity=0.35)
    p.hline(0.0, color="green", dash="4,4", width=1.4)
    p.hline(1.0, color="green", dash="4,4", width=1.4)
    c.label(*p.pt(-0.52, 0.52), "Observed Disk Lifetimes (1–10 Myr)", color="green", size=10.2, bold=True, anchor="start")

    # Exact linear scaling log10(tau/Myr) = log10(0.342) + log10(R/AU)
    lr = np.linspace(-0.55, 2.25, 120)
    ltau = math.log10(0.342) + lr
    p.curve(lr, ltau, color="blue", width=2.8)

    p.marker(0.0, math.log10(0.342), label="1 AU: 0.34 Myr (fast)", color="teal", r=5.6, offset=(76, -14), label_size=10.4)
    p.marker(2.0, math.log10(34.2), label="100 AU: 34.2 Myr (too slow!)", color="crimson", r=5.8, offset=(-96, 20), label_size=10.4)

    c.label(*p.pt(1.55, 1.72), "Needs photoevaporation / winds", color="crimson", size=9.8, bold=True, anchor="middle")

    info_card(
        c, 558.0, 44.0, 322.0, "α-Disk Dispersal Results",
        [
            ("(a) Linear viscosity:", "\\nu(R) \\propto T(R)\\,\\Omega^{-1} \\propto R^{-1/2} R^{3/2} = R"),
            ("Linear diffusion time:", "\\tau_{diff}(R) = R^2 / \\nu(R) \\propto R"),
            ("(b) Inner disk (1 AU):", "\\tau_{diff}(1\\text{ AU}) = 3.42 \\times 10^5\\text{ yr}"),
            ("(b) Outer disk (100 AU):", "\\tau_{diff}(100\\text{ AU}) = 34.2\\text{ Myr}"),
            ("(c) Exceeds 1–10 Myr:", "\\text{Photoevaporation / winds clear outer disk}"),
        ],
        row_h=60.0,
        eq_size=10.6,
    )
    return c


def nao2017_p8_sol() -> GGBCanvas:
    """Mass-transfer gas stream apsides r_min, r_max around neutron star (Long Q8, sol only; P8_fig1 untouched)."""
    c = GGBCanvas(width=920, height=465, theme="ggb_match", title="USAAAO NAO 2017 Q8 — Gas Stream Orbit Under Radial Ejection Impulse")
    # Exact Keplerian orbit with semi-latus rectum p = r0, eccentricity e = v0 / v = 0.45!
    r0 = 112.0
    e_val = 0.45
    a_px = r0 / (1.0 - e_val ** 2)  # 140.44 px
    fx, fy = 228.0, 232.0

    # Regular star circular orbit (radius r0 around NS focus)
    c.circle(fx, fy, r0, stroke="blue", width=2.0, dash="5,4")
    c.label(fx - 94, fy - 76, "Star orbit (r₀)", color="blue", size=10.4, anchor="end")

    # Exact eccentric gas stream orbit (omega_deg = 180 so pericenter r_min is to LEFT, apocenter r_max to RIGHT, ejection at bottom nu = +90°!)
    # Wait: let's set omega_deg = 180 -> periapsis at LEFT (fx - r_min), apoapsis at RIGHT (fx + r_max)
    # Check motion: CCW prograde! At bottom (fx, fy + r0), tangent is RIGHT (+x) and radial inward is UP (-y),
    # which means particle is moving INWARD (dr/dt < 0)!
    # Wait: in a CCW orbit, moving inward happens on the half from apoapsis -> periapsis!
    # If periapsis is at RIGHT (omega = 0°, angle 0) and apoapsis is at LEFT (180°), then at BOTTOM (nu = -90°, angle 270°):
    # tangent is (+x, heading toward periapsis at right!) and radial inward is UP (-y, dr/dt < 0)!
    # Let's verify: r(nu) = p / (1 + e cos nu). At nu = -90°, dr/dnu = +p e sin(-90°)/(1)^2 = -p e < 0!! YES!!
    # So with omega_deg = 0°, at nu = -90° (bottom: fx, fy + r0), the gas moves CCW with tangential +x and radial INWARD -y!
    orb = Orbit2D(c, fx=fx, fy=fy, a=a_px, e=e_val, omega_deg=0.0)
    orb.draw(stroke="crimson", width=2.6)

    p_ej = orb.pos_from_nu(-math.pi / 2)  # exact (fx, fy + r0)!
    p_min = orb.periapsis()  # exact (fx + r0/(1+e), fy)
    p_max = orb.apoapsis()   # exact (fx - r0/(1-e), fy)

    # Neutron star at focus
    c.circle(fx, fy, 9.0, stroke="black", fill="teal", width=2.2)
    c.label(fx - 12, fy - 18, "NS (M)", color="teal", size=11.0, bold=True, anchor="end")

    # Ejection point & orthogonal velocity vectors v (tangential) and v0 (radial inward)
    c.dashed((fx, fy), p_ej, color="muted", width=1.4, dash="4,3")
    c.right_angle(p_ej, (fx, fy), (p_ej[0] + 60, p_ej[1]), size=12.0, color="muted")
    c.point(p_ej[0], p_ej[1], label="Ejection (r = r₀)", color="blue", r=6.2, offset=(68, 22), avoid_collisions=False, label_size=10.6)

    v_len = 80.0
    v0_len = e_val * v_len  # exact 0.45 * v_len!
    c.vector(p_ej, (p_ej[0] + v_len, p_ej[1]), color="blue", width=2.5, label="v = √(GM/r₀)", label_offset=(36, -12))
    c.vector(p_ej, (p_ej[0], p_ej[1] - v0_len), color="amber", width=2.5, label="v₀", label_offset=(-18, -4))
    c.vector(p_ej, (p_ej[0] + v_len, p_ej[1] - v0_len), color="crimson", width=2.7, label="u", label_offset=(12, -16))

    # Apsidal markers r_min and r_max
    c.dashed((fx, fy), p_min, color="crimson", width=1.8, dash="4,3")
    c.dashed((fx, fy), p_max, color="teal", width=1.8, dash="4,3")
    c.point(p_min[0], p_min[1], label="r_{min}", color="crimson", r=5.2, offset=(26, -12), avoid_collisions=False, label_size=11.0)
    c.point(p_max[0], p_max[1], label="r_{max}", color="teal", r=5.2, offset=(0, -18), avoid_collisions=False, label_size=11.0)
    c.label(218, 412, "Exact orbit for e = v₀ / v = 0.45  (p = r₀ unchanged since v₀ is purely radial)", color="black", size=10.2, bold=True, anchor="middle")

    info_card(
        c, 536.0, 42.0, 362.0, "Conserved Orbital Elements",
        [
            ("Zero torque (radial kick):", "h = r_0 v = \\sqrt{G M r_0} ⇒ p = h^2 / GM = r_0"),
            ("Specific energy:", "\\varepsilon = (1/2)(v^2 + v_0^2) - GM/r_0 = -GM/(2r_0) + (1/2)v_0^2"),
            ("Exact eccentricity:", "e = v_0 / v = v_0 \\sqrt{r_0 / (GM)}"),
            ("(a) Pericenter distance:", "r_{min} = r_0 / (1 + v_0 \\sqrt{r_0 / GM})"),
            ("(b) Apocenter (v₀ < v):", "r_{max} = r_0 / (1 - v_0 \\sqrt{r_0 / GM})"),
        ],
        row_h=62.0,
        eq_size=10.7,
    )
    return c


# ===========================================================================
# 2018 NAO — 16 SVGs (2 desc + 14 sol); 2 official JPEGs (P12) preserved
# ===========================================================================


def nao2018_p1_sol() -> GGBCanvas:
    """Earth-twin RV semi-amplitude K = 8.93 cm/s (0.0893 m/s) (Short Q1)."""
    c = GGBCanvas(width=900, height=465, theme="ggb_match", title="USAAAO NAO 2018 Q1 — Earth-Twin Stellar Radial Velocity Reflex (8.9 cm/s)")
    p = Plot2D(
        c, rect=(78, 48, 462, 246),
        xlim=(0.0, 2.0), ylim=(-12.5, 12.5),
        xlabel="Time t (years)",
        ylabel="Stellar RV v_r (cm/s)",
        xticks=[0.0, 0.5, 1.0, 1.5, 2.0],
        yticks=[-10, -5, 0, 5, 10],
        title="Edge-On Circular RV Curve (K = 8.93 cm/s, P = 1 yr)",
    )
    t_yr = np.linspace(0.0, 2.0, 300)
    vr_cms = 8.93 * np.sin(2.0 * math.pi * t_yr)
    p.hline(0.0, color="muted", dash="4,4", width=1.2)
    p.curve(t_yr, vr_cms, color="blue", width=2.6)
    p.marker(0.25, 8.93, label="+K = +8.93 cm/s", color="crimson", r=5.0, offset=(56, -12), label_size=10.4)
    p.marker(0.75, -8.93, label="−K = −8.93 cm/s", color="crimson", r=5.0, offset=(56, 14), label_size=10.4)

    draw_box(c, 78, 344, 462, 96, stroke="card_stroke", fill="card_fill", fill_opacity=0.86)
    c.label(309, 366, "Barycentric Momentum Conservation:  M_* K = M_⊕ v_⊕", color="black", size=11.4, bold=True, anchor="middle")
    by = 406.0
    c.segment((170, by), (442, by), color="muted", width=1.5, dash="4,3")
    c.body(178, by, 13.0, kind="sun", label="1 M_☉", label_offset=(-38, 4))
    c.vector((178, by - 14), (178, by - 30), color="blue", width=2.2)
    c.label(144, by - 18, "8.9 cm/s", color="blue", size=9.6, anchor="end")
    c.point(224, by, label="CM", color="black", r=3.2, offset=(0, 18), avoid_collisions=False, label_size=9.6)
    c.point(434, by, label="1 M_⊕ (1 AU)", color="teal", r=5.2, offset=(-42, -16), avoid_collisions=False, label_size=10.0)
    c.vector((434, by + 6), (434, by + 26), color="teal", width=2.2)
    c.label(444, by + 20, "29.8 km/s", color="teal", size=9.6, anchor="start")

    info_card(
        c, 558.0, 56.0, 322.0, "Earth-Twin RV Signal",
        [
            ("Earth circular speed (1 AU):", "v_p = \\sqrt{G M_\\odot / a} = 29.75\\text{ km/s}"),
            ("Mass ratio M_⊕ / M_☉:", "5.97\\times 10^{24} / 1.989\\times 10^{30} = 3.00\\times 10^{-6}"),
            ("Edge-on reflex amplitude:", "K = v_p (M_p / M_*) = 0.0893\\text{ m/s}"),
            ("Precision required:", "K \\approx 9\\text{ cm/s  (extreme EPRV)}"),
        ],
        row_h=64.0,
        eq_size=11.0,
    )
    return c


def nao2018_p2_sol() -> GGBCanvas:
    """Planet Nine orbital eccentricity (r_p=200 AU, r_a=1200 AU → e=5/7=0.714) (Short Q2)."""
    c = GGBCanvas(width=900, height=475, theme="ggb_match", title="USAAAO NAO 2018 Q2 — Planet Nine Exact Ellipse (e = 0.714) vs. Major Planets")

    # Top-left: True-scale e = 5/7 ellipse with Sun strictly at focus and Neptune 30 AU to scale!
    draw_box(c, 26, 24, 506, 232, stroke="card_stroke", fill="card_fill", fill_opacity=0.80)
    c.label(279, 46, "True-Scale Planet Nine Orbit (a = 700 AU, e = 5/7 = 0.714)", color="black", size=11.6, bold=True, anchor="middle")
    sc = 0.175  # 1400 AU -> 245 px, b = 85.7 px
    fx, fy = 398.0, 154.0
    orb = Orbit2D(c, fx=fx, fy=fy, a=700.0 * sc, e=5.0 / 7.0, omega_deg=0.0)
    orb.draw(stroke="crimson", width=2.5)
    # Neptune orbit (30 AU = 9.45 px) to exact scale!
    c.circle(fx, fy, 30.0 * sc, stroke="blue", width=1.6)
    c.body(fx, fy, 4.5, kind="sun", label="")
    c.label(fx - 12, fy - 16, "Sun + Neptune (30 AU)", color="blue", size=9.4, bold=True, anchor="end")

    p_per = orb.periapsis()
    p_aph = orb.apoapsis()
    c.point(p_per[0], p_per[1], label="r_p = 200 AU", color="crimson", r=4.6, offset=(16, 22), avoid_collisions=False, label_size=9.8)
    c.point(p_aph[0], p_aph[1], label="r_a = 1200 AU", color="crimson", r=4.8, offset=(-14, 24), avoid_collisions=False, label_size=9.8)
    c.dashed((fx, fy), p_aph, color="muted", width=1.2, dash="4,3")
    c.dashed((fx, fy), p_per, color="muted", width=1.2, dash="4,3")

    # Bottom-left: Eccentricity comparison bar chart
    p = Plot2D(
        c, rect=(128, 286, 404, 134),
        xlim=(0.0, 0.85), ylim=(0.0, 4.2),
        xlabel="Orbital Eccentricity e",
        ylabel="",
        xticks=[0.0, 0.2, 0.4, 0.6, 0.8],
        yticks=[],
        title="Comparison with Solar System Major Planets",
    )
    bars = [
        (3.45, 5.0 / 7.0, "Planet Nine", "0.714", "crimson"),
        (2.45, 0.206, "Mercury (max)", "0.206", "amber"),
        (1.45, 0.093, "Mars", "0.093", "teal"),
        (0.55, 0.017, "Earth", "0.017", "blue"),
    ]
    for yc, ev, name, val, col in bars:
        x0, y_hi = p.pt(0.0, yc + 0.30)
        x1, y_lo = p.pt(ev, yc - 0.30)
        draw_box(c, x0, y_hi, max(x1 - x0, 6.0), y_lo - y_hi, stroke=col, fill=col, fill_opacity=0.30, width=1.6)
        c.label(x0 - 8, (y_hi + y_lo) / 2 + 4, name, color="black", size=9.8, bold=(col == "crimson"), anchor="end")
        c.label(x1 + 8, (y_hi + y_lo) / 2 + 4, val, color=col, size=9.8, bold=(col == "crimson"), anchor="start")

    info_card(
        c, 554.0, 56.0, 326.0, "Planet Nine Eccentricity",
        [
            ("Apsidal distances:", "r_p = 200\\text{ AU},\\quad r_a = 1200\\text{ AU}"),
            ("Semi-major axis:", "a = (r_p + r_a) / 2 = 700\\text{ AU}"),
            ("Exact eccentricity:", "e = (r_a - r_p) / (r_a + r_p) = 5/7 = 0.714"),
            ("Vs. 8 major planets:", "\\text{Far higher than Mercury (}e = 0.206\\text{)}"),
        ],
        row_h=64.0,
        eq_size=11.1,
    )
    return c


def nao2018_p3_sol() -> GGBCanvas:
    """Main-sequence lifetimes t_{MS} = 10 Gyr (M/M_sun)^(-2.5) across 0.1–10 M_sun (Short Q3)."""
    c = GGBCanvas(width=900, height=465, theme="ggb_match", title="USAAAO NAO 2018 Q3 — Main-Sequence Lifetime Scaling t_{MS} ∝ M^{-2.5}")
    p = Plot2D(
        c, rect=(78, 48, 462, 354),
        xlim=(-1.2, 1.3), ylim=(-2.0, 4.0),
        xlabel="log₁₀(M / M_☉)",
        ylabel="log₁₀(t_{MS} / Gyr)",
        xticks=[-1.0, -0.5, 0.0, 0.5, 1.0],
        yticks=[-2, -1, 0, 1, 2, 3, 4],
        title="Mass–Lifetime Scaling: t_{MS} = 10 Gyr · (M / M_☉)^{-2.5}",
    )
    lm = np.linspace(-1.15, 1.20, 200)
    lt = 1.0 - 2.5 * lm
    p.curve(lm, lt, color="blue", width=2.8)

    # Age of Universe horizontal line (13.8 Gyr -> log10 = 1.14)
    p.hline(math.log10(13.8), color="teal", dash="5,4", width=1.6)
    c.label(*p.pt(0.68, 1.34), "Age of Universe (13.8 Gyr)", color="teal", size=9.8, bold=True, anchor="middle")

    p.marker(-1.0, 3.5, label="0.1 M_☉: 3160 Gyr", color="crimson", r=5.8, offset=(72, -12), label_size=10.4)
    p.marker(0.0, 1.0, label="1.0 M_☉ (Sun): 10 Gyr", color="amber", r=5.6, offset=(-82, 18), label_size=10.4)
    p.marker(1.0, -1.5, label="10 M_☉: 31.6 Myr", color="purple", r=5.8, offset=(-72, -16), label_size=10.4)

    c.label(*p.pt(-0.46, 2.58), "Slope = −2.5", color="blue", size=10.4, bold=True, anchor="start")

    info_card(
        c, 558.0, 56.0, 322.0, "Stellar Lifetimes",
        [
            ("Fuel / Burn-rate scaling:", "t_{MS} \\propto M / L \\propto M / M^{3.5} = M^{-2.5}"),
            ("0.1 M_☉ red dwarf:", "t_{MS} = 10(0.1)^{-2.5} = 3160\\text{ Gyr}"),
            ("1.0 M_☉ Sun benchmark:", "t_\\odot = 10\\text{ Gyr}"),
            ("10 M_☉ massive B star:", "t_{MS} = 10(10)^{-2.5} = 31.6\\text{ Myr}"),
        ],
        row_h=64.0,
        eq_size=11.1,
    )
    return c


def nao2018_p4_sol() -> GGBCanvas:
    """VLA 36.4 km radio baseline at λ = 1 m vs. 2.0 cm optical aperture at 5500 Å (Short Q4)."""
    c = GGBCanvas(width=900, height=465, theme="ggb_match", title="USAAAO NAO 2018 Q4 — Iso-Resolution Line: 36.4 km VLA vs. 2.0 cm Optical Lens")
    p = Plot2D(
        c, rect=(78, 48, 462, 354),
        xlim=(-7.0, 0.8), ylim=(-2.5, 5.2),
        xlabel="log₁₀(Wavelength λ / m)",
        ylabel="log₁₀(Aperture or Baseline D / m)",
        xticks=[-7, -6, -5, -4, -3, -2, -1, 0],
        yticks=[-2, -1, 0, 1, 2, 3, 4, 5],
        title="Constant Angular Resolution: D / λ = 3.64 × 10⁴  (θ ≈ 6.9'')",
    )
    ll = np.linspace(-6.8, 0.6, 200)
    ld = ll + math.log10(36400.0)
    p.curve(ll, ld, color="blue", width=2.8)

    # Mark optical (550 nm -> D = 2.0 cm) and VLA radio (1 m -> D = 36.4 km)
    l_opt = math.log10(5.5e-7)   # -6.26
    d_opt = math.log10(0.02002)  # -1.70
    l_rad = 0.0
    d_rad = math.log10(36400.0)  # 4.56

    p.marker(l_opt, d_opt, label="Optical (5500 Å, D = 2.0 cm)", color="teal", r=5.8, offset=(96, -16), label_size=10.2)
    p.marker(l_rad, d_rad, label="VLA Radio (1 m, D = 36.4 km)", color="crimson", r=5.8, offset=(-96, 18), label_size=10.2)

    # Dotted ratio brackets showing 1.82e6 factor in BOTH lambda and D!
    p1 = p.pt(l_opt, d_opt)
    p2 = p.pt(l_rad, d_opt)
    p3 = p.pt(l_rad, d_rad)
    c.dashed(p1, p2, color="muted", width=1.4, dash="4,3")
    c.dashed(p2, p3, color="muted", width=1.4, dash="4,3")
    c.label((p1[0] + p2[0]) / 2, p2[1] + 16, "λ increases by 1.82 × 10⁶", color="muted", size=9.8, anchor="middle")
    c.label(p2[0] - 8, (p2[1] + p3[1]) / 2, "D × 1.82×10⁶", color="muted", size=9.6, anchor="end")

    info_card(
        c, 558.0, 56.0, 322.0, "Diffraction Scaling",
        [
            ("Match resolution θ ∝ λ/D:", "\\lambda_{opt} / D_{opt} = \\lambda_{radio} / D_{radio}"),
            ("VLA radio parameters:", "\\lambda = 1\\text{ m},\\quad D = 36.4\\text{ km}"),
            ("Visible light (5500 Å):", "\\lambda_{opt} = 5.50 \\times 10^{-7}\\text{ m}"),
            ("Equivalent optical lens:", "D_{opt} = 36.4\\text{ km} \\times 5.5\\times 10^{-7} = 2.0\\text{ cm}"),
        ],
        row_h=64.0,
        eq_size=10.8,
    )
    return c


def nao2018_p5_sol() -> GGBCanvas:
    """Telescope focal ratio f/8 from D = 20 cm, M = 160×, f_e = 10 mm (Short Q5)."""
    c = GGBCanvas(width=900, height=445, theme="ggb_match", title="USAAAO NAO 2018 Q5 — 20 cm Telescope f/8 Ray Diagram (160×)")
    opt = Optics2D(c, x0=36.0, x1=538.0, axis_y=224.0)
    x_obj = 122.0
    x_foc = 394.0
    x_eye = 458.0

    opt.draw_thin_lens(x_obj, half_h=102.0, f=0.0, label="Objective (D = 200 mm)", color="blue")
    opt.draw_thin_lens(x_eye, half_h=44.0, f=x_eye - x_foc, label="Eyepiece (f_e = 10 mm)", color="teal")
    c.point(x_foc, 224.0, label="Focus", color="crimson", r=4.2, offset=(0, 22), avoid_collisions=False, label_size=10.6)

    # Shaded f/8 converging light cone
    c.polygon([(x_obj, 144), (x_foc, 224), (x_obj, 304)], stroke="none", fill="sky", fill_opacity=0.18, layer="fills")
    y_e_off = 80.0 * (x_eye - x_foc) / (x_foc - x_obj)
    c.polyline([(42, 144), (x_obj, 144), (x_foc, 224), (x_eye, 224 + y_e_off), (532, 224 + y_e_off)], stroke="blue", width=2.0)
    c.polyline([(42, 304), (x_obj, 304), (x_foc, 224), (x_eye, 224 - y_e_off), (532, 224 - y_e_off)], stroke="blue", width=2.0)

    c.label((x_obj + x_foc) / 2 - 14, 210, "f/8 Light Cone", color="blue", size=11.0, bold=True, anchor="middle")
    c.segment((x_obj, 360), (x_foc, 360), color="crimson", width=1.8)
    c.label((x_obj + x_foc) / 2, 380, "F = M f_e = 1600 mm", color="crimson", size=11.0, bold=True, anchor="middle")
    c.segment((x_foc, 360), (x_eye, 360), color="teal", width=1.8)
    c.label((x_foc + x_eye) / 2 + 12, 380, "10 mm", color="teal", size=10.4, bold=True, anchor="middle")

    info_card(
        c, 558.0, 56.0, 322.0, "Telescope Focal Ratio",
        [
            ("Aperture diameter:", "D = 20\\text{ cm} = 200\\text{ mm}"),
            ("Magnification relation:", "M = F / f_e = 160\\times,\\quad f_e = 10\\text{ mm}"),
            ("Objective focal length:", "F = 160 \\times 10\\text{ mm} = 1600\\text{ mm}"),
            ("Focal ratio (f-number):", "N = F / D = 1600 / 200 = 8\\; (f/8)"),
        ],
        row_h=64.0,
        eq_size=11.2,
    )
    return c


def nao2018_p6_sol() -> GGBCanvas:
    """Human body 310 K blackbody spectrum peaking in mid-IR at 9.35 μm (Short Q6)."""
    c = GGBCanvas(width=900, height=465, theme="ggb_match", title="USAAAO NAO 2018 Q6 — Human Body 310 K Planck Curve (λ_{peak} = 9.35 μm)")
    p = Plot2D(
        c, rect=(78, 48, 462, 354),
        xlim=(0.0, 32.0), ylim=(0.0, 1.15),
        xlabel="Wavelength λ (μm)",
        ylabel="Normalized Spectral Radiance B_λ / B_{max}",
        xticks=[0, 5, 10, 15, 20, 25, 30],
        yticks=[0.0, 0.25, 0.5, 0.75, 1.0],
        title="310 K Human Body Blackbody Spectrum vs. Visible Window",
    )
    h, cc, kB = 6.62607e-34, 2.99792e8, 1.38065e-23
    lam_um = np.linspace(0.4, 32.0, 400)
    lam_m = lam_um * 1e-6
    x = np.clip(h * cc / (lam_m * kB * 310.0), 1e-6, 500.0)
    B = (2 * h * cc ** 2 / lam_m ** 5) / np.expm1(x)
    B_norm = B / float(np.max(B))

    # Visible window band (0.38–0.75 μm — razor-thin strip at far left!)
    p.fill_between(np.array([0.38, 0.75]), np.array([1.15, 1.15]), 0.0, fill="green_fill", fill_opacity=0.65)
    p.fill_between(lam_um, B_norm, 0.0, fill="red", fill_opacity=0.14)
    p.curve(lam_um, B_norm, color="crimson", width=2.6)

    p.marker(9.35, 1.0, label="Wien Peak: 9.35 μm (Mid-IR)", color="crimson", r=5.4, offset=(96, -8), label_size=10.4)
    c.vector(p.pt(4.5, 0.78), p.pt(0.85, 0.78), color="green", width=2.0)
    c.label(*p.pt(4.8, 0.80), "Visible (0.38–0.75 μm): B_λ ≈ 0", color="green", size=10.0, bold=True, anchor="start")
    c.label(*p.pt(18.5, 0.56), "Thermal Infrared Emission", color="crimson", size=10.2, bold=True, anchor="middle")

    info_card(
        c, 558.0, 56.0, 322.0, "Human Blackbody Radiation",
        [
            ("Body temp & skin area:", "T = 310\\text{ K (37}^\\circ\\text{C)},\\quad A = 1.4\\text{ m}^2"),
            ("Stefan–Boltzmann power:", "L = A\\sigma T^4 = 733\\text{ W (gross)}"),
            ("Wien's peak wavelength:", "\\lambda_{peak} = b / 310\\text{ K} = 9.35\\,\\mu\\text{m}"),
            ("Invisible to human eyes:", "9.35\\,\\mu\\text{m} \\gg 0.38\\text{–}0.75\\,\\mu\\text{m (Visible)}"),
        ],
        row_h=64.0,
        eq_size=11.0,
    )
    return c


def nao2018_p7_desc() -> GGBCanvas:
    """Vernal equinox noon shadow setup (S = H) (Short Q7)."""
    c = GGBCanvas(width=900, height=430, theme="ggb_match", title="USAAAO NAO 2018 Q7 — Vertical Rod & Equal-Length Noon Shadow Setup")
    base = (210.0, 322.0)
    top = (210.0, 146.0)
    tip = (386.0, 322.0)

    c.segment((84, 322), (484, 322), color="black", width=2.2)
    c.segment(base, top, color="blue", width=4.0)
    c.segment(base, tip, color="crimson", width=3.2)
    c.right_angle(base, top, tip, size=14.0, color="muted")
    # Sunlight ray passing over rod tip to shadow tip
    c.dashed((top[0] - 80, top[1] - 80), tip, color="amber", width=2.0, dash="5,4")
    c.body(top[0] - 92, top[1] - 92, 16.0, kind="sun", label="Noon Sun\n(Mar 21)", label_offset=(64, -6))
    c.angle_arc(tip, base, top, r=46.0, label="h", color="teal", fill_opacity=0.20)

    c.label(190, 234, "Rod H", color="blue", size=11.8, bold=True, anchor="end")
    c.label(298, 344, "Shadow S = H", color="crimson", size=11.8, bold=True, anchor="middle")

    info_card(
        c, 558.0, 62.0, 322.0, "Equinox Gnomon Setup",
        [
            ("Date (Vernal Equinox):", "\\text{March 21} \\; (\\delta_\\odot = 0^\\circ)"),
            ("Time of measurement:", "\\text{True local noon (meridian transit)}"),
            ("Observed geometry:", "\\text{Shadow length } S = \\text{Rod height } H"),
            ("Find:", "\\text{Geographic latitude(s) } \\phi"),
        ],
        row_h=64.0,
        eq_size=11.2,
    )
    return c


def nao2018_p7_sol() -> GGBCanvas:
    """Vernal equinox noon shadow h = 45° on Earth meridian → φ = ±45° (Short Q7)."""
    c = GGBCanvas(width=900, height=465, theme="ggb_match", title="USAAAO NAO 2018 Q7 — Equinox Meridian Geometry (φ = 45° N or 45° S)")
    cx, cy = 282.0, 232.0
    R = 138.0

    # Parallel equatorial solar rays from the right (δ_sun = 0°)
    for dy in (-104, -52, 0, 52, 104):
        c.vector((512, cy + dy), (446, cy + dy), color="gold", width=2.0)
    c.label(480, cy - 122, "Equinox Sun", color="amber", size=11.2, bold=True, anchor="middle")
    c.label(480, cy - 106, "(δ_☉ = 0°)", color="amber", size=10.2, anchor="middle")

    # Earth circle, equator, spin axis
    c.circle(cx, cy, R, stroke="blue", fill="sky", fill_opacity=0.22, width=2.2, layer="fills")
    c.dashed((cx - R - 20, cy), (cx + R + 24, cy), color="teal", width=1.6, dash="5,4")
    c.dashed((cx, cy - R - 24), (cx, cy + R + 24), color="black", width=1.5, dash="4,4")
    c.label(cx, cy - R - 30, "N Pole", color="black", size=10.4, bold=True, anchor="middle")
    c.label(cx - R - 26, cy + 4, "Eq.", color="teal", size=10.4, bold=True, anchor="end")

    # Mark BOTH symmetric solutions: +45° N and -45° S!
    for sgn, lbl, col in [(1, "45° N", "crimson"), (-1, "45° S", "purple")]:
        rad = math.radians(45.0 * sgn)
        px, py = cx + R * math.cos(rad), cy - R * math.sin(rad)
        c.segment((cx, cy), (px, py), color=col, width=2.2)
        # Local vertical (Zenith extension) & horizontal tangent
        zx, zy = cx + (R + 46) * math.cos(rad), cy - (R + 46) * math.sin(rad)
        c.vector((px, py), (zx, zy), color=col, width=2.0)
        # Sun ray arriving at (px, py) from +x
        c.segment((px, py), (px + 54, py), color="amber", width=2.0, dash="4,3")
        c.angle_arc((cx, cy), (cx + R, cy), (px, py), r=46.0, label="45^\\circ", color=col, fill_opacity=0.18)
        c.point(px, py, label=lbl, color=col, r=5.4, offset=(-34, -14 * sgn), avoid_collisions=False, label_size=11.0)
        c.label(zx + 8, zy - 4 * sgn, "Z (z = 45°)", color=col, size=9.8, bold=True, anchor="start")

    c.label(282, 424, "Both 45° N and 45° S give noon altitude h = 90° − |φ| = 45° (tan h = 1)", color="black", size=10.6, bold=True, anchor="middle")

    info_card(
        c, 558.0, 56.0, 322.0, "Equinox Noon Latitude",
        [
            ("Gnomon shadow ratio:", "\\tan h = H / S = 1 ⇒ h = 45^\\circ"),
            ("Vernal Equinox (Mar 21):", "\\delta_\\odot = 0^\\circ"),
            ("Noon zenith distance:", "z = 90^\\circ - h = |\\phi - \\delta_\\odot| = |\\phi|"),
            ("Two symmetric latitudes:", "\\phi = \\pm 45^\\circ\\; (45^\\circ\\text{ N or } 45^\\circ\\text{ S})"),
        ],
        row_h=64.0,
        eq_size=11.2,
    )
    return c


def nao2018_p8_sol() -> GGBCanvas:
    """Proton–deuterium fusion reaction ²H + ¹H → ³He + γ (5.50 MeV) (Short Q8)."""
    c = GGBCanvas(width=900, height=455, theme="ggb_match", title="USAAAO NAO 2018 Q8 — pp-I Chain Reaction: d + p → ³He + γ (5.50 MeV)")

    # Top-left: Nuclear collision schematic
    draw_box(c, 26, 28, 504, 214, stroke="card_stroke", fill="card_fill", fill_opacity=0.82)
    c.label(278, 52, "Second Step of the Solar Proton–Proton (pp-I) Chain", color="black", size=12.2, bold=True, anchor="middle")

    # Deuterium (p + n) on left
    c.circle(92, 132, 15.0, stroke="crimson", fill="red", fill_opacity=0.35, width=2.0)
    c.label(92, 136, "p", color="crimson", size=11.2, bold=True, anchor="middle")
    c.circle(118, 132, 15.0, stroke="muted", fill="card_fill", fill_opacity=0.95, width=2.0)
    c.label(118, 136, "n", color="black", size=11.2, bold=True, anchor="middle")
    c.label(105, 168, "²H (Deuterium)", color="black", size=10.6, bold=True, anchor="middle")
    c.label(105, 184, "2.01410 u", color="muted", size=9.8, anchor="middle")

    c.label(162, 138, "+", color="black", size=18.0, bold=True, anchor="middle")

    # Proton (¹H)
    c.circle(206, 132, 15.0, stroke="crimson", fill="red", fill_opacity=0.35, width=2.0)
    c.label(206, 136, "p", color="crimson", size=11.2, bold=True, anchor="middle")
    c.label(206, 168, "¹H (Proton)", color="black", size=10.6, bold=True, anchor="middle")
    c.label(206, 184, "1.00783 u", color="muted", size=9.8, anchor="middle")

    # Reaction arrow
    c.vector((238, 132), (304, 132), color="blue", width=2.8)
    c.label(271, 120, "Fusion", color="blue", size=10.4, bold=True, anchor="middle")

    # Helium-3 (2p + n)
    c.circle(344, 122, 15.0, stroke="crimson", fill="red", fill_opacity=0.35, width=2.0)
    c.label(344, 126, "p", color="crimson", size=11.0, bold=True, anchor="middle")
    c.circle(372, 122, 15.0, stroke="crimson", fill="red", fill_opacity=0.35, width=2.0)
    c.label(372, 126, "p", color="crimson", size=11.0, bold=True, anchor="middle")
    c.circle(358, 146, 15.0, stroke="muted", fill="card_fill", fill_opacity=0.95, width=2.0)
    c.label(358, 150, "n", color="black", size=11.0, bold=True, anchor="middle")
    c.label(358, 182, "³He", color="black", size=10.8, bold=True, anchor="middle")
    c.label(358, 198, "3.01603 u", color="muted", size=9.8, anchor="middle")

    # Wavy gamma-ray photon exiting upper right
    t_w = np.linspace(0.0, 1.0, 60)
    wx = 408.0 + 92.0 * t_w
    wy = 128.0 - 16.0 * t_w + 6.0 * np.sin(8.0 * math.pi * t_w)
    c.polyline(list(zip(wx, wy)), stroke="amber", width=2.4)
    c.vector((wx[-4], wy[-4]), (wx[-1] + 6, wy[-1] - 1), color="amber", width=2.4)
    c.label(454, 96, "γ Photon", color="amber", size=11.2, bold=True, anchor="middle")
    c.label(454, 152, "Q = 5.50 MeV", color="crimson", size=11.2, bold=True, anchor="middle")

    # Bottom-left: Mass-energy conservation balance bar
    draw_box(c, 26, 260, 504, 162, stroke="card_stroke", fill="card_fill", fill_opacity=0.82)
    c.label(278, 286, "Mass Defect Converted to Gamma-Ray Energy (E = Δm c²)", color="black", size=11.6, bold=True, anchor="middle")
    bx0, bw = 54.0, 448.0
    draw_box(c, bx0, 306, bw, 32, stroke="blue", fill="sky", fill_opacity=0.30, width=1.8)
    c.label(bx0 + bw / 2, 327, "Initial Mass: m_d + m_H = 3.02193 u", color="blue", size=10.8, bold=True, anchor="middle")
    # Final mass (99.8% width shown schematically with exaggerated Δm red slice for visibility)
    draw_box(c, bx0, 354, bw * 0.78, 32, stroke="teal", fill="teal", fill_opacity=0.22, width=1.8)
    draw_box(c, bx0 + bw * 0.78, 354, bw * 0.22, 32, stroke="crimson", fill="red", fill_opacity=0.28, width=1.8)
    c.label(bx0 + bw * 0.39, 375, "Final ³He Mass: 3.01603 u", color="teal", size=10.6, bold=True, anchor="middle")
    c.label(bx0 + bw * 0.89, 375, "Δm = 0.00590 u", color="crimson", size=9.8, bold=True, anchor="middle")
    c.label(278, 408, "(Δm slice exaggerated for visibility: 0.195% of mass converted to energy)", color="muted", size=9.6, anchor="middle")

    info_card(
        c, 552.0, 52.0, 328.0, "pp-Chain Fusion Energy",
        [
            ("Reaction:", "^2\\text{H} + ^1\\text{H} \\to ^3\\text{He} + \\gamma"),
            ("Mass defect Δm (u):", "2.01410 + 1.00783 - 3.01603 = 0.00590\\text{ u}"),
            ("Mass defect (kg):", "\\Delta m = 9.797 \\times 10^{-30}\\text{ kg}"),
            ("Energy E = Δm c²:", "E = 8.805 \\times 10^{-13}\\text{ J} = 5.50\\text{ MeV}"),
        ],
        row_h=66.0,
        eq_size=11.0,
    )
    return c


def nao2018_p9_sol() -> GGBCanvas:
    """Solar wind proton ram-pressure force on the Moon (1.36 × 10⁴ N) (Short Q9)."""
    c = GGBCanvas(width=900, height=445, theme="ggb_match", title="USAAAO NAO 2018 Q9 — Solar Wind Ram-Pressure Force on the Moon")
    mx, my = 398.0, 224.0
    rm = 78.0

    # Cylindrical volume swept in Δt: A * (v Δt)
    draw_box(c, 124, my - rm, 186, 2 * rm, stroke="teal", fill="sky", fill_opacity=0.14, width=1.6)
    c.label(217, my - rm - 12, "Swept volume V = (π R_m²) v Δt", color="teal", size=10.6, bold=True, anchor="middle")

    # Incoming solar-wind proton flux vectors
    for dy in (-58, -28, 0, 28, 58):
        c.vector((56, my + dy), (308, my + dy), color="crimson", width=2.0)
    c.label(84, my - 88, "Solar Wind (H⁺)", color="crimson", size=11.2, bold=True, anchor="middle")
    c.label(217, my + rm + 22, "v = 300 km/s,   n = 10 cm⁻³ = 10⁷ m⁻³", color="crimson", size=10.6, bold=True, anchor="middle")

    # Moon (airless, unmagnetized — absorbs incoming protons inelastically)
    c.circle(mx, my, rm, stroke="black", fill="card_fill", fill_opacity=0.95, width=2.2)
    c.segment((mx - rm, my - rm), (mx - rm, my + rm), color="blue", width=3.0)
    c.segment((mx, my), (mx, my - rm), color="blue", width=1.8)
    c.label(mx + 4, my - rm / 2 - 4, "R_m = 1737 km", color="blue", size=9.4, bold=True, anchor="middle")
    c.label(mx + 8, my + 24, "Moon", color="black", size=12.4, bold=True, anchor="middle")
    c.label(mx + 8, my + 42, "(no magnetosphere)", color="muted", size=9.6, anchor="middle")
    c.label(mx - rm - 10, my + rm + 42, "Projected area A = π R_m²", color="blue", size=10.2, bold=True, anchor="middle")

    # Net ram-pressure force vector pushing Moon rightward
    c.vector((mx + rm + 4, my), (mx + rm + 58, my), color="crimson", width=3.0)
    c.label(mx + rm + 32, my - 14, "F_{ram}", color="crimson", size=11.4, bold=True, anchor="middle")

    info_card(
        c, 558.0, 56.0, 322.0, "Ram-Pressure Force",
        [
            ("Proton arrival rate:", "dN / dt = n A v,\\quad A = \\pi R_m^2"),
            ("Inelastic momentum transfer:", "\\Delta p = m_p v\\text{ per proton}"),
            ("Ram-pressure force:", "F = (\\pi R_m^2)\\, n m_p v^2"),
            ("Force on Moon:", "F = 1.36 \\times 10^4\\text{ N } (\\approx 1.4\\text{ tf})"),
        ],
        row_h=64.0,
        eq_size=11.2,
    )
    return c


def nao2018_p10_sol() -> GGBCanvas:
    """Total solar power intercepted by Mars (2.12 × 10¹⁶ W) (Short Q10)."""
    c = GGBCanvas(width=900, height=445, theme="ggb_match", title="USAAAO NAO 2018 Q10 — Solar Flux Shell & Power Intercepted by Mars")
    sx, sy = 104.0, 224.0
    mx, my = 434.0, 224.0
    r_s = 40.0
    r_m = 34.0

    # Spherical irradiance shell at d = 2.28e11 m
    c.arc(sx, sy, mx - sx, -34, 34, stroke="gold", width=1.8, dash="5,4")
    c.label(358, 92, "Spherical flux shell 4π d²", color="amber", size=10.8, bold=True, anchor="middle")

    c.body(sx, sy, r_s, kind="sun", label="Sun", label_offset=(0, 56))
    c.label(sx, sy + 72, "L_☉ = 3.828×10²⁶ W", color="muted", size=9.6, anchor="middle")

    # Parallel sunlight intercepted by Mars disk
    for dy in (-24, 0, 24):
        c.vector((sx + r_s + 14, sy + dy), (mx - r_m - 10, my + dy), color="gold", width=2.2)
    c.label(264, 174, "F_{Mars} = L_☉ / (4π d²) = 586.0 W/m²", color="amber", size=10.8, bold=True, anchor="middle")

    # Mars + projected cross-section pi R_{Mars}^2
    c.circle(mx, my, r_m, stroke="crimson", fill="red", fill_opacity=0.25, width=2.2)
    c.segment((mx - r_m, my - r_m), (mx - r_m, my + r_m), color="blue", width=3.0)
    c.label(mx, my + 4, "Mars", color="crimson", size=11.4, bold=True, anchor="middle")
    c.label(mx, my + r_m + 22, "R_{Mars} = 3.39 × 10⁶ m", color="crimson", size=10.2, bold=True, anchor="middle")
    c.label(mx - 12, my + r_m + 38, "Disk area A = π R_{Mars}²", color="blue", size=10.0, anchor="middle")

    c.segment((sx, 364), (mx, 364), color="black", width=1.6)
    c.label((sx + mx) / 2, 384, "d = 2.28 × 10¹¹ m  (1.52 AU)", color="black", size=11.0, bold=True, anchor="middle")

    info_card(
        c, 558.0, 56.0, 322.0, "Solar Power on Mars",
        [
            ("Solar irradiance at Mars:", "F_{Mars} = L_\\odot / (4\\pi d^2) = 586.0\\text{ W/m}^2"),
            ("Projected circular disk:", "A_{Mars} = \\pi R_{Mars}^2 = 3.610 \\times 10^{13}\\text{ m}^2"),
            ("Intercepted solar power:", "P_{Mars} = F_{Mars} A_{Mars} = L_\\odot (R_{Mars}/2d)^2"),
            ("Exact power:", "P_{Mars} = 2.12 \\times 10^{16}\\text{ W (J/s)}"),
        ],
        row_h=64.0,
        eq_size=10.9,
    )
    return c


def nao2018_p11_sol() -> GGBCanvas:
    """Virialization luminosity of collapsing flat-rotation-curve disk galaxy (Short Q11)."""
    c = GGBCanvas(width=920, height=475, theme="ggb_match", title="USAAAO NAO 2018 Q11 — Virialization Energy Dissipation & Flat Rotation Curve")

    # Top-left: Energy transition diagram (Just-Bound E=0 -> Virialized E = -K_f)
    draw_box(c, 26, 24, 502, 206, stroke="card_stroke", fill="card_fill", fill_opacity=0.82)
    c.label(277, 46, "Virialization Energy Budget (E_{rad} = E_i − E_f = E_{kin,f})", color="black", size=11.8, bold=True, anchor="middle")
    y_zero = 128.0
    c.dashed((46, y_zero), (508, y_zero), color="black", width=1.4, dash="5,4")
    c.label(52, y_zero - 6, "E = 0", color="black", size=9.8, bold=True, anchor="start")

    # Initial state bars (K_i = +|U_i|, U_i = -|U_i| => E_i = 0)
    draw_box(c, 92, y_zero - 52, 46, 52, stroke="blue", fill="sky", fill_opacity=0.35, width=1.6)
    draw_box(c, 144, y_zero, 46, 52, stroke="purple", fill="purple", fill_opacity=0.22, width=1.6)
    c.label(115, y_zero - 58, "+K_i", color="blue", size=9.8, bold=True, anchor="middle")
    c.label(167, y_zero + 66, "U_i", color="purple", size=9.8, bold=True, anchor="middle")
    c.label(141, 214, "Initial: E_i = 0", color="black", size=10.2, bold=True, anchor="middle")

    # Transition arrow showing radiated energy
    c.vector((210, 108), (294, 108), color="crimson", width=2.8)
    c.label(252, 92, "Radiates E_{rad}", color="crimson", size=10.4, bold=True, anchor="middle")
    c.label(252, 124, "2.71×10⁵² J", color="crimson", size=9.8, bold=True, anchor="middle")
    c.label(252, 138, "(in 500 Myr)", color="muted", size=9.4, anchor="middle")

    # Final virialized bars (K_f = +1/2 |U_f|, U_f = -2 K_f => E_f = -K_f)
    draw_box(c, 316, y_zero - 42, 44, 42, stroke="blue", fill="sky", fill_opacity=0.35, width=1.6)
    draw_box(c, 366, y_zero, 44, 84, stroke="purple", fill="purple", fill_opacity=0.22, width=1.6)
    draw_box(c, 422, y_zero, 44, 42, stroke="teal", fill="teal", fill_opacity=0.28, width=1.8)
    c.label(338, y_zero - 48, "+K_f", color="blue", size=9.8, bold=True, anchor="middle")
    c.label(388, y_zero + 96, "U_f = −2 K_f", color="purple", size=9.6, bold=True, anchor="middle")
    c.label(444, y_zero + 56, "E_f = −K_f", color="teal", size=9.8, bold=True, anchor="middle")

    # Bottom-left: Flat rotation curve v(r) = 220 km/s out to R_{max} = 50 kpc
    p = Plot2D(
        c, rect=(74, 256, 454, 162),
        xlim=(0.0, 58.0), ylim=(0.0, 270.0),
        xlabel="Galactocentric Radius r (kpc)",
        ylabel="v_{circ} (km/s)",
        xticks=[0, 10, 20, 30, 40, 50],
        yticks=[0, 110, 220],
        title="Idealized Flat Rotation Curve (Cutoff at R_{max} = 50 kpc)",
    )
    p.fill_between(np.array([0.0, 50.0]), np.array([220.0, 220.0]), 0.0, fill="sky", fill_opacity=0.18)
    p.curve(np.array([0.0, 50.0]), np.array([220.0, 220.0]), color="blue", width=2.8)
    p.vline(50.0, color="crimson", dash="4,4", width=1.8)
    p.marker(50.0, 220.0, label="R_{max} = 50 kpc (M = 5.63×10¹¹ M_☉)", color="crimson", r=5.0, offset=(-126, 20), label_size=9.8)

    info_card(
        c, 548.0, 42.0, 350.0, "Galaxy Collapse Luminosity",
        [
            ("Enclosed mass at 50 kpc:", "M = v_{circ}^2 R_{max} / G = 5.63 \\times 10^{11}\\,M_\\odot"),
            ("Virial radiated energy:", "E_{rad} = E_{kin,f} = (1/2) M v_{circ}^2"),
            ("Total binding energy:", "E_{rad} = 2.71 \\times 10^{52}\\text{ J} \\; (2.71\\times 10^{59}\\text{ erg})"),
            ("Collapse time (500 Myr):", "t = 1.578 \\times 10^{16}\\text{ s}"),
            ("Mean luminosity:", "L = E_{rad} / t = 4.48 \\times 10^9\\,L_\\odot"),
        ],
        row_h=62.0,
        eq_size=10.8,
    )
    return c


def nao2018_p12_sol() -> GGBCanvas:
    """WASP-14b transit density & eccentric RV geometry (Long Q1, sol only; P12_fig1-2 untouched)."""
    c = GGBCanvas(width=920, height=480, theme="ggb_match", title="USAAAO NAO 2018 Long Q1 — WASP-14b Orbit Orientation & Eccentric RV Fit")

    # Top-left: Top-down orbital orientation (e = 0.0964, ω = 254.9°, transit near periastron!)
    draw_box(c, 26, 24, 502, 186, stroke="card_stroke", fill="card_fill", fill_opacity=0.82)
    c.label(277, 46, "WASP-14b Orbit Geometry (e = 0.0964, ω = 254.9°, i ≈ 90°)", color="black", size=11.4, bold=True, anchor="middle")
    fx, fy = 266.0, 132.0
    # Visual eccentricity 0.24 so asymmetry is clear, labeled with true e = 0.0964; Earth is DOWN (+y)
    orb = Orbit2D(c, fx=fx, fy=fy, a=58.0, e=0.24, omega_deg=254.9)
    orb.draw(stroke="blue", width=2.2)
    c.dashed((fx - 134, fy), (fx + 134, fy), color="muted", width=1.3, dash="4,3")
    c.label(fx + 138, fy + 4, "Sky plane", color="muted", size=9.4, anchor="start")
    c.body(fx, fy, 11.0, kind="sun", label="WASP-14", label_offset=(36, -12))
    p_per = orb.periapsis()
    c.point(p_per[0], p_per[1], label="Periastron (ω=254.9°)", color="crimson", r=4.8, offset=(-82, -10), avoid_collisions=False, label_size=9.8)
    # Transit point directly toward Earth (bottom: fx, fy + r)
    c.vector((fx, fy + 16), (fx, 198), color="teal", width=2.0)
    c.label(fx + 8, 194, "To Earth (Transit)", color="teal", size=9.8, bold=True, anchor="start")
    c.label(48, 82, "e = 0.0964\n(2.5× exag.)", color="muted", size=9.4, anchor="start")

    # Bottom-left: Exact Keplerian RV curve matching P12_fig2!
    p = Plot2D(
        c, rect=(78, 240, 450, 182),
        xlim=(0.0, 1.0), ylim=(-6.35, -3.70),
        xlabel="Orbital Phase (P = 2.2438 d)",
        ylabel="Stellar RV (km/s)",
        xticks=[0.0, 0.25, 0.5, 0.75, 1.0],
        yticks=[-6.0, -5.0, -4.0],
        title="Exact Eccentric RV Model (v_{cm} = −4.99, +0.97 / −1.02 km/s)",
    )
    e_val = 0.0964
    om = math.radians(254.9)
    K_val = 0.995
    v_cm = -4.99
    ph = np.linspace(0.0, 1.0, 360)
    M_a = 2.0 * math.pi * ph
    E_a = solve_kepler_E(M_a, e_val)
    nu_a = 2.0 * np.arctan2(math.sqrt(1 + e_val) * np.sin(E_a / 2), math.sqrt(1 - e_val) * np.cos(E_a / 2))
    vr = v_cm + K_val * (e_val * math.cos(om) + np.cos(nu_a + om))

    p.hline(v_cm, color="teal", dash="5,4", width=1.5)
    p.curve(ph, vr, color="blue", width=2.5)
    i_max = int(np.argmax(vr))
    i_min = int(np.argmin(vr))
    p.marker(float(ph[i_max]), float(vr[i_max]), label="−4.02 km/s (+0.97)", color="crimson", r=4.8, offset=(-48, -12), label_size=9.8)
    p.marker(float(ph[i_min]), float(vr[i_min]), label="−6.01 km/s (−1.02)", color="crimson", r=4.8, offset=(-70, 14), label_size=9.8)

    info_card(
        c, 548.0, 32.0, 350.0, "WASP-14b Results",
        [
            ("(a) Semi-major axis:", "a_p = 5.348 \\times 10^9\\text{ m} = 0.03575\\text{ AU}"),
            ("(b) Mass (K = 995 m/s):", "M_p = 1.382 \\times 10^{28}\\text{ kg} \\; (7.28\\,M_J)"),
            ("(b) Radius (Δm = 0.0102):", "R_p = R_* \\sqrt{0.00935} = 1.23\\,R_J"),
            ("(b) Mean density:", "\\rho_p = 4.87 \\times 10^3\\text{ kg/m}^3\\; (\\approx\\text{Earth!})"),
            ("(c) Eccentricity (ω = 254.9°):", "e = (-0.05) / (\\cos 254.9^\\circ \\times 1.99) = 0.0964"),
        ],
        row_h=64.0,
        eq_size=10.6,
    )
    return c


def nao2018_p13_desc() -> GGBCanvas:
    """Sualocin & Rotanev 3D interstellar triangle setup (Long Q2)."""
    c = GGBCanvas(width=900, height=445, theme="ggb_match", title="USAAAO NAO 2018 Long Q2 — Sun, Rotanev & Sualocin 3D Setup")
    # Triangle Sun(O) - Rotanev(R, 31 pc) - Sualocin(S, 78 pc); angle θ exaggerated to 18° for schematic clarity!
    pO = (86.0, 294.0)
    sc = 5.1  # 78 pc -> 398 px
    pS = (pO[0] + 78.0 * sc, pO[1] - 42.0)
    ang_ex = math.radians(20.0)
    pR = (pO[0] + 31.0 * sc * math.cos(ang_ex), pO[1] - 31.0 * sc * math.sin(ang_ex) - 16.0)

    c.polygon([pO, pR, pS], stroke="none", fill="sky", fill_opacity=0.14, layer="fills")
    c.segment(pO, pS, color="blue", width=2.2)
    c.segment(pO, pR, color="teal", width=2.2)
    c.segment(pR, pS, color="crimson", width=2.2, dash="5,4")

    c.angle_arc(pO, pS, pR, r=56.0, label="\\theta", color="blue", fill_opacity=0.20)
    c.angle_arc(pR, pO, pS, r=36.0, label="\\gamma", color="amber", fill_opacity=0.20)

    c.body(pO[0], pO[1], 11.0, kind="sun", label="Sun (O)", label_offset=(0, 28))
    c.body(pR[0], pR[1], 9.0, kind="star", label="Rotanev (R, 31 pc)", label_offset=(-24, -22))
    c.body(pS[0], pS[1], 11.0, kind="star", label="Sualocin (S, 78 pc)", label_offset=(-12, 28))
    c.label((pO[0] + pS[0]) / 2, pO[1] + 8, "d₁ = 78 pc", color="blue", size=11.0, bold=True, anchor="middle")
    c.label((pO[0] + pR[0]) / 2 - 14, (pO[1] + pR[1]) / 2 - 12, "d₂ = 31 pc", color="teal", size=10.6, bold=True, anchor="end")
    c.label((pR[0] + pS[0]) / 2 - 14, (pR[1] + pS[1]) / 2 - 18, "d₁₂ = ?", color="crimson", size=11.2, bold=True, anchor="middle")
    c.label(284, 388, "Schematic triangle (small angle θ exaggerated for visibility)", color="muted", size=10.0, anchor="middle")

    info_card(
        c, 558.0, 52.0, 322.0, "Delphinus Double Setup",
        [
            ("Sualocin (α Del):", "20^h 39.6^m,\\; +15^\\circ 54.7',\\; M_1 = -0.4"),
            ("Rotanev (β Del):", "20^h 37.5^m,\\; +14^\\circ 35.7',\\; M_2 = +1.6"),
            ("Distances from Sun:", "d_1 = 78\\text{ pc},\\quad d_2 = 31\\text{ pc}"),
            ("Find (a)–(d):", "\\theta,\\; d_{12},\\; \\angle ORS\\; (\\gamma),\\; F_{Sual}/F_\\odot"),
        ],
        row_h=64.0,
        eq_size=10.8,
    )
    return c


def nao2018_p13_sol() -> GGBCanvas:
    """Sualocin & Rotanev exact 3D triangle (θ=1.41°, d₁₂=47.0 pc, γ=177.7°, F=53.7×) (Long Q2)."""
    c = GGBCanvas(width=920, height=475, theme="ggb_match", title="USAAAO NAO 2018 Long Q2 — Sualocin & Rotanev 3D Triangle & Sky Chart")

    # Top-left: Almost-collinear 3D triangle O - R - S (showing why γ = 177.66°!)
    draw_box(c, 26, 24, 502, 198, stroke="card_stroke", fill="card_fill", fill_opacity=0.82)
    c.label(277, 46, "Nearly Collinear 3D Alignment (θ = 1.41° ⇒ γ = 177.66°!)", color="black", size=11.6, bold=True, anchor="middle")
    pO = (68.0, 152.0)
    sc = 5.15  # 78 pc -> 402 px
    pS = (pO[0] + 78.0 * sc, 152.0)
    # Exaggerate angle slightly from 1.41° to 9° so triangle interior is visibly distinct
    ang = math.radians(9.0)
    pR = (pO[0] + 31.0 * sc * math.cos(ang), 152.0 - 31.0 * sc * math.sin(ang))

    c.polygon([pO, pR, pS], stroke="none", fill="gold_fill", fill_opacity=0.25, layer="fills")
    c.segment(pO, pS, color="blue", width=2.0)
    c.segment(pO, pR, color="teal", width=2.4)
    c.segment(pR, pS, color="crimson", width=2.4)
    c.angle_arc(pR, pO, pS, r=24.0, label="\\gamma = 177.7^\\circ", color="amber", fill_opacity=0.24)

    c.body(pO[0], pO[1], 9.0, kind="sun", label="Sun (O)", label_offset=(0, 24))
    c.body(pR[0], pR[1], 8.0, kind="star", label="Rotanev (R)", label_offset=(-8, -22))
    c.body(pS[0], pS[1], 9.5, kind="star", label="Sualocin (S)", label_offset=(-12, 26))
    c.label((pO[0] + pR[0]) / 2 - 4, (pO[1] + pR[1]) / 2 - 14, "31 pc", color="teal", size=10.2, bold=True, anchor="end")
    c.label((pR[0] + pS[0]) / 2 + 8, (pR[1] + pS[1]) / 2 - 16, "d₁₂ = 47.02 pc", color="crimson", size=10.4, bold=True, anchor="middle")
    c.label((pO[0] + pS[0]) / 2 - 42, 184, "d₁ = 78 pc (θ = 1.41° — 6× exag.)", color="blue", size=9.8, bold=True, anchor="middle")
    c.label(277, 206, "At Rotanev: Sun and Sualocin appear nearly opposite in the sky!", color="amber", size=10.0, bold=True, anchor="middle")

    # Bottom-left: Exact sky chart in Delphinus
    p = Plot2D(
        c, rect=(78, 254, 448, 162),
        xlim=(310.3, 309.0), ylim=(14.0, 16.5),
        xlabel="Right Ascension α (degrees)   [← East]",
        ylabel="Declination δ (°)",
        xticks=[310.2, 309.9, 309.6, 309.3, 309.0],
        yticks=[14.5, 15.0, 15.5, 16.0],
        title="Sky Separation on Earth (Δα = 0.525°, Δδ = 1.317°)",
    )
    p1 = p.pt(309.900, 15.9117)
    p2 = p.pt(309.375, 14.5950)
    c.segment(p1, p2, color="crimson", width=2.4)
    p.marker(309.900, 15.9117, label="Sualocin (M = −0.4)", color="blue", r=5.4, offset=(76, 4), label_size=10.0)
    p.marker(309.375, 14.5950, label="Rotanev (M = +1.6)", color="teal", r=5.2, offset=(-74, -6), label_size=10.0)
    c.label((p1[0] + p2[0]) / 2 + 12, (p1[1] + p2[1]) / 2 + 4, "θ = 1.411°", color="crimson", size=10.4, bold=True, anchor="start")

    info_card(
        c, 548.0, 38.0, 350.0, "3D Geometry & Flux Ratio",
        [
            ("(a) Spherical separation:", "\\theta = 1.411^\\circ\\; (84.6')"),
            ("(b) Planar law of cosines:", "d_{12} = \\sqrt{78^2 + 31^2 - 2(78)(31)\\cos\\theta} = 47.02\\text{ pc}"),
            ("(c) Angle Sun–Rot.–Sual.:", "\\cos\\gamma = -0.99916 ⇒ \\gamma = 177.66^\\circ"),
            ("Luminosity of Sualocin:", "L_1 / L_\\odot = 10^{(4.83 - (-0.4))/2.5} = 123.6"),
            ("(d) Flux ratio on planet:", "F_{Sual}/F_\\odot = 123.6\\,(31 / 47.02)^2 = 53.7"),
        ],
        row_h=62.0,
        eq_size=10.6,
    )
    return c


def nao2018_p14_sol() -> GGBCanvas:
    """Cosmic nucleosynthesis H/He → ⁵⁶Fe binding energy curve & radiation T = 4.40 K (Long Q3)."""
    c = GGBCanvas(width=920, height=475, theme="ggb_match", title="USAAAO NAO 2018 Long Q3 — Nuclear Binding Energy Curve & Cosmic Fuel Budget")
    p = Plot2D(
        c, rect=(74, 48, 456, 362),
        xlim=(0.0, 240.0), ylim=(0.0, 10.2),
        xlabel="Mass Number A (Nucleons)",
        ylabel="Binding Energy per Nucleon B/A (MeV)",
        xticks=[0, 40, 80, 120, 160, 200, 240],
        yticks=[0, 2, 4, 6, 8, 10],
        title="Nuclear Binding Energy Curve (¹H & ⁴He → ⁵⁶Fe)",
    )
    # Accurate empirical binding energy curve points
    A_pts = np.array([1, 2, 3, 4, 7, 12, 16, 20, 28, 40, 56, 80, 120, 160, 200, 238], dtype=float)
    BA_pts = np.array([0.0, 1.11, 2.57, 7.07, 5.61, 7.68, 7.98, 8.03, 8.45, 8.55, 8.79, 8.70, 8.50, 8.19, 7.90, 7.57])
    p.curve(A_pts, BA_pts, color="blue", width=2.5)

    # Highlight the two fusion jumps: 1H (0 -> 8.8 MeV) and 4He (7.1 -> 8.8 MeV)
    p.hline(8.79, color="crimson", dash="4,4", width=1.4)
    p.marker(1.0, 0.0, label="¹H (0 MeV, 75%)", color="teal", r=5.4, offset=(68, -14), label_size=10.2)
    p.marker(4.0, 7.07, label="⁴He (7.1 MeV, 25%)", color="amber", r=5.4, offset=(76, 12), label_size=10.2)
    p.marker(56.0, 8.79, label="⁵⁶Fe Peak (8.8 MeV)", color="crimson", r=6.0, offset=(58, -18), label_size=10.4)

    # Vertical energy-release arrows
    xH, yH0 = p.pt(14.0, 0.2)
    _, yFe = p.pt(14.0, 8.75)
    c.vector((xH, yH0), (xH, yFe), color="teal", width=2.2)
    c.label(xH + 8, (yH0 + yFe) / 2 + 12, "+8.8 MeV/N", color="teal", size=9.8, bold=True, anchor="start")

    xHe, yHe0 = p.pt(40.0, 7.10)
    _, yFe2 = p.pt(40.0, 8.75)
    c.vector((xHe, yHe0), (xHe, yFe2), color="amber", width=2.2)
    c.label(xHe + 8, (yHe0 + yFe2) / 2 + 24, "+1.7 MeV/N", color="amber", size=9.6, bold=True, anchor="start")

    c.label(*p.pt(150.0, 5.2), "Cosmic weighted average:", color="black", size=10.4, bold=True, anchor="middle")
    c.label(*p.pt(150.0, 4.3), "0.75(8.8) + 0.25(1.7) = 7.025 MeV/nucleon", color="crimson", size=10.2, bold=True, anchor="middle")

    info_card(
        c, 550.0, 38.0, 348.0, "Cosmic Iron-Fusion Budget",
        [
            ("Released energy density:", "u = (\\rho_b / m_p)(7.025\\text{ MeV}) = 2.83\\times 10^{-13}\\text{ J/m}^3"),
            ("(a) Blackbody temp (u=aT⁴):", "T = (u / a)^{1/4} = 4.40\\text{ K}"),
            ("(b) Wien peak wavelength:", "\\lambda_{peak} = 0.659\\text{ mm (Microwave / submm)}"),
            ("Stellar luminosity density:", "3\\times 10^8\\,L_\\odot/\\text{Mpc}^3 = 3.91\\times 10^{-33}\\text{ W/m}^3"),
            ("(c) Depletion timescale:", "t = u / L_V = 2290\\text{ Gyr} \\approx 165\\,t_0"),
        ],
        row_h=62.0,
        eq_size=10.5,
    )
    return c


# ===========================================================================
# 2019 NAO — 14 SVGs (3 desc + 11 sol); 4 official JPEGs (P5,6,10,11) preserved
# ===========================================================================


def nao2019_p1_sol() -> GGBCanvas:
    """Baryonic matter density scaling ρ_b(T) = ρ_{b0} (T/T_0)³ from 2.7 K to BBN 10¹⁰ K (Short Q1)."""
    c = GGBCanvas(width=900, height=465, theme="ggb_match", title="USAAAO NAO 2019 Q1 — Cosmic Baryon Density Scaling to BBN (21.2 kg/m³)")
    p = Plot2D(
        c, rect=(78, 48, 462, 354),
        xlim=(0.0, 10.6), ylim=(-30.0, 4.0),
        xlabel="log₁₀(T / K)",
        ylabel="log₁₀(ρ_b / [kg m⁻³])",
        xticks=[0, 2, 4, 6, 8, 10],
        yticks=[-28, -20, -12, -4, 0, 4],
        title="Baryon Density Scaling: ρ_b(T) = ρ_{b0} (T / T₀)³",
    )
    rho0 = 4.17e-28
    T0 = 2.7
    lT = np.linspace(math.log10(T0), 10.3, 200)
    lrho = math.log10(rho0) + 3.0 * (lT - math.log10(T0))
    p.curve(lT, lrho, color="blue", width=2.8)

    # Mark Today (2.7 K), Recombination (3000 K), and BBN (10^10 K)
    p.marker(math.log10(2.7), math.log10(rho0), label="Today (2.7 K, 4.2×10⁻²⁸)", color="teal", r=5.4, offset=(86, -12), label_size=10.0)
    lT_rec = math.log10(3000.0)
    lrho_rec = math.log10(rho0) + 3.0 * (lT_rec - math.log10(T0))
    p.marker(lT_rec, lrho_rec, label="Recombination (3000 K)", color="amber", r=4.8, offset=(82, 16), label_size=9.8)
    lrho_bbn = math.log10(rho0 * (1e10 / 2.7) ** 3)
    p.marker(10.0, lrho_bbn, label="BBN (10¹⁰ K, 21.2 kg/m³)", color="crimson", r=6.0, offset=(-90, 16), label_size=10.4)

    # Reference line for Earth sea-level air (~1.2 kg/m^3 -> log10 = 0.08)
    p.hline(0.08, color="muted", dash="4,4", width=1.4)
    c.label(*p.pt(2.6, 1.4), "Earth Air (~1.2 kg/m³)", color="muted", size=9.8, anchor="middle")
    c.label(*p.pt(6.2, -14.2), "Slope = +3  (ρ_b ∝ a⁻³ ∝ T³)", color="blue", size=10.2, bold=True, anchor="start")

    info_card(
        c, 558.0, 56.0, 322.0, "BBN Baryon Density",
        [
            ("Comoving baryon conservation:", "\\rho_b(a) = \\rho_{b0}\\,a^{-3}"),
            ("Photon redshift cooling:", "T(a) = T_0 / a ⇒ a^{-1} = T / T_0"),
            ("Eliminate scale factor a:", "\\rho_b(T) = \\rho_{b0}\\,(T / T_0)^3"),
            ("At BBN (T = 10¹⁰ K):", "\\rho_{b,BBN} = 4.17\\times 10^{-28}(10^{10}/2.7)^3 = 21.2\\text{ kg/m}^3"),
        ],
        row_h=64.0,
        eq_size=10.6,
    )
    return c


def nao2019_p2_desc() -> GGBCanvas:
    """Supermoon total lunar eclipse conical umbra setup (Short Q2)."""
    c = GGBCanvas(width=900, height=445, theme="ggb_match", title="USAAAO NAO 2019 Q2 — Sun–Earth–Moon Umbral Shadow Cone Setup")
    y0 = 224.0
    xS, rS = 84.0, 56.0
    xE, rE = 304.0, 24.0
    # Umbra apex where tangent from Sun top to Earth top meets axis
    x_ap = xE + rE * (xE - xS) / (rS - rE)  # 304 + 24*220/32 = 469 px
    xM = 382.0
    rU = rE * (x_ap - xM) / (x_ap - xE)

    # Umbra cone fill
    c.polygon([(xE, y0 - rE), (x_ap, y0), (xE, y0 + rE)], stroke="muted", fill="ink", fill_opacity=0.22, width=1.6, layer="fills")
    # Sun-Earth tangent rays defining umbra
    c.dashed((xS, y0 - rS), (x_ap, y0), color="amber", width=1.5, dash="5,4")
    c.dashed((xS, y0 + rS), (x_ap, y0), color="amber", width=1.5, dash="5,4")
    c.dashed((xS, y0), (506, y0), color="muted", width=1.2, dash="4,4")

    c.body(xS, y0, rS, kind="sun", label="Sun (R_☉)", label_offset=(0, 74))
    c.body(xE, y0, rE, kind="earth", label="Earth (R_⊕)", label_offset=(0, 40))

    # Moon entering umbra at distance d_M with offset gamma * R_earth
    c.segment((xM, y0 - rU), (xM, y0 + rU), color="crimson", width=2.2)
    c.circle(xM, y0 - 7.0, 6.5, stroke="blue", fill="card_fill", width=1.8)
    c.label(xM + 20, y0 - 44, "Moon at perigee", color="blue", size=10.4, bold=True, anchor="middle")
    c.label(xM + 20, y0 - 28, "(r_{umbra}, offset γ R_⊕)", color="crimson", size=9.6, anchor="middle")

    c.segment((xS, 352), (xE, 352), color="amber", width=1.6)
    c.label((xS + xE) / 2, 370, "d_{⊕☉} = 1.4721 × 10⁸ km", color="amber", size=10.2, bold=True, anchor="middle")
    c.segment((xE, 352), (xM, 352), color="blue", width=1.6)
    c.label((xE + xM) / 2 + 12, 370, "d_M = 351,837 km", color="blue", size=10.0, bold=True, anchor="middle")
    c.label(275, 406, "Not to scale (similar triangles yield r_{umbra} at lunar perigee)", color="muted", size=9.8, anchor="middle")

    info_card(
        c, 558.0, 56.0, 322.0, "Jan 21, 2019 Supermoon",
        [
            ("Lunar perigee distance:", "d_M = 351,837\\text{ km}"),
            ("Earth–Sun distance:", "d_{\\oplus\\odot} = 1.4721 \\times 10^8\\text{ km}"),
            ("Impact parameter γ:", "b = \\gamma R_\\oplus = 0.3684\\,R_\\oplus"),
            ("Find:", "\\text{Duration of totality } t_{totality}"),
        ],
        row_h=64.0,
        eq_size=11.2,
    )
    return c


def nao2019_p2_sol() -> GGBCanvas:
    """Exact-scale umbra cross-section & totality chord for Jan 2019 Supermoon (59.4 min) (Short Q2)."""
    c = GGBCanvas(width=920, height=470, theme="ggb_match", title="USAAAO NAO 2019 Q2 — Exact Umbra Cross-Section & Totality Chord (59.4 min)")
    # Exact scale: r_{umbra} = 4723.5 km -> 178 px  (sc = 0.03768 px/km)
    sc = 178.0 / 4723.5
    rU = 4723.5 * sc          # 178.0 px
    rM = 1737.0 * sc          # 65.45 px
    r_inner = (4723.5 - 1737.0) * sc  # 112.55 px
    b_px = 2347.1 * sc        # 88.44 px
    half_chord = math.sqrt(r_inner ** 2 - b_px ** 2)  # 69.59 px (chord = 3693.4 km)
    cx, cy = 266.0, 236.0

    # Earth's umbra disk
    c.circle(cx, cy, rU, stroke="black", fill="ink", fill_opacity=0.18, width=2.4, layer="fills")
    # Inner totality boundary for Moon's CENTER (r_{umbra} - R_M)
    c.circle(cx, cy, r_inner, stroke="teal", width=1.8, dash="5,4")
    c.point(cx, cy, label="Shadow Center", color="black", r=4.0, offset=(0, 18), avoid_collisions=False, label_size=9.8)

    # Moon center path at vertical offset b = gamma R_earth above shadow center!
    ym = cy - b_px
    c.dashed((cx - rU - 24, ym), (cx + rU + 24, ym), color="muted", width=1.4, dash="4,3")

    # Moon disks at U2 (start of totality) and U3 (end of totality) — EXACTLY internally tangent to umbra!
    x_u2, x_u3 = cx - half_chord, cx + half_chord
    c.circle(x_u2, ym, rM, stroke="crimson", fill="red", fill_opacity=0.22, width=2.0)
    c.circle(x_u3, ym, rM, stroke="crimson", fill="red", fill_opacity=0.22, width=2.0)

    # Right triangle: Center -> Midpoint (0, -b) -> U3 (+half_chord, -b)
    c.segment((cx, cy), (cx, ym), color="blue", width=2.2)
    c.segment((cx, cy), (x_u3, ym), color="teal", width=2.2)
    c.segment((x_u2, ym), (x_u3, ym), color="crimson", width=3.0)
    c.right_angle((cx, ym), (cx, cy), (x_u3, ym), size=11.0, color="blue")

    c.point(x_u2, ym, label="U₂", color="crimson", r=4.4, offset=(-16, -14), avoid_collisions=False, label_size=11.0)
    c.point(x_u3, ym, label="U₃", color="crimson", r=4.4, offset=(16, -14), avoid_collisions=False, label_size=11.0)

    c.label(cx - 8, (cy + ym) / 2 + 4, "b = 2347 km", color="blue", size=9.8, bold=True, anchor="end")
    c.label(cx + 42, cy - 28, "r_u − R_M = 2987 km", color="teal", size=9.8, bold=True, anchor="start")
    c.label(cx, ym - 22, "d_{tot} = 3693 km", color="crimson", size=10.6, bold=True, anchor="middle")
    c.label(cx, cy + rU + 22, "Exact true-scale cross-section: r_{umbra} = 4724 km, R_M = 1737 km", color="black", size=10.4, bold=True, anchor="middle")

    info_card(
        c, 536.0, 38.0, 362.0, "Supermoon Totality",
        [
            ("Umbra radius at perigee:", "r_u = R_\\oplus - d_M (R_\\odot - R_\\oplus)/d_{\\oplus\\odot} = 4723.5\\text{ km}"),
            ("Totality chord length:", "d_{tot} = 2\\sqrt{(r_u - R_M)^2 - (\\gamma R_\\oplus)^2} = 3693.4\\text{ km}"),
            ("Lunar speed (vis-viva):", "v_M = 1.1085\\text{ km/s}"),
            ("Shadow speed & v_{rel}:", "v_{rel} = v_M - v_\\oplus(d_M/d_{\\oplus\\odot}) = 1.0362\\text{ km/s}"),
            ("Duration of totality:", "t_{tot} = d_{tot} / v_{rel} = 3564\\text{ s} = 59.4\\text{ min}"),
        ],
        row_h=62.0,
        eq_size=10.5,
    )
    return c


def nao2019_p3_desc() -> GGBCanvas:
    """Simultaneous rising of Star A (δ = -8°) and setting of Star B (δ = +16°) setup (Short Q3)."""
    c = GGBCanvas(width=900, height=460, theme="ggb_match", title="USAAAO NAO 2019 Q3 — Star A Rising & Star B Setting Setup")
    sp = Sphere3D(c, cx=268.0, cy=236.0, radius=178.0, az_deg=24.0, el_deg=18.0)
    sp.draw_outline()

    phi = math.radians(40.0)
    sp.draw_great_circle((0, 0, 1), color="black", front_width=2.0)  # Horizon
    sp.point_3d((1, 0, 0), label="S", color="black", offset=(14, 12))
    sp.point_3d((-1, 0, 0), label="N", color="black", offset=(-14, -8))
    sp.point_3d((0, 1, 0), label="E", color="black", offset=(14, 4))
    sp.point_3d((0, -1, 0), label="W", color="black", offset=(-16, 4))
    sp.point_3d((0, 0, 1), label="Z", color="black", offset=(0, -14))

    e3 = np.array([-math.cos(phi), 0.0, math.sin(phi)])
    e1 = np.array([math.sin(phi), 0.0, math.cos(phi)])
    e2 = np.array([0.0, 1.0, 0.0])
    sp.point_3d(e3, label="NCP", color="blue", offset=(-24, -10))
    sp.draw_great_circle(e3, color="muted", front_width=1.4)

    def s_vec(dec_d: float, H_rad: float) -> np.ndarray:
        d = math.radians(dec_d)
        return math.sin(d) * e3 + math.cos(d) * (math.cos(H_rad) * e1 - math.sin(H_rad) * e2)

    H0_A = math.acos(-math.tan(phi) * math.tan(math.radians(-8.0)))
    H0_B = math.acos(-math.tan(phi) * math.tan(math.radians(16.0)))
    vA_rise = s_vec(-8.0, -H0_A)
    vB_set = s_vec(16.0, H0_B)

    sp.point_3d(vA_rise, label="Star A rises (δ=−8°)", color="crimson", offset=(-64, 18))
    sp.point_3d(vB_set, label="Star B sets (δ=+16°)", color="blue", offset=(-56, -12))

    info_card(
        c, 558.0, 62.0, 322.0, "Simultaneous Horizon Event",
        [
            ("Observer hemisphere:", "\\text{Northern Hemisphere } (\\phi > 0)"),
            ("At t = 0, Star A rises:", "\\delta_A = -8^\\circ\\text{ (Eastern horizon)}"),
            ("At t = 0, Star B sets:", "\\delta_B = +16^\\circ\\text{ (Western horizon)}"),
            ("Question:", "\\text{Does A set first, or does B rise first?}"),
        ],
        row_h=64.0,
        eq_size=11.1,
    )
    return c


def nao2019_p3_sol() -> GGBCanvas:
    """Antipodal symmetry & diurnal arcs proving Star B (+16°) rises before Star A (-8°) sets (Short Q3)."""
    c = GGBCanvas(width=920, height=470, theme="ggb_match", title="USAAAO NAO 2019 Q3 — Antipodal Symmetry & Diurnal Arc Proof")
    sp = Sphere3D(c, cx=262.0, cy=238.0, radius=180.0, az_deg=24.0, el_deg=18.0)
    sp.draw_outline()

    phi = math.radians(40.0)
    sp.draw_great_circle((0, 0, 1), color="black", front_width=2.0)  # Horizon
    sp.point_3d((1, 0, 0), label="S", color="black", offset=(14, 12))
    sp.point_3d((-1, 0, 0), label="N", color="black", offset=(-14, -8))
    sp.point_3d((0, 1, 0), label="E", color="black", offset=(14, 4))
    sp.point_3d((0, -1, 0), label="W", color="black", offset=(-16, 4))

    e3 = np.array([-math.cos(phi), 0.0, math.sin(phi)])
    e1 = np.array([math.sin(phi), 0.0, math.cos(phi)])
    e2 = np.array([0.0, 1.0, 0.0])
    sp.point_3d(e3, label="NCP", color="blue", offset=(-24, -10))

    def s_vec(dec_d: float, H_rad: float) -> np.ndarray:
        d = math.radians(dec_d)
        return math.sin(d) * e3 + math.cos(d) * (math.cos(H_rad) * e1 - math.sin(H_rad) * e2)

    H0_A = math.acos(-math.tan(phi) * math.tan(math.radians(-8.0)))
    H0_Ap = math.acos(-math.tan(phi) * math.tan(math.radians(8.0)))  # = pi - H0_A!
    H0_B = math.acos(-math.tan(phi) * math.tan(math.radians(16.0)))

    # Star A's ABOVE-horizon arc (solid crimson): H in [-H0_A, +H0_A]
    hs_A_up = np.linspace(-H0_A, H0_A, 70)
    sp.draw_curve_3d(np.array([s_vec(-8.0, h) for h in hs_A_up]), color="crimson", front_width=2.8, back_width=1.8)

    # Antipode A' (+8°) BELOW-horizon arc (dashed amber): H in [H0_Ap, 2pi - H0_Ap] — exact same duration as A up!
    hs_Ap_dn = np.linspace(H0_Ap, 2 * math.pi - H0_Ap, 70)
    sp.draw_curve_3d(np.array([s_vec(8.0, h) for h in hs_Ap_dn]), color="amber", front_width=2.0, back_width=1.8, back_dash="5,4")

    # Star B (+16°) BELOW-horizon arc (solid/bold blue): H in [H0_B, 2pi - H0_B] — CLEARLY SHORTER!
    hs_B_dn = np.linspace(H0_B, 2 * math.pi - H0_B, 70)
    sp.draw_curve_3d(np.array([s_vec(16.0, h) for h in hs_B_dn]), color="blue", front_width=2.8, back_width=2.2, back_dash="6,3")

    vA_r = s_vec(-8.0, -H0_A)
    vAp_s = -vA_r  # exact antipode setting simultaneously with B!
    vB_s = s_vec(16.0, H0_B)
    c.dashed(sp.project(vA_r)[:2], sp.project(vAp_s)[:2], color="muted", width=1.4, dash="3,3")
    sp.point_3d(vA_r, label="A rises (−8°)", color="crimson", offset=(46, 12))
    sp.point_3d(vAp_s, label="A' sets (+8°)", color="amber", offset=(-52, 16))
    sp.point_3d(vB_s, label="B sets (+16°)", color="blue", offset=(-54, -14))

    c.label(262, 442, "Night arc of B (+16°) is strictly shorter than night arc of A' (+8°) = day arc of A (−8°)", color="black", size=10.2, bold=True, anchor="middle")

    info_card(
        c, 536.0, 42.0, 362.0, "Antipode & Diurnal-Arc Proof",
        [
            ("Antipode A' of Star A:", "\\delta_{A'} = +8^\\circ\\text{ sets when A rises!}"),
            ("Time A stays up:", "t_{up,A} = t_{down,A'} = 2\\arccos(\\tan\\phi\\tan 8^\\circ)"),
            ("Time B stays down:", "t_{down,B} = 2\\arccos(\\tan\\phi\\tan 16^\\circ)"),
            ("Strict inequality (φ > 0):", "\\tan 16^\\circ > \\tan 8^\\circ ⇒ t_{down,B} < t_{up,A}"),
            ("Conclusion:", "\\text{Star B rises FIRST (before A sets)}"),
        ],
        row_h=62.0,
        eq_size=10.8,
    )
    return c


def nao2019_p4_sol() -> GGBCanvas:
    """Hydrostatic pressure gradient for ρ(r) = ρ_c (1 - √(r/R)) (Short Q4)."""
    c = GGBCanvas(width=900, height=465, theme="ggb_match", title="USAAAO NAO 2019 Q4 — Exact Non-Uniform Star Profiles (ρ, m, |dP/dr|)")
    p = Plot2D(
        c, rect=(78, 48, 462, 354),
        xlim=(0.0, 1.02), ylim=(0.0, 1.12),
        xlabel="Dimensionless Radius x = r / R",
        ylabel="Normalized Profile Value",
        xticks=[0.0, 0.2, 0.4, 0.6, 0.8, 1.0],
        yticks=[0.0, 0.25, 0.5, 0.75, 1.0],
        title="Density ρ/ρ_c, Enclosed Mass m/M & |dP/dr| / |dP/dr|_{max}",
    )
    x = np.linspace(0.0, 1.0, 300)
    rho_n = 1.0 - np.sqrt(x)
    m_n = (x ** 3) * (7.0 - 6.0 * np.sqrt(x))
    dp_raw = x * (7.0 - 13.0 * np.sqrt(x) + 6.0 * x)
    dp_n = dp_raw / float(np.max(dp_raw))
    x_pk = float(x[int(np.argmax(dp_raw))])  # ~0.181

    p.curve(x, rho_n, color="crimson", width=2.5)
    p.curve(x, m_n, color="blue", width=2.5)
    p.curve(x, dp_n, color="teal", width=2.7)

    p.marker(x_pk, 1.0, label=f"Peak |dP/dr| (x ≈ {x_pk:.2f})", color="teal", r=5.2, offset=(76, -12), label_size=10.2)
    c.label(*p.pt(0.14, 0.54), "ρ/ρ_c = 1 − √x", color="crimson", size=10.2, bold=True, anchor="start")
    c.label(*p.pt(0.74, 0.68), "m(r)/M", color="blue", size=10.6, bold=True, anchor="start")
    c.label(*p.pt(0.56, 0.28), "|dP/dr| (norm.)", color="teal", size=10.2, bold=True, anchor="start")

    info_card(
        c, 558.0, 44.0, 322.0, "Hydrostatic Derivation",
        [
            ("Central density (m(R)=M):", "\\rho_c = 21 M / (4\\pi R^3)"),
            ("Enclosed mass m(r):", "m(r) = M (r/R)^3 (7 - 6\\sqrt{r/R})"),
            ("Hydrostatic equilibrium:", "dP/dr = -G m(r) \\rho(r) / r^2"),
            ("Exact gradient:", "dP/dr = -(21 G M^2 r / (4\\pi R^6))"),
            ("Radial factor:", "\\times (7 - 13\\sqrt{r/R} + 6 r/R)"),
        ],
        row_h=60.0,
        eq_size=10.8,
    )
    return c


def nao2019_p5_sol() -> GGBCanvas:
    """Hoover Dam star map axial precession cone & anti-precession thruster (Medium Q5, sol only; P5_fig1 untouched)."""
    c = GGBCanvas(width=920, height=475, theme="ggb_match", title="USAAAO NAO 2019 Q5 — Axial Precession Circle (i = 23.5°) & Gyroscopic Torque")

    # Left: Overhead NEP precession circle (exact 167.6° CCW arc from Polaris to Kepler-62f!)
    cx, cy = 264.0, 214.0
    R_p = 136.0
    c.circle(cx, cy, R_p, stroke="blue", width=2.4)
    c.point(cx, cy, label="NEP", color="black", r=4.8, offset=(0, 18), avoid_collisions=False, label_size=11.0)

    # Polaris at 20° (dam built 12,000 yr ago), Kepler-62f at 20° + 167.6° = 187.6° (CCW!)
    a_pol = math.radians(20.0)
    a_kep = math.radians(20.0 + 167.6)
    p_pol = (cx + R_p * math.cos(a_pol), cy - R_p * math.sin(a_pol))
    p_kep = (cx + R_p * math.cos(a_kep), cy - R_p * math.sin(a_kep))

    c.dashed((cx, cy), p_pol, color="teal", width=1.6, dash="4,3")
    c.dashed((cx, cy), p_kep, color="crimson", width=1.6, dash="4,3")
    # CCW precession arc
    c.arc(cx, cy, R_p, 20.0, 187.6, stroke="crimson", width=3.2, arrow_end=True)
    c.angle_arc((cx, cy), p_pol, p_kep, r=46.0, label="167.6^\\circ + 360^\\circ n", color="crimson", fill_opacity=0.16)

    c.point(*p_pol, label="Polaris (t = −12 kyr)", color="teal", r=5.8, offset=(42, 18), avoid_collisions=False, label_size=10.4)
    c.point(*p_kep, label="Kepler-62f (Now)", color="crimson", r=5.8, offset=(38, 22), avoid_collisions=False, label_size=10.4)
    c.label(cx + 68, cy - 10, "i = 23.5°", color="teal", size=10.6, bold=True, anchor="middle")
    c.label(cx, cy - R_p - 18, "CCW Precession Path (Length = 2π sin 23.5° rad)", color="crimson", size=10.8, bold=True, anchor="middle")

    # Bottom-left gyroscopic torque formula box
    draw_box(c, 28, 376, 482, 74, stroke="teal", fill="teal", fill_opacity=0.10)
    c.label(269, 402, "Part (d) Counter-Torque:  |τ| = R_⊕ F = |dL/dt| = I_⊕ ω_⊕ (dθ_{sky} / dt)", color="black", size=11.0, bold=True, anchor="middle")
    c.label(269, 428, "Surface thruster at r = R_⊕:  F = 2.82 × 10¹² kN  (uniform sphere: 3.42 × 10¹² kN)", color="teal", size=10.4, bold=True, anchor="middle")

    info_card(
        c, 536.0, 36.0, 362.0, "Precession & Interferometer",
        [
            ("(a) All periods (n = 0,1,2…):", "P_p = 360^\\circ(12,000\\text{ yr}) / (167.6^\\circ + 360^\\circ n)"),
            ("Longest period (n = 0):", "P_p = 25,776\\text{ yr} \\; (n=1: 8188\\text{ yr})"),
            ("(b) Small-circle sky drift:", "d\\theta/dt = 2\\pi\\sin 23.5^\\circ / P_p = 0.0549''/\\text{day}"),
            ("(c) 30-day shift & baseline:", "\\Delta\\theta = 1.647'' ⇒ D = \\lambda/\\Delta\\theta = 25.0\\text{ km}"),
            ("(d) Anti-precession force:", "F = 2.82 \\times 10^{12}\\text{ kN}"),
        ],
        row_h=62.0,
        eq_size=10.6,
    )
    return c


def nao2019_p6_sol() -> GGBCanvas:
    """Spitzer phase curve of HD 189733b & eastward hotspot offset (Medium Q6, sol only; P6_fig1 untouched)."""
    c = GGBCanvas(width=920, height=480, theme="ggb_match", title="USAAAO NAO 2019 Q6 — HD 189733b Orbital Phase Wheel & Eastward Hotspot")

    # Top-left: Tidally locked orbital phase wheel (looking down on orbital plane, Earth at bottom)
    draw_box(c, 26, 24, 502, 206, stroke="card_stroke", fill="card_fill", fill_opacity=0.82)
    c.label(277, 46, "Tidally Locked HD 189733b: Super-Rotating Eastward Jet Shifts Hotspot", color="black", size=11.4, bold=True, anchor="middle")
    cx, cy = 277.0, 128.0
    rx, ry = 136.0, 56.0
    th = np.linspace(0, 2 * math.pi, 100)
    c.polyline([(cx + rx * math.cos(t), cy + ry * math.sin(t)) for t in th], stroke="muted", width=1.6, dash="5,4")
    c.body(cx, cy, 20.0, kind="sun", label="HD 189733", label_offset=(0, 34))

    # Primary transit (bottom: phase 0.0 -> nightside faces Earth)
    c.circle(cx, cy + ry, 10.0, stroke="blue", fill="ink", fill_opacity=0.65, width=2.0)
    c.label(cx, cy + ry + 24, "φ = 0.0: Transit (Nightside, ↓ To Earth)", color="blue", size=9.8, bold=True, anchor="middle")

    # Secondary eclipse (top: phase 0.5 -> behind star)
    c.circle(cx, cy - ry, 9.0, stroke="muted", fill="card_fill", width=1.6, dash="3,2")
    c.label(cx, cy - ry - 12, "φ = 0.5: Secondary Eclipse (F_s only)", color="muted", size=9.6, bold=True, anchor="middle")

    # Peak phase offset (phase ~0.40: right-top before secondary eclipse, eastward-advected hotspot directly faces Earth!)
    ang_pk = math.radians(52.0)  # upper-right before top
    px_k, py_k = cx + rx * math.cos(ang_pk), cy - ry * math.sin(ang_pk)
    c.circle(px_k, py_k, 11.0, stroke="crimson", fill="gold_fill", fill_opacity=0.75, width=2.2)
    c.point(px_k + 2, py_k + 6, color="crimson", r=3.6, avoid_collisions=False)  # eastward-shifted hotspot facing Earth!
    c.label(px_k + 88, py_k - 6, "φ ≈ 0.40: Max Flux", color="crimson", size=10.2, bold=True, anchor="middle")
    c.label(px_k + 88, py_k + 9, "(Hotspot shifted East)", color="crimson", size=9.4, anchor="middle")

    # Bottom-left: Zoomed infrared thermal phase curve matching Spitzer data
    p = Plot2D(
        c, rect=(78, 258, 448, 162),
        xlim=(0.0, 1.0), ylim=(0.9980, 1.0010),
        xlabel="Orbital Phase φ",
        ylabel="Relative Flux",
        xticks=[0.0, 0.2, 0.4, 0.5, 0.6, 0.8, 1.0],
        yticks=[0.9985, 0.9995, 1.0005],
        title="Thermal Phase Curve & Secondary Eclipse (8 μm Spitzer)",
    )
    ph = np.linspace(0.0, 1.0, 400)
    # Nightside ~0.9996, peak at phase 0.40 ~1.0005, secondary eclipse at 0.50 drops to F_s = 0.9985!
    f_curve = 0.9996 + 0.0009 * 0.5 * (1.0 + np.cos(2.0 * math.pi * (ph - 0.40)))
    # Carve secondary eclipse around phase 0.50
    ecl = np.abs(ph - 0.50) < 0.035
    f_curve[ecl] = 0.9985
    p.hline(0.9985, color="teal", dash="4,4", width=1.4)
    p.curve(ph, f_curve, color="blue", width=2.4)
    p.marker(0.40, 1.0005, label="Peak (φ≈0.40)", color="crimson", r=4.6, offset=(-46, -10), label_size=9.8)
    p.marker(0.50, 0.9985, label="F_s = 0.9985", color="teal", r=4.6, offset=(54, -2), label_size=9.8)

    info_card(
        c, 548.0, 38.0, 350.0, "HD 189733b Phase Analysis",
        [
            ("(a) Radius (δ_{tr} = 0.025):", "R_p = 0.805\\,R_\\odot\\sqrt{0.025} = 1.27\\,R_J"),
            ("(b) Planet/Star flux ratio:", "F_p / F_s = 0.0020 / 0.9985 = 2.0 \\times 10^{-3}"),
            ("(c) Dayside / Nightside:", "F_{day}/F_{night} = (2.0\\times 10^{-3}) / (1.1\\times 10^{-3}) = 1.8"),
            ("(d) Eastward phase offset:", "\\text{Equatorial super-rotating winds advect heat}"),
            ("Observed thermal peak:", "\\text{Faces Earth before secondary eclipse (}\\phi\\approx 0.4\\text{)}"),
        ],
        row_h=62.0,
        eq_size=10.5,
    )
    return c


def nao2019_p7_sol() -> GGBCanvas:
    """Polytropic mass–radius exponent α(γ), Hawking evaporation t_* ∝ M³ & minimal BH (Medium Q7)."""
    c = GGBCanvas(width=920, height=504, theme="ggb_match", title="USAAAO NAO 2019 Q7 — Polytropic Scaling α(γ) & Hawking Evaporation Lifetime")

    # Top-left: Polytropic exponent α(γ) = (3γ - 4) / (γ - 2)
    p1 = Plot2D(
        c, rect=(74, 40, 454, 152),
        xlim=(1.0, 1.88), ylim=(-5.5, 2.5),
        xlabel="Polytropic Index γ",
        ylabel="Exponent α (M ∝ R^α)",
        xticks=[1.0, 1.2, 1.33, 1.5, 1.67, 1.8],
        yticks=[-4, -2, 0, 2],
        title="Part (a): α(γ) = (3γ − 4) / (γ − 2)",
    )
    g_arr = np.linspace(1.02, 1.84, 240)
    a_arr = (3.0 * g_arr - 4.0) / (g_arr - 2.0)
    p1.hline(0.0, color="muted", dash="4,4", width=1.2)
    p1.curve(g_arr, a_arr, color="blue", width=2.6)
    p1.marker(4.0 / 3.0, 0.0, label="γ = 4/3 (Chandrasekhar, α=0)", color="crimson", r=5.2, offset=(68, -16), label_size=9.6)
    p1.marker(5.0 / 3.0, -3.0, label="γ = 5/3 (WD, M ∝ R⁻³)", color="teal", r=4.8, offset=(-74, 14), label_size=9.6)

    # Bottom-left: Hawking evaporation lifetime log10(t_* / s) vs log10(M / kg) (slope β = 3!)
    p2 = Plot2D(
        c, rect=(74, 278, 454, 166),
        xlim=(-10.0, 32.0), ylim=(-46.0, 82.0),
        xlabel="log₁₀(Black Hole Mass M / kg)",
        ylabel="log₁₀(t_* / s)",
        xticks=[-10, 0, 10, 20, 30],
        yticks=[-40, 0, 40, 80],
        title="Parts (b)–(c): Hawking Lifetime t_* ∝ M³ (β = 3)",
    )
    # Exact t_* = (5120 pi G^2 / (hbar c^4)) M^3 -> pref = 8.41e-17 s/kg^3
    lM = np.linspace(-9.0, 31.0, 200)
    lt = math.log10(8.41e-17) + 3.0 * lM
    p2.hline(math.log10(4.35e17), color="teal", dash="4,4", width=1.3)  # Age of Universe ~ 17.64
    p2.curve(lM, lt, color="crimson", width=2.6)
    lM_min = math.log10(9.67e-9)
    p2.marker(lM_min, math.log10(8.41e-17) + 3.0 * lM_min, label="M_{min} ≈ 9.7×10⁻⁹ kg", color="amber", r=5.2, offset=(72, -10), label_size=9.8)
    p2.marker(math.log10(1.99e30), math.log10(8.41e-17) + 3.0 * math.log10(1.99e30), label="1 M_☉ (10⁶⁷ yr)", color="blue", r=5.0, offset=(-68, 12), label_size=9.8)
    c.label(*p2.pt(14.0, 28.0), "t_0 (13.8 Gyr)", color="teal", size=9.4, bold=True, anchor="start")

    info_card(
        c, 548.0, 38.0, 350.0, "Polytropes & Hawking BHs",
        [
            ("(a) Polytropic M ∝ R^α:", "\\alpha = (3\\gamma - 4) / (\\gamma - 2)"),
            ("Radius-independent mass:", "\\gamma = 4/3 ⇒ \\text{Chandrasekhar limit (}1.4\\,M_\\odot\\text{)}"),
            ("(b) Hawking power & life:", "L \\propto R^2 T^4 \\propto M^{-2} ⇒ t_* \\propto M^3\\; (\\beta = 3)"),
            ("(c) Minimal BH (E_γ = Mc²):", "M_{min} = \\hbar c / (2\\sqrt{G k_B b}) = 9.67\\times 10^{-9}\\text{ kg}"),
            ("Caveats (Planck scale):", "\\text{Back-reaction, quantum gravity, greybody}"),
        ],
        row_h=62.0,
        eq_size=10.5,
    )
    return c


def nao2019_p8_sol() -> GGBCanvas:
    """Varying-G cosmology G(a)=G_0 e^{2.09(a-1)} exact integration & finite-time blowup (Medium Q8)."""
    c = GGBCanvas(width=900, height=465, theme="ggb_match", title="USAAAO NAO 2019 Q8 — Varying-G Cosmology Finite-Time Singularity (t_{max} = 34.0 Gyr)")
    p = Plot2D(
        c, rect=(74, 48, 466, 354),
        xlim=(0.0, 38.0), ylim=(0.0, 6.5),
        xlabel="Cosmic Time t (Gyr)",
        ylabel="Scale Factor a(t)",
        xticks=[0, 5, 10, 15, 20, 25, 30, 35],
        yticks=[0, 1, 2, 3, 4, 5, 6],
        title="Exact a(t) Under G(a) = G₀ exp[2.09 (a − 1)]",
    )
    # Exact numerical integration of dt/da = (1/H0) * sqrt(a) * exp(-b(a-1)/2) with H0 = 67.8 km/s/Mpc (H0^-1 = 14.422 Gyr)
    b = 2.09
    H0_inv = 14.422
    a_grid = np.linspace(0.0, 6.5, 600)
    integrand = H0_inv * np.sqrt(a_grid) * np.exp(-0.5 * b * (a_grid - 1.0))
    # Cumulative trapezoid integration
    t_grid = np.zeros_like(a_grid)
    t_grid[1:] = np.cumsum(0.5 * (integrand[:-1] + integrand[1:]) * np.diff(a_grid))
    t0_exact = float(np.interp(1.0, a_grid, t_grid))  # ~15.18 Gyr
    t_max = (math.sqrt(2.0 * math.pi) * math.exp(b / 2.0) / (b ** 1.5)) * H0_inv  # ~34.01 Gyr

    # Compare against standard flat EdS (b = 0: a = (t / t_EdS)^(2/3) with t_EdS = (2/3) H0^-1 = 9.615 Gyr)
    t_eds = np.linspace(0.0, 37.5, 200)
    a_eds = (t_eds / (2.0 / 3.0 * H0_inv)) ** (2.0 / 3.0)

    p.curve(t_eds, a_eds, color="muted", width=2.0, dash="6,4")
    p.curve(t_grid, a_grid, color="crimson", width=2.8)
    p.vline(t_max, color="crimson", dash="4,3", width=1.8)
    p.hline(1.0, color="teal", dash="4,4", width=1.3)

    p.marker(t0_exact, 1.0, label=f"Now (t₀ = {t0_exact:.1f} Gyr, a = 1)", color="teal", r=5.4, offset=(-64, -18), label_size=10.2)
    c.label(*p.pt(t_max - 1.0, 5.2), "Big-Rip Singularity", color="crimson", size=10.4, bold=True, anchor="end")
    c.label(*p.pt(t_max - 1.0, 4.6), "t_{max} = 34.0 Gyr (a → ∞)", color="crimson", size=10.0, bold=True, anchor="end")
    c.label(*p.pt(23.0, 1.55), "Standard EdS (b = 0)", color="muted", size=9.8, anchor="middle")

    info_card(
        c, 558.0, 44.0, 322.0, "Varying-G Cosmology",
        [
            ("Modified Friedmann:", "H(a) = H_0\\,a^{-3/2}\\,e^{b(a-1)/2},\\; b = 2.09"),
            ("Gaussian integral form:", "t(a) = 76.78\\text{ Gyr} \\int_0^{\\sqrt{ab/2}} x^2 e^{-x²} dx"),
            ("(a) Present age (a = 1):", "t_0 = 15.2\\text{ Gyr}\\; (\\text{hint: } 14.5\\text{–}15.0\\text{ Gyr})"),
            ("(b) Finite blowup (a → ∞):", "t_{max} = 76.78\\,(\\sqrt{\\pi}/4) = 34.0\\text{ Gyr}"),
            ("Physical behavior:", "\\text{Finite-time divergence without } \\Lambda"),
        ],
        row_h=60.0,
        eq_size=10.6,
    )
    return c


def nao2019_p9_desc() -> GGBCanvas:
    """Great-circle flight Boston → Beijing Northern Hemisphere globe setup (Medium Q9)."""
    c = GGBCanvas(width=900, height=460, theme="ggb_match", title="USAAAO NAO 2019 Q9 — Boston to Beijing Polar Great-Circle Setup")
    # Polar-tilted view looking over the Northern Hemisphere!
    sp = Sphere3D(c, cx=268.0, cy=236.0, radius=178.0, az_deg=-22.0, el_deg=56.0)
    sp.draw_outline()

    # Equator & Arctic Circle (lat = 66.5608° N)
    sp.draw_great_circle((0, 0, 1), color="muted", front_width=1.4)
    th = np.linspace(0, 2 * math.pi, 140)
    arc_lat = math.radians(66.5608)
    arc_pts = np.column_stack([np.cos(arc_lat) * np.cos(th), np.cos(arc_lat) * np.sin(th), np.full_like(th, math.sin(arc_lat))])
    sp.draw_curve_3d(arc_pts, color="teal", front_width=2.0, back_width=1.5, back_dash="4,3")
    sp.point_3d((0, 0, 1), label="N Pole", color="black", offset=(0, -14))

    # Place Boston at lon = -71.0589°, Beijing at lon = +116.4074° (rotate longitude +120° so both sit nicely on front!)
    def geo_xyz(lat_d: float, lon_d: float) -> np.ndarray:
        la, lo = math.radians(lat_d), math.radians(lon_d + 110.0)
        return np.array([math.cos(la) * math.cos(lo), math.cos(la) * math.sin(lo), math.sin(la)])

    r_bos = geo_xyz(42.3601, -71.0589)
    r_bej = geo_xyz(39.9042, 116.4074)
    sp.draw_geodesic_arc(r_bos, r_bej, color="blue", front_width=2.6)
    sp.point_3d(r_bos, label="Boston (42.4° N)", color="blue", offset=(-46, 16))
    sp.point_3d(r_bej, label="Beijing (39.9° N)", color="crimson", offset=(-54, -16))

    c.label(354, 154, "Arctic Circle (66.56° N)", color="teal", size=10.2, bold=True, anchor="start")
    c.label(268, 434, "Shortest surface path is a polar great circle dipping into the Arctic!", color="black", size=10.6, bold=True, anchor="middle")

    info_card(
        c, 558.0, 56.0, 322.0, "Flight Coordinates",
        [
            ("Boston (Origin):", "42.3601^\\circ\\text{ N},\\quad 71.0589^\\circ\\text{ W}"),
            ("Beijing (Destination):", "39.9042^\\circ\\text{ N},\\quad 116.4074^\\circ\\text{ E}"),
            ("Earth & Arctic Circle:", "R_\\oplus = 6371\\text{ km},\\; \\phi_{arc} = 66.5608^\\circ\\text{ N}"),
            ("Find:", "(a)\\; \\text{Great-circle } D,\\; (b)\\; \\text{Arctic fraction}"),
        ],
        row_h=64.0,
        eq_size=10.8,
    )
    return c


def nao2019_p9_sol() -> GGBCanvas:
    """Exact Boston–Beijing great circle split inside vs. outside Arctic Circle (47.3%) (Medium Q9)."""
    c = GGBCanvas(width=920, height=470, theme="ggb_match", title="USAAAO NAO 2019 Q9 — Exact Arctic Crossing & Apex Latitude (85.74° N)")
    sp = Sphere3D(c, cx=262.0, cy=238.0, radius=180.0, az_deg=-22.0, el_deg=60.0)
    sp.draw_outline()

    sp.draw_great_circle((0, 0, 1), color="muted", front_width=1.3)
    arc_lat = math.radians(66.5608)
    th = np.linspace(0, 2 * math.pi, 160)
    arc_pts = np.column_stack([np.cos(arc_lat) * np.cos(th), np.cos(arc_lat) * np.sin(th), np.full_like(th, math.sin(arc_lat))])
    sp.draw_curve_3d(arc_pts, color="teal", front_width=2.1, back_width=1.5, back_dash="4,3")
    sp.point_3d((0, 0, 1), label="N Pole", color="black", offset=(-28, -12))

    def geo_xyz(lat_d: float, lon_d: float) -> np.ndarray:
        la, lo = math.radians(lat_d), math.radians(lon_d + 110.0)
        return np.array([math.cos(la) * math.cos(lo), math.cos(la) * math.sin(lo), math.sin(la)])

    r1 = geo_xyz(42.3601, -71.0589)
    r2 = geo_xyz(39.9042, 116.4074)
    theta_rad = math.acos(float(np.dot(r1, r2)))
    # Sample exact slerp great-circle points and split inside vs outside Arctic Circle!
    ts = np.linspace(0.0, 1.0, 240)
    gc_pts = np.array([(math.sin((1 - t) * theta_rad) * r1 + math.sin(t * theta_rad) * r2) / math.sin(theta_rad) for t in ts])
    in_arc = gc_pts[:, 2] >= math.sin(arc_lat)
    idx_in = np.where(in_arc)[0]
    i0, i1 = int(idx_in[0]), int(idx_in[-1])
    i_apex = int(np.argmax(gc_pts[:, 2]))

    sp.draw_curve_3d(gc_pts[:i0 + 1], color="blue", front_width=2.6)
    sp.draw_curve_3d(gc_pts[i0:i1 + 1], color="crimson", front_width=3.6)
    sp.draw_curve_3d(gc_pts[i1:], color="blue", front_width=2.6)

    sp.point_3d(r1, label="Boston", color="blue", offset=(-34, 14))
    sp.point_3d(r2, label="Beijing", color="blue", offset=(34, 14))
    sp.point_3d(gc_pts[i0], color="teal", r=4.2)
    sp.point_3d(gc_pts[i1], color="teal", r=4.2)
    sp.point_3d(gc_pts[i_apex], label="Apex: 85.74° N", color="crimson", offset=(52, -14))

    c.label(262, 442, "Crimson arc inside Arctic Circle: Δθ = 46.14° / 97.46° = 47.3% of route", color="crimson", size=10.6, bold=True, anchor="middle")

    info_card(
        c, 536.0, 38.0, 362.0, "Polar Great-Circle Flight",
        [
            ("Longitude span Δλ:", "360^\\circ - (71.06^\\circ + 116.41^\\circ) = 172.53^\\circ"),
            ("(a) Central angle & dist:", "\\theta = 97.46^\\circ ⇒ D = R_\\oplus\\theta = 10,837\\text{ km}"),
            ("Great-circle apex lat:", "\\phi_{max} = \\arcsin(\\sqrt{1 - n_z^2}) = 85.74^\\circ\\text{ N}"),
            ("Half-arc above 66.56° N:", "\\cos u_{arc} = \\sin 66.56^\\circ / \\sin 85.74^\\circ ⇒ u = 23.07^\\circ"),
            ("(b) Arctic Circle fraction:", "f = 2 u_{arc} / \\theta = 46.14^\\circ / 97.46^\\circ = 47.3%"),
        ],
        row_h=62.0,
        eq_size=10.6,
    )
    return c


def nao2019_p10_sol() -> GGBCanvas:
    """Gyromagnetic ratio & empirical Magnetic Bode's Law M_{surf} ∝ L^α (Long Q10, sol only; P10_fig1 untouched)."""
    c = GGBCanvas(width=920, height=480, theme="ggb_match", title="USAAAO NAO 2019 Long Q10 — Gyromagnetic Model & Magnetic Bode's Law")

    # Top-left: Circling charge current loop (a)-(d)
    draw_box(c, 26, 24, 502, 162, stroke="card_stroke", fill="card_fill", fill_opacity=0.82)
    c.label(277, 46, "Parts (a)–(e): Classical Current Loop (μ = (e/2m) L) & Equatorial Dipole", color="black", size=11.4, bold=True, anchor="middle")
    lx, ly = 148.0, 122.0
    th = np.linspace(0, 2 * math.pi, 80)
    c.polyline([(lx + 58 * math.cos(t), ly + 22 * math.sin(t)) for t in th], stroke="blue", width=2.2)
    c.vector((lx, ly), (lx, ly - 54), color="crimson", width=2.6, label="\\vec{\\mu}, \\vec{L}", label_offset=(28, -4))
    c.point(lx + 58, ly, label="q = e, m", color="blue", r=4.8, offset=(34, 14), avoid_collisions=False, label_size=9.8)
    c.label(lx, ly + 40, "I = e v / (2π r),  A = π r²", color="blue", size=9.6, anchor="middle")

    # Equatorial dipole planet on right half of top panel
    px, py = 388.0, 118.0
    c.circle(px, py, 30.0, stroke="teal", fill="sky", fill_opacity=0.22, width=2.0)
    c.vector((px, py + 16), (px, py - 18), color="crimson", width=2.2)
    # Dipole field loops
    c.arc(px - 36, py, 36, -65, 65, stroke="teal", width=1.5, dash="4,3")
    c.arc(px + 36, py, 36, 115, 245, stroke="teal", width=1.5, dash="4,3")
    c.label(px, py + 48, "B_{eq} = (μ₀/4π) μ / r³  ⇒  M_{surf} = (μ₀/4π) μ", color="teal", size=9.6, bold=True, anchor="middle")

    # Bottom-left: Log-log M_{surf} vs L scaling (empirical α ≈ 0.86 vs linear α = 1 + inactive outliers!)
    p = Plot2D(
        c, rect=(74, 224, 454, 196),
        xlim=(28.2, 43.2), ylim=(10.0, 25.5),
        xlabel="log₁₀(Spin Angular Momentum L / [kg m² s⁻¹])",
        ylabel="log₁₀(M_{surf} / [T m³])",
        xticks=[30, 33, 36, 39, 42],
        yticks=[12, 16, 20, 24],
        title="Parts (f)–(h): Active Dynamos (α ≈ 0.86) vs. Extinct Outliers",
    )
    lL = np.linspace(29.0, 42.5, 120)
    # Empirical dynamo trend through Mercury (30, 12.7) and Sun (42, 23.5) -> slope ~0.86
    lM_emp = 12.7 + 0.86 * (lL - 30.0)
    lM_lin = 12.7 + 1.00 * (lL - 30.0)
    p.curve(lL, lM_emp, color="blue", width=2.6)
    p.curve(lL, lM_lin, color="muted", width=1.6, dash="5,4")

    # Active-dynamo bodies (SI T m^3)
    for lx_v, ly_v, nm, off in [
        (30.0, 12.7, "Mercury", (-12, -16)),
        (33.85, 15.9, "Earth", (-28, -14)),
        (38.6, 20.2, "Jupiter", (-34, -14)),
        (42.04, 23.48, "Sun", (-26, 12)),
    ]:
        p.marker(lx_v, ly_v, label=nm, color="blue", r=4.8, offset=off, label_size=9.6)

    # Inactive-dynamo outliers (below trend!)
    for lx_v, ly_v, nm, off in [
        (29.4, 11.4, "Moon", (-10, 16)),
        (32.3, 12.0, "Mars", (28, -6)),
        (31.2, 11.5, "Venus", (8, 16)),
    ]:
        p.marker(lx_v, ly_v, label=nm, color="crimson", r=4.6, offset=off, label_size=9.4)

    c.label(*p.pt(36.2, 22.8), "Model α = 1", color="muted", size=9.6, anchor="middle")
    c.label(*p.pt(39.4, 17.5), "Dynamo α ≈ 0.86", color="blue", size=9.8, bold=True, anchor="middle")

    info_card(
        c, 548.0, 26.0, 350.0, "Gyromagnetic & Dynamo Summary",
        [
            ("(a)–(c) Classical γ = e/(2m):", "|\\gamma_e| = 8.79\\times 10^{10}\\text{ C/kg},\\; \\gamma_n = 0"),
            ("(d)–(e) Surface moment:", "M_{surf} = B_{eq} r^3 = \\kappa L,\\; \\kappa = (\\mu_0/4\\pi)\\gamma"),
            ("(f) Mercury & Sun κ:", "5.1\\times 10^{-18}\\; /\\; 2.7\\times 10^{-19}\\text{ T m s kg}^{-1}"),
            ("(g) Log–log slope α:", "\\alpha \\approx 0.86\\; (\\text{key } 0.8) \\text{ vs. model } \\alpha = 1"),
            ("(h) Moon, Mars, Venus:", "\\text{No active dynamo (remanent / slow spin)}"),
        ],
        row_h=64.0,
        eq_size=10.4,
    )
    return c


def nao2019_p11_sol() -> GGBCanvas:
    """Cygnus X-1 binary mass function, X-ray disk & Kerr spin a_* = 0.61 (Long Q11, sol only; P11_fig1 untouched)."""
    c = GGBCanvas(width=920, height=480, theme="ggb_match", title="USAAAO NAO 2019 Long Q11 — Cygnus X-1 Binary & Kerr Spin Parameter (a_* = 0.61)")

    # Top-left: Cygnus X-1 / HDE 226868 binary & inner accretion disk geometry
    draw_box(c, 26, 24, 502, 172, stroke="card_stroke", fill="card_fill", fill_opacity=0.82)
    c.label(277, 46, "Cygnus X-1 (12.1 M_☉ BH) + HDE 226868 (30 M_☉ O-Supergiant, P = 5.6 d)", color="black", size=11.0, bold=True, anchor="middle")
    # Blue supergiant on left, CM in between, BH + accretion disk on right
    c.circle(122, 122, 34.0, stroke="blue", fill="sky", fill_opacity=0.45, width=2.2)
    c.label(122, 120, "HDE 226868", color="black", size=9.6, bold=True, anchor="middle")
    c.label(122, 134, "30 M_☉", color="blue", size=9.6, bold=True, anchor="middle")
    c.dashed((156, 122), (376, 122), color="muted", width=1.4, dash="4,3")
    c.point(212, 122, label="CM", color="black", r=3.8, offset=(0, 18), avoid_collisions=False, label_size=9.8)
    c.label(172, 108, "a₁ = 9.23×10⁹ m", color="blue", size=9.2, anchor="middle")
    # Accretion disk & BH
    th = np.linspace(0, 2 * math.pi, 80)
    c.polyline([(392 + 54 * math.cos(t), 122 + 18 * math.sin(t)) for t in th], stroke="amber", width=2.2)
    c.polyline([(392 + 28 * math.cos(t), 122 + 10 * math.sin(t)) for t in th], stroke="crimson", width=2.0, dash="3,2")
    c.circle(392, 122, 11.0, stroke="crimson", fill="black", width=2.2)
    c.label(392, 86, "Cygnus X-1 (12.1 M_☉)", color="crimson", size=10.2, bold=True, anchor="middle")
    c.label(392, 160, "r_{ISCO} = 67.7 km (3.79 r_g) | r_{peak} = 107.5 km", color="amber", size=9.4, bold=True, anchor="middle")

    # Bottom-left: Exact Plot2D of the Kerr ISCO relation given in Part (f)!
    p = Plot2D(
        c, rect=(74, 230, 454, 190),
        xlim=(0.0, 1.04), ylim=(0.5, 6.6),
        xlabel="Dimensionless Kerr Spin Parameter a_*",
        ylabel="r_{ISCO} / r_g",
        xticks=[0.0, 0.2, 0.4, 0.6, 0.8, 1.0],
        yticks=[1, 2, 3, 4, 5, 6],
        title="Part (f): Kerr ISCO Radius vs. Black Hole Spin a_*",
    )
    a_s = np.linspace(0.0, 1.0, 240)
    r_isco = np.sqrt(8.354 * ((2.0 - a_s) ** 2 - 1.0)) + 1.0
    p.curve(a_s, r_isco, color="crimson", width=2.7)

    # Mark Schwarzschild (0, 6.0), Cygnus X-1 (0.61, 3.79), and Extreme Kerr (1, 1.0)
    a_cyg = 2.0 - math.sqrt(1.0 + ((3.792 - 1.0) ** 2) / 8.354)  # 0.6097
    px_c, py_c = p.pt(a_cyg, 3.792)
    c.dashed((px_c, p.ty(0.5)), (px_c, py_c), color="blue", dash="4,4", width=1.6)
    c.dashed((p.tx(0.0), py_c), (px_c, py_c), color="blue", dash="4,4", width=1.6)
    p.marker(0.0, float(r_isco[0]), label="Schwarzschild (6 r_g)", color="muted", r=4.6, offset=(68, -6), label_size=9.6)
    p.marker(a_cyg, 3.792, label="Cygnus X-1 (a_* = 0.61)", color="blue", r=5.8, offset=(68, -14), label_size=10.4)
    p.marker(1.0, 1.0, label="Max Kerr (1 r_g)", color="teal", r=4.6, offset=(-52, -14), label_size=9.6)

    info_card(
        c, 548.0, 26.0, 350.0, "Cygnus X-1 Complete Solution",
        [
            ("(a)–(b) HDE 226868 orbit:", "e = 0.0265,\\quad a_1 = 9.23 \\times 10^9\\text{ m}"),
            ("(c) Cubic mass function:", "f(m) = 0.998\\,M_\\odot ⇒ m_2 = 12.1\\,M_\\odot"),
            ("(d) Disk T_{peak} (SP2, 1.5 keV):", "T_{peak} = T_{col}/(0.51\\times 1.7) = 4.04\\times 10^6\\text{ K}"),
            ("(e) Inner disk radius (η=0.63):", "r_{peak} = 107.5\\text{ km} ⇒ r_{last} = 67.7\\text{ km}"),
            ("(f) Spin (r_g = 17.86 km):", "r_{ISCO}/r_g = 3.792 ⇒ a_* \\approx 0.61"),
        ],
        row_h=64.0,
        eq_size=10.4,
    )
    return c


# ===========================================================================
# Complete Wave F3B Registry — 91 SVGs (17 _desc.svg + 74 _sol.svg) across 2014–2019
# ===========================================================================

GENERATORS: list[tuple[str, callable]] = [
    # 2014 (14 SVGs: 1 desc + 13 sol)
    ("p3_usaaao_nao_2014_sol.svg", nao2014_p3_sol),
    ("p4_usaaao_nao_2014_sol.svg", nao2014_p4_sol),
    ("p6_usaaao_nao_2014_sol.svg", nao2014_p6_sol),
    ("p8_usaaao_nao_2014_sol.svg", nao2014_p8_sol),
    ("p9_usaaao_nao_2014_sol.svg", nao2014_p9_sol),
    ("p10_usaaao_nao_2014_sol.svg", nao2014_p10_sol),
    ("p12_usaaao_nao_2014_sol.svg", nao2014_p12_sol),
    ("p13_usaaao_nao_2014_sol.svg", nao2014_p13_sol),
    ("p14_usaaao_nao_2014_sol.svg", nao2014_p14_sol),
    ("p16_usaaao_nao_2014_sol.svg", nao2014_p16_sol),
    ("p17_usaaao_nao_2014_desc.svg", nao2014_p17_desc),
    ("p17_usaaao_nao_2014_sol.svg", nao2014_p17_sol),
    ("p18_usaaao_nao_2014_sol.svg", nao2014_p18_sol),
    ("p19_usaaao_nao_2014_sol.svg", nao2014_p19_sol),
    # 2015 (19 SVGs: 5 desc + 14 sol)
    ("p1_usaaao_nao_2015_sol.svg", nao2015_p1_sol),
    ("p2_usaaao_nao_2015_sol.svg", nao2015_p2_sol),
    ("p3_usaaao_nao_2015_sol.svg", nao2015_p3_sol),
    ("p4_usaaao_nao_2015_sol.svg", nao2015_p4_sol),
    ("p5_usaaao_nao_2015_sol.svg", nao2015_p5_sol),
    ("p6_usaaao_nao_2015_sol.svg", nao2015_p6_sol),
    ("p7_usaaao_nao_2015_sol.svg", nao2015_p7_sol),
    ("p8_usaaao_nao_2015_desc.svg", nao2015_p8_desc),
    ("p8_usaaao_nao_2015_sol.svg", nao2015_p8_sol),
    ("p9_usaaao_nao_2015_sol.svg", nao2015_p9_sol),
    ("p10_usaaao_nao_2015_desc.svg", nao2015_p10_desc),
    ("p10_usaaao_nao_2015_sol.svg", nao2015_p10_sol),
    ("p11_usaaao_nao_2015_desc.svg", nao2015_p11_desc),
    ("p11_usaaao_nao_2015_sol.svg", nao2015_p11_sol),
    ("p12_usaaao_nao_2015_desc.svg", nao2015_p12_desc),
    ("p12_usaaao_nao_2015_sol.svg", nao2015_p12_sol),
    ("p13_usaaao_nao_2015_desc.svg", nao2015_p13_desc),
    ("p13_usaaao_nao_2015_sol.svg", nao2015_p13_sol),
    ("p14_usaaao_nao_2015_sol.svg", nao2015_p14_sol),
    # 2016 (17 SVGs: 3 desc + 14 sol)
    ("p1_usaaao_nao_2016_sol.svg", nao2016_p1_sol),
    ("p2_usaaao_nao_2016_sol.svg", nao2016_p2_sol),
    ("p3_usaaao_nao_2016_sol.svg", nao2016_p3_sol),
    ("p4_usaaao_nao_2016_sol.svg", nao2016_p4_sol),
    ("p5_usaaao_nao_2016_desc.svg", nao2016_p5_desc),
    ("p5_usaaao_nao_2016_sol.svg", nao2016_p5_sol),
    ("p6_usaaao_nao_2016_sol.svg", nao2016_p6_sol),
    ("p7_usaaao_nao_2016_sol.svg", nao2016_p7_sol),
    ("p8_usaaao_nao_2016_sol.svg", nao2016_p8_sol),
    ("p9_usaaao_nao_2016_sol.svg", nao2016_p9_sol),
    ("p10_usaaao_nao_2016_desc.svg", nao2016_p10_desc),
    ("p10_usaaao_nao_2016_sol.svg", nao2016_p10_sol),
    ("p11_usaaao_nao_2016_sol.svg", nao2016_p11_sol),
    ("p12_usaaao_nao_2016_sol.svg", nao2016_p12_sol),
    ("p13_usaaao_nao_2016_desc.svg", nao2016_p13_desc),
    ("p13_usaaao_nao_2016_sol.svg", nao2016_p13_sol),
    ("p14_usaaao_nao_2016_sol.svg", nao2016_p14_sol),
    # 2017 (11 SVGs: 3 desc + 8 sol)
    ("p1_usaaao_nao_2017_sol.svg", nao2017_p1_sol),
    ("p2_usaaao_nao_2017_sol.svg", nao2017_p2_sol),
    ("p3_usaaao_nao_2017_sol.svg", nao2017_p3_sol),
    ("p4_usaaao_nao_2017_desc.svg", nao2017_p4_desc),
    ("p4_usaaao_nao_2017_sol.svg", nao2017_p4_sol),
    ("p5_usaaao_nao_2017_sol.svg", nao2017_p5_sol),
    ("p6_usaaao_nao_2017_desc.svg", nao2017_p6_desc),
    ("p6_usaaao_nao_2017_sol.svg", nao2017_p6_sol),
    ("p7_usaaao_nao_2017_desc.svg", nao2017_p7_desc),
    ("p7_usaaao_nao_2017_sol.svg", nao2017_p7_sol),
    ("p8_usaaao_nao_2017_sol.svg", nao2017_p8_sol),
    # 2018 (16 SVGs: 2 desc + 14 sol)
    ("p1_usaaao_nao_2018_sol.svg", nao2018_p1_sol),
    ("p2_usaaao_nao_2018_sol.svg", nao2018_p2_sol),
    ("p3_usaaao_nao_2018_sol.svg", nao2018_p3_sol),
    ("p4_usaaao_nao_2018_sol.svg", nao2018_p4_sol),
    ("p5_usaaao_nao_2018_sol.svg", nao2018_p5_sol),
    ("p6_usaaao_nao_2018_sol.svg", nao2018_p6_sol),
    ("p7_usaaao_nao_2018_desc.svg", nao2018_p7_desc),
    ("p7_usaaao_nao_2018_sol.svg", nao2018_p7_sol),
    ("p8_usaaao_nao_2018_sol.svg", nao2018_p8_sol),
    ("p9_usaaao_nao_2018_sol.svg", nao2018_p9_sol),
    ("p10_usaaao_nao_2018_sol.svg", nao2018_p10_sol),
    ("p11_usaaao_nao_2018_sol.svg", nao2018_p11_sol),
    ("p12_usaaao_nao_2018_sol.svg", nao2018_p12_sol),
    ("p13_usaaao_nao_2018_desc.svg", nao2018_p13_desc),
    ("p13_usaaao_nao_2018_sol.svg", nao2018_p13_sol),
    ("p14_usaaao_nao_2018_sol.svg", nao2018_p14_sol),
    # 2019 (14 SVGs: 3 desc + 11 sol)
    ("p1_usaaao_nao_2019_sol.svg", nao2019_p1_sol),
    ("p2_usaaao_nao_2019_desc.svg", nao2019_p2_desc),
    ("p2_usaaao_nao_2019_sol.svg", nao2019_p2_sol),
    ("p3_usaaao_nao_2019_desc.svg", nao2019_p3_desc),
    ("p3_usaaao_nao_2019_sol.svg", nao2019_p3_sol),
    ("p4_usaaao_nao_2019_sol.svg", nao2019_p4_sol),
    ("p5_usaaao_nao_2019_sol.svg", nao2019_p5_sol),
    ("p6_usaaao_nao_2019_sol.svg", nao2019_p6_sol),
    ("p7_usaaao_nao_2019_sol.svg", nao2019_p7_sol),
    ("p8_usaaao_nao_2019_sol.svg", nao2019_p8_sol),
    ("p9_usaaao_nao_2019_desc.svg", nao2019_p9_desc),
    ("p9_usaaao_nao_2019_sol.svg", nao2019_p9_sol),
    ("p10_usaaao_nao_2019_sol.svg", nao2019_p10_sol),
    ("p11_usaaao_nao_2019_sol.svg", nao2019_p11_sol),
]


def main() -> int:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    for fname, fn in GENERATORS:
        canvas = fn()
        out_p = OUT_DIR / fname
        canvas.save(out_p)
        print(f"Generated {out_p.relative_to(REPO_ROOT)} ({out_p.stat().st_size / 1024:.1f} KB)")
    print(f"Total Wave F3B SVGs generated: {len(GENERATORS)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
