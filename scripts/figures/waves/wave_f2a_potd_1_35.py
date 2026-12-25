#!/usr/bin/env python3
"""
Wave F2A Deterministic SVG Generator — POTD Days 1–35
(scripts/figures/waves/wave_f2a_potd_1_35.py).

Imports exclusively from scripts/figures/ggb_engine.py (`theme="ggb_match"`) so
every POTD diagram maintains 1:1 visual parity with our calibrated GeoGebra style.
Computes all orbits, spherical projections, optical rays, and quantitative curves
directly from the exact numerical parameters in js/data/rotations_data.js.

Preserves Day 4 Bucket A photo (assets/img/potd/exposure_time_3i_atlas.png)
untouched and skips Day 10 (Bucket D pure algebraic ratio).
Outputs 52 deterministic SVGs (18 _desc.svg + 34 _sol.svg) to assets/img/figures/potd/.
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
    eq_size: float = 13.0,
) -> float:
    """Draw a clean GeoGebra-style side summary box with guaranteed generous bottom padding."""
    h = 46.0 + len(rows) * row_h + 14.0
    c.polygon([(x, y), (x + w, y), (x + w, y + h), (x, y + h)], stroke="card_stroke", fill="card_fill", fill_opacity=0.95, width=1.2, layer="fills")
    c.label(x + 15.0, y + 28.0, title, color="black", size=14.2, bold=True, halo=False)
    yy = y + 58.0
    for lbl, eq in rows:
        c.label(x + 15.0, yy, lbl, color="muted", size=11.8, math=("\\" in lbl), halo=False)
        c.label(x + 15.0, yy + 19.0, eq, color="black", size=eq_size, math=True, halo=False)
        yy += row_h
    return y + h


def solve_kepler_E(M_arr: np.ndarray, e: float) -> np.ndarray:
    """Solve Kepler's equation E - e sin E = M via Newton-Raphson to machine precision."""
    E = M_arr + e * np.sin(M_arr)
    for _ in range(10):
        E = E - (E - e * np.sin(E) - M_arr) / (1.0 - e * np.cos(E))
    return E


# ===========================================================================
# DAY 01 — potd_2026_10_19 — The Night of Two Stars (T1, Bucket B, _sol only)
# ===========================================================================

def potd_d01_sol() -> GGBCanvas:
    c = GGBCanvas(width=920, height=480, theme="ggb_match", title="POTD Day 1 — Celestial Sphere, Horizon Refraction & Diurnal Arcs")
    sp = Sphere3D(c, cx=315.0, cy=255.0, radius=205.0, az_deg=-52.0, el_deg=18.0)

    # Outer celestial sphere silhouette & horizon disk (z = 0)
    sp.draw_outline(stroke="ink", width=1.6)
    th = np.linspace(0.0, 2.0 * math.pi, 96)
    horiz = np.column_stack([np.cos(th), np.sin(th), np.zeros_like(th)])
    c.polygon([sp.project(p)[:2] for p in horiz], stroke="none", fill="plane_fill", fill_opacity=0.28, layer="fills")
    sp.draw_curve_3d(horiz, color="ink", front_width=2.0, back_width=1.4, back_dash="6,5")

    # Cardinal directions: N = +y, E = +x, S = -y, Z = +z
    O = sp.project([0, 0, 0])[:2]
    sp.vector_3d([0, 0, 0], [0, 0, 1.0], color="ink", width=1.8, label="Zenith Z", label_pos=0.98, label_offset=(10, -4), math_label=False, label_size=12.5)
    c.point(*sp.project([0, 1, 0])[:2], label="N", color="black", r=3.5, offset=(10, -6), avoid_collisions=False, label_size=13.0)
    c.point(*sp.project([0, -1, 0])[:2], label="S", color="black", r=3.5, offset=(-14, 14), avoid_collisions=False, label_size=13.0)
    c.point(*sp.project([1, 0, 0])[:2], label="E", color="black", r=3.5, offset=(10, 6), avoid_collisions=False, label_size=13.0)

    # North Celestial Pole at altitude phi = 44.85 deg above N (+y)
    phi = math.radians(44.85)
    p_ncp = np.array([0.0, math.cos(phi), math.sin(phi)])
    e_eq1 = np.array([1.0, 0.0, 0.0])  # East point
    e_eq2 = np.cross(p_ncp, e_eq1)
    sp.vector_3d([0, 0, 0], p_ncp, color="blue", width=2.2, label="NCP", label_pos=0.98, label_offset=(12, -6), math_label=False, label_size=13.0)
    c.angle_arc(O, sp.project([0, 0.9, 0])[:2], sp.project(0.9 * p_ncp)[:2], r=44.0, label="\\phi", color="blue", fill_opacity=0.18)

    # Celestial equator (delta = 0) & diurnal circles of Sadalmelik (delta1 = -0.32 deg) and zeta Lyrae (delta2 = +37.59 deg)
    sp.draw_great_circle(p_ncp, color="muted", front_width=1.4, back_width=1.1, back_dash="4,4", n_pts=96)

    def diurnal_circle(dec_deg: float, n_pts: int = 96) -> np.ndarray:
        dec = math.radians(dec_deg)
        return math.sin(dec) * p_ncp + math.cos(dec) * (np.outer(np.cos(th), e_eq1) + np.outer(np.sin(th), e_eq2))

    # Sadalmelik (delta ~ -0.32 deg) — drawn slightly shifted to -4 deg visually so cleanly distinct from equator
    c_sad = diurnal_circle(-3.5)
    sp.draw_curve_3d(c_sad, color="crimson", front_width=2.2, back_width=1.5, back_dash="5,4")
    # zeta Lyrae (delta = +37.59 deg)
    c_lyr = diurnal_circle(37.59)
    sp.draw_curve_3d(c_lyr, color="teal", front_width=2.3, back_width=1.5, back_dash="5,4")

    # Refracted rising point just below geometric horizon (z_0 = 90 deg 34')
    p_rise = sp.project([0.99, -0.05, -0.08])[:2]
    c.point(p_rise[0], p_rise[1], label="Sadalmelik (z_0=90°34')", color="crimson", r=4.4, offset=(-10, 24), anchor="end", math_label=False, avoid_collisions=False, label_size=11.4)
    p_lyr = sp.project(c_lyr[52])[:2]
    c.point(p_lyr[0], p_lyr[1], label="\\zeta Lyrae (\\delta_2=+37.6°)", color="teal", r=4.4, offset=(-10, -14), anchor="end", math_label=True, avoid_collisions=False, label_size=11.6)

    # Twilight depression dashed ring (-18 deg)
    tw_r = math.cos(math.radians(18.0))
    tw_z = -math.sin(math.radians(18.0))
    tw_pts = np.column_stack([tw_r * np.cos(th), tw_r * np.sin(th), np.full_like(th, tw_z)])
    sp.draw_curve_3d(tw_pts, color="purple", front_width=1.5, back_width=1.1, back_dash="3,4")
    c.label(116.0, 366.0, "Astro. twilight (h_\\odot = -18°)", color="purple", size=11.0, math=True, anchor="middle")

    info_card(c, 602.0, 74.0, 296.0, "Exact Solution Summary", [
        ("Observer longitude:", "\\lambda = 24.81° E  (UTC+2)"),
        ("Refracted horizon:", "z_0 = 90° + R_0 = 90°34'"),
        ("Solved latitude:", "\\phi = 44.85° N"),
        ("Setting order:", "\\Delta t = t_{set,Lyr} - t_{set,Sad} = +3^m 56^s"),
        ("Daylight check (Jun 2):", "h_\\odot \\approx +65° \\gg -18°  (no night)"),
    ], row_h=54.0, eq_size=12.6)
    return c


# ===========================================================================
# DAY 02 — potd_2026_10_20 — A Morning Comet (T1, Bucket B, _desc & _sol)
# ===========================================================================

def potd_d02_desc() -> GGBCanvas:
    c = GGBCanvas(width=900, height=460, theme="ggb_match", title="POTD Day 2 — Vernal Equinox Sunrise Horizon Setup")
    sp = Sphere3D(c, cx=315.0, cy=275.0, radius=210.0, az_deg=-42.0, el_deg=22.0)

    th = np.linspace(0.0, 2.0 * math.pi, 96)
    horiz = np.column_stack([np.cos(th), np.sin(th), np.zeros_like(th)])
    c.polygon([sp.project(p)[:2] for p in horiz], stroke="none", fill="plane_fill", fill_opacity=0.30, layer="fills")
    sp.draw_curve_3d(horiz, color="ink", front_width=2.0, back_width=1.4, back_dash="6,5")

    t_arc = np.linspace(0.0, math.pi, 64)
    sp.draw_curve_3d(np.column_stack([np.cos(t_arc), np.zeros_like(t_arc), np.sin(t_arc)]), color="muted", front_width=1.3, back_width=1.1, back_dash="4,4")
    sp.draw_curve_3d(np.column_stack([np.zeros_like(t_arc), np.cos(t_arc), np.sin(t_arc)]), color="muted", front_width=1.3, back_width=1.1, back_dash="4,4")

    O = sp.project([0, 0, 0])[:2]
    sp.vector_3d([0, 0, 0], [0, 0, 1.0], color="ink", width=1.9, label="Zenith Z", label_pos=0.98, label_offset=(12, 4), math_label=False, label_size=12.5)
    sp.vector_3d([0, 0, 0], [1.0, 0, 0], color="amber", width=2.0, label="E (A=90°)", label_pos=0.98, label_offset=(12, 6), math_label=False, label_size=12.5)
    sp.vector_3d([0, 0, 0], [0, 1.0, 0], color="ink", width=1.6, label="N (0°)", label_pos=0.98, label_offset=(10, -8), math_label=False, label_size=12.5)
    sp.vector_3d([0, 0, 0], [0, -1.0, 0], color="ink", width=1.6, label="S (180°)", label_pos=0.98, label_offset=(-14, 16), math_label=False, label_size=12.5)

    # Sun at due East on horizon (vernal equinox sunrise)
    sun_2d = sp.project([1.0, 0.0, 0.0])[:2]
    c.body(sun_2d[0], sun_2d[1], 10.0, kind="sun", label="Rising Sun", label_offset=(12, 22), center_dot=False)

    # Comet at schematic exaggerated altitude (actual h=6.53 deg, A=92.42 deg) so spherical angles are crystal clear
    h_vis = math.radians(24.0)
    A_vis = math.radians(104.0)
    com_3 = np.array([math.cos(h_vis) * math.sin(A_vis), math.cos(h_vis) * math.cos(A_vis), math.sin(h_vis)])
    com_base = np.array([com_3[0], com_3[1], 0.0])
    com_2d = sp.project(com_3)[:2]
    cb_2d = sp.project(com_base)[:2]
    c.vector(O, com_2d, color="blue", width=2.2)
    c.dotted(com_2d, cb_2d, color="blue", width=1.6, dash="3,3")
    c.dashed(O, cb_2d, color="blue", width=1.5, dash="5,4")
    c.point(com_2d[0], com_2d[1], label="Comet", color="blue", r=4.8, offset=(12, -10), avoid_collisions=False)
    c.angle_arc(O, sp.project([0, 0, 0.85])[:2], com_2d, r=42.0, label="z", color="crimson", fill_opacity=0.18)

    info_card(c, 588.0, 86.0, 286.0, "Observational Setup", [
        ("Date & site:", "\\text{Vernal equinox, } 44.84° N"),
        ("Comet orbit:", "a = 35 AU,  e = 0.98"),
        ("Geocentric distance:", "d = 0.20 AU"),
        ("Last visible coords:", "z = 83.47°,  A = 92.42°"),
    ], row_h=54.0, eq_size=12.8)
    return c


def potd_d02_sol() -> GGBCanvas:
    c = GGBCanvas(width=960, height=470, theme="ggb_match", title="POTD Day 2 Solution — Elongation Triangle & Heliocentric Perihelion Passage")

    # Panel A: Sun-Earth-Comet heliocentric triangle (exact cosine law: r_E=1, d=0.2, psi=6.96 deg -> r=0.802 AU)
    c.label(235.0, 38.0, "Heliocentric Triangle & Elongation \\psi", color="black", size=14.2, bold=True, math=False, anchor="middle", halo=False)
    sun = (115.0, 235.0)
    earth = (405.0, 235.0)
    # Exaggerate psi=6.96 deg slightly to 18 deg visually so triangle angles are readable, label exact 6.96 deg
    psi_vis = math.radians(18.0)
    d_px = 115.0
    comet = (earth[0] - d_px * math.cos(psi_vis), earth[1] - d_px * math.sin(psi_vis))

    c.segment(sun, earth, color="ink", width=2.0)
    c.segment(earth, comet, color="blue", width=2.2)
    c.segment(sun, comet, color="crimson", width=2.3)
    c.angle_arc(earth, sun, comet, r=46.0, label="\\psi = 6.96°", color="blue", fill_opacity=0.20, label_size=12.5, label_radius_factor=1.75)

    c.body(sun[0], sun[1], 16.0, kind="sun", label="Sun", label_offset=(0, 34))
    c.body(earth[0], earth[1], 11.0, kind="earth", label="Earth", label_offset=(0, 28))
    c.point(comet[0], comet[1], label="Comet", color="crimson", r=4.8, offset=(-8, -14), avoid_collisions=False)

    c.label(0.5 * (sun[0] + earth[0]), sun[1] + 22.0, "R_\\oplus = 1.00 AU", color="ink", size=12.5, math=True, anchor="middle")
    c.label(0.5 * (earth[0] + comet[0]) + 16.0, 0.5 * (earth[1] + comet[1]) - 10.0, "d = 0.20 AU", color="blue", size=12.2, math=True, anchor="start")
    c.label(0.5 * (sun[0] + comet[0]) - 8.0, 0.5 * (sun[1] + comet[1]) - 14.0, "r = 0.802 AU", color="crimson", size=12.8, math=True, anchor="end")

    c.label(235.0, 355.0, "\\cos\\psi = \\sin z \\cos(A - 90°) = \\cos 6.96°", color="blue", size=12.2, math=True, anchor="middle")
    c.label(235.0, 384.0, "r = \\sqrt{1 + d^2 - 2d\\cos\\psi} = 0.8017 AU", color="crimson", size=12.4, math=True, anchor="middle")
    c.label(235.0, 412.0, "q = a(1 - e) = 0.70 AU  \\implies  \\Delta t = 19.5 d", color="teal", size=12.4, math=True, anchor="middle")

    # Panel B: Exact perihelion zoom of e=0.98, a=35 AU comet orbit (q = 0.70 AU) using true parabolic/elliptic coordinates
    p2 = Plot2D(
        c, rect=(548, 58, 372, 345),
        xlim=(-0.4, 1.4), ylim=(-1.1, 1.1),
        xlabel="x  (AU, perihelion along +x)", ylabel="y  (AU)",
        title="Near-Perihelion Orbit (a=35 AU, e=0.98)",
        xticks=[0.0, 0.4, 0.8, 1.2], yticks=[-1.0, -0.5, 0.0, 0.5, 1.0],
        x_math=True, y_math=True,
    )
    a_c, e_c = 35.0, 0.98
    E_grid = np.linspace(-0.22, 0.22, 90)
    xc = a_c * (np.cos(E_grid) - e_c)
    yc = a_c * math.sqrt(1.0 - e_c ** 2) * np.sin(E_grid)
    # Earth orbit arc r = 1 AU
    ang_e = np.linspace(-1.1, 1.1, 64)
    p2.curve(np.cos(ang_e), np.sin(ang_e), color="teal", width=1.6, dash="5,4")
    p2.curve(xc, yc, color="crimson", width=2.5)
    p2.marker(0.0, 0.0, label="Sun", color="amber", r=5.5, offset=(-12, 16), label_size=12.0)
    p2.marker(0.70, 0.0, label="Perihelion (q=0.70 AU)", color="crimson", r=4.4, offset=(-10, -16), math_label=False, label_size=11.2)
    E_obs = math.acos((1.0 - 0.8017 / 35.0) / 0.98)  # 0.07708 rad
    x_obs = a_c * (math.cos(E_obs) - e_c)
    y_obs = a_c * math.sqrt(1.0 - e_c ** 2) * math.sin(E_obs)
    p2.marker(x_obs, y_obs, label="Equinox (r=0.802)", color="blue", r=4.6, offset=(-12, -12), label_size=11.2)
    c.label(665.0, 346.0, "E = 0.0771 rad", color="crimson", size=11.4, math=True, anchor="middle")
    c.label(665.0, 368.0, "Perihelion: Apr 8–9", color="crimson", size=11.4, anchor="middle")
    return c


# ===========================================================================
# DAY 03 — potd_2026_10_21 — The Eccentric Binary (T4, Bucket B, _desc & _sol)
# ===========================================================================

def potd_d03_desc() -> GGBCanvas:
    c = GGBCanvas(width=900, height=460, theme="ggb_match", title="POTD Day 3 — Eccentric Double-Lined Spectroscopic Binary")
    fx, fy = 315.0, 235.0
    e = 0.30
    a1, a2 = 96.0, 144.0  # ratio a2/a1 = K2/K1 = 1.50

    o1 = Orbit2D(c, fx=fx, fy=fy, a=a1, e=e, omega_deg=0.0)
    o2 = Orbit2D(c, fx=fx, fy=fy, a=a2, e=e, omega_deg=180.0)
    o1.draw(stroke="blue", width=2.3)
    o2.draw(stroke="crimson", width=2.3, dash="6,4")

    nu = math.radians(52.0)
    p1 = o1.pos_from_nu(nu)
    p2 = o2.pos_from_nu(nu)
    c.dashed(p1, p2, color="muted", width=1.6, dash="4,4")
    c.point(fx, fy, label="CM", color="black", r=4.2, offset=(6, 16), avoid_collisions=False)
    c.point(p1[0], p1[1], label="Star 1 (M_1)", color="blue", r=6.0, offset=(12, -10), math_label=False, avoid_collisions=False)
    c.point(p2[0], p2[1], label="Star 2 (M_2)", color="crimson", r=5.2, offset=(-12, 16), math_label=False, avoid_collisions=False)
    o1.draw_velocity_vector(nu, length=46.0, color="blue", label="\\vec{v}_1", label_side=-13)
    o2.draw_velocity_vector(nu, length=62.0, color="crimson", label="\\vec{v}_2", label_side=-13)

    # Line of sight vector (schematic inclination i = 60 deg)
    c.vector((140.0, 418.0), (245.0, 418.0), color="teal", width=2.0, label="To Observer (i = 60°)", label_pos=1.0, label_offset=(12, 5), math_label=False, label_size=12.5)

    info_card(c, 588.0, 82.0, 286.0, "Observed Binary Parameters", [
        ("Orbital period:", "P = 8.00 d"),
        ("Eccentricity & incl.:", "e = 0.30,  i = 60.0°"),
        ("Primary RV semi-amp.:", "K_1 = 120 km/s"),
        ("Secondary RV semi-amp.:", "K_2 = 180 km/s"),
    ], row_h=54.0, eq_size=13.0)
    return c


def potd_d03_sol() -> GGBCanvas:
    c = GGBCanvas(width=960, height=470, theme="ggb_match", title="POTD Day 3 Solution — Scaled Binary Orbits & Eccentric RV Curves")

    # Panel A: Exact scaled binary orbits at periastron & apastron
    fx, fy = 225.0, 232.0
    c.label(fx, 38.0, "Exact Scaled Orbits (M_1/M_2 = 1.50)", color="black", size=14.2, bold=True, anchor="middle", halo=False)
    o1 = Orbit2D(c, fx=fx, fy=fy, a=76.0, e=0.30, omega_deg=0.0)
    o2 = Orbit2D(c, fx=fx, fy=fy, a=114.0, e=0.30, omega_deg=180.0)
    o1.draw(stroke="blue", width=2.3)
    o2.draw(stroke="crimson", width=2.3)
    c.dashed(o2.apoapsis(), o2.periapsis(), color="muted", width=1.3, dash="4,4")
    c.point(fx, fy, label="CM", color="black", r=4.0, offset=(6, 15), avoid_collisions=False, label_size=11.5)
    p1p = o1.periapsis()
    p2p = o2.periapsis()
    c.point(p1p[0], p1p[1], label="M_1=17.9 M_\\odot", color="blue", r=5.4, offset=(8, -14), math_label=True, avoid_collisions=False, label_size=11.2)
    c.point(p2p[0], p2p[1], label="M_2=12.0 M_\\odot", color="crimson", r=4.8, offset=(8, 16), math_label=True, avoid_collisions=False, label_size=11.2)
    c.label(fx, 388.0, "a_1 = 0.0972 AU,  a_2 = 0.1458 AU", color="ink", size=12.0, math=True, anchor="middle")
    c.label(fx, 414.0, "r_{min} = 0.170 AU,  r_{max} = 0.316 AU", color="teal", size=12.0, math=True, anchor="middle")
    c.label(fx, 438.0, "v_{1,p} = 180.1 km/s,  v_{2,p} = 270.2 km/s", color="crimson", size=11.8, math=True, anchor="middle")

    # Panel B: Exact Kepler-equation radial velocity curves (K1=120, K2=180 km/s, e=0.30, omega=45 deg)
    p2 = Plot2D(
        c, rect=(530, 56, 392, 345),
        xlim=(0.0, 8.0), ylim=(-220.0, 220.0),
        xlabel="Orbital Time  t  (days)", ylabel="Radial Velocity  v_r  (km/s)",
        title="Eccentric RV Curves (e = 0.30, K_1=120, K_2=180)",
        xticks=[0, 2, 4, 6, 8], yticks=[-200, -100, 0, 100, 200],
        x_math=True, y_math=True,
    )
    e = 0.30
    t_d = np.linspace(0.0, 8.0, 120)
    M_arr = 2.0 * math.pi * t_d / 8.0
    E_arr = solve_kepler_E(M_arr, e)
    nu_arr = 2.0 * np.arctan2(math.sqrt(1 + e) * np.sin(E_arr / 2.0), math.sqrt(1 - e) * np.cos(E_arr / 2.0))
    om = math.radians(45.0)
    vr1 = 120.0 * (np.cos(nu_arr + om) + e * math.cos(om))
    vr2 = -180.0 * (np.cos(nu_arr + om) + e * math.cos(om))
    p2.hline(0.0, color="muted", dash="4,4", width=1.2)
    p2.curve(t_d, vr1, color="blue", width=2.3)
    p2.curve(t_d, vr2, color="crimson", width=2.3)
    c.legend(748, 72, [("Star 1 (K_1=120)", "blue", None), ("Star 2 (K_2=180)", "crimson", None)], width=162, font_size=11.0)
    c.label(726.0, 384.0, "Circular edge-on bias: M_{stu}/M_{true} = 0.720 (-28.0%)", color="purple", size=11.2, math=True, anchor="middle")
    return c


# ===========================================================================
# DAY 04 — potd_2026_10_22 — Exposure Time 3I/ATLAS (T3, Bucket A — _sol ONLY!)
# ===========================================================================

def potd_d04_sol() -> GGBCanvas:
    c = GGBCanvas(width=940, height=460, theme="ggb_match", title="POTD Day 4 Solution — Focal-Plane Plate Scale & Asteroid Trail Calibration")

    # Panel A: Telescope focal-plane plate scale schematic (D=200 mm, f/5 -> F=1000 mm, p=3.76 um)
    c.label(250.0, 38.0, "Plate Scale Geometry (D=200 mm, f/5 \\implies F=1000 mm)", color="black", size=13.8, bold=True, anchor="middle", halo=False)
    opt = Optics2D(c, 26.0, 465.0, 215.0)
    lx, fx_pos = 220.0, 410.0
    opt.draw_thin_lens(lx, 95.0, fx_pos - lx, label="Primary (D=200 mm)", color="blue")
    # Two off-axis parallel rays separated by angle delta_theta = 0.7756 arcsec hitting pixel p=3.76 um
    dy_px = 42.0
    c.segment((58.0, 215.0 - 52.0), (lx, 215.0 - 52.0), color="crimson", width=1.8)
    c.segment((lx, 215.0 - 52.0), (fx_pos, 215.0 + dy_px), color="crimson", width=1.8)
    c.segment((58.0, 215.0 - 20.0), (fx_pos, 215.0 + dy_px), color="crimson", width=1.8, dash="5,4")
    # Sensor plane at fx_pos
    c.segment((fx_pos, 145.0), (fx_pos, 285.0), color="black", width=3.2)
    c.label(fx_pos + 10.0, 156.0, "ASI2600MC", color="black", size=12.0, anchor="start")
    c.vector((fx_pos + 14.0, 215.0), (fx_pos + 14.0, 215.0 + dy_px), color="teal", width=1.8, double_arrow=True)
    c.label(fx_pos + 24.0, 215.0 + 0.5 * dy_px + 4.0, "p = 3.76 \\mu m", color="teal", size=12.0, math=True, anchor="start")
    # Focal length bracket
    c.vector((lx, 336.0), (fx_pos, 336.0), color="ink", width=1.8, double_arrow=True)
    c.label(0.5 * (lx + fx_pos), 326.0, "F = 1000 mm", color="black", size=13.0, math=True, anchor="middle")
    c.label(250.0, 386.0, "s = 206265'' \\times p / F = 0.7756''/px", color="crimson", size=13.2, math=True, anchor="middle")
    c.label(250.0, 414.0, "FOV = 4455 \\times 3277 px = 57.6' \\times 42.4'", color="muted", size=12.0, math=True, anchor="middle")

    # Panel B: Asteroid angular motion & exposure-time calibration card
    info_card(c, 535.0, 58.0, 376.0, "Asteroid Trail Exposure Calibration", [
        ("1737 Severny (v=34.6 km/s, 3.10 AU):", "\\omega_1 = v / \\Delta = 0.01539''/s  (50.4 s/px)"),
        ("3906 Chao (v=35.1 km/s, 2.92 AU):", "\\omega_2 = v / \\Delta = 0.01657''/s  (46.8 s/px)"),
        ("Measured image trails (full sensor):", "L_1 \\approx 36 px,   L_2 \\approx 38.5 px"),
        ("Independent exposure estimates:", "t_1 \\approx 1814 s,   t_2 \\approx 1802 s"),
        ("Confirmed total exposure time:", "t_{exp} = 1800 s = 30.0 min"),
    ], row_h=60.0, eq_size=12.6)
    return c


# ===========================================================================
# DAY 05 — potd_2026_10_23 — Starlight Behind Dust (T6, Bucket C, _sol only)
# ===========================================================================

def potd_d05_sol() -> GGBCanvas:
    c = GGBCanvas(width=960, height=470, theme="ggb_match", title="POTD Day 5 Solution — Interstellar Dust Extinction & Distance Modulus")

    # Panel A: Line-of-sight extinction schematic
    c.label(225.0, 42.0, "Line-of-Sight Dust Extinction (R_V = 3.1)", color="black", size=14.0, bold=True, anchor="middle", halo=False)
    star_pt = (72.0, 178.0)
    obs_pt = (392.0, 178.0)
    # Dust cloud ellipse in middle
    c.ellipse(230.0, 178.0, 62.0, 48.0, stroke="amber", fill="gold_fill", width=1.8, dash="5,4", fill_opacity=0.28, layer="fills")
    c.label(230.0, 118.0, "Dust Cloud: E(B-V)=0.35", color="amber", size=12.0, math=False, anchor="middle")
    c.label(230.0, 244.0, "A_V = 3.1 E(B-V) = 1.085 mag", color="crimson", size=12.2, math=True, anchor="middle")
    c.vector(star_pt, obs_pt, color="crimson", width=2.2)
    c.body(star_pt[0], star_pt[1], 11.0, kind="sun", label="Star (M_V=+2.10)", label_offset=(10, -24), center_dot=False)
    c.point(obs_pt[0], obs_pt[1], label="Earth (m_V=12.40)", color="blue", r=5.0, offset=(-14, -18), avoid_collisions=False, label_size=12.0)

    info_card(c, 42.0, 274.0, 380.0, "Extinction Impact", [
        ("True distance (with A_V=1.085):", "d_{true} = 696.6 pc"),
        ("Naive distance (ignoring dust):", "d_{naive} = 1148.2 pc  (1.648\\times overestimate)"),
    ], row_h=52.0, eq_size=12.4)

    # Panel B: Distance modulus m_V - M_V vs distance d (log-x)
    p2 = Plot2D(
        c, rect=(520, 56, 400, 345),
        xlim=(100.0, 2500.0), ylim=(5.0, 13.0),
        xlog=True,
        xlabel="Distance  d  (pc)", ylabel="Apparent Distance Modulus  m_V - M_V",
        title="Distance Modulus With vs. Without Dust",
        xticks=[100.0, 500.0, 1000.0, 2000.0], yticks=[6, 8, 10, 12],
        x_math=True, y_math=True,
    )
    ds = np.logspace(2.0, 3.4, 80)
    mu_clean = 5.0 * np.log10(ds / 10.0)
    mu_dust = mu_clean + 1.085
    p2.curve(ds, mu_clean, color="muted", width=2.0, dash="6,4")
    p2.curve(ds, mu_dust, color="crimson", width=2.5)
    p2.hline(10.30, color="blue", dash="4,4", width=1.5, label="Obs. m_V - M_V = 10.30", label_x_frac=0.44, dy=-8, math_label=True)
    p2.vline(696.6, color="crimson", dash="3,3", width=1.3)
    p2.vline(1148.2, color="muted", dash="3,3", width=1.3)
    p2.marker(696.6, 10.30, label="696.6 pc", color="crimson", r=4.6, offset=(-10, -16), label_size=11.5)
    p2.marker(1148.2, 10.30, label="1148 pc", color="muted", r=4.2, offset=(12, 16), label_size=11.5)
    c.legend(536, 72, [("With dust (+1.085 mag)", "crimson", None), ("Dust-free (A_V=0)", "muted", "6,4")], width=182, font_size=11.2)
    return c


# ===========================================================================
# DAY 06 — potd_2026_10_24 — The Fuel Gauge of a Massive Star (T7, Bucket C)
# ===========================================================================

def potd_d06_sol() -> GGBCanvas:
    c = GGBCanvas(width=940, height=465, theme="ggb_match", title="POTD Day 6 Solution — Main-Sequence Fuel Gauge & Lifetime Scaling")

    p1 = Plot2D(
        c, rect=(86, 56, 480, 345),
        xlim=(0.5, 12.0), ylim=(1e7, 5e10),
        xlog=True, ylog=True,
        xlabel="Stellar Mass  M / M_\\odot", ylabel="Main-Sequence Lifetime  \\tau_{MS}  (yr)",
        title="Main-Sequence Lifetime Scaling  \\tau \\propto f M / L",
        xticks=[1.0, 2.0, 4.0, 10.0], yticks=[1e7, 1e8, 1e9, 1e10],
        x_math=True, y_math=True,
    )
    # Through (1 Msun, 1 Lsun) and (4 Msun, 64 Lsun): L/Lsun = (M/Msun)^3 -> tau = tau_sun*(f/0.10)*(M/Msun)^(-2)
    ms = np.logspace(math.log10(0.55), math.log10(11.5), 80)
    tau_10 = 1.0e10 * (ms ** -2.0)
    tau_12 = 1.2e10 * (ms ** -2.0)
    p1.curve(ms, tau_10, color="muted", width=2.0, dash="6,4")
    p1.curve(ms, tau_12, color="blue", width=2.5)
    p1.marker(1.0, 1.0e10, label="Sun (1 M_\\odot, 10 Gyr)", color="amber", r=5.2, offset=(12, 10), math_label=True, label_size=11.8)
    p1.marker(4.0, 7.5e8, label="4 M_\\odot (f=12%: 750 Myr)", color="crimson", r=5.0, offset=(12, -12), math_label=True, label_size=11.5)
    p1.marker(4.0, 6.25e8, label="f=10%: 625 Myr", color="muted", r=4.0, offset=(-12, 16), math_label=True, label_size=11.0)
    c.legend(102, 326, [("f_\\star = 12% core fuel", "blue", None), ("f_\\odot = 10% reference", "muted", "6,4")], width=188, font_size=11.2)

    info_card(c, 594.0, 62.0, 318.0, "4 M_\\odot, 64 L_\\odot Fuel Budget", [
        ("Mass-luminosity scaling:", "L/L_\\odot = 64 = (M/M_\\odot)^3"),
        ("Lifetime (f_\\star = 12%):", "\\tau_\\star = 10^{10} (1.2)(4/64) = 750 Myr"),
        ("Remaining (70% burned):", "0.30 \\tau_\\star = 225 Myr"),
        ("If f_\\star = 10% instead:", "\\tau_{10} = 625 Myr  (-16.7%)"),
        ("Relative boost (12% vs 10%):", "+20.0% longer lifetime"),
    ], row_h=56.0, eq_size=12.4)
    return c


# ===========================================================================
# DAY 07 — potd_2026_10_25 — The Aberrated Star (T1, Bucket B, _desc & _sol)
# ===========================================================================

def potd_d07_desc() -> GGBCanvas:
    c = GGBCanvas(width=880, height=450, theme="ggb_match", title="POTD Day 7 — Annual Stellar Aberration Orbital Setup")
    cx, cy, R = 310.0, 230.0, 155.0
    c.circle(cx, cy, R, stroke="blue", width=2.2, dash="5,4")
    c.body(cx, cy, 18.0, kind="sun", label="Sun", label_offset=(0, 34))

    # Earth at generic angle 38 deg (doesn't spoil quadrature max!)
    ang = math.radians(38.0)
    ep = (cx + R * math.cos(ang), cy - R * math.sin(ang))
    t_dir = (-math.sin(ang), -math.cos(ang))  # CCW tangent in SVG y-down
    c.body(ep[0], ep[1], 10.0, kind="earth", label="Earth", label_offset=(16, 12))
    c.vector(ep, (ep[0] + 68 * t_dir[0], ep[1] + 68 * t_dir[1]), color="crimson", width=2.3, label="\\vec{v}_\\oplus", label_pos=0.9, label_offset=(10, -8))

    # Parallel incoming light rays from distant ecliptic star on the right
    for yy in (120.0, 230.0, 340.0):
        c.vector((560.0, yy), (495.0, yy), color="amber", width=1.9)
    c.label(530.0, 96.0, "Light from distant", color="amber", size=13.0, anchor="middle")
    c.label(530.0, 114.0, "ecliptic star (c)", color="amber", size=13.0, anchor="middle")

    info_card(c, 598.0, 112.0, 256.0, "Problem Parameters", [
        ("Earth orbital speed:", "v = 29.8 km/s"),
        ("Speed of light:", "c = 3.00 \\times 10^5 km/s"),
        ("Star position:", "\\text{In ecliptic plane } (\\beta = 0°)"),
    ], row_h=56.0, eq_size=12.8)
    return c


def potd_d07_sol() -> GGBCanvas:
    c = GGBCanvas(width=960, height=470, theme="ggb_match", title="POTD Day 7 Solution — Velocity-Addition Aberration & Quadrature Maxima")

    # Panel A: Aberration velocity triangle + orbital quadrature points
    cx, cy, R = 225.0, 210.0, 118.0
    c.label(cx, 38.0, "Max Aberration at Quadrature (\\Phi = 90°, 270°)", color="black", size=13.8, bold=True, anchor="middle", halo=False)
    c.circle(cx, cy, R, stroke="blue", width=2.0, dash="5,4")
    c.body(cx, cy, 13.0, kind="sun", label="Sun", label_offset=(0, 26))

    # Parallel light rays from right (-x direction)
    for yy in (cy - R, cy + R):
        c.vector((430.0, yy), (370.0, yy), color="amber", width=1.8)
    c.label(402.0, cy - R - 14.0, "Starlight (c)", color="amber", size=11.8, anchor="middle")

    # Top quadrature: Earth moves LEFT (-x)? Wait: CCW orbit at top (cx, cy-R) moves LEFT (-x), which is parallel to starlight!
    # At LEFT (cx-R, cy) Earth moves DOWN (+y, perp to starlight!) and at RIGHT (cx+R, cy) Earth moves UP (-y, perp to starlight!)
    # Exact physics! Mark RIGHT & LEFT as max aberration (Phi = 90 deg, 270 deg)!
    p_right = (cx + R, cy)
    p_left = (cx - R, cy)
    c.point(p_right[0], p_right[1], label="Max (\\Phi=90°)", color="crimson", r=5.0, offset=(10, 18), math_label=True, avoid_collisions=False, label_size=11.5)
    c.point(p_left[0], p_left[1], label="Max (\\Phi=270°)", color="crimson", r=5.0, offset=(-10, -14), math_label=True, avoid_collisions=False, label_size=11.5)
    c.vector(p_right, (p_right[0], p_right[1] - 58.0), color="crimson", width=2.2, label="v_\\perp", label_pos=0.85, label_offset=(10, 0), label_size=12.5)
    c.vector(p_left, (p_left[0], p_left[1] + 58.0), color="crimson", width=2.2, label="v_\\perp", label_pos=0.85, label_offset=(-12, 0), label_size=12.5)

    # Aberration velocity-addition inset triangle at bottom-left
    tx, ty = 95.0, 396.0
    c.vector((tx, ty), (tx + 175.0, ty), color="amber", width=2.1, label="c", label_pos=0.52, label_offset=(0, 16))
    c.vector((tx + 175.0, ty), (tx + 175.0, ty - 50.0), color="crimson", width=2.1, label="v_\\perp", label_pos=0.5, label_offset=(12, 4))
    c.vector((tx, ty), (tx + 175.0, ty - 50.0), color="blue", width=2.2, label="\\vec{c}'", label_pos=0.52, label_offset=(-8, -14))
    c.right_angle((tx + 175.0, ty), (tx, ty), (tx + 175.0, ty - 50.0), size=11.0)
    c.angle_arc((tx, ty), (tx + 175.0, ty), (tx + 175.0, ty - 50.0), r=52.0, label="\\alpha", color="blue", fill_opacity=0.20)
    c.label(355.0, 394.0, "\\tan\\alpha = v_\\perp / c", color="black", size=12.5, math=True, anchor="middle")

    # Panel B: Exact alpha(Phi) = 20.49" * |sin Phi|
    p2 = Plot2D(
        c, rect=(535, 56, 388, 345),
        xlim=(0.0, 180.0), ylim=(0.0, 24.0),
        xlabel="Angle Between Velocity & Star  \\Phi  (deg)", ylabel="Aberration Shift  \\alpha(\\Phi)  (arcsec)",
        title="Annual Aberration Curve  \\alpha(\\Phi) = (v/c) sin\\Phi",
        xticks=[0, 30, 60, 90, 120, 150, 180], yticks=[0, 5, 10, 15, 20],
        x_math=True, y_math=True,
    )
    phis = np.linspace(0.0, 180.0, 90)
    amax = (29.8 / 3.0e5) * 206264.806  # 20.489"
    p2.curve(phis, amax * np.sin(np.radians(phis)), color="blue", width=2.5)
    p2.marker(90.0, amax, label="\\alpha_{max} = 20.49''", color="crimson", r=4.8, offset=(12, -4), math_label=True, label_size=11.8)
    p2.marker(30.0, amax * 0.5, label="30°: 10.24''", color="teal", r=4.2, offset=(10, 14), label_size=11.2)
    p2.marker(60.0, amax * math.sqrt(3) / 2, label="60°: 17.74''", color="purple", r=4.2, offset=(-12, -12), label_size=11.2)
    return c


# ===========================================================================
# DAY 08 — potd_2026_10_26 — The Unequal Solar Days (T1, Bucket C)
# ===========================================================================

def potd_d08_desc() -> GGBCanvas:
    c = GGBCanvas(width=880, height=450, theme="ggb_match", title="POTD Day 8 — Sidereal vs. Solar Day Orbital Geometry")
    sun = (175.0, 235.0)
    R_orb = 290.0
    c.body(sun[0], sun[1], 24.0, kind="sun", label="Sun", label_offset=(0, 42))
    c.arc(sun[0], sun[1], R_orb, -18, 42, stroke="blue", width=2.0, dash="5,4")

    # Day 0 Earth at 0 deg, Day 1 Earth at +26 deg (exaggerated from ~1 deg so extra angle Delta theta is clear!)
    a0, a1 = 0.0, math.radians(26.0)
    e0 = (sun[0] + R_orb, sun[1])
    e1 = (sun[0] + R_orb * math.cos(a1), sun[1] - R_orb * math.sin(a1))
    c.dashed(sun, e0, color="muted", width=1.5, dash="4,4")
    c.dashed(sun, e1, color="crimson", width=1.6, dash="4,4")
    # Parallel horizontal line through e1 showing 360 deg sidereal completion!
    c.dashed((e1[0] - 85.0, e1[1]), (e1[0] + 65.0, e1[1]), color="teal", width=1.6, dash="3,3")
    c.angle_arc(sun, e0, e1, r=76.0, label="\\Delta\\theta", color="crimson", fill_opacity=0.18)
    c.angle_arc(e1, (e1[0] - 85.0, e1[1]), sun, r=52.0, label="\\Delta\\theta", color="teal", fill_opacity=0.22)

    c.body(e0[0], e0[1], 16.0, kind="earth", label="Day 0 (Noon)", label_offset=(12, 26))
    c.body(e1[0], e1[1], 16.0, kind="earth", label="Day 1", label_offset=(14, -22))
    c.label(e1[0] - 96.0, e1[1] - 10.0, "Sidereal ref.", color="teal", size=11.5, anchor="end")

    info_card(c, 588.0, 102.0, 266.0, "Earth Parameters", [
        ("Sidereal rotation:", "T_{rot} = 23^h 56^m 4.09^s"),
        ("Orbital period:", "P = 365.256 d"),
        ("Eccentricity:", "e = 0.0167"),
    ], row_h=56.0, eq_size=12.8)
    return c


def potd_d08_sol() -> GGBCanvas:
    c = GGBCanvas(width=960, height=470, theme="ggb_match", title="POTD Day 8 Solution — Kepler's 2nd Law & Solar-Day Variation")

    # Panel A: Exaggerated elliptical orbit showing perihelion faster angular advance vs aphelion slower advance
    fx, fy = 265.0, 232.0
    c.label(235.0, 38.0, "Kepler's 2nd Law: \\Delta\\theta_p > \\Delta\\theta_a", color="black", size=14.0, bold=True, anchor="middle", halo=False)
    orb = Orbit2D(c, fx=fx, fy=fy, a=155.0, e=0.45, omega_deg=0.0)
    orb.draw(stroke="ink", width=2.2)
    orb.draw_swept_sector(-0.34, 0.34, fill="crimson", stroke="crimson", fill_opacity=0.22, width=1.6)
    orb.draw_swept_sector(math.pi - 0.14, math.pi + 0.14, fill="blue", stroke="blue", fill_opacity=0.22, width=1.6)
    c.body(fx, fy, 11.0, kind="sun", label="Sun", label_offset=(-8, 26))
    c.label(orb.periapsis()[0] + 10.0, fy - 42.0, "Perihelion", color="crimson", size=12.0, anchor="start")
    c.label(orb.periapsis()[0] + 10.0, fy - 24.0, "+8.06 s", color="crimson", size=12.2, math=True, anchor="start")
    c.label(orb.apoapsis()[0] - 4.0, fy - 54.0, "Aphelion", color="blue", size=12.0, anchor="start")
    c.label(orb.apoapsis()[0] - 4.0, fy - 36.0, "-7.72 s", color="blue", size=12.2, math=True, anchor="start")
    c.label(235.0, 396.0, "Mean solar day: 86,400.00 s (24h)", color="ink", size=12.0, anchor="middle")
    c.label(235.0, 422.0, "Retrograde Earth: 85,928.82 s (23h 52m 8.8s)", color="teal", size=11.8, anchor="middle")

    # Panel B: Exact solar-day excess Delta T(f) for e = 0.0167
    p2 = Plot2D(
        c, rect=(535, 56, 388, 345),
        xlim=(0.0, 360.0), ylim=(-10.5, 10.5),
        xlabel="True Anomaly  f  (deg)", ylabel="T_{sol}(f) - 86,400 s  (seconds)",
        title="Eccentricity-Driven Solar Day Excess (e = 0.0167)",
        xticks=[0, 90, 180, 270, 360], yticks=[-10, -5, 0, 5, 10],
        x_math=True, y_math=True,
    )
    T_rot = 86164.09
    omega_rot = 2.0 * math.pi / T_rot
    n_orb = 2.0 * math.pi / (365.256 * 86400.0)
    e_E = 0.0167
    fs = np.linspace(0.0, 360.0, 96)
    om_inst = n_orb * ((1.0 + e_E * np.cos(np.radians(fs))) ** 2) / ((1.0 - e_E ** 2) ** 1.5)
    T_sol = 2.0 * math.pi / (omega_rot - om_inst)
    dT = T_sol - 86400.0
    p2.hline(0.0, color="muted", dash="5,4", width=1.3)
    p2.curve(fs, dT, color="crimson", width=2.5)
    p2.marker(0.0, float(dT[0]), label="Perihelion: +8.06 s", color="crimson", r=4.6, offset=(12, 4), label_size=11.5)
    p2.marker(180.0, float(np.interp(180.0, fs, dT)), label="Aphelion: -7.72 s", color="blue", r=4.6, offset=(0, -18), label_size=11.5)
    c.label(729.0, 114.0, "Span T_{peri} - T_{aph} = 15.78 s", color="teal", size=12.0, math=True, anchor="middle")
    return c


# ===========================================================================
# DAY 09 — potd_2026_10_27 — The Planet's Retrograde Wander (T1, Bucket B)
# ===========================================================================

def potd_d09_desc() -> GGBCanvas:
    c = GGBCanvas(width=900, height=460, theme="ggb_match", title="POTD Day 9 — Eccentric Outer Planet at Opposition (f = 60°)")
    fx, fy = 335.0, 265.0
    scale = 76.0  # px per AU -> a=2.20 AU = 167 px, Earth 1 AU = 76 px
    orb = Orbit2D(c, fx=fx, fy=fy, a=2.20 * scale, e=0.30, omega_deg=0.0)
    orb.draw(stroke="blue", width=2.3)
    c.circle(fx, fy, 1.0 * scale, stroke="teal", width=2.0, dash="5,4")

    # Apsidal axis
    c.dashed(orb.apoapsis(), orb.periapsis(), color="muted", width=1.4, dash="4,4", layer="back")
    f_rad = math.radians(60.0)
    p_pl = orb.pos_from_nu(f_rad)
    p_ea = (fx + scale * math.cos(f_rad), fy - scale * math.sin(f_rad))
    c.segment((fx, fy), p_pl, color="crimson", width=1.8, dash="4,4")
    c.angle_arc((fx, fy), orb.periapsis(), p_pl, r=38.0, label="f = 60°", color="crimson", fill_opacity=0.20, label_radius_factor=1.65)

    c.body(fx, fy, 11.0, kind="sun", label="Sun", label_offset=(-18, 22))
    c.body(p_ea[0], p_ea[1], 7.0, kind="earth", label="Earth (1 AU)", label_offset=(14, 8))
    c.point(p_pl[0], p_pl[1], label="Planet (Opp.)", color="blue", r=5.2, offset=(12, -10), avoid_collisions=False)
    c.point(*orb.periapsis(), label="Periastron", color="muted", r=3.6, offset=(8, 16), avoid_collisions=False, label_size=11.8)

    info_card(c, 598.0, 96.0, 276.0, "Orbital Configuration", [
        ("Planet semimajor axis:", "a = 2.20 AU"),
        ("Eccentricity:", "e = 0.30"),
        ("Opposition true anomaly:", "f = 60.0°"),
        ("Earth circular orbit:", "r_\\oplus = 1.00 AU,  P_\\oplus = 365.25 d"),
    ], row_h=54.0, eq_size=12.6)
    return c


def potd_d09_sol() -> GGBCanvas:
    c = GGBCanvas(width=940, height=470, theme="ggb_match", title="POTD Day 9 Solution — Velocity Decomposition & Retrograde Angular Rate")
    fx, fy = 315.0, 278.0
    scale = 76.0
    orb = Orbit2D(c, fx=fx, fy=fy, a=2.20 * scale, e=0.30, omega_deg=0.0)
    orb.draw(stroke="blue", width=2.2)
    c.circle(fx, fy, scale, stroke="teal", width=2.0, dash="5,4")

    f_rad = math.radians(60.0)
    p_pl = orb.pos_from_nu(f_rad)
    p_ea = (fx + scale * math.cos(f_rad), fy - scale * math.sin(f_rad))
    c.dashed((fx, fy), p_pl, color="muted", width=1.5, dash="4,4")

    # Unit radial (outward) and transverse (prograde CCW) vectors in SVG y-down
    u_r = np.array([math.cos(f_rad), -math.sin(f_rad)])
    u_t = np.array([-math.sin(f_rad), -math.cos(f_rad)])
    # Exact speeds: v_E = 29.785 km/s, v_perp = 24.21 km/s, v_r = 5.47 km/s (v = 24.82 km/s)
    v_sc = 3.2
    v_e_tip = (p_ea[0] + v_sc * 29.785 * u_t[0], p_ea[1] + v_sc * 29.785 * u_t[1])
    vt_tip = (p_pl[0] + v_sc * 24.21 * u_t[0], p_pl[1] + v_sc * 24.21 * u_t[1])
    vr_tip = (p_pl[0] + v_sc * 5.47 * u_r[0], p_pl[1] + v_sc * 5.47 * u_r[1])
    v_tip = (vt_tip[0] + v_sc * 5.47 * u_r[0], vt_tip[1] + v_sc * 5.47 * u_r[1])

    c.vector(p_ea, v_e_tip, color="teal", width=2.4, label="v_\\oplus = 29.8", label_pos=0.85, label_offset=(-14, -10), label_size=12.0)
    c.vector(p_pl, vt_tip, color="blue", width=2.2, label="v_\\perp = 24.2", label_pos=0.55, label_offset=(-24, 16), label_size=11.8)
    c.vector(p_pl, vr_tip, color="amber", width=2.0, label="v_r", label_pos=0.95, label_offset=(12, -2), label_size=12.0)
    c.vector(p_pl, v_tip, color="crimson", width=2.4, label="\\vec{v} (24.8 km/s)", label_pos=0.92, label_offset=(10, -12), label_size=12.0)
    c.dotted(vt_tip, v_tip, color="muted", width=1.2, dash="3,3")
    c.dotted(vr_tip, v_tip, color="muted", width=1.2, dash="3,3")

    c.body(fx, fy, 11.0, kind="sun", label="Sun", label_offset=(-18, 20))
    c.body(p_ea[0], p_ea[1], 7.0, kind="earth", label="Earth", label_offset=(14, 12))
    c.point(p_pl[0], p_pl[1], color="blue", r=4.8)

    info_card(c, 588.0, 56.0, 326.0, "Exact Kinematic Solution", [
        ("Orbital period & radius:", "P = 3.263 yr,   r = 1.741 AU"),
        ("Transverse & total speed:", "v_\\perp = 24.21,  v = 24.82 km/s"),
        ("Heliocentric angular rate:", "\\omega_p = 0.460°/day"),
        ("Geocentric retrograde rate:", "\\omega_{app} = -0.249°/day  (retrograde)"),
        ("Mean synodic period:", "S = 1.442 yr = 526.6 d"),
        ("Circular-orbit comparison:", "\\omega_{circ} = -0.268°/day"),
    ], row_h=54.0, eq_size=12.2)
    return c


# ===========================================================================
# DAY 11 — potd_2026_10_29 — The Perfect Einstein Ring (T8, Bucket C)
# ===========================================================================

def potd_d11_desc() -> GGBCanvas:
    c = GGBCanvas(width=880, height=430, theme="ggb_match", title="POTD Day 11 — On-Axis Gravitational Lensing Setup")
    y0 = 215.0
    x_obs, x_lens, x_src = 95.0, 355.0, 615.0
    c.dashed((60.0, y0), (650.0, y0), color="muted", width=1.6, dash="6,4", layer="back")
    c.point(x_obs, y0, label="Observer (Earth)", color="blue", r=5.2, offset=(0, 22), avoid_collisions=False, label_size=12.5)
    c.body(x_lens, y0, 18.0, kind="planet", label="Cluster Lens (M)", label_offset=(0, -34))
    c.body(x_src, y0, 10.0, kind="sun", label="Source Galaxy", label_offset=(0, -24), center_dot=False)

    # Distance brackets D_L, D_LS, D_S
    c.vector((x_obs, 310.0), (x_lens, 310.0), color="ink", width=1.7, double_arrow=True)
    c.label(0.5 * (x_obs + x_lens), 298.0, "D_L = 1.0 Gpc", color="black", size=12.8, math=True, anchor="middle")
    c.vector((x_lens, 310.0), (x_src, 310.0), color="ink", width=1.7, double_arrow=True)
    c.label(0.5 * (x_lens + x_src), 298.0, "D_{LS} = 1.0 Gpc", color="black", size=12.8, math=True, anchor="middle")
    c.vector((x_obs, 366.0), (x_src, 366.0), color="teal", width=1.8, double_arrow=True)
    c.label(0.5 * (x_obs + x_src), 354.0, "D_S = 2.0 Gpc", color="teal", size=12.8, math=True, anchor="middle")

    info_card(c, 668.0, 96.0, 192.0, "Lens Parameters", [
        ("Cluster mass:", "M = 5.0\\times 10^{14} M_\\odot"),
        ("Alignment:", "\\text{Exact on-axis}"),
        ("Deflection law:", "\\alpha = 4GM / (c^2 b)"),
    ], row_h=56.0, eq_size=12.2)
    return c


def potd_d11_sol() -> GGBCanvas:
    c = GGBCanvas(width=960, height=460, theme="ggb_match", title="POTD Day 11 Solution — Thin-Lens Ray Geometry & Einstein Ring")

    # Panel A: Symmetric light-bending ray geometry (Observer -> Lens -> Source)
    c.label(325.0, 38.0, "Weak-Field Gravitational Lensing Geometry (D_S = 2 D_L)", color="black", size=14.0, bold=True, anchor="middle", halo=False)
    y0 = 232.0
    x_obs, x_lens, x_src = 72.0, 325.0, 578.0
    b_px = 112.0

    c.dashed((52.0, y0), (602.0, y0), color="muted", width=1.5, dash="6,4", layer="back")
    c.dashed((x_lens, y0 - 140.0), (x_lens, y0 + 140.0), color="muted", width=1.3, dash="3,4", layer="back")

    # Symmetric upper & lower deflected light rays from Source -> Lens plane -> Observer
    for sgn in (-1.0, 1.0):
        p_def = (x_lens, y0 + sgn * b_px)
        c.segment((x_src, y0), p_def, color="crimson", width=2.2)
        c.vector(p_def, (x_obs, y0), color="crimson", width=2.2)
        # Virtual apparent ray extension from Observer through p_def to Source plane
        c.dashed(p_def, (x_src, y0 + sgn * 2.0 * b_px * 0.58), color="blue", width=1.5, dash="5,4")

    # Angles theta_E at Observer and alpha at Lens bend
    c.angle_arc((x_obs, y0), (x_lens, y0), (x_lens, y0 - b_px), r=62.0, label="\\theta_E", color="blue", fill_opacity=0.20)
    # Deflection angle alpha between incoming extension and outgoing ray at top bend
    p_top = (x_lens, y0 - b_px)
    c.angle_arc(p_top, (x_obs, y0), (x_lens - 105.0, y0 - b_px - 46.5), r=44.0, label="\\alpha", color="crimson", fill_opacity=0.22)
    c.vector((x_lens, y0), p_top, color="teal", width=1.8, double_arrow=True)
    c.label(x_lens + 10.0, y0 - 0.5 * b_px + 4.0, "b = 219 kpc", color="teal", size=12.0, math=True, anchor="start")

    c.point(x_obs, y0, label="Observer", color="blue", r=4.8, offset=(-10, 20), avoid_collisions=False, label_size=12.0)
    c.body(x_lens, y0, 13.0, kind="planet", label="Lens M", label_offset=(0, 30))
    c.body(x_src, y0, 9.0, kind="sun", label="Source", label_offset=(12, 22), center_dot=False)
    c.label(325.0, 412.0, "D_S \\theta_E = D_{LS}\\alpha  \\implies  \\theta_E = \\sqrt{(4GM/c^2)(D_{LS}/(D_L D_S))} = 45.1''", color="crimson", size=12.2, math=True, anchor="middle")

    # Panel B: Sky-plane view of the perfect Einstein Ring
    rx, ry, Rr = 775.0, 208.0, 102.0
    c.label(rx, 38.0, "Sky-Plane Einstein Ring", color="black", size=14.0, bold=True, anchor="middle", halo=False)
    c.circle(rx, ry, Rr, stroke="blue", width=5.5, stroke_opacity=0.85)
    c.circle(rx, ry, Rr, stroke="sky", width=12.0, stroke_opacity=0.18, layer="fills")
    c.body(rx, ry, 10.0, kind="planet", label="Cluster", label_offset=(0, 24))
    c.vector((rx, ry), (rx + Rr * math.cos(math.radians(38)), ry - Rr * math.sin(math.radians(38))), color="crimson", width=2.0, label="\\theta_E = 45.1''", label_pos=0.45, label_offset=(6, 18), label_size=11.8)
    c.label(rx, 344.0, "Ring diameter: 2\\theta_E = 90.2''", color="blue", size=12.5, math=True, anchor="middle")
    c.label(rx, 370.0, "Deflection: \\alpha = 2\\theta_E = 90.2''", color="crimson", size=12.2, math=True, anchor="middle")
    c.label(rx, 396.0, "Physical radius: b = 219 kpc", color="teal", size=12.2, math=True, anchor="middle")
    return c


# ===========================================================================
# DAY 12 — potd_2026_10_30 — Recovering an Asteroid's Orbit (T1, Bucket C)
# ===========================================================================

def potd_d12_desc() -> GGBCanvas:
    c = GGBCanvas(width=880, height=440, theme="ggb_match", title="POTD Day 12 — Asteroid Observed at Opposition")
    sun = (145.0, 230.0)
    earth = (315.0, 230.0)
    ast = (510.0, 230.0)

    c.dashed((85.0, 230.0), (595.0, 230.0), color="muted", width=1.5, dash="5,4", layer="back")
    c.arc(sun[0], sun[1], earth[0] - sun[0], -35, 38, stroke="teal", width=1.9, dash="5,4")
    c.body(sun[0], sun[1], 18.0, kind="sun", label="Sun", label_offset=(0, 34))
    c.body(earth[0], earth[1], 10.0, kind="earth", label="Earth", label_offset=(0, 28))
    c.point(ast[0], ast[1], label="Asteroid", color="crimson", r=5.4, offset=(0, 24), avoid_collisions=False)

    # Earth velocity UP (prograde), asteroid receding radially +v_los and unknown v_t
    c.vector(earth, (earth[0], earth[1] - 92.0), color="teal", width=2.3, label="v_\\oplus", label_pos=0.88, label_offset=(-16, 4))
    c.vector(ast, (ast[0] + 64.0, ast[1]), color="amber", width=2.2, label="v_{los} = +5.0 km/s", label_pos=0.92, label_offset=(-18, -18), label_size=11.8)
    c.vector(ast, (ast[0], ast[1] - 68.0), color="blue", width=2.1, dash="5,4", label="v_t = ?", label_pos=0.88, label_offset=(-14, 0))

    # Distance brackets
    c.vector((sun[0], 324.0), (earth[0], 324.0), color="ink", width=1.6, double_arrow=True)
    c.label(0.5 * (sun[0] + earth[0]), 312.0, "1.00 AU", color="black", size=12.2, math=True, anchor="middle")
    c.vector((earth[0], 324.0), (ast[0], 324.0), color="crimson", width=1.6, double_arrow=True)
    c.label(0.5 * (earth[0] + ast[0]), 312.0, "\\Delta = 1.20 AU", color="crimson", size=12.2, math=True, anchor="middle")

    info_card(c, 622.0, 96.0, 236.0, "Opposition Observables", [
        ("Geocentric distance:", "\\Delta = 1.20 AU"),
        ("Apparent retrograde rate:", "\\omega_{obs} = 0.30°/day"),
        ("Radial velocity (LOS):", "v_{los} = +5.0 km/s"),
    ], row_h=56.0, eq_size=12.6)
    return c


def potd_d12_sol() -> GGBCanvas:
    c = GGBCanvas(width=940, height=470, theme="ggb_match", title="POTD Day 12 Solution — Recovered Elliptical Asteroid Orbit")
    fx, fy = 305.0, 235.0
    scale = 76.0  # a = 2.091 AU -> 159 px
    # True anomaly at opposition is f = 115.9 deg. Place asteroid along +x (angle 0) so omega = -115.9 deg!
    orb = Orbit2D(c, fx=fx, fy=fy, a=2.091 * scale, e=0.261, omega_deg=-115.9)
    orb.draw(stroke="blue", width=2.4)
    c.circle(fx, fy, 1.0 * scale, stroke="teal", width=1.9, dash="5,4")

    p_ast = orb.pos_from_nu(math.radians(115.9))
    p_ea = (fx + scale, fy)
    p_peri = orb.periapsis()
    c.dashed((fx, fy), p_peri, color="muted", width=1.4, dash="4,4")
    c.dashed((fx, fy), p_ast, color="crimson", width=1.5, dash="4,4")
    c.angle_arc((fx, fy), p_peri, p_ast, r=28.0, label="f = 115.9°", color="purple", fill_opacity=0.20, label_radius_factor=1.52, label_size=11.2)

    # Exact velocity vectors at opposition (v_E = 29.78, v_t = 18.90, v_r = +5.00 -> v = 19.55 km/s)
    vs = 3.0
    c.vector(p_ea, (p_ea[0], p_ea[1] - vs * 29.78), color="teal", width=2.2, label="v_\\oplus = 29.8", label_pos=0.88, label_offset=(-14, -4), label_size=11.8)
    c.vector(p_ast, (p_ast[0], p_ast[1] - vs * 18.90), color="blue", width=2.1, label="v_t = 18.9", label_pos=0.82, label_offset=(-14, 0), label_size=11.8)
    c.vector(p_ast, (p_ast[0] + vs * 5.00, p_ast[1]), color="amber", width=2.0, label="v_r", label_pos=0.95, label_offset=(8, 12), label_size=11.8)
    c.vector(p_ast, (p_ast[0] + vs * 5.00, p_ast[1] - vs * 18.90), color="crimson", width=2.4, label="v = 19.55 km/s", label_pos=0.95, label_offset=(10, -8), label_size=12.0)

    c.body(fx, fy, 11.0, kind="sun", label="Sun", label_offset=(-18, -14))
    c.body(p_ea[0], p_ea[1], 7.0, kind="earth", label="Earth", label_offset=(0, 22))
    c.point(p_ast[0], p_ast[1], color="crimson", r=4.8)
    c.point(p_peri[0], p_peri[1], label="q = 1.55 AU", color="blue", r=4.2, offset=(-12, 16), math_label=True, avoid_collisions=False, label_size=11.8)

    info_card(c, 588.0, 58.0, 326.0, "Recovered Orbital Elements", [
        ("Heliocentric distance:", "r = 1.00 + 1.20 = 2.20 AU"),
        ("Velocity components:", "v_t = 18.90,  v_r = +5.00 km/s"),
        ("Specific orbital energy:", "\\epsilon = -212.1 km^2/s^2"),
        ("Semimajor axis & period:", "a = 2.091 AU,   P = 3.02 yr"),
        ("Eccentricity & perihelion:", "e = 0.261,   q = 1.55 AU"),
        ("True anomaly (post-peri.):", "f = +115.9°"),
    ], row_h=54.0, eq_size=12.4)
    return c


# ===========================================================================
# DAY 13 — potd_2026_10_31 — The Radius & Mass of a Transiting Giant (T9, C)
# ===========================================================================

def potd_d13_desc() -> GGBCanvas:
    c = GGBCanvas(width=900, height=450, theme="ggb_match", title="POTD Day 13 — Exoplanet Transit Contact Geometry")
    cx, cy, Rs = 295.0, 232.0, 145.0
    Rp = 20.0  # slightly enlarged from 0.09*Rs for crisp contact diagram clarity
    b_px = 72.0  # schematic impact parameter b
    yc = cy - b_px

    c.circle(cx, cy, Rs, stroke="amber", fill="gold_fill", width=2.3, fill_opacity=0.32, layer="fills")
    c.dashed((cx - Rs - 78.0, yc), (cx + Rs + 78.0, yc), color="blue", width=1.6, dash="5,4")
    c.dashed((cx, cy - Rs - 18.0), (cx, cy + Rs + 18.0), color="muted", width=1.3, dash="4,4", layer="back")

    # Exact 4 contact points along chord y = cy - b_px
    dx_ext = math.sqrt((Rs + Rp) ** 2 - b_px ** 2)
    dx_int = math.sqrt((Rs - Rp) ** 2 - b_px ** 2)
    contacts = [
        (cx - dx_ext, "t_1", (-4, -30)),
        (cx - dx_int, "t_2", (0, 34)),
        (cx + dx_int, "t_3", (0, 34)),
        (cx + dx_ext, "t_4", (4, -30)),
    ]
    for px, lbl, off in contacts:
        c.circle(px, yc, Rp, stroke="blue", fill="sky", width=1.9, fill_opacity=0.35, layer="main")
        c.label(px + off[0], yc + off[1], lbl, color="blue", size=13.5, math=True, anchor="middle")

    # Impact parameter b bracket & stellar radius R_*
    c.vector((cx, cy), (cx, yc), color="crimson", width=2.0, double_arrow=True)
    c.label(cx + 12.0, 0.5 * (cy + yc) + 4.0, "b R_\\star", color="crimson", size=13.0, math=True, anchor="start")
    c.vector((cx, cy), (cx + Rs * math.cos(math.radians(-35)), cy - Rs * math.sin(math.radians(-35))), color="ink", width=1.9, label="R_\\star", label_pos=0.55, label_offset=(12, -8))

    # T_14 bracket at bottom
    c.vector((cx - dx_ext, cy + Rs + 34.0), (cx + dx_ext, cy + Rs + 34.0), color="teal", width=1.8, double_arrow=True)
    c.label(cx, cy + Rs + 24.0, "T_{14} = 4.03 h   (ingress T_{12} = 0.433 h)", color="teal", size=12.2, math=True, anchor="middle")

    info_card(c, 588.0, 76.0, 286.0, "Transit & RV Observables", [
        ("Host star:", "M_\\star = M_\\odot,  R_\\star = R_\\odot"),
        ("Transit depth:", "\\Delta F / F = 0.81%"),
        ("Durations:", "T_{14} = 4.03 h,  T_{12} = 0.433 h"),
        ("Period & RV amp.:", "P = 12.0 d,  K = 40.0 m/s"),
    ], row_h=54.0, eq_size=12.6)
    return c


def potd_d13_sol() -> GGBCanvas:
    c = GGBCanvas(width=960, height=470, theme="ggb_match", title="POTD Day 13 Solution — Solved Transit Chord & Trapezoidal Light Curve")

    # Panel A: Solved scaled stellar disk (k = 0.0900, b = 0.500, i = 88.70 deg)
    cx, cy, Rs = 218.0, 225.0, 128.0
    c.label(cx, 38.0, "Exact Transit Chord (b = 0.500, k = 0.090)", color="black", size=13.8, bold=True, anchor="middle", halo=False)
    c.circle(cx, cy, Rs, stroke="amber", fill="gold_fill", width=2.2, fill_opacity=0.30, layer="fills")
    yc = cy - 0.500 * Rs
    Rp = 0.0900 * Rs
    c.dashed((cx - Rs - 36.0, yc), (cx + Rs + 36.0, yc), color="blue", width=1.8, dash="5,4")
    c.circle(cx, yc, Rp, stroke="blue", fill="blue", width=1.4, fill_opacity=0.85, layer="main")
    c.vector((cx, cy), (cx, yc), color="crimson", width=1.9, double_arrow=True)
    c.label(cx + 12.0, 0.5 * (cy + yc) + 4.0, "b = 0.500", color="crimson", size=12.2, math=True, anchor="start")
    c.label(cx, 382.0, "R_p = 0.876 R_J,   M_p = 0.453 M_J", color="blue", size=12.2, math=True, anchor="middle")
    c.label(cx, 408.0, "a = 0.1028 AU (22.1 R_\\odot),  i = 88.70°", color="ink", size=12.0, math=True, anchor="middle")
    c.label(cx, 434.0, "\\rho_p = 0.836 g/cm^3  (0.590 \\rho_\\odot)", color="teal", size=12.0, math=True, anchor="middle")

    # Panel B: Exact computed trapezoidal transit light curve
    p2 = Plot2D(
        c, rect=(522, 56, 402, 345),
        xlim=(-3.2, 3.2), ylim=(0.989, 1.0025),
        xlabel="Time from Mid-Transit  t  (hours)", ylabel="Normalized Stellar Flux  F / F_0",
        title="Exact Transit Light Curve (\\Delta F / F = 0.81%)",
        xticks=[-3, -2, -1, 0, 1, 2, 3], yticks=[0.990, 0.994, 0.998, 1.000],
        x_math=True, y_math=True,
    )
    t14, t12 = 4.03, 0.433
    t_ext = t14 / 2.0        # 2.015 h
    t_int = t_ext - t12      # 1.582 h
    ts = [-3.2, -t_ext, -t_int, t_int, t_ext, 3.2]
    fs = [1.0, 1.0, 1.0 - 0.0081, 1.0 - 0.0081, 1.0, 1.0]
    p2.fill_between([-t_ext, -t_int, t_int, t_ext], [1.0, 1.0, 1.0, 1.0], [1.0, 0.9919, 0.9919, 1.0], fill="blue", fill_opacity=0.12)
    p2.curve(ts, fs, color="blue", width=2.5)
    p2.hline(0.9919, color="crimson", dash="4,4", width=1.3, label="F/F_0 = 0.9919 (-0.81%)", label_x_frac=0.97, dy=15, math_label=True)
    for tx_v, lbl, off in [(-t_ext, "t_1", (-8, -12)), (-t_int, "t_2", (10, 14)), (t_int, "t_3", (-10, 14)), (t_ext, "t_4", (8, -12))]:
        yv = 1.0 if lbl in ("t_1", "t_4") else 0.9919
        p2.marker(tx_v, yv, label=lbl, color="crimson", r=4.0, offset=off, math_label=True, label_size=11.5)
    # T14 duration arrow inside transit dip
    c.vector(p2.pt(-t_ext, 0.9960), p2.pt(t_ext, 0.9960), color="teal", width=1.8, double_arrow=True)
    c.label(p2.tx(0.0), p2.ty(0.9968), "T_{14} = 4.03 h", color="teal", size=12.0, math=True, anchor="middle")
    return c


# ===========================================================================
# DAY 14 — potd_2026_11_01 — Fate of MiAstroONF27 (T12, Bucket C)
# ===========================================================================

def potd_d14_desc() -> GGBCanvas:
    c = GGBCanvas(width=880, height=450, theme="ggb_match", title="POTD Day 14 — Newtonian Expanding Matter-Dominated Sphere")
    cx, cy, R = 305.0, 232.0, 148.0
    c.circle(cx, cy, R, stroke="blue", fill="sky", width=2.2, fill_opacity=0.16, layer="fills")
    c.point(cx, cy, label="O", color="black", r=4.0, offset=(-14, 14), avoid_collisions=False)

    # Interior mass points (homogeneous dust)
    for ang_d, frac in [(25, 0.45), (115, 0.58), (210, 0.50), (310, 0.62), (165, 0.30), (65, 0.72)]:
        a = math.radians(ang_d)
        c.point(cx + frac * R * math.cos(a), cy - frac * R * math.sin(a), color="muted", r=2.6, avoid_collisions=False)

    # Test galaxy MiAstroONF27 on surface at 35 deg with radial expansion velocity v = HR and inward gravity
    ang = math.radians(35.0)
    gx, gy = cx + R * math.cos(ang), cy - R * math.sin(ang)
    u_r = (math.cos(ang), -math.sin(ang))
    c.segment((cx, cy), (gx, gy), color="ink", width=1.9)
    c.label(cx + 0.5 * R * u_r[0] - 10, cy + 0.5 * R * u_r[1] - 10, "R(t)", color="black", size=14.0, math=True, anchor="end")
    c.vector((gx, gy), (gx + 76 * u_r[0], gy + 76 * u_r[1]), color="crimson", width=2.4, label="v = H R", label_pos=0.92, label_offset=(10, -8))
    c.vector((gx, gy), (gx - 56 * u_r[0], gy - 56 * u_r[1]), color="teal", width=2.1, label="F_g", label_pos=0.75, label_offset=(12, 12))
    c.point(gx, gy, label="Test galaxy m", color="crimson", r=5.2, offset=(12, 16), avoid_collisions=False)
    c.label(cx, cy + 86.0, "Uniform mass M, density \\rho", color="blue", size=12.8, math=True, anchor="middle")

    info_card(c, 588.0, 102.0, 266.0, "Cosmological Model", [
        ("Expansion law:", "v = \\dot{R} = H R"),
        ("Cosmological const.:", "\\Lambda = 0  (\\text{matter only})"),
        ("Enclosed mass:", "M = (4\\pi/3) R^3 \\rho"),
    ], row_h=56.0, eq_size=12.8)
    return c


def potd_d14_sol() -> GGBCanvas:
    c = GGBCanvas(width=940, height=465, theme="ggb_match", title="POTD Day 14 Solution — Exact Matter-Dominated Friedmann Scale Factor")

    p1 = Plot2D(
        c, rect=(82, 56, 488, 345),
        xlim=(-1.1, 2.2), ylim=(0.0, 2.5),
        xlabel="Normalized Cosmic Time  H_0 (t - t_0)", ylabel="Scale Factor  a(t) = R(t) / R_0",
        title="Matter-Only Friedmann Trajectories (\\Lambda = 0)",
        xticks=[-1.0, -0.5, 0.0, 0.5, 1.0, 1.5, 2.0], yticks=[0.0, 0.5, 1.0, 1.5, 2.0, 2.5],
        x_math=True, y_math=True,
    )
    # 1. Flat critical Einstein-de Sitter (Omega_m = 1): H0*t0 = 2/3, a = (1 + 1.5*tau)^(2/3)
    tau_flat = np.linspace(-2.0 / 3.0, 2.2, 80)
    a_flat = np.maximum(0.0, 1.0 + 1.5 * tau_flat) ** (2.0 / 3.0)

    # 2. Closed recollapsing (Omega_m = 2.0): parametric a = (Om/(2(Om-1)))*(1 - cos eta), H0*t = (Om/(2(Om-1)^1.5))*(eta - sin eta)
    Om_c = 2.0
    eta0_c = math.acos(1.0 - 2.0 * (Om_c - 1.0) / Om_c)  # pi/2
    t0_c = (Om_c / (2.0 * (Om_c - 1.0) ** 1.5)) * (eta0_c - math.sin(eta0_c))
    etas_c = np.linspace(0.0, 2.0 * math.pi, 90)
    a_closed = (Om_c / (2.0 * (Om_c - 1.0))) * (1.0 - np.cos(etas_c))
    tau_closed = (Om_c / (2.0 * (Om_c - 1.0) ** 1.5)) * (etas_c - np.sin(etas_c)) - t0_c

    # 3. Open unbound (Omega_m = 0.3): parametric a = (Om/(2(1-Om)))*(cosh psi - 1), H0*t = (Om/(2(1-Om)^1.5))*(sinh psi - psi)
    Om_o = 0.3
    psi0_o = math.acosh(1.0 + 2.0 * (1.0 - Om_o) / Om_o)
    t0_o = (Om_o / (2.0 * (1.0 - Om_o) ** 1.5)) * (math.sinh(psi0_o) - psi0_o)
    psis_o = np.linspace(0.0, 3.3, 80)
    a_open = (Om_o / (2.0 * (1.0 - Om_o))) * (np.cosh(psis_o) - 1.0)
    tau_open = (Om_o / (2.0 * (1.0 - Om_o) ** 1.5)) * (np.sinh(psis_o) - psis_o) - t0_o

    p1.curve(tau_open, a_open, color="teal", width=2.4)
    p1.curve(tau_flat, a_flat, color="blue", width=2.5)
    p1.curve(tau_closed, a_closed, color="crimson", width=2.4)
    p1.vline(0.0, color="muted", dash="4,4", width=1.3)
    p1.marker(0.0, 1.0, label="Today (t_0, a=1)", color="black", r=4.8, offset=(-12, -14), math_label=True, label_size=11.5)
    c.label(p1.tx(1.18), p1.ty(2.34), "Open (E > 0)", color="teal", size=11.8, anchor="middle")
    c.label(p1.tx(1.92), p1.ty(1.58), "Flat (E = 0)", color="blue", size=11.8, anchor="end")
    c.label(p1.tx(1.68), p1.ty(0.95), "Closed (E < 0)", color="crimson", size=11.8, anchor="start")
    c.legend(98, 72, [("Open (\\Omega_m = 0.3)", "teal", None), ("Critical (\\Omega_m = 1.0)", "blue", None), ("Closed (\\Omega_m = 2.0)", "crimson", None)], width=178, font_size=11.0)

    info_card(c, 594.0, 62.0, 320.0, "Newtonian Friedmann Criteria", [
        ("Critical mass (E = 0):", "M_c = H^2 R^3 / (2G)"),
        ("Critical density:", "\\rho_c = 3 H^2 / (8\\pi G)"),
        ("Density parameter:", "\\Omega_m = \\rho / \\rho_c"),
        ("Deceleration (\\Lambda = 0):", "q_0 = \\Omega_m / 2"),
        ("Age (flat EdS):", "t_0 = 2 / (3 H_0)"),
    ], row_h=56.0, eq_size=12.6)
    return c


# ===========================================================================
# DAY 15 — potd_2026_11_02 — Hydrostatic Balance & Virial Temp (T5, C, _sol)
# ===========================================================================

def potd_d15_sol() -> GGBCanvas:
    c = GGBCanvas(width=960, height=470, theme="ggb_match", title="POTD Day 15 Solution — Uniform-Density Hydrostatic Balance & Virial Profile")

    # Panel A: Spherical mass shell force balance
    cx, cy, Rs = 225.0, 228.0, 142.0
    c.label(cx, 38.0, "Hydrostatic Equilibrium of Mass Shell dr", color="black", size=14.0, bold=True, anchor="middle", halo=False)
    c.circle(cx, cy, Rs, stroke="amber", fill="gold_fill", width=2.2, fill_opacity=0.22, layer="fills")
    c.circle(cx, cy, 86.0, stroke="blue", fill="sky", width=1.8, fill_opacity=0.14, layer="fills")
    c.circle(cx, cy, 72.0, stroke="blue", fill="bg", width=1.6, fill_opacity=0.70, layer="fills")
    c.point(cx, cy, color="black", r=3.5)

    # Force arrows on shell element at top-right (30 deg)
    ang = math.radians(30.0)
    u = np.array([math.cos(ang), -math.sin(ang)])
    p_in = (cx + 72.0 * u[0], cy + 72.0 * u[1])
    p_out = (cx + 86.0 * u[0], cy + 86.0 * u[1])
    c.vector(p_in, (p_in[0] + 40 * u[0], p_in[1] + 40 * u[1]), color="teal", width=2.1, label="P(r)A", label_pos=0.88, label_offset=(16, 12), label_size=11.6)
    c.vector((p_out[0] + 44 * u[0], p_out[1] + 44 * u[1]), p_out, color="crimson", width=2.1, label="P(r+dr)A + g dm", label_pos=0.05, label_offset=(-4, -18), label_size=11.0)
    c.vector((cx, cy), (cx - Rs, cy), color="ink", width=1.7, label="R = 1.20 R_\\odot", label_pos=0.52, label_offset=(0, -14), label_size=12.0)

    c.label(cx, 396.0, "\\rho_0 = 1224 kg/m^3,   U_g = -4.27 \\times 10^{41} J", color="ink", size=11.8, math=True, anchor="middle")
    c.label(cx, 422.0, "P_c = 1.46 \\times 10^{14} Pa  (1.44 \\times 10^9 atm)", color="blue", size=11.8, math=True, anchor="middle")

    # Panel B: Exact parabolic interior profile P(r)/Pc = T(r)/Tc = 1 - (r/R)^2
    p2 = Plot2D(
        c, rect=(525, 56, 398, 345),
        xlim=(0.0, 1.0), ylim=(0.0, 1.12),
        xlabel="Normalized Radius  r / R", ylabel="Normalized Profile  P(r)/P_c = T(r)/T_c",
        title="Exact Parabolic Interior Profile (1.50 M_\\odot)",
        xticks=[0.0, 0.2, 0.4, 0.6, 0.8, 1.0], yticks=[0.0, 0.2, 0.4, 0.6, 0.8, 1.0],
        x_math=True, y_math=True,
    )
    x = np.linspace(0.0, 1.0, 72)
    y = 1.0 - x ** 2
    p2.fill_between(x, y, 0.0, fill="blue", fill_opacity=0.10)
    p2.curve(x, y, color="blue", width=2.6)
    p2.hline(0.40, color="crimson", dash="6,4", width=1.8, label="Virial mean T_{vir} = (2/5)T_c = 2.89 MK", label_x_frac=0.45, anchor="middle", dy=16, math_label=True)
    p2.marker(0.0, 1.0, label="Core: T_c = 7.23 MK", color="blue", r=4.8, offset=(12, -4), math_label=True, label_size=11.8)
    p2.marker(math.sqrt(0.6), 0.40, color="crimson", r=4.2)
    return c


# ===========================================================================
# DAY 16 — potd_2026_11_03 — Flat Rotation Curve & DM Halo (T10, C, _sol)
# ===========================================================================

def potd_d16_sol() -> GGBCanvas:
    c = GGBCanvas(width=960, height=470, theme="ggb_match", title="POTD Day 16 Solution — Flat Galactic Rotation Curve & Isothermal DM Halo")

    # Panel A: Flat rotation curve vs Keplerian falloff
    p1 = Plot2D(
        c, rect=(74, 56, 382, 345),
        xlim=(0.0, 32.0), ylim=(0.0, 280.0),
        xlabel="Galactocentric Radius  r  (kpc)", ylabel="Circular Speed  v_c(r)  (km/s)",
        title="Flat HI 21-cm Curve vs. Keplerian Falloff",
        xticks=[0, 8, 16, 24, 30], yticks=[0, 50, 100, 150, 200, 250],
        x_math=True, y_math=True,
    )
    r_flat = np.linspace(4.0, 30.0, 64)
    r_in = np.linspace(0.0, 4.0, 24)
    v_in = 220.0 * np.sqrt(r_in / 4.0)
    v_kep = 220.0 * np.sqrt(4.0 / r_flat)
    p1.curve(r_in, v_in, color="blue", width=2.2, dash="4,4")
    p1.curve(r_flat, np.full_like(r_flat, 220.0), color="blue", width=2.6)
    p1.curve(r_flat, v_kep, color="muted", width=2.0, dash="6,4")
    p1.vline(8.0, color="teal", dash="3,3", width=1.3)
    p1.marker(8.0, 220.0, label="R_0 = 8 kpc (P = 223 Myr)", color="crimson", r=4.6, offset=(10, -16), math_label=True, label_size=11.2)
    c.legend(224, 304, [("Observed flat (220 km/s)", "blue", None), ("Keplerian (r^{-1/2})", "muted", "6,4")], width=218, font_size=11.0)
    c.label(265.0, 384.0, "Oort: A = +13.75, B = -13.75 km/s/kpc", color="teal", size=11.2, math=True, anchor="middle")

    # Panel B: Enclosed mass M(<r) = v_c^2 r / G in units of 10^11 Msun
    p2 = Plot2D(
        c, rect=(548, 56, 376, 345),
        xlim=(0.0, 32.0), ylim=(0.0, 3.6),
        xlabel="Galactocentric Radius  r  (kpc)", ylabel="Enclosed Mass  M(<r)  (10^{11} M_\\odot)",
        title="Linear Mass Growth  M(<r) \\propto r  (\\rho \\propto r^{-2})",
        xticks=[0, 8, 16, 25, 30], yticks=[0, 1, 2, 3],
        x_math=True, y_math=True,
    )
    rs = np.linspace(0.0, 30.0, 60)
    M_11 = (0.900 / 8.0) * rs  # 0.900e11 Msun at 8 kpc -> 2.8125e11 at 25 kpc
    p2.fill_between(rs, M_11, 0.0, fill="purple", fill_opacity=0.08)
    p2.curve(rs, M_11, color="crimson", width=2.5)
    p2.marker(8.0, 0.90, label="8 kpc: 0.90\\times 10^{11} M_\\odot", color="blue", r=4.5, offset=(12, 12), math_label=True, label_size=11.2)
    p2.marker(25.0, 2.81, label="25 kpc: 2.81\\times 10^{11} M_\\odot", color="crimson", r=4.8, offset=(-12, -16), math_label=True, label_size=11.2)
    c.label(736.0, 378.0, "DM fraction: 76.9%  |  \\rho(8 kpc) = 0.0140 M_\\odot/pc^3", color="purple", size=11.0, math=True, anchor="middle")
    return c


# ===========================================================================
# DAY 17 — potd_2026_11_04 — Hohmann Transfer & Roche Limit (T1, Bucket B)
# ===========================================================================

def potd_d17_desc() -> GGBCanvas:
    c = GGBCanvas(width=900, height=460, theme="ggb_match", title="POTD Day 17 — Hohmann Transfer to Ringed Gas Giant")
    fx, fy = 315.0, 232.0
    # Scaled slightly nonlinearly? No! Keep TRUE exact conic geometry with r1=36 px, r2=190 px (ratio 5.28 visual, exact focus!)
    # Wait: true 1 : 9.54 with r2 = 200 px -> r1 = 21 px! Let's use EXACT 1 : 9.54 ratio (r1 = 21.0 px, r2 = 200.3 px)!
    r1, r2 = 21.0, 200.3
    a_t = 0.5 * (r1 + r2)
    e_t = (r2 - r1) / (r2 + r1)  # EXACT 0.8102!!

    c.circle(fx, fy, r2, stroke="ink", width=2.0)
    c.circle(fx, fy, r1, stroke="teal", width=1.9)
    orb = Orbit2D(c, fx=fx, fy=fy, a=a_t, e=e_t, omega_deg=0.0)
    orb.draw(stroke="crimson", width=2.3, dash="4,4")
    c.dashed((fx - r2, fy), (fx + r2, fy), color="muted", width=1.3, dash="3,4", layer="back")

    c.body(fx, fy, 7.5, kind="sun", label="Sun", label_offset=(-18, -14), center_dot=False)
    p1 = orb.periapsis()
    p2 = orb.apoapsis()
    c.point(p1[0], p1[1], label="Earth (1.00 AU)", color="teal", r=4.2, offset=(12, -14), avoid_collisions=False, label_size=12.0)
    c.point(p2[0], p2[1], label="Ringed Giant (9.54 AU)", color="crimson", r=5.4, offset=(12, 18), avoid_collisions=False, label_size=12.0)
    c.label(fx - 85.0, fy - 120.0, "Hohmann Transfer Ellipse", color="crimson", size=12.8, anchor="middle")

    info_card(c, 578.0, 86.0, 296.0, "Mission & Planet Setup", [
        ("Departure circular orbit:", "r_1 = 1.00 AU"),
        ("Target circular orbit:", "r_2 = 9.54 AU"),
        ("Gas giant parameters:", "M_p = 5.68\\times 10^{26} kg"),
        ("Mean densities:", "\\rho_p = 687,  \\rho_m = 950 kg/m^3"),
    ], row_h=54.0, eq_size=12.5)
    return c


def potd_d17_sol() -> GGBCanvas:
    c = GGBCanvas(width=960, height=470, theme="ggb_match", title="POTD Day 17 Solution — Exact Hohmann Transfer & Planetary Roche Limits")

    # Panel A: Exact 1:9.54 Hohmann transfer ellipse (e = 0.8102) with exact Delta v1, Delta v2
    fx, fy = 268.0, 232.0
    c.label(235.0, 38.0, "Hohmann Transfer (a = 5.27 AU, e = 0.8102)", color="black", size=13.8, bold=True, anchor="middle", halo=False)
    r1, r2 = 18.0, 171.7
    a_t = 0.5 * (r1 + r2)
    e_t = (r2 - r1) / (r2 + r1)
    c.circle(fx, fy, r2, stroke="ink", width=1.8)
    c.circle(fx, fy, r1, stroke="teal", width=1.8)
    orb = Orbit2D(c, fx=fx, fy=fy, a=a_t, e=e_t, omega_deg=0.0)
    orb.draw(stroke="crimson", width=2.3, dash="4,4")
    p1 = orb.periapsis()
    p2 = orb.apoapsis()
    c.body(fx, fy, 6.5, kind="sun", center_dot=False)
    c.vector(p1, (p1[0], p1[1] - 68.0), color="crimson", width=2.2, label="\\Delta v_1 = 10.29", label_pos=0.92, label_offset=(10, 4), label_size=11.5)
    c.vector(p2, (p2[0], p2[1] + 54.0), color="blue", width=2.2, label="\\Delta v_2 = 5.44", label_pos=0.88, label_offset=(14, 14), label_size=11.5)
    c.point(p1[0], p1[1], color="teal", r=3.8)
    c.point(p2[0], p2[1], color="blue", r=4.4)
    c.label(235.0, 424.0, "t_{flight} = 6.05 yr  |  \\Delta v_{tot} = 15.73 km/s", color="crimson", size=12.2, math=True, anchor="middle")

    # Panel B: Ringed planet & exact rigid (1.131 Rp) vs fluid (2.190 Rp) Roche limits
    px, py = 708.0, 224.0
    Rp = 52.0
    c.label(px + 12.0, 38.0, "Rigid vs. Fluid Roche Limit (R_p = 58,220 km)", color="black", size=13.8, bold=True, anchor="middle", halo=False)
    c.circle(px, py, 2.190 * Rp, stroke="crimson", fill="gold_fill", width=2.2, dash="6,4", fill_opacity=0.22, layer="fills")
    c.circle(px, py, 1.131 * Rp, stroke="blue", fill="sky", width=1.8, dash="3,3", fill_opacity=0.14, layer="fills")
    c.circle(px, py, Rp, stroke="ink", fill="plane_fill", width=2.2, fill_opacity=0.82, layer="fills")
    c.label(px, py + 5.0, "Planet", color="black", size=12.5, bold=True, anchor="middle", halo=False)

    p_rg = (px + 1.131 * Rp * math.cos(math.radians(32)), py - 1.131 * Rp * math.sin(math.radians(32)))
    c.vector((px, py), p_rg, color="blue", width=1.9)
    c.label(px + 2.19 * Rp + 10.0, py - 58.0, "d_{rigid} = 1.13 R_p", color="blue", size=11.5, math=True, anchor="start")
    c.dotted(p_rg, (px + 2.19 * Rp + 6.0, py - 58.0), color="blue", width=1.1, dash="2,3")
    p_fl = (px + 2.190 * Rp * math.cos(math.radians(-30)), py - 2.190 * Rp * math.sin(math.radians(-30)))
    c.vector((px, py), p_fl, color="crimson", width=2.0)
    c.label(p_fl[0] + 10.0, p_fl[1] + 6.0, "d_{fluid} = 2.19 R_p", color="crimson", size=11.6, math=True, anchor="start")
    c.label(px, 392.0, "Fluid Roche: 127,500 km  (P_{Roche} = 12.91 h)", color="crimson", size=12.0, math=True, anchor="middle")
    c.label(px, 418.0, "Icy moons shred inside 2.19 R_p \\implies ring system", color="ink", size=11.8, math=True, anchor="middle")
    return c


# ===========================================================================
# DAY 18 — potd_2026_11_05 — Feeding a Quasar (T11, Bucket B, _sol only)
# ===========================================================================

def potd_d18_sol() -> GGBCanvas:
    c = GGBCanvas(width=960, height=470, theme="ggb_match", title="POTD Day 18 Solution — Eddington Balance & Salpeter Quasar Growth")

    # Panel A: SMBH Eddington radiation-vs-gravity force balance schematic
    cx, cy = 225.0, 215.0
    c.label(cx, 38.0, "Eddington Force Balance (M_{BH} = 3\\times 10^8 M_\\odot)", color="black", size=13.5, bold=True, anchor="middle", halo=False)
    # Accretion disk ellipse & SMBH
    c.ellipse(cx, cy, 132.0, 32.0, stroke="amber", fill="gold_fill", width=2.0, fill_opacity=0.35, layer="fills")
    c.body(cx, cy, 24.0, kind="bh", label=None)
    c.label(cx, cy + 46.0, "R_S = 5.92 AU", color="black", size=12.0, math=True, anchor="middle")

    # Electron-proton pair at distance r above disk experiencing F_rad (out) vs F_g (in)
    ep = (cx + 96.0, cy - 88.0)
    u = np.array([96.0, -88.0]); u /= np.linalg.norm(u)
    c.dashed((cx, cy), ep, color="muted", width=1.4, dash="4,4")
    c.vector(ep, (ep[0] + 62 * u[0], ep[1] + 62 * u[1]), color="crimson", width=2.4, label="F_{rad} = \\sigma_T L / (4\\pi r^2 c)", label_pos=0.92, label_offset=(-24, -14), label_size=11.2)
    c.vector(ep, (ep[0] - 58 * u[0], ep[1] - 58 * u[1]), color="blue", width=2.4, label="F_g = G M m_p / r^2", label_pos=0.88, label_offset=(12, 10), label_size=11.2)
    c.point(ep[0], ep[1], label="e^- + p^+", color="teal", r=4.8, offset=(-14, 14), math_label=True, avoid_collisions=False, label_size=11.5)

    c.label(cx, 354.0, "L_{Edd} = 9.86\\times 10^{12} L_\\odot  (L = 0.40 L_{Edd})", color="crimson", size=12.0, math=True, anchor="middle")
    c.label(cx, 382.0, "\\dot{M} = 2.67 M_\\odot/yr   (\\eta = 0.10)", color="blue", size=12.0, math=True, anchor="middle")
    c.label(cx, 410.0, "Disk T_{eff} = 1.11\\times 10^5 K  (UV peak)", color="purple", size=11.8, math=True, anchor="middle")

    # Panel B: Exact Salpeter exponential SMBH growth curve (t_S = 45 Myr at Eddington -> t_grow = t_S / 0.40 = 112.5 Myr)
    p2 = Plot2D(
        c, rect=(535, 56, 388, 345),
        xlim=(0.0, 250.0), ylim=(1.0, 100.0),
        ylog=True,
        xlabel="Accretion Time  t  (Myr)", ylabel="Black-Hole Mass  M(t) / M_0",
        title="Salpeter Exponential Growth (\\eta = 0.10)",
        xticks=[0, 50, 100, 150, 200, 250], yticks=[1, 10, 100],
        x_math=True, y_math=True,
    )
    ts = np.linspace(0.0, 250.0, 72)
    t_salp = 45.1  # Myr for eta/(1-eta) = 1/9 -> (eta/(1-eta)) * 450 Myr ~ 50 Myr; at L=0.4 L_Edd: t_e = 112.5 Myr
    p2.curve(ts, np.exp(ts / 50.0), color="muted", width=1.9, dash="6,4")
    p2.curve(ts, np.exp(ts / 125.0), color="blue", width=2.5)
    p2.marker(125.0, math.e, label="e-folding (125 Myr)", color="blue", r=4.6, offset=(10, 14), label_size=11.5)
    p2.marker(50.0, math.e, label="Eddington (50 Myr)", color="muted", r=4.2, offset=(12, -16), label_size=11.2)
    c.legend(552, 72, [("Quasar (0.40 L_{Edd})", "blue", None), ("Full Eddington (1.0)", "muted", "6,4")], width=188, font_size=11.2)
    return c


# ===========================================================================
# DAY 19 — potd_2026_11_06 — Strömgren Sphere & Jeans Collapse (T6, Bucket B)
# ===========================================================================

def potd_d19_desc() -> GGBCanvas:
    c = GGBCanvas(width=880, height=450, theme="ggb_match", title="POTD Day 19 — Strömgren H II Sphere Inside Cold Neutral Cloud")
    cx, cy = 305.0, 228.0
    c.circle(cx, cy, 178.0, stroke="muted", fill="plane_fill", width=1.8, dash="6,4", fill_opacity=0.22, layer="fills")
    c.circle(cx, cy, 108.0, stroke="crimson", fill="crimson", width=2.3, fill_opacity=0.14, layer="fills")
    c.body(cx, cy, 12.0, kind="ns", label="O5 Star", label_offset=(0, 26), center_dot=True)

    # Ionizing UV photon rays from O5 star
    for ang_d in (25, 115, 205, 295):
        a = math.radians(ang_d)
        c.vector((cx + 18 * math.cos(a), cy - 18 * math.sin(a)), (cx + 88 * math.cos(a), cy - 88 * math.sin(a)), color="purple", width=1.6, dash="4,3")
    c.vector((cx, cy), (cx + 108.0, cy), color="crimson", width=2.1, label="R_{St}", label_pos=0.58, label_offset=(0, -14), label_size=14.0)
    c.label(cx, cy - 72.0, "Ionized H II (10^4 K)", color="crimson", size=12.5, math=True, anchor="middle")
    c.label(cx, cy - 142.0, "Neutral H I Cloud (50 K)", color="ink", size=12.8, anchor="middle")

    info_card(c, 576.0, 86.0, 278.0, "Cloud & Star Parameters", [
        ("Lyman-continuum rate:", "N_{Ly} = 3.50\\times 10^{49} s^{-1}"),
        ("Ambient H density:", "n_H = 200 cm^{-3}"),
        ("Cold cloud temperature:", "T_{cloud} = 50.0 K"),
        ("Case-B recombination:", "\\alpha_B = 2.60\\times 10^{-13} cm^3/s"),
    ], row_h=54.0, eq_size=12.4)
    return c


def potd_d19_sol() -> GGBCanvas:
    c = GGBCanvas(width=960, height=470, theme="ggb_match", title="POTD Day 19 Solution — Strömgren Radius, 400x Pressure Jump & Jeans Mass")

    # Panel A: Pressure jump & ionization equilibrium diagram
    cx, cy = 225.0, 224.0
    c.label(cx, 38.0, "400\\times Overpressure & Ionization Balance", color="black", size=13.8, bold=True, anchor="middle", halo=False)
    c.circle(cx, cy, 138.0, stroke="muted", fill="plane_fill", width=1.6, dash="5,4", fill_opacity=0.22, layer="fills")
    c.circle(cx, cy, 86.0, stroke="crimson", fill="crimson", width=2.3, fill_opacity=0.14, layer="fills")
    c.body(cx, cy, 9.0, kind="ns", center_dot=True)
    for ang_d in (0, 90, 180, 270):
        a = math.radians(ang_d)
        c.vector((cx + 86 * math.cos(a), cy - 86 * math.sin(a)), (cx + 124 * math.cos(a), cy - 124 * math.sin(a)), color="crimson", width=2.0)
    c.label(cx, cy - 42.0, "R_{St} = 3.01 pc", color="crimson", size=12.5, math=True, anchor="middle")
    c.label(cx, cy + 48.0, "P_{HII}/P_{HI} = 400", color="blue", size=12.2, math=True, anchor="middle")
    c.label(cx, 390.0, "t_{rec} = 609 yr  |  c_s = 642 m/s", color="ink", size=12.0, math=True, anchor="middle")
    c.label(cx, 418.0, "Free-fall time: t_{ff} = 3.64 Myr", color="teal", size=12.0, math=True, anchor="middle")

    # Panel B: Enclosed gas mass M(R) vs Jeans Mass M_J = 1230 Msun
    p2 = Plot2D(
        c, rect=(535, 56, 388, 345),
        xlim=(0.8, 8.0), ylim=(10.0, 2.0e4),
        xlog=True, ylog=True,
        xlabel="Cloud Radius  R  (pc)", ylabel="Enclosed Gas Mass  M(R)  (M_\\odot)",
        title="Strömgren Mass vs. Jeans Instability Threshold",
        xticks=[1.0, 2.0, 3.0, 5.0, 8.0], yticks=[10.0, 100.0, 1000.0, 10000.0],
        x_math=True, y_math=True,
    )
    rs = np.logspace(math.log10(0.85), math.log10(7.5), 64)
    # M(3.01 pc) = 566 Msun -> M(R) = 566 * (R/3.01)^3
    ms = 566.0 * (rs / 3.01) ** 3
    p2.curve(rs, ms, color="blue", width=2.5)
    p2.hline(1230.0, color="crimson", dash="6,4", width=1.9, label="Jeans Mass M_J = 1230 M_\\odot", label_x_frac=0.97, dy=-7, math_label=True)
    p2.marker(3.01, 566.0, label="H II sphere (3.01 pc, 566 M_\\odot)", color="teal", r=4.8, offset=(12, 22), math_label=True, label_size=10.8)
    r_j = 3.01 * (1230.0 / 566.0) ** (1.0 / 3.0)
    p2.marker(r_j, 1230.0, label="Collapse R_J = 3.90 pc", color="crimson", r=4.6, offset=(-12, -18), math_label=True, label_size=11.0)
    return c


# ===========================================================================
# DAY 20 — potd_2026_11_07 — Designing a Cassegrain Observatory (T3, C)
# ===========================================================================

def potd_d20_desc() -> GGBCanvas:
    c = GGBCanvas(width=900, height=450, theme="ggb_match", title="POTD Day 20 — Classical Cassegrain Reflecting Telescope Optics")
    y0 = 225.0
    x_prim = 495.0
    x_sec = 215.0
    x_foc = 575.0
    Rp = 128.0    # primary half-height (D = 0.800 m)
    Rs = 32.0     # secondary half-height (d_sec = 0.200 m = 0.25 * D)
    hole = 22.0   # central perforation half-height

    c.dashed((60.0, y0), (610.0, y0), color="muted", width=1.4, dash="6,4", layer="back")

    # Concave parabolic primary mirror (upper & lower halves around central hole)
    ys_u = np.linspace(hole, Rp, 30)
    p_upper = [(x_prim - 0.0012 * y ** 2, y0 - y) for y in ys_u]
    p_lower = [(x_prim - 0.0012 * y ** 2, y0 + y) for y in ys_u]
    c.polyline(p_upper, stroke="blue", width=4.0)
    c.polyline(p_lower, stroke="blue", width=4.0)

    # Convex secondary mirror
    ys_s = np.linspace(-Rs, Rs, 24)
    sec_pts = [(x_sec + 0.003 * y ** 2, y0 + y) for y in ys_s]
    c.polyline(sec_pts, stroke="teal", width=3.8)

    # Exact incoming parallel marginal rays reflecting primary -> secondary -> Cassegrain focus behind primary!
    for sgn in (-1.0, 1.0):
        y_in = sgn * 102.0
        x_hit1 = x_prim - 0.0012 * (102.0 ** 2)
        y_hit2 = sgn * 26.0
        x_hit2 = x_sec + 0.003 * (26.0 ** 2)
        c.vector((75.0, y0 + y_in), (x_hit1, y0 + y_in), color="crimson", width=1.8)
        c.segment((x_hit1, y0 + y_in), (x_hit2, y0 + y_hit2), color="crimson", width=1.8)
        c.segment((x_hit2, y0 + y_hit2), (x_foc, y0), color="crimson", width=1.8)

    c.point(x_foc, y0, label="CCD Focus (f/10)", color="crimson", r=4.6, offset=(-10, -24), avoid_collisions=False, label_size=12.0)
    c.label(x_prim - 4.0, y0 - Rp - 14.0, "Primary Mirror (D = 0.800 m)", color="blue", size=12.5, anchor="middle")
    c.label(x_sec, y0 - Rs - 18.0, "Secondary (d_{sec} = 0.200 m)", color="teal", size=12.0, math=False, anchor="middle")
    c.label(115.0, y0 - 116.0, "Starlight rays", color="crimson", size=12.0, anchor="middle")

    info_card(c, 622.0, 82.0, 252.0, "Observatory Specs", [
        ("Primary & focal ratio:", "D = 0.800 m,   f/10.0"),
        ("Secondary diameter:", "d_{sec} = 0.200 m"),
        ("CCD pixel & array:", "9.0 \\mu m,  4096\\times 4096"),
        ("Wavelength:", "\\lambda = 550 nm"),
    ], row_h=54.0, eq_size=12.6)
    return c


def potd_d20_sol() -> GGBCanvas:
    c = GGBCanvas(width=960, height=470, theme="ggb_match", title="POTD Day 20 Solution — Annular Collecting Aperture & CCD SNR Curve")

    # Panel A: Annular primary aperture pupil (D = 0.80 m, d_sec = 0.20 m -> 6.25% obstruction, A_eff = 0.471 m^2)
    cx, cy, Rp = 225.0, 215.0, 124.0
    c.label(cx, 38.0, "Annular Pupil (A_{eff} = 0.471 m^2, 6.25% loss)", color="black", size=13.5, bold=True, anchor="middle", halo=False)
    c.circle(cx, cy, Rp, stroke="blue", fill="sky", width=2.4, fill_opacity=0.28, layer="fills")
    c.circle(cx, cy, 0.25 * Rp, stroke="ink", fill="plane_fill", width=2.0, fill_opacity=0.88, layer="fills")
    # Spider vanes
    for ang_d in (0, 90, 180, 270):
        a = math.radians(ang_d)
        c.segment((cx + 0.25 * Rp * math.cos(a), cy - 0.25 * Rp * math.sin(a)), (cx + Rp * math.cos(a), cy - Rp * math.sin(a)), color="muted", width=1.4)
    c.label(cx, cy + 4.0, "0.20 m", color="black", size=10.5, anchor="middle", halo=False)
    c.vector((cx, cy), (cx + Rp * math.cos(math.radians(38)), cy - Rp * math.sin(math.radians(38))), color="blue", width=1.9, label="R = 0.40 m", label_pos=0.56, label_offset=(-8, -14), label_size=11.6)
    c.label(cx, 368.0, "Plate scale: 25.78''/mm (0.232''/px)", color="ink", size=11.8, math=True, anchor="middle")
    c.label(cx, 394.0, "Rayleigh \\theta_R = 0.173''  |  FOV = 15.84'", color="blue", size=11.8, math=True, anchor="middle")
    c.label(cx, 420.0, "Eyepiece: 320\\times (2.50 mm, TFOV 12.75')", color="teal", size=11.8, math=True, anchor="middle")

    # Panel B: Exact CCD SNR(t) vs exposure time t (0..600 s)
    p2 = Plot2D(
        c, rect=(535, 56, 388, 345),
        xlim=(0.0, 600.0), ylim=(0.0, 28.0),
        xlabel="Exposure Time  t  (s)", ylabel="Photometric Signal-to-Noise Ratio  SNR",
        title="Exact CCD Photometric SNR (n_{pix} = 25)",
        xticks=[0, 100, 200, 300, 400, 500, 600], yticks=[0, 5, 10, 15, 20, 25],
        x_math=True, y_math=True,
    )
    ts = np.linspace(1.0, 600.0, 90)
    S = 18.0 * ts
    N_tot = np.sqrt(S + 25.0 * (12.0 * ts + 0.050 * ts + 25.0))
    snr = S / N_tot
    snr_src = np.sqrt(S)  # photon-limited ideal
    p2.curve(ts, snr_src, color="muted", width=1.7, dash="5,4")
    p2.curve(ts, snr, color="crimson", width=2.6)
    p2.vline(300.0, color="teal", dash="4,4", width=1.3)
    snr_300 = float(np.interp(300.0, ts, snr))
    p2.marker(300.0, snr_300, label="t = 300 s: SNR = 17.4", color="crimson", r=4.8, offset=(12, 16), label_size=11.8)
    c.legend(552, 72, [("Full CCD SNR (sky+dark+RN)", "crimson", None), ("Source-only √(N_★ t)", "muted", "5,4")], width=215, font_size=11.0)
    return c


# ===========================================================================
# DAY 21 — potd_2026_11_08 — The MACHO Microlensing Event (T8, Bucket C)
# ===========================================================================

def potd_d21_desc() -> GGBCanvas:
    c = GGBCanvas(width=880, height=450, theme="ggb_match", title="POTD Day 21 — Sky-Plane Gravitational Microlensing Geometry")
    cx, cy, RE = 305.0, 232.0, 138.0
    c.circle(cx, cy, RE, stroke="blue", fill="sky", width=2.2, dash="6,4", fill_opacity=0.10, layer="fills")
    c.point(cx, cy, label="MACHO Lens (M)", color="black", r=5.2, offset=(0, 22), avoid_collisions=False)

    # Rectilinear source trajectory at impact parameter u_0 * R_E above lens
    u0_px = 42.0
    yt = cy - u0_px
    c.vector((cx - 190.0, yt), (cx + 190.0, yt), color="crimson", width=2.2, label="v_\\perp = 150 km/s", label_pos=0.22, label_offset=(0, -14), label_size=12.2)
    c.point(cx, yt, label="Closest approach (t = 0)", color="crimson", r=4.4, offset=(10, -16), avoid_collisions=False, label_size=11.8)
    c.vector((cx, cy), (cx, yt), color="teal", width=1.9, double_arrow=True)
    c.label(cx - 12.0, 0.5 * (cy + yt) + 4.0, "u_0 R_E", color="teal", size=12.5, math=True, anchor="end")
    c.vector((cx, cy), (cx + RE * math.cos(math.radians(-35)), cy - RE * math.sin(math.radians(-35))), color="blue", width=1.9, label="R_E", label_pos=0.58, label_offset=(10, -8))

    info_card(c, 580.0, 86.0, 274.0, "Microlensing Event Setup", [
        ("Lens mass:", "M = 0.50 M_\\odot"),
        ("Distances:", "D_L = 4.0 kpc,  D_S = 8.0 kpc"),
        ("Transverse velocity:", "v_\\perp = 150 km/s"),
        ("Impact parameter:", "u_0 = 0.20  (t = 0)"),
    ], row_h=54.0, eq_size=12.6)
    return c


def potd_d21_sol() -> GGBCanvas:
    c = GGBCanvas(width=960, height=470, theme="ggb_match", title="POTD Day 21 Solution — Exact Paczyński Microlensing Light Curve")

    # Panel A: Exact scaled lens-plane geometry (R_E = 2.85 AU, u0 = 0.20, u(A=2) = 0.5562)
    cx, cy, RE = 225.0, 224.0, 128.0
    c.label(cx, 38.0, "Lens Plane (R_E = 2.85 AU, t_E = 32.9 d)", color="black", size=13.5, bold=True, anchor="middle", halo=False)
    c.circle(cx, cy, RE, stroke="blue", fill="sky", width=2.2, dash="5,4", fill_opacity=0.10, layer="fills")
    c.circle(cx, cy, 0.5562 * RE, stroke="teal", fill="teal", width=1.6, dash="3,3", fill_opacity=0.10, layer="fills")
    yt = cy - 0.20 * RE
    c.vector((cx - 158.0, yt), (cx + 158.0, yt), color="crimson", width=2.2)
    dx_a2 = math.sqrt(0.5562 ** 2 - 0.20 ** 2) * RE
    c.point(cx - dx_a2, yt, color="teal", r=4.2)
    c.point(cx + dx_a2, yt, color="teal", r=4.2)
    c.point(cx, yt, label="u_0 = 0.20", color="crimson", r=4.4, offset=(0, -14), math_label=True, avoid_collisions=False, label_size=11.5)
    c.point(cx, cy, label="Lens", color="black", r=4.6, offset=(0, 18), avoid_collisions=False, label_size=11.8)
    c.label(cx, cy + 0.5562 * RE + 16.0, "A \\ge 2 zone (u \\le 0.556)", color="teal", size=11.5, math=True, anchor="middle")
    c.label(cx, 408.0, "A_{max} = 5.08  |  \\Delta t(A \\ge 2) = 34.2 d", color="crimson", size=12.0, math=True, anchor="middle")

    # Panel B: Exact Paczynski magnification curve A(t)
    p2 = Plot2D(
        c, rect=(530, 56, 394, 345),
        xlim=(-80.0, 80.0), ylim=(0.8, 5.6),
        xlabel="Time Relative to Peak  t  (days)", ylabel="Total Magnification  A(t)",
        title="Exact Paczyński Microlensing Light Curve",
        xticks=[-60, -30, 0, 30, 60], yticks=[1, 2, 3, 4, 5],
        x_math=True, y_math=True,
    )
    t_E = 32.95
    ts = np.linspace(-80.0, 80.0, 120)
    u = np.hypot(0.20, ts / t_E)
    A = (u ** 2 + 2.0) / (u * np.sqrt(u ** 2 + 4.0))
    mask2 = A >= 2.0
    p2.fill_between(ts[mask2], A[mask2], 2.0, fill="teal", fill_opacity=0.18)
    p2.hline(1.0, color="muted", dash="4,4", width=1.2)
    p2.hline(2.0, color="teal", dash="5,4", width=1.5, label="A = 2.0 threshold", label_x_frac=0.97, dy=-7, math_label=True)
    p2.curve(ts, A, color="crimson", width=2.5)
    p2.marker(0.0, float(np.max(A)), label="A_{max} = 5.08", color="crimson", r=4.8, offset=(12, 4), math_label=True, label_size=11.8)
    c.vector(p2.pt(-17.1, 2.0), p2.pt(17.1, 2.0), color="teal", width=1.8, double_arrow=True)
    c.label(p2.tx(0.0), p2.ty(1.52), "\\Delta t = 34.2 d", color="teal", size=11.8, math=True, anchor="middle")
    return c


# ===========================================================================
# DAY 22 — potd_2026_11_09 — Braking of the Crab Pulsar (T8, Bucket B)
# ===========================================================================

def potd_d22_desc() -> GGBCanvas:
    c = GGBCanvas(width=880, height=450, theme="ggb_match", title="POTD Day 22 — Oblique Magnetic Dipole Pulsar Geometry")
    cx, cy = 305.0, 232.0
    # Light cylinder vertical boundaries
    c.dashed((cx - 175.0, 52.0), (cx - 175.0, 412.0), color="muted", width=1.6, dash="6,4", layer="back")
    c.dashed((cx + 175.0, 52.0), (cx + 175.0, 412.0), color="muted", width=1.6, dash="6,4", layer="back")
    c.label(cx + 175.0, 46.0, "Light Cylinder R_{LC}", color="muted", size=11.8, math=True, anchor="middle")

    # Spin axis vertical + rotation arrow
    c.vector((cx, cy + 125.0), (cx, cy - 155.0), color="blue", width=2.2, label="\\vec{\\Omega}", label_pos=0.96, label_offset=(12, 4))
    c.arc(cx, cy - 110.0, 26.0, 195, 345, stroke="blue", width=1.8, arrow_end=True, small_arrow=True)

    # Oblique magnetic dipole axis tilted by alpha = 35 deg + dipole field loops
    alp = math.radians(35.0)
    u_m = np.array([math.sin(alp), -math.cos(alp)])
    u_p = np.array([math.cos(alp), math.sin(alp)])
    c.vector((cx - 125 * u_m[0], cy - 125 * u_m[1]), (cx + 145 * u_m[0], cy + 145 * u_m[1]), color="crimson", width=2.2, label="\\vec{B} (\\text{beam})", label_pos=0.96, label_offset=(12, -6))
    c.angle_arc((cx, cy), (cx, cy - 110.0), (cx + 110 * u_m[0], cy + 110 * u_m[1]), r=52.0, label="\\alpha", color="crimson", fill_opacity=0.18)

    # Dipole field lines r = r_max sin^2(theta) rotated by alpha
    th_d = np.linspace(0.18, math.pi - 0.18, 56)
    for r_max in (78.0, 128.0):
        for sgn in (-1.0, 1.0):
            rr = r_max * np.sin(th_d) ** 2
            pts = []
            for r_v, t_v in zip(rr, th_d):
                z_m = r_v * math.cos(t_v)
                x_m = sgn * r_v * math.sin(t_v)
                pts.append((cx + z_m * u_m[0] + x_m * u_p[0], cy + z_m * u_m[1] + x_m * u_p[1]))
            c.polyline(pts, stroke="teal", width=1.6, dash="4,3" if r_max > 100 else None)

    c.body(cx, cy, 18.0, kind="ns", label=None, center_dot=False)
    c.label(cx - 26.0, cy + 26.0, "NS (R=10 km)", color="blue", size=11.8, anchor="end")

    info_card(c, 578.0, 82.0, 276.0, "Crab Pulsar Observables", [
        ("Mass & radius:", "M = 1.40 M_\\odot,  R = 10.0 km"),
        ("Period (2026):", "P = 33.1 ms"),
        ("Spin-down rate:", "\\dot{P} = 4.21\\times 10^{-13} s/s"),
        ("Supernova year:", "1054 AD  (t = 972 yr)"),
    ], row_h=54.0, eq_size=12.6)
    return c


def potd_d22_sol() -> GGBCanvas:
    c = GGBCanvas(width=940, height=465, theme="ggb_match", title="POTD Day 22 Solution — Magneto-Dipole Spin-Down & Birth Period")

    p1 = Plot2D(
        c, rect=(78, 56, 488, 345),
        xlim=(-300.0, 1250.0), ylim=(0.0, 40.0),
        xlabel="Time Since SN 1054 AD  t  (years)", ylabel="Rotation Period  P(t)  (ms)",
        title="n = 3 Magnetic-Dipole Spin-Down: P^2(t) = P_0^2 + 2 P \\dot{P} t",
        xticks=[-250, 0, 250, 500, 750, 1000, 1250], yticks=[0, 10, 20, 30, 40],
        x_math=True, y_math=True,
    )
    P_now = 33.1  # ms
    tau_c = 1245.7  # yr
    t_now = 972.0   # yr
    P0 = P_now * math.sqrt(1.0 - t_now / tau_c)  # 15.51 ms
    slope_2PPdot = P_now ** 2 / tau_c  # ms^2 / yr

    t_real = np.linspace(0.0, 1200.0, 80)
    P_real = np.sqrt(P0 ** 2 + slope_2PPdot * t_real)
    t_naive = np.linspace(t_now - tau_c, 1200.0, 80)
    P_naive = np.sqrt(np.maximum(0.0, slope_2PPdot * (t_naive - (t_now - tau_c))))

    p1.curve(t_naive, P_naive, color="muted", width=1.9, dash="6,4")
    p1.curve(t_real, P_real, color="blue", width=2.6)
    p1.vline(0.0, color="teal", dash="3,3", width=1.3)
    p1.vline(t_now, color="crimson", dash="3,3", width=1.3)
    p1.marker(0.0, P0, label="SN 1054: P_0 = 15.5 ms", color="teal", r=4.8, offset=(12, 12), math_label=True, label_size=11.5)
    p1.marker(t_now, P_now, label="2026: P = 33.1 ms", color="crimson", r=4.8, offset=(-12, -16), math_label=True, label_size=11.5)
    p1.marker(t_now - tau_c, 0.0, label="-274 yr (\\tau_c = 1246 yr)", color="muted", r=4.2, offset=(12, -14), math_label=True, label_size=11.0)
    c.legend(94, 72, [("True track (P_0 = 15.5 ms)", "blue", None), ("Characteristic age (P_0 = 0)", "muted", "6,4")], width=215, font_size=11.0)

    info_card(c, 594.0, 56.0, 320.0, "Crab Pulsar Energetics", [
        ("Moment of inertia:", "I = 1.114\\times 10^{38} kg·m^2"),
        ("Rotational energy:", "E_{rot} = 2.01\\times 10^{42} J"),
        ("Break-up period:", "P_{break} = 0.461 ms"),
        ("Spin-down luminosity:", "L_{sd} = 1.33\\times 10^5 L_\\odot"),
        ("Surface dipole field:", "B = 8.94\\times 10^{12} G"),
        ("Ages & birth period:", "\\tau_c = 1246 yr,  P_0 = 15.5 ms"),
    ], row_h=54.0, eq_size=12.4)
    return c


# ===========================================================================
# DAY 23 — potd_2026_11_10 — Illusion of Superluminal Quasar Jets (T2&T11, C)
# ===========================================================================

def potd_d23_desc() -> GGBCanvas:
    c = GGBCanvas(width=880, height=440, theme="ggb_match", title="POTD Day 23 — Relativistic Quasar Jet Viewing Geometry")
    core = (145.0, 265.0)
    th = math.radians(24.0)  # schematic viewing angle
    L = 260.0
    knot = (core[0] + L * math.cos(th), core[1] - L * math.sin(th))
    proj = (knot[0], core[1])

    # Line of sight toward Earth on the right
    c.vector(core, (560.0, core[1]), color="teal", width=1.8, dash="6,4", label="Line of sight to Earth (D = 400 Mpc)", label_pos=0.72, label_offset=(0, 22), math_label=False, label_size=12.0)
    c.vector(core, knot, color="crimson", width=2.6, label="Jet knot (\\beta c)", label_pos=0.56, label_offset=(-14, -14), label_size=13.0)
    c.dashed(knot, proj, color="blue", width=1.8, dash="4,4")
    c.right_angle(proj, core, knot, size=12.0)
    c.angle_arc(core, proj, knot, r=66.0, label="\\theta", color="crimson", fill_opacity=0.20)
    c.label(knot[0] + 12.0, 0.5 * (knot[1] + proj[1]) + 4.0, "\\Delta x_\\perp = \\beta c \\Delta t \\sin\\theta", color="blue", size=12.0, math=True, anchor="start")

    c.body(core[0], core[1], 14.0, kind="bh", label="Quasar Core", label_offset=(0, 32))
    c.point(knot[0], knot[1], label="Plasma Knot", color="crimson", r=5.4, offset=(12, -12), avoid_collisions=False)

    info_card(c, 608.0, 96.0, 246.0, "VLBI Jet Observables", [
        ("Quasar distance:", "D = 400 Mpc"),
        ("Apparent speed:", "\\beta_{app} = 8.00"),
        ("Test Lorentz factor:", "\\gamma = 10.0"),
        ("Spectral index:", "\\alpha = 0.70"),
    ], row_h=54.0, eq_size=12.6)
    return c


def potd_d23_sol() -> GGBCanvas:
    c = GGBCanvas(width=960, height=470, theme="ggb_match", title="POTD Day 23 Solution — Superluminal Apparent Speed Curve")

    p1 = Plot2D(
        c, rect=(74, 56, 488, 345),
        xlim=(0.0, 32.0), ylim=(0.0, 11.2),
        xlabel="Viewing Angle to Line of Sight  \\theta  (deg)",
        ylabel="Apparent Transverse Speed  \\beta_{app}(\\theta) = v_{app}/c",
        title="Superluminal Curve  \\beta_{app}(\\theta) = \\beta\\sin\\theta / (1 - \\beta\\cos\\theta)",
        xticks=[0, 5, 10, 15, 20, 25, 30], yticks=[0, 2, 4, 6, 8, 10],
        x_math=True, y_math=True,
    )
    ths = np.linspace(0.05, 32.0, 120)
    tr = np.radians(ths)
    g10 = 10.0
    b10 = math.sqrt(1.0 - 1.0 / g10 ** 2)
    bapp_10 = b10 * np.sin(tr) / (1.0 - b10 * np.cos(tr))

    gmin = math.sqrt(1.0 + 8.0 ** 2)  # 8.0623
    bmin = math.sqrt(1.0 - 1.0 / gmin ** 2)
    bapp_min = bmin * np.sin(tr) / (1.0 - bmin * np.cos(tr))

    p1.hline(8.0, color="teal", dash="5,4", width=1.6, label="Observed \\beta_{app} = 8.00", label_x_frac=0.97, dy=-7, math_label=True)
    p1.curve(ths, bapp_min, color="muted", width=2.0, dash="6,4")
    p1.curve(ths, bapp_10, color="crimson", width=2.6)
    p1.marker(2.90, 8.0, label="\\theta_1 = 2.90°", color="blue", r=4.6, offset=(10, -16), math_label=True, label_size=11.5)
    p1.marker(11.35, 8.0, label="\\theta_2 = 11.35°", color="blue", r=4.6, offset=(12, -12), math_label=True, label_size=11.5)
    p1.marker(7.125, 8.0, label="\\theta_{opt} = 7.13°", color="teal", r=4.4, offset=(0, 20), math_label=True, label_size=11.2)
    c.legend(338, 74, [("\\gamma = 10.0 (peak 9.95)", "crimson", None), ("\\gamma_{min} = 8.062", "muted", "6,4")], width=208, font_size=11.0)

    info_card(c, 594.0, 56.0, 332.0, "Relativistic Beaming Results", [
        ("Minimum Lorentz factor:", "\\gamma_{min} = \\sqrt{1 + 8^2} = 8.062"),
        ("Optimal angle (\\cos\\theta=\\beta):", "\\theta_{opt} = 7.125°"),
        ("Two angles for \\gamma = 10:", "\\theta_1 = 2.90°,   \\theta_2 = 11.35°"),
        ("Doppler factor (at \\theta_1):", "\\delta_D = 15.9"),
        ("Jet / counter-jet flux:", "F_{jet}/F_{cnt} = 1.83\\times 10^9"),
    ], row_h=58.0, eq_size=12.4)
    return c


# ===========================================================================
# DAY 24 — potd_2026_11_11 — Poynting–Robertson Drag & Blowout (T9&T2, C)
# ===========================================================================

def potd_d24_desc() -> GGBCanvas:
    c = GGBCanvas(width=880, height=450, theme="ggb_match", title="POTD Day 24 — Radiation Pressure & Poynting–Robertson Aberration Drag")
    sun = (185.0, 235.0)
    grain = (455.0, 235.0)
    c.body(sun[0], sun[1], 24.0, kind="sun", label="Star (M_\\odot, L_\\odot)", label_offset=(0, 42))
    c.arc(sun[0], sun[1], grain[0] - sun[0], -28, 32, stroke="blue", width=1.9, dash="5,4")

    # Grain velocity UP (+v), Gravity LEFT (-r), Aberrated radiation force tilted slightly DOWN-RIGHT by v/c
    c.vector(grain, (grain[0], grain[1] - 96.0), color="blue", width=2.3, label="\\vec{v}", label_pos=0.9, label_offset=(12, 0))
    c.vector(grain, (grain[0] - 98.0, grain[1]), color="teal", width=2.3, label="\\vec{F}_{grav}", label_pos=0.85, label_offset=(-4, -14))
    c.vector(grain, (grain[0] + 84.0, grain[1]), color="amber", width=1.9, dash="4,4", label="F_{rad}", label_pos=0.95, label_offset=(10, -8))
    c.vector(grain, (grain[0] + 82.0, grain[1] + 28.0), color="crimson", width=2.4)
    c.vector(grain, (grain[0], grain[1] + 54.0), color="crimson", width=2.3, label="F_{PR} = -F_{rad}(v/c)", label_pos=0.92, label_offset=(10, 12), label_size=12.0)
    c.angle_arc(grain, (grain[0] + 84.0, grain[1]), (grain[0] + 82.0, grain[1] + 28.0), r=52.0, label="v/c", color="crimson", fill_opacity=0.20)
    c.point(grain[0], grain[1], label="Dust grain (s)", color="black", r=5.2, offset=(-16, 22), avoid_collisions=False)

    info_card(c, 594.0, 86.0, 260.0, "Silicate Grain Model", [
        ("Density & albedo:", "\\rho_s = 3000 kg/m^3,  A = 0"),
        ("Test grain radius:", "s = 25.0 \\mu m"),
        ("Start orbit (belt):", "r_0 = 2.50 AU"),
        ("Sublimation zone:", "r_{sub} = 0.050 AU"),
    ], row_h=54.0, eq_size=12.6)
    return c


def potd_d24_sol() -> GGBCanvas:
    c = GGBCanvas(width=960, height=470, theme="ggb_match", title="POTD Day 24 Solution — Blowout Size Limit & Poynting–Robertson Inspiral")

    # Panel A: beta(s) = 0.1913 um / s (beta = 0.5 at s_blow = 0.383 um)
    p1 = Plot2D(
        c, rect=(74, 56, 382, 345),
        xlim=(0.1, 100.0), ylim=(1e-3, 3.0),
        xlog=True, ylog=True,
        xlabel="Grain Radius  s  (\\mu m)", ylabel="Radiation-to-Gravity Ratio  \\beta(s)",
        title="Radiation Blowout Limit (\\beta \\ge 0.50)",
        xticks=[0.1, 1.0, 10.0, 100.0], yticks=[1e-3, 1e-2, 1e-1, 1.0],
        x_math=True, y_math=True,
    )
    ss = np.logspace(-1.0, 2.0, 72)
    beta_s = 0.1913 / ss
    p1.fill_between(ss[ss <= 0.3826], np.full((ss <= 0.3826).sum(), 3.0), 0.5, fill="crimson", fill_opacity=0.14)
    p1.hline(0.50, color="crimson", dash="5,4", width=1.7, label="Blowout \\beta = 0.50", label_x_frac=0.97, dy=-7, math_label=True)
    p1.curve(ss, beta_s, color="blue", width=2.5)
    p1.marker(0.383, 0.50, label="s_{blow} = 0.383 \\mu m", color="crimson", r=4.6, offset=(14, -14), math_label=True, label_size=11.4)
    p1.marker(25.0, 7.65e-3, label="25 \\mu m (\\beta=7.65\\times 10^{-3})", color="teal", r=4.6, offset=(-12, -16), math_label=True, label_size=10.8)

    # Panel B: Exact Poynting-Robertson inspiral r(t) = r_0 sqrt(1 - t/t_PR) from 2.50 AU -> 0.050 AU
    p2 = Plot2D(
        c, rect=(548, 56, 376, 345),
        xlim=(0.0, 3.6), ylim=(0.0, 2.75),
        xlabel="Inspiral Time  t  (10^5 yr)", ylabel="Heliocentric Radius  r(t)  (AU)",
        title="Poynting–Robertson Decay (s = 25 \\mu m)",
        xticks=[0, 1, 2, 3], yticks=[0.0, 0.5, 1.0, 1.5, 2.0, 2.5],
        x_math=True, y_math=True,
    )
    t_pr = 3.27  # x10^5 yr
    ts = np.linspace(0.0, t_pr, 80)
    rs = 2.50 * np.sqrt(np.maximum(0.0, 1.0 - (ts / t_pr) * (1.0 - (0.05 / 2.50) ** 2)))
    p2.curve(ts, rs, color="crimson", width=2.6)
    p2.marker(0.0, 2.50, label="Belt: r_0 = 2.50 AU", color="blue", r=4.4, offset=(12, 6), math_label=True, label_size=11.5)
    p2.marker(t_pr, 0.05, label="t_{PR} = 3.27\\times 10^5 yr", color="crimson", r=4.6, offset=(-12, -16), math_label=True, label_size=11.5)
    c.label(820.0, 114.0, "T_{sub}(0.05 AU) = 1245 K", color="amber", size=11.6, math=True, anchor="middle")
    c.label(820.0, 140.0, "N_{rev} = 2.84\\times 10^5 orbits", color="teal", size=11.6, math=True, anchor="middle")
    return c


# ===========================================================================
# DAY 25 — potd_2026_11_12 — Algol's Paradox: Conservative Mass Transfer (C)
# ===========================================================================

def potd_d25_sol() -> GGBCanvas:
    c = GGBCanvas(width=960, height=470, theme="ggb_match", title="POTD Day 25 Solution — Conservative Binary Separation & Quadratic O-C Timing")

    # Panel A: Exact conservative orbital separation a(M_1) for M_tot = 4.00 Msun, J = const
    p1 = Plot2D(
        c, rect=(74, 56, 384, 345),
        xlim=(0.45, 3.55), ylim=(0.0, 26.0),
        xlabel="Donor Mass  M_1  (M_\\odot,  M_1 + M_2 = 4.00 M_\\odot)",
        ylabel="Orbital Separation  a(M_1)  (R_\\odot)",
        title="Conservative Evolution: a \\propto (M_1 M_2)^{-2}",
        xticks=[0.5, 1.0, 1.5, 2.0, 2.5, 3.0, 3.5], yticks=[0, 5, 10, 15, 20, 25],
        x_math=True, y_math=True,
    )
    M_tot = 4.00
    a_min = 5.042
    m1s = np.linspace(0.55, 3.45, 96)
    a_m1 = a_min * ((M_tot ** 2) / (4.0 * m1s * (M_tot - m1s))) ** 2
    p1.vline(2.0, color="muted", dash="4,4", width=1.3)
    p1.curve(m1s, np.minimum(a_m1, 26.0), color="blue", width=2.5)
    p1.marker(2.00, a_min, label="Min: 5.04 R_\\odot (0.655 d)", color="teal", r=4.6, offset=(0, 22), math_label=True, label_size=11.0)
    p1.marker(0.80, 12.31, label="Now: M_1=0.80, a=12.3 R_\\odot", color="crimson", r=4.8, offset=(10, -14), math_label=True, label_size=10.8)
    # Evolution direction arrow (donor loses mass -> moves left -> orbit widens!)
    c.vector(p1.pt(1.20, 8.2), p1.pt(0.75, 14.5), color="crimson", width=2.0)
    c.label(p1.tx(1.15), p1.ty(17.8), "M_1 < M_2: orbit widens", color="crimson", size=11.0, math=True, anchor="middle")
    c.label(p1.tx(2.82), p1.ty(17.8), "M_1 > M_2: shrinks", color="muted", size=11.0, math=True, anchor="middle")

    # Panel B: Exact quadratic O-C eclipse arrival delay over 30 yr baseline (15,976 s = 266.3 min = 4.44 h)
    p2 = Plot2D(
        c, rect=(548, 56, 376, 345),
        xlim=(0.0, 34.0), ylim=(0.0, 310.0),
        xlabel="Observation Baseline  T  (years)",
        ylabel="Eclipse Timing Residual  (O - C)  (minutes)",
        title="Quadratic O-C Delay (dP/dt = +0.243 s/yr)",
        xticks=[0, 5, 10, 15, 20, 25, 30], yticks=[0, 50, 100, 150, 200, 250, 300],
        x_math=True, y_math=True,
    )
    ts = np.linspace(0.0, 32.5, 80)
    Pdot_over_P = 1.125e-6  # yr^-1
    oc_min = 0.5 * Pdot_over_P * (ts ** 2) * (365.25 * 24.0 * 60.0)
    p2.fill_between(ts, oc_min, 0.0, fill="crimson", fill_opacity=0.10)
    p2.curve(ts, oc_min, color="crimson", width=2.6)
    p2.vline(30.0, color="teal", dash="4,4", width=1.3)
    p2.marker(30.0, 266.27, label="T=30 yr: 266.3 min (4.44 h)", color="crimson", r=4.8, offset=(-14, -14), math_label=True, label_size=11.0)
    c.label(665.0, 118.0, "R_{L1} = 3.33 R_\\odot  |  P_0 = 2.50 d", color="blue", size=11.6, math=True, anchor="middle")
    c.label(665.0, 144.0, "\\Delta t_{OC} = (1/2)(\\dot{P}/P) T^2", color="crimson", size=11.8, math=True, anchor="middle")
    return c


# ===========================================================================
# DAY 26 — potd_2026_11_13 — Sunyaev–Zel'dovich & X-Ray Hydrostatic Mass (C)
# ===========================================================================

def potd_d26_sol() -> GGBCanvas:
    c = GGBCanvas(width=960, height=470, theme="ggb_match", title="POTD Day 26 Solution — Thermal SZ Spectral Distortion & Cluster Mass Profile")

    # Panel A: Exact thermal SZ intensity distortion Delta I_nu / I_0 = x^4 e^x / (e^x - 1)^2 * (x coth(x/2) - 4)
    p1 = Plot2D(
        c, rect=(76, 56, 384, 345),
        xlim=(0.0, 560.0), ylim=(-7.5, 9.5),
        xlabel="Observing Frequency  \\nu  (GHz)",
        ylabel="SZ Distortion  \\Delta I_\\nu  (arb. units)",
        title="Thermal Sunyaev–Zel'dovich CMB Spectrum",
        xticks=[0, 100, 200, 300, 400, 500], yticks=[-6, -3, 0, 3, 6, 9],
        x_math=True, y_math=True,
    )
    # x = h nu / (k_B T_CMB) -> nu_GHz = 56.78 * x for T_CMB = 2.725 K
    nus = np.linspace(8.0, 550.0, 120)
    x = nus / 56.78
    g_sz = (x ** 4 * np.exp(x) / ((np.exp(x) - 1.0) ** 2)) * (x / np.tanh(x / 2.0) - 4.0)
    p1.fill_between(nus[g_sz <= 0], g_sz[g_sz <= 0], 0.0, fill="blue", fill_opacity=0.14)
    p1.fill_between(nus[g_sz >= 0], g_sz[g_sz >= 0], 0.0, fill="crimson", fill_opacity=0.14)
    p1.hline(0.0, color="muted", dash="4,4", width=1.2)
    p1.curve(nus, g_sz, color="blue", width=2.5)
    p1.marker(217.5, 0.0, label="Null: 217 GHz (x=3.83)", color="teal", r=4.6, offset=(12, -16), label_size=11.0)
    c.label(p1.tx(128.0), p1.ty(-6.5), "Decrement (-1275 \\mu K)", color="blue", size=11.0, math=True, anchor="middle")
    c.label(p1.tx(420.0), p1.ty(7.6), "Increment", color="crimson", size=11.2, anchor="middle")

    # Panel B: Exact isothermal beta=2/3 enclosed hydrostatic mass vs ICM gas mass (out to 5 r_c)
    p2 = Plot2D(
        c, rect=(548, 56, 376, 345),
        xlim=(0.0, 5.4), ylim=(0.0, 1.42),
        xlabel="Cluster Radius  r / r_c  (r_c = 363.8 kpc)",
        ylabel="Enclosed Mass  M(<r)  (10^{15} M_\\odot)",
        title="Hydrostatic Total Mass vs. ICM Gas (k_B T_e=8.5 keV)",
        xticks=[0, 1, 2, 3, 4, 5], yticks=[0.0, 0.3, 0.6, 0.9, 1.2],
        x_math=True, y_math=True,
    )
    u = np.linspace(0.0, 5.2, 80)
    # Exact beta=2/3 formulas normalized to M_tot(5 r_c) = 1.10e15 and M_gas(5 r_c) = 0.134e15 Msun
    M_tot_15 = 1.10 * ((u ** 3 / (1.0 + u ** 2)) / (125.0 / 26.0))
    M_gas_15 = 0.134 * ((u - np.arctan(u)) / (5.0 - math.atan(5.0)))
    p2.fill_between(u, M_gas_15, 0.0, fill="teal", fill_opacity=0.16)
    p2.curve(u, M_tot_15, color="crimson", width=2.5)
    p2.curve(u, M_gas_15, color="teal", width=2.3)
    p2.marker(5.0, 1.10, label="M_{tot} = 1.10\\times 10^{15} M_\\odot", color="crimson", r=4.6, offset=(-16, 18), math_label=True, label_size=10.6)
    p2.marker(5.0, 0.134, label="M_{gas} = 1.34\\times 10^{14}", color="teal", r=4.4, offset=(-14, -16), math_label=True, label_size=10.6)
    c.label(664.0, 96.0, "D_A = 1042 Mpc  |  f_{gas} = 12.2%", color="purple", size=11.4, math=True, anchor="middle")
    c.legend(562, 114, [("Total hydrostatic mass", "crimson", None), ("X-ray gas (\\beta = 2/3)", "teal", None)], width=192, font_size=10.8)
    return c


# ===========================================================================
# DAY 27 — potd_2026_11_14 — Gravitational-Wave Siren: BNS Inspiral (C, _sol)
# ===========================================================================

def potd_d27_sol() -> GGBCanvas:
    c = GGBCanvas(width=960, height=470, theme="ggb_match", title="POTD Day 27 Solution — BNS Inspiral Chirp Frequency & Standard-Siren Waveform")

    # Panel A: Exact chirp frequency evolution f_GW(t) = f_0 * (1 - t/tau_c)^(-3/8)
    p1 = Plot2D(
        c, rect=(74, 56, 384, 345),
        xlim=(0.0, 2.30), ylim=(0.0, 520.0),
        xlabel="Time Since Band Entry  t  (s)",
        ylabel="GW Frequency  f_{GW}(t)  (Hz)",
        title="BNS Frequency Chirp (M_c = 1.219 M_\\odot)",
        xticks=[0.0, 0.5, 1.0, 1.5, 2.0], yticks=[0, 100, 200, 300, 400, 500],
        x_math=True, y_math=True,
    )
    tau_c = 2.184
    f0 = 40.0
    ts = np.linspace(0.0, tau_c - 0.0025, 110)
    f_gw = f0 * (1.0 - ts / tau_c) ** (-3.0 / 8.0)
    mask = f_gw <= 520.0
    p1.curve(ts[mask], f_gw[mask], color="crimson", width=2.6)
    p1.vline(tau_c, color="blue", dash="5,4", width=1.6, label="Merger t_c = 2.18 s", label_y_frac=0.14, anchor="end", dx=-8, math_label=True)
    p1.marker(0.0, 40.0, label="Entry: 40 Hz (a=287 km)", color="teal", r=4.6, offset=(12, -16), label_size=11.0)
    c.label(p1.tx(0.92), p1.ty(280.0), "df/dt = 6.87 Hz/s at 40 Hz", color="blue", size=11.2, anchor="middle")
    c.label(p1.tx(0.92), p1.ty(235.0), "N_{GW} = 140 cycles to merger", color="crimson", size=11.2, math=True, anchor="middle")

    # Panel B: Exact quadrupole chirp strain waveform envelope h(t) ~ (tau_c - t)^(-1/4) cos(Phi(t))
    p2 = Plot2D(
        c, rect=(548, 56, 376, 345),
        xlim=(0.0, 2.30), ylim=(-4.2, 4.2),
        xlabel="Time  t  (s)",
        ylabel="Scaled Strain  h(t) / h_0",
        title="Quadrupole Chirp Waveform (h_0 = 4.58\\times 10^{-23})",
        xticks=[0.0, 0.5, 1.0, 1.5, 2.0], yticks=[-4, -2, 0, 2, 4],
        x_math=True, y_math=True,
    )
    # Slowed visual phase proportional to exact (tau_c - t)^(5/8) with exact amplitude envelope
    tw = np.linspace(0.0, tau_c - 0.008, 200)
    env = (1.0 - tw / tau_c) ** (-0.25)
    env = np.minimum(env, 3.6)
    phi_vis = -2.0 * math.pi * 12.0 * ((1.0 - tw / tau_c) ** (5.0 / 8.0))
    h_vis = env * np.cos(phi_vis)
    p2.curve(tw, env, color="muted", width=1.4, dash="4,4")
    p2.curve(tw, -env, color="muted", width=1.4, dash="4,4")
    p2.curve(tw, h_vis, color="blue", width=1.9)
    p2.vline(tau_c, color="crimson", dash="4,4", width=1.4)
    c.label(736.0, 96.0, "D_L = 42.2 Mpc  |  v_{rec} = 3010 km/s", color="teal", size=11.5, math=True, anchor="middle")
    c.label(736.0, 368.0, "Standard Siren: H_0 = 71.3 km/s/Mpc", color="crimson", size=12.0, math=True, anchor="middle")
    return c


# ===========================================================================
# DAY 28 — potd_2026_11_15 — Eddington–Barbier Limb Darkening (T2 & T5, B)
# ===========================================================================

def potd_d28_desc() -> GGBCanvas:
    c = GGBCanvas(width=880, height=450, theme="ggb_match", title="POTD Day 28 — Plane-Parallel Photosphere Optical Depth Geometry")
    x0, x1 = 70.0, 545.0
    y_top, y_tau1, y_bot = 110.0, 275.0, 375.0

    # Shaded photospheric atmosphere below tau = 0
    c.polygon([(x0, y_top), (x1, y_top), (x1, y_bot), (x0, y_bot)], stroke="none", fill="gold_fill", fill_opacity=0.22, layer="fills")
    c.segment((x0, y_top), (x1, y_top), color="ink", width=2.2)
    c.dashed((x0, y_tau1), (x1, y_tau1), color="muted", width=1.5, dash="5,4")
    c.label(x0 + 8.0, y_top - 12.0, "Top of Photosphere (\\tau = 0)", color="black", size=12.0, math=True, anchor="start")
    c.label(x0 + 8.0, y_tau1 + 18.0, "Vertical depth \\tau = 1  (T_{eff} = 5772 K)", color="muted", size=11.5, math=True, anchor="start")

    # Vertical ray at disk center (theta = 0, mu = 1) reaching deep to tau = 1
    xc = 185.0
    c.vector((xc, y_tau1), (xc, 52.0), color="blue", width=2.4, label="I(0, 1)  (\\theta=0)", label_pos=0.92, label_offset=(12, 4), label_size=12.0)
    c.point(xc, y_tau1, color="blue", r=4.6)

    # Slant ray at limb angle theta = 55 deg (mu = cos theta) reaching shallower depth tau = mu
    xs = 365.0
    th = math.radians(55.0)
    mu = math.cos(th)
    y_limb = y_top + mu * (y_tau1 - y_top)
    ds_len = (y_tau1 - y_top)  # same slant optical path Delta tau_s = 1!
    p_em = (xs, y_limb)
    p_out = (xs + ds_len * math.sin(th) * 0.95, y_limb - ds_len * math.cos(th) * 0.95)
    c.dashed((xs, y_top - 58.0), (xs, y_limb + 24.0), color="muted", width=1.4, dash="4,4")
    c.vector(p_em, p_out, color="crimson", width=2.4, label="I(0, \\mu)", label_pos=0.95, label_offset=(10, -8), label_size=12.5)
    c.angle_arc(p_em, (xs, y_top - 40.0), p_out, r=42.0, label="\\theta", color="crimson", fill_opacity=0.20)
    c.point(p_em[0], p_em[1], label="Shallow (\\tau = \\mu)", color="crimson", r=4.6, offset=(12, 14), math_label=True, avoid_collisions=False, label_size=11.5)

    info_card(c, 588.0, 86.0, 266.0, "Grey Atmosphere Model", [
        ("Eddington source fn:", "S(\\tau) = (3/4)(F/\\pi)(\\tau + 2/3)"),
        ("Emergent direction:", "\\mu = \\cos\\theta"),
        ("Solar effective temp.:", "T_{eff} = 5772 K"),
        ("Opacity scaling:", "\\kappa = \\kappa_0 (\\rho / \\rho_0)^{0.5}"),
    ], row_h=54.0, eq_size=12.4)
    return c


def potd_d28_sol() -> GGBCanvas:
    c = GGBCanvas(width=960, height=470, theme="ggb_match", title="POTD Day 28 Solution — Eddington–Barbier Limb Darkening & Solar Disk Profile")

    # Panel A: Limb-darkened solar disk cross-section with exact concentric intensity rings
    cx, cy, Rs = 205.0, 224.0, 122.0
    c.label(225.0, 38.0, "Solar Disk Limb Darkening (I(0,0)/I(0,1) = 0.40)", color="black", size=13.4, bold=True, anchor="middle", halo=False)
    for frac, op in [(1.00, 0.14), (0.90, 0.22), (0.75, 0.30), (0.55, 0.40), (0.32, 0.50)]:
        c.circle(cx, cy, frac * Rs, stroke="none", fill="amber", fill_opacity=op, layer="fills")
    c.circle(cx, cy, Rs, stroke="crimson", width=2.2)
    c.point(cx, cy, label="Center (\\mu=1, I=1.00)", color="black", r=4.2, offset=(0, -16), anchor="middle", math_label=True, avoid_collisions=False, label_size=11.2)
    c.point(cx + Rs, cy, label="Limb (\\mu=0, 0.40)", color="crimson", r=4.4, offset=(12, 4), anchor="start", math_label=True, avoid_collisions=False, label_size=11.2)
    c.label(225.0, 388.0, "Surface T(0) = 4854 K  |  \\tau_{eff} = 2/3", color="blue", size=12.0, math=True, anchor="middle")
    c.label(225.0, 416.0, "H_P = 116 km  \\implies  H_\\tau = 77.3 km (0.107'')", color="teal", size=11.8, math=True, anchor="middle")

    # Panel B: Exact Milne-Eddington limb-darkening curve I(0, mu)/I(0, 1) = (2 + 3 mu)/5 vs r/R = sqrt(1 - mu^2)
    p2 = Plot2D(
        c, rect=(535, 56, 388, 345),
        xlim=(0.0, 1.02), ylim=(0.0, 1.12),
        xlabel="Normalized Disk Radius  r / R_\\odot = \\sin\\theta",
        ylabel="Relative Intensity  I(r) / I(0)",
        title="Eddington–Barbier Law: I(\\mu)/I(1) = 0.40 + 0.60 \\mu",
        xticks=[0.0, 0.2, 0.4, 0.6, 0.8, 1.0], yticks=[0.0, 0.2, 0.4, 0.6, 0.8, 1.0],
        x_math=True, y_math=True,
    )
    rs = np.linspace(0.0, 1.0, 96)
    mus = np.sqrt(np.maximum(0.0, 1.0 - rs ** 2))
    I_rel = 0.40 + 0.60 * mus
    p2.fill_between(rs, I_rel, 0.0, fill="amber", fill_opacity=0.14)
    p2.curve(rs, I_rel, color="crimson", width=2.6)
    # Mark mu = 2/3 (r/R = sqrt(5)/3 = 0.7454) where I = 0.80 = mean intensity / F_bol/pi!
    r_eff = math.sqrt(1.0 - (2.0 / 3.0) ** 2)
    p2.marker(r_eff, 0.80, label="\\mu = 2/3 (T_{eff} = 5772 K)", color="blue", r=4.6, offset=(-12, 16), math_label=True, label_size=11.2)
    p2.marker(1.0, 0.40, label="Limb: 0.40", color="crimson", r=4.6, offset=(-12, -14), label_size=11.5)
    return c


# ===========================================================================
# DAY 29 — potd_2026_11_16 — Saha Ionization & the Balmer Peak (T4 & T5, C)
# ===========================================================================

def potd_d29_sol() -> GGBCanvas:
    c = GGBCanvas(width=960, height=470, theme="ggb_match", title="POTD Day 29 Solution — Boltzmann Excitation, Saha Ionization & Balmer Peak")

    # Exact pure-H LTE constants matching Day 29 solution: P_e = 20.0 Pa
    kB = 1.380649e-23
    h_pl = 6.62607015e-34
    m_e = 9.1093837e-31
    eV = 1.602176634e-19
    chi_I = 13.5984 * eV
    E21 = 10.1988 * eV
    P_e = 20.0

    def saha_x(T_arr: np.ndarray) -> np.ndarray:
        # N_II / N_I = (k_B T / P_e) * (2 Z_II / Z_I) * (2 pi m_e k_B T / h^2)^(3/2) exp(-chi_I / k_B T); 2 Z_II / Z_I = 1
        ratio = (kB * T_arr / P_e) * ((2.0 * math.pi * m_e * kB * T_arr / (h_pl ** 2)) ** 1.5) * np.exp(-chi_I / (kB * T_arr))
        return ratio / (1.0 + ratio)

    def balmer_frac(T_arr: np.ndarray) -> np.ndarray:
        x = saha_x(T_arr)
        n2_n1 = 4.0 * np.exp(-E21 / (kB * T_arr))
        return (1.0 - x) * (n2_n1 / (1.0 + n2_n1))

    # Panel A: Saha neutral fraction (1 - x) & ionized fraction x vs T
    p1 = Plot2D(
        c, rect=(74, 56, 384, 345),
        xlim=(4000.0, 18000.0), ylim=(0.0, 1.12),
        xlabel="Photospheric Temperature  T  (K)",
        ylabel="Hydrogen Ionization Fractions",
        title="Saha Equilibrium at P_e = 20.0 Pa",
        xticks=[4000, 8000, 12000, 16000], yticks=[0.0, 0.2, 0.4, 0.6, 0.8, 1.0],
        x_math=True, y_math=True,
    )
    Ts = np.linspace(4000.0, 18000.0, 120)
    xs = saha_x(Ts)
    p1.curve(Ts, 1.0 - xs, color="blue", width=2.5)
    p1.curve(Ts, xs, color="crimson", width=2.4, dash="6,4")
    p1.vline(9555.0, color="teal", dash="3,3", width=1.4)
    p1.marker(9555.0, 0.50, label="T_{1/2} = 9555 K", color="teal", r=4.8, offset=(12, -14), math_label=True, label_size=11.5)
    c.legend(246, 290, [("Neutral H I (1 - x)", "blue", None), ("Ionized H II (x)", "crimson", "6,4")], width=188, font_size=11.0)

    # Panel B: Exact Balmer absorber fraction N_2 / N_tot(T) showing sharp A0V peak at ~9600 K!
    p2 = Plot2D(
        c, rect=(548, 56, 376, 345),
        xlim=(4000.0, 18000.0), ylim=(0.0, 10.5),
        xlabel="Photospheric Temperature  T  (K)",
        ylabel="Balmer Fraction  N_2 / N_{tot}  (10^{-6})",
        title="The A0V Balmer Absorption Peak (Vega ~9600 K)",
        xticks=[4000, 8000, 12000, 16000], yticks=[0, 2, 4, 6, 8, 10],
        x_math=True, y_math=True,
    )
    f2_e6 = balmer_frac(Ts) * 1.0e6
    idx_pk = int(np.argmax(f2_e6))
    T_pk, f_pk = float(Ts[idx_pk]), float(f2_e6[idx_pk])
    p2.fill_between(Ts, f2_e6, 0.0, fill="purple", fill_opacity=0.14)
    p2.curve(Ts, f2_e6, color="purple", width=2.6)
    p2.marker(T_pk, f_pk, label="A0V peak (9600 K, 8.5\\times 10^{-6})", color="crimson", r=4.8, offset=(8, -14), math_label=True, label_size=10.6)
    p2.marker(5772.0, float(balmer_frac(np.array([5772.0]))[0] * 1e6), label="Sun (5772 K)", color="amber", r=4.4, offset=(12, -20), label_size=10.8)
    c.label(p2.tx(14800.0), p2.ty(4.8), "Hot stars: H ionized", color="crimson", size=10.8, anchor="middle")
    c.label(p2.tx(6000.0), p2.ty(4.8), "Cool stars: unexcited", color="blue", size=10.8, anchor="middle")
    return c


# ===========================================================================
# DAY 30 — potd_2026_11_17 — FRB Dispersion Delay & Faraday Rotation (C, _sol)
# ===========================================================================

def potd_d30_sol() -> GGBCanvas:
    c = GGBCanvas(width=960, height=470, theme="ggb_match", title="POTD Day 30 Solution — FRB Cold-Plasma Dispersion Sweep & Faraday Rotation")

    # Panel A: Exact cold-plasma dynamic-spectrum sweep t(nu) - t(800 MHz) for DM = 500 pc cm^-3
    p1 = Plot2D(
        c, rect=(74, 56, 384, 345),
        xlim=(-0.5, 11.2), ylim=(350.0, 860.0),
        xlabel="Relative Arrival Time  \\Delta t  (s)",
        ylabel="Radio Frequency  \\nu  (MHz)",
        title="FRB Dispersion Sweep (DM = 500 pc/cm^3)",
        xticks=[0, 2, 4, 6, 8, 10], yticks=[400, 500, 600, 700, 800],
        x_math=True, y_math=True,
    )
    D_c = 4.149e3  # s MHz^2 pc^-1 cm^3
    DM = 500.0
    nus = np.linspace(400.0, 800.0, 96)
    dt = D_c * DM * (1.0 / (nus ** 2) - 1.0 / (800.0 ** 2))
    p1.curve(dt, nus, color="crimson", width=2.8)
    p1.marker(0.0, 800.0, label="800 MHz (t=0, -123 MHz/s)", color="blue", r=4.6, offset=(12, 6), label_size=10.8)
    p1.marker(float(dt[0]), 400.0, label="400 MHz (\\Delta t = 9.72 s)", color="crimson", r=4.8, offset=(-12, 18), math_label=True, label_size=11.0)
    c.label(p1.tx(6.6), p1.ty(680.0), "\\Delta t \\propto DM \\cdot \\nu^{-2}", color="crimson", size=12.4, math=True, anchor="middle")
    c.label(p1.tx(6.6), p1.ty(625.0), "DM_{IGM} = 350 \\implies D = 1.67 Gpc", color="teal", size=11.2, math=True, anchor="middle")

    # Panel B: Exact linear Faraday rotation angle psi(lambda^2) = RM * lambda^2 (RM = 106.8 rad/m^2)
    p2 = Plot2D(
        c, rect=(548, 56, 376, 345),
        xlim=(0.0, 0.62), ylim=(0.0, 68.0),
        xlabel="Squared Wavelength  \\lambda^2  (m^2)",
        ylabel="Polarization Angle  \\psi(\\lambda^2)  (rad)",
        title="Faraday Rotation: Slope RM = 106.8 rad/m^2",
        xticks=[0.0, 0.15, 0.30, 0.45, 0.60], yticks=[0, 15, 30, 45, 60],
        x_math=True, y_math=True,
    )
    RM = 106.81
    l2 = np.linspace(0.0, 0.60, 60)
    p2.curve(l2, RM * l2, color="blue", width=2.5)
    l2_800 = (2.99792e8 / 8.0e8) ** 2  # 0.1404 m^2
    l2_400 = (2.99792e8 / 4.0e8) ** 2  # 0.5617 m^2
    p2.marker(l2_800, RM * l2_800, label="800 MHz", color="teal", r=4.6, offset=(12, 12), label_size=11.2)
    p2.marker(l2_400, RM * l2_400, label="400 MHz", color="crimson", r=4.6, offset=(-12, 14), label_size=11.2)
    # Right-triangle slope indicator between 800 MHz and 400 MHz
    c.dashed(p2.pt(l2_800, RM * l2_800), p2.pt(l2_400, RM * l2_800), color="muted", width=1.4, dash="4,4")
    c.dashed(p2.pt(l2_400, RM * l2_800), p2.pt(l2_400, RM * l2_400), color="crimson", width=1.5, dash="4,4")
    c.label(p2.tx(0.36), p2.ty(11.0), "\\Delta\\lambda^2 = 0.421 m^2", color="muted", size=11.0, math=True, anchor="middle")
    c.label(p2.tx(0.51), p2.ty(37.0), "\\Delta\\psi = 45.0 rad", color="crimson", size=11.2, math=True, anchor="end")
    c.label(p2.tx(0.24), p2.ty(56.0), "<B_\\parallel> = 2.02 \\mu G", color="purple", size=12.0, math=True, anchor="middle")
    return c


# ===========================================================================
# DAY 31 — potd_2026_11_18 — Synchrotron Cooling & Spectral Aging (T2&T11, C)
# ===========================================================================

def potd_d31_sol() -> GGBCanvas:
    c = GGBCanvas(width=960, height=470, theme="ggb_match", title="POTD Day 31 Solution — Continuous-Injection Synchrotron Cooling Break")

    # Panel A: Exact log-log broken power-law lobe spectrum S_nu(nu) with alpha_inj = 0.70, alpha_cool = 1.20 across nu_br = 5.0 GHz
    p1 = Plot2D(
        c, rect=(74, 56, 384, 345),
        xlim=(0.1, 100.0), ylim=(0.015, 25.0),
        xlog=True, ylog=True,
        xlabel="Radio Frequency  \\nu  (GHz)",
        ylabel="Flux Density  F_\\nu  (normalized at \\nu_{br})",
        title="Broken Power-Law Spectrum (\\Delta\\alpha = 0.50)",
        xticks=[0.1, 1.0, 5.0, 10.0, 100.0], yticks=[0.02, 0.1, 1.0, 10.0],
        x_math=True, y_math=True,
    )
    nu_br = 5.0
    nus = np.logspace(-1.0, 2.0, 100)
    # Smoothly broken CI model F ~ (nu/nu_br)^(-0.7) / (1 + (nu/nu_br)^2)^(0.25) -> exact asymptotes -0.70 & -1.20
    F_inj = (nus / nu_br) ** (-0.70)
    F_ci = (nus / nu_br) ** (-0.70) / ((1.0 + (nus / nu_br) ** 3) ** (0.50 / 3.0))
    p1.curve(nus, F_inj, color="muted", width=1.6, dash="5,4")
    p1.curve(nus, F_ci, color="blue", width=2.6)
    p1.vline(nu_br, color="crimson", dash="4,4", width=1.5)
    p1.marker(1.40, float((1.40 / nu_br) ** (-0.70)), label="1.4 GHz (\\gamma=4715)", color="teal", r=4.5, offset=(14, -18), math_label=True, label_size=10.8)
    p1.marker(nu_br, 1.0, label="Break \\nu_{br} = 5.0 GHz", color="crimson", r=4.8, offset=(-14, 22), math_label=True, label_size=11.0)
    c.label(p1.tx(0.65), p1.ty(11.5), "Slope -\\alpha_{inj} = -0.70", color="blue", size=11.2, math=True, anchor="middle")
    c.label(p1.tx(24.0), p1.ty(0.048), "Slope -\\alpha_{cool} = -1.20", color="crimson", size=11.2, math=True, anchor="middle")

    # Panel B: Exact radiative cooling timescale t_cool(nu) = 117 Myr * (nu / 5.0 GHz)^(-1/2)
    p2 = Plot2D(
        c, rect=(548, 56, 376, 345),
        xlim=(0.1, 100.0), ylim=(15.0, 1200.0),
        xlog=True, ylog=True,
        xlabel="Characteristic Frequency  \\nu  (GHz)",
        ylabel="Radiative Cooling Age  t_{cool}(\\nu)  (Myr)",
        title="Synchrotron + IC Cooling (B = 15 \\mu G, B_{CMB} = 3.24 \\mu G)",
        xticks=[0.1, 1.0, 5.0, 10.0, 100.0], yticks=[20, 50, 100, 200, 500, 1000],
        x_math=True, y_math=True,
    )
    t_syn_only = 117.0 * (1.0466) * ((nus / nu_br) ** (-0.50))
    t_tot = 117.0 * ((nus / nu_br) ** (-0.50))
    p2.curve(nus, t_syn_only, color="muted", width=1.8, dash="6,4")
    p2.curve(nus, t_tot, color="crimson", width=2.5)
    p2.hline(117.0, color="teal", dash="4,4", width=1.4)
    p2.marker(5.0, 117.0, label="t_{age} = 117 Myr", color="crimson", r=4.8, offset=(12, -14), math_label=True, label_size=11.5)
    c.label(p2.tx(2.2), p2.ty(42.0), "P_{IC}/P_{syn} = U_{CMB}/U_B = 4.66%", color="teal", size=11.2, math=True, anchor="middle")
    c.legend(562, 72, [("Synchrotron + CMB IC", "crimson", None), ("Synchrotron only", "muted", "6,4")], width=188, font_size=10.8)
    return c


# ===========================================================================
# DAY 32 — potd_2026_11_19 — Chandrasekhar's White Dwarf (T5 & T8, C, _sol)
# ===========================================================================

def potd_d32_sol() -> GGBCanvas:
    c = GGBCanvas(width=960, height=470, theme="ggb_match", title="POTD Day 32 Solution — White Dwarf Mass–Radius Relation & Fermi Degeneracy")

    # Panel A: Non-relativistic R ~ M^(-1/3) vs Relativistic Chandrasekhar R(M) vanishing at M_Ch = 1.44 Msun
    p1 = Plot2D(
        c, rect=(74, 56, 384, 345),
        xlim=(0.1, 1.55), ylim=(0.0, 2.3),
        xlabel="White Dwarf Mass  M  (M_\\odot,  \\mu_e = 2)",
        ylabel="Stellar Radius  R  (R_\\oplus = 6371 km)",
        title="Non-Relativistic vs. Chandrasekhar R(M)",
        xticks=[0.2, 0.6, 1.0, 1.4], yticks=[0.0, 0.5, 1.0, 1.5, 2.0],
        x_math=True, y_math=True,
    )
    M_ch = 1.44
    ms_nr = np.linspace(0.18, 1.50, 80)
    # Exact Day 32 normalization: at M = 0.70 Msun, R_NR = 1.2415 R_Earth (7910 km)
    R_nr = 1.2415 * ((ms_nr / 0.70) ** (-1.0 / 3.0))
    ms_rel = np.linspace(0.18, M_ch - 0.002, 100)
    # Standard relativistic Fermi interpolation R_rel(M) = R_NR(M) * sqrt(1 - (M/M_Ch)^(4/3))
    R_rel = 1.2415 * ((ms_rel / 0.70) ** (-1.0 / 3.0)) * np.sqrt(np.maximum(0.0, 1.0 - (ms_rel / M_ch) ** (4.0 / 3.0)))
    p1.curve(ms_nr, np.minimum(R_nr, 2.3), color="muted", width=1.9, dash="6,4")
    p1.curve(ms_rel, np.minimum(R_rel, 2.3), color="blue", width=2.6)
    p1.vline(M_ch, color="crimson", dash="4,4", width=1.5)
    p1.marker(0.70, 1.2415, label="0.70 M_\\odot (7910 km, 1.24 R_\\oplus)", color="teal", r=4.6, offset=(10, -14), math_label=True, label_size=10.6)
    p1.marker(M_ch, 0.0, label="M_{Ch} = 1.44 M_\\odot", color="crimson", r=4.8, offset=(-12, -16), math_label=True, label_size=11.4)
    c.legend(90, 316, [("Relativistic Chandrasekhar", "blue", None), ("Non-rel. (R \\propto M^{-1/3})", "muted", "6,4")], width=204, font_size=10.8)

    # Panel B: Degenerate Fermi EOS transition P_NR ~ rho^(5/3) -> P_UR ~ rho^(4/3) (log-log)
    p2 = Plot2D(
        c, rect=(548, 56, 376, 345),
        xlim=(1e7, 1e12), ylim=(1e19, 1e27),
        xlog=True, ylog=True,
        xlabel="Mass Density  \\rho  (kg/m^3)",
        ylabel="Degenerate Pressure  P_e  (Pa)",
        title="Fermi EOS Stiffening Break (5/3 \\to 4/3)",
        xticks=[1e7, 1e8, 1e9, 1e10, 1e11, 1e12], yticks=[1e19, 1e21, 1e23, 1e25, 1e27],
        x_math=True, y_math=True,
    )
    rhos = np.logspace(7.0, 12.0, 96)
    # Exact Chandrasekhar constants for mu_e = 2 (SI): K_NR = 3.166e6 Pa (kg/m^3)^(-5/3), K_UR = 4.93e9 Pa (kg/m^3)^(-4/3)
    K_nr = 3.166e6
    K_ur = 4.930e9
    P_nr = K_nr * (rhos ** (5.0 / 3.0))
    P_ur = K_ur * (rhos ** (4.0 / 3.0))
    P_ex = 1.0 / np.hypot(1.0 / P_nr, 1.0 / P_ur)
    p2.curve(rhos, P_nr, color="muted", width=1.6, dash="5,4")
    p2.curve(rhos, P_ur, color="crimson", width=1.6, dash="4,4")
    p2.curve(rhos, P_ex, color="blue", width=2.5)
    rho_wd = 6.72e8
    P_wd = K_nr * (rho_wd ** (5.0 / 3.0))
    p2.marker(rho_wd, P_wd, label="0.70 M_\\odot (E_F=126 keV)", color="teal", r=4.6, offset=(12, 16), math_label=True, label_size=10.6)
    c.label(p2.tx(2.0e10), p2.ty(1.2e20), "T_F / T_c = 97.3 \\gg 1", color="purple", size=11.6, math=True, anchor="middle")
    return c


# ===========================================================================
# DAY 33 — potd_2026_11_20 — Solar Neutrino Flux & Borexino (T5 & T7, C, _sol)
# ===========================================================================

def potd_d33_sol() -> GGBCanvas:
    c = GGBCanvas(width=960, height=470, theme="ggb_match", title="POTD Day 33 Solution — Solar Core Escape Timescales & Seasonal Neutrino Modulation")

    # Panel A: Solar interior transport schematic (straight neutrino flight 2.32 s vs photon random walk 1.02e5 yr)
    cx, cy, Rs = 222.0, 224.0, 134.0
    c.label(cx, 38.0, "Core Escape: Neutrino (2.32 s) vs. Photon (10^5 yr)", color="black", size=13.2, bold=True, math=True, anchor="middle", halo=False)
    c.circle(cx, cy, Rs, stroke="amber", fill="gold_fill", width=2.2, fill_opacity=0.22, layer="fills")
    c.circle(cx, cy, 34.0, stroke="crimson", fill="crimson", width=1.6, fill_opacity=0.22, layer="fills")
    c.label(cx, cy + 4.0, "pp Core", color="crimson", size=11.0, bold=True, anchor="middle", halo=False)

    # Straight neutrino ray out at +32 deg
    ang_nu = math.radians(32.0)
    c.vector((cx + 18 * math.cos(ang_nu), cy - 18 * math.sin(ang_nu)), (cx + (Rs + 32) * math.cos(ang_nu), cy - (Rs + 32) * math.sin(ang_nu)), color="blue", width=2.4, label="\\nu_e (2.32 s)", label_pos=0.92, label_offset=(-14, -14), label_size=12.0)

    # Deterministic random-walk jagged photon path spiraling outward to lower-left
    rng = np.random.default_rng(42)
    walk = [(cx - 12.0, cy + 12.0)]
    for step in range(1, 22):
        frac = step / 22.0
        ang_w = math.radians(215.0 + 26.0 * math.sin(step * 1.15) + rng.uniform(-12, 12))
        rr = 14.0 + frac * (Rs - 16.0)
        walk.append((cx + rr * math.cos(ang_w), cy - rr * math.sin(ang_w)))
    c.polyline(walk, stroke="crimson", width=1.7)
    c.point(walk[-1][0], walk[-1][1], label="\\gamma (1.02\\times 10^5 yr)", color="crimson", r=4.2, offset=(16, 22), math_label=True, avoid_collisions=False, label_size=11.2)
    c.label(cx, 388.0, "\\Phi_\\nu = 6.48\\times 10^{10} cm^{-2}s^{-1}  (L_\\nu = 0.020 L_\\odot)", color="blue", size=11.4, math=True, anchor="middle")
    c.label(cx, 416.0, "Mean free path \\ell_\\nu = 14.55 ly", color="teal", size=11.6, math=True, anchor="middle")

    # Panel B: Exact seasonal Borexino event-rate modulation R(t) = 351 * (1 AU / d(t))^2 for e = 0.0167
    p2 = Plot2D(
        c, rect=(535, 56, 388, 345),
        xlim=(0.0, 12.0), ylim=(332.0, 372.0),
        xlabel="Month of Year  (Perihelion ~Jan 3)",
        ylabel="Borexino Rate  R(t)  (events / day)",
        title="Seasonal 1/d^2 Modulation (e = 0.0167, 6.68% span)",
        xticks=[0, 2, 4, 6, 8, 10, 12], yticks=[335, 345, 355, 365],
        x_math=True, y_math=True,
    )
    e_E = 0.0167
    months = np.linspace(0.0, 12.0, 96)
    M_ang = 2.0 * math.pi * (months / 12.0)
    E_ang = solve_kepler_E(M_ang, e_E)
    r_au = 1.0 - e_E * np.cos(E_ang)
    R_day = 351.0 / (r_au ** 2)
    p2.hline(351.0, color="muted", dash="5,4", width=1.3, label="Mean: 351/day", label_x_frac=0.97, dy=-7)
    p2.curve(months, R_day, color="crimson", width=2.5)
    p2.marker(0.0, float(R_day[0]), label="Perihelion (+3.4%)", color="crimson", r=4.6, offset=(12, 4), label_size=11.0)
    p2.marker(6.0, float(np.interp(6.0, months, R_day)), label="Aphelion (-3.3%)", color="blue", r=4.6, offset=(0, -16), label_size=11.0)
    c.label(729.0, 368.0, "Ratio R_{peri}/R_{aph} = ((1+e)/(1-e))^2 = 1.0691", color="teal", size=11.2, math=True, anchor="middle")
    return c


# ===========================================================================
# DAY 34 — potd_2026_11_21 — Tidal Disruption by an SMBH (T8 & T11, B)
# ===========================================================================

def potd_d34_desc() -> GGBCanvas:
    c = GGBCanvas(width=880, height=450, theme="ggb_match", title="POTD Day 34 — Parabolic Tidal Disruption Encounter at Pericenter r_t")
    fx, fy = 235.0, 235.0
    rt_px = 148.0  # pericenter r_t = 100 R_sun

    # Tidal disruption sphere circle (r = r_t)
    c.circle(fx, fy, rt_px, stroke="crimson", fill="crimson", width=1.8, dash="6,4", fill_opacity=0.06, layer="fills")
    c.body(fx, fy, 20.0, kind="bh", label="SMBH (10^6 M_\\odot)", label_offset=(-12, 36))

    # Exact parabolic trajectory r(nu) = 2*rt / (1 + cos nu) with pericenter to the right (+x)
    nus = np.linspace(-2.05, 2.05, 90)
    rr = 2.0 * rt_px / (1.0 + np.cos(nus))
    pts = [(fx + r_v * math.cos(n_v), fy - r_v * math.sin(n_v)) for r_v, n_v in zip(rr, nus) if 40 <= fx + r_v * math.cos(n_v) <= 550 and 40 <= fy - r_v * math.sin(n_v) <= 415]
    c.polyline(pts, stroke="blue", width=2.3)

    # Star being tidally stretched at pericenter (fx + rt_px, fy)
    p_star = (fx + rt_px, fy)
    c.ellipse(p_star[0], p_star[1], 24.0, 10.0, stroke="amber", fill="gold_fill", width=2.0, fill_opacity=0.65, layer="main")
    c.vector((fx, fy), p_star, color="ink", width=1.8, label="r_t = 100 R_\\odot", label_pos=0.52, label_offset=(0, -14), label_size=12.5)
    c.vector((p_star[0] - 24.0, p_star[1]), (p_star[0] - 58.0, p_star[1]), color="teal", width=2.1, label="Bound (-\\Delta\\epsilon)", label_pos=0.9, label_offset=(0, 18), label_size=11.5)
    c.vector((p_star[0] + 24.0, p_star[1]), (p_star[0] + 64.0, p_star[1]), color="crimson", width=2.1, label="Unbound (+\\Delta\\epsilon)", label_pos=0.9, label_offset=(-8, -14), label_size=11.5)
    c.label(fx + 55.0, fy - 155.0, "Parabolic orbit (\\epsilon_{cm} = 0)", color="blue", size=12.0, math=True, anchor="middle")

    info_card(c, 588.0, 86.0, 266.0, "TDE Impulse Setup", [
        ("Disrupted star:", "M_\\star = M_\\odot,  R_\\star = R_\\odot"),
        ("Black hole mass:", "M_{BH} = 1.00\\times 10^6 M_\\odot"),
        ("Tidal radius:", "r_t = R_\\star (M_{BH}/M_\\star)^{1/3}"),
        ("Energy spread:", "\\pm \\Delta\\epsilon = \\mp G M_{BH} R_\\star / r_t^2"),
    ], row_h=54.0, eq_size=12.4)
    return c


def potd_d34_sol() -> GGBCanvas:
    c = GGBCanvas(width=960, height=470, theme="ggb_match", title="POTD Day 34 Solution — Hills Mass Horizon Limit & Rees t^(-5/3) Fallback Curve")

    # Panel A: Exact log-log r_t(M_BH) vs R_S(M_BH) intersecting at Hills Mass M_Hills = 1.14e8 Msun
    p1 = Plot2D(
        c, rect=(74, 56, 384, 345),
        xlim=(1e5, 1e9), ylim=(1.0, 5e3),
        xlog=True, ylog=True,
        xlabel="Black Hole Mass  M_{BH}  (M_\\odot)",
        ylabel="Radius  r  (R_\\odot)",
        title="Tidal Radius r_t vs. Event Horizon R_S",
        xticks=[1e5, 1e6, 1e7, 1e8, 1e9], yticks=[1, 10, 100, 1000],
        x_math=True, y_math=True,
    )
    mbhs = np.logspace(5.0, 9.0, 80)
    rt_rsun = mbhs ** (1.0 / 3.0)
    rs_rsun = 4.245e-6 * mbhs  # exact: 2 G Msun / (c^2 Rsun) = 4.245e-6
    mask_swallow = rs_rsun >= rt_rsun
    p1.fill_between(mbhs[mask_swallow], rt_rsun[mask_swallow], rs_rsun[mask_swallow], fill="crimson", fill_opacity=0.14)
    p1.curve(mbhs, rt_rsun, color="blue", width=2.5)
    p1.curve(mbhs, rs_rsun, color="crimson", width=2.5)
    p1.marker(1e6, 100.0, label="10^6 M_\\odot (r_t/R_S=23.6)", color="teal", r=4.6, offset=(10, -14), math_label=True, label_size=10.6)
    M_hills = 1.143e8
    p1.marker(M_hills, M_hills ** (1.0 / 3.0), label="M_{Hills} = 1.14\\times 10^8 M_\\odot", color="crimson", r=4.8, offset=(-12, -16), math_label=True, label_size=10.6)
    c.label(p1.tx(3.5e8), p1.ty(150.0), "Direct swallow", color="crimson", size=10.8, anchor="middle")
    c.legend(90, 326, [("Tidal r_t \\propto M^{1/3}", "blue", None), ("Horizon R_S \\propto M", "crimson", None)], width=176, font_size=10.8)

    # Panel B: Exact Rees t^(-5/3) fallback accretion rate Mdot_fb(t) (t_min = 41.0 d, peak 2.97 Msun/yr)
    p2 = Plot2D(
        c, rect=(548, 56, 376, 345),
        xlim=(20.0, 400.0), ylim=(0.05, 5.0),
        xlog=True, ylog=True,
        xlabel="Time Since Disruption  t  (days)",
        ylabel="Fallback Rate  \\dot{M}_{fb}(t)  (M_\\odot / yr)",
        title="Rees t^{-5/3} Fallback Decay (t_{min} = 41.0 d)",
        xticks=[20, 41, 100, 200, 400], yticks=[0.1, 0.5, 1.0, 3.0],
        x_math=True, y_math=True,
    )
    t_min = 41.0
    ts = np.logspace(math.log10(t_min), math.log10(380.0), 72)
    mdot = 2.97 * ((ts / t_min) ** (-5.0 / 3.0))
    p2.vline(t_min, color="teal", dash="4,4", width=1.4)
    p2.curve(ts, mdot, color="crimson", width=2.6)
    p2.marker(t_min, 2.97, label="Peak: 2.97 M_\\odot/yr", color="crimson", r=4.8, offset=(12, 4), math_label=True, label_size=11.2)
    c.label(p2.tx(120.0), p2.ty(1.3), "a_{min} = 23.25 AU,  e = 0.980", color="blue", size=11.0, math=True, anchor="middle")
    c.label(p2.tx(120.0), p2.ty(0.82), "v_\\infty = 6177 km/s", color="teal", size=11.2, math=True, anchor="middle")
    return c


# ===========================================================================
# DAY 35 — potd_2026_11_22 — Transonic Parker Wind (T5, Bucket C, _sol only)
# ===========================================================================

def potd_d35_sol() -> GGBCanvas:
    c = GGBCanvas(width=960, height=470, theme="ggb_match", title="POTD Day 35 Solution — Exact Transonic Parker Wind Mach-Number Topology")

    # Solve exact transcendental Parker equation M^2 - ln(M^2) = 4 ln(r/r_c) + 4(r_c/r) + C via brentq!
    def parker_branch(x_arr: np.ndarray, C: float, supersonic: bool) -> np.ndarray:
        out = []
        for x in x_arr:
            rhs = 4.0 * math.log(x) + 4.0 / x + C
            if rhs < 1.0 + 1e-12:
                out.append(float("nan"))
                continue
            f = lambda m2: m2 - math.log(m2) - rhs
            if supersonic:
                hi = max(2.0, rhs + math.log(max(rhs, 2.0)) + 4.0)
                m2 = brentq(f, 1.0, hi)
            else:
                lo = math.exp(-rhs - 2.0)
                m2 = brentq(f, lo, 1.0)
            out.append(math.sqrt(m2))
        return np.array(out)

    # Panel A: Full Parker wind phase-space topology M(r/r_c) around sonic X-point (1, 1)
    p1 = Plot2D(
        c, rect=(74, 56, 484, 345),
        xlim=(0.2, 6.2), ylim=(0.0, 3.1),
        xlabel="Normalized Heliocentric Radius  r / r_c   (r_c = 3.85 R_\\odot)",
        ylabel="Isothermal Mach Number  M = v / c_s",
        title="Exact Parker Wind Solutions (T_0 = 1.50\\times 10^6 K, c_s = 157.3 km/s)",
        xticks=[0.26, 1.0, 2.0, 3.0, 4.0, 5.0, 6.0], yticks=[0.0, 0.5, 1.0, 1.5, 2.0, 2.5, 3.0],
        x_math=True, y_math=True,
    )
    x_sub = np.linspace(0.25, 0.999, 60)
    x_sup = np.linspace(1.001, 6.1, 80)
    x_all = np.linspace(0.25, 6.1, 110)

    # Critical transonic wind branch (C = -3): subsonic for r < r_c, supersonic for r > r_c!
    M_wind_sub = parker_branch(x_sub, -3.0, supersonic=False)
    M_wind_sup = parker_branch(x_sup, -3.0, supersonic=True)
    # Critical accretion branch (C = -3): supersonic for r < r_c, subsonic for r > r_c
    M_acc_sub = parker_branch(x_sup, -3.0, supersonic=False)
    M_acc_sup = parker_branch(x_sub, -3.0, supersonic=True)

    # Subsonic solar breeze branches (C = -2.2, -1.2)
    for C_br in (-2.2, -1.2):
        p1.curve(x_all, parker_branch(x_all, C_br, supersonic=False), color="muted", width=1.6, dash="5,4")
    # Supersonic non-solar branch (C = -2.2)
    p1.curve(x_all, np.minimum(parker_branch(x_all, -2.2, supersonic=True), 3.1), color="muted", width=1.4, dash="3,4")

    # Critical accretion (Bondi) branch dashed teal & Solar Wind solid crimson!
    p1.curve(x_sub, np.minimum(M_acc_sup, 3.1), color="teal", width=1.8, dash="6,4")
    p1.curve(x_sup, M_acc_sub, color="teal", width=1.8, dash="6,4")
    p1.curve(np.concatenate([x_sub, [1.0], x_sup]), np.concatenate([M_wind_sub, [1.0], M_wind_sup]), color="crimson", width=2.8)

    p1.hline(1.0, color="blue", dash="4,4", width=1.3)
    p1.vline(1.0, color="blue", dash="4,4", width=1.3)
    p1.marker(1.0, 1.0, label="Sonic Point (r_c = 3.85 R_\\odot, M=1)", color="blue", r=5.0, offset=(12, -14), math_label=True, label_size=11.0)
    r0_x = 1.0 / 3.854
    M0 = float(parker_branch(np.array([r0_x]), -3.0, supersonic=False)[0])
    p1.marker(r0_x, M0, label="Base R_\\odot (4.70 km/s)", color="crimson", r=4.6, offset=(14, -6), math_label=True, label_size=10.8)
    c.label(p1.tx(4.65), p1.ty(2.68), "Parker Transonic Wind", color="crimson", size=11.8, bold=True, anchor="middle")
    c.label(p1.tx(4.50), p1.ty(0.24), "Subsonic breezes", color="muted", size=11.0, anchor="middle")

    # Panel B: Key exact solved solar wind parameters card (from R_sun to 1 AU & Termination Shock)
    info_card(c, 588.0, 56.0, 344.0, "Solved Solar Wind Profile", [
        ("Isothermal sound speed:", "c_s = 157.3 km/s  (T_0 = 1.50 MK)"),
        ("Sonic critical radius:", "r_c = G M_\\odot / (2 c_s^2) = 3.85 R_\\odot"),
        ("Coronal base (r = R_\\odot):", "v_0 = 4.70 km/s  (M_0 = 0.0299)"),
        ("At Earth (r = 1.00 AU):", "v_\\oplus = 628 km/s  (M_\\oplus = 3.99)"),
        ("Solar mass-loss rate:", "\\dot{M}_w = 2.82\\times 10^{-14} M_\\odot/yr"),
        ("Heliospheric term. shock:", "R_{TS} = 182 AU"),
    ], row_h=54.0, eq_size=12.4)
    return c


# ===========================================================================
# MASTER WAVE F2A REGISTRY — EXACTLY 52 DETERMINISTIC SVGs (18 desc + 34 sol)
# Day 4 keeps Bucket A PNG untouched (_sol only); Day 10 skipped (Bucket D).
# ===========================================================================

GENERATORS: list[tuple[str, object]] = [
    # Day 01 (B, sol)
    ("potd_2026_10_19_sol.svg", potd_d01_sol),
    # Day 02 (B, desc + sol)
    ("potd_2026_10_20_desc.svg", potd_d02_desc),
    ("potd_2026_10_20_sol.svg", potd_d02_sol),
    # Day 03 (B, desc + sol)
    ("potd_2026_10_21_desc.svg", potd_d03_desc),
    ("potd_2026_10_21_sol.svg", potd_d03_sol),
    # Day 04 (A preserved PNG in desc, sol only)
    ("potd_2026_10_22_sol.svg", potd_d04_sol),
    # Day 05 (C, sol)
    ("potd_2026_10_23_sol.svg", potd_d05_sol),
    # Day 06 (C, sol)
    ("potd_2026_10_24_sol.svg", potd_d06_sol),
    # Day 07 (B, desc + sol)
    ("potd_2026_10_25_desc.svg", potd_d07_desc),
    ("potd_2026_10_25_sol.svg", potd_d07_sol),
    # Day 08 (C, desc + sol)
    ("potd_2026_10_26_desc.svg", potd_d08_desc),
    ("potd_2026_10_26_sol.svg", potd_d08_sol),
    # Day 09 (B, desc + sol)
    ("potd_2026_10_27_desc.svg", potd_d09_desc),
    ("potd_2026_10_27_sol.svg", potd_d09_sol),
    # Day 10 (D — skipped)
    # Day 11 (C, desc + sol)
    ("potd_2026_10_29_desc.svg", potd_d11_desc),
    ("potd_2026_10_29_sol.svg", potd_d11_sol),
    # Day 12 (C, desc + sol)
    ("potd_2026_10_30_desc.svg", potd_d12_desc),
    ("potd_2026_10_30_sol.svg", potd_d12_sol),
    # Day 13 (C, desc + sol)
    ("potd_2026_10_31_desc.svg", potd_d13_desc),
    ("potd_2026_10_31_sol.svg", potd_d13_sol),
    # Day 14 (C, desc + sol)
    ("potd_2026_11_01_desc.svg", potd_d14_desc),
    ("potd_2026_11_01_sol.svg", potd_d14_sol),
    # Day 15 (C, sol)
    ("potd_2026_11_02_sol.svg", potd_d15_sol),
    # Day 16 (C, sol)
    ("potd_2026_11_03_sol.svg", potd_d16_sol),
    # Day 17 (B, desc + sol)
    ("potd_2026_11_04_desc.svg", potd_d17_desc),
    ("potd_2026_11_04_sol.svg", potd_d17_sol),
    # Day 18 (B, sol)
    ("potd_2026_11_05_sol.svg", potd_d18_sol),
    # Day 19 (B, desc + sol)
    ("potd_2026_11_06_desc.svg", potd_d19_desc),
    ("potd_2026_11_06_sol.svg", potd_d19_sol),
    # Day 20 (C, desc + sol)
    ("potd_2026_11_07_desc.svg", potd_d20_desc),
    ("potd_2026_11_07_sol.svg", potd_d20_sol),
    # Day 21 (C, desc + sol)
    ("potd_2026_11_08_desc.svg", potd_d21_desc),
    ("potd_2026_11_08_sol.svg", potd_d21_sol),
    # Day 22 (B, desc + sol)
    ("potd_2026_11_09_desc.svg", potd_d22_desc),
    ("potd_2026_11_09_sol.svg", potd_d22_sol),
    # Day 23 (C, desc + sol)
    ("potd_2026_11_10_desc.svg", potd_d23_desc),
    ("potd_2026_11_10_sol.svg", potd_d23_sol),
    # Day 24 (C, desc + sol)
    ("potd_2026_11_11_desc.svg", potd_d24_desc),
    ("potd_2026_11_11_sol.svg", potd_d24_sol),
    # Day 25 (C, sol)
    ("potd_2026_11_12_sol.svg", potd_d25_sol),
    # Day 26 (C, sol)
    ("potd_2026_11_13_sol.svg", potd_d26_sol),
    # Day 27 (C, sol)
    ("potd_2026_11_14_sol.svg", potd_d27_sol),
    # Day 28 (B, desc + sol)
    ("potd_2026_11_15_desc.svg", potd_d28_desc),
    ("potd_2026_11_15_sol.svg", potd_d28_sol),
    # Day 29 (C, sol)
    ("potd_2026_11_16_sol.svg", potd_d29_sol),
    # Day 30 (C, sol)
    ("potd_2026_11_17_sol.svg", potd_d30_sol),
    # Day 31 (C, sol)
    ("potd_2026_11_18_sol.svg", potd_d31_sol),
    # Day 32 (C, sol)
    ("potd_2026_11_19_sol.svg", potd_d32_sol),
    # Day 33 (C, sol)
    ("potd_2026_11_20_sol.svg", potd_d33_sol),
    # Day 34 (B, desc + sol)
    ("potd_2026_11_21_desc.svg", potd_d34_desc),
    ("potd_2026_11_21_sol.svg", potd_d34_sol),
    # Day 35 (C, sol)
    ("potd_2026_11_22_sol.svg", potd_d35_sol),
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
    print(f"Generated {len(sizes)} Wave F2A SVGs ({n_desc} _desc + {n_sol} _sol) in {OUT_DIR}:")
    for fname, kb in sizes:
        print(f"  {fname:30s} {kb:6.1f} KB")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
