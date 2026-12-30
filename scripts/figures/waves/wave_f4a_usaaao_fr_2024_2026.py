#!/usr/bin/env python3
"""
Wave F4A Deterministic SVG Generator — USAAAO First Round 2024, 2025, 2026
(scripts/figures/waves/wave_f4a_usaaao_fr_2024_2026.py).

Imports exclusively from scripts/figures/ggb_engine.py (`theme="ggb_match"`) so
every First Round figure maintains 1:1 GeoGebra visual parity with Waves F1–F3B
while preserving all 35 existing Bucket A image tags (14 hand-made GeoGebra
`user-diagram` figures + 21 official exam diagram tags) completely untouched.

Outputs 50 deterministic SVGs (12 _desc.svg + 38 _sol.svg) across 38 figured
problems in js/data/usaaao_2024.js, usaaao_2025.js, and usaaao_2026.js into
assets/img/figures/usaaao_fr/.
"""

from __future__ import annotations

import math
import sys
from pathlib import Path

import numpy as np
from scipy.special import j1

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
    eq_size: float = 11.8,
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
    c.label(x + 15.0, y + 28.0, title, color="black", size=13.4, bold=True, halo=False)
    yy = y + 56.0
    for lbl, eq in rows:
        c.label(
            x + 15.0,
            yy,
            lbl,
            color="muted",
            size=11.0,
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
    """3D unit vector on Earth globe (lat, lon east positive)."""
    la = math.radians(lat_deg)
    lo = math.radians(lon_deg)
    return np.array([math.cos(la) * math.cos(lo), math.cos(la) * math.sin(lo), math.sin(la)])


# ===========================================================================
# USAAAO 2024 FIRST ROUND — 21 SVGs (6 _desc + 15 _sol across 15 entries)
# ===========================================================================


def fr2024_q1_desc() -> GGBCanvas:
    """MIThenge corridor compass alignment setup (neutral; no declination spoiled)."""
    c = GGBCanvas(width=900, height=455, theme="ggb_match", title="USAAAO 2024 Q1 — MIThenge Corridor Compass Alignment Setup")
    cx, cy = 275.0, 232.0
    R = 148.0

    c.circle(cx, cy, R, stroke="black", width=1.6, fill="card_fill", fill_opacity=0.35)
    c.dashed((cx, cy - R - 18), (cx, cy + R + 18), color="muted", width=1.2)
    c.dashed((cx - R - 18, cy), (cx + R + 18, cy), color="muted", width=1.2)
    c.label(cx, cy - R - 26, "N (0°)", color="black", size=11.6, bold=True, anchor="middle")
    c.label(cx, cy + R + 32, "S (180°)", color="black", size=11.6, bold=True, anchor="middle")
    c.label(cx + R + 24, cy + 4, "E (90°)", color="black", size=11.6, bold=True, anchor="start")
    c.label(cx - R - 24, cy + 4, "W (270°)", color="black", size=11.6, bold=True, anchor="end")

    # Corridor ray at Azimuth A = 245.81° (clockwise from North)
    az = math.radians(245.81)
    dx, dy = math.sin(az), -math.cos(az)
    nx, ny = -dy, dx
    hw = 10.0
    corridor_poly = [
        (cx - 50 * dx + hw * nx, cy - 50 * dy + hw * ny),
        (cx + (R - 22) * dx + hw * nx, cy + (R - 22) * dy + hw * ny),
        (cx + (R - 22) * dx - hw * nx, cy + (R - 22) * dy - hw * ny),
        (cx - 50 * dx - hw * nx, cy - 50 * dy - hw * ny),
    ]
    c.polygon(corridor_poly, stroke="blue", fill="blue", fill_opacity=0.14, width=1.6)
    c.vector((cx, cy), (cx + (R - 8) * dx, cy + (R - 8) * dy), color="crimson", width=2.2)

    sx, sy = cx + (R + 2) * dx, cy + (R + 2) * dy
    c.body(sx, sy, 14.0, kind="sun", label="Setting Sun (h = 0°)", label_offset=(-44, 38))

    pts = [(cx + 58.0 * math.sin(math.radians(deg)), cy - 58.0 * math.cos(math.radians(deg))) for deg in np.linspace(0.0, 245.81, 90)]
    c.polyline(pts, stroke="teal", width=2.0)
    c.label(cx + 68.0, cy + 54.0, "A = 245.81°", color="teal", size=11.4, bold=True, anchor="start")
    c.label(cx - 64.0, cy + 68.0, "MIT Infinite Corridor", color="blue", size=10.2, bold=True, anchor="middle")
    c.point(cx, cy, label="David", color="black", r=4.4, offset=(-26, -18), avoid_collisions=False, label_size=10.4)

    info_card(
        c, 540.0, 58.0, 326.0, "MIThenge Observation",
        [
            ("Observer latitude:", "\\phi = 42^\\circ 21' 33''\\text{ N}"),
            ("Corridor orientation:", "h = 0^\\circ,\\quad A = 245.81^\\circ"),
            ("Season constraint:", "< 6\\text{ mo after Dec 21 solstice}"),
            ("Find:", "\\text{Solar declination }\\delta\\text{ and date}"),
        ],
        row_h=60.0,
    )
    return c


def fr2024_q1_sol() -> GGBCanvas:
    """MIThenge 3D celestial sphere showing horizon triangle (NCP, Z, Sun at h=0°, A=245.81°)."""
    c = GGBCanvas(width=920, height=465, theme="ggb_match", title="USAAAO 2024 Q1 Solution — MIThenge Horizon Spherical Triangle")
    sp = Sphere3D(c, cx=262.0, cy=232.0, radius=164.0, az_deg=-42.0, el_deg=20.0)
    sp.draw_outline()

    phi = 42.3592
    dec = -17.625
    vZ = np.array([0.0, 0.0, 1.0])
    vP = np.array([0.0, math.cos(math.radians(phi)), math.sin(math.radians(phi))])
    vSun = horiz_vec(245.81, 0.0)
    vN = np.array([0.0, 1.0, 0.0])
    vS = np.array([0.0, -1.0, 0.0])
    vW = np.array([-1.0, 0.0, 0.0])
    vE = np.array([1.0, 0.0, 0.0])

    sp.draw_great_circle(vZ, color="black", front_width=2.0)
    sp.draw_great_circle(vP, color="muted", front_width=1.5)
    sp.draw_great_circle(np.array([1.0, 0.0, 0.0]), color="muted", front_width=1.3)

    pts_sun = np.array([eq_to_enu(phi, dec, h) for h in np.linspace(-180, 180, 140)])
    sp.draw_curve_3d(pts_sun, color="amber", front_width=2.0)

    sp.draw_geodesic_arc(vP, vZ, color="blue", front_width=2.6)
    sp.draw_geodesic_arc(vZ, vSun, color="teal", front_width=2.6)
    sp.draw_geodesic_arc(vP, vSun, color="crimson", front_width=2.6)

    sp.point_3d(vZ, label="Z", color="black", offset=(0, -16))
    sp.point_3d(vP, label="NCP (42.36°)", color="blue", offset=(56, -12))
    sp.point_3d(vSun, label="Sun (h=0°, A=245.8°)", color="crimson", offset=(-28, 34))
    sp.point_3d(vN, label="N", color="black", offset=(14, -8))
    sp.point_3d(vS, label="S", color="black", offset=(-14, 14))
    sp.point_3d(vW, label="W", color="black", offset=(-18, -10))
    sp.point_3d(vE, label="E", color="black", offset=(16, 4))

    m_pz = sp.project((vP + vZ) / np.linalg.norm(vP + vZ))[:2]
    m_zs = sp.project((vZ + vSun) / np.linalg.norm(vZ + vSun))[:2]
    m_ps = sp.project((vP + vSun) / np.linalg.norm(vP + vSun))[:2]
    c.label(m_pz[0] + 18, m_pz[1] - 4, "90° − φ", color="blue", size=10.2, bold=True, anchor="start")
    c.label(m_zs[0] - 14, m_zs[1] - 4, "90°", color="teal", size=10.2, bold=True, anchor="end")
    c.label(m_ps[0] + 16, m_ps[1] + 14, "90° − δ", color="crimson", size=10.2, bold=True, anchor="start")

    c.label(262.0, 438.0, "Setting Sun lies 24.19° South of West ⇒ δ = −17.63° (Jan 31)", color="black", size=10.6, bold=True, anchor="middle")

    info_card(
        c, 514.0, 38.0, 380.0, "MIThenge Solution",
        [
            ("Horizon law of cosines (h = 0°):", "\\sin\\delta = \\cos\\phi\\cos A"),
            ("Substitute φ & A:", "\\sin\\delta = \\cos(42.36^\\circ)\\cos(245.81^\\circ) = -0.3028"),
            ("Solar declination:", "\\delta = -17.63^\\circ"),
            ("Days after Dec 21 solstice:", "\\cos(\\omega\\Delta t) = 0.7612 ⇒ \\Delta t \\approx 41\\text{ d}"),
            ("Date (nearest choice):", "\\text{Jan 31 } \\approx \\text{ Jan 30 — Answer (b)}"),
        ],
        row_h=64.0,
        eq_size=11.2,
    )
    return c


def fr2024_q3_sol() -> GGBCanvas:
    """Geometric transit probability P = R_sun / a via equatorial belt on unit sky sphere."""
    c = GGBCanvas(width=920, height=460, theme="ggb_match", title="USAAAO 2024 Q3 Solution — Solid-Angle Transit Probability Band")
    cx, cy, R = 252.0, 232.0, 154.0
    c.circle(cx, cy, R, stroke="black", width=1.8, fill="card_fill", fill_opacity=0.25)

    beta_vis = math.radians(14.0)
    top_pts, bot_pts = [], []
    for t in np.linspace(-math.pi / 2, math.pi / 2, 70):
        x = cx + R * math.cos(beta_vis) * math.sin(t)
        y_top = cy - R * math.sin(beta_vis) + 20.0 * math.cos(t)
        y_bot = cy + R * math.sin(beta_vis) + 20.0 * math.cos(t)
        top_pts.append((x, y_top))
        bot_pts.append((x, y_bot))
    c.polygon(top_pts + list(reversed(bot_pts)), stroke="teal", fill="teal", fill_opacity=0.22, width=1.6)
    back_top = [(cx + R * math.cos(beta_vis) * math.sin(t), cy - R * math.sin(beta_vis) - 20.0 * math.cos(t)) for t in np.linspace(-math.pi / 2, math.pi / 2, 50)]
    back_bot = [(cx + R * math.cos(beta_vis) * math.sin(t), cy + R * math.sin(beta_vis) - 20.0 * math.cos(t)) for t in np.linspace(-math.pi / 2, math.pi / 2, 50)]
    c.polyline(back_top, stroke="teal", width=1.3, dash="5,4")
    c.polyline(back_bot, stroke="teal", width=1.3, dash="5,4")

    c.dashed((cx - R - 18, cy), (cx + R + 18, cy), color="muted", width=1.3)
    c.body(cx, cy, 19.0, kind="sun", label="Sun (R_☉)", label_offset=(-24, -36))
    ex, ey = cx + 84.0, cy
    c.point(ex, ey, label="Earth (1 AU)", color="blue", r=5.0, offset=(0, 34), avoid_collisions=False, label_size=10.0)

    c.segment((cx, cy - 19.0), (cx + R * math.cos(beta_vis), cy - R * math.sin(beta_vis)), color="crimson", width=1.8)
    c.segment((cx, cy + 19.0), (cx + R * math.cos(beta_vis), cy + R * math.sin(beta_vis)), color="crimson", width=1.8)
    c.label(cx + R + 10, cy - 26, "+β_{max}", color="crimson", size=10.6, bold=True, anchor="start")
    c.label(cx + R + 10, cy + 32, "−β_{max}", color="crimson", size=10.6, bold=True, anchor="start")
    c.label(cx, cy - R - 18, "Observer Sky Sphere (Solid Angle 4π sr)", color="black", size=11.4, bold=True, anchor="middle")
    c.label(cx, cy + R + 24, "Transit visible only inside equatorial band |β| ≤ R_☉ / a", color="teal", size=10.6, bold=True, anchor="middle")

    info_card(
        c, 514.0, 44.0, 376.0, "Geometric Transit Probability",
        [
            ("Maximum ecliptic latitude:", "\\sin\\beta_{max} = (R_\\odot + R_\\oplus)/a \\approx R_\\odot / a"),
            ("Band solid angle on sphere:", "\\Omega = 2\\pi \\cdot (2 R_\\odot / a) = 4\\pi R_\\odot / a"),
            ("Probability ratio Ω / 4π:", "P_{transit} = R_\\odot / a"),
            ("Substitute R_☉ & 1 AU:", "P = (6.957\\times 10^8) / (1.496\\times 10^{11})"),
            ("Exact result:", "P = 0.00465 = 0.47%\\text{ — Answer (d)}"),
        ],
        row_h=64.0,
        eq_size=11.3,
    )
    return c


def fr2024_q7_sol() -> GGBCanvas:
    """Rocket periapsis from launch speed & orbital area A = pi a b (exact Keplerian ellipse)."""
    c = GGBCanvas(width=920, height=455, theme="ggb_match", title="USAAAO 2024 Q7 Solution — Exact Rocket Ellipse from Orbital Area")
    mu = 3.986e14
    Re = 6.378e6
    v0 = 10405.0
    eps = 0.5 * v0 * v0 - mu / Re
    a_m = -mu / (2.0 * eps)
    b_m = 1.438e15 / (math.pi * a_m)
    c_m = math.sqrt(a_m ** 2 - b_m ** 2)
    e = c_m / a_m

    sc = 152.0 / (a_m / 1e6)
    a_px = (a_m / 1e6) * sc
    b_px = (b_m / 1e6) * sc
    c_px = (c_m / 1e6) * sc
    re_px = (Re / 1e6) * sc

    cx_e, cy_e = 246.0, 224.0
    fx, fy = cx_e + c_px, cy_e

    orb = Orbit2D(c, fx=fx, fy=fy, a=a_px, e=e, omega_deg=0.0)
    orb.draw(stroke="blue", width=2.5)

    c.dashed((cx_e - a_px - 12, cy_e), (cx_e + a_px + 18, cy_e), color="muted", width=1.2)
    c.dashed((cx_e, cy_e - b_px - 14), (cx_e, cy_e + b_px + 14), color="muted", width=1.2)

    c.circle(fx, fy, re_px, stroke="teal", fill="teal", fill_opacity=0.22, width=1.8)
    c.point(fx, fy, label="Earth (F₁)", color="teal", r=4.0, offset=(-6, 56), avoid_collisions=False, label_size=10.0)

    c.point(cx_e, cy_e, label="O", color="black", r=3.8, offset=(-12, 18), avoid_collisions=False, label_size=10.4)
    c.segment((cx_e, cy_e), (cx_e, cy_e - b_px), color="purple", width=2.0)
    c.label(cx_e - 8, cy_e - b_px / 2, "b = 19.2 Mm", color="purple", size=10.2, bold=True, anchor="end")

    c.segment((cx_e, cy_e), (fx, fy), color="amber", width=2.2)
    c.label((cx_e + fx) / 2, cy_e - 15, "c = 14.1 Mm", color="amber", size=10.0, bold=True, anchor="middle")

    p_per = orb.periapsis()
    p_aph = orb.apoapsis()
    c.segment((fx, fy), p_per, color="crimson", width=2.6)
    c.point(p_per[0], p_per[1], label="Periapsis", color="crimson", r=5.0, offset=(14, -22), avoid_collisions=False, label_size=10.2)
    c.label((fx + p_per[0]) / 2 + 28, fy + 24, "r_{p} = 9.7 Mm", color="crimson", size=10.2, bold=True, anchor="middle")
    c.point(p_aph[0], p_aph[1], label="Apoapsis (37.9 Mm)", color="blue", r=4.4, offset=(56, -24), avoid_collisions=False, label_size=9.6)

    c.segment((cx_e - a_px, cy_e + b_px + 26), (cx_e, cy_e + b_px + 26), color="blue", width=1.6)
    c.label(cx_e - a_px / 2, cy_e + b_px + 42, "a = 23.8 Mm", color="blue", size=10.4, bold=True, anchor="middle")
    c.label(cx_e - 68, cy_e + 46, "Area A = π a b", color="blue", size=10.0, bold=True, anchor="middle")

    info_card(
        c, 520.0, 38.0, 372.0, "Periapsis from Area",
        [
            ("Specific orbital energy:", "\\varepsilon = v_0^2/2 - \\mu/R_\\oplus = -8.37\\times 10^6\\text{ J/kg}"),
            ("Semi-major axis (vis-viva):", "a = -\\mu / (2\\varepsilon) = 2.38\\times 10^7\\text{ m}"),
            ("Semi-minor axis (A = πab):", "b = A / (\\pi a) = 1.92\\times 10^7\\text{ m}"),
            ("Focal offset c:", "c = \\sqrt{a^2 - b^2} = 1.41\\times 10^7\\text{ m}"),
            ("Periapsis distance:", "r_p = a - c = 9700\\text{ km} \\approx 10000\\text{ km — (a)}"),
        ],
        row_h=64.0,
        eq_size=11.3,
    )
    return c


def fr2024_q9_sol() -> GGBCanvas:
    """Mars vs Earth trigonometric parallax distance horizon & cubic volume scaling (1.524^3)."""
    c = GGBCanvas(width=920, height=455, theme="ggb_match", title="USAAAO 2024 Q9 Solution — Parallax Horizon & Cubic Volume Scaling")
    draw_box(c, 34.0, 28.0, 466.0, 178.0)
    c.label(267.0, 50.0, "Fixed Resolution p_{min} = 0.01''  ⇒  Horizon d_{max} = a / p_{min} ∝ a", color="black", size=11.2, bold=True, anchor="middle")

    sx, sy = 92.0, 126.0
    c.body(sx, sy, 10.0, kind="sun", label="Sun", label_offset=(-24, 4))
    e_h = 24.0
    m_h = 24.0 * 1.524
    dE = 190.0
    dM = dE * 1.524
    c.segment((sx, sy - e_h), (sx, sy + e_h), color="blue", width=2.4)
    c.segment((sx, sy - e_h), (sx + dE, sy), color="blue", width=1.8)
    c.segment((sx, sy + e_h), (sx + dE, sy), color="blue", width=1.8)
    c.point(sx + dE, sy, label="d_{E} = 100 pc", color="blue", r=4.6, offset=(0, 22), avoid_collisions=False, label_size=10.0)
    c.label(sx + 10, sy - e_h - 6, "1 AU", color="blue", size=9.6, bold=True, anchor="start")

    c.segment((sx, sy - m_h), (sx, sy + m_h), color="crimson", width=2.0, dash="4,3")
    c.segment((sx, sy - m_h), (sx + dM, sy), color="crimson", width=1.8, dash="5,3")
    c.segment((sx, sy + m_h), (sx + dM, sy), color="crimson", width=1.8, dash="5,3")
    c.point(sx + dM, sy, label="d_{M} = 152.4 pc", color="crimson", r=4.8, offset=(-24, -22), avoid_collisions=False, label_size=10.0)
    c.label(sx + 10, sy + m_h + 14, "1.524 AU (Mars)", color="crimson", size=9.6, bold=True, anchor="start")
    c.dashed((sx, sy), (sx + dM + 14, sy), color="muted", width=1.1)

    draw_box(c, 34.0, 222.0, 466.0, 206.0)
    c.label(267.0, 244.0, "Surveyable 3D Volume V = (4/3) π d_{max}³  ∝  a³", color="black", size=11.4, bold=True, anchor="middle")
    scx, scy = 267.0, 334.0
    rE = 46.0
    rM = rE * 1.524
    c.circle(scx, scy, rM, stroke="crimson", fill="crimson", fill_opacity=0.12, width=2.2)
    c.circle(scx, scy, rE, stroke="blue", fill="blue", fill_opacity=0.20, width=2.2)
    c.body(scx, scy, 5.5, kind="sun")
    c.vector((scx, scy), (scx + rE, scy), color="blue", width=1.8)
    c.vector((scx, scy), (scx - rM * 0.85, scy - rM * 0.52), color="crimson", width=1.8)
    c.label(scx + rM + 16, scy + 4, "Earth Sphere (1.00×)", color="blue", size=10.0, bold=True, anchor="start")
    c.label(scx - rM - 16, scy - 24, "Mars Sphere (3.54×)", color="crimson", size=10.0, bold=True, anchor="end")

    info_card(
        c, 524.0, 44.0, 366.0, "Parallax Volume Scaling",
        [
            ("Maximum parallax distance:", "d_{max} = a / p_{min} \\propto a"),
            ("Uniform stellar density n:", "N = n \\cdot (4/3)\\pi d_{max}^3 \\propto a^3"),
            ("Mars semi-major axis:", "a_{Mars} / a_{Earth} = 1.524"),
            ("Star count ratio:", "N_{Mars} / N_{Earth} = (1.524)^3 = 3.54"),
            ("Closest choice:", "3.54 \\approx 4\\text{ — Answer (d)}"),
        ],
        row_h=64.0,
        eq_size=11.6,
    )
    return c


def fr2024_q10_desc() -> GGBCanvas:
    """Zero-obliquity planet celestial sphere setup for M52 observability (no window values spoiled)."""
    c = GGBCanvas(width=900, height=455, theme="ggb_match", title="USAAAO 2024 Q10 — Zero-Obliquity Planet & M52 Observability Setup")
    sp = Sphere3D(c, cx=264.0, cy=230.0, radius=164.0, az_deg=-38.0, el_deg=18.0)
    sp.draw_outline()

    phi = 42.20
    vZ = np.array([0.0, 0.0, 1.0])
    vP = np.array([0.0, math.cos(math.radians(phi)), math.sin(math.radians(phi))])

    sp.draw_great_circle(vZ, color="black", front_width=2.0)
    alm_30 = np.array([horiz_vec(az, 30.0) for az in np.linspace(0, 360, 120)])
    twi_18 = np.array([horiz_vec(az, -18.0) for az in np.linspace(0, 360, 120)])
    sp.draw_curve_3d(alm_30, color="teal", front_width=1.9)
    sp.draw_curve_3d(twi_18, color="purple", front_width=1.8)

    sp.draw_great_circle(vP, color="amber", front_width=2.2)
    m52_path = np.array([eq_to_enu(phi, 60.0, h) for h in np.linspace(-180, 180, 120)])
    sp.draw_curve_3d(m52_path, color="blue", front_width=2.2)

    sp.point_3d(vZ, label="Z", color="black", offset=(0, -16))
    sp.point_3d(vP, label="NCP (42.2°)", color="black", offset=(48, -10))
    sp.point_3d(eq_to_enu(phi, 60.0, -55.0), label="M52 (δ = +60°)", color="blue", offset=(-56, -12))
    sp.point_3d(eq_to_enu(phi, 0.0, -140.0), label="Sun (δ = 0°)", color="amber", offset=(-42, 18))
    c.label(106.0, 152.0, "h = +30°", color="teal", size=10.2, bold=True, anchor="end")
    c.label(104.0, 306.0, "h = −18°", color="purple", size=10.2, bold=True, anchor="end")

    info_card(
        c, 514.0, 56.0, 356.0, "Observability Constraints",
        [
            ("Planet & observer:", "\\varepsilon = 0^\\circ\\text{ (always }\\delta_\\odot = 0^\\circ\\text{)},\\; \\phi = 42.20^\\circ\\text{ N}"),
            ("Target M52:", "\\alpha = 0^h,\\quad \\delta = +60^\\circ"),
            ("Altitude threshold:", "h_{M52} \\ge +30^\\circ"),
            ("Astronomical night:", "h_\\odot \\le -18^\\circ"),
            ("Find:", "\\text{Earliest date after Vernal Equinox}"),
        ],
        row_h=58.0,
        eq_size=11.4,
    )
    return c


def fr2024_q10_sol() -> GGBCanvas:
    """Exact LST / Hour-Angle window overlap for M52 (|H|<=6.85h) and astronomical night (|H_sun|>=7.64h)."""
    c = GGBCanvas(width=920, height=465, theme="ggb_match", title="USAAAO 2024 Q10 Solution — Coupled M52 & Twilight Hour-Angle Windows")
    p = Plot2D(
        c,
        rect=(66.0, 48.0, 444.0, 344.0),
        xlim=(-12.0, 12.0), ylim=(-60.0, 82.0),
        xlabel="Local Sidereal Time  LST (hours, relative to α_{M52} = 0ʰ)",
        ylabel="Altitude h (degrees)",
        title="Altitude Curves at Earliest Overlap (α_☉ = +0.79ʰ)",
        xticks=[-12, -8, -4, 0, 4, 8, 12],
        yticks=[-60, -40, -18, 0, 30, 60, 80],
    )
    phi = math.radians(42.20)
    dec_m = math.radians(60.0)
    lst = np.linspace(-12.0, 12.0, 400)
    H_m = np.radians(lst * 15.0)
    h_m52 = np.degrees(np.arcsin(np.sin(phi) * np.sin(dec_m) + np.cos(phi) * np.cos(dec_m) * np.cos(H_m)))
    H_s = np.radians((lst - 0.79) * 15.0)
    h_sun = np.degrees(np.arcsin(np.cos(phi) * np.cos(H_s)))

    x_m1, _ = p.pt(-6.85, 30.0)
    x_m2, _ = p.pt(6.85, 30.0)
    _, y_top = p.pt(0.0, 82.0)
    _, y_30 = p.pt(0.0, 30.0)
    c.polygon([(x_m1, y_top), (x_m2, y_top), (x_m2, y_30), (x_m1, y_30)], stroke="none", fill="blue", fill_opacity=0.10, layer="fills")

    x_left, _ = p.pt(-12.0, -18.0)
    x_s1, _ = p.pt(-6.85, -18.0)
    x_s2, _ = p.pt(8.43, -18.0)
    x_right, _ = p.pt(12.0, -18.0)
    _, y_m18 = p.pt(0.0, -18.0)
    _, y_bot = p.pt(0.0, -60.0)
    c.polygon([(x_left, y_m18), (x_s1, y_m18), (x_s1, y_bot), (x_left, y_bot)], stroke="none", fill="purple", fill_opacity=0.12, layer="fills")
    c.polygon([(x_s2, y_m18), (x_right, y_m18), (x_right, y_bot), (x_s2, y_bot)], stroke="none", fill="purple", fill_opacity=0.12, layer="fills")

    p.hline(0.0, color="muted", dash="3,3", width=1.2)
    p.hline(30.0, color="teal", dash="5,4", width=1.6)
    p.hline(-18.0, color="purple", dash="5,4", width=1.6)
    p.vline(-6.85, color="crimson", dash="4,4", width=1.8)

    p.curve(lst, h_m52, color="blue", width=2.6)
    p.curve(lst, h_sun, color="amber", width=2.5)

    p.marker(-6.85, 30.0, label="M52 reaches 30°", color="blue", r=5.0, offset=(60, -16), label_size=9.6)
    p.marker(-6.85, -18.0, label="Dawn (−18°)", color="crimson", r=5.0, offset=(48, 16), label_size=9.6)
    c.label(*p.pt(0.0, 62.0), "M52 (δ = +60°)", color="blue", size=10.2, bold=True, anchor="middle")
    c.label(*p.pt(4.6, 20.0), "Sun (δ = 0°)", color="amber", size=10.2, bold=True, anchor="start")
    c.label(*p.pt(-9.5, -48.0), "Night", color="purple", size=9.8, bold=True, anchor="middle")

    info_card(
        c, 534.0, 44.0, 360.0, "Earliest Date Derivation",
        [
            ("M52 above 30° (δ = 60°):", "\\cos H_{M52} \\ge -0.2206 ⇒ |H_{M52}| \\le 6.85^h"),
            ("Night (h_☉ ≤ −18°, δ_☉ = 0°):", "\\cos H_\\odot \\le -0.4171 ⇒ |H_\\odot| \\ge 7.64^h"),
            ("Overlap onset (dawn):", "\\alpha_\\odot = LST - H_\\odot = -6.85^h - (-7.64^h)"),
            ("Minimum Solar RA:", "\\alpha_\\odot = +0.79^h \\approx 11.9^\\circ \\approx \\text{Apr 2}"),
            ("Earliest listed option:", "\\text{April 21st — Answer (a)}"),
        ],
        row_h=64.0,
        eq_size=11.3,
    )
    return c


def fr2024_q11_12_desc() -> GGBCanvas:
    """Deep vertical cylindrical shaft (r=10m, depth=10km) collimating sunlight setup."""
    c = GGBCanvas(width=900, height=455, theme="ggb_match", title="USAAAO 2024 Q11–12 — Deep Vertical Shaft Solar Zenith Setup")
    cx = 264.0
    y_top, y_bot = 152.0, 386.0
    hw = 34.0

    c.polygon([(52.0, y_top), (cx - hw, y_top), (cx - hw, y_bot), (52.0, y_bot)], stroke="muted", fill="card_fill", fill_opacity=0.85, width=1.4)
    c.polygon([(cx + hw, y_top), (476.0, y_top), (476.0, y_bot), (cx + hw, y_bot)], stroke="muted", fill="card_fill", fill_opacity=0.85, width=1.4)
    c.segment((cx - hw, y_top), (cx - hw, y_bot), color="black", width=2.4)
    c.segment((cx + hw, y_top), (cx + hw, y_bot), color="black", width=2.4)
    c.segment((cx - hw, y_bot), (cx + hw, y_bot), color="black", width=2.4)
    c.segment((52.0, y_top), (cx - hw, y_top), color="teal", width=2.2)
    c.segment((cx + hw, y_top), (476.0, y_top), color="teal", width=2.2)

    c.dashed((cx, 54.0), (cx, y_bot), color="muted", width=1.2)
    c.body(cx, 76.0, 20.0, kind="sun", label="Sun near Zenith", label_offset=(82, 0))

    c.segment((cx - 18, 96), (cx + hw - 4, y_bot), color="amber", width=1.6, dash="5,3")
    c.segment((cx + 18, 96), (cx - hw + 4, y_bot), color="amber", width=1.6, dash="5,3")

    c.segment((cx - hw, y_top - 16), (cx + hw, y_top - 16), color="blue", width=1.8)
    c.label(cx, y_top - 24, "2 R_{h} = 20 m", color="blue", size=10.6, bold=True, anchor="middle")
    c.segment((cx + hw + 30, y_top), (cx + hw + 30, y_bot), color="crimson", width=1.8)
    c.label(cx + hw + 40, (y_top + y_bot) / 2 + 4, "Depth D = 10 km", color="crimson", size=10.4, bold=True, anchor="start")
    c.point(cx, y_bot - 4, label="Joe (bottom)", color="black", r=4.6, offset=(0, 24), avoid_collisions=False, label_size=10.6)
    c.label(264.0, 434.0, "Horizontal width exaggerated (true aspect ratio 2R_{h}/D = 2×10⁻³ rad)", color="muted", size=9.8, anchor="middle")

    info_card(
        c, 514.0, 56.0, 356.0, "Deep Shaft Observation",
        [
            ("Cylindrical shaft:", "R_h = 10\\text{ m},\\quad D = 10\\text{ km}"),
            ("Zenith-passage dates:", "\\text{Nov 2  and  Feb 9}"),
            ("Find Q11:", "\\text{Joe's geographic latitude }\\phi"),
            ("Find Q12:", "\\text{Longest daily sunlight duration }\\Delta t"),
        ],
        row_h=64.0,
        eq_size=11.6,
    )
    return c


def fr2024_q11_12_sol() -> GGBCanvas:
    """Solar declination zenith passage (14°38' S) + finite solar disk transit across collimator."""
    c = GGBCanvas(width=920, height=476, theme="ggb_match", title="USAAAO 2024 Q11–12 Solution — Zenith Latitude & Finite-Disk Transit")
    draw_box(c, 36.0, 24.0, 466.0, 174.0)
    c.label(269.0, 46.0, "Part 12: Total Grazing Span  Δθ = θ_{hole} + θ_☉ = 11.31 mrad", color="black", size=11.2, bold=True, anchor="middle")

    cx, y_top, y_bot = 269.0, 112.0, 184.0
    c.segment((cx - 24, y_top), (cx - 24, y_bot), color="black", width=2.2)
    c.segment((cx + 24, y_top), (cx + 24, y_bot), color="black", width=2.2)
    c.segment((cx - 24, y_bot), (cx + 24, y_bot), color="black", width=2.2)

    c.circle(cx - 72, 82.0, 20.0, stroke="amber", fill="gold_fill", fill_opacity=0.45, width=1.8)
    c.segment((cx - 52, 82.0), (cx + 24, y_bot), color="crimson", width=1.6, dash="4,3")
    c.label(cx - 102, 84.0, "First ray (E limb)", color="crimson", size=9.4, bold=True, anchor="end")

    c.circle(cx + 72, 82.0, 20.0, stroke="amber", fill="gold_fill", fill_opacity=0.45, width=1.8)
    c.segment((cx + 52, 82.0), (cx - 24, y_bot), color="blue", width=1.6, dash="4,3")
    c.label(cx + 102, 84.0, "Last ray (W limb)", color="blue", size=9.4, bold=True, anchor="start")
    c.vector((cx - 42, 82.0), (cx + 42, 82.0), color="teal", width=2.2)
    c.label(cx, 72.0, "ω_⊕ cos δ", color="teal", size=10.0, bold=True, anchor="middle")

    p = Plot2D(
        c,
        rect=(78.0, 228.0, 424.0, 186.0),
        xlim=(0.0, 365.0), ylim=(-26.0, 26.0),
        xlabel="Day of Year (Jan 1 = 0, Dec 21 = 355)",
        ylabel="Solar Dec δ (°)",
        title="Part 11: Zenith Passage Dates (δ_☉ = φ = −14°38')",
        xticks=[0, 90, 180, 270, 365],
        yticks=[-23.4, -14.6, 0, 14.6, 23.4],
    )
    days = np.linspace(0.0, 365.0, 300)
    dec = np.degrees(np.arcsin(-math.sin(math.radians(23.44)) * np.cos(2.0 * math.pi * (days + 10.0) / 365.25)))
    p.hline(0.0, color="muted", dash="3,3", width=1.1)
    p.hline(-14.63, color="crimson", dash="5,4", width=1.7)
    p.curve(days, dec, color="blue", width=2.4)
    p.marker(40.0, -14.63, label="Feb 9", color="crimson", r=4.6, offset=(16, 16), label_size=9.6)
    p.marker(306.0, -14.63, label="Nov 2", color="crimson", r=4.6, offset=(-16, 16), label_size=9.6)
    c.label(*p.pt(175.0, -10.5), "φ = 14° 38' S", color="crimson", size=9.8, bold=True, anchor="middle")

    info_card(
        c, 524.0, 36.0, 368.0, "Q11 & Q12 Solution",
        [
            ("Q11 Zenith latitude:", "\\Delta t = 49.5\\text{ d from Dec 21} ⇒ \\phi = 14^\\circ 38'\\text{ S}"),
            ("Shaft angular diameter:", "\\theta_{hole} = 2R_h / D = 2.00\\times 10^{-3}\\text{ rad}"),
            ("Solar angular diameter:", "\\theta_\\odot = 2R_\\odot / 1\\text{ AU} = 9.31\\times 10^{-3}\\text{ rad}"),
            ("Total angular span:", "\\Delta\\theta = \\theta_{hole} + \\theta_\\odot = 1.131\\times 10^{-2}\\text{ rad}"),
            ("Transit duration Δt:", "\\Delta t = \\Delta\\theta / (\\omega_\\oplus\\cos\\delta) = 160.7\\text{ s (2m 41s)}"),
        ],
        row_h=64.0,
        eq_size=11.1,
    )
    return c


def fr2024_q13_sol() -> GGBCanvas:
    """Binary star kinematics snapshot solution: equal-mass twin ellipse sharing focus CM = (-c, 0)."""
    c = GGBCanvas(width=920, height=455, theme="ggb_match", title="USAAAO 2024 Q13 Solution — Binary Barycenter at Focus (-c, 0)")
    a_px, b_px = 104.0, 66.0
    c_px = math.sqrt(a_px ** 2 - b_px ** 2)
    ox, oy = 362.0, 228.0
    cmx, cmy = ox - c_px, oy
    o2x, o2y = ox - 2.0 * c_px, oy

    c.vector((56.0, oy), (ox + a_px + 26, oy), color="muted", width=1.4)
    c.vector((ox, oy + b_px + 48), (ox, oy - b_px - 44), color="muted", width=1.4)
    c.label(ox + a_px + 30, oy + 4, "x", color="muted", size=11.4, math=True, anchor="start")
    c.label(ox + 10, oy - b_px - 36, "y", color="muted", size=11.4, math=True, anchor="start")

    t = np.linspace(0, 2 * math.pi, 180)
    pts1 = [(ox + a_px * math.cos(th), oy - b_px * math.sin(th)) for th in t]
    c.polyline(pts1, stroke="blue", width=2.6)
    c.label(ox + 58, oy - b_px - 14, "Observed Orbit of M₁", color="blue", size=10.4, bold=True, anchor="middle")

    pts2 = [(o2x + a_px * math.cos(th), o2y - b_px * math.sin(th)) for th in t]
    c.polyline(pts2, stroke="crimson", width=2.2, dash="6,4")
    c.label(o2x - 16, o2y - b_px - 14, "Companion Orbit (M₂ = M₁)", color="crimson", size=10.2, bold=True, anchor="middle")

    p1 = (ox, oy - b_px)
    p2 = (o2x, oy + b_px)
    c.segment(p1, p2, color="teal", width=2.2)

    c.point(p1[0], p1[1], label="M₁ (0, b)", color="blue", r=6.2, offset=(-16, -16), avoid_collisions=False, label_size=10.6)
    c.point(cmx, cmy, label="CM (−c, 0)", color="teal", r=5.4, offset=(-14, -20), avoid_collisions=False, label_size=10.4)
    c.point(p2[0], p2[1], label="M₂ (−2c, −b)", color="crimson", r=6.2, offset=(14, 22), avoid_collisions=False, label_size=10.6)
    c.point(ox, oy, label="(0, 0)", color="black", r=3.4, offset=(18, 16), avoid_collisions=False, label_size=9.6)
    c.point(ox + c_px, oy, label="(+c, 0)", color="muted", r=3.4, offset=(0, 16), avoid_collisions=False, label_size=9.2)

    c.label((p1[0] + cmx) / 2 + 12, (p1[1] + cmy) / 2 + 8, "r₁", color="teal", size=11.0, math=True, anchor="start")
    c.label((p2[0] + cmx) / 2 - 14, (p2[1] + cmy) / 2 - 4, "r₂", color="teal", size=11.0, math=True, anchor="end")

    info_card(
        c, 534.0, 44.0, 358.0, "Barycenter Focus Check",
        [
            ("Kepler focus rule:", "\\text{CM must lie at a focus } (\\pm c,\\; 0)"),
            ("Focal offset c:", "c = \\sqrt{a^2 - b^2}"),
            ("Test choice (d):", "M_2 = M_1,\\quad \\vec{r}_2 = (-2c,\\; -b)"),
            ("Midpoint = CM:", "\\vec{R}_{CM} = [(0,b) + (-2c,-b)] / 2 = (-c, 0)"),
            ("Exact focus match:", "\\text{Shared left focus } (-c, 0) \\text{ — Answer (d)}"),
        ],
        row_h=64.0,
        eq_size=11.3,
    )
    return c


def fr2024_q14_sol() -> GGBCanvas:
    """Solar differential rotation: equatorial vs 60° S latitude circles & synodic lap period (126 d)."""
    c = GGBCanvas(width=920, height=455, theme="ggb_match", title="USAAAO 2024 Q14 Solution — Solar Differential Rotation Synodic Lap")
    sp = Sphere3D(c, cx=256.0, cy=228.0, radius=154.0, az_deg=-25.0, el_deg=18.0)
    sp.draw_outline(fill="gold_fill", fill_opacity=0.22)

    pN = sp.project(np.array([0.0, 0.0, 1.0]))[:2]
    pS = sp.project(np.array([0.0, 0.0, -1.0]))[:2]
    c.dashed((pN[0], pN[1] - 22), (pS[0], pS[1] + 22), color="muted", width=1.4)
    c.label(pN[0], pN[1] - 30, "Solar Rotation Axis", color="muted", size=10.2, bold=True, anchor="middle")

    eq_pts = np.array([geo_vec(0.0, lon) for lon in np.linspace(-180, 180, 120)])
    s60_pts = np.array([geo_vec(-60.0, lon) for lon in np.linspace(-180, 180, 120)])
    sp.draw_curve_3d(eq_pts, color="crimson", front_width=2.8)
    sp.draw_curve_3d(s60_pts, color="blue", front_width=2.6)

    p_c = sp.project(np.array([0.0, 0.0, 0.0]))[:2]
    p_eq = sp.project(geo_vec(0.0, 18.0))[:2]
    p_60_ax = sp.project(np.array([0.0, 0.0, -math.sin(math.radians(60.0))]))[:2]
    p_60 = sp.project(geo_vec(-60.0, 18.0))[:2]
    c.segment(p_c, p_eq, color="crimson", width=1.8, dash="4,3")
    c.segment(p_60_ax, p_60, color="blue", width=1.8, dash="4,3")

    p_eq_next = sp.project(geo_vec(0.0, 46.0))[:2]
    p_60_next = sp.project(geo_vec(-60.0, 46.0))[:2]
    c.vector(p_eq, p_eq_next, color="crimson", width=2.4)
    c.vector(p_60, p_60_next, color="blue", width=2.2)

    sp.point_3d(geo_vec(0.0, 18.0), label="Equator (T₀ = 25.0 d)", color="crimson", offset=(-28, -28))
    sp.point_3d(geo_vec(-60.0, 18.0), label="60° S (T_{60} = 31.3 d)", color="blue", offset=(-10, 24))
    c.label(p_60_ax[0] - 10, p_60_ax[1] + 6, "r_{60} = ½ R_☉", color="blue", size=10.0, bold=True, anchor="end")
    c.label(p_c[0] - 18, p_c[1] - 12, "r₀ = R_☉", color="crimson", size=10.0, bold=True, anchor="end")
    c.label(256.0, 434.0, "Faster equatorial spot laps 60° S spot once every 125.4 days", color="black", size=10.6, bold=True, anchor="middle")

    info_card(
        c, 524.0, 44.0, 366.0, "Differential Rotation",
        [
            ("Equatorial period (v₀ = 2021):", "T_0 = 2\\pi R_\\odot / v_0 = 25.03\\text{ d}"),
            ("60° S radius (cos 60° = 0.5):", "r_{60} = 0.5\\,R_\\odot"),
            ("60° S period (v_{60} = 809):", "T_{60} = 2\\pi(0.5 R_\\odot) / v_{60} = 31.27\\text{ d}"),
            ("Synodic lap period:", "T_{lap} = T_0 T_{60} / (T_{60} - T_0)"),
            ("Exact result:", "T_{lap} = 125.4\\text{ d} \\approx 126\\text{ d — Answer (e)}"),
        ],
        row_h=64.0,
        eq_size=11.4,
    )
    return c


def fr2024_q15_sol() -> GGBCanvas:
    """Relativistic proton (0.9c) Coulomb potential barrier & classical turning point r_min = 1.19e-18 m."""
    c = GGBCanvas(width=920, height=460, theme="ggb_match", title="USAAAO 2024 Q15 Solution — Relativistic Proton Classical Turning Point")
    p = Plot2D(
        c,
        rect=(78.0, 46.0, 432.0, 344.0),
        xlim=(0.0, 5.5), ylim=(0.0, 3.2),
        xlabel="Proton–Proton Separation r (10⁻¹⁸ m)",
        ylabel="Energy (10⁻¹⁰ J)",
        title="Coulomb Barrier U(r) vs. Relativistic K (v = 0.9c)",
        xticks=[0, 1, 2, 3, 4, 5],
        yticks=[0, 0.5, 1.0, 1.5, 2.0, 2.5, 3.0],
    )
    r_arr = np.linspace(0.74, 5.4, 300)
    U_arr = 2.307 / r_arr
    K_rel = 1.946
    r_rel = 2.307 / K_rel
    K_cls = 0.5 * 1.6726e-27 * (0.9 * 2.9979e8) ** 2 / 1e-10
    r_cls = 2.307 / K_cls

    x0, _ = p.pt(0.0, 0.0)
    x_f, _ = p.pt(r_rel, 0.0)
    _, y_top = p.pt(0.0, 3.2)
    _, y_bot = p.pt(0.0, 0.0)
    c.polygon([(x0, y_top), (x_f, y_top), (x_f, y_bot), (x0, y_bot)], stroke="none", fill="crimson", fill_opacity=0.14, layer="fills")

    p.curve(r_arr, U_arr, color="blue", width=2.6)
    p.hline(K_rel, color="crimson", dash="5,4", width=2.0)
    p.vline(r_rel, color="crimson", dash="4,4", width=1.6)
    p.hline(K_cls, color="muted", dash="4,4", width=1.5)
    p.vline(r_cls, color="muted", dash="4,4", width=1.3)

    p.marker(r_rel, K_rel, label="Relativistic r_{min} = 1.19×10⁻¹⁸ m", color="crimson", r=5.4, offset=(118, 16), label_size=9.6)
    p.marker(r_cls, K_cls, label="Classical ½mv² (3.79×10⁻¹⁸ m)", color="muted", r=4.4, offset=(-38, -18), label_size=9.2)
    c.label(*p.pt(0.58, 1.15), "Forbidden", color="crimson", size=9.6, bold=True, anchor="middle")
    c.label(*p.pt(0.58, 0.90), "(r < r_{min})", color="crimson", size=9.2, anchor="middle")
    c.label(*p.pt(2.4, 2.55), "U(r) = e² / (4πε₀ r)", color="blue", size=10.4, bold=True, anchor="start")

    info_card(
        c, 534.0, 40.0, 360.0, "Relativistic Turning Point",
        [
            ("Lorentz factor (v = 0.9c):", "\\gamma = (1 - 0.9^2)^{-1/2} = 2.294"),
            ("Relativistic kinetic energy:", "K = (\\gamma - 1) m_p c^2 = 1.946\\times 10^{-10}\\text{ J}"),
            ("Equate K = U(r_{min}):", "r_{min} = e^2 / (4\\pi\\varepsilon_0 K)"),
            ("Note classical trap:", "(1/2)m_p v^2 \\text{ gives } 3.8\\times 10^{-18}\\text{ m (wrong!)}"),
            ("Exact turning radius:", "r_{min} = 1.19\\times 10^{-18}\\text{ m} \\approx 1.2\\times 10^{-18}\\text{ m — (e)}"),
        ],
        row_h=64.0,
        eq_size=11.0,
    )
    return c


def fr2024_q17_sol() -> GGBCanvas:
    """ELT 39.3 m optical (500 nm) Rayleigh diffraction limit resolving 1 AU exoplanet at 312 pc."""
    c = GGBCanvas(width=920, height=462, theme="ggb_match", title="USAAAO 2024 Q17 Solution — ELT Direct-Imaging Resolution Limit (312 pc)")
    draw_box(c, 34.0, 26.0, 472.0, 178.0)
    c.label(270.0, 48.0, "Rayleigh Diffraction Limit at λ = 500 nm (D = 39.3 m)", color="black", size=11.4, bold=True, anchor="middle")
    tx, ty = 82.0, 126.0
    sx, sy = 432.0, 146.0
    c.arc(tx - 16, ty, 38.0, -36.0, 36.0, stroke="blue", width=3.4)
    c.label(tx, ty + 46, "ELT (39.3 m)", color="blue", size=10.0, bold=True, anchor="middle")
    p_orig = (tx + 20.0, ty)
    p_star = (sx, sy)
    p_plan = (sx, sy - 46.0)
    c.segment(p_orig, p_star, color="teal", width=1.8)
    c.segment(p_orig, p_plan, color="crimson", width=1.8, dash="5,3")
    c.body(sx, sy, 10.0, kind="sun", label="Star", label_offset=(28, 4))
    c.point(sx, sy - 46.0, label="Planet", color="crimson", r=4.8, offset=(30, -2), avoid_collisions=False, label_size=10.0)
    c.segment(p_star, p_plan, color="crimson", width=2.2)
    c.label(sx - 12, sy - 20, "1 AU", color="crimson", size=10.2, bold=True, anchor="end")
    c.angle_arc(p_orig, p_star, p_plan, r=86.0, label="θ = 0.00320''", color="teal", fill_opacity=0.18, math_label=False, label_size=10.0, label_radius_factor=1.65)
    c.label(270.0, 186.0, "d_{max} (pc) = a (AU) / θ ('') = 1 / 0.003202 = 312.3 pc", color="black", size=10.2, bold=True, anchor="middle")

    p = Plot2D(
        c,
        rect=(78.0, 232.0, 428.0, 170.0),
        xlim=(-4.0, 7.2), ylim=(0.0, 1.22),
        xlabel="Angular Offset (milliarcseconds, mas)",
        ylabel="Norm. Intensity",
        title="Rayleigh Criterion: Peak of Planet on 1st Null of Star",
        xticks=[-3.2, 0.0, 3.2, 6.4],
        yticks=[0.0, 0.5, 1.0],
    )
    th_r = 3.202
    ang = np.linspace(-4.0, 7.2, 400)

    def airy_1d(x_mas: np.ndarray) -> np.ndarray:
        u = 3.8317 * x_mas / th_r
        out = np.ones_like(u)
        nz = np.abs(u) > 1e-6
        out[nz] = (2.0 * j1(u[nz]) / u[nz]) ** 2
        return out

    p.curve(ang, airy_1d(ang), color="blue", width=2.2)
    p.curve(ang, airy_1d(ang - th_r), color="crimson", width=2.2, dash="5,3")
    p.vline(th_r, color="teal", dash="3,3", width=1.4)
    c.label(*p.pt(0.0, 1.11), "Star", color="blue", size=9.6, bold=True, anchor="middle")
    c.label(*p.pt(th_r + 0.6, 1.11), "Planet (3.20 mas)", color="crimson", size=9.6, bold=True, anchor="middle")

    info_card(
        c, 526.0, 42.0, 366.0, "ELT Optical Reach",
        [
            ("Aperture & wavelength:", "D = 39.3\\text{ m},\\quad \\lambda = 500\\text{ nm}"),
            ("Rayleigh criterion (rad):", "\\theta = 1.22\\lambda / D = 1.552\\times 10^{-8}\\text{ rad}"),
            ("Convert to arcseconds:", "\\theta = 1.552\\times 10^{-8}\\times 206265'' = 0.00320''"),
            ("Parsec baseline (1 AU):", "d_{max} = 1\\text{ AU} / 0.003202'' = 312.3\\text{ pc}"),
            ("Result:", "d_{max} \\approx 312\\text{ pc — Answer (c)}"),
        ],
        row_h=64.0,
        eq_size=11.3,
    )
    return c


def fr2024_q18_19_desc() -> GGBCanvas:
    """Vertical stick at (40° N, 75° W) casting hourly shadows on horizontal ground (neutral setup)."""
    c = GGBCanvas(width=900, height=455, theme="ggb_match", title="USAAAO 2024 Q18–19 — Horizontal Sundial Stick Setup (40° N)")
    cx, cy = 266.0, 268.0
    c.ellipse(cx, cy, 194.0, 80.0, stroke="black", fill="card_fill", fill_opacity=0.6, width=1.8)
    c.dashed((cx, cy - 80), (cx, cy + 80), color="muted", width=1.3)
    c.dashed((cx - 194, cy), (cx + 194, cy), color="muted", width=1.3)
    c.label(cx, cy - 92, "North (A = 0°)", color="black", size=10.6, bold=True, anchor="middle")
    c.label(cx, cy + 98, "South (A = 180°)", color="black", size=10.6, bold=True, anchor="middle")
    c.label(cx + 202, cy + 4, "E (90°)", color="black", size=10.4, bold=True, anchor="start")
    c.label(cx - 202, cy + 4, "W (270°)", color="black", size=10.4, bold=True, anchor="end")

    c.segment((cx, cy), (cx, cy - 114.0), color="blue", width=3.2)
    c.point(cx, cy, color="black", r=4.4, avoid_collisions=False)
    c.label(cx - 12, cy - 66, "Vertical Stick", color="blue", size=10.4, bold=True, anchor="end")

    sx, sy = cx - 142.0, 92.0
    c.body(sx, sy, 16.0, kind="sun", label="Sun (Mar 20 vs. Jun 21)", label_offset=(18, -28))
    c.dashed((sx, sy), (cx, cy - 114.0), color="amber", width=1.6)
    c.dashed((cx, cy - 114.0), (cx + 120.0, cy + 20.0), color="amber", width=1.6)
    c.vector((cx, cy), (cx + 120.0, cy + 20.0), color="crimson", width=2.4)
    c.label(cx + 84.0, cy + 44.0, "Hourly Shadow Line", color="crimson", size=10.0, bold=True, anchor="middle")

    info_card(
        c, 530.0, 56.0, 340.0, "Sundial Experiment",
        [
            ("Observer location:", "\\phi = 40^\\circ\\text{ N},\\quad \\lambda = 75^\\circ\\text{ W}"),
            ("Dates compared:", "\\text{Spring (Mar 20) vs. Summer (Jun 21)}"),
            ("Q18 Shadow azimuths:", "\\text{Compare } \\alpha_{12}, \\beta_{12}\\text{ and } \\alpha_6, \\beta_6"),
            ("Q19 Year-round dial:", "\\text{Required stick tilt from vertical}"),
        ],
        row_h=64.0,
        eq_size=11.4,
    )
    return c


def fr2024_q18_19_sol() -> GGBCanvas:
    """Two-panel solution: (Q18) Top-down noon & 6pm shadow azimuths; (Q19) Polar gnomon tilted 50° N."""
    c = GGBCanvas(width=920, height=475, theme="ggb_match", title="USAAAO 2024 Q18–19 Solution — Shadow Azimuth Shift & Polar Gnomon")
    draw_box(c, 32.0, 26.0, 476.0, 206.0)
    c.label(270.0, 48.0, "Q18: Top-Down Shadow Azimuths at 12pm & 6pm (φ = 40° N)", color="black", size=11.2, bold=True, anchor="middle")
    cx, cy = 248.0, 148.0
    r = 66.0
    c.circle(cx, cy, r, stroke="muted", width=1.2)
    c.dashed((cx, cy - r - 10), (cx, cy + r + 10), color="muted", width=1.1)
    c.dashed((cx - r - 20, cy), (cx + r + 20, cy), color="muted", width=1.1)
    c.label(cx, cy - r - 14, "N (0°)", color="black", size=9.6, bold=True, anchor="middle")
    c.label(cx + r + 24, cy + 4, "E (90°)", color="black", size=9.4, bold=True, anchor="start")
    c.label(cx - r - 24, cy + 4, "W (270°)", color="black", size=9.4, bold=True, anchor="end")

    c.vector((cx, cy), (cx, cy - 54.0), color="teal", width=2.8)
    c.label(cx + 18, cy - 48, "12pm: α₁₂ = β₁₂ = 0°", color="teal", size=9.6, bold=True, anchor="start")

    c.vector((cx, cy), (cx + 60.0, cy), color="blue", width=2.4)
    c.label(cx + 76, cy - 18, "Spring 6pm: α₆ = 90°", color="blue", size=9.4, bold=True, anchor="start")

    sh_az = math.radians(108.24)
    c.vector((cx, cy), (cx + 62.0 * math.sin(sh_az), cy - 62.0 * math.cos(sh_az)), color="crimson", width=2.6)
    c.dashed((cx, cy), (cx - 60.0 * math.sin(sh_az), cy + 60.0 * math.cos(sh_az)), color="amber", width=1.6)
    c.body(cx - 64.0 * math.sin(sh_az), cy + 64.0 * math.cos(sh_az), 8.0, kind="sun", label="Summer 6pm Sun", label_offset=(-58, -16))
    c.label(cx + 68, cy + 34, "Summer 6pm: β₆ = 108.2° > α₆", color="crimson", size=9.4, bold=True, anchor="start")

    draw_box(c, 32.0, 248.0, 476.0, 198.0)
    c.label(270.0, 270.0, "Q19: Meridian Side View — Gnomon Parallel to Earth's Axis (NCP)", color="black", size=11.2, bold=True, anchor="middle")
    gx, gy = 282.0, 408.0
    c.segment((76.0, gy), (464.0, gy), color="black", width=2.0)
    c.label(82.0, gy + 18, "North Horizon", color="black", size=9.8, bold=True, anchor="start")
    c.label(458.0, gy + 18, "South Horizon", color="black", size=9.8, bold=True, anchor="end")
    c.dashed((gx, gy), (gx, 286.0), color="muted", width=1.6)
    c.label(gx + 10, 294.0, "Vertical (Z)", color="muted", size=9.8, anchor="start")

    phi_r = math.radians(40.0)
    L_g = 124.0
    tx, ty = gx - L_g * math.cos(phi_r), gy - L_g * math.sin(phi_r)
    c.vector((gx, gy), (tx, ty), color="blue", width=3.0)
    c.label(tx - 6, ty - 10, "To NCP (∥ Earth Axis)", color="blue", size=10.2, bold=True, anchor="end")

    c.angle_arc((gx, gy), (gx - 100.0, gy), (tx, ty), r=52.0, label="φ = 40°", color="teal", fill_opacity=0.18, math_label=False, label_size=10.0, label_radius_factor=1.55)
    c.angle_arc((gx, gy), (tx, ty), (gx, gy - 100.0), r=62.0, label="z = 50° N", color="crimson", fill_opacity=0.20, math_label=False, label_size=10.0, label_radius_factor=1.45)
    c.point(gx, gy, color="black", r=4.2, avoid_collisions=False)

    info_card(
        c, 530.0, 38.0, 362.0, "Q18 & Q19 Solution",
        [
            ("Q18 Noon (H = 0°):", "\\text{Sun always due South (}\\phi > 23.4^\\circ\\text{)} ⇒ \\alpha_{12} = \\beta_{12}"),
            ("Q18 Spring 6pm (δ = 0°):", "A_\\odot = 270^\\circ ⇒ \\alpha_6 = 90^\\circ\\text{ (East)}"),
            ("Q18 Summer 6pm (δ = +23.4°):", "A_\\odot = 288.2^\\circ\\text{ (NW)} ⇒ \\beta_6 = 108.2^\\circ > \\alpha_6"),
            ("Q19 Polar alignment:", "\\text{Alt(NCP)} = \\phi = 40^\\circ\\text{ above N}"),
            ("Tilt from vertical:", "z = 90^\\circ - 40^\\circ = 50^\\circ\\text{ North — (e), (c)}"),
        ],
        row_h=66.0,
        eq_size=11.0,
    )
    return c


def fr2024_q23_sol() -> GGBCanvas:
    """Voided Recentus question: exact Planck B_nu(nu) vs B_lambda(c/nu) peak comparison at T = 4086 K."""
    c = GGBCanvas(width=920, height=465, theme="ggb_match", title="USAAAO 2024 Q23 Solution — B_ν vs. B_λ Peak Shift at T = 4086 K (Voided)")
    p = Plot2D(
        c,
        rect=(78.0, 48.0, 434.0, 344.0),
        xlim=(0.0, 11.5), ylim=(0.0, 1.18),
        xlabel="Frequency ν (10¹⁴ Hz)",
        ylabel="Normalized Spectral Radiance",
        title="Planck Peaks at T = 4086 K: B_{ν}(ν) vs. B_{λ}(λ = c/ν)",
        xticks=[0, 2, 4, 6, 8, 10],
        yticks=[0.0, 0.25, 0.5, 0.75, 1.0],
    )
    T = 5778.0 / math.sqrt(2.0)
    h_p, k_B = 6.62607e-34, 1.38065e-23
    nu_14 = np.linspace(0.15, 11.4, 400)
    x = h_p * (nu_14 * 1e14) / (k_B * T)
    b_nu = (x ** 3) / np.expm1(x)
    b_nu /= np.max(b_nu)
    b_lam = (x ** 5) / np.expm1(x)
    b_lam /= np.max(b_lam)

    nu_pk_nu = 2.82144 * k_B * T / h_p / 1e14
    nu_pk_lam = 4.96511 * k_B * T / h_p / 1e14

    p.curve(nu_14, b_nu, color="blue", width=2.6)
    p.curve(nu_14, b_lam, color="crimson", width=2.4, dash="6,4")
    p.vline(nu_pk_nu, color="blue", dash="3,3", width=1.4)
    p.vline(nu_pk_lam, color="crimson", dash="3,3", width=1.4)

    p.marker(nu_pk_nu, 1.0, label="B_{ν} peak: 2.40×10¹⁴ Hz (a)", color="blue", r=5.0, offset=(78, -16), label_size=9.5)
    p.marker(nu_pk_lam, 1.0, label="c/λ_{max}: 4.23×10¹⁴ Hz (b)", color="crimson", r=5.0, offset=(82, 18), label_size=9.5)
    c.label(*p.pt(1.5, 0.54), "B_{ν}(ν)", color="blue", size=10.4, bold=True, anchor="end")
    c.label(*p.pt(6.6, 0.66), "B_{λ}(c/ν)", color="crimson", size=10.4, bold=True, anchor="start")

    info_card(
        c, 534.0, 40.0, 360.0, "Why Q23 Was Voided",
        [
            ("Stefan–Boltzmann temp:", "L/L_\\odot = (R/R_\\odot)^2(T/T_\\odot)^4 ⇒ T = 4086\\text{ K}"),
            ("True B_{ν} peak (x = 2.821):", "\\nu_{max} = 2.821\\,k_B T / h = 2.40\\times 10^{14}\\text{ Hz}"),
            ("Wavelength peak (x = 4.965):", "\\lambda_{max} = b / T = 709.3\\text{ nm}"),
            ("Naive c / λ_{max} conversion:", "c / \\lambda_{max} = 4.23\\times 10^{14}\\text{ Hz} \\ne \\nu_{max}"),
            ("Official status:", "\\text{VOIDED — (a) in }B_\\nu\\text{ vs. (b) via }c/\\lambda_{max}"),
        ],
        row_h=64.0,
        eq_size=11.1,
    )
    return c


def fr2024_q26_sol() -> GGBCanvas:
    """Keplerian refractor optical ray trace: Full Moon (TFOV=0.5°) filling 60° AFOV eyepiece (f_e=25mm -> F=3000mm)."""
    c = GGBCanvas(width=920, height=435, theme="ggb_match", title="USAAAO 2024 Q26 Solution — Telescope Focal Length for Full-Moon FOV")
    opt = Optics2D(c, x0=44.0, x1=522.0, axis_y=218.0)

    lx_o = 112.0
    lx_e = 442.0
    fx = 382.0

    opt.draw_thin_lens(lx_o, half_h=86.0, f=0.0, label="Objective (F = 3000 mm)")
    opt.draw_thin_lens(lx_e, half_h=58.0, f=0.0, label="Eyepiece (f_{e} = 25 mm)")

    h_img = 26.0
    slope_in = h_img / (fx - lx_o)
    c.segment((48.0, 218.0 - slope_in * (lx_o - 48.0)), (fx, 218.0 + h_img), color="crimson", width=2.0)
    c.segment((48.0, 218.0 + slope_in * (lx_o - 48.0)), (fx, 218.0 - h_img), color="blue", width=2.0)

    slope_out = h_img / (lx_e - fx)
    y_e1 = 218.0 + h_img + slope_in * (lx_e - fx)
    y_e2 = 218.0 - h_img - slope_in * (lx_e - fx)
    c.segment((fx, 218.0 + h_img), (lx_e, y_e1), color="crimson", width=2.0)
    c.segment((fx, 218.0 - h_img), (lx_e, y_e2), color="blue", width=2.0)
    c.vector((lx_e, y_e1), (514.0, y_e1 - slope_out * (514.0 - lx_e)), color="crimson", width=2.0)
    c.vector((lx_e, y_e2), (514.0, y_e2 + slope_out * (514.0 - lx_e)), color="blue", width=2.0)

    c.circle(fx, 218.0, h_img, stroke="amber", fill="gold_fill", fill_opacity=0.35, width=1.8)
    c.label(fx, 218.0 - h_img - 14, "Moon Image", color="amber", size=9.8, bold=True, anchor="middle")
    c.point(fx, 218.0, label="F_{o} = F_{e}", color="black", r=3.8, offset=(0, 44), avoid_collisions=False, label_size=9.8)

    c.label(56.0, 166.0, "TFOV = 0.5°", color="blue", size=10.2, bold=True, anchor="start")
    c.label(496.0, 166.0, "AFOV = 60°", color="crimson", size=10.2, bold=True, anchor="middle")

    c.segment((lx_o, 356.0), (fx, 356.0), color="teal", width=1.8)
    c.label((lx_o + fx) / 2, 376.0, "f_{scope} = M · f_{eye} = 3000 mm", color="teal", size=10.6, bold=True, anchor="middle")
    c.segment((fx, 356.0), (lx_e, 356.0), color="amber", width=1.8)
    c.label((fx + lx_e) / 2, 376.0, "25 mm", color="amber", size=10.2, bold=True, anchor="middle")

    info_card(
        c, 542.0, 44.0, 350.0, "Full-Moon FOV Design",
        [
            ("True field (Full Moon):", "TFOV = 0.5^\\circ"),
            ("Eyepiece apparent FOV:", "AFOV = 60^\\circ,\\quad f_{eye} = 25\\text{ mm}"),
            ("Required magnification:", "M = AFOV / TFOV = 60^\\circ / 0.5^\\circ = 120\\times"),
            ("Telescope focal length:", "f_{scope} = M \\cdot f_{eye} = 120 \\times 25\\text{ mm}"),
            ("Result:", "f_{scope} = 3000\\text{ mm — Answer (d)}"),
        ],
        row_h=60.0,
        eq_size=11.4,
    )
    return c


def fr2024_q28_desc() -> GGBCanvas:
    """3D Earth globe setup: great-circle flight from Lubbock TX (bearing 63°) to target meridian 71.06° W."""
    c = GGBCanvas(width=900, height=455, theme="ggb_match", title="USAAAO 2024 Q28 — Lubbock to 71.06° W Geodesic Flight Setup")
    sp = Sphere3D(c, cx=264.0, cy=230.0, radius=164.0, az_deg=-2.0, el_deg=34.0)
    sp.draw_outline(fill="card_fill", fill_opacity=0.25)

    shift = 88.0
    vNP = np.array([0.0, 0.0, 1.0])
    vLub = geo_vec(33.58, -101.84 + shift)
    vDest = geo_vec(41.46, -71.06 + shift)

    sp.draw_great_circle(vNP, color="muted", front_width=1.4)
    mer_lub = np.array([geo_vec(lat, -101.84 + shift) for lat in np.linspace(0, 90, 60)])
    mer_bos = np.array([geo_vec(lat, -71.06 + shift) for lat in np.linspace(0, 90, 60)])
    sp.draw_curve_3d(mer_lub, color="blue", front_width=1.6)
    sp.draw_curve_3d(mer_bos, color="teal", front_width=1.8)

    sp.draw_geodesic_arc(vLub, vDest, color="crimson", front_width=2.6)

    sp.point_3d(vNP, label="North Pole", color="black", offset=(0, -38))
    sp.point_3d(vLub, label="Lubbock (33.58° N)", color="blue", offset=(-74, 22))
    sp.point_3d(vDest, label="Landing (φ₂ = ?)", color="crimson", offset=(66, 16))
    c.label(218.0, 226.0, "Bearing α₁ = 63°", color="crimson", size=10.2, bold=True, anchor="end")
    c.label(358.0, 158.0, "71.06° W meridian", color="teal", size=9.6, bold=True, anchor="start")

    info_card(
        c, 514.0, 56.0, 356.0, "Geodesic Flight Setup",
        [
            ("Origin (Lubbock, TX):", "\\phi_1 = 33.58^\\circ\\text{ N},\\; \\lambda_1 = 101.84^\\circ\\text{ W}"),
            ("Intended (Boston, MA):", "42.36^\\circ\\text{ N},\\; 71.06^\\circ\\text{ W}"),
            ("Actual trajectory:", "\\text{Great circle at bearing } \\alpha_1 = 63^\\circ"),
            ("Landing meridian:", "\\lambda_2 = 71.06^\\circ\\text{ W}\\; (\\Delta\\lambda = 30.78^\\circ)"),
            ("Find:", "\\text{Actual landing latitude } \\phi_2"),
        ],
        row_h=58.0,
        eq_size=11.4,
    )
    return c


def fr2024_q28_sol() -> GGBCanvas:
    """Spherical triangle (NP, Lubbock, Landing) applying four-parts cotangent formula -> 41.46° N."""
    c = GGBCanvas(width=920, height=465, theme="ggb_match", title="USAAAO 2024 Q28 Solution — Four-Parts Cotangent Geodesic Triangle")
    sp = Sphere3D(c, cx=238.0, cy=236.0, radius=162.0, az_deg=-2.0, el_deg=36.0)
    sp.draw_outline(fill="card_fill", fill_opacity=0.22)
    shift = 88.0
    vNP = np.array([0.0, 0.0, 1.0])
    vLub = geo_vec(33.58, -101.84 + shift)
    vDest = geo_vec(41.46, -71.06 + shift)
    vBos = geo_vec(42.36, -71.06 + shift)

    sp.draw_great_circle(vNP, color="muted", front_width=1.2)
    sp.draw_geodesic_arc(vNP, vLub, color="blue", front_width=2.6)
    sp.draw_geodesic_arc(vNP, vDest, color="teal", front_width=2.6)
    sp.draw_geodesic_arc(vLub, vDest, color="crimson", front_width=2.8)

    sp.point_3d(vNP, label="NP", color="black", offset=(0, -16))
    sp.point_3d(vLub, label="Lubbock (33.58° N)", color="blue", offset=(-58, 26))
    sp.point_3d(vDest, label="Landing (41.46° N)", color="crimson", offset=(92, 24))
    sp.point_3d(vBos, label="Boston (42.36° N)", color="muted", offset=(92, -16))

    p_np = sp.project(vNP)[:2]
    p_m1 = sp.project((vNP + vLub) / np.linalg.norm(vNP + vLub))[:2]
    p_m2 = sp.project((vNP + vDest) / np.linalg.norm(vNP + vDest))[:2]
    c.label(p_np[0] + 6, p_np[1] + 28, "Δλ = 30.78°", color="amber", size=10.2, bold=True, anchor="middle")
    c.label(p_m1[0] - 14, p_m1[1], "c₁ = 56.42°", color="blue", size=10.2, bold=True, anchor="end")
    c.label(p_m2[0] + 16, p_m2[1] - 6, "c₂ = 48.54°", color="teal", size=10.2, bold=True, anchor="start")
    c.label(192.0, 232.0, "α₁ = 63°", color="crimson", size=10.4, bold=True, anchor="end")
    c.label(248.0, 434.0, "Plane lands 0.90° (~100 km) South of Boston at 41.46° N", color="black", size=10.6, bold=True, anchor="middle")

    info_card(
        c, 514.0, 38.0, 380.0, "Four-Parts Cotangent Rule",
        [
            ("Colatitudes & longitude span:", "c_1 = 56.42^\\circ,\\; \\Delta\\lambda = 30.78^\\circ,\\; \\alpha_1 = 63^\\circ"),
            ("Spherical cotangent formula:", "\\cos c_1\\cos\\Delta\\lambda = \\sin c_1\\cot c_2 - \\sin\\Delta\\lambda\\cot\\alpha_1"),
            ("Solve for tan φ₂:", "\\tan\\phi_2 = \\tan\\phi_1\\cos\\Delta\\lambda + \\sin\\Delta\\lambda\\cot\\alpha_1 / \\cos\\phi_1"),
            ("Numerical evaluation:", "\\tan\\phi_2 = 0.5704 + 0.3130 = 0.8834"),
            ("Landing coordinates:", "\\phi_2 = 41.46^\\circ\\text{ N},\\; 71.06^\\circ\\text{ W — Answer (d)}"),
        ],
        row_h=64.0,
        eq_size=11.0,
    )
    return c


def fr2024_q29_30_desc() -> GGBCanvas:
    """Earth–Boston–LARES satellite meridian cross-section setup (h=1450 km, i=69.49°)."""
    c = GGBCanvas(width=900, height=455, theme="ggb_match", title="USAAAO 2024 Q29–30 — Boston Observing LARES Satellite Setup")
    cx, cy = 246.0, 248.0
    re_px = 120.0
    rs_px = re_px * (7821.0 / 6371.0)

    c.circle(cx, cy, re_px, stroke="teal", fill="teal", fill_opacity=0.14, width=2.2)
    c.circle(cx, cy, rs_px, stroke="blue", width=2.0, dash="6,4")
    c.dashed((cx - rs_px - 18, cy), (cx + rs_px + 22, cy), color="muted", width=1.2)
    c.dashed((cx, cy - rs_px - 16), (cx, cy + rs_px + 16), color="muted", width=1.2)
    c.label(cx + rs_px + 24, cy + 4, "Equator", color="muted", size=10.0, anchor="start")
    c.label(cx, cy - rs_px - 22, "N Pole", color="muted", size=10.0, anchor="middle")

    ang_b = math.radians(42.36)
    ang_s = math.radians(69.49)
    bx, by = cx + re_px * math.cos(ang_b), cy - re_px * math.sin(ang_b)
    sx, sy = cx + rs_px * math.cos(ang_s), cy - rs_px * math.sin(ang_s)

    c.segment((cx, cy), (bx, by), color="teal", width=2.0)
    c.segment((cx, cy), (sx, sy), color="blue", width=2.0)
    c.segment((bx, by), (sx, sy), color="crimson", width=2.2, dash="5,3")

    tx, ty = -math.sin(ang_b), -math.cos(ang_b)
    c.segment((bx - 48 * tx, by - 48 * ty), (bx + 76 * tx, by + 76 * ty), color="black", width=1.8)
    c.label(bx + 68 * tx - 16, by + 68 * ty - 14, "Boston Horizon", color="black", size=9.6, bold=True, anchor="end")

    c.point(cx, cy, label="Earth Center O", color="black", r=4.0, offset=(-16, 18), avoid_collisions=False, label_size=9.8)
    c.point(bx, by, label="Boston (42.36° N)", color="teal", r=5.0, offset=(68, 12), avoid_collisions=False, label_size=10.2)
    c.point(sx, sy, label="LARES (69.49° N)", color="crimson", r=5.4, offset=(58, -14), avoid_collisions=False, label_size=10.2)
    c.label(cx + 50, cy - 34, "R_{E}", color="teal", size=10.4, math=True, anchor="start")
    c.label(cx - 8, cy - 72, "r = R_{E} + h", color="blue", size=10.0, bold=True, anchor="end")

    info_card(
        c, 514.0, 50.0, 356.0, "LARES Satellite Setup",
        [
            ("Observer (MIT, Boston):", "\\phi_B = 42.36^\\circ\\text{ N}"),
            ("LARES orbit:", "h = 1450\\text{ km},\\quad i = 69.49^\\circ"),
            ("Sphere properties:", "D = 36.4\\text{ cm},\\quad \\text{albedo} = 0"),
            ("Find Q29:", "\\text{Max altitude }h_{obs}\\text{ at }\\phi_S = 69.49^\\circ"),
            ("Find Q30 (Voided):", "\\text{Brightest apparent mag at zenith}"),
        ],
        row_h=60.0,
        eq_size=11.4,
    )
    return c


def fr2024_q29_30_sol() -> GGBCanvas:
    """Exact Law-of-Cosines planar triangle O–Boston–LARES (theta=27.13°, d=3615 km, h=9.38°) + Q30 photometry."""
    c = GGBCanvas(width=920, height=465, theme="ggb_match", title="USAAAO 2024 Q29–30 Solution — Topocentric Altitude Triangle & Photometry")
    cx, cy = 204.0, 294.0
    re_px = 144.0
    rs_px = re_px * (7821.0 / 6371.0)

    c.arc(cx, cy, re_px, -5.0, 95.0, stroke="teal", width=2.2)
    c.arc(cx, cy, rs_px, -5.0, 95.0, stroke="blue", width=1.8, dash="6,4")
    c.dashed((cx, cy), (cx + rs_px + 20, cy), color="muted", width=1.2)
    c.dashed((cx, cy), (cx, cy - rs_px - 18), color="muted", width=1.2)

    ang_b = math.radians(42.36)
    ang_s = math.radians(69.49)
    bx, by = cx + re_px * math.cos(ang_b), cy - re_px * math.sin(ang_b)
    sx, sy = cx + rs_px * math.cos(ang_s), cy - rs_px * math.sin(ang_s)

    c.polygon([(cx, cy), (bx, by), (sx, sy)], stroke="none", fill="crimson", fill_opacity=0.10, layer="fills")
    c.segment((cx, cy), (bx, by), color="teal", width=2.4)
    c.segment((cx, cy), (sx, sy), color="blue", width=2.4)
    c.segment((bx, by), (sx, sy), color="crimson", width=2.8)

    ux, uy = math.cos(ang_b), -math.sin(ang_b)
    tx, ty = -math.sin(ang_b), -math.cos(ang_b)
    c.vector((bx, by), (bx + 66 * ux, by + 66 * uy), color="teal", width=1.8)
    c.label(bx + 72 * ux, by + 72 * uy - 4, "Zenith", color="teal", size=9.8, bold=True, anchor="start")
    c.segment((bx - 34 * tx, by - 34 * ty), (bx + 108 * tx, by + 108 * ty), color="black", width=2.0)
    c.label(bx - 38 * tx + 8, by - 38 * ty + 14, "Horizon", color="black", size=9.8, bold=True, anchor="start")

    c.angle_arc((cx, cy), (bx, by), (sx, sy), r=56.0, label="θ = 27.13°", color="amber", fill_opacity=0.22, math_label=False, label_size=9.8, label_radius_factor=1.68)
    c.point(cx, cy, label="O", color="black", r=4.4, offset=(-14, 16), avoid_collisions=False, label_size=10.8)
    c.point(bx, by, label="Boston (B)", color="teal", r=5.2, offset=(46, 16), avoid_collisions=False, label_size=10.2)
    c.point(sx, sy, label="LARES (S)", color="crimson", r=5.4, offset=(-22, -18), avoid_collisions=False, label_size=10.2)

    c.label((cx + bx) / 2 + 12, (cy + by) / 2 + 18, "R_{E} = 6371 km", color="teal", size=9.8, bold=True, anchor="start")
    c.label((cx + sx) / 2 - 14, (cy + sy) / 2, "r = 7821 km", color="blue", size=9.8, bold=True, anchor="end")
    c.label((bx + sx) / 2 + 16, (by + sy) / 2 - 8, "d = 3615 km", color="crimson", size=10.0, bold=True, anchor="start")
    c.label(250.0, 366.0, "Topocentric altitude above horizon: h = 9.38° ≈ 9.4°", color="crimson", size=10.6, bold=True, anchor="middle")
    c.label(250.0, 400.0, "Q30 (Voided): Zenith d_{min} = 1450 km ⇒ m = 9.27 bol (key 7.77)", color="muted", size=9.8, bold=True, anchor="middle")

    info_card(
        c, 514.0, 38.0, 378.0, "Q29 & Q30 Solution",
        [
            ("Central meridian angle:", "\\theta = 69.49^\\circ - 42.36^\\circ = 27.13^\\circ"),
            ("Slant range (Law of Cosines):", "d = \\sqrt{R_E^2 + r^2 - 2 R_E r\\cos\\theta} = 3615\\text{ km}"),
            ("Altitude projection:", "\\sin h = (r\\cos\\theta - R_E) / d = 0.1630"),
            ("Q29 Max altitude:", "h = 9.38^\\circ \\approx 9.4^\\circ\\text{ — Answer (a)}"),
            ("Q30 (Voided) zenith flux:", "F_L/F_\\odot = (R_L/2d_{min})^2 ⇒ m = 9.27\\text{ (key 7.77)}"),
        ],
        row_h=64.0,
        eq_size=11.1,
    )
    return c


# ===========================================================================
# USAAAO 2025 FIRST ROUND — 15 SVGs (4 _desc + 11 _sol across 11 entries)
# ===========================================================================


def fr2025_q2_3_sol() -> GGBCanvas:
    """Gas giant radiative cooling ODE T(t)/T_0 = (1 + alpha*t)^{-1/3} vs distractors."""
    c = GGBCanvas(width=920, height=465, theme="ggb_match", title="USAAAO 2025 Q2–3 Solution — Radiative Cooling Power Law (1 + αt)^(-1/3)")
    p = Plot2D(
        c,
        rect=(78.0, 48.0, 434.0, 344.0),
        xlim=(0.0, 10.0), ylim=(0.0, 1.08),
        xlabel="Dimensionless Time  α t = (9 σ T₀³ / c_{V} R) t",
        ylabel="Temperature Ratio  T(t) / T₀",
        title="Blackbody Cooling: T(t)/T₀ = (1 + αt)^{-1/3}",
        xticks=[0, 2, 4, 6, 7, 8, 10],
        yticks=[0.0, 0.25, 0.5, 0.75, 1.0],
    )
    tau = np.linspace(0.0, 10.0, 320)
    y_exact = (1.0 + tau) ** (-1.0 / 3.0)
    y_half = (1.0 + tau) ** (-0.5)
    y_exp = np.exp(-tau / 3.0)

    p.curve(tau, y_exact, color="blue", width=2.8)
    p.curve(tau, y_half, color="muted", width=1.6, dash="6,4")
    p.curve(tau, y_exp, color="crimson", width=1.6, dash="3,3")

    p.hline(0.5, color="teal", dash="4,4", width=1.4)
    p.vline(7.0, color="teal", dash="4,4", width=1.4)
    p.marker(0.0, 1.0, label="t = 0 (T = T₀)", color="blue", r=4.8, offset=(56, 12), label_size=9.6)
    p.marker(7.0, 0.5, label="Half temp: α t = 7", color="teal", r=5.2, offset=(-16, -24), label_size=9.8)

    c.label(*p.pt(4.5, 0.64), "(1 + αt)^{-1/3} (Exact)", color="blue", size=10.0, bold=True, anchor="start")
    c.label(*p.pt(3.4, 0.42), "(1 + αt)^{-1/2}", color="muted", size=9.4, anchor="start")
    c.label(*p.pt(5.2, 0.14), "e^{-αt/3} (Newton)", color="crimson", size=9.4, anchor="start")

    info_card(
        c, 534.0, 42.0, 360.0, "Radiative Cooling ODE",
        [
            ("Thermal energy & radiation:", "E_{th} = (4/3)\\pi R^3 c_V T,\\; L = 4\\pi R^2\\sigma T^4"),
            ("Q2 Cooling rate (-dT/dt):", "-dT/dt = (3\\sigma / c_V)(T^4 / R) \\propto T^4 / R"),
            ("Separate & integrate:", "-(1/3)(T^{-3} - T_0^{-3}) = -k t"),
            ("Define α = 3k T₀³:", "T(t) / T_0 = (1 + \\alpha t)^{-1/3}"),
            ("Answers:", "\\text{Q2: (b) } T^4/R \\quad | \\quad \\text{Q3: (a) } (1+\\alpha t)^{-1/3}"),
        ],
        row_h=64.0,
        eq_size=11.2,
    )
    return c


def fr2025_q6_desc() -> GGBCanvas:
    """Galileo's satellite ring at altitude 3 R_E (r = 4 R_E) orbiting in ecliptic plane (neutral setup)."""
    c = GGBCanvas(width=900, height=455, theme="ggb_match", title="USAAAO 2025 Q6 — Galileo's Ecliptic Satellite Ring Setup")
    cx, cy = 266.0, 232.0
    re_px = 38.0
    rs_px = 4.0 * re_px  # true scale r = 4 R_E = 152 px!

    # Earth + rotation axis + Celestial Equator plane
    c.circle(cx, cy, re_px, stroke="teal", fill="teal", fill_opacity=0.22, width=2.0)
    c.dashed((cx, cy - rs_px - 26), (cx, cy + rs_px + 26), color="muted", width=1.4)
    c.label(cx, cy - rs_px - 32, "Earth Rotation Axis (NCP)", color="muted", size=10.0, bold=True, anchor="middle")
    c.dashed((cx - rs_px - 32, cy), (cx + rs_px + 32, cy), color="blue", width=1.8)
    c.label(cx + rs_px + 28, cy + 16, "True Cel. Equator", color="blue", size=10.0, bold=True, anchor="end")

    # Ecliptic satellite ring (tilted by obliquity 23.44° from celestial equator!)
    eps = math.radians(23.44)
    c.ellipse(cx, cy, rs_px, 42.0, angle_deg=-23.44, stroke="crimson", width=2.2, dash="6,4")
    # Draw sample bright satellites around the ring
    for ang_d in (0, 60, 120, 180, 240, 300):
        th = math.radians(ang_d)
        x0, y0 = rs_px * math.cos(th), 42.0 * math.sin(th)
        xr = cx + x0 * math.cos(-eps) - y0 * math.sin(-eps)
        yr = cy + x0 * math.sin(-eps) + y0 * math.cos(-eps)
        c.point(xr, yr, color="crimson", r=4.2, avoid_collisions=False)

    # Mark satellite at solstice peak (r = 4 R_E at angle +23.44°)
    sx = cx + rs_px * math.cos(eps)
    sy = cy - rs_px * math.sin(eps)
    c.segment((cx, cy), (sx, sy), color="crimson", width=1.8)
    c.label(cx + 84, cy - 52, "r = 4 R_{E}", color="crimson", size=10.4, bold=True, anchor="middle")
    c.label(sx - 6, sy - 20, "Satellite Ring (Ecliptic)", color="crimson", size=10.2, bold=True, anchor="end")
    c.point(cx, cy, label="Earth (R_{E})", color="teal", r=3.6, offset=(0, 58), avoid_collisions=False, label_size=10.0)

    info_card(
        c, 520.0, 56.0, 350.0, "Satellite Equator Setup",
        [
            ("Satellite altitude:", "h = 3 R_E \\;⇒\\; r = R_E + 3 R_E = 4 R_E"),
            ("Actual orbital plane:", "\\text{Ecliptic (tilted by }\\varepsilon = 23.44^\\circ\\text{)}"),
            ("Measurement rule:", "\\text{Dec relative to satellite at same RA}"),
            ("Find:", "\\text{Max } |\\Delta\\delta|_{max} \\text{ across Earth}"),
        ],
        row_h=64.0,
        eq_size=11.4,
    )
    return c


def fr2025_q6_sol() -> GGBCanvas:
    """Exact meridian cross-section showing obliquity 23.5° + horizontal parallax 14.5° = 38.0°."""
    c = GGBCanvas(width=920, height=465, theme="ggb_match", title="USAAAO 2025 Q6 Solution — Obliquity (23.5°) + Diurnal Parallax (14.5°) = 38°")
    # True-scale meridian slice: Earth R_E = 56 px, satellite r = 4 R_E = 224 px!
    cx, cy = 178.0, 278.0
    re_px = 56.0
    rs_px = 4.0 * re_px  # 224 px

    c.circle(cx, cy, re_px, stroke="teal", fill="teal", fill_opacity=0.18, width=2.0)
    c.dashed((cx - 72, cy), (cx + 286, cy), color="blue", width=1.8)
    c.label(cx + 280, cy + 16, "Celestial Equator (δ = 0°)", color="blue", size=10.0, bold=True, anchor="end")

    # Satellite at solstice peak (r = 4 R_E at angle +23.44° above celestial equator)
    eps_deg = 23.44
    eps = math.radians(eps_deg)
    sx, sy = cx + rs_px * math.cos(eps), cy - rs_px * math.sin(eps)

    # Tangent point T on Earth's southern limb giving MAXIMUM downward parallax (angle adds to +23.44°!)
    # Line from S to T is tangent to circle (cx, cy, re_px): angle of CT from CS is -(90° - p_max)
    p_deg = math.degrees(math.asin(0.25))  # 14.478°
    ang_ct = math.radians(eps_deg - (90.0 - p_deg))  # -52.08°
    tx, ty = cx + re_px * math.cos(ang_ct), cy - re_px * math.sin(ang_ct)

    # Geocentric ray O -> S, radius O -> T (right angle at T!), and observer sightline T -> S
    c.segment((cx, cy), (sx, sy), color="blue", width=2.2)
    c.segment((cx, cy), (tx, ty), color="teal", width=2.2)
    c.segment((tx, ty), (sx, sy), color="crimson", width=2.6)
    c.right_angle((tx, ty), (cx, cy), (sx, sy), size=11.0, color="teal")

    # Horizontal equatorial reference from observer T to show total apparent angle eps + p_max = 37.9°!
    c.dashed((tx, ty), (tx + 210.0, ty), color="muted", width=1.4)

    # Angle arcs: eps at O, p_max at S, total 38° at observer T!
    c.angle_arc((cx, cy), (cx + 120.0, cy), (sx, sy), r=90.0, label="ε = 23.5°", color="blue", fill_opacity=0.16, math_label=False, label_size=9.8, label_radius_factor=1.68)
    c.angle_arc((sx, sy), (tx, ty), (cx, cy), r=68.0, label=None, color="crimson", fill_opacity=0.18)
    c.label(sx - 92.0, sy + 14.0, "p_{max} = 14.5°", color="crimson", size=9.8, bold=True, anchor="end")
    c.angle_arc((tx, ty), (tx + 120.0, ty), (sx, sy), r=46.0, label="38.0°", color="amber", fill_opacity=0.22, math_label=False, label_size=10.0, label_radius_factor=1.62)

    c.point(cx, cy, label="O", color="black", r=4.0, offset=(-14, -12), avoid_collisions=False, label_size=10.4)
    c.point(tx, ty, label="Observer (Tangent)", color="teal", r=4.8, offset=(-10, 22), avoid_collisions=False, label_size=9.8)
    c.point(sx, sy, label="Satellite (4 R_{E})", color="crimson", r=5.4, offset=(0, -18), avoid_collisions=False, label_size=10.2)
    c.label((cx + sx) / 2 - 18, (cy + sy) / 2 - 18, "r = 4 R_{E}", color="blue", size=10.0, bold=True, anchor="end")
    c.label((cx + tx) / 2 - 14, (cy + ty) / 2 + 12, "R_{E}", color="teal", size=10.0, math=True, anchor="end")
    c.label(250.0, 424.0, "True-scale meridian slice (r = 4 R_{E}): sin p_{max} = R_{E} / 4R_{E} = 1/4", color="black", size=10.4, bold=True, anchor="middle")

    info_card(
        c, 520.0, 42.0, 372.0, "Maximum Declination Shift",
        [
            ("1. Ecliptic obliquity:", "\\varepsilon = 23.44^\\circ \\approx 23.5^\\circ"),
            ("2. Orbital radius:", "r = R_E + 3 R_E = 4 R_E"),
            ("Max horizontal parallax:", "\\sin p_{max} = R_E / r = 1/4"),
            ("Parallax angle:", "p_{max} = \\arcsin(0.25) = 14.48^\\circ \\approx 14.5^\\circ"),
            ("Superposed maximum:", "|\\Delta\\delta|_{max} = 23.5^\\circ + 14.5^\\circ = 38^\\circ\\text{ — (a)}"),
        ],
        row_h=64.0,
        eq_size=11.3,
    )
    return c


def fr2025_q7_sol() -> GGBCanvas:
    """Boston to Mumbai geodesic distance on 3D spherical Earth (theta = 110.14°, d = 12,247 km)."""
    c = GGBCanvas(width=920, height=465, theme="ggb_match", title="USAAAO 2025 Q7 Solution — Boston to Mumbai Polar Geodesic (12,247 km)")
    # Polar-tilted Northern Hemisphere view centered around lon ~ 0° (Atlantic/Europe/Arctic) so Boston (-71°) & Mumbai (+73°) both sit clearly on front!
    sp = Sphere3D(c, cx=232.0, cy=234.0, radius=162.0, az_deg=-90.0, el_deg=54.0)
    sp.draw_outline(fill="card_fill", fill_opacity=0.22)

    vNP = np.array([0.0, 0.0, 1.0])
    vBos = geo_vec(42.3603, -71.0578)
    vMum = geo_vec(19.0761, 72.8775)

    # Equator + Prime Meridian reference
    sp.draw_great_circle(vNP, color="muted", front_width=1.4)
    sp.draw_geodesic_arc(vNP, vBos, color="blue", front_width=2.4)
    sp.draw_geodesic_arc(vNP, vMum, color="teal", front_width=2.4)
    sp.draw_geodesic_arc(vBos, vMum, color="crimson", front_width=3.0)

    sp.point_3d(vNP, label="NP", color="black", offset=(0, 18))
    sp.point_3d(vBos, label="Boston (42.4° N, 71.1° W)", color="blue", offset=(-10, 26))
    sp.point_3d(vMum, label="Mumbai\n(19.1° N, 72.9° E)", color="teal", offset=(62, 18))

    p_np = sp.project(vNP)[:2]
    p_mb = sp.project((vNP + vBos) / np.linalg.norm(vNP + vBos))[:2]
    p_mm = sp.project((vNP + vMum) / np.linalg.norm(vNP + vMum))[:2]
    p_gc = sp.project((vBos + vMum) / np.linalg.norm(vBos + vMum))[:2]
    c.label(p_np[0] - 26, p_np[1] + 44, "Δλ = 143.94°", color="amber", size=10.2, bold=True, anchor="middle")
    c.label(p_mb[0] - 14, p_mb[1] + 8, "47.64°", color="blue", size=10.0, bold=True, anchor="end")
    c.label(p_mm[0] + 8, p_mm[1] + 16, "70.92°", color="teal", size=10.0, bold=True, anchor="start")
    c.label(238.0, 48.0, "Great-Circle Arc: θ = 110.14° (12,247 km)", color="crimson", size=11.0, bold=True, anchor="middle")
    c.label(238.0, 434.0, "Shortest geodesic arcs over the Arctic (Δλ = 143.94°)", color="black", size=10.6, bold=True, anchor="middle")

    info_card(
        c, 514.0, 40.0, 380.0, "Boston → Mumbai Geodesic",
        [
            ("Decimal coordinates:", "\\phi_1 = 42.36^\\circ,\\; \\phi_2 = 19.08^\\circ,\\; \\Delta\\lambda = 143.94^\\circ"),
            ("Spherical law of cosines:", "\\cos\\theta = \\sin\\phi_1\\sin\\phi_2 + \\cos\\phi_1\\cos\\phi_2\\cos\\Delta\\lambda"),
            ("Numerical value:", "\\cos\\theta = 0.2202 - 0.5645 = -0.3443"),
            ("Central angle θ:", "\\theta = 110.14^\\circ = 1.9223\\text{ rad}"),
            ("Geodesic arc length:", "d = R_E\\theta = 12,247\\text{ km} \\approx 12250\\text{ km — (d)}"),
        ],
        row_h=64.0,
        eq_size=11.1,
    )
    return c


def fr2025_q8_sol() -> GGBCanvas:
    """Lorentzian (homogeneous) vs Gaussian (inhomogeneous) spectral line profiles of equal FWHM w."""
    c = GGBCanvas(width=920, height=465, theme="ggb_match", title="USAAAO 2025 Q8 Solution — Lorentzian Wings vs. Gaussian Core (Same FWHM)")
    p = Plot2D(
        c,
        rect=(78.0, 48.0, 434.0, 344.0),
        xlim=(-4.0, 4.0), ylim=(-4.2, 0.35),
        xlabel="Frequency Detuning  (f − f₀) / w   [Units of FWHM]",
        ylabel="log₁₀[ P(f) / P(f₀) ]",
        title="Equal-FWHM Profiles (Log Scale Exposes Heavy Lorentzian Wings)",
        xticks=[-4, -2, -0.5, 0, 0.5, 2, 4],
        yticks=[-4, -3, -2, -1, 0],
    )
    u = np.linspace(-4.0, 4.0, 500)
    # Normalized to 1 at line center u = 0, both equal to 0.5 at |u| = 0.5 (FWHM = 1):
    # Lorentzian: L(u) = 1 / (1 + 4 u^2); Gaussian: G(u) = exp(-4 ln(2) u^2)
    L_log = np.log10(1.0 / (1.0 + 4.0 * u * u))
    G_log = np.log10(np.exp(-4.0 * math.log(2.0) * u * u))
    # Clip Gaussian at ylim bottom so line stays cleanly inside plot
    mask_g = G_log >= -4.2

    p.hline(math.log10(0.5), color="muted", dash="4,4", width=1.2)
    p.curve(u, L_log, color="crimson", width=2.6)
    p.curve(u[mask_g], G_log[mask_g], color="blue", width=2.4, dash="6,4")

    p.marker(0.5, math.log10(0.5), label="Same FWHM (0.5 peak)", color="teal", r=4.6, offset=(76, 12), label_size=9.4)
    p.marker(2.5, math.log10(1.0 / 26.0), color="crimson", r=4.6)
    c.label(*p.pt(2.65, -1.10), "Lorentzian (Homog.)\n∝ (f − f₀)⁻² wings", color="crimson", size=9.6, bold=True, anchor="middle")
    c.label(*p.pt(-2.55, -3.55), "Gaussian (Doppler)\nexp(−u²) drops fast", color="blue", size=9.6, bold=True, anchor="middle")
    c.label(*p.pt(2.35, -3.65), "Far wings: P_{I} ≫ P_{II} ⇒ Q False!", color="teal", size=9.6, bold=True, anchor="middle")

    info_card(
        c, 534.0, 42.0, 360.0, "Evaluating P, Q, R",
        [
            ("Statement P (T → 0 K):", "\\Delta E\\,\\Delta t \\ge \\hbar/2 ⇒ \\text{finite natural width (False)}"),
            ("Statement Q (wings at 2f₀):", "\\text{Lorentzian } (\\Delta f)^{-2} \\gg \\text{Gaussian } e^{-\\Delta f²}"),
            ("Wing probability ordering:", "P_I(2f_0) > P_{II}(2f_0) ⇒ \\text{Q is False}"),
            ("Statement R (T → 2T):", "\\Delta f_{Dop} \\propto \\sqrt{T} ⇒ \\sqrt{2}\\times\\text{ (not }2\\times\\text{, False)}"),
            ("Result:", "\\text{None correct — Answer (a)}"),
        ],
        row_h=64.0,
        eq_size=11.0,
    )
    return c


def fr2025_q14_16_sol() -> GGBCanvas:
    """Rotating cylindrical space station (R=50m, T=14.2s) & Coriolis deflection landing ahead of thrower."""
    c = GGBCanvas(width=920, height=465, theme="ggb_match", title="USAAAO 2025 Q14–16 Solution — Spin Gravity & Coriolis Ball Deflection")
    cx, cy = 258.0, 232.0
    R = 160.0

    # Rotating cylinder inner floor (CCW rotation: omega points OUT of page, matching Q14-16_USAAAO_2025.jpeg!)
    c.circle(cx, cy, R, stroke="black", fill="card_fill", fill_opacity=0.22, width=2.4)
    c.point(cx, cy, label="Axis (ω ⊙)", color="black", r=4.6, offset=(0, -18), avoid_collisions=False, label_size=10.4)

    # Rotation direction arrow along bottom (counterclockwise -> rightward at bottom!)
    c.arc(cx, cy, R + 16.0, -112.0, -68.0, stroke="blue", width=2.2, arrow_end=True)
    c.label(cx, cy + R + 34.0, "Cylinder Rotation (CCW, ω = √(g/R))", color="blue", size=10.2, bold=True, anchor="middle")

    # Exact kinematics of ball thrown radially inward at v_r = 0.65 * omega * R from bottom (0, -R)
    # In inertial frame: starts at (0, -R) with velocity (v_t = wR, +v_r = 0.65 wR) -> straight chord!
    # In rotating frame (angle theta = w t): x_rot(t), y_rot(t) curves RIGHTWARD (forward in rotation direction)!
    vr_ratio = 0.65  # v_r / (w R)
    # Hits floor again when x^2 + y^2 = R^2 -> (t)^2 + (-1 + vr*t)^2 = 1 -> t*( (1+vr^2)t - 2*vr ) = 0 -> t_land = 2*vr/(1+vr^2)
    t_land = 2.0 * vr_ratio / (1.0 + vr_ratio ** 2)  # w * t_land = 0.9139 rad = 52.4°!
    ts = np.linspace(0.0, t_land, 100)
    # Inertial straight chord
    x_in = ts
    y_in = -1.0 + vr_ratio * ts
    # Rotating frame trajectory (rotate inertial coords clockwise by angle = t so thrower stays at bottom!)
    x_rot = x_in * np.cos(ts) + y_in * np.sin(ts)
    y_rot = -x_in * np.sin(ts) + y_in * np.cos(ts)

    pts_in = [(cx + R * xi, cy - R * yi) for xi, yi in zip(x_in, y_in)]
    pts_rot = [(cx + R * xr, cy - R * yr) for xr, yr in zip(x_rot, y_rot)]

    # Draw inertial straight line (dashed teal) and rotating-frame Coriolis curve (solid crimson)!
    c.polyline(pts_in, stroke="teal", width=2.0, dash="6,4")
    c.polyline(pts_rot, stroke="crimson", width=2.8)

    # Thrower at bottom (0, -R), facing right (+x)
    p_throw = (cx, cy + R)
    c.point(p_throw[0], p_throw[1], label="Thrower", color="black", r=5.4, offset=(-46, -14), avoid_collisions=False, label_size=10.2)
    c.vector((cx, cy + R - 4), (cx, cy + R - 62), color="blue", width=2.2)
    c.label(cx - 10, cy + R - 38, "v (throw)", color="blue", size=9.6, bold=True, anchor="end")

    # Coriolis force arrow at mid-ascent pointing RIGHT (+x, forward!)
    mid_i = 28
    pm = pts_rot[mid_i]
    c.vector(pm, (pm[0] + 44.0, pm[1]), color="amber", width=2.4)
    c.label(pm[0] + 46.0, pm[1] - 12, "F_{Cor} = −2m(ω×v)", color="amber", size=9.4, bold=True, anchor="start")

    # Landing point in rotating frame (ahead / in front of thrower!)
    p_land = pts_rot[-1]
    c.point(p_land[0], p_land[1], label="Lands IN FRONT!", color="crimson", r=5.6, offset=(54, 14), avoid_collisions=False, label_size=10.2)
    c.label(pts_in[55][0] - 6, pts_in[55][1] - 24, "Inertial chord", color="teal", size=9.4, bold=True, anchor="start")

    info_card(
        c, 520.0, 38.0, 372.0, "Q14–16 Space Station",
        [
            ("Q14 Spin period (R = 50 m):", "T = 2\\pi\\sqrt{R/g} = 14.2\\text{ s — (d)}"),
            ("Q15 Coriolis < 0.01 g:", "2 v\\sqrt{g/R} < 0.01 g ⇒ R > 4077\\text{ m}"),
            ("Minimum station radius:", "R_{min} \\approx 4.1\\text{ km — (e)}"),
            ("Q16 Upward throw (v = +v_y ŷ):", "F_{Cor} = -2m(\\omega \\hat{z} \\times v_y \\hat{y}) = +2m\\omega v_y \\hat{x}"),
            ("Landing position:", "\\text{Advances ahead (in front) — (b)}"),
        ],
        row_h=64.0,
        eq_size=11.1,
    )
    return c


def fr2025_q17_sol() -> GGBCanvas:
    """Radiative (Alice: R_A) vs spherical conductive (Bob: R_B) core estimates & T(r) profile."""
    c = GGBCanvas(width=920, height=465, theme="ggb_match", title="USAAAO 2025 Q17 Solution — Radiative vs. Conductive Core Radius Models")
    p = Plot2D(
        c,
        rect=(78.0, 48.0, 434.0, 344.0),
        xlim=(0.0, 1.05), ylim=(0.0, 1.12),
        xlabel="Dimensionless Radius  r / R",
        ylabel="Temperature Ratio  T(r) / T_{c}",
        title="Bob's Spherical Conduction Profile T(r) vs. Alice's Core R_{A}",
        xticks=[0.0, 0.2, 0.4, 0.6, 0.8, 1.0],
        yticks=[0.0, 0.25, 0.5, 0.75, 1.0],
    )
    # Illustrative parameters: T_s/T_c = 0.08, R_B/R = 0.05 -> T(r) = T_s + (T_c-T_s)*(1/r - 1)/(1/R_B - 1)
    # And Alice's R_A/R = (T_s/T_c)^2 = 0.20 (shown with T_s/T_c = 0.45 for clear visual separation? Better: show R_B = 0.08, R_A = 0.28!)
    rB = 0.08
    rA = 0.28
    Ts_r = 0.06
    rr = np.linspace(rB, 1.0, 300)
    T_cond = Ts_r + (1.0 - Ts_r) * ((1.0 / rr - 1.0) / (1.0 / rB - 1.0))

    # Flat isothermal core [0, rB] + 1/r conduction profile [rB, 1]
    p.curve(np.array([0.0, rB]), np.array([1.0, 1.0]), color="crimson", width=2.6)
    p.curve(rr, T_cond, color="crimson", width=2.6)
    # Alice's direct blackbody core boundary at R_A
    p.vline(rA, color="blue", dash="5,4", width=2.0)
    p.vline(rB, color="crimson", dash="4,4", width=1.6)
    p.hline(Ts_r, color="muted", dash="3,3", width=1.2)

    p.marker(rB, 1.0, label="Bob's core R_{B}", color="crimson", r=5.0, offset=(54, 14), label_size=9.8)
    p.marker(rA, 1.0, label="Alice's core R_{A} = R(T_{s}/T_{c})²", color="blue", r=5.0, offset=(112, -16), label_size=9.6)
    p.marker(1.0, Ts_r, label="Surface (R, T_{s})", color="teal", r=4.8, offset=(-56, -16), label_size=9.6)
    c.label(*p.pt(0.45, 0.36), "Fourier 1/r profile:\nL = −4π r² κ (dT/dr)", color="crimson", size=9.8, bold=True, anchor="start")

    info_card(
        c, 534.0, 40.0, 360.0, "Core Radius Ratio R_{A}/R_{B}",
        [
            ("Surface blackbody flux:", "L = 4\\pi R^2 \\sigma T_s^4"),
            ("Alice (core radiates L):", "4\\pi R_A^2 \\sigma T_c^4 = L ⇒ R_A = R(T_s/T_c)^2"),
            ("Bob (spherical conduction):", "1/R_B - 1/R = \\kappa(T_c - T_s) / (R^2\\sigma T_s^4)"),
            ("Large-κ limit (R_{B} ≪ R):", "R_B \\approx R^2\\sigma T_s^4 / (\\kappa T_c)"),
            ("Exact ratio scaling:", "R_A / R_B = (\\kappa/\\sigma)/(R T_c T_s^2) — (c)"),
        ],
        row_h=64.0,
        eq_size=11.1,
    )
    return c


def fr2025_q18_desc() -> GGBCanvas:
    """Connor's island vertical stick with 105° angle between sunrise and sunset shadows (neutral setup)."""
    c = GGBCanvas(width=900, height=455, theme="ggb_match", title="USAAAO 2025 Q18 — Sunrise & Sunset Shadow Angle (105°) Setup")
    cx, cy = 264.0, 232.0
    R = 148.0
    c.circle(cx, cy, R, stroke="black", fill="card_fill", fill_opacity=0.35, width=1.6)
    c.dashed((cx, cy - R - 18), (cx, cy + R + 18), color="muted", width=1.2)
    c.dashed((cx - R - 18, cy), (cx + R + 18, cy), color="muted", width=1.2)
    c.label(cx, cy - R - 26, "North", color="black", size=11.4, bold=True, anchor="middle")
    c.label(cx, cy + R + 30, "South", color="black", size=11.4, bold=True, anchor="middle")
    c.label(cx + R + 22, cy + 4, "East", color="black", size=11.2, bold=True, anchor="start")
    c.label(cx - R - 22, cy + 4, "West", color="black", size=11.2, bold=True, anchor="end")

    # Sunrise shadow & Sunset shadow symmetric across meridian with 105° between them (52.5° each side of South!)
    half = math.radians(52.5)
    p_sr_sh = (cx - 122.0 * math.sin(half), cy + 122.0 * math.cos(half))  # SW shadow (from NE sunrise)
    p_ss_sh = (cx + 122.0 * math.sin(half), cy + 122.0 * math.cos(half))  # SE shadow (from NW sunset)
    p_sr_sun = (cx + R * math.sin(half), cy - R * math.cos(half))
    p_ss_sun = (cx - R * math.sin(half), cy - R * math.cos(half))

    c.dashed((cx, cy), p_sr_sun, color="amber", width=1.6)
    c.dashed((cx, cy), p_ss_sun, color="amber", width=1.6)
    c.body(p_sr_sun[0], p_sr_sun[1], 12.0, kind="sun", label="Sunrise", label_offset=(36, -12))
    c.body(p_ss_sun[0], p_ss_sun[1], 12.0, kind="sun", label="Sunset", label_offset=(-38, -12))

    c.vector((cx, cy), p_sr_sh, color="crimson", width=2.6)
    c.vector((cx, cy), p_ss_sh, color="blue", width=2.6)
    c.angle_arc((cx, cy), p_ss_sh, p_sr_sh, r=56.0, label="105°", color="teal", fill_opacity=0.22, math_label=False, label_size=11.4, label_radius_factor=1.38)
    c.point(cx, cy, label="Stick", color="black", r=4.6, offset=(22, -16), avoid_collisions=False, label_size=10.2)
    c.label(p_sr_sh[0] - 10, p_sr_sh[1] + 18, "Sunrise\nShadow", color="crimson", size=9.6, bold=True, anchor="end")
    c.label(p_ss_sh[0] + 10, p_ss_sh[1] + 18, "Sunset\nShadow", color="blue", size=9.6, bold=True, anchor="start")

    info_card(
        c, 526.0, 62.0, 344.0, "Island Shadow Measurement",
        [
            ("Observation times:", "\\text{Sunrise and Sunset } (h = 0^\\circ)"),
            ("Measured shadow angle:", "\\Delta A_{shadow} = 105^\\circ"),
            ("Unknown date constraint:", "|\\delta_\\odot| \\le \\varepsilon = 23.44^\\circ"),
            ("Find:", "\\text{Allowed geographic latitude range } \\phi"),
        ],
        row_h=64.0,
        eq_size=11.4,
    )
    return c


def fr2025_q18_sol() -> GGBCanvas:
    """Horizon amplitude θ = 37.5° and exact minimum-latitude curve φ(δ) ≥ 49.2° N."""
    c = GGBCanvas(width=920, height=465, theme="ggb_match", title="USAAAO 2025 Q18 Solution — Sunrise/Sunset Azimuth Bound (φ ≥ 49.2°)")
    p = Plot2D(
        c,
        rect=(78.0, 48.0, 434.0, 344.0),
        xlim=(0.0, 26.0), ylim=(35.0, 92.0),
        xlabel="Solar Declination Magnitude  |δ_☉| (degrees)",
        ylabel="Required Latitude  φ (degrees N)",
        title="Exact Latitude Curve: cos φ = sin|δ| / sin(37.5°)",
        xticks=[0, 5, 10, 15, 20, 23.44],
        yticks=[40, 49.2, 60, 70, 80, 90],
    )
    dec_d = np.linspace(0.0, 23.44, 240)
    cos_phi = np.sin(np.radians(dec_d)) / math.sin(math.radians(37.5))
    phi_d = np.degrees(np.arccos(cos_phi))
    phi_min = float(phi_d[-1])  # 49.20°

    # Shade forbidden declination zone |delta| > 23.44°
    x_sol, _ = p.pt(23.44, 35.0)
    x_max, _ = p.pt(26.0, 35.0)
    _, y_top = p.pt(0.0, 92.0)
    _, y_bot = p.pt(0.0, 35.0)
    c.polygon([(x_sol, y_top), (x_max, y_top), (x_max, y_bot), (x_sol, y_bot)], stroke="none", fill="crimson", fill_opacity=0.12, layer="fills")

    # Shade valid interval (40°, 50°) band showing overlap at [49.2°, 50°]
    x_0, _ = p.pt(0.0, 40.0)
    _, y_50 = p.pt(0.0, 50.0)
    _, y_40 = p.pt(0.0, 40.0)
    c.polygon([(x_0, y_50), (x_sol, y_50), (x_sol, y_40), (x_0, y_40)], stroke="none", fill="green_fill", fill_opacity=0.22, layer="fills")

    p.curve(dec_d, phi_d, color="blue", width=2.8)
    p.vline(23.44, color="crimson", dash="5,4", width=1.8)
    p.hline(phi_min, color="teal", dash="5,4", width=1.6)
    p.marker(23.44, phi_min, label="Min φ = 49.2° N (Solstice)", color="crimson", r=5.4, offset=(-92, -16), label_size=9.8)
    c.label(*p.pt(11.0, 44.5), "Choice (e): (40° N, 50° N)", color="teal", size=9.8, bold=True, anchor="middle")
    c.label(*p.pt(12.0, 79.0), "φ = arccos(sin|δ| / 0.6088)", color="blue", size=10.0, bold=True, anchor="middle")

    info_card(
        c, 534.0, 40.0, 360.0, "Minimum Latitude Proof",
        [
            ("Azimuth amplitude θ:", "180^\\circ - 2\\theta = 105^\\circ ⇒ \\theta = 37.5^\\circ"),
            ("Horizon law (h = 0°):", "\\sin|\\delta| = \\cos\\phi\\,\\sin(37.5^\\circ)"),
            ("Upper bound |δ| ≤ 23.44°:", "\\cos\\phi \\le \\sin(23.44^\\circ) / \\sin(37.5^\\circ) = 0.6534"),
            ("Minimum possible latitude:", "\\phi \\ge \\arccos(0.6534) = 49.2^\\circ\\text{ N}"),
            ("Unique matching interval:", "(40^\\circ\\text{ N},\\; 50^\\circ\\text{ N})\\text{ — Answer (e)}"),
        ],
        row_h=64.0,
        eq_size=11.1,
    )
    return c


def fr2025_q20_sol() -> GGBCanvas:
    """Polar Earth longitude dial on autumnal equinox reconciling UTC 3:00 am vs LMT 5:52 am -> 43° W."""
    c = GGBCanvas(width=920, height=455, theme="ggb_match", title="USAAAO 2025 Q20 Solution — Equinox Sunrise, EoT (+8 min) & Longitude (43° W)")
    cx, cy, R = 258.0, 230.0, 146.0

    # Sunlight coming from RIGHT (12:00 Noon meridian on right, 6:00 AM sunrise at bottom, 0:00 Midnight on left)
    for dy_s in (-88, -44, 0, 44, 88):
        c.vector((cx + R + 58, cy + dy_s), (cx + R + 20, cy + dy_s), color="amber", width=1.8)
    c.label(cx + R + 38, cy - 108, "Equinox Sun\n(True 12:00)", color="amber", size=9.8, bold=True, anchor="middle")

    # Earth disk viewed from above North Pole (CCW rotation): left half = night (shaded), right half = day
    c.circle(cx, cy, R, stroke="black", fill="card_fill", fill_opacity=0.20, width=2.0)
    # Night hemisphere (left semicircle)
    th_n = np.linspace(math.pi / 2, 3 * math.pi / 2, 80)
    poly_n = [(cx + R * math.cos(t), cy - R * math.sin(t)) for t in th_n]
    c.polygon(poly_n, stroke="none", fill="blue", fill_opacity=0.14, layer="fills")
    c.segment((cx, cy - R), (cx, cy + R), color="black", width=1.8)
    c.dashed((cx - R, cy), (cx + R, cy), color="muted", width=1.2)

    # Local Apparent Sunrise = 6:00 AM (bottom, -90°); Local Mean Time = 5:52 AM (2° before 6:00 AM);
    # Greenwich UTC = 3:00 AM -> 43° West of Greenwich means Greenwich is 43° EAST (CCW) of Christopher!
    # Wait: Christopher's LMT = 5:52 AM, UTC = 3:00 AM? Hold on! Look at the solution:
    # Solution says: t_mean = 5:52 AM, watch (UTC) = 3:00 AM -> |Δt| = 2h 52m -> 43° W!
    # Let's place Christopher right at the Dawn Terminator (6:00 AM Apparent / 5:52 AM Mean, bottom of disk)
    # and mark the 2h 52m = 43° longitude arc clearly!
    p_chr = (cx, cy + R)
    ang_g = math.radians(-90.0 - 43.0)  # 43° clockwise (3:00 AM side) -> (-133°)
    p_utc = (cx + R * math.cos(ang_g), cy - R * math.sin(ang_g))

    c.segment((cx, cy), p_chr, color="crimson", width=2.4)
    c.segment((cx, cy), p_utc, color="blue", width=2.4)
    c.angle_arc((cx, cy), p_utc, p_chr, r=72.0, label="43°", color="teal", fill_opacity=0.22, math_label=False, label_size=11.0, label_radius_factor=1.35)

    c.point(cx, cy, label="NP", color="black", r=4.2, offset=(16, -14), avoid_collisions=False, label_size=10.2)
    c.point(p_chr[0], p_chr[1], label="Christopher (Dawn: 5:52 LMT)", color="crimson", r=5.4, offset=(54, 24), avoid_collisions=False, label_size=9.8)
    c.point(p_utc[0], p_utc[1], label="Watch 3:00 AM (UTC)", color="blue", r=5.2, offset=(-38, 22), avoid_collisions=False, label_size=9.8)
    c.label(cx - 72, cy - 36, "Night\n(0:00–6:00)", color="blue", size=9.6, bold=True, anchor="middle")
    c.label(cx + 72, cy - 36, "Daylight\n(6:00–18:00)", color="amber", size=9.6, bold=True, anchor="middle")
    c.label(cx, cy - R - 18, "91st Sunrise = 90 days after Summer Solstice = Autumnal Equinox", color="black", size=10.4, bold=True, anchor="middle")

    info_card(
        c, 524.0, 42.0, 368.0, "Equinox Longitude & EoT",
        [
            ("Date (91st sunrise):", "90\\text{ d after solstice} ⇒ \\text{Autumnal Equinox}"),
            ("Equinox apparent sunrise:", "t_{solar} = 6^h 00^m\\text{ (all latitudes)}"),
            ("Apply EoT (+8 min):", "t_{mean} = t_{solar} - EoT = 5^h 52^m"),
            ("Compare to watch (3:00):", "|\\Delta t| = 5^h 52^m - 3^h 00^m = 2^h 52^m"),
            ("Longitude (15°/h):", "\\lambda = 2(15^\\circ) + 52(0.25^\\circ) = 43^\\circ\\text{ W — (a)}"),
        ],
        row_h=64.0,
        eq_size=11.3,
    )
    return c


def fr2025_q21_desc() -> GGBCanvas:
    """3D celestial sphere showing Rigel and Betelgeuse connected by an arc (neutral setup)."""
    c = GGBCanvas(width=900, height=455, theme="ggb_match", title="USAAAO 2025 Q21 — Rigel & Betelgeuse Celestial Sphere Setup")
    sp = Sphere3D(c, cx=262.0, cy=230.0, radius=164.0, az_deg=-10.0, el_deg=16.0)
    sp.draw_outline(fill="card_fill", fill_opacity=0.22)

    vNCP = np.array([0.0, 0.0, 1.0])
    # Center Orion (RA ~ 5.6h = 84°) on front (+x after az=-10°) -> shift RA by -84°
    vRig = geo_vec(-8.2016, 78.633 - 84.0)
    vBet = geo_vec(7.4112, 89.138 - 84.0)

    sp.draw_great_circle(vNCP, color="black", front_width=2.0)
    sp.draw_geodesic_arc(vRig, vBet, color="crimson", front_width=3.0)

    sp.point_3d(vNCP, label="NCP", color="black", offset=(0, -16))
    sp.point_3d(vBet, label="Betelgeuse (+7° 25')", color="crimson", offset=(68, -14))
    sp.point_3d(vRig, label="Rigel (−8° 12')", color="blue", offset=(-64, 18))
    c.label(426.0, 268.0, "Cel. Equator", color="black", size=9.8, bold=True, anchor="start")
    c.label(262.0, 428.0, "At what latitudes can the Rigel–Betelgeuse segment appear vertical?", color="black", size=10.4, bold=True, anchor="middle")

    info_card(
        c, 518.0, 56.0, 354.0, "Orion Star Coordinates",
        [
            ("Rigel (β Ori):", "\\alpha_R = 5^h 14^m 32^s,\\; \\delta_R = -8^\\circ 12'"),
            ("Betelgeuse (α Ori):", "\\alpha_B = 5^h 56^m 33^s,\\; \\delta_B = +7^\\circ 25'"),
            ("RA difference:", "\\Delta\\alpha = 42^m 01^s = 10.504^\\circ"),
            ("Find:", "\\text{Max latitude range } |\\phi| < \\phi_{max}"),
        ],
        row_h=64.0,
        eq_size=11.4,
    )
    return c


def fr2025_q21_sol() -> GGBCanvas:
    """Exact 3D celestial sphere showing full Rigel–Betelgeuse great circle & its vertex at δ_max = ±56.3°."""
    c = GGBCanvas(width=920, height=465, theme="ggb_match", title="USAAAO 2025 Q21 Solution — Rigel–Betelgeuse Great Circle & Vertex (±56.3°)")
    sp = Sphere3D(c, cx=262.0, cy=232.0, radius=164.0, az_deg=-24.0, el_deg=18.0)
    sp.draw_outline(fill="card_fill", fill_opacity=0.22)

    vNCP = np.array([0.0, 0.0, 1.0])
    vRig = geo_vec(-8.2016, 78.633 - 84.0)
    vBet = geo_vec(7.4112, 89.138 - 84.0)
    # Normal to great circle through Rigel & Betelgeuse:
    n_gc = np.cross(vRig, vBet)
    n_gc = n_gc / np.linalg.norm(n_gc)
    if n_gc[2] < 0:
        n_gc = -n_gc
    # Exact inclination = arccos(n_z) = 56.30°!
    # Highest-declination vertex V on the great circle (direction of projection of +z onto plane perp to n_gc):
    vVert = vNCP - np.dot(vNCP, n_gc) * n_gc
    vVert = vVert / np.linalg.norm(vVert)
    dec_max = math.degrees(math.asin(vVert[2]))  # 56.30°!

    # Celestial Equator + ±56.3° latitude band parallels + Full Rigel–Betelgeuse great circle
    sp.draw_great_circle(vNCP, color="black", front_width=1.8)
    par_n = np.array([geo_vec(dec_max, lon) for lon in np.linspace(-180, 180, 120)])
    par_s = np.array([geo_vec(-dec_max, lon) for lon in np.linspace(-180, 180, 120)])
    sp.draw_curve_3d(par_n, color="teal", front_width=1.8)
    sp.draw_curve_3d(par_s, color="teal", front_width=1.8)
    sp.draw_great_circle(n_gc, color="crimson", front_width=2.8)

    sp.point_3d(vNCP, label="NCP", color="black", offset=(0, -16))
    sp.point_3d(vBet, label="Betelgeuse", color="crimson", offset=(68, -10))
    sp.point_3d(vRig, label="Rigel", color="blue", offset=(-34, 16))
    sp.point_3d(vVert, label="Vertex (+56.3°)", color="teal", offset=(-56, -12))
    sp.point_3d(-vVert, label="−56.3°", color="teal", offset=(52, 16))

    c.label(262.0, 434.0, "Vertical iff great circle hits zenith Z ⇒ |φ| ≤ δ_{max} = 56.3°", color="black", size=10.6, bold=True, anchor="middle")

    info_card(
        c, 514.0, 38.0, 380.0, "Great-Circle Vertex Proof",
        [
            ("Vertical condition:", "\\text{Great circle through R & B passes zenith } Z"),
            ("Separation θ (cos law):", "\\cos\\theta = 0.9466 ⇒ \\sin\\theta = 0.3224"),
            ("Great-circle inclination i:", "\\cos\\delta_{max} = \\cos\\delta_R\\cos\\delta_B\\sin\\Delta\\alpha / \\sin\\theta"),
            ("Numerical value:", "\\cos\\delta_{max} = 0.5549 ⇒ \\delta_{max} = 56.3^\\circ"),
            ("Allowed latitude range:", "-55^\\circ < \\phi < 55^\\circ\\text{ (within 5°) — (e)}"),
        ],
        row_h=64.0,
        eq_size=11.0,
    )
    return c


def fr2025_q22_desc() -> GGBCanvas:
    """Coplanar circular orbits of Venus (0.723 AU) and Earth (1.000 AU) around Sun (neutral setup)."""
    c = GGBCanvas(width=900, height=455, theme="ggb_match", title="USAAAO 2025 Q22 — Coplanar Earth & Venus Circular Orbit Setup")
    cx, cy = 262.0, 232.0
    rE = 154.0
    rV = rE * 0.723  # 111.3 px (exact ratio!)

    c.circle(cx, cy, rE, stroke="blue", width=2.2)
    c.circle(cx, cy, rV, stroke="crimson", width=2.2)
    c.body(cx, cy, 16.0, kind="sun", label="Sun", label_offset=(-28, 4))

    # Place Earth at bottom, Venus at a generic evening (eastern) elongation without giving away tangent 90°!
    ex, ey = cx, cy + rE
    ang_v = math.radians(-30.0)
    vx, vy = cx + rV * math.cos(ang_v), cy - rV * math.sin(ang_v)

    c.point(ex, ey, label="Earth (1.000 AU)", color="blue", r=5.4, offset=(0, 22), avoid_collisions=False, label_size=10.4)
    c.point(vx, vy, label="Venus (0.723 AU)", color="crimson", r=5.0, offset=(68, 4), avoid_collisions=False, label_size=10.2)
    c.dashed((ex, ey), (cx, cy), color="muted", width=1.4)
    c.dashed((ex, ey), (vx, vy), color="teal", width=1.8)
    c.angle_arc((ex, ey), (vx, vy), (cx, cy), r=52.0, label="ε", color="teal", fill_opacity=0.20, label_size=12.0, label_radius_factor=1.35)

    info_card(
        c, 520.0, 62.0, 350.0, "Venus Evening Visibility",
        [
            ("Orbital radii (circular):", "r_V = 0.723\\text{ AU},\\quad r_\\oplus = 1.000\\text{ AU}"),
            ("Observer location:", "\\text{Earth's Equator } (\\phi = 0^\\circ)"),
            ("Sky rotation rate:", "\\omega_\\oplus = 15^\\circ / \\text{hour (perp. to horizon)}"),
            ("Find:", "\\text{Max duration Venus visible after sunset}"),
        ],
        row_h=64.0,
        eq_size=11.4,
    )
    return c


def fr2025_q22_sol() -> GGBCanvas:
    """Exact greatest eastern elongation right triangle (sin ε_max = 0.723 -> 46.30°) & setting time (3h 05m)."""
    c = GGBCanvas(width=920, height=465, theme="ggb_match", title="USAAAO 2025 Q22 Solution — Greatest Elongation Right Triangle (46.30° → 3h 05m)")
    cx, cy = 252.0, 226.0
    rE = 152.0
    rV = rE * 0.723  # 109.9 px

    c.circle(cx, cy, rE, stroke="blue", width=1.8, dash="6,4")
    c.circle(cx, cy, rV, stroke="crimson", width=2.2)
    c.body(cx, cy, 15.0, kind="sun", label="Sun (S)", label_offset=(-34, 4))

    # Earth at bottom (cx, cy + rE); Venus strictly at tangent point for greatest eastern elongation!
    # Angle S-E-V = eps_max = 46.30°, angle E-V-S = 90°, angle V-S-E = 43.70° (east = counterclockwise -> right side!)
    ex, ey = cx, cy + rE
    ang_vse = math.radians(90.0 - 46.30)  # 43.70° from downward (+y) toward right (+x)
    vx = cx + rV * math.sin(ang_vse)
    vy = cy + rV * math.cos(ang_vse)

    c.polygon([(cx, cy), (ex, ey), (vx, vy)], stroke="none", fill="teal", fill_opacity=0.12, layer="fills")
    c.segment((cx, cy), (ex, ey), color="blue", width=2.4)
    c.segment((cx, cy), (vx, vy), color="crimson", width=2.4)
    c.segment((ex, ey), (vx, vy), color="teal", width=2.8)
    c.right_angle((vx, vy), (cx, cy), (ex, ey), size=13.0, color="crimson")

    c.angle_arc((ex, ey), (vx, vy), (cx, cy), r=46.0, label="ε_{max} = 46.3°", color="teal", fill_opacity=0.22, math_label=False, label_size=10.0, label_radius_factor=1.68)
    c.point(ex, ey, label="Earth (E)", color="blue", r=5.4, offset=(-40, 14), avoid_collisions=False, label_size=10.4)
    c.point(vx, vy, label="Venus (Tangent)", color="crimson", r=5.4, offset=(56, 8), avoid_collisions=False, label_size=10.2)

    c.label(cx - 10, (cy + ey) / 2, "1.000 AU", color="blue", size=10.2, bold=True, anchor="end")
    c.label((cx + vx) / 2 + 12, (cy + vy) / 2 - 12, "0.723 AU", color="crimson", size=10.2, bold=True, anchor="start")
    c.label(252.0, 424.0, "Equatorial sunset: Venus trails Sun by 46.30° ÷ 15°/h = 3h 05m", color="black", size=10.6, bold=True, anchor="middle")

    info_card(
        c, 520.0, 44.0, 372.0, "Greatest Elongation & Time",
        [
            ("Tangent condition (∠EVS = 90°):", "\\sin\\varepsilon_{max} = r_V / r_\\oplus = 0.723"),
            ("Greatest elongation:", "\\varepsilon_{max} = \\arcsin(0.723) = 46.30^\\circ"),
            ("Equatorial diurnal rate:", "\\omega_\\oplus = 360^\\circ / 24^h = 15^\\circ / \\text{h}"),
            ("Evening visibility duration:", "\\Delta t = 46.30^\\circ / 15^\\circ\\text{h}^{-1} = 3.087\\text{ h}"),
            ("Result:", "\\Delta t \\approx 3^h 05^m\\text{ — Answer (b)}"),
        ],
        row_h=64.0,
        eq_size=11.4,
    )
    return c


def fr2025_q25_sol() -> GGBCanvas:
    """Focal-plane CCD image size (f=1000mm, D=0.1um -> alpha=5e-8 rad) & distance cancellation for T = 3000 K."""
    c = GGBCanvas(width=920, height=445, theme="ggb_match", title="USAAAO 2025 Q25 Solution — CCD Angular Diameter & Distance Cancellation")
    opt = Optics2D(c, x0=44.0, x1=498.0, axis_y=216.0)
    lx = 228.0
    cx_ccd = 438.0  # f = 210 px representing 1000 mm
    opt.draw_thin_lens(lx, half_h=92.0, f=0.0, label="Objective (f = 1000 mm)")

    # Incoming slightly tilted rays from opposite stellar limbs (full angular diameter theta = D/f = 2*alpha)
    h_ccd = 26.0
    slope = h_ccd / (cx_ccd - lx)
    c.segment((54.0, 216.0 - slope * (lx - 54.0)), (cx_ccd, 216.0 + h_ccd), color="crimson", width=2.0)
    c.segment((54.0, 216.0 + slope * (lx - 54.0)), (cx_ccd, 216.0 - h_ccd), color="blue", width=2.0)

    # CCD plane & resolved stellar spot of diameter D = 0.1 um
    c.segment((cx_ccd, 134.0), (cx_ccd, 298.0), color="black", width=3.0)
    c.segment((cx_ccd, 216.0 - h_ccd), (cx_ccd, 216.0 + h_ccd), color="amber", width=4.6)
    c.label(cx_ccd, 122.0, "CCD Focal Plane", color="black", size=10.4, bold=True, anchor="middle")
    c.label(cx_ccd + 10, 220.0, "D = 0.1 μm", color="amber", size=10.2, bold=True, anchor="start")

    # Angle labels theta = D/f on both sides of lens center
    c.angle_arc((lx, 216.0), (54.0, 216.0 + slope * (lx - 54.0)), (54.0, 216.0 - slope * (lx - 54.0)), r=68.0, label="θ = 2α", color="teal", fill_opacity=0.18, math_label=False, label_size=10.4, label_radius_factor=1.55)
    c.label(116.0, 150.0, "Star limbs (R/d = α)", color="blue", size=10.0, bold=True, anchor="middle")

    # Focal length bracket
    c.segment((lx, 336.0), (cx_ccd, 336.0), color="teal", width=1.8)
    c.label((lx + cx_ccd) / 2, 356.0, "f = 1000 mm = 1.0 m", color="teal", size=10.4, bold=True, anchor="middle")
    c.label(270.0, 398.0, "Key insight: Distance d (and parallax p = 50 mas) cancels out of F = σ T⁴ α²!", color="crimson", size=10.2, bold=True, anchor="middle")

    info_card(
        c, 526.0, 40.0, 366.0, "Temperature Without Distance",
        [
            ("Angular radius α:", "\\theta = D/f = 10^{-7}\\text{ rad} ⇒ \\alpha = 5\\times 10^{-8}\\text{ rad}"),
            ("Bolometric flux (m = 1):", "F = F_\\odot 10^{-0.4(27.74)} = 1.09\\times 10^{-8}\\text{ W/m}^2"),
            ("Stefan–Boltzmann (d cancels):", "F = \\sigma T^4 (R/d)^2 = \\sigma T^4 \\alpha^2"),
            ("Solve for T_{eff}:", "T = [F / (\\sigma \\alpha^2)]^{1/4} = 2961\\text{ K}"),
            ("Closest choice:", "T \\approx 3000\\text{ K — Answer (a)}"),
        ],
        row_h=64.0,
        eq_size=11.1,
    )
    return c


# ===========================================================================
# USAAAO 2026 FIRST ROUND — 14 SVGs (2 _desc + 12 _sol across 12 entries)
# ===========================================================================


def fr2026_q3_sol() -> GGBCanvas:
    """Flat galactic rotation curve v(r) = v_0 vs Keplerian falloff & implied linear M(r) ∝ r."""
    c = GGBCanvas(width=920, height=475, theme="ggb_match", title="USAAAO 2026 Q3 Solution — Flat Rotation Curve & Linear Enclosed Mass M(r) ∝ r")
    # Top plot: Rotation speed v(r) / v_0 vs r / r_0
    p1 = Plot2D(
        c,
        rect=(78.0, 34.0, 430.0, 152.0),
        xlim=(0.0, 5.0), ylim=(0.0, 1.32),
        xlabel="",
        ylabel="Speed v / v₀",
        title="Observed Flat Curve v(r) = v₀ vs. Keplerian Falloff",
        xticks=[0, 1, 2, 3, 4, 5],
        yticks=[0.0, 0.5, 1.0],
    )
    r = np.linspace(0.01, 5.0, 300)
    v_obs = np.where(r <= 1.0, r, 1.0)
    v_kep = np.where(r <= 1.0, r, r ** (-0.5))
    p1.vline(1.0, color="muted", dash="4,4", width=1.4)
    p1.curve(r, v_obs, color="blue", width=2.6)
    p1.curve(r, v_kep, color="crimson", width=2.2, dash="6,4")
    c.label(*p1.pt(3.2, 1.12), "Observed: v(r) ≈ v₀ (flat)", color="blue", size=9.6, bold=True, anchor="middle")
    c.label(*p1.pt(3.4, 0.42), "Constant M: v ∝ r^{-1/2}", color="crimson", size=9.4, bold=True, anchor="middle")

    # Bottom plot: Implied Enclosed Mass M(r) / M_0 vs r / r_0
    p2 = Plot2D(
        c,
        rect=(78.0, 250.0, 430.0, 168.0),
        xlim=(0.0, 5.0), ylim=(0.0, 5.5),
        xlabel="Galactocentric Radius  r / r₀",
        ylabel="Mass M(r) / M₀",
        title="Implied Enclosed Mass: M(r) = (v₀² / G) r ∝ r",
        xticks=[0, 1, 2, 3, 4, 5],
        yticks=[0, 1, 2, 3, 4, 5],
    )
    M_obs = np.where(r <= 1.0, r ** 3, r)
    M_bar = np.where(r <= 1.0, r ** 3, 1.0)
    p2.vline(1.0, color="muted", dash="4,4", width=1.4)
    p2.curve(r, M_obs, color="teal", width=2.6)
    p2.curve(r, M_bar, color="crimson", width=2.0, dash="6,4")
    c.label(*p2.pt(3.0, 4.1), "Total M(r) ∝ r (Dark Halo)", color="teal", size=9.8, bold=True, anchor="middle")
    c.label(*p2.pt(3.3, 1.45), "Visible disk only (M = const)", color="crimson", size=9.4, bold=True, anchor="middle")

    info_card(
        c, 530.0, 44.0, 362.0, "Flat Rotation Implications",
        [
            ("Centripetal equilibrium:", "G M(r) / r^2 = v(r)^2 / r"),
            ("Flat regime (r > r₀, v = v₀):", "M(r) = (v_0^2 / G)\\, r \\propto r"),
            ("Implied 3D halo density:", "\\rho(r) = (4\\pi r^2)^{-1} dM/dr \\propto r^{-2}"),
            ("Eliminate distractors:", "M(r)\\text{ is NOT constant; }\\rho\\text{ falls as }r^{-2}"),
            ("Correct conclusion:", "M(r)\\text{ grows linearly with }r\\text{ — (d)}"),
        ],
        row_h=64.0,
        eq_size=11.3,
    )
    return c


def fr2026_q8_sol() -> GGBCanvas:
    """Black hole Hawking evaporation curve M(t) = M_0 (1 - t/t_evap)^{1/3}: decreasing & concave down."""
    c = GGBCanvas(width=920, height=465, theme="ggb_match", title="USAAAO 2026 Q8 Solution — Black Hole Evaporation Curve M(t) (Concave Down)")
    p = Plot2D(
        c,
        rect=(78.0, 48.0, 434.0, 344.0),
        xlim=(0.0, 1.08), ylim=(0.0, 1.10),
        xlabel="Normalized Time  t / t_{evap}",
        ylabel="Black Hole Mass  M(t) / M₀",
        title="Runaway Hawking Evaporation: M(t) = M₀ (1 − t/t_{evap})^{1/3}",
        xticks=[0.0, 0.25, 0.5, 0.75, 1.0],
        yticks=[0.0, 0.25, 0.5, 0.75, 1.0],
    )
    t = np.linspace(0.0, 1.0, 400)
    M_bh = np.maximum(0.0, 1.0 - t) ** (1.0 / 3.0)
    M_lin = 1.0 - t
    M_up = (1.0 - t) ** 2

    p.curve(t, M_bh, color="crimson", width=2.8)
    p.curve(t, M_lin, color="muted", width=1.6, dash="6,4")
    p.curve(t, M_up, color="blue", width=1.6, dash="3,3")

    # Show accelerating steepening slope via two markers
    p.marker(0.25, 0.75 ** (1.0 / 3.0), color="crimson", r=4.6)
    p.marker(0.85, 0.15 ** (1.0 / 3.0), label="Accelerating plunge (d²M/dt² < 0)", color="crimson", r=5.0, offset=(-102, 18), label_size=9.5)
    p.marker(1.0, 0.0, label="t_{evap}", color="black", r=4.6, offset=(-18, -16), label_size=9.8)

    c.label(*p.pt(0.45, 0.94), "Exact: Decreasing & Concave Down", color="crimson", size=9.8, bold=True, anchor="middle")
    c.label(*p.pt(0.56, 0.52), "Linear (d)", color="muted", size=9.4, anchor="start")
    c.label(*p.pt(0.32, 0.24), "Concave up (e)", color="blue", size=9.4, anchor="middle")

    info_card(
        c, 534.0, 42.0, 360.0, "Evaporation Derivatives",
        [
            ("Hawking power (from Q7):", "P = k M^{-2} \\quad (k > 0)"),
            ("Mass-energy loss (E = Mc²):", "dM/dt = -P/c^2 = -(k/c^2) M^{-2} < 0"),
            ("Second time derivative:", "d^2M/dt^2 = +(2k/c^2 M^3)(dM/dt) < 0"),
            ("Exact closed form:", "M(t) = M_0 (1 - t/t_{evap})^{1/3}"),
            ("Graph shape:", "\\text{Decreasing & concave down — (c)}"),
        ],
        row_h=64.0,
        eq_size=11.2,
    )
    return c


def fr2026_q12_sol() -> GGBCanvas:
    """Central Jupiter transit across Sun: disk contacts + exact bolometric magnitude curve matching choice (a)."""
    c = GGBCanvas(width=920, height=476, theme="ggb_match", title="USAAAO 2026 Q12 Solution — Jupiter Central Transit Depth (0.0115 mag) & Duration (±16.3 h)")
    # Top panel: True-scale solar disk & Jupiter contact positions t1, t2, t3, t4 (R_J/R_sun = 0.1028)
    draw_box(c, 34.0, 24.0, 474.0, 154.0)
    c.label(271.0, 46.0, "Central Transit Contacts (R_{J} / R_☉ = 0.1028,  v_{J} = 13.06 km/s)", color="black", size=11.0, bold=True, anchor="middle")
    sx, sy = 271.0, 108.0
    rS = 54.0
    rJ = rS * 0.1028 * 1.4  # slightly boosted (7.8 px) for crisp visibility of contacts
    c.circle(sx, sy, rS, stroke="amber", fill="gold_fill", fill_opacity=0.42, width=2.2)
    c.dashed((sx - rS - 44, sy), (sx + rS + 44, sy), color="muted", width=1.2)
    for xj, lbl, dy in [
        (sx - rS - rJ, "t₁", -16),
        (sx - rS + rJ, "t₂", 22),
        (sx + rS - rJ, "t₃", 22),
        (sx + rS + rJ, "t₄", -16),
    ]:
        c.circle(xj, sy, rJ, stroke="crimson", fill="crimson", fill_opacity=0.25, width=1.6)
        c.label(xj, sy + dy, lbl, color="crimson", size=9.8, bold=True, anchor="middle")
    c.label(sx, sy - 20, "Sun (R_☉)", color="amber", size=10.2, bold=True, anchor="middle")

    # Bottom plot: Exact bolometric magnitude increase (note inverted y-axis or magnitude increase matching exam!)
    # Match exam convention: apparent bolometric magnitude increases by +0.0115 mag (plotted downward = fainter!)
    p = Plot2D(
        c,
        rect=(78.0, 206.0, 430.0, 208.0),
        xlim=(-24.0, 24.0), ylim=(0.0145, -0.0020),
        xlabel="Time from Mid-Transit (hours)",
        ylabel="Δm (mag)  [Fainter ↓]",
        title="Matching Choice (a): Δm = +0.0115 mag,  t_{14} = ±16.3 h",
        xticks=[-24, -16, -8, 0, 8, 16, 24],
        yticks=[0.0, 0.004, 0.008, 0.012],
    )
    t_h = np.linspace(-24.0, 24.0, 500)
    t14_h = 16.31
    t23_h = 13.27
    dm_max = 0.01152
    dm = np.zeros_like(t_h)
    for idx, tv in enumerate(np.abs(t_h)):
        if tv <= t23_h:
            dm[idx] = dm_max
        elif tv < t14_h:
            dm[idx] = dm_max * (t14_h - tv) / (t14_h - t23_h)
    p.curve(t_h, dm, color="blue", width=2.6)
    p.hline(dm_max, color="crimson", dash="4,4", width=1.4)
    p.vline(-t14_h, color="teal", dash="3,3", width=1.2)
    p.vline(t14_h, color="teal", dash="3,3", width=1.2)
    p.marker(-t14_h, 0.0, color="crimson", r=4.0)
    p.marker(t14_h, 0.0, color="crimson", r=4.0)
    p.marker(0.0, dm_max, label="Flat bottom: +0.0115 mag (±13.3 h)", color="crimson", r=4.6, offset=(0, -16), label_size=9.4)
    c.label(*p.pt(-18.5, 0.006), "±16.3 h\n(not ±23 h)", color="teal", size=9.0, bold=True, anchor="middle")

    info_card(
        c, 526.0, 38.0, 366.0, "Jupiter Central Transit",
        [
            ("Blocked disk area ratio:", "\\Delta F/F = (R_J/R_\\odot)^2 = 0.01056"),
            ("Pogson magnitude depth:", "\\Delta m = -2.5\\log_{10}(1 - 0.01056) = 0.0115"),
            ("Jupiter orbital speed:", "v_J = 29.78 / \\sqrt{5.20} = 13.06\\text{ km/s}"),
            ("Full duration (t₁ → t₄):", "t_{14} = 2(R_\\odot + R_J)/v_J = 32.6\\text{ h } (\\pm 16.3\\text{ h})"),
            ("Flat bottom (t₂ → t₃):", "t_{23} = 26.5\\text{ h } (\\pm 13.3\\text{ h}) ⇒ \\text{Panel (a)}"),
        ],
        row_h=64.0,
        eq_size=11.1,
    )
    return c


def fr2026_q13_desc() -> GGBCanvas:
    """3D celestial sphere showing Celestial Equator, Ecliptic, and Algol (neutral setup)."""
    c = GGBCanvas(width=900, height=455, theme="ggb_match", title="USAAAO 2026 Q13 — Algol & Annual Solar Ecliptic Path Setup")
    sp = Sphere3D(c, cx=262.0, cy=230.0, radius=164.0, az_deg=-32.0, el_deg=20.0)
    sp.draw_outline(fill="card_fill", fill_opacity=0.22)

    eps = math.radians(23.439)
    vNCP = np.array([0.0, 0.0, 1.0])
    # Vernal equinox along +x (RA=0), +y = RA 6h -> NEP tilted toward -y (RA = 18h, dec = 90-eps)
    vNEP = np.array([0.0, -math.sin(eps), math.cos(eps)])
    vAlg = geo_vec(40.95, 47.0)  # RA = 3h 08m = 47.0°, dec = +40.95°

    sp.draw_great_circle(vNCP, color="black", front_width=1.8)
    sp.draw_great_circle(vNEP, color="amber", front_width=2.4)

    sp.point_3d(vNCP, label="NCP", color="black", offset=(0, -16))
    sp.point_3d(np.array([1.0, 0.0, 0.0]), label="♈ (0ʰ)", color="black", offset=(-30, 24))
    sp.point_3d(vAlg, label="Algol (3ʰ08ᵐ, +40°57')", color="crimson", offset=(-64, -18))
    sp.point_3d(geo_vec(23.44, 90.0), label="Ecliptic (Sun path)", color="amber", offset=(20, 20))
    c.label(262.0, 428.0, "Find the smallest angular distance from Algol to the Ecliptic", color="black", size=10.6, bold=True, anchor="middle")

    info_card(
        c, 518.0, 56.0, 354.0, "Algol–Sun Minimum Angle",
        [
            ("Algol Right Ascension:", "\\alpha = 3^h 08^m = 47.0^\\circ"),
            ("Algol Declination:", "\\delta = +40^\\circ 57' = +40.95^\\circ"),
            ("Ecliptic obliquity:", "\\varepsilon = 23^\\circ 26' = 23.439^\\circ"),
            ("Find:", "\\text{Minimum separation } \\theta_{min}\\text{ over year}"),
        ],
        row_h=64.0,
        eq_size=11.4,
    )
    return c


def fr2026_q13_sol() -> GGBCanvas:
    """Exact 3D spherical triangle (NCP, NEP, Algol) & perpendicular ecliptic latitude β = 22°26'."""
    c = GGBCanvas(width=920, height=465, theme="ggb_match", title="USAAAO 2026 Q13 Solution — Spherical Triangle (NCP–NEP–Algol) & Ecliptic Latitude β")
    sp = Sphere3D(c, cx=262.0, cy=232.0, radius=164.0, az_deg=-34.0, el_deg=22.0)
    sp.draw_outline(fill="card_fill", fill_opacity=0.22)

    eps = math.radians(23.439)
    vNCP = np.array([0.0, 0.0, 1.0])
    vNEP = np.array([0.0, -math.sin(eps), math.cos(eps)])
    vAlg = geo_vec(40.95, 47.0)
    # Closest point on ecliptic to Algol (projection of vAlg onto ecliptic plane perp to vNEP!)
    vSunMin = vAlg - np.dot(vAlg, vNEP) * vNEP
    vSunMin = vSunMin / np.linalg.norm(vSunMin)

    sp.draw_great_circle(vNCP, color="muted", front_width=1.5)
    sp.draw_great_circle(vNEP, color="amber", front_width=2.2)

    # Spherical triangle NCP - NEP - Algol + perpendicular arc Algol -> SunMin (exact ecliptic latitude beta!)
    sp.draw_geodesic_arc(vNCP, vNEP, color="blue", front_width=2.6)
    sp.draw_geodesic_arc(vNCP, vAlg, color="teal", front_width=2.4)
    sp.draw_geodesic_arc(vNEP, vAlg, color="purple", front_width=2.4)
    sp.draw_geodesic_arc(vAlg, vSunMin, color="crimson", front_width=3.2)

    sp.point_3d(vNCP, label="NCP", color="black", offset=(18, -14))
    sp.point_3d(vNEP, label="NEP", color="blue", offset=(-24, -12))
    sp.point_3d(vAlg, label="Algol", color="crimson", offset=(36, -12))
    sp.point_3d(vSunMin, label="Closest Sun", color="amber", offset=(36, 18))

    m_pn = sp.project((vNCP + vNEP) / np.linalg.norm(vNCP + vNEP))[:2]
    m_pa = sp.project((vNCP + vAlg) / np.linalg.norm(vNCP + vAlg))[:2]
    m_as = sp.project((vAlg + vSunMin) / np.linalg.norm(vAlg + vSunMin))[:2]
    c.label(m_pn[0] - 20, m_pn[1] - 18, "ε = 23.4°", color="blue", size=9.8, bold=True, anchor="end")
    c.label(m_pa[0] + 18, m_pa[1] - 8, "90°−δ", color="teal", size=9.8, bold=True, anchor="start")
    c.label(m_as[0] + 14, m_as[1] + 4, "β = 22°26'", color="crimson", size=10.6, bold=True, anchor="start")
    c.label(262.0, 434.0, "Perpendicular to Ecliptic: minimum Sun–Algol angle = |β| = 22° 26'", color="black", size=10.6, bold=True, anchor="middle")

    info_card(
        c, 514.0, 38.0, 380.0, "Equatorial → Ecliptic",
        [
            ("Shortest path to ecliptic:", "\\theta_{min} = |\\beta|\\text{ (ecliptic latitude)}"),
            ("Spherical triangle angle:", "\\angle(NEP\\text{-}NCP\\text{-}Algol) = 90^\\circ + \\alpha"),
            ("Law of cosines for β:", "\\sin\\beta = \\sin\\delta\\cos\\varepsilon - \\cos\\delta\\sin\\varepsilon\\sin\\alpha"),
            ("Substitute α=47°, δ=40.95°:", "\\sin\\beta = 0.6013 - 0.2197 = 0.3816"),
            ("Exact result:", "\\beta = 22.43^\\circ = 22^\\circ 26'\\text{ — Answer (c)}"),
        ],
        row_h=64.0,
        eq_size=11.0,
    )
    return c


def fr2026_q14_sol() -> GGBCanvas:
    """Expanding hot gas cloud (R -> 2R): Optically thin (P constant) vs Optically thick (4x power)."""
    c = GGBCanvas(width=920, height=465, theme="ggb_match", title="USAAAO 2026 Q14 Solution — Optically Thin vs. Optically Thick Cloud Expansion")
    # Top panel: Optically Thin (tau << 1) -> All N particles radiate freely; expanding R -> 2R leaves P unchanged!
    draw_box(c, 32.0, 26.0, 502.0, 196.0)
    c.label(283.0, 48.0, "Case 1: Optically Thin (τ ≪ 1) — Volumetric Emission (P = N ⟨ε⟩ = const)", color="blue", size=11.2, bold=True, anchor="middle")

    # Radius R cloud (left) -> Radius 2R cloud (right), SAME 8 emitting particles!
    cx1, cy1, r1 = 136.0, 134.0, 34.0
    cx2, cy2, r2 = 382.0, 134.0, 62.0
    c.circle(cx1, cy1, r1, stroke="blue", fill="blue", fill_opacity=0.10, width=1.8, dash="5,3")
    c.circle(cx2, cy2, r2, stroke="blue", fill="blue", fill_opacity=0.06, width=1.8, dash="5,3")
    pts_rel = [(-0.5, -0.35), (0.45, -0.4), (0.0, 0.05), (-0.4, 0.45), (0.5, 0.35), (-0.1, -0.6)]
    for rx, ry in pts_rel:
        c.point(cx1 + r1 * rx, cy1 + r1 * ry, color="crimson", r=3.0, avoid_collisions=False)
        c.point(cx2 + r2 * rx, cy2 + r2 * ry, color="crimson", r=3.0, avoid_collisions=False)
    # Escaping photon arrows from interior
    c.vector((cx1 + 14, cy1 - 12), (cx1 + 48, cy1 - 36), color="amber", width=1.8)
    c.vector((cx2 + 24, cy2 - 18), (cx2 + 78, cy2 - 42), color="amber", width=1.8)
    c.vector((cx1 + 52, cy1), (cx2 - 78, cy1), color="teal", width=2.2)
    c.label((cx1 + cx2) / 2 - 12, cy1 - 12, "R → 2R", color="teal", size=10.2, bold=True, anchor="middle")
    c.label(cx1, cy1 + r1 + 18, "Radius R (N atoms)", color="blue", size=9.6, bold=True, anchor="middle")
    c.label(cx2, cy2 + r2 + 16, "Radius 2R (Same N → Same P)", color="blue", size=9.6, bold=True, anchor="middle")

    # Bottom panel: Optically Thick (tau >> 1) -> Interior trapped; blackbody photosphere area grows 4x!
    draw_box(c, 32.0, 240.0, 502.0, 198.0)
    c.label(283.0, 262.0, "Case 2: Optically Thick (τ ≫ 1) — Surface Blackbody (P = 4π R² σ T⁴ ⇒ 4×)", color="crimson", size=11.2, bold=True, anchor="middle")
    cy3 = 350.0
    c.circle(cx1, cy3, r1, stroke="crimson", fill="crimson", fill_opacity=0.28, width=2.4)
    c.circle(cx2, cy3, r2, stroke="crimson", fill="crimson", fill_opacity=0.28, width=2.4)
    # Radial surface emission arrows (4 around small, 8 around large -> 4x surface area!)
    for deg in (0, 90, 180, 270):
        a = math.radians(deg)
        c.vector((cx1 + r1 * math.cos(a), cy3 + r1 * math.sin(a)), (cx1 + (r1 + 18) * math.cos(a), cy3 + (r1 + 18) * math.sin(a)), color="amber", width=1.8)
    for deg in range(0, 360, 45):
        a = math.radians(deg)
        c.vector((cx2 + r2 * math.cos(a), cy3 + r2 * math.sin(a)), (cx2 + (r2 + 16) * math.cos(a), cy3 + (r2 + 16) * math.sin(a)), color="amber", width=1.8)
    c.vector((cx1 + 58, cy3), (cx2 - 84, cy3), color="teal", width=2.2)
    c.label((cx1 + cx2) / 2 - 12, cy3 - 12, "Area × 4", color="teal", size=10.2, bold=True, anchor="middle")
    c.label(cx1, cy3 + r1 + 30, "Area 4π R²", color="crimson", size=9.6, bold=True, anchor="middle")
    c.label(cx2, cy3 + r2 + 24, "Area 16π R² (P → 4P)", color="crimson", size=9.6, bold=True, anchor="middle")

    info_card(
        c, 554.0, 46.0, 338.0, "Optical Depth Regimes",
        [
            ("Optically thin (τ ≪ 1):", "\\text{All interior photons escape freely}"),
            ("Thin total power:", "P_{thin} = N\\langle\\varepsilon\\rangle = \\text{const}"),
            ("Optically thick (τ ≫ 1):", "\\text{Interior trapped; surface blackbody}"),
            ("Thick total power:", "P_{thick} = 4\\pi R^2 \\sigma T^4 \\propto R^2"),
            ("Expansion R → 2R:", "\\text{Const, Increases (4×) — (b)}"),
        ],
        row_h=64.0,
        eq_size=11.2,
    )
    return c


def fr2026_q17_sol() -> GGBCanvas:
    """BH dynamical friction heating star cluster + Virial negative heat capacity (E rises -> r rises, K drops)."""
    c = GGBCanvas(width=920, height=465, theme="ggb_match", title="USAAAO 2026 Q17 Solution — Virial Theorem & Negative Heat Capacity")
    # Top panel: Before vs After BH passage (cluster expands, stars move slower!)
    draw_box(c, 34.0, 26.0, 488.0, 186.0)
    c.label(278.0, 48.0, "Gravitational Heating (ΔE > 0): Cluster Expands & Cools Dynamically", color="black", size=11.2, bold=True, anchor="middle")

    # Compact before cluster (left)
    c1x, c1y = 132.0, 126.0
    c.circle(c1x, c1y, 44.0, stroke="blue", fill="blue", fill_opacity=0.10, width=1.8, dash="5,3")
    for dx, dy in [(-18, -14), (16, -12), (-12, 16), (20, 14), (0, 0), (4, -26)]:
        c.point(c1x + dx, c1y + dy, color="blue", r=3.2, avoid_collisions=False)
    # Fast BH trajectory through center
    c.vector((c1x - 56, c1y + 30), (c1x + 56, c1y - 30), color="crimson", width=2.2)
    c.point(c1x + 48, c1y - 26, label="Fast BH", color="crimson", r=4.6, offset=(0, -14), avoid_collisions=False, label_size=9.4)
    c.label(c1x, c1y + 62, "Before: Smaller ⟨r⟩, Faster v", color="blue", size=9.6, bold=True, anchor="middle")

    # Transition arrow
    c.vector((c1x + 62, c1y), (288.0, c1y), color="teal", width=2.4)
    c.label(241.0, c1y - 14, "+ΔE > 0", color="teal", size=10.2, bold=True, anchor="middle")
    c.label(241.0, c1y + 18, "Relaxation", color="muted", size=9.2, anchor="middle")

    # Expanded after cluster (right)
    c2x, c2y = 382.0, 126.0
    c.circle(c2x, c2y, 62.0, stroke="teal", fill="teal", fill_opacity=0.10, width=2.0)
    for dx, dy in [(-30, -24), (28, -22), (-22, 26), (32, 22), (0, 0), (8, -40)]:
        c.point(c2x + dx, c2y + dy, color="teal", r=3.2, avoid_collisions=False)
    c.label(c2x, c2y + 74, "After: Larger ⟨r⟩ (II), Slower v (III)", color="teal", size=9.6, bold=True, anchor="middle")

    # Bottom panel: Virial energy bars comparing Before (E1 = -K1, U1 = -2K1) vs After (E2 = E1 + ΔE, K2 < K1, |U2| < |U1|)
    draw_box(c, 34.0, 228.0, 488.0, 208.0)
    c.label(278.0, 250.0, "Virial Energy Balance (2⟨K⟩ + ⟨U⟩ = 0  ⇒  E = −⟨K⟩ = ½⟨U⟩)", color="black", size=11.0, bold=True, anchor="middle")
    y0 = 324.0
    c.segment((58.0, y0), (498.0, y0), color="black", width=1.6)
    c.label(54.0, y0 + 4, "E = 0", color="black", size=9.4, bold=True, anchor="end")

    # Before bars (x=108..236): K1=+46, E1=-46, U1=-92
    draw_box(c, 92.0, y0 - 46.0, 38.0, 46.0, stroke="blue", fill="blue", fill_opacity=0.25)
    c.label(111.0, y0 - 52.0, "+K₁", color="blue", size=9.6, bold=True, anchor="middle")
    draw_box(c, 138.0, y0, 38.0, 46.0, stroke="purple", fill="purple", fill_opacity=0.22)
    c.label(157.0, y0 + 60.0, "E₁", color="purple", size=9.6, bold=True, anchor="middle")
    draw_box(c, 184.0, y0, 38.0, 92.0, stroke="crimson", fill="crimson", fill_opacity=0.20)
    c.label(203.0, y0 + 104.0, "U₁ = −2K₁", color="crimson", size=9.4, bold=True, anchor="middle")

    # After bars (x=316..452): K2=+28 (SMALLER!), E2=-28 (LESS NEGATIVE!), U2=-56 (LESS NEGATIVE -> LARGER r!)
    draw_box(c, 316.0, y0 - 28.0, 38.0, 28.0, stroke="teal", fill="teal", fill_opacity=0.28)
    c.label(335.0, y0 - 34.0, "+K₂ < K₁", color="teal", size=9.6, bold=True, anchor="middle")
    draw_box(c, 362.0, y0, 38.0, 28.0, stroke="purple", fill="purple", fill_opacity=0.28)
    c.label(381.0, y0 + 42.0, "E₂ > E₁", color="purple", size=9.6, bold=True, anchor="middle")
    draw_box(c, 408.0, y0, 38.0, 56.0, stroke="crimson", fill="crimson", fill_opacity=0.26)
    c.label(427.0, y0 + 70.0, "U₂ (⟨r⟩ ↑)", color="crimson", size=9.4, bold=True, anchor="middle")

    c.vector((232.0, y0 - 20.0), (304.0, y0 - 20.0), color="amber", width=2.0)
    c.label(268.0, y0 - 30.0, "ΔK = −ΔE", color="amber", size=9.2, bold=True, anchor="middle")

    info_card(
        c, 540.0, 42.0, 352.0, "Virial Cluster Response",
        [
            ("Statement (I) — Star T_{eff}:", "\\text{Internal star physics unchanged (False)}"),
            ("Energy injected by BH:", "\\Delta E > 0\\text{ (}E < 0\\text{ becomes less negative)}"),
            ("Statement (II) — Separation:", "E = (1/2)\\langle U\\rangle \\propto -1/\\langle r\\rangle ⇒ \\langle r\\rangle ↑\\text{ (True)}"),
            ("Statement (III) — Speeds:", "\\langle K\\rangle = -E ⇒ \\Delta\\langle K\\rangle = -\\Delta E < 0\\text{ (True)}"),
            ("Negative heat capacity:", "\\text{II and III true — Answer (d)}"),
        ],
        row_h=64.0,
        eq_size=11.0,
    )
    return c


def fr2026_q19_sol() -> GGBCanvas:
    """Stellar density profile rho(r) = (1 - (r/R)^3) rho_c & shell-mass integrand 4 pi r^2 rho(r)."""
    c = GGBCanvas(width=920, height=465, theme="ggb_match", title="USAAAO 2026 Q19 Solution — Stellar Density & Shell Mass Integral")
    p = Plot2D(
        c,
        rect=(78.0, 48.0, 434.0, 344.0),
        xlim=(0.0, 1.05), ylim=(0.0, 1.15),
        xlabel="Dimensionless Radius  x = r / R",
        ylabel="Normalized Profile",
        title="Density ρ(x)/ρ_{c} = 1 − x³  &  Shell Weight  3 x²(1 − x³)",
        xticks=[0.0, 0.2, 0.4, 0.6, 0.8, 1.0],
        yticks=[0.0, 0.25, 0.5, 0.75, 1.0],
    )
    x = np.linspace(0.0, 1.0, 320)
    rho = 1.0 - x ** 3
    # Shell integrand dm/dx normalized by (4/3 pi R^3 rho_c): 3 x^2 (1 - x^3), area = 3*(1/3 - 1/6) = 0.5!
    # Peak at d/dx [x^2 - x^5] = 2x - 5x^4 = 0 -> x_pk = (2/5)^(1/3) = 0.7368, value = 3*(0.5429)*(0.6) = 0.9772!
    shell = 3.0 * (x ** 2) * rho
    x_pk = (2.0 / 5.0) ** (1.0 / 3.0)
    y_pk = 3.0 * (x_pk ** 2) * (1.0 - x_pk ** 3)

    p.fill_between(x, shell, 0.0, fill="teal", fill_opacity=0.18)
    p.curve(x, rho, color="blue", width=2.6)
    p.curve(x, shell, color="teal", width=2.6)
    p.marker(x_pk, y_pk, label="Peak shell mass (x = 0.74)", color="teal", r=4.8, offset=(-74, -14), label_size=9.5)

    c.label(*p.pt(0.28, 0.90), "ρ(r)/ρ_{c} = 1 − (r/R)³", color="blue", size=10.0, bold=True, anchor="start")
    c.label(*p.pt(0.54, 0.32), "Shaded integral:\nM = (1/2) M_{unif}\n= (2π/3) ρ_{c} R³", color="teal", size=9.8, bold=True, anchor="middle")

    info_card(
        c, 534.0, 42.0, 360.0, "Spherical Shell Integration",
        [
            ("Density profile:", "\\rho(r) = (1 - r^3/R^3)\\,\\rho_c"),
            ("Mass continuity integral:", "M = \\int_0^R 4\\pi r^2 \\rho(r)\\, dr"),
            ("Evaluate antiderivative:", "M = 4\\pi\\rho_c [r^3/3 - r^6/(6R^3)]_0^R"),
            ("Total enclosed mass:", "M = 4\\pi\\rho_c (R^3/6) = (2\\pi/3)\\,\\rho_c R^3"),
            ("Solve for central density:", "\\rho_c = 3M / (2\\pi R^3)\\text{ — Answer (c)}"),
        ],
        row_h=64.0,
        eq_size=11.3,
    )
    return c


def fr2026_q24_desc() -> GGBCanvas:
    """Collinear Honeyhive — Earth (Milky Way) — Gold Leaf galaxy alignment (neutral setup)."""
    c = GGBCanvas(width=900, height=430, theme="ggb_match", title="USAAAO 2026 Q24 — Collinear Galaxy Supernova Chain Setup")
    y_line = 220.0
    xH, xE, xG = 82.0, 266.0, 450.0

    # Line of sight connecting diametrically opposite galaxies
    c.dashed((xH, y_line), (xG, y_line), color="muted", width=1.6)

    # Honeyhive (left), Milky Way / Earth (center), Gold Leaf (right)
    c.ellipse(xH, y_line, 28.0, 14.0, angle_deg=-18.0, stroke="crimson", fill="crimson", fill_opacity=0.22, width=2.0)
    c.point(xH, y_line, label="Honeyhive\n(SN Ia #1)", color="crimson", r=4.4, offset=(0, 34), avoid_collisions=False, label_size=10.2)

    c.ellipse(xE, y_line, 26.0, 13.0, angle_deg=14.0, stroke="blue", fill="blue", fill_opacity=0.22, width=2.0)
    c.point(xE, y_line, label="Milky Way / Earth\n(SN #2 at arrival)", color="blue", r=4.4, offset=(0, 34), avoid_collisions=False, label_size=10.2)

    c.ellipse(xG, y_line, 28.0, 14.0, angle_deg=-12.0, stroke="teal", fill="teal", fill_opacity=0.22, width=2.0)
    c.point(xG, y_line, label="Gold Leaf\n(Aliens observe)", color="teal", r=4.4, offset=(0, 34), avoid_collisions=False, label_size=10.2)

    # Photon transit arrows
    c.vector((xH + 34, y_line - 22), (xE - 34, y_line - 22), color="crimson", width=2.4)
    c.label((xH + xE) / 2, y_line - 36, "z₁ = 0.5", color="crimson", size=11.0, bold=True, anchor="middle")

    c.vector((xE + 34, y_line - 22), (xG - 34, y_line - 22), color="blue", width=2.4)
    c.label((xE + xG) / 2, y_line - 36, "z₂ = 0.8 (MW SN)", color="blue", size=10.6, bold=True, anchor="middle")

    c.vector((xH + 34, y_line - 72), (xG - 34, y_line - 72), color="amber", width=2.2, dash="5,3")
    c.label(xE, y_line - 86, "Honeyhive SN observed at Gold Leaf: z_{total} = ?", color="amber", size=10.8, bold=True, anchor="middle")

    info_card(
        c, 536.0, 56.0, 336.0, "Chained Supernovae",
        [
            ("Geometry:", "\\text{Honeyhive & Gold Leaf diametrically opposite}"),
            ("Event 1 → 2 (Earth):", "z_{H\\to MW} = 0.5\\text{ (triggers MW SN)}"),
            ("Event 2 → 3 (Gold Leaf):", "z_{MW\\to GL} = 0.8"),
            ("Find:", "z_{H\\to GL}\\text{ measured at Gold Leaf}"),
        ],
        row_h=62.0,
        eq_size=11.4,
    )
    return c


def fr2026_q24_sol() -> GGBCanvas:
    """Expanding-universe scale factor chain a(t_1) -> 1.5 a(t_1) -> 2.7 a(t_1) along shared light cone."""
    c = GGBCanvas(width=920, height=465, theme="ggb_match", title="USAAAO 2026 Q24 Solution — Multiplicative Scale Factor Chain (1.5 × 1.8 = 2.7)")
    p = Plot2D(
        c,
        rect=(78.0, 48.0, 434.0, 344.0),
        xlim=(0.0, 3.3), ylim=(0.0, 3.15),
        xlabel="Comoving Distance along Shared Light Cone (arb. units)",
        ylabel="Cosmic Scale Factor  a(t) / a(t₁)",
        title="Multiplicative Wavelength Stretching: (1+z₁)(1+z₂) = 2.7",
        xticks=[0.4, 1.6, 2.8],
        yticks=[0.0, 1.0, 1.5, 2.0, 2.7, 3.0],
    )
    # Show monotonic expanding scale factor curve along shared null geodesic passing (0.4, 1.0), (1.6, 1.5), (2.8, 2.7)
    xs = np.linspace(0.4, 2.8, 200)
    # Smooth quadratic fit through (0.4, 1.0), (1.6, 1.5), (2.8, 2.7):
    # u = (x - 0.4)/1.2 -> passes (0,1), (1,1.5), (2,2.7) -> a(u) = 1 + 0.15 u + 0.35 u^2
    u = (xs - 0.4) / 1.2
    a_c = 1.0 + 0.15 * u + 0.35 * (u ** 2)

    p.curve(xs, a_c, color="amber", width=3.0)
    p.hline(1.0, color="crimson", dash="4,4", width=1.4)
    p.hline(1.5, color="blue", dash="4,4", width=1.4)
    p.hline(2.7, color="teal", dash="4,4", width=1.4)

    p.marker(0.4, 1.0, label="t₁: Honeyhive SN (a₁ = 1.0)", color="crimson", r=5.4, offset=(84, -14), label_size=9.5)
    p.marker(1.6, 1.5, label="t₂: Earth / MW SN (a₂ = 1.5)", color="blue", r=5.4, offset=(84, -14), label_size=9.5)
    p.marker(2.8, 2.7, label="t₃: Gold Leaf (a₃ = 2.7)", color="teal", r=5.4, offset=(-74, 18), label_size=9.5)

    # Vertical multiplicative factor arrows on left
    p1_1 = p.pt(0.18, 1.0)
    p1_2 = p.pt(0.18, 1.5)
    p1_3 = p.pt(0.18, 2.7)
    c.vector(p1_1, p1_2, color="crimson", width=2.2)
    c.label(p1_1[0] + 10, (p1_1[1] + p1_2[1]) / 2 + 4, "×1.5", color="crimson", size=9.8, bold=True, anchor="start")
    c.vector(p1_2, p1_3, color="blue", width=2.2)
    c.label(p1_2[0] + 10, (p1_2[1] + p1_3[1]) / 2 + 4, "×1.8", color="blue", size=9.8, bold=True, anchor="start")

    c.label(*p.pt(1.65, 2.28), "Shared light cone:\nBoth SN photons arrive at t₃!", color="amber", size=9.6, bold=True, anchor="end")

    info_card(
        c, 534.0, 40.0, 360.0, "Chained Redshift Law",
        [
            ("Leg 1 (Honeyhive → Earth):", "a(t_2)/a(t_1) = 1 + 0.5 = 1.5"),
            ("Leg 2 (MW → Gold Leaf):", "a(t_3)/a(t_2) = 1 + 0.8 = 1.8"),
            ("Shared null geodesic:", "1 + z_{H\\to GL} = [a(t_3)/a(t_2)][a(t_2)/a(t_1)]"),
            ("Multiply (NOT add!):", "1 + z_{H\\to GL} = 1.8 \\times 1.5 = 2.7"),
            ("Subtract 1:", "z_{H\\to GL} = 2.7 - 1 = 1.7\\text{ — Answer (d)}"),
        ],
        row_h=64.0,
        eq_size=11.1,
    )
    return c


def fr2026_q25_sol() -> GGBCanvas:
    """Hydrogen energy-level transitions (Ly-α, H-α, 1s hyperfine 21 cm) & log-wavelength ordering."""
    c = GGBCanvas(width=920, height=465, theme="ggb_match", title="USAAAO 2026 Q25 Solution — Hydrogen Transitions & Log-Wavelength Ladder")
    # Top panel: Bohr energy levels n=1, 2, 3 + zoomed 1s hyperfine doublet
    draw_box(c, 34.0, 26.0, 488.0, 226.0)
    c.label(278.0, 48.0, "Hydrogen Atomic Energy Levels & Transitions", color="black", size=11.4, bold=True, anchor="middle")

    xL, xR = 72.0, 316.0
    y3, y2, y1 = 82.0, 126.0, 218.0
    c.segment((xL, y3), (xR, y3), color="black", width=2.0)
    c.segment((xL, y2), (xR, y2), color="black", width=2.0)
    c.segment((xL, y1), (xR, y1), color="black", width=2.4)
    c.label(xL - 8, y3 + 4, "n = 3", color="black", size=9.8, bold=True, anchor="end")
    c.label(xL - 8, y2 + 4, "n = 2", color="black", size=9.8, bold=True, anchor="end")
    c.label(xL - 8, y1 + 4, "n = 1", color="black", size=9.8, bold=True, anchor="end")
    c.label(xR + 6, y3 + 4, "−1.51 eV", color="muted", size=9.2, anchor="start")
    c.label(xR + 6, y2 + 4, "−3.40 eV", color="muted", size=9.2, anchor="start")
    c.label(xR + 6, y1 + 4, "−13.6 eV", color="muted", size=9.2, anchor="start")

    # Lyman-alpha (n=2 -> 1, UV 121.6 nm, 10.2 eV)
    c.vector((142.0, y2), (142.0, y1), color="purple", width=2.8)
    c.label(134.0, (y2 + y1) / 2, "Ly-α\n10.2 eV\n121.6 nm", color="purple", size=9.4, bold=True, anchor="end")

    # Balmer-alpha (n=3 -> 2, Optical Red 656.3 nm, 1.89 eV)
    c.vector((198.0, y3), (198.0, y2), color="crimson", width=2.6)
    c.label(208.0, (y3 + y2) / 2 + 4, "H-α (1.89 eV, 656 nm)", color="crimson", size=9.4, bold=True, anchor="start")

    # Magnified 1s hyperfine spin-flip inset on right
    draw_box(c, 378.0, 140.0, 132.0, 96.0, stroke="teal", fill="card_fill", width=1.4)
    c.label(444.0, 158.0, "1s Hyperfine (×10⁶)", color="teal", size=9.0, bold=True, anchor="middle")
    c.segment((396.0, 178.0), (492.0, 178.0), color="teal", width=1.8)
    c.segment((396.0, 214.0), (492.0, 214.0), color="teal", width=1.8)
    c.vector((444.0, 178.0), (444.0, 214.0), color="teal", width=2.2)
    c.label(444.0, 229.0, "H-I: 5.87 μeV (21 cm)", color="teal", size=8.8, bold=True, anchor="middle")

    # Bottom panel: Logarithmic wavelength axis spanning 7 orders of magnitude!
    p = Plot2D(
        c,
        rect=(78.0, 274.0, 444.0, 128.0),
        xlim=(-7.5, 0.0), ylim=(0.0, 1.0),
        xlabel="log₁₀(Wavelength λ / m)   [Shortest ← → Longest]",
        ylabel="",
        title="Wavelength Ordering: λ = hc / ΔE (6+ Orders of Magnitude)",
        xticks=[-7, -6, -5, -4, -3, -2, -1, 0],
        yticks=[],
    )
    p.hline(0.45, color="muted", dash="none", width=2.0)
    for lv, nm, col, dy in [
        (math.log10(121.6e-9), "Ly-α (122 nm)", "purple", -20),
        (math.log10(656.3e-9), "H-α (656 nm)", "crimson", 24),
        (math.log10(0.211), "H-I (21.1 cm)", "teal", -20),
    ]:
        p.marker(lv, 0.45, label=nm, color=col, r=5.6, offset=(0, dy), label_size=9.6)

    info_card(
        c, 540.0, 42.0, 352.0, "Transition Ordering",
        [
            ("Photon wavelength law:", "\\lambda = h c / \\Delta E\\text{ (larger }\\Delta E ⇒ \\text{shorter }\\lambda\\text{)}"),
            ("1. Lyman-α (n = 2 → 1):", "\\Delta E = 10.2\\text{ eV} ⇒ \\lambda = 121.6\\text{ nm (UV)}"),
            ("2. Balmer-α (n = 3 → 2):", "\\Delta E = 1.89\\text{ eV} ⇒ \\lambda = 656.3\\text{ nm (Red)}"),
            ("3. H-I spin-flip (1s):", "\\Delta E = 5.87\\times 10^{-6}\\text{ eV} ⇒ 21.1\\text{ cm (Radio)}"),
            ("Shortest → Longest:", "\\text{Lyman-}\\alpha,\\; \\text{Balmer-}\\alpha,\\; \\text{H-I — (d)}"),
        ],
        row_h=64.0,
        eq_size=11.0,
    )
    return c


def fr2026_q26_sol() -> GGBCanvas:
    """Eclipsing binary light curve (Δm1=0.200, Δm2=0.100) + equal blocked disk area -> T_X/T_Y = 1.176."""
    c = GGBCanvas(width=920, height=476, theme="ggb_match", title="USAAAO 2026 Q26 Solution — Eclipsing Binary Eclipse Depths & Temperature Ratio")
    # Top schematic: both eclipses block IDENTICAL disk area π R_Y²!
    draw_box(c, 34.0, 24.0, 474.0, 134.0)
    c.label(271.0, 46.0, "Both Total Eclipses Block Identical Area A_{ecl} = π R_{Y}²", color="black", size=11.2, bold=True, anchor="middle")
    # Primary (Y transits hotter X -> loses π R_Y² σ T_X^4)
    c.circle(154.0, 102.0, 34.0, stroke="blue", fill="blue", fill_opacity=0.16, width=2.0)
    c.circle(154.0, 102.0, 15.0, stroke="crimson", fill="crimson", fill_opacity=0.35, width=1.8)
    c.label(154.0, 148.0, "Primary: Y blocks X (ΔF₁ = 16.82%)", color="blue", size=9.4, bold=True, anchor="middle")
    # Secondary (X occults Y -> loses π R_Y² σ T_Y^4)
    c.circle(384.0, 102.0, 34.0, stroke="blue", fill="blue", fill_opacity=0.26, width=2.0)
    c.circle(384.0, 102.0, 15.0, stroke="crimson", fill="none", width=1.6, dash="4,3")
    c.label(384.0, 148.0, "Secondary: X hides Y (ΔF₂ = 8.80%)", color="crimson", size=9.4, bold=True, anchor="middle")

    # Bottom plot: Exact normalized flux light curve
    p = Plot2D(
        c,
        rect=(78.0, 186.0, 430.0, 224.0),
        xlim=(0.0, 1.0), ylim=(0.78, 1.04),
        xlabel="Orbital Phase φ",
        ylabel="Relative Flux  F / F_{tot}",
        title="Exact Flux Drops: ΔF₁ / ΔF₂ = 0.1682 / 0.0880 = 1.912",
        xticks=[0.0, 0.25, 0.5, 0.75, 1.0],
        yticks=[0.80, 0.85, 0.90, 0.95, 1.00],
    )
    ph = np.linspace(0.0, 1.0, 500)
    df1 = 1.0 - 10.0 ** (-0.200 / 2.5)  # 0.16824
    df2 = 1.0 - 10.0 ** (-0.100 / 2.5)  # 0.08799
    flux = np.ones_like(ph)
    for center, depth in [(0.25, df1), (0.75, df2)]:
        d = np.abs(ph - center)
        flux = np.where(d <= 0.04, 1.0 - depth, np.where(d < 0.08, 1.0 - depth * (0.08 - d) / 0.04, flux))

    p.curve(ph, flux, color="blue", width=2.6)
    p.hline(1.0 - df1, color="crimson", dash="4,4", width=1.3)
    p.hline(1.0 - df2, color="teal", dash="4,4", width=1.3)
    p.marker(0.25, 1.0 - df1, label="Primary: Δm₁ = 0.200 (F = 0.832)", color="crimson", r=4.8, offset=(96, -14), label_size=9.2)
    p.marker(0.75, 1.0 - df2, label="Secondary: Δm₂ = 0.100 (F = 0.912)", color="teal", r=4.8, offset=(-74, 18), label_size=9.2)

    info_card(
        c, 526.0, 40.0, 366.0, "Temperature Ratio T_{X}/T_{Y}",
        [
            ("Equal blocked area (π R_{Y}²):", "\\Delta F_1 / \\Delta F_2 = (T_X / T_Y)^4"),
            ("Primary flux drop (Δm = 0.2):", "\\Delta F_1 / F_{tot} = 1 - 10^{-0.08} = 0.1682"),
            ("Secondary drop (Δm = 0.1):", "\\Delta F_2 / F_{tot} = 1 - 10^{-0.04} = 0.0880"),
            ("Flux drop ratio:", "\\Delta F_1 / \\Delta F_2 = 1.9120"),
            ("Fourth root (T_{X} > T_{Y}):", "T_X / T_Y = (1.9120)^{1/4} = 1.176\\text{ — (c)}"),
        ],
        row_h=64.0,
        eq_size=11.2,
    )
    return c


def fr2026_q27_sol() -> GGBCanvas:
    """Kirkwood gaps resonant semi-major axis map & top-down orbital rings vs Jupiter (5.20 AU) highlighting 5:2 at 2.82 AU."""
    c = GGBCanvas(width=920, height=476, theme="ggb_match", title="USAAAO 2026 Q27 Solution — Kirkwood Gap Resonance Map (5:2 at 2.82 AU)")
    # Top panel: Top-down Solar System resonant asteroid rings inside Jupiter's 5.20 AU orbit
    draw_box(c, 34.0, 24.0, 474.0, 240.0)
    c.label(271.0, 46.0, "Mean-Motion Resonances with Jupiter (a_{J} = 5.20 AU)", color="black", size=11.2, bold=True, anchor="middle")
    cx, cy = 271.0, 156.0
    sc = 18.6  # 5.20 AU -> 96.7 px
    c.body(cx, cy, 8.0, kind="sun")

    # Jupiter orbit (5.20 AU)
    c.circle(cx, cy, 5.20 * sc, stroke="amber", width=2.2)
    c.point(cx + 5.20 * sc, cy, label="Jupiter (5.20 AU)", color="amber", r=5.4, offset=(-38, -22), avoid_collisions=False, label_size=9.6)

    # Key Kirkwood gap rings: 3:1 (2.50 AU), 5:2 (2.82 AU — highlighted crimson!), 2:1 (3.28 AU)
    c.circle(cx, cy, 2.50 * sc, stroke="muted", width=1.4, dash="4,3")
    c.circle(cx, cy, 2.82 * sc, stroke="crimson", width=2.8)
    c.circle(cx, cy, 3.28 * sc, stroke="blue", width=1.6, dash="5,4")
    c.label(cx - 5.20 * sc - 10, cy - 30, "5:2 Gap\n(2.82 AU)", color="crimson", size=9.8, bold=True, anchor="end")
    c.dashed((cx - 5.20 * sc - 6, cy - 26), (cx - 2.82 * sc * 0.94, cy - 2.82 * sc * 0.34), color="crimson", width=1.1)
    c.label(cx - 5.20 * sc - 10, cy + 42, "2:1 (3.28 AU)", color="blue", size=9.2, bold=True, anchor="end")
    c.label(cx + 5.20 * sc + 8, cy + 44, "3:1 (2.50 AU)", color="muted", size=9.2, bold=True, anchor="start")

    # Bottom panel: Semi-major axis ruler matching Q27_USAAAO_2026.jpeg x-axis (2.0 – 3.5 AU)
    p = Plot2D(
        c,
        rect=(78.0, 294.0, 430.0, 118.0),
        xlim=(2.0, 3.5), ylim=(0.0, 1.0),
        xlabel="Asteroid Semi-Major Axis  a (AU)   [Matches Q27 Histogram]",
        ylabel="",
        title="Kepler's 3rd Law: a_{ast} = 5.20 × (q / p)^{2/3}",
        xticks=[2.0, 2.25, 2.5, 2.75, 3.0, 3.25, 3.5],
        yticks=[],
    )
    for p_n, q_n, col, dy in [
        (4, 1, "muted", 0.30),
        (3, 1, "blue", 0.72),
        (5, 2, "crimson", 0.74),
        (9, 4, "teal", 0.30),
        (2, 1, "blue", 0.72),
    ]:
        a_r = 5.20 * ((q_n / p_n) ** (2.0 / 3.0))
        p.vline(a_r, color=col, dash="4,3" if col != "crimson" else "none", width=2.4 if col == "crimson" else 1.5)
        c.label(*p.pt(a_r + 0.024, dy), f"{p_n}:{q_n}", color=col, size=9.8 if col == "crimson" else 9.0, bold=True, anchor="start")
    c.label(*p.pt(2.82 - 0.024, 0.24), "2.82 ▲", color="crimson", size=9.2, bold=True, anchor="end")

    info_card(
        c, 526.0, 40.0, 366.0, "Kirkwood Gap Formula",
        [
            ("Resonance period ratio:", "T_{ast} / T_J = q / p"),
            ("Kepler's 3rd Law (a ∝ T^{2/3}):", "a_{ast} = a_J (q / p)^{2/3},\\; a_J = 5.20\\text{ AU}"),
            ("Test 3:1 resonance:", "5.20 \\times (1/3)^{2/3} = 2.50\\text{ AU}"),
            ("Test 5:2 resonance:", "5.20 \\times (2/5)^{2/3} = 2.82\\text{ AU (Arrow!)}"),
            ("Test 9:4 resonance:", "5.20 \\times (4/9)^{2/3} = 3.03\\text{ AU ⇒ Answer (d)}"),
        ],
        row_h=64.0,
        eq_size=11.1,
    )
    return c


def fr2026_q29_sol() -> GGBCanvas:
    """Collimated solar photon flux (π R_E²) vs isotropic CMB photon flux (4π R_E²) -> ratio 5.15 × 10⁴."""
    c = GGBCanvas(width=920, height=465, theme="ggb_match", title="USAAAO 2026 Q29 Solution — Collimated Solar vs. Isotropic CMB Photon Rate")
    # Top panel: Collimated sunlight hitting Earth cross-section π R_⊕²
    draw_box(c, 32.0, 26.0, 488.0, 194.0)
    c.label(276.0, 48.0, "1. Collimated Sunlight (T_☉ = 5778 K) → Cross-Section A_⊥ = π R_⊕²", color="amber", size=11.0, bold=True, anchor="middle")
    c.body(94.0, 128.0, 26.0, kind="sun", label="Sun (R_☉)", label_offset=(0, 42))
    ex, ey, rE = 398.0, 128.0, 32.0
    c.circle(ex, ey, rE, stroke="blue", fill="blue", fill_opacity=0.20, width=2.2)
    c.label(ex, ey + rE + 20, "Earth (A_⊥ = π R_⊕²)", color="blue", size=9.8, bold=True, anchor="middle")
    for dy in (-22, -11, 0, 11, 22):
        c.vector((132.0, ey + dy), (ex - rE - 4, ey + dy), color="amber", width=1.8)
    c.label(250.0, 88.0, "Dilution factor (R_☉ / d)² = 2.16×10⁻⁵", color="amber", size=9.8, bold=True, anchor="middle")
    c.label(210.0, 198.0, "Photon flux ∝ T_☉³ (R_☉ / d)² [Optical]", color="black", size=9.4, anchor="middle")

    # Bottom panel: Isotropic 4π CMB hitting ENTIRE Earth surface area 4π R_⊕²
    draw_box(c, 32.0, 238.0, 488.0, 198.0)
    c.label(276.0, 260.0, "2. Isotropic CMB (T_{c} = 2.725 K) → Full Surface Area 4π R_⊕²", color="purple", size=11.0, bold=True, anchor="middle")
    c.circle(276.0, 344.0, 38.0, stroke="blue", fill="blue", fill_opacity=0.20, width=2.2)
    c.label(276.0, 348.0, "Earth", color="blue", size=10.2, bold=True, anchor="middle")
    for deg in range(0, 360, 30):
        a = math.radians(deg)
        p_out = (276.0 + 74.0 * math.cos(a), 344.0 + 74.0 * math.sin(a))
        p_in = (276.0 + 42.0 * math.cos(a), 344.0 + 42.0 * math.sin(a))
        c.vector(p_out, p_in, color="purple", width=1.7)
    c.label(276.0, 424.0, "Arrives from all 4π sr (ratio A_⊥ / 4π R_⊕² = 1/4)", color="purple", size=9.8, bold=True, anchor="middle")

    info_card(
        c, 538.0, 40.0, 354.0, "Photon Arrival Rate Ratio",
        [
            ("Blackbody photon flux:", "\\Phi_\\gamma = \\sigma T^4 / E_{ph} \\propto T^3"),
            ("Solar arrival rate (π R_⊕²):", "\\dot{N}_\\odot \\propto (\\pi R_\\oplus^2)\\, T_\\odot^3 (R_\\odot / d)^2"),
            ("CMB arrival rate (4π R_⊕²):", "\\dot{N}_{CMB} \\propto (4\\pi R_\\oplus^2)\\, T_c^3"),
            ("Exact ratio:", "(1/4)(5778/2.725)^3 (6.957\\times 10^8 / 1.496\\times 10^{11})^2"),
            ("Numerical result:", "5.15\\times 10^4 \\approx 5\\times 10^4\\text{ — Answer (a)}"),
        ],
        row_h=64.0,
        eq_size=10.9,
    )
    return c


GENERATORS: list[tuple[str, object]] = [
    # 2024 First Round (21 SVGs: 6 desc + 15 sol)
    ("q1_usaaao_2024_desc.svg", fr2024_q1_desc),
    ("q1_usaaao_2024_sol.svg", fr2024_q1_sol),
    ("q3_usaaao_2024_sol.svg", fr2024_q3_sol),
    ("q7_usaaao_2024_sol.svg", fr2024_q7_sol),
    ("q9_usaaao_2024_sol.svg", fr2024_q9_sol),
    ("q10_usaaao_2024_desc.svg", fr2024_q10_desc),
    ("q10_usaaao_2024_sol.svg", fr2024_q10_sol),
    ("q11_12_usaaao_2024_desc.svg", fr2024_q11_12_desc),
    ("q11_12_usaaao_2024_sol.svg", fr2024_q11_12_sol),
    ("q13_usaaao_2024_sol.svg", fr2024_q13_sol),
    ("q14_usaaao_2024_sol.svg", fr2024_q14_sol),
    ("q15_usaaao_2024_sol.svg", fr2024_q15_sol),
    ("q17_usaaao_2024_sol.svg", fr2024_q17_sol),
    ("q18_19_usaaao_2024_desc.svg", fr2024_q18_19_desc),
    ("q18_19_usaaao_2024_sol.svg", fr2024_q18_19_sol),
    ("q23_usaaao_2024_sol.svg", fr2024_q23_sol),
    ("q26_usaaao_2024_sol.svg", fr2024_q26_sol),
    ("q28_usaaao_2024_desc.svg", fr2024_q28_desc),
    ("q28_usaaao_2024_sol.svg", fr2024_q28_sol),
    ("q29_30_usaaao_2024_desc.svg", fr2024_q29_30_desc),
    ("q29_30_usaaao_2024_sol.svg", fr2024_q29_30_sol),
    # 2025 First Round (15 SVGs: 4 desc + 11 sol)
    ("q2_3_usaaao_2025_sol.svg", fr2025_q2_3_sol),
    ("q6_usaaao_2025_desc.svg", fr2025_q6_desc),
    ("q6_usaaao_2025_sol.svg", fr2025_q6_sol),
    ("q7_usaaao_2025_sol.svg", fr2025_q7_sol),
    ("q8_usaaao_2025_sol.svg", fr2025_q8_sol),
    ("q14_16_usaaao_2025_sol.svg", fr2025_q14_16_sol),
    ("q17_usaaao_2025_sol.svg", fr2025_q17_sol),
    ("q18_usaaao_2025_desc.svg", fr2025_q18_desc),
    ("q18_usaaao_2025_sol.svg", fr2025_q18_sol),
    ("q20_usaaao_2025_sol.svg", fr2025_q20_sol),
    ("q21_usaaao_2025_desc.svg", fr2025_q21_desc),
    ("q21_usaaao_2025_sol.svg", fr2025_q21_sol),
    ("q22_usaaao_2025_desc.svg", fr2025_q22_desc),
    ("q22_usaaao_2025_sol.svg", fr2025_q22_sol),
    ("q25_usaaao_2025_sol.svg", fr2025_q25_sol),
    # 2026 First Round (14 SVGs: 2 desc + 12 sol)
    ("q3_usaaao_2026_sol.svg", fr2026_q3_sol),
    ("q8_usaaao_2026_sol.svg", fr2026_q8_sol),
    ("q12_usaaao_2026_sol.svg", fr2026_q12_sol),
    ("q13_usaaao_2026_desc.svg", fr2026_q13_desc),
    ("q13_usaaao_2026_sol.svg", fr2026_q13_sol),
    ("q14_usaaao_2026_sol.svg", fr2026_q14_sol),
    ("q17_usaaao_2026_sol.svg", fr2026_q17_sol),
    ("q19_usaaao_2026_sol.svg", fr2026_q19_sol),
    ("q24_usaaao_2026_desc.svg", fr2026_q24_desc),
    ("q24_usaaao_2026_sol.svg", fr2026_q24_sol),
    ("q25_usaaao_2026_sol.svg", fr2026_q25_sol),
    ("q26_usaaao_2026_sol.svg", fr2026_q26_sol),
    ("q27_usaaao_2026_sol.svg", fr2026_q27_sol),
    ("q29_usaaao_2026_sol.svg", fr2026_q29_sol),
]


def main() -> int:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    for fname, fn in GENERATORS:
        canvas = fn()
        out_p = OUT_DIR / fname
        canvas.save(out_p)
        print(f"Generated {out_p.relative_to(REPO_ROOT)} ({out_p.stat().st_size / 1024:.1f} KB)")
    print(f"Total Wave F4A SVGs generated: {len(GENERATORS)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
