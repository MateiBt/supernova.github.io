#!/usr/bin/env python3
"""
Wave F4B Deterministic SVG Generator — USAAAO First Round 2021, 2022, 2023
(scripts/figures/waves/wave_f4b_usaaao_fr_2021_2023.py).

Imports exclusively from scripts/figures/ggb_engine.py (`theme="ggb_match"`) so
every First Round figure maintains 1:1 GeoGebra visual parity with Waves F1–F4A
while preserving all 25 existing Bucket A image tags (13 hand-made GeoGebra
`user-diagram` figures + 12 official exam diagram tags) completely untouched.

Outputs 44 deterministic SVGs (9 _desc.svg + 35 _sol.svg) across 35 figured
problems in js/data/usaaao_2021.js, usaaao_2022.js, and usaaao_2023.js into
assets/img/figures/usaaao_fr/.
"""

from __future__ import annotations

import math
import sys
from pathlib import Path

import numpy as np

REPO_ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(REPO_ROOT / "scripts" / "figures"))

from ggb_engine import GGBCanvas, Optics2D, Orbit2D, Plot2D, Sphere3D  # noqa: E402

OUT_DIR = REPO_ROOT / "assets" / "img" / "figures" / "usaaao_fr"


def info_card(
    c: GGBCanvas,
    x: float,
    y: float,
    w: float,
    title: str,
    rows: list[tuple[str, str]],
    row_h: float = 52.0,
    eq_size: float = 11.6,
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
    c.label(x + 15.0, y + 28.0, title, color="black", size=13.2, bold=True, halo=False)
    yy = y + 56.0
    for lbl, eq in rows:
        c.label(
            x + 15.0,
            yy,
            lbl,
            color="muted",
            size=10.8,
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


def multiline_label(
    c: GGBCanvas,
    x: float,
    y: float,
    lines: list[str],
    line_h: float = 12.8,
    **kwargs,
) -> None:
    """Render stacked single-line labels cleanly (GGBCanvas.label renders single horizontal lines)."""
    for idx, text in enumerate(lines):
        c.label(x, y + idx * line_h, text, **kwargs)


def horiz_vec(az_deg: float, alt_deg: float) -> np.ndarray:
    """Unit vector in local ENU coordinates (x=East, y=North, z=Zenith) from IAU Azimuth (N=0°, E=90°)."""
    az = math.radians(az_deg)
    al = math.radians(alt_deg)
    return np.array([math.cos(al) * math.sin(az), math.cos(al) * math.cos(az), math.sin(al)])


def eq_to_enu(phi_deg: float, dec_deg: float, ha_deg: float) -> np.ndarray:
    """Convert (dec, hour angle West positive) at latitude phi to local ENU unit vector."""
    phi = math.radians(phi_deg)
    dec = math.radians(dec_deg)
    ha = math.radians(ha_deg)
    x_e = -math.cos(dec) * math.sin(ha)
    y_n = math.sin(dec) * math.cos(phi) - math.cos(dec) * math.sin(phi) * math.cos(ha)
    z_u = math.sin(dec) * math.sin(phi) + math.cos(dec) * math.cos(phi) * math.cos(ha)
    return np.array([x_e, y_n, z_u])


def geo_vec(lat_deg: float, lon_deg: float) -> np.ndarray:
    """3D unit vector on Earth/celestial sphere (lat, lon east positive)."""
    la = math.radians(lat_deg)
    lo = math.radians(lon_deg)
    return np.array([math.cos(la) * math.cos(lo), math.cos(la) * math.sin(lo), math.sin(la)])


# ===========================================================================
# USAAAO 2021 FIRST ROUND — 14 SVGs (0 _desc + 14 _sol across 14 entries)
# ===========================================================================


def fr2021_q3_sol() -> GGBCanvas:
    """HD 209458b edge-on circular reflex orbit + exact Doppler RV curve (K = 85.9 m/s, P = 3.53 d)."""
    c = GGBCanvas(width=920, height=476, theme="ggb_match", title="USAAAO 2021 Q3 Solution — HD 209458b Edge-On Reflex Orbit & RV Curve")
    # Top panel: Edge-on barycentric reflex schematic
    draw_box(c, 34.0, 24.0, 474.0, 144.0)
    c.label(271.0, 45.0, "Edge-On Circular Reflex Orbit (i = 90°, e = 0, P = 3.53 d)", color="black", size=11.0, bold=True, anchor="middle")
    bx, by = 278.0, 106.0
    c.ellipse(bx, by, 124.0, 24.0, stroke="blue", width=1.8, dash="5,3")
    c.ellipse(bx, by, 30.0, 7.0, stroke="crimson", width=2.0)
    c.point(bx, by, label="COM", color="black", r=3.6, offset=(0, 22), avoid_collisions=False, label_size=9.2)
    c.body(bx - 30.0, by, 11.5, kind="sun")
    multiline_label(c, bx - 46.0, by - 30.0, ["HD 209458", "(1.15 M_☉)"], line_h=12.0, color="amber", size=9.0, bold=True, anchor="end")
    c.point(bx + 124.0, by, color="blue", r=5.2, avoid_collisions=False)
    multiline_label(c, bx + 124.0, by - 36.0, ["HD 209458b", "(0.71 M_{J})"], line_h=12.0, color="blue", size=9.2, bold=True, anchor="middle")
    c.vector((bx - 30.0, by + 16.0), (bx - 30.0, by + 46.0), color="crimson", width=2.2)
    multiline_label(c, bx - 40.0, by + 28.0, ["v_{r} = −K", "(toward Earth)"], line_h=12.0, color="crimson", size=9.0, bold=True, anchor="end")
    c.vector((448.0, 152.0), (448.0, 124.0), color="teal", width=2.0)
    c.label(448.0, 162.0, "Line of Sight", color="teal", size=9.0, bold=True, anchor="middle")

    # Bottom plot: Exact sinusoidal radial velocity curve v_r(t) = K sin(2pi t / P)
    p = Plot2D(
        c,
        rect=(78.0, 198.0, 430.0, 214.0),
        xlim=(0.0, 7.06), ylim=(-112.0, 112.0),
        xlabel="Orbital Time  t (days)",
        ylabel="Radial Velocity  v_{r} (m/s)",
        title="Stellar Doppler Reflex Curve: K = 86.3 m/s (Choice b: 85.9 m/s)",
        xticks=[0.0, 1.77, 3.53, 5.30, 7.06],
        yticks=[-86, -43, 0, 43, 86],
    )
    P_d = 3.53
    K = 86.28
    t = np.linspace(0.0, 2.0 * P_d, 400)
    vr = K * np.sin(2.0 * math.pi * t / P_d)
    p.hline(0.0, color="muted", dash="none", width=1.2)
    p.hline(K, color="crimson", dash="4,4", width=1.3)
    p.hline(-K, color="blue", dash="4,4", width=1.3)
    p.curve(t, vr, color="crimson", width=2.6)
    p.marker(0.25 * P_d, K, label="+K = +86 m/s (receding)", color="crimson", r=4.8, offset=(82, 12), label_size=9.2)
    p.marker(0.75 * P_d, -K, label="−K = −86 m/s (approaching)", color="blue", r=4.8, offset=(88, -14), label_size=9.2)
    p.vline(P_d, color="teal", dash="3,3", width=1.3)
    multiline_label(c, *p.pt(P_d + 0.16, 46.0), ["1 Period", "P = 3.53 d"], line_h=12.5, color="teal", size=9.2, bold=True, anchor="start")

    info_card(
        c, 526.0, 40.0, 366.0, "HD 209458 Reflex Speed",
        [
            ("Orbital parameters:", "P = 3.53\\text{ d},\\; M_p = 0.71\\,M_J,\\; M_* = 1.15\\,M_\\odot"),
            ("Circular edge-on law:", "K = (2\\pi G / P)^{1/3}\\, M_p / (M_* + M_p)^{2/3}"),
            ("Orbital speed factor:", "(2\\pi G / P)^{1/3} = 1.112\\times 10^{-5}\\text{ m/(s}\\cdot\\text{kg}^{1/3})"),
            ("Mass ratio term:", "M_p / M_{tot}^{2/3} = 7.76\\times 10^6\\text{ kg}^{1/3}"),
            ("Semi-amplitude K:", "K = 86.3\\text{ m/s} \\approx 85.9\\text{ m/s — (b)}"),
        ],
        row_h=64.0,
        eq_size=11.0,
    )
    return c


def fr2021_q7_sol() -> GGBCanvas:
    """Comet C/2020 F3 (NEOWISE) extreme eccentricity orbit (a = 268.5 AU, e = 0.99921, r_p = 0.212 AU)."""
    c = GGBCanvas(width=920, height=465, theme="ggb_match", title="USAAAO 2021 Q7 Solution — Comet NEOWISE Orbit & Perihelion Inset")
    # Top panel: Full extreme ellipse (visualized with e_vis=0.945 so ellipse shape is readable, labeled with exact a, r_a, r_p)
    draw_box(c, 34.0, 26.0, 474.0, 178.0)
    c.label(271.0, 46.0, "Long-Period Orbit of C/2020 F3 (NEOWISE): P = 4400 yr, e = 0.99921", color="black", size=10.8, bold=True, anchor="middle")
    cx_e, cy_e = 271.0, 110.0
    a_vis = 184.0
    e_vis = 0.945
    c_vis = a_vis * e_vis
    fx, fy = cx_e + c_vis, cy_e
    orb = Orbit2D(c, fx=fx, fy=fy, a=a_vis, e=e_vis, omega_deg=0.0)
    orb.draw(stroke="blue", width=2.4)
    c.dashed((cx_e - a_vis - 10, cy_e), (cx_e + a_vis + 14, cy_e), color="muted", width=1.1)
    c.body(fx, fy, 7.0, kind="sun")
    c.label(fx - 4, fy - 30, "Sun (F₁)", color="amber", size=9.2, bold=True, anchor="end")
    c.point(cx_e - a_vis, cy_e, label="Aphelion: 536.8 AU", color="blue", r=4.0, offset=(62, -20), avoid_collisions=False, label_size=9.4)
    c.segment((cx_e - a_vis, cy_e + 66.0), (cx_e, cy_e + 66.0), color="teal", width=1.8)
    c.label(cx_e - a_vis / 2, cy_e + 82.0, "a = P^{2/3} = 268.51 AU", color="teal", size=9.6, bold=True, anchor="middle")
    c.circle(fx + 5.0, fy, 16.0, stroke="crimson", width=1.4, dash="3,3")
    c.label(fx - 20.0, fy + 34.0, "Perihelion zoom (below)", color="crimson", size=9.2, bold=True, anchor="end")

    # Bottom panel: True-scale inner Solar System zoom (1.0 AU Earth, 0.387 AU Mercury, 0.212 AU NEOWISE perihelion!)
    draw_box(c, 34.0, 220.0, 474.0, 214.0)
    c.label(271.0, 242.0, "True-Scale Inner Solar System Zoom (r_{p} = 0.212 AU inside Mercury!)", color="crimson", size=10.8, bold=True, anchor="middle")
    zx, zy = 248.0, 336.0
    sc = 82.0  # 1 AU = 82 px
    c.circle(zx, zy, 1.0 * sc, stroke="blue", width=1.6, dash="5,3")
    c.circle(zx, zy, 0.387 * sc, stroke="muted", width=1.4, dash="4,3")
    c.body(zx, zy, 8.5, kind="sun")
    # Exact near-parabolic perihelion arc r(theta) = r_p * (1 + e) / (1 + e cos theta) -> passes right at (zx + 0.212*sc, zy)
    rp_au = 0.2121
    th = np.linspace(-2.15, 2.15, 220)
    rr = rp_au * (1.99921) / (1.0 + 0.99921 * np.cos(th))
    pts_c = [(zx + r * sc * math.cos(t), zy - r * sc * math.sin(t)) for r, t in zip(rr, th) if abs(r * sc * math.sin(t)) < 82 and (zx + r * sc * math.cos(t)) > 52]
    c.polyline(pts_c, stroke="crimson", width=2.8)
    px, py = zx + rp_au * sc, zy
    c.segment((zx, zy), (px, py), color="crimson", width=2.2)
    c.point(px, py, label="Perihelion: 0.212 AU", color="crimson", r=4.8, offset=(68, -14), avoid_collisions=False, label_size=9.8)
    c.label(zx + 0.387 * sc + 8, zy + 28, "Mercury (0.39 AU)", color="muted", size=9.0, bold=True, anchor="start")
    c.label(zx + 1.0 * sc + 8, zy + 46, "Earth (1.00 AU)", color="blue", size=9.4, bold=True, anchor="start")

    info_card(
        c, 526.0, 42.0, 366.0, "Comet NEOWISE Perihelion",
        [
            ("Orbital period & eccentricity:", "P = 4400\\text{ yr},\\quad e = 0.99921"),
            ("Kepler's 3rd Law (Solar units):", "a = P^{2/3} = (4400)^{2/3} = 268.51\\text{ AU}"),
            ("Perihelion factor (1 − e):", "1 - e = 1 - 0.99921 = 0.00079"),
            ("Perihelion distance r_{p}:", "r_p = a(1 - e) = 268.51 \\times 0.00079"),
            ("Exact result:", "r_p = 0.212\\text{ AU — Answer (b)}"),
        ],
        row_h=64.0,
        eq_size=11.3,
    )
    return c


def fr2021_q9_sol() -> GGBCanvas:
    """Open cluster angular diameter 30' at d = 500 pc + uniform-sphere virial theorem (771 m/s official key)."""
    c = GGBCanvas(width=920, height=455, theme="ggb_match", title="USAAAO 2021 Q9 Solution — Open Cluster Angular Projection & Virial Speed")
    # Left schematic: Observer sightline cone to uniform spherical cluster (N = 1000 M_sun)
    draw_box(c, 34.0, 34.0, 474.0, 376.0)
    c.label(271.0, 58.0, "Uniform Spherical Star Cluster (N = 1000 M_☉, d = 500 pc)", color="black", size=11.2, bold=True, anchor="middle")
    ox, oy = 84.0, 224.0
    cx, cy, R_px = 382.0, 224.0, 86.0

    # Sightline cone spanning angular diameter theta = 30'
    c.segment((ox, oy), (cx, cy - R_px), color="blue", width=1.8, dash="5,3")
    c.segment((ox, oy), (cx, cy + R_px), color="blue", width=1.8, dash="5,3")
    c.dashed((ox, oy), (cx, cy), color="muted", width=1.3)
    c.angle_arc((ox, oy), (cx, cy + R_px), (cx, cy - R_px), r=62.0, label="θ = 30'", color="blue", fill_opacity=0.16, math_label=False, label_size=10.4, label_radius_factor=1.45)
    c.point(ox, oy, color="black", r=4.6, avoid_collisions=False)
    multiline_label(c, ox, oy + 20.0, ["Observer", "(Earth)"], line_h=12.5, color="black", size=9.6, bold=True, anchor="middle")
    c.label((ox + cx) / 2 - 16, oy + 22, "d = 500 pc", color="muted", size=10.2, bold=True, anchor="middle")

    # Uniform cluster sphere with random star dots + random velocity vectors
    c.circle(cx, cy, R_px, stroke="teal", fill="teal", fill_opacity=0.14, width=2.2)
    star_pts = [
        (-42, -32, 16, -12), (24, -46, -14, -10), (-18, 12, -12, 16),
        (38, 22, 14, 14), (0, -8, 18, 4), (-36, 44, 12, -14),
        (16, 48, -16, 8), (48, -14, -10, 18), (-14, -52, 14, 12),
    ]
    for sx, sy, vx, vy in star_pts:
        c.point(cx + sx, cy + sy, color="amber", r=3.2, avoid_collisions=False)
        c.vector((cx + sx, cy + sy), (cx + sx + vx, cy + sy + vy), color="crimson", width=1.4)

    c.segment((cx, cy - R_px), (cx, cy + R_px), color="teal", width=1.6)
    c.label(cx + 8, cy - R_px - 14, "D = θ d = 4.36 pc", color="teal", size=10.0, bold=True, anchor="middle")
    c.label(271.0, 356.0, "Virial balance: 2⟨K⟩ + ⟨U⟩ = 0  ⇒  v_{rms} = √(3GM / 5r)", color="crimson", size=10.4, bold=True, anchor="middle")
    c.label(271.0, 384.0, "Official key uses r = θd (771 m/s); true R = θd/2 gives 1088 m/s", color="muted", size=9.4, anchor="middle")

    info_card(
        c, 526.0, 40.0, 366.0, "Open Cluster Virial Speed",
        [
            ("Cluster mass & distance:", "M = 1000\\,M_\\odot,\\quad d = 500\\text{ pc}"),
            ("Angular diameter θ = 30':", "\\theta = 8.727\\times 10^{-3}\\text{ rad}"),
            ("Virial theorem (2K = −U):", "v_{rms} = \\sqrt{3 G M / (5 r)}"),
            ("Official key (r = θ d):", "r = 1.346\\times 10^{17}\\text{ m} ⇒ v = 771\\text{ m/s}"),
            ("True radius (r = θd/2):", "v_{true} = 1088\\text{ m/s} \\;(\\text{Key: (e)})"),
        ],
        row_h=64.0,
        eq_size=11.1,
    )
    return c


def fr2021_q10_sol() -> GGBCanvas:
    """Exact numpy-computed Solar Analemma: real Earth (ε=23.44°, e=0.0167) figure-8 vs ε=0° equatorial arc."""
    c = GGBCanvas(width=920, height=465, theme="ggb_match", title="USAAAO 2021 Q10 Solution — Solar Analemma at ε = 23.44° vs. Zero Obliquity (ε = 0°)")
    p = Plot2D(
        c,
        rect=(78.0, 48.0, 434.0, 344.0),
        xlim=(-20.0, 20.0), ylim=(-28.0, 28.0),
        xlabel="Equation of Time  ΔRA  (minutes of time; East ← → West)",
        ylabel="Solar Declination  δ_☉  (degrees)",
        title="Exact Analemma: Real Earth (ε = 23.44°) vs. Zero Tilt (ε = 0°)",
        xticks=[-16, -8, 0, 8, 16],
        yticks=[-23.4, -12, 0, 12, 23.4],
    )
    # Exact Kepler equation solver for Earth e = 0.01671, perihelion ~ Jan 3 (mean anomaly M)
    e = 0.01671
    eps = math.radians(23.439)
    # Longitude of perihelion from vernal equinox: ~ 282.9° (Jan 3 is ~13 days after Dec 21 = 270°)
    varpi = math.radians(282.94)
    M = np.linspace(0.0, 2.0 * math.pi, 400)
    E = M.copy()
    for _ in range(8):
        E = E - (E - e * np.sin(E) - M) / (1.0 - e * np.cos(E))
    nu = 2.0 * np.arctan2(np.sqrt(1.0 + e) * np.sin(E / 2.0), np.sqrt(1.0 - e) * np.cos(E / 2.0))
    lam = (nu + varpi) % (2.0 * math.pi)
    L_mean = (M + varpi) % (2.0 * math.pi)

    # Real Earth (eps = 23.44°): RA = atan2(cos(eps)*sin(lam), cos(lam)), dec = asin(sin(eps)*sin(lam))
    ra_real = np.arctan2(math.cos(eps) * np.sin(lam), np.cos(lam))
    dec_real = np.degrees(np.arcsin(math.sin(eps) * np.sin(lam)))
    eot_real_rad = (L_mean - ra_real + math.pi) % (2.0 * math.pi) - math.pi
    eot_real_min = np.degrees(eot_real_rad) * 4.0  # 1° = 4 min of time!

    # Zero-obliquity Earth (eps = 0°, e = 0.01671): dec = 0 always, EoT = M - nu (pure eccentricity equation of center!)
    eot_zero_rad = (M - nu + math.pi) % (2.0 * math.pi) - math.pi
    eot_zero_min = np.degrees(eot_zero_rad) * 4.0  # oscillates ±7.65 min along celestial equator!
    dec_zero = np.zeros_like(eot_zero_min)

    p.hline(0.0, color="muted", dash="4,4", width=1.2)
    p.vline(0.0, color="muted", dash="4,4", width=1.2)
    p.curve(eot_real_min, dec_real, color="blue", width=2.2, dash="5,4")
    p.curve(eot_zero_min, dec_zero, color="crimson", width=3.8)
    p.marker(float(np.min(eot_zero_min)), 0.0, color="crimson", r=4.6)
    p.marker(float(np.max(eot_zero_min)), 0.0, color="crimson", r=4.6)

    multiline_label(c, *p.pt(-11.0, 21.5), ["Real Earth (ε = 23.44°)", "Asymmetric Figure-8"], line_h=12.8, color="blue", size=9.4, bold=True, anchor="middle")
    multiline_label(c, *p.pt(0.0, -7.2), ["Zero Obliquity (ε = 0°, e = 0.0167)", "E–W Great-Circle Arc (±7.7 min)"], line_h=12.8, color="crimson", size=9.4, bold=True, anchor="middle")
    c.label(*p.pt(12.5, -21.5), "Dec 21", color="blue", size=9.0, anchor="start")
    c.label(*p.pt(8.5, 22.0), "Jun 21", color="blue", size=9.0, anchor="start")

    info_card(
        c, 534.0, 42.0, 360.0, "Zero-Obliquity Analemma",
        [
            ("North–South excursion (δ_☉):", "\\varepsilon = 0^\\circ ⇒ \\delta_\\odot(t) \\equiv 0^\\circ\\text{ (all year)}"),
            ("Ecliptic vs. Equator:", "\\text{Sun stays strictly on Celestial Equator}"),
            ("East–West drift (e = 0.0167):", "EoT = M - \\nu \\approx -2e\\sin M\\; (\\pm 7.7\\text{ min})"),
            ("Resulting sky path:", "\\text{Horizontal arc of great circle (Equator)}"),
            ("Matching choice:", "\\text{Arc of a great circle — Answer (c)}"),
        ],
        row_h=64.0,
        eq_size=11.0,
    )
    return c


def fr2021_q11_sol() -> GGBCanvas:
    """Core vs surface temperature & T_C/T_S ratio comparison across Sirius B (WD), Sun (MS), Arcturus (RG)."""
    c = GGBCanvas(width=920, height=465, theme="ggb_match", title="USAAAO 2021 Q11 Solution — Core-to-Surface Temperature Ratios (Sirius B < Sun < Arcturus)")
    p = Plot2D(
        c,
        rect=(86.0, 48.0, 426.0, 344.0),
        xlim=(0.3, 3.7), ylim=(3.2, 8.6),
        xlabel="Stellar Type  [Sirius B (WD)  |  Sun (MS)  |  Arcturus (Red Giant)]",
        ylabel="log₁₀(Temperature / K)",
        title="Core T_{C} vs. Surface T_{S} Span = log₁₀(T_{C} / T_{S})",
        xticks=[1, 2, 3],
        yticks=[4, 5, 6, 7, 8],
    )
    # Exact log10 temperatures matching solutionHtml:
    # 1: Sirius B (T_S = 25,000 K -> 4.40, T_C = 2e7 K -> 7.30, span = 2.90 -> ratio ~ 800)
    # 2: Sun (T_S = 5,800 K -> 3.76, T_C = 1.5e7 K -> 7.18, span = 3.41 -> ratio ~ 2,600)
    # 3: Arcturus (T_S = 4,300 K -> 3.63, T_C = 1.0e8 K -> 8.00, span = 4.37 -> ratio ~ 23,000)
    stars = [
        (1.0, math.log10(25000.0), math.log10(2.0e7), "Sirius B (WD)", "T_{C}/T_{S} ≈ 800", "blue"),
        (2.0, math.log10(5800.0), math.log10(1.5e7), "Sun (G2V)", "T_{C}/T_{S} ≈ 2600", "amber"),
        (3.0, math.log10(4300.0), math.log10(1.0e8), "Arcturus (RG)", "T_{C}/T_{S} ≈ 23000", "crimson"),
    ]
    for xi, ls, lc, name, ratio_lbl, col in stars:
        p1 = p.pt(xi, ls)
        p2 = p.pt(xi, lc)
        # Shaded vertical temperature-span bar
        draw_box(c, p1[0] - 18.0, p2[1], 36.0, p1[1] - p2[1], stroke=col, fill=col, fill_opacity=0.18, width=1.8)
        p.marker(xi, lc, color=col, r=5.2)
        p.marker(xi, ls, color=col, r=5.2)
        c.label(p1[0], p2[1] - 10, f"T_{{C}}", color=col, size=9.2, bold=True, anchor="middle")
        c.label(p1[0], p1[1] + 14, name, color=col, size=9.2, bold=True, anchor="middle")
        c.label(p1[0], (p1[1] + p2[1]) / 2 + 4, ratio_lbl, color="black", size=8.8, bold=True, anchor="middle")

    info_card(
        c, 534.0, 42.0, 360.0, "Core / Surface Ratio T_{C}/T_{S}",
        [
            ("Sirius B (Isothermal WD):", "T_C \\sim 2\\times 10^7\\text{ K},\\; T_S \\approx 25000\\text{ K}"),
            ("Sirius B ratio:", "T_{S,C} / T_{S,S} \\sim 800"),
            ("Sun (Main Sequence):", "1.5\\times 10^7 / 5800 \\approx 2600"),
            ("Arcturus (He-core Red Giant):", "10^8 / 4300 \\approx 23000"),
            ("Strict ordering:", "\\text{Sirius B} < \\text{Sun} < \\text{Arcturus — (d)}"),
        ],
        row_h=64.0,
        eq_size=11.1,
    )
    return c


def fr2021_q12_sol() -> GGBCanvas:
    """Equatorial rotating star Doppler limb shifts ±Δλ = 0.043 Å around H-alpha -> P = 29.6 d."""
    c = GGBCanvas(width=920, height=465, theme="ggb_match", title="USAAAO 2021 Q12 Solution — Stellar Rotational Doppler Shift & Period (29.6 d)")
    # Top panel: Rotating star viewed in equatorial plane (sin i = 1)
    draw_box(c, 34.0, 26.0, 474.0, 206.0)
    c.label(271.0, 48.0, "Equatorial View (sin i = 1, R_{*} = 8×10⁵ km, v_{eq} = 1.96 km/s)", color="black", size=11.0, bold=True, anchor="middle")
    sx, sy, rs = 271.0, 146.0, 48.0
    c.circle(sx, sy, rs, stroke="amber", fill="gold_fill", fill_opacity=0.45, width=2.2)
    c.dashed((sx, sy - rs - 14), (sx, sy + rs + 14), color="muted", width=1.4)
    c.label(sx, sy - rs - 18, "Spin Axis (ω)", color="muted", size=9.2, bold=True, anchor="middle")
    # Curved spin arrow around axis
    c.arc(sx, sy, 22.0, 150.0, 30.0, stroke="black", width=1.6, arrow_end=True)

    # Left limb approaching (blueshifted), right limb receding (redshifted)
    c.vector((sx - rs, sy), (sx - rs, sy + 46.0), color="blue", width=2.8)
    multiline_label(c, sx - rs - 14, sy + 6.0, ["Approaching Limb", "v_{eq} toward Earth", "(Blueshift −Δλ)"], line_h=12.5, color="blue", size=9.0, bold=True, anchor="end")
    c.vector((sx + rs, sy), (sx + rs, sy - 46.0), color="crimson", width=2.8)
    multiline_label(c, sx + rs + 14, sy - 38.0, ["Receding Limb", "v_{eq} away", "(Redshift +Δλ)"], line_h=12.5, color="crimson", size=9.0, bold=True, anchor="start")
    c.label(sx, sy + rs + 26.0, "Observer in Equatorial Plane", color="teal", size=9.2, bold=True, anchor="middle")

    # Bottom panel: Rotational Doppler profile around H-alpha (656.3 nm)
    p = Plot2D(
        c,
        rect=(78.0, 258.0, 430.0, 146.0),
        xlim=(-0.08, 0.08), ylim=(0.0, 1.15),
        xlabel="Wavelength Offset  λ − λ₀  (Å)   [λ₀ = 6563 Å]",
        ylabel="Norm. Flux",
        title="H-α Line-Wing Shift: Δλ = ±0.043 Å ⇒ v_{eq} = c Δλ / λ₀",
        xticks=[-0.08, -0.043, 0.0, 0.043, 0.08],
        yticks=[0.0, 0.5, 1.0],
    )
    dl = np.linspace(-0.08, 0.08, 300)
    dl0 = 0.043
    # Rotationally broadened absorption line (semi-elliptical kernel width ±0.043 Å)
    depth = np.where(np.abs(dl) <= dl0, 0.72 * np.sqrt(np.maximum(0.0, 1.0 - (dl / dl0) ** 2)), 0.0)
    flux = 1.0 - depth
    p.curve(dl, flux, color="black", width=2.4)
    p.vline(-dl0, color="blue", dash="4,3", width=1.6)
    p.vline(dl0, color="crimson", dash="4,3", width=1.6)
    p.vline(0.0, color="muted", dash="3,3", width=1.2)
    c.label(*p.pt(-0.045, 0.34), "−Δλ", color="blue", size=9.6, bold=True, anchor="end")
    c.label(*p.pt(0.045, 0.34), "+Δλ", color="crimson", size=9.6, bold=True, anchor="start")

    info_card(
        c, 526.0, 42.0, 366.0, "Rotational Period from H-α",
        [
            ("Given H-α wing shift:", "\\Delta\\lambda = 4.3\\times 10^{-12}\\text{ m},\\; \\lambda_0 = 656.3\\text{ nm}"),
            ("Equatorial speed (sin i = 1):", "v_{eq} = c\\,\\Delta\\lambda / \\lambda_0 = 1964.2\\text{ m/s}"),
            ("Stellar circumference:", "2\\pi R_* = 2\\pi(8\\times 10^8\\text{ m}) = 5.027\\times 10^9\\text{ m}"),
            ("Rotation period (s):", "P = 2\\pi R_* / v_{eq} = 2.559\\times 10^6\\text{ s}"),
            ("Convert to days:", "P = 29.62\\text{ d} \\approx 29.59\\text{ d — (a)}"),
        ],
        row_h=64.0,
        eq_size=11.1,
    )
    return c


def fr2021_q15_sol() -> GGBCanvas:
    """Zero-energy parabolic interstellar capture trajectory (e = 1, E = 0, r_p = 4.64 AU -> v_p = 19.6 km/s)."""
    c = GGBCanvas(width=920, height=455, theme="ggb_match", title="USAAAO 2021 Q15 Solution — Parabolic Interstellar Comet Capture (v_p = 19.6 km/s)")
    draw_box(c, 34.0, 32.0, 474.0, 384.0)
    c.label(271.0, 56.0, "Parabolic Capture Trajectory (e = 1, E = 0, r_{p} = 4.64 AU)", color="black", size=11.2, bold=True, anchor="middle")
    fx, fy = 264.0, 228.0
    sc = 17.5  # 1 AU = 17.5 px -> r_p = 4.64 AU = 81.2 px, Jupiter = 5.20 AU = 91.0 px!
    c.circle(fx, fy, 1.0 * sc, stroke="blue", width=1.4, dash="3,3")
    c.circle(fx, fy, 5.20 * sc, stroke="muted", width=1.4, dash="5,4")
    c.dashed((52.0, fy), (490.0, fy), color="muted", width=1.2)
    c.body(fx, fy, 10.0, kind="sun")
    c.label(fx - 14.0, fy + 24.0, "Sun (M_☉)", color="amber", size=9.8, bold=True, anchor="end")

    # Exact parabola r(theta) = 2 r_p / (1 + cos theta), vertex at (fx + r_p*sc, fy)
    rp_px = 4.64 * sc
    th = np.linspace(-1.92, 1.92, 260)
    rr = 2.0 * rp_px / (1.0 + np.cos(th))
    pts = [(fx + r * math.cos(t), fy - r * math.sin(t)) for r, t in zip(rr, th) if 50.0 <= (fx + r * math.cos(t)) <= 490.0 and 74.0 <= (fy - r * math.sin(t)) <= 394.0]
    c.polyline(pts, stroke="crimson", width=2.8)

    # Perihelion point & tangent velocity vector v_p
    px, py = fx + rp_px, fy
    c.segment((fx, fy), (px, py), color="teal", width=2.2)
    c.label((fx + px) / 2, fy - 10, "r_{p} = 4.64 AU", color="teal", size=9.8, bold=True, anchor="middle")
    c.point(px, py, label="Perihelion", color="crimson", r=5.0, offset=(16, 22), avoid_collisions=False, label_size=9.8)
    c.vector((px, py), (px, py - 64.0), color="crimson", width=2.6)
    multiline_label(c, px + 12, py - 56.0, ["v_{p} = √(2GM_☉/r_{p})", "= 19.6 km/s"], line_h=13.0, color="crimson", size=9.6, bold=True, anchor="start")

    # Incoming asymptote label (v_inf ~ 0)
    multiline_label(c, 50.0, 92.0, ["From ISM (v_∞ ≈ 0)", "Specific energy E = 0"], line_h=13.0, color="blue", size=9.4, bold=True, anchor="start")
    c.label(fx - 5.20 * sc + 12, fy + 82, "Jupiter Orbit (5.20 AU)", color="muted", size=9.0, anchor="start")
    c.label(271.0, 400.0, "Comet mass m = 7.15×10¹⁶ kg cancels out of v_{p}!", color="black", size=9.8, bold=True, anchor="middle")

    info_card(
        c, 526.0, 42.0, 366.0, "Parabolic Capture Speed",
        [
            ("Initial ISM state (r → ∞):", "v_\\infty \\approx 0 ⇒ \\varepsilon = 0\\text{ (parabolic)}"),
            ("Energy conservation at r_{p}:", "(1/2)v_p^2 - G M_\\odot / r_p = 0"),
            ("Escape-speed formula:", "v_p = \\sqrt{2 G M_\\odot / r_p}"),
            ("Substitute r_{p} = 4.64 AU:", "r_p = 6.941\\times 10^{11}\\text{ m}"),
            ("Perihelion speed:", "v_p = 19.56\\text{ km/s} \\approx 19.6\\text{ km/s — (e)}"),
        ],
        row_h=64.0,
        eq_size=11.3,
    )
    return c


def fr2021_q16_sol() -> GGBCanvas:
    """Polar celestial meridian clock dial: Chicago LST = 20h -> GMST = 1h50m36s -> Δs = 19h54m27s -> CST 13h51m11s."""
    c = GGBCanvas(width=920, height=465, theme="ggb_match", title="USAAAO 2021 Q16 Solution — Sidereal Meridian Clock (Chicago LST → Civil Time)")
    cx, cy, R = 232.0, 246.0, 138.0
    c.circle(cx, cy, R, stroke="black", fill="card_fill", fill_opacity=0.22, width=2.0)
    c.point(cx, cy, label="NP", color="black", r=4.2, offset=(-16, -14), avoid_collisions=False, label_size=10.0)
    c.label(cx + 12, 38.0, "Equatorial Sidereal Meridian Dial (View Above North Pole, CCW = East)", color="black", size=10.4, bold=True, anchor="middle")

    # Place Vernal Equinox (♈, 0h) at RIGHT (0°), then increasing meridian angle CCW (East)!
    # GMST(0h UT) = 5h 56m 9.4s = 89.04° CCW from ♈
    # GMST(target) = 1h 50m 36s = 27.65° CCW from ♈ -> elapsed sidereal rotation CCW = 360° - (89.04 - 27.65) = 298.61° (19h 54m 26.6s)!
    # Chicago meridian is 87.65° WEST (clockwise) of Greenwich -> at 27.65° - 87.65° = -60.0° (= 300° = 20h 00m LST!)
    def dial_pt(deg, rad=R):
        a = math.radians(deg)
        return (cx + rad * math.cos(a), cy - rad * math.sin(a))

    p_eq = dial_pt(0.0)
    p_gm0 = dial_pt(89.04)
    p_gm1 = dial_pt(27.65)
    p_chi = dial_pt(-60.0)

    c.segment((cx, cy), p_eq, color="amber", width=2.2)
    c.segment((cx, cy), p_gm0, color="muted", width=1.8, dash="5,4")
    c.segment((cx, cy), p_gm1, color="blue", width=2.6)
    c.segment((cx, cy), p_chi, color="crimson", width=2.6)

    # Sidereal elapsed arc CCW from GMST_0 (89.04°) around to GMST (27.65° + 360°)
    c.arc(cx, cy, 86.0, 89.04, 387.65, stroke="teal", width=2.4, arrow_end=True)
    multiline_label(c, cx - 44.0, cy + 36.0, ["Δs = 19ʰ 54ᵐ 27ˢ", "(×0.99727 → UT)"], line_h=12.5, color="teal", size=9.0, bold=True, anchor="middle")

    # Longitude offset arc (87.65° = 5h 50m 36s West from Greenwich to Chicago)
    c.angle_arc((cx, cy), p_chi, p_gm1, r=50.0, label="λ_W = 5ʰ51ᵐ", color="crimson", fill_opacity=0.16, math_label=False, label_size=9.0, label_radius_factor=1.55)

    c.point(*p_eq, label="♈ (0ʰ)", color="amber", r=4.8, offset=(26, 4), avoid_collisions=False, label_size=10.2)
    c.point(*p_gm0, color="muted", r=4.4, avoid_collisions=False)
    multiline_label(c, p_gm0[0] - 12, p_gm0[1] - 26, ["Greenwich @ 0ʰ UT", "(5ʰ 56ᵐ 9ˢ)"], line_h=12.0, color="muted", size=9.0, bold=True, anchor="end")
    c.point(*p_gm1, color="blue", r=5.0, avoid_collisions=False)
    multiline_label(c, p_gm1[0] + 12, p_gm1[1] - 16, ["Greenwich now", "(GMST 1ʰ 51ᵐ)"], line_h=12.0, color="blue", size=9.0, bold=True, anchor="start")
    c.point(*p_chi, color="crimson", r=5.2, avoid_collisions=False)
    multiline_label(c, p_chi[0] + 14, p_chi[1] + 6, ["Chicago now", "(LST = 20ʰ 00ᵐ)"], line_h=12.5, color="crimson", size=9.2, bold=True, anchor="start")
    c.label(cx + 12, cy + R + 34, "Sidereal rate (365.2422 / 366.2422 = 0.99727) saves 3ᵐ 16ˢ vs naive!", color="black", size=9.8, bold=True, anchor="middle")

    info_card(
        c, 520.0, 40.0, 372.0, "Chicago LST → Civil Time",
        [
            ("Chicago West longitude:", "\\lambda_W = 87.65^\\circ / 15 = 5^h 50^m 36^s"),
            ("Greenwich Sidereal Time:", "GMST = (20^h + 5^h 50^m 36^s) - 24^h = 1^h 50^m 36^s"),
            ("Elapsed sidereal interval:", "\\Delta s = 25^h 50^m 36^s - 5^h 56^m 09^s = 19^h 54^m 27^s"),
            ("Convert sidereal → solar UT:", "UT = 19.9074^h \\times 0.99727 = 19^h 51^m 11^s"),
            ("Apply Chicago zone (UT−6):", "t_{Chi} = 19^h 51^m 11^s - 6^h = 13^h 51^m 11^s\\text{ — (e)}"),
        ],
        row_h=64.0,
        eq_size=10.8,
    )
    return c


def fr2021_q18_sol() -> GGBCanvas:
    """Linear transit ephemeris T_N = T_0 + NP & linear worst-case uncertainty fan out to N = 23."""
    c = GGBCanvas(width=920, height=465, theme="ggb_match", title="USAAAO 2021 Q18 Solution — TESS Transit Ephemeris & Linear Error Growth (N = 23)")
    p = Plot2D(
        c,
        rect=(82.0, 48.0, 430.0, 344.0),
        xlim=(0.0, 25.0), ylim=(-4.2, 4.2),
        xlabel="Elapsed Orbital Cycles  N  (Period P = 4.756 d)",
        ylabel="Timing Uncertainty Residual  T_{N} − (T₀ + NP)  (10⁻³ d)",
        title="Transit Ephemeris Error Fan: ΔT_{N} = ΔT₀ + N ΔP",
        xticks=[0, 5, 10, 15, 20, 23],
        yticks=[-3.23, -2.7, 0.0, 2.7, 3.23],
    )
    N = np.linspace(0.0, 24.0, 200)
    dt0 = 2.7008  # in 10^-3 days
    dp = 0.023    # in 10^-3 days
    err_lin = dt0 + N * dp
    err_quad = np.sqrt(dt0 ** 2 + (N * dp) ** 2)

    p.fill_between(N, err_lin, -err_lin, fill="crimson", fill_opacity=0.12)
    p.fill_between(N, err_quad, -err_quad, fill="blue", fill_opacity=0.14)
    p.hline(0.0, color="black", dash="none", width=1.6)
    p.curve(N, err_lin, color="crimson", width=2.4)
    p.curve(N, -err_lin, color="crimson", width=2.4)
    p.curve(N, err_quad, color="blue", width=1.8, dash="5,4")
    p.curve(N, -err_quad, color="blue", width=1.8, dash="5,4")
    p.vline(23.0, color="teal", dash="4,3", width=1.6)

    p.marker(0.0, dt0, label="Initial ±2.701×10⁻³ d", color="blue", r=4.4, offset=(78, 14), label_size=9.2)
    p.marker(23.0, 3.2298, color="crimson", r=5.0)
    multiline_label(c, *p.pt(22.2, 3.88), ["Linear bound:", "±3.230×10⁻³ d (d)"], line_h=12.2, color="crimson", size=9.0, bold=True, anchor="end")
    p.marker(23.0, 2.7521, color="blue", r=4.2)
    multiline_label(c, *p.pt(12.2, -1.05), ["Quadrature √(ΔT₀² + (NΔP)²) = ±2.752×10⁻³ d", "(Conservative linear bound used in key)"], line_h=12.5, color="blue", size=8.8, bold=True, anchor="middle")

    info_card(
        c, 534.0, 42.0, 360.0, "TOI 402.01 Ephemeris (N=23)",
        [
            ("Reference epoch & period:", "T_0 = 2139.1,\\quad P = 4.756\\text{ d}"),
            ("23rd transit midpoint:", "T_{23} = 2139.1 + 23(4.756) = 2248.488\\text{ d}"),
            ("Period uncertainty growth:", "23\\,\\Delta P = 23(0.000023) = 0.000529\\text{ d}"),
            ("Linear upper bound ΔT_{23}:", "\\Delta T_{23} = 0.0027008 + 0.000529 = 0.0032298"),
            ("Predicted transit epoch:", "2248.488 \\pm 0.0032298\\text{ TESS JD — (d)}"),
        ],
        row_h=64.0,
        eq_size=10.9,
    )
    return c


def fr2021_q21_sol() -> GGBCanvas:
    """3D oblique projection of triangular meridian gnomon (φ=38°, A_g=2 m²) onto horizontal dial at Vernal Equinox 3pm (H=45°)."""
    c = GGBCanvas(width=920, height=465, theme="ggb_match", title="USAAAO 2021 Q21 Solution — Horizontal Sundial Oblique Shadow Projection (2.54 m²)")
    # Exact 3D isometric-like projection onto 2D canvas: x_east, y_north, z_up
    def proj(xe: float, yn: float, zu: float) -> tuple[float, float]:
        ox, oy = 216.0, 326.0
        # North goes upper-right, East goes lower-right, Up goes straight up
        sx = ox + 0.88 * xe + 0.52 * yn
        sy = oy + 0.34 * xe - 0.42 * yn - 1.00 * zu
        return (sx, sy)

    # Dial ground plane outline (horizontal ellipse / parallelogram)
    c.polygon([proj(-40, -25, 0), proj(220, -25, 0), proj(220, 210, 0), proj(-40, 210, 0)], stroke="card_stroke", fill="card_fill", fill_opacity=0.45, width=1.4)
    c.dashed(proj(0, -15, 0), proj(0, 195, 0), color="muted", width=1.3)
    c.dashed(proj(-25, 0, 0), proj(195, 0, 0), color="muted", width=1.3)
    c.label(*proj(-18, 214, 0), "North (Meridian)", color="muted", size=9.4, bold=True, anchor="middle")
    c.label(*proj(202, -4, 0), "East", color="muted", size=9.4, bold=True, anchor="start")

    # Right triangular gnomon in North-South vertical meridian plane:
    L = 126.0
    H = L * math.tan(math.radians(38.0))  # 98.44
    x_perp = H * math.tan(math.radians(45.0)) / math.cos(math.radians(38.0))  # 124.92
    y_sh = L + H * math.tan(math.radians(38.0))  # 202.91
    pO = proj(0, 0, 0)
    pB = proj(0, L, 0)
    pT = proj(0, L, H)
    pS = proj(x_perp, y_sh, 0)
    pProjBase = proj(0, y_sh, 0)

    # Vertical gnomon triangle (filled blue) & Horizontal shadow triangle O-B-S (filled grey/crimson)
    c.polygon([pO, pB, pS], stroke="crimson", fill="crimson", fill_opacity=0.20, width=2.2)
    c.polygon([pO, pB, pT], stroke="blue", fill="blue", fill_opacity=0.22, width=2.4)

    # Sunlight ray from upper-left through top vertex T down to shadow tip S!
    ray_dir = (pS[0] - pT[0], pS[1] - pT[1])
    pSun = (pT[0] - 0.62 * ray_dir[0], pT[1] - 0.62 * ray_dir[1])
    c.dashed(pSun, pS, color="amber", width=1.8)
    c.body(pSun[0], pSun[1], 11.0, kind="sun")
    multiline_label(c, pSun[0] + 18.0, pSun[1] - 18.0, ["Equinox 3pm Sun", "(δ = 0°, H = 45°)"], line_h=12.5, color="amber", size=9.4, bold=True, anchor="start")

    # Perpendicular altitude x_perp of shadow triangle relative to base OB
    c.dashed(pB, pProjBase, color="blue", width=1.3)
    c.segment(pProjBase, pS, color="teal", width=2.2)
    c.label((pProjBase[0] + pS[0]) / 2 + 12, (pProjBase[1] + pS[1]) / 2 - 14, "x_⊥ = H / cos φ", color="teal", size=9.4, bold=True, anchor="middle")

    c.point(*pO, label="O", color="black", r=3.8, offset=(-14, 14), avoid_collisions=False, label_size=9.6)
    c.point(*pB, label="B", color="blue", r=3.8, offset=(-16, 10), avoid_collisions=False, label_size=9.6)
    c.point(*pT, label="T (height H)", color="blue", r=4.2, offset=(42, -12), avoid_collisions=False, label_size=9.6)
    c.point(*pS, label="Shadow Tip S", color="crimson", r=4.8, offset=(16, 16), avoid_collisions=False, label_size=9.8)
    multiline_label(c, pO[0] + 6.0, pO[1] - 78.0, ["Gnomon", "A_{g} = 2 m²", "(φ = 38°)"], line_h=12.2, color="blue", size=9.0, bold=True, anchor="end")
    multiline_label(c, (pO[0] + pB[0] + pS[0]) / 3 + 24, (pO[1] + pB[1] + pS[1]) / 3 + 12, ["Shadow", "A_{sh} = 2.54 m²"], line_h=12.2, color="crimson", size=9.2, bold=True, anchor="middle")
    c.label(270.0, 428.0, "Shared meridian base L ⇒ A_{sh} / A_{g} = x_⊥ / H = tan H_☉ / cos φ", color="black", size=10.2, bold=True, anchor="middle")

    info_card(
        c, 526.0, 40.0, 366.0, "Sundial Shadow Area",
        [
            ("Shared base L (gnomon & shadow):", "A_g = (1/2)L H,\\quad A_{sh} = (1/2)L\\,x_\\perp"),
            ("Shadow east–west offset x_⊥:", "x_\\perp = H\\cot a_\\odot \\sin A_\\odot"),
            ("Equinox identities (δ = 0°):", "\\sin a_\\odot = \\cos\\phi\\cos H_\\odot,\\; \\cos a_\\odot\\sin A_\\odot = \\sin H_\\odot"),
            ("Ratio simplifies cleanly:", "A_{sh} = A_g \\tan H_\\odot / \\cos\\phi"),
            ("At φ = 38°, H = 3h = 45°:", "A_{sh} = 2 / \\cos(38^\\circ) = 2.54\\text{ m}^2 \\approx 2.5\\text{ — (c)}"),
        ],
        row_h=64.0,
        eq_size=10.9,
    )
    return c


def fr2021_q22_sol() -> GGBCanvas:
    """Eclipsing binary total secondary eclipse light curve (m = 5.67 -> 6.28) & 57% / 43% flux partition."""
    c = GGBCanvas(width=920, height=465, theme="ggb_match", title="USAAAO 2021 Q22 Solution — Total Secondary Eclipse Magnitude Drop & Flux Share (43.0%)")
    p = Plot2D(
        c,
        rect=(78.0, 48.0, 434.0, 344.0),
        xlim=(0.0, 1.0), ylim=(6.45, 5.45),
        xlabel="Orbital Phase  φ   (Around Secondary Eclipse)",
        ylabel="Apparent Magnitude  m   [Fainter ↓]",
        title="Total Secondary Eclipse: m = 5.67 → 6.28 (Δm = +0.61 mag)",
        xticks=[0.0, 0.25, 0.5, 0.75, 1.0],
        yticks=[5.5, 5.67, 6.0, 6.28, 6.4],
    )
    ph = np.linspace(0.0, 1.0, 400)
    m_base = 5.67
    m_ecl = 6.28
    d = np.abs(ph - 0.5)
    m_curve = np.where(d <= 0.10, m_ecl, np.where(d < 0.18, m_base + (m_ecl - m_base) * (0.18 - d) / 0.08, m_base))

    p.hline(m_base, color="blue", dash="4,4", width=1.4)
    p.hline(m_ecl, color="crimson", dash="4,4", width=1.4)
    p.curve(ph, m_curve, color="blue", width=2.8)
    p.marker(0.20, m_base, label="Out of eclipse: F₁ + F₂ (100%)", color="blue", r=4.8, offset=(42, -16), label_size=9.4)
    p.marker(0.50, m_ecl, label="Star 2 totally hidden: F₁ only (57.0%)", color="crimson", r=5.0, offset=(0, 20), label_size=9.4)

    # Vertical arrow showing Δm = 0.61 mag drop (placed cleanly left of eclipse inside plot)
    a1 = p.pt(0.24, m_base)
    a2 = p.pt(0.24, m_ecl)
    c.vector(a1, a2, color="teal", width=2.2)
    multiline_label(c, a1[0] + 10, (a1[1] + a2[1]) / 2 - 4, ["Δm = +0.61", "(Star 2 = 43%)"], line_h=12.5, color="teal", size=9.2, bold=True, anchor="start")

    info_card(
        c, 534.0, 42.0, 360.0, "Eclipsed Star Flux Share",
        [
            ("Out-of-eclipse magnitude:", "m_{tot} = 5.67\\; (F_{tot} = F_1 + F_2)"),
            ("Total secondary eclipse:", "m_1 = 6.28\\; (\\text{Star 2 completely hidden})"),
            ("Pogson flux ratio F₁/F_{tot}:", "F_1 / F_{tot} = 10^{-0.4(6.28 - 5.67)} = 10^{-0.244}"),
            ("Star 1 fraction:", "F_1 / F_{tot} = 0.5702 = 57.0%"),
            ("Star 2 flux share:", "F_2 / F_{tot} = 1 - 0.570 = 43.0%\\text{ — (b)}"),
        ],
        row_h=64.0,
        eq_size=11.2,
    )
    return c


def fr2021_q23_sol() -> GGBCanvas:
    """Transcendental distance modulus with linear extinction 5 log10(d/10) + d/1000 = 1.90 -> d = 23.72 pc."""
    c = GGBCanvas(width=920, height=465, theme="ggb_match", title="USAAAO 2021 Q23 Solution — Extinction-Corrected Distance Modulus (23.7 pc)")
    p = Plot2D(
        c,
        rect=(78.0, 48.0, 434.0, 344.0),
        xlim=(10.0, 35.0), ylim=(0.0, 3.0),
        xlabel="Heliocentric Distance  d (parsecs)",
        ylabel="Observed Modulus  m_{V} − M_{V}  (mag)",
        title="Solving  5 log₁₀(d/10) + a_{V} d = 1.90  (a_{V} = 1.0 mag/kpc)",
        xticks=[10, 15, 20, 25, 30, 35],
        yticks=[0.0, 0.5, 1.0, 1.5, 1.90, 2.5, 3.0],
    )
    d = np.linspace(10.0, 35.0, 300)
    mu_clean = 5.0 * np.log10(d / 10.0)
    mu_ext = mu_clean + 0.001 * d  # 1.0 mag/kpc = 0.001 mag/pc
    p.curve(d, mu_clean, color="blue", width=2.0, dash="5,4")
    p.curve(d, mu_ext, color="crimson", width=2.6)
    p.hline(1.90, color="teal", dash="4,3", width=1.6)
    p.vline(23.72, color="crimson", dash="3,3", width=1.4)

    p.marker(23.72, 1.90, label="Exact root: d = 23.72 pc (d)", color="crimson", r=5.4, offset=(-74, -26), label_size=9.4)
    p.marker(23.99, 1.90, color="blue", r=4.0)
    multiline_label(c, *p.pt(34.2, 2.74), ["With extinction:", "5log₁₀(d/10) + 0.001 d"], line_h=12.5, color="crimson", size=9.0, bold=True, anchor="end")
    multiline_label(c, *p.pt(24.6, 0.96), ["Zero-extinction d₀ = 23.99 pc", "(A_{V} = 0.024 mag shifts d by −0.27 pc)"], line_h=12.5, color="blue", size=8.8, bold=True, anchor="middle")
    c.label(*p.pt(11.2, 1.72), "m_{V} − M_{V} = 1.90", color="teal", size=9.2, bold=True, anchor="start")

    info_card(
        c, 534.0, 42.0, 360.0, "Distance With Extinction",
        [
            ("Solar-type absolute mag:", "M_V = M_{V,\\odot} = 4.83,\\quad m_V = 6.73"),
            ("Transcendental equation:", "1.90 = 5\\log_{10}(d/10) + 0.001\\,d"),
            ("Zero-order estimate (A_{V}=0):", "d_0 = 10 \\times 10^{1.90/5} = 23.99\\text{ pc}"),
            ("Extinction at 24 pc:", "A_V = (1.0\\text{ mag/kpc})(0.024\\text{ kpc}) = 0.024"),
            ("Iterated exact distance:", "d_1 = 10 \\times 10^{1.876/5} = 23.72\\text{ pc — (d)}"),
        ],
        row_h=64.0,
        eq_size=11.1,
    )
    return c


def fr2021_q27_sol() -> GGBCanvas:
    """Keplerian accretion disk (outer edge 3R -> inner radius R) & specific orbital energy E(r) = -GMm/(2r)."""
    c = GGBCanvas(width=920, height=476, theme="ggb_match", title="USAAAO 2021 Q27 Solution — Accretion Disk Energy Radiated From 3R to R (Canceled)")
    # Top panel: Top-down accretion disk around primary star (R to 3R)
    draw_box(c, 34.0, 24.0, 474.0, 166.0)
    c.label(271.0, 46.0, "Keplerian Accretion Disk: Test Mass Spirals from r₀ = 3R to r_{f} = R", color="black", size=10.8, bold=True, anchor="middle")
    cx, cy = 271.0, 114.0
    r1 = 22.0
    r3 = 3.0 * r1  # 66 px (exact 3:1 scale!)
    c.circle(cx, cy, r3, stroke="blue", fill="blue", fill_opacity=0.10, width=2.0)
    c.circle(cx, cy, r1, stroke="amber", fill="gold_fill", fill_opacity=0.65, width=2.2)
    # Inward spiral path from 3R to R
    ang = np.linspace(0.0, 3.2 * math.pi, 180)
    rs_sp = r3 - (r3 - r1) * (ang / (3.2 * math.pi))
    pts_sp = [(cx + r * math.cos(a), cy - r * math.sin(a)) for r, a in zip(rs_sp, ang)]
    c.polyline(pts_sp, stroke="crimson", width=2.2)
    c.point(cx + r3, cy, label="Entry r₀ = 3R", color="blue", r=4.6, offset=(56, -12), avoid_collisions=False, label_size=9.4)
    c.point(cx - r1, cy, label="Star surface r_{f} = R", color="crimson", r=4.4, offset=(-72, 16), avoid_collisions=False, label_size=9.4)
    c.label(cx, cy + 4, "M", color="black", size=9.8, bold=True, anchor="middle")

    # Bottom plot: Exact mechanical energy E(r) = -1/(2r) vs gravitational potential U(r) = -1/r
    p = Plot2D(
        c,
        rect=(82.0, 214.0, 426.0, 200.0),
        xlim=(0.75, 3.4), ylim=(-1.12, 0.08),
        xlabel="Orbital Radius  r / R",
        ylabel="Energy  [Units of GMm / R]",
        title="Total Orbital Energy E(r) = −1/(2r) vs. Potential U(r) = −1/r",
        xticks=[1.0, 1.5, 2.0, 2.5, 3.0],
        yticks=[-1.0, -0.5, -0.33, -0.17, 0.0],
    )
    rr = np.linspace(1.0, 3.3, 250)
    E_orb = -0.5 / rr
    U_grav = -1.0 / rr
    p.hline(0.0, color="muted", dash="none", width=1.1)
    p.curve(rr, U_grav, color="muted", width=1.8, dash="5,4")
    p.curve(rr, E_orb, color="crimson", width=2.8)
    p.marker(3.0, -1.0 / 6.0, label="E₀ = −1/6", color="blue", r=4.8, offset=(-16, 16), label_size=9.2)
    p.marker(1.0, -0.5, label="E_{f} = −1/2", color="crimson", r=4.8, offset=(42, 12), label_size=9.2)
    c.vector(p.pt(1.25, -1.0 / 6.0), p.pt(1.25, -0.5), color="teal", width=2.2)
    multiline_label(c, *p.pt(1.58, -0.32), ["ΔE = 1/3", "(Exact)"], line_h=12.5, color="teal", size=9.4, bold=True, anchor="start")
    multiline_label(c, *p.pt(2.05, -0.74), ["U(r) = −1/r  (ΔU = 2/3:", "misprinted distractor!)"], line_h=12.2, color="muted", size=8.8, bold=True, anchor="start")

    info_card(
        c, 526.0, 40.0, 366.0, "Accretion Energy (Canceled)",
        [
            ("Circular Keplerian energy:", "E(r) = K + U = -G M m / (2 r)"),
            ("Outer disk edge (r₀ = 3R):", "E_0 = -G M m / (6 R)"),
            ("Inner edge (r_{f} = R):", "E_f = -G M m / (2 R)"),
            ("Energy radiated away:", "\\Delta E = E_0 - E_f = (1/3)\\,G M m / R"),
            ("Exam status (VOIDED):", "\\text{Choice (d) misprinted } (2/3) = \\Delta U"),
        ],
        row_h=64.0,
        eq_size=11.1,
    )
    return c


def fr2021_q30_sol() -> GGBCanvas:
    """Space-VLBI baseline map comparing required D = 3.03 AU to resolve NGC 253 SMBH vs Solar System orbits."""
    c = GGBCanvas(width=920, height=465, theme="ggb_match", title="USAAAO 2021 Q30 Solution — Space-VLBI Baseline Map (D = 3.03 AU → Jupiter Opposition 4.2 AU)")
    # Top panel: True-scale Solar System baseline geometry (Sun, Venus 0.72, Earth 1.00, Mars 1.52, Jupiter 5.20 AU)
    draw_box(c, 34.0, 26.0, 474.0, 246.0)
    c.label(271.0, 48.0, "Solar System Space-VLBI Baselines from Earth (Required D = 3.03 AU)", color="black", size=10.6, bold=True, anchor="middle")
    cx, cy = 204.0, 158.0
    sc = 18.0  # 5.20 AU = 93.6 px
    c.body(cx, cy, 6.5, kind="sun")
    c.circle(cx, cy, 0.72 * sc, stroke="muted", width=1.1, dash="3,3")
    c.circle(cx, cy, 1.00 * sc, stroke="blue", width=1.6)
    c.circle(cx, cy, 1.52 * sc, stroke="amber", width=1.3, dash="4,3")
    c.circle(cx, cy, 5.20 * sc, stroke="teal", width=2.0)

    # Earth at +1.0 AU (right), Mars at superior conjunction (-1.52 AU left), Jupiter at opposition (+5.20 AU right!)
    pE = (cx + 1.00 * sc, cy)
    pM = (cx - 1.52 * sc, cy)
    pJ = (cx + 5.20 * sc, cy)
    c.segment(pE, pM, color="amber", width=2.0, dash="4,3")
    c.segment(pE, pJ, color="crimson", width=3.0)
    c.point(*pE, label="Earth", color="blue", r=4.6, offset=(0, 20), avoid_collisions=False, label_size=9.2)
    c.point(*pM, color="amber", r=4.4, avoid_collisions=False)
    multiline_label(c, pM[0] - 10, pM[1] - 32, ["Mars Conj.", "(2.52 AU)"], line_h=12.0, color="amber", size=9.0, bold=True, anchor="end")
    c.point(*pJ, color="crimson", r=5.4, avoid_collisions=False)
    multiline_label(c, pJ[0] + 12, pJ[1] - 14, ["Jupiter Opp.", "(4.20 AU ✓)"], line_h=12.5, color="crimson", size=9.4, bold=True, anchor="start")
    c.label((pE[0] + pJ[0]) / 2, cy - 14, "4.2 AU > 3.03 AU", color="crimson", size=9.4, bold=True, anchor="middle")
    multiline_label(c, cx - 5.20 * sc - 8, cy + 46, ["Jupiter Orbit", "(5.20 AU)"], line_h=12.0, color="teal", size=9.0, bold=True, anchor="end")

    # Bottom panel: Log-AU baseline comparison ruler showing required 3.03 AU threshold
    p = Plot2D(
        c,
        rect=(78.0, 300.0, 430.0, 108.0),
        xlim=(-3.0, 1.2), ylim=(0.0, 1.0),
        xlabel="log₁₀(Baseline D / AU)   [Required D = 3.03 AU ⇒ log₁₀ D = +0.48]",
        ylabel="",
        title="Rounding Up to Closest Candidate Baseline Above 3.03 AU",
        xticks=[-3, -2, -1, 0, 0.48, 1],
        yticks=[],
    )
    p.hline(0.45, color="muted", dash="none", width=1.8)
    p.vline(math.log10(3.03), color="crimson", dash="4,3", width=2.2)
    for d_au, lines, col, dx, dy, anc in [
        (0.0027, ["Moon", "0.0027"], "muted", 0.0, -28.0, "middle"),
        (0.69, ["Venus", "0.69"], "muted", 0.0, 16.0, "middle"),
        (2.52, ["Mars", "2.52"], "amber", -12.0, -28.0, "end"),
        (4.20, ["Jupiter", "4.2 AU ✓"], "teal", 12.0, 16.0, "start"),
    ]:
        px_m, py_m = p.pt(math.log10(d_au), 0.45)
        p.marker(math.log10(d_au), 0.45, color=col, r=4.8)
        multiline_label(c, px_m + dx, py_m + dy, lines, line_h=11.0, color=col, size=8.6, bold=True, anchor=anc)

    info_card(
        c, 526.0, 40.0, 366.0, "NGC 253 SMBH Space-VLBI",
        [
            ("Schwarzschild diameter 2R_{s}:", "4 G M / c^2 = 2.953\\times 10^{10}\\text{ m}"),
            ("Angular size at 3.5 Mpc:", "\\theta = 2 R_s / d = 2.734\\times 10^{-13}\\text{ rad}"),
            ("Radio wavelength (10⁻⁵ eV):", "\\lambda = h c / E = 0.1240\\text{ m}"),
            ("Required baseline λ / θ:", "D = 4.535\\times 10^{11}\\text{ m} = 3.03\\text{ AU}"),
            ("Closest choice (round up):", "\\text{Jupiter opposition (4.2 AU) — (d)}"),
        ],
        row_h=64.0,
        eq_size=11.1,
    )
    return c


# ===========================================================================
# USAAAO 2022 FIRST ROUND — 16 SVGs (4 _desc + 12 _sol across 12 entries)
# ===========================================================================


def fr2022_q4_desc() -> GGBCanvas:
    """3D spherical Earth setup: two point pairs separated by Δλ = 30° at Equator (0°) and latitude 60° N."""
    c = GGBCanvas(width=900, height=455, theme="ggb_match", title="USAAAO 2022 Q4 — Spherical Earth Equator vs. 60° N Geodesic Setup")
    sp = Sphere3D(c, cx=256.0, cy=230.0, radius=162.0, az_deg=-6.0, el_deg=26.0)
    sp.draw_outline(fill="card_fill", fill_opacity=0.22)

    vNP = np.array([0.0, 0.0, 1.0])
    vE1, vE2 = geo_vec(0.0, -15.0), geo_vec(0.0, 15.0)
    vN1, vN2 = geo_vec(60.0, -15.0), geo_vec(60.0, 15.0)

    sp.draw_great_circle(vNP, color="black", front_width=1.8)
    par60 = np.array([geo_vec(60.0, lon) for lon in np.linspace(-180, 180, 120)])
    sp.draw_curve_3d(par60, color="muted", front_width=1.6)
    mer1 = np.array([geo_vec(lat, -15.0) for lat in np.linspace(0, 90, 60)])
    mer2 = np.array([geo_vec(lat, 15.0) for lat in np.linspace(0, 90, 60)])
    sp.draw_curve_3d(mer1, color="blue", front_width=1.4)
    sp.draw_curve_3d(mer2, color="blue", front_width=1.4)

    sp.draw_geodesic_arc(vE1, vE2, color="teal", front_width=3.0)
    sp.point_3d(vNP, label="North Pole", color="black", offset=(0, -34))
    sp.point_3d(vE1, label="A (0°)", color="teal", offset=(-28, 18))
    sp.point_3d(vE2, label="B (0°)", color="teal", offset=(28, 18))
    sp.point_3d(vN1, label="C (60° N)", color="crimson", offset=(-56, -2))
    sp.point_3d(vN2, label="D (60° N)", color="crimson", offset=(56, -2))
    c.label(256.0, 424.0, "Both point pairs span Δλ = 30° of longitude on a spherical Earth", color="black", size=10.4, bold=True, anchor="middle")

    info_card(
        c, 514.0, 62.0, 356.0, "Surface Geodesic Setup",
        [
            ("Earth radius (spherical):", "R_\\oplus = 6371\\text{ km}"),
            ("Longitude separation:", "\\Delta\\lambda = 30^\\circ\\text{ (both pairs)}"),
            ("Pair 1 (Equator):", "\\phi_1 = 0^\\circ\\text{ (find } d_1\\text{)}"),
            ("Pair 2 (60° parallel):", "\\phi_2 = 60^\\circ\\text{ N (find shortest } d_2\\text{)}"),
        ],
        row_h=64.0,
        eq_size=11.4,
    )
    return c


def fr2022_q4_sol() -> GGBCanvas:
    """3D Earth great-circle geodesic at 60° N arching poleward of small circle (1654 km vs 1668 km)."""
    c = GGBCanvas(width=920, height=465, theme="ggb_match", title="USAAAO 2022 Q4 Solution — Great-Circle Geodesic (1654 km) vs. 60° Parallel (1668 km)")
    sp = Sphere3D(c, cx=248.0, cy=232.0, radius=162.0, az_deg=-4.0, el_deg=44.0)
    sp.draw_outline(fill="card_fill", fill_opacity=0.22)

    vNP = np.array([0.0, 0.0, 1.0])
    vE1, vE2 = geo_vec(0.0, -15.0), geo_vec(0.0, 15.0)
    vN1, vN2 = geo_vec(60.0, -15.0), geo_vec(60.0, 15.0)

    sp.draw_great_circle(vNP, color="muted", front_width=1.4)
    par60 = np.array([geo_vec(60.0, lon) for lon in np.linspace(-180, 180, 140)])
    sp.draw_curve_3d(par60, color="amber", front_width=1.8)
    sp.draw_geodesic_arc(vNP, vN1, color="blue", front_width=2.4)
    sp.draw_geodesic_arc(vNP, vN2, color="blue", front_width=2.4)
    sp.draw_geodesic_arc(vN1, vN2, color="crimson", front_width=3.2)
    sp.draw_geodesic_arc(vE1, vE2, color="teal", front_width=3.0)

    sp.point_3d(vNP, label="NP", color="black", offset=(0, -16))
    sp.point_3d(vN1, label="C (60° N)", color="crimson", offset=(-56, 8))
    sp.point_3d(vN2, label="D (60° N)", color="crimson", offset=(56, 8))
    sp.point_3d(vE1, label="A", color="teal", offset=(-18, 14))
    sp.point_3d(vE2, label="B", color="teal", offset=(18, 14))

    p_np = sp.project(vNP)[:2]
    p_e = sp.project((vE1 + vE2) / np.linalg.norm(vE1 + vE2))[:2]
    p_m = sp.project((vN1 + vN2) / np.linalg.norm(vN1 + vN2))[:2]
    c.label(p_np[0], p_np[1] + 24, "Δλ=30°", color="blue", size=9.4, bold=True, anchor="middle")
    c.label(p_m[0], p_m[1] + 28, "Small circle: 1668 km", color="amber", size=9.2, bold=True, anchor="middle")
    c.label(p_m[0], p_m[1] - 16, "Geodesic: 1654 km", color="crimson", size=9.4, bold=True, anchor="middle")
    c.label(p_e[0], p_e[1] + 20, "Equator d₁ = 3336 km", color="teal", size=9.6, bold=True, anchor="middle")
    c.label(248.0, 430.0, "Great circle cuts north of 60° parallel → 14 km shorter (1654 vs 1668 km)", color="black", size=10.2, bold=True, anchor="middle")

    info_card(
        c, 514.0, 40.0, 380.0, "Geodesic Arc Lengths",
        [
            ("Equator (great circle):", "d_1 = R_\\oplus (\\pi / 6) = 3336\\text{ km}"),
            ("Trap: 60° small circle:", "d_{par} = d_1\\cos 60^\\circ = 1668\\text{ km (NOT shortest!)}"),
            ("Spherical law of cosines:", "\\cos\\theta = \\sin^2 60^\\circ + \\cos^2 60^\\circ\\cos 30^\\circ"),
            ("Central angle θ:", "\\cos\\theta = 0.96651 ⇒ \\theta = 14.87^\\circ = 0.2596\\text{ rad}"),
            ("True geodesic at 60° N:", "d_2 = R_\\oplus\\theta = 1654\\text{ km — Answer (b)}"),
        ],
        row_h=64.0,
        eq_size=10.9,
    )
    return c


def fr2022_q6_sol() -> GGBCanvas:
    """f/9 telescope (f = 1.0 m -> D = 0.111 m) Rayleigh resolution cone resolving open cluster (2R_C = 8.2 pc) at 1.5 Mpc."""
    c = GGBCanvas(width=920, height=455, theme="ggb_match", title="USAAAO 2022 Q6 Solution — f/9 Telescope Rayleigh Limit for Open Cluster (1.5 Mpc)")
    draw_box(c, 34.0, 32.0, 474.0, 384.0)
    c.label(271.0, 56.0, "Rayleigh Resolution Cone: θ = 1.22 λ / D = 5.49 μrad", color="black", size=11.2, bold=True, anchor="middle")

    # Left: f/9 telescope mirror/lens (D = f/9 = 11.1 cm) -> diverging angular cone to open cluster (diameter 2 R_C = 8.2 pc)
    tx, ty = 112.0, 224.0
    cx, cy, cr = 416.0, 224.0, 62.0
    c.segment((tx, ty - 42), (tx, ty + 42), color="blue", width=3.2)
    multiline_label(c, tx + 10, ty - 68, ["f/9 Aperture", "D = 1.0/9 = 0.111 m"], line_h=12.5, color="blue", size=9.2, bold=True, anchor="middle")
    c.dashed((tx, ty), (cx, cy), color="muted", width=1.2)
    c.segment((tx, ty), (cx, cy - cr), color="crimson", width=2.0)
    c.segment((tx, ty), (cx, cy + cr), color="crimson", width=2.0)
    c.angle_arc((tx, ty), (cx, cy + cr), (cx, cy - cr), r=76.0, label="θ = 1.22 λ/D", color="crimson", fill_opacity=0.14, math_label=False, label_size=9.6, label_radius_factor=1.55)

    # Open cluster circle on right with stars
    c.circle(cx, cy, cr, stroke="teal", fill="teal", fill_opacity=0.16, width=2.0, dash="5,3")
    for dx, dy in [(-28, -18), (22, -26), (-14, 24), (26, 20), (0, 0), (-34, 6), (8, -36), (-4, 38)]:
        c.point(cx + dx, cy + dy, color="amber", r=3.2, avoid_collisions=False)
    c.segment((cx, cy - cr), (cx, cy + cr), color="teal", width=1.8)
    c.label(cx, cy - cr - 18, "Open Cluster (R_{C} = 4.1 pc)", color="teal", size=9.8, bold=True, anchor="middle")
    c.label(cx, cy + cr + 22, "Diameter 2R_{C} = 8.2 pc", color="teal", size=9.8, bold=True, anchor="middle")

    c.segment((tx, 344.0), (cx, 344.0), color="black", width=1.6)
    c.label((tx + cx) / 2, 364.0, "d_{max} = 2 R_{C} / θ = 1.49 × 10⁶ pc", color="black", size=10.4, bold=True, anchor="middle")
    c.label(271.0, 394.0, "Note: Resolve full cluster diameter 2R_{C} = 8.2 pc (not radius R_{C}!)", color="muted", size=9.4, anchor="middle")

    info_card(
        c, 526.0, 42.0, 366.0, "Cluster Resolution Limit",
        [
            ("Aperture from f/9, f = 1 m:", "D = f / 9 = 0.1111\\text{ m}"),
            ("Rayleigh limit (λ = 500 nm):", "\\theta = 1.22\\,\\lambda / D = 5.49\\times 10^{-6}\\text{ rad}"),
            ("Cluster linear diameter:", "2 R_C = 2(4.1\\text{ pc}) = 8.2\\text{ pc}"),
            ("Small-angle relation:", "d_{max} = 2 R_C / \\theta = 8.2 / (5.49\\times 10^{-6})"),
            ("Maximum distance:", "d_{max} = 1.49\\times 10^6\\text{ pc} \\approx 1.5\\text{ Mpc — (b)}"),
        ],
        row_h=64.0,
        eq_size=11.1,
    )
    return c


def fr2022_q9_sol() -> GGBCanvas:
    """Globular cluster virial mass: angular projection (3.56' at 9630 pc -> R=4.99 pc) + 3D isotropic σ_3D = √3 σ_r."""
    c = GGBCanvas(width=920, height=465, theme="ggb_match", title="USAAAO 2022 Q9 Solution — Globular Cluster Isotropic Dispersion & Virial Mass")
    # Top panel: Angular diameter projection -> R = 4.99 pc
    draw_box(c, 34.0, 26.0, 474.0, 186.0)
    c.label(271.0, 48.0, "Step 1: Physical Cluster Radius R = ½ d θ = 4.99 pc", color="black", size=11.0, bold=True, anchor="middle")
    ox, oy = 82.0, 126.0
    cx, cy, R_px = 398.0, 126.0, 56.0
    c.segment((ox, oy), (cx, cy - R_px), color="blue", width=1.8, dash="5,3")
    c.segment((ox, oy), (cx, cy + R_px), color="blue", width=1.8, dash="5,3")
    c.dashed((ox, oy), (cx, cy), color="muted", width=1.2)
    c.angle_arc((ox, oy), (cx, cy + R_px), (cx, cy - R_px), r=56.0, label="θ = 3.56'", color="blue", fill_opacity=0.16, math_label=False, label_size=9.8, label_radius_factor=1.55)
    c.point(ox, oy, label="Earth", color="black", r=4.2, offset=(0, 18), avoid_collisions=False, label_size=9.2)
    c.label(228.0, 144.0, "d = 9630 pc", color="muted", size=9.6, bold=True, anchor="middle")
    c.circle(cx, cy, R_px, stroke="teal", fill="teal", fill_opacity=0.16, width=2.0)
    c.segment((cx, cy), (cx, cy - R_px), color="teal", width=2.2)
    c.label(cx + 8, cy - 26, "R = 4.99 pc", color="teal", size=9.4, bold=True, anchor="start")

    # Bottom panel: 3D Isotropic velocity ellipsoid (<v^2> = σ_x^2 + σ_y^2 + σ_z^2 = 3 σ_r^2)
    draw_box(c, 34.0, 228.0, 474.0, 206.0)
    c.label(271.0, 250.0, "Step 2: Isotropic 3D Dispersion ⟨v²⟩ = 3 σ_{r}² ⇒ M = 5 R σ_{r}² / G", color="black", size=10.8, bold=True, anchor="middle")
    vx, vy = 216.0, 346.0
    c.circle(vx, vy, 54.0, stroke="purple", fill="purple", fill_opacity=0.10, width=1.6, dash="4,3")
    c.vector((vx, vy), (vx - 64.0, vy + 22.0), color="crimson", width=2.6)
    c.vector((vx, vy), (vx + 60.0, vy + 18.0), color="blue", width=2.0)
    c.vector((vx, vy), (vx, vy - 60.0), color="teal", width=2.0)
    multiline_label(c, vx - 68.0, vy + 28.0, ["Line-of-sight σ_{r}", "(16.2 km/s)"], line_h=12.2, color="crimson", size=9.0, bold=True, anchor="end")
    c.label(vx + 66.0, vy + 24.0, "σ_⊥1 = σ_{r}", color="blue", size=9.2, bold=True, anchor="start")
    c.label(vx + 10.0, vy - 54.0, "σ_⊥2 = σ_{r}", color="teal", size=9.2, bold=True, anchor="start")
    multiline_label(c, 424.0, 310.0, ["Isotropic 3D:", "⟨v²⟩ = 3 σ_{r}²", "2K = 3 M σ_{r}²", "−U = (3/5) GM²/R"], line_h=14.0, color="black", size=9.0, bold=True, anchor="middle")

    info_card(
        c, 526.0, 42.0, 366.0, "Globular Cluster Virial Mass",
        [
            ("Angular diameter (rad):", "\\theta = 3.56' = 1.0356\\times 10^{-3}\\text{ rad}"),
            ("Physical radius ½ d θ:", "R = 4.986\\text{ pc} = 1.539\\times 10^{17}\\text{ m}"),
            ("Isotropic kinetic energy:", "K = (1/2)M(3\\sigma_r^2) = (3/2)M\\sigma_r^2"),
            ("Virial equilibrium (2K = −U):", "3 M\\sigma_r^2 = (3/5) G M^2 / R ⇒ M = 5 R\\sigma_r^2 / G"),
            ("Cluster mass (σ_{r}=16.2 km/s):", "M = 3.03\\times 10^{36}\\text{ kg — Answer (d)}"),
        ],
        row_h=64.0,
        eq_size=10.9,
    )
    return c


def fr2022_q12_sol() -> GGBCanvas:
    """Exact 1 M_sun post-MS evolutionary track on H-R diagram marking chronological phases 5 -> 3 -> 1 -> 4 -> 2."""
    c = GGBCanvas(width=920, height=465, theme="ggb_match", title="USAAAO 2022 Q12 Solution — Solar-Mass H-R Evolutionary Track (5 → 3 → 1 → 4 → 2)")
    # Classic H-R axes: x = log10(T_eff) REVERSED (hot left 4.6 -> cool right 3.45), y = log10(L/L_sun) (-2.8 -> +4.3)
    p = Plot2D(
        c,
        rect=(78.0, 48.0, 434.0, 344.0),
        xlim=(4.65, 3.42), ylim=(-2.8, 4.3),
        xlabel="log₁₀(T_{eff} / K)   [Hotter ← → Cooler]",
        ylabel="log₁₀(L / L_☉)",
        title="1 M_☉ Evolutionary Track on the H–R Diagram",
        xticks=[4.6, 4.4, 4.2, 4.0, 3.8, 3.6, 3.45],
        yticks=[-2, -1, 0, 1, 2, 3, 4],
    )
    # Schematic Main Sequence diagonal reference
    ms_t = np.linspace(4.50, 3.50, 80)
    ms_l = 6.2 * (ms_t - 3.76)
    mask_ms = (ms_l >= -2.4) & (ms_l <= 3.9)
    p.curve(ms_t[mask_ms], ms_l[mask_ms], color="muted", width=2.0, dash="5,4")
    c.label(*p.pt(4.30, 3.35), "Main Sequence", color="muted", size=9.2, bold=True, anchor="start")

    # Smooth 1 M_sun track coordinates (logT, logL):
    t_rgb = np.array([3.76, 3.75, 3.72, 3.68, 3.64, 3.60, 3.55])
    l_rgb = np.array([0.00, 0.35, 0.40, 0.55, 1.55, 2.45, 3.30])
    t_hb_agb = np.array([3.55, 3.68, 3.65, 3.59, 3.52])
    l_hb_agb = np.array([3.30, 1.75, 2.15, 2.85, 3.55])
    t_wd = np.array([3.52, 3.85, 4.25, 4.52, 4.48, 4.35, 4.18])
    l_wd = np.array([3.55, 3.55, 3.52, 3.35, 1.50, -0.40, -1.80])

    p.curve(t_rgb, l_rgb, color="blue", width=2.8)
    p.curve(t_hb_agb, l_hb_agb, color="crimson", width=2.6)
    p.curve(t_wd, l_wd, color="teal", width=2.4, dash="6,3")

    # Numbered phase markers matching problem list (5, 3, 1, 4, 2)
    p.marker(3.75, 0.35, label="(5) Core H Ends", color="blue", r=5.2, offset=(-68, 12), label_size=9.2)
    p.marker(3.64, 1.55, label="(3) RGB", color="blue", r=5.2, offset=(38, 10), label_size=9.4)
    p.marker(3.55, 3.30, label="(1) He Flash", color="crimson", r=5.4, offset=(-54, 14), label_size=9.4)
    p.marker(3.52, 3.55, label="(4) AGB", color="crimson", r=5.4, offset=(-44, -14), label_size=9.4)
    p.marker(4.25, -1.20, label="(2) White Dwarf", color="teal", r=5.4, offset=(56, 12), label_size=9.4)
    p.marker(3.76, 0.00, label="Sun (Now)", color="amber", r=5.0, offset=(-46, 18), label_size=9.0)

    info_card(
        c, 534.0, 40.0, 360.0, "1 M_☉ Evolution Sequence",
        [
            ("1st — Phase 5 (TAMS):", "\\text{Core H fusion ends (inert He core)}"),
            ("2nd — Phase 3 (RGB):", "\\text{H-shell burning; envelope expands}"),
            ("3rd — Phase 1 (He Flash):", "\\text{Explosive } 3\\alpha\\text{ ignition at RGB tip}"),
            ("4th — Phase 4 (AGB):", "\\text{Double H/He shell burning around C/O}"),
            ("5th — Phase 2 (WD):", "\\text{PN ejection → White Dwarf (5,3,1,4,2 — b)}"),
        ],
        row_h=64.0,
        eq_size=10.9,
    )
    return c


def fr2022_q14_sol() -> GGBCanvas:
    """Kepler 6-hr CDPP 1-sigma detection floor (40-45 ppm at Kp=13.5) vs Scenario I/II/III transit depths."""
    c = GGBCanvas(width=920, height=465, theme="ggb_match", title="USAAAO 2022 Q14 Solution — Kepler CDPP 1-σ Noise Floor vs. Exoplanet Transit Depths")
    p = Plot2D(
        c,
        rect=(82.0, 48.0, 430.0, 344.0),
        xlim=(0.4, 3.6), ylim=(0.6, 4.8),
        xlabel="Exoplanet Scenario  [I: 0.5 R_⊕  |  II: 1.0 R_⊕  |  III: 10 R_⊕]",
        ylabel="log₁₀(Transit Depth δ / ppm)",
        title="Transit Depth δ = (R_{p} / R_☉)² vs. 1-σ CDPP Floor (42 ppm)",
        xticks=[1, 2, 3],
        yticks=[1, 2, 3, 4],
    )
    # Shaded noise-dominated zone below 1-sigma CDPP = 42.5 ppm (log10 = 1.628)
    y_cdpp = math.log10(42.5)
    x0, y_top = p.pt(0.4, y_cdpp)
    x1, y_bot = p.pt(3.6, 0.6)
    c.polygon([(x0, y_top), (x1, y_top), (x1, y_bot), (x0, y_bot)], stroke="none", fill="crimson", fill_opacity=0.14, layer="fills")
    p.hline(y_cdpp, color="crimson", dash="5,4", width=2.2)
    c.label(*p.pt(2.05, 1.40), "Noise Floor (K_{p} = 13.5): 1-σ CDPP ≈ 40–45 ppm (Undetectable)", color="crimson", size=8.8, bold=True, anchor="middle")

    # Bars for I (21 ppm -> log=1.32), II (84 ppm -> log=1.92), III (8400 ppm -> log=3.92)
    bars = [
        (1.0, math.log10(21.0), ["I: 0.5 R_⊕", "21 ppm", "(< 1σ: FAILS)"], "crimson"),
        (2.0, math.log10(84.0), ["II: 1.0 R_⊕", "84 ppm", "(~2σ: OK)"], "blue"),
        (3.0, math.log10(8400.0), ["III: 10 R_⊕", "8400 ppm", "(~200σ: OK)"], "teal"),
    ]
    for xi, lv, lines, col in bars:
        pb_top = p.pt(xi, lv)
        pb_bot = p.pt(xi, 0.6)
        draw_box(c, pb_top[0] - 28.0, pb_top[1], 56.0, pb_bot[1] - pb_top[1], stroke=col, fill=col, fill_opacity=0.26, width=2.0)
        p.marker(xi, lv, color=col, r=4.6)
        y_lbl = pb_top[1] - 38.0 if xi != 1.0 else pb_top[1] - 58.0
        multiline_label(c, pb_top[0], y_lbl, lines, line_h=11.8, color=col, size=8.8, bold=True, anchor="middle")

    info_card(
        c, 534.0, 42.0, 360.0, "Kepler Detectability (Kp=13.5)",
        [
            ("Lower-envelope CDPP (Fig. 6):", "\\sigma_{CDPP} \\approx 40\\text{–}45\\text{ ppm } (1\\sigma)"),
            ("Earth transit depth (1 R_⊕):", "(R_\\oplus / R_\\odot)^2 = 84\\text{ ppm}"),
            ("Scenario I (0.5 R_⊕):", "\\delta_I = 21\\text{ ppm} < 40\\text{ ppm (Undetected)}"),
            ("Scenarios II & III:", "\\delta_{II} = 84\\text{ ppm},\\; \\delta_{III} = 8400\\text{ ppm} > 45"),
            ("Fails detection:", "\\text{Only Scenario I — Answer (a)}"),
        ],
        row_h=64.0,
        eq_size=11.1,
    )
    return c


def fr2022_q16_sol() -> GGBCanvas:
    """True-scale Parker Solar Probe ellipse (P = 89 d -> a = 0.3905 AU, r_p = 0.0461 AU, e = 0.882, v_p = 190 km/s)."""
    c = GGBCanvas(width=920, height=455, theme="ggb_match", title="USAAAO 2022 Q16 Solution — Parker Solar Probe Orbit & Perihelion Speed (190 km/s)")
    draw_box(c, 34.0, 30.0, 474.0, 388.0)
    c.label(271.0, 54.0, "True-Scale Parker Solar Probe Orbit (P = 89 d, e = 0.882)", color="black", size=11.2, bold=True, anchor="middle")

    # Exact AU parameters: a = 0.3905 AU, r_p = 6.9e6 / 1.496e8 = 0.04612 AU, e = 1 - r_p/a = 0.8819, r_a = 0.7349 AU (Venus!)
    a_au = 0.3905
    rp_au = 0.04612
    e_psp = 1.0 - rp_au / a_au  # 0.8819
    sc = 182.0  # 0.735 AU = 133.8 px -> ample margin left & right!
    fx, fy = 318.0, 228.0

    # Venus orbit (0.723 AU) & Mercury orbit (0.387 AU) for real physical context!
    c.circle(fx, fy, 0.723 * sc, stroke="muted", width=1.3, dash="5,4")
    c.circle(fx, fy, 0.387 * sc, stroke="teal", width=1.4, dash="4,3")

    orb = Orbit2D(c, fx=fx, fy=fy, a=a_au * sc, e=e_psp, omega_deg=0.0)
    orb.draw(stroke="crimson", width=2.8)
    c.dashed((fx - 0.82 * sc, fy), (fx + 0.25 * sc, fy), color="muted", width=1.1)

    c.body(fx, fy, 9.0, kind="sun")
    c.label(fx - 10, fy + 22, "Sun", color="amber", size=9.6, bold=True, anchor="end")

    p_per = orb.periapsis()
    p_aph = orb.apoapsis()
    c.point(*p_per, color="crimson", r=4.6, avoid_collisions=False)
    multiline_label(c, p_per[0] + 16, p_per[1] + 22, ["Perihelion 0.046 AU", "(6.9×10⁶ km)"], line_h=12.2, color="crimson", size=9.2, bold=True, anchor="start")
    c.vector(p_per, (p_per[0], p_per[1] - 66.0), color="crimson", width=2.6)
    c.label(p_per[0] + 10, p_per[1] - 50.0, "v_{p} = 190 km/s", color="crimson", size=9.6, bold=True, anchor="start")
    c.point(*p_aph, color="blue", r=4.4, avoid_collisions=False)
    multiline_label(c, p_aph[0] - 12, p_aph[1] - 28, ["Aphelion 0.735 AU", "(near Venus)"], line_h=12.2, color="blue", size=9.0, bold=True, anchor="end")
    c.label(fx - 0.387 * sc + 16, fy - 76, "Mercury (0.39 AU)", color="teal", size=9.0, bold=True, anchor="start")
    c.label(fx - 0.723 * sc + 26, fy + 116, "Venus (0.723 AU)", color="muted", size=9.2, bold=True, anchor="start")

    info_card(
        c, 526.0, 42.0, 366.0, "Parker Solar Probe Speed",
        [
            ("Orbital period (years):", "P = 89 / 365.25 = 0.2437\\text{ yr}"),
            ("Semi-major axis (a³ = P²):", "a = P^{2/3} = 0.3905\\text{ AU} = 5.842\\times 10^{10}\\text{ m}"),
            ("Perihelion distance:", "r_p = 6.9\\times 10^9\\text{ m } (e = 0.882)"),
            ("Vis-viva equation:", "v_p = \\sqrt{G M_\\odot (2/r_p - 1/a)}"),
            ("Closest-approach speed:", "v_p = 190.2\\text{ km/s} \\approx 190\\text{ km/s — (d)}"),
        ],
        row_h=64.0,
        eq_size=11.0,
    )
    return c


def fr2022_q17_18_sol() -> GGBCanvas:
    """Exact eclipsing binary light curve (t1=2014.8, t2=2019.0, P=8.4 yr, m0=6.0, m1=7.5, m2=6.2 -> M=46 M_sun, R_S/R_L=0.82)."""
    c = GGBCanvas(width=920, height=476, theme="ggb_match", title="USAAAO 2022 Q17–18 Solution — Eclipsing Binary Light Curve (P = 8.4 yr, R_S/R_L = 0.82)")
    # Top schematic: Primary (S behind L -> F_L = 25.1%) vs Secondary (S transits L -> drops 16.8%)
    draw_box(c, 34.0, 24.0, 474.0, 126.0)
    c.label(271.0, 45.0, "Eclipse Geometry (Smaller Star S Is Hotter & Brighter Than Larger Star L)", color="black", size=10.6, bold=True, anchor="middle")
    # Primary eclipse (left)
    c.circle(154.0, 92.0, 30.0, stroke="amber", fill="gold_fill", fill_opacity=0.45, width=2.0)
    c.circle(154.0, 92.0, 24.6, stroke="blue", fill="none", width=1.6, dash="4,3")
    c.label(154.0, 138.0, "Primary: S hidden → F_{L} = 25.1%", color="crimson", size=9.2, bold=True, anchor="middle")
    # Secondary eclipse (right)
    c.circle(384.0, 92.0, 30.0, stroke="amber", fill="gold_fill", fill_opacity=0.45, width=2.0)
    c.circle(384.0, 92.0, 24.6, stroke="blue", fill="blue", fill_opacity=0.35, width=1.8)
    c.label(384.0, 138.0, "Secondary: S blocks (R_{S}/R_{L})²", color="blue", size=9.2, bold=True, anchor="middle")

    # Bottom plot: Exact light curve matching t1 = 2014.8 (m=7.5), t2 = 2019.0 (m=6.2), baseline m0 = 6.0!
    p = Plot2D(
        c,
        rect=(78.0, 178.0, 430.0, 232.0),
        xlim=(2012.0, 2024.0), ylim=(7.8, 5.75),
        xlabel="Observation Year",
        ylabel="Apparent Magnitude  m   [Fainter ↓]",
        title="Circular Binary Light Curve: P/2 = 2019.0 − 2014.8 = 4.2 yr",
        xticks=[2012, 2014.8, 2019.0, 2023.2],
        yticks=[6.0, 6.2, 6.8, 7.5],
    )
    yr = np.linspace(2012.0, 2024.0, 600)
    mag = np.full_like(yr, 6.0)
    for tc, depth, w_flat, w_tot in [
        (2014.8, 1.5, 0.25, 0.65),
        (2019.0, 0.2, 0.25, 0.65),
        (2023.2, 1.5, 0.25, 0.65),
    ]:
        d = np.abs(yr - tc)
        mag = np.where(d <= w_flat, 6.0 + depth, np.where(d < w_tot, 6.0 + depth * (w_tot - d) / (w_tot - w_flat), mag))

    p.hline(6.0, color="muted", dash="4,4", width=1.2)
    p.curve(yr, mag, color="blue", width=2.6)
    p.marker(2014.8, 7.5, label="Primary (2014.8, m=7.5)", color="crimson", r=4.6, offset=(68, 10), label_size=9.0)
    p.marker(2019.0, 6.2, label="Secondary (2019.0, m=6.2)", color="teal", r=4.6, offset=(0, 24), label_size=9.0)
    c.vector(p.pt(2014.8, 6.75), p.pt(2019.0, 6.75), color="crimson", width=2.0)
    c.label(*p.pt(2016.9, 6.62), "P/2 = 4.2 yr ⇒ P = 8.4 yr", color="crimson", size=9.2, bold=True, anchor="middle")

    info_card(
        c, 526.0, 38.0, 366.0, "Q17 & Q18 Derivation",
        [
            ("Q17 Period (circular orbit):", "P = 2(2019.0 - 2014.8) = 8.4\\text{ yr}"),
            ("Q17 Total mass (a = 14.8 AU):", "M_{tot} = 14.8^3 / 8.4^2 = 45.9\\,M_\\odot \\approx 46\\text{ — (e)}"),
            ("Q18 Primary (F_{L}/F₀):", "10^{-(7.5-6.0)/2.5} = 10^{-0.6} = 0.2512"),
            ("Q18 Secondary flux drop:", "1 - 10^{-0.08} = 0.1682 = (F_L/F_0)(R_S/R_L)^2"),
            ("Stellar radius ratio:", "R_S / R_L = \\sqrt{0.1682 / 0.2512} = 0.82\\text{ — (c)}"),
        ],
        row_h=64.0,
        eq_size=10.9,
    )
    return c


def fr2022_q20_sol() -> GGBCanvas:
    """Exact Pluto orbit (e = 0.25, r_p = 0.75a, r_a = 1.25a) & inverse-fourth-power brightness variation (Δm = 2.2 mag)."""
    c = GGBCanvas(width=920, height=455, theme="ggb_match", title="USAAAO 2022 Q20 Solution — Pluto Eccentric Orbit (e = 0.25) & Magnitude Swing (2.2 mag)")
    draw_box(c, 34.0, 30.0, 474.0, 388.0)
    c.label(271.0, 54.0, "Pluto's Orbit (e = 0.25, a ≈ 39.5 AU ≫ 1 AU)", color="black", size=11.2, bold=True, anchor="middle")
    cx_e, cy_e = 232.0, 224.0
    a_px = 142.0
    e_pl = 0.25
    c_px = a_px * e_pl
    fx, fy = cx_e + c_px, cy_e

    orb = Orbit2D(c, fx=fx, fy=fy, a=a_px, e=e_pl, omega_deg=0.0)
    orb.draw(stroke="blue", width=2.6)
    c.dashed((cx_e - a_px - 16, cy_e), (cx_e + a_px + 16, cy_e), color="muted", width=1.1)

    # Sun at focus + tiny Earth 1 AU orbit around Sun (showing Δ ≈ r!)
    c.circle(fx, fy, 12.0, stroke="teal", width=1.4, dash="3,2")
    c.body(fx, fy, 7.5, kind="sun")
    c.label(fx, fy - 24, "Sun & Earth (1 AU)", color="teal", size=9.2, bold=True, anchor="middle")

    p_per = orb.periapsis()
    p_aph = orb.apoapsis()
    c.segment((fx, fy), p_per, color="crimson", width=2.4)
    c.segment((fx, fy), p_aph, color="purple", width=2.0, dash="5,4")
    c.point(*p_per, color="crimson", r=5.0, avoid_collisions=False)
    multiline_label(c, p_per[0] + 10, p_per[1] - 34, ["Perihelion", "r_{p} = 0.75 a", "(Brightest!)"], line_h=12.0, color="crimson", size=9.0, bold=True, anchor="start")
    c.point(*p_aph, color="purple", r=5.0, avoid_collisions=False)
    multiline_label(c, p_aph[0] + 14, p_aph[1] + 24, ["Aphelion", "r_{a} = 1.25 a (Faintest)"], line_h=12.0, color="purple", size=9.0, bold=True, anchor="start")

    c.label((fx + p_per[0]) / 2, fy + 18, "0.75 a", color="crimson", size=9.6, bold=True, anchor="middle")
    c.label((fx + p_aph[0]) / 2, fy - 12, "1.25 a", color="purple", size=9.6, bold=True, anchor="middle")
    c.label(271.0, 394.0, "Reflected sunlight: F ∝ (1/r²) × (1/Δ²) ≈ 1/r⁴  ⇒  (5/3)⁴ = 7.72×", color="black", size=10.2, bold=True, anchor="middle")

    info_card(
        c, 526.0, 42.0, 366.0, "Pluto Magnitude Swing",
        [
            ("Orbital distance extremes:", "r_p = a(1-e) = 0.75 a,\\; r_a = 1.25 a"),
            ("Outer-planet approximation:", "a \\gg 1\\text{ AU} ⇒ \\Delta \\approx r"),
            ("Reflected flux law:", "F_{obs} \\propto r^{-2} \\Delta^{-2} \\approx r^{-4}"),
            ("Max / min flux ratio:", "F_{max}/F_{min} = (1.25/0.75)^4 = (5/3)^4"),
            ("Pogson magnitude range:", "\\Delta m = 10\\log_{10}(5/3) = 2.22 \\approx 2.2\\text{ — (c)}"),
        ],
        row_h=64.0,
        eq_size=11.1,
    )
    return c


def fr2022_q21_22_desc() -> GGBCanvas:
    """Circular equatorial orbit with 5 impulsive Δv burn directions (neutral setup — no resulting orbits spoiled)."""
    c = GGBCanvas(width=900, height=455, theme="ggb_match", title="USAAAO 2022 Q21–22 — Five Impulsive Burn Directions from Circular Orbit")
    cx, cy, r0 = 248.0, 232.0, 128.0
    c.circle(cx, cy, r0, stroke="black", width=2.2, dash="6,4")
    c.circle(cx, cy, 28.0, stroke="teal", fill="teal", fill_opacity=0.22, width=2.0)
    c.point(cx, cy, label="Earth", color="teal", r=3.6, offset=(0, 40), avoid_collisions=False, label_size=10.0)

    # Satellite at right (cx + r0, cy) moving CCW (upward +y_math = -y_svg!)
    sx, sy = cx + r0, cy
    c.point(sx, sy, color="black", r=5.4, avoid_collisions=False)
    multiline_label(c, sx - 16, sy - 30, ["Satellite", "(v₀)"], line_h=12.5, color="black", size=9.6, bold=True, anchor="end")

    # 5 burn arrows of equal magnitude Δv = ε v0:
    L = 62.0
    c.vector((sx, sy), (sx, sy - L), color="blue", width=2.6)
    c.label(sx + 8, sy - L + 4, "(1) Prograde", color="blue", size=9.6, bold=True, anchor="start")

    c.vector((sx, sy), (sx, sy + L), color="crimson", width=2.6)
    c.label(sx + 8, sy + L + 4, "(2) Retrograde", color="crimson", size=9.6, bold=True, anchor="start")

    c.vector((sx, sy), (sx - L, sy), color="teal", width=2.6)
    c.label(sx - L - 6, sy + 4, "(3) Inward", color="teal", size=9.6, bold=True, anchor="end")

    c.vector((sx, sy), (sx + L, sy), color="amber", width=2.6)
    c.label(sx + L + 6, sy + 4, "(4) Outward", color="amber", size=9.6, bold=True, anchor="start")

    # (5) Out-of-plane North normal marker ⊙
    c.circle(sx + 26, sy - 26, 9.0, stroke="purple", fill="card_fill", width=1.8)
    c.point(sx + 26, sy - 26, color="purple", r=2.4, avoid_collisions=False)
    c.label(sx + 40, sy - 22, "(5) Toward NCP (⊙)", color="purple", size=9.6, bold=True, anchor="start")
    c.label(248.0, 412.0, "Initial circular equatorial orbit of radius r₀ and speed v₀", color="muted", size=10.0, bold=True, anchor="middle")

    info_card(
        c, 534.0, 56.0, 338.0, "Orbital Impulse Setup",
        [
            ("Initial orbit:", "\\text{Circular, equatorial (}r_0, v_0\\text{)}"),
            ("Five small burns (ε ≪ 1):", "1:\\text{ pro},\\; 2:\\text{ retro},\\; 3/4:\\text{ rad},\\; 5:\\text{ NCP}"),
            ("Find Q21:", "\\text{How many decrease perigee } r_p < r_0\\text{?}"),
            ("Find Q22:", "\\text{Rank resulting apogees } r_a\\text{ (low → high)}"),
        ],
        row_h=64.0,
        eq_size=11.1,
    )
    return c


def fr2022_q21_22_sol() -> GGBCanvas:
    """Exact computed perturbed orbits (ε = 0.14) around common focus Earth showing exact perigee & apogee ranking."""
    c = GGBCanvas(width=920, height=465, theme="ggb_match", title="USAAAO 2022 Q21–22 Solution — Perturbed Ellipses & Exact Perigee/Apogee Ranking")
    fx, fy = 294.0, 232.0
    r0 = 84.0
    eps = 0.14  # finite ε = 0.14 so all 5 orbits separate cleanly with exact Keplerian math!

    # Reference initial circle r0
    c.circle(fx, fy, r0, stroke="black", width=1.6, dash="5,4")
    c.circle(fx, fy, 14.0, stroke="teal", fill="teal", fill_opacity=0.28, width=1.8)
    c.point(fx, fy, label="Earth", color="teal", r=3.2, offset=(0, 24), avoid_collisions=False, label_size=9.2)

    # Burn point is at RIGHT (fx + r0, fy), moving CCW (upward)!
    a1 = r0 / (2.0 - (1.0 + eps) ** 2)
    e1 = 1.0 - r0 / a1
    Orbit2D(c, fx=fx, fy=fy, a=a1, e=e1, omega_deg=0.0).draw(stroke="blue", width=2.4)

    a2 = r0 / (2.0 - (1.0 - eps) ** 2)
    e2 = r0 / a2 - 1.0
    Orbit2D(c, fx=fx, fy=fy, a=a2, e=e2, omega_deg=180.0).draw(stroke="crimson", width=2.4)

    a3 = r0 / (1.0 - eps ** 2)
    e3 = eps
    Orbit2D(c, fx=fx, fy=fy, a=a3, e=e3, omega_deg=90.0).draw(stroke="teal", width=2.0)
    Orbit2D(c, fx=fx, fy=fy, a=a3, e=e3, omega_deg=-90.0).draw(stroke="amber", width=2.0, dash="5,3")

    a5 = r0 / (1.0 - eps ** 2)
    e5 = eps ** 2
    Orbit2D(c, fx=fx, fy=fy, a=a5, e=e5, omega_deg=0.0).draw(stroke="purple", width=2.0, dash="3,3")

    # Clean outside-the-orbits labels with zero stroke crossings!
    c.point(fx + r0, fy, color="black", r=5.0, avoid_collisions=False)
    multiline_label(c, fx + r0 + 12, fy - 4, ["Burn Point", "(r₀)"], line_h=12.0, color="black", size=9.2, bold=True, anchor="start")

    x_left_1 = fx - a1 * (1.0 + e1)
    multiline_label(c, x_left_1 - 10, fy - 4, ["(1) Prograde", "Max r_{a}", "(r_{p} = r₀)"], line_h=12.0, color="blue", size=9.0, bold=True, anchor="end")

    # (5) Inclined upper-left outside all orbits with subtle leader
    p5_hit = (fx - a5 * (1.0 + e5) * 0.65, fy - r0 * 0.80)
    c.dashed((152.0, 96.0), p5_hit, color="purple", width=1.1)
    multiline_label(c, 146.0, 86.0, ["(5) Inclined", "r_{p} = r₀,", "r_{a} = r₀(1+2ε²)"], line_h=11.8, color="purple", size=8.6, bold=True, anchor="end")

    # (2) Retrograde lower-left outside all orbits with subtle leader to crimson perigee
    p2_hit = (fx - a2 * (1.0 - e2), fy)
    c.dashed((152.0, 354.0), (p2_hit[0] + 12.0, fy + 44.0), color="crimson", width=1.1)
    multiline_label(c, 146.0, 344.0, ["(2) Retrograde", "r_{p} < r₀", "(r_{a} = r₀)"], line_h=11.8, color="crimson", size=8.8, bold=True, anchor="end")

    # (3) Inward radial top & (4) Outward radial bottom
    c.label(fx + 22, fy - r0 - 34, "(3) Inward: r_{p} < r₀", color="teal", size=9.2, bold=True, anchor="start")
    c.label(fx + 22, fy + r0 + 42, "(4) Outward: r_{p} < r₀", color="amber", size=9.2, bold=True, anchor="start")
    c.label(260.0, 434.0, "Exact Keplerian ellipses (drawn for ε = 0.14): 3 burns lower r_{p} (2, 3, 4)", color="black", size=10.2, bold=True, anchor="middle")

    info_card(
        c, 514.0, 38.0, 380.0, "Perturbative Expansions (ε ≪ 1)",
        [
            ("(1) Prograde (r_{p} = r₀):", "r_a(1) \\approx r_0(1 + 2\\varepsilon + 3\\varepsilon^2)"),
            ("(2) Retrograde (r_{a} = r₀):", "r_p(2) \\approx r_0(1 - 2\\varepsilon) < r_0"),
            ("(3, 4) In/Out Radial (e = ε):", "r_p = r_0/(1+\\varepsilon) < r_0,\\; r_a = r_0/(1-\\varepsilon)"),
            ("(5) Normal NCP (r_{p} = r₀):", "r_a(5) \\approx r_0(1 + 2\\varepsilon^2) > r_0"),
            ("Q21 & Q22 Answers:", "\\text{3 lower } r_p\\text{ (c)} \\;|\\; 2 < 5 < 3 = 4 < 1\\text{ (d)}"),
        ],
        row_h=64.0,
        eq_size=10.9,
    )
    return c


def fr2022_q24_25_desc() -> GGBCanvas:
    """3D Earth-Deneb-Albireo astrometric triangle setup (neutral — parallax distances & separation to be found)."""
    c = GGBCanvas(width=900, height=455, theme="ggb_match", title="USAAAO 2022 Q24–25 — Earth, Deneb & Albireo 3D Astrometric Setup")
    draw_box(c, 34.0, 32.0, 466.0, 384.0)
    c.label(267.0, 56.0, "3D Astrometric Triangle: Earth – Deneb – Albireo", color="black", size=11.2, bold=True, anchor="middle")

    # True-proportion triangle: d1 = 436.7 pc, d2 = 133.2 pc, angle theta = 22.21°!
    ex, ey = 92.0, 318.0
    sc = 0.78
    ang1 = math.radians(34.0)
    ang2 = math.radians(34.0 - 22.21)
    dx1, dy1 = 436.7 * sc * math.cos(ang1), -436.7 * sc * math.sin(ang1)
    dx2, dy2 = 133.2 * sc * math.cos(ang2), -133.2 * sc * math.sin(ang2)
    pE = (ex, ey)
    pD = (ex + dx1, ey + dy1)
    pA = (ex + dx2, ey + dy2)

    c.segment(pE, pD, color="blue", width=2.2)
    c.segment(pE, pA, color="teal", width=2.2)
    c.dashed(pD, pA, color="crimson", width=2.4)
    c.angle_arc(pE, pA, pD, r=66.0, label="θ = ?", color="amber", fill_opacity=0.20, math_label=False, label_size=10.6, label_radius_factor=1.42)

    c.point(*pE, label="Earth", color="black", r=5.0, offset=(0, 22), avoid_collisions=False, label_size=10.2)
    c.point(*pD, color="blue", r=5.6, avoid_collisions=False)
    multiline_label(c, pD[0] - 12, pD[1] - 24, ["Deneb (α Cyg)", "π = 2.29 mas"], line_h=12.5, color="blue", size=9.6, bold=True, anchor="end")
    c.point(*pA, color="teal", r=5.0, avoid_collisions=False)
    multiline_label(c, pA[0] + 10, pA[1] + 20, ["Albireo (β Cyg)", "π = 7.51 mas"], line_h=12.5, color="teal", size=9.6, bold=True, anchor="start")
    c.label((pD[0] + pA[0]) / 2 + 24, (pD[1] + pA[1]) / 2 + 12, "D = ?", color="crimson", size=11.4, bold=True, anchor="start")
    c.label(267.0, 392.0, "Drawn to true scale (d₁ = 1/π₁, d₂ = 1/π₂, angular separation θ)", color="muted", size=9.6, anchor="middle")

    info_card(
        c, 520.0, 50.0, 352.0, "Cygnus Stars & Culmination",
        [
            ("Deneb (α Cyg):", "\\pi_1 = 2.29\\text{ mas},\\; \\alpha_1 = 20^h 41^m,\\; \\delta_1 = +45^\\circ 17'"),
            ("Albireo (β Cyg):", "\\pi_2 = 7.51\\text{ mas},\\; \\alpha_2 = 19^h 31^m,\\; \\delta_2 = +27^\\circ 57'"),
            ("Find Q24:", "\\text{3D distance } D \\text{ between Deneb & Albireo}"),
            ("Find Q25 (Fall Equinox):", "\\text{Solar Hour Angle } H_\\odot \\text{ when Deneb culminates}"),
        ],
        row_h=64.0,
        eq_size=10.8,
    )
    return c


def fr2022_q24_25_sol() -> GGBCanvas:
    """Two-panel solution: (Q24) True-scale 3D triangle (d1=436.7, d2=133.2, θ=22.21° -> D=317.4 pc); (Q25) Equatorial LST/HA dial (H_sun = 8h 41m)."""
    c = GGBCanvas(width=920, height=476, theme="ggb_match", title="USAAAO 2022 Q24–25 Solution — 3D Distance (317 pc) & Equinox Solar Hour Angle (8h 41m)")
    # Top panel: True-scale Euclidean triangle Earth-Deneb-Albireo (scaled so Deneb sits cleanly below title!)
    draw_box(c, 34.0, 24.0, 474.0, 204.0)
    c.label(271.0, 45.0, "Q24: True-Scale Triangle (d₁ = 436.7 pc, d₂ = 133.2 pc, θ = 22.21°)", color="black", size=10.6, bold=True, anchor="middle")
    ex, ey = 76.0, 196.0
    sc = 0.68
    ang1 = math.radians(25.0)
    ang2 = math.radians(25.0 - 22.21)
    pE = (ex, ey)
    pD = (ex + 436.7 * sc * math.cos(ang1), ey - 436.7 * sc * math.sin(ang1))
    pA = (ex + 133.2 * sc * math.cos(ang2), ey - 133.2 * sc * math.sin(ang2))

    c.segment(pE, pD, color="blue", width=2.2)
    c.segment(pE, pA, color="teal", width=2.2)
    c.segment(pD, pA, color="crimson", width=2.8)
    c.angle_arc(pE, pA, pD, r=54.0, label="22.21°", color="amber", fill_opacity=0.20, math_label=False, label_size=9.2, label_radius_factor=1.45)
    c.point(*pE, label="Earth", color="black", r=4.4, offset=(0, 16), avoid_collisions=False, label_size=9.4)
    c.point(*pD, label="Deneb (437 pc)", color="blue", r=5.0, offset=(16, 4), avoid_collisions=False, label_size=9.4)
    c.point(*pA, label="Albireo (133 pc)", color="teal", r=4.6, offset=(16, 18), avoid_collisions=False, label_size=9.4)
    c.label((pD[0] + pA[0]) / 2 + 18, (pD[1] + pA[1]) / 2 + 14, "D = 317.4 pc", color="crimson", size=10.2, bold=True, anchor="start")

    # Bottom panel: Equatorial Right Ascension / Hour Angle dial (Q25)
    draw_box(c, 34.0, 244.0, 474.0, 200.0)
    c.label(271.0, 266.0, "Q25: Equatorial Dial — Deneb Culminating on Fall Equinox (α_☉ = 12ʰ)", color="black", size=10.6, bold=True, anchor="middle")
    cx, cy, R = 271.0, 366.0, 56.0
    c.circle(cx, cy, R, stroke="black", width=1.6)
    p_mer = (cx, cy - R)
    ang_s = math.radians(90.0 - 130.25)
    p_sun = (cx + R * math.cos(ang_s), cy - R * math.sin(ang_s))
    c.segment((cx, cy), p_mer, color="blue", width=2.4)
    c.segment((cx, cy), p_sun, color="amber", width=2.4)
    c.arc(cx, cy, 40.0, -40.25, 90.0, stroke="crimson", width=2.2)
    multiline_label(c, cx + 54.0, cy - 34.0, ["H_☉ = 8ʰ 41ᵐ", "(130.25° W)"], line_h=12.2, color="crimson", size=9.2, bold=True, anchor="start")
    c.point(*p_mer, color="blue", r=4.6, avoid_collisions=False)
    multiline_label(c, p_mer[0] - 14.0, p_mer[1] - 2.0, ["Meridian / Deneb", "(LST = 20ʰ 41ᵐ)"], line_h=12.0, color="blue", size=9.0, bold=True, anchor="end")
    c.body(p_sun[0], p_sun[1], 7.5, kind="sun")
    multiline_label(c, p_sun[0] + 16.0, p_sun[1] - 2.0, ["Fall Equinox Sun", "(α_☉ = 12ʰ 00ᵐ)"], line_h=12.0, color="amber", size=9.2, bold=True, anchor="start")

    info_card(
        c, 526.0, 40.0, 366.0, "Q24 & Q25 Solution",
        [
            ("Parallax distances (1000/π):", "d_1 = 436.7\\text{ pc},\\quad d_2 = 133.2\\text{ pc}"),
            ("Spherical separation θ:", "\\cos\\theta = 0.9258 ⇒ \\theta = 22.21^\\circ"),
            ("Euclidean law of cosines:", "D = \\sqrt{d_1^2 + d_2^2 - 2 d_1 d_2\\cos\\theta} = 317\\text{ pc}"),
            ("LST at Deneb culmination:", "LST = \\alpha_{Deneb} = 20^h 41^m"),
            ("Solar Hour Angle (α_☉=12ʰ):", "H_\\odot = 20^h 41^m - 12^h = 8^h 41^m\\text{ — (d),(a)}"),
        ],
        row_h=64.0,
        eq_size=10.9,
    )
    return c


def fr2022_q28_sol() -> GGBCanvas:
    """Side-by-side meridian domes comparing Dubhe (δ = 61.75°) at San Francisco (37.7° N, circumpolar) vs Miami (25.8° N, sets)."""
    c = GGBCanvas(width=920, height=455, theme="ggb_match", title="USAAAO 2022 Q28 Solution — Dubhe Circumpolarity at San Francisco vs. Miami")
    # Two side-by-side meridian domes inside left 480 px
    for idx, (city, phi, cx, cy, col, verdict) in enumerate([
        ("San Francisco (φ = 37.7° N)", 37.7, 146.0, 246.0, "teal", "h_{min} = +9.45° > 0 (YES)"),
        ("Miami (φ = 25.8° N)", 25.8, 392.0, 246.0, "crimson", "h_{min} = −2.45° < 0 (NO)"),
    ]):
        R = 88.0
        c.label(cx, cy - R - 42, city, color="black", size=10.4, bold=True, anchor="middle")
        c.circle(cx, cy, R, stroke="black", fill="card_fill", fill_opacity=0.22, width=1.6)
        # Horizon line (North left, South right!)
        c.segment((cx - R - 14, cy), (cx + R + 14, cy), color="black", width=2.0)
        c.label(cx - R - 8, cy + 16, "N", color="black", size=9.4, bold=True, anchor="middle")
        c.label(cx + R + 8, cy + 16, "S", color="black", size=9.4, bold=True, anchor="middle")
        # NCP at altitude phi above North (angle = 180° - phi from +x!)
        ang_p = math.radians(180.0 - phi)
        pNCP = (cx + R * math.cos(ang_p), cy - R * math.sin(ang_p))
        c.dashed((cx, cy), pNCP, color="blue", width=1.8)
        c.point(*pNCP, label="NCP", color="blue", r=4.2, offset=(-18, -10), avoid_collisions=False, label_size=9.2)

        # Dubhe polar distance p = 90° - 61.75° = 28.25° on both sides of NCP!
        ang_up = math.radians(180.0 - (phi + 28.25))
        ang_lo = math.radians(180.0 - (phi - 28.25))
        pUp = (cx + R * math.cos(ang_up), cy - R * math.sin(ang_up))
        pLo = (cx + R * math.cos(ang_lo), cy - R * math.sin(ang_lo))
        c.segment(pUp, pLo, color=col, width=2.8)
        c.point(*pUp, label="Upper", color=col, r=4.4, offset=(16, -12), avoid_collisions=False, label_size=8.8)
        c.point(*pLo, label="Lower", color=col, r=4.8, offset=(30, 18 if phi < 28.25 else 16), avoid_collisions=False, label_size=8.8)
        c.label(cx, cy + R + 28, verdict, color=col, size=9.8, bold=True, anchor="middle")

    c.label(272.0, 422.0, "Dubhe polar distance 90° − δ = 28.25° ⇒ circumpolar iff φ > 28.25° N", color="black", size=10.2, bold=True, anchor="middle")

    info_card(
        c, 526.0, 44.0, 366.0, "Circumpolar Criterion",
        [
            ("Dubhe declination:", "\\delta = +61.75^\\circ"),
            ("Lower culmination altitude:", "h_{min} = \\phi + \\delta - 90^\\circ > 0^\\circ"),
            ("Critical latitude threshold:", "\\phi > 90^\\circ - 61.75^\\circ = 28.25^\\circ\\text{ N}"),
            ("San Francisco (37.7° N):", "h_{min} = +9.45^\\circ > 0^\\circ\\text{ (Yes)}"),
            ("Miami (25.8° N):", "h_{min} = -2.45^\\circ < 0^\\circ\\text{ (No) — (b)}"),
        ],
        row_h=64.0,
        eq_size=11.1,
    )
    return c


def fr2022_q30_desc() -> GGBCanvas:
    """3D celestial sphere at San Francisco (37.7° N) showing summer vs winter solstice diurnal paths (neutral setup)."""
    c = GGBCanvas(width=900, height=455, theme="ggb_match", title="USAAAO 2022 Q30 — San Francisco Solstice Diurnal Paths Setup")
    sp = Sphere3D(c, cx=256.0, cy=230.0, radius=162.0, az_deg=-36.0, el_deg=18.0)
    sp.draw_outline(fill="card_fill", fill_opacity=0.22)

    phi = 37.7
    vZ = np.array([0.0, 0.0, 1.0])
    vP = np.array([0.0, math.cos(math.radians(phi)), math.sin(math.radians(phi))])
    sp.draw_great_circle(vZ, color="black", front_width=2.0)
    sp.draw_great_circle(vP, color="muted", front_width=1.4)

    pts_sum = np.array([eq_to_enu(phi, 23.44, h) for h in np.linspace(-180, 180, 140)])
    pts_win = np.array([eq_to_enu(phi, -23.44, h) for h in np.linspace(-180, 180, 140)])
    sp.draw_curve_3d(pts_sum, color="crimson", front_width=2.4)
    sp.draw_curve_3d(pts_win, color="blue", front_width=2.4)

    sp.point_3d(vZ, label="Z", color="black", offset=(0, -16))
    sp.point_3d(vP, label="NCP (37.7°)", color="muted", offset=(46, -12))
    sp.point_3d(eq_to_enu(phi, 23.44, 0.0), label="Summer (+23.4°)", color="crimson", offset=(-64, -10))
    sp.point_3d(eq_to_enu(phi, -23.44, 0.0), label="Winter (−23.4°)", color="blue", offset=(-56, 16))
    c.label(256.0, 426.0, "Compare longest (June) vs. shortest (December) daylight arcs above horizon", color="black", size=10.2, bold=True, anchor="middle")

    info_card(
        c, 514.0, 58.0, 356.0, "San Francisco Daylight Span",
        [
            ("Observer latitude:", "\\phi = 37.7^\\circ\\text{ N}\\; (\\text{refraction neglected})"),
            ("Summer solstice Sun:", "\\delta_{sum} = +23.44^\\circ"),
            ("Winter solstice Sun:", "\\delta_{win} = -23.44^\\circ"),
            ("Find:", "\\Delta T = T_{longest} - T_{shortest}"),
        ],
        row_h=64.0,
        eq_size=11.4,
    )
    return c


def fr2022_q30_sol() -> GGBCanvas:
    """Exact solar altitude curves h(H) on summer vs winter solstice in San Francisco showing H_sum = 109.6°, H_win = 70.4°, ΔT = 5h 13m."""
    c = GGBCanvas(width=920, height=465, theme="ggb_match", title="USAAAO 2022 Q30 Solution — San Francisco Solstice Daylight Curves (ΔT = 5h 13m)")
    p = Plot2D(
        c,
        rect=(78.0, 48.0, 434.0, 344.0),
        xlim=(-12.0, 12.0), ylim=(-78.0, 82.0),
        xlabel="Hour Angle from Solar Noon  H (hours)",
        ylabel="Solar Altitude  h (degrees)",
        title="Solstice Solar Altitude at φ = 37.7° N (San Francisco)",
        xticks=[-12, -8, -4, 0, 4, 8, 12],
        yticks=[-60, -30, 0, 30, 60, 75],
    )
    phi = math.radians(37.7)
    H_h = np.linspace(-12.0, 12.0, 400)
    H_r = np.radians(15.0 * H_h)
    eps = math.radians(23.44)
    h_sum = np.degrees(np.arcsin(math.sin(phi) * math.sin(eps) + math.cos(phi) * math.cos(eps) * np.cos(H_r)))
    h_win = np.degrees(np.arcsin(-math.sin(phi) * math.sin(eps) + math.cos(phi) * math.cos(eps) * np.cos(H_r)))

    H0_sum_h = math.degrees(math.acos(-math.tan(phi) * math.tan(eps))) / 15.0  # 7.305 h
    H0_win_h = math.degrees(math.acos(math.tan(phi) * math.tan(eps))) / 15.0   # 4.695 h

    p.hline(0.0, color="black", dash="none", width=1.6)
    p.curve(H_h, h_sum, color="crimson", width=2.8)
    p.curve(H_h, h_win, color="blue", width=2.6)
    p.vline(H0_sum_h, color="crimson", dash="4,3", width=1.4)
    p.vline(H0_win_h, color="blue", dash="4,3", width=1.4)
    p.marker(H0_sum_h, 0.0, color="crimson", r=4.8)
    p.marker(H0_win_h, 0.0, color="blue", r=4.8)

    # Highlight afternoon extension H0_sum - H0_win = 2.61 h (total x2 = 5.22 h = 5h 13m!)
    c.vector(p.pt(H0_win_h, 16.0), p.pt(H0_sum_h, 16.0), color="teal", width=2.2)
    multiline_label(c, *p.pt(7.6, 36.0), ["+2.61 h", "(×2 = 5ʰ13ᵐ)"], line_h=12.2, color="teal", size=9.0, bold=True, anchor="start")
    c.label(*p.pt(-2.0, 68.0), "Summer (14ʰ 37ᵐ)", color="crimson", size=9.6, bold=True, anchor="end")
    c.label(*p.pt(0.0, 17.0), "Winter (9ʰ 23ᵐ)", color="blue", size=9.4, bold=True, anchor="middle")

    info_card(
        c, 534.0, 40.0, 360.0, "Daylight Duration Difference",
        [
            ("Horizon sunset condition:", "\\cos H_0 = -\\tan\\phi\\tan\\delta"),
            ("Summer solstice (+23.44°):", "\\cos H_{sum} = -0.3351 ⇒ H_{sum} = 109.58^\\circ"),
            ("Winter solstice (−23.44°):", "H_{win} = 180^\\circ - 109.58^\\circ = 70.42^\\circ"),
            ("Difference (2 ΔH / 15°/h):", "\\Delta T = 2(39.16^\\circ) / 15 = 5.22\\text{ h}"),
            ("Closest choice:", "5^h 13^m \\approx 5^h 12^m\\text{ — Answer (d)}"),
        ],
        row_h=64.0,
        eq_size=11.1,
    )
    return c


BUILDERS_2021_2022 = {
    # 2021 (14 SVGs)
    "q3_usaaao_2021_sol.svg": fr2021_q3_sol,
    "q7_usaaao_2021_sol.svg": fr2021_q7_sol,
    "q9_usaaao_2021_sol.svg": fr2021_q9_sol,
    "q10_usaaao_2021_sol.svg": fr2021_q10_sol,
    "q11_usaaao_2021_sol.svg": fr2021_q11_sol,
    "q12_usaaao_2021_sol.svg": fr2021_q12_sol,
    "q15_usaaao_2021_sol.svg": fr2021_q15_sol,
    "q16_usaaao_2021_sol.svg": fr2021_q16_sol,
    "q18_usaaao_2021_sol.svg": fr2021_q18_sol,
    "q21_usaaao_2021_sol.svg": fr2021_q21_sol,
    "q22_usaaao_2021_sol.svg": fr2021_q22_sol,
    "q23_usaaao_2021_sol.svg": fr2021_q23_sol,
    "q27_usaaao_2021_sol.svg": fr2021_q27_sol,
    "q30_usaaao_2021_sol.svg": fr2021_q30_sol,
    # 2022 (16 SVGs)
    "q4_usaaao_2022_desc.svg": fr2022_q4_desc,
    "q4_usaaao_2022_sol.svg": fr2022_q4_sol,
    "q6_usaaao_2022_sol.svg": fr2022_q6_sol,
    "q9_usaaao_2022_sol.svg": fr2022_q9_sol,
    "q12_usaaao_2022_sol.svg": fr2022_q12_sol,
    "q14_usaaao_2022_sol.svg": fr2022_q14_sol,
    "q16_usaaao_2022_sol.svg": fr2022_q16_sol,
    "q17_18_usaaao_2022_sol.svg": fr2022_q17_18_sol,
    "q20_usaaao_2022_sol.svg": fr2022_q20_sol,
    "q21_22_usaaao_2022_desc.svg": fr2022_q21_22_desc,
    "q21_22_usaaao_2022_sol.svg": fr2022_q21_22_sol,
    "q24_25_usaaao_2022_desc.svg": fr2022_q24_25_desc,
    "q24_25_usaaao_2022_sol.svg": fr2022_q24_25_sol,
    "q28_usaaao_2022_sol.svg": fr2022_q28_sol,
    "q30_usaaao_2022_desc.svg": fr2022_q30_desc,
    "q30_usaaao_2022_sol.svg": fr2022_q30_sol,
}



# ===========================================================================
# USAAAO 2023 FIRST ROUND — 14 SVGs (5 _desc + 9 _sol across 9 entries)
# ===========================================================================


def fr2023_q2_sol() -> GGBCanvas:
    """Star cluster angular projection (d=108.1 pc, D=4 pc -> θ=2.12°) + telescope AFOV/TFOV focal-length ray trace (f_obj=283 mm)."""
    c = GGBCanvas(width=920, height=476, theme="ggb_match", title="USAAAO 2023 Q2 Solution — Cluster Distance Modulus & Objective Focal Length (283 mm)")
    # Top panel: Cluster angular diameter projection θ = 4 pc / 108.1 pc = 2.12°
    draw_box(c, 34.0, 24.0, 474.0, 152.0)
    c.label(271.0, 46.0, "Step 1–2: Cluster Distance d = 108.1 pc & True Angular Diameter θ = 2.12°", color="black", size=10.6, bold=True, anchor="middle")
    ox, oy = 84.0, 108.0
    cx, cy, cr = 412.0, 108.0, 42.0
    c.segment((ox, oy), (cx, cy - cr), color="blue", width=1.8, dash="5,3")
    c.segment((ox, oy), (cx, cy + cr), color="blue", width=1.8, dash="5,3")
    c.dashed((ox, oy), (cx, cy), color="muted", width=1.1)
    c.angle_arc((ox, oy), (cx, cy + cr), (cx, cy - cr), r=56.0, label="θ = 2.12°", color="blue", fill_opacity=0.16, math_label=False, label_size=9.2, label_radius_factor=1.72)
    c.point(ox, oy, label="Earth", color="black", r=4.2, offset=(0, 18), avoid_collisions=False, label_size=9.2)
    c.label(248.0, 128.0, "d = 108.1 pc  (m = 10, M_{V} = 4.83)", color="muted", size=9.2, bold=True, anchor="middle")
    c.circle(cx, cy, cr, stroke="teal", fill="teal", fill_opacity=0.18, width=1.8, dash="4,3")
    c.label(cx, cy + 4, "2R = 4 pc", color="teal", size=9.2, bold=True, anchor="middle")

    # Bottom panel: Keplerian telescope ray trace (TFOV = 2.12° -> AFOV = 30°, M = 14.15x, f_eye = 20 mm -> f_obj = 283 mm)
    draw_box(c, 34.0, 192.0, 474.0, 250.0)
    c.label(271.0, 214.0, "Step 3: Telescope Magnification M = AFOV / θ = 14.15× ⇒ f_{obj} = 283 mm", color="black", size=10.6, bold=True, anchor="middle")
    opt = Optics2D(c, x0=54.0, x1=490.0, axis_y=320.0)
    lx_o, fx, lx_e = 114.0, 366.0, 424.0
    opt.draw_thin_lens(lx_o, half_h=68.0, f=0.0, label="Objective (f_{obj} = 283 mm)")
    opt.draw_thin_lens(lx_e, half_h=48.0, f=0.0, label="Eyepiece (20 mm)")

    h_img = 24.0
    sl_in = h_img / (fx - lx_o)
    sl_out = h_img / (lx_e - fx)
    c.segment((58.0, 320.0 - sl_in * (lx_o - 58.0)), (fx, 320.0 + h_img), color="crimson", width=1.9)
    c.segment((58.0, 320.0 + sl_in * (lx_o - 58.0)), (fx, 320.0 - h_img), color="blue", width=1.9)
    ye1 = 320.0 + h_img + sl_in * (lx_e - fx)
    ye2 = 320.0 - h_img - sl_in * (lx_e - fx)
    c.segment((fx, 320.0 + h_img), (lx_e, ye1), color="crimson", width=1.9)
    c.segment((fx, 320.0 - h_img), (lx_e, ye2), color="blue", width=1.9)
    c.vector((lx_e, ye1), (484.0, ye1 - sl_out * (484.0 - lx_e)), color="crimson", width=1.9)
    c.vector((lx_e, ye2), (484.0, ye2 + sl_out * (484.0 - lx_e)), color="blue", width=1.9)
    c.circle(fx, 320.0, h_img, stroke="teal", fill="teal", fill_opacity=0.22, width=1.6)
    c.label(60.0, 288.0, "θ = 2.12°", color="blue", size=9.2, bold=True, anchor="start")
    multiline_label(c, 478.0, 294.0, ["AFOV", "30°"], line_h=11.5, color="crimson", size=9.0, bold=True, anchor="middle")
    c.segment((lx_o, 412.0), (fx, 412.0), color="teal", width=1.8)
    c.label((lx_o + fx) / 2, 428.0, "f_{obj} = 283 mm", color="teal", size=9.8, bold=True, anchor="middle")
    c.segment((fx, 412.0), (lx_e, 412.0), color="amber", width=1.8)
    c.label((fx + lx_e) / 2, 428.0, "20 mm", color="amber", size=9.4, bold=True, anchor="middle")

    info_card(
        c, 526.0, 40.0, 366.0, "Cluster & Focal Length",
        [
            ("Distance modulus (m=10):", "d = 10 \\times 10^{(10 - 4.83)/5} = 108.1\\text{ pc}"),
            ("Cluster angular diameter:", "\\theta = (4\\text{ pc}) / (108.1\\text{ pc}) = 0.0370\\text{ rad}"),
            ("Convert θ to degrees:", "\\theta = 2.12^\\circ"),
            ("Required magnification:", "M = AFOV / \\theta = 30^\\circ / 2.12^\\circ = 14.15\\times"),
            ("Objective focal length:", "f_{obj} = 14.15 \\times 20\\text{ mm} = 283\\text{ mm — (b)}"),
        ],
        row_h=64.0,
        eq_size=11.0,
    )
    return c


def fr2023_q13_sol() -> GGBCanvas:
    """Exact transit light curve (Δm = 0.037 mag -> ΔF/F = 3.35%) & true-ratio disk overlay (R_p/R_* = 0.183 -> 0.075 R_sun)."""
    c = GGBCanvas(width=920, height=476, theme="ggb_match", title="USAAAO 2023 Q13 Solution — Transit Magnitude Drop (0.037 mag) & Planet Radius (0.075 R_☉)")
    # Top schematic: True-scale R_p / R_* = 0.1830 disk transit!
    draw_box(c, 34.0, 24.0, 474.0, 142.0)
    c.label(271.0, 46.0, "True-Scale Transit Disk Ratio: R_{p} / R_{*} = 0.183 (Area Blocked = 3.35%)", color="black", size=10.6, bold=True, anchor="middle")
    sx, sy, rS = 271.0, 106.0, 48.0
    rP = rS * 0.1830  # exact 8.8 px!
    c.circle(sx, sy, rS, stroke="amber", fill="gold_fill", fill_opacity=0.45, width=2.2)
    c.dashed((sx - 120.0, sy), (sx + 120.0, sy), color="muted", width=1.2)
    c.circle(sx, sy, rP, stroke="crimson", fill="crimson", fill_opacity=0.55, width=1.8)
    multiline_label(c, sx - rS - 14, sy - 20, ["Host Star", "R_{*} = 0.41 R_☉"], line_h=12.5, color="amber", size=9.4, bold=True, anchor="end")
    multiline_label(c, sx + rS + 14, sy - 20, ["Exoplanet", "R_{p} = 0.075 R_☉"], line_h=12.5, color="crimson", size=9.4, bold=True, anchor="start")

    # Bottom plot: Exact magnitude transit curve (Δm = +0.037 mag, plotted downward = fainter!)
    p = Plot2D(
        c,
        rect=(82.0, 194.0, 426.0, 218.0),
        xlim=(-2.5, 2.5), ylim=(0.048, -0.008),
        xlabel="Normalized Time from Mid-Transit  t / t_{half}",
        ylabel="Δm (mag)   [Fainter ↓]",
        title="Pogson Depth: Δm = +0.037 mag ⇒ F_{min}/F₀ = 0.9665",
        xticks=[-2, -1, 0, 1, 2],
        yticks=[0.0, 0.015, 0.030, 0.045],
    )
    t = np.linspace(-2.5, 2.5, 400)
    dm_max = 0.037
    d = np.abs(t)
    dm = np.where(d <= 0.72, dm_max, np.where(d < 1.0, dm_max * (1.0 - d) / 0.28, 0.0))
    p.hline(0.0, color="muted", dash="4,4", width=1.2)
    p.hline(dm_max, color="crimson", dash="4,4", width=1.4)
    p.curve(t, dm, color="blue", width=2.8)
    p.marker(0.0, dm_max, color="crimson", r=4.8)
    multiline_label(c, *p.pt(0.0, 0.015), ["Mid-transit:", "Δm = +0.037 mag", "(ΔF/F = 3.35%)"], line_h=12.2, color="crimson", size=8.8, bold=True, anchor="middle")
    a1 = p.pt(-1.55, 0.0)
    a2 = p.pt(-1.55, dm_max)
    c.vector(a1, a2, color="teal", width=2.0)
    c.label(a1[0] - 6, (a1[1] + a2[1]) / 2 + 4, "0.037", color="teal", size=9.2, bold=True, anchor="end")

    info_card(
        c, 526.0, 40.0, 366.0, "Exoplanet Radius Inversion",
        [
            ("Pogson transit depth:", "\\Delta m = -2.5\\log_{10}(1 - (R_p/R_*)^2) = 0.037"),
            ("Remaining flux fraction:", "F_{min}/F_0 = 10^{-0.037/2.5} = 0.96650"),
            ("Blocked disk fraction:", "(R_p / R_*)^2 = 1 - 0.96650 = 0.03350"),
            ("Radius ratio R_{p} / R_{*}:", "R_p / R_* = \\sqrt{0.03350} = 0.1830"),
            ("Planet radius (R_{*}=0.41 R_☉):", "R_p = 0.1830(0.41 R_\\odot) = 0.075\\,R_\\odot\\text{ — (a)}"),
        ],
        row_h=64.0,
        eq_size=10.9,
    )
    return c


def fr2023_q15_sol() -> GGBCanvas:
    """Exact Minkowski spacetime diagram: light cone ct=x, Alpha Cen worldline x=4.37 ly, light sail β=0.2185 -> τ=19.52 yr."""
    c = GGBCanvas(width=920, height=465, theme="ggb_match", title="USAAAO 2023 Q15 Solution — Minkowski Spacetime Diagram & Proper Time (19.5 yr)")
    p = Plot2D(
        c,
        rect=(78.0, 48.0, 434.0, 344.0),
        xlim=(0.0, 22.0), ylim=(0.0, 22.5),
        xlabel="Spatial Distance from Earth  x  (light-years)",
        ylabel="Earth Coordinate Time  c t  (years)",
        title="Spacetime Interval Invariance: (cΔτ)² = (cΔt)² − (Δx)²",
        xticks=[0, 4.37, 10, 15, 20],
        yticks=[0, 5, 10, 15, 19.5, 22],
    )
    xs = np.linspace(0.0, 22.0, 300)
    # Future light cone ct = x
    p.curve(xs, xs, color="amber", width=2.0, dash="5,4")
    # Earth worldline (x = 0) & Alpha Centauri worldline (x = 4.37 ly)
    p.vline(4.37, color="teal", dash="4,3", width=1.8)
    # Light sail worldline from (0,0) to (4.37, 20.0)
    p.curve(np.array([0.0, 4.37]), np.array([0.0, 20.0]), color="crimson", width=3.0)
    # Invariant proper-time hyperbola ct = sqrt(tau^2 + x^2) for tau = 19.517 yr!
    tau = math.sqrt(20.0 ** 2 - 4.37 ** 2)  # 19.5167 yr
    xh = np.linspace(0.0, 10.5, 200)
    th = np.sqrt(tau ** 2 + xh ** 2)
    mask_h = th <= 22.3
    p.curve(xh[mask_h], th[mask_h], color="blue", width=2.0, dash="6,3")

    p.marker(4.37, 20.0, label="Arrival (4.37 ly, 20.0 yr)", color="crimson", r=5.4, offset=(86, 12), label_size=9.2)
    p.marker(0.0, tau, label="τ = 19.52 yr", color="blue", r=4.8, offset=(52, -16), label_size=9.2)
    multiline_label(c, *p.pt(15.2, 12.2), ["Light Cone", "ct = x (β = 1)"], line_h=12.5, color="amber", size=9.2, bold=True, anchor="middle")
    multiline_label(c, *p.pt(5.0, 8.8), ["α Centauri", "(x = 4.37 ly)"], line_h=12.5, color="teal", size=9.2, bold=True, anchor="start")
    multiline_label(c, *p.pt(2.3, 14.0), ["Sail", "β = 0.219"], line_h=12.2, color="crimson", size=9.0, bold=True, anchor="end")
    multiline_label(c, *p.pt(20.8, 17.6), ["Invariant hyperbola:", "(ct)² − x² = τ²"], line_h=12.5, color="blue", size=9.0, bold=True, anchor="end")

    info_card(
        c, 534.0, 42.0, 360.0, "Relativistic Proper Time",
        [
            ("Earth frame coordinates:", "\\Delta t = 20.0\\text{ yr},\\quad \\Delta x = 4.37\\text{ ly}"),
            ("Sail speed β = v / c:", "\\beta = 4.37 / 20.0 = 0.2185"),
            ("Spacetime interval:", "\\Delta\\tau = \\sqrt{\\Delta t^2 - (\\Delta x/c)^2}"),
            ("Numerical evaluation:", "\\Delta\\tau = \\sqrt{400 - 19.10} = \\sqrt{380.90}"),
            ("Elapsed sail proper time:", "\\Delta\\tau = 19.52\\text{ yr} \\approx 19.5\\text{ yr — (c)}"),
        ],
        row_h=64.0,
        eq_size=11.1,
    )
    return c


def fr2023_q17_18_desc() -> GGBCanvas:
    """Neutral 3D spherical Earth showing NP, Baia (66.56° N, 67.55° E), and Caia's meridian 18.95° E (φ = ?)."""
    c = GGBCanvas(width=900, height=455, theme="ggb_match", title="USAAAO 2023 Q17–18 — Baia, Caia & North Pole Spherical Triangle Setup")
    sp = Sphere3D(c, cx=236.0, cy=230.0, radius=160.0, az_deg=-6.0, el_deg=18.0)
    sp.draw_outline(fill="card_fill", fill_opacity=0.22)

    shift = -43.0  # center longitudes 18.95° E & 67.55° E symmetrically around 0° front!
    vNP = np.array([0.0, 0.0, 1.0])
    vBaia = geo_vec(66.56, 67.55 + shift)
    vCaia_q = geo_vec(-20.0, 18.95 + shift)  # schematic unknown marker on 18.95° E meridian

    sp.draw_great_circle(vNP, color="black", front_width=1.8)
    par_arc = np.array([geo_vec(66.56, lon) for lon in np.linspace(-180, 180, 120)])
    sp.draw_curve_3d(par_arc, color="teal", front_width=1.6)
    mer_b = np.array([geo_vec(lat, 67.55 + shift) for lat in np.linspace(-90, 90, 90)])
    mer_c = np.array([geo_vec(lat, 18.95 + shift) for lat in np.linspace(-90, 90, 90)])
    sp.draw_curve_3d(mer_b, color="blue", front_width=1.6)
    sp.draw_curve_3d(mer_c, color="crimson", front_width=1.8)

    sp.point_3d(vNP, label="North Pole", color="black", offset=(0, -34))
    sp.point_3d(vBaia, label="Baia (66.56° N, 67.55° E)", color="blue", offset=(72, -16))
    sp.point_3d(vCaia_q, label="Caia (φ = ?, 18.95° E)", color="crimson", offset=(-64, 18))
    c.label(256.0, 424.0, "Spherical triangle (NP, Baia, Caia) covers 6.75% of Earth's surface", color="black", size=10.4, bold=True, anchor="middle")

    info_card(
        c, 514.0, 56.0, 356.0, "Spherical Excess & Shadows",
        [
            ("Town of Baia (Arctic Circle):", "66.56^\\circ\\text{ N},\\quad 67.55^\\circ\\text{ E}"),
            ("Town of Caia meridian:", "\\lambda_C = 18.95^\\circ\\text{ E}\\; (\\Delta\\lambda = 48.60^\\circ)"),
            ("Triangle surface area:", "6.75% \\text{ of Earth's surface (4}\\pi R^2\\text{)}"),
            ("Find Q17 & Q18:", "\\text{Caia latitude } \\phi\\text{ & shadow conic shapes}"),
        ],
        row_h=64.0,
        eq_size=11.1,
    )
    return c


def fr2023_q17_18_sol() -> GGBCanvas:
    """Two-panel solution: (Q17) Exact 3D triangle NP–Baia(66.56° N)–Caia(66.56° S) with E = C = 48.60°; (Q18) Sunlight cone conics."""
    c = GGBCanvas(width=920, height=476, theme="ggb_match", title="USAAAO 2023 Q17–18 Solution — Girard Spherical Excess (66.56° S) & Shadow Conics")
    # Top panel: Exact 3D triangle NP-Baia-Caia (clean outside-sphere callouts with leader lines)
    draw_box(c, 34.0, 24.0, 474.0, 212.0)
    c.label(271.0, 44.0, "Q17: E = 0.0675 × 720° = 48.60° = C ⇒ a + b = 180° ⇒ φ = 66.56° S", color="black", size=10.4, bold=True, anchor="middle")
    sp = Sphere3D(c, cx=271.0, cy=142.0, radius=78.0, az_deg=-6.0, el_deg=10.0)
    sp.draw_outline(fill="card_fill", fill_opacity=0.20)
    shift = -43.0
    vNP = np.array([0.0, 0.0, 1.0])
    vBaia = geo_vec(66.56, 67.55 + shift)
    vCaia = geo_vec(-66.56, 18.95 + shift)
    sp.draw_great_circle(vNP, color="muted", front_width=1.2)
    sp.draw_geodesic_arc(vNP, vBaia, color="blue", front_width=2.4)
    sp.draw_geodesic_arc(vNP, vCaia, color="crimson", front_width=2.4)
    sp.draw_geodesic_arc(vBaia, vCaia, color="teal", front_width=2.6)

    pNP = sp.project(vNP)[:2]
    pBaia = sp.project(vBaia)[:2]
    pCaia = sp.project(vCaia)[:2]
    sp.point_3d(vNP, color="black")
    sp.point_3d(vBaia, color="blue")
    sp.point_3d(vCaia, color="crimson")
    c.dashed(pNP, (366.0, 72.0), color="black", width=1.0)
    c.label(372.0, 76.0, "NP (C = 48.6°)", color="black", size=9.2, bold=True, anchor="start")
    c.dashed(pBaia, (366.0, 108.0), color="blue", width=1.0)
    multiline_label(c, 372.0, 104.0, ["Baia (66.56° N)", "a = 23.4°"], line_h=12.0, color="blue", size=9.2, bold=True, anchor="start")
    c.dashed(pCaia, (176.0, 198.0), color="crimson", width=1.0)
    multiline_label(c, 170.0, 192.0, ["Caia (66.56° S)", "b = 156.6°"], line_h=12.0, color="crimson", size=9.2, bold=True, anchor="end")

    # Bottom panel: Q18 Sunlight cone cut by horizontal ground plane (Parabola at Arctic Circle, Hyperbola at Equator, Line at Equinox!)
    draw_box(c, 34.0, 250.0, 474.0, 194.0)
    c.label(271.0, 270.0, "Q18: Solar Ray Cone (Half-Angle 90°−|δ|) Intersecting Horizontal Ground", color="black", size=10.4, bold=True, anchor="middle")
    for bx, ttl, sub, col, kind in [
        (114.0, "Baia Solstice", "P_{L1}: Parabola", "crimson", "parabola"),
        (271.0, "Equator Solstice", "P_{J1}: Hyperbola", "blue", "hyperbola"),
        (428.0, "Vernal Equinox", "P_{L2}, P_{J2}: Line", "teal", "line"),
    ]:
        c.label(bx, 294.0, ttl, color="black", size=9.4, bold=True, anchor="middle")
        cy_c = 356.0
        if kind == "parabola":
            c.segment((bx - 44, cy_c + 26), (bx + 44, cy_c + 26), color="black", width=1.6)
            u = np.linspace(-28.0, 28.0, 80)
            pts = [(bx + t, cy_c + 20.0 - 0.042 * (t ** 2)) for t in u]
            c.polyline(pts, stroke=col, width=2.6)
            c.label(bx, cy_c - 30, "Ground ∥ cone edge", color="muted", size=8.4, anchor="middle")
        elif kind == "hyperbola":
            c.segment((bx - 44, cy_c + 26), (bx + 44, cy_c + 26), color="black", width=1.6)
            u = np.linspace(-32.0, 32.0, 80)
            pts1 = [(bx + t, cy_c - 12.0 - 0.55 * math.sqrt(180.0 + t * t)) for t in u]
            pts2 = [(bx + t, cy_c + 4.0 + 0.35 * math.sqrt(180.0 + t * t)) for t in u]
            c.polyline([(x, y) for x, y in pts1 if y > 304], stroke=col, width=2.2, dash="3,2")
            c.polyline(pts2, stroke=col, width=2.6)
            c.label(bx, cy_c - 4, "Cuts both nappes", color="muted", size=8.4, anchor="middle")
        else:
            c.segment((bx - 44, cy_c + 26), (bx + 44, cy_c + 26), color="black", width=1.6)
            c.segment((bx - 42, cy_c + 4), (bx + 42, cy_c + 4), color=col, width=2.8)
            c.label(bx, cy_c - 16, "δ = 0° flat plane", color="muted", size=8.4, anchor="middle")
        c.label(bx, 424.0, sub, color=col, size=9.4, bold=True, anchor="middle")

    info_card(
        c, 526.0, 40.0, 366.0, "Q17 & Q18 Derivation",
        [
            ("Girard's area theorem:", "E = 0.0675 \\times 720^\\circ = 48.60^\\circ"),
            ("Polar angle matches E:", "C = \\Delta\\lambda = 67.55^\\circ - 18.95^\\circ = E"),
            ("Cagnoli's identity (E = C):", "\\cot(a/2)\\cot(b/2) = 1 ⇒ a + b = 180^\\circ"),
            ("Solve for Caia latitude φ:", "\\phi = -\\phi_B = 66.56^\\circ\\text{ S — Q17 (e)}"),
            ("Q18 Shadow conics:", "\\text{Parabola, Hyperbola, Line, Line — (a)}"),
        ],
        row_h=64.0,
        eq_size=10.9,
    )
    return c


def fr2023_q23_desc() -> GGBCanvas:
    """Neutral 3D celestial sphere for high-obliquity Earth (ε = 60°) at φ = 40° N (no polar day count spoiled)."""
    c = GGBCanvas(width=900, height=455, theme="ggb_match", title="USAAAO 2023 Q23 — High-Obliquity Earth (ε = 60°) Celestial Sphere Setup")
    sp = Sphere3D(c, cx=256.0, cy=230.0, radius=162.0, az_deg=-34.0, el_deg=18.0)
    sp.draw_outline(fill="card_fill", fill_opacity=0.22)

    phi = 40.0
    vZ = np.array([0.0, 0.0, 1.0])
    vP = np.array([0.0, math.cos(math.radians(phi)), math.sin(math.radians(phi))])
    sp.draw_great_circle(vZ, color="black", front_width=2.0)
    sp.draw_great_circle(vP, color="blue", front_width=1.8)

    # Circumpolar boundary circle at δ = 90° - φ = 50°
    pts_circ = np.array([eq_to_enu(phi, 50.0, h) for h in np.linspace(-180, 180, 120)])
    sp.draw_curve_3d(pts_circ, color="teal", front_width=2.0)
    # Summer solstice diurnal circle at δ = +60° (clearly strictly above horizon!)
    pts_sol = np.array([eq_to_enu(phi, 60.0, h) for h in np.linspace(-180, 180, 120)])
    sp.draw_curve_3d(pts_sol, color="crimson", front_width=2.4)

    sp.point_3d(vZ, label="Z", color="black", offset=(0, -16))
    sp.point_3d(vP, label="NCP (40°)", color="blue", offset=(46, -10))
    sp.point_3d(eq_to_enu(phi, 60.0, 0.0), label="Solstice Sun (δ = +60°)", color="crimson", offset=(-74, -14))
    c.label(256.0, 426.0, "High axial tilt ε = 60° puts Arctic Circle at 30° N (south of 40° N!)", color="black", size=10.2, bold=True, anchor="middle")

    info_card(
        c, 514.0, 58.0, 356.0, "High-Obliquity Polar Day",
        [
            ("Hypothetical axial tilt:", "\\varepsilon = 60^\\circ\\; (\\text{Arctic Circle at } 30^\\circ\\text{ N})"),
            ("Observer latitude:", "\\phi = 40^\\circ\\text{ N}"),
            ("Orbit assumption:", "\\text{Circular, } P = 365.25\\text{ days}"),
            ("Find:", "\\text{Polar day duration (Sun never sets)}"),
        ],
        row_h=64.0,
        eq_size=11.3,
    )
    return c


def fr2023_q23_sol() -> GGBCanvas:
    """Exact solar declination curve δ_☉(λ_☉) = arcsin(sin 60° sin λ_☉) above circumpolar threshold 50° -> 56.4 d."""
    c = GGBCanvas(width=920, height=465, theme="ggb_match", title="USAAAO 2023 Q23 Solution — High-Obliquity Solar Declination & 56-Day Polar Day")
    p = Plot2D(
        c,
        rect=(78.0, 48.0, 434.0, 344.0),
        xlim=(0.0, 360.0), ylim=(-66.0, 68.0),
        xlabel="Solar Ecliptic Longitude  λ_☉  (degrees; 360° = 365.25 d)",
        ylabel="Solar Declination  δ_☉  (degrees)",
        title="sin δ_☉ = sin(60°) sin λ_☉  vs.  Circumpolar Floor δ ≥ 50°",
        xticks=[0, 60, 90, 120, 180, 270, 360],
        yticks=[-60, -30, 0, 30, 50, 60],
    )
    lam = np.linspace(0.0, 360.0, 500)
    dec = np.degrees(np.arcsin(math.sin(math.radians(60.0)) * np.sin(np.radians(lam))))
    lam1 = math.degrees(math.asin(math.sin(math.radians(50.0)) / math.sin(math.radians(60.0))))  # 62.20°
    lam2 = 180.0 - lam1  # 117.80°

    mask_pd = (lam >= lam1) & (lam <= lam2)
    p.fill_between(lam[mask_pd], dec[mask_pd], 50.0, fill="crimson", fill_opacity=0.28)
    p.hline(0.0, color="muted", dash="4,4", width=1.1)
    p.hline(50.0, color="teal", dash="5,4", width=1.8)
    p.curve(lam, dec, color="blue", width=2.8)
    p.vline(lam1, color="crimson", dash="3,3", width=1.4)
    p.vline(lam2, color="crimson", dash="3,3", width=1.4)

    p.marker(lam1, 50.0, color="crimson", r=4.8)
    p.marker(lam2, 50.0, color="crimson", r=4.8)
    multiline_label(c, *p.pt(146.0, 36.0), ["Polar Day Window", "Δλ = 55.6° ⇒ 56.4 d"], line_h=12.5, color="crimson", size=9.2, bold=True, anchor="start")
    c.label(*p.pt(250.0, 55.0), "Never sets: δ_☉ ≥ 90° − 40° = 50°", color="teal", size=9.2, bold=True, anchor="middle")
    c.label(*p.pt(270.0, -44.0), "Peak Winter: −60°", color="blue", size=9.2, bold=True, anchor="middle")

    info_card(
        c, 534.0, 40.0, 360.0, "Polar Day Calculation",
        [
            ("Circumpolar threshold (40° N):", "\\delta_\\odot \\ge 90^\\circ - 40^\\circ = 50^\\circ"),
            ("Spherical ecliptic relation:", "\\sin\\delta_\\odot = \\sin(60^\\circ)\\sin\\lambda_\\odot"),
            ("Entry longitude λ₁:", "\\sin\\lambda_1 = \\sin 50^\\circ / \\sin 60^\\circ = 0.8846 ⇒ 62.2^\\circ"),
            ("Polar day longitude span:", "\\Delta\\lambda = 180^\\circ - 2(62.2^\\circ) = 55.60^\\circ"),
            ("Duration (circular orbit):", "\\Delta t = (55.6/360)\\times 365.25 = 56.4\\text{ d — (b)}"),
        ],
        row_h=64.0,
        eq_size=10.9,
    )
    return c


def fr2023_q24_desc() -> GGBCanvas:
    """Neutral parabolic primary mirror cross-section y = x²/36 - 1 inside vertical telescope tube (no f or f/# spoiled)."""
    c = GGBCanvas(width=900, height=455, theme="ggb_match", title="USAAAO 2023 Q24 — Parabolic Primary Mirror Tube Cross-Section Setup")
    p = Plot2D(
        c,
        rect=(78.0, 46.0, 424.0, 344.0),
        xlim=(-8.0, 8.0), ylim=(-2.0, 10.0),
        xlabel="Radial Coordinate  x (meters)",
        ylabel="Optical Axis Height  y (meters)",
        title="Primary Mirror Profile: y = x² / 36 − 1  (Tube Rim at y = 0)",
        xticks=[-6, -3, 0, 3, 6],
        yticks=[-1, 0, 3, 6, 9],
    )
    x = np.linspace(-6.0, 6.0, 200)
    y = (x ** 2) / 36.0 - 1.0
    p.curve(np.array([-6.0, -6.0]), np.array([0.0, 9.6]), color="black", width=2.4)
    p.curve(np.array([6.0, 6.0]), np.array([0.0, 9.6]), color="black", width=2.4)
    p.hline(0.0, color="muted", dash="4,4", width=1.2)
    p.vline(0.0, color="muted", dash="4,4", width=1.2)
    p.curve(x, y, color="blue", width=3.2)
    p.marker(0.0, -1.0, label="Vertex (0, −1 m)", color="blue", r=4.6, offset=(62, 10), label_size=9.2)
    p.marker(-6.0, 0.0, color="crimson", r=4.4)
    p.marker(6.0, 0.0, color="crimson", r=4.4)
    multiline_label(c, *p.pt(0.0, 5.6), ["Telescope Tube Interior", "(Parallel Starlight Entering)"], line_h=13.0, color="muted", size=9.4, bold=True, anchor="middle")

    info_card(
        c, 526.0, 56.0, 344.0, "Newtonian Mirror Setup",
        [
            ("Mirror equation:", "y = x^2 / (36\\text{ m}) - 1\\text{ m}"),
            ("Tube rim intersection:", "y = 0\\text{ m}"),
            ("Optical axis:", "x = 0\\text{ (vertical symmetry axis)}"),
            ("Find:", "\\text{Focal ratio } N = f / D\\text{ (f-number)}"),
        ],
        row_h=64.0,
        eq_size=11.4,
    )
    return c


def fr2023_q24_sol() -> GGBCanvas:
    """Exact parabolic reflector y = x²/36 - 1 ray trace: incoming parallel rays focus strictly at (0, +8 m) -> f = 9 m, D = 12 m, f/0.75."""
    c = GGBCanvas(width=920, height=465, theme="ggb_match", title="USAAAO 2023 Q24 Solution — Exact Parabolic Mirror Ray Trace (f = 9 m, D = 12 m, f/0.75)")
    p = Plot2D(
        c,
        rect=(78.0, 48.0, 434.0, 344.0),
        xlim=(-8.0, 8.0), ylim=(-2.0, 10.8),
        xlabel="Radial Coordinate  x (meters)",
        ylabel="Optical Axis Height  y (meters)",
        title="Exact Ray Focus: y + 1 = x² / (4f) ⇒ f = 9 m, D = 12 m",
        xticks=[-6, -3, 0, 3, 6],
        yticks=[-1, 0, 4, 8],
    )
    x = np.linspace(-6.0, 6.0, 240)
    y = (x ** 2) / 36.0 - 1.0
    p.curve(np.array([-6.0, -6.0]), np.array([0.0, 10.4]), color="black", width=2.2)
    p.curve(np.array([6.0, 6.0]), np.array([0.0, 10.4]), color="black", width=2.2)
    p.hline(0.0, color="muted", dash="4,4", width=1.2)
    p.vline(0.0, color="muted", dash="4,4", width=1.2)
    p.curve(x, y, color="blue", width=3.4)

    # Exact incoming vertical rays at x = ±5.2, ±3.2 reflecting strictly to true focus (0, +8.0)!
    for xr in (-5.2, -3.2, 3.2, 5.2):
        yr = (xr ** 2) / 36.0 - 1.0
        c.vector(p.pt(xr, 10.3), p.pt(xr, yr + 0.12), color="amber", width=1.8)
        c.segment(p.pt(xr, yr), p.pt(0.0, 8.0), color="crimson", width=1.8)

    p.marker(0.0, 8.0, color="crimson", r=5.4)
    c.label(*p.pt(0.0, 9.35), "Focus F (0, +8 m)", color="crimson", size=9.4, bold=True, anchor="middle")
    p.marker(0.0, -1.0, label="Vertex (0, −1 m)", color="blue", r=4.6, offset=(68, 8), label_size=9.2)
    p.marker(-6.0, 0.0, color="teal", r=4.4)
    p.marker(6.0, 0.0, color="teal", r=4.4)

    # Aperture diameter arrow D = 12 m & focal length callout f = 9 m cleanly between inner rays!
    c.vector(p.pt(-5.9, 1.0), p.pt(5.9, 1.0), color="teal", width=2.0)
    c.label(*p.pt(0.0, 1.95), "Aperture D = 12 m", color="teal", size=9.4, bold=True, anchor="middle")
    c.label(*p.pt(-0.45, 4.4), "f = 9 m", color="crimson", size=9.6, bold=True, anchor="end")

    info_card(
        c, 534.0, 42.0, 360.0, "Parabolic Focal Ratio",
        [
            ("Standard parabola form:", "y - y_0 = x^2 / (4 f),\\quad y_0 = -1\\text{ m}"),
            ("Match coefficient 4f = 36:", "f = 36 / 4 = 9\\text{ m}"),
            ("Tube rim at y = 0:", "x^2 / 36 - 1 = 0 ⇒ x = \\pm 6\\text{ m}"),
            ("Primary mirror diameter:", "D = 2|x| = 12\\text{ m}"),
            ("Focal ratio (f-number):", "N = f / D = 9 / 12 = f/0.75\\text{ — (a)}"),
        ],
        row_h=64.0,
        eq_size=11.2,
    )
    return c


def fr2023_q25_desc() -> GGBCanvas:
    """Neutral spherical planet cross-section defining tropical (|φ| ≤ i) and frigid (|φ| ≥ 90°−i) climate zones."""
    c = GGBCanvas(width=900, height=455, theme="ggb_match", title="USAAAO 2023 Q25 — Planetary Obliquity, Tropical & Frigid Zone Setup")
    cx, cy, R = 256.0, 232.0, 148.0
    c.circle(cx, cy, R, stroke="black", fill="card_fill", fill_opacity=0.22, width=2.0)
    c.dashed((cx - R - 26, cy), (cx + R + 26, cy), color="black", width=1.4)
    c.dashed((cx, cy - R - 24), (cx, cy + R + 24), color="muted", width=1.4)
    c.label(cx, cy - R - 30, "Rotation Axis (North Pole, φ = +90°)", color="muted", size=9.8, bold=True, anchor="middle")
    multiline_label(c, cx + R + 30, cy - 4, ["Equator", "(φ = 0°)"], line_h=12.5, color="black", size=9.4, bold=True, anchor="start")

    # Show non-overlapping obliquity i = 34° so cap height (~25 px) comfortably fits Frigid label without spoiling overlap!
    i_d = 34.0
    for lat, col in [(i_d, "crimson"), (-i_d, "crimson"), (90.0 - i_d, "blue"), (-(90.0 - i_d), "blue")]:
        lr = math.radians(lat)
        xl = R * math.cos(lr)
        yl = cy - R * math.sin(lr)
        c.segment((cx - xl, yl), (cx + xl, yl), color=col, width=2.2)
    c.label(cx, cy - 34, "Tropical Zone (|φ| ≤ i)", color="crimson", size=9.8, bold=True, anchor="middle")
    c.label(cx, cy - R + 17, "Frigid (|φ| ≥ 90°−i)", color="blue", size=9.0, bold=True, anchor="middle")
    c.label(cx, cy + R - 13, "Frigid Zone", color="blue", size=9.0, bold=True, anchor="middle")

    info_card(
        c, 524.0, 56.0, 346.0, "Planetary Climate Zones",
        [
            ("Obliquity angle:", "i\\text{ (spin axis vs. orbit normal)}"),
            ("Tropical zone (Sun hits Z):", "|\\phi| \\le i"),
            ("Frigid zone (24h night):", "|\\phi| \\ge 90^\\circ - i"),
            ("Find:", "\\text{Minimum } i\\text{ where zones overlap}"),
        ],
        row_h=64.0,
        eq_size=11.3,
    )
    return c


def fr2023_q25_sol() -> GGBCanvas:
    """Two-panel solution: (Top) Planet cross-section at i = 55° showing overlap [35°, 55°]; (Bottom) (i, |φ|) phase diagram crossing at 45°."""
    c = GGBCanvas(width=920, height=476, theme="ggb_match", title="USAAAO 2023 Q25 Solution — Tropical & Frigid Zone Overlap Condition (i ≥ 45°)")
    # Top schematic: Meridian slice for i = 55° > 45° showing overlap band 35° ≤ |φ| ≤ 55°!
    draw_box(c, 34.0, 24.0, 474.0, 178.0)
    c.label(271.0, 44.0, "Example Obliquity i = 55° > 45°: Shaded Overlap Band 35° ≤ |φ| ≤ 55°", color="black", size=10.4, bold=True, anchor="middle")
    cx, cy, R = 224.0, 124.0, 68.0
    c.circle(cx, cy, R, stroke="black", fill="card_fill", fill_opacity=0.20, width=1.8)
    c.dashed((cx - R - 14, cy), (cx + R + 14, cy), color="muted", width=1.1)
    # Draw shaded northern overlap band between 35° and 55°
    th_r = np.linspace(math.radians(35.0), math.radians(55.0), 30)
    th_l = np.linspace(math.radians(125.0), math.radians(145.0), 30)
    band = [(cx + R * math.cos(t), cy - R * math.sin(t)) for t in th_r] + [(cx + R * math.cos(t), cy - R * math.sin(t)) for t in th_l]
    c.polygon(band, stroke="purple", fill="purple", fill_opacity=0.32, width=1.6)
    for lat, col in [(55.0, "crimson"), (35.0, "blue")]:
        lr = math.radians(lat)
        xl, yl = R * math.cos(lr), cy - R * math.sin(lr)
        c.segment((cx - xl, yl), (cx + xl, yl), color=col, width=2.2)
    c.label(cx + R + 18, cy - 52, "Tropic edge: φ = +55°", color="crimson", size=9.2, bold=True, anchor="start")
    c.label(cx + R + 18, cy - 32, "Overlap: BOTH zones!", color="purple", size=9.4, bold=True, anchor="start")
    c.label(cx + R + 18, cy - 12, "Polar circle: 90°−i = 35°", color="blue", size=9.2, bold=True, anchor="start")

    # Bottom plot: Exact (i, |φ|) climate phase map showing Tropical (≤ i) & Frigid (≥ 90° - i) meeting at (45°, 45°)!
    p = Plot2D(
        c,
        rect=(78.0, 224.0, 430.0, 192.0),
        xlim=(0.0, 90.0), ylim=(0.0, 90.0),
        xlabel="Planetary Obliquity  i  (degrees)",
        ylabel="Latitude  |φ|  (degrees)",
        title="Climate Zone Map: Overlap Wedge Exists Iff i ≥ 45°",
        xticks=[0, 23.4, 45, 60, 90],
        yticks=[0, 30, 45, 60, 90],
    )
    ii = np.linspace(0.0, 90.0, 200)
    ii_ov = np.linspace(45.0, 90.0, 120)
    p.fill_between(ii_ov, ii_ov, 90.0 - ii_ov, fill="purple", fill_opacity=0.26)
    p.curve(ii, ii, color="crimson", width=2.4)
    p.curve(ii, 90.0 - ii, color="blue", width=2.4)
    p.vline(45.0, color="teal", dash="4,3", width=1.6)
    p.marker(45.0, 45.0, label="Threshold: i = 45° (c)", color="teal", r=5.2, offset=(-74, -14), label_size=9.0)
    multiline_label(c, *p.pt(72.0, 49.0), ["Overlap:", "90°−i ≤ |φ| ≤ i"], line_h=12.0, color="purple", size=9.0, bold=True, anchor="middle")
    c.label(*p.pt(20.0, 76.0), "Frigid (≥ 90°−i)", color="blue", size=8.8, bold=True, anchor="start")
    c.label(*p.pt(20.0, 10.0), "Tropical (≤ i)", color="crimson", size=8.8, bold=True, anchor="start")

    info_card(
        c, 526.0, 42.0, 366.0, "Zone Overlap Proof",
        [
            ("Tropical condition:", "|\\phi| \\le i\\text{ (Sun hits zenith)}"),
            ("Frigid condition:", "|\\phi| \\ge 90^\\circ - i\\text{ (polar night)}"),
            ("Simultaneous overlap:", "90^\\circ - i \\le |\\phi| \\le i"),
            ("Inequality for existence:", "90^\\circ - i \\le i ⇒ 2 i \\ge 90^\\circ"),
            ("Minimum obliquity:", "i_{min} = 45^\\circ\\text{ — Answer (c)}"),
        ],
        row_h=64.0,
        eq_size=11.3,
    )
    return c


def fr2023_q28_desc() -> GGBCanvas:
    """Neutral coplanar aligned confocal ellipses (e_A = 0.50, e_B = 0.75) sharing star focus F (drawn comfortably separated)."""
    c = GGBCanvas(width=900, height=455, theme="ggb_match", title="USAAAO 2023 Q28 — Coplanar Confocal Aligned Elliptical Orbits Setup")
    fx, fy = 334.0, 232.0
    aB = 110.0
    aA = 1.42 * aB  # comfortably non-intersecting so exact minimum ratio 7/6 isn't spoiled!
    c.dashed((52.0, fy), (464.0, fy), color="muted", width=1.2)
    Orbit2D(c, fx=fx, fy=fy, a=aA, e=0.50, omega_deg=0.0).draw(stroke="blue", width=2.6)
    Orbit2D(c, fx=fx, fy=fy, a=aB, e=0.75, omega_deg=0.0).draw(stroke="crimson", width=2.4)
    c.body(fx, fy, 9.0, kind="sun", label="Star (Common Focus F)", label_offset=(-18, -28))
    c.label(fx - 1.15 * aA, fy - 118.0, "Orbit A (e_{A} = 0.50, larger a_{A})", color="blue", size=10.2, bold=True, anchor="middle")
    c.label(fx - 0.85 * aB, fy + 88.0, "Orbit B (e_{B} = 0.75, smaller a_{B})", color="crimson", size=10.2, bold=True, anchor="middle")
    c.label(256.0, 422.0, "Coplanar non-intersecting confocal orbits with aligned major axes", color="black", size=10.2, bold=True, anchor="middle")

    info_card(
        c, 520.0, 56.0, 352.0, "Non-Intersecting Orbits",
        [
            ("Shared focus & plane:", "\\text{Aligned major axes, } a_A > a_B"),
            ("Orbit eccentricities:", "e_A = 0.50,\\quad e_B = 0.75"),
            ("Constraint:", "\\text{Orbits do NOT intersect}"),
            ("Find:", "\\text{Minimal ratio } (a_A / a_B)_{min}"),
        ],
        row_h=64.0,
        eq_size=11.4,
    )
    return c


def fr2023_q28_sol() -> GGBCanvas:
    """Exact critical tangency confocal ellipses (e_A = 0.5, e_B = 0.75, a_A / a_B = 7/6) tangent strictly at aphelion."""
    c = GGBCanvas(width=920, height=465, theme="ggb_match", title="USAAAO 2023 Q28 Solution — Critical Aphelion Tangency (a_A / a_B = 7/6)")
    fx, fy = 340.0, 234.0
    aB = 132.0
    aA = (7.0 / 6.0) * aB
    c.dashed((56.0, fy), (492.0, fy), color="muted", width=1.2)
    orbA = Orbit2D(c, fx=fx, fy=fy, a=aA, e=0.50, omega_deg=0.0)
    orbB = Orbit2D(c, fx=fx, fy=fy, a=aB, e=0.75, omega_deg=0.0)
    orbA.draw(stroke="blue", width=2.8)
    orbB.draw(stroke="crimson", width=2.4)
    c.body(fx, fy, 9.0, kind="sun")
    c.label(fx, fy - 24, "Star (F)", color="amber", size=9.8, bold=True, anchor="middle")

    p_aph = orbA.apoapsis()
    p_perA = orbA.periapsis()
    p_perB = orbB.periapsis()
    c.point(*p_aph, color="teal", r=5.6, avoid_collisions=False)
    c.dashed(p_aph, (92.0, 160.0), color="teal", width=1.1)
    multiline_label(c, 52.0, 134.0, ["Tangent Aphelion", "r_{a,A} = r_{a,B} = 1.75 a_{B}"], line_h=12.2, color="teal", size=9.2, bold=True, anchor="start")
    c.point(*p_perA, label="r_{p,A} = 0.58 a_{B}", color="blue", r=4.6, offset=(16, 26), avoid_collisions=False, label_size=9.2)
    c.point(*p_perB, label="r_{p,B} = 0.25 a_{B}", color="crimson", r=4.6, offset=(18, -24), avoid_collisions=False, label_size=9.2)
    c.label(fx - aA * 0.65, fy - 152.0, "Orbit A (e_{A} = 0.50, a_{A} = 7/6 a_{B})", color="blue", size=10.0, bold=True, anchor="middle")
    c.label(fx - aB * 0.72, fy + 110.0, "Orbit B (e_{B} = 0.75, a_{B})", color="crimson", size=10.0, bold=True, anchor="middle")
    c.label(262.0, 434.0, "Same-side perihelia minimize a_{A}/a_{B}; aphelion contact sets 1.5 a_{A} = 1.75 a_{B}", color="black", size=10.0, bold=True, anchor="middle")

    info_card(
        c, 520.0, 40.0, 372.0, "Confocal Tangency Proof",
        [
            ("Non-intersecting condition:", "r_A(\\theta) \\ge r_B(\\theta)\\text{ for all }\\theta"),
            ("Aligned perihelia (θ = 0):", "a_A(1 - 0.50) \\ge a_B(1 - 0.75) ⇒ a_A/a_B \\ge 1/2"),
            ("Aligned aphelia (θ = π):", "a_A(1 + 0.50) \\ge a_B(1 + 0.75)"),
            ("Binding aphelion ratio:", "a_A / a_B \\ge 1.75 / 1.50 = 7/6"),
            ("Minimal ratio:", "(a_A / a_B)_{min} = 7/6\\text{ — Answer (b)}"),
        ],
        row_h=64.0,
        eq_size=11.1,
    )
    return c


def fr2023_q29_30_sol() -> GGBCanvas:
    """3D celestial sphere at MIT (φ = 42.36° N, late spring δ = +16°) showing morning ENE azimuth A1 vs antipodal afternoon WSW azimuth A2."""
    c = GGBCanvas(width=920, height=465, theme="ggb_match", title="USAAAO 2023 Q29–30 Solution — Harvard Bridge Morning ENE vs. Afternoon WSW Solar Altitude")
    sp = Sphere3D(c, cx=256.0, cy=234.0, radius=148.0, az_deg=-38.0, el_deg=20.0)
    sp.draw_outline(fill="card_fill", fill_opacity=0.22)

    phi = 42.36
    dec = 16.0
    vZ = np.array([0.0, 0.0, 1.0])
    vP = np.array([0.0, math.cos(math.radians(phi)), math.sin(math.radians(phi))])
    sp.draw_great_circle(vZ, color="black", front_width=2.0)
    sp.draw_great_circle(vP, color="muted", front_width=1.4)

    hs = np.linspace(-180.0, 180.0, 240)
    pts_sun = np.array([eq_to_enu(phi, dec, h) for h in hs])
    sp.draw_curve_3d(pts_sun, color="amber", front_width=2.6)

    def solve_alt(az_d):
        s_phi, c_phi = math.sin(math.radians(phi)), math.cos(math.radians(phi))
        c_az = math.cos(math.radians(az_d))
        R_amp = math.hypot(s_phi, c_phi * c_az)
        alpha_r = math.atan2(c_phi * c_az, s_phi)
        return math.degrees(math.asin(math.sin(math.radians(dec)) / R_amp) - alpha_r)

    h1 = solve_alt(68.0)   # ~ 0.6°
    h2 = solve_alt(248.0)  # ~ 42.6°
    vS1 = horiz_vec(68.0, h1)
    vS2 = horiz_vec(248.0, h2)
    vA1_hor = horiz_vec(68.0, 0.0)
    vA2_hor = horiz_vec(248.0, 0.0)

    n_bridge = np.cross(vZ, vA1_hor)
    n_bridge = n_bridge / np.linalg.norm(n_bridge)
    sp.draw_great_circle(n_bridge, color="teal", front_width=1.8)
    sp.draw_geodesic_arc(vA2_hor, vS2, color="crimson", front_width=3.2)

    pS1 = sp.project(vS1)[:2]
    pS2 = sp.project(vS2)[:2]
    sp.point_3d(vZ, label="Z", color="black", offset=(0, -16))
    sp.point_3d(vP, label="NCP", color="muted", offset=(28, -10))
    sp.point_3d(vS1, color="blue")
    sp.point_3d(vS2, color="crimson")
    multiline_label(c, pS1[0] + 14.0, pS1[1] + 4.0, ["Morning ENE", "(h₁ ≈ 1°)"], line_h=12.2, color="blue", size=9.2, bold=True, anchor="start")
    multiline_label(c, pS2[0] - 14.0, pS2[1] - 26.0, ["Afternoon WSW", "(h₂ ≈ 43° > h₁!)"], line_h=12.2, color="crimson", size=9.2, bold=True, anchor="end")
    sp.point_3d(np.array([0.0, 1.0, 0.0]), label="N", color="black", offset=(14, -8))
    sp.point_3d(np.array([0.0, -1.0, 0.0]), label="S", color="black", offset=(-14, 14))
    c.label(256.0, 434.0, "Antipodal azimuths (A₂ = A₁ + 180°): cos A₂ = −cos A₁ ⇒ h₂ > h₁ > 0", color="black", size=10.2, bold=True, anchor="middle")

    info_card(
        c, 514.0, 38.0, 380.0, "Harvard Bridge Solar Path",
        [
            ("Q29 Downriver (ENE, A₁ ≈ 68°):", "\\cos A_1 > 0 \\text{ near horizon} ⇒ \\delta_\\odot > 0^\\circ"),
            ("Matching academic term:", "\\text{Late spring (Apr–May, } \\delta \\approx +16^\\circ\\text{) — (e)}"),
            ("Q30 Morning (cos A₁ > 0):", "\\sin\\phi\\sin h_1 = \\sin\\delta - \\cos\\phi\\cos h_1\\cos A_1"),
            ("Q30 Afternoon (A₂ = A₁+180°):", "\\sin\\phi\\sin h_2 = \\sin\\delta + \\cos\\phi\\cos h_2\\cos A_1"),
            ("Altitude comparison:", "\\sin h_2 > \\sin\\delta/\\sin\\phi > \\sin h_1 > 0\\text{ — (a)}"),
        ],
        row_h=64.0,
        eq_size=10.8,
    )
    return c


BUILDERS_2023 = {
    "q2_usaaao_2023_sol.svg": fr2023_q2_sol,
    "q13_usaaao_2023_sol.svg": fr2023_q13_sol,
    "q15_usaaao_2023_sol.svg": fr2023_q15_sol,
    "q17_18_usaaao_2023_desc.svg": fr2023_q17_18_desc,
    "q17_18_usaaao_2023_sol.svg": fr2023_q17_18_sol,
    "q23_usaaao_2023_desc.svg": fr2023_q23_desc,
    "q23_usaaao_2023_sol.svg": fr2023_q23_sol,
    "q24_usaaao_2023_desc.svg": fr2023_q24_desc,
    "q24_usaaao_2023_sol.svg": fr2023_q24_sol,
    "q25_usaaao_2023_desc.svg": fr2023_q25_desc,
    "q25_usaaao_2023_sol.svg": fr2023_q25_sol,
    "q28_usaaao_2023_desc.svg": fr2023_q28_desc,
    "q28_usaaao_2023_sol.svg": fr2023_q28_sol,
    "q29_30_usaaao_2023_sol.svg": fr2023_q29_30_sol,
}

ALL_BUILDERS = {**BUILDERS_2021_2022, **BUILDERS_2023}


def main() -> int:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    for fname, fn in ALL_BUILDERS.items():
        canvas = fn()
        out_path = OUT_DIR / fname
        canvas.save(out_path)
        kb = out_path.stat().st_size / 1024.0
        print(f"Generated {out_path.relative_to(REPO_ROOT)} ({kb:.1f} KB)")
    print(f"Total Wave F4B SVGs generated: {len(ALL_BUILDERS)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
