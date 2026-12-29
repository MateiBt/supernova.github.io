#!/usr/bin/env python3
"""
Wave F3A Deterministic SVG Generator — USAAAO NAO / NAC 2020–2026
(scripts/figures/waves/wave_f3a_usaaao_nao_2020_2026.py).

Imports exclusively from scripts/figures/ggb_engine.py (`theme="ggb_match"`) so
every USAAAO NAO diagram maintains 1:1 visual parity with Waves F1, F2A, F2B,
and F2C while preserving all 47 official Bucket A exam JPEGs untouched.

Outputs 67 deterministic SVGs (16 _desc.svg + 51 _sol.svg) across 51 problems
in js/data/usaaao_nao_2020.js through usaaao_nao_2026.js into
assets/img/figures/usaaao_nao/.
"""

from __future__ import annotations

import math
import sys
from pathlib import Path

import numpy as np
from scipy.optimize import brentq
from scipy.special import j1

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
    eq_size: float = 12.2,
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
    c.label(x + 15.0, y + 28.0, title, color="black", size=13.8, bold=True, halo=False)
    yy = y + 56.0
    for lbl, eq in rows:
        c.label(x + 15.0, yy, lbl, color="muted", size=11.4, math=("\\" in lbl or "_" in lbl or "^" in lbl), halo=False)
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
    for _ in range(12):
        E = E - (E - e * np.sin(E) - M_arr) / (1.0 - e * np.cos(E))
    return E


# ===========================================================================
# 2020 NAO — P1: Mars Quadrature Dates in 2020 (T1, B, desc + sol)
# ===========================================================================

def nao2020_p1_desc() -> GGBCanvas:
    c = GGBCanvas(width=900, height=455, theme="ggb_match", title="USAAAO NAO 2020 P1 — Circular Coplanar Earth–Mars Orbital Setup")
    cx, cy = 285.0, 230.0
    r_e = 112.0
    r_m = 112.0 * 1.52  # exact 1.52:1 scale!

    c.circle(cx, cy, r_m, stroke="crimson", width=2.2, dash="5,4")
    c.circle(cx, cy, r_e, stroke="blue", width=2.2)
    c.body(cx, cy, 13.0, kind="sun", label="Sun", label_offset=(-24, 14))

    # Neutral generic positions (NOT right-angle quadrature so we don't spoil!)
    ang_e = math.radians(18.0)
    ang_m = math.radians(82.0)
    p_e = (cx + r_e * math.cos(ang_e), cy - r_e * math.sin(ang_e))
    p_m = (cx + r_m * math.cos(ang_m), cy - r_m * math.sin(ang_m))
    c.dashed((cx, cy), p_e, color="blue", width=1.6, dash="4,4")
    c.dashed((cx, cy), p_m, color="crimson", width=1.6, dash="4,4")
    c.segment(p_e, p_m, color="teal", width=2.0)
    c.angle_arc(p_e, (cx, cy), p_m, r=32.0, label="\\psi", color="teal", fill_opacity=0.20)
    c.point(p_e[0], p_e[1], label="Earth (1.00 AU)", color="blue", r=5.4, offset=(12, 16), avoid_collisions=False, label_size=11.6)
    c.point(p_m[0], p_m[1], label="Mars (1.52 AU)", color="crimson", r=5.2, offset=(12, -10), avoid_collisions=False, label_size=11.6)
    # Prograde CCW orbit direction arrows
    c.arc(cx, cy, r_e, 200, 232, stroke="blue", width=2.0, arrow_end=True, small_arrow=True)
    c.arc(cx, cy, r_m, 200, 224, stroke="crimson", width=2.0, arrow_end=True, small_arrow=True)

    info_card(c, 578.0, 78.0, 294.0, "Mars Ephemeris Setup", [
        ("Earth sidereal orbit:", "P_\\oplus = 365.26 d,   r_\\oplus = 1.00 AU"),
        ("Mars sidereal orbit:", "P_M = 687 d,   r_M = 1.52 AU"),
        ("Reference opposition:", "\\text{July 27, 2018}"),
        ("Circular coplanar model:", "\\text{Find all 2020 quadratures}"),
    ], row_h=56.0, eq_size=12.0)
    return c


def nao2020_p1_sol() -> GGBCanvas:
    c = GGBCanvas(width=960, height=470, theme="ggb_match", title="USAAAO NAO 2020 P1 Solution — Exact Mars Quadrature Right-Triangle Geometry")
    cx, cy = 265.0, 238.0
    r_e = 110.0
    r_m = 110.0 * 1.52  # 167.2 px
    th = math.acos(1.0 / 1.52)  # 48.86 deg exact!

    c.label(cx, 32.0, "Exact Quadrature Geometry (cos\\theta = r_\\oplus / r_M = 1/1.52)", color="black", size=13.4, bold=True, math=True, anchor="middle", halo=False)
    c.circle(cx, cy, r_m, stroke="crimson", width=2.1, dash="5,4")
    c.circle(cx, cy, r_e, stroke="blue", width=2.1)

    # Fix Earth at +x (right, 0 deg) in co-rotating frame so Opposition is at +x, West Quad at +th, East Quad at -th!
    p_e = (cx + r_e, cy)
    p_opp = (cx + r_m, cy)
    p_wq = (cx + r_m * math.cos(th), cy - r_m * math.sin(th))
    p_eq = (cx + r_m * math.cos(-th), cy - r_m * math.sin(-th))

    c.segment((cx, cy), p_opp, color="muted", width=1.5, dash="4,4")
    c.segment((cx, cy), p_e, color="blue", width=2.2)
    c.segment((cx, cy), p_wq, color="crimson", width=2.1)
    c.segment((cx, cy), p_eq, color="teal", width=1.9, dash="5,4")
    c.segment(p_e, p_wq, color="crimson", width=2.2)
    c.segment(p_e, p_eq, color="teal", width=1.9, dash="5,4")

    c.right_angle(p_e, (cx, cy), p_wq, size=12.0)
    c.angle_arc((cx, cy), p_e, p_wq, r=46.0, label="\\theta=48.9°", color="crimson", fill_opacity=0.18, label_radius_factor=1.68, label_size=11.0)
    c.angle_arc((cx, cy), p_eq, p_e, r=40.0, label="-\\theta", color="teal", fill_opacity=0.15, label_radius_factor=1.55, label_size=11.0)

    c.body(cx, cy, 12.0, kind="sun", label="Sun", label_offset=(-24, 6))
    c.point(p_e[0], p_e[1], label="Earth", color="blue", r=5.0, offset=(-14, 22), avoid_collisions=False, label_size=11.6)
    c.point(p_opp[0], p_opp[1], label="Opp. (Sep 14)", color="ink", r=4.6, offset=(10, -4), avoid_collisions=False, label_size=10.8)
    c.point(p_wq[0], p_wq[1], label="West Quad (Jun 2)", color="crimson", r=5.0, offset=(10, -14), avoid_collisions=False, label_size=11.0)
    c.point(p_eq[0], p_eq[1], label="East Quad (Dec 29)", color="teal", r=4.8, offset=(10, 18), avoid_collisions=False, label_size=11.0)

    info_card(c, 558.0, 58.0, 368.0, "2020 Quadrature Solution", [
        ("Synodic period P_{syn}:", "(1/365.26 - 1/687)^{-1} = 779.9 d"),
        ("2020 Opposition (+780 d):", "\\text{July 27, 2018 } + 780\\text{ d} \\to \\text{Sep 14–15, 2020}"),
        ("Quadrature angle \\theta:", "arccos(1.00 / 1.52) = 48.86°"),
        ("Offset \\Delta t = P_{syn}(\\theta/360°):", "\\Delta t = 105.9 d  \\implies  \\text{Jun 2 & Dec 29, 2020}"),
        ("Main error source:", "e_M = 0.093  (\\text{actual W. Quad: Jun 6–7})"),
    ], row_h=60.0, eq_size=11.6)
    return c


# ===========================================================================
# 2020 NAO — P2: Betelgeuse Isothermal Radial Pulsation & Spin-Up (T7, C)
# ===========================================================================

def nao2020_p2_sol() -> GGBCanvas:
    c = GGBCanvas(width=960, height=470, theme="ggb_match", title="USAAAO NAO 2020 P2 Solution — Betelgeuse Isothermal Contraction & Angular-Momentum Spin-Up")

    # Panel A: Exact isothermal magnitude dimming Delta m = -5 log10(R/R_i) vs radius R (R_sun)
    p1 = Plot2D(
        c, rect=(74, 56, 384, 345),
        xlim=(420.0, 960.0), ylim=(1.8, -0.3),  # Inverted mag dimming: fainter downward!
        xlabel="Stellar Radius  R  (R_\\odot)",
        ylabel="Isothermal Dimming  \\Delta m  (mag, fainter down)",
        title="Isothermal Scaling: L \\propto R^2 \\implies \\Delta m = -5 log(R/R_i)",
        xticks=[450, 550, 650, 750, 887], yticks=[1.5, 1.0, 0.5, 0.0],
        x_math=True, y_math=True,
    )
    rs = np.linspace(440.0, 940.0, 90)
    dm = -5.0 * np.log10(rs / 887.0)
    p1.hline(0.0, color="muted", dash="4,4", width=1.2)
    p1.curve(rs, dm, color="crimson", width=2.6)
    p1.marker(887.0, 0.0, label="Initial: 887 R_\\odot", color="blue", r=4.8, offset=(-14, 18), math_label=True, label_size=10.6)
    p1.marker(547.0, 1.05, label="Dimmed: 547 R_\\odot (+1.05)", color="crimson", r=5.0, offset=(12, -16), math_label=True, label_size=10.5)
    c.label(p1.tx(740.0), p1.ty(1.45), "L_f / L_i = 10^{-0.42} = 0.3802", color="teal", size=11.0, math=True, anchor="middle")

    # Panel B: Exact angular momentum conservation omega(R) = omega_i * (R_i / R)^2
    p2 = Plot2D(
        c, rect=(548, 56, 376, 345),
        xlim=(420.0, 960.0), ylim=(0.0, 3.6),
        xlabel="Stellar Radius  R  (R_\\odot)",
        ylabel="Angular Velocity  \\omega  (10^{-8} rad/s)",
        title="Spin-Up by I\\omega = const: \\omega(R) \\propto R^{-2}",
        xticks=[450, 550, 650, 750, 887], yticks=[0.0, 1.0, 2.0, 3.0],
        x_math=True, y_math=True,
    )
    om_i = 5000.0 / (887.0 * 6.957e8)  # 8.102e-9 rad/s
    oms = (om_i * (887.0 / rs) ** 2) * 1e8  # in 10^-8 rad/s
    p2.curve(rs, oms, color="blue", width=2.6)
    p2.marker(887.0, om_i * 1e8, label="\\omega_i = 0.81\\times 10^{-8}", color="teal", r=4.6, offset=(-14, -18), math_label=True, label_size=10.5)
    p2.marker(547.0, (om_i / 0.3802) * 1e8, label="\\omega_f = 2.13\\times 10^{-8} rad/s", color="crimson", r=5.0, offset=(12, -16), math_label=True, label_size=10.5)
    c.label(p2.tx(720.0), p2.ty(2.85), "I_i = 3.34\\times 10^{54} \\to I_f = 1.27\\times 10^{54}", color="ink", size=10.2, math=True, anchor="middle")
    c.label(p2.tx(720.0), p2.ty(2.50), "\\omega_f / \\omega_i = (R_i/R_f)^2 = 2.63\\times", color="purple", size=10.6, math=True, anchor="middle")
    return c


# ===========================================================================
# 2020 NAO — P3: Lyman-Break Galaxy Selection in V Band (T12, C)
# ===========================================================================

def nao2020_p3_sol() -> GGBCanvas:
    c = GGBCanvas(width=960, height=470, theme="ggb_match", title="USAAAO NAO 2020 P3 Solution — Lyman-Limit Dropout Sliding Across Johnson V Band")

    # Panel A: Observed wavelength vs redshift showing V-band window [501.5, 600.5] nm and Lyman break spectra
    p1 = Plot2D(
        c, rect=(74, 56, 480, 345),
        xlim=(350.0, 800.0), ylim=(0.0, 1.30),
        xlabel="Observed Wavelength  \\lambda_{obs}  (nm)",
        ylabel="Normalized Transmission / Flux",
        title="Lyman Break (91.2 nm) Sweeping Across V Filter (551 \\pm 49.5 nm)",
        xticks=[400, 500, 551, 600, 700, 800], yticks=[0.0, 0.25, 0.50, 0.75, 1.0],
        x_math=True, y_math=True,
    )
    # Shaded V-band filter box [501.5, 600.5]
    p1.fill_between([501.5, 600.5], [1.0, 1.0], 0.0, fill="teal", fill_opacity=0.18)
    p1.curve([501.5, 501.5, 600.5, 600.5], [0.0, 1.0, 1.0, 0.0], color="teal", width=2.2)

    # Redshifted Lyman-break galaxy continuum spectra at z = 4.50 (cut at 501.5 nm) and z = 5.58 (cut at 600.5 nm)
    lams = np.linspace(360.0, 790.0, 180)
    f_z45 = np.where(lams >= 501.5, 0.85 * ((lams / 501.5) ** (-1.1)), 0.02)
    f_z56 = np.where(lams >= 600.5, 0.78 * ((lams / 600.5) ** (-1.1)), 0.02)
    p1.curve(lams, f_z45, color="blue", width=2.4)
    p1.curve(lams, f_z56, color="crimson", width=2.4, dash="6,4")
    p1.marker(501.5, 0.85, label="z_{min} = 4.50", color="blue", r=4.6, offset=(-14, -14), math_label=True, label_size=10.6)
    p1.marker(600.5, 0.78, label="z_{max} = 5.58", color="crimson", r=4.6, offset=(12, -16), math_label=True, label_size=10.6)
    c.label(p1.tx(551.0), p1.ty(1.14), "V-band passband", color="teal", size=11.0, bold=True, anchor="middle")
    c.label(p1.tx(425.0), p1.ty(0.28), "HI absorbed", color="muted", size=10.5, anchor="middle")
    c.label(p1.tx(425.0), p1.ty(0.18), "(\\lambda_{rest} < 91.2 nm)", color="muted", size=10.2, math=True, anchor="middle")

    info_card(c, 588.0, 58.0, 336.0, "Lyman-Break Dropout Budget", [
        ("Lyman limit (13.6 eV):", "\\lambda_L = hc / E = 91.16 nm"),
        ("V-band edges (551 \\pm 49.5):", "\\lambda \\in [501.5, 600.5] nm"),
        ("Dropout redshift range:", "z = \\lambda/\\lambda_L - 1 \\in [4.50, 5.58]"),
        ("Relativistic Doppler v_{rel}:", "0.936c – 0.955c  (281k – 286k km/s)"),
        ("Hubble distance (H_0=70):", "d = v_{rel}/H_0 \\in [4010, 4090] Mpc"),
    ], row_h=58.0, eq_size=11.6)
    return c


# ===========================================================================
# 2020 NAO — P4: TRAPPIST-1d Radial Velocity Semi-Amplitude (T9, C)
# ===========================================================================

def nao2020_p4_sol() -> GGBCanvas:
    c = GGBCanvas(width=960, height=470, theme="ggb_match", title="USAAAO NAO 2020 P4 Solution — TRAPPIST-1d Barycentric Reflex Orbit & RV Curve")

    # Panel A: Reflex orbit schematic (exaggerated stellar wobble clearly labeled)
    cx, cy = 228.0, 232.0
    c.label(cx, 36.0, "Barycentric Circular Reflex (M_\\star K = M_p v_p)", color="black", size=13.0, bold=True, math=True, anchor="middle", halo=False)
    c.circle(cx, cy, 138.0, stroke="blue", width=2.1, dash="5,4")
    c.circle(cx, cy, 34.0, stroke="crimson", width=2.0)
    c.point(cx, cy, label="CoM", color="black", r=3.8, offset=(-12, 16), avoid_collisions=False, label_size=11.0)
    ang = math.radians(38.0)
    p_p = (cx + 138.0 * math.cos(ang), cy - 138.0 * math.sin(ang))
    p_s = (cx - 34.0 * math.cos(ang), cy + 34.0 * math.sin(ang))
    c.dashed(p_s, p_p, color="muted", width=1.4, dash="4,4")
    c.body(p_s[0], p_s[1], 11.0, kind="sun", label="TRAPPIST-1", label_offset=(-24, 24), center_dot=False)
    c.point(p_p[0], p_p[1], label="TRAPPIST-1d", color="blue", r=5.2, offset=(10, -14), avoid_collisions=False, label_size=11.4)
    # Velocity arrows perpendicular to radius vector
    u_t = (-math.sin(ang), -math.cos(ang))
    c.vector(p_p, (p_p[0] + 62.0 * u_t[0], p_p[1] + 62.0 * u_t[1]), color="blue", width=2.2, label="v_p=59.9 km/s", label_pos=0.75, label_offset=(-18, -14), label_size=10.8)
    c.vector(p_s, (p_s[0] - 42.0 * u_t[0], p_s[1] - 42.0 * u_t[1]), color="crimson", width=2.2, label="K=0.60 m/s", label_pos=0.80, label_offset=(14, 14), label_size=10.8)
    c.label(cx, 412.0, "a = 0.022 AU  |  M_\\star = 0.089 M_\\odot  |  T = 4.00 d", color="ink", size=11.4, math=True, anchor="middle")

    # Panel B: Exact sinusoidal stellar RV curve (Version 1: 0.297 M_earth -> 0.598 m/s vs Version 2: 0.420 M_earth -> 0.846 m/s)
    p2 = Plot2D(
        c, rect=(526, 56, 398, 345),
        xlim=(0.0, 4.0), ylim=(-1.10, 1.15),
        xlabel="Orbital Time  t  (days,  T = 4.00 d)",
        ylabel="Stellar Radial Velocity  v_r(t)  (m/s)",
        title="TRAPPIST-1 Reflex RV Curve (sin i \\approx 1)",
        xticks=[0, 1, 2, 3, 4], yticks=[-1.0, -0.5, 0.0, 0.5, 1.0],
        x_math=True, y_math=True,
    )
    ts = np.linspace(0.0, 4.0, 100)
    vr1 = 0.598 * np.sin(2.0 * math.pi * ts / 4.0)
    vr2 = 0.846 * np.sin(2.0 * math.pi * ts / 4.0)
    p2.hline(0.0, color="muted", dash="4,4", width=1.2)
    p2.curve(ts, vr2, color="teal", width=2.0, dash="6,4")
    p2.curve(ts, vr1, color="crimson", width=2.6)
    p2.marker(1.0, 0.598, label="K = 0.60 m/s (0.297 M_\\oplus)", color="crimson", r=4.8, offset=(12, 16), math_label=True, label_size=10.4)
    p2.marker(1.0, 0.846, label="V2: 0.85 m/s (0.420 M_\\oplus)", color="teal", r=4.4, offset=(12, -16), math_label=True, label_size=10.2)
    c.legend(540, 326, [("M_p = 0.297 M_\\oplus (0.60 m/s)", "crimson", None), ("V2: 0.420 M_\\oplus (0.85 m/s)", "teal", "6,4")], width=212, font_size=10.4)
    return c


# ===========================================================================
# 2020 NAO — P5: Central Pressure & Metallic H in HD 209458b (T9, C)
# ===========================================================================

def nao2020_p5_sol() -> GGBCanvas:
    c = GGBCanvas(width=960, height=470, theme="ggb_match", title="USAAAO NAO 2020 P5 Solution — Uniform-Density Hydrostatic Pressure Profile of HD 209458b")

    # Exact constant-density hydrostatic solution: P(r) = P_c (1 - (r/R)^2)
    # HD 209458b: M = 0.69 M_J, R = 1.38 R_J -> P_c = 1.58 Mbar
    # Jupiter reference (uniform-density lower bound): M = 1 M_J, R = 1 R_J -> P_c = 1.58 * (1/0.69)^2 * (1.38)^4 = 12.0 Mbar
    p1 = Plot2D(
        c, rect=(74, 56, 480, 345),
        xlim=(0.0, 1.0), ylim=(0.0, 3.6),
        xlabel="Normalized Interior Radius  r / R",
        ylabel="Interior Pressure  P(r)  (Mbar)",
        title="Hydrostatic Profile: P(r) = P_c [1 - (r/R)^2]",
        xticks=[0.0, 0.2, 0.4, 0.6, 0.8, 1.0], yticks=[0.0, 0.5, 1.0, 1.5, 2.0, 2.5, 3.0, 3.5],
        x_math=True, y_math=True,
    )
    xs = np.linspace(0.0, 1.0, 96)
    p_hd = 1.58 * (1.0 - xs ** 2)
    p_est = 3.15 * (1.0 - xs ** 2)
    r_met = math.sqrt(1.0 - 1.0 / 1.58)  # 0.606 R!

    p1.fill_between(xs[xs <= r_met], p_hd[xs <= r_met], 1.0, fill="blue", fill_opacity=0.16)
    p1.hline(1.0, color="crimson", dash="6,4", width=1.8, label="Metallic H threshold (1.0 Mbar)", label_x_frac=0.97, dy=-8)
    p1.curve(xs, p_est, color="muted", width=1.8, dash="5,4")
    p1.curve(xs, p_hd, color="blue", width=2.7)
    p1.vline(r_met, color="teal", dash="4,4", width=1.4)
    p1.marker(0.0, 1.58, label="P_c = 1.58 Mbar (exact \\rho=const)", color="blue", r=4.8, offset=(12, -16), math_label=True, label_size=10.5)
    p1.marker(0.0, 3.15, label="\\rho g R est.: 3.15 Mbar", color="muted", r=4.2, offset=(12, -8), math_label=True, label_size=10.4)
    p1.marker(r_met, 1.0, label="r/R = 0.61", color="teal", r=4.6, offset=(12, 18), math_label=True, label_size=10.6)
    c.label(p1.tx(0.28), p1.ty(1.18), "Metallic H core", color="blue", size=10.8, bold=True, anchor="middle")

    info_card(c, 588.0, 58.0, 336.0, "HD 209458b Interior Verdict", [
        ("Planetary mass & radius:", "M = 0.69 M_J,   R = 1.38 R_J"),
        ("Uniform-density integral:", "P_c = 3 G M^2 / (8\\pi R^4) = 1.58 Mbar"),
        ("Order-of-mag (\\rho g R):", "P_c \\sim 3GM^2/(4\\pi R^4) = 3.15 Mbar"),
        ("Central condensation:", "P_{c,true} > P_{c,unif} = 1.58 Mbar > 1 Mbar"),
        ("Metallic hydrogen present?:", "\\text{YES (core exceeds 1 Mbar)}"),
    ], row_h=58.0, eq_size=11.6)
    return c


# ===========================================================================
# 2020 NAO — P6: Telescope Optics & Binary Resolvability (T3, C, desc + sol)
# ===========================================================================

def nao2020_p6_desc() -> GGBCanvas:
    c = GGBCanvas(width=900, height=445, theme="ggb_match", title="USAAAO NAO 2020 P6 — f/5 Telescope Optical Setup Observing Edge-On Binary")
    y0 = 224.0
    x_obj, x_foc, x_eye = 148.0, 392.0, 466.0
    h_obj = 74.0
    h_eye = h_obj * (x_eye - x_foc) / (x_foc - x_obj)

    c.dashed((64.0, y0), (542.0, y0), color="muted", width=1.4, dash="5,4", layer="back")
    c.segment((x_obj, y0 - 88.0), (x_obj, y0 + 88.0), color="blue", width=3.2)
    c.segment((x_eye, y0 - 42.0), (x_eye, y0 + 42.0), color="teal", width=2.8)
    for sgn in (-1.0, 1.0):
        c.segment((64.0, y0 + sgn * h_obj), (x_obj, y0 + sgn * h_obj), color="crimson", width=1.9)
        c.segment((x_obj, y0 + sgn * h_obj), (x_eye, y0 - sgn * h_eye), color="crimson", width=1.9)
        c.segment((x_eye, y0 - sgn * h_eye), (534.0, y0 - sgn * h_eye), color="crimson", width=1.9)
    c.point(x_foc, y0, label="F", color="black", r=4.0, offset=(0, 18), avoid_collisions=False)
    c.label(x_obj, y0 - 98.0, "Objective D = 130 mm (f/5)", color="blue", size=11.6, anchor="middle")
    c.label(x_eye, y0 - 54.0, "Eyepiece f_e = 25 mm", color="teal", size=11.4, math=True, anchor="middle")
    c.vector((x_obj, 336.0), (x_foc, 336.0), color="ink", width=1.6, double_arrow=True)
    c.label(0.5 * (x_obj + x_foc), 358.0, "f_{obj} = 5 D", color="ink", size=12.0, math=True, anchor="middle")
    c.label(92.0, y0 - 118.0, "Binary light (\\lambda=550 nm)", color="crimson", size=11.4, math=True, anchor="start")

    info_card(c, 580.0, 68.0, 294.0, "Telescope & Binary Specs", [
        ("Telescope aperture:", "D = 130 mm,   f/5.0"),
        ("Eyepiece:", "f_e = 25 mm,   AFOV = 45°"),
        ("Binary masses & period:", "18.9 & 16.2 M_\\odot,   P = 108 d"),
        ("Distance & magnitudes:", "d = 2.29 kpc,   V = 9.14, 9.60"),
    ], row_h=56.0, eq_size=12.0)
    return c


def nao2020_p6_sol() -> GGBCanvas:
    c = GGBCanvas(width=960, height=470, theme="ggb_match", title="USAAAO NAO 2020 P6 Solution — Diffraction Resolution vs. Unresolved Binary Scale")

    # Panel A: Exact Airy PSF of 130 mm telescope (theta_R = 1.06") vs binary separation (0.000635" = 0.635 mas!)
    p1 = Plot2D(
        c, rect=(74, 56, 480, 345),
        xlim=(-2.2, 2.2), ylim=(0.0, 1.25),
        xlabel="Sky Angle  \\theta  (arcsec,  \\theta_R = 1.06'')",
        ylabel="Normalized Airy PSF Intensity  I(\\theta)",
        title="130 mm Airy Disk (1.06'') vs. Binary Sep (0.635 mas)",
        xticks=[-2, -1, 0, 1, 2], yticks=[0.0, 0.25, 0.50, 0.75, 1.0],
        x_math=True, y_math=True,
    )
    ang = np.linspace(-2.2, 2.2, 160)
    u = math.pi * 0.130 * np.radians(ang / 3600.0) / 550e-9
    airy = np.ones_like(u)
    nz = np.abs(u) > 1e-8
    airy[nz] = (2.0 * j1(u[nz]) / u[nz]) ** 2
    p1.fill_between(ang, airy, 0.0, fill="blue", fill_opacity=0.14)
    p1.curve(ang, airy, color="blue", width=2.5)
    p1.vline(1.064, color="crimson", dash="5,4", width=1.6)
    p1.marker(1.064, 0.0, label="First Airy null: 1.06''", color="crimson", r=4.6, offset=(10, -24), label_size=10.6)
    p1.marker(0.0, 1.0, label="Both stars blended (\\alpha=0.00064'')", color="teal", r=5.0, offset=(14, 14), math_label=True, label_size=10.4)
    c.label(p1.tx(-1.15), p1.ty(0.96), "\\theta / \\alpha \\approx 1675\\times!", color="crimson", size=11.6, bold=True, math=True, anchor="middle")
    c.label(p1.tx(-1.15), p1.ty(0.84), "Completely unresolved", color="crimson", size=10.6, anchor="middle")

    info_card(c, 588.0, 56.0, 336.0, "Optical & Binary Budget", [
        ("Magnification & TFOV:", "M = 650/25 = 26\\times,  FOV = 1.73°"),
        ("Limiting magnitude:", "m_{tel} = 6.0 + 5 log(130/7) = 12.34"),
        ("Rayleigh limit (550 nm):", "\\theta = 1.22\\lambda/D = 5.16\\times 10^{-6} rad (1.06'')"),
        ("Binary orbit & angle:", "a = 1.453 AU  \\implies  \\alpha = 3.08\\times 10^{-9} rad"),
        ("Resolvable? (\\alpha \\ll \\theta):", "\\text{NO (bright enough, but 1675\\times too close)}"),
    ], row_h=58.0, eq_size=11.5)
    return c


# ===========================================================================
# 2020 NAO — P7: Exponential Galaxy Rotation Curve & Dark Matter (T10, C)
# ===========================================================================

def nao2020_p7_sol() -> GGBCanvas:
    c = GGBCanvas(width=960, height=470, theme="ggb_match", title="USAAAO NAO 2020 P7 Solution — Exponential Rotation Curve & Dark Matter Fraction")

    # Panel A: V(r) = 250 * (1 - exp(-r/7.5)) vs solid-body tangent V_0*(r/R)
    p1 = Plot2D(
        c, rect=(74, 56, 384, 345),
        xlim=(0.0, 22.0), ylim=(0.0, 290.0),
        xlabel="Galactocentric Radius  r  (kpc)",
        ylabel="Circular Velocity  V(r)  (km/s)",
        title="Rotation Curve: V(r) = 250 (1 - e^{-r/7.5})",
        xticks=[0, 5, 10, 15, 20], yticks=[0, 50, 100, 150, 200, 250],
        x_math=True, y_math=True,
    )
    rs = np.linspace(0.0, 21.5, 96)
    vs = 250.0 * (1.0 - np.exp(-rs / 7.5))
    r_lin = np.linspace(0.0, 8.2, 30)
    p1.hline(250.0, color="muted", dash="5,4", width=1.4, label="Asymptote V_0 = 250", label_x_frac=0.97, dy=-7, math_label=True)
    p1.curve(r_lin, 250.0 * r_lin / 7.5, color="teal", width=1.8, dash="4,4")
    p1.curve(rs, vs, color="blue", width=2.7)
    p1.marker(10.0, 184.1, label="10 kpc: 184 km/s", color="blue", r=4.6, offset=(10, 18), label_size=10.4)
    p1.marker(14.97, 216.0, label="r_{max}=15.0: 216", color="crimson", r=4.8, offset=(-12, 22), math_label=True, label_size=10.4)
    c.label(p1.tx(5.2), p1.ty(225.0), "\\omega = V_0/R", color="teal", size=10.6, math=True, anchor="middle")

    # Panel B: Enclosed Total Dynamical Mass M_tot(r) = V(r)^2 r / G vs Luminous Mass M_L(r) = 2 pi k r
    p2 = Plot2D(
        c, rect=(548, 56, 376, 345),
        xlim=(0.0, 18.0), ylim=(0.0, 21.0),
        xlabel="Galactocentric Radius  r  (kpc)",
        ylabel="Enclosed Mass  M(<r)  (10^{10} M_\\odot)",
        title="Dynamical Mass vs. Luminous Disk (85% DM)",
        xticks=[0, 5, 10, 15], yticks=[0, 5, 10, 15, 20],
        x_math=True, y_math=True,
    )
    r2 = np.linspace(0.0, 17.5, 96)
    v2 = 250.0 * (1.0 - np.exp(-r2 / 7.5))
    M_tot = ((v2 * 1e3) ** 2 * (r2 * 3.086e19) / 6.674e-11) / 1.989e30 / 1e10  # 10^10 Msun
    M_lum = (2.0 * math.pi * 2.55e8 * np.minimum(r2, 14.97)) / 1e10  # 10^10 Msun
    p2.fill_between(r2[r2 <= 14.97], M_tot[r2 <= 14.97], M_lum[r2 <= 14.97], fill="purple", fill_opacity=0.14)
    p2.curve(r2, M_tot, color="crimson", width=2.6)
    p2.curve(r2, M_lum, color="amber", width=2.4, dash="6,4")
    p2.vline(14.97, color="teal", dash="4,4", width=1.3)
    p2.marker(10.0, 7.88, label="7.88\\times 10^{10}", color="crimson", r=4.4, offset=(-12, -16), math_label=True, label_size=10.4)
    p2.marker(14.97, 16.3, label="M_{tot}=16.3", color="crimson", r=4.8, offset=(-12, -14), math_label=True, label_size=10.4)
    p2.marker(14.97, 2.40, label="M_L=2.40", color="amber", r=4.6, offset=(-12, 18), math_label=True, label_size=10.4)
    c.label(p2.tx(8.5), p2.ty(16.8), "f_{DM} = 85% inside r_{max}", color="purple", size=11.0, bold=True, math=True, anchor="middle")
    return c


# ===========================================================================
# 2020 NAO — P9: Black Hole Effective Potential, ISCO & Star S99 (T8, C)
# ===========================================================================

def nao2020_p9_sol() -> GGBCanvas:
    c = GGBCanvas(width=960, height=470, theme="ggb_match", title="USAAAO NAO 2020 P9 Solution — Schwarzschild Effective Potential, ISCO & Star S99")

    # Dimensionless units: x = r / (GM/c^2) = 2 r / R_s, l_tilde = L / (m G M / c)
    # V_eff / (m c^2) = -1/x + l_tilde^2 / (2 x^2) - l_tilde^2 / x^3
    # ISCO is exact inflection point at l_tilde = sqrt(12) = 3.4641, x = 6 (R_ISCO = 6 GM/c^2 = 3 R_s)!
    p1 = Plot2D(
        c, rect=(74, 56, 480, 345),
        xlim=(2.0, 26.0), ylim=(-0.095, 0.045),
        xlabel="Radius  r / (GM/c^2)   [R_s = 2, R_{ISCO} = 6]",
        ylabel="Effective Potential  V_{eff} / (m c^2)",
        title="Schwarzschild Potential: V_{eff} = -1/x + \\tilde{l}^2/(2x^2) - \\tilde{l}^2/x^3",
        xticks=[2, 6, 10, 14, 18, 22, 26], yticks=[-0.08, -0.04, 0.0, 0.04],
        x_math=True, y_math=True,
    )
    xs = np.linspace(2.2, 25.8, 160)
    def veff(x, lt):
        return -1.0 / x + 0.5 * (lt ** 2) / (x ** 2) - (lt ** 2) / (x ** 3)

    p1.hline(0.0, color="muted", dash="4,4", width=1.2)
    p1.vline(6.0, color="crimson", dash="5,4", width=1.4)
    p1.curve(xs, np.clip(veff(xs, 3.0), -0.095, 0.045), color="muted", width=1.8, dash="4,4")
    p1.curve(xs, np.clip(veff(xs, math.sqrt(12.0)), -0.095, 0.045), color="crimson", width=2.6)
    p1.curve(xs, np.clip(veff(xs, 4.10), -0.095, 0.045), color="blue", width=2.5)

    # Mark ISCO (x=6, V=-1/18 = -0.0556) and stable/unstable circular orbits for l_tilde = 4.10
    lt4 = 4.10
    r_plus = 0.5 * (lt4 ** 2) * (1.0 + math.sqrt(1.0 - 12.0 / (lt4 ** 2)))  # 12.90
    r_minus = 0.5 * (lt4 ** 2) * (1.0 - math.sqrt(1.0 - 12.0 / (lt4 ** 2)))  # 3.91
    p1.marker(6.0, -1.0 / 18.0, label="ISCO (6GM/c^2)", color="crimson", r=5.0, offset=(12, -16), math_label=True, label_size=10.6)
    p1.marker(r_plus, veff(r_plus, lt4), label="Stable r_+", color="blue", r=4.6, offset=(10, 18), math_label=True, label_size=10.4)
    p1.marker(r_minus, veff(r_minus, lt4), label="Unstable r_-", color="teal", r=4.4, offset=(10, -14), math_label=True, label_size=10.4)
    c.legend(338, 72, [("\\tilde{l} = 4.10 (bound)", "blue", None), ("\\tilde{l} = \\sqrt{12} (ISCO)", "crimson", None), ("\\tilde{l} = 3.0 (plunge)", "muted", "4,4")], width=204, font_size=10.3)

    info_card(c, 588.0, 56.0, 336.0, "Sgr A* & Star S99 Results", [
        ("Kepler's Laws in GR:", "\\text{2nd HOLDS (central); 1st & 3rd FAIL}"),
        ("Circular roots r_\\pm:", "(l^2/2GM)[1 \\pm \\sqrt{1 - 12(GM/lc)^2}]"),
        ("Sgr A* ISCO (3.6\\times 10^6 M_\\odot):", "R_{ISCO} = 6GM/c^2 = 0.213 AU"),
        ("S99 periapsis (10 R_{ISCO}):", "v_1 = 0.174 c  (5.23\\times 10^7 m/s)"),
        ("S99 apoapsis (16 AU):", "v_2 = 0.0233 c  (6.97\\times 10^6 m/s)"),
    ], row_h=58.0, eq_size=11.5)
    return c


# ===========================================================================
# 2020 NAO — P10: Ballesteros Temperature & Photometry Table (T4, C)
# ===========================================================================

def nao2020_p10_sol() -> GGBCanvas:
    c = GGBCanvas(width=960, height=470, theme="ggb_match", title="USAAAO NAO 2020 P10 Solution — Ballesteros Temperature Curve & Four-Star H–R Placement")

    # Panel A: Exact Ballesteros T_eff(B-V) curve with all 4 stars (observed -> dereddened!)
    p1 = Plot2D(
        c, rect=(76, 56, 404, 345),
        xlim=(-0.30, 0.90), ylim=(4000.0, 16000.0),
        xlabel="Intrinsic Color Index  (B - V)",
        ylabel="Effective Temperature  T_{eff}  (K)",
        title="Ballesteros Formula: T_{eff}(B-V)",
        xticks=[-0.2, 0.0, 0.2, 0.4, 0.6, 0.8], yticks=[5000, 7500, 10000, 12500, 15000],
        x_math=True, y_math=True,
    )
    bvs = np.linspace(-0.26, 0.85, 96)
    Teff = 4600.0 * (1.0 / (0.92 * bvs + 1.7) + 1.0 / (0.92 * bvs + 0.62))
    p1.curve(bvs, Teff, color="blue", width=2.6)
    stars = [
        ("\\kappa Vel", -0.2025, 13645.0, "crimson", (14, -10)),
        ("\\beta Tau", -0.085, 11327.0, "teal", (14, -10)),
        ("Sirius A", 0.01, 10002.0, "blue", (14, 14)),
        ("Sun", 0.65, 5778.0, "amber", (-14, -16)),
    ]
    for nm, bv, te, col, off in stars:
        p1.marker(bv, te, label=f"{nm} ({int(round(te))} K)", color=col, r=4.8, offset=off, math_label=("\\" in nm), label_size=10.3)

    # Panel B: Standard astrophysical H-R diagram (hotter LEFT, cooler RIGHT!) of the 4 solved stars!
    p2 = Plot2D(
        c, rect=(562, 56, 364, 345),
        xlim=(16000.0, 4800.0), ylim=(0.4, 6000.0),
        xlog=True, ylog=True,
        xlabel="Effective Temperature  T_{eff}  (K, hotter left)",
        ylabel="Bolometric Luminosity  L / L_\\odot",
        title="Solved 4-Star H–R Diagram (R & L)",
        xticks=[15000, 10000, 7000, 5000], yticks=[1, 10, 100, 1000],
        x_math=True, y_math=True,
    )
    hr_stars = [
        ("\\kappa Vel (9.1 R_\\odot)", 13645.0, 2575.0, "crimson", (12, 14)),
        ("\\beta Tau (4.6 R_\\odot)", 11327.0, 312.0, "teal", (12, 14)),
        ("Sirius A (1.7 R_\\odot)", 10002.0, 26.3, "blue", (12, 14)),
        ("Sun (1.0 R_\\odot)", 5778.0, 1.0, "amber", (-12, -16)),
    ]
    # Iso-radius guide lines R = 1 and R = 10 R_sun
    Tg = np.logspace(math.log10(5000.0), math.log10(15500.0), 40)
    for Rv in (1.0, 10.0):
        Li = (Rv ** 2) * ((Tg / 5778.0) ** 4)
        m = (Li >= 0.4) & (Li <= 6000.0)
        p2.curve(Tg[m], Li[m], color="muted", width=1.3, dash="5,4")
    for nm, te, lum, col, off in hr_stars:
        p2.marker(te, lum, label=nm, color=col, r=5.0, offset=off, math_label=True, label_size=10.2)
    return c


# ===========================================================================
# 2020 NAO — P11: M15 Turnoff Age & Salpeter IMF (T7, A -> _sol only)
# ===========================================================================

def nao2020_p11_sol() -> GGBCanvas:
    c = GGBCanvas(width=960, height=470, theme="ggb_match", title="USAAAO NAO 2020 P11 Solution — M15 Cumulative Salpeter IMF & Confusion Limit")

    # Exact cumulative star count N(>M) = A * (M^(-1.35) - 20^(-1.35)) with A = 1.695e4, M_min = 0.10 M_sun
    p1 = Plot2D(
        c, rect=(78, 56, 476, 345),
        xlim=(0.08, 25.0), ylim=(100.0, 1e6),
        xlog=True, ylog=True,
        xlabel="Stellar Mass  M  (M_\\odot)",
        ylabel="Cumulative Stars  N(\\ge M) = A(M^{-1.35} - 20^{-1.35})",
        title="M15 Salpeter IMF (A = 1.69\\times 10^4, N_{min} = 3.8\\times 10^5)",
        xticks=[0.1, 0.3, 1.0, 2.0, 5.0, 20.0], yticks=[1e2, 1e3, 1e4, 1e5, 1e6],
        x_math=True, y_math=True,
    )
    A = 16945.0
    ms = np.logspace(math.log10(0.095), math.log10(19.0), 100)
    N_gt = A * (ms ** (-1.35) - 20.0 ** (-1.35))
    # Shade post-MS narrow mass bin [1.91, 2.02] (515 stars!)
    p1.curve(ms, N_gt, color="blue", width=2.6)
    p1.vline(1.91, color="crimson", dash="4,4", width=1.4)
    p1.vline(0.10, color="teal", dash="4,4", width=1.4)
    p1.marker(1.91, A * (1.91 ** (-1.35) - 20.0 ** (-1.35)), label="MSTO: 1.91 M_\\odot (515 post-MS)", color="crimson", r=4.8, offset=(12, -16), math_label=True, label_size=10.3)
    p1.marker(0.10, 3.8e5, label="M_{min}=0.10 M_\\odot (3.8\\times 10^5)", color="teal", r=5.0, offset=(12, 14), math_label=True, label_size=10.4)
    c.label(p1.tx(0.65), p1.ty(1.2e3), "Post-MS bin: [1.91, 2.02] M_\\odot", color="purple", size=10.6, math=True, anchor="middle")

    info_card(c, 588.0, 56.0, 336.0, "M15 Cluster Solution", [
        ("Turnoff luminosity & age:", "L_t = 7 L_\\odot  \\implies  t = 2.7 Gyr"),
        ("Distance modulus (\\mu=16.57):", "d = 2.06\\times 10^4 pc  (\\approx 20 kpc)"),
        ("Post-MS mass window:", "M \\in [1.91, 2.02] M_\\odot  (N=515)"),
        ("Confusion limit (D=10 cm):", "\\theta = 1.38'' \\implies N_{min} = 3.8\\times 10^5"),
        ("Lowest stellar mass:", "M_{min} = 0.10 M_\\odot"),
    ], row_h=58.0, eq_size=11.6)
    return c


# ===========================================================================
# 2020 NAO — P12: Solar HMI Magnetograms & Sunspot Foreshortening (T5, A)
# ===========================================================================

def nao2020_p12_sol() -> GGBCanvas:
    c = GGBCanvas(width=960, height=470, theme="ggb_match", title="USAAAO NAO 2020 P12 Solution — Solar Disk Foreshortening & Heliographic Sunspot Geometry")

    # Panel A: Exact 3D solar disk orthographic sphere showing Equator, sunspot at (7.89 S, 51.74 E), normal vector & foreshortening angle i = 52.16 deg!
    # az_deg=0, el_deg=0: viewer looks along +x (Disk Ctr dead center!), screen-right=+y (Solar West), screen-left=-y (Solar East), up=+z (Solar North)
    sp = Sphere3D(c, cx=260.0, cy=242.0, radius=168.0, az_deg=0.0, el_deg=0.0)
    c.label(260.0, 34.0, "Heliographic Foreshortening (\\phi = -7.89°, \\Delta\\lambda = 51.74° E)", color="black", size=13.0, bold=True, math=True, anchor="middle", halo=False)
    c.circle(260.0, 242.0, 168.0, stroke="amber", fill="gold_fill", width=2.2, fill_opacity=0.22, layer="fills")
    sp.draw_outline(stroke="amber", width=2.2)
    th = np.linspace(0.0, 2.0 * math.pi, 96)
    # Solar equator (z=0) & central meridian (y=0 in x-z plane!)
    sp.draw_curve_3d(np.column_stack([np.cos(th), np.sin(th), np.zeros_like(th)]), color="blue", front_width=1.8, back_width=1.1, back_dash="4,4")
    sp.draw_curve_3d(np.column_stack([np.cos(th), np.zeros_like(th), np.sin(th)]), color="muted", front_width=1.5, back_width=1.0, back_dash="4,4")
    # Cycle 25 high-latitude band (phi = +27.5 deg)
    lat25 = math.radians(27.5)
    sp.draw_curve_3d(np.column_stack([math.cos(lat25) * np.cos(th), math.cos(lat25) * np.sin(th), np.full_like(th, math.sin(lat25))]), color="teal", front_width=1.5, back_width=0.9, back_dash="3,4")
    phi_s = math.radians(-7.89)
    dl_s = math.radians(51.74)
    p_spot = np.array([math.cos(phi_s) * math.cos(dl_s), -math.cos(phi_s) * math.sin(dl_s), math.sin(phi_s)])
    p_center = np.array([1.0, 0.0, 0.0])
    sp.draw_geodesic_arc(p_center, p_spot, color="crimson", front_width=2.5)
    s_xy = sp.project(p_spot)[:2]
    c_xy = sp.project(p_center)[:2]
    c.point(*c_xy, label="Disk Ctr", color="black", r=4.2, offset=(12, -12), avoid_collisions=False, label_size=11.0)
    c.point(*s_xy, label="Sunspot S", color="crimson", r=5.4, offset=(10, 22), avoid_collisions=False, label_size=11.4)
    c.label(0.5 * (c_xy[0] + s_xy[0]) - 2.0, 0.5 * (c_xy[1] + s_xy[1]) - 18.0, "i = 52.16°", color="crimson", size=11.6, bold=True, math=True, anchor="middle")
    c.label(308.0, 154.0, "|\\phi| \\approx 27.5° (C25)", color="teal", size=10.6, math=True, anchor="start")
    c.label(364.0, 232.0, "Equator", color="blue", size=10.8, anchor="start")
    c.label(260.0, 434.0, "cos i = cos(7.89°) cos(51.74°) = 0.6134", color="ink", size=11.6, math=True, anchor="middle")

    info_card(c, 558.0, 56.0, 366.0, "Solar HMI & Sunspot Results", [
        ("HMI equator & latitude:", "\\text{Option III; } |\\phi| \\approx 26°–29° (\\text{Cycle 24}\\to 25)"),
        ("Spherical triangle angles:", "A=61.12°,  B=29.21°,  C=89.67°"),
        ("Projected spot / disk ratio:", "A_{obs}/\\pi R_\\odot^2 = 5.13\\times 10^{-7}  (E=1.51\\times 10^{-4}°)"),
        ("2.6 m telescope (f=13 m, f/5):", "\\alpha = 4.89\\times 10^{-6} > \\theta = 2.58\\times 10^{-7} (\\text{YES})"),
        ("Main-sequence lifetime:", "\\tau_{MS} = 0.10 f M_\\odot c^2 / L_\\odot = 10.2 Gyr"),
    ], row_h=58.0, eq_size=11.4)
    return c


# ===========================================================================
# 2021 NAO — P1: Jupiter Intrinsic Temperature & Internal Heat Flux (T9, B)
# ===========================================================================

def nao2021_p1_sol() -> GGBCanvas:
    c = GGBCanvas(width=960, height=470, theme="ggb_match", title="USAAAO NAO 2021 P1 Solution — Jupiter Radiative Energy Balance & Internal Heat Flux")

    # Panel A: Planetary energy balance diagram showing absorbed solar flux vs emitted thermal flux (T_eff^4 = T_eq^4 + T_int^4)
    cx, cy, R = 248.0, 238.0, 88.0
    c.label(cx, 36.0, "Jupiter Radiative Balance (a = 5.2 AU, A = 0.5)", color="black", size=13.2, bold=True, anchor="middle", halo=False)
    # Incoming parallel sunlight from left
    for dy in (-52.0, 0.0, 52.0):
        c.vector((54.0, cy + dy), (cx - R - 10.0, cy + dy), color="amber", width=2.2)
    c.label(98.0, cy - 72.0, "Absorbed sunlight", color="amber", size=11.4, bold=True, anchor="middle")
    c.label(98.0, cy - 52.0, "(1 - A) F_\\odot \\pi R_J^2", color="amber", size=11.0, math=True, anchor="middle")

    # Jupiter globe with warm core + outgoing isotropic IR emission arrows
    c.circle(cx, cy, R, stroke="ink", fill="plane_fill", width=2.2, fill_opacity=0.25, layer="fills")
    c.circle(cx, cy, 42.0, stroke="crimson", fill="crimson", width=1.6, dash="4,3", fill_opacity=0.20, layer="fills")
    c.label(cx, cy - 6.0, "Internal heat", color="crimson", size=10.6, bold=True, anchor="middle")
    c.label(cx, cy + 12.0, "T_{int} = 121 K", color="crimson", size=11.2, math=True, anchor="middle")
    for ang_d in (-55, -18, 18, 55, 115, 245):
        ar = math.radians(ang_d)
        p1 = (cx + (R + 6.0) * math.cos(ar), cy - (R + 6.0) * math.sin(ar))
        p2 = (cx + (R + 50.0) * math.cos(ar), cy - (R + 50.0) * math.sin(ar))
        c.vector(p1, p2, color="crimson", width=2.0)
    c.label(cx + 152.0, cy - 64.0, "Total IR emission", color="crimson", size=11.4, bold=True, anchor="middle")
    c.label(cx + 152.0, cy - 44.0, "4\\pi R_J^2 \\sigma T_{eff}^4", color="crimson", size=11.0, math=True, anchor="middle")
    c.label(cx, 412.0, "Emitted / Absorbed = (134 / 102.7)^4 = 2.90\\times", color="purple", size=11.6, bold=True, math=True, anchor="middle")

    # Panel B: Visual flux decomposition bar & summary card
    info_card(c, 558.0, 62.0, 366.0, "Jupiter Thermal Budget", [
        ("Equilibrium temp T_{eq}:", "T_\\odot (R_\\odot/a)^{1/2} [(1-A)/4]^{1/4} = 102.7 K"),
        ("Observed effective temp:", "T_{eff} = 134 K  (\\epsilon = 1)"),
        ("Flux decomposition:", "T_{eff}^4 = T_{eq}^4 + T_{int}^4  (3.22 = 1.11 + 2.11)\\times 10^8"),
        ("Solved intrinsic temp:", "T_{int} = (134^4 - 102.7^4)^{1/4} = 120.5 K \\approx 121 K"),
        ("Internal heat fraction:", "F_{int} / F_{tot} = 65.5%  (\\text{Kelvin–Helmholtz})"),
    ], row_h=58.0, eq_size=11.5)
    return c


# ===========================================================================
# 2021 NAO — P2: Solar Convection Zone Adiabatic Bound (T5, B)
# ===========================================================================

def nao2021_p2_sol() -> GGBCanvas:
    c = GGBCanvas(width=960, height=470, theme="ggb_match", title="USAAAO NAO 2021 P2 Solution — Solar Convection Zone Adiabatic Temperature Upper Bound")

    # Exact monatomic ideal-gas adiabat: T(rho) = T_0 * (rho / rho_0)^(2/3), T_0 = 2e6 K, rho_0 = 200 kg/m^3 -> T(1.2) = 6.60e4 K!
    p1 = Plot2D(
        c, rect=(78, 56, 476, 345),
        xlim=(0.5, 400.0), ylim=(2e4, 5e6),
        xlog=True, ylog=True,
        xlabel="Gas Mass Density  \\rho  (kg/m^3)",
        ylabel="Temperature  T(\\rho)  (K)",
        title="Schwarzschild Convective Bound: T(\\rho) \\le T_0 (\\rho/\\rho_0)^{2/3}",
        xticks=[1, 3, 10, 30, 100, 300], yticks=[3e4, 1e5, 3e5, 1e6, 3e6],
        x_math=True, y_math=True,
    )
    rhos = np.logspace(math.log10(0.6), math.log10(350.0), 96)
    T_ad = 2.0e6 * ((rhos / 200.0) ** (2.0 / 3.0))
    # Super-adiabatic (actual convective interior drops steeper going outward -> T <= T_ad for rho < rho_0)
    T_super = 2.0e6 * ((rhos / 200.0) ** 0.78)
    m_in = rhos <= 200.0
    p1.fill_between(rhos[m_in], T_ad[m_in], 2e4, fill="teal", fill_opacity=0.12)
    p1.curve(rhos, T_ad, color="crimson", width=2.7)
    p1.curve(rhos[m_in], np.maximum(T_super[m_in], 2e4), color="blue", width=2.0, dash="6,4")
    p1.marker(200.0, 2.0e6, label="Base: 200 kg/m^3, 2\\times 10^6 K", color="blue", r=4.8, offset=(-14, 18), math_label=True, label_size=10.3)
    p1.marker(1.2, 6.604e4, label="T_{max}(1.2) = 6.6\\times 10^4 K", color="crimson", r=5.0, offset=(12, -18), math_label=True, label_size=10.6)
    c.legend(94, 72, [("Adiabat T \\propto \\rho^{2/3} (upper bound)", "crimson", None), ("Super-adiabatic T_{actual}", "blue", "6,4")], width=238, font_size=10.3)

    info_card(c, 588.0, 62.0, 336.0, "Convective Instability Proof", [
        ("Given adiabat & ideal gas:", "T \\propto p^{0.4}  \\text{ and }  p \\propto \\rho T"),
        ("Eliminating pressure p:", "T \\propto (\\rho T)^{0.4} \\implies T^{0.6} \\propto \\rho^{0.4}"),
        ("Exact density scaling:", "T(\\rho) \\propto \\rho^{2/3}  (\\gamma = 5/3)"),
        ("Convective upper bound:", "T(1.2) \\le 2\\times 10^6 (1.2/200)^{2/3}"),
        ("Final numerical bound:", "T_{max} = 6.60\\times 10^4 K  (66,000 K)"),
    ], row_h=58.0, eq_size=11.6)
    return c


# ===========================================================================
# 2021 NAO — P3: Distance Independence of Galaxy Surface Brightness (T10, B)
# ===========================================================================

def nao2021_p3_sol() -> GGBCanvas:
    c = GGBCanvas(width=960, height=470, theme="ggb_match", title="USAAAO NAO 2021 P3 Solution — Conservation of Surface Brightness in Euclidean Space")

    # Panel A: Exact solid-angle cone proof showing patch at d vs 2d (4x area, 1/4 flux per star -> identical flux in Omega_unit!)
    obs = (82.0, 238.0)
    c.label(292.0, 36.0, "Fixed Solid-Angle Cone \\Omega_{unit} (Non-Expanding Space)", color="black", size=13.2, bold=True, math=True, anchor="middle", halo=False)
    x1, h1 = 262.0, 56.0
    x2, h2 = 442.0, 112.0  # Exact 2:1 distance & 2:1 linear radius -> 4:1 area!

    # Cone shaded fill + boundary rays
    c.polygon([obs, (x2, obs[1] - h2), (x2, obs[1] + h2)], stroke="none", fill="sky", fill_opacity=0.16, layer="fills")
    c.segment(obs, (x2 + 28.0, obs[1] - h2 * 1.078), color="blue", width=2.0)
    c.segment(obs, (x2 + 28.0, obs[1] + h2 * 1.078), color="blue", width=2.0)
    c.dashed(obs, (x2 + 34.0, obs[1]), color="muted", width=1.3, dash="5,4")

    # Patch 1 at d and Patch 2 at 2d (elliptical face-on disks)
    c.ellipse(x1, obs[1], 18.0, h1, stroke="teal", fill="teal", fill_opacity=0.22, width=2.3)
    c.ellipse(x2, obs[1], 36.0, h2, stroke="crimson", fill="crimson", fill_opacity=0.18, width=2.3)
    c.point(obs[0], obs[1], label="Observer", color="black", r=5.0, offset=(0, 22), avoid_collisions=False, label_size=11.6)
    c.angle_arc(obs, (x2, obs[1] + h2), (x2, obs[1] - h2), r=52.0, label="\\Omega_{unit}", color="blue", fill_opacity=0.22, label_radius_factor=1.72, label_size=11.4)

    c.label(x1, obs[1] - h1 - 14.0, "Area A_1 = \\Omega d^2", color="teal", size=11.2, math=True, anchor="middle")
    c.label(x1, obs[1] + h1 + 20.0, "Flux/star \\propto 1/d^2", color="teal", size=10.8, math=True, anchor="middle")
    c.label(x2, obs[1] - h2 - 14.0, "Area A_2 = 4 A_1 (at 2d)", color="crimson", size=11.2, math=True, anchor="middle")
    c.label(x2, obs[1] + h2 + 20.0, "4\\times stars, each 1/4 flux", color="crimson", size=10.8, math=True, anchor="middle")

    c.vector((obs[0], 392.0), (x1, 392.0), color="teal", width=1.7, double_arrow=True)
    c.label(0.5 * (obs[0] + x1), 412.0, "d", color="teal", size=12.4, math=True, anchor="middle")
    c.vector((obs[0], 430.0), (x2, 430.0), color="crimson", width=1.7, double_arrow=True)
    c.label(0.5 * (obs[0] + x2), 448.0, "2 d", color="crimson", size=12.4, math=True, anchor="middle")

    info_card(c, 558.0, 62.0, 366.0, "Distance-Cancellation Proof", [
        ("Surface magnitude def.:", "m_{unit} = m_{tot} + 2.5 log(\\Omega_{tot} / \\Omega_{unit})"),
        ("Euclidean solid angle:", "\\Omega_{tot} = A / d^2 \\implies -5 log d"),
        ("Distance modulus:", "m_{tot} = M_{tot} + 5 log d - 5"),
        ("Exact cancellation:", "+5 log d - 5 log d = 0  (\\text{independent of } d)"),
        ("Physical invariant:", "I = F_{unit}/\\Omega_{unit} = L / (4\\pi A) = const"),
    ], row_h=58.0, eq_size=11.6)
    return c


# ===========================================================================
# 2021 NAO — P4: Orbital Eccentricity from State Vectors (T1, B, desc + sol)
# ===========================================================================

def nao2021_p4_desc() -> GGBCanvas:
    c = GGBCanvas(width=900, height=455, theme="ggb_match", title="USAAAO NAO 2021 P4 — Instantaneous Satellite State Vectors (r, v) in Earth Frame")
    ox, oy = 250.0, 315.0
    sc = 18.0  # px per 1000 km -> r = (7, 9) -> (+126, -162) px!

    # Clean Cartesian coordinate axes (x, y in 10^3 km)
    c.vector((72.0, oy), (495.0, oy), color="muted", width=1.6, label="x (10^3 km)", label_pos=0.95, label_offset=(-18, 20), label_size=11.4)
    c.vector((ox, 412.0), (ox, 54.0), color="muted", width=1.6, label="y (10^3 km)", label_pos=0.95, label_offset=(-14, -6), label_size=11.4)
    c.body(ox, oy, 26.0, kind="earth", label="Earth", label_offset=(-38, 34))

    pr = (ox + 7.0 * sc, oy - 9.0 * sc)  # (376, 153)
    c.vector((ox, oy), pr, color="blue", width=2.4, label="\\vec{r} = (7000, 9000) km", label_pos=0.55, label_offset=(16, 14), label_size=11.6)
    # Velocity vector v = (-2, +5) km/s scaled at 16 px/(km/s) -> (-32, -80) px
    pv = (pr[0] - 2.0 * 16.0, pr[1] - 5.0 * 16.0)
    c.vector(pr, pv, color="crimson", width=2.6, label="\\vec{v} = (-2, +5) km/s", label_pos=0.72, label_offset=(-16, -8), label_size=11.6)
    c.point(pr[0], pr[1], label="Satellite", color="black", r=5.0, offset=(12, 6), avoid_collisions=False, label_size=11.8)

    info_card(c, 578.0, 88.0, 294.0, "Given State Vectors", [
        ("Position vector \\vec{r}:", "7000\\,\\hat{i} + 9000\\,\\hat{j}  (km)"),
        ("Velocity vector \\vec{v}:", "-2\\,\\hat{i} + 5\\,\\hat{j}  (km/s)"),
        ("Central body (Earth):", "\\mu = G M_\\oplus = 3.986\\times 10^{14} m^3/s^2"),
        ("Goal:", "\\text{Compute orbital eccentricity } e"),
    ], row_h=54.0, eq_size=12.0)
    return c


def nao2021_p4_sol() -> GGBCanvas:
    c = GGBCanvas(width=960, height=470, theme="ggb_match", title="USAAAO NAO 2021 P4 Solution — Exact Solved Keplerian Ellipse & LRL Eccentricity Vector")
    # Exact solved elements: mu = 398600 km^3/s^2, r = (7000, 9000), v = (-2, 5)
    # eps = -20.46 km^2/s^2 -> a = -mu/(2 eps) = 9741 km, e_vec = (0.0509, -0.5234), e = 0.526, omega = atan2(-0.5234, 0.0509) = -84.44 deg!
    fx, fy = 265.0, 268.0
    sc = 9.6 / 1000.0  # px per km -> a = 93.5 px, r_p = 44.3 px (below Earth), r_a = 142.7 px (above Earth)
    a_km = 9741.0
    e = 0.5259
    om_deg = math.degrees(math.atan2(-0.5234, 0.0509))  # -84.44 deg (periapsis points almost straight DOWN -y!)

    c.label(265.0, 34.0, "Solved Keplerian Ellipse (a = 9741 km, e = 0.526)", color="black", size=13.4, bold=True, anchor="middle", halo=False)
    orb = Orbit2D(c, fx=fx, fy=fy, a=a_km * sc, e=e, omega_deg=om_deg)
    orb.draw(stroke="blue", width=2.5)
    c.dashed(orb.apoapsis(), orb.periapsis(), color="muted", width=1.4, dash="4,4")
    c.body(fx, fy, 17.0, kind="earth", label="Earth", label_offset=(-32, 6))

    # Instantaneous state (7000, 9000) -> svg (fx + 7000*sc, fy - 9000*sc)
    pr = (fx + 7000.0 * sc, fy - 9000.0 * sc)
    pv = (pr[0] - 2.0 * 10.5, pr[1] - 5.0 * 10.5)
    c.vector((fx, fy), pr, color="teal", width=2.0, label="r = 11,402 km", label_pos=0.55, label_offset=(16, 14), label_size=10.8)
    c.vector(pr, pv, color="crimson", width=2.3, label="\\vec{v}", label_pos=0.80, label_offset=(16, -2), label_size=11.8)
    c.point(pr[0], pr[1], color="black", r=4.6)

    # LRL eccentricity vector pointing from Earth toward periapsis
    pp = orb.periapsis()
    pa = orb.apoapsis()
    c.vector((fx, fy), (fx + 0.0509 * 80.0, fy + 0.5234 * 80.0), color="purple", width=2.5, label="\\vec{e}", label_pos=0.72, label_offset=(16, 4), label_size=12.4)
    c.point(pp[0], pp[1], label="Perigee (4619 km)", color="crimson", r=4.6, offset=(12, 16), avoid_collisions=False, label_size=10.6)
    c.point(pa[0], pa[1], label="Apogee (14,863 km)", color="blue", r=4.6, offset=(-12, -12), anchor="end", avoid_collisions=False, label_size=10.6)

    info_card(c, 558.0, 56.0, 366.0, "Orbital State Inversion", [
        ("Radius & speed:", "r = 11,402 km,   v = \\sqrt{29} = 5.385 km/s"),
        ("Specific energy \\varepsilon:", "v^2/2 - \\mu/r = -2.046\\times 10^7 J/kg"),
        ("Specific ang. momentum h:", "|\\vec{r} \\times \\vec{v}| = 5.30\\times 10^{10} m^2/s"),
        ("LRL eccentricity vector:", "\\vec{e} = (0.0509, -0.5234)"),
        ("Solved eccentricity:", "e = \\sqrt{1 + 2\\varepsilon h^2/\\mu^2} = 0.526"),
    ], row_h=58.0, eq_size=11.6)
    return c


# ===========================================================================
# 2021 NAO — P5: Winter Solstice Sunset Wait Time in Chicago (T1, B)
# ===========================================================================

def nao2021_p5_sol() -> GGBCanvas:
    c = GGBCanvas(width=960, height=470, theme="ggb_match", title="USAAAO NAO 2021 P5 Solution — Chicago Winter Solstice Diurnal Arc & Sunset Hour Angle")
    sp = Sphere3D(c, cx=275.0, cy=255.0, radius=192.0, az_deg=-52.0, el_deg=20.0)
    c.label(275.0, 32.0, "Chicago (\\phi = 41.88° N) — Winter Solstice (\\delta = -23.44°)", color="black", size=13.0, bold=True, math=True, anchor="middle", halo=False)
    sp.draw_outline(stroke="ink", width=1.6)

    th = np.linspace(0.0, 2.0 * math.pi, 100)
    horiz = np.column_stack([np.cos(th), np.sin(th), np.zeros_like(th)])
    c.polygon([sp.project(p)[:2] for p in horiz], stroke="none", fill="plane_fill", fill_opacity=0.28, layer="fills")
    sp.draw_curve_3d(horiz, color="ink", front_width=2.0, back_width=1.4, back_dash="6,5")

    phi = math.radians(41.88)
    dec = math.radians(-23.44)
    p_ncp = np.array([0.0, math.cos(phi), math.sin(phi)])
    e1 = np.array([1.0, 0.0, 0.0])  # East
    e2 = np.cross(p_ncp, e1)        # points toward South meridian at equator

    # Celestial equator & Winter Solstice diurnal circle (delta = -23.44 deg)
    sp.draw_great_circle(p_ncp, color="muted", front_width=1.4, back_width=1.0, back_dash="4,4")
    # Parameterize diurnal path by hour angle H: H=0 at South meridian (+e2), H>0 West (-e1)!
    Hs = np.linspace(-math.pi, math.pi, 120)
    sun_path = math.sin(dec) * p_ncp + math.cos(dec) * (np.outer(np.cos(Hs), e2) - np.outer(np.sin(Hs), e1))
    # Above-horizon daylight arc (z >= 0) in crimson, below-horizon in dashed muted!
    H0 = math.acos(-math.tan(phi) * math.tan(dec))  # 67.12 deg = 4h 28.5m!
    H_day = np.linspace(-H0, H0, 72)
    day_arc = math.sin(dec) * p_ncp + math.cos(dec) * (np.outer(np.cos(H_day), e2) - np.outer(np.sin(H_day), e1))
    sp.draw_curve_3d(sun_path, color="muted", front_width=1.3, back_width=1.0, back_dash="4,4")
    sp.draw_curve_3d(day_arc, color="crimson", front_width=2.8, back_width=2.0, back_dash="5,3")

    # Mark Noon (H=0), 2:30 pm (H = 37.5 deg), and Sunset (H = 67.12 deg)
    def sun_pos(H_rad: float) -> np.ndarray:
        return math.sin(dec) * p_ncp + math.cos(dec) * (math.cos(H_rad) * e2 - math.sin(H_rad) * e1)

    p_noon = sun_pos(0.0)
    p_230 = sun_pos(math.radians(37.5))
    p_set = sun_pos(H0)

    sp.vector_3d([0, 0, 0], [0, 0, 1.0], color="ink", width=1.6, label="Z", label_pos=0.98, label_offset=(-14, -4), math_label=False, label_size=12.0)
    sp.vector_3d([0, 0, 0], p_ncp, color="blue", width=2.0, label="NCP", label_pos=0.98, label_offset=(10, -4), math_label=False, label_size=11.8)
    c.point(*sp.project([0, 1, 0])[:2], label="N", color="black", r=3.4, offset=(10, -6), avoid_collisions=False, label_size=11.8)
    c.point(*sp.project([0, -1, 0])[:2], label="S", color="black", r=3.4, offset=(-12, 14), avoid_collisions=False, label_size=11.8)
    c.point(*sp.project([-1, 0, 0])[:2], label="W", color="black", r=3.4, offset=(-14, 6), avoid_collisions=False, label_size=11.8)

    c.body(*sp.project(p_noon)[:2], 6.5, kind="sun", label="Noon (12:00)", label_offset=(14, -14), center_dot=False)
    c.point(*sp.project(p_230)[:2], label="2:30 pm", color="blue", r=5.0, offset=(-14, -16), anchor="end", avoid_collisions=False, label_size=11.0)
    c.point(*sp.project(p_set)[:2], label="Sunset (4:28.5 pm)", color="crimson", r=5.2, offset=(-12, 20), anchor="end", avoid_collisions=False, label_size=11.0)

    info_card(c, 558.0, 62.0, 366.0, "Chicago Sunset Solution", [
        ("Sunset horizon condition:", "cos H_0 = -tan\\phi tan\\delta"),
        ("Substitute \\phi=41.88°, \\delta=-23.44°:", "cos H_0 = +0.3888 \\implies H_0 = 67.12°"),
        ("Half-daylight duration:", "H_0 / 15°/h = 4^h 28.5^m"),
        ("True Solar Time of sunset:", "12:00 + 4^h 28.5^m = 4:28.5 pm"),
        ("Wait time after 2:30 pm:", "\\Delta t = 1 h 58.5 min  (1^h 58^m)"),
    ], row_h=58.0, eq_size=11.8)
    return c


# ===========================================================================
# 2021 NAO — P6: Relativistic Light Clock Time Dilation (T2, A -> _sol only)
# ===========================================================================

def nao2021_p6_sol() -> GGBCanvas:
    c = GGBCanvas(width=960, height=470, theme="ggb_match", title="USAAAO NAO 2021 P6 Solution — Transverse Light Clock Moving-Frame Geometry & γ(β)")

    # Panel A: Exact moving-frame right triangle (horizontal leg u*dt_S/2, vertical leg d, hypotenuse c*dt_S/2) for beta = 0.65!
    y_bot, y_top = 345.0, 145.0
    d_px = y_bot - y_top  # 200 px
    beta = 0.65
    # tan(alpha) = beta / sqrt(1 - beta^2) -> dx_half = d_px * beta / sqrt(1 - beta^2)
    dx_h = d_px * beta / math.sqrt(1.0 - beta ** 2) * 0.72  # clean visual aspect while showing exact triangle!
    x0 = 96.0
    x1 = x0 + dx_h
    x2 = x0 + 2.0 * dx_h

    c.label(275.0, 36.0, "Earth Frame: Moving Spaceship Light Clock (speed u = \\beta c)", color="black", size=13.2, bold=True, math=True, anchor="middle", halo=False)
    # Mirror rails at t=0, t=dt_S/2, t=dt_S
    for xx, op in [(x0, 0.55), (x1, 1.0), (x2, 0.55)]:
        c.segment((xx - 28.0, y_bot), (xx + 28.0, y_bot), color="ink", width=2.8, opacity=op)
        c.segment((xx - 28.0, y_top), (xx + 28.0, y_top), color="ink", width=2.8, opacity=op)
    c.dashed((x0 - 38.0, y_bot), (x2 + 48.0, y_bot), color="muted", width=1.2, dash="5,4")
    c.dashed((x1, y_bot), (x1, y_top), color="blue", width=1.8, dash="5,4")
    c.right_angle((x1, y_bot), (x0, y_bot), (x1, y_top), size=13.0)

    # Photon diagonal outbound & return rays
    c.vector((x0, y_bot), (x1, y_top), color="crimson", width=2.6, label="c\\Delta t_S / 2", label_pos=0.52, label_offset=(-24, -12), label_size=11.8)
    c.vector((x1, y_top), (x2, y_bot), color="crimson", width=2.6, label="c\\Delta t_S / 2", label_pos=0.48, label_offset=(24, -12), label_size=11.8)
    c.vector((x0, y_bot + 26.0), (x1, y_bot + 26.0), color="teal", width=2.0, double_arrow=True)
    c.label(0.5 * (x0 + x1), y_bot + 46.0, "u \\Delta t_S / 2", color="teal", size=12.0, math=True, anchor="middle")
    c.label(x1 + 12.0, 0.5 * (y_bot + y_top), "d", color="blue", size=13.5, math=True, anchor="start")
    c.vector((x1 - 35.0, y_top - 34.0), (x1 + 45.0, y_top - 34.0), color="blue", width=2.2, label="u", label_pos=0.55, label_offset=(0, -14), label_size=12.5)
    c.point(x0, y_bot, label="Emit", color="black", r=4.4, offset=(-16, 16), avoid_collisions=False, label_size=11.0)
    c.point(x1, y_top, label="Reflect", color="crimson", r=4.6, offset=(0, -14), avoid_collisions=False, label_size=11.0)
    c.point(x2, y_bot, label="Detect", color="black", r=4.4, offset=(16, 16), avoid_collisions=False, label_size=11.0)

    info_card(c, 558.0, 56.0, 366.0, "Time Dilation Derivation", [
        ("Rest frame proper tick:", "\\Delta t_E = 2 d / c"),
        ("Diagonal photon path d_\\gamma:", "2\\sqrt{d^2 + (u\\Delta t_S / 2)^2} = c\\Delta t_S"),
        ("Solving for \\Delta t_S:", "\\Delta t_S = (2d/c) / \\sqrt{1 - \\beta^2} = \\gamma \\Delta t_E"),
        ("Lorentz factor range:", "\\gamma = (1-\\beta^2)^{-1/2} \\ge 1  (0 \\le \\beta < 1)"),
        ("Symmetric reciprocity:", "\\Delta t_E' = \\gamma \\Delta t_S'  (\\text{both see other slow})"),
    ], row_h=58.0, eq_size=11.6)
    return c


# ===========================================================================
# 2021 NAO — P7: Hohmann vs. Bi-Elliptic Transfer to Jupiter (T1, A -> _sol)
# ===========================================================================

def nao2021_p7_sol() -> GGBCanvas:
    c = GGBCanvas(width=960, height=470, theme="ggb_match", title="USAAAO NAO 2021 P7 Solution — Exact Hohmann vs. Bi-Elliptic Δv/v_1 Crossover Curve")

    # Exact dimensionless Delta v / v_1 vs radius ratio R = r_2 / r_1 (for Hohmann, bi-elliptic X/r_1=12, and bi-parabolic X->inf)
    p1 = Plot2D(
        c, rect=(74, 56, 480, 345),
        xlim=(1.0, 22.0), ylim=(0.0, 0.65),
        xlabel="Target-to-Initial Radius Ratio  R = r_2 / r_1",
        ylabel="Total Burn Cost  \\Delta v / v_1",
        title="Hohmann vs. Bi-Elliptic Efficiency (Jupiter at R = 5)",
        xticks=[1, 5, 10, 12, 15, 20], yticks=[0.0, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6],
        x_math=True, y_math=True,
    )
    Rs = np.linspace(1.05, 21.5, 120)
    dv_hoh = (np.sqrt(2.0 * Rs / (1.0 + Rs)) - 1.0) + np.sqrt(1.0 / Rs) * (1.0 - np.sqrt(2.0 / (1.0 + Rs)))
    dv_bip = (math.sqrt(2.0) - 1.0) * (1.0 + np.sqrt(1.0 / Rs))
    # Bi-elliptic with X = 12 r_1 (valid for R <= 12)
    Rs12 = np.linspace(1.05, 12.0, 80)
    a1 = 0.5 * (1.0 + 12.0)
    a2 = 0.5 * (Rs12 + 12.0)
    dv_bi12 = (np.sqrt(2.0 - 1.0 / a1) - 1.0) + (np.sqrt(2.0 / 12.0 - 1.0 / a2) - np.sqrt(2.0 / 12.0 - 1.0 / a1)) + np.abs(np.sqrt(2.0 / Rs12 - 1.0 / a2) - np.sqrt(1.0 / Rs12))

    p1.vline(11.94, color="purple", dash="4,4", width=1.4)
    p1.curve(Rs, dv_hoh, color="blue", width=2.7)
    p1.curve(Rs, dv_bip, color="teal", width=2.1, dash="6,4")
    p1.curve(Rs12, dv_bi12, color="crimson", width=2.3, dash="4,3")

    p1.marker(5.0, 0.4800, label="Jupiter Hohmann: 0.480 v_E", color="blue", r=4.8, offset=(12, 18), math_label=True, label_size=10.3)
    p1.marker(5.0, 0.5511, label="Bi-ell. (X=12): 0.551 v_E", color="crimson", r=4.8, offset=(12, -16), math_label=True, label_size=10.3)
    p1.marker(11.94, float((math.sqrt(2.0) - 1.0) * (1.0 + 1.0 / math.sqrt(11.94))), label="Crossover R=11.94", color="purple", r=4.6, offset=(10, -18), label_size=10.4)
    c.legend(284, 306, [("Hohmann transfer", "blue", None), ("Bi-elliptic (X=12 r_E)", "crimson", "4,3"), ("Bi-parabolic (X\\to\\infty)", "teal", "6,4")], width=242, font_size=10.2)

    info_card(c, 588.0, 56.0, 336.0, "Earth \\to Jupiter Comparison", [
        ("Hohmann transit time:", "T_{Hoh} = (1/2)(3)^{3/2} = 2.60 yr"),
        ("Bi-elliptic time (X=12):", "T_{bi} = 8.29 + 12.39 = 20.68 yr"),
        ("Hohmann total \\Delta v:", "0.4800 v_E = 14.30 km/s  (winner!)"),
        ("Bi-elliptic total \\Delta v:", "0.5511 v_E = 16.41 km/s  (+15% cost)"),
        ("Fuel-freeze wait time:", "\\text{Unlimited (closed ellipse repeats)}"),
    ], row_h=58.0, eq_size=11.6)
    return c


# ===========================================================================
# 2021 NAO — P8: Radial Satellite Ejection from Circular Orbit (T1, C)
# ===========================================================================

def nao2021_p8_desc() -> GGBCanvas:
    c = GGBCanvas(width=900, height=450, theme="ggb_match", title="USAAAO NAO 2021 P8 — Radial Satellite Ejection from Circular Space Station Orbit")
    cx, cy, R0 = 290.0, 228.0, 148.0
    c.circle(cx, cy, R0, stroke="blue", width=2.2, dash="5,4")
    c.body(cx, cy, 34.0, kind="earth", label="Planet (M_0)", label_offset=(0, 52))

    p_st = (cx + R0, cy)
    c.segment((cx, cy), p_st, color="muted", width=1.4, dash="4,4")
    c.label(cx + 0.50 * R0, cy + 18.0, "r", color="ink", size=13.5, math=True, anchor="middle")
    # Tangential orbital velocity u (up) & radial inward launch velocity w (left toward planet)
    c.vector(p_st, (p_st[0], p_st[1] - 88.0), color="blue", width=2.4, label="\\vec{u}", label_pos=0.75, label_offset=(16, 0), label_size=13.0)
    c.vector(p_st, (p_st[0] - 66.0, p_st[1]), color="crimson", width=2.5, label="\\vec{w}", label_pos=0.65, label_offset=(0, -16), label_size=13.0)
    c.right_angle(p_st, (p_st[0] - 40.0, p_st[1]), (p_st[0], p_st[1] - 40.0), size=11.0)
    c.point(p_st[0], p_st[1], label="Station (M) + Sat (m)", color="black", r=5.2, offset=(12, 16), avoid_collisions=False, label_size=11.4)

    info_card(c, 580.0, 78.0, 294.0, "Radial Launch Setup", [
        ("Initial circular speed:", "u = \\sqrt{G M_0 / r}"),
        ("Inward radial launch:", "\\vec{w} \\perp \\vec{u},   w < u"),
        ("Zero torque (\\vec{r} \\times \\vec{w} = 0):", "L = m r u = const"),
        ("Station recoil (M \\ge m):", "\\vec{W} = -(m/M)\\vec{w}  (\\text{outward})"),
    ], row_h=56.0, eq_size=12.0)
    return c


def nao2021_p8_sol() -> GGBCanvas:
    c = GGBCanvas(width=960, height=470, theme="ggb_match", title="USAAAO NAO 2021 P8 Solution — Exact Post-Ejection Ellipse (Semi-Latus Rectum p = r)")

    # Panel A: Exact geometry for illustrative w / u = 0.45 -> e = 0.45, p = r, a = r/(1 - e^2) = 1.254 r, periapsis rotated by 90 deg!
    # Wait: at launch (x = +r, y = 0), r = p / (1 + e cos nu) = p -> cos nu = 0 -> nu = -pi/2 (approaching periapsis since v_r = -w < 0)!
    # Since true anomaly at launch is nu = -90 deg and launch is at angle 0 deg, periapsis is at omega = +90 deg (straight UP)!
    fx, fy = 248.0, 248.0
    r_px = 92.0
    e = 0.45
    a_px = r_px / (1.0 - e ** 2)  # 115.4 px (exact!)
    c.label(248.0, 34.0, "Post-Ejection Ellipse (e = w/u, p = r, \\nu_0 = -90°)", color="black", size=13.0, bold=True, math=True, anchor="middle", halo=False)
    orb = Orbit2D(c, fx=fx, fy=fy, a=a_px, e=e, omega_deg=90.0)
    c.circle(fx, fy, r_px, stroke="blue", width=1.9, dash="5,4")
    orb.draw(stroke="crimson", width=2.5)
    c.dashed(orb.apoapsis(), orb.periapsis(), color="muted", width=1.3, dash="4,4")
    c.body(fx, fy, 16.0, kind="earth", label="M_0", label_offset=(-28, 6))

    p_launch = (fx + r_px, fy)
    c.vector(p_launch, (p_launch[0] - 42.0, p_launch[1] - 74.0), color="crimson", width=2.3, label="\\vec{v}=\\vec{u}+\\vec{w}", label_pos=0.72, label_offset=(16, -6), label_size=11.0)
    c.point(p_launch[0], p_launch[1], label="Launch", color="black", r=4.8, offset=(12, 16), avoid_collisions=False, label_size=11.0)
    pp, pa = orb.periapsis(), orb.apoapsis()
    c.point(pp[0], pp[1], label="r_{min} = r/(1+e)", color="crimson", r=4.6, offset=(-16, -18), anchor="end", math_label=True, avoid_collisions=False, label_size=10.6)
    c.point(pa[0], pa[1], label="r_{max} = r/(1-e)", color="teal", r=4.6, offset=(14, 14), math_label=True, avoid_collisions=False, label_size=10.6)

    # Panel B: Exact orbital parameters vs dimensionless radial impulse w / u
    p2 = Plot2D(
        c, rect=(548, 56, 376, 345),
        xlim=(0.0, 0.95), ylim=(0.0, 4.5),
        xlabel="Dimensionless Radial Impulse  \\epsilon = w / u",
        ylabel="Normalized Orbital Ratios",
        title="Post-Launch Ratios vs. \\epsilon = w / u",
        xticks=[0.0, 0.2, 0.4, 0.6, 0.8], yticks=[0, 1, 2, 3, 4],
        x_math=True, y_math=True,
    )
    es = np.linspace(0.0, 0.85, 96)
    p2.curve(es, 1.0 / (1.0 - es ** 2), color="blue", width=2.5)
    p2.curve(es, 1.0 / (1.0 - es), color="crimson", width=2.3, dash="6,4")
    p2.curve(es, 1.0 / (1.0 + es), color="teal", width=2.2)
    p2.marker(0.45, 1.0 / (1.0 - 0.45 ** 2), color="blue", r=4.2)
    p2.marker(0.45, 1.0 / 0.55, color="crimson", r=4.2)
    p2.marker(0.45, 1.0 / 1.45, color="teal", r=4.2)
    c.legend(562, 72, [("a/r = (1 - \\epsilon^2)^{-1}", "blue", None), ("r_{max}/r = (1 - \\epsilon)^{-1}", "crimson", "6,4"), ("r_{min}/r = (1 + \\epsilon)^{-1}", "teal", None)], width=192, font_size=10.3)
    c.label(p2.tx(0.48), p2.ty(0.28), "v_{max,min} = u \\pm w  |  Station: also ellipse", color="ink", size=10.2, math=True, anchor="middle")
    return c


# ===========================================================================
# 2021 NAO — P9: Big Bang Nucleosynthesis & Deuterium Bottleneck (T12, C)
# ===========================================================================

def nao2021_p9_sol() -> GGBCanvas:
    c = GGBCanvas(width=960, height=470, theme="ggb_match", title="USAAAO NAO 2021 P9 Solution — BBN Neutron-to-Proton Freeze-Out & Deuterium Bottleneck")

    # Exact BBN n/p evolution vs cosmic time t (s) from 0.1 s to 500 s!
    # T(t) = 10^10 K * t^(-1/2) -> k_B T = 0.8617 MeV * t^(-1/2)
    # Equilibrium: exp(-1.3 / (0.8617 t^(-1/2))) until freeze-out at t_f = 1.16 s (n/p = 0.197)
    # Free decay after t_f: n(t) = 0.197 * exp(-(t-1.16)/886), p(t) = 1 + 0.197*(1 - exp(-(t-1.16)/886)) until t_nuc = 200 s (n/p = 0.151)!
    p1 = Plot2D(
        c, rect=(74, 56, 480, 345),
        xlim=(0.1, 600.0), ylim=(0.0, 0.72),
        xlog=True,
        xlabel="Cosmic Time Since Big Bang  t  (s)",
        ylabel="Neutron-to-Proton Ratio  n_n / n_p",
        title="BBN Freeze-Out (1.16 s) \\to Decay \\to Deuterium Bottleneck (200 s)",
        xticks=[0.1, 1.0, 10.0, 100.0], yticks=[0.0, 0.2, 0.4, 0.6],
        x_math=True, y_math=True,
    )
    t_eq = np.logspace(-1.0, math.log10(20.0), 80)
    kT_eq = 0.8617 / np.sqrt(t_eq)
    np_eq = np.exp(-1.30 / kT_eq)

    t_dec = np.logspace(math.log10(1.16), math.log10(200.0), 80)
    n_t = 0.197 * np.exp(-(t_dec - 1.16) / 886.0)
    p_t = 1.0 + (0.197 - n_t)
    np_dec = n_t / p_t

    t_post = np.logspace(math.log10(200.0), math.log10(550.0), 20)
    p1.curve(t_eq, np_eq, color="muted", width=1.8, dash="5,4")
    p1.curve(t_eq[t_eq <= 1.16], np_eq[t_eq <= 1.16], color="blue", width=2.7)
    p1.curve(t_dec, np_dec, color="crimson", width=2.7)
    p1.curve(t_post, np.full_like(t_post, 0.151), color="teal", width=2.6)
    p1.vline(1.16, color="blue", dash="4,4", width=1.3)
    p1.vline(200.0, color="teal", dash="4,4", width=1.4)
    p1.marker(1.16, 0.197, label="Freeze-out: 1.16 s (0.197)", color="blue", r=4.8, offset=(12, -18), label_size=10.3)
    p1.marker(200.0, 0.151, label="t_{nuc}=200 s (0.151 \\to ^4He)", color="teal", r=5.0, offset=(-14, 24), math_label=True, label_size=10.3)
    c.legend(246, 72, [("Weak eq. e^{-\\Delta m c²/kT}", "muted", "5,4"), ("Free n-decay (\\tau=886 s)", "crimson", None), ("Locked in ^4He (Y_p=26.3%)", "teal", None)], width=282, font_size=10.2)

    info_card(c, 588.0, 56.0, 336.0, "Primordial BBN Budget", [
        ("Freeze-out (k_B T=0.8 MeV):", "t = 1.16 s,   (n_n/n_p)_0 = 0.197"),
        ("At BBN (t_{nuc}=200 s):", "(n_n/n_p)_{nuc} = 0.151  (T=7.07\\times 10^8 K)"),
        ("Primordial ^4He fraction:", "n_{He}/n_H = 0.089,   Y_p = 26.3%"),
        ("Baryon-to-photon ratio:", "\\eta = n_b / n_\\gamma = 5.4\\times 10^{-10}"),
        ("Quark asymmetry \\delta_q:", "\\delta_q = 3\\eta = 1.6\\times 10^{-9}"),
    ], row_h=58.0, eq_size=11.6)
    return c


# ===========================================================================
# 2021 NAO — P10: 2020 Great Conjunction (T1, C, desc + sol)
# ===========================================================================

def nao2021_p10_desc() -> GGBCanvas:
    c = GGBCanvas(width=900, height=455, theme="ggb_match", title="USAAAO NAO 2021 P10 — Concentric Circular Orbits & 2020 Great Conjunction Sightline")
    cx, cy = 285.0, 232.0
    # Scaled schematically (Earth 44, Jupiter 108, Saturn 176 px) with clear sightline separation angle
    r_e, r_j, r_s = 44.0, 108.0, 176.0
    c.circle(cx, cy, r_s, stroke="teal", width=2.0, dash="5,4")
    c.circle(cx, cy, r_j, stroke="crimson", width=2.1)
    c.circle(cx, cy, r_e, stroke="blue", width=2.1)
    c.body(cx, cy, 11.0, kind="sun", label="Sun", label_offset=(-24, -18))

    p_e = (cx + r_e, cy)
    p_j = (cx + r_j * math.cos(math.radians(8.0)), cy - r_j * math.sin(math.radians(8.0)))
    p_s = (cx + r_s * math.cos(math.radians(2.0)), cy - r_s * math.sin(math.radians(2.0)))
    c.dashed(p_e, p_j, color="crimson", width=1.6, dash="4,3")
    c.dashed(p_e, p_s, color="teal", width=1.6, dash="4,3")
    c.point(p_e[0], p_e[1], label="Earth (1 AU)", color="blue", r=4.6, offset=(6, 22), avoid_collisions=False, label_size=11.0)
    c.point(p_j[0], p_j[1], label="Jupiter (5.2 AU)", color="crimson", r=5.4, offset=(-14, -18), anchor="end", avoid_collisions=False, label_size=11.2)
    c.point(p_s[0], p_s[1], label="Saturn (9.5 AU)", color="teal", r=5.0, offset=(10, -14), avoid_collisions=False, label_size=11.2)
    c.label(cx + 128.0, cy + 48.0, "\\theta_{min} = 6.11'", color="purple", size=12.4, bold=True, math=True, anchor="middle")

    info_card(c, 578.0, 68.0, 294.0, "Great Conjunction Specs", [
        ("Minimum separation:", "\\theta_{min} = 6.11'  (\\text{Dec 21, 2020})"),
        ("Jupiter orbit & radius:", "r_J = 5.2 AU,   R_J = 7.15\\times 10^7 m"),
        ("Saturn orbit & radius:", "r_S = 9.5 AU,   R_S = 5.82\\times 10^7 m"),
        ("Optical & zenith depth:", "\\lambda = 550 nm,   \\tau_z = 0.50"),
    ], row_h=56.0, eq_size=12.0)
    return c


def nao2021_p10_sol() -> GGBCanvas:
    c = GGBCanvas(width=960, height=470, theme="ggb_match", title="USAAAO NAO 2021 P10 Solution — Diffraction Limit & Plane-Parallel Extinction Curve")

    # Panel A: Rayleigh resolution theta_R(D) = 1.22 lambda / D vs Great Conjunction 6.11' separation!
    p1 = Plot2D(
        c, rect=(74, 56, 384, 345),
        xlim=(0.1, 20.0), ylim=(0.1, 30.0),
        xlog=True, ylog=True,
        xlabel="Telescope / Eye Aperture  D  (mm)",
        ylabel="Rayleigh Limit  \\theta_R = 1.22\\lambda/D  (arcmin)",
        title="Resolving 6.11' Needs D \\ge 0.378 mm",
        xticks=[0.1, 0.4, 1.0, 5.0, 20.0], yticks=[0.1, 0.5, 2.0, 6.1, 20.0],
        x_math=True, y_math=True,
    )
    Ds = np.logspace(-0.9, 1.28, 80)  # mm
    th_arcmin = (1.22 * 550e-9 / (Ds * 1e-3)) * (180.0 * 60.0 / math.pi)
    p1.hline(6.11, color="crimson", dash="5,4", width=1.6, label="Conjunction sep: 6.11'", label_x_frac=0.97, dy=-7)
    p1.curve(Ds, th_arcmin, color="blue", width=2.6)
    p1.marker(0.378, 6.11, label="D_{min}=0.378 mm", color="crimson", r=4.8, offset=(12, 18), math_label=True, label_size=10.4)
    p1.marker(5.0, float((1.22 * 550e-9 / 5e-3) * (180.0 * 60.0 / math.pi)), label="Human eye (~5 mm)", color="teal", r=4.6, offset=(-14, 18), label_size=10.3)

    # Panel B: Exact plane-parallel atmospheric extinction Delta m(z) = 1.0857 * tau_z * (sec z - 1) for tau_z = 0.50!
    p2 = Plot2D(
        c, rect=(548, 56, 376, 345),
        xlim=(0.0, 65.0), ylim=(0.0, 0.80),
        xlabel="Zenith Distance  z  (deg)",
        ylabel="Extra Extinction  \\Delta m(z) = m(z) - m(0)  (mag)",
        title="Airmass Dimming (\\tau_z = 0.50, sec z - 1)",
        xticks=[0, 15, 30, 45, 60], yticks=[0.0, 0.2, 0.4, 0.6, 0.8],
        x_math=True, y_math=True,
    )
    zs = np.linspace(0.0, 62.0, 90)
    dm_z = (2.5 / math.log(10.0)) * 0.50 * (1.0 / np.cos(np.radians(zs)) - 1.0)
    p2.curve(zs, dm_z, color="crimson", width=2.6)
    p2.marker(15.0, 0.0192, label="z=15°: \\Delta m = 0.0192 mag", color="crimson", r=4.8, offset=(12, -18), math_label=True, label_size=10.4)
    c.label(p2.tx(26.0), p2.ty(0.64), "Combined opp. mag: m_{conj} = -1.99", color="blue", size=10.8, math=True, anchor="middle")
    c.label(p2.tx(26.0), p2.ty(0.54), "Aligned rational periods: YES (N \\ge 3)", color="teal", size=10.3, math=True, anchor="middle")
    c.label(p2.tx(26.0), p2.ty(0.45), "Arbitrary initial phases: NO (\\alpha m - n = \\delta)", color="purple", size=10.2, math=True, anchor="middle")
    return c


# ===========================================================================
# 2022 NAO — P1: Lyman-Alpha Redshift & Hubble Distance (T12, B)
# ===========================================================================

def nao2022_p1_sol() -> GGBCanvas:
    c = GGBCanvas(width=960, height=470, theme="ggb_match", title="USAAAO NAO 2022 P1 Solution — Hydrogen Ly-α Transition & Hubble Redshift Distance")

    # Panel A: Bohr hydrogen energy levels (n=1, 2, 3, inf) showing n=2 -> n=1 Ly-alpha (10.205 eV, 121.50 nm)
    c.label(250.0, 36.0, "Hydrogen Bohr Levels: Ly-\\alpha (n = 2 \\to 1)", color="black", size=13.4, bold=True, math=True, anchor="middle", halo=False)
    x_l, x_r = 92.0, 396.0
    # Energy levels mapped cleanly (non-linearly compressed near continuum so n=1..inf are distinct!)
    levels = [
        (376.0, "n = 1  (E_1 = -13.61 eV)", "blue"),
        (172.0, "n = 2  (E_2 = -3.40 eV)", "crimson"),
        (124.0, "n = 3  (E_3 = -1.51 eV)", "muted"),
        (88.0, "n = \\infty  (0 eV)", "ink"),
    ]
    for yy, lbl, col in levels:
        c.segment((x_l, yy), (x_r, yy), color=col, width=2.6 if col in ("blue", "crimson") else 1.5, dash="5,4" if col == "ink" else None)
        c.label(x_r + 10.0, yy + 4.0, lbl, color=col, size=11.0, math=True, anchor="start")
    c.vector((244.0, 178.0), (244.0, 370.0), color="purple", width=2.8, label="\\Delta E = 10.205 eV", label_pos=0.42, label_offset=(14, 0), label_size=12.0)
    c.label(244.0, 294.0, "\\lambda_0 = 121.50 nm", color="purple", size=11.8, math=True, anchor="start")
    c.label(244.0, 422.0, "Observed: \\lambda_{obs} = 128.63 nm  (\\Delta\\lambda = +7.13 nm)", color="crimson", size=11.6, math=True, anchor="middle")

    info_card(c, 578.0, 62.0, 346.0, "Cosmological Distance", [
        ("Ly-\\alpha photon energy:", "\\Delta E = 13.606(1 - 1/4) = 10.205 eV"),
        ("Rest wavelength \\lambda_0:", "hc / \\Delta E = 121.50 nm"),
        ("Observed redshift z:", "z = \\Delta\\lambda / \\lambda_0 = 7.13 / 121.50 = 0.0587"),
        ("Recessional speed v_r:", "c z = 17,593 km/s  (z \\ll 1)"),
        ("Hubble distance (H_0=70):", "d = v_r / H_0 = 251 Mpc"),
    ], row_h=58.0, eq_size=11.8)
    return c


# ===========================================================================
# 2022 NAO — P2: Eclipsing Binary Mass Function (T4, B)
# ===========================================================================

def nao2022_p2_sol() -> GGBCanvas:
    c = GGBCanvas(width=960, height=470, theme="ggb_match", title="USAAAO NAO 2022 P2 Solution — Edge-On Barycentric Binary Orbits & Mass Function")
    cx, cy = 268.0, 232.0
    # Exact 2:1 semimajor axis ratio: a_1 = 24 AU (144 px), a_2 = 12 AU (72 px), total a = 36 AU!
    r1, r2 = 144.0, 72.0
    c.label(cx, 34.0, "Barycentric Binary (a_1 = 2 a_2 = 24 AU, i = 90°)", color="black", size=13.2, bold=True, math=True, anchor="middle", halo=False)
    c.circle(cx, cy, r1, stroke="blue", width=2.2, dash="5,4")
    c.circle(cx, cy, r2, stroke="crimson", width=2.3)

    ang = math.radians(32.0)
    p1 = (cx + r1 * math.cos(ang), cy - r1 * math.sin(ang))
    p2 = (cx - r2 * math.cos(ang), cy + r2 * math.sin(ang))
    c.segment(p2, p1, color="ink", width=1.8)
    c.point(cx, cy, label="CoM", color="black", r=4.6, offset=(10, 18), avoid_collisions=False, label_size=11.5)
    c.body(p1[0], p1[1], 9.0, kind="ns", label="Star 1 (M_1 = 3.17 M_\\odot)", label_offset=(12, -16), center_dot=False)
    c.body(p2[0], p2[1], 13.0, kind="sun", label="Star 2 (M_2 = 6.35 M_\\odot)", label_offset=(-18, 28), center_dot=False)
    c.label(0.5 * (cx + p1[0]) - 6.0, 0.5 * (cy + p1[1]) - 14.0, "a_1 = 24 AU", color="blue", size=11.2, math=True, anchor="end")
    c.label(0.5 * (cx + p2[0]) + 10.0, 0.5 * (cy + p2[1]) + 14.0, "a_2 = 12 AU", color="crimson", size=11.2, math=True, anchor="start")
    c.vector((cx - 165.0, 412.0), (cx + 165.0, 412.0), color="teal", width=1.9, label="Edge-on line of sight (i = 90°, sin i = 1)", label_pos=0.50, label_offset=(0, -14), label_size=11.2)

    info_card(c, 558.0, 62.0, 366.0, "Mass Function Derivation", [
        ("Kepler's Third Law:", "M_1 + M_2 = a^3 / T^2 = 36^3 / 70^2 = 9.52 M_\\odot"),
        ("Barycenter balance:", "M_1 a_1 = M_2 a_2,  a_1 = 2 a_2 \\implies M_2 = 2 M_1"),
        ("Individual masses:", "M_1 = 3.17 M_\\odot,   M_2 = 6.35 M_\\odot"),
        ("Eclipsing inclination:", "i \\approx 90° \\implies sin^3 i \\approx 1"),
        ("Solved mass function:", "f = (2/3)^3 (9.52 M_\\odot) = 2.82 M_\\odot"),
    ], row_h=58.0, eq_size=11.8)
    return c


# ===========================================================================
# 2022 NAO — P3: Exoplanet Radius from Transit Photometry (T9, C)
# ===========================================================================

def nao2022_p3_sol() -> GGBCanvas:
    c = GGBCanvas(width=960, height=470, theme="ggb_match", title="USAAAO NAO 2022 P3 Solution — Transit Area Ratio & 0.07% Photometric Light Curve")

    # Panel A: Stellar disk & transiting exoplanet geometry (R_p/R_A = sqrt(0.0007) = 0.0265 -> show slightly magnified inset callout + true scale!)
    cx, cy, R_s = 225.0, 224.0, 118.0
    c.label(cx, 36.0, "Uniform Stellar Disk (R_A = 0.42 R_\\odot)", color="black", size=13.2, bold=True, math=True, anchor="middle", halo=False)
    c.circle(cx, cy, R_s, stroke="amber", fill="gold_fill", width=2.4, fill_opacity=0.45, layer="fills")
    c.dashed((cx - R_s - 34.0, cy), (cx + R_s + 34.0, cy), color="blue", width=1.5, dash="5,4")
    # Exoplanet dark silhouette (true ratio 0.0265 * 118 = 3.1 px -> draw at 6.5 px with note!)
    c.circle(cx, cy, 7.0, stroke="black", fill="black", width=1.2, layer="points")
    c.vector((cx, cy), (cx + R_s * math.cos(math.radians(42)), cy - R_s * math.sin(math.radians(42))), color="ink", width=1.8, label="R_A = 0.42 R_\\odot", label_pos=0.58, label_offset=(-12, -14), label_size=11.0)
    c.label(cx, cy + 28.0, "Planet silhouette (R_p = 1.21 R_\\oplus)", color="crimson", size=11.2, math=True, anchor="middle")
    c.label(cx, 386.0, "\\delta = (R_p / R_A)^2 = 0.0007  (700 ppm)", color="blue", size=11.8, math=True, anchor="middle")
    c.label(cx, 412.0, "R_p = \\sqrt{0.0007} \\times 0.42 \\times 109.1 R_\\oplus = 1.21 R_\\oplus", color="crimson", size=11.4, math=True, anchor="middle")

    # Panel B: Exact flat-bottomed normalized transit light curve (depth 0.07% = 700 ppm)
    p2 = Plot2D(
        c, rect=(536, 56, 388, 345),
        xlim=(-2.0, 2.0), ylim=(-1000.0, 250.0),
        xlabel="Normalized Transit Time  (units of t_{14}/2)",
        ylabel="Relative Flux Drop  (F - F_0)/F_0  (ppm)",
        title="Observed Transit Depth (\\Delta F/F_0 = -700 ppm)",
        xticks=[-2, -1, 0, 1, 2], yticks=[-1000, -700, -400, 0, 200],
        x_math=True, y_math=True,
    )
    tx = [-2.0, -1.0, -0.94, 0.94, 1.0, 2.0]
    fy_lc = [0.0, 0.0, -700.0, -700.0, 0.0, 0.0]
    p2.fill_between([-1.0, -0.94, 0.94, 1.0], [0.0, -700.0, -700.0, 0.0], [0.0, 0.0, 0.0, 0.0], fill="crimson", fill_opacity=0.14)
    p2.curve(tx, fy_lc, color="crimson", width=2.6)
    c.vector(p2.pt(0.0, 0.0), p2.pt(0.0, -700.0), color="blue", width=2.0, double_arrow=True)
    c.label(p2.tx(0.12), p2.ty(-350.0), "\\delta = 0.07% (700 ppm)", color="blue", size=11.0, bold=True, math=True, anchor="start")
    c.label(p2.tx(0.0), p2.ty(-870.0), "m_A = 10.9 is extraneous (flux ratio cancels)", color="muted", size=10.3, anchor="middle")
    return c


# ===========================================================================
# 2022 NAO — P4: Posidonius's Earth Radius via Canopus (T1, B, desc + sol)
# ===========================================================================

def nao2022_p4_desc() -> GGBCanvas:
    c = GGBCanvas(width=900, height=455, theme="ggb_match", title="USAAAO NAO 2022 P4 — Posidonius's Meridian Observation of Canopus")
    cx, cy, R = 285.0, 240.0, 142.0
    c.circle(cx, cy, R, stroke="ink", fill="plane_fill", width=2.2, fill_opacity=0.28, layer="fills")
    c.point(cx, cy, label="O", color="black", r=4.0, offset=(-14, 14), avoid_collisions=False)

    # Show Rhodes & Alexandria on same meridian (exaggerated ~26 deg separation for visual clarity, labeled neutrally!)
    a_rh = math.radians(60.0)
    a_al = math.radians(34.0)
    p_rh = (cx + R * math.cos(a_rh), cy - R * math.sin(a_rh))
    p_al = (cx + R * math.cos(a_al), cy - R * math.sin(a_al))
    c.dashed((cx, cy), p_rh, color="muted", width=1.4, dash="4,4")
    c.dashed((cx, cy), p_al, color="muted", width=1.4, dash="4,4")

    # Tangent horizon lines at Rhodes (grazing Canopus) & Alexandria
    t_rh = (math.sin(a_rh), math.cos(a_rh))   # southward tangent at Rhodes
    t_al = (math.sin(a_al), math.cos(a_al))   # southward tangent at Alexandria
    c.segment((p_rh[0] - 46.0 * t_rh[0], p_rh[1] - 46.0 * t_rh[1]), (p_rh[0] + 128.0 * t_rh[0], p_rh[1] + 128.0 * t_rh[1]), color="blue", width=2.0)
    c.segment((p_al[0] - 42.0 * t_al[0], p_al[1] - 42.0 * t_al[1]), (p_al[0] + 92.0 * t_al[0], p_al[1] + 92.0 * t_al[1]), color="teal", width=2.0)

    # Parallel incoming light rays from distant Canopus (parallel to Rhodes horizon!)
    c.vector((p_rh[0] + 115.0 * t_rh[0], p_rh[1] + 115.0 * t_rh[1]), p_rh, color="amber", width=2.2, label="To Canopus", label_pos=0.20, label_offset=(14, -14), math_label=False, label_size=11.4)
    c.vector((p_al[0] + 115.0 * t_rh[0], p_al[1] + 115.0 * t_rh[1]), p_al, color="amber", width=2.2)

    c.point(p_rh[0], p_rh[1], label="Rhodes (h=0°)", color="blue", r=5.0, offset=(-14, -16), anchor="end", avoid_collisions=False, label_size=11.4)
    c.point(p_al[0], p_al[1], label="Alexandria (h=7.5°)", color="teal", r=5.0, offset=(16, -24), avoid_collisions=False, label_size=11.4)
    c.label(cx + R * 1.12 * math.cos(math.radians(47)), cy - R * 1.12 * math.sin(math.radians(47)), "d=800 km", color="crimson", size=11.2, anchor="start")

    info_card(c, 578.0, 82.0, 294.0, "Posidonius Setup", [
        ("Rhodes max altitude:", "h_{Rhodes} = 0°  (\\text{grazes horizon})"),
        ("Alexandria max altitude:", "h_{Alex} = 7.5°  (\\text{south meridian})"),
        ("Meridian arc length:", "d = 800 km  (\\text{same longitude})"),
        ("Reference Earth radius:", "R_{actual} = 6400 km"),
    ], row_h=56.0, eq_size=12.0)
    return c


def nao2022_p4_sol() -> GGBCanvas:
    c = GGBCanvas(width=960, height=470, theme="ggb_match", title="USAAAO NAO 2022 P4 Solution — Exact Central-Angle Proof & Earth Radius")
    cx, cy, R = 248.0, 250.0, 148.0
    c.label(268.0, 34.0, "Meridian Geometry Proof: \\Delta\\phi = h_{Alex} - h_{Rhodes} = 7.5°", color="black", size=13.2, bold=True, math=True, anchor="middle", halo=False)
    c.circle(cx, cy, R, stroke="ink", fill="plane_fill", width=2.2, fill_opacity=0.25, layer="fills")

    a_rh = math.radians(62.0)
    a_al = math.radians(34.0)
    p_rh = (cx + R * math.cos(a_rh), cy - R * math.sin(a_rh))
    p_al = (cx + R * math.cos(a_al), cy - R * math.sin(a_al))
    c.segment((cx, cy), p_rh, color="blue", width=2.0)
    c.segment((cx, cy), p_al, color="teal", width=2.0)
    c.angle_arc((cx, cy), p_al, p_rh, r=52.0, label="\\Delta\\phi=7.5°", color="crimson", fill_opacity=0.22, label_radius_factor=1.65, label_size=11.0)

    # Highlight surface arc d = 800 km
    c.arc(cx, cy, R, 34.0, 62.0, stroke="crimson", width=3.4)
    t_rh = (math.sin(a_rh), math.cos(a_rh))
    t_al = (math.sin(a_al), math.cos(a_al))
    c.segment((p_rh[0] - 28.0 * t_rh[0], p_rh[1] - 28.0 * t_rh[1]), (p_rh[0] + 122.0 * t_rh[0], p_rh[1] + 122.0 * t_rh[1]), color="blue", width=1.9)
    c.segment((p_al[0] - 24.0 * t_al[0], p_al[1] - 24.0 * t_al[1]), (p_al[0] + 108.0 * t_al[0], p_al[1] + 108.0 * t_al[1]), color="teal", width=1.9)
    p_ray_al = (p_al[0] + 115.0 * t_rh[0], p_al[1] + 115.0 * t_rh[1])
    c.vector(p_ray_al, p_al, color="amber", width=2.2)
    c.right_angle(p_rh, (cx, cy), (p_rh[0] + 40.0 * t_rh[0], p_rh[1] + 40.0 * t_rh[1]), size=11.0)
    c.right_angle(p_al, (cx, cy), (p_al[0] + 40.0 * t_al[0], p_al[1] + 40.0 * t_al[1]), size=11.0)
    c.angle_arc(p_al, (p_al[0] + 80.0 * t_al[0], p_al[1] + 80.0 * t_al[1]), p_ray_al, r=42.0, label="h=7.5°", color="amber", fill_opacity=0.22, label_radius_factor=1.68, label_size=10.8)

    c.point(cx, cy, label="O", color="black", r=4.0, offset=(-14, 14), avoid_collisions=False)
    c.point(p_rh[0], p_rh[1], label="Rhodes", color="blue", r=4.8, offset=(-14, -14), anchor="end", avoid_collisions=False, label_size=11.4)
    c.point(p_al[0], p_al[1], label="Alexandria", color="teal", r=4.8, offset=(-18, -26), anchor="end", avoid_collisions=False, label_size=11.4)

    info_card(c, 558.0, 62.0, 366.0, "Earth Radius Calculation", [
        ("Meridian altitude law:", "h_{max} = 90° - \\phi + \\delta"),
        ("Latitude difference \\Delta\\phi:", "\\Delta\\phi = 7.5° - 0° = 7.5°  (1/48 circle)"),
        ("Earth circumference:", "C = 48 \\times 800 km = 38,400 km"),
        ("Estimated Earth radius:", "R_E = C / (2\\pi) = 6112 km  (key: 6111)"),
        ("Accuracy vs. 6400 km:", "4.5% low (refraction + stadia error)"),
    ], row_h=58.0, eq_size=11.6)
    return c


# ===========================================================================
# 2022 NAO — P5: Classical Electron–Proton Coulomb Orbit (T2, B)
# ===========================================================================

def nao2022_p5_sol() -> GGBCanvas:
    c = GGBCanvas(width=960, height=470, theme="ggb_match", title="USAAAO NAO 2022 P5 Solution — Circular Coulomb Orbit, Virial Energy & E(L) Scaling")

    # Panel A: Circular electron orbit around stationary proton (m_p >> m_e)
    cx, cy, R = 218.0, 224.0, 114.0
    c.label(cx, 36.0, "Circular Coulomb Orbit (m_p \\gg m_e)", color="black", size=13.2, bold=True, math=True, anchor="middle", halo=False)
    c.circle(cx, cy, R, stroke="blue", width=2.2, dash="5,4")
    c.circle(cx, cy, 14.0, stroke="crimson", fill="crimson", fill_opacity=0.20, width=2.0)
    c.label(cx, cy + 4.0, "+e", color="crimson", size=12.0, bold=True, anchor="middle")
    c.label(cx, cy + 28.0, "Proton (m_p)", color="crimson", size=11.0, math=True, anchor="middle")

    ang = math.radians(36.0)
    pe = (cx + R * math.cos(ang), cy - R * math.sin(ang))
    # Inward Coulomb force vector & tangential velocity vector
    u_in = (-math.cos(ang), math.sin(ang))
    u_t = (-math.sin(ang), -math.cos(ang))
    c.vector(pe, (pe[0] + 64.0 * u_in[0], pe[1] + 64.0 * u_in[1]), color="crimson", width=2.3, label="F_C = e^2/(4\\pi\\varepsilon_0 r^2)", label_pos=0.88, label_offset=(16, 22), label_size=10.2)
    c.vector(pe, (pe[0] + 66.0 * u_t[0], pe[1] + 66.0 * u_t[1]), color="blue", width=2.4, label="\\vec{v}", label_pos=0.75, label_offset=(14, -8), label_size=12.4)
    c.point(pe[0], pe[1], label="e^- (m_e)", color="blue", r=5.2, offset=(12, -10), math_label=True, avoid_collisions=False, label_size=11.4)
    c.label(cx, 386.0, "Virial: K = +e^2/(8\\pi\\varepsilon_0 r),   V = -2K", color="teal", size=11.2, math=True, anchor="middle")
    c.label(cx, 412.0, "Total: E = -e^2/(8\\pi\\varepsilon_0 r) = -m_e e^4/(32\\pi^2\\varepsilon_0^2 L^2)", color="purple", size=10.8, math=True, anchor="middle")

    # Panel B: Exact classical E(L) = -13.606 eV / (L/hbar)^2 curve with Bohr quantization points n=1,2,3!
    p2 = Plot2D(
        c, rect=(526, 56, 398, 345),
        xlim=(0.8, 4.2), ylim=(-16.0, 1.5),
        xlabel="Orbital Angular Momentum  L / \\hbar",
        ylabel="Total Mechanical Energy  E(L)  (eV)",
        title="Energy vs. Angular Momentum: E \\propto -1 / L^2",
        xticks=[1, 2, 3, 4], yticks=[-15, -10, -5, 0],
        x_math=True, y_math=True,
    )
    ls = np.linspace(0.92, 4.1, 100)
    Es = -13.606 / (ls ** 2)
    p2.hline(0.0, color="muted", dash="4,4", width=1.2)
    p2.curve(ls, Es, color="blue", width=2.6)
    for n, off in [(1, (14, -8)), (2, (12, 16)), (3, (12, 18))]:
        p2.marker(float(n), -13.606 / (n ** 2), label=f"n={n}: {-13.606/(n**2):.2f} eV", color="crimson", r=4.6, offset=off, label_size=10.4)
    c.label(p2.tx(2.7), p2.ty(-10.5), "r(L) = 4\\pi\\varepsilon_0 L^2 / (m_e e^2)", color="teal", size=11.0, math=True, anchor="middle")
    return c


# ===========================================================================
# 2022 NAO — P6: Ole Rømer & Io's Eclipses (T2, B, desc + sol)
# ===========================================================================

def nao2022_p6_desc() -> GGBCanvas:
    c = GGBCanvas(width=900, height=455, theme="ggb_match", title="USAAAO NAO 2022 P6 — Rømer's 1671–1672 Quadrature Timing of Io's Eclipses")
    cx, cy = 195.0, 228.0
    r_e = 98.0
    p_j = (465.0, 228.0)

    c.circle(cx, cy, r_e, stroke="blue", width=2.2)
    c.body(cx, cy, 12.0, kind="sun", label="Sun", label_offset=(-24, 6))
    # First quadrature (bottom, moving RIGHT toward Jupiter) and Second quadrature (top, moving LEFT away from Jupiter!)
    q1 = (cx, cy + r_e)
    q2 = (cx, cy - r_e)
    c.dashed(q1, p_j, color="teal", width=1.6, dash="5,4")
    c.dashed(q2, p_j, color="crimson", width=1.6, dash="5,4")
    c.vector(q1, (q1[0] + 64.0, q1[1]), color="teal", width=2.4, label="v_\\oplus (Dec: approach)", label_pos=0.75, label_offset=(28, 20), label_size=10.8)
    c.vector(q2, (q2[0] - 64.0, q2[1]), color="crimson", width=2.4, label="v_\\oplus (Jun: recede)", label_pos=0.75, label_offset=(-14, -18), label_size=10.8)
    c.point(q1[0], q1[1], label="Q1 (Dec 1671)", color="teal", r=5.0, offset=(-14, 18), anchor="end", avoid_collisions=False, label_size=11.0)
    c.point(q2[0], q2[1], label="Q2 (Jun 1672)", color="crimson", r=5.0, offset=(14, -16), avoid_collisions=False, label_size=11.0)

    # Jupiter, Io's orbit, and Jupiter's dark shadow cone pointing away from Sun (+x)!
    c.polygon([(p_j[0], p_j[1] - 12.0), (p_j[0] + 76.0, p_j[1] - 18.0), (p_j[0] + 76.0, p_j[1] + 18.0), (p_j[0], p_j[1] + 12.0)], stroke="none", fill="ink", fill_opacity=0.22, layer="fills")
    c.circle(p_j[0], p_j[1], 42.0, stroke="amber", width=1.8, dash="4,3")
    c.body(p_j[0], p_j[1], 13.0, kind="planet", label="Jupiter", label_offset=(0, -56))
    c.point(p_j[0] + 38.0, p_j[1] - 16.0, label="Io eclipse", color="crimson", r=4.2, offset=(12, -16), avoid_collisions=False, label_size=10.8)

    info_card(c, 588.0, 74.0, 286.0, "Rømer's Eclipse Timings", [
        ("Dec 1671 (1st Quad):", "\\text{Dec 18, 20, 21 timings}"),
        ("Jun 1672 (2nd Quad):", "\\text{Jun 19, 21, 22 timings}"),
        ("Observed shift:", "\\text{Period longer in Jun than Dec}"),
        ("Orbital model:", "a = 1 AU,  T_\\oplus = 1 yr"),
    ], row_h=56.0, eq_size=12.0)
    return c


def nao2022_p6_sol() -> GGBCanvas:
    c = GGBCanvas(width=960, height=470, theme="ggb_match", title="USAAAO NAO 2022 P6 Solution — Rømer Observed Io Eclipse Period & Light-Time Delay")

    # Panel A: Observed Io eclipse interval p_obs(t) = p - (p v_E / c) sin(phi) oscillating +/- 9.5 s across Earth's orbit!
    p1 = Plot2D(
        c, rect=(74, 56, 480, 345),
        xlim=(0.0, 12.0), ylim=(15.0, 48.0),
        xlabel="Months After December 1671 First Quadrature",
        ylabel="Observed Io Period  42^h 28^m + (seconds)",
        title="Rømer Classical Doppler Shift of Io's Period (\\Delta p = \\pm 9.5 s)",
        xticks=[0, 3, 6, 9, 12], yticks=[20, 25, 30, 35, 40, 45],
        x_math=True, y_math=True,
    )
    ms = np.linspace(0.0, 12.0, 100)
    # Dec (m=0): approach -> minimum 21.0 s; Mar (m=3): opposition -> true 30.5 s; Jun (m=6): recede -> maximum 40.0 s!
    sec_obs = 30.5 - 9.5 * np.cos(2.0 * math.pi * ms / 12.0)
    p1.hline(30.5, color="muted", dash="5,4", width=1.4, label="True p = 42h 28m 30.5s", label_x_frac=0.33, dy=-7)
    p1.curve(ms, sec_obs, color="blue", width=2.7)
    p1.marker(0.0, 21.0, label="Dec 1671: 21 s (-9.5 s)", color="teal", r=4.8, offset=(12, -10), label_size=10.4)
    p1.marker(6.0, 40.0, label="Jun 1672: 40 s (+9.5 s)", color="crimson", r=4.8, offset=(12, 16), label_size=10.4)
    c.vector(p1.pt(6.0, 30.5), p1.pt(6.0, 40.0), color="crimson", width=1.8, double_arrow=True)
    c.label(p1.tx(5.6), p1.ty(35.5), "+\\Delta p", color="crimson", size=11.0, math=True, anchor="end")

    info_card(c, 588.0, 56.0, 336.0, "Rømer Speed-of-Light Results", [
        ("Measured periods:", "42^h 28^m 21^s (Dec) vs. 40^s (Jun)"),
        ("True period & shift:", "p = 152,910.5 s,   \\Delta p = 9.5 s"),
        ("Quad speed (v \\approx v_\\oplus):", "v_\\oplus = 29.78 km/s  (1 AU / yr)"),
        ("Derived speed of light:", "c = p v / \\Delta p = 4.79\\times 10^8 m/s (+60%)"),
        ("In unknown AU (a):", "c = a / (312 s) = a / (5^m 12^s)"),
    ], row_h=58.0, eq_size=11.6)
    return c


# ===========================================================================
# 2022 NAO — P7: Meteorite–Space Station Inelastic Collision (T1, C)
# ===========================================================================

def nao2022_p7_desc() -> GGBCanvas:
    c = GGBCanvas(width=900, height=450, theme="ggb_match", title="USAAAO NAO 2022 P7 — Radial Meteorite Inelastic Impact with Circular Space Station")
    cx, cy, R0 = 285.0, 228.0, 146.0
    c.circle(cx, cy, R0, stroke="blue", width=2.2, dash="5,4")
    c.body(cx, cy, 34.0, kind="earth", label="Earth (M)", label_offset=(0, 52))

    p_col = (cx + R0, cy)
    c.segment((cx, cy), p_col, color="muted", width=1.4, dash="4,4")
    c.label(cx + 0.50 * R0, cy + 18.0, "R", color="ink", size=13.5, math=True, anchor="middle")
    # Station tangential velocity v_0 (up) + Meteorite incoming radially inward from right!
    c.vector(p_col, (p_col[0], p_col[1] - 86.0), color="blue", width=2.4, label="v_0 = \\sqrt{GM/R}", label_pos=0.72, label_offset=(-18, -4), label_size=11.6)
    c.vector((p_col[0] + 92.0, p_col[1]), (p_col[0] + 8.0, p_col[1]), color="crimson", width=2.6, label="Meteorite (m_1, v)", label_pos=0.35, label_offset=(0, -18), label_size=11.4)
    c.point(p_col[0], p_col[1], label="Station (m_2)", color="black", r=5.4, offset=(12, 18), avoid_collisions=False, label_size=11.4)

    info_card(c, 580.0, 74.0, 294.0, "Inelastic Impact Setup", [
        ("Station circular orbit:", "m_2,   r = R,   v_0 = \\sqrt{GM/R}"),
        ("Radial meteorite:", "m_1,   \\text{speed } v \\text{ toward Earth}"),
        ("Part (a) closed orbit:", "r_{min} = R / 2  (\\text{condition on } m_1, m_2)"),
        ("Part (b) open orbit:", "\\text{Min } v \\text{ for } E = 0 \\text{ escape}"),
    ], row_h=56.0, eq_size=11.8)
    return c


def nao2022_p7_sol() -> GGBCanvas:
    c = GGBCanvas(width=960, height=470, theme="ggb_match", title="USAAAO NAO 2022 P7 Solution — Post-Impact Elliptical (r_min=R/2) & Parabolic Trajectories")

    # Panel A: Exact scaled trajectories for m_1/m_2 = 0.15 (< sqrt(3/2)-1 = 0.2247!)
    # Part (a): r_min = 0.50 R, r_max = 0.50 * R * 1 / (0.15 * 2.15) = 1.550 R -> a = 1.025 R, e = 0.512!
    # At collision (r = R), cos(nu_0) = (p/R - 1)/e where p = (m_2/(m_1+m_2))^2 R = (1/1.15)^2 R = 0.7561 R -> cos(nu_0) = -0.476 -> nu_0 = -118.4 deg!
    # Since collision is at angle 0 deg, omega = +118.4 deg!
    # Part (b): Parabolic escape (e=1) with r_min = 0.5 * (1/1.15)^2 R = 0.378 R, theta = 2 arccos(1/(sqrt(2)*1.15)) = 104.2 deg -> omega = +104.2 deg!
    fx, fy = 265.0, 248.0
    R_px = 96.0
    m_ratio = 0.15
    p_fac = (1.0 / (1.0 + m_ratio)) ** 2  # 0.7561
    r_min_a = 0.50
    r_max_a = 0.50 / (m_ratio * (m_ratio + 2.0))  # 1.5504
    a_a = 0.5 * (r_min_a + r_max_a)  # 1.0252
    e_a = (r_max_a - r_min_a) / (r_max_a + r_min_a)  # 0.5123
    nu_a = -math.acos((p_fac - 1.0) / e_a)
    om_a_deg = math.degrees(-nu_a)  # +118.4 deg

    r_min_b = 0.5 * p_fac  # 0.3781
    th_b = 2.0 * math.acos(1.0 / (math.sqrt(2.0) * (1.0 + m_ratio)))  # 104.2 deg

    c.label(265.0, 34.0, "Exact Post-Impact Orbits (m_1/m_2 = 0.15, R = 1)", color="black", size=13.2, bold=True, math=True, anchor="middle", halo=False)
    c.circle(fx, fy, R_px, stroke="muted", width=1.6, dash="5,4")
    orb_a = Orbit2D(c, fx=fx, fy=fy, a=a_a * R_px, e=e_a, omega_deg=om_a_deg)
    orb_a.draw(stroke="blue", width=2.5)

    # Exact parabola r(nu) = 2 r_min_b / (1 + cos nu) rotated by th_b
    nu_p = np.linspace(-2.25, 2.05, 110)
    r_p = (2.0 * r_min_b * R_px) / (1.0 + np.cos(nu_p))
    ang_p = nu_p + th_b
    pts_par = [(fx + rv * math.cos(av), fy - rv * math.sin(av)) for rv, av in zip(r_p, ang_p) if rv < 215.0]
    c.polyline(pts_par, stroke="crimson", width=2.4, dash="6,4")

    c.body(fx, fy, 15.0, kind="earth", label="Earth", label_offset=(-28, 12))
    p_col = (fx + R_px, fy)
    c.point(p_col[0], p_col[1], label="Impact (R)", color="black", r=4.8, offset=(12, 16), avoid_collisions=False, label_size=11.0)
    pp_a = orb_a.periapsis()
    c.point(pp_a[0], pp_a[1], label="Perigee R/2", color="blue", r=4.6, offset=(-14, -14), anchor="end", avoid_collisions=False, label_size=10.6)
    c.legend(58, 386, [("Part (a): Ellipse (r_{min}=R/2)", "blue", None), ("Part (b): Parabola (E=0)", "crimson", "6,4")], width=228, font_size=10.3)

    info_card(c, 558.0, 56.0, 366.0, "Inelastic Orbit Solutions", [
        ("Mass condition for r_{min}=R/2:", "m_1 < (\\sqrt{3/2} - 1) m_2 \\approx 0.225 m_2"),
        ("Part (a) impact speed v:", "[\\sqrt{3m_2^2 - 2(m_1+m_2)^2}/m_1]\\sqrt{GM/R}"),
        ("Part (a) apogee r_{max}:", "(R/2) m_2^2 / [m_1(m_1 + 2m_2)]"),
        ("Part (b) escape speed v_{open}:", "[\\sqrt{2(m_1+m_2)^2 - m_2^2}/m_1]\\sqrt{GM/R}"),
        ("Parabola r_{min} & \\theta:", "r_{min}=m_2^2 R/[2(m_1+m_2)^2],  \\theta=2 arccos[m_2/(\\sqrt{2}(m_1+m_2))]"),
    ], row_h=58.0, eq_size=10.8)
    return c


# ===========================================================================
# 2022 NAO — P8: The Curious Orbit of JWST at L2 (T1, C, desc + sol)
# ===========================================================================

def nao2022_p8_desc() -> GGBCanvas:
    c = GGBCanvas(width=900, height=450, theme="ggb_match", title="USAAAO NAO 2022 P8 — Sun–Earth–L2 Collinear Geometry & Earth Shadow Cone")
    y0 = 228.0
    x_s, x_e, x_l2 = 108.0, 355.0, 498.0
    r_s, r_e = 44.0, 14.0

    # Penumbral common internal tangent cone (not to scale — labeled schematically!)
    # Internal tangent crosses between Sun and Earth
    x_cross = (x_s * r_e + x_e * r_s) / (r_s + r_e)
    slope = r_s / (x_cross - x_s)
    y_pen_l2 = slope * (x_l2 - x_cross)
    c.polygon([(x_e, y0 - r_e), (x_l2 + 34.0, y0 - slope * (x_l2 + 34.0 - x_cross)), (x_l2 + 34.0, y0 + slope * (x_l2 + 34.0 - x_cross)), (x_e, y0 + r_e)], stroke="none", fill="ink", fill_opacity=0.14, layer="fills")
    c.dashed((x_s, y0 + r_s), (x_l2 + 34.0, y0 - slope * (x_l2 + 34.0 - x_cross)), color="crimson", width=1.6, dash="5,4")
    c.dashed((x_s, y0 - r_s), (x_l2 + 34.0, y0 + slope * (x_l2 + 34.0 - x_cross)), color="crimson", width=1.6, dash="5,4")
    c.dashed((52.0, y0), (546.0, y0), color="muted", width=1.4, dash="6,4")

    c.body(x_s, y0, r_s, kind="sun", label="Sun (M, R_\\odot)", label_offset=(0, 62))
    c.body(x_e, y0, r_e, kind="earth", label="Earth (m)", label_offset=(0, 34))
    # JWST halo circle in plane perpendicular to Earth-Sun axis at L2
    c.ellipse(x_l2, y0, 18.0, y_pen_l2 + 36.0, stroke="blue", width=2.3)
    c.point(x_l2, y0, label="L_2", color="crimson", r=4.8, offset=(-12, 18), math_label=True, avoid_collisions=False, label_size=12.2)
    c.point(x_l2, y0 - y_pen_l2 - 36.0, label="JWST (radius r)", color="blue", r=4.8, offset=(-12, -16), anchor="end", avoid_collisions=False, label_size=11.4)
    c.vector((x_s, 368.0), (x_e, 368.0), color="ink", width=1.6, double_arrow=True)
    c.label(0.5 * (x_s + x_e), 388.0, "R = 1 AU", color="ink", size=11.8, math=True, anchor="middle")
    c.vector((x_e, 368.0), (x_l2, 368.0), color="crimson", width=1.6, double_arrow=True)
    c.label(0.5 * (x_e + x_l2), 388.0, "x", color="crimson", size=12.2, math=True, anchor="middle")

    info_card(c, 580.0, 74.0, 294.0, "JWST at L_2 Setup", [
        ("Sun–Earth circular orbit:", "R = 1.496\\times 10^8 km,  M \\gg m"),
        ("Halo plane at L_2:", "\\text{Perpendicular to Sun–Earth line}"),
        ("JWST halo radius (f):", "r = 500,000 km,  m_{JWST} = 6500 kg"),
        ("Key physics:", "L_2 \\text{ eq., penumbra, Hill saddle, Coriolis}"),
    ], row_h=56.0, eq_size=11.8)
    return c


def nao2022_p8_sol() -> GGBCanvas:
    c = GGBCanvas(width=960, height=470, theme="ggb_match", title="USAAAO NAO 2022 P8 Solution — Effective Potential Saddle Along Sun–Earth Line & L2 Stability")

    # Panel A: Exact rotating-frame effective potential along Sun-Earth axis near L1 and L2!
    # In Hill coordinates xi = (r - R) / x_H where x_H = R (m/(3M))^(1/3) = 1.50e6 km:
    # U_eff(xi) / (omega^2 x_H^2) = -3/2 xi^2 - 3 / |xi|  -> maxima at xi = -1 (L1) and xi = +1 (L2) with U = -4.5!
    p1 = Plot2D(
        c, rect=(74, 56, 480, 345),
        xlim=(-2.2, 2.2), ylim=(-10.5, -2.5),
        xlabel="Normalized Offset from Earth  (r - R) / x_{L2}   [x_{L2} = 1.50\\times 10^6 km]",
        ylabel="Hill Effective Potential  U_{eff} / (\\omega^2 x_{L2}^2)",
        title="Collinear Saddle Along \\hat{i}: a_x = +9\\omega^2 \\delta x (Unstable!)",
        xticks=[-2, -1, 0, 1, 2], yticks=[-10, -8, -6, -4],
        x_math=True, y_math=True,
    )
    xi_l = np.linspace(-2.15, -0.34, 80)
    xi_r = np.linspace(0.34, 2.15, 80)
    u_l = -1.5 * (xi_l ** 2) - 3.0 / np.abs(xi_l)
    u_r = -1.5 * (xi_r ** 2) - 3.0 / np.abs(xi_r)
    p1.vline(0.0, color="blue", dash="4,4", width=1.4)
    p1.curve(xi_l, np.maximum(u_l, -10.5), color="teal", width=2.4)
    p1.curve(xi_r, np.maximum(u_r, -10.5), color="crimson", width=2.7)
    p1.marker(-1.0, -4.5, label="L_1 (saddle max)", color="teal", r=4.8, offset=(-12, -16), math_label=True, label_size=10.5)
    p1.marker(1.0, -4.5, label="L_2 (saddle max)", color="crimson", r=5.0, offset=(12, -16), math_label=True, label_size=10.6)
    c.label(p1.tx(0.0), p1.ty(-9.6), "Earth well", color="blue", size=10.6, bold=True, anchor="middle")
    c.label(p1.tx(0.0), p1.ty(-3.1), "Transverse \\hat{j}: restoring a_y = -3\\omega^2 \\delta y", color="purple", size=10.6, math=True, anchor="middle")

    info_card(c, 588.0, 56.0, 336.0, "JWST at L_2 Solution", [
        ("L_2 distance from Earth:", "x = R(m/3M)^{1/3} = 1.50\\times 10^6 km"),
        ("Min shadow-free radius:", "r_{min} \\approx R_\\oplus + (x/R) R_\\odot = 13,400 km"),
        ("Hill acceleration near L_2:", "\\vec{a} = \\omega^2 (9\\delta x\\,\\hat{i} - 3\\delta y\\,\\hat{j})"),
        ("No-Coriolis stability:", "\\text{Unstable (Gauss's Law } \\nabla \\cdot \\vec{g} = 0)"),
        ("Avg Coriolis thrust (500k km):", "⟨|F|⟩ = 4\\sqrt{3}GM m r/(\\pi R^3) = 0.284 N"),
    ], row_h=58.0, eq_size=11.4)
    return c


# ===========================================================================
# 2023 NAO — P1: White Dwarf Electron Degeneracy Density & Mass-Volume Scaling (T8, C)
# ===========================================================================

def nao2023_p1_sol() -> GGBCanvas:
    c = GGBCanvas(width=960, height=470, theme="ggb_match", title="USAAAO NAO 2023 P1 Solution — Non-Relativistic White Dwarf Mass–Radius & Density Scaling")

    # Exact constants from the uniform-sphere balance: rho = 4 G^3 M^2 m_e^3 (A m_p/Z)^5 / (27 pi^3 hbar^6)
    G = 6.67430e-11
    m_e = 9.10938e-31
    m_p = 1.67262e-27
    hbar = 1.05457e-34
    M_sun = 1.9885e30
    R_earth = 6.371e6

    def wd_R_rearth(M_msun: np.ndarray, AZ: float) -> np.ndarray:
        M = M_msun * M_sun
        rho = (4.0 * (G ** 3) * (M ** 2) * (m_e ** 3) / (27.0 * (math.pi ** 3) * (hbar ** 6))) * ((AZ * m_p) ** 5)
        R = (3.0 * M / (4.0 * math.pi * rho)) ** (1.0 / 3.0)
        return R / R_earth

    p1 = Plot2D(
        c, rect=(74, 56, 480, 345),
        xlim=(0.15, 1.50), ylim=(0.4, 5.2),
        xlog=True, ylog=True,
        xlabel="White Dwarf Mass  M / M_\\odot",
        ylabel="Equilibrium Radius  R / R_\\oplus",
        title="Inverse Mass–Radius Law (R \\propto M^{-1/3} ⇔ M \\propto V^{-1})",
        xticks=[0.2, 0.4, 0.6, 1.0, 1.4], yticks=[0.5, 1.0, 2.0, 4.0],
        x_math=True, y_math=True,
    )
    ms = np.logspace(math.log10(0.18), math.log10(1.40), 90)
    r_co = wd_R_rearth(ms, 2.0)  # C/O or He WD (A/Z = 2)
    r_h = wd_R_rearth(ms, 1.0)   # Pure H (A/Z = 1)
    p1.curve(ms, r_co, color="blue", width=2.7)
    p1.curve(ms, r_h, color="teal", width=2.2, dash="6,4")
    r_06 = float(wd_R_rearth(np.array([0.6]), 2.0)[0])
    r_12 = float(wd_R_rearth(np.array([1.2]), 2.0)[0])
    p1.marker(0.6, r_06, label="0.6 M_\\odot (R \\approx 1.15 R_\\oplus)", color="blue", r=4.8, offset=(-12, 22), math_label=True, label_size=10.3)
    p1.marker(1.2, r_12, label="2\\times mass \\to V/2", color="crimson", r=4.8, offset=(-16, -18), math_label=True, label_size=10.4)
    c.legend(88, 326, [("C/O or He WD (A/Z = 2)", "blue", None), ("Pure H model (A/Z = 1)", "teal", "6,4")], width=224, font_size=10.2)
    c.label(p1.tx(0.86), p1.ty(2.25), "Slope = -1/3  \\implies  \\rho \\propto M^2", color="purple", size=10.8, bold=True, math=True, anchor="middle")

    info_card(c, 588.0, 56.0, 336.0, "Degeneracy Balance Results", [
        ("Electron density n:", "n = Z \\rho / (A m_p)"),
        ("Gravitational pressure:", "p_{grav} = (G/5)(4\\pi/3)^{1/3} M^{2/3} \\rho^{4/3}"),
        ("Fermi degeneracy pressure:", "p_e = (\\hbar^2/5m_e)(3\\pi^2)^{2/3} n^{5/3}"),
        ("Part (a) equilibrium \\rho:", "\\rho = [4G^3 M^2 m_e^3/(27\\pi^3 \\hbar^6)](A m_p/Z)^5"),
        ("Part (b) scaling M \\propto V^k:", "M/V \\propto M^2 \\implies M \\propto V^{-1}  (k = -1)"),
    ], row_h=58.0, eq_size=11.0)
    return c


# ===========================================================================
# 2023 NAO — P2: LMC Redshift & Validity of Hubble's Law (T12, C)
# ===========================================================================

def nao2023_p2_sol() -> GGBCanvas:
    c = GGBCanvas(width=960, height=470, theme="ggb_match", title="USAAAO NAO 2023 P2 Solution — Hubble Flow vs. Local Group Peculiar Velocity of the LMC")

    p1 = Plot2D(
        c, rect=(74, 56, 480, 345),
        xlim=(0.02, 200.0), ylim=(2.0, 20000.0),
        xlog=True, ylog=True,
        xlabel="Distance  d  (Mpc)",
        ylabel="Recession Speed  v  (km/s)",
        title="Hubble's Law (H_0 = 70 km/s/Mpc) vs. True LMC Position",
        xticks=[0.05, 0.5, 5.0, 50.0], yticks=[10, 100, 1000, 10000],
        x_math=True, y_math=True,
    )
    ds = np.logspace(math.log10(0.025), math.log10(180.0), 80)
    p1.fill_between([0.02, 180.0], [100.0, 100.0], [400.0, 400.0], fill="amber", fill_opacity=0.14)
    p1.curve(ds, 70.0 * ds, color="blue", width=2.7)
    p1.vline(20.0, color="teal", dash="4,4", width=1.4)

    # LMC true vs naive Hubble distance at v = 262.3 km/s
    c.dashed(p1.pt(0.050, 262.3), p1.pt(3.75, 262.3), color="crimson", width=1.8, dash="5,4")
    c.vector(p1.pt(0.065, 262.3), p1.pt(3.1, 262.3), color="crimson", width=1.8)
    p1.marker(0.050, 262.3, label="True LMC (0.05 Mpc)", color="crimson", r=5.2, offset=(8, -20), label_size=10.3)
    p1.marker(3.75, 262.3, label="Naive Hubble (3.75 Mpc)", color="blue", r=5.0, offset=(10, 18), label_size=10.3)
    c.label(p1.tx(0.45), p1.ty(580.0), "75\\times overestimate!", color="crimson", size=10.8, bold=True, math=True, anchor="middle")
    c.label(p1.tx(0.32), p1.ty(145.0), "Local peculiar v ~ 100–400 km/s", color="amber", size=9.8, anchor="middle")
    c.label(p1.tx(62.0), p1.ty(18.0), "Hubble flow valid", color="teal", size=10.2, bold=True, anchor="middle")
    c.label(p1.tx(62.0), p1.ty(7.5), "(d > 20 Mpc)", color="teal", size=9.8, anchor="middle")

    info_card(c, 588.0, 56.0, 336.0, "LMC Redshift Audit", [
        ("Given redshift (z \\ll 1):", "z = 8.75\\times 10^{-4} > 0  (\\text{receding})"),
        ("Part (a) radial velocity:", "v = c z = 2.62\\times 10^5 m/s = 262 km/s"),
        ("Part (b) naive Hubble dist.:", "d_H = v/H_0 = 262/70 = 3.75 Mpc"),
        ("True LMC distance:", "d_{true} \\approx 50 kpc = 0.050 Mpc"),
        ("Part (c) Hubble validity:", "\\text{NO — Local Group gravity dominates!}"),
    ], row_h=58.0, eq_size=11.3)
    return c


# ===========================================================================
# 2023 NAO — P3: Vega Culmination in Lubbock TX & Equation of Time (T1, B)
# ===========================================================================

def nao2023_p3_sol() -> GGBCanvas:
    c = GGBCanvas(width=960, height=470, theme="ggb_match", title="USAAAO NAO 2023 P3 Solution — Celestial Sphere at Vega Upper Culmination (Sept 22, Lubbock TX)")

    # Exact 3D celestial sphere for Lubbock TX (phi = 33.58 deg N) at LST = 18h 37m on Sept 22 (alpha_Sun = 12h 00m)
    sp = Sphere3D(c, cx=262.0, cy=242.0, radius=168.0, az_deg=-52.0, el_deg=18.0)
    c.label(262.0, 32.0, "Lubbock TX (\\phi = 33°35' N) at Vega Culmination (LST = 18^h37^m)", color="black", size=12.6, bold=True, math=True, anchor="middle", halo=False)
    sp.draw_outline(stroke="black", width=2.0)

    phi = math.radians(33.583)
    # Local horizontal frame: x = South, y = East, z = Zenith
    # NCP = (-cos phi, 0, sin phi)
    ncp = np.array([-math.cos(phi), 0.0, math.sin(phi)])
    zen = np.array([0.0, 0.0, 1.0])
    # Basis for celestial equator: e1 = intersection of equator & southern meridian = (sin phi, 0, cos phi), e2 = East (0, 1, 0)
    e_mer_eq = np.array([math.sin(phi), 0.0, math.cos(phi)])
    e_east = np.array([0.0, 1.0, 0.0])

    def eq_to_vec(H_deg: float, dec_deg: float) -> np.ndarray:
        # H > 0 is West (-e_east), H < 0 is East (+e_east)
        H = math.radians(H_deg)
        d = math.radians(dec_deg)
        return math.cos(d) * (math.cos(H) * e_mer_eq - math.sin(H) * e_east) + math.sin(d) * ncp

    # Horizon (z=0), Meridian (y=0), Celestial Equator
    th = np.linspace(0.0, 2.0 * math.pi, 96)
    sp.draw_curve_3d(np.column_stack([np.cos(th), np.sin(th), np.zeros_like(th)]), color="teal", front_width=2.1, back_width=1.1, back_dash="4,4")
    sp.draw_curve_3d(np.column_stack([np.cos(th), np.zeros_like(th), np.sin(th)]), color="muted", front_width=1.6, back_width=1.0, back_dash="4,4")
    eq_pts = np.array([eq_to_vec(h, 0.0) for h in np.linspace(0, 360, 96)])
    sp.draw_curve_3d(eq_pts, color="blue", front_width=2.2, back_width=1.1, back_dash="4,4")

    # Vega at H = 0, dec = +38.78 deg (just north of Zenith since dec > phi!)
    p_vega = eq_to_vec(0.0, 38.783)
    # Autumnal Equinox Sun at alpha = 12h 00m, dec = 0 -> H_Sun = LST - 12h = 6h 37m = +99.25 deg (just below W horizon!)
    p_sun = eq_to_vec(99.25, 0.0)
    # Highlight Sun's hour angle arc along celestial equator from meridian (H=0) to Sun (H=+99.25 deg)
    arc_H = np.array([eq_to_vec(h, 0.0) for h in np.linspace(0.0, 99.25, 36)])
    sp.draw_curve_3d(arc_H, color="crimson", front_width=2.8, back_width=1.6, back_dash="3,3")

    sp.point_3d(zen, label="Z", color="black", r=4.0, offset=(10, -10))
    sp.point_3d(ncp, label="NCP (33.6°)", color="blue", r=4.4, offset=(-12, -10))
    sp.point_3d(p_vega, label="Vega (H=0)", color="crimson", r=5.4, offset=(12, -12))
    sp.point_3d(p_sun, label="Sun (H=6^h37^m)", color="amber", r=5.4, offset=(12, 18), math_label=True)
    sp.point_3d(np.array([1.0, 0.0, 0.0]), label="S", color="teal", r=3.6, offset=(-12, 14))
    sp.point_3d(np.array([0.0, -1.0, 0.0]), label="W", color="teal", r=3.6, offset=(12, 12))
    c.label(262.0, 434.0, "Equinox Sun at \\alpha_\\odot = 12^h  \\implies  H_\\odot = LST - 12^h = 6^h37^m", color="ink", size=11.4, math=True, anchor="middle")

    info_card(c, 558.0, 56.0, 366.0, "Vega Culmination Time Chain", [
        ("Vega at meridian (H = 0):", "LST = \\alpha_{Vega} = 18^h 37^m"),
        ("Apparent solar time (LAST):", "H_\\odot + 12^h = 18^h 37^m"),
        ("Mean solar time (EoT=+6m):", "LMT = LAST - 6^m = 18^h 31^m"),
        ("Longitude 101°53' W -> CDT:", "18^h31^m + 6^h47^m32^s - 5^h = 20:19 CDT"),
        ("Two EoT causes (Part b):", "\\text{Orbital eccentricity } e \\text{ + axial tilt } 23.4°"),
    ], row_h=58.0, eq_size=11.4)
    return c


# ===========================================================================
# 2023 NAO — P4: Hyperfine Splitting & 21 cm Hydrogen Line (T6, B, desc + sol)
# ===========================================================================

def nao2023_p4_desc() -> GGBCanvas:
    c = GGBCanvas(width=900, height=450, theme="ggb_match", title="USAAAO NAO 2023 P4 — Classical Magnetic Dipole–Dipole Model of the Hydrogen 21 cm Line")

    # Neutral setup: proton dipole m_p at left, electron dipole m_e at right separated by r = a_0, dipoles perpendicular to r_hat
    px, py = 188.0, 232.0
    ex, ey = 424.0, 232.0
    c.dashed((px, py), (ex, ey), color="muted", width=1.6, dash="5,4")
    # Classic dipole field loops around proton m_p (schematic symmetric ovals)
    for rx, ry in [(52.0, 74.0), (105.0, 128.0)]:
        c.ellipse(px - rx, py, rx, ry, stroke="teal", width=1.3, dash="4,4")
        c.ellipse(px + rx, py, rx, ry, stroke="teal", width=1.3, dash="4,4")

    # Proton and electron particles
    c.circle(px, py, 14.0, stroke="crimson", fill="red", width=2.2, fill_opacity=0.22, layer="points")
    c.label(px, py + 4.5, "p+", color="crimson", size=11.0, bold=True, anchor="middle", halo=False)
    c.circle(ex, ey, 11.0, stroke="blue", fill="sky", width=2.2, fill_opacity=0.22, layer="points")
    c.label(ex, ey + 4.0, "e-", color="blue", size=10.5, bold=True, anchor="middle", halo=False)

    # Dipole moment arrows perpendicular to r_hat (neutral: both drawn with ? on electron alignment!)
    c.vector((px, py + 24.0), (px, py - 68.0), color="crimson", width=2.8, label="\\vec{m}_p", label_pos=0.92, label_offset=(-22, 0), label_size=12.8)
    c.vector((ex, ey + 24.0), (ex, ey - 68.0), color="blue", width=2.6, label="\\vec{m}_e (↑ or ↓)", label_pos=0.92, label_offset=(14, -4), label_size=11.4)
    c.vector((px + 22.0, py + 116.0), (ex - 22.0, ey + 116.0), color="ink", width=1.7, double_arrow=True)
    c.label(0.5 * (px + ex), py + 136.0, "r = a_0 = 5.29\\times 10^{-11} m  (\\vec{m} \\perp \\hat{r})", color="ink", size=11.6, math=True, anchor="middle")
    c.label(px + 94.0, py - 110.0, "\\vec{B}(\\vec{m}_p)", color="teal", size=11.6, math=True, anchor="middle")

    info_card(c, 578.0, 68.0, 294.0, "21 cm Dipole Setup", [
        ("Electron dipole \\mu_e:", "\\mu_B = e \\hbar / (2 m_e)"),
        ("Proton dipole \\mu_p:", "\\approx 2.8 e \\hbar / (2 m_p)"),
        ("Dipole field \\vec{B}(r):", "(\\mu_0/4\\pi)[3\\hat{r}(\\vec{m} \\cdot \\hat{r})-\\vec{m}]/r^3"),
        ("Dipole energy U:", "U = -\\vec{m} \\cdot \\vec{B}"),
    ], row_h=58.0, eq_size=11.4)
    return c


def nao2023_p4_sol() -> GGBCanvas:
    c = GGBCanvas(width=960, height=470, theme="ggb_match", title="USAAAO NAO 2023 P4 Solution — Hyperfine Energy Splitting & Anti-Aligned Ground State")

    # Panel A: Clear energy level diagram showing E_+ (parallel spins, higher) -> E_- (anti-parallel, lower) + B-field explanation!
    c.label(275.0, 34.0, "Equatorial Field \\vec{B}_p \\parallel -\\vec{m}_p  \\implies  U = +(\\mu_0/4\\pi a_0^3)\\vec{m}_p \\cdot \\vec{m}_e", color="black", size=11.8, bold=True, math=True, anchor="middle", halo=False)

    # Upper level (Aligned, higher energy)
    y_hi, y_lo = 138.0, 316.0
    c.segment((66.0, y_hi), (336.0, y_hi), color="crimson", width=3.0)
    c.segment((66.0, y_lo), (336.0, y_lo), color="blue", width=3.0)
    c.dashed((66.0, 0.5 * (y_hi + y_lo)), (336.0, 0.5 * (y_hi + y_lo)), color="muted", width=1.4, dash="5,4")
    c.label(346.0, y_hi + 4.0, "E_+ = +\\Delta E/2 (Aligned ↑↑)", color="crimson", size=11.0, bold=True, math=True, anchor="start")
    c.label(346.0, y_lo + 4.0, "E_- = -\\Delta E/2 (Anti-aligned ↑↓)", color="blue", size=11.0, bold=True, math=True, anchor="start")
    c.label(346.0, 0.5 * (y_hi + y_lo) + 4.0, "U = 0 (unperturbed 1s)", color="muted", size=10.2, anchor="start")

    # Spin pair icons on each level
    for sx, sy, up2, col in [(130.0, y_hi - 36.0, True, "crimson"), (130.0, y_lo + 36.0, False, "blue")]:
        c.vector((sx - 18.0, sy + 18.0), (sx - 18.0, sy - 18.0), color="crimson", width=2.4)
        if up2:
            c.vector((sx + 18.0, sy + 18.0), (sx + 18.0, sy - 18.0), color="blue", width=2.4)
        else:
            c.vector((sx + 18.0, sy - 18.0), (sx + 18.0, sy + 18.0), color="blue", width=2.4)
        c.label(sx - 18.0, sy + 32.0, "p+", color="crimson", size=10.0, anchor="middle")
        c.label(sx + 18.0, sy + 32.0, "e-", color="blue", size=10.0, anchor="middle")

    # Transition photon wavy arrow downward
    c.vector((252.0, y_hi + 6.0), (252.0, y_lo - 6.0), color="purple", width=2.6)
    c.label(264.0, 0.5 * (y_hi + y_lo) - 18.0, "Spin-flip photon", color="purple", size=11.0, bold=True, anchor="start")
    c.label(264.0, 0.5 * (y_hi + y_lo) + 26.0, "\\Delta E = 1.77\\times 10^{-25} J", color="purple", size=11.0, math=True, anchor="start")
    c.label(275.0, 424.0, "Classical \\lambda = 112 cm  (Exact quantum Fermi contact: 21.1 cm = \\lambda / 5.33)", color="ink", size=11.2, math=True, anchor="middle")

    info_card(c, 558.0, 56.0, 372.0, "Hyperfine Calculation", [
        ("Part (a) general U_{int}:", "-(\\mu_0/4\\pi r^3)[3(\\vec{m}_1 \\cdot \\hat{r})(\\vec{m}_2 \\cdot \\hat{r}) - \\vec{m}_1 \\cdot \\vec{m}_2]"),
        ("Part (b) \\vec{m} \\perp \\hat{r} at a_0:", "U_{int} = +(\\mu_0 / 4\\pi a_0^3) \\vec{m}_p \\cdot \\vec{m}_e"),
        ("Part (c) ground state:", "\\text{Anti-aligned } (\\vec{m}_p \\cdot \\vec{m}_e < 0)"),
        ("Part (d) splitting \\Delta E:", "1.77\\times 10^{-25} J = 1.11 \\mu eV"),
        ("Classical wavelength:", "\\lambda = hc/\\Delta E = 1.12 m = 112 cm"),
    ], row_h=58.0, eq_size=10.5)
    return c


# ===========================================================================
# 2023 NAO — P5: Quantum Tunneling & Solar Core Fusion (T5, C; Bucket A desc!)
# ===========================================================================

def nao2023_p5_sol() -> GGBCanvas:
    c = GGBCanvas(width=960, height=470, theme="ggb_match", title="USAAAO NAO 2023 P5 Solution — Proton–Proton Coulomb Barrier Tunneling Probability vs. Core Temperature")

    # Exact 1D tunneling model from part (f): P(T) = exp(-2 sqrt(2 m_p U_0)/hbar * (e^2/(4pi eps_0)) / ((3/2) k_B T))
    e_chg = 1.60217663e-19
    eps0 = 8.8541878e-12
    k_coul = e_chg ** 2 / (4.0 * math.pi * eps0)
    m_p = 1.67262e-27
    hbar = 1.05457e-34
    k_B = 1.38065e-23
    U0 = k_coul / 1.0e-15  # 2.307e-13 J
    alpha0 = math.sqrt(2.0 * m_p * U0) / hbar
    # exponent = 2 * alpha0 * k_coul / (1.5 * k_B * T) -> T_const = 2 * alpha0 * k_coul / (1.5 * k_B)
    T_const = 2.0 * alpha0 * k_coul / (1.5 * k_B)  # ~ 5.83e9 K!

    p1 = Plot2D(
        c, rect=(74, 56, 480, 345),
        xlim=(1.0e7, 1.0e10), ylim=(-100.0, 5.0),
        xlog=True,
        xlabel="Core Temperature  T  (K)",
        ylabel="log_{10} P_{tunnel}(T)",
        title="1D Coulomb Tunneling Steep Cliff (U_0 = 1.44 MeV, d = 1 fm)",
        xticks=[1e7, 1e8, 1e9, 1e10], yticks=[-100, -75, -50, -31, -10, 0],
        x_math=True, y_math=True,
    )
    Ts = np.logspace(7.25, 9.75, 110)
    logP = -(T_const / Ts) / math.log(10.0)
    p1.hline(-30.85, color="crimson", dash="5,4", width=1.6)
    p1.vline(5.57e9, color="amber", dash="4,4", width=1.6)
    p1.curve(Ts, np.maximum(logP, -100.0), color="blue", width=2.7)

    # Exact intersection at P = 1.4e-31 (logP = -30.85) -> T_quantum = 8.2e7 K
    T_q = T_const / math.log(1.0 / 1.4e-31)
    p1.marker(T_q, -30.85, label="T_{quantum} \\approx 8.2\\times 10^7 K", color="crimson", r=5.2, offset=(12, 20), math_label=True, label_size=10.4)
    p1.marker(5.57e9, 0.0, label="T_{classical} = 5.6\\times 10^9 K", color="amber", r=5.0, offset=(-14, 24), math_label=True, label_size=10.4)
    c.label(p1.tx(2.6e8), p1.ty(-23.0), "Required P_{fusion} \\approx 1.4\\times 10^{-31}", color="crimson", size=10.4, bold=True, math=True, anchor="start")
    c.label(p1.tx(1.8e7), p1.ty(-92.0), "Solar core T_c=1.5\\times 10^7 K (3D Gamow peak)", color="teal", size=9.8, math=True, anchor="start")

    info_card(c, 588.0, 56.0, 336.0, "Solar Core Tunneling", [
        ("Part (a) classical T_{cl}:", "e^2/(12\\pi\\varepsilon_0 k_B d) = 5.57\\times 10^9 K"),
        ("Part (b) de Broglie \\lambda_{dB}:", "h / \\sqrt{3 m_p k_B T_c} = 650 fm"),
        ("Part (c) wavevector k:", "\\text{Real outside; imaginary inside } (U_0 > E)"),
        ("Parts (d–e) \\Delta E & P_{fusion}:", "28.3 MeV;  P = R_f/R_c \\approx 1.4\\times 10^{-31}"),
        ("Part (f) 1D tunneling T_q:", "T_{quantum} \\approx 8.2\\times 10^7 K  (\\sim 0.01 T_{cl})"),
    ], row_h=58.0, eq_size=11.0)
    return c


# ===========================================================================
# 2023 NAO — P6: Into the Wilds: Miniature Solar System & Modified G' (T9, C)
# ===========================================================================

def nao2023_p6_sol() -> GGBCanvas:
    c = GGBCanvas(width=960, height=470, theme="ggb_match", title="USAAAO NAO 2023 P6 Solution — Kepler's Third Law Verification & Modified Gravity G'")

    a_km = np.array([5.1, 9.0, 12.1, 17.0, 20.3])
    t_min = np.array([1.0 + 51.0 / 60.0, 4.0 + 10.0 / 60.0, 6.0 + 38.0 / 60.0, 11.0 + 2.0 / 60.0, 14.0 + 46.0 / 60.0])
    k_mean = float(np.mean((t_min ** 2) / (a_km ** 3)))  # 0.02506 min^2/km^3

    p1 = Plot2D(
        c, rect=(74, 56, 480, 345),
        xlim=(3.5, 28.0), ylim=(1.0, 25.0),
        xlog=True, ylog=True,
        xlabel="Orbital Semi-Major Axis  a  (km)",
        ylabel="Orbital Period  t  (min)",
        title="Log–Log Kepler Test: t = 0.158 a^{3/2}  (Inverse-Square Confirmed)",
        xticks=[4, 6, 10, 15, 20], yticks=[1, 2, 5, 10, 20],
        x_math=True, y_math=True,
    )
    a_line = np.logspace(math.log10(4.0), math.log10(25.0), 80)
    p1.curve(a_line, np.sqrt(k_mean) * (a_line ** 1.5), color="blue", width=2.6)
    offsets = [(10, -14), (-14, 16), (10, -14), (-14, 16), (-14, 14)]
    for i, (av, tv, off) in enumerate(zip(a_km, t_min, offsets), start=1):
        p1.marker(float(av), float(tv), label=f"P{i}", color="crimson", r=5.0, offset=off, label_size=10.6)
    c.label(p1.tx(8.8), p1.ty(1.7), "Slope = 1.50 \\pm 0.02  \\implies  F \\propto r^{-2}", color="blue", size=11.0, bold=True, math=True, anchor="middle")
    c.label(p1.tx(8.8), p1.ty(1.22), "t^2/a^3 = 2.50\\times 10^{-2} min²/km³ (\\pm 3%)", color="teal", size=10.2, math=True, anchor="middle")

    info_card(c, 588.0, 56.0, 336.0, "Outer-Wilds Universe", [
        ("Part (a) force law:", "\\text{Inverse-square YES } (t^2/a^3 = const)"),
        ("Part (b) star G'M:", "4\\pi^2 / (9.00\\times 10^{-8}) = 4.39\\times 10^8 m³/s²"),
        ("Part (c) modified G' (P4):", "g r^2/m = 9.4\\times 10^{-6} m³/(kg·s²) (1.4\\times 10^5 G)"),
        ("Part (d) stellar mass M:", "G'M / G' = 4.7\\times 10^{13} kg"),
        ("Part (e) lifetime \\tau_★:", "\\tau_\\odot(M/M_\\odot)(L_\\odot/L_★) \\approx 3.1\\times 10^5 yr"),
    ], row_h=58.0, eq_size=10.9)
    return c


# ===========================================================================
# 2023 NAO — P8: Interstellar Comet 'Scratcher Crab' (T1, C; Bucket A desc!)
# ===========================================================================

def nao2023_p8_sol() -> GGBCanvas:
    c = GGBCanvas(width=960, height=470, theme="ggb_match", title="USAAAO NAO 2023 P8 Solution — Rectangular Hyperbola (e = √2) & Nodal Geometry of 'Scratcher Crab'")

    # Exact rectangular hyperbola: a = -1.00 AU, b = 1.00 AU, e = sqrt(2) = 1.4149, p = 1.001 AU
    # Put perihelion pointing straight DOWN-LEFT (or along +x for cleanest visual) — let's orient in orbital plane with:
    # Ascending node at +x (0 deg), descending node Upsilon at -x (180 deg), omega = 252.4 deg!
    # Wait: incoming radiant Altair is at omega_in = 117.4 deg, perihelion at omega = 252.4 deg, outgoing at omega_X = 27.3 deg!
    # Exact hyperbola branch: r(nu) = p / (1 + e cos nu), angle = omega + nu
    fx, fy = 266.0, 268.0
    sc = 72.0  # px per AU -> fits cleanly inside y in [60, 412]
    e = 1.4149
    p_au = 1.001
    om_rad = math.radians(252.36)

    c.label(266.0, 32.0, "Orbital Plane of 'Scratcher Crab' (a = -1 AU, e = \\sqrt{2}, \\Delta\\phi = 90°)", color="black", size=12.4, bold=True, math=True, anchor="middle", halo=False)

    # Line of nodes (Ascending node Omega = 180 deg on right, Descending node Upsilon on left)
    c.dashed((66.0, fy), (482.0, fy), color="teal", width=1.6, dash="5,4")
    c.label(486.0, fy + 4.0, "\\Omega (12^h)", color="teal", size=10.6, math=True, anchor="start")
    c.label(62.0, fy + 4.0, "\\Upsilon (0^h)", color="teal", size=10.6, math=True, anchor="end")

    nus = np.linspace(-math.radians(118.0), math.radians(118.0), 160)
    rs = p_au / (1.0 + e * np.cos(nus))
    pts = []
    for nv, rv in zip(nus, rs):
        ang = om_rad + nv
        px_v = fx + rv * sc * math.cos(ang)
        py_v = fy - rv * sc * math.sin(ang)
        if 56.0 <= px_v <= 515.0 and 58.0 <= py_v <= 410.0:
            pts.append((px_v, py_v))
    c.polyline(pts, stroke="blue", width=2.7)

    # Exact asymptote center at (-c_hyp, 0) along perihelion axis: c_hyp = |a|*e = 1.414 AU
    cx_h = fx - 1.414 * sc * math.cos(om_rad)
    cy_h = fy + 1.414 * sc * math.sin(om_rad)
    ang_in = math.radians(117.39)
    ang_out = math.radians(27.33)
    c.dashed((cx_h, cy_h), (cx_h + 124.0 * math.cos(ang_in), cy_h - 124.0 * math.sin(ang_in)), color="crimson", width=1.6, dash="4,4")
    c.dashed((cx_h, cy_h), (cx_h + 168.0 * math.cos(ang_out), cy_h - 168.0 * math.sin(ang_out)), color="purple", width=1.6, dash="4,4")
    c.right_angle((cx_h, cy_h), (cx_h + 36.0 * math.cos(ang_in), cy_h - 36.0 * math.sin(ang_in)), (cx_h + 36.0 * math.cos(ang_out), cy_h - 36.0 * math.sin(ang_out)), size=12.0)

    # Key points: Sun, Perihelion, Descending node (nu = 180 - 252.36 = -72.36 deg -> r = 0.701 AU at angle 180 deg)
    c.body(fx, fy, 11.0, kind="sun", label="Sun", label_offset=(18, -14))
    r_p = p_au / (1.0 + e)
    p_peri = (fx + r_p * sc * math.cos(om_rad), fy - r_p * sc * math.sin(om_rad))
    c.point(p_peri[0], p_peri[1], label="Perihelion (0.41 AU)", color="blue", r=4.6, offset=(-10, 22), avoid_collisions=False, label_size=10.3)
    r_desc = p_au / (1.0 + e * math.cos(math.radians(-72.36)))
    p_desc = (fx - r_desc * sc, fy)
    c.point(p_desc[0], p_desc[1], label="Node (0.70 AU)", color="crimson", r=4.8, offset=(-12, -16), anchor="end", avoid_collisions=False, label_size=10.3)
    c.label(144.0, 96.0, "Incoming from Altair", color="crimson", size=10.6, bold=True, anchor="middle")
    c.label(444.0, 152.0, "Exit (13^h48^m, +4°34')", color="purple", size=10.4, bold=True, math=True, anchor="middle")
    c.label(266.0, 434.0, "b = |a| = 1.00 AU  \\implies  90° deflection between asymptotes", color="ink", size=11.2, math=True, anchor="middle")

    info_card(c, 558.0, 56.0, 366.0, "Hyperbolic Elements", [
        ("Part (a) shape (a, e):", "a = -1.00 AU,   e = \\sqrt{1 + b^2/a^2} = 1.415"),
        ("Part (b) equatorial (\\Omega, i):", "\\Omega = 180° (12^h),   i = 9.98°"),
        ("Parts (c–d) \\Delta\\phi & \\omega:", "\\Delta\\phi = 270° (90°),   \\omega = 252.4°"),
        ("Part (e) exit radiant:", "\\alpha_X = 13^h 48^m,   \\delta_X = +4° 34'"),
        ("Part (f) node proper motion:", "\\mu_\\alpha = +0.082\"/s,   \\mu_\\delta = -0.015\"/s"),
    ], row_h=58.0, eq_size=11.2)
    return c


# ===========================================================================
# 2024 NAO — P1: Boomerang Nebula Adiabatic Cooling (T7, C)
# ===========================================================================

def nao2024_p1_sol() -> GGBCanvas:
    c = GGBCanvas(width=960, height=470, theme="ggb_match", title="USAAAO NAO 2024 P1 Solution — Boomerang Nebula Adiabatic Shell Cooling Below the 2.73 K CMB")

    p1 = Plot2D(
        c, rect=(74, 56, 480, 345),
        xlim=(30.0, 1.2e5), ylim=(0.05, 3.0e4),
        xlog=True, ylog=True,
        xlabel="Nebula Shell Radius  r  (AU)",
        ylabel="Gas Temperature  T  (K)",
        title="Constant-Thickness Shell (T \\propto r^{-4/3}) vs. Uniform Sphere (T \\propto r^{-2})",
        xticks=[50, 500, 5000, 50000], yticks=[0.1, 1.0, 10.0, 100.0, 1000.0, 10000.0],
        x_math=True, y_math=True,
    )
    rs = np.logspace(math.log10(50.0), math.log10(8.0e4), 100)
    T_shell = 10000.0 * ((rs / 50.0) ** (-4.0 / 3.0))
    T_sph = 10000.0 * ((rs / 50.0) ** (-2.0))
    p1.hline(2.73, color="teal", dash="5,4", width=1.8)
    p1.curve(rs, T_shell, color="blue", width=2.8)
    p1.curve(rs[T_sph >= 0.05], T_sph[T_sph >= 0.05], color="muted", width=1.8, dash="6,4")

    r_now = 63241.0
    T_now = 10000.0 * ((r_now / 50.0) ** (-4.0 / 3.0))  # 0.731 K
    p1.marker(50.0, 10000.0, label="Initial: 50 AU, 10^4 K", color="crimson", r=4.8, offset=(12, 16), math_label=True, label_size=10.3)
    p1.marker(r_now, T_now, label="Today (1 ly): 0.73 K", color="blue", r=5.2, offset=(-14, 18), label_size=10.5)
    c.label(p1.tx(320.0), p1.ty(4.4), "CMB Floor: T_{CMB} = 2.73 K", color="teal", size=10.4, bold=True, math=True, anchor="start")
    c.legend(302, 72, [("Shell V \\propto r² (T \\propto r^{-4/3})", "blue", None), ("Sphere V \\propto r³ (T \\propto r^{-2})", "muted", "6,4")], width=236, font_size=10.2)

    info_card(c, 588.0, 56.0, 336.0, "Adiabatic Shell Model", [
        ("Part (a) process:", "\\text{Adiabatic expansion } (\\delta Q = 0)"),
        ("Ideal gas (\\gamma = 5/3):", "P V^\\gamma = const \\implies T \\propto V^{-2/3}"),
        ("Part (b) thin shell scaling:", "V = 4\\pi r^2 \\Delta r \\propto r^2 \\implies T \\propto r^{-4/3}"),
        ("Expansion ratio (1 ly/50 AU):", "r / r_0 = 63,241 / 50 = 1265"),
        ("Part (c) final temperature:", "T = (10^4 K)(1265)^{-4/3} = 0.73 K (< T_{CMB})"),
    ], row_h=58.0, eq_size=11.0)
    return c


# ===========================================================================
# 2024 NAO — P2: Gegenschein Zodiacal Dust at Antisolar Point (T9, B, desc + sol)
# ===========================================================================

def nao2024_p2_desc() -> GGBCanvas:
    c = GGBCanvas(width=900, height=450, theme="ggb_match", title="USAAAO NAO 2024 P2 — Gegenschein Opposition Geometry at the Antisolar Point")
    y0 = 228.0
    x_s, x_e, x_d = 104.0, 294.0, 496.0
    c.dashed((52.0, y0), (546.0, y0), color="muted", width=1.5, dash="6,4")
    # 1" x 1" viewing cone from Earth toward antisolar dust band
    c.polygon([(x_e, y0), (x_d + 24.0, y0 - 52.0), (x_d + 24.0, y0 + 52.0)], stroke="blue", fill="sky", width=1.5, fill_opacity=0.14, layer="fills")
    # Dust cloud dots at R = 2.06 AU
    for dy in [-32, -16, 0, 18, 34]:
        for dx in [-10, 6, 18]:
            c.circle(x_d + dx, y0 + dy, 2.3, stroke="amber", fill="amber", width=0.8, layer="points")

    c.body(x_s, y0, 24.0, kind="sun", label="Sun", label_offset=(0, 44))
    c.body(x_e, y0, 12.0, kind="earth", label="Earth (Midnight)", label_offset=(0, 34))
    c.label(x_d, y0 - 72.0, "Antisolar Dust (1\" \\times 1\" patch)", color="blue", size=11.4, bold=True, math=True, anchor="middle")
    c.vector((x_s, 340.0), (x_e, 340.0), color="ink", width=1.6, double_arrow=True)
    c.label(0.5 * (x_s + x_e), 360.0, "1.00 AU", color="ink", size=11.4, anchor="middle")
    c.vector((x_e, 340.0), (x_d, 340.0), color="crimson", width=1.6, double_arrow=True)
    c.label(0.5 * (x_e + x_d), 360.0, "d = 1.06 AU", color="crimson", size=11.4, math=True, anchor="middle")
    c.vector((x_s, 392.0), (x_d, 392.0), color="teal", width=1.6, double_arrow=True)
    c.label(0.5 * (x_s + x_d), 412.0, "R = 2.06 AU", color="teal", size=11.6, bold=True, math=True, anchor="middle")

    info_card(c, 580.0, 74.0, 294.0, "Gegenschein Observations", [
        ("Surface brightness:", "m = 12 mag / arcsec²"),
        ("Heliocentric orbit:", "R = 2.06 AU (opposition)"),
        ("Dust grain radius:", "r_p = 1 cm = 0.01 m"),
        ("Dust Bond albedo:", "a = 0.14  (find N / arcsec²)"),
    ], row_h=56.0, eq_size=12.0)
    return c


def nao2024_p2_sol() -> GGBCanvas:
    c = GGBCanvas(width=960, height=470, theme="ggb_match", title="USAAAO NAO 2024 P2 Solution — Opposition Reflected Flux & Particle Angular Density")

    # Left panel: Single dust grain solar interception + isotropic back-reflection schematic + flux pipeline
    c.label(272.0, 34.0, "Opposition Reflection Pipeline (1\" \\times 1\" Solid Angle)", color="black", size=13.0, bold=True, math=True, anchor="middle", halo=False)
    y0 = 172.0
    c.body(86.0, y0, 22.0, kind="sun", label="Sun (L_\\odot)", label_offset=(0, 42))
    c.body(236.0, y0, 10.0, kind="earth", label="Earth", label_offset=(0, 28))
    # Solar ray bypassing Earth to hit a 1 cm grain at R = 2.06 AU
    c.vector((114.0, y0 - 24.0), (416.0, y0 - 24.0), color="amber", width=2.2, label="F_\\odot(2.06 AU) = 321 W/m²", label_pos=0.52, label_offset=(0, -14), label_size=10.6)
    c.circle(438.0, y0 - 24.0, 18.0, stroke="crimson", fill="red", width=2.2, fill_opacity=0.22, layer="points")
    c.label(438.0, y0 - 54.0, "Grain (r_p=1 cm, a=0.14)", color="crimson", size=10.6, bold=True, math=True, anchor="middle")
    c.vector((416.0, y0 + 8.0), (254.0, y0 + 8.0), color="blue", width=2.2, label="Reflected L_p = 0.0141 W", label_pos=0.50, label_offset=(0, 18), label_size=10.6)

    # Bottom visual ratio box comparing patch luminosity vs 1 grain
    draw_box(c, 58.0, 274.0, 452.0, 140.0, stroke="card_stroke", fill="card_fill", width=1.4, layer="fills")
    c.label(284.0, 300.0, "Flux-to-Particle Budget at d = 1.06 AU = 5.14\\times 10^{-6} pc", color="ink", size=11.6, bold=True, math=True, anchor="middle")
    c.label(284.0, 330.0, "Total patch luminosity (m = 12):  L = 1.37\\times 10^{11} W/arcsec²", color="blue", size=11.4, math=True, anchor="middle")
    c.label(284.0, 358.0, "Single-grain reflected power:  L_p = (L_\\odot/4\\pi R²)(a \\pi r_p²) = 0.0141 W", color="crimson", size=11.0, math=True, anchor="middle")
    c.label(284.0, 390.0, "Angular density:  N = L / L_p = 9.71\\times 10^{12} particles/arcsec²", color="purple", size=12.0, bold=True, math=True, anchor="middle")

    info_card(c, 558.0, 56.0, 366.0, "Photometric Steps", [
        ("Opposition distance d:", "d = 2.06 - 1.00 = 1.06 AU = 5.14\\times 10^{-6} pc"),
        ("Magnitude to luminosity:", "L = L_\\odot (d/10 pc)^2 10^{(4.83 - 12)/2.5}"),
        ("Patch power (1\" \\times 1\"):", "L = 1.37\\times 10^{11} W/arcsec²"),
        ("Single grain (1 cm, a=0.14):", "L_p = 0.0141 W/particle"),
        ("Gegenschein grain density:", "N = 9.71\\times 10^{12} particles/arcsec²"),
    ], row_h=58.0, eq_size=11.2)
    return c


# ===========================================================================
# 2024 NAO — P5: Neutrino Decoupling & Piecewise Friedmann Cosmology (T12, C)
# ===========================================================================

def nao2024_p5_sol() -> GGBCanvas:
    c = GGBCanvas(width=960, height=470, theme="ggb_match", title="USAAAO NAO 2024 P5 Solution — C¹-Matched Piecewise Radiation–Matter Scale Factor a(t)")

    t0 = 1.38e10 * 365.25 * 86400.0  # 4.355e17 s
    tr = 5.0e4 * 365.25 * 86400.0    # 1.578e12 s
    bm = (t0 + tr / 3.0) ** (-2.0 / 3.0)
    br = bm * ((4.0 / 3.0) ** (2.0 / 3.0)) * (tr ** (1.0 / 6.0))

    p1 = Plot2D(
        c, rect=(74, 56, 480, 345),
        xlim=(0.4, 2.0e18), ylim=(5.0e-11, 4.0),
        xlog=True, ylog=True,
        xlabel="Cosmic Time  t  (s)",
        ylabel="Scale Factor  a(t)",
        title="Continuous a(t) and H(t) Across Equality (t_r = 50 kyr)",
        xticks=[1.0, 1e6, 1e12, 1e18], yticks=[1e-10, 1e-7, 1e-4, 1e-1],
        x_math=True, y_math=True,
    )
    t_rad = np.logspace(0.0, math.log10(tr), 70)
    a_rad = br * np.sqrt(t_rad)
    t_mat = np.logspace(math.log10(tr), math.log10(t0), 70)
    a_mat = bm * ((t_mat + tr / 3.0) ** (2.0 / 3.0))
    # Naive unshifted t^(2/3) for contrast
    a_naive = (t_mat / t0) ** (2.0 / 3.0)

    p1.vline(tr, color="purple", dash="4,4", width=1.4)
    p1.curve(t_rad, a_rad, color="crimson", width=2.8)
    p1.curve(t_mat, a_mat, color="blue", width=2.8)
    p1.curve(t_mat, a_naive, color="muted", width=1.5, dash="4,4")

    a_1s = br * 1.0  # 2.275e-10
    a_eq = br * math.sqrt(tr)  # 2.86e-4
    p1.marker(1.0, a_1s, label="\\nu-decoupling: 1 s (1.2\\times 10^{10} K)", color="crimson", r=5.0, offset=(14, -22), math_label=True, label_size=10.0)
    p1.marker(tr, a_eq, label="Equality t_r=50 kyr", color="purple", r=4.8, offset=(-12, -20), math_label=True, label_size=10.2)
    p1.marker(t0, 1.0, label="Today (t_0, 2.73 K)", color="blue", r=4.8, offset=(-18, -14), math_label=True, label_size=10.2)
    c.label(p1.tx(3.0e5), p1.ty(2.0e-6), "a \\propto t^{1/2}", color="crimson", size=11.0, bold=True, math=True, anchor="middle")
    c.label(p1.tx(3.0e15), p1.ty(5.0e-3), "a \\propto (t+t_r/3)^{2/3}", color="blue", size=10.6, bold=True, math=True, anchor="middle")

    info_card(c, 588.0, 56.0, 336.0, "Piecewise Friedmann Model", [
        ("Part (a) densities:", "\\rho_m \\propto a^{-3},   \\rho_r \\propto a^{-4}"),
        ("Part (b) pure eras:", "a_r \\propto t^{1/2},   a_m \\propto t^{2/3}"),
        ("Part (c) C¹ time shift:", "t_* = -t_r/3  (H continuous at t_r)"),
        ("Part (d) normalization:", "b_m = (t_0 + t_r/3)^{-2/3}  [a(t_0)=1]"),
        ("Part (e) T_n at t_n=1 s:", "T_0 / a(1 s) = 1.2\\times 10^{10} K (1.0 MeV)"),
    ], row_h=58.0, eq_size=11.2)
    return c


# ===========================================================================
# 2024 NAO — P6: Spiff's Adventures: Limb Darkening, Tilted Ash & Transit (T9, C)
# ===========================================================================

def nao2024_p6_sol() -> GGBCanvas:
    c = GGBCanvas(width=960, height=470, theme="ggb_match", title="USAAAO NAO 2024 P6 Solution — Eddington Limb Darkening & Tilted Planet Ash Equilibrium")

    # Panel A: Exact Eddington grey-atmosphere limb-darkening curve I(0, mu)/I(0, 1) = (3/5) mu + 2/5 vs r/R_B = sqrt(1 - mu^2)
    p1 = Plot2D(
        c, rect=(74, 56, 480, 345),
        xlim=(0.0, 1.05), ylim=(0.0, 1.15),
        xlabel="Normalized Stellar Disk Radius  r / R_B = \\sqrt{1 - \\mu²}",
        ylabel="Relative Intensity  I(0, \\mu) / I(0, 1)",
        title="Eddington Grey-Atmosphere Limb Darkening (Center/Edge = 5/2)",
        xticks=[0.0, 0.2, 0.4, 0.6, 0.8, 1.0], yticks=[0.0, 0.2, 0.4, 0.6, 0.8, 1.0],
        x_math=True, y_math=True,
    )
    rs = np.linspace(0.0, 1.0, 120)
    mus = np.sqrt(np.maximum(0.0, 1.0 - rs ** 2))
    I_rel = 0.6 * mus + 0.4
    p1.fill_between(rs, np.zeros_like(rs), I_rel, fill="amber", fill_opacity=0.14)
    p1.curve(rs, I_rel, color="crimson", width=2.8)
    p1.hline(0.4, color="blue", dash="4,4", width=1.4)
    p1.marker(0.0, 1.0, label="Center (\\mu=1): 1.00", color="crimson", r=5.0, offset=(12, 16), math_label=True, label_size=10.4)
    p1.marker(1.0, 0.4, label="Limb (\\mu=0): 0.40", color="blue", r=5.0, offset=(-14, -18), math_label=True, label_size=10.4)
    c.label(p1.tx(0.46), p1.ty(0.22), "I(0,1) / I(0,0) = (5/4)/(1/2) = 5/2 = 2.5", color="ink", size=11.0, bold=True, math=True, anchor="middle")
    c.label(p1.tx(0.46), p1.ty(0.55), "Planet Ash: 60° tilt \\implies 3/4 sunlit area", color="teal", size=10.4, math=True, anchor="middle")

    info_card(c, 588.0, 56.0, 336.0, "Burner & Planet Ash", [
        ("Part (a) limb darkening:", "I_{center}/I_{edge} = 5/2 = 2.5"),
        ("Burner & Ash orbit:", "T_B = 5796 K,  P = 7.89 yr,  d = 3.96 AU"),
        ("Part (b) Ash equilibrium T:", "A_{emit}=3\\pi R_A^2 \\implies T_A = 151 K (too cold)"),
        ("Part (c) central transit:", "t_{tr} = 9.46\\times 10^4 s = 26.3 hr"),
        ("Part (d) at 100 pc (A=0.2):", "m_B = 10.01  (\\text{not naked-eye visible})"),
    ], row_h=58.0, eq_size=11.0)
    return c


# ===========================================================================
# 2024 NAO — P7: TESS Geostationary CCD SNR & Tree Light Curve (T3, C; Bucket A desc!)
# ===========================================================================

def nao2024_p7_sol() -> GGBCanvas:
    c = GGBCanvas(width=960, height=470, theme="ggb_match", title="USAAAO NAO 2024 P7 Solution — Geostationary CCD SNR(t) & Ground Background Saturation")

    P_sig = 563.8
    P_bg = 7.56e6
    D_dk = 1.1
    Nr2 = 81.0
    t_sat_no = 200000.0 / P_sig         # 354.8 s
    t_sat_bg = 200000.0 / (P_sig + P_bg) # 0.0264 s

    p1 = Plot2D(
        c, rect=(74, 56, 480, 345),
        xlim=(1.0e-3, 1.0e3), ylim=(5.0e-3, 1.0e3),
        xlog=True, ylog=True,
        xlabel="Exposure Time  t  (s)",
        ylabel="Single-Exposure SNR",
        title="CCD Signal-to-Noise Before 200,000 e⁻ Saturation Limit",
        xticks=[1e-3, 1e-2, 1e-1, 1.0, 10.0, 100.0], yticks=[1e-2, 1e-1, 1.0, 10.0, 100.0],
        x_math=True, y_math=True,
    )
    t1 = np.logspace(-3.0, math.log10(t_sat_no), 90)
    snr1 = (P_sig * t1) / np.sqrt((P_sig + D_dk) * t1 + Nr2)
    t2 = np.logspace(-3.0, math.log10(t_sat_bg), 50)
    snr2 = (P_sig * t2) / np.sqrt((P_sig + P_bg + D_dk) * t2 + Nr2)

    p1.vline(t_sat_no, color="blue", dash="4,4", width=1.4)
    p1.vline(t_sat_bg, color="crimson", dash="4,4", width=1.4)
    p1.curve(t1, snr1, color="blue", width=2.8)
    p1.curve(t2, snr2, color="crimson", width=2.8)
    p1.marker(t_sat_no, float(snr1[-1]), label="No bg: 355 s (SNR 447)", color="blue", r=5.0, offset=(-14, 18), label_size=10.2)
    p1.marker(t_sat_bg, float(snr2[-1]), label="Ground bg: 0.026 s (SNR 0.033)", color="crimson", r=5.0, offset=(12, -16), label_size=10.1)
    c.legend(88, 72, [("No ground background", "blue", None), ("With 20°C + reflected ground", "crimson", None)], width=264, font_size=10.2)

    info_card(c, 588.0, 56.0, 336.0, "TESS Stalking Telemetry", [
        ("Part (a) Matthew mag:", "L_{tot}=1524 W,  d=35.8 Mm \\implies m=13.56"),
        ("Part (b) ideal CCD limit:", "t = 354.8 s,   SNR_{max} = 446.7"),
        ("Part (c) ground bg limit:", "t = 0.0264 s,   SNR_{max} = 0.0332"),
        ("Parts (d–e) drift & speed:", "\\omega = 1.31\"/min,   v = 3.80 m/s"),
        ("Part (f) tree light curve:", "Spacing 50.2 m, width 6.8 m, 42.4% blocked"),
    ], row_h=58.0, eq_size=10.9)
    return c


# ===========================================================================
# 2025 NAO — P1: Tracking a Bootes Exoplanet via Kepler's Equation (T1, C; Bucket A desc!)
# ===========================================================================

def nao2025_p1_sol() -> GGBCanvas:
    c = GGBCanvas(width=960, height=470, theme="ggb_match", title="USAAAO NAO 2025 P1 Solution — Exact Face-On Orbit (a = 3.684 AU, e = 0.5) & Auxiliary Circle")

    a_au = 50.0 ** (1.0 / 3.0)  # 3.68403 AU
    e = 0.5
    sc = 46.0  # px per AU -> a = 169.5 px, c_f = 84.7 px
    cx, cy = 266.0, 240.0  # ellipse center
    fx, fy = cx + a_au * e * sc, cy  # Star at right focus so apastron is at left!

    c.label(266.0, 32.0, "Kepler Ellipse & Auxiliary Circle (a = 3.684 AU, e = 0.5)", color="black", size=12.8, bold=True, math=True, anchor="middle", halo=False)
    # Auxiliary circle of radius a centered at (cx, cy)
    c.circle(cx, cy, a_au * sc, stroke="muted", width=1.4, dash="5,4")
    orb = Orbit2D(c, fx=fx, fy=fy, a=a_au * sc, e=e, omega_deg=0.0)

    # Exact E1, E2, f1, f2
    E1 = math.acos((1.0 - 3.0 / a_au) / e)                  # 68.20 deg = 1.1903 rad
    E2 = 2.0 * math.pi - math.acos((1.0 - 4.0 / a_au) / e)  # 260.12 deg = 4.5400 rad
    # Swept sector from E1 through pi (apastron) to E2
    Es_arc = np.linspace(E1, E2, 70)
    poly_pts = [(fx, fy)] + [(cx + a_au * sc * math.cos(ev), cy - a_au * math.sqrt(1.0 - e ** 2) * sc * math.sin(ev)) for ev in Es_arc]
    c.polygon(poly_pts, stroke="none", fill="sky", fill_opacity=0.22, layer="fills")

    orb.draw(stroke="blue", width=2.6)
    c.dashed((cx - a_au * sc - 10.0, cy), (cx + a_au * sc + 10.0, cy), color="muted", width=1.3, dash="4,4")
    c.body(fx, fy, 11.0, kind="sun", label="Star (2 M_\\odot)", label_offset=(0, 26))

    p1_xy = (cx + a_au * sc * math.cos(E1), cy - a_au * math.sqrt(1.0 - e ** 2) * sc * math.sin(E1))
    p2_xy = (cx + a_au * sc * math.cos(E2), cy - a_au * math.sqrt(1.0 - e ** 2) * sc * math.sin(E2))
    q1_xy = (cx + a_au * sc * math.cos(E1), cy - a_au * sc * math.sin(E1))
    q2_xy = (cx + a_au * sc * math.cos(E2), cy - a_au * sc * math.sin(E2))
    c.dashed(p1_xy, q1_xy, color="teal", width=1.4, dash="3,3")
    c.dashed(p2_xy, q2_xy, color="teal", width=1.4, dash="3,3")
    c.segment((cx, cy), q1_xy, color="teal", width=1.5)
    c.segment((fx, fy), p1_xy, color="crimson", width=1.8)
    c.segment((fx, fy), p2_xy, color="purple", width=1.8)
    c.point(p1_xy[0], p1_xy[1], label="P_1 (3 AU, f_1=99.1°)", color="crimson", r=5.0, offset=(12, -14), math_label=True, avoid_collisions=False, label_size=10.2)
    c.point(p2_xy[0], p2_xy[1], label="P_2 (4 AU, f_2=231.8°)", color="purple", r=5.0, offset=(12, 16), math_label=True, avoid_collisions=False, label_size=10.2)
    c.point(cx - a_au * sc, cy, label="Apastron", color="blue", r=4.2, offset=(-8, -14), avoid_collisions=False, label_size=10.2)
    c.label(cx + 34.0, cy - 18.0, "E_1=68.2°", color="teal", size=10.0, math=True, anchor="start")
    c.label(266.0, 438.0, "Shaded sector swept across apastron:  \\Delta t = 3.427 yr (68.5% of T)", color="blue", size=11.2, bold=True, math=True, anchor="middle")

    info_card(c, 558.0, 56.0, 366.0, "Kepler's Equation Steps", [
        ("Step 1 — Semi-major axis:", "a = (M T^2)^{1/3} = 50^{1/3} = 3.684 AU"),
        ("Step 2 — True anomalies:", "f_1 = 99.09°,   f_2 = 231.79°"),
        ("Step 3 — Eccentric anom.:", "E_1 = 1.190 rad,   E_2 = 4.540 rad"),
        ("Step 4 — Mean anomalies:", "M_1 = 0.726 rad,   M_2 = 5.033 rad"),
        ("Shortest elapsed time:", "\\Delta t = (M_2 - M_1)/(2\\pi) \\times 5 yr = 3.427 yr"),
    ], row_h=58.0, eq_size=11.2)
    return c


# ===========================================================================
# 2025 NAO — P2: The Eye as a Camera: Shot-Noise Limiting Magnitude (T3, C)
# ===========================================================================

def nao2025_p2_sol() -> GGBCanvas:
    c = GGBCanvas(width=960, height=470, theme="ggb_match", title="USAAAO NAO 2025 P2 Solution — Human Eye Shot-Noise SNR vs. Apparent Stellar Magnitude")

    # Exact physics: D = 6 mm -> A = pi*(3e-3)^2, Q = 0.05, t = 0.030 s, lambda = 500 nm, F_sun = 500 W/m^2, m_sun = -26.7
    h_p, c_l = 6.62607e-34, 2.99792e8
    E_ph = h_p * c_l / 500.0e-9
    A_pup = math.pi * (3.0e-3) ** 2
    Q_eff, t_exp = 0.05, 0.030
    F_sun, m_sun = 500.0, -26.7

    ms = np.linspace(0.0, 9.5, 100)
    F_star = F_sun * (10.0 ** (-0.4 * (ms - m_sun)))
    n_det = (F_star * A_pup / E_ph) * Q_eff * t_exp
    snr = np.sqrt(n_det)
    m_lim = m_sun - 2.5 * math.log10((E_ph / (A_pup * Q_eff * t_exp)) / F_sun)  # 7.62 mag

    p1 = Plot2D(
        c, rect=(74, 56, 480, 345),
        xlim=(0.0, 9.5), ylim=(0.3, 60.0),
        ylog=True,
        xlabel="Apparent Stellar Magnitude  m",
        ylabel="Shot-Noise SNR = \\sqrt{I Q t}",
        title="Dark-Adapted Eye (D = 6 mm, Q = 5%, t = 30 ms) Detection Curve",
        xticks=[0, 2, 4, 6, 8], yticks=[0.5, 1.0, 5.0, 10.0, 50.0],
        x_math=True, y_math=True,
    )
    p1.fill_between([6.5, 7.0], [0.3, 0.3], [60.0, 60.0], fill="teal", fill_opacity=0.14)
    p1.hline(1.0, color="crimson", dash="5,4", width=1.8)
    p1.curve(ms, snr, color="blue", width=2.8)
    p1.marker(m_lim, 1.0, label="m_{limit} = 7.62 mag (SNR = 1)", color="crimson", r=5.2, offset=(-16, 22), math_label=True, label_size=10.4)
    p1.marker(4.13, 5.0, label="SNR = 5 (m = 4.1)", color="purple", r=4.6, offset=(12, -16), label_size=10.2)
    c.label(p1.tx(6.75), p1.ty(28.0), "Real eye", color="teal", size=9.8, bold=True, anchor="middle")
    c.label(p1.tx(6.75), p1.ty(16.0), "(6.5–7.0)", color="teal", size=9.6, anchor="middle")

    info_card(c, 588.0, 56.0, 336.0, "Eye-as-CCD Derivation", [
        ("Threshold rate (SNR = 1):", "I = 1/(Q t) = 667 photons/s"),
        ("Photon energy (500 nm):", "E_\\gamma = hc/\\lambda = 3.97\\times 10^{-19} J"),
        ("Pupil collecting area:", "A = \\pi(3 mm)^2 = 2.83\\times 10^{-5} m²"),
        ("Limiting flux F_{limit}:", "I E_\\gamma / A = 9.37\\times 10^{-12} W/m²"),
        ("Limiting magnitude:", "m_{lim} = -26.7 - 2.5 log(F_{lim}/F_\\odot) = 7.62"),
    ], row_h=58.0, eq_size=11.1)
    return c


# ===========================================================================
# 2025 NAO — P3: Solar Sailing to Jupiter (T2, C, desc + sol)
# ===========================================================================

def nao2025_p3_desc() -> GGBCanvas:
    c = GGBCanvas(width=900, height=450, theme="ggb_match", title="USAAAO NAO 2025 P3 — Solar Sail Radial Launch from Solar Surface to Jupiter")
    y0 = 228.0
    x_sun, x_sail, x_jup = 112.0, 294.0, 498.0
    c.dashed((x_sun, y0), (x_jup + 22.0, y0), color="muted", width=1.5, dash="6,4")
    c.body(x_sun, y0, 38.0, kind="sun", label="Sun (R_\\odot, L_\\odot)", label_offset=(0, 56))
    # Square sail shown edge-on / slightly tilted in 3D perspective
    c.polygon([(x_sail - 6.0, y0 - 54.0), (x_sail + 12.0, y0 - 40.0), (x_sail + 12.0, y0 + 54.0), (x_sail - 6.0, y0 + 40.0)], stroke="blue", fill="sky", width=2.4, fill_opacity=0.35)
    c.label(x_sail + 3.0, y0 - 68.0, "Sail (50 m \\times 50 m, 2 kg)", color="blue", size=11.4, bold=True, math=True, anchor="middle")
    # Radiation rays & opposing force vectors
    c.vector((x_sun + 46.0, y0 - 24.0), (x_sail - 14.0, y0 - 24.0), color="amber", width=2.0, label="85% refl., 15% abs.", label_pos=0.48, label_offset=(0, -14), label_size=10.2)
    c.vector((x_sail + 16.0, y0 - 10.0), (x_sail + 104.0, y0 - 10.0), color="crimson", width=2.6, label="F_{rad} \\propto r^{-2}", label_pos=0.72, label_offset=(0, -16), label_size=11.2)
    c.vector((x_sail - 10.0, y0 + 18.0), (x_sail - 76.0, y0 + 18.0), color="teal", width=2.4, label="F_{grav} \\propto r^{-2}", label_pos=0.55, label_offset=(0, 18), label_size=11.2)
    c.body(x_jup, y0, 15.0, kind="planet", label="Jupiter (5.2 AU)", label_offset=(0, 34))

    info_card(c, 580.0, 74.0, 294.0, "Solar Sail Parameters", [
        ("Square sail area:", "A = l^2 = (50 m)^2 = 2500 m²"),
        ("Sail mass & start:", "m = 2.0 kg,  r_0 = R_\\odot,  v_0 = 0"),
        ("Reflectivity / absorb.:", "\\eta = 85%  \\implies  (1 + \\eta) = 1.85"),
        ("Target distance:", "a_J = 5.2 AU = 1118 R_\\odot"),
    ], row_h=56.0, eq_size=11.8)
    return c


def nao2025_p3_sol() -> GGBCanvas:
    c = GGBCanvas(width=960, height=470, theme="ggb_match", title="USAAAO NAO 2025 P3 Solution — Radial Velocity Profile v(r) & Asymptotic Cruise to Jupiter")

    # Exact v(r) = sqrt(2k (1/R_sun - 1/r)), v_inf = 542.4 km/s
    R_sun = 6.957e8
    k_net = 1.023e20
    v_inf_kms = math.sqrt(2.0 * k_net / R_sun) / 1000.0  # 542.3 km/s

    p1 = Plot2D(
        c, rect=(74, 56, 480, 345),
        xlim=(1.0, 2000.0), ylim=(0.0, 620.0),
        xlog=True,
        xlabel="Heliocentric Distance  r / R_\\odot",
        ylabel="Radial Speed  v(r)  (km/s)",
        title="Rapid Solar Acceleration (r < 10 R_\\odot) \\to Constant Cruise",
        xticks=[1, 10, 100, 1000], yticks=[0, 100, 200, 300, 400, 500, 600],
        x_math=True, y_math=True,
    )
    us = np.logspace(0.0, math.log10(1118.0), 120)
    vs = v_inf_kms * np.sqrt(1.0 - 1.0 / us)
    p1.hline(v_inf_kms, color="crimson", dash="5,4", width=1.8)
    p1.vline(1118.0, color="teal", dash="4,4", width=1.5)
    p1.curve(us, vs, color="blue", width=2.8)
    p1.marker(10.0, v_inf_kms * math.sqrt(0.9), label="10 R_\\odot: 95% of v_\\infty", color="purple", r=4.8, offset=(12, 22), math_label=True, label_size=10.3)
    p1.marker(1118.0, v_inf_kms, label="Jupiter (1118 R_\\odot)", color="teal", r=5.0, offset=(-14, 24), math_label=True, label_size=10.3)
    c.label(p1.tx(45.0), p1.ty(575.0), "Terminal speed v_\\infty = 542 km/s", color="crimson", size=10.6, bold=True, math=True, anchor="start")
    c.label(p1.tx(120.0), p1.ty(140.0), "99% of journey at ~constant v_\\infty", color="blue", size=10.4, math=True, anchor="middle")

    info_card(c, 588.0, 56.0, 336.0, "Work–Energy Transit", [
        ("Radiation pressure:", "P_{rad} = (1+\\eta) L_\\odot / (4\\pi r^2 c)"),
        ("Net inverse-sq. coeff. k:", "2.35\\times 10^{20} - 1.33\\times 10^{20} = 1.02\\times 10^{20}"),
        ("Exact velocity v(r):", "\\sqrt{2k (1/R_\\odot - 1/r)}"),
        ("Asymptotic speed v_\\infty:", "\\sqrt{2k / R_\\odot} = 542 km/s"),
        ("Transit to 5.2 AU:", "\\Delta t \\approx a_J / v_\\infty = 16.6 days (exact 16.66 d)"),
    ], row_h=58.0, eq_size=11.0)
    return c


# ===========================================================================
# 2025 NAO — P4: Binary Neutron Star GW Inspiral (T8, C, desc + sol)
# ===========================================================================

def nao2025_p4_desc() -> GGBCanvas:
    c = GGBCanvas(width=900, height=450, theme="ggb_match", title="USAAAO NAO 2025 P4 — Equal-Mass Binary Neutron Star Circular Orbit & GW Radiation")
    cx, cy, R_px = 285.0, 228.0, 96.0
    # Radiating spiral quadrupole GW wavefronts
    for k_arm in [0, 1]:
        th = np.linspace(0.6, 3.6, 70)
        r_sp = 104.0 + 28.0 * th
        pts = [(cx + rv * math.cos(tv + k_arm * math.pi), cy - rv * math.sin(tv + k_arm * math.pi)) for rv, tv in zip(r_sp, th) if rv < 210.0]
        c.polyline(pts, stroke="purple", width=1.6, dash="5,4")

    c.circle(cx, cy, R_px, stroke="blue", width=2.2)
    c.dashed((cx - R_px, cy), (cx + R_px, cy), color="muted", width=1.5, dash="4,4")
    c.point(cx, cy, label="CM", color="black", r=3.8, offset=(0, 18), avoid_collisions=False, label_size=10.6)
    p1 = (cx + R_px, cy)
    p2 = (cx - R_px, cy)
    c.vector(p1, (p1[0], p1[1] - 66.0), color="crimson", width=2.3, label="v", label_pos=0.75, label_offset=(14, 0), label_size=12.0)
    c.vector(p2, (p2[0], p2[1] + 66.0), color="crimson", width=2.3, label="v", label_pos=0.75, label_offset=(-14, 0), label_size=12.0)
    c.circle(p1[0], p1[1], 10.0, stroke="blue", fill="sky", width=2.2, fill_opacity=0.28, layer="points")
    c.circle(p2[0], p2[1], 10.0, stroke="blue", fill="sky", width=2.2, fill_opacity=0.28, layer="points")
    c.label(p1[0] + 18.0, p1[1] + 18.0, "NS 1 (M)", color="blue", size=11.4, bold=True, anchor="start")
    c.label(p2[0] - 18.0, p2[1] - 14.0, "NS 2 (M)", color="blue", size=11.4, bold=True, anchor="end")
    c.label(cx + 0.5 * R_px, cy - 12.0, "R", color="ink", size=12.6, math=True, anchor="middle")
    c.label(cx, 412.0, "Separation a = 2R, quasi-circular inspiral", color="purple", size=11.6, math=True, anchor="middle")

    info_card(c, 580.0, 74.0, 294.0, "Binary Neutron Star Data", [
        ("Equal masses:", "M_1 = M_2 = M,  radius R"),
        ("Measured orbit:", "R = 0.750 AU,  P = 387 days"),
        ("GR prefactor (L_{GW}):", "2/5  (c and R same power)"),
        ("Newtonian energy:", "E = -G M^2 / (4 R)"),
    ], row_h=56.0, eq_size=11.8)
    return c


def nao2025_p4_sol() -> GGBCanvas:
    c = GGBCanvas(width=960, height=470, theme="ggb_match", title="USAAAO NAO 2025 P4 Solution — Gravitational-Wave Inspiral R(t)/R_0 = (1 - t/t_m)^(1/4) & Chirp")

    p1 = Plot2D(
        c, rect=(74, 56, 480, 345),
        xlim=(0.0, 1.04), ylim=(0.0, 3.2),
        xlabel="Normalized Time to Merger  t / t_m",
        ylabel="Normalized Ratio  (R/R_0  or  f_{GW}/f_0)",
        title="Adiabatic GW Inspiral & Frequency Chirp Runaway at t = t_m",
        xticks=[0.0, 0.2, 0.4, 0.6, 0.8, 1.0], yticks=[0.0, 0.5, 1.0, 1.5, 2.0, 2.5, 3.0],
        x_math=True, y_math=True,
    )
    tau = np.linspace(0.0, 0.9995, 160)
    r_rel = (1.0 - tau) ** 0.25
    tau_f = np.linspace(0.0, 0.955, 140)
    f_rel = (1.0 - tau_f) ** (-0.375)
    p1.vline(1.0, color="crimson", dash="4,4", width=1.6)
    p1.curve(tau, r_rel, color="blue", width=2.8)
    p1.curve(tau_f, f_rel, color="crimson", width=2.5, dash="6,4")
    p1.marker(1.0, 0.0, label="Merger (t_m = 2.39\\times 10^{17} yr)", color="crimson", r=5.0, offset=(-14, -22), math_label=True, label_size=10.3)
    c.legend(92, 72, [("Orbit radius R/R_0 = (1-t/t_m)^{1/4}", "blue", None), ("GW chirp freq f/f_0 = (1-t/t_m)^{-3/8}", "crimson", "6,4")], width=274, font_size=10.2)
    c.label(p1.tx(0.45), p1.ty(0.32), "At t = 0:  |P (dR/dt)/R| = 1.11\\times 10^{-18} \\ll 1", color="teal", size=10.4, bold=True, math=True, anchor="middle")

    info_card(c, 588.0, 56.0, 336.0, "GW Quadrupole Results", [
        ("Part (a) luminosity:", "L_{GW} = 2 G^4 M^5 / (5 R^5 c^5)"),
        ("Part (b) inspiral rate:", "dR/dt = -8 G^3 M^3 / (5 R^3 c^5)"),
        ("Part (c) NS mass (K3L):", "M = 16\\pi^2 R^3/(G P^2) = 1.50 M_\\odot"),
        ("Part (d) adiabatic ratio:", "(dR/dt)/(R/P) = -1.11\\times 10^{-18}"),
        ("Part (e) merger time t_m:", "5 c^5 R_0^4/(32 G^3 M^3) = 2.39\\times 10^{17} yr"),
    ], row_h=58.0, eq_size=11.0)
    return c


# ===========================================================================
# 2025 NAO — P6: Globular Cluster Virial Collapse & Metallicity (T10, C; Bucket A desc!)
# ===========================================================================

def nao2025_p6_sol() -> GGBCanvas:
    c = GGBCanvas(width=960, height=470, theme="ggb_match", title="USAAAO NAO 2025 P6 Solution — Energy-Conserving Virial Contraction (R_f = R_i/2) & Halo Cluster Diagnostics")

    # Left panel: Energy-conserving cold-collapse schematic (R_i = 26.9 pc -> R_f = 13.5 pc) + exact energy bar comparison
    c.label(272.0, 32.0, "Cold Virial Collapse (E_i = E_f  \\implies  R_f = R_i / 2)", color="black", size=12.8, bold=True, math=True, anchor="middle", halo=False)
    # Initial cluster sphere (dashed) & final virialized sphere (solid, half radius!)
    cx1, cy1, ri = 152.0, 174.0, 82.0
    cx2, cy2, rf = 398.0, 174.0, 41.0
    c.circle(cx1, cy1, ri, stroke="blue", fill="sky", width=2.0, dash="5,4", fill_opacity=0.14, layer="fills")
    c.circle(cx2, cy2, rf, stroke="crimson", fill="red", width=2.4, fill_opacity=0.22, layer="fills")
    # Scatter a few representative cluster stars deterministically
    rng = np.random.default_rng(2025)
    for ang, rad in zip(rng.uniform(0, 2 * math.pi, 18), rng.uniform(0.15, 0.85, 18)):
        c.circle(cx1 + rad * ri * math.cos(ang), cy1 + rad * ri * math.sin(ang), 2.0, stroke="blue", fill="blue", width=0.5, layer="points")
        c.circle(cx2 + rad * rf * math.cos(ang), cy2 + rad * rf * math.sin(ang), 2.0, stroke="crimson", fill="crimson", width=0.5, layer="points")
    c.vector((cx1 + ri + 14.0, cy1), (cx2 - rf - 14.0, cy2), color="purple", width=2.4, label="Virialize", label_pos=0.5, label_offset=(0, -14), label_size=10.8)
    c.label(cx1, cy1 + ri + 20.0, "Initial: R_i = 26.9 pc (v = 0)", color="blue", size=10.8, bold=True, math=True, anchor="middle")
    c.label(cx2, cy2 + ri + 20.0, "Final: R_f = 13.5 pc (v = 6.2 km/s)", color="crimson", size=10.8, bold=True, math=True, anchor="middle")

    # Energy bar chart at bottom left (in units of |E| = 3GM^2 / (5 R_i))
    y_zero = 352.0
    sc_e = 28.0  # px per unit |E|
    c.dashed((66.0, y_zero), (484.0, y_zero), color="ink", width=1.4, dash="4,3")
    c.label(62.0, y_zero + 4.0, "0", color="ink", size=10.4, anchor="end")
    bars = [
        (100.0, 0.0, "K_i=0", "muted"),
        (158.0, -1.0, "U_i=-|E|", "blue"),
        (216.0, -1.0, "E_i=-|E|", "purple"),
        (312.0, +1.0, "K_f=+|E|", "teal"),
        (370.0, -2.0, "U_f=-2|E|", "crimson"),
        (428.0, -1.0, "E_f=-|E|", "purple"),
    ]
    for bx, val, lbl, col in bars:
        if val > 0:
            draw_box(c, bx - 18.0, y_zero - val * sc_e, 36.0, val * sc_e, stroke=col, fill=col, width=1.5, fill_opacity=0.25)
            c.label(bx, y_zero - val * sc_e - 8.0, lbl, color=col, size=9.8, math=True, anchor="middle")
        elif val < 0:
            draw_box(c, bx - 18.0, y_zero, 36.0, -val * sc_e, stroke=col, fill=col, width=1.5, fill_opacity=0.25)
            c.label(bx, y_zero - val * sc_e + 14.0, lbl, color=col, size=9.8, math=True, anchor="middle")
        else:
            c.label(bx, y_zero - 10.0, lbl, color=col, size=9.8, math=True, anchor="middle")
    c.label(275.0, 440.0, "2 K_f + U_f = 0  \\implies  E_f = U_f/2 = U_i  \\implies  R_f = R_i/2", color="ink", size=11.0, math=True, anchor="middle")

    info_card(c, 558.0, 56.0, 366.0, "Globular Cluster Summary", [
        ("Part (a) distance & optics:", "d = 7.1 kpc,  \\theta = 3.1\",  D = 4 cm"),
        ("Part (b) virial radius:", "R_f = R_i / 2 = 13.5 pc"),
        ("Part (c) encounter time \\tau:", "v^3 / (4\\pi G^2 n m^2) \\approx 51 Gyr"),
        ("Part (d) solar mean mass \\mu:", "X+Y+Z=1,   \\mu_\\odot = 0.598"),
        ("Parts (e–f) [Fe/H] = -2.53:", "(N_{Fe}/N_H) \\approx 8.6\\times 10^{-8}; Pop II, 13–14 Gyr"),
    ], row_h=58.0, eq_size=11.0)
    return c


# ===========================================================================
# 2026 NAO — P1: A 'Gravitational Atom': Neutron-Electron Bohr Radius (T2, B)
# ===========================================================================

def nao2026_p1_sol() -> GGBCanvas:
    c = GGBCanvas(width=960, height=470, theme="ggb_match", title="USAAAO NAO 2026 P1 Solution — Gravitational Bohr Radius vs. Cosmic Length Scales (40 Orders of Magnitude)")

    # Top-left: Semiclassical Bohr orbit force balance inset
    cx, cy, r_orb = 178.0, 142.0, 62.0
    c.label(274.0, 32.0, "Gravitational Bohr Atom vs. Cosmic Length Scales", color="black", size=13.0, bold=True, anchor="middle", halo=False)
    c.circle(cx, cy, r_orb, stroke="blue", width=2.2, dash="5,4")
    c.circle(cx, cy, 11.0, stroke="ink", fill="card_fill", width=2.2, layer="points")
    c.label(cx, cy + 4.0, "n", color="black", size=11.5, bold=True, anchor="middle", halo=False)
    pe = (cx + r_orb, cy)
    c.circle(pe[0], pe[1], 7.0, stroke="crimson", fill="red", width=2.0, fill_opacity=0.28, layer="points")
    c.vector(pe, (pe[0], pe[1] - 46.0), color="crimson", width=2.2, label="v = \\hbar/(m_e r)", label_pos=0.85, label_offset=(12, -4), label_size=10.6)
    c.vector((pe[0] - 8.0, pe[1]), (cx + 16.0, cy), color="teal", width=2.0, label="F_g", label_pos=0.5, label_offset=(0, 16), label_size=11.0)
    c.label(402.0, 126.0, "F_g = G m_n m_e / r²", color="teal", size=11.4, math=True, anchor="middle")
    c.label(402.0, 154.0, "L = m_e v r = \\hbar", color="blue", size=11.4, math=True, anchor="middle")
    c.label(402.0, 184.0, "r_g = \\hbar² / (G m_n m_e²)", color="crimson", size=12.0, bold=True, math=True, anchor="middle")

    # Bottom-left: Exact logarithmic ruler from 10^-12 m to 10^30 m
    x_l, x_r, y_bar = 68.0, 514.0, 326.0
    c.segment((x_l, y_bar), (x_r, y_bar), color="ink", width=2.4)
    def lx(log_m: float) -> float:
        return x_l + ((log_m - (-12.0)) / (30.0 - (-12.0))) * (x_r - x_l)

    for exp_v in [-10, 0, 10, 20, 30]:
        xv = lx(float(exp_v))
        c.segment((xv, y_bar - 6.0), (xv, y_bar + 6.0), color="ink", width=1.6)
        c.label(xv, y_bar + 22.0, f"10^{{{exp_v}}} m", color="muted", size=9.8, math=True, anchor="middle")

    marks = [
        (math.log10(5.29e-11), "H Bohr a_0", "5.3\\times 10^{-11} m", "blue", -44.0),
        (math.log10(1.496e11), "1 AU", "1.5\\times 10^{11} m", "teal", -44.0),
        (math.log10(8.8e26), "Obs. Univ.", "8.8\\times 10^{26} m", "purple", -64.0),
        (math.log10(1.20e29), "Grav. Atom", "1.2\\times 10^{29} m", "crimson", 58.0),
    ]
    for lm, top_l, sub_l, col, dy in marks:
        xv = lx(lm)
        c.dashed((xv, y_bar), (xv, y_bar + dy * 0.72), color=col, width=1.6, dash="3,3")
        c.point(xv, y_bar, color=col, r=5.0)
        c.label(xv, y_bar + dy, top_l, color=col, size=10.6, bold=True, math=True, anchor="middle")
        c.label(xv, y_bar + dy + (14.0 if dy > 0 else -14.0), sub_l, color=col, size=9.6, math=True, anchor="middle")
    c.label(291.0, 430.0, "Ratio r_g / a_0 = F_{EM}/F_G = 2.3\\times 10^{39}  (130\\times observable Universe!)", color="crimson", size=11.0, bold=True, math=True, anchor="middle")

    info_card(c, 558.0, 56.0, 366.0, "Gravitational Bohr Atom", [
        ("Quantized angular mom.:", "L = m_e v r = \\hbar  \\implies  v = \\hbar/(m_e r)"),
        ("Centripetal gravity:", "G m_n m_e / r^2 = \\hbar^2 / (m_e r^3)"),
        ("Gravitational radius r:", "r = \\hbar^2 / (G m_n m_e^2)"),
        ("Numerical radius (SI):", "r = 1.2\\times 10^{29} m"),
        ("In light-years:", "r \\approx 1.3\\times 10^{13} ly (> 100\\times Universe)"),
    ], row_h=58.0, eq_size=11.4)
    return c


# ===========================================================================
# 2026 NAO — P2: Celestial Sphere: Night at the Observatory (T1, B, desc + sol)
# ===========================================================================

def nao2026_p2_desc() -> GGBCanvas:
    c = GGBCanvas(width=900, height=455, theme="ggb_match", title="USAAAO NAO 2026 P2 — Celestial Sphere Setup at Latitude φ = +42° N")
    sp = Sphere3D(c, cx=276.0, cy=234.0, radius=168.0, az_deg=-48.0, el_deg=18.0)
    sp.draw_outline(stroke="black", width=2.0)

    phi = math.radians(42.0)
    ncp = np.array([-math.cos(phi), 0.0, math.sin(phi)])
    zen = np.array([0.0, 0.0, 1.0])
    e_mer_eq = np.array([math.sin(phi), 0.0, math.cos(phi)])
    e_east = np.array([0.0, 1.0, 0.0])

    def eq_vec(H_deg: float, dec_deg: float) -> np.ndarray:
        H, d = math.radians(H_deg), math.radians(dec_deg)
        return math.cos(d) * (math.cos(H) * e_mer_eq - math.sin(H) * e_east) + math.sin(d) * ncp

    th = np.linspace(0.0, 2.0 * math.pi, 96)
    sp.draw_curve_3d(np.column_stack([np.cos(th), np.sin(th), np.zeros_like(th)]), color="teal", front_width=2.1, back_width=1.1, back_dash="4,4")
    sp.draw_curve_3d(np.column_stack([np.cos(th), np.zeros_like(th), np.sin(th)]), color="muted", front_width=1.6, back_width=1.0, back_dash="4,4")
    sp.draw_curve_3d(np.array([eq_vec(h, 0.0) for h in np.linspace(0, 360, 96)]), color="blue", front_width=2.1, back_width=1.1, back_dash="4,4")

    p_A = eq_vec(-22.5, 62.0)
    sp.point_3d(zen, label="Z", color="black", r=4.2, offset=(10, -10))
    sp.point_3d(ncp, label="NCP (\\phi=42°)", color="blue", r=4.6, offset=(-14, -10), math_label=True)
    sp.point_3d(p_A, label="Star A (\\delta=+62°)", color="crimson", r=5.4, offset=(14, -6), math_label=True)
    sp.point_3d(np.array([1.0, 0.0, 0.0]), label="S", color="teal", r=3.6, offset=(-12, 14))
    sp.point_3d(np.array([0.0, 1.0, 0.0]), label="E", color="teal", r=3.6, offset=(12, 12))
    sp.point_3d(np.array([-1.0, 0.0, 0.0]), label="N", color="teal", r=3.6, offset=(12, -10))

    info_card(c, 578.0, 68.0, 294.0, "Observatory Conditions", [
        ("Observer latitude:", "\\phi = +42.0° N  (no refr.)"),
        ("Star A coordinates:", "\\alpha = 6^h 40^m,  \\delta = +62.0°"),
        ("LST at 10:00 PM:", "LST = 5^h 10^m"),
        ("Star B & sidereal day:", "\\delta_B = +30.0°;  1 d_{sid} = 23^h56^m"),
    ], row_h=58.0, eq_size=11.6)
    return c


def nao2026_p2_sol() -> GGBCanvas:
    c = GGBCanvas(width=960, height=470, theme="ggb_match", title="USAAAO NAO 2026 P2 Solution — Astronomical Triangle P–Z–A & Star B Diurnal Arc")
    sp = Sphere3D(c, cx=262.0, cy=242.0, radius=168.0, az_deg=-48.0, el_deg=18.0)
    c.label(262.0, 32.0, "Astronomical Triangle P–Z–A & Star B (\\delta=+30°) Diurnal Arc", color="black", size=12.6, bold=True, math=True, anchor="middle", halo=False)
    sp.draw_outline(stroke="black", width=2.0)

    phi = math.radians(42.0)
    ncp = np.array([-math.cos(phi), 0.0, math.sin(phi)])
    zen = np.array([0.0, 0.0, 1.0])
    e_mer_eq = np.array([math.sin(phi), 0.0, math.cos(phi)])
    e_east = np.array([0.0, 1.0, 0.0])

    def eq_vec(H_deg: float, dec_deg: float) -> np.ndarray:
        H, d = math.radians(H_deg), math.radians(dec_deg)
        return math.cos(d) * (math.cos(H) * e_mer_eq - math.sin(H) * e_east) + math.sin(d) * ncp

    th = np.linspace(0.0, 2.0 * math.pi, 96)
    sp.draw_curve_3d(np.column_stack([np.cos(th), np.sin(th), np.zeros_like(th)]), color="teal", front_width=2.1, back_width=1.1, back_dash="4,4")
    sp.draw_curve_3d(np.array([eq_vec(h, 0.0) for h in np.linspace(0, 360, 96)]), color="muted", front_width=1.5, back_width=0.9, back_dash="4,4")

    # Star B diurnal circle (dec = +30 deg): above horizon for H in [-121.32, +121.32] deg!
    H0 = math.degrees(math.acos(-math.tan(phi) * math.tan(math.radians(30.0))))  # 121.32 deg
    sp.draw_curve_3d(np.array([eq_vec(h, 30.0) for h in np.linspace(-H0, H0, 72)]), color="purple", front_width=2.3, back_width=1.4, back_dash="4,4")
    sp.draw_curve_3d(np.array([eq_vec(h, 30.0) for h in np.linspace(H0, 360.0 - H0, 48)]), color="muted", front_width=1.0, back_width=0.8, back_dash="2,4")

    # Astronomical triangle P-Z-A (exact great-circle arcs!)
    p_A = eq_vec(-22.5, 62.0)
    sp.draw_geodesic_arc(ncp, zen, color="blue", front_width=2.5)
    sp.draw_geodesic_arc(ncp, p_A, color="crimson", front_width=2.5)
    sp.draw_geodesic_arc(zen, p_A, color="amber", front_width=2.5)

    sp.point_3d(zen, label="Z", color="black", r=4.2, offset=(10, -10))
    sp.point_3d(ncp, label="P", color="blue", r=4.6, offset=(-14, -10))
    sp.point_3d(p_A, label="A (h=65.9°)", color="crimson", r=5.2, offset=(14, -4), math_label=True)
    sp.point_3d(eq_vec(-H0, 30.0), label="B Rise", color="purple", r=4.4, offset=(10, 12))
    c.label(262.0, 434.0, "Triangle PZA: 90°-\\phi=48°, 90°-\\delta=28°, H=-22.5°  \\implies  h=65.9°", color="ink", size=11.0, math=True, anchor="middle")

    info_card(c, 558.0, 56.0, 366.0, "Observatory Night Results", [
        ("Part (a) hour angle H:", "5^h10^m - 6^h40^m = -1^h30^m (-22.5°, East)"),
        ("Part (b) Star A altitude:", "sin h = 0.9131  \\implies  h = 65.9°"),
        ("Part (c) clock to culm.:", "1.5 \\times 59^m50^s = 1^h 29^m 45^s"),
        ("Part (d) Star B semi-arc:", "cos H_0 = -tan42° tan30° \\implies H_0 = 8.088^h"),
        ("Star B clock time up:", "2 H_0 \\times 59^m50^s = 16^h 08^m"),
    ], row_h=58.0, eq_size=11.2)
    return c


# ===========================================================================
# 2026 NAO — P5: Enceladus Geysers: Escape, Bernoulli & Ice Overburden (T9, B; Bucket A desc!)
# ===========================================================================

def nao2026_p5_sol() -> GGBCanvas:
    c = GGBCanvas(width=960, height=470, theme="ggb_match", title="USAAAO NAO 2026 P5 Solution — Enceladus Subsurface Ocean Plume, Escape Hierarchy & Pressure Gap")

    # Left panel: Enceladus icy-shell + ocean cross-section & tiger-stripe geyser plume!
    cx, cy = 266.0, 354.0
    r_out, r_in = 178.0, 128.0  # schematic crust thickness for clear labeling (true H/R = 25/250 = 10%)
    c.label(266.0, 32.0, "Enceladus Cryovolcanic Plume Cross-Section & Escape Scale", color="black", size=12.8, bold=True, anchor="middle", halo=False)

    # Draw upper arc of Enceladus (icy crust + liquid ocean beneath)
    angs = np.linspace(math.radians(26.0), math.radians(154.0), 80)
    outer_arc = [(cx + r_out * math.cos(a), cy - r_out * math.sin(a)) for a in angs]
    inner_arc = [(cx + r_in * math.cos(a), cy - r_in * math.sin(a)) for a in reversed(angs)]
    c.polygon(outer_arc + inner_arc, stroke="blue", fill="sky", width=2.2, fill_opacity=0.25, layer="fills")
    # Subsurface ocean layer below r_in
    ocean_arc = [(cx + r_in * math.cos(a), cy - r_in * math.sin(a)) for a in angs]
    core_arc = [(cx + 82.0 * math.cos(a), cy - 82.0 * math.sin(a)) for a in reversed(angs)]
    c.polygon(ocean_arc + core_arc, stroke="teal", fill="teal", width=1.8, fill_opacity=0.18, layer="fills")

    # Vertical fissure conduit & erupting plume into vacuum
    y_surf = cy - r_out  # 176.0
    y_oc = cy - r_in     # 226.0
    draw_box(c, cx - 5.0, y_surf, 10.0, y_oc - y_surf, stroke="crimson", fill="bg", width=1.8, fill_opacity=1.0, layer="main")
    c.polygon([(cx - 5.0, y_surf), (cx - 56.0, 74.0), (cx + 56.0, 74.0), (cx + 5.0, y_surf)], stroke="none", fill="sky", fill_opacity=0.22, layer="fills")
    c.vector((cx, y_surf + 6.0), (cx, 84.0), color="crimson", width=2.8, label="v = 400 m/s", label_pos=0.65, label_offset=(14, 0), label_size=11.6)
    c.label(cx, 66.0, "Escapes Enceladus (> 235 m/s) \\to Bound to Saturn E Ring!", color="purple", size=10.8, bold=True, math=True, anchor="middle")

    # Layer labels & depth arrow
    c.vector((cx + 76.0, y_surf + 14.0), (cx + 76.0, y_oc + 14.0), color="ink", width=1.5, double_arrow=True)
    c.label(cx + 90.0, 0.5 * (y_surf + y_oc) + 18.0, "Ice H = 25 km", color="blue", size=10.8, bold=True, anchor="start")
    c.label(cx - 46.0, y_oc + 22.0, "Liquid Ocean", color="teal", size=10.8, bold=True, anchor="middle")
    c.label(cx - 46.0, y_oc + 38.0, "(v_0 = 0, P = ?)", color="teal", size=9.8, math=True, anchor="middle")

    # Bottom comparison banner: Pressure gap (33x!)
    draw_box(c, 62.0, 354.0, 412.0, 74.0, stroke="crimson", fill="card_fill", width=1.5, layer="fills")
    c.label(268.0, 380.0, "Bernoulli Required Pressure:  82.8 MPa", color="crimson", size=11.6, bold=True, anchor="middle")
    c.label(268.0, 408.0, "Ice Overburden \\rho_i g H = 2.53 MPa  (33\\times too small!)", color="blue", size=11.2, math=True, anchor="middle")

    info_card(c, 558.0, 56.0, 366.0, "Enceladus Plume Physics", [
        ("Enceladus escape speed:", "v_{esc,E} = \\sqrt{2gR} = 235 m/s (< 400)"),
        ("Saturn escape at 2.4\\times 10^8 m:", "v_{esc,S} = 17.8 km/s  (v_{orb} = 12.6 km/s)"),
        ("Plume fate (Part a):", "\\text{Escapes Enceladus; bound to Saturn (E ring)}"),
        ("Part (b) Bernoulli P:", "\\rho(v^2/2 + gH) = 8.28\\times 10^7 Pa (83 MPa)"),
        ("Part (c) ice overburden:", "P_{ice} = \\rho_i g H = 2.53 MPa (\\text{NOT enough})"),
    ], row_h=58.0, eq_size=11.0)
    return c


# ===========================================================================
# 2026 NAO — P7: Interstellar Flight Across Crux (T1, C, desc + sol)
# ===========================================================================

def nao2026_p7_desc() -> GGBCanvas:
    c = GGBCanvas(width=900, height=455, theme="ggb_match", title="USAAAO NAO 2026 P7 — Kirara's Interstellar Crux Itinerary & Acrux–Mimosa Triangle")
    # Clean Crux itinerary & 3D Earth-Acrux-Mimosa geometry (neutral: no solved theta/D_AM!)
    c.label(280.0, 34.0, "Interstellar Flight: Earth \\to Gacrux \\to Ginan \\to Acrux \\to Mimosa", color="black", size=12.2, bold=True, math=True, anchor="middle", halo=False)

    # Schematic Earth-Acrux-Mimosa triangle (angle slightly opened for clarity, labeled "theta (to find)")
    pE = (82.0, 268.0)
    pA = (446.0, 338.0)
    pM = (486.0, 146.0)
    pK = (0.5 * (pA[0] + pM[0]), 0.5 * (pA[1] + pM[1]))

    c.polygon([pE, pA, pM], stroke="blue", fill="sky", width=2.0, fill_opacity=0.08, layer="fills")
    c.segment(pA, pM, color="crimson", width=2.4)
    c.angle_arc(pE, pA, pM, r=66.0, label="\\theta", color="purple")
    c.body(pE[0], pE[1], 11.0, kind="earth", label="Earth", label_offset=(0, 28))
    c.point(pA[0], pA[1], label="Acrux (321 ly)", color="blue", r=5.4, offset=(-12, 22), avoid_collisions=False, label_size=11.0)
    c.point(pM[0], pM[1], label="Mimosa (352 ly, m=1.25)", color="crimson", r=5.4, offset=(-14, -18), anchor="end", avoid_collisions=False, label_size=10.8)
    c.point(pK[0], pK[1], label="Kirara (midpoint)", color="teal", r=4.8, offset=(-16, 4), anchor="end", avoid_collisions=False, label_size=10.8)
    c.label(256.0, 326.0, "d_A = 321 ly", color="blue", size=11.0, math=True, anchor="middle")
    c.label(268.0, 188.0, "d_M = 352 ly", color="crimson", size=11.0, math=True, anchor="middle")
    c.label(280.0, 412.0, "Also: Gacrux rocket burn (a), Ginan escape (b), Acrux free-fall (c)", color="muted", size=10.6, anchor="middle")

    info_card(c, 578.0, 68.0, 294.0, "Crux Mission Givens", [
        ("Leg 1 (Gacrux burn):", "\\Delta v=20.6, v_e=10 km/s, m_f=1.2\\times 10^5 kg"),
        ("Leg 2 (Ginan exoplanet):", "1.5 M_\\odot at 10 AU; 2 M_\\oplus, 1.2 R_\\oplus"),
        ("Leg 3 (Acrux Aa fall):", "t_{ff}(R) = 24.0 hr \\to find t_{ff}(2R)"),
        ("Leg 4 (Acrux–Mimosa):", "\\alpha, \\delta, d_A=321 ly, d_M=352 ly"),
    ], row_h=58.0, eq_size=11.0)
    return c


def nao2026_p7_sol() -> GGBCanvas:
    c = GGBCanvas(width=960, height=470, theme="ggb_match", title="USAAAO NAO 2026 P7 Solution — Patched-Conic Ginan Escape & Exact Acrux–Mimosa 3D Geometry")

    # Top-left Panel A1: Patched-conic prograde escape at Ginan (b)
    c.label(272.0, 30.0, "Part (b): Prograde Patched-Conic Escape at Ginan (10 AU)", color="black", size=12.0, bold=True, anchor="middle", halo=False)
    draw_box(c, 58.0, 44.0, 456.0, 166.0, stroke="card_stroke", fill="card_fill", width=1.3, layer="fills")
    c.body(114.0, 128.0, 16.0, kind="sun", label="Ginan (1.5 M_\\odot)", label_offset=(0, 34))
    c.body(262.0, 128.0, 13.0, kind="earth", label="Planet (2 M_\\oplus)", label_offset=(0, 30))
    c.dashed((132.0, 128.0), (246.0, 128.0), color="muted", width=1.4, dash="4,4")
    c.label(190.0, 118.0, "10 AU", color="muted", size=10.0, anchor="middle")
    c.vector((262.0, 112.0), (262.0, 58.0), color="blue", width=2.2, label="v_{orb}=11.54 km/s", label_pos=0.72, label_offset=(14, 2), label_size=10.2)
    c.vector((276.0, 112.0), (276.0, 74.0), color="crimson", width=2.2, label="+v_\\infty = 4.78", label_pos=0.55, label_offset=(12, 8), label_size=10.0)
    c.label(402.0, 142.0, "v_{esc,p} = 14.44 km/s", color="teal", size=10.6, math=True, anchor="middle")
    c.label(402.0, 168.0, "\\Delta v = \\sqrt{v_\\infty^2 + v_{esc,p}^2} = 15.2 km/s", color="crimson", size=11.0, bold=True, math=True, anchor="middle")

    # Bottom-left Panel A2: Exact 3D Acrux-Mimosa triangle (d)
    c.label(272.0, 234.0, "Part (d): 3D Law of Cosines (\\theta = 4.25°, D_{AM} = 39.8 ly)", color="black", size=12.0, bold=True, math=True, anchor="middle", halo=False)
    pE = (76.0, 344.0)
    pA = (412.0, 412.0)
    pM = (446.0, 272.0)
    pK = (0.5 * (pA[0] + pM[0]), 0.5 * (pA[1] + pM[1]))
    c.polygon([pE, pA, pM], stroke="blue", fill="sky", width=1.8, fill_opacity=0.10, layer="fills")
    c.segment(pA, pM, color="crimson", width=2.5)
    c.angle_arc(pE, pA, pM, r=60.0, label="4.25°", color="purple")
    c.body(pE[0], pE[1], 9.0, kind="earth", label="Earth", label_offset=(0, 24))
    c.point(pA[0], pA[1], label="Acrux (321 ly)", color="blue", r=4.8, offset=(-10, 18), avoid_collisions=False, label_size=10.4)
    c.point(pM[0], pM[1], label="Mimosa (352 ly)", color="crimson", r=4.8, offset=(-14, -12), anchor="end", avoid_collisions=False, label_size=10.4)
    c.point(pK[0], pK[1], label="K (d_K=19.9 ly)", color="teal", r=4.8, offset=(12, 4), math_label=True, avoid_collisions=False, label_size=10.4)
    c.label(238.0, 448.0, "m_{obs} = 1.25 - 5 log(352/19.9) = -4.99", color="purple", size=10.8, bold=True, math=True, anchor="middle")

    info_card(c, 558.0, 56.0, 366.0, "Crux Interstellar Results", [
        ("Part (a) rocket fuel mass:", "m_f(e^{2.06} - 1) = 8.22\\times 10^5 kg"),
        ("Part (b) Ginan escape \\Delta v:", "\\sqrt{4.78^2 + 14.44^2} = 15.2 km/s"),
        ("Part (c) free-fall at 2R:", "24.0 hr \\times 2^{3/2} = 67.9 hours"),
        ("Part (d) Acrux–Mimosa:", "\\theta = 4.25° \\implies D_{AM} = 39.8 ly"),
        ("Midpoint apparent mag:", "m_{obs} = -4.99  (-4.89 w/ 4.4°)"),
    ], row_h=58.0, eq_size=11.3)
    return c


# ===========================================================================
# 2026 NAO — P8: Watch Out! Special Relativity & Collision (T2, C, desc + sol)
# ===========================================================================

def nao2026_p8_desc() -> GGBCanvas:
    c = GGBCanvas(width=900, height=450, theme="ggb_match", title="USAAAO NAO 2026 P8 — Relativistic Laser Warning & Asteroid–Ship A Collision Setup")
    y0 = 228.0
    c.vector((56.0, y0), (558.0, y0), color="ink", width=1.8, label="+x (F_0)", label_pos=0.96, label_offset=(-8, 22), label_size=11.0)
    c.label(294.0, 42.0, "Initial Configuration in Ship A's Rest Frame F_0 (S)", color="black", size=13.2, bold=True, math=True, anchor="middle", halo=False)

    # Asteroid (5m) at left moving +0.5c -> Ship A (m) at origin (rest) -> Ship B moving +0.4c sending red laser back to A
    x_ast, x_A, x_B = 112.0, 294.0, 474.0
    c.circle(x_ast, y0, 18.0, stroke="amber", fill="gold_fill", width=2.3, layer="points")
    c.label(x_ast, y0 - 30.0, "Asteroid (5m)", color="amber", size=11.4, bold=True, anchor="middle")
    c.vector((x_ast + 20.0, y0 - 8.0), (x_ast + 98.0, y0 - 8.0), color="amber", width=2.5, label="+0.5 c", label_pos=0.55, label_offset=(0, -14), label_size=11.4)

    draw_box(c, x_A - 14.0, y0 - 14.0, 28.0, 28.0, stroke="blue", fill="sky", width=2.4, fill_opacity=0.25, layer="points")
    c.label(x_A, y0 - 28.0, "Ship A (m)", color="blue", size=11.4, bold=True, anchor="middle")
    c.label(x_A, y0 + 34.0, "At rest (x = 0)", color="blue", size=10.4, anchor="middle")

    draw_box(c, x_B - 14.0, y0 - 14.0, 28.0, 28.0, stroke="teal", fill="teal", width=2.4, fill_opacity=0.22, layer="points")
    c.label(x_B, y0 - 28.0, "Ship B", color="teal", size=11.4, bold=True, anchor="middle")
    c.vector((x_B + 18.0, y0 - 8.0), (x_B + 74.0, y0 - 8.0), color="teal", width=2.4, label="+0.4 c", label_pos=0.55, label_offset=(0, -14), label_size=11.4)

    # Red warning laser pulse propagating from B back toward A (-x)
    c.vector((x_B - 20.0, y0 + 26.0), (x_A + 22.0, y0 + 26.0), color="crimson", width=2.5, label="Red laser (\\lambda=700 nm, \\Delta t_0, P)", label_pos=0.50, label_offset=(0, 20), label_size=10.6)
    c.label(294.0, 386.0, "Asteroid hits Ship A inelastically  \\to  find M, v_0 (F_0) and M', v_0' (B's frame)", color="ink", size=11.0, math=True, anchor="middle")

    info_card(c, 580.0, 68.0, 294.0, "Relativity Parameters", [
        ("Relative recession:", "v = \\beta c = 0.4 c"),
        ("B warning laser:", "\\lambda = 700 nm (red), \\Delta t_0, P"),
        ("Asteroid mass & speed:", "5m \\text{ at } +0.5 c \\text{ in } F_0"),
        ("Ship A mass:", "m \\text{ at rest in } F_0"),
    ], row_h=58.0, eq_size=11.8)
    return c


def nao2026_p8_sol() -> GGBCanvas:
    c = GGBCanvas(width=960, height=470, theme="ggb_match", title="USAAAO NAO 2026 P8 Solution — Exact Minkowski Spacetime Diagram (β = 0.4) & Relativistic Doppler Shift")

    # Exact Minkowski spacetime diagram in Frame S (Ship A's rest frame), beta = 0.4, gamma = 1/sqrt(0.84) = 1.0911
    p1 = Plot2D(
        c, rect=(74, 56, 480, 345),
        xlim=(-0.35, 2.2), ylim=(0.0, 4.4),
        xlabel="Position in Ship A's Frame  x  (c \\Delta t_0)",
        ylabel="Time in Ship A's Frame  c t  (c \\Delta t_0)",
        title="Spacetime Derivation of \\Delta t_2 = \\Delta t_0 \\sqrt{(1+\\beta)/(1-\\beta)} (\\beta=0.4)",
        xticks=[0.0, 0.5, 1.0, 1.5, 2.0], yticks=[0.0, 1.0, 2.0, 3.0, 4.0],
        x_math=True, y_math=True,
    )
    beta = 0.4
    gam = 1.0 / math.sqrt(1.0 - beta ** 2)  # 1.0911
    t_emit1 = 1.15
    t_emit2 = t_emit1 + gam  # 2.2411 (emission interval Delta t_1 = gamma Delta t_0!)
    x_emit1 = beta * t_emit1  # 0.46
    x_emit2 = beta * t_emit2  # 0.8964
    t_rec1 = t_emit1 + x_emit1  # 1.61
    t_rec2 = t_emit2 + x_emit2  # 3.1375 (received interval Delta t_2 = 1.5275 = sqrt(7/3)!)

    # Worldlines: Ship A (x=0), Ship B (x=0.4 t), Merged asteroid+A after t=0? Keep clean: Ship A + Ship B + light rays!
    ts_wl = np.linspace(0.0, 4.2, 40)
    p1.curve(np.zeros_like(ts_wl), ts_wl, color="blue", width=2.8)
    p1.curve(beta * ts_wl, ts_wl, color="teal", width=2.8)
    # Two light rays (slope -1) from B to A
    p1.curve([x_emit1, 0.0], [t_emit1, t_rec1], color="crimson", width=2.2, dash="5,3")
    p1.curve([x_emit2, 0.0], [t_emit2, t_rec2], color="crimson", width=2.2, dash="5,3")
    # Horizontal dashed ticks showing Delta t_1 on B vs Delta t_2 on A
    c.dashed(p1.pt(x_emit1, t_emit1), p1.pt(1.55, t_emit1), color="muted", width=1.2, dash="3,3")
    c.dashed(p1.pt(x_emit2, t_emit2), p1.pt(1.55, t_emit2), color="muted", width=1.2, dash="3,3")
    c.vector(p1.pt(1.52, t_emit1), p1.pt(1.52, t_emit2), color="teal", width=1.8, double_arrow=True)
    c.label(p1.tx(1.58), p1.ty(0.5 * (t_emit1 + t_emit2)), "\\Delta t_1 = \\gamma\\Delta t_0", color="teal", size=10.4, bold=True, math=True, anchor="start")
    c.vector(p1.pt(-0.18, t_rec1), p1.pt(-0.18, t_rec2), color="crimson", width=1.8, double_arrow=True)
    c.label(p1.tx(-0.20), p1.ty(0.5 * (t_rec1 + t_rec2)), "\\Delta t_2", color="crimson", size=10.6, bold=True, math=True, anchor="end")

    p1.marker(x_emit1, t_emit1, color="teal", r=4.4)
    p1.marker(x_emit2, t_emit2, color="teal", r=4.4)
    p1.marker(0.0, t_rec1, color="crimson", r=4.4)
    p1.marker(0.0, t_rec2, color="crimson", r=4.4)
    c.label(p1.tx(0.06), p1.ty(4.02), "Ship A (x=0)", color="blue", size=10.4, bold=True, anchor="start")
    c.label(p1.tx(1.68), p1.ty(3.88), "Ship B (x=0.4 ct)", color="teal", size=10.4, bold=True, anchor="middle")
    c.label(p1.tx(1.05), p1.ty(0.36), "Light rays (slope -1):  \\Delta t_2/\\Delta t_0 = \\sqrt{7/3} = 1.528", color="crimson", size=10.2, math=True, anchor="middle")

    info_card(c, 588.0, 56.0, 336.0, "Relativity & Collision", [
        ("Part (c) Doppler (\\beta=0.4):", "\\lambda' = 1069 nm (IR);  \\lambda_2 = 458 nm (Blue)"),
        ("Part (c) received power:", "P'/P = (1-\\beta)/(1+\\beta) = 3/7"),
        ("Part (d) initial (F_0):", "p_i = 2.887 mc,   E_i = 6.774 mc²"),
        ("Part (e) inelastic merger:", "v_0 = 0.426 c,   M = 6.13 m (> 6m)"),
        ("Part (f) in B's frame:", "M' = 6.13 m,   v_0' = +0.0316 c (toward B)"),
    ], row_h=58.0, eq_size=10.9)
    return c


# Complete Wave F3A Registry — 67 SVGs (16 _desc.svg + 51 _sol.svg) across USAAAO NAO 2020–2026
GENERATORS: list[tuple[str, callable]] = [
    # 2020 (13 SVGs: 2 desc + 11 sol)
    ("p1_usaaao_nao_2020_desc.svg", nao2020_p1_desc),
    ("p1_usaaao_nao_2020_sol.svg", nao2020_p1_sol),
    ("p2_usaaao_nao_2020_sol.svg", nao2020_p2_sol),
    ("p3_usaaao_nao_2020_sol.svg", nao2020_p3_sol),
    ("p4_usaaao_nao_2020_sol.svg", nao2020_p4_sol),
    ("p5_usaaao_nao_2020_sol.svg", nao2020_p5_sol),
    ("p6_usaaao_nao_2020_desc.svg", nao2020_p6_desc),
    ("p6_usaaao_nao_2020_sol.svg", nao2020_p6_sol),
    ("p7_usaaao_nao_2020_sol.svg", nao2020_p7_sol),
    ("p9_usaaao_nao_2020_sol.svg", nao2020_p9_sol),
    ("p10_usaaao_nao_2020_sol.svg", nao2020_p10_sol),
    ("p11_usaaao_nao_2020_sol.svg", nao2020_p11_sol),
    ("p12_usaaao_nao_2020_sol.svg", nao2020_p12_sol),
    # 2021 (13 SVGs: 3 desc + 10 sol)
    ("p1_usaaao_nao_2021_sol.svg", nao2021_p1_sol),
    ("p2_usaaao_nao_2021_sol.svg", nao2021_p2_sol),
    ("p3_usaaao_nao_2021_sol.svg", nao2021_p3_sol),
    ("p4_usaaao_nao_2021_desc.svg", nao2021_p4_desc),
    ("p4_usaaao_nao_2021_sol.svg", nao2021_p4_sol),
    ("p5_usaaao_nao_2021_sol.svg", nao2021_p5_sol),
    ("p6_usaaao_nao_2021_sol.svg", nao2021_p6_sol),
    ("p7_usaaao_nao_2021_sol.svg", nao2021_p7_sol),
    ("p8_usaaao_nao_2021_desc.svg", nao2021_p8_desc),
    ("p8_usaaao_nao_2021_sol.svg", nao2021_p8_sol),
    ("p9_usaaao_nao_2021_sol.svg", nao2021_p9_sol),
    ("p10_usaaao_nao_2021_desc.svg", nao2021_p10_desc),
    ("p10_usaaao_nao_2021_sol.svg", nao2021_p10_sol),
    # 2022 (12 SVGs: 4 desc + 8 sol)
    ("p1_usaaao_nao_2022_sol.svg", nao2022_p1_sol),
    ("p2_usaaao_nao_2022_sol.svg", nao2022_p2_sol),
    ("p3_usaaao_nao_2022_sol.svg", nao2022_p3_sol),
    ("p4_usaaao_nao_2022_desc.svg", nao2022_p4_desc),
    ("p4_usaaao_nao_2022_sol.svg", nao2022_p4_sol),
    ("p5_usaaao_nao_2022_sol.svg", nao2022_p5_sol),
    ("p6_usaaao_nao_2022_desc.svg", nao2022_p6_desc),
    ("p6_usaaao_nao_2022_sol.svg", nao2022_p6_sol),
    ("p7_usaaao_nao_2022_desc.svg", nao2022_p7_desc),
    ("p7_usaaao_nao_2022_sol.svg", nao2022_p7_sol),
    ("p8_usaaao_nao_2022_desc.svg", nao2022_p8_desc),
    ("p8_usaaao_nao_2022_sol.svg", nao2022_p8_sol),
    # 2023 (8 SVGs: 1 desc + 7 sol)
    ("p1_usaaao_nao_2023_sol.svg", nao2023_p1_sol),
    ("p2_usaaao_nao_2023_sol.svg", nao2023_p2_sol),
    ("p3_usaaao_nao_2023_sol.svg", nao2023_p3_sol),
    ("p4_usaaao_nao_2023_desc.svg", nao2023_p4_desc),
    ("p4_usaaao_nao_2023_sol.svg", nao2023_p4_sol),
    ("p5_usaaao_nao_2023_sol.svg", nao2023_p5_sol),
    ("p6_usaaao_nao_2023_sol.svg", nao2023_p6_sol),
    ("p8_usaaao_nao_2023_sol.svg", nao2023_p8_sol),
    # 2024 (6 SVGs: 1 desc + 5 sol)
    ("p1_usaaao_nao_2024_sol.svg", nao2024_p1_sol),
    ("p2_usaaao_nao_2024_desc.svg", nao2024_p2_desc),
    ("p2_usaaao_nao_2024_sol.svg", nao2024_p2_sol),
    ("p5_usaaao_nao_2024_sol.svg", nao2024_p5_sol),
    ("p6_usaaao_nao_2024_sol.svg", nao2024_p6_sol),
    ("p7_usaaao_nao_2024_sol.svg", nao2024_p7_sol),
    # 2025 (7 SVGs: 2 desc + 5 sol)
    ("p1_usaaao_nao_2025_sol.svg", nao2025_p1_sol),
    ("p2_usaaao_nao_2025_sol.svg", nao2025_p2_sol),
    ("p3_usaaao_nao_2025_desc.svg", nao2025_p3_desc),
    ("p3_usaaao_nao_2025_sol.svg", nao2025_p3_sol),
    ("p4_usaaao_nao_2025_desc.svg", nao2025_p4_desc),
    ("p4_usaaao_nao_2025_sol.svg", nao2025_p4_sol),
    ("p6_usaaao_nao_2025_sol.svg", nao2025_p6_sol),
    # 2026 (8 SVGs: 3 desc + 5 sol)
    ("p1_usaaao_nao_2026_sol.svg", nao2026_p1_sol),
    ("p2_usaaao_nao_2026_desc.svg", nao2026_p2_desc),
    ("p2_usaaao_nao_2026_sol.svg", nao2026_p2_sol),
    ("p5_usaaao_nao_2026_sol.svg", nao2026_p5_sol),
    ("p7_usaaao_nao_2026_desc.svg", nao2026_p7_desc),
    ("p7_usaaao_nao_2026_sol.svg", nao2026_p7_sol),
    ("p8_usaaao_nao_2026_desc.svg", nao2026_p8_desc),
    ("p8_usaaao_nao_2026_sol.svg", nao2026_p8_sol),
]


def main() -> int:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    for fname, fn in GENERATORS:
        canvas = fn()
        out_p = OUT_DIR / fname
        canvas.save(out_p)
        print(f"Generated {out_p.relative_to(REPO_ROOT)} ({out_p.stat().st_size / 1024:.1f} KB)")
    print(f"Total Wave F3A SVGs generated: {len(GENERATORS)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
