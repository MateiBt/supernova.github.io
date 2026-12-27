#!/usr/bin/env python3
"""
Wave F2B Deterministic SVG Generator — POTD Days 36–77
(scripts/figures/waves/wave_f2b_potd_36_end.py).

Imports exclusively from scripts/figures/ggb_engine.py (`theme="ggb_match"`) so
every POTD diagram maintains 1:1 visual parity with Wave F1 and Wave F2A.
Computes all orbits, spherical projections, optical ray paths, regressions,
spectra, and quantitative curves directly from the exact numerical parameters
in js/data/rotations_data.js.

Outputs 60 deterministic SVGs (18 _desc.svg + 42 _sol.svg) to assets/img/figures/potd/,
completing 100% of non-Bucket-D rotation diagrams across challenges.html.
"""

from __future__ import annotations

import math
import sys
from pathlib import Path

import numpy as np
from scipy.optimize import brentq

REPO_ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(REPO_ROOT / "scripts" / "figures"))

from ggb_engine import GGBCanvas, Optics2D, Orbit2D, Plot2D, Relativity2D, Sphere3D  # noqa: E402

OUT_DIR = REPO_ROOT / "assets" / "img" / "figures" / "potd"


def info_card(
    c: GGBCanvas,
    x: float,
    y: float,
    w: float,
    title: str,
    rows: list[tuple[str, str]],
    row_h: float = 52.0,
    eq_size: float = 12.8,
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
    c.label(x + 15.0, y + 28.0, title, color="black", size=14.0, bold=True, halo=False)
    yy = y + 58.0
    for lbl, eq in rows:
        c.label(x + 15.0, yy, lbl, color="muted", size=11.6, math=("\\" in lbl), halo=False)
        c.label(x + 15.0, yy + 19.0, eq, color="black", size=eq_size, math=True, halo=False)
        yy += row_h
    return y + h


def solve_kepler_E(M_arr: np.ndarray, e: float) -> np.ndarray:
    """Solve Kepler's equation E - e sin E = M via Newton-Raphson."""
    E = M_arr + e * np.sin(M_arr)
    for _ in range(10):
        E = E - (E - e * np.sin(E) - M_arr) / (1.0 - e * np.cos(E))
    return E


# ===========================================================================
# DAY 36 — potd_2026_11_23 — Oort's Differential Rotation (T10, C, desc+sol)
# ===========================================================================

def potd_d36_desc() -> GGBCanvas:
    c = GGBCanvas(width=900, height=455, theme="ggb_match", title="POTD Day 36 — Milky Way Disk Geometry & Tangent-Point Line of Sight")
    gc = (275.0, 240.0)
    R0 = 165.0
    l_rad = math.radians(30.0)
    R_min = R0 * math.sin(l_rad)

    # Outer solar circle & inner tangent circle
    c.circle(gc[0], gc[1], R0, stroke="blue", width=2.2, dash="5,4")
    c.circle(gc[0], gc[1], R_min, stroke="crimson", width=2.0, dash="4,4")

    # Sun at bottom (gc_x, gc_y + R0); GC at top center
    sun = (gc[0], gc[1] + R0)
    # Line of sight at longitude l = 30 deg CCW from Sun->GC (to the right in top-down NGP view)
    # Tangent point T where GC->T is perpendicular to Sun->T:
    u_los = np.array([math.sin(l_rad), -math.cos(l_rad)])
    d_tan = R0 * math.cos(l_rad)
    tan_pt = (sun[0] + d_tan * u_los[0], sun[1] + d_tan * u_los[1])
    los_end = (sun[0] + 1.38 * d_tan * u_los[0], sun[1] + 1.38 * d_tan * u_los[1])

    c.segment(sun, gc, color="ink", width=1.9)
    c.segment(gc, tan_pt, color="crimson", width=2.1)
    c.vector(sun, los_end, color="teal", width=2.1, label="Line of sight", label_pos=0.96, label_offset=(14, -14), math_label=False, label_size=12.0)
    c.right_angle(tan_pt, gc, sun, size=12.0)
    c.angle_arc(sun, gc, tan_pt, r=48.0, label="l = 30°", color="teal", fill_opacity=0.20, label_radius_factor=1.6)

    # Velocity vectors (CW rotation in standard top-down view: at Sun moving right, at T moving along LOS!)
    c.vector(sun, (sun[0] + 74.0, sun[1]), color="blue", width=2.3, label="V_0", label_pos=0.88, label_offset=(0, 18))
    c.vector(tan_pt, (tan_pt[0] + 66.0 * u_los[0], tan_pt[1] + 66.0 * u_los[1]), color="crimson", width=2.4, label="V(R_{min})", label_pos=0.68, label_offset=(18, 12), label_size=11.6)

    c.body(gc[0], gc[1], 11.0, kind="bh", label="Galactic Center", label_offset=(-14, -22))
    c.body(sun[0], sun[1], 8.0, kind="sun", label="Sun (R_0 = 8.20 kpc)", label_offset=(-14, 24), center_dot=False)
    c.point(tan_pt[0], tan_pt[1], label="Tangent Pt T", color="crimson", r=4.8, offset=(-14, -14), avoid_collisions=False, label_size=11.8)
    c.label(gc[0] - 18.0, gc[1] + 0.56 * R0, "R_0", color="ink", size=13.5, math=True, anchor="end")
    c.label(0.5 * (gc[0] + tan_pt[0]) - 8.0, 0.5 * (gc[1] + tan_pt[1]) + 18.0, "R_{min} = R_0 sin l", color="crimson", size=11.4, math=True, anchor="end")

    info_card(c, 588.0, 88.0, 286.0, "Local Oort Observables", [
        ("Solar Galactocentric R_0:", "R_0 = 8.20 kpc"),
        ("Oort shear constant A:", "A = +15.3 km/s/kpc"),
        ("Oort vorticity constant B:", "B = -11.9 km/s/kpc"),
        ("21-cm tangent line of sight:", "l = 30.0°  (R_{min} = 4.10 kpc)"),
    ], row_h=54.0, eq_size=12.4)
    return c


def potd_d36_sol() -> GGBCanvas:
    c = GGBCanvas(width=960, height=470, theme="ggb_match", title="POTD Day 36 Solution — Oort Double-Sine Curve & Milky Way Enclosed Mass")

    # Panel A: Exact Oort double-sine radial velocity v_r(l) = A d sin(2l) and transverse v_t(l) = d(A cos 2l + B) at d = 2.0 kpc
    p1 = Plot2D(
        c, rect=(74, 56, 386, 345),
        xlim=(0.0, 360.0), ylim=(-62.0, 42.0),
        xlabel="Galactic Longitude  l  (deg)",
        ylabel="Local Star Velocity  (km/s, d = 2.0 kpc)",
        title="Oort Double-Sine Kinematics (A=15.3, B=-11.9)",
        xticks=[0, 90, 180, 270, 360], yticks=[-60, -40, -20, 0, 20, 40],
        x_math=True, y_math=True,
    )
    A, B, d_kpc = 15.3, -11.9, 2.0
    ls = np.linspace(0.0, 360.0, 96)
    lr = np.radians(ls)
    vr = A * d_kpc * np.sin(2.0 * lr)
    vt = d_kpc * (A * np.cos(2.0 * lr) + B)
    p1.hline(0.0, color="muted", dash="4,4", width=1.2)
    p1.curve(ls, vr, color="crimson", width=2.5)
    p1.curve(ls, vt, color="blue", width=2.2, dash="6,4")
    p1.marker(35.0, A * d_kpc * math.sin(math.radians(70.0)), label="l=35°: v_r=+28.8", color="crimson", r=4.4, offset=(12, -10), math_label=True, label_size=10.6)
    p1.marker(35.0, d_kpc * (A * math.cos(math.radians(70.0)) + B), label="v_t=-13.3 km/s", color="blue", r=4.2, offset=(12, 16), math_label=True, label_size=10.6)
    c.legend(90, 326, [("Radial v_r = A d sin 2l", "crimson", None), ("Transverse v_t = d(A cos 2l+B)", "blue", "6,4")], width=228, font_size=10.5)

    # Panel B: Exact rotation speed & enclosed dynamical mass at R_min = 4.10 kpc vs R_0 = 8.20 kpc
    p2 = Plot2D(
        c, rect=(548, 56, 376, 345),
        xlim=(0.0, 10.5), ylim=(0.0, 12.0),
        xlabel="Galactocentric Radius  R  (kpc)",
        ylabel="Enclosed Mass  M(<R)  (10^{10} M_\\odot)",
        title="Dynamical Mass Profile (V_0 = 223.0 km/s)",
        xticks=[0, 2, 4, 6, 8, 10], yticks=[0, 3, 6, 9, 12],
        x_math=True, y_math=True,
    )
    rs = np.linspace(0.5, 10.0, 72)
    # Local linear slope near R_0 = 8.20: V(R) ~ 223.0 - 3.4*(R - 8.20) passing smoothly through (4.10, 215.2)
    vs = 215.2 + (223.0 - 215.2) * (rs - 4.10) / (8.20 - 4.10)
    M10 = (rs * 3.086e19 * (vs * 1e3) ** 2 / 6.674e-11) / 1.989e30 / 1e10
    p2.fill_between(rs, M10, 0.0, fill="blue", fill_opacity=0.10)
    p2.curve(rs, M10, color="blue", width=2.6)
    p2.marker(4.10, 4.41, label="R_{min}=4.10: 4.41\\times 10^{10}", color="crimson", r=4.6, offset=(12, 16), math_label=True, label_size=10.5)
    p2.marker(8.20, 9.48, label="R_0=8.20: 9.48\\times 10^{10}", color="teal", r=4.8, offset=(-14, -18), math_label=True, label_size=10.5)
    c.label(776.0, 344.0, "P_0 = 225.9 Myr  |  dV/dR = -3.4", color="ink", size=10.4, math=True, anchor="middle")
    c.label(776.0, 368.0, "M(R_0)/M(R_{min}) = 2.15  (v_{tan}=103.7)", color="purple", size=10.4, math=True, anchor="middle")
    return c


# ===========================================================================
# DAY 37 — potd_2026_11_24 — Weighted Least-Squares Cepheid P-L (D1, C, _sol)
# ===========================================================================

def potd_d37_sol() -> GGBCanvas:
    c = GGBCanvas(width=960, height=470, theme="ggb_match", title="POTD Day 37 Solution — Inverse-Variance WLS Cepheid Leavitt Law Fit")

    # Exact dataset from Day 37 table
    xs = np.array([-0.300, -0.100, 0.000, 0.200, 0.400, 0.600])
    ms = np.array([25.44, 24.75, 24.53, 23.85, 23.33, 22.64])
    sigs = np.array([0.08, 0.05, 0.04, 0.05, 0.08, 0.10])
    ws = 1.0 / (sigs ** 2)
    Sw = float(np.sum(ws))
    xw = float(np.sum(ws * xs) / Sw)
    mw = float(np.sum(ws * ms) / Sw)
    b = float(np.sum(ws * (xs - xw) * (ms - mw)) / np.sum(ws * (xs - xw) ** 2))  # -3.052
    a = mw - b * xw  # 24.494

    # Panel A: Exact WLS fit with standard astronomical inverted magnitude y-axis (brighter up!)
    p1 = Plot2D(
        c, rect=(74, 56, 466, 345),
        xlim=(-0.42, 0.72), ylim=(25.9, 22.2),
        xlabel="Normalized Log Period  x = log_{10}(P / 10 d)",
        ylabel="Extinction-Corrected Magnitude  m_I  (mag, brighter up)",
        title="WLS Cepheid Leavitt Fit: m_I = 24.494 - 3.052 x",
        xticks=[-0.4, -0.2, 0.0, 0.2, 0.4, 0.6], yticks=[25.5, 24.5, 23.5, 22.5],
        x_math=True, y_math=True,
    )
    xg = np.linspace(-0.38, 0.68, 60)
    p1.curve(xg, a + b * xg, color="crimson", width=2.4)
    p1.vline(0.0, color="muted", dash="4,4", width=1.2)
    for x_i, m_i, s_i in zip(xs, ms, sigs):
        p_top = p1.pt(x_i, m_i + s_i)
        p_bot = p1.pt(x_i, m_i - s_i)
        c.segment(p_top, p_bot, color="blue", width=1.8)
        c.segment((p_top[0] - 4.0, p_top[1]), (p_top[0] + 4.0, p_top[1]), color="blue", width=1.5)
        c.segment((p_bot[0] - 4.0, p_bot[1]), (p_bot[0] + 4.0, p_bot[1]), color="blue", width=1.5)
        p1.marker(x_i, m_i, color="blue", r=4.2)
    p1.marker(0.0, a, label="Intercept a = 24.494", color="crimson", r=4.6, offset=(14, 14), math_label=True, label_size=11.0)
    c.label(p1.tx(-0.08), p1.ty(22.75), "\\chi_\\nu^2 = 0.733  (\\nu = 4, good fit)", color="teal", size=11.4, math=True, anchor="middle")

    # Panel B: Normalized residuals r_i / sigma_i + distance summary card
    p2 = Plot2D(
        c, rect=(608, 56, 320, 175),
        xlim=(-0.42, 0.72), ylim=(-2.0, 2.0),
        xlabel="x = log_{10}(P / 10 d)",
        ylabel="Residual / \\sigma_i",
        title="Normalized WLS Residuals (\\pm 1\\sigma)",
        xticks=[-0.3, 0.0, 0.3, 0.6], yticks=[-1.5, 0.0, 1.5],
        x_math=True, y_math=True,
    )
    p2.hline(0.0, color="ink", dash="4,4", width=1.2)
    p2.hline(1.0, color="muted", dash="3,4", width=1.0)
    p2.hline(-1.0, color="muted", dash="3,4", width=1.0)
    res_norm = (ms - (a + b * xs)) / sigs
    for x_i, rn in zip(xs, res_norm):
        c.segment(p2.pt(x_i, 0.0), p2.pt(x_i, rn), color="teal", width=1.8)
        p2.marker(x_i, rn, color="teal", r=4.0)

    info_card(c, 594.0, 278.0, 334.0, "WLS Distance Calibration", [
        ("Slope & intercept:", "b = -3.05\\pm 0.11,  a = 24.494\\pm 0.024"),
        ("Distance modulus:", "\\mu_0 = 29.394 \\pm 0.047 mag"),
        ("Galaxy distance:", "d = 7.57 \\pm 0.16 Mpc  (+5.68% if \\Delta A_I)"),
    ], row_h=44.0, eq_size=11.6)
    return c


# ===========================================================================
# DAY 38 — potd_2026_11_25 — Summer Triangle & Meridian Transit (O1, B)
# ===========================================================================

def potd_d38_desc() -> GGBCanvas:
    c = GGBCanvas(width=900, height=455, theme="ggb_match", title="POTD Day 38 — Summer Triangle Local Meridian & Sky Dome Setup")
    sp = Sphere3D(c, cx=305.0, cy=268.0, radius=200.0, az_deg=-48.0, el_deg=22.0)

    th = np.linspace(0.0, 2.0 * math.pi, 96)
    horiz = np.column_stack([np.cos(th), np.sin(th), np.zeros_like(th)])
    c.polygon([sp.project(p)[:2] for p in horiz], stroke="none", fill="plane_fill", fill_opacity=0.28, layer="fills")
    sp.draw_curve_3d(horiz, color="ink", front_width=2.0, back_width=1.4, back_dash="6,5")

    # Local meridian semicircle (N -> Z -> S)
    tm = np.linspace(0.0, math.pi, 64)
    merid = np.column_stack([np.zeros_like(tm), np.cos(tm), np.sin(tm)])
    sp.draw_curve_3d(merid, color="blue", front_width=1.8, back_width=1.2, back_dash="4,4")

    O = sp.project([0, 0, 0])[:2]
    sp.vector_3d([0, 0, 0], [0, 0, 1.0], color="ink", width=1.8, label="Zenith Z (\\delta=+45°)", label_pos=0.98, label_offset=(-118, -6), math_label=True, label_size=11.6)
    c.point(*sp.project([0, 1, 0])[:2], label="N", color="black", r=3.5, offset=(10, -8), avoid_collisions=False, label_size=12.5)
    c.point(*sp.project([0, -1, 0])[:2], label="S", color="black", r=3.5, offset=(-14, 14), avoid_collisions=False, label_size=12.5)
    c.point(*sp.project([1, 0, 0])[:2], label="E", color="black", r=3.5, offset=(10, 6), avoid_collisions=False, label_size=12.5)
    c.point(*sp.project([-1, 0, 0])[:2], label="W", color="black", r=3.5, offset=(-14, 8), avoid_collisions=False, label_size=12.5)

    # Exact unit vectors on celestial sphere at LST_0 = 19h20m, phi = +45 deg
    phi = math.radians(45.0)
    lst = math.radians(19.333333 * 15.0)
    def eq_to_enu(ra_h: float, dec_deg: float) -> np.ndarray:
        ha = lst - math.radians(ra_h * 15.0)
        dec = math.radians(dec_deg)
        sin_h = math.sin(phi) * math.sin(dec) + math.cos(phi) * math.cos(dec) * math.cos(ha)
        cos_h = math.sqrt(max(1e-9, 1.0 - sin_h ** 2))
        sin_A = -math.cos(dec) * math.sin(ha) / cos_h
        cos_A = (math.sin(dec) - math.sin(phi) * sin_h) / (math.cos(phi) * cos_h)
        # x = E = cos_h * sin_A, y = N = cos_h * cos_A, z = sin_h
        return np.array([cos_h * sin_A, cos_h * cos_A, sin_h])

    p_vega = eq_to_enu(18.6156, 38.7833)
    p_deneb = eq_to_enu(20.6906, 45.2833)
    p_altair = eq_to_enu(19.8464, 8.8667)

    sp.draw_geodesic_arc(p_vega, p_deneb, color="crimson", front_width=2.1)
    sp.draw_geodesic_arc(p_deneb, p_altair, color="crimson", front_width=2.1)
    sp.draw_geodesic_arc(p_altair, p_vega, color="crimson", front_width=2.1)
    c.point(*sp.project(p_vega)[:2], label="Vega", color="blue", r=5.0, offset=(-14, -10), anchor="end", avoid_collisions=False, label_size=12.5)
    c.point(*sp.project(p_deneb)[:2], label="Deneb", color="crimson", r=4.8, offset=(14, 10), avoid_collisions=False, label_size=12.5)
    c.point(*sp.project(p_altair)[:2], label="Altair", color="teal", r=4.8, offset=(10, 14), avoid_collisions=False, label_size=12.5)

    info_card(c, 588.0, 74.0, 286.0, "Observing Night Setup", [
        ("Site & calibration LST:", "\\phi = +45°00',  LST_0 = 19^h 20^m"),
        ("Vega (\\alpha Lyr):", "\\alpha=18^h37^m,  \\delta=+38°47'"),
        ("Deneb (\\alpha Cyg):", "\\alpha=20^h41^m,  \\delta=+45°17'"),
        ("Altair (\\alpha Aql):", "\\alpha=19^h51^m,  \\delta=+08°52'"),
    ], row_h=54.0, eq_size=12.2)
    return c


def potd_d38_sol() -> GGBCanvas:
    c = GGBCanvas(width=960, height=470, theme="ggb_match", title="POTD Day 38 Solution — Summer Triangle Great-Circle Arcs & Meridian Altitudes")

    # Panel A: Exact stereographic sky projection centered near zenith showing exact angular separations
    cx, cy, sc = 235.0, 242.0, 232.0
    c.label(cx, 32.0, "Summer Triangle Great-Circle Arcs (LST = 19h20m)", color="black", size=13.5, bold=True, anchor="middle", halo=False)
    phi = math.radians(45.0)
    lst = math.radians(19.333333 * 15.0)
    def sky_xy(ra_h: float, dec_deg: float) -> tuple[float, float]:
        ha = lst - math.radians(ra_h * 15.0)
        dec = math.radians(dec_deg)
        sin_h = math.sin(phi) * math.sin(dec) + math.cos(phi) * math.cos(dec) * math.cos(ha)
        cos_h = math.sqrt(max(1e-9, 1.0 - sin_h ** 2))
        sin_A = -math.cos(dec) * math.sin(ha) / cos_h
        cos_A = (math.sin(dec) - math.sin(phi) * sin_h) / (math.cos(phi) * cos_h)
        r = math.acos(max(-1.0, min(1.0, sin_h))) / (math.pi / 2.0) * sc
        # Zenith at (cx, cy); North UP (-y), East LEFT (-x) in sky chart view!
        return (cx - r * sin_A, cy - r * cos_A)

    c.circle(cx, cy, 160.0, stroke="muted", fill="plane_fill", width=1.4, dash="4,4", fill_opacity=0.14, layer="fills")
    c.dashed((cx, cy - 165.0), (cx, cy + 165.0), color="blue", width=1.5, dash="5,4")
    c.point(cx, cy, label="Zenith Z", color="black", r=4.0, offset=(10, -10), avoid_collisions=False, label_size=11.5)
    c.label(cx, cy - 172.0, "Meridian (N)", color="blue", size=11.2, anchor="middle")

    v_pt = sky_xy(18.6156, 38.7833)
    d_pt = sky_xy(20.6906, 45.2833)
    a_pt = sky_xy(19.8464, 8.8667)

    c.polygon([v_pt, d_pt, a_pt], stroke="crimson", fill="crimson", fill_opacity=0.10, width=2.3, layer="main")
    c.point(*v_pt, label="Vega (h_{max}=83°47')", color="blue", r=5.0, offset=(10, -10), math_label=True, avoid_collisions=False, label_size=11.0)
    c.point(*d_pt, label="Deneb (z=0°17' N)", color="crimson", r=5.0, offset=(-10, -12), anchor="end", math_label=False, avoid_collisions=False, label_size=11.0)
    c.point(*a_pt, label="Altair (h=53.3°)", color="teal", r=5.0, offset=(-12, 16), anchor="end", math_label=False, avoid_collisions=False, label_size=11.0)

    c.label(0.5 * (v_pt[0] + d_pt[0]), 0.5 * (v_pt[1] + d_pt[1]) - 14.0, "23.85°", color="crimson", size=11.8, bold=True, anchor="middle")
    c.label(0.5 * (v_pt[0] + a_pt[0]) + 18.0, 0.5 * (v_pt[1] + a_pt[1]), "34.20°", color="crimson", size=11.8, bold=True, anchor="start")
    c.label(0.5 * (d_pt[0] + a_pt[0]) - 14.0, 0.5 * (d_pt[1] + a_pt[1]), "38.02°", color="crimson", size=11.8, bold=True, anchor="end")

    # Panel B: Exact solution summary card
    info_card(c, 558.0, 62.0, 368.0, "Exact Astrometric Solution", [
        ("Closest to Zenith (\\phi=+45°):", "Deneb: z_{min} = 0°17' N  (h = 89°43')"),
        ("Meridian transit altitudes:", "Vega 83°47' S,  Altair 53°52' S"),
        ("Deneb meridian transit (UTC+3):", "23^h 21^m 13^s  (sidereal rate 1.00274)"),
        ("Summer Triangle angular sides:", "23.85° (V-D),  34.20° (V-A),  38.02° (D-A)"),
        ("Altair at 22:00 (LST 19h20m):", "h = 53.26°,   A = 167.22° (SSE)"),
    ], row_h=60.0, eq_size=12.0)
    return c


# ===========================================================================
# DAY 39 — potd_2026_11_26 — Hot Jupiter Transmission & Contrast (T3&T9, C)
# ===========================================================================

def potd_d39_sol() -> GGBCanvas:
    c = GGBCanvas(width=960, height=470, theme="ggb_match", title="POTD Day 39 Solution — Hot Jupiter Atmospheric Annulus & Contrast Spectrum")

    # Panel A: Planetary atmospheric transmission annulus schematic (R_p = 1.30 R_J, H = 370 km -> 5H = 1850 km -> 711 ppm)
    cx, cy = 225.0, 215.0
    c.label(cx, 38.0, "Transmission Annulus (H = 370 km, 5H = 711 ppm)", color="black", size=13.2, bold=True, anchor="middle", halo=False)
    c.circle(cx, cy, 122.0, stroke="blue", fill="sky", width=1.8, dash="5,4", fill_opacity=0.25, layer="fills")
    c.circle(cx, cy, 94.0, stroke="ink", fill="plane_fill", width=2.3, fill_opacity=0.82, layer="fills")
    c.label(cx, cy + 5.0, "Hot Jupiter (1.30 R_J)", color="black", size=11.8, bold=True, anchor="middle", halo=False)
    c.vector((cx, cy), (cx + 94.0 * math.cos(math.radians(38)), cy - 94.0 * math.sin(math.radians(38))), color="ink", width=1.8, label="R_p", label_pos=0.55, label_offset=(-8, -10))
    c.vector((cx + 94.0, cy), (cx + 122.0, cy), color="crimson", width=2.2)
    c.label(cx + 130.0, cy + 4.0, "n H (5H = 1850 km)", color="crimson", size=11.4, math=True, anchor="start")
    c.label(cx, 366.0, "T_{eq} = 1201 K  |  g_p = 11.73 m/s^2", color="ink", size=11.8, math=True, anchor="middle")
    c.label(cx, 392.0, "Depth (R_p/R_\\star)^2 = 1.785%  |  SNR = 7.94", color="blue", size=11.8, math=True, anchor="middle")
    c.label(cx, 418.0, "Direct imaging at 40 pc: \\theta = 1.25 mas (D=332 m)", color="teal", size=11.4, math=True, anchor="middle")

    # Panel B: Exact planet-to-star flux contrast F_p/F_* (reflected 4.91e-6 vs thermal blackbody 1201 K / 5800 K)
    p2 = Plot2D(
        c, rect=(548, 56, 376, 345),
        xlim=(0.4, 15.0), ylim=(1e-7, 2e-2),
        xlog=True, ylog=True,
        xlabel="Wavelength  \\lambda  (\\mu m)",
        ylabel="Planet / Star Flux Contrast  F_p / F_\\star",
        title="Reflected vs. Thermal Contrast (T_{eq} = 1201 K)",
        xticks=[0.5, 1.0, 2.0, 5.0, 10.0], yticks=[1e-7, 1e-6, 1e-5, 1e-4, 1e-3, 1e-2],
        x_math=True, y_math=True,
    )
    lams = np.logspace(math.log10(0.45), math.log10(14.5), 96)  # um
    h_c_k = 14387.77  # um * K
    B_ratio = (np.expm1(h_c_k / (lams * 5800.0))) / (np.expm1(h_c_k / (lams * 1201.0)))
    C_therm = 0.01785 * B_ratio
    C_refl = np.full_like(lams, 4.91e-6)
    p2.curve(lams, C_refl, color="blue", width=2.0, dash="6,4")
    p2.curve(lams, C_therm, color="crimson", width=2.4)
    p2.curve(lams, C_refl + C_therm, color="ink", width=1.5, dash="3,3")
    p2.marker(0.55, 4.91e-6, label="Reflected: 4.91\\times 10^{-6}", color="blue", r=4.4, offset=(12, 16), math_label=True, label_size=10.6)
    p2.marker(5.0, float(np.interp(5.0, lams, C_therm)), label="Mid-IR thermal", color="crimson", r=4.4, offset=(10, 22), label_size=10.6)
    c.legend(562, 72, [("Thermal (1201 K)", "crimson", None), ("Reflected (A_g=0.10)", "blue", "6,4")], width=182, font_size=10.8)
    return c


# ===========================================================================
# DAY 40 — potd_2026_11_27 — Drift Timing & Polar Alignment (O2, B, desc+sol)
# ===========================================================================

def potd_d40_desc() -> GGBCanvas:
    c = GGBCanvas(width=900, height=455, theme="ggb_match", title="POTD Day 40 — Eyepiece Star-Drift Timing Setup (200 mm f/8 Newtonian)")
    cx, cy, Rf = 295.0, 228.0, 158.0
    c.circle(cx, cy, Rf, stroke="ink", fill="plane_fill", width=2.4, fill_opacity=0.14, layer="fills")
    # Eyepiece crosshairs
    c.dashed((cx - Rf - 18.0, cy), (cx + Rf + 18.0, cy), color="muted", width=1.4, dash="5,4")
    c.dashed((cx, cy - Rf - 18.0), (cx, cy + Rf + 18.0), color="muted", width=1.4, dash="5,4")
    c.label(cx, cy - Rf - 24.0, "N", color="black", size=12.5, bold=True, anchor="middle")
    c.label(cx, cy + Rf + 30.0, "S", color="black", size=12.5, bold=True, anchor="middle")
    c.label(cx + Rf + 26.0, cy + 4.0, "W", color="black", size=12.5, bold=True, anchor="start")
    c.label(cx - Rf - 26.0, cy + 4.0, "E", color="black", size=12.5, bold=True, anchor="end")

    # Star Mintaka drifting E -> W along central diameter when RA drive is turned OFF
    c.vector((cx - Rf + 6.0, cy), (cx + Rf - 6.0, cy), color="crimson", width=2.4, label="Star drift (RA drive OFF, \\omega_\\oplus cos\\delta)", label_pos=0.50, label_offset=(0, -18), label_size=11.8)
    c.body(cx - 58.0, cy, 6.5, kind="sun", label="Mintaka (\\delta = -0°18')", label_offset=(0, 26), center_dot=False)
    c.label(cx, cy + 88.0, "Eyepiece True Field of View (TFOV)", color="blue", size=12.2, anchor="middle")

    info_card(c, 588.0, 82.0, 286.0, "Newtonian & Eyepiece Setup", [
        ("Primary & focal ratio:", "D = 200 mm,   f/8.0"),
        ("Plössl eyepiece:", "f_e = 25.0 mm,  AFOV = 52°"),
        ("Site latitude:", "\\phi = +40.0° N"),
        ("Earth sidereal rate:", "\\omega_\\oplus = 15.0411''/s"),
    ], row_h=54.0, eq_size=12.6)
    return c


def potd_d40_sol() -> GGBCanvas:
    c = GGBCanvas(width=960, height=470, theme="ggb_match", title="POTD Day 40 Solution — Exit Pupil Optics & Equatorial Polar-Drift Calibration")

    # Panel A: Optical exit pupil schematic (D = 200 mm, F = 1600 mm, f_e = 25 mm -> M = 64x, d_exit = 3.125 mm)
    c.label(250.0, 38.0, "Telescope Exit Pupil (M_1 = 64\\times, d_{exit} = 3.125 mm)", color="black", size=13.5, bold=True, math=True, anchor="middle", halo=False)
    y0 = 195.0
    x_obj, x_foc, x_eye, x_ep = 74.0, 315.0, 375.0, 428.0
    h_obj = 74.0
    h_eye = h_obj * (x_eye - x_foc) / (x_foc - x_obj)  # 18.5 px
    c.dashed((46.0, y0), (465.0, y0), color="muted", width=1.3, dash="5,4", layer="back")
    # Objective & eyepiece vertical lenses
    c.segment((x_obj, y0 - 90.0), (x_obj, y0 + 90.0), color="blue", width=3.2)
    c.segment((x_eye, y0 - 38.0), (x_eye, y0 + 38.0), color="teal", width=2.8)
    for sgn in (-1.0, 1.0):
        c.segment((48.0, y0 + sgn * h_obj), (x_obj, y0 + sgn * h_obj), color="crimson", width=1.8)
        c.segment((x_obj, y0 + sgn * h_obj), (x_eye, y0 - sgn * h_eye), color="crimson", width=1.8)
        c.segment((x_eye, y0 - sgn * h_eye), (x_ep + 26.0, y0 - sgn * h_eye), color="crimson", width=1.8)
    c.point(x_foc, y0, label="F", color="black", r=3.8, offset=(0, 18), avoid_collisions=False, label_size=12.0)
    c.vector((x_ep, y0 - h_eye), (x_ep, y0 + h_eye), color="teal", width=1.8, double_arrow=True)
    c.label(x_ep + 10.0, y0 - 26.0, "d_{exit}=3.13 mm", color="teal", size=11.0, math=True, anchor="start")
    c.label(x_obj, y0 - 98.0, "Primary D=200 mm", color="blue", size=11.5, anchor="middle")
    c.label(x_eye, y0 - 48.0, "f_e=25 mm", color="teal", size=11.2, math=True, anchor="middle")
    c.vector((x_obj, 310.0), (x_foc, 310.0), color="ink", width=1.6, double_arrow=True)
    c.label(0.5 * (x_obj + x_foc), 298.0, "F = 1600 mm", color="black", size=12.2, math=True, anchor="middle")
    c.label(250.0, 362.0, "TFOV_{theor} = 48.75'  |  TFOV_{meas} = 48.13'", color="blue", size=11.8, math=True, anchor="middle")
    c.label(250.0, 390.0, "High-power (6 mm): 266.7\\times,  \\theta_D = 0.58'', \\theta_R = 0.69''", color="crimson", size=11.4, math=True, anchor="middle")

    # Panel B: Equatorial polar alignment azimuth drift error summary card
    info_card(c, 534.0, 68.0, 392.0, "Drift Alignment & Timing Results", [
        ("Mintaka drift (\\delta = -0°18'):", "t_{drift} = 192.0 s  \\implies  TFOV = 48.13'"),
        ("Star at \\delta = +46.0° drift:", "t = TFOV / (\\omega_\\oplus cos 46°) = 276.4 s"),
        ("Meridian star drifts SOUTH:", "Mount pole is EAST of true NCP"),
        ("Azimuth alignment offset:", "\\Delta A = -9.28'  (9.28' East of NCP)"),
        ("Exit pupil check (< 7 mm):", "d_{exit} = 200 / 64 = 3.125 mm  (optimal)"),
    ], row_h=58.0, eq_size=12.0)
    return c


# ===========================================================================
# DAY 41 — potd_2026_11_28 — Detached Eclipsing SB2 Binary (D2, C, desc+sol)
# ===========================================================================

def potd_d41_desc() -> GGBCanvas:
    c = GGBCanvas(width=900, height=455, theme="ggb_match", title="POTD Day 41 — Edge-On Detached Eclipsing Binary Contact Geometry")
    cx, cy, Ra, Rb = 295.0, 228.0, 118.0, 70.0  # Exact R_B / R_A = 1.080 / 1.806 = 0.598!
    c.circle(cx, cy, Ra, stroke="amber", fill="gold_fill", width=2.4, fill_opacity=0.35, layer="fills")
    c.dashed((cx - Ra - Rb - 38.0, cy), (cx + Ra + Rb + 38.0, cy), color="blue", width=1.6, dash="5,4")

    # Exact 4 eclipse contacts for central edge-on transit (i = 90 deg)
    contacts = [
        (cx - (Ra + Rb), "t_1", (-8, -82)),
        (cx - (Ra - Rb), "t_2", (-8, 92)),
        (cx + (Ra - Rb), "t_3", (8, 92)),
        (cx + (Ra + Rb), "t_4", (8, -82)),
    ]
    for px, lbl, off in contacts:
        c.circle(px, cy, Rb, stroke="crimson", fill="crimson", width=1.9, dash="4,3" if lbl in ("t_1", "t_4") else None, fill_opacity=0.14, layer="main")
        c.label(px + off[0], cy + off[1], lbl, color="crimson", size=13.5, math=True, anchor="middle")

    c.label(cx, cy - 128.0, "Primary Star A (R_A > R_B, i = 90°)", color="amber", size=12.5, anchor="middle")
    c.label(cx, cy + 148.0, "Total flat-bottomed eclipse between t_2 and t_3", color="blue", size=12.0, anchor="middle")

    info_card(c, 588.0, 78.0, 286.0, "SB2 & Photometric Setup", [
        ("Baseline visual mag:", "V_0 = 8.400 mag  (A_V = 0)"),
        ("Primary min (flat):", "V_1 = 8.806 mag"),
        ("Secondary min (flat):", "V_2 = 8.548 mag"),
        ("Eclipse contacts:", "t_1..t_4 = 10.370..10.630 d"),
    ], row_h=54.0, eq_size=12.4)
    return c


def potd_d41_sol() -> GGBCanvas:
    c = GGBCanvas(width=960, height=470, theme="ggb_match", title="POTD Day 41 Solution — SB2 Radial Velocities & Detached Eclipsing Light Curve")

    # Panel A: Exact sinusoidal SB2 radial-velocity curves (gamma = -24, K_A = 72, K_B = 108 km/s, P = 4.000 d)
    p1 = Plot2D(
        c, rect=(74, 56, 384, 345),
        xlim=(0.0, 1.0), ylim=(-148.0, 108.0),
        xlabel="Orbital Phase  \\phi   (P = 4.000 d)",
        ylabel="Radial Velocity  v_r  (km/s)",
        title="SB2 RV Curves (M_A=1.45, M_B=0.97 M_\\odot)",
        xticks=[0.0, 0.25, 0.50, 0.75, 1.0], yticks=[-120, -80, -40, 0, 40, 80],
        x_math=True, y_math=True,
    )
    ph = np.linspace(0.0, 1.0, 96)
    vrA = -24.0 + 72.0 * np.sin(2.0 * math.pi * ph)
    vrB = -24.0 - 108.0 * np.sin(2.0 * math.pi * ph)
    p1.hline(-24.0, color="muted", dash="4,4", width=1.2, label="\\gamma = -24 km/s", label_x_frac=0.97, dy=-7, math_label=True)
    p1.curve(ph, vrA, color="blue", width=2.4)
    p1.curve(ph, vrB, color="crimson", width=2.4)
    p1.marker(0.25, 48.0, label="K_A=72", color="blue", r=4.2, offset=(12, -10), math_label=True, label_size=10.8)
    p1.marker(0.25, -132.0, label="K_B=108", color="crimson", r=4.2, offset=(12, -8), math_label=True, label_size=10.8)
    c.legend(246, 326, [("Star A (1.45 M_\\odot)", "blue", None), ("Star B (0.97 M_\\odot)", "crimson", None)], width=192, font_size=10.8)

    # Panel B: Exact detached eclipsing light curve V(phi) with inverted magnitude axis (eclipses dip downward!)
    p2 = Plot2D(
        c, rect=(548, 56, 376, 345),
        xlim=(-0.12, 0.72), ylim=(8.92, 8.32),
        xlabel="Orbital Phase  \\phi",
        ylabel="Apparent Magnitude  V  (mag, brighter up)",
        title="Detached Eclipsing Light Curve (d = 130 pc)",
        xticks=[0.0, 0.2, 0.4, 0.6], yticks=[8.9, 8.8, 8.7, 8.6, 8.5, 8.4],
        x_math=True, y_math=True,
    )
    h_ext, h_int = 0.0325, 0.008125  # exact half-durations in phase!
    ph_lc = [-0.12, -h_ext, -h_int, h_int, h_ext, 0.5 - h_ext, 0.5 - h_int, 0.5 + h_int, 0.5 + h_ext, 0.72]
    v_lc = [8.400, 8.400, 8.806, 8.806, 8.400, 8.400, 8.548, 8.548, 8.400, 8.400]
    p2.curve(ph_lc, v_lc, color="crimson", width=2.5)
    p2.marker(0.0, 8.806, label="Primary: 8.806", color="crimson", r=4.4, offset=(14, 16), label_size=10.6)
    p2.marker(0.5, 8.548, label="Secondary: 8.548", color="blue", r=4.4, offset=(-14, 18), label_size=10.6)
    c.label(776.0, 266.0, "R_A = 1.81 R_\\odot,  R_B = 1.08 R_\\odot", color="ink", size=10.6, math=True, anchor="middle")
    c.label(776.0, 290.0, "a = 14.23 R_\\odot | T_B = 5200 K | 130 pc", color="teal", size=10.4, math=True, anchor="middle")
    return c


# ===========================================================================
# DAY 42 — potd_2026_11_29 — Flat LambdaCDM Cosmology (T12 & T7, C, _sol)
# ===========================================================================

def potd_d42_sol() -> GGBCanvas:
    c = GGBCanvas(width=960, height=470, theme="ggb_match", title="POTD Day 42 Solution — Flat ΛCDM Acceleration Epoch & Lookback Time")

    Om, Ol = 0.300, 0.700
    tH_gyr = 13.968  # 1/H_0 for H_0 = 70.0 km/s/Mpc

    # Panel A: Exact deceleration parameter q(z) = [0.5*Om*(1+z)^3 - Ol] / [Om*(1+z)^3 + Ol]
    p1 = Plot2D(
        c, rect=(74, 56, 384, 345),
        xlim=(0.0, 2.5), ylim=(-0.70, 0.55),
        xlabel="Cosmological Redshift  z",
        ylabel="Deceleration Parameter  q(z)",
        title="Cosmic Acceleration Transition (\\Omega_m=0.3, \\Omega_\\Lambda=0.7)",
        xticks=[0.0, 0.5, 1.0, 1.5, 2.0, 2.5], yticks=[-0.6, -0.3, 0.0, 0.3],
        x_math=True, y_math=True,
    )
    zs = np.linspace(0.0, 2.5, 96)
    E2 = Om * ((1.0 + zs) ** 3) + Ol
    qz = (0.5 * Om * ((1.0 + zs) ** 3) - Ol) / E2
    p1.fill_between(zs[qz <= 0], qz[qz <= 0], 0.0, fill="teal", fill_opacity=0.14)
    p1.fill_between(zs[qz >= 0], qz[qz >= 0], 0.0, fill="crimson", fill_opacity=0.10)
    p1.hline(0.0, color="ink", dash="5,4", width=1.4)
    p1.curve(zs, qz, color="blue", width=2.6)
    z_acc = (2.0 * Ol / Om) ** (1.0 / 3.0) - 1.0  # 0.671
    p1.marker(0.0, -0.55, label="Today: q_0 = -0.55", color="teal", r=4.6, offset=(12, -10), math_label=True, label_size=10.8)
    p1.marker(z_acc, 0.0, label="z_{acc} = 0.671", color="crimson", r=4.8, offset=(12, 16), math_label=True, label_size=11.0)
    c.label(p1.tx(1.25), p1.ty(0.45), "Decelerating (q > 0)", color="crimson", size=11.0, anchor="middle")
    c.label(p1.tx(0.38), p1.ty(-0.18), "Accelerating", color="teal", size=10.8, anchor="middle")

    # Panel B: Exact closed-form flat LambdaCDM lookback time t_L(z) and cosmic age t(z)
    p2 = Plot2D(
        c, rect=(548, 56, 376, 345),
        xlim=(0.0, 4.0), ylim=(0.0, 14.5),
        xlabel="Cosmological Redshift  z",
        ylabel="Cosmic Time  (Gyr,  t_0 = 13.47 Gyr)",
        title="Lookback Time t_L(z) & Age t(z) (H_0 = 70)",
        xticks=[0, 1, 2, 3, 4], yticks=[0, 3, 6, 9, 12],
        x_math=True, y_math=True,
    )
    z2 = np.linspace(0.0, 4.0, 96)
    # Exact flat LambdaCDM age formula: t(z) = (2 / (3 H_0 sqrt(Ol))) * asinh(sqrt(Ol/Om) / (1+z)^(3/2))
    t_age = (2.0 / (3.0 * math.sqrt(Ol))) * tH_gyr * np.arcsinh(math.sqrt(Ol / Om) / ((1.0 + z2) ** 1.5))
    t0 = float(t_age[0])  # 13.467 Gyr
    t_lb = t0 - t_age
    p2.curve(z2, t_lb, color="crimson", width=2.5)
    p2.curve(z2, t_age, color="blue", width=2.3, dash="6,4")
    p2.marker(1.0, float(np.interp(1.0, z2, t_lb)), label="z=1: t_L=7.72 Gyr", color="crimson", r=4.6, offset=(12, 16), math_label=True, label_size=10.6)
    p2.marker(1.0, float(np.interp(1.0, z2, t_age)), label="Age: 5.75 Gyr", color="blue", r=4.4, offset=(12, -16), label_size=10.6)
    c.legend(728, 326, [("Lookback t_L(z)", "crimson", None), ("Cosmic age t(z)", "blue", "6,4")], width=182, font_size=10.6)
    c.label(736.0, 92.0, "d_L(1) = 6608 Mpc  |  m_{SN} = 24.80 mag", color="purple", size=10.6, math=True, anchor="middle")
    return c


# ===========================================================================
# DAY 43 — potd_2026_11_30 — Star Formation & Salpeter IMF (T6 & T11, C, _sol)
# ===========================================================================

def potd_d43_sol() -> GGBCanvas:
    c = GGBCanvas(width=960, height=470, theme="ggb_match", title="POTD Day 43 Solution — Closed-Box Gas Depletion & Salpeter IMF")

    # Panel A: Exact closed-box exponential gas depletion M_g(t) = 5e9 * exp(-0.28 t) with half-life 2.476 Gyr
    p1 = Plot2D(
        c, rect=(74, 56, 384, 345),
        xlim=(0.0, 10.0), ylim=(0.0, 5.5),
        xlabel="Cosmic Time  t  (Gyr)",
        ylabel="Mass  (10^9 M_\\odot)",
        title="Closed-Box Depletion (\\varepsilon_{eff} = 0.28 Gyr^{-1})",
        xticks=[0, 2, 4, 6, 8, 10], yticks=[0, 1, 2, 3, 4, 5],
        x_math=True, y_math=True,
    )
    ts = np.linspace(0.0, 10.0, 80)
    Mg = 5.0 * np.exp(-0.28 * ts)
    Ms = 5.0 - Mg
    p1.curve(ts, Mg, color="blue", width=2.6)
    p1.curve(ts, Ms, color="crimson", width=2.4, dash="6,4")
    t_half = math.log(2.0) / 0.28  # 2.476 Gyr
    p1.vline(t_half, color="teal", dash="4,4", width=1.3)
    p1.marker(t_half, 2.5, label="t_{1/2} = 2.48 Gyr", color="teal", r=4.8, offset=(12, -16), math_label=True, label_size=11.0)
    c.legend(246, 326, [("Gas M_g(t) = 5 e^{-0.28t}", "blue", None), ("Stars M_\\star(t)", "crimson", "6,4")], width=196, font_size=10.6)

    # Panel B: Exact Salpeter IMF dN/dm ~ m^(-2.35) (0.1 to 100 Msun) highlighting ionizing O-stars (m >= 20 Msun)
    p2 = Plot2D(
        c, rect=(548, 56, 376, 345),
        xlim=(0.1, 100.0), ylim=(1e-5, 1e3),
        xlog=True, ylog=True,
        xlabel="Stellar Mass  m = M / M_\\odot",
        ylabel="Normalized Salpeter IMF  m^{-2.35}",
        title="Salpeter IMF (Ionizing O-Stars: m \\ge 20 M_\\odot)",
        xticks=[0.1, 1.0, 10.0, 20.0, 100.0], yticks=[1e-4, 1e-2, 1.0, 1e2],
        x_math=True, y_math=True,
    )
    ms = np.logspace(-1.0, 2.0, 96)
    imf = ms ** (-2.35)
    mask_o = ms >= 20.0
    p2.fill_between(ms[mask_o], imf[mask_o], 1e-5, fill="crimson", fill_opacity=0.22)
    p2.curve(ms, imf, color="blue", width=2.5)
    p2.vline(20.0, color="crimson", dash="5,4", width=1.5)
    p2.marker(20.0, 20.0 ** (-2.35), label="m \\ge 20: 0.069% N, 7.4% M", color="crimson", r=4.6, offset=(-14, -18), math_label=True, label_size=10.2)
    c.label(p2.tx(2.2), p2.ty(50.0), "dN/dm \\propto m^{-2.35}", color="blue", size=11.6, math=True, anchor="middle")
    c.label(p2.tx(2.0), p2.ty(1.2e-4), "Q_{ion} = 3.86\\times 10^{53} s^{-1}", color="teal", size=11.0, math=True, anchor="middle")
    return c


# ===========================================================================
# DAY 44 — potd_2026_12_01 — Thermal Glow of Exoplanet & Host Star (T2, C)
# ===========================================================================

def potd_d44_sol() -> GGBCanvas:
    c = GGBCanvas(width=960, height=470, theme="ggb_match", title="POTD Day 44 Solution — Dual Planck Blackbody Spectra of K-Dwarf & Exoplanet")

    p1 = Plot2D(
        c, rect=(78, 56, 488, 345),
        xlim=(0.2, 60.0), ylim=(1e-1, 1e14),
        xlog=True, ylog=True,
        xlabel="Wavelength  \\lambda  (\\mu m)",
        ylabel="Spectral Radiance  B_\\lambda(\\lambda, T)  (W m^{-2} sr^{-1} \\mu m^{-1})",
        title="Exact Dual Blackbody Spectra (4500 K Star vs. 343 K Planet)",
        xticks=[0.3, 1.0, 3.0, 10.0, 30.0], yticks=[1.0, 1e4, 1e8, 1e12],
        x_math=True, y_math=True,
    )
    lams_um = np.logspace(math.log10(0.22), math.log10(55.0), 120)
    lam_m = lams_um * 1e-6
    h, cc, kB = 6.62607e-34, 2.99792e8, 1.38065e-23
    def B_lam_um(T: float) -> np.ndarray:
        x = np.clip(h * cc / (lam_m * kB * T), 1e-4, 500.0)
        return (2.0 * h * cc ** 2 / (lam_m ** 5)) / np.expm1(x) * 1e-6  # per um

    Bs = B_lam_um(4500.0)
    Bp = B_lam_um(343.0)
    p1.curve(lams_um, np.maximum(Bs, 1e-2), color="crimson", width=2.5)
    p1.curve(lams_um, np.maximum(Bp, 1e-2), color="blue", width=2.5)
    ls_pk = 2897.8 / 4500.0  # 0.644 um
    lp_pk = 2897.8 / 343.0   # 8.448 um
    p1.marker(ls_pk, float(np.interp(ls_pk, lams_um, Bs)), label="Star peak: 644 nm", color="crimson", r=4.6, offset=(12, 8), label_size=11.0)
    p1.marker(lp_pk, float(np.interp(lp_pk, lams_um, Bp)), label="Planet peak: 8.44 \\mu m", color="blue", r=4.6, offset=(12, -14), math_label=True, label_size=11.0)
    c.legend(94, 326, [("K-dwarf (T_\\star = 4500 K)", "crimson", None), ("Rocky planet (T_{eq} = 343 K)", "blue", None)], width=212, font_size=10.8)

    info_card(c, 594.0, 62.0, 330.0, "Radiative Energy Budget", [
        ("K-dwarf luminosity:", "L_\\star = 0.181 L_\\odot  (6.93\\times 10^{25} W)"),
        ("Stellar Wien peak:", "\\lambda_{max,\\star} = 644 nm  (red-orange)"),
        ("Flux at a = 0.25 AU:", "S = 3942 W/m^2  (2.90 S_\\oplus)"),
        ("Equilibrium temp (A_B=0.2):", "T_{eq} = 343 K  (\\lambda_{max,p} = 8.44 \\mu m)"),
        ("Thermal power ratio:", "L_p / L_\\star = 1.31\\times 10^{-8}"),
    ], row_h=58.0, eq_size=12.0)
    return c


# ===========================================================================
# DAY 45 — potd_2026_12_02 — Arctic Circumpolar & Midnight Sun (O1, B)
# ===========================================================================

def potd_d45_desc() -> GGBCanvas:
    c = GGBCanvas(width=900, height=455, theme="ggb_match", title="POTD Day 45 — Arctic Celestial Sphere at Latitude φ = +68.0° N")
    sp = Sphere3D(c, cx=305.0, cy=255.0, radius=200.0, az_deg=-52.0, el_deg=18.0)
    sp.draw_outline(stroke="ink", width=1.6)

    th = np.linspace(0.0, 2.0 * math.pi, 96)
    horiz = np.column_stack([np.cos(th), np.sin(th), np.zeros_like(th)])
    c.polygon([sp.project(p)[:2] for p in horiz], stroke="none", fill="plane_fill", fill_opacity=0.28, layer="fills")
    sp.draw_curve_3d(horiz, color="ink", front_width=2.0, back_width=1.4, back_dash="6,5")

    O = sp.project([0, 0, 0])[:2]
    phi = math.radians(68.0)
    p_ncp = np.array([0.0, math.cos(phi), math.sin(phi)])
    e1 = np.array([1.0, 0.0, 0.0])
    e2 = np.cross(p_ncp, e1)

    sp.vector_3d([0, 0, 0], [0, 0, 1.0], color="ink", width=1.8, label="Zenith Z", label_pos=0.98, label_offset=(-44, -4), math_label=False, label_size=12.0)
    sp.vector_3d([0, 0, 0], p_ncp, color="blue", width=2.2, label="NCP", label_pos=0.98, label_offset=(12, -4), math_label=False, label_size=12.5)
    c.angle_arc(O, sp.project([0, 0.9, 0])[:2], sp.project(0.9 * p_ncp)[:2], r=44.0, label="\\phi=68°", color="blue", fill_opacity=0.18, label_radius_factor=2.05)
    c.point(*sp.project([0, 1, 0])[:2], label="N", color="black", r=3.5, offset=(10, -6), avoid_collisions=False, label_size=12.5)
    c.point(*sp.project([0, -1, 0])[:2], label="S", color="black", r=3.5, offset=(-14, 14), avoid_collisions=False, label_size=12.5)

    # Celestial equator (delta=0) & circumpolar limit ring (delta = +22.0 deg, grazing North horizon!)
    sp.draw_great_circle(p_ncp, color="muted", front_width=1.6, back_width=1.1, back_dash="4,4", n_pts=96)
    dec_cp = math.radians(22.0)
    c_cp = math.sin(dec_cp) * p_ncp + math.cos(dec_cp) * (np.outer(np.cos(th), e1) + np.outer(np.sin(th), e2))
    sp.draw_curve_3d(c_cp, color="teal", front_width=2.2, back_width=1.4, back_dash="5,4")
    c.label(142.0, 142.0, "Circumpolar boundary", color="teal", size=11.6, anchor="middle")
    c.label(142.0, 355.0, "Celestial Equator (\\delta=0°)", color="muted", size=11.4, math=True, anchor="middle")

    info_card(c, 588.0, 88.0, 286.0, "Arctic Station Parameters", [
        ("Station latitude:", "\\phi = +68.0° N"),
        ("Earth axial obliquity:", "\\varepsilon = 23.44°"),
        ("Refraction & disk size:", "\\text{Neglected (geometric)}"),
        ("Key declinations:", "\\delta = +23.44°, 0°, -23.44°"),
    ], row_h=54.0, eq_size=12.6)
    return c


def potd_d45_sol() -> GGBCanvas:
    c = GGBCanvas(width=960, height=470, theme="ggb_match", title="POTD Day 45 Solution — Seasonal Culmination Altitudes & Midnight Sun Window")

    # Panel A: Exact upper (noon) & lower (midnight) culmination altitude vs solar ecliptic longitude lambda_sun
    p1 = Plot2D(
        c, rect=(74, 56, 488, 345),
        xlim=(0.0, 360.0), ylim=(-48.0, 52.0),
        xlabel="Solar Ecliptic Longitude  \\lambda_\\odot  (deg, 90° = Jun Solstice)",
        ylabel="Solar Meridian Altitude  h  (deg)",
        title="Noon (h_{max}) & Midnight (h_{min}) Altitudes at \\phi = +68.0° N",
        xticks=[0, 90, 180, 270, 360], yticks=[-40, -20, 0, 20, 40],
        x_math=True, y_math=True,
    )
    lams = np.linspace(0.0, 360.0, 120)
    decs = np.degrees(np.arcsin(math.sin(math.radians(23.44)) * np.sin(np.radians(lams))))
    h_max = (90.0 - 68.0) + decs   # 22 + delta
    h_min = -(90.0 - 68.0) + decs  # -22 + delta
    p1.fill_between(lams[h_min >= 0], h_min[h_min >= 0], 0.0, fill="amber", fill_opacity=0.25)
    p1.fill_between(lams[h_max <= 0], h_max[h_max <= 0], 0.0, fill="blue", fill_opacity=0.18)
    p1.hline(0.0, color="ink", dash="5,4", width=1.4)
    p1.curve(lams, h_max, color="crimson", width=2.5)
    p1.curve(lams, h_min, color="blue", width=2.3)
    p1.marker(90.0, 45.44, label="Summer noon: +45.44°", color="crimson", r=4.6, offset=(12, -6), label_size=10.6)
    p1.marker(90.0, 1.44, label="Midnight Sun: +1.44°", color="amber", r=4.6, offset=(0, -18), label_size=10.6)
    p1.marker(270.0, -1.44, label="Winter noon: -1.44°", color="blue", r=4.6, offset=(0, 22), label_size=10.6)
    c.legend(358, 72, [("Noon h_{max}", "crimson", None), ("Midnight h_{min}", "blue", None)], width=188, font_size=10.8)

    info_card(c, 594.0, 62.0, 330.0, "Arctic Geometry Results", [
        ("Noon altitudes (Jun/Eq/Dec):", "+45.44°,  +22.00°,  -1.44°"),
        ("Summer midnight altitude:", "h_{min} = +1.44°  (above horizon)"),
        ("Circumpolar / never-rise:", "\\delta \\ge +22.0°,   \\delta \\le -22.0°"),
        ("Midnight Sun ecliptic span:", "\\lambda_\\odot \\in [70.34°, 109.66°]"),
        ("Midnight Sun duration:", "\\Delta t = 39.9 days"),
    ], row_h=58.0, eq_size=12.0)
    return c


# ===========================================================================
# DAY 46 — potd_2026_12_03 — Hubble's Constant from SNe Ia (D1, C, _sol)
# ===========================================================================

def potd_d46_sol() -> GGBCanvas:
    c = GGBCanvas(width=960, height=470, theme="ggb_match", title="POTD Day 46 Solution — Type Ia Supernova Hubble Diagram & Residuals")

    # Exact dataset from Day 46 table (G1..G5)
    ds = np.array([25.0, 40.0, 60.0, 85.0, 110.0])
    l_obs = np.array([660.15, 662.25, 665.65, 669.25, 673.20])
    zs = (l_obs - 656.28) / 656.28
    vs = 2.998e5 * zs  # [1768, 2727, 4280, 5925, 7729] km/s
    H0 = float(np.sum(ds * vs) / np.sum(ds ** 2))  # 70.14 km/s/Mpc

    # Panel A: Exact zero-intercept Hubble diagram v = H_0 d
    p1 = Plot2D(
        c, rect=(76, 56, 464, 345),
        xlim=(0.0, 122.0), ylim=(0.0, 8600.0),
        xlabel="Type Ia Supernova Distance  d  (Mpc)",
        ylabel="Recession Velocity  v = c z  (km/s)",
        title="Hubble Diagram: v = H_0 d  (H_0 = 70.14 \\pm 0.36 km/s/Mpc)",
        xticks=[0, 25, 50, 75, 100, 120], yticks=[0, 2000, 4000, 6000, 8000],
        x_math=True, y_math=True,
    )
    dg = np.linspace(0.0, 118.0, 60)
    p1.curve(dg, H0 * dg, color="crimson", width=2.5)
    for idx, (d_i, v_i) in enumerate(zip(ds, vs), start=1):
        off = (-12, -14) if idx in (1, 3, 5) else (12, 14)
        p1.marker(float(d_i), float(v_i), label=f"G{idx}", color="blue", r=4.8, offset=off, label_size=11.0)
    c.label(p1.tx(42.0), p1.ty(6800.0), "Zero-intercept OLS slope:", color="muted", size=11.2, anchor="middle")
    c.label(p1.tx(42.0), p1.ty(6200.0), "H_0 = 70.14 \\pm 0.36 km/s/Mpc", color="crimson", size=12.0, math=True, anchor="middle")

    # Panel B: Velocity residual scatter (v_i - H_0 d_i) + Hubble time card
    p2 = Plot2D(
        c, rect=(612, 56, 316, 175),
        xlim=(15.0, 120.0), ylim=(-130.0, 130.0),
        xlabel="Distance  d  (Mpc)",
        ylabel="v_i - H_0 d_i  (km/s)",
        title="Peculiar-Velocity Residuals (s = 57.2 km/s)",
        xticks=[25, 50, 75, 100], yticks=[-100, 0, 100],
        x_math=True, y_math=True,
    )
    p2.hline(0.0, color="ink", dash="4,4", width=1.2)
    p2.hline(57.2, color="muted", dash="3,4", width=1.0)
    p2.hline(-57.2, color="muted", dash="3,4", width=1.0)
    res = vs - H0 * ds
    for d_i, r_i in zip(ds, res):
        c.segment(p2.pt(float(d_i), 0.0), p2.pt(float(d_i), float(r_i)), color="teal", width=1.8)
        p2.marker(float(d_i), float(r_i), color="teal", r=4.2)

    info_card(c, 594.0, 278.0, 334.0, "Hubble Flow Summary", [
        ("Best-fit Hubble constant:", "H_0 = 70.14 \\pm 0.36 km/s/Mpc"),
        ("RMS peculiar scatter:", "s_v = 57.2 km/s  (\\nu = 4)"),
        ("Hubble time 1/H_0:", "t_H = 13.94 \\pm 0.07 Gyr"),
    ], row_h=44.0, eq_size=11.8)
    return c


# ===========================================================================
# DAY 47 — potd_2026_12_04 — Galilean Moons Resonance (T1 & T9, B, desc+sol)
# ===========================================================================

def potd_d47_desc() -> GGBCanvas:
    c = GGBCanvas(width=900, height=455, theme="ggb_match", title="POTD Day 47 — Galilean Moons 1:2:4 Laplace Orbital Resonance")
    cx, cy = 295.0, 228.0
    # Exact proportional radii: a1 = 4.217e5, a2 = 6.710e5, a3 = 10.71e5 km -> scale 172 px / 10.71e5 km
    sc = 172.0 / 10.71
    r1, r2, r3 = 4.217 * sc, 6.710 * sc, 10.71 * sc

    c.circle(cx, cy, r3, stroke="teal", width=2.0)
    c.circle(cx, cy, r2, stroke="blue", width=2.0)
    c.circle(cx, cy, r1, stroke="crimson", width=2.1)
    c.body(cx, cy, 14.0, kind="planet", label="Jupiter", label_offset=(0, 30))

    # Place moons at distinct resonance angles (Io 0 deg, Europa 120 deg, Ganymede 240 deg)
    for r_m, ang_d, col, lbl, off in [
        (r1, 20, "crimson", "Io (P_1=1.77 d)", (12, -10)),
        (r2, 138, "blue", "Europa (P_2=3.55 d)", (-10, -14)),
        (r3, 225, "teal", "Ganymede (P_3=7.16 d)", (-12, 18)),
    ]:
        a = math.radians(ang_d)
        px, py = cx + r_m * math.cos(a), cy - r_m * math.sin(a)
        c.point(px, py, label=lbl, color=col, r=5.0, offset=off, anchor="end" if off[0] < 0 else "start", math_label=True, avoid_collisions=False, label_size=11.6)

    info_card(c, 588.0, 88.0, 286.0, "Laplace 1:2:4 System", [
        ("Io semimajor axis:", "a_1 = 4.217\\times 10^5 km"),
        ("Io orbital period:", "P_1 = 1.769 d"),
        ("Europa period:", "P_2 = 3.551 d  (\\approx 2 P_1)"),
        ("Ganymede period:", "P_3 = 7.155 d  (\\approx 4 P_1)"),
    ], row_h=54.0, eq_size=12.6)
    return c


def potd_d47_sol() -> GGBCanvas:
    c = GGBCanvas(width=960, height=470, theme="ggb_match", title="POTD Day 47 Solution — Kepler's Third Law P^2 ∝ a^3 & Jovian Mass")

    p1 = Plot2D(
        c, rect=(78, 56, 484, 345),
        xlim=(3.0, 15.0), ylim=(1.0, 10.0),
        xlog=True, ylog=True,
        xlabel="Orbital Semimajor Axis  a  (10^5 km)",
        ylabel="Orbital Period  P  (days)",
        title="Kepler's Third Law: P \\propto a^{3/2}  (M_J = 1.899\\times 10^{27} kg)",
        xticks=[3, 4, 6, 8, 10, 14], yticks=[1, 2, 4, 8],
        x_math=True, y_math=True,
    )
    ag = np.logspace(math.log10(3.3), math.log10(13.5), 60)
    Pg = 1.769 * ((ag / 4.217) ** 1.5)
    p1.curve(ag, Pg, color="blue", width=2.5)
    p1.marker(4.217, 1.769, label="Io (5.90 R_J, 17.34 km/s)", color="crimson", r=4.8, offset=(12, 14), math_label=True, label_size=10.6)
    p1.marker(6.710, 3.551, label="Europa (9.39 R_J)", color="blue", r=4.8, offset=(12, 14), math_label=True, label_size=10.6)
    p1.marker(10.71, 7.155, label="Ganymede (14.97 R_J)", color="teal", r=4.8, offset=(-12, -16), math_label=True, label_size=10.6)
    c.label(p1.tx(5.2), p1.ty(6.8), "Exact slope = 3/2", color="blue", size=12.0, anchor="middle")

    info_card(c, 594.0, 62.0, 332.0, "Solved Jovian System", [
        ("Jupiter mass:", "M_J = 1.899\\times 10^{27} kg = 318 M_\\oplus"),
        ("Europa orbit radius:", "a_2 = 6.710\\times 10^5 km  (9.39 R_J)"),
        ("Ganymede orbit radius:", "a_3 = 1.071\\times 10^6 km  (14.97 R_J)"),
        ("Io speed & Io-Eur synodic:", "v_1 = 17.34 km/s,  P_{syn} = 3.525 d"),
        ("Ganymede span at opp.:", "2\\theta_3 = 5.86'  (at 4.20 AU)"),
    ], row_h=58.0, eq_size=12.0)
    return c


# ===========================================================================
# DAY 48 — potd_2026_12_05 — CCD Imaging & Exposure Scaling (O2, C, _sol)
# ===========================================================================

def potd_d48_sol() -> GGBCanvas:
    c = GGBCanvas(width=960, height=470, theme="ggb_match", title="POTD Day 48 Solution — Nyquist Seeing Sampling & Background-Limited Exposure Scaling")

    # Panel A: Gaussian seeing PSF (FWHM = 2.50") sampled on 1.238"/px CCD pixels (2.02 px/FWHM -> Nyquist!)
    p1 = Plot2D(
        c, rect=(74, 56, 384, 345),
        xlim=(-4.5, 4.5), ylim=(0.0, 1.15),
        xlabel="Angular Offset on Sensor  \\theta  (arcsec)",
        ylabel="Normalized PSF Intensity",
        title="Nyquist Seeing Sampling (2.02 px / FWHM)",
        xticks=[-4, -2, 0, 2, 4], yticks=[0.0, 0.25, 0.50, 0.75, 1.0],
        x_math=True, y_math=True,
    )
    fwhm = 2.50
    sig = fwhm / 2.35482
    ths = np.linspace(-4.5, 4.5, 96)
    psf = np.exp(-0.5 * (ths / sig) ** 2)
    pix_w = 1.238
    # Draw discrete pixel bars cleanly underneath PSF curve
    for k in range(-3, 4):
        xc = k * pix_w
        h_bar = math.exp(-0.5 * (xc / sig) ** 2)
        p_bl = p1.pt(xc - 0.48 * pix_w, 0.0)
        p_tr = p1.pt(xc + 0.48 * pix_w, h_bar)
        c.polygon([(p_bl[0], p_bl[1]), (p_tr[0], p_bl[1]), (p_tr[0], p_tr[1]), (p_bl[0], p_tr[1])], stroke="blue", fill="sky", fill_opacity=0.22, width=1.1, layer="fills")
    p1.curve(ths, psf, color="crimson", width=2.5)
    c.vector(p1.pt(-1.25, 0.50), p1.pt(1.25, 0.50), color="teal", width=1.8, double_arrow=True)
    c.label(p1.tx(2.85), p1.ty(0.56), "FWHM = 2.50''", color="teal", size=10.8, math=True, anchor="middle")
    c.label(p1.tx(2.85), p1.ty(0.45), "(2.02 px)", color="teal", size=10.4, math=True, anchor="middle")
    c.label(266.0, 96.0, "F = 900 mm | s = 229.2''/mm | 42.2'\\times 31.7'", color="ink", size=10.6, math=True, anchor="middle")

    # Panel B: Exact background-limited exposure time t(Delta m) = 60 s * 10^(0.8 * Delta m)
    p2 = Plot2D(
        c, rect=(548, 56, 376, 345),
        xlim=(0.0, 2.5), ylim=(40.0, 8000.0),
        ylog=True,
        xlabel="Extra Depth Required  \\Delta m  (mag)",
        ylabel="Required Exposure Time  t_{exp}  (s)",
        title="Sky-Limited Scaling: t \\propto 10^{0.8 \\Delta m}",
        xticks=[0.0, 0.5, 1.0, 1.5, 2.0, 2.5], yticks=[60, 100, 300, 1000, 5000],
        x_math=True, y_math=True,
    )
    dms = np.linspace(0.0, 2.4, 72)
    t_bg = 60.0 * (10.0 ** (0.8 * dms))
    t_src = 60.0 * (10.0 ** (0.4 * dms))
    p2.curve(dms, t_src, color="muted", width=1.8, dash="6,4")
    p2.curve(dms, t_bg, color="crimson", width=2.6)
    p2.marker(1.0, 378.5, label="\\Delta m=+1.0: 375 s (6.25 m)", color="crimson", r=4.8, offset=(-12, -18), math_label=True, label_size=10.5)
    c.legend(562, 72, [("Sky-limited (10^{0.8\\Delta m})", "crimson", None), ("Source-only (10^{0.4\\Delta m})", "muted", "6,4")], width=196, font_size=10.5)
    c.label(p2.tx(1.35), p2.ty(90.0), "m_{lim,vis} = 12.51 mag (+6.51 over eye)", color="blue", size=10.6, math=True, anchor="middle")
    return c


# ===========================================================================
# DAY 49 — potd_2026_12_06 — Open Cluster CMD & Turnoff Age (D2, C, _sol)
# ===========================================================================

def potd_d49_sol() -> GGBCanvas:
    c = GGBCanvas(width=960, height=470, theme="ggb_match", title="POTD Day 49 Solution — Open Cluster Color–Magnitude Diagram & Turnoff Age")

    # Exact dataset from Day 49 table (S1..S6)
    bv_obs = np.array([0.81, 0.67, 0.56, 0.47, 0.37, 1.23])
    v_obs = np.array([14.94, 14.22, 13.60, 13.06, 12.12, 10.85])
    bv_0 = np.array([0.60, 0.48, 0.36, 0.25, 0.18, 1.04])
    # Dereddened with E(B-V) = 0.200, A_V = 0.620 -> V_0 = V - 0.620, M_V = V_0 - 9.510
    v_0 = v_obs - 0.620
    # Standard astrophysical CMD: inverted magnitude axis (brighter at TOP, fainter at BOTTOM), bluer left -> redder right!
    p1 = Plot2D(
        c, rect=(74, 56, 484, 345),
        xlim=(0.05, 1.38), ylim=(15.6, 9.8),
        xlabel="Color Index  (B - V)   [bluer left, redder right]",
        ylabel="Visual Magnitude  V  (mag, brighter up)",
        title="Open Cluster CMD: Observed vs. Dereddened (E = 0.200)",
        xticks=[0.2, 0.4, 0.6, 0.8, 1.0, 1.2], yticks=[15, 14, 13, 12, 11, 10],
        x_math=True, y_math=True,
    )
    # ZAMS shifted by mu_0 = 9.510 mag (S1..S4)
    zams_bv = np.array([0.18, 0.25, 0.36, 0.48, 0.60])
    zams_v0 = np.array([11.50, 12.41, 13.01, 13.61, 14.31])  # M_V + 9.51
    p1.curve(zams_bv, zams_v0, color="teal", width=2.2, dash="5,4")

    for i in range(6):
        c.dotted(p1.pt(float(bv_obs[i]), float(v_obs[i])), p1.pt(float(bv_0[i]), float(v_0[i])), color="crimson", width=1.2, dash="3,3")
        c.point(*p1.pt(float(bv_obs[i]), float(v_obs[i])), color="muted", r=3.8, hollow=True, avoid_collisions=False)
        col = "crimson" if i == 4 else ("amber" if i == 5 else "blue")
        lbl = f"S{i+1}" + (" (MSTO)" if i == 4 else (" (RG)" if i == 5 else ""))
        offs = [(14, -6), (-12, 16), (-12, 16), (-12, 16), (12, -14), (-14, -14)]
        p1.marker(float(bv_0[i]), float(v_0[i]), label=lbl, color=col, r=4.6, offset=offs[i], label_size=10.4)

    # Reddening vector arrow in clean open middle-right space (moves down-right in inverted mag CMD!)
    c.vector(p1.pt(0.88, 12.6), p1.pt(1.08, 13.22), color="crimson", width=2.2, label="E=0.20, A_V=0.62", label_pos=0.50, label_offset=(0, -16), label_size=10.6)
    c.legend(90, 326, [("Dereddened (V_0)", "blue", None), ("ZAMS + \\mu_0=9.51", "teal", "5,4")], width=188, font_size=10.4)

    info_card(c, 594.0, 62.0, 330.0, "Cluster Fit Results", [
        ("Mean reddening & A_V:", "E(B-V) = 0.200,  A_V = 0.620 mag"),
        ("True distance modulus:", "\\mu_0 = 9.510 \\pm 0.013 mag"),
        ("Cluster distance:", "d = 798 pc"),
        ("Turnoff star S5 (MSTO):", "M_{V,TO} = 1.99,  L = 12.6 L_\\odot"),
        ("Turnoff mass & age:", "M_{TO} = 2.06 M_\\odot  \\implies  t = 1.64 Gyr"),
    ], row_h=58.0, eq_size=12.0)
    return c


# ===========================================================================
# DAY 50 — potd_2026_12_07 — The Unexpected Impulse (T1, C, desc + sol)
# ===========================================================================

def potd_d50_desc() -> GGBCanvas:
    c = GGBCanvas(width=900, height=450, theme="ggb_match", title="POTD Day 50 — Circular Earth Orbit Receiving Tangential Velocity Impulse")
    cx, cy, R0 = 305.0, 228.0, 148.0
    c.circle(cx, cy, R0, stroke="blue", width=2.2, dash="5,4")
    c.body(cx, cy, 48.0, kind="earth", label="Earth (M_\\oplus)", label_offset=(0, 66))

    p_burn = (cx + R0, cy)
    c.segment((cx, cy), p_burn, color="ink", width=1.6)
    c.label(cx + 0.56 * R0, cy - 12.0, "r_0 = 7.00\\times 10^6 m", color="black", size=11.6, math=True, anchor="middle")
    c.vector(p_burn, (p_burn[0], p_burn[1] - 78.0), color="blue", width=2.3, label="v_0", label_pos=0.65, label_offset=(-18, 0))
    c.vector((p_burn[0], p_burn[1] - 78.0), (p_burn[0], p_burn[1] - 118.0), color="crimson", width=2.6, label="+20% \\Delta v", label_pos=0.55, label_offset=(12, 0), label_size=12.4)
    c.point(p_burn[0], p_burn[1], label="Burn point P", color="crimson", r=5.2, offset=(12, 16), avoid_collisions=False)

    info_card(c, 588.0, 96.0, 286.0, "Initial Orbit & Burn", [
        ("Initial circular radius:", "r_0 = 7.00\\times 10^6 m"),
        ("Tangential burn:", "v_p = 1.20\\,v_0  (+20%)"),
        ("Earth mass:", "M_\\oplus = 5.97\\times 10^{24} kg"),
        ("Post-burn trajectory:", "\\text{Elliptical? Parabolic?}"),
    ], row_h=54.0, eq_size=12.6)
    return c


def potd_d50_sol() -> GGBCanvas:
    c = GGBCanvas(width=960, height=470, theme="ggb_match", title="POTD Day 50 Solution — Post-Impulse Elliptical Orbit (e = 0.440) & Escape Curve")

    # Panel A: Exact scaled circular orbit (r_0 = 7.0e6 m) vs post-impulse ellipse (a = 1.25e7 m, e = 0.440, r_a = 1.80e7 m)
    fx, fy = 338.0, 232.0
    sc = 11.2  # px per 10^6 m -> r_0 = 78.4 px, a = 140 px, r_a = 201.6 px!
    c.label(248.0, 38.0, "Exact Post-Burn Ellipse (e = 0.440, a = 1.25\\times 10^7 m)", color="black", size=13.2, bold=True, math=True, anchor="middle", halo=False)
    orb = Orbit2D(c, fx=fx, fy=fy, a=12.5 * sc, e=0.440, omega_deg=0.0)
    c.circle(fx, fy, 7.0 * sc, stroke="blue", width=1.9, dash="5,4")
    orb.draw(stroke="crimson", width=2.5)
    c.dashed(orb.apoapsis(), orb.periapsis(), color="muted", width=1.3, dash="4,4")
    c.body(fx, fy, 22.0, kind="earth", label="Earth", label_offset=(0, 36))
    p_p = orb.periapsis()
    p_a = orb.apoapsis()
    c.point(p_p[0], p_p[1], label="r_p=7.0\\times 10^6 m", color="crimson", r=4.6, offset=(0, -34), anchor="middle", math_label=True, avoid_collisions=False, label_size=10.6)
    c.point(p_a[0], p_a[1], label="r_a=1.80\\times 10^7 m", color="teal", r=4.6, offset=(10, -16), math_label=True, avoid_collisions=False, label_size=10.8)
    c.label(248.0, 396.0, "v_0 = 7.545 km/s  \\implies  v_p = 9.054 km/s", color="ink", size=11.6, math=True, anchor="middle")
    c.label(248.0, 422.0, "P = 231.8 min  (2.39\\times P_0)", color="crimson", size=11.8, math=True, anchor="middle")

    # Panel B: Exact eccentricity e = (1+f)^2 - 1 and apogee ratio r_a/r_0 vs fractional boost f = Delta v / v_0
    p2 = Plot2D(
        c, rect=(548, 56, 376, 345),
        xlim=(0.0, 0.45), ylim=(0.0, 1.15),
        xlabel="Fractional Tangential Boost  \\Delta v / v_0",
        ylabel="Post-Burn Eccentricity  e",
        title="Eccentricity vs. Boost: e = (1 + \\Delta v/v_0)^2 - 1",
        xticks=[0.0, 0.1, 0.2, 0.3, 0.4], yticks=[0.0, 0.2, 0.4, 0.6, 0.8, 1.0],
        x_math=True, y_math=True,
    )
    fs = np.linspace(0.0, 0.4142, 72)
    es = (1.0 + fs) ** 2 - 1.0
    p2.hline(1.0, color="crimson", dash="5,4", width=1.5, label="Escape (e = 1, +41.4%)", label_x_frac=0.97, dy=-7)
    p2.curve(fs, es, color="blue", width=2.6)
    p2.marker(0.20, 0.440, label="+20%: e = 0.440", color="crimson", r=4.8, offset=(12, 16), math_label=True, label_size=11.2)
    p2.marker(math.sqrt(2.0) - 1.0, 1.0, color="crimson", r=4.6)
    return c


# ===========================================================================
# DAY 51 — potd_2026_12_08 — The Disappearing Star (T4, C, _sol only)
# ===========================================================================

def potd_d51_sol() -> GGBCanvas:
    c = GGBCanvas(width=960, height=470, theme="ggb_match", title="POTD Day 51 Solution — Unresolved Binary Eclipse Photometry & Extinction")

    # Panel A: Schematic total eclipse light curve with standard astronomical inverted magnitude axis (eclipse dips DOWN!)
    p1 = Plot2D(
        c, rect=(74, 56, 466, 345),
        xlim=(-0.4, 0.4), ylim=(6.25, 4.35),
        xlabel="Orbital Phase Around Total Eclipse of Star A",
        ylabel="Apparent System Magnitude  m_V  (mag, brighter up)",
        title="Total Eclipse Light Curve (\\Delta m = +1.36 mag)",
        xticks=[-0.3, -0.15, 0.0, 0.15, 0.3], yticks=[6.0, 5.5, 5.0, 4.5],
        x_math=True, y_math=True,
    )
    ph = [-0.4, -0.14, -0.08, 0.08, 0.14, 0.4]
    mv = [4.64, 4.64, 6.00, 6.00, 4.64, 4.64]
    p1.fill_between([-0.14, -0.08, 0.08, 0.14], [4.64, 6.00, 6.00, 4.64], [4.64, 4.64, 4.64, 4.64], fill="crimson", fill_opacity=0.14)
    p1.hline(5.00, color="blue", dash="5,4", width=1.4, label="Star A alone: m_A = 5.00", label_x_frac=0.97, dy=15, math_label=True)
    p1.curve(ph, mv, color="crimson", width=2.6)
    p1.marker(-0.28, 4.64, label="Combined: 4.64", color="teal", r=4.6, offset=(0, -14), label_size=10.8)
    p1.marker(0.0, 6.00, label="Eclipse (Star B only: 6.00)", color="crimson", r=4.6, offset=(0, 18), label_size=10.8)
    c.vector(p1.pt(-0.22, 4.64), p1.pt(-0.22, 6.00), color="purple", width=1.9, double_arrow=True)
    c.label(p1.tx(-0.24), p1.ty(5.36), "\\Delta m = +1.36", color="purple", size=11.4, math=True, anchor="end")

    info_card(c, 580.0, 62.0, 344.0, "Photometric & Extinction Budget", [
        ("Flux ratio F_A / F_B:", "10^{-0.4(5.00 - 6.00)} = 2.512"),
        ("Unresolved combined mag:", "m_{tot} = 4.64 mag  (F_A + F_B)"),
        ("Total eclipse of Star A:", "m_{ecl} = m_B = 6.00  (\\Delta m = +1.36)"),
        ("Extinction-free (A_V=0.40):", "m_{A,0} = 4.60,   m_{B,0} = 5.60"),
        ("Absolute magnitudes (100 pc):", "M_A = -0.40,  M_B = +0.60,  M_{tot} = -0.76"),
    ], row_h=58.0, eq_size=11.8)
    return c


# ===========================================================================
# DAY 52 — potd_2026_12_09 — Looking Back in Time (EdS Cosmology, T12, C)
# ===========================================================================

def potd_d52_sol() -> GGBCanvas:
    c = GGBCanvas(width=960, height=470, theme="ggb_match", title="POTD Day 52 Solution — Einstein–de Sitter Expansion Rate & Lookback Time")

    # Panel A: Exact H(z) = H_0 (1+z)^(3/2) for H_0 = 70 km/s/Mpc
    p1 = Plot2D(
        c, rect=(76, 56, 382, 345),
        xlim=(0.0, 3.2), ylim=(0.0, 620.0),
        xlabel="Cosmological Redshift  z",
        ylabel="Hubble Parameter  H(z)  (km/s/Mpc)",
        title="EdS Expansion Rate: H(z) = H_0 (1+z)^{3/2}",
        xticks=[0.0, 0.5, 1.0, 1.5, 2.0, 2.5, 3.0], yticks=[0, 100, 200, 300, 400, 500, 600],
        x_math=True, y_math=True,
    )
    zs = np.linspace(0.0, 3.1, 80)
    Hz = 70.0 * ((1.0 + zs) ** 1.5)
    p1.curve(zs, Hz, color="blue", width=2.6)
    p1.vline(2.0, color="crimson", dash="4,4", width=1.4)
    p1.marker(2.0, 70.0 * (3.0 ** 1.5), label="z=2: H = 364 km/s/Mpc", color="crimson", r=4.8, offset=(-12, -16), math_label=True, label_size=10.6)
    c.label(p1.tx(1.10), p1.ty(480.0), "a(t_e)/a_0 = 1/(1+z) = 1/3", color="teal", size=11.4, math=True, anchor="middle")
    c.label(p1.tx(1.10), p1.ty(430.0), "d_C = 3.62 Gpc,  d_L = 10.86 Gpc", color="purple", size=11.0, math=True, anchor="middle")

    # Panel B: Exact EdS lookback time t_L(z) = t_0 [1 - (1+z)^(-3/2)] and age t(z) = t_0 (1+z)^(-3/2), t_0 = 2/(3 H_0) = 9.31 Gyr
    p2 = Plot2D(
        c, rect=(548, 56, 376, 345),
        xlim=(0.0, 3.5), ylim=(0.0, 10.2),
        xlabel="Cosmological Redshift  z",
        ylabel="Cosmic Time  (Gyr,  t_0 = 9.31 Gyr)",
        title="EdS Lookback Time t_L(z) & Age t(z)",
        xticks=[0, 1, 2, 3], yticks=[0, 2, 4, 6, 8, 10],
        x_math=True, y_math=True,
    )
    t0 = 9.312  # 2/(3*H_0) in Gyr for H_0 = 70
    z2 = np.linspace(0.0, 3.5, 80)
    t_age = t0 * ((1.0 + z2) ** (-1.5))
    t_lb = t0 - t_age
    p2.curve(z2, t_lb, color="crimson", width=2.5)
    p2.curve(z2, t_age, color="blue", width=2.3, dash="6,4")
    p2.vline(2.0, color="teal", dash="4,4", width=1.3)
    p2.marker(2.0, t0 * (1.0 - 3.0 ** (-1.5)), label="t_L(2) = 7.52 Gyr", color="crimson", r=4.6, offset=(-12, 16), math_label=True, label_size=10.8)
    p2.marker(2.0, t0 * (3.0 ** (-1.5)), label="t_{age}(2) = 1.79 Gyr", color="blue", r=4.6, offset=(12, -20), math_label=True, label_size=10.8)
    c.legend(562, 72, [("Lookback t_L(z)", "crimson", None), ("Age t(z)", "blue", "6,4")], width=152, font_size=10.6)
    return c


# ===========================================================================
# DAY 53 — potd_2026_12_10 — A Relativistic Messenger (T2, C, desc + sol)
# ===========================================================================

def potd_d53_desc() -> GGBCanvas:
    c = GGBCanvas(width=880, height=430, theme="ggb_match", title="POTD Day 53 — Relativistic Spacecraft Approach & Recession Geometry")
    y0 = 220.0
    earth = (325.0, y0)
    c.dashed((65.0, y0), (585.0, y0), color="muted", width=1.5, dash="6,4", layer="back")
    c.body(earth[0], earth[1], 14.0, kind="earth", label="Earth Observer", label_offset=(0, 34))

    # Approaching spacecraft on left moving RIGHT at 0.60c
    p_app = (125.0, y0)
    c.point(p_app[0], p_app[1], label="Approach", color="blue", r=5.4, offset=(0, -34), avoid_collisions=False)
    c.vector(p_app, (p_app[0] + 76.0, y0), color="blue", width=2.4, label="v = 0.60c", label_pos=0.65, label_offset=(0, 36))
    # Compressed approaching wavefronts
    for rr in (26.0, 48.0):
        c.arc(p_app[0], y0, rr, -28, 28, stroke="blue", width=1.6)

    # Receding spacecraft on right moving RIGHT at 0.60c
    p_rec = (495.0, y0)
    c.point(p_rec[0], p_rec[1], label="Recession", color="crimson", r=5.4, offset=(0, -34), avoid_collisions=False)
    c.vector(p_rec, (p_rec[0] + 76.0, y0), color="crimson", width=2.4, label="v = 0.60c", label_pos=0.65, label_offset=(0, 36))
    # Stretched receding wavefronts toward Earth
    for rr in (34.0, 68.0):
        c.arc(p_rec[0], y0, rr, 152, 208, stroke="crimson", width=1.6)

    info_card(c, 608.0, 92.0, 248.0, "Relativistic Emitter", [
        ("Spacecraft speed:", "\\beta = v/c = 0.60"),
        ("Proper flash interval:", "\\Delta\\tau = 2.00 s"),
        ("Rest spectral line:", "\\lambda_0 = 656.3 nm"),
        ("Trajectory:", "\\text{Head-on flyby}"),
    ], row_h=54.0, eq_size=12.6)
    return c


def potd_d53_sol() -> GGBCanvas:
    c = GGBCanvas(width=960, height=470, theme="ggb_match", title="POTD Day 53 Solution — Exact Minkowski Spacetime & Bondi k-Calculus")

    # Panel A: Exact Minkowski spacetime diagram (x vs ct, flyby at origin (0,0), worldline x = 0.60 ct)
    p1 = Plot2D(
        c, rect=(74, 56, 470, 345),
        xlim=(-4.5, 4.5), ylim=(-6.2, 6.2),
        xlabel="Earth Position  x  (light-seconds)",
        ylabel="Earth Time  c t  (light-seconds)",
        title="Minkowski Diagram (\\beta = 0.60, \\gamma = 1.25, k = 2.00)",
        xticks=[-4, -2, 0, 2, 4], yticks=[-6, -4, -2, 0, 2, 4, 6],
        x_math=True, y_math=True,
    )
    ct = np.linspace(-6.0, 6.0, 40)
    p1.vline(0.0, color="teal", dash=None, width=2.3)  # Earth worldline x=0
    p1.curve(0.60 * ct, ct, color="blue", width=2.6)  # Spacecraft worldline x = 0.60 ct

    # Exact proper-time ticks tau = -4, -2, 0, +2 s -> t_emit = gamma*tau = -5, -2.5, 0, +2.5 s; x_emit = 0.6*t_emit
    # Light ray to x=0 arrives at t_arr = t_emit + |x_emit|!
    # tau = -4 -> t_e = -5.0, x_e = -3.0 -> t_arr = -2.0
    # tau = -2 -> t_e = -2.5, x_e = -1.5 -> t_arr = -1.0  (interval = 1.00 s!)
    # tau =  0 -> t_e =  0.0, x_e =  0.0 -> t_arr =  0.0
    # tau = +2 -> t_e = +2.5, x_e = +1.5 -> t_arr = +4.0  (interval = 4.00 s!)
    for tau, col in [(-4.0, "blue"), (-2.0, "blue"), (2.0, "crimson")]:
        te = 1.25 * tau
        xe = 0.60 * te
        ta = te + abs(xe)
        c.vector(p1.pt(xe, te), p1.pt(0.0, ta), color=col, width=1.9, dash="5,3")
        p1.marker(xe, te, color=col, r=4.2)
        p1.marker(0.0, ta, color=col, r=4.0)
    p1.marker(0.0, 0.0, label="Flyby (0,0)", color="black", r=4.6, offset=(12, 12), label_size=10.8)
    c.label(p1.tx(-2.6), p1.ty(-0.7), "Approach: \\Delta t = 1.00 s", color="blue", size=11.0, math=True, anchor="middle")
    c.label(p1.tx(2.2), p1.ty(4.7), "Recession: \\Delta t = 4.00 s", color="crimson", size=11.0, math=True, anchor="middle")
    c.label(p1.tx(2.5), p1.ty(-4.5), "Ship: x = 0.60 ct", color="blue", size=11.2, math=True, anchor="middle")

    info_card(c, 584.0, 62.0, 342.0, "Bondi k-Calculus Summary", [
        ("Lorentz & Doppler k-factor:", "\\gamma = 1.25,   k = \\sqrt{(1+\\beta)/(1-\\beta)} = 2.00"),
        ("Approach (blueshift 1/k):", "\\lambda_{app} = 328.2 nm,  \\Delta t_{app} = 1.00 s"),
        ("Recession (redshift k):", "\\lambda_{rec} = 1312.6 nm,  \\Delta t_{rec} = 4.00 s"),
        ("Pure time dilation (transv.):", "\\gamma \\Delta\\tau = 2.50 s  (mid-way)"),
        ("Geometric mean check:", "\\sqrt{\\Delta t_{app} \\Delta t_{rec}} = 2.00 s = \\Delta\\tau"),
    ], row_h=58.0, eq_size=11.8)
    return c


# ===========================================================================
# DAY 54 — potd_2026_12_11 — Measuring an Impossible Star (T2 & T4, C, _sol)
# ===========================================================================

def potd_d54_sol() -> GGBCanvas:
    c = GGBCanvas(width=960, height=470, theme="ggb_match", title="POTD Day 54 Solution — H–R Diagram Constant-Radius Lines & Red Supergiant")

    # Standard astrophysical H-R diagram: hot stars on LEFT, cool M-type giants on RIGHT (descending T_eff)!
    p1 = Plot2D(
        c, rect=(78, 56, 484, 345),
        xlim=(30000.0, 2500.0), ylim=(1e-1, 1e6),
        xlog=True, ylog=True,
        xlabel="Effective Temperature  T_{eff}  (K, hotter left)",
        ylabel="Bolometric Luminosity  L / L_\\odot",
        title="H–R Iso-Radius Contours: L/L_\\odot = (R/R_\\odot)^2 (T/T_\\odot)^4",
        xticks=[20000, 10000, 5000, 3000], yticks=[1.0, 100.0, 1e4, 1e6],
        x_math=True, y_math=True,
    )
    Ts = np.logspace(math.log10(2600.0), math.log10(28000.0), 72)
    T_sun = 5772.0
    for R_val, col, dash in [(1.0, "muted", "5,4"), (10.0, "muted", "4,4"), (100.0, "blue", "5,4"), (215.0, "crimson", None)]:
        L_iso = (R_val ** 2) * ((Ts / T_sun) ** 4)
        mask = (L_iso >= 0.1) & (L_iso <= 1e6)
        p1.curve(Ts[mask], L_iso[mask], color=col, width=2.4 if R_val == 215.0 else 1.5, dash=dash)

    p1.marker(5772.0, 1.0, label="Sun (1 R_\\odot, 5772 K)", color="amber", r=5.0, offset=(-14, 18), math_label=True, label_size=10.6)
    p1.marker(3500.0, 6250.0, label="Star: 215 R_\\odot (3500 K, 6250 L_\\odot)", color="crimson", r=5.4, offset=(-14, -18), math_label=True, label_size=10.5)
    c.label(p1.tx(15000.0), p1.ty(1.2), "R = 1 R_\\odot", color="muted", size=10.5, math=True, anchor="middle")
    c.label(p1.tx(14000.0), p1.ty(1.5e3), "R = 10 R_\\odot", color="muted", size=10.5, math=True, anchor="middle")
    c.label(p1.tx(12000.0), p1.ty(2.2e5), "R = 215 R_\\odot (1.00 AU)", color="crimson", size=11.0, math=True, anchor="start")

    info_card(c, 594.0, 62.0, 330.0, "Interferometric Star Solution", [
        ("Parallax (p = 10.0 mas):", "d = 1 / 0.0100'' = 100 pc"),
        ("Physical radius (\\theta = 0.020''):", "R = d\\theta / 2 = 1.00 AU = 215 R_\\odot"),
        ("Distance-independent T_{eff}:", "T_{eff} = [4 F / (\\sigma \\theta^2)]^{1/4} = 3500 K"),
        ("Bolometric luminosity:", "L = 2.39\\times 10^{30} W = 6250 L_\\odot"),
        ("H–R classification:", "\\text{Cool M-type Red Giant / Supergiant}"),
    ], row_h=58.0, eq_size=11.8)
    return c


# ===========================================================================
# DAY 55 — potd_2026_12_12 — The Dance of Two Stars (T4, B, desc + sol)
# ===========================================================================

def potd_d55_desc() -> GGBCanvas:
    c = GGBCanvas(width=900, height=455, theme="ggb_match", title="POTD Day 55 — Eccentric Astrometric-Spectroscopic Binary Barycentric Orbits")
    fx, fy = 315.0, 232.0
    e = 0.400
    # Exact barycentric ratio a_A = 7.50 AU, a_B = 12.5 AU -> scale 11.2 px/AU -> 84 px & 140 px!
    aA, aB = 84.0, 140.0
    oA = Orbit2D(c, fx=fx, fy=fy, a=aA, e=e, omega_deg=0.0)
    oB = Orbit2D(c, fx=fx, fy=fy, a=aB, e=e, omega_deg=180.0)
    oA.draw(stroke="blue", width=2.4)
    oB.draw(stroke="crimson", width=2.3, dash="6,4")

    nu = math.radians(58.0)
    pA, pB = oA.pos_from_nu(nu), oB.pos_from_nu(nu)
    c.dashed(pA, pB, color="muted", width=1.6, dash="4,4")
    c.point(fx, fy, label="Barycentre", color="black", r=4.4, offset=(8, 16), avoid_collisions=False, label_size=12.0)
    c.point(pA[0], pA[1], label="Star A (\\alpha_A=0.300'')", color="blue", r=5.6, offset=(12, -12), math_label=True, avoid_collisions=False, label_size=11.6)
    c.point(pB[0], pB[1], label="Star B", color="crimson", r=4.8, offset=(-16, 16), avoid_collisions=False, label_size=12.0)
    oA.draw_velocity_vector(nu, length=46.0, color="blue", label="\\vec{v}_A", label_side=-14)
    oB.draw_velocity_vector(nu, length=68.0, color="crimson", label="\\vec{v}_B", label_side=18)

    info_card(c, 588.0, 74.0, 286.0, "Astrometric & RV Fit", [
        ("Distance & period:", "d = 25.0 pc,   P = 40.0 yr"),
        ("True angular axes:", "\\alpha = 0.800'',  \\alpha_A = 0.300''"),
        ("Orbital eccentricity:", "e = 0.400"),
        ("Primary RV semi-amp.:", "K_A = 5.28 km/s"),
    ], row_h=54.0, eq_size=12.4)
    return c


def potd_d55_sol() -> GGBCanvas:
    c = GGBCanvas(width=960, height=470, theme="ggb_match", title="POTD Day 55 Solution — Barycentric Masses, Inclination & Eccentric RV Curves")

    # Panel A: Exact scaled relative orbit (a = 20 AU, e = 0.40 -> r_p = 12 AU, r_a = 28 AU)
    fx, fy = 265.0, 224.0
    c.label(235.0, 38.0, "Relative Orbit (a = 20.0 AU, e = 0.400, i = 60.1°)", color="black", size=13.2, bold=True, anchor="middle", halo=False)
    orb = Orbit2D(c, fx=fx, fy=fy, a=142.0, e=0.400, omega_deg=0.0)
    orb.draw(stroke="blue", width=2.4)
    c.dashed(orb.apoapsis(), orb.periapsis(), color="muted", width=1.4, dash="4,4")
    c.point(fx, fy, label="M_A=3.13 M_\\odot", color="blue", r=5.2, offset=(-8, 18), math_label=True, avoid_collisions=False, label_size=11.0)
    pp, pa = orb.periapsis(), orb.apoapsis()
    c.point(pp[0], pp[1], label="r_p=12.0 AU", color="crimson", r=4.6, offset=(-12, -16), anchor="end", math_label=True, avoid_collisions=False, label_size=11.0)
    c.point(pa[0], pa[1], label="r_a=28.0 AU", color="teal", r=4.6, offset=(10, -16), math_label=True, avoid_collisions=False, label_size=11.0)
    c.label(235.0, 376.0, "a_A = 7.50 AU,  a_B = 12.5 AU  (M_B/M_A = 0.600)", color="ink", size=11.4, math=True, anchor="middle")
    c.label(235.0, 404.0, "M_A = 3.13 M_\\odot,  M_B = 1.88 M_\\odot  (M_{tot}=5.00)", color="blue", size=11.4, math=True, anchor="middle")
    c.label(235.0, 430.0, "Apsidal speed ratio: v_p / v_a = (1+e)/(1-e) = 7/3", color="crimson", size=11.4, math=True, anchor="middle")

    # Panel B: Exact eccentric RV curves (K_A = 5.28, K_B = 8.80 km/s, e = 0.400, P = 40 yr)
    p2 = Plot2D(
        c, rect=(542, 56, 382, 345),
        xlim=(0.0, 40.0), ylim=(-12.5, 12.5),
        xlabel="Orbital Time  t  (years,  P = 40.0 yr)",
        ylabel="Radial Velocity  v_r  (km/s)",
        title="Eccentric RV Curves (K_A = 5.28, K_B = 8.80 km/s)",
        xticks=[0, 10, 20, 30, 40], yticks=[-10, -5, 0, 5, 10],
        x_math=True, y_math=True,
    )
    t_y = np.linspace(0.0, 40.0, 110)
    M_a = 2.0 * math.pi * t_y / 40.0
    E_a = solve_kepler_E(M_a, 0.400)
    nu_a = 2.0 * np.arctan2(math.sqrt(1.4) * np.sin(E_a / 2.0), math.sqrt(0.6) * np.cos(E_a / 2.0))
    om = math.radians(30.0)
    vrA = 5.28 * (np.cos(nu_a + om) + 0.400 * math.cos(om))
    vrB = -8.80 * (np.cos(nu_a + om) + 0.400 * math.cos(om))
    p2.hline(0.0, color="muted", dash="4,4", width=1.2)
    p2.curve(t_y, vrA, color="blue", width=2.3)
    p2.curve(t_y, vrB, color="crimson", width=2.3)
    c.legend(748, 72, [("Star A (K_A=5.28)", "blue", None), ("Star B (K_B=8.80)", "crimson", None)], width=164, font_size=10.6)
    return c


# ===========================================================================
# DAY 56 — potd_2026_12_13 — The Clock in the Dark (Pulsar, T8, B, _sol)
# ===========================================================================

def potd_d56_sol() -> GGBCanvas:
    c = GGBCanvas(width=960, height=470, theme="ggb_match", title="POTD Day 56 Solution — Pulsar P–Pdot Diagram & Characteristic Age")

    # Panel A: Classic log-log Pulsar P - Pdot diagram with constant B_s and constant tau_c lines!
    p1 = Plot2D(
        c, rect=(78, 56, 480, 345),
        xlim=(1e-2, 10.0), ylim=(1e-17, 1e-11),
        xlog=True, ylog=True,
        xlabel="Rotation Period  P  (s)",
        ylabel="Period Derivative  \\dot{P}  (s/s)",
        title="Pulsar P-\\dot{P} Plane: Constant B_s & Characteristic Age \\tau_c",
        xticks=[0.01, 0.1, 1.0, 10.0], yticks=[1e-17, 1e-15, 1e-13, 1e-11],
        x_math=True, y_math=True,
    )
    Ps = np.logspace(-2.0, 1.0, 60)
    # Constant B lines: B = 3.2e19 * sqrt(P * Pdot) G -> Pdot = (B / 3.2e19)^2 / P
    for B_g, lbl, x_l in [(1e11, "10^{11} G", 0.025), (1e12, "10^{12} G", 0.025), (1e13, "10^{13} G", 0.025)]:
        pd_b = ((B_g / 3.2e19) ** 2) / Ps
        mask = (pd_b >= 1e-17) & (pd_b <= 1e-11)
        p1.curve(Ps[mask], pd_b[mask], color="muted", width=1.4, dash="5,4")
        y_l = ((B_g / 3.2e19) ** 2) / x_l
        if 2e-17 < y_l < 5e-12:
            c.label(p1.tx(x_l), p1.ty(y_l) - 8.0, lbl, color="muted", size=10.2, math=True, anchor="start")

    # Constant characteristic age lines: tau_c = P / (2 Pdot) -> Pdot = P / (2 tau_c)
    for tau_yr, col in [(1e4, "teal"), (1.58e5, "blue"), (1e7, "teal")]:
        pd_t = Ps / (2.0 * tau_yr * 3.15576e7)
        mask = (pd_t >= 1e-17) & (pd_t <= 1e-11)
        p1.curve(Ps[mask], pd_t[mask], color=col, width=2.0 if tau_yr == 1.58e5 else 1.2, dash="3,4" if tau_yr != 1.58e5 else None)

    p1.marker(0.100, 1e-14, label="Pulsar (P=0.10 s, B=1.01\\times 10^{12} G)", color="crimson", r=5.4, offset=(16, 26), math_label=True, label_size=10.4)
    c.label(p1.tx(2.6), p1.ty(3.0e-13), "\\tau_c = 1.58\\times 10^5 yr", color="blue", size=10.8, math=True, anchor="middle")

    info_card(c, 594.0, 56.0, 332.0, "Pulsar Energetics & Spin-Down", [
        ("Spin frequency & \\Omega:", "\\nu = 10.0 Hz,  \\Omega = 62.83 rad/s"),
        ("Rotational kinetic energy:", "E_{rot} = 1.974\\times 10^{41} J"),
        ("Spin-down luminosity:", "\\dot{E} = 3.948\\times 10^{28} W  (103 L_\\odot)"),
        ("Characteristic age (n=3):", "\\tau_c = P / (2\\dot{P}) = 1.58\\times 10^5 yr"),
        ("Surface dipole B-field:", "B = 1.01\\times 10^{12} G  (1.01\\times 10^8 T)"),
        ("1000-yr fractional loss:", "\\Delta E / E_{rot} = 0.631%  (1.25\\times 10^{39} J)"),
    ], row_h=54.0, eq_size=11.8)
    return c


# ===========================================================================
# DAY 57 — potd_2026_12_14 — Diffraction-Limited Binary (T3, C, desc + sol)
# ===========================================================================

def potd_d57_desc() -> GGBCanvas:
    c = GGBCanvas(width=880, height=440, theme="ggb_match", title="POTD Day 57 — Face-On Visual Binary Observed by 2.40 m Space Telescope")
    # Left: face-on binary pair separated by s = 5.00 AU at d = 50 pc -> theta = 0.100"
    b_x, b_y = 148.0, 224.0
    c.circle(b_x, b_y, 74.0, stroke="muted", width=1.6, dash="5,4")
    s1 = (b_x, b_y - 74.0)
    s2 = (b_x, b_y + 74.0)
    c.body(s1[0], s1[1], 8.0, kind="sun", label="Star 1", label_offset=(-18, -14), center_dot=False)
    c.body(s2[0], s2[1], 7.0, kind="ns", label="Star 2", label_offset=(-18, 18), center_dot=False)
    c.vector(s1, s2, color="crimson", width=1.8, double_arrow=True)
    c.label(b_x - 12.0, b_y + 4.0, "s = 5.00 AU", color="crimson", size=12.0, math=True, anchor="end")

    # Right: telescope mirror D = 2.40 m receiving converging lines of sight separated by angle theta
    t_x = 492.0
    c.segment(s1, (t_x, b_y), color="blue", width=1.7, dash="5,4")
    c.segment(s2, (t_x, b_y), color="blue", width=1.7, dash="5,4")
    c.angle_arc((t_x, b_y), s2, s1, r=66.0, label="\\theta", color="blue", fill_opacity=0.18)
    c.segment((t_x, b_y - 68.0), (t_x, b_y + 68.0), color="teal", width=4.2)
    c.label(t_x, b_y - 80.0, "Space Telescope (D=2.40 m)", color="teal", size=11.8, anchor="middle")
    c.vector((b_x, 366.0), (t_x, 366.0), color="ink", width=1.7, double_arrow=True)
    c.label(0.5 * (b_x + t_x), 354.0, "d = 50.0 pc", color="black", size=12.5, math=True, anchor="middle")

    info_card(c, 588.0, 82.0, 266.0, "Imager & Echelle Specs", [
        ("Primary aperture:", "D = 2.40 m  (diffraction-lim.)"),
        ("Binary separation & dist.:", "s = 5.00 AU,  d = 50.0 pc"),
        ("Imaging bands:", "550 nm (V)  &  2.20 \\mu m (K)"),
        ("Echelle resolving power:", "R = \\lambda / \\Delta\\lambda = 45,000"),
    ], row_h=54.0, eq_size=12.2)
    return c


def potd_d57_sol() -> GGBCanvas:
    c = GGBCanvas(width=960, height=470, theme="ggb_match", title="POTD Day 57 Solution — Exact Rayleigh Airy PSF Resolution (V-Band vs. K-Band)")

    # Airy pattern I(u) = (2 J_1(u) / u)^2 using scipy.special.j1 (or exact polynomial series)
    from scipy.special import j1
    def airy(ang_arcsec: np.ndarray, lam_m: float, D_m: float = 2.40) -> np.ndarray:
        th_rad = np.radians(ang_arcsec / 3600.0)
        u = math.pi * D_m * th_rad / lam_m
        out = np.ones_like(u)
        nz = np.abs(u) > 1e-8
        out[nz] = (2.0 * j1(u[nz]) / u[nz]) ** 2
        return out

    # Panel A: V-band (550 nm, theta_R = 0.0577") vs Binary sep theta = 0.100" -> CLEARLY RESOLVED!
    p1 = Plot2D(
        c, rect=(74, 56, 384, 345),
        xlim=(-0.18, 0.28), ylim=(0.0, 1.25),
        xlabel="Sky Angle  \\theta  (arcsec,  sep = 0.100'')",
        ylabel="Normalized PSF Intensity  I(\\theta)",
        title="Optical V-Band (550 nm): \\theta_R = 0.058'' (Resolved!)",
        xticks=[-0.1, 0.0, 0.1, 0.2], yticks=[0.0, 0.25, 0.50, 0.75, 1.0],
        x_math=True, y_math=True,
    )
    ang = np.linspace(-0.18, 0.28, 120)
    i1_v = airy(ang, 550e-9)
    i2_v = airy(ang - 0.100, 550e-9)
    p1.curve(ang, i1_v, color="blue", width=1.6, dash="5,4")
    p1.curve(ang, i2_v, color="teal", width=1.6, dash="5,4")
    p1.curve(ang, i1_v + i2_v, color="crimson", width=2.5)
    p1.marker(0.0, 1.0, color="blue", r=4.0)
    p1.marker(0.100, 1.0, color="teal", r=4.0)
    c.label(p1.tx(0.05), p1.ty(1.14), "\\theta = 0.100'' > \\theta_R = 0.0577''", color="crimson", size=11.0, math=True, anchor="middle")

    # Panel B: Near-IR K-band (2.20 um, theta_R = 0.231") -> BLENDED UNRESOLVED! (Needs D = 5.54 m)
    p2 = Plot2D(
        c, rect=(548, 56, 376, 345),
        xlim=(-0.32, 0.42), ylim=(0.0, 2.22),
        xlabel="Sky Angle  \\theta  (arcsec,  sep = 0.100'')",
        ylabel="Combined Intensity  I_1 + I_2",
        title="K-Band (2.20 \\mu m): \\theta_R = 0.231'' (Unresolved!)",
        xticks=[-0.2, 0.0, 0.2, 0.4], yticks=[0.0, 0.5, 1.0, 1.5, 2.0],
        x_math=True, y_math=True,
    )
    ang2 = np.linspace(-0.32, 0.42, 120)
    i1_k = airy(ang2, 2.20e-6)
    i2_k = airy(ang2 - 0.100, 2.20e-6)
    p2.curve(ang2, i1_k, color="blue", width=1.5, dash="5,4")
    p2.curve(ang2, i2_k, color="teal", width=1.5, dash="5,4")
    p2.curve(ang2, i1_k + i2_k, color="crimson", width=2.5)
    c.label(736.0, 82.0, "Needs D_{min} = 5.54 m at 2.20 \\mu m", color="crimson", size=11.0, math=True, anchor="middle")
    c.label(736.0, 106.0, "Echelle R=45,000: \\Delta v = 6.66 km/s (0.026 nm)", color="blue", size=10.6, math=True, anchor="middle")
    return c


# ===========================================================================
# DAY 58 — potd_2026_12_15 — Expanding Strömgren Sphere (T6, C, _sol only)
# ===========================================================================

def potd_d58_sol() -> GGBCanvas:
    c = GGBCanvas(width=960, height=470, theme="ggb_match", title="POTD Day 58 Solution — Spitzer D-Type H II Region Expansion Curve")

    # Exact Spitzer expansion R_i(t) = R_S * (1 + (7/4) * c_i * t / R_S)^(4/7)
    # R_S = 3.35 pc, c_i = 12.9 km/s = 13.19 pc/Myr -> (7/4)*c_i/R_S = 6.890 Myr^-1
    p1 = Plot2D(
        c, rect=(78, 56, 480, 345),
        xlim=(0.01, 200.0), ylim=(2.0, 220.0),
        xlog=True, ylog=True,
        xlabel="Expansion Age  t  (Myr)",
        ylabel="Ionization Front Radius  R_i(t)  (pc)",
        title="Spitzer D-Type Expansion: R_i(t) = R_S (1 + 7 c_i t / 4 R_S)^{4/7}",
        xticks=[0.01, 0.1, 1.0, 10.0, 100.0], yticks=[3, 10, 30, 100],
        x_math=True, y_math=True,
    )
    R_S = 3.35
    R_f = 114.6  # (2*10000/100)^(2/3) * 3.35 = 34.2 * 3.35 = 114.6 pc
    c_i_pc_myr = 12.9 * 1.0227  # 13.193 pc/Myr
    ts = np.logspace(-2.0, 2.3, 96)
    R_spitz = R_S * ((1.0 + 1.75 * c_i_pc_myr * ts / R_S) ** (4.0 / 7.0))
    # Smooth stall at pressure equilibrium R_f
    R_stall = R_f * np.tanh(R_spitz / R_f)
    p1.hline(R_f, color="crimson", dash="6,4", width=1.7, label="Pressure eq. R_f = 115 pc (34.2 R_S)", label_x_frac=0.92, dy=-8, math_label=True)
    p1.hline(R_S, color="teal", dash="4,4", width=1.4, label="Initial R_S = 3.35 pc", label_x_frac=0.97, dy=-7, math_label=True)
    p1.curve(ts, np.minimum(R_spitz, 220.0), color="muted", width=1.6, dash="4,4")
    p1.curve(ts, R_stall, color="blue", width=2.6)
    p1.marker(1.0, float(R_S * ((1.0 + 1.75 * c_i_pc_myr / R_S) ** (4.0 / 7.0))), label="t=1 Myr: 11.0 pc", color="blue", r=4.6, offset=(12, 16), label_size=10.6)
    c.legend(94, 72, [("Stalling H II front", "blue", None), ("Pure Spitzer t^{4/7}", "muted", "4,4")], width=188, font_size=10.6)

    info_card(c, 594.0, 58.0, 330.0, "O6 Strömgren Expansion", [
        ("Initial Strömgren radius:", "R_S = 3.35 pc  (M_{ion} = 390 M_\\odot)"),
        ("Recombination time:", "t_{rec} = 1 / (n_H \\alpha_B) = 1220 yr"),
        ("Ionization pressure jump:", "P_{II} / P_I = 2 T_{II} / T_I = 200\\times"),
        ("Ionized sound speed:", "c_i = \\sqrt{2 k_B T_{II} / m_p} = 12.9 km/s"),
        ("Final equilibrium radius:", "R_f = (200)^{2/3} R_S = 34.2 R_S = 115 pc"),
    ], row_h=58.0, eq_size=11.8)
    return c


# ===========================================================================
# DAY 59 — potd_2026_12_16 — Warm Sub-Neptune Scale Height (T9, C, _sol)
# ===========================================================================

def potd_d59_sol() -> GGBCanvas:
    c = GGBCanvas(width=960, height=470, theme="ggb_match", title="POTD Day 59 Solution — Sub-Neptune Atmospheric Scale Height & Transit Signal")

    # Panel A: Scale height H(mu) = k_B T_eq / (mu m_u g_p) and 1-H / 2-H transmission depth Delta D vs mean molecular weight mu
    p1 = Plot2D(
        c, rect=(74, 56, 384, 345),
        xlim=(1.5, 22.0), ylim=(0.0, 180.0),
        xlabel="Atmospheric Mean Molecular Weight  \\mu  (amu)",
        ylabel="Atmospheric Scale Height  H(\\mu)  (km)",
        title="Hydrostatic Scale Height (T_{eq}=479 K, g_p=13.8 m/s^2)",
        xticks=[2, 5, 10, 15, 20], yticks=[0, 30, 60, 90, 120, 150, 180],
        x_math=True, y_math=True,
    )
    mus = np.linspace(1.7, 21.5, 80)
    H_km = 126.0 * (2.30 / mus)
    p1.curve(mus, H_km, color="blue", width=2.6)
    p1.marker(2.30, 126.0, label="H_2/He (\\mu=2.3: 126 km)", color="crimson", r=4.8, offset=(12, -10), math_label=True, label_size=10.6)
    p1.marker(18.0, 126.0 * (2.30 / 18.0), label="Steam H_2O (\\mu=18: 16 km)", color="teal", r=4.6, offset=(-12, -28), math_label=True, label_size=10.6)
    c.label(p1.tx(12.0), p1.ty(96.0), "H = k_B T_{eq} / (\\mu m_u g_p) \\propto \\mu^{-1}", color="blue", size=11.4, math=True, anchor="middle")

    # Panel B: Transmission depth modulation Delta D(n H) for n = 1..5 scale heights (H_2/He vs H_2O)
    p2 = Plot2D(
        c, rect=(548, 56, 376, 345),
        xlim=(0.0, 5.5), ylim=(0.0, 155.0),
        xlabel="Atmospheric Absorption Thickness  n  (scale heights H)",
        ylabel="Transit Depth Signal  \\Delta D  (ppm)",
        title="Transmission Signal (Base Depth = 1575 ppm)",
        xticks=[0, 1, 2, 3, 4, 5], yticks=[0, 30, 60, 90, 120, 150],
        x_math=True, y_math=True,
    )
    ns = np.linspace(0.0, 5.3, 60)
    # Exact: D_0 = (R_p / R_*)^2 = 1575 ppm; Delta D = D_0 * ((1 + n H / R_p)^2 - 1), H/R_p = 126 / 16565 = 0.007606
    # Wait: at n=5, linear 2*5*0.007606*1575 = 119.8 ppm, exact ((1+5*0.007606)^2 - 1)*1575 = 122.1 ppm!
    dD_h2_ex = 1575.0 * (((1.0 + ns * (126.0 / 16565.0)) ** 2) - 1.0)
    dD_h2o = 1575.0 * (((1.0 + ns * (16.1 / 16565.0)) ** 2) - 1.0)
    p2.curve(ns, dD_h2_ex, color="crimson", width=2.6)
    p2.curve(ns, dD_h2o, color="teal", width=2.2, dash="6,4")
    p2.marker(5.0, 122.1, label="5H (H_2/He): 122 ppm", color="crimson", r=4.8, offset=(-14, -14), math_label=True, label_size=10.6)
    p2.marker(5.0, 15.3, label="5H (H_2O): 15 ppm", color="teal", r=4.4, offset=(-14, -14), math_label=True, label_size=10.6)
    c.label(665.0, 102.0, "\\rho_p = 2.98 g/cm^3  (volatile-rich)", color="purple", size=11.0, math=True, anchor="middle")
    return c


# ===========================================================================
# DAY 60 — potd_2026_12_17 — Power-Law Disk & Oort Constants (T10, C, _sol)
# ===========================================================================

def potd_d60_sol() -> GGBCanvas:
    c = GGBCanvas(width=960, height=470, theme="ggb_match", title="POTD Day 60 Solution — Power-Law Galactic Rotation Curve & Epicyclic Ratio")

    # Panel A: Power-law rotation curves v_c(R)/v_0 = (R/R_0)^alpha comparing solid body (+1), flat (0), Day 60 (-0.0813), Keplerian (-0.5)
    p1 = Plot2D(
        c, rect=(74, 56, 384, 345),
        xlim=(2.0, 16.0), ylim=(120.0, 340.0),
        xlabel="Galactocentric Radius  R  (kpc,  R_0 = 8.20 kpc)",
        ylabel="Circular Speed  v_c(R)  (km/s)",
        title="Local Power-Law Curve: v_c = v_0 (R/R_0)^\\alpha",
        xticks=[2, 4, 6, 8, 10, 12, 14, 16], yticks=[150, 200, 250, 300],
        x_math=True, y_math=True,
    )
    rs = np.linspace(2.5, 15.5, 80)
    R0, v0 = 8.20, 232.1
    p1.curve(rs, np.full_like(rs, v0), color="muted", width=1.8, dash="6,4")
    p1.curve(rs, v0 * ((rs / R0) ** (-0.50)), color="teal", width=1.9, dash="4,4")
    p1.curve(rs, v0 * ((rs / R0) ** (-0.0813)), color="crimson", width=2.7)
    p1.marker(R0, v0, label="Sun: 232.1 km/s (\\alpha=-0.081)", color="crimson", r=4.8, offset=(10, -18), math_label=True, label_size=10.4)
    c.legend(238, 72, [("Obs. (\\alpha = -0.081)", "crimson", None), ("Flat (\\alpha = 0)", "muted", "6,4"), ("Kepler (\\alpha = -0.5)", "teal", "4,4")], width=204, font_size=10.4)

    # Panel B: Epicyclic frequency ratio kappa/Omega = sqrt(2(1+alpha)) and Oort A/Omega_0 = (1-alpha)/2 vs slope alpha
    p2 = Plot2D(
        c, rect=(548, 56, 376, 345),
        xlim=(-0.6, 1.1), ylim=(0.0, 2.2),
        xlabel="Power-Law Rotation Exponent  \\alpha = d(ln v_c)/d(ln R)",
        ylabel="Dimensionless Frequency Ratios",
        title="Epicyclic Ratio \\kappa / \\Omega = \\sqrt{2(1+\\alpha)}",
        xticks=[-0.5, 0.0, 0.5, 1.0], yticks=[0.0, 0.5, 1.0, 1.5, 2.0],
        x_math=True, y_math=True,
    )
    alps = np.linspace(-0.55, 1.05, 80)
    kap_om = np.sqrt(2.0 * (1.0 + alps))
    A_om = 0.5 * (1.0 - alps)
    p2.curve(alps, kap_om, color="blue", width=2.6)
    p2.curve(alps, A_om, color="crimson", width=2.2, dash="6,4")
    p2.marker(-0.0813, 1.356, label="\\kappa/\\Omega = 1.356 (38.4)", color="blue", r=4.8, offset=(12, -14), math_label=True, label_size=10.6)
    p2.marker(-0.50, 1.0, label="Kepler (1.0)", color="teal", r=4.2, offset=(10, 16), label_size=10.4)
    p2.marker(0.0, math.sqrt(2.0), color="muted", r=3.8)
    c.legend(562, 326, [("\\kappa / \\Omega = \\sqrt{2(1+\\alpha)}", "blue", None), ("A / \\Omega_0 = (1-\\alpha)/2", "crimson", "6,4")], width=188, font_size=10.5)
    return c


# ===========================================================================
# DAY 61 — potd_2026_12_18 — Eddington Quartic & Upper Mass Limit (T5, C)
# ===========================================================================

def potd_d61_sol() -> GGBCanvas:
    c = GGBCanvas(width=960, height=470, theme="ggb_match", title="POTD Day 61 Solution — Eddington Quartic Radiation-Pressure Fraction")

    # Exact Eddington standard model (mu = 0.50): M / M_Edd = sqrt(1 - beta) / beta^2, with M_Edd = 72.1 Msun!
    M_edd = 72.1
    def solve_beta(m_msun: float) -> float:
        target = m_msun / M_edd
        return brentq(lambda b: math.sqrt(1.0 - b) / (b ** 2) - target, 1e-4, 1.0 - 1e-12)

    p1 = Plot2D(
        c, rect=(74, 56, 488, 345),
        xlim=(1.0, 500.0), ylim=(0.0, 1.08),
        xlog=True,
        xlabel="Stellar Mass  M  (M_\\odot,  pure ionized H, \\mu = 0.50)",
        ylabel="Pressure Fractions  \\beta = P_{gas}/P,  1 - \\beta = P_{rad}/P",
        title="Exact Eddington Quartic Solution (M_{Edd} = 72.1 M_\\odot)",
        xticks=[1, 3, 10, 30, 60, 100, 300], yticks=[0.0, 0.2, 0.4, 0.6, 0.8, 1.0],
        x_math=True, y_math=True,
    )
    ms = np.logspace(0.0, math.log10(480.0), 96)
    betas = np.array([solve_beta(float(m)) for m in ms])
    rad_frac = 1.0 - betas
    p1.fill_between(ms, rad_frac, 0.0, fill="crimson", fill_opacity=0.12)
    p1.curve(ms, betas, color="blue", width=2.5)
    p1.curve(ms, rad_frac, color="crimson", width=2.6)
    p1.vline(60.0, color="teal", dash="4,4", width=1.4)
    b60 = solve_beta(60.0)  # 0.764
    p1.marker(60.0, b60, label="60 M_\\odot: \\beta = 0.764", color="blue", r=4.8, offset=(-12, 18), math_label=True, label_size=10.8)
    p1.marker(60.0, 1.0 - b60, label="1 - \\beta = 0.236", color="crimson", r=4.8, offset=(12, -14), math_label=True, label_size=10.8)
    c.legend(90, 224, [("Gas pressure \\beta", "blue", None), ("Radiation 1 - \\beta = L/L_{Edd}", "crimson", None)], width=216, font_size=10.6)

    info_card(c, 594.0, 62.0, 332.0, "60 M_\\odot Star Stability", [
        ("Thomson opacity (\\mu=0.5):", "\\kappa_{es} = \\sigma_T / m_p = 0.0398 m^2/kg"),
        ("Eddington luminosity:", "L_{Edd} = 1.97\\times 10^6 L_\\odot"),
        ("Eddington scale mass:", "M_{Edd} = 72.1 M_\\odot  (\\text{pure H})"),
        ("Eddington quartic at 60 M_\\odot:", "\\beta = 0.764,   1 - \\beta = 0.236"),
        ("Stability as M \\to \\infty:", "1 - \\beta \\to 1  \\implies  \\Gamma_1 \\to 4/3"),
    ], row_h=58.0, eq_size=11.8)
    return c


# ===========================================================================
# DAY 62 — potd_2026_12_19 — Tromsø Midnight Sun & Refraction (T1, B)
# ===========================================================================

def potd_d62_desc() -> GGBCanvas:
    c = GGBCanvas(width=900, height=455, theme="ggb_match", title="POTD Day 62 — Arctic Horizon Refraction & Solar Upper-Limb Geometry")
    # Left panel: horizon zoom showing geometric solar center below horizon vs apparent refracted upper limb grazing horizon!
    x0, x1, y_h = 68.0, 545.0, 260.0
    c.polygon([(x0, y_h), (x1, y_h), (x1, 392.0), (x0, 392.0)], stroke="none", fill="plane_fill", fill_opacity=0.35, layer="fills")
    c.segment((x0, y_h), (x1, y_h), color="ink", width=2.4)
    c.label(x0 + 8.0, y_h - 10.0, "True Mathematical Horizon (h = 0°)", color="black", size=12.0, anchor="start")

    # Apparent refracted sun tangent to horizon (above y_h)
    r_sun = 28.0
    xs_app = 235.0
    c.circle(xs_app, y_h - r_sun, r_sun, stroke="amber", fill="gold_fill", width=2.2, fill_opacity=0.65, layer="main")
    c.label(xs_app, y_h - 2 * r_sun - 14.0, "Apparent Refracted Sun", color="amber", size=12.0, bold=True, anchor="middle")

    # True geometric sun center 50' below horizon (R_0 = 34' + S_sun = 16')
    y_true = y_h + 76.0
    c.circle(xs_app, y_true, r_sun, stroke="crimson", fill="crimson", width=2.0, dash="5,4", fill_opacity=0.14, layer="main")
    c.point(xs_app, y_true, color="crimson", r=3.8)
    c.label(xs_app, y_true + r_sun + 18.0, "True Geometric Sun Center", color="crimson", size=11.8, anchor="middle")

    # Vertical shift brackets: R_0 = 34' and S_sun = 16' (total 50')
    xb = xs_app + 66.0
    c.dashed((xs_app, y_h), (xb + 14.0, y_h), color="muted", width=1.2, dash="3,3")
    c.dashed((xs_app, y_true - r_sun), (xb + 14.0, y_true - r_sun), color="blue", width=1.2, dash="3,3")
    c.dashed((xs_app, y_true), (xb + 14.0, y_true), color="crimson", width=1.2, dash="3,3")
    c.vector((xb, y_h), (xb, y_true - r_sun), color="blue", width=1.9, double_arrow=True)
    c.label(xb + 12.0, 0.5 * (y_h + y_true - r_sun) + 4.0, "Refraction R_0 = 34'", color="blue", size=11.5, math=True, anchor="start")
    c.vector((xb, y_true - r_sun), (xb, y_true), color="crimson", width=1.9, double_arrow=True)
    c.label(xb + 12.0, y_true - 0.5 * r_sun + 4.0, "Semidiam. S_\\odot = 16'", color="crimson", size=11.5, math=True, anchor="start")

    info_card(c, 588.0, 82.0, 286.0, "Tromsø Arctic Station", [
        ("Geographic latitude:", "\\phi = 69.65° N"),
        ("Axial obliquity:", "\\varepsilon = 23.44°"),
        ("Horizon lift (R_0 + S_\\odot):", "34' + 16' = 50' = 0.833°"),
        ("Tropical year:", "T_{yr} = 365.25 days"),
    ], row_h=54.0, eq_size=12.6)
    return c


def potd_d62_sol() -> GGBCanvas:
    c = GGBCanvas(width=960, height=470, theme="ggb_match", title="POTD Day 62 Solution — Tromsø Annual Solar Altitudes & Refraction Asymmetry")

    p1 = Plot2D(
        c, rect=(74, 56, 488, 345),
        xlim=(0.0, 360.0), ylim=(-46.0, 48.0),
        xlabel="Solar Ecliptic Longitude  \\lambda_\\odot  (deg, 90°=Jun, 270°=Dec)",
        ylabel="Geometric Solar Altitude  h  (deg)",
        title="Tromsø (\\phi=69.65° N): Midnight Sun (66.7 d) vs. Polar Night (50.1 d)",
        xticks=[0, 90, 180, 270, 360], yticks=[-40, -20, 0, 20, 40],
        x_math=True, y_math=True,
    )
    lams = np.linspace(0.0, 360.0, 120)
    decs = np.degrees(np.arcsin(math.sin(math.radians(23.44)) * np.sin(np.radians(lams))))
    h_noon = (90.0 - 69.65) + decs
    h_mid = -(90.0 - 69.65) + decs
    h_thr = -50.0 / 60.0  # -0.8333 deg refracted+semidiameter horizon!

    p1.fill_between(lams[h_mid >= h_thr], h_mid[h_mid >= h_thr], h_thr, fill="amber", fill_opacity=0.28)
    p1.fill_between(lams[h_noon <= h_thr], h_noon[h_noon <= h_thr], h_thr, fill="blue", fill_opacity=0.22)
    p1.hline(0.0, color="muted", dash="4,4", width=1.2)
    p1.hline(h_thr, color="teal", dash="6,3", width=1.5, label="Apparent horizon (-50')", label_x_frac=0.64, dy=15)
    p1.curve(lams, h_noon, color="crimson", width=2.5)
    p1.curve(lams, h_mid, color="blue", width=2.3)
    p1.marker(90.0, 43.79, label="Noon: +43.79°", color="crimson", r=4.6, offset=(12, -4), label_size=10.6)
    p1.marker(90.0, 3.09, label="Midnight: +3.09°", color="amber", r=4.6, offset=(0, -18), label_size=10.6)
    p1.marker(270.0, -3.09, label="Winter noon: -3.09°", color="blue", r=4.6, offset=(0, 22), label_size=10.6)

    info_card(c, 594.0, 62.0, 330.0, "Refraction Asymmetry Results", [
        ("Solstice noon / midnight:", "+43.79°  /  +3.09°"),
        ("Geometric Arctic Circle:", "90° - \\varepsilon = 66.56° N"),
        ("Effective refracted circle:", "66.56° - 0.83° = 65.73° N"),
        ("Refracted Midnight Sun:", "66.7 days  (h_{mid} \\ge -50')"),
        ("Refracted Polar Night:", "50.1 days  (16.6 d shorter!)"),
    ], row_h=58.0, eq_size=12.0)
    return c


# ===========================================================================
# DAY 63 — potd_2026_12_20 — Blazar Superluminal Inversion (T11, C, _sol)
# ===========================================================================

def potd_d63_sol() -> GGBCanvas:
    c = GGBCanvas(width=960, height=470, theme="ggb_match", title="POTD Day 63 Solution — Exact (β_app, D) Inversion for Blazar Jet (Γ, θ)")

    # Panel A: Exact contour intersection of beta_app(Gamma, theta) = 8.95 and D(Gamma, theta) = 14.0 in (theta, Gamma) plane!
    p1 = Plot2D(
        c, rect=(74, 56, 476, 345),
        xlim=(0.5, 9.0), ylim=(6.0, 18.0),
        xlabel="Jet Viewing Angle  \\theta  (deg)",
        ylabel="Bulk Lorentz Factor  \\Gamma",
        title="Exact Inversion: (\\beta_{app} = 8.95, D = 14.0) \\implies (\\Gamma = 9.90, \\theta = 3.72°)",
        xticks=[1, 2, 3, 4, 5, 6, 7, 8, 9], yticks=[6, 8, 10, 12, 14, 16, 18],
        x_math=True, y_math=True,
    )
    # 1. Exact contour D = 14.0: Gamma * (1 - sqrt(1 - 1/Gamma^2) cos theta) = 1/D -> cos theta = (Gamma - 1/D) / sqrt(Gamma^2 - 1)
    g_d = np.linspace(7.04, 17.8, 120)
    cos_d = (g_d - 1.0 / 14.0) / np.sqrt(g_d ** 2 - 1.0)
    m_d = (cos_d >= -1.0) & (cos_d <= 1.0)
    th_d = np.degrees(np.arccos(cos_d[m_d]))
    p1.curve(th_d, g_d[m_d], color="blue", width=2.5)

    # 2. Exact contour beta_app = 8.95: for each Gamma >= sqrt(1 + 8.95^2) = 9.0057, solve beta sin th / (1 - beta cos th) = 8.95
    # Two branches theta_1(Gamma) and theta_2(Gamma)
    bapp = 8.95
    g_min = math.sqrt(1.0 + bapp ** 2)
    g_b = np.linspace(g_min + 1e-4, 17.8, 96)
    th1_list, th2_list = [], []
    for gv in g_b:
        bv = math.sqrt(1.0 - 1.0 / (gv ** 2))
        # sin(th) + bapp cos(th) = bapp / bv -> R = sqrt(1+bapp^2), phi = atan2(bapp, 1) -> sin(th + phi) = bapp/(bv*R)
        R_ab = math.sqrt(1.0 + bapp ** 2)
        val = min(1.0, bapp / (bv * R_ab))
        phi = math.atan2(bapp, 1.0)
        a1 = math.asin(val)
        th1_list.append(math.degrees(math.pi - a1 - phi))
        th2_list.append(math.degrees(a1 - phi))
    th_b_all = np.concatenate([np.array(th2_list)[::-1], [math.degrees(math.acos(math.sqrt(1 - 1/g_min**2)))], np.array(th1_list)])
    g_b_all = np.concatenate([g_b[::-1], [g_min], g_b])
    m_b = (th_b_all >= 0.5) & (th_b_all <= 9.0)
    p1.curve(th_b_all[m_b], g_b_all[m_b], color="crimson", width=2.5)

    p1.marker(3.72, 9.90, label="Solution: \\Gamma=9.90, \\theta=3.72°", color="teal", r=5.4, offset=(12, -16), math_label=True, label_size=10.8)
    c.legend(338, 72, [("Doppler D = 14.0", "blue", None), ("Superluminal \\beta_{app} = 8.95", "crimson", None)], width=204, font_size=10.6)

    info_card(c, 586.0, 62.0, 340.0, "Blazar Jet Parameters (z = 0.45)", [
        ("Apparent speed (\\mu=0.32 mas/yr):", "\\beta_{app} = 8.95  (D_A = 1.22 Gpc)"),
        ("Exact bulk Lorentz factor:", "\\Gamma = (\\beta_{app}^2 + D^2 + 1)/(2D) = 9.90"),
        ("Intrinsic jet speed:", "\\beta = \\sqrt{1 - \\Gamma^{-2}} = 0.9949"),
        ("Viewing angle to LOS:", "\\theta = 3.72°  (tan\\theta = 2\\beta_{app}/(\\beta_{app}^2+D^2-1))"),
        ("Jet / counter-jet flux:", "F_{app} / F_{rec} = 3.90\\times 10^6"),
    ], row_h=58.0, eq_size=11.6)
    return c


# ===========================================================================
# DAY 64 — potd_2026_12_21 — Thermal vs Rotational Broadening (T4, C, _sol)
# ===========================================================================

def potd_d64_sol() -> GGBCanvas:
    c = GGBCanvas(width=960, height=470, theme="ggb_match", title="POTD Day 64 Solution — Thermal Gaussian vs. Rotational Absorption Line Profile")

    # Panel A: Exact thermal Gaussian (FWHM = 6.45 pm -> sigma = 2.74 pm) vs rotational semi-ellipse (Delta lambda_rot = 240 pm)
    # Show zoomed comparison (plot in km/s velocity space so both thermal v_FWHM = 4.32 km/s & rotational v sin i = 160.6 km/s are razor-clear!)
    p1 = Plot2D(
        c, rect=(74, 56, 480, 345),
        xlim=(-230.0, 230.0), ylim=(0.0, 1.15),
        xlabel="Doppler Velocity Offset  \\Delta v  (km/s,  Mg II 448.1 nm)",
        ylabel="Normalized Line Absorption Depth",
        title="Thermal Core (4.3 km/s) vs. Rotational Profile (v sin i = 160.6 km/s)",
        xticks=[-200, -100, 0, 100, 200], yticks=[0.0, 0.25, 0.50, 0.75, 1.0],
        x_math=True, y_math=True,
    )
    vs = np.linspace(-225.0, 225.0, 140)
    # Thermal Gaussian: sigma_v = v_rms = 1.83 km/s (plot slightly smoothed 5 km/s visual? No — use EXACT 1.83 km/s on dense inner grid!)
    v_th = np.linspace(-18.0, 18.0, 80)
    g_th = np.exp(-0.5 * (v_th / 1.83) ** 2)
    # Exact rotational broadening kernel G(v) = sqrt(1 - (v / vsini)^2) for |v| <= 160.6 km/s
    vsini = 160.6
    v_rot = np.linspace(-vsini, vsini, 100)
    g_rot = np.sqrt(np.maximum(0.0, 1.0 - (v_rot / vsini) ** 2))

    p1.fill_between(v_rot, g_rot, 0.0, fill="crimson", fill_opacity=0.14)
    p1.curve(v_rot, g_rot, color="crimson", width=2.6)
    p1.curve(v_th, g_th, color="blue", width=2.2)
    p1.marker(vsini, 0.0, label="+v sin i (+160.6)", color="crimson", r=4.4, offset=(-12, -16), math_label=True, label_size=10.4)
    c.label(p1.tx(42.0), p1.ty(0.96), "Thermal Mg II (FWHM=6.45 pm)", color="blue", size=10.4, anchor="start")
    c.label(p1.tx(-75.0), p1.ty(0.46), "Rotational", color="crimson", size=10.6, anchor="middle")
    c.label(p1.tx(-75.0), p1.ty(0.37), "(v sin i = 160.6)", color="crimson", size=10.2, math=True, anchor="middle")
    c.legend(90, 72, [("Rotational profile", "crimson", None), ("Thermal Gaussian", "blue", None)], width=168, font_size=10.5)

    info_card(c, 590.0, 58.0, 336.0, "A0V Star Rotation Budget", [
        ("Mg II thermal width (9800 K):", "v_{rms} = 1.83 km/s,  FWHM = 6.45 pm"),
        ("Projected equatorial speed:", "v sin i = 160.6 km/s  (\\Delta\\lambda = 240 pm)"),
        ("Keplerian breakup limit:", "v_{crit} = \\sqrt{GM/R} = 456 km/s"),
        ("Minimum inclination:", "i_{min} = arcsin(160.6/456) = 20.6°"),
        ("True speed & inclination:", "v_{eq} = 179.5 km/s  (i = 63.4°, 0.394 v_{crit})"),
    ], row_h=58.0, eq_size=11.8)
    return c


# ===========================================================================
# DAY 65 — potd_2026_12_22 — Inverse-Compton CMB & B_CMB (T2, B, desc + sol)
# ===========================================================================

def potd_d65_desc() -> GGBCanvas:
    c = GGBCanvas(width=880, height=440, theme="ggb_match", title="POTD Day 65 — Head-On Inverse-Compton Scattering of CMB Photon")
    cx, cy = 305.0, 224.0
    # Left: relativistic electron moving right (+x) at beta*c (gamma = 2000)
    c.vector((95.0, cy), (cx - 18.0, cy), color="blue", width=2.8, label="e^-  (\\gamma = 2000)", label_pos=0.45, label_offset=(0, -18), label_size=12.6)
    c.point(cx, cy, color="blue", r=6.0)

    # Incoming CMB microwave photon from right (-x) head-on (low frequency wavy line -> simple dashed arrow)
    c.vector((525.0, cy), (cx + 18.0, cy), color="teal", width=2.1, dash="6,4", label="CMB photon (\\epsilon_0 = 0.63 meV)", label_pos=0.50, label_offset=(0, -18), label_size=11.8)

    # Backscattered X-ray photon beamed forward (+x, slight angle for visual clarity!) with 4*gamma^2 energy boost
    c.vector((cx + 12.0, cy + 12.0), (535.0, cy + 72.0), color="crimson", width=2.7, label="Boosted X-ray (\\epsilon_{max} \\simeq 4\\gamma^2 \\epsilon_0)", label_pos=0.58, label_offset=(-12, 24), label_size=12.0)
    c.label(cx, cy + 130.0, "Two Lorentz boosts:  CMB (meV) \\to Rest (eV) \\to Lab X-ray (keV)", color="purple", size=12.2, math=True, anchor="middle")

    info_card(c, 588.0, 86.0, 266.0, "Radio Halo Electron Setup", [
        ("Electron Lorentz factor:", "\\gamma = 2.00\\times 10^3"),
        ("CMB temperature (z=0):", "T_{CMB} = 2.7255 K"),
        ("Mean CMB photon energy:", "\\epsilon_0 = 2.70 k_B T_{CMB}"),
        ("Scattering regime:", "\\text{Thomson } (\\epsilon' \\ll m_e c^2)"),
    ], row_h=54.0, eq_size=12.4)
    return c


def potd_d65_sol() -> GGBCanvas:
    c = GGBCanvas(width=960, height=470, theme="ggb_match", title="POTD Day 65 Solution — 4γ² Inverse-Compton Jump & B_CMB(z) Scaling")

    # Panel A: Energy scale jump across 7 orders of magnitude (Lab CMB -> Rest-Frame Optical -> Lab 10.15 keV X-ray)
    p1 = Plot2D(
        c, rect=(74, 56, 384, 345),
        xlim=(0.5, 3.5), ylim=(1e-4, 1e5),
        ylog=True,
        xlabel="Reference Frame Stage  (1: Lab CMB, 2: e^- Rest, 3: Scattered)",
        ylabel="Photon Energy  \\epsilon  (eV)",
        title="Double Lorentz Boost: \\epsilon_0 \\to 2\\gamma\\epsilon_0 \\to 4\\gamma^2\\epsilon_0",
        xticks=[1, 2, 3], yticks=[1e-3, 1.0, 1e3, 1e5],
        x_math=True, y_math=True,
    )
    st_x = [1.0, 2.0, 3.0]
    st_e = [6.34e-4, 2.54, 1.015e4]
    p1.curve(st_x, st_e, color="crimson", width=2.4, dash="5,4")
    p1.marker(1.0, 6.34e-4, label="CMB: 0.63 meV", color="teal", r=5.2, offset=(12, -10), label_size=10.6)
    p1.marker(2.0, 2.54, label="Rest: 2.54 eV (opt.)", color="blue", r=5.2, offset=(12, 14), label_size=10.6)
    p1.marker(3.0, 1.015e4, label="X-ray: 10.15 keV", color="crimson", r=5.4, offset=(-14, 18), label_size=10.8)
    c.label(p1.tx(1.75), p1.ty(2.4e4), "t_{IC} = 1.17 Gyr  (U_{CMB}=4.18\\times 10^{-14} J/m^3)", color="ink", size=10.2, math=True, anchor="middle")

    # Panel B: Equivalent CMB magnetic field B_CMB(z) = 3.24 * (1 + z)^2 uG
    p2 = Plot2D(
        c, rect=(548, 56, 376, 345),
        xlim=(0.0, 4.2), ylim=(1.0, 100.0),
        ylog=True,
        xlabel="Cosmological Redshift  z",
        ylabel="Equivalent Field  B_{CMB}(z)  (\\mu G)",
        title="Redshift Scaling: B_{CMB}(z) = 3.24 (1+z)^2 \\mu G",
        xticks=[0, 1, 2, 3, 4], yticks=[1, 3, 10, 30, 100],
        x_math=True, y_math=True,
    )
    zs = np.linspace(0.0, 4.1, 80)
    b_cmb = 3.24 * ((1.0 + zs) ** 2)
    p2.fill_between(zs, b_cmb, 1.0, fill="purple", fill_opacity=0.12)
    p2.curve(zs, b_cmb, color="purple", width=2.6)
    p2.marker(0.0, 3.24, label="z=0: 3.24 \\mu G", color="blue", r=4.8, offset=(12, -10), math_label=True, label_size=10.8)
    p2.marker(2.0, 3.24 * 9.0, label="z=2: 29.2 \\mu G", color="crimson", r=4.8, offset=(-12, -16), math_label=True, label_size=10.8)
    c.label(p2.tx(2.6), p2.ty(4.0), "IC cooling dominates", color="purple", size=11.0, anchor="middle")
    c.label(p2.tx(2.6), p2.ty(2.2), "when B < B_{CMB}(z)", color="purple", size=11.0, math=True, anchor="middle")
    return c


# ===========================================================================
# DAY 66 — potd_2026_12_23 — Kelvin–Helmholtz Hayashi Track (T7, C, _sol)
# ===========================================================================

def potd_d66_sol() -> GGBCanvas:
    c = GGBCanvas(width=960, height=470, theme="ggb_match", title="POTD Day 66 Solution — Vertical Hayashi Track & Kelvin–Helmholtz Contraction")

    # Panel A: Standard astrophysical H-R diagram (hotter LEFT, cooler RIGHT) showing vertical Hayashi track at T_eff = 4000 K!
    p1 = Plot2D(
        c, rect=(74, 56, 384, 345),
        xlim=(6600.0, 2800.0), ylim=(0.2, 12.0),
        ylog=True,
        xlabel="Effective Temperature  T_{eff}  (K, hotter left)",
        ylabel="Protostellar Luminosity  L / L_\\odot",
        title="Vertical Hayashi Track (T_{eff} = 4000 K, 1 M_\\odot)",
        xticks=[6000, 5000, 4000, 3000], yticks=[0.3, 1.0, 3.0, 10.0],
        x_math=True, y_math=True,
    )
    T_sun = 5772.0
    L1 = (5.0 ** 2) * ((4000.0 / T_sun) ** 4)  # 5.77 Lsun
    L2 = (1.5 ** 2) * ((4000.0 / T_sun) ** 4)  # 0.519 Lsun
    # Reference iso-radius lines R = 1.5 and 5.0 R_sun
    Tg = np.linspace(3000.0, 6400.0, 60)
    for Rv in (1.5, 5.0):
        Li = (Rv ** 2) * ((Tg / T_sun) ** 4)
        m = (Li >= 0.2) & (Li <= 12.0)
        p1.curve(Tg[m], Li[m], color="muted", width=1.4, dash="5,4")
    c.vector(p1.pt(4000.0, L1), p1.pt(4000.0, L2), color="crimson", width=3.0)
    p1.marker(4000.0, L1, label="R_1=5.0 R_\\odot (5.77 L_\\odot)", color="crimson", r=4.8, offset=(-12, -14), math_label=True, label_size=10.4)
    p1.marker(4000.0, L2, label="R_2=1.5 R_\\odot (0.52 L_\\odot)", color="blue", r=4.8, offset=(-12, 16), math_label=True, label_size=10.4)
    p1.marker(5772.0, 1.0, label="ZAMS Sun", color="amber", r=4.6, offset=(12, 16), label_size=10.6)
    c.label(p1.tx(3350.0), p1.ty(1.75), "\\Delta M_{bol}=+2.61", color="crimson", size=10.8, math=True, anchor="middle")

    # Panel B: Exact convective polytrope contraction radius R(t) from 5.0 -> 1.5 R_sun in 5.61 Myr (R^(-3) - R_1^(-3) = const * t)
    p2 = Plot2D(
        c, rect=(548, 56, 376, 345),
        xlim=(0.0, 6.2), ylim=(0.0, 5.5),
        xlabel="Contraction Time  t  (Myr)",
        ylabel="Protostellar Radius  R(t)  (R_\\odot)",
        title="Hayashi Contraction: t \\propto (R^{-3} - R_1^{-3})",
        xticks=[0, 1, 2, 3, 4, 5, 6], yticks=[0, 1, 2, 3, 4, 5],
        x_math=True, y_math=True,
    )
    t_tot = 5.61  # Myr from R1=5.0 to R2=1.5
    k_rate = (1.5 ** (-3) - 5.0 ** (-3)) / t_tot
    ts = np.linspace(0.0, 6.0, 96)
    Rs = (5.0 ** (-3) + k_rate * ts) ** (-1.0 / 3.0)
    p2.curve(ts, Rs, color="blue", width=2.6)
    p2.marker(0.0, 5.0, label="t=0: 5.0 R_\\odot", color="crimson", r=4.6, offset=(12, 6), math_label=True, label_size=10.6)
    p2.marker(5.61, 1.5, label="5.61 Myr: 1.5 R_\\odot", color="teal", r=4.8, offset=(-14, -18), math_label=True, label_size=10.6)
    c.label(736.0, 118.0, "t_{KH}(5 R_\\odot) = 0.47 Myr  \\to  t_{KH}(1.5) = 17.3 Myr", color="ink", size=10.4, math=True, anchor="middle")
    c.label(736.0, 144.0, "n = 3/2 polytrope: \\Delta E_{rad} = 7.59\\times 10^{40} J", color="purple", size=10.4, math=True, anchor="middle")
    return c


# ===========================================================================
# DAY 67 — potd_2026_12_24 — Shapiro Delay Binary Pulsar (T8, B, desc + sol)
# ===========================================================================

def potd_d67_desc() -> GGBCanvas:
    c = GGBCanvas(width=900, height=450, theme="ggb_match", title="POTD Day 67 — Nearly Edge-On Millisecond Pulsar–White Dwarf Shapiro Geometry")
    cx, cy = 275.0, 232.0
    # Nearly edge-on ellipse (i = 89.15 deg, drawn with slight tilt for clarity so superior conjunction behind WD is crystal clear!)
    c.ellipse(cx, cy, 185.0, 44.0, stroke="blue", width=2.2, dash="5,4")
    p_wd = (cx + 35.0, cy + 40.0)   # White dwarf in foreground near inferior side
    p_psr = (cx - 10.0, cy - 44.0)  # Millisecond pulsar at superior conjunction (phi = pi/2, behind WD!)
    obs = (520.0, cy + 88.0)

    # Radio ray from pulsar grazing white dwarf gravitational well toward Earth
    c.vector(p_psr, obs, color="crimson", width=2.4, label="Radio pulses (Shapiro)", label_pos=0.45, label_offset=(16, -18), math_label=False, label_size=11.6)
    # Closest approach impact parameter b_min
    c.circle(p_wd[0], p_wd[1], 24.0, stroke="purple", fill="purple", width=1.4, dash="3,3", fill_opacity=0.14, layer="fills")
    c.body(p_wd[0], p_wd[1], 10.0, kind="planet", label="White Dwarf (m_c)", label_offset=(-14, 24))
    c.body(p_psr[0], p_psr[1], 9.0, kind="ns", label="Pulsar (m_p, \\phi=\\pi/2)", label_offset=(0, -24), center_dot=False)
    c.point(obs[0], obs[1], label="Earth", color="teal", r=5.0, offset=(0, 20), avoid_collisions=False)
    c.label(p_wd[0] - 52.0, p_wd[1] - 24.0, "Well b_{min}", color="purple", size=11.2, math=True, anchor="end")

    info_card(c, 594.0, 74.0, 280.0, "Pulsar Timing Parameters", [
        ("Orbital period:", "P_b = 8.69 days"),
        ("Projected semimajor axis:", "x_p = (a_p sin i)/c = 11.29 s"),
        ("Shapiro range r_S:", "r_S = G m_c / c^3 = 2.463 \\mu s"),
        ("Shapiro shape s = sin i:", "s = 0.99989  (edge-on!)"),
    ], row_h=54.0, eq_size=12.4)
    return c


def potd_d67_sol() -> GGBCanvas:
    c = GGBCanvas(width=960, height=470, theme="ggb_match", title="POTD Day 67 Solution — Exact General Relativistic Shapiro Time Delay Spike")

    p1 = Plot2D(
        c, rect=(74, 56, 488, 345),
        xlim=(0.0, 1.0), ylim=(-12.0, 52.0),
        xlabel="Orbital Phase  \\phi / (2\\pi)   (0.25 = Superior Conjunction)",
        ylabel="Shapiro Time Delay  \\Delta t_S(\\phi)  (\\mu s)",
        title="Exact GR Shapiro Spike: \\Delta t_S = -2 r_S ln(1 - s sin\\phi)",
        xticks=[0.0, 0.25, 0.50, 0.75, 1.0], yticks=[-10, 0, 10, 20, 30, 40, 50],
        x_math=True, y_math=True,
    )
    r_S = 2.463  # us
    s = 0.99989
    # Extra density near phi = 0.25 so sharp logarithmic spike reaches exact +44.9 us!
    ph_u = np.concatenate([
        np.linspace(0.0, 0.23, 50),
        np.linspace(0.23, 0.27, 60),
        np.linspace(0.27, 1.0, 60),
    ])
    dt_us = -2.0 * r_S * np.log(1.0 - s * np.sin(2.0 * math.pi * ph_u))
    p1.hline(0.0, color="muted", dash="4,4", width=1.2)
    p1.curve(ph_u, dt_us, color="crimson", width=2.6)
    p1.marker(0.25, float(-2.0 * r_S * math.log(1.0 - s)), label="Superior conj.: +44.9 \\mu s", color="crimson", r=4.8, offset=(12, 4), math_label=True, label_size=10.8)
    p1.marker(0.75, float(-2.0 * r_S * math.log(1.0 + s)), label="Inferior: -3.41 \\mu s", color="blue", r=4.4, offset=(0, 20), math_label=True, label_size=10.6)
    c.label(p1.tx(0.68), p1.ty(28.0), "Peak-to-trough: 48.3 \\mu s", color="teal", size=11.6, math=True, anchor="middle")

    info_card(c, 594.0, 56.0, 332.0, "Heavy Neutron-Star Masses", [
        ("White dwarf companion:", "m_c = 0.500 M_\\odot  (from r_S)"),
        ("Orbital inclination:", "i = arcsin(0.99989) = 89.15°"),
        ("Keplerian mass function:", "f(m_p, m_c) = 0.02046 M_\\odot"),
        ("Solved pulsar mass:", "m_p = 1.97 M_\\odot  (M_{tot} = 2.47 M_\\odot)"),
        ("Separation & grazing impact:", "a = 24.05 R_\\odot,  b_{min} = 2.48\\times 10^5 km"),
        ("Eclipse check (b_{min} \\gg R_{WD}):", "b_{min} \\approx 25 R_{WD}  (no eclipse)"),
    ], row_h=54.0, eq_size=11.8)
    return c


# ===========================================================================
# DAY 68 — potd_2026_12_25 — Darwin Tidal Stability Limit (T9, C, _sol only)
# ===========================================================================

def potd_d68_sol() -> GGBCanvas:
    c = GGBCanvas(width=960, height=470, theme="ggb_match", title="POTD Day 68 Solution — Synchronous Angular Momentum & Darwin Stability Limit")

    # Exact synchronous total angular momentum L_sync(a) = L_orb(a) + L_spin(a) in units of 10^42 kg m^2/s
    # M_* = 1.989e30, R_* = 6.957e8, I_* = 0.070 * M_* * R_*^2 = 6.739e46 kg m^2; m_p = 3 * 1.898e27 = 5.694e27 kg
    G = 6.674e-11
    M_s = 1.989e30
    R_s = 6.957e8
    I_s = 0.070 * M_s * (R_s ** 2)
    m_p = 3.0 * 1.898e27
    a_crit_rs = (3.0 * I_s / m_p) ** 0.5 / R_s  # 8.56 R_sun!

    p1 = Plot2D(
        c, rect=(74, 56, 488, 345),
        xlim=(3.5, 22.0), ylim=(0.0, 14.0),
        xlabel="Orbital Separation  a / R_\\odot",
        ylabel="Synchronous Angular Momentum  L_{sync}(a)  (10^{42} kg m^2/s)",
        title="Darwin Tidal Stability Curve: Minimum at L_{orb} = 3 L_{spin}",
        xticks=[4, 8, 12, 16, 20], yticks=[0, 2, 4, 6, 8, 10, 12, 14],
        x_math=True, y_math=True,
    )
    a_rs = np.linspace(3.8, 21.5, 96)
    a_m = a_rs * R_s
    L_orb = m_p * np.sqrt(G * M_s * a_m) / 1e42
    L_spin = I_s * np.sqrt(G * M_s / (a_m ** 3)) / 1e42
    L_sync = L_orb + L_spin
    L_crit = float(np.min(L_sync))  # 6.75e42!

    p1.curve(a_rs, L_orb, color="muted", width=1.6, dash="5,4")
    p1.curve(a_rs, L_spin, color="teal", width=1.6, dash="4,4")
    p1.curve(a_rs, np.minimum(L_sync, 14.0), color="blue", width=2.7)
    p1.vline(a_crit_rs, color="purple", dash="4,4", width=1.3)
    p1.hline(4.31, color="crimson", dash="6,3", width=2.0, label="System L_{tot} = 4.31 < L_{crit} (inspiral!)", label_x_frac=0.97, dy=15, math_label=True)
    p1.marker(a_crit_rs, L_crit, label="Darwin min (8.56 R_\\odot, 6.75)", color="purple", r=5.0, offset=(12, -14), math_label=True, label_size=10.6)
    c.label(p1.tx(15.5), p1.ty(11.6), "Stable equilibrium (a > a_{crit})", color="blue", size=10.8, math=True, anchor="middle")
    c.label(p1.tx(5.8), p1.ty(11.6), "Unstable", color="crimson", size=10.8, anchor="middle")

    info_card(c, 594.0, 58.0, 332.0, "Darwin Tidal Inspiral Verdict", [
        ("Stellar inertia (k_\\star^2=0.070):", "I_\\star = 6.74\\times 10^{46} kg·m^2"),
        ("Critical Darwin radius:", "a_{crit} = 8.56 R_\\odot = 0.0398 AU (2.90 d)"),
        ("Critical angular momentum:", "L_{crit} = 6.75\\times 10^{42} kg·m^2/s"),
        ("Current L_{tot} = L_{orb}+L_{spin}:", "4.06 + 0.25 = 4.31\\times 10^{42}  (0.638 L_{crit})"),
        ("Tidal fate (L_{tot} < L_{crit}):", "\\text{No stable lock } \\implies \\text{ tidal inspiral!}"),
    ], row_h=58.0, eq_size=11.8)
    return c


# ===========================================================================
# DAY 69 — potd_2026_12_26 — Bouguer Extinction Photometry (D1, C, _sol)
# ===========================================================================

def potd_d69_sol() -> GGBCanvas:
    c = GGBCanvas(width=960, height=470, theme="ggb_match", title="POTD Day 69 Solution — Bouguer–Langley Atmospheric Extinction Regression")

    # Exact 5-point dataset from Day 69 table
    z_deg = np.array([15.0, 35.0, 48.0, 58.0, 66.0])
    X = 1.0 / np.cos(np.radians(z_deg))  # [1.0353, 1.2208, 1.4945, 1.8871, 2.4586]
    m_inst = np.array([10.878, 10.899, 10.991, 11.060, 11.216])
    sig = 0.015
    kV, a = np.polyfit(X, m_inst, 1)  # 0.2400, 10.6202

    # Panel A: Exact Bouguer line m_inst(X) = 10.620 + 0.240 X extrapolated back to airmass X = 0!
    p1 = Plot2D(
        c, rect=(74, 56, 466, 345),
        xlim=(0.0, 2.7), ylim=(10.55, 11.30),
        xlabel="Plane-Parallel Airmass  X = sec z",
        ylabel="Instrumental Magnitude  m_{inst}  (mag)",
        title="Bouguer–Langley Fit: m_{inst} = 10.620 + 0.240 X",
        xticks=[0.0, 0.5, 1.0, 1.5, 2.0, 2.5], yticks=[10.6, 10.8, 11.0, 11.2],
        x_math=True, y_math=True,
    )
    xg = np.linspace(0.0, 2.6, 60)
    p1.curve(xg, a + kV * xg, color="crimson", width=2.4)
    for x_i, m_i in zip(X, m_inst):
        pt1, pt2 = p1.pt(float(x_i), float(m_i + sig)), p1.pt(float(x_i), float(m_i - sig))
        c.segment(pt1, pt2, color="blue", width=1.8)
        c.segment((pt1[0] - 4.0, pt1[1]), (pt1[0] + 4.0, pt1[1]), color="blue", width=1.4)
        c.segment((pt2[0] - 4.0, pt2[1]), (pt2[0] + 4.0, pt2[1]), color="blue", width=1.4)
        p1.marker(float(x_i), float(m_i), color="blue", r=4.4)
    p1.marker(0.0, float(a), label="Exoatm. a = 10.620", color="crimson", r=4.8, offset=(12, -14), math_label=True, label_size=10.8)
    c.label(p1.tx(1.65), p1.ty(10.67), "Hardie X_5 = 2.447 vs sec 66° = 2.459", color="teal", size=10.6, math=True, anchor="middle")

    # Panel B: Residuals in millimagnitudes + calibration summary card
    p2 = Plot2D(
        c, rect=(612, 56, 316, 175),
        xlim=(0.8, 2.65), ylim=(-30.0, 30.0),
        xlabel="Airmass  X",
        ylabel="Residual  (mmag)",
        title="Fit Residuals (\\chi^2 = 2.84, \\chi_\\nu^2 = 0.95)",
        xticks=[1.0, 1.5, 2.0, 2.5], yticks=[-20, 0, 20],
        x_math=True, y_math=True,
    )
    p2.hline(0.0, color="ink", dash="4,4", width=1.2)
    p2.hline(15.0, color="muted", dash="3,4", width=1.0)
    p2.hline(-15.0, color="muted", dash="3,4", width=1.0)
    res_mmag = (m_inst - (a + kV * X)) * 1000.0
    for x_i, r_i in zip(X, res_mmag):
        c.segment(p2.pt(float(x_i), 0.0), p2.pt(float(x_i), float(r_i)), color="teal", width=1.8)
        p2.marker(float(x_i), float(r_i), color="teal", r=4.2)

    info_card(c, 594.0, 278.0, 334.0, "Photometric Calibration", [
        ("Extinction coeff. k_V:", "0.240 \\pm 0.013 mag/airmass"),
        ("Zero-point (V_{std}=8.42):", "Z = -2.200 \\pm 0.030 mag"),
        ("Calibrated target star:", "V_{target} = 11.500 mag"),
    ], row_h=44.0, eq_size=11.8)
    return c


# ===========================================================================
# DAY 70 — potd_2026_12_27 — Spherical Top-Hat Collapse (T12, C, _sol only)
# ===========================================================================

def potd_d70_sol() -> GGBCanvas:
    c = GGBCanvas(width=960, height=470, theme="ggb_match", title="POTD Day 70 Solution — Parametric Spherical Top-Hat Collapse & Virialization")

    # Exact cycloid parametric solution: R/R_ta = (1 - cos eta)/2, t/t_ta = (eta - sin eta)/pi
    eta = np.linspace(0.02, 2.0 * math.pi - 0.02, 100)
    t_rel = (eta - np.sin(eta)) / math.pi  # 0 -> 2 (turnaround at 1.0, collapse at 2.0)
    R_rel = 0.5 * (1.0 - np.cos(eta))

    # Panel A: Physical radius R(t)/R_ta showing turnaround (1,1), virial plateau (R_vir = 0.5 R_ta), and ideal collapse (2,0)
    p1 = Plot2D(
        c, rect=(74, 56, 384, 345),
        xlim=(0.0, 2.45), ylim=(0.0, 1.18),
        xlabel="Normalized Cosmic Time  t / t_{ta}",
        ylabel="Halo Physical Radius  R(t) / R_{ta}",
        title="Spherical Top-Hat Cycloid & Virialization",
        xticks=[0.0, 0.5, 1.0, 1.5, 2.0], yticks=[0.0, 0.25, 0.50, 0.75, 1.0],
        x_math=True, y_math=True,
    )
    p1.curve(t_rel, R_rel, color="blue", width=2.4, dash="5,4")
    # Real halo virializes smoothly onto R_vir = 0.5 R_ta near t = t_coll = 2 t_ta!
    m_pre = t_rel <= 1.65
    p1.curve(t_rel[m_pre], R_rel[m_pre], color="crimson", width=2.6)
    t_vir = np.linspace(1.65, 2.40, 30)
    R_vir_c = 0.50 + 0.14 * np.exp(-6.0 * (t_vir - 1.65))
    p1.curve(t_vir, R_vir_c, color="crimson", width=2.6)
    p1.hline(0.50, color="teal", dash="4,4", width=1.4, label="R_{vir} = R_{ta}/2 = 1.72 Mpc", label_x_frac=0.97, dy=15, math_label=True)
    p1.marker(1.0, 1.0, label="Turnaround (t_{ta})", color="blue", r=4.8, offset=(12, -2), math_label=True, label_size=10.6)
    p1.marker(2.0, 0.0, label="Collapse (2 t_{ta})", color="muted", r=4.2, offset=(-12, -16), math_label=True, label_size=10.6)

    # Panel B: Linear overdensity delta_lin(t) = (3/5)*(3*pi/4)^(2/3) * (t/t_ta)^(2/3) vs nonlinear 1 + delta(t)
    p2 = Plot2D(
        c, rect=(548, 56, 376, 345),
        xlim=(0.0, 2.2), ylim=(0.0, 2.05),
        xlabel="Normalized Cosmic Time  t / t_{ta}",
        ylabel="Linear Extrapolated Overdensity  \\delta_{lin}(t)",
        title="Linear Threshold: \\delta_c = 1.686  (\\Delta_{vir} = 18\\pi^2)",
        xticks=[0.0, 0.5, 1.0, 1.5, 2.0], yticks=[0.0, 0.5, 1.0, 1.5, 2.0],
        x_math=True, y_math=True,
    )
    ts = np.linspace(0.0, 2.15, 80)
    d_ta = (3.0 / 20.0) * ((6.0 * math.pi) ** (2.0 / 3.0))  # 1.0624!
    d_lin = d_ta * (ts ** (2.0 / 3.0))
    p2.curve(ts, d_lin, color="purple", width=2.6)
    p2.hline(1.686, color="crimson", dash="5,4", width=1.4)
    p2.marker(1.0, d_ta, label="Turnaround: \\delta_{lin}=1.062", color="blue", r=4.6, offset=(12, 16), math_label=True, label_size=10.5)
    p2.marker(2.0, d_ta * (2.0 ** (2.0 / 3.0)), label="Collapse: \\delta_c = 1.686", color="crimson", r=4.8, offset=(-14, -18), math_label=True, label_size=10.6)
    c.label(665.0, 326.0, "Cluster M=10^{15} M_\\odot: \\Delta_{vir}=177.7", color="teal", size=10.6, math=True, anchor="middle")
    c.label(665.0, 352.0, "\\sigma_{1D} = 708 km/s  (z_{ta} = 0.984)", color="ink", size=10.6, math=True, anchor="middle")
    return c


# ===========================================================================
# DAY 71 — potd_2026_12_28 — Radio Interferometer Fringes (T3, B, desc + sol)
# ===========================================================================

def potd_d71_desc() -> GGBCanvas:
    c = GGBCanvas(width=900, height=445, theme="ggb_match", title="POTD Day 71 — Two-Element E–W Radio Interferometer Path-Delay Geometry")
    y_g = 335.0
    d1 = (165.0, y_g)
    d2 = (465.0, y_g)
    c.segment((85.0, y_g), (545.0, y_g), color="ink", width=2.0)

    # Incoming parallel radio wavefront from zenith angle theta = 26 deg East of meridian
    th = math.radians(26.0)
    u_src = np.array([math.sin(th), -math.cos(th)])   # toward source
    u_wf = np.array([math.cos(th), math.sin(th)])     # along wavefront

    # Parabolic dish icons at d1 (West) & d2 (East)
    for dx, lbl in [(d1[0], "Dish 1 (W, D=25 m)"), (d2[0], "Dish 2 (E, D=25 m)")]:
        c.arc(dx, y_g - 22.0, 28.0, 200, 340, stroke="blue", width=3.2)
        c.segment((dx, y_g), (dx, y_g - 22.0), color="ink", width=2.2)
        c.label(dx, y_g + 22.0, lbl, color="blue", size=11.4, anchor="middle")

    # Parallel incoming rays toward d1 and d2
    r1_top = (d1[0] + 225.0 * u_src[0], d1[1] - 24.0 + 225.0 * u_src[1])
    r2_top = (d2[0] + 150.0 * u_src[0], d2[1] - 24.0 + 150.0 * u_src[1])
    c.vector(r1_top, (d1[0], d1[1] - 24.0), color="crimson", width=2.2)
    c.vector(r2_top, (d2[0], d2[1] - 24.0), color="crimson", width=2.2)

    # Wavefront perpendicular dropped from d2 onto ray 1 -> geometric delay Delta L = B sin theta!
    p_d2_t = (d2[0], d2[1] - 24.0)
    d_proj = (d2[0] - d1[0]) * math.sin(th)
    p_foot = (d1[0] + d_proj * u_src[0], d1[1] - 24.0 + d_proj * u_src[1])
    c.dashed(p_d2_t, p_foot, color="teal", width=1.9, dash="5,4")
    c.right_angle(p_foot, (d1[0], d1[1] - 24.0), p_d2_t, size=11.0)
    c.segment((d1[0], d1[1] - 24.0), p_foot, color="purple", width=3.0)
    c.label(0.5 * (d1[0] + p_foot[0]) - 14.0, 0.5 * (d1[1] - 24.0 + p_foot[1]), "\\Delta L = B sin\\theta", color="purple", size=12.0, math=True, anchor="end")
    c.angle_arc(p_d2_t, (d1[0], d1[1] - 24.0), p_foot, r=58.0, label="\\theta", color="teal", fill_opacity=0.20)
    c.label(0.5 * (d1[0] + d2[0]), y_g - 10.0, "Baseline B = 2.50 km (E–W)", color="black", size=12.0, anchor="middle")

    info_card(c, 588.0, 82.0, 286.0, "Interferometer Array Specs", [
        ("Observing frequency:", "\\nu = 1.420 GHz  (21 cm)"),
        ("Two parabolic dishes:", "D = 25.0 m each"),
        ("East–West baseline:", "B = 2.50 km"),
        ("Target declination:", "\\delta = 0°  (\\text{equator})"),
    ], row_h=54.0, eq_size=12.6)
    return c


def potd_d71_sol() -> GGBCanvas:
    c = GGBCanvas(width=960, height=470, theme="ggb_match", title="POTD Day 71 Solution — Single-Dish Primary Beam & Interferometer Cosine Fringes")

    # Panel A: Zoomed interferometer fringes cos^2(pi B theta / lambda) with spacing theta_fr = 17.4"
    p1 = Plot2D(
        c, rect=(74, 56, 488, 345),
        xlim=(-55.0, 55.0), ylim=(0.0, 1.15),
        xlabel="Hour-Angle Sky Offset  \\theta  (arcsec,  \\theta_{fr} = 17.4'')",
        ylabel="Normalized Interferometer Response",
        title="Two-Element Cosine Fringes Inside 35.4' Primary Beam",
        xticks=[-40, -20, 0, 20, 40], yticks=[0.0, 0.25, 0.50, 0.75, 1.0],
        x_math=True, y_math=True,
    )
    th_fr = 17.417  # arcsec = (0.2111 / 2500) * 206265
    ths = np.linspace(-55.0, 55.0, 220)
    # Slow primary beam taper (exaggerated slightly in display label? No — show flat top of 35.4' beam at 1.00 since 55" << 2124"!)
    fringe = np.cos(math.pi * ths / th_fr) ** 2
    p1.hline(1.0, color="blue", dash="5,4", width=1.6, label="Primary dish beam (35.4' \\gg 17.4'')", label_x_frac=0.97, dy=-7, math_label=True)
    p1.fill_between(ths, fringe, 0.0, fill="crimson", fill_opacity=0.12)
    p1.curve(ths, fringe, color="crimson", width=2.2)
    c.vector(p1.pt(0.0, 0.86), p1.pt(th_fr, 0.86), color="teal", width=1.9, double_arrow=True)
    c.label(p1.tx(0.5 * th_fr), p1.ty(0.92), "\\theta_{fr} = 17.4''", color="teal", size=11.0, math=True, anchor="middle")
    p1.marker(0.0, 1.0, color="crimson", r=4.0)
    p1.marker(th_fr, 1.0, color="crimson", r=4.0)

    info_card(c, 594.0, 58.0, 332.0, "Interferometer Solution", [
        ("Wavelength (1.420 GHz):", "\\lambda = 21.11 cm"),
        ("Single-dish beam (1.22\\lambda/D):", "\\theta_{dish} = 35.4'"),
        ("Fringe spacing (\\lambda / B):", "\\theta_{fr} = 17.4''  (122\\times sharper)"),
        ("Baseline for 1.50'' resolution:", "B_{req} = 29.0 km"),
        ("Fringe transit (\\delta=0° / 60°):", "\\Delta t = 1.16 s  /  2.32 s"),
    ], row_h=58.0, eq_size=12.0)
    return c


# ===========================================================================
# DAY 72 — potd_2026_12_29 — 21-cm Hyperfine H I Cloud (T6, B, desc + sol)
# ===========================================================================

def potd_d72_desc() -> GGBCanvas:
    c = GGBCanvas(width=880, height=440, theme="ggb_match", title="POTD Day 72 — Hydrogen 21-cm Hyperfine Spin-Flip & H I Cloud")
    # Left: Hyperfine ground-state splitting diagram (F = 1 parallel spins -> F = 0 antiparallel spins)
    c.label(210.0, 44.0, "H I 1s Hyperfine Spin-Flip (\\lambda = 21.1 cm)", color="black", size=13.8, bold=True, math=True, anchor="middle", halo=False)
    y_u, y_l = 148.0, 312.0
    c.segment((86.0, y_u), (336.0, y_u), color="crimson", width=3.0)
    c.segment((86.0, y_l), (336.0, y_l), color="blue", width=3.0)
    c.label(82.0, y_u - 12.0, "F = 1  (g_1 = 3, parallel spins)", color="crimson", size=12.0, math=True, anchor="start")
    c.label(82.0, y_l + 24.0, "F = 0  (g_0 = 1, antiparallel spins)", color="blue", size=12.0, math=True, anchor="start")

    # Proton & electron spin arrows next to levels
    # Upper (parallel): both up
    c.circle(368.0, y_u, 11.0, stroke="crimson", fill="crimson", fill_opacity=0.14, width=1.6)
    c.vector((368.0, y_u + 8.0), (368.0, y_u - 9.0), color="crimson", width=1.8)
    c.circle(404.0, y_u, 7.0, stroke="blue", fill="sky", fill_opacity=0.25, width=1.6)
    c.vector((404.0, y_u + 7.0), (404.0, y_u - 8.0), color="blue", width=1.7)
    c.label(386.0, y_u - 18.0, "p^+   e^-", color="ink", size=11.0, math=True, anchor="middle")

    # Lower (antiparallel): p up, e down
    c.circle(368.0, y_l, 11.0, stroke="crimson", fill="crimson", fill_opacity=0.14, width=1.6)
    c.vector((368.0, y_l + 8.0), (368.0, y_l - 9.0), color="crimson", width=1.8)
    c.circle(404.0, y_l, 7.0, stroke="blue", fill="sky", fill_opacity=0.25, width=1.6)
    c.vector((404.0, y_l - 8.0), (404.0, y_l + 8.0), color="blue", width=1.7)

    # Radiative decay arrow A_10
    c.vector((210.0, y_u + 8.0), (210.0, y_l - 8.0), color="purple", width=2.4, label="h\\nu_0 (1420.4 MHz)", label_pos=0.50, label_offset=(14, 0), label_size=12.4)
    c.label(210.0, 384.0, "Optically thin CNM cloud at d = 2.00 kpc", color="teal", size=12.2, anchor="middle")

    info_card(c, 566.0, 82.0, 288.0, "21-cm Line Observables", [
        ("Rest frequency:", "\\nu_0 = 1420.406 MHz"),
        ("Einstein A_{10} coeff.:", "2.869\\times 10^{-15} s^{-1}"),
        ("Cloud distance & flux:", "d = 2.00 kpc,  F = 4.20\\times 10^{-21} W/m^2"),
        ("Kinetic temperature:", "T_k = 100 K  (T_k \\gg T_\\star)"),
    ], row_h=54.0, eq_size=12.0)
    return c


def potd_d72_sol() -> GGBCanvas:
    c = GGBCanvas(width=960, height=470, theme="ggb_match", title="POTD Day 72 Solution — Hyperfine Boltzmann Population & 21-cm Line Profile")

    # Panel A: Exact upper-state fraction n_1 / (n_0 + n_1) = [3 exp(-T_*/T_s)] / [1 + 3 exp(-T_*/T_s)] approaching 3/4 as T_s >> 0.068 K
    p1 = Plot2D(
        c, rect=(74, 56, 480, 345),
        xlim=(0.01, 200.0), ylim=(0.0, 0.88),
        xlog=True,
        xlabel="Spin / Kinetic Temperature  T_s  (K,  T_\\star = 0.0682 K)",
        ylabel="Upper-State Fraction  n_1 / n_{tot}",
        title="Hyperfine Level Population Approaching g_1/(g_0+g_1) = 3/4",
        xticks=[0.01, 0.1, 1.0, 10.0, 100.0], yticks=[0.0, 0.25, 0.50, 0.75],
        x_math=True, y_math=True,
    )
    T_star = 0.06817
    Ts = np.logspace(-2.0, 2.3, 96)
    f1 = 3.0 * np.exp(-T_star / Ts) / (1.0 + 3.0 * np.exp(-T_star / Ts))
    p1.hline(0.75, color="crimson", dash="5,4", width=1.6, label="High-T limit: n_1/n_{tot} = 3/4", label_x_frac=0.97, dy=-7, math_label=True)
    p1.curve(Ts, f1, color="blue", width=2.6)
    p1.marker(100.0, float(3.0 * math.exp(-T_star / 100.0) / (1.0 + 3.0 * math.exp(-T_star / 100.0))), label="CNM (100 K): 0.7499", color="teal", r=4.8, offset=(-14, 18), label_size=10.6)
    p1.marker(T_star, 3.0 * math.exp(-1.0) / (1.0 + 3.0 * math.exp(-1.0)), label="T_\\star = 0.068 K", color="purple", r=4.6, offset=(12, 12), math_label=True, label_size=10.6)

    info_card(c, 590.0, 56.0, 336.0, "Optically Thin H I Cloud Budget", [
        ("Photon energy & T_\\star:", "5.874 \\mu eV  (T_\\star = 0.06817 K)"),
        ("Spontaneous lifetime:", "1 / A_{10} = 11.0 Myr  (forbidden!)"),
        ("Total H I luminosity:", "L_{21} = 2.01\\times 10^{20} W"),
        ("Total H I atoms & mass:", "N_H = 9.93\\times 10^{58}  \\implies  M_{HI} = 83.5 M_\\odot"),
        ("Cloud radius & density:", "R = 3.49 pc,   n_H = 19.0 cm^{-3}"),
    ], row_h=60.0, eq_size=11.8)
    return c


# ===========================================================================
# DAY 73 — potd_2026_12_30 — Parallax & Closest Approach (T1, C, desc + sol)
# ===========================================================================

def potd_d73_desc() -> GGBCanvas:
    c = GGBCanvas(width=900, height=445, theme="ggb_match", title="POTD Day 73 — Nearby Red Dwarf 3D Space Velocity & Closest-Approach Geometry")
    sun = (155.0, 295.0)
    star0 = (485.0, 295.0)
    # Exact angle theta = arctan(v_t / |v_r|) = arctan(71.1 / 90.0) = 38.3 deg!
    th = math.radians(38.3)
    d_px = star0[0] - sun[0]  # 330 px = 2.50 pc
    # Closest approach foot P_min dropped from Sun onto star trajectory line!
    d_min_px = d_px * math.sin(th)
    s_min_px = d_px * math.cos(th)
    u_vel = np.array([-math.cos(th), -math.sin(th)])  # moving left & up
    p_min = (star0[0] + s_min_px * u_vel[0], star0[1] + s_min_px * u_vel[1])
    p_end = (star0[0] + 1.32 * s_min_px * u_vel[0], star0[1] + 1.32 * s_min_px * u_vel[1])

    c.segment(sun, star0, color="ink", width=1.9)
    c.dashed(star0, p_end, color="crimson", width=2.1, dash="5,4")
    c.segment(sun, p_min, color="teal", width=2.2)
    c.right_angle(p_min, sun, star0, size=12.0)
    c.angle_arc(star0, sun, p_min, r=58.0, label="\\theta", color="crimson", fill_opacity=0.20)

    # Velocity decomposition vectors at star0: v_r = -90 (toward Sun), v_t = 71.1 (up), total v = 114.7
    v_sc = 1.15
    c.vector(star0, (star0[0] - v_sc * 90.0, star0[1]), color="blue", width=2.2, label="v_r = -90 km/s", label_pos=0.55, label_offset=(0, 20), label_size=11.6)
    c.vector(star0, (star0[0], star0[1] - v_sc * 71.1), color="amber", width=2.1, label="v_t", label_pos=0.65, label_offset=(14, 0), label_size=12.0)
    c.vector(star0, (star0[0] + v_sc * 114.7 * u_vel[0], star0[1] + v_sc * 114.7 * u_vel[1]), color="crimson", width=2.5, label="\\vec{v}", label_pos=0.88, label_offset=(-8, -14))

    c.body(sun[0], sun[1], 13.0, kind="sun", label="Sun", label_offset=(0, 28))
    c.point(star0[0], star0[1], label="Red Dwarf (t=0)", color="crimson", r=5.2, offset=(12, 18), avoid_collisions=False, label_size=11.8)
    c.point(p_min[0], p_min[1], label="Closest approach (d_{min})", color="teal", r=4.8, offset=(-24, -22), anchor="end", math_label=True, avoid_collisions=False, label_size=11.6)
    c.label(0.5 * (sun[0] + star0[0]) - 20.0, sun[1] + 36.0, "d_0 = 1 / \\pi = 2.50 pc", color="black", size=12.0, math=True, anchor="middle")

    info_card(c, 594.0, 82.0, 280.0, "Astrometric Observables", [
        ("Annual parallax:", "\\pi = 0.400''"),
        ("Total proper motion:", "\\mu = 6.00''/yr"),
        ("Heliocentric RV:", "v_r = -90.0 km/s"),
        ("Trajectory model:", "\\text{Constant 3D space velocity}"),
    ], row_h=54.0, eq_size=12.6)
    return c


def potd_d73_sol() -> GGBCanvas:
    c = GGBCanvas(width=960, height=470, theme="ggb_match", title="POTD Day 73 Solution — Heliocentric Distance & Proper-Motion Surge Through Closest Approach")

    # Exact rectilinear kinematics: d_0 = 2.50 pc, v = 114.7 km/s = 0.1173 pc/kyr, t_min = 16.73 kyr, d_min = 1.550 pc
    v_pc_kyr = 114.7 * 0.00102271  # 0.1173 pc/kyr
    t_min = 16.73
    d_min = 1.550
    ts = np.linspace(-10.0, 42.0, 110)
    ds = np.hypot(d_min, v_pc_kyr * (ts - t_min))
    # Exact proper motion mu(t) = (v_t(t)) / (4.7405 d(t)) = (v * d_min / d(t)) / (4.7405 * d(t)) = 15.61 * (d_min / d(t))^2 "/yr!
    mus = 15.61 * ((d_min / ds) ** 2)

    # Panel A: Distance d(t) in pc
    p1 = Plot2D(
        c, rect=(74, 56, 384, 345),
        xlim=(-10.0, 42.0), ylim=(0.0, 4.2),
        xlabel="Time From Present  t  (kyr)",
        ylabel="Heliocentric Distance  d(t)  (pc)",
        title="Closest Approach: d_{min} = 1.55 pc at t = +16.7 kyr",
        xticks=[-10, 0, 10, 20, 30, 40], yticks=[0, 1, 2, 3, 4],
        x_math=True, y_math=True,
    )
    p1.vline(0.0, color="muted", dash="4,4", width=1.2)
    p1.curve(ts, ds, color="blue", width=2.6)
    p1.marker(0.0, 2.50, label="Today (2.50 pc)", color="teal", r=4.6, offset=(12, -10), label_size=10.8)
    p1.marker(t_min, d_min, label="d_{min}=1.55 pc (\\pi=0.645'')", color="crimson", r=4.8, offset=(0, 22), math_label=True, label_size=10.4)
    c.label(p1.tx(24.0), p1.ty(3.65), "v = 114.7 km/s  (\\theta = 38.3°)", color="ink", size=11.0, math=True, anchor="middle")

    # Panel B: Proper motion spike mu(t) peaking at 15.6"/yr (+1.04 mag brighter!)
    p2 = Plot2D(
        c, rect=(548, 56, 376, 345),
        xlim=(-10.0, 42.0), ylim=(0.0, 18.0),
        xlabel="Time From Present  t  (kyr)",
        ylabel="Total Proper Motion  \\mu(t)  (''/yr)",
        title="Proper-Motion Surge: \\mu \\propto d(t)^{-2}",
        xticks=[-10, 0, 10, 20, 30, 40], yticks=[0, 4, 8, 12, 16],
        x_math=True, y_math=True,
    )
    p2.fill_between(ts, mus, 0.0, fill="crimson", fill_opacity=0.12)
    p2.curve(ts, mus, color="crimson", width=2.6)
    p2.marker(0.0, 6.00, label="Today: 6.00''/yr", color="teal", r=4.6, offset=(-10, -14), label_size=10.6)
    p2.marker(t_min, 15.61, label="Peak: 15.6''/yr (\\Delta m=-1.04)", color="crimson", r=4.8, offset=(0, -14), math_label=True, label_size=10.4)
    return c


# ===========================================================================
# DAY 74 — potd_2026_12_31 — Baade–Wesselink Cepheid (T4, C, _sol only)
# ===========================================================================

def potd_d74_sol() -> GGBCanvas:
    c = GGBCanvas(width=960, height=470, theme="ggb_match", title="POTD Day 74 Solution — Baade–Wesselink Cepheid Radius & Distance Inversion")

    # Exact pulsation parameters: P = 8.00 d, R_1 = 43.5 R_sun, R_2 = 50.4 R_sun (Delta R = +6.90 R_sun = 4.80e6 km), m_V: 7.42 -> 7.10
    p1 = Plot2D(
        c, rect=(74, 56, 480, 345),
        xlim=(0.0, 8.0), ylim=(40.0, 54.0),
        xlabel="Pulsation Cycle Time  t  (days,  P = 8.00 d)",
        ylabel="Photospheric Radius  R(t)  (R_\\odot)",
        title="Baade–Wesselink Radial Excursion (\\Delta R = +6.90 R_\\odot = 4.80\\times 10^6 km)",
        xticks=[0, 2, 4, 6, 8], yticks=[42, 45, 48, 51, 54],
        x_math=True, y_math=True,
    )
    t_d = np.linspace(0.0, 8.0, 96)
    # Realistic skewed Cepheid radius wave oscillating between 43.5 and 50.4 R_sun (t_1 = 0.8 d -> R_1 = 43.5, t_2 = 3.6 d -> R_2 = 50.4)
    ph = 2.0 * math.pi * (t_d - 0.8) / 8.0
    R_t = 46.95 - 3.45 * np.cos(ph - 0.25 * np.sin(ph))
    # Find exact min & max points matching R_1 = 43.5 and R_2 = 50.4
    i_min, i_max = int(np.argmin(R_t)), int(np.argmax(R_t))
    t1, t2 = float(t_d[i_min]), float(t_d[i_max])
    p1.curve(t_d, R_t, color="blue", width=2.6)
    p1.hline(43.5, color="muted", dash="4,4", width=1.2)
    p1.hline(50.4, color="muted", dash="4,4", width=1.2)
    p1.marker(t1, 43.5, label="t_1: R_1 = 43.5 R_\\odot (m_V=7.42)", color="teal", r=4.8, offset=(12, 16), math_label=True, label_size=10.4)
    p1.marker(t2, 50.4, label="t_2: R_2 = 50.4 R_\\odot (m_V=7.10)", color="crimson", r=4.8, offset=(12, -10), math_label=True, label_size=10.4)
    c.vector(p1.pt(7.2, 43.5), p1.pt(7.2, 50.4), color="crimson", width=2.0, double_arrow=True)
    c.label(p1.tx(6.95), p1.ty(48.3), "\\Delta R = 6.90 R_\\odot", color="crimson", size=11.0, math=True, anchor="end")

    info_card(c, 590.0, 56.0, 336.0, "Baade–Wesselink Distance", [
        ("Constant T_{eff} = 5800 K ratio:", "R_2 / R_1 = 10^{0.2(7.42 - 7.10)} = 1.1588"),
        ("Solved photospheric radii:", "R_1 = 43.5 R_\\odot,   R_2 = 50.4 R_\\odot"),
        ("Mean luminosity (R=46.9 R_\\odot):", "L = 1925 L_\\odot  (M_{bol} = -3.47)"),
        ("Absolute visual magnitude:", "M_V = -3.39 mag"),
        ("Geometric Cepheid distance:", "d = 1453 pc  (\\theta_1 = 0.278 mas)"),
    ], row_h=60.0, eq_size=11.8)
    return c


# ===========================================================================
# DAY 75 — potd_2027_01_01 — Microquasar SS 433 Twin Jets (T2, B, desc + sol)
# ===========================================================================

def potd_d75_desc() -> GGBCanvas:
    c = GGBCanvas(width=880, height=440, theme="ggb_match", title="POTD Day 75 — Microquasar SS 433 Collinear Relativistic Twin Jets")
    cx, cy = 295.0, 224.0
    th = math.radians(62.2)  # exact solved viewing angle 62.2 deg (shown cleanly as generic acute angle theta!)
    L = 155.0
    # Line of sight horizontal to the right toward Earth
    c.vector((cx - 190.0, cy), (555.0, cy), color="teal", width=1.8, dash="6,4", label="Line of sight to Earth", label_pos=0.92, label_offset=(-12, 22), math_label=False, label_size=11.8)

    # Approaching jet (+u) and receding counter-jet (-u)
    u = np.array([math.cos(th), -math.sin(th)])
    p_app = (cx + L * u[0], cy + L * u[1])
    p_rec = (cx - L * u[0], cy - L * u[1])
    c.vector((cx, cy), p_app, color="blue", width=2.8, label="Approaching jet (\\lambda_1=597.2 nm)", label_pos=0.88, label_offset=(12, -10), label_size=11.6)
    c.vector((cx, cy), p_rec, color="crimson", width=2.8, label="Receding jet (\\lambda_2=762.4 nm)", label_pos=0.88, label_offset=(-18, 22), label_size=11.6)
    c.angle_arc((cx, cy), (cx + 120.0, cy), p_app, r=52.0, label="\\theta", color="blue", fill_opacity=0.20)
    c.body(cx, cy, 13.0, kind="bh", label="SS 433", label_offset=(-32, -16))

    info_card(c, 588.0, 86.0, 266.0, "Twin-Jet Spectroscopy", [
        ("Rest H\\alpha wavelength:", "\\lambda_0 = 656.28 nm"),
        ("Blueshifted moving line:", "\\lambda_1 = 597.2 nm"),
        ("Redshifted moving line:", "\\lambda_2 = 762.4 nm"),
        ("Jet precession cycle:", "P_{prec} = 162 days"),
    ], row_h=54.0, eq_size=12.4)
    return c


def potd_d75_sol() -> GGBCanvas:
    c = GGBCanvas(width=960, height=470, theme="ggb_match", title="POTD Day 75 Solution — SS 433 Twin-Jet Doppler Curves & Transverse Shift")

    p1 = Plot2D(
        c, rect=(74, 56, 488, 345),
        xlim=(0.0, 95.0), ylim=(-0.26, 0.36),
        xlabel="Jet Viewing Angle to Line of Sight  \\theta  (deg)",
        ylabel="Observed H\\alpha Redshift  z_1, z_2",
        title="Twin-Jet Doppler Curves (\\beta = 0.2608, \\gamma = 1.03584)",
        xticks=[0, 15, 30, 45, 60, 75, 90], yticks=[-0.2, -0.1, 0.0, 0.1, 0.2, 0.3],
        x_math=True, y_math=True,
    )
    beta = 0.2608
    gam = 1.0 / math.sqrt(1.0 - beta ** 2)  # 1.03584
    ths = np.linspace(0.0, 90.0, 96)
    z1 = gam * (1.0 - beta * np.cos(np.radians(ths))) - 1.0
    z2 = gam * (1.0 + beta * np.cos(np.radians(ths))) - 1.0

    p1.hline(0.0, color="muted", dash="3,4", width=1.1)
    p1.hline(gam - 1.0, color="purple", dash="5,4", width=1.6, label="Mean (z_1+z_2)/2 = \\gamma - 1 = +0.0358", label_x_frac=0.03, anchor="start", dy=-8, math_label=True)
    p1.curve(ths, z2, color="crimson", width=2.5)
    p1.curve(ths, z1, color="blue", width=2.5)
    p1.vline(62.2, color="teal", dash="4,4", width=1.3)
    p1.marker(62.2, -0.0900, label="z_1 = -0.0900", color="blue", r=4.8, offset=(-12, 16), math_label=True, label_size=10.6)
    p1.marker(62.2, +0.1617, label="z_2 = +0.1617", color="crimson", r=4.8, offset=(-12, -16), math_label=True, label_size=10.6)
    p1.marker(90.0, gam - 1.0, label="90° crossing", color="purple", r=4.4, offset=(-12, 26), label_size=10.4)

    info_card(c, 594.0, 56.0, 332.0, "Exact Relativistic Solution", [
        ("Lorentz time dilation:", "\\gamma = 1 + (z_1+z_2)/2 = 1.03584"),
        ("Intrinsic jet speed:", "\\beta = \\sqrt{1 - \\gamma^{-2}} = 0.2608 c"),
        ("Viewing angle (this night):", "\\theta = 62.2°  (\\beta cos\\theta = 0.1259)"),
        ("Transverse crossing (90°):", "z_{trans} = +0.03584  (679.8 nm)"),
        ("Relativistic kinetic power:", "L_{kin} = 5.30\\times 10^5 L_\\odot (+5.41% > Newt.)"),
    ], row_h=58.0, eq_size=11.8)
    return c


# ===========================================================================
# DAY 76 — potd_2027_01_02 — WD Gravitational Redshift & Mestel (T8, C, _sol)
# ===========================================================================

def potd_d76_sol() -> GGBCanvas:
    c = GGBCanvas(width=960, height=470, theme="ggb_match", title="POTD Day 76 Solution — White Dwarf Gravitational Redshift & Mestel Cooling")

    # Panel A: Exact Schwarzschild gravitational redshift v_g = c * [(1 - 2GM/(Rc^2))^(-1/2) - 1] vs mass M (at R = 0.00840 R_sun)
    p1 = Plot2D(
        c, rect=(74, 56, 384, 345),
        xlim=(0.2, 1.4), ylim=(0.0, 120.0),
        xlabel="White Dwarf Mass  M  (M_\\odot,  R = 0.00840 R_\\odot)",
        ylabel="Gravitational Redshift  c z_g  (km/s)",
        title="Exact Schwarzschild Redshift (M = 1.055 M_\\odot)",
        xticks=[0.2, 0.5, 0.8, 1.1, 1.4], yticks=[0, 30, 60, 90, 120],
        x_math=True, y_math=True,
    )
    ms = np.linspace(0.2, 1.38, 80)
    # 2GM/(Rc^2) = 2 * 2.953e3 m * M / (0.00840 * 6.957e8 m) = 5.053e-4 * M (wait: R_S(1 Msun) = 2953 m -> 2953 / 5.844e6 = 5.053e-4!)
    x_gr = (2953.25 / (0.00840 * 6.957e8)) * ms
    vg_ex = 2.99792e5 * ((1.0 - x_gr) ** (-0.5) - 1.0)
    p1.curve(ms, vg_ex, color="blue", width=2.6)
    p1.marker(1.055, 79.9, label="1.055 M_\\odot (79.9 km/s)", color="crimson", r=4.8, offset=(-14, -18), math_label=True, label_size=10.6)
    c.label(p1.tx(0.65), p1.ty(94.0), "log g = 8.613  |  \\rho = 2.51\\times 10^9 kg/m^3", color="ink", size=10.4, math=True, anchor="middle")
    c.label(p1.tx(0.65), p1.ty(80.0), "v_{esc} = 6920 km/s  (GR diff 0.040%)", color="teal", size=10.4, math=True, anchor="middle")

    # Panel B: Exact Mestel radiative cooling law L(t) ~ t^(-7/5) vs constant-L naive estimate!
    p2 = Plot2D(
        c, rect=(548, 56, 376, 345),
        xlim=(10.0, 2000.0), ylim=(2e-4, 1.0),
        xlog=True, ylog=True,
        xlabel="White Dwarf Cooling Age  t  (Myr)",
        ylabel="Bolometric Luminosity  L(t) / L_\\odot",
        title="Mestel Cooling Law: L(t) \\propto t^{-7/5}",
        xticks=[10, 30, 100, 300, 1000], yticks=[1e-3, 1e-2, 1e-1, 1.0],
        x_math=True, y_math=True,
    )
    ts = np.logspace(1.0, 3.3, 80)
    L_m = 0.0102 * ((ts / 109.5) ** (-1.40))
    p2.curve(ts, L_m, color="crimson", width=2.6)
    p2.vline(109.5, color="teal", dash="4,4", width=1.4)
    p2.vline(274.0, color="muted", dash="3,4", width=1.2)
    p2.marker(109.5, 0.0102, label="Mestel age: 110 Myr", color="crimson", r=4.8, offset=(12, -16), label_size=10.8)
    c.label(p2.tx(298.0), p2.ty(4.2e-4), "Naive U_{th}/L = 274 Myr", color="muted", size=9.8, math=True, anchor="start")
    c.label(p2.tx(42.0), p2.ty(0.32), "t_{cool} = (2/5) U_{th} / L", color="blue", size=11.0, math=True, anchor="middle")
    return c


# ===========================================================================
# DAY 77 — potd_2027_01_03 — Seyfert 1 Reverberation Mapping (T11, B)
# ===========================================================================

def potd_d77_desc() -> GGBCanvas:
    c = GGBCanvas(width=900, height=450, theme="ggb_match", title="POTD Day 77 — Seyfert 1 AGN Broad-Line Region Light-Echo Geometry")
    cx, cy = 275.0, 228.0
    R_blr = 128.0

    # Broad-line region cloud ring around central accretion disk & SMBH
    c.circle(cx, cy, R_blr, stroke="blue", fill="sky", width=1.8, dash="5,4", fill_opacity=0.10, layer="fills")
    c.ellipse(cx, cy, 42.0, 14.0, stroke="amber", fill="gold_fill", width=1.9, fill_opacity=0.55, layer="fills")
    c.body(cx, cy, 12.0, kind="bh", label=None)
    c.label(cx, cy + 28.0, "SMBH + Disk", color="black", size=11.4, bold=True, anchor="middle")

    # Scatter discrete BLR gas clouds around the ring
    for ang_d in (18, 62, 115, 165, 210, 260, 305, 345):
        a = math.radians(ang_d)
        c.circle(cx + R_blr * math.cos(a), cy - R_blr * math.sin(a), 7.5, stroke="teal", fill="teal", width=1.4, fill_opacity=0.30, layer="main")

    # Direct continuum flash straight right -> Earth vs reprocessed H-beta light echo via top BLR cloud!
    c.vector((cx + 22.0, cy), (545.0, cy), color="amber", width=2.4, label="Direct continuum flare", label_pos=0.72, label_offset=(0, 18), math_label=False, label_size=11.6)
    p_cld = (cx, cy - R_blr)
    c.vector((cx, cy - 16.0), p_cld, color="purple", width=2.0, dash="4,3", label="R_{BLR}", label_pos=0.52, label_offset=(-14, 0))
    c.vector(p_cld, (545.0, p_cld[1]), color="crimson", width=2.3, label="Delayed H\\beta echo (\\Delta t_{obs}=24.5 d)", label_pos=0.66, label_offset=(0, -14), label_size=11.6)
    c.label(cx, cy + R_blr + 26.0, "Virialized BLR clouds (\\Delta v_{FWHM})", color="blue", size=11.8, math=True, anchor="middle")

    info_card(c, 594.0, 82.0, 280.0, "Seyfert 1 Monitoring (z=0.045)", [
        ("Redshift & distance:", "z = 0.0450,  D_L = 198 Mpc"),
        ("Observed H\\beta time lag:", "\\Delta t_{obs} = 24.5 days"),
        ("Observed H\\beta FWHM:", "\\Delta\\lambda_{obs} = 7.45 nm"),
        ("Rest H\\beta wavelength:", "\\lambda_0 = 486.13 nm"),
    ], row_h=54.0, eq_size=12.4)
    return c


def potd_d77_sol() -> GGBCanvas:
    c = GGBCanvas(width=960, height=470, theme="ggb_match", title="POTD Day 77 Solution — Continuum vs. Lagged Hβ Reverberation Light Curves")

    # Panel A: Exact synthetic flare light curves: continuum peaking at t = 20 d, H-beta echoing at t = 20 + 24.5 = 44.5 d!
    p1 = Plot2D(
        c, rect=(74, 56, 484, 345),
        xlim=(0.0, 90.0), ylim=(0.8, 2.35),
        xlabel="Observer-Frame Time  t_{obs}  (days)",
        ylabel="Normalized Flux  (offset for clarity)",
        title="Reverberation Echo: \\Delta t_{obs} = 24.5 d  (\\Delta t_{rest} = 23.4 d)",
        xticks=[0, 20, 40, 60, 80], yticks=[1.0, 1.5, 2.0],
        x_math=True, y_math=True,
    )
    ts = np.linspace(0.0, 90.0, 120)
    f_cont = 1.0 + 1.05 * np.exp(-0.5 * ((ts - 22.0) / 7.5) ** 2) + 0.35 * np.exp(-0.5 * ((ts - 54.0) / 9.0) ** 2)
    f_hb = 1.0 + 0.85 * np.exp(-0.5 * ((ts - 46.5) / 9.5) ** 2) + 0.25 * np.exp(-0.5 * ((ts - 78.5) / 10.5) ** 2)
    p1.curve(ts, f_cont, color="blue", width=2.5)
    p1.curve(ts, f_hb, color="crimson", width=2.5)
    p1.vline(22.0, color="blue", dash="4,4", width=1.2)
    p1.vline(46.5, color="crimson", dash="4,4", width=1.2)
    c.vector(p1.pt(22.0, 2.12), p1.pt(46.5, 2.12), color="teal", width=2.1, double_arrow=True)
    c.label(p1.tx(34.25), p1.ty(2.21), "\\Delta t_{obs} = 24.5 d", color="teal", size=11.4, math=True, anchor="middle")
    c.legend(358, 72, [("Continuum flare", "blue", None), ("Broad H\\beta echo", "crimson", None)], width=184, font_size=10.8)

    info_card(c, 592.0, 56.0, 334.0, "Virial SMBH Mass & BLR Scale", [
        ("Rest lag (1+z = 1.045):", "\\Delta t_{rest} = 23.4 d  \\implies  R_{BLR} = 4060 AU"),
        ("Observed H\\beta centroid & width:", "508.01 nm,   \\Delta v_{FWHM} = 4397 km/s"),
        ("Virial black hole mass:", "M_{BH} = 6.63\\times 10^7 M_\\odot  (R_S = 1.31 AU)"),
        ("BLR scale in R_S units:", "R_{BLR} / R_S = 3100  (0.0197 pc)"),
        ("Eddington ratio & orbit:", "L / L_{Edd} = 0.180  |  P_{orb} = 31.8 yr"),
    ], row_h=60.0, eq_size=11.8)
    return c


# ===========================================================================
# MASTER WAVE F2B REGISTRY — EXACTLY 60 DETERMINISTIC SVGs (18 desc + 42 sol)
# Covers 100% of remaining POTDs: Days 36 through 77!
# ===========================================================================

GENERATORS: list[tuple[str, object]] = [
    # Day 36 (C, desc + sol)
    ("potd_2026_11_23_desc.svg", potd_d36_desc),
    ("potd_2026_11_23_sol.svg", potd_d36_sol),
    # Day 37 (C, sol)
    ("potd_2026_11_24_sol.svg", potd_d37_sol),
    # Day 38 (B, desc + sol)
    ("potd_2026_11_25_desc.svg", potd_d38_desc),
    ("potd_2026_11_25_sol.svg", potd_d38_sol),
    # Day 39 (C, sol)
    ("potd_2026_11_26_sol.svg", potd_d39_sol),
    # Day 40 (B, desc + sol)
    ("potd_2026_11_27_desc.svg", potd_d40_desc),
    ("potd_2026_11_27_sol.svg", potd_d40_sol),
    # Day 41 (C, desc + sol)
    ("potd_2026_11_28_desc.svg", potd_d41_desc),
    ("potd_2026_11_28_sol.svg", potd_d41_sol),
    # Day 42 (C, sol)
    ("potd_2026_11_29_sol.svg", potd_d42_sol),
    # Day 43 (C, sol)
    ("potd_2026_11_30_sol.svg", potd_d43_sol),
    # Day 44 (C, sol)
    ("potd_2026_12_01_sol.svg", potd_d44_sol),
    # Day 45 (B, desc + sol)
    ("potd_2026_12_02_desc.svg", potd_d45_desc),
    ("potd_2026_12_02_sol.svg", potd_d45_sol),
    # Day 46 (C, sol)
    ("potd_2026_12_03_sol.svg", potd_d46_sol),
    # Day 47 (B, desc + sol)
    ("potd_2026_12_04_desc.svg", potd_d47_desc),
    ("potd_2026_12_04_sol.svg", potd_d47_sol),
    # Day 48 (C, sol)
    ("potd_2026_12_05_sol.svg", potd_d48_sol),
    # Day 49 (C, sol)
    ("potd_2026_12_06_sol.svg", potd_d49_sol),
    # Day 50 (C, desc + sol)
    ("potd_2026_12_07_desc.svg", potd_d50_desc),
    ("potd_2026_12_07_sol.svg", potd_d50_sol),
    # Day 51 (C, sol)
    ("potd_2026_12_08_sol.svg", potd_d51_sol),
    # Day 52 (C, sol)
    ("potd_2026_12_09_sol.svg", potd_d52_sol),
    # Day 53 (C, desc + sol)
    ("potd_2026_12_10_desc.svg", potd_d53_desc),
    ("potd_2026_12_10_sol.svg", potd_d53_sol),
    # Day 54 (C, sol)
    ("potd_2026_12_11_sol.svg", potd_d54_sol),
    # Day 55 (B, desc + sol)
    ("potd_2026_12_12_desc.svg", potd_d55_desc),
    ("potd_2026_12_12_sol.svg", potd_d55_sol),
    # Day 56 (B, sol)
    ("potd_2026_12_13_sol.svg", potd_d56_sol),
    # Day 57 (C, desc + sol)
    ("potd_2026_12_14_desc.svg", potd_d57_desc),
    ("potd_2026_12_14_sol.svg", potd_d57_sol),
    # Day 58 (C, sol)
    ("potd_2026_12_15_sol.svg", potd_d58_sol),
    # Day 59 (C, sol)
    ("potd_2026_12_16_sol.svg", potd_d59_sol),
    # Day 60 (C, sol)
    ("potd_2026_12_17_sol.svg", potd_d60_sol),
    # Day 61 (C, sol)
    ("potd_2026_12_18_sol.svg", potd_d61_sol),
    # Day 62 (B, desc + sol)
    ("potd_2026_12_19_desc.svg", potd_d62_desc),
    ("potd_2026_12_19_sol.svg", potd_d62_sol),
    # Day 63 (C, sol)
    ("potd_2026_12_20_sol.svg", potd_d63_sol),
    # Day 64 (C, sol)
    ("potd_2026_12_21_sol.svg", potd_d64_sol),
    # Day 65 (B, desc + sol)
    ("potd_2026_12_22_desc.svg", potd_d65_desc),
    ("potd_2026_12_22_sol.svg", potd_d65_sol),
    # Day 66 (C, sol)
    ("potd_2026_12_23_sol.svg", potd_d66_sol),
    # Day 67 (B, desc + sol)
    ("potd_2026_12_24_desc.svg", potd_d67_desc),
    ("potd_2026_12_24_sol.svg", potd_d67_sol),
    # Day 68 (C, sol)
    ("potd_2026_12_25_sol.svg", potd_d68_sol),
    # Day 69 (C, sol)
    ("potd_2026_12_26_sol.svg", potd_d69_sol),
    # Day 70 (C, sol)
    ("potd_2026_12_27_sol.svg", potd_d70_sol),
    # Day 71 (B, desc + sol)
    ("potd_2026_12_28_desc.svg", potd_d71_desc),
    ("potd_2026_12_28_sol.svg", potd_d71_sol),
    # Day 72 (B, desc + sol)
    ("potd_2026_12_29_desc.svg", potd_d72_desc),
    ("potd_2026_12_29_sol.svg", potd_d72_sol),
    # Day 73 (C, desc + sol)
    ("potd_2026_12_30_desc.svg", potd_d73_desc),
    ("potd_2026_12_30_sol.svg", potd_d73_sol),
    # Day 74 (C, sol)
    ("potd_2026_12_31_sol.svg", potd_d74_sol),
    # Day 75 (B, desc + sol)
    ("potd_2027_01_01_desc.svg", potd_d75_desc),
    ("potd_2027_01_01_sol.svg", potd_d75_sol),
    # Day 76 (C, sol)
    ("potd_2027_01_02_sol.svg", potd_d76_sol),
    # Day 77 (B, desc + sol)
    ("potd_2027_01_03_desc.svg", potd_d77_desc),
    ("potd_2027_01_03_sol.svg", potd_d77_sol),
]


def main() -> int:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    sizes = []
    for fname, fn in GENERATORS:
        canvas = fn()
        out = OUT_DIR / fname
        canvas.save(out)
        kb = out.stat().st_size / 1024.0
        sizes.append((fname, kb))
    n_desc = sum(1 for f, _ in sizes if f.endswith("_desc.svg"))
    n_sol = sum(1 for f, _ in sizes if f.endswith("_sol.svg"))
    print(f"Generated {len(sizes)} Wave F2B SVGs ({n_desc} _desc + {n_sol} _sol) in {OUT_DIR}:")
    for fname, kb in sizes:
        print(f"  {fname:30s} {kb:6.1f} KB")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
