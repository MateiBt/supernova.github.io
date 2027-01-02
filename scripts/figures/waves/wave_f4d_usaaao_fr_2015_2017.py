#!/usr/bin/env python3
"""
Wave F4D Deterministic SVG Generator — USAAAO 2015 Practice & First Round 2015–2017
(scripts/figures/waves/wave_f4d_usaaao_fr_2015_2017.py).

FINAL USAAAO figure wave, bringing the complete 2014–2026 USAAAO archive to 100%
figure completion (`Bucket B = 0, Bucket C = 0`).

Imports exclusively from scripts/figures/ggb_engine.py (`theme="ggb_match"`) so
every First Round & Practice figure maintains 1:1 GeoGebra visual parity with
Waves F1–F4C while preserving all 7 pre-existing official Bucket A exam diagrams
(`Q12_USAAAO_2015.jpeg` + 6 JPEGs in `assets/img/USAAAO_2017/`) untouched.

Outputs 60 deterministic SVGs (13 _desc.svg + 47 _sol.svg) across 47 figured
problems in js/data/usaaao_2015_practice.js, usaaao_2015.js, usaaao_2016.js,
and usaaao_2017.js into assets/img/figures/usaaao_fr/.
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


# ---------------------------------------------------------------------------
# Shared clean GeoGebra layout helpers (matching Waves F4A–F4C conventions)
# ---------------------------------------------------------------------------


def info_card(
    c: GGBCanvas,
    x: float,
    y: float,
    w: float,
    title: str,
    rows: list[tuple[str, str]],
    row_h: float = 50.0,
    eq_size: float = 11.4,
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
    c.label(x + 15.0, y + 28.0, title, color="black", size=13.0, bold=True, halo=False)
    yy = y + 54.0
    for lbl, eq in rows:
        c.label(
            x + 15.0,
            yy,
            lbl,
            color="muted",
            size=10.6,
            math=("\\" in lbl or "_" in lbl or "^" in lbl),
            halo=False,
        )
        c.label(x + 15.0, yy + 18.5, eq, color="black", size=eq_size, math=True, halo=False)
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
    line_h: float = 13.0,
    **kwargs,
) -> None:
    """Render stacked single-line labels cleanly (GGBCanvas.label renders single lines)."""
    for idx, text in enumerate(lines):
        c.label(x, y + idx * line_h, text, **kwargs)


def eq_to_enu(phi_deg: float, dec_deg: float, ha_deg: float) -> np.ndarray:
    """Convert (dec, hour angle West positive) at latitude phi to local ENU unit vector."""
    phi = math.radians(phi_deg)
    dec = math.radians(dec_deg)
    ha = math.radians(ha_deg)
    x_e = -math.cos(dec) * math.sin(ha)
    y_n = math.sin(dec) * math.cos(phi) - math.cos(dec) * math.sin(phi) * math.cos(ha)
    z_u = math.sin(dec) * math.sin(phi) + math.cos(dec) * math.cos(phi) * math.cos(ha)
    return np.array([x_e, y_n, z_u])


def planck_b_lambda(lam_nm: np.ndarray, T: float) -> np.ndarray:
    """Normalized Planck spectral radiance B_lambda(lam_nm, T) in SI-proportional units."""
    h = 6.62607015e-34
    c_light = 2.99792458e8
    k_b = 1.380649e-23
    lam = lam_nm * 1e-9
    expo = np.clip((h * c_light) / (lam * k_b * T), 1e-9, 700.0)
    return (2.0 * h * c_light**2 / (lam**5)) / np.expm1(expo)


# ===========================================================================
# 2015 PRACTICE ROUND (11 SVGs)
# ===========================================================================


def fr2015p_q3_sol() -> GGBCanvas:
    """2015 Practice Q3: Internal Structure of the Sun (Core, Radiative, Convective)."""
    c = GGBCanvas(800, 440, theme="ggb_match", title="2015 Practice Q3 Solution")
    c.label(245.0, 28.0, "Internal Structure of the Sun (Scaled Radial Cross-Section)", color="black", size=12.4, bold=True, anchor="middle")

    cx, cy = 245.0, 232.0
    R = 162.0
    r_conv = R
    r_rad = 0.71 * R   # 115.0 px
    r_core = 0.25 * R  # 40.5 px

    # Concentric zones
    c.circle(cx, cy, r_conv, stroke="rust", fill="gold_fill", width=2.2, fill_opacity=0.22, layer="fills")
    c.circle(cx, cy, r_rad, stroke="amber", fill="gold_fill", width=1.8, dash="5,4", fill_opacity=0.32, layer="fills")
    c.circle(cx, cy, r_core, stroke="crimson", fill="crimson", width=2.0, fill_opacity=0.28, layer="fills")

    # Radial axis rightward to mark fractional radii cleanly
    c.segment((cx, cy), (cx + R + 12.0, cy), color="ink", width=1.4)
    for frac, col, lbl in [
        (0.25, "crimson", "0.25 R_\\odot"),
        (0.71, "amber", "0.71 R_\\odot"),
        (1.00, "rust", "1.00 R_\\odot"),
    ]:
        px = cx + frac * R
        c.segment((px, cy - 6.0), (px, cy + 6.0), color=col, width=1.8)
        c.label(px, cy + 20.0, lbl, color=col, size=9.6, math=True, anchor="middle")

    # Photon random-walk path in radiative zone (upper-left quadrant)
    walk_pts = [
        (cx - 20.0, cy - 32.0),
        (cx - 42.0, cy - 52.0),
        (cx - 26.0, cy - 66.0),
        (cx - 56.0, cy - 76.0),
        (cx - 48.0, cy - 95.0),
        (cx - 72.0, cy - 90.0),
    ]
    c.polyline(walk_pts, stroke="blue", width=1.8, arrow_end=True)

    # Convection cell loops in outer convective shell (top-right & bottom-left)
    for ang_deg in [52.0, 218.0, 310.0]:
        a = math.radians(ang_deg)
        mx = cx + 0.855 * R * math.cos(a)
        my = cy - 0.855 * R * math.sin(a)
        c.circle(mx, my, 16.0, stroke="rust", width=1.5, dash="3,2")
        # Small tangential arrow hint on convection cell
        c.arc(mx, my, 16.0, 20.0, 140.0, stroke="rust", width=1.5, arrow_end=True, small_arrow=True)

    # Clean zone labels
    c.label(cx, cy - 4.0, "Core", color="crimson", size=11.0, bold=True, anchor="middle")
    c.label(cx, cy + 12.0, "p–p fusion", color="crimson", size=8.8, anchor="middle")
    c.label(cx - 4.0, cy - 76.0, "Radiative Zone", color="amber", size=10.6, bold=True, anchor="middle")
    c.label(cx - 14.0, cy - 134.0, "Convective Zone", color="rust", size=10.6, bold=True, anchor="middle")
    c.label(cx - 98.0, cy - 102.0, "Photon diffusion", color="blue", size=8.8, anchor="end")
    c.label(cx + 128.0, cy - 122.0, "Convection cells", color="rust", size=8.8, anchor="start")

    # Right summary card
    info_card(
        c, 482.0, 34.0, 296.0,
        "Solar Interior (Center Outward)",
        [
            ("1. Core (0 to 0.25 R_\\odot)", "T \\approx 1.5 \\times 10^7\\,\\mathrm{K},\\; \\mathrm{H} \\to \\mathrm{He}"),
            ("2. Radiative Zone (0.25–0.71 R_\\odot)", "\\text{Low } \\kappa:\\; \\text{radiative diffusion}"),
            ("3. Convective Zone (0.71–1.00 R_\\odot)", "\\text{High } \\kappa:\\; |dT/dr| > |dT/dr|_{\\mathrm{ad}}"),
            ("Ordered Sequence (Center → Surface)", "\\mathrm{Core} \\to \\mathrm{Radiative} \\to \\mathrm{Convective}"),
            ("Correct Option", "\\mathrm{Answer: (c)}"),
        ],
        row_h=58.0,
        eq_size=10.6,
    )
    return c


def fr2015p_q4_sol() -> GGBCanvas:
    """2015 Practice Q4: Never-Rising Declination Limit from Los Angeles (phi = 34.05 deg N)."""
    c = GGBCanvas(800, 440, theme="ggb_match", title="2015 Practice Q4 Solution")
    c.label(245.0, 28.0, "Meridian Cross-Section at Los Angeles (φ = +34.05° N)", color="black", size=12.2, bold=True, anchor="middle")

    cx, cy = 245.0, 232.0
    R = 160.0
    phi = math.radians(34.05)

    # Full celestial meridian circle
    c.circle(cx, cy, R, stroke="ink", fill="plane_fill", width=2.0, fill_opacity=0.05)

    # Shaded below-horizon half (y > cy)
    below_pts = [(cx + R * math.cos(t), cy + R * math.sin(t)) for t in np.linspace(0.0, math.pi, 80)]
    c.polygon(below_pts, stroke="none", fill="plane_fill", fill_opacity=0.22, layer="fills")

    # Never-rising southern polar cap: centered on SCP (angle pi - phi in standard math coords? Let's check!)
    # Convention: Right = North (0 deg), Top = Zenith (+90 deg), Left = South (180 deg), Bottom = Nadir (270 deg).
    # In SVG coords: x = cx + R cos(ang), y = cy - R sin(ang).
    # NCP is at altitude phi above North -> ang = phi = +34.05 deg.
    # SCP is opposite -> ang = 180 + 34.05 = 214.05 deg (below South horizon!).
    # Celestial Equator (delta = 0) intersects meridian at ang = 90 + phi = 124.05 deg (above South) and 304.05 deg (below North).
    # Never-rising boundary: upper culmination at South horizon (ang = 180 deg), so angular distance from SCP is phi = 34.05 deg!
    # Wait: ang from 180 deg to 180 + 2*phi = 248.10 deg is the south circumpolar (never-rising) zone!
    cap_angs = np.linspace(math.pi, math.pi + 2.0 * phi, 60)
    cap_pts = [(cx + R * math.cos(a), cy - R * math.sin(a)) for a in cap_angs]
    c.polygon(cap_pts, stroke="crimson", fill="crimson", fill_opacity=0.20, width=1.6, layer="fills")

    # Horizon line (S left to N right)
    c.segment((cx - R - 18.0, cy), (cx + R + 18.0, cy), color="black", width=2.3)
    c.label(cx - R - 24.0, cy + 4.0, "S", color="black", size=12.0, bold=True, anchor="end")
    c.label(cx + R + 24.0, cy + 4.0, "N", color="black", size=12.0, bold=True, anchor="start")

    # Vertical Zenith-Nadir dashed line
    c.dashed((cx, cy - R - 12.0), (cx, cy + R + 12.0), color="muted", width=1.3, dash="4,4")
    c.point(cx, cy - R, label="Z", color="black", r=4.0, offset=(0, -14), anchor="middle", avoid_collisions=False, label_size=11.0)

    # Polar axis (NCP to SCP)
    ncp = (cx + R * math.cos(phi), cy - R * math.sin(phi))
    scp = (cx - R * math.cos(phi), cy + R * math.sin(phi))
    c.segment(scp, ncp, color="blue", width=2.0)
    c.point(ncp[0], ncp[1], label="NCP", color="blue", r=4.6, offset=(16, -8), anchor="start", avoid_collisions=False, label_size=10.4, label_color="blue")
    c.point(scp[0], scp[1], label="SCP", color="blue", r=4.6, offset=(-16, 12), anchor="end", avoid_collisions=False, label_size=10.4, label_color="blue")

    # Celestial Equator (perpendicular to polar axis)
    eq_ang = math.pi / 2.0 + phi
    eq1 = (cx + R * math.cos(eq_ang), cy - R * math.sin(eq_ang))
    eq2 = (cx - R * math.cos(eq_ang), cy + R * math.sin(eq_ang))
    c.segment(eq1, eq2, color="teal", width=2.0)
    c.point(eq1[0], eq1[1], label="Eq (δ = 0°)", color="teal", r=4.2, offset=(-12, -10), anchor="end", avoid_collisions=False, label_size=9.8, label_color="teal")

    # Altitude angle phi at North
    c.angle_arc((cx, cy), (cx + R, cy), ncp, r=48.0, label="\\phi = 34.05^\\circ", color="blue", label_size=9.5, label_radius_factor=1.55)

    # Diurnal chord for delta = -55.95 deg (touches S horizon)
    # A star of declination delta has meridian projections perpendicular to polar axis at distance R sin(delta) along polar axis!
    # Wait: chord endpoints on meridian are at angle (90 + phi) + (90 - delta)? Let's check exact angles:
    # From NCP (ang = phi), angular distance is (90 - delta) toward South -> ang_upper = phi + (90 - delta) = 90 + phi - delta.
    # For delta = 0 -> ang_upper = 90 + phi = 124.05 deg (correct!).
    # For delta = -55.95 -> ang_upper = 90 + 34.05 + 55.95 = 180 deg (South horizon! Exact!).
    # Lower culmination on opposite side of SCP: ang_lower = phi - (90 - delta) = delta + phi - 90 (mod 360).
    def draw_diurnal_chord(delta_deg: float, col: str, dash: str | None, lbl: str, lbl_dx: float, lbl_dy: float) -> None:
        au = math.radians(90.0 + 34.05 - delta_deg)
        al = math.radians(delta_deg + 34.05 - 90.0)
        pu = (cx + R * math.cos(au), cy - R * math.sin(au))
        pl = (cx + R * math.cos(al), cy - R * math.sin(al))
        c.segment(pu, pl, color=col, width=2.0, dash=dash)
        c.point(pu[0], pu[1], color=col, r=4.0, avoid_collisions=False)
        c.label(pu[0] + lbl_dx, pu[1] + lbl_dy, lbl, color=col, size=9.2, bold=True, anchor="end" if lbl_dx < 0 else "start")

    draw_diurnal_chord(-45.0, "green", None, "δ = −45° (rises to +11°)", -8.0, -8.0)
    draw_diurnal_chord(-60.0, "crimson", "5,3", "δ = −60° (never rises)", -8.0, 14.0)

    c.label(cx - 104.0, cy + 150.0, "Never-rising zone", color="crimson", size=9.4, bold=True, anchor="end")
    c.label(cx - 104.0, cy + 164.0, "δ < −55.95°", color="crimson", size=9.2, anchor="end")

    info_card(
        c, 480.0, 34.0, 300.0,
        "Never-Rising Limit (LA)",
        [
            ("Observer Latitude", "\\phi = +34.05^\\circ \\mathrm{N}"),
            ("Upper Culmination (Southern Star)", "h_{\\max} = 90^\\circ - \\phi + \\delta"),
            ("Never-Rising Condition (h_{\\max} < 0)", "\\delta < -(90^\\circ - \\phi) = -55.95^\\circ"),
            ("Test Candidates", "-45^\\circ \\to +11^\\circ (\\mathrm{rises});\\; -60^\\circ \\to -4^\\circ"),
            ("Correct Option", "\\delta = -60^\\circ \\implies \\mathrm{Answer: (e)}"),
        ],
        row_h=58.0,
        eq_size=10.6,
    )
    return c


def fr2015p_q8_desc() -> GGBCanvas:
    """2015 Practice Q8 Desc: Neutral concentric prograde orbits of Planets A and B."""
    c = GGBCanvas(620, 400, theme="ggb_match", title="2015 Practice Q8 Setup")
    c.label(310.0, 28.0, "Two Coplanar Exoplanets Orbiting a Main-Sequence Star", color="black", size=12.4, bold=True, anchor="middle")

    cx, cy = 310.0, 214.0
    rB = 148.0
    rA = rB * (4800.0 / 8360.0) ** (2.0 / 3.0)  # Exact Kepler scaling: 0.6914 * rB = 102.3 px

    c.circle(cx, cy, rB, stroke="blue", width=2.0)
    c.circle(cx, cy, rA, stroke="teal", width=2.0)
    c.dashed((cx, cy), (cx + rB + 26.0, cy), color="muted", width=1.4, dash="5,4")

    c.body(cx, cy, 14.0, kind="sun", label="Star", label_offset=(0, 26))
    c.point(cx + rA, cy, label="Planet A", color="teal", r=5.8, offset=(-10, -16), anchor="end", avoid_collisions=False, label_size=10.2, label_color="teal")
    c.point(cx + rB, cy, label="Planet B", color="blue", r=6.2, offset=(12, -14), anchor="start", avoid_collisions=False, label_size=10.2, label_color="blue")

    # Prograde motion arcs
    c.arc(cx, cy, rA, 16.0, 56.0, stroke="teal", width=2.2, arrow_end=True)
    c.arc(cx, cy, rB, 14.0, 40.0, stroke="blue", width=2.2, arrow_end=True)

    c.label(cx + rA * 0.62, cy - rA * 0.78 - 10.0, "P_A = 20\\,\\mathrm{h} \\times 240", color="teal", size=10.0, math=True, anchor="middle")
    c.label(cx + rB * 0.72, cy - rB * 0.70 - 12.0, "P_B = 38\\,\\mathrm{h} \\times 220", color="blue", size=10.0, math=True, anchor="start")
    c.label(310.0, 384.0, "Both planets start in radial alignment (conjunction) and orbit prograde", color="muted", size=9.8, italic=True, anchor="middle")
    return c


def fr2015p_q8_sol() -> GGBCanvas:
    """2015 Practice Q8 Sol: Exact synodic catch-up geometry for Planets A and B."""
    c = GGBCanvas(800, 440, theme="ggb_match", title="2015 Practice Q8 Solution")
    c.label(238.0, 28.0, "Synodic Catch-Up Geometry (Exact Kepler Radii)", color="black", size=12.4, bold=True, anchor="middle")

    cx, cy = 238.0, 228.0
    rB = 152.0
    PA_h = 4800.0
    PB_h = 8360.0
    S_h = PA_h * PB_h / (PB_h - PA_h)  # 11271.91 h
    rA = rB * (PA_h / PB_h) ** (2.0 / 3.0)  # 105.1 px
    # Angle of next conjunction (CCW from +x):
    theta_conj = 2.0 * math.pi * ((S_h / PB_h) % 1.0)  # 0.3483 * 360 = 125.4 deg

    c.circle(cx, cy, rB, stroke="blue", width=1.8)
    c.circle(cx, cy, rA, stroke="teal", width=1.8)

    # Initial alignment ray (t = 0)
    c.dashed((cx, cy), (cx + rB + 16.0, cy), color="muted", width=1.5, dash="5,4")
    c.label(cx + rB + 18.0, cy + 4.0, "t = 0", color="muted", size=9.8, math=True, anchor="start")

    # Next conjunction ray (t = S)
    ux, uy = math.cos(theta_conj), -math.sin(theta_conj)
    c.segment((cx, cy), (cx + (rB + 18.0) * ux, cy + (rB + 18.0) * uy), color="crimson", width=2.0)
    c.label(cx + (rB + 22.0) * ux, cy + (rB + 22.0) * uy - 4.0, "t = S (conjunction)", color="crimson", size=9.8, bold=True, anchor="end")

    # Swept angle arc for Planet B (1.35 rev -> excess 125.4 deg)
    c.arc(cx, cy, rB, 0.0, math.degrees(theta_conj), stroke="blue", width=2.6, arrow_end=True)
    # Extra inner lap highlight for Planet A (2.35 rev -> laps B by 360 deg!)
    c.arc(cx, cy, rA, 0.0, math.degrees(theta_conj), stroke="teal", width=2.6, arrow_end=True)
    c.angle_arc((cx, cy), (cx + rB, cy), (cx + rB * ux, cy + rB * uy), r=38.0, label="125.4^\\circ", color="crimson", label_size=9.2, label_radius_factor=1.42)

    c.body(cx, cy, 13.0, kind="sun", label="Star", label_offset=(0, 24))
    c.point(cx + rA, cy, color="teal", r=4.2, hollow=True, avoid_collisions=False)
    c.point(cx + rB, cy, color="blue", r=4.2, hollow=True, avoid_collisions=False)
    c.point(cx + rA * ux, cy + rA * uy, label="A(S)", color="teal", r=5.4, offset=(10, 12), anchor="start", avoid_collisions=False, label_size=9.6, label_color="teal")
    c.point(cx + rB * ux, cy + rB * uy, label="B(S)", color="blue", r=5.8, offset=(-10, 14), anchor="end", avoid_collisions=False, label_size=9.6, label_color="blue")

    c.label(cx, cy + rB + 26.0, "In time S, A completes 2.35 orbits and B completes 1.35 orbits (ΔN = 1)", color="muted", size=9.2, italic=True, anchor="middle")

    info_card(
        c, 474.0, 34.0, 304.0,
        "Synodic Period Derivation",
        [
            ("Sidereal Periods (1 yr = 8766 h)", "P_A = 4800\\,\\mathrm{h} = 0.548\\,\\mathrm{yr}"),
            ("Planet B Period", "P_B = 8360\\,\\mathrm{h} = 0.954\\,\\mathrm{yr}"),
            ("Relative Angular Velocity", "1/S = 1/P_A - 1/P_B"),
            ("Exact Synodic Period", "S = 11272\\,\\mathrm{h} = 1.286\\,\\mathrm{yr}"),
            ("Closest Option", "S \\approx 1.3\\,\\mathrm{yr} \\implies \\mathrm{Answer: (c)}"),
        ],
        row_h=58.0,
        eq_size=10.8,
    )
    return c


def fr2015p_q12_sol() -> GGBCanvas:
    """2015 Practice Q12: Rayleigh Aperture to Resolve Hellas Planitia on Mars."""
    c = GGBCanvas(800, 440, theme="ggb_match", title="2015 Practice Q12 Solution")
    c.label(245.0, 28.0, "Angular Resolution of Hellas Planitia (Mars Close Approach)", color="black", size=12.2, bold=True, anchor="middle")

    # Left: Mars disk with Hellas Planitia crater chord s = 2300 km
    mx, my, rm = 116.0, 206.0, 68.0
    c.circle(mx, my, rm, stroke="rust", fill="rust", width=2.2, fill_opacity=0.14)
    c.label(mx, my - rm - 14.0, "Mars (R_M = 3390 km)", color="rust", size=10.0, bold=True, anchor="middle")
    # Crater span s = 2300 km vs diameter 6780 km -> ~0.34 diameter -> half-span = 23 px
    hs = 23.0
    c.circle(mx + 14.0, my + 10.0, hs, stroke="crimson", fill="crimson", width=1.8, fill_opacity=0.20)
    c.segment((mx + 14.0, my + 10.0 - hs), (mx + 14.0, my + 10.0 + hs), color="crimson", width=2.4)
    c.label(mx - 12.0, my + 14.0, "s = 2300 km", color="crimson", size=9.2, bold=True, anchor="end")

    # Right: Telescope objective aperture D
    tx, ty = 420.0, 216.0
    c.ellipse(tx, ty, 7.0, 42.0, stroke="blue", fill="sky", width=2.2, fill_opacity=0.24)
    c.label(tx, ty - 54.0, "Aperture D", color="blue", size=10.4, bold=True, anchor="middle")

    # Sightlines from crater edges to telescope aperture
    p_top = (mx + 14.0, my + 10.0 - hs)
    p_bot = (mx + 14.0, my + 10.0 + hs)
    c.segment(p_top, (tx, ty), color="teal", width=1.8)
    c.segment(p_bot, (tx, ty), color="teal", width=1.8)
    c.angle_arc((tx, ty), p_bot, p_top, r=62.0, label="\\theta", color="teal", label_size=11.0, label_radius_factor=1.35)

    # Distance dimension bracket below
    by = 308.0
    c.vector((mx + 14.0, by), (tx, by), color="ink", width=1.6, double_arrow=True, label="d = 54.6 \\times 10^6\\,\\mathrm{km}", label_offset=(0, 18), math_label=True, label_size=10.4)

    # Rayleigh Airy criterion mini-inset at bottom-left
    draw_box(c, 36.0, 344.0, 412.0, 74.0)
    c.label(242.0, 364.0, "Rayleigh Diffraction Criterion (V-band, λ = 550 nm)", color="black", size=10.4, bold=True, anchor="middle")
    c.label(242.0, 386.0, "\\theta_{\\mathrm{crater}} = s/d = 4.212 \\times 10^{-5}\\,\\mathrm{rad} = 8.69''", color="teal", size=10.4, math=True, anchor="middle")
    c.label(242.0, 406.0, "D = 1.22\\,\\lambda / \\theta = 1.22(550\\,\\mathrm{nm}) / (4.212 \\times 10^{-5}) = 15.9\\,\\mathrm{mm}", color="blue", size=10.4, math=True, anchor="middle")

    info_card(
        c, 474.0, 34.0, 304.0,
        "Rayleigh Limit Derivation",
        [
            ("Crater Linear Width", "s = 2300\\,\\mathrm{km}"),
            ("Earth–Mars Distance", "d = 5.46 \\times 10^7\\,\\mathrm{km}"),
            ("Angular Diameter", "\\theta = s/d = 4.212 \\times 10^{-5}\\,\\mathrm{rad}"),
            ("Minimum Aperture (λ = 550 nm)", "D = 1.22\\,\\lambda / \\theta = 15.93\\,\\mathrm{mm}"),
            ("Correct Option", "D \\approx 15.9\\,\\mathrm{mm} \\implies \\mathrm{Answer: (c)}"),
        ],
        row_h=58.0,
        eq_size=10.6,
    )
    return c


def fr2015p_q13_desc() -> GGBCanvas:
    """2015 Practice Q13 Desc: Earth-Sun sunset horizon plane & lunar orbit (neutral setup)."""
    c = GGBCanvas(620, 400, theme="ggb_match", title="2015 Practice Q13 Setup")
    c.label(310.0, 28.0, "Earth–Sun Sunset Horizon Geometry (North Polar View)", color="black", size=12.4, bold=True, anchor="middle")

    ex, ey = 350.0, 214.0
    # Sunlight rays from left
    for dy in [-66.0, -33.0, 0.0, 33.0, 66.0]:
        c.vector((48.0, ey + dy), (144.0, ey + dy), color="gold", width=2.0)
    c.label(96.0, ey - 84.0, "Sunlight (from Sun)", color="amber", size=10.4, bold=True, anchor="middle")

    # Lunar orbit circle (dashed)
    r_orb = 138.0
    c.circle(ex, ey, r_orb, stroke="muted", width=1.6, dash="5,4")
    c.label(ex + r_orb * 0.72, ey - r_orb * 0.72 - 8.0, "Moon's orbit", color="muted", size=9.6, anchor="start")

    # Earth with day (left) and night (right) hemispheres
    re = 34.0
    c.circle(ex, ey, re, stroke="blue", fill="sky", width=2.0, fill_opacity=0.22)
    night_pts = [(ex + re * math.cos(t), ey + re * math.sin(t)) for t in np.linspace(-math.pi / 2.0, math.pi / 2.0, 40)]
    c.polygon(night_pts, stroke="none", fill="ink", fill_opacity=0.35, layer="fills")
    # CCW rotation arrow around Earth
    c.arc(ex, ey, re + 12.0, 200.0, 252.0, stroke="blue", width=1.8, arrow_end=True, small_arrow=True)
    c.label(ex - 44.0, ey + 46.0, "CCW spin", color="blue", size=9.0, anchor="end")

    # Observer at sunset terminator (top of Earth in North-polar view: moving from sunlit left to dark right!)
    ox, oy = ex, ey - re
    c.point(ox, oy, label="Observer (18:00)", color="crimson", r=4.8, offset=(0, -20), anchor="middle", avoid_collisions=False, label_size=9.6, label_color="crimson")
    # Tangent horizon line at sunset
    c.segment((ox - 134.0, oy), (ox + 134.0, oy), color="crimson", width=2.0, dash="6,3")
    c.label(ox - 132.0, oy - 12.0, "West (setting Sun)", color="amber", size=9.4, bold=True, anchor="start")
    c.label(ox + 132.0, oy + 16.0, "East (rising sky)", color="teal", size=9.4, bold=True, anchor="end")

    c.label(310.0, 382.0, "Viewed from above Earth's North Pole: observer crosses into night at sunset", color="muted", size=9.6, italic=True, anchor="middle")
    return c


def fr2015p_q13_sol() -> GGBCanvas:
    """2015 Practice Q13 Sol: Full Moon rising in the East ~15 min after sunset (+ erratum)."""
    c = GGBCanvas(800, 440, theme="ggb_match", title="2015 Practice Q13 Solution")
    c.label(248.0, 28.0, "Full Moon Rising Shortly After Sunset (Opposition)", color="black", size=12.4, bold=True, anchor="middle")

    ex, ey = 266.0, 232.0
    # Sunlight from left
    for dy in [-56.0, 0.0, 56.0]:
        c.vector((24.0, ey + dy), (88.0, ey + dy), color="gold", width=2.0)
    c.label(56.0, ey - 74.0, "Sun rays", color="amber", size=9.8, bold=True, anchor="middle")

    r_orb = 136.0
    c.circle(ex, ey, r_orb, stroke="muted", width=1.6, dash="5,4")

    # Earth (day left, night right)
    re = 30.0
    c.circle(ex, ey, re, stroke="blue", fill="sky", width=2.0, fill_opacity=0.22)
    night_pts = [(ex + re * math.cos(t), ey + re * math.sin(t)) for t in np.linspace(-math.pi / 2.0, math.pi / 2.0, 40)]
    c.polygon(night_pts, stroke="none", fill="ink", fill_opacity=0.36, layer="fills")
    c.arc(ex, ey, re + 10.0, 125.0, 172.0, stroke="blue", width=1.6, arrow_end=True, small_arrow=True)

    # Observer ~15 min after sunset (~4 deg into night side)
    ang_obs = math.radians(86.0)
    ox, oy = ex + re * math.cos(ang_obs), ey - re * math.sin(ang_obs)
    c.point(ox, oy, color="crimson", r=4.6, avoid_collisions=False)
    # Tangent horizon vector
    tx, ty = math.sin(ang_obs), math.cos(ang_obs)
    c.segment((ox - 120.0 * tx, oy - 120.0 * ty), (ox + 150.0 * tx, oy + 150.0 * ty), color="crimson", width=2.0, dash="5,3")
    c.label(ox - 108.0, oy - 14.0, "West (Sun just set)", color="amber", size=9.2, bold=True, anchor="start")
    c.label(ox + 128.0, oy - 2.0, "East (rising)", color="teal", size=9.2, bold=True, anchor="end")

    # Lunar phases on orbit (lit left half, dark right half)
    def draw_moon(mx: float, my: float, r: float, lbl: str, ox_l: float, oy_l: float, col: str = "ink", anc: str = "middle") -> None:
        c.circle(mx, my, r, stroke=col, fill="gold_fill", width=1.8, fill_opacity=0.65)
        dk = [(mx + r * math.cos(t), my + r * math.sin(t)) for t in np.linspace(-math.pi / 2.0, math.pi / 2.0, 30)]
        c.polygon(dk, stroke="none", fill="ink", fill_opacity=0.65, layer="fills")
        c.label(mx + ox_l, my + oy_l, lbl, color=col, size=9.4, bold=(col == "teal"), anchor=anc)

    draw_moon(ex - r_orb, ey, 11.0, "New Moon", 0.0, 26.0, col="muted")
    draw_moon(ex, ey - r_orb, 11.0, "1st Quarter (overhead)", 0.0, -20.0, col="muted")
    # Full Moon just past opposition (rises ~15 min after sunset)
    ang_m = math.radians(3.75)
    fx, fy = ex + r_orb * math.cos(ang_m), ey + r_orb * math.sin(ang_m)
    draw_moon(fx, fy, 13.0, "Full Moon", 0.0, 28.0, col="teal")
    c.label(fx, fy + 42.0, "(180° opposite Sun)", color="teal", size=8.8, anchor="middle")

    # Sightline from observer East to Full Moon
    c.vector((ox, oy), (fx - 14.0, fy - 4.0), color="teal", width=2.0)

    info_card(
        c, 474.0, 34.0, 304.0,
        "Lunar Phase & Horizon Erratum",
        [
            ("Earth's Rotation Sense", "\\mathrm{West} \\to \\mathrm{East} (\\text{all rise in East})"),
            ("Prompt Typo Note", "\\text{Original printed ``west'' for ``east''}"),
            ("Sunset + 15 min Rising Phase", "\\text{Elongation} \\approx 180^\\circ (\\mathrm{Opposition})"),
            ("Daily Rise Delay (~50 min/d)", "\\text{Just past exact Full Moon}"),
            ("Correct Option", "\\mathrm{Full Moon} \\implies \\mathrm{Answer: (d)}"),
        ],
        row_h=58.0,
        eq_size=10.6,
    )
    return c


def fr2015p_q17_sol() -> GGBCanvas:
    """2015 Practice Q17: Visual Binary Orbit (r_p = 4 AU, r_a = 36 AU, e = 0.8) + Erratum."""
    c = GGBCanvas(800, 440, theme="ggb_match", title="2015 Practice Q17 Solution")
    c.label(245.0, 28.0, "Relative Visual Binary Orbit at d = 1/0.5″ = 2 pc (e = 0.80)", color="black", size=12.0, bold=True, anchor="middle")

    # Exact ellipse: a = 20 AU, e = 0.80 -> c = 16 AU, b = 12 AU, r_p = 4 AU, r_a = 36 AU
    scale = 9.6  # px per AU -> 2a = 384 px, 2b = 230.4 px
    a_px = 20.0 * scale
    e_val = 0.80
    cx = 248.0
    cy = 224.0
    fx = cx + a_px * e_val  # Primary star at right focus -> periapsis on right!
    fy = cy

    orb = Orbit2D(c, fx=fx, fy=fy, a=a_px, e=e_val, omega_deg=0.0)
    orb.draw(stroke="blue", width=2.4)

    px, py = orb.periapsis()
    ax, ay = orb.apoapsis()
    c.dashed((ax - 12.0, cy), (px + 12.0, cy), color="muted", width=1.4, dash="5,4")
    c.dashed((cx, cy - 12.0 * scale), (cx, cy + 12.0 * scale), color="muted", width=1.3, dash="4,4")

    # Star 1 at focus, Star 2 at periapsis and apoapsis
    c.body(fx, fy, 11.0, kind="sun", label="Star 1", label_offset=(-4, 24))
    c.point(px, py, label="Periapsis", color="crimson", r=5.2, offset=(-8, -16), anchor="end", avoid_collisions=False, label_size=9.8, label_color="crimson")
    c.point(ax, ay, label="Apoapsis", color="teal", r=5.2, offset=(6, -16), anchor="start", avoid_collisions=False, label_size=9.8, label_color="teal")

    # Dimension brackets for r_p = 2" = 4 AU and r_a = 18" = 36 AU
    c.vector((fx, cy + 56.0), (px, cy + 56.0), color="crimson", width=1.8, double_arrow=True)
    c.label((fx + px) / 2.0, cy + 74.0, "r_p = 4\\,\\mathrm{AU} (2'')", color="crimson", size=9.6, math=True, anchor="middle")

    c.vector((ax, cy + 88.0), (fx, cy + 88.0), color="teal", width=1.8, double_arrow=True)
    c.label((ax + fx) / 2.0, cy + 106.0, "r_a = 36\\,\\mathrm{AU} (18'')", color="teal", size=9.8, math=True, anchor="middle")

    # Semi-major axis a = 20 AU above
    c.vector((cx, cy - 12.0 * scale - 18.0), (px, cy - 12.0 * scale - 18.0), color="blue", width=1.6, double_arrow=True)
    c.label((cx + px) / 2.0, cy - 12.0 * scale - 28.0, "a = 20\\,\\mathrm{AU} (10'')", color="blue", size=9.8, math=True, anchor="middle")
    c.label(cx - 10.0, cy - 58.0, "b = 12\\,\\mathrm{AU}", color="muted", size=9.4, math=True, anchor="end")

    c.label(245.0, 398.0, "Exact relative ellipse (e = 0.80); true focus strictly at c = ae = 16 AU", color="muted", size=9.2, italic=True, anchor="middle")

    info_card(
        c, 474.0, 34.0, 304.0,
        "Visual Binary Mass & Erratum",
        [
            ("Distance from Parallax", "d = 1 / 0.5'' = 2.0\\,\\mathrm{pc}"),
            ("Physical Separations", "r_p = 4\\,\\mathrm{AU},\\; r_a = 36\\,\\mathrm{AU}"),
            ("Semi-Major Axis (P = 8 yr)", "a = (r_p + r_a)/2 = 20\\,\\mathrm{AU}"),
            ("Exact Kepler's Third Law", "M_1 + M_2 = a^3/P^2 = 8000/64 = 125\\,M_\\odot"),
            ("Official 2015P Key Erratum", "\\text{Keyed (d) } 4\\,M_\\odot (\\text{exact} = 125\\,M_\\odot)"),
        ],
        row_h=58.0,
        eq_size=10.4,
    )
    return c


def fr2015p_q18_sol() -> GGBCanvas:
    """2015 Practice Q18: M33 Upper Culmination Time on Sep 18-19 (24h RA/LST Dial)."""
    c = GGBCanvas(800, 440, theme="ggb_match", title="2015 Practice Q18 Solution")
    c.label(236.0, 28.0, "24-Hour RA / LST Dial — Night of September 18–19", color="black", size=12.4, bold=True, anchor="middle")

    cx, cy = 236.0, 218.0
    R = 138.0
    c.circle(cx, cy, R, stroke="ink", fill="plane_fill", width=2.0, fill_opacity=0.05)

    # Put RA = 0h at top, increasing CCW (standard NCP sky view: East = CCW!)
    def ra_pt(ra_h: float, rad: float) -> tuple[float, float]:
        ang = math.pi / 2.0 + (ra_h / 24.0) * 2.0 * math.pi
        return (cx + rad * math.cos(ang), cy - rad * math.sin(ang))

    # Hour ticks around dial
    for h in range(0, 24, 3):
        p1 = ra_pt(h, R - 6.0)
        p2 = ra_pt(h, R + 6.0)
        c.segment(p1, p2, color="ink", width=1.6)
        lp = ra_pt(h, R + 22.0)
        c.label(lp[0], lp[1] + 4.0, f"{h}h", color="muted", size=9.6, anchor="middle")

    # Sun on Sep 18-19: RA_sun = 11.77 h (11h46m)
    ra_sun = 11.77
    lst_mid = (ra_sun + 12.0 + 0.10) % 24.0  # 23.87 h (incl. +6m EoT)
    ra_m33 = 1.564

    p_sun = ra_pt(ra_sun, R)
    p_mid = ra_pt(lst_mid, R)
    p_m33 = ra_pt(ra_m33, R)

    # Sun-to-midnight axis
    c.dashed(p_sun, p_mid, color="amber", width=1.6, dash="5,4")
    c.body(p_sun[0], p_sun[1], 10.0, kind="sun", label="Sun (11h 46m)", label_offset=(14, -22))
    c.point(p_mid[0], p_mid[1], label="LST midnight (23h 52m)", color="blue", r=5.2, offset=(12, -12), anchor="start", avoid_collisions=False, label_size=9.4, label_color="blue")
    c.point(p_m33[0], p_m33[1], label="M33 (1h 34m)", color="crimson", r=5.6, offset=(-12, -10), anchor="end", avoid_collisions=False, label_size=9.8, label_color="crimson")

    # Meridian rays from center to midnight LST and M33
    c.segment((cx, cy), p_mid, color="blue", width=1.8)
    c.segment((cx, cy), p_m33, color="crimson", width=2.2)

    # Swept arc from LST_midnight (23.87h) to M33 (1.564h) -> +1.694h = 25.4 deg CCW
    a_start = 90.0 + (lst_mid / 24.0) * 360.0
    a_end = a_start + (1.694 / 24.0) * 360.0
    c.arc(cx, cy, R - 18.0, a_start, a_end, stroke="teal", width=3.0, arrow_end=True)
    lp_arc = ra_pt(0.75, R - 42.0)
    c.label(lp_arc[0] - 8.0, lp_arc[1], "Δt = 1h 42m", color="teal", size=9.8, bold=True, anchor="middle")

    c.point(cx, cy, label="NCP", color="ink", r=3.5, offset=(12, 4), anchor="start", avoid_collisions=False, label_size=9.2)
    c.label(236.0, 412.0, "Meridian rotates CCW (increasing RA) as night progresses", color="muted", size=9.2, italic=True, anchor="middle")

    info_card(
        c, 474.0, 34.0, 304.0,
        "M33 Culmination Calculation",
        [
            ("Sun RA (3.5 d before Sep 22)", "\\mathrm{RA}_\\odot \\approx 12^{\\mathrm{h}} - 14^{\\mathrm{m}} = 11^{\\mathrm{h}}46^{\\mathrm{m}}"),
            ("LST at Local Midnight (+6m EoT)", "\\mathrm{LST}_{\\mathrm{mid}} \\approx 23^{\\mathrm{h}}52^{\\mathrm{m}} = 23.87^{\\mathrm{h}}"),
            ("M33 Transit Condition", "\\mathrm{LST} = \\mathrm{RA}_{\\mathrm{M33}} = 1.564^{\\mathrm{h}} = 1^{\\mathrm{h}}34^{\\mathrm{m}}"),
            ("Elapsed Time After Midnight", "\\Delta t = 1.564 + 24 - 23.87 = 1.69^{\\mathrm{h}}"),
            ("Local Culmination Time", "1:42\\,\\mathrm{am} \\implies \\mathrm{Answer: (e)}"),
        ],
        row_h=58.0,
        eq_size=10.4,
    )
    return c


def fr2015p_q19_sol() -> GGBCanvas:
    """2015 Practice Q19: Wien 644 nm Planck Spectrum + H-R Iso-Radius Diagram (16.5 R_sun)."""
    c = GGBCanvas(820, 440, theme="ggb_match", title="2015 Practice Q19 Solution")
    c.label(410.0, 26.0, "Wien's Law (644 nm → 4500 K) & Stefan–Boltzmann H–R Radius (16.5 R⊙)", color="black", size=12.0, bold=True, anchor="middle")

    # Left Plot2D: Normalized Planck spectrum B_lambda(lam) for T = 4500 K vs Sun (5772 K)
    p1 = Plot2D(
        c,
        rect=(64.0, 62.0, 326.0, 286.0),
        xlim=(200.0, 1800.0),
        ylim=(0.0, 1.18),
        xlabel="Wavelength λ (nm)",
        ylabel="Normalized B_λ",
        title="Blackbody Peak (Wien's Law)",
        xticks=[200, 600, 1000, 1400, 1800],
        yticks=[0.0, 0.5, 1.0],
        y_math=True,
    )
    lams = np.linspace(210.0, 1800.0, 260)
    b_star = planck_b_lambda(lams, 4500.0)
    b_star /= b_star.max()
    b_sun = planck_b_lambda(lams, 5772.0)
    b_sun /= b_sun.max()

    p1.curve(lams, b_sun, color="amber", width=1.8, dash="5,4")
    p1.curve(lams, b_star, color="crimson", width=2.5)
    p1.vline(644.0, color="crimson", dash="4,3", width=1.5)
    p1.marker(644.0, 1.0, label="644 nm (4500 K)", color="crimson", r=4.6, offset=(10, -4), label_size=9.2)
    p1.marker(502.0, 1.0, color="amber", r=3.8)
    c.label(p1.tx(1140.0), p1.ty(0.84), "Star (4500 K)", color="crimson", size=9.4, bold=True, anchor="start")
    c.label(p1.tx(1140.0), p1.ty(0.68), "Sun (5772 K)", color="amber", size=9.4, anchor="start")

    # Right Plot2D: H-R Diagram (log10(T_eff) plotted as x = -log10(T) via custom axis mapping, or T directly?
    # Let's plot x = -log10(T) from -4.0 (10000 K) to -3.4 (2512 K) with clean custom labels!)
    p2 = Plot2D(
        c,
        rect=(466.0, 62.0, 326.0, 286.0),
        xlim=(-4.00, -3.45),
        ylim=(-1.0, 3.2),
        xlabel="Effective Temperature T (K)",
        ylabel="log₁₀(L / L⊙)",
        title="H–R Iso-Radius Contours",
        xticks=[],
        yticks=[-1, 0, 1, 2, 3],
        yfmt="{:.0f}",
    )
    for t_val in [10000, 7500, 5772, 4500, 3200]:
        px = p2.tx(-math.log10(t_val))
        c.segment((px, p2.y0 + p2.h), (px, p2.y0 + p2.h + 5.0), color="ink", width=1.3)
        c.label(px, p2.y0 + p2.h + 18.0, f"{t_val}", color="ink", size=10.5, anchor="middle", halo=False)
    x_grid = np.linspace(-3.98, -3.47, 120)
    T_grid = 10.0 ** (-x_grid)
    T_sun = 5772.0
    for R_iso, col, dash, x_lbl in [
        (1.0, "muted", "4,4", -3.93),
        (10.0, "blue", "4,4", -3.93),
        (16.45, "crimson", None, -3.92),
    ]:
        logL = 2.0 * np.log10(R_iso) + 4.0 * np.log10(T_grid / T_sun)
        mask = (logL >= -1.0) & (logL <= 3.15)
        p2.curve(x_grid[mask], logL[mask], color=col, width=(2.3 if col == "crimson" else 1.5), dash=dash)

    # Mark Sun and Target K-giant
    p2.marker(-math.log10(5772.0), 0.0, label="Sun (1 R_\\odot)", color="amber", r=4.6, offset=(-8, 16), math_label=True, label_size=9.2)
    p2.marker(-math.log10(4500.0), 2.0, label="Star (16.5 R_\\odot)", color="crimson", r=5.4, offset=(-10, -14), math_label=True, label_size=9.6)
    c.label(p2.tx(-3.55), p2.ty(1.55), "R = 16.5 R_\\odot", color="crimson", size=9.2, math=True, anchor="end")
    c.label(p2.tx(-3.56), p2.ty(0.56), "10 R_\\odot", color="blue", size=8.8, math=True, anchor="end")
    c.label(p2.tx(-3.63), p2.ty(-0.62), "1 R_\\odot", color="muted", size=8.8, math=True, anchor="end")

    # Bottom equation strip
    draw_box(c, 64.0, 386.0, 728.0, 38.0)
    c.label(
        428.0, 410.0,
        "T = b/\\lambda_{\\max} = 4500\\,\\mathrm{K},\\quad L = 10^{0.4(4.83 - (-0.17))} L_\\odot = 100\\,L_\\odot,\\quad R = \\sqrt{100}\\,(5772/4500)^2 R_\\odot = 16.5\\,R_\\odot \\implies \\mathrm{(b)}",
        color="black", size=10.2, math=True, anchor="middle",
    )
    return c


def fr2015p_q20_sol() -> GGBCanvas:
    """2015 Practice Q20: Astrometric Detection Distance of Jupiter (10 microarcseconds -> 500 pc)."""
    c = GGBCanvas(800, 440, theme="ggb_match", title="2015 Practice Q20 Solution")
    c.label(248.0, 28.0, "Solar Barycentric Wobble & 10 μas Astrometric Detection Limit", color="black", size=12.0, bold=True, anchor="middle")

    # Left: Sun-Jupiter barycenter system (schematic vertical plane perpendicular to LOS)
    bx, by = 112.0, 212.0
    # Jupiter orbit vertical span (schematic)
    c.ellipse(bx, by, 26.0, 128.0, stroke="blue", width=1.8, dash="5,4")
    # Solar reflex wobble orbit (magnified for visibility)
    r_wob = 32.0
    c.ellipse(bx, by, 10.0, r_wob, stroke="amber", width=2.2)

    c.point(bx, by, label="CM", color="black", r=4.2, offset=(-14, 4), anchor="end", avoid_collisions=False, label_size=9.6)
    c.body(bx, by - r_wob, 9.5, kind="sun", label="Sun", label_offset=(-24, 4))
    c.point(bx, by + 128.0, label="Jupiter (5.2 AU)", color="blue", r=6.2, offset=(14, 6), anchor="start", avoid_collisions=False, label_size=9.8, label_color="blue")

    # Bracket for a_sun
    c.segment((bx, by), (bx, by - r_wob), color="crimson", width=2.4)
    c.label(bx + 18.0, by - r_wob / 2.0 + 4.0, "a_\\odot", color="crimson", size=10.6, math=True, anchor="start")

    # Distant alien observer on right
    ox, oy = 434.0, by
    c.point(ox, oy, label="Observer", color="teal", r=5.2, offset=(0, -16), anchor="middle", avoid_collisions=False, label_size=10.0, label_color="teal")
    c.dashed((bx, by), (ox, oy), color="muted", width=1.4, dash="5,4")
    c.segment((bx, by - r_wob), (ox, oy), color="crimson", width=2.0)
    c.angle_arc((ox, oy), (bx, by - r_wob), (bx, by), r=76.0, label="\\theta = 10\\,\\mu\\mathrm{as}", color="crimson", label_size=9.4, label_radius_factor=1.55)

    # Distance dimension arrow below
    c.vector((bx, 374.0), (ox, 374.0), color="ink", width=1.8, double_arrow=True, label="d_{\\max} = a_\\odot / \\theta \\approx 500\\,\\mathrm{pc}", label_offset=(0, 18), math_label=True, label_size=10.2)
    c.label(272.0, 108.0, "(Solar reflex circle magnified; not to scale)", color="muted", size=8.8, italic=True, anchor="middle")

    info_card(
        c, 474.0, 34.0, 304.0,
        "Astrometric Reflex Solution",
        [
            ("Mass Ratio", "M_J / M_\\odot = 9.555 \\times 10^{-4}"),
            ("Solar Wobble Semi-Amplitude", "a_\\odot = a_J\\,M_J / M_\\odot = 4.97 \\times 10^{-3}\\,\\mathrm{AU}"),
            ("Angular Resolution Limit", "\\theta = 10\\,\\mu\\mathrm{as} = 10^{-5}\\,\\mathrm{arcsec}"),
            ("Maximum Detection Distance", "d = a_\\odot(\\mathrm{AU}) / \\theta('') = 497\\,\\mathrm{pc}"),
            ("Correct Option", "d_{\\max} \\approx 500\\,\\mathrm{pc} \\implies \\mathrm{Answer: (e)}"),
        ],
        row_h=58.0,
        eq_size=10.4,
    )
    return c


# ===========================================================================
# 2015 FIRST ROUND (17 SVGs)
# ===========================================================================


def fr2015_q3_sol() -> GGBCanvas:
    """2015 FR Q3: Mars Zodiac Constellation After 1 Earth Year (Virgo -> Aquarius)."""
    c = GGBCanvas(800, 440, theme="ggb_match", title="2015 FR Q3 Solution")
    c.label(238.0, 28.0, "Heliocentric Ecliptic Motion of Mars Over 1 Earth Year", color="black", size=12.2, bold=True, anchor="middle")

    cx, cy = 238.0, 232.0
    R_zod = 158.0
    R_mars = 108.0
    R_earth = 70.0

    # Outer zodiac ring
    c.circle(cx, cy, R_zod, stroke="ink", fill="plane_fill", width=1.8, fill_opacity=0.04)
    zodiac = [
        ("Ari", 15), ("Tau", 45), ("Gem", 75), ("Cnc", 105),
        ("Leo", 135), ("Vir", 165), ("Lib", 195), ("Sco", 225),
        ("Sgr", 255), ("Cap", 285), ("Aqr", 315), ("Psc", 345),
    ]
    for name, deg in zodiac:
        ang0 = math.radians(deg - 15.0)
        c.segment(
            (cx + (R_zod - 10.0) * math.cos(ang0), cy - (R_zod - 10.0) * math.sin(ang0)),
            (cx + R_zod * math.cos(ang0), cy - R_zod * math.sin(ang0)),
            color="grid_major", width=1.2,
        )
        ang_m = math.radians(deg)
        col = "crimson" if name == "Vir" else ("teal" if name == "Aqr" else "muted")
        c.label(
            cx + (R_zod + 18.0) * math.cos(ang_m),
            cy - (R_zod + 18.0) * math.sin(ang_m) + 4.0,
            name,
            color=col,
            size=(10.2 if col != "muted" else 8.8),
            bold=(col != "muted"),
            anchor="middle",
        )

    # Earth & Mars orbits
    c.circle(cx, cy, R_mars, stroke="rust", width=1.9)
    c.circle(cx, cy, R_earth, stroke="blue", width=1.7)
    c.body(cx, cy, 11.0, kind="sun", label="Sun", label_offset=(0, 22))

    # Earth returns to same point after 1.00 yr (placed at 110 deg so Virgo -> Aquarius aligns cleanly)

    # Mars starts in Virgo (~155 deg) and sweeps +191.4 deg CCW to ~346 deg (Aquarius/Pisces border; start 148 -> 339 -> Aquarius!)
    m0_deg = 148.0
    m1_deg = m0_deg + 191.4  # 339.4 deg (within Aquarius sector near 330 deg; start 142 -> 333.4 -> solidly in Aqr!)
    m0_deg = 152.0
    # Wait: Virgo spans 150-180 deg, Aquarius spans 300-330 deg (ecliptic signs) or IAU 312-352 deg.
    # Starting at 152 deg (western Virgo) + 191.4 = 343.4 deg -> with IAU Aquarius (312-352) it lands squarely in Aquarius!
    # For clear visual alignment with the Aqr sector at 315-330, let's place Mars_0 at 154 deg and draw line-of-sight from Earth (at 180 deg -> Mars_0 in Virgo, and Mars_1 at 345.4 -> seen from Earth at 180 deg along 325 deg = Aquarius!).
    # Exact check: Earth at 210 deg? Wait: Earth at (R_e cos 160, R_e sin 160): Mars_0 at 160 deg (opposition in Virgo!).
    # Then after 1 yr, Earth returns to 160 deg, Mars_1 is at 160 + 191.4 = 351.4 deg; vector Earth->Mars_1 has direction ~347 deg!
    # Even simpler: Earth at 110 deg, Mars_0 at 155 deg (geocentric dir = 165 deg = Virgo!), Mars_1 at 155 + 191.4 = 346.4 -> geocentric dir from Earth(110) = atan2(-0.235 - 0.940, 0.972 - (-0.342)) = atan2(-1.175, 1.314) = -41.8 deg = 318.2 deg (DEAD CENTER OF AQUARIUS 315 deg!).
    # Let's verify that exact geometry!
    e_ang = math.radians(110.0)
    ex, ey = cx + R_earth * math.cos(e_ang), cy - R_earth * math.sin(e_ang)
    m0_rad = math.radians(155.0)
    m1_rad = math.radians(155.0 + 191.4)
    m0x, m0y = cx + R_mars * math.cos(m0_rad), cy - R_mars * math.sin(m0_rad)
    m1x, m1y = cx + R_mars * math.cos(m1_rad), cy - R_mars * math.sin(m1_rad)

    # Mars swept arc (+191.4 deg CCW)
    c.arc(cx, cy, R_mars, 155.0, 155.0 + 191.4, stroke="rust", width=2.8, arrow_end=True)

    # Geocentric sightlines from Earth to zodiac rim
    def ray_to_rim(px: float, py: float, tx: float, ty: float) -> tuple[float, float]:
        dx, dy = tx - px, ty - py
        # solve |p + t d - c|^2 = R_zod^2
        ox, oy = px - cx, py - cy
        A = dx * dx + dy * dy
        B = 2.0 * (ox * dx + oy * dy)
        C = ox * ox + oy * oy - R_zod * R_zod
        t = (-B + math.sqrt(B * B - 4.0 * A * C)) / (2.0 * A)
        return (px + t * dx, py + t * dy)

    rim0 = ray_to_rim(ex, ey, m0x, m0y)
    rim1 = ray_to_rim(ex, ey, m1x, m1y)
    c.dashed((ex, ey), rim0, color="crimson", width=1.6, dash="4,3")
    c.dashed((ex, ey), rim1, color="teal", width=1.6, dash="4,3")

    c.point(ex, ey, label="Earth (t=0 & 1 yr)", color="blue", r=5.2, offset=(10, -10), anchor="start", avoid_collisions=False, label_size=9.2, label_color="blue")
    c.point(m0x, m0y, label="Mars (t=0)", color="crimson", r=5.4, offset=(-10, -12), anchor="end", avoid_collisions=False, label_size=9.4, label_color="crimson")
    c.point(m1x, m1y, label="Mars (1 yr)", color="teal", r=5.4, offset=(10, -10), anchor="start", avoid_collisions=False, label_size=9.4, label_color="teal")
    c.label(cx - 24.0, cy + R_mars - 16.0, "Δλ = +191.4°", color="rust", size=9.8, bold=True, anchor="middle")

    info_card(
        c, 474.0, 34.0, 304.0,
        "Mars Ecliptic Advance",
        [
            ("Orbital Period of Mars", "P_{\\mathrm{Mars}} = 687\\,\\mathrm{days}"),
            ("Heliocentric Sweep in 1 yr", "\\Delta\\lambda = 360^\\circ (365.25 / 687) = 191.4^\\circ"),
            ("Earth Position After 1 yr", "\\text{Returns to same orbital longitude}"),
            ("Zodiac Progression (~6 signs E)", "\\mathrm{Virgo} + 191^\\circ \\to \\mathrm{Aquarius}"),
            ("Correct Option", "\\mathrm{Aquarius} \\implies \\mathrm{Answer: (c)}"),
        ],
        row_h=58.0,
        eq_size=10.6,
    )
    return c


def fr2015_q4_desc() -> GGBCanvas:
    """2015 FR Q4 Desc: Neutral eyepiece star-drift timing setup for Capella."""
    c = GGBCanvas(620, 400, theme="ggb_match", title="2015 FR Q4 Setup")
    c.label(310.0, 28.0, "Eyepiece Star-Drift Timing Setup (Tracking Off)", color="black", size=12.4, bold=True, anchor="middle")

    cx, cy = 310.0, 212.0
    R = 132.0
    c.circle(cx, cy, R, stroke="black", fill="plane_fill", width=2.4, fill_opacity=0.06)
    c.label(cx, cy - R - 14.0, "Circular Telescope Field of View (TFOV)", color="ink", size=10.4, bold=True, anchor="middle")

    # Star entering East edge, drifting West across diameter
    p_in = (cx + R, cy)
    p_out = (cx - R, cy)
    c.vector(p_in, (cx - R + 12.0, cy), color="blue", width=2.4, label="Capella drift (Δt = 2m 30s)", label_offset=(0, -16), label_size=10.2)
    c.point(p_in[0], p_in[1], label="East (t = 0)", color="teal", r=5.4, offset=(12, 4), anchor="start", avoid_collisions=False, label_size=10.0, label_color="teal")
    c.point(p_out[0], p_out[1], label="West (t = 150 s)", color="crimson", r=5.4, offset=(-12, 4), anchor="end", avoid_collisions=False, label_size=10.0, label_color="crimson")

    c.label(cx, cy + 44.0, "Capella: RA = 5.27 h, Dec = +45.98°", color="ink", size=10.4, anchor="middle")
    c.label(310.0, 380.0, "Mount drive off: Earth's sidereal rotation sweeps the star across the diameter", color="muted", size=9.6, italic=True, anchor="middle")
    return c


def fr2015_q4_sol() -> GGBCanvas:
    """2015 FR Q4 Sol: Small-circle cos(delta) drift projection & TFOV = 26.13'."""
    c = GGBCanvas(800, 440, theme="ggb_match", title="2015 FR Q4 Solution")
    c.label(245.0, 28.0, "Declination Small-Circle Projection (cos δ Factor)", color="black", size=12.4, bold=True, anchor="middle")

    # Left: Side view of celestial sphere showing equator radius R vs Capella small circle R cos(45.98)
    cx, cy = 228.0, 232.0
    R = 148.0
    dec = math.radians(45.98)
    c.circle(cx, cy, R, stroke="ink", fill="plane_fill", width=2.0, fill_opacity=0.05)

    # Polar axis (vertical) & Equator (horizontal)
    c.segment((cx, cy - R - 14.0), (cx, cy + R + 14.0), color="muted", width=1.4, dash="4,4")
    c.point(cx, cy - R, label="NCP", color="ink", r=4.0, offset=(12, -4), anchor="start", avoid_collisions=False, label_size=10.0)
    c.ellipse(cx, cy, R, 26.0, stroke="teal", width=1.8, dash="5,4")
    c.segment((cx - R, cy), (cx + R, cy), color="teal", width=1.8)
    c.label(cx + R + 10.0, cy + 4.0, "Eq (δ=0°)", color="teal", size=9.4, anchor="start")

    # Small circle at dec = +45.98 deg
    y_dec = cy - R * math.sin(dec)
    r_dec = R * math.cos(dec)
    c.ellipse(cx, y_dec, r_dec, 18.0, stroke="blue", fill="sky", width=2.2, fill_opacity=0.14)
    c.segment((cx, y_dec), (cx + r_dec, y_dec), color="blue", width=2.4)
    c.label(cx + r_dec / 2.0, y_dec - 10.0, "R\\cos\\delta", color="blue", size=10.4, math=True, anchor="middle")

    # Radius vector to Capella
    p_cap = (cx + r_dec, y_dec)
    c.segment((cx, cy), p_cap, color="crimson", width=2.0)
    c.point(p_cap[0], p_cap[1], label="Capella", color="crimson", r=5.2, offset=(12, -6), anchor="start", avoid_collisions=False, label_size=10.0, label_color="crimson")
    c.angle_arc((cx, cy), (cx + R, cy), p_cap, r=46.0, label="\\delta = 45.98^\\circ", color="crimson", label_size=9.4, label_radius_factor=1.65)
    c.right_angle((cx, y_dec), (cx + r_dec, y_dec), (cx, cy), size=11.0, color="blue")

    c.label(cx, cy + R + 32.0, "Angular sky speed along parallel of declination: ω_{sky} = ω_⊕ cos δ", color="muted", size=9.2, italic=True, anchor="middle")

    info_card(
        c, 474.0, 34.0, 304.0,
        "Star-Drift TFOV Solution",
        [
            ("Sidereal Rotation Rate", "\\omega_\\oplus = 15.041''/\\mathrm{s}"),
            ("Drift Time (2m 30s)", "\\Delta t = 150\\,\\mathrm{s}"),
            ("Declination Factor", "\\cos(45.98^\\circ) = 0.6949"),
            ("True Field of View", "\\mathrm{TFOV} = \\omega_\\oplus\\,\\Delta t\\cos\\delta = 1568''"),
            ("Convert to Arcminutes", "26.13' \\approx 26.5' \\implies \\mathrm{Answer: (b)}"),
        ],
        row_h=58.0,
        eq_size=10.6,
    )
    return c


def fr2015_q5_6_desc() -> GGBCanvas:
    """2015 FR Q5-6 Desc: Neutral Optics2D lens + smartphone CCD focal-plane layout."""
    c = GGBCanvas(620, 380, theme="ggb_match", title="2015 FR Q5-6 Setup")
    c.label(310.0, 28.0, "Telescope Lens (f = 20 mm, D = 10 mm) & Smartphone CCD", color="black", size=12.2, bold=True, anchor="middle")

    ay = 204.0
    lx = 240.0
    fx = 440.0  # f = 200 px (10 px / mm -> D = 100 px, CCD L = 40 px)
    opt = Optics2D(c, x0=56.0, x1=530.0, axis_y=ay)
    opt.draw_thin_lens(lx, half_h=56.0, f=200.0, label="Objective (D = 10 mm)", color="blue")

    # Parallel on-axis bundle focusing to center of CCD
    for dy in [-40.0, 40.0]:
        c.segment((66.0, ay + dy), (lx, ay + dy), color="teal", width=1.6)
        c.segment((lx, ay + dy), (fx, ay), color="teal", width=1.6)

    # CCD sensor bar at focal plane
    c.segment((fx, ay - 24.0), (fx, ay + 24.0), color="crimson", width=4.0)
    multiline_label(c, fx + 12.0, ay - 62.0, ["Smartphone CCD", "4.0 × 4.0 mm", "1024 × 1024 px"], line_h=14.0, color="crimson", size=9.6, bold=True, anchor="start")

    # Focal length dimension
    c.vector((lx, ay + 84.0), (fx, ay + 84.0), color="ink", width=1.6, double_arrow=True, label="f = 20 mm", label_offset=(0, 18), label_size=10.4)
    c.label(310.0, 358.0, "Find angular field of view (Q5) and pixel plate scale (Q6)", color="muted", size=9.8, italic=True, anchor="middle")
    return c


def fr2015_q5_6_sol() -> GGBCanvas:
    """2015 FR Q5-6 Sol: Exact focal-plane FOV ray triangle (11.42 deg) & 40"/px plate scale."""
    c = GGBCanvas(800, 440, theme="ggb_match", title="2015 FR Q5-6 Solution")
    c.label(242.0, 28.0, "Focal-Plane Angular FOV & Pixel Plate Scale (f = 20 mm)", color="black", size=12.0, bold=True, anchor="middle")

    ay = 186.0
    lx = 220.0
    f_px = 180.0
    fx = lx + f_px
    half_ccd = 44.0  # Magnified vertical scale for clear angle readability (annotated true 2.0 mm)

    opt = Optics2D(c, x0=28.0, x1=444.0, axis_y=ay)
    opt.draw_thin_lens(lx, half_h=72.0, f=f_px, label="Lens", color="blue")

    # Chief rays from +/- FOV/2 passing straight through optical center to CCD edges!
    p_top = (fx, ay - half_ccd)
    p_bot = (fx, ay + half_ccd)
    slope = half_ccd / f_px
    c.segment((lx - 148.0, ay + 148.0 * slope), p_top, color="crimson", width=2.2)
    c.segment((lx - 148.0, ay - 148.0 * slope), p_bot, color="crimson", width=2.2)

    # Shaded FOV cone
    c.polygon([(lx, ay), p_top, p_bot], stroke="none", fill="crimson", fill_opacity=0.10, layer="fills")
    c.angle_arc((lx, ay), p_bot, p_top, r=64.0, label="\\mathrm{FOV}", color="crimson", label_size=10.2, label_radius_factor=1.38)
    c.right_angle((fx, ay), (lx, ay), p_top, size=11.0, color="ink")

    # CCD sensor bar
    c.segment(p_top, p_bot, color="teal", width=4.2)
    c.label(fx + 8.0, ay - 56.0, "L = 4.0 mm", color="teal", size=9.6, bold=True, anchor="start")
    c.label(fx + 8.0, ay - 41.0, "(1024 px)", color="teal", size=9.0, anchor="start")

    c.vector((lx, ay + 86.0), (fx, ay + 86.0), color="ink", width=1.6, double_arrow=True, label="f = 20 mm", label_offset=(0, 18), label_size=10.2)

    # Magnified CCD pixel grid inset at bottom-left
    draw_box(c, 50.0, 316.0, 392.0, 96.0)
    c.label(246.0, 336.0, "CCD Pixel Grid Inset (1024 × 1024 pixels across 4.0 mm)", color="black", size=10.2, bold=True, anchor="middle")
    gx0, gy0, cell = 72.0, 350.0, 16.0
    for i in range(6):
        c.segment((gx0 + i * cell, gy0), (gx0 + i * cell, gy0 + 3 * cell), color="teal", width=1.1)
    for j in range(4):
        c.segment((gx0, gy0 + j * cell), (gx0 + 5 * cell, gy0 + j * cell), color="teal", width=1.1)
    c.polygon([(gx0, gy0), (gx0 + cell, gy0), (gx0 + cell, gy0 + cell), (gx0, gy0 + cell)], stroke="crimson", fill="crimson", fill_opacity=0.25, width=1.5)
    multiline_label(
        c, 174.0, 362.0,
        ["1 pixel = 4.0 mm / 1024 = 3.91 μm", "Plate scale = 11.42° × 3600″ / 1024 = 40.15″/px"],
        line_h=18.0, color="ink", size=9.8, anchor="start",
    )

    info_card(
        c, 474.0, 34.0, 304.0,
        "FOV & Plate Scale Results",
        [
            ("Exact Angular FOV (Q5)", "\\mathrm{FOV} = 2\\arctan(L / 2f)"),
            ("Substitute L = 4 mm, f = 20 mm", "2\\arctan(0.1) = 11.42^\\circ \\approx 10^\\circ"),
            ("Total Span in Arcseconds", "11.42^\\circ \\times 3600'' = 41,112''"),
            ("Pixel Plate Scale (Q6)", "41,112'' / 1024 = 40.15''/\\mathrm{px}"),
            ("Correct Options", "\\mathrm{Q5: (c)} 10^\\circ,\\quad \\mathrm{Q6: (b)} 40''/\\mathrm{px}"),
        ],
        row_h=58.0,
        eq_size=10.6,
    )
    return c


def fr2015_q10_sol() -> GGBCanvas:
    """2015 FR Q10: 5:1 Binary Star Barycenter Circular Orbits."""
    c = GGBCanvas(800, 440, theme="ggb_match", title="2015 FR Q10 Solution")
    c.label(238.0, 28.0, "Circular Binary Barycentric Orbits (M_A = 5 M⊙, M_B = 1 M⊙)", color="black", size=12.0, bold=True, anchor="middle")

    cx, cy = 238.0, 232.0
    rA = 28.0
    rB = 5.0 * rA  # Exact 5:1 scale = 140.0 px!

    c.circle(cx, cy, rB, stroke="blue", width=2.0)
    c.circle(cx, cy, rA, stroke="crimson", width=2.2)

    # Line connecting stars through CM at angle 22 deg
    ang = math.radians(22.0)
    pB = (cx + rB * math.cos(ang), cy - rB * math.sin(ang))
    pA = (cx - rA * math.cos(ang), cy + rA * math.sin(ang))
    c.segment(pA, pB, color="ink", width=1.8, dash="5,4")

    # Center of mass cross
    c.point(cx, cy, label="CM", color="black", r=4.6, offset=(6, 18), anchor="start", avoid_collisions=False, label_size=10.2)

    # Stars
    c.body(pA[0], pA[1], 11.0, kind="star", label="Star A (5 M⊙)", label_offset=(-18, 22))
    c.point(pB[0], pB[1], label="Star B (1 M⊙)", color="blue", r=6.2, offset=(10, -14), anchor="start", avoid_collisions=False, label_size=10.0, label_color="blue")

    # Tangential velocity vectors (v_B = 5 v_A, CCW)
    c.vector(pB, (pB[0] - 58.0 * math.sin(ang), pB[1] - 58.0 * math.cos(ang)), color="blue", width=2.2, label="v_B", label_offset=(10, 0), math_label=True, label_size=10.4)
    c.vector(pA, (pA[0] + 22.0 * math.sin(ang), pA[1] + 22.0 * math.cos(ang)), color="crimson", width=2.0, label="v_A", label_offset=(12, 6), math_label=True, label_size=10.2)

    # Radial labels along connecting rod
    c.label(cx + 0.52 * rB * math.cos(ang), cy - 0.52 * rB * math.sin(ang) - 12.0, "r_B = 5 r_A", color="blue", size=10.6, math=True, anchor="middle")
    c.label(cx - 0.55 * rA * math.cos(ang) - 8.0, cy + 0.55 * rA * math.sin(ang) - 12.0, "r_A", color="crimson", size=10.4, math=True, anchor="end")

    c.label(238.0, 404.0, "Exact 5:1 radius scaling — heavier Star A orbits 5× closer to CM", color="muted", size=9.4, italic=True, anchor="middle")

    info_card(
        c, 474.0, 34.0, 304.0,
        "Barycenter Balance",
        [
            ("Component Masses", "M_A = 5\\,M_\\odot,\\quad M_B = 1\\,M_\\odot"),
            ("Center-of-Mass Definition", "M_A\\,r_A = M_B\\,r_B"),
            ("Barycentric Radius Ratio", "r_B / r_A = M_A / M_B = 5"),
            ("Physical Meaning", "\\text{Star A is 5}\\times\\text{ closer to CM than Star B}"),
            ("Correct Option", "r_B / r_A = 5 \\implies \\mathrm{Answer: (c)}"),
        ],
        row_h=58.0,
        eq_size=10.8,
    )
    return c


def fr2015_q17_sol() -> GGBCanvas:
    """2015 FR Q17: FLRW Vacuum Dark Energy Density Evolution vs Matter & Radiation."""
    c = GGBCanvas(800, 440, theme="ggb_match", title="2015 FR Q17 Solution")
    c.label(250.0, 26.0, "Cosmological Energy Densities vs Scale Factor a", color="black", size=12.4, bold=True, anchor="middle")

    p = Plot2D(
        c,
        rect=(78.0, 58.0, 382.0, 310.0),
        xlim=(-3.4, 0.2),
        ylim=(-30.8, -16.0),
        xlabel="log₁₀(Scale Factor a)",
        ylabel="log₁₀(ρ / g cm⁻³)",
        xticks=[-3, -2, -1, 0],
        yticks=[-30, -27, -24, -21, -18],
        xfmt="{:.0f}",
        yfmt="{:.0f}",
    )

    log_a = np.linspace(-3.35, 0.12, 220)
    rho_lam0 = 6.7e-30
    rho_m0 = 2.9e-30
    rho_r0 = 9.0e-34

    y_lam = np.full_like(log_a, math.log10(rho_lam0))
    y_m = math.log10(rho_m0) - 3.0 * log_a
    y_r = math.log10(rho_r0) - 4.0 * log_a

    p.curve(log_a, y_r, color="amber", width=2.0, dash="5,4")
    p.curve(log_a, y_m, color="blue", width=2.3)
    p.curve(log_a, y_lam, color="crimson", width=2.8)

    # Mark CMB emission (z = 1100 -> log10(a) = -3.04) and Today (a = 1 -> 0)
    log_a_cmb = -math.log10(1101.0)
    p.vline(log_a_cmb, color="teal", dash="4,3", width=1.6, label="CMB (z=1100)", label_y_frac=0.12, anchor="start", dx=6.0)
    p.vline(0.0, color="muted", dash="4,3", width=1.4, label="Today", label_y_frac=0.12, anchor="end", dx=-6.0)

    p.marker(log_a_cmb, math.log10(rho_lam0), color="crimson", r=5.0)
    p.marker(0.0, math.log10(rho_lam0), color="crimson", r=5.0)

    c.label(p.tx(-1.65), p.ty(-28.4), "Dark Energy ρ_Λ ∝ a⁰ (const)", color="crimson", size=9.6, bold=True, anchor="middle")
    c.label(p.tx(-1.85), p.ty(-22.2), "Matter ρ_m ∝ a⁻³", color="blue", size=9.4, bold=True, anchor="start")
    c.label(p.tx(-2.65), p.ty(-20.4), "Radiation ρ_r ∝ a⁻⁴", color="amber", size=9.2, anchor="start")

    info_card(
        c, 480.0, 34.0, 300.0,
        "FLRW Fluid Scaling",
        [
            ("Fluid Equation Scaling", "\\rho(a) \\propto a^{-3(1 + w)}"),
            ("Vacuum Energy (Λ)", "w = -1 \\implies \\rho_\\Lambda \\propto a^0 = \\mathrm{const}"),
            ("Matter vs Radiation", "\\rho_m \\propto a^{-3},\\quad \\rho_r \\propto a^{-4}"),
            ("Ratio from CMB to Today", "\\rho_\\Lambda(t_{\\mathrm{CMB}}) / \\rho_\\Lambda(t_0) = 1"),
            ("Correct Option", "\\text{Ratio} = 1 \\implies \\mathrm{Answer: (c)}"),
        ],
        row_h=58.0,
        eq_size=10.6,
    )
    return c


def fr2015_q20_sol() -> GGBCanvas:
    """2015 FR Q20: H-Alpha Doppler Shift (656.3 -> 662.5 nm) & Sign Convention."""
    c = GGBCanvas(800, 440, theme="ggb_match", title="2015 FR Q20 Solution")
    c.label(248.0, 28.0, "H-α Spectral Redshift & Radial Velocity Sign Convention", color="black", size=12.0, bold=True, anchor="middle")

    # Top spectrum strip (650 nm to 668 nm)
    x0, x1 = 56.0, 442.0
    def l2x(lam: float) -> float:
        return x0 + (lam - 650.0) / 18.0 * (x1 - x0)

    # Rest laboratory bar
    draw_box(c, x0, 68.0, x1 - x0, 56.0, stroke="ink", fill="card_fill", width=1.4)
    c.label(x0, 58.0, "Laboratory Rest Frame", color="ink", size=10.0, bold=True, anchor="start")
    x_rest = l2x(656.3)
    c.segment((x_rest, 68.0), (x_rest, 124.0), color="teal", width=3.4)
    c.label(x_rest, 138.0, "λ₀ = 656.3 nm", color="teal", size=9.6, bold=True, anchor="middle")

    # Observed stellar bar
    draw_box(c, x0, 174.0, x1 - x0, 56.0, stroke="ink", fill="card_fill", width=1.4)
    c.label(x0, 164.0, "Observed Stellar Spectrum (Redshifted)", color="crimson", size=10.0, bold=True, anchor="start")
    x_obs = l2x(662.5)
    c.dashed((x_rest, 174.0), (x_rest, 230.0), color="teal", width=1.6, dash="4,3")
    c.segment((x_obs, 174.0), (x_obs, 230.0), color="crimson", width=3.4)
    c.label(x_obs, 246.0, "λ_{obs} = 662.5 nm", color="crimson", size=9.6, bold=True, anchor="middle")

    # Shift arrow
    c.vector((x_rest + 2.0, 202.0), (x_obs - 2.0, 202.0), color="crimson", width=2.4, label="Δλ = +6.2 nm", label_offset=(0, -14), label_size=9.8)

    # Wavelength axis ticks
    c.segment((x0, 268.0), (x1, 268.0), color="ink", width=1.4)
    for lam in [650, 654, 658, 662, 666]:
        xx = l2x(lam)
        c.segment((xx, 264.0), (xx, 272.0), color="ink", width=1.2)
        c.label(xx, 286.0, f"{lam} nm", color="muted", size=9.0, anchor="middle")

    # Bottom physical diagram: Earth & receding star
    draw_box(c, 56.0, 310.0, 386.0, 96.0)
    c.point(106.0, 358.0, label="Earth", color="blue", r=6.0, offset=(0, 22), anchor="middle", avoid_collisions=False, label_size=10.0, label_color="blue")
    c.body(300.0, 358.0, 10.0, kind="star", label="Star", label_offset=(0, 24))
    c.vector((314.0, 358.0), (416.0, 358.0), color="crimson", width=2.6, label="Receding (2.83×10⁶ m/s)", label_offset=(0, -16), label_size=9.4)
    # Stretched wave hint between star and Earth
    wx = np.linspace(124.0, 280.0, 80)
    wy = 358.0 + 7.0 * np.sin(2.0 * math.pi * (wx - 124.0) / 26.0)
    c.polyline(list(zip(wx, wy)), stroke="crimson", width=1.6)

    info_card(
        c, 474.0, 34.0, 304.0,
        "Doppler Velocity & Sign Note",
        [
            ("Wavelength Shift (z ≪ 1)", "\\Delta\\lambda = 662.5 - 656.3 = +6.2\\,\\mathrm{nm}"),
            ("Fractional Shift", "\\Delta\\lambda / \\lambda_0 = 9.447 \\times 10^{-3}"),
            ("Radial Speed |v_r| = c Δλ/λ₀", "|v_r| = 2.832 \\times 10^6\\,\\mathrm{m/s}"),
            ("Sign Convention Note", "\\text{IAU: }+2.83\\times10^6;\\; \\text{2015 Key: }-2.83\\times10^6"),
            ("Official Key", "\\mathrm{Answer: (b)} (\\mathrm{IAU convention: (a)})"),
        ],
        row_h=58.0,
        eq_size=10.2,
    )
    return c


def fr2015_q22_sol() -> GGBCanvas:
    """2015 FR Q22: Exoplanet Radial Velocity Sinusoid (K = 32 m/s, P = 9.2 d)."""
    c = GGBCanvas(800, 440, theme="ggb_match", title="2015 FR Q22 Solution")
    c.label(248.0, 26.0, "Host-Star Radial Velocity Curve (P = 9.2 d, K = 32 m/s)", color="black", size=12.0, bold=True, anchor="middle")

    p = Plot2D(
        c,
        rect=(74.0, 56.0, 386.0, 224.0),
        xlim=(0.0, 18.4),
        ylim=(-42.0, 44.0),
        xlabel="Time t (days)",
        ylabel="Radial Velocity v_r (m/s)",
        xticks=[0.0, 4.6, 9.2, 13.8, 18.4],
        yticks=[-32, 0, 32],
        xfmt="{:.1f}",
        yfmt="{:.0f}",
    )
    ts = np.linspace(0.0, 18.4, 240)
    vr = 32.0 * np.sin(2.0 * math.pi * ts / 9.2)
    p.hline(0.0, color="muted", dash="4,3", width=1.2)
    p.hline(32.0, color="crimson", dash="3,3", width=1.2)
    p.curve(ts, vr, color="blue", width=2.4)

    # Mark amplitude K and period P
    p.marker(2.3, 32.0, color="crimson", r=4.6)
    p.marker(11.5, 32.0, color="crimson", r=4.6)
    c.vector((p.tx(2.3), p.ty(0.0)), (p.tx(2.3), p.ty(32.0)), color="crimson", width=2.0, double_arrow=True, label="K = 32 m/s", label_offset=(36, 0), label_size=9.4)
    c.vector((p.tx(2.3), p.ty(35.0)), (p.tx(11.5), p.ty(35.0)), color="teal", width=1.8, double_arrow=True, label="P = 9.2 d", label_offset=(0, 14), label_size=9.6)

    # Bottom barycentric momentum inset
    draw_box(c, 74.0, 326.0, 386.0, 86.0)
    c.label(267.0, 344.0, "Barycentric Momentum Balance (m_p v_p = M_* v_*)", color="black", size=10.2, bold=True, anchor="middle")
    bx, by = 186.0, 382.0
    c.body(bx - 16.0, by, 9.0, kind="sun", label="M_* = 1.2 M⊙", label_offset=(-18, -16))
    c.point(bx, by, label="CM", color="black", r=3.5, offset=(0, 14), anchor="middle", avoid_collisions=False, label_size=8.6)
    c.point(bx + 160.0, by, label="m_p (a = 0.091 AU)", color="blue", r=5.0, offset=(0, -14), anchor="middle", avoid_collisions=False, label_size=9.0, label_color="blue")
    c.segment((bx - 16.0, by), (bx + 160.0, by), color="ink", width=1.4, dash="4,3")
    c.vector((bx + 160.0, by), (bx + 160.0, by + 22.0), color="blue", width=1.8, label="v_p = 108 km/s", label_offset=(48, 4), label_size=8.8)

    info_card(
        c, 480.0, 34.0, 300.0,
        "Minimum Companion Mass",
        [
            ("Semi-Major Axis (Kepler III)", "a = (G M_* P^2 / 4\\pi^2)^{1/3} = 0.0913\\,\\mathrm{AU}"),
            ("Planet Circular Speed", "v_p = 2\\pi a / P = 1.080 \\times 10^5\\,\\mathrm{m/s}"),
            ("Momentum Conservation", "m_p \\sin i = M_*\\,(K / v_p)"),
            ("Minimum Mass (sin i = 1)", "m_p \\sin i = 7.07 \\times 10^{26}\\,\\mathrm{kg}"),
            ("Closest Option (~0.37 M_J)", "7.5 \\times 10^{26}\\,\\mathrm{kg} \\implies \\mathrm{Answer: (a)}"),
        ],
        row_h=58.0,
        eq_size=10.3,
    )
    return c


def fr2015_q23_desc() -> GGBCanvas:
    """2015 FR Q23 Desc: Neutral Earth (1.0 AU) to Venus (0.7 AU) Hohmann Transfer."""
    c = GGBCanvas(620, 400, theme="ggb_match", title="2015 FR Q23 Setup")
    c.label(310.0, 28.0, "Inward Hohmann Transfer Orbit: Earth (1.0 AU) → Venus (0.7 AU)", color="black", size=12.0, bold=True, anchor="middle")

    sx, sy = 310.0, 214.0
    sc = 152.0  # px per AU
    rE = 1.0 * sc
    rV = 0.7 * sc

    c.circle(sx, sy, rE, stroke="blue", width=2.0)
    c.circle(sx, sy, rV, stroke="amber", width=2.0)

    # Exact Hohmann ellipse: r_a = 1.0 AU (right, nu=pi), r_p = 0.7 AU (left, nu=0) -> omega_deg = 180
    a_t = 0.85 * sc
    e_t = (1.0 - 0.7) / (1.0 + 0.7)
    orb = Orbit2D(c, fx=sx, fy=sy, a=a_t, e=e_t, omega_deg=180.0)
    orb.draw(stroke="teal", width=2.4, dash="6,4", nu_range=(math.pi, 2.0 * math.pi))

    c.body(sx, sy, 13.0, kind="sun", label="Sun", label_offset=(0, 24))
    c.point(sx + rE, sy, label="Earth (Launch)", color="blue", r=5.6, offset=(12, 4), anchor="start", avoid_collisions=False, label_size=10.0, label_color="blue")
    c.point(sx - rV, sy, label="Arrival (0.7 AU)", color="amber", r=5.6, offset=(-12, 4), anchor="end", avoid_collisions=False, label_size=10.0, label_color="amber")
    c.label(sx, sy - rE - 12.0, "Transfer half-ellipse (a_t = 0.85 AU)", color="teal", size=10.0, math=True, anchor="middle")
    c.label(310.0, 384.0, "Both planets orbit counterclockwise; find required Venus phase configuration", color="muted", size=9.6, italic=True, anchor="middle")
    return c


def fr2015_q23_sol() -> GGBCanvas:
    """2015 FR Q23 Sol: Exact Earth->Venus Hohmann phase angle (Delta theta_V = 240.9 deg, phi = 299.2 deg)."""
    c = GGBCanvas(800, 440, theme="ggb_match", title="2015 FR Q23 Solution")
    c.label(238.0, 28.0, "Earth → Venus Hohmann Transfer & Phase Angle Geometry", color="black", size=12.0, bold=True, anchor="middle")

    sx, sy = 238.0, 228.0
    sc = 154.0
    rE = 1.0 * sc
    rV = 0.7 * sc

    c.circle(sx, sy, rE, stroke="blue", width=1.8)
    c.circle(sx, sy, rV, stroke="amber", width=1.8)

    # Exact Hohmann ellipse: launch at Earth (0 deg = aphelion), arrive at Venus (180 deg = perihelion)
    a_t = 0.85 * sc
    e_t = 0.15 / 0.85
    orb = Orbit2D(c, fx=sx, fy=sy, a=a_t, e=e_t, omega_deg=180.0)
    orb.draw(stroke="teal", width=2.5, dash="6,4", nu_range=(math.pi, 2.0 * math.pi))

    # Venus launch position: 180 - 240.85 = -60.85 deg = 299.15 deg CCW from Earth!
    dtheta_V = 360.0 * (0.5 * 0.85**1.5) / (0.7**1.5)  # 240.85 deg
    phi_V = 180.0 - dtheta_V  # -60.85 deg (299.15 deg)
    phi_rad = math.radians(phi_V)
    vx0, vy0 = sx + rV * math.cos(phi_rad), sy - rV * math.sin(phi_rad)

    # Highlight Venus CCW travel arc from -60.85 deg to +180 deg (exact 240.85 deg!)
    c.arc(sx, sy, rV, phi_V, 180.0, stroke="crimson", width=3.0, arrow_end=True)

    # Rays from Sun
    c.dashed((sx, sy), (sx + rE, sy), color="blue", width=1.4, dash="4,3")
    c.dashed((sx, sy), (sx - rV, sy), color="muted", width=1.3, dash="4,3")
    c.segment((sx, sy), (vx0, vy0), color="amber", width=1.8)

    # Mark -60.85 deg trailing angle between Earth and Venus at launch
    c.angle_arc((sx, sy), (vx0, vy0), (sx + rE, sy), r=44.0, label="60.8^\\circ", color="amber", label_size=9.4, label_radius_factor=1.55)

    c.body(sx, sy, 12.0, kind="sun", label="Sun", label_offset=(-18, -14))
    c.point(sx + rE, sy, label="Earth (t=0)", color="blue", r=5.4, offset=(0, -16), anchor="middle", avoid_collisions=False, label_size=9.4, label_color="blue")
    c.point(vx0, vy0, label="Venus (t=0)", color="amber", r=5.4, offset=(12, 8), anchor="start", avoid_collisions=False, label_size=9.4, label_color="amber")
    c.point(sx - rV, sy, label="Arrival (t_t)", color="teal", r=5.4, offset=(-10, -14), anchor="end", avoid_collisions=False, label_size=9.4, label_color="teal")

    c.label(sx + 78.0, sy - 102.0, "Δθ_V = 240.9°", color="crimson", size=10.0, bold=True, anchor="start")
    c.label(238.0, 408.0, "Venus sweeps 240.9° CCW during transfer (starts 60.8° behind Earth = 299.2° CCW)", color="muted", size=9.0, italic=True, anchor="middle")

    info_card(
        c, 474.0, 34.0, 304.0,
        "Hohmann Phase & Key Note",
        [
            ("Transfer Semi-Major Axis", "a_t = (1.0 + 0.7)/2 = 0.85\\,\\mathrm{AU}"),
            ("Transfer Half-Period", "t_t = 0.5\\,a_t^{3/2} = 0.3918\\,\\mathrm{yr}"),
            ("Venus Sweep (P_V = 0.5857 yr)", "\\Delta\\theta_V = 360^\\circ(t_t / P_V) = 240.9^\\circ"),
            ("Exact CCW Launch Phase", "\\phi = (180^\\circ - 240.9^\\circ) \\equiv 299.2^\\circ"),
            ("Official 2015 Key", "\\mathrm{Answer: (d)} 241^\\circ (=\\Delta\\theta_V)"),
        ],
        row_h=58.0,
        eq_size=10.4,
    )
    return c


def fr2015_q24_sol() -> GGBCanvas:
    """2015 FR Q24: Blackbody Equilibrium Temperature Curve T_{eq}(a) Pinpointing Mars (212 K)."""
    c = GGBCanvas(800, 440, theme="ggb_match", title="2015 FR Q24 Solution")
    c.label(250.0, 26.0, "Planetary Radiative Equilibrium T_{eq}(a) & Mars Solution", color="black", size=12.0, bold=True, anchor="middle")

    p = Plot2D(
        c,
        rect=(72.0, 56.0, 386.0, 250.0),
        xlim=(0.3, 2.2),
        ylim=(140.0, 480.0),
        xlabel="Semi-Major Axis a (AU)",
        ylabel="Equilibrium Temp T_{eq} (K)",
        xticks=[0.5, 1.0, 1.5, 2.0],
        yticks=[150, 250, 350, 450],
        xfmt="{:.1f}",
        yfmt="{:.0f}",
    )

    a_arr = np.linspace(0.38, 2.15, 200)
    T0 = 5772.0 * math.sqrt(6.957e8 / (2.0 * 1.495978707e11))  # 278.48 K
    T_A0 = T0 / np.sqrt(a_arr)
    T_mars_curve = T0 * (0.75 ** 0.25) / np.sqrt(a_arr)
    T_mars = T0 * (0.75 ** 0.25) / math.sqrt(1.5)  # 211.5 K

    p.curve(a_arr, T_A0, color="muted", width=1.8, dash="5,4")
    p.curve(a_arr, T_mars_curve, color="rust", width=2.6)
    p.vline(1.5, color="rust", dash="4,3", width=1.4)
    p.hline(T_mars, color="rust", dash="4,3", width=1.4)
    p.marker(1.5, T_mars, label="Mars (1.5 AU, 212 K)", color="crimson", r=5.4, offset=(10, -14), label_size=9.4)
    p.marker(1.0, T0 * (0.70 ** 0.25), label="Earth (A=0.3)", color="blue", r=4.2, offset=(10, 14), label_size=8.8)

    c.label(p.tx(0.76), p.ty(366.0), "A = 0 (blackbody)", color="muted", size=9.0, anchor="start")
    c.label(p.tx(0.46), p.ty(330.0), "A = 0.25", color="rust", size=9.4, bold=True, anchor="start")

    # Radiative balance schematic inset at bottom-left
    draw_box(c, 72.0, 344.0, 386.0, 72.0)
    c.label(265.0, 362.0, "Spherical Flux Balance: Absorbed (πR²) = Emitted (4πR²)", color="black", size=9.8, bold=True, anchor="middle")
    c.circle(152.0, 392.0, 16.0, stroke="rust", fill="rust", width=1.8, fill_opacity=0.20)
    for dy in [-10.0, 0.0, 10.0]:
        c.vector((94.0, 392.0 + dy), (132.0, 392.0 + dy), color="gold", width=1.8)
    c.label(198.0, 396.0, "(1 - A)\\,\\pi R^2 F_\\odot(a) = 4\\pi R^2 \\sigma T_{\\mathrm{eq}}^4", color="ink", size=10.2, math=True, anchor="start")

    info_card(
        c, 480.0, 34.0, 300.0,
        "Mars Blackbody Temperature",
        [
            ("Equilibrium Formula", "T_{\\mathrm{eq}} = T_\\odot\\sqrt{R_\\odot / 2a}\\,(1 - A)^{1/4}"),
            ("Albedo Factor (A = 0.25)", "(1 - 0.25)^{1/4} = 0.9306"),
            ("Solar Distance Factor (1.5 AU)", "\\sqrt{R_\\odot / (3\\,\\mathrm{AU})} = 0.03937"),
            ("Computed Temperature", "T_{\\mathrm{eq}} = 5772(0.03937)(0.9306) = 211.5\\,\\mathrm{K}"),
            ("Correct Option", "T_{\\mathrm{eq}} \\approx 212\\,\\mathrm{K} \\implies \\mathrm{Answer: (b)}"),
        ],
        row_h=58.0,
        eq_size=10.3,
    )
    return c


def fr2015_q25_sol() -> GGBCanvas:
    """2015 FR Q25: Earth Satellite Vis-Viva Ellipse (h = 300 km, v = 8.3 km/s -> a = 7900 km)."""
    c = GGBCanvas(800, 440, theme="ggb_match", title="2015 FR Q25 Solution")
    c.label(238.0, 28.0, "Earth Satellite Orbit via Vis-Viva Equation (a = 7876 km)", color="black", size=12.0, bold=True, anchor="middle")

    # Exact scaled ellipse assuming perigee at r_p = 6671 km (valid minimum-e orbit with r=6671, a=7876 -> e = 0.1530, r_a = 9081 km)
    sc = 18.0 / 1000.0  # px per km -> R_E = 114.7 px, r_p = 120.1 px, a = 141.8 px, r_a = 163.5 px
    R_E = 6371.0 * sc
    r_p = 6671.0 * sc
    a_px = 7876.0 * sc
    e_val = (7876.0 - 6671.0) / 7876.0  # 0.1530

    cx = 236.0
    cy = 230.0
    fx = cx + a_px * e_val  # Earth at right focus -> perigee on right!
    fy = cy

    # Circular reference orbit at r = 6671 km
    c.circle(fx, fy, r_p, stroke="muted", width=1.4, dash="4,4")
    # Exact satellite ellipse
    orb = Orbit2D(c, fx=fx, fy=fy, a=a_px, e=e_val, omega_deg=0.0)
    orb.draw(stroke="blue", width=2.5)

    # Earth disk at true focus
    c.circle(fx, fy, R_E, stroke="teal", fill="sky", width=1.8, fill_opacity=0.22)
    c.point(fx, fy, label="Earth center", color="teal", r=3.8, offset=(-10, 16), anchor="end", avoid_collisions=False, label_size=9.2, label_color="teal")

    px, py = orb.periapsis()
    ax, ay = orb.apoapsis()
    c.dashed((ax - 10.0, cy), (px + 14.0, cy), color="muted", width=1.3, dash="4,3")
    c.point(px, py, label="Satellite", color="crimson", r=5.4, offset=(12, 16), anchor="start", avoid_collisions=False, label_size=9.8, label_color="crimson")
    c.vector((px, py), (px, py - 68.0), color="crimson", width=2.4, label="v = 8.3 km/s", label_offset=(12, -26), label_size=9.6)

    # Annotate semi-major axis a along top
    c.vector((cx, cy - a_px * math.sqrt(1 - e_val**2) - 20.0), (px, cy - a_px * math.sqrt(1 - e_val**2) - 20.0), color="blue", width=1.8, double_arrow=True, label="a = 7876 km", label_offset=(0, -12), label_size=9.8)
    c.label(cx - 86.0, cy + 126.0, "Circular orbit (v_c = 7.73 km/s)", color="muted", size=8.8, anchor="middle")
    c.label(238.0, 410.0, "Since v = 8.3 > 7.73 km/s, semi-major axis a = 7876 km exceeds r = 6671 km", color="muted", size=9.0, italic=True, anchor="middle")

    info_card(
        c, 474.0, 34.0, 304.0,
        "Vis-Viva Semi-Major Axis",
        [
            ("Geocentric Radius (h = 300 km)", "r = 6371 + 300 = 6671\\,\\mathrm{km}"),
            ("Earth Parameter μ = GM_⊕", "\\mu = 3.986 \\times 10^{14}\\,\\mathrm{m}^3/\\mathrm{s}^2"),
            ("Vis-Viva Rearranged", "1/a = 2/r - v^2/\\mu"),
            ("Numerical Evaluation", "1/a = 1.270 \\times 10^{-7}\\,\\mathrm{m}^{-1}"),
            ("Semi-Major Axis", "a = 7876\\,\\mathrm{km} \\approx 7900\\,\\mathrm{km} \\implies \\mathrm{(d)}"),
        ],
        row_h=58.0,
        eq_size=10.5,
    )
    return c


def fr2015_q26_sol() -> GGBCanvas:
    """2015 FR Q26: Lunar Occultation of Aldebaran Near Dec 25 Full Moon (RA Dial)."""
    c = GGBCanvas(800, 440, theme="ggb_match", title="2015 FR Q26 Solution")
    c.label(238.0, 28.0, "Ecliptic RA Dial — Lunar Occultation (Dec 23–24, 2015)", color="black", size=12.0, bold=True, anchor="middle")

    cx, cy = 238.0, 232.0
    R = 148.0
    c.circle(cx, cy, R, stroke="ink", fill="plane_fill", width=2.0, fill_opacity=0.04)

    def ra_pt(ra_h: float, rad: float) -> tuple[float, float]:
        ang = math.pi / 2.0 + (ra_h / 24.0) * 2.0 * math.pi
        return (cx + rad * math.cos(ang), cy - rad * math.sin(ang))

    for h in range(0, 24, 3):
        c.segment(ra_pt(h, R - 5.0), ra_pt(h, R + 5.0), color="ink", width=1.4)
        lp = ra_pt(h, R + 19.0)
        c.label(lp[0], lp[1] + 4.0, f"{h}h", color="muted", size=9.2, anchor="middle")

    # Sun on Dec 25: RA = 18.27 h; Full Moon on Dec 25: RA = 6.27 h
    p_sun = ra_pt(18.27, R)
    p_full = ra_pt(6.27, R)
    p_m23 = ra_pt(4.95, R)

    c.dashed(p_sun, p_full, color="amber", width=1.6, dash="5,4")
    c.body(p_sun[0], p_sun[1], 10.0, kind="sun")
    c.label(p_sun[0] - 18.0, p_sun[1] - 14.0, "Sun (Dec 25, 18h16m)", color="amber", size=9.2, bold=True, anchor="end")
    c.point(p_full[0], p_full[1], label="Full Moon (6h16m)", color="blue", r=5.4, offset=(-12, 10), anchor="end", avoid_collisions=False, label_size=9.2, label_color="blue")

    # Backtrack arc from Dec 25 (6.27h) to Dec 23-24 (4.95h)
    a_m23 = 90.0 + (4.95 / 24.0) * 360.0
    a_full = 90.0 + (6.27 / 24.0) * 360.0
    c.arc(cx, cy, R - 18.0, a_full, a_m23, stroke="crimson", width=3.0, arrow_end=True)
    c.point(p_m23[0], p_m23[1], color="crimson", r=5.6, avoid_collisions=False)

    # Candidate ecliptic stars
    stars = [
        ("Aldebaran (4h37m)", 4.62, "crimson", (-10, -12), "end"),
        ("Pollux (7h45m)", 7.75, "muted", (-10, 14), "end"),
        ("Regulus (10h08m)", 10.13, "muted", (10, 4), "start"),
        ("Spica (13h25m)", 13.42, "muted", (-8, 14), "end"),
        ("Antares (16h29m)", 16.48, "muted", (10, 12), "start"),
    ]
    for name, ra_h, col, off, anc in stars:
        ps = ra_pt(ra_h, R - 34.0 if col == "muted" else R)
        if col == "muted":
            c.point(ps[0], ps[1], label=name, color=col, r=3.6, offset=off, anchor=anc, avoid_collisions=False, label_size=8.4, label_color="muted")
        else:
            c.point(ps[0], ps[1], label=name, color=col, r=5.4, offset=off, anchor=anc, avoid_collisions=False, label_size=9.6, label_color="crimson")

    c.label(238.0, 412.0, "Backtracking 1.5 days at 0.88 h/day lands Moon directly on Aldebaran", color="muted", size=9.2, italic=True, anchor="middle")

    info_card(
        c, 474.0, 34.0, 304.0,
        "Lunar Occultation Fix",
        [
            ("Sun RA on Dec 25 (4 d post-solstice)", "\\mathrm{RA}_\\odot \\approx 18^{\\mathrm{h}}16^{\\mathrm{m}}"),
            ("Full Moon RA (Opposition)", "\\mathrm{RA}_{\\mathrm{Full}} = \\mathrm{RA}_\\odot - 12^{\\mathrm{h}} = 6^{\\mathrm{h}}16^{\\mathrm{m}}"),
            ("Moon Eastward Sidereal Rate", "24^{\\mathrm{h}} / 27.32\\,\\mathrm{d} = 0.88^{\\mathrm{h}}/\\mathrm{day}"),
            ("Dec 23–24 (−1.5 d Backtrack)", "\\mathrm{RA}_{\\mathrm{Moon}} \\approx 4.95^{\\mathrm{h}},\\; \\delta \\approx +18^\\circ"),
            ("Matched Ecliptic Star", "\\mathrm{Aldebaran}\\; (4^{\\mathrm{h}}37^{\\mathrm{m}}) \\implies \\mathrm{Answer: (a)}"),
        ],
        row_h=58.0,
        eq_size=10.4,
    )
    return c


def fr2015_q29_desc() -> GGBCanvas:
    """2015 FR Q29 Desc: Neutral edge-on (i = 90 deg) exoplanet orbit viewed at 40 ly."""
    c = GGBCanvas(620, 380, theme="ggb_match", title="2015 FR Q29 Setup")
    c.label(310.0, 28.0, "Edge-On Exoplanet Orbit (i = 90°) Viewed From 40 Light-Years", color="black", size=12.0, bold=True, anchor="middle")

    # Left: Edge-on orbit in sky plane (vertical span 2a)
    sx, sy = 152.0, 198.0
    a_px = 96.0
    c.ellipse(sx, sy, 22.0, a_px, stroke="blue", width=2.0, dash="5,4")
    c.segment((sx, sy - a_px), (sx, sy + a_px), color="teal", width=2.4)
    c.body(sx, sy, 11.0, kind="sun", label="Star (5 M⊙)", label_offset=(-42, 4))
    c.point(sx, sy - a_px, label="Max elongation", color="blue", r=5.2, offset=(12, 4), anchor="start", avoid_collisions=False, label_size=9.6, label_color="blue")
    c.point(sx, sy + a_px, color="blue", r=5.2, avoid_collisions=False)

    # Right: Observer on Earth
    ex, ey = 524.0, sy
    c.point(ex, ey, label="Earth", color="crimson", r=6.0, offset=(0, -16), anchor="middle", avoid_collisions=False, label_size=10.4, label_color="crimson")
    c.segment((sx, sy - a_px), (ex, ey), color="crimson", width=1.8)
    c.segment((sx, sy + a_px), (ex, ey), color="crimson", width=1.8)
    c.dashed((sx, sy), (ex, ey), color="muted", width=1.4, dash="4,4")
    c.angle_arc((ex, ey), (sx, sy - a_px), (sx, sy + a_px), r=68.0, label="\\theta_{\\mathrm{diam}}", color="crimson", label_size=10.2, label_radius_factor=1.42)

    c.vector((sx, 330.0), (ex, 330.0), color="ink", width=1.6, double_arrow=True, label="d = 40 ly", label_offset=(0, 18), label_size=10.4)
    c.label(310.0, 366.0, "Orbital period P = 14 yr around 5 M⊙ host star; find projected angular diameter", color="muted", size=9.4, italic=True, anchor="middle")
    return c


def fr2015_q29_sol() -> GGBCanvas:
    """2015 FR Q29 Sol: Projected exoplanet orbit diameter (2a = 19.87 AU at 12.26 pc -> 1.62 arcsec)."""
    c = GGBCanvas(800, 440, theme="ggb_match", title="2015 FR Q29 Solution")
    c.label(244.0, 28.0, "Projected Angular Diameter of Edge-On Orbit (θ = 1.62″)", color="black", size=12.0, bold=True, anchor="middle")

    sx, sy = 128.0, 214.0
    a_px = 104.0
    c.ellipse(sx, sy, 20.0, a_px, stroke="blue", width=1.8, dash="5,4")
    c.segment((sx, sy - a_px), (sx, sy + a_px), color="teal", width=2.8)
    c.body(sx, sy, 10.5, kind="sun", label="5 M⊙", label_offset=(-30, 4))
    c.point(sx, sy - a_px, color="blue", r=5.0, avoid_collisions=False)
    c.point(sx, sy + a_px, color="blue", r=5.0, avoid_collisions=False)

    # Diameter dimension on left
    c.vector((62.0, sy - a_px), (62.0, sy + a_px), color="teal", width=1.8, double_arrow=True)
    multiline_label(c, 52.0, sy - 10.0, ["2a =", "19.87 AU"], line_h=14.0, color="teal", size=9.4, bold=True, anchor="end")

    ex, ey = 434.0, sy
    c.point(ex, ey, label="Earth", color="crimson", r=5.6, offset=(0, -16), anchor="middle", avoid_collisions=False, label_size=10.0, label_color="crimson")
    c.segment((sx, sy - a_px), (ex, ey), color="crimson", width=2.0)
    c.segment((sx, sy + a_px), (ex, ey), color="crimson", width=2.0)
    c.dashed((sx, sy), (ex, ey), color="muted", width=1.3, dash="4,4")
    c.angle_arc((ex, ey), (sx, sy - a_px), (sx, sy + a_px), r=64.0, label="1.62''", color="crimson", label_size=10.4, label_radius_factor=1.42)

    c.vector((sx, 356.0), (ex, 356.0), color="ink", width=1.8, double_arrow=True, label="d = 40 ly = 12.26 pc", label_offset=(0, 18), label_size=10.0)
    c.label(244.0, 408.0, "Edge-on circular orbit projects to a line segment of full diameter 2a", color="muted", size=9.2, italic=True, anchor="middle")

    info_card(
        c, 474.0, 34.0, 304.0,
        "Projected Angular Diameter",
        [
            ("Kepler's 3rd Law (5 M_\\odot, 14 yr)", "a = (M P^2)^{1/3} = 980^{1/3} = 9.933\\,\\mathrm{AU}"),
            ("Physical Orbit Diameter", "D_{\\mathrm{orb}} = 2a = 19.87\\,\\mathrm{AU}"),
            ("Distance in Parsecs", "d = 40 / 3.2616 = 12.264\\,\\mathrm{pc}"),
            ("Angular Diameter", "\\theta = 2a(\\mathrm{AU}) / d(\\mathrm{pc}) = 1.62''"),
            ("Correct Option", "\\theta \\approx 1.6'' \\implies \\mathrm{Answer: (c)}"),
        ],
        row_h=58.0,
        eq_size=10.5,
    )
    return c


def fr2015_q30_sol() -> GGBCanvas:
    """2015 FR Q30: Telescope Aperture to Resolve 0.48 arcsec Exoplanet Orbit at 1000 nm."""
    c = GGBCanvas(800, 440, theme="ggb_match", title="2015 FR Q30 Solution")
    c.label(244.0, 28.0, "Rayleigh Aperture to Resolve Projected Orbit (2 × 0.24″ = 0.48″)", color="black", size=11.8, bold=True, anchor="middle")

    # Top panel: Sky projection (elongation -0.24" to +0.24") -> Telescope D
    sx, sy = 112.0, 152.0
    a_px = 54.0
    c.ellipse(sx, sy, 18.0, a_px, stroke="blue", width=1.8, dash="5,4")
    c.body(sx, sy, 8.5, kind="sun")
    c.point(sx, sy - a_px, label="+a", color="teal", r=4.8, offset=(-14, 4), anchor="end", avoid_collisions=False, label_size=9.4, label_color="teal")
    c.point(sx, sy + a_px, label="−a", color="teal", r=4.8, offset=(-14, 4), anchor="end", avoid_collisions=False, label_size=9.4, label_color="teal")

    tx, ty = 412.0, sy
    c.ellipse(tx, ty, 6.5, 40.0, stroke="blue", fill="sky", width=2.2, fill_opacity=0.25)
    c.label(tx, ty - 52.0, "Aperture D", color="blue", size=10.0, bold=True, anchor="middle")
    c.segment((sx, sy - a_px), (tx, ty), color="crimson", width=1.8)
    c.segment((sx, sy + a_px), (tx, ty), color="crimson", width=1.8)
    c.angle_arc((tx, ty), (sx, sy - a_px), (sx, sy + a_px), r=62.0, label="\\theta = 0.48''", color="crimson", label_size=9.6, label_radius_factor=1.48)

    # Bottom panel: Rayleigh two-source Airy intensity plot
    p = Plot2D(
        c,
        rect=(66.0, 244.0, 378.0, 134.0),
        xlim=(-0.6, 1.08),
        ylim=(0.0, 1.18),
        xlabel="",
        ylabel="Airy I",
        xticks=[-0.48, 0.0, 0.48, 0.96],
        yticks=[0.0, 1.0],
        xfmt="{:.2f}",
        yfmt="{:.0f}",
    )
    c.label(66.0 + 378.0 / 2.0, 244.0 + 134.0 + 44.0, "Angular Position (arcsec)", color="ink", size=11.4, anchor="middle", halo=False)
    from scipy.special import j1 as bessel_j1
    xs = np.linspace(-0.55, 1.03, 240)
    def airy(u: np.ndarray) -> np.ndarray:
        x = 3.83170597 * u / 0.48
        out = np.ones_like(x)
        nz = np.abs(x) > 1e-6
        out[nz] = (2.0 * bessel_j1(x[nz]) / x[nz]) ** 2
        return out
    i1 = airy(xs)
    i2 = airy(xs - 0.48)
    p.curve(xs, i1, color="blue", width=1.8, dash="4,3")
    p.curve(xs, i2, color="teal", width=1.8, dash="4,3")
    p.curve(xs, i1 + i2, color="crimson", width=2.2)
    c.label(p.tx(0.24), p.ty(1.06), "Resolved at θ = 2a = 0.48″", color="crimson", size=9.2, bold=True, anchor="middle")

    info_card(
        c, 474.0, 34.0, 304.0,
        "Rayleigh Orbit Resolution",
        [
            ("Projected Semi-Major Axis", "a_{\\mathrm{ang}} = 0.24''"),
            ("Full Orbit Angular Diameter", "\\theta = 2a_{\\mathrm{ang}} = 0.48''"),
            ("Convert to Radians", "\\theta = 0.48 / 206265 = 2.327 \\times 10^{-6}\\,\\mathrm{rad}"),
            ("Aperture at λ = 1000 nm", "D = 1.22\\,\\lambda / \\theta = 0.524\\,\\mathrm{m}"),
            ("Correct Option", "D \\approx 0.52\\,\\mathrm{m} \\implies \\mathrm{Answer: (b)}"),
        ],
        row_h=58.0,
        eq_size=10.3,
    )
    return c


# ===========================================================================
# 2016 FIRST ROUND (16 SVGs)
# ===========================================================================


def fr2016_q2_desc() -> GGBCanvas:
    """2016 FR Q2 Desc: Neutral elliptical orbit with r_p = 1.50 AU and r_a = 4.50 AU."""
    c = GGBCanvas(620, 380, theme="ggb_match", title="2016 FR Q2 Setup")
    c.label(310.0, 28.0, "Elliptical Planetary Orbit (r_p = 1.50 AU, r_a = 4.50 AU)", color="black", size=12.2, bold=True, anchor="middle")

    sc = 56.0  # px per AU -> a = 168 px, b = 145.5 px, c = 84 px
    a_px = 3.0 * sc
    e_val = 0.50
    cx, cy = 310.0, 194.0
    fx, fy = cx + a_px * e_val, cy

    orb = Orbit2D(c, fx=fx, fy=fy, a=a_px, e=e_val, omega_deg=0.0)
    orb.draw(stroke="blue", width=2.4)
    px, py = orb.periapsis()
    ax, ay = orb.apoapsis()

    c.dashed((ax - 14.0, cy), (px + 14.0, cy), color="muted", width=1.4, dash="5,4")
    c.body(fx, fy, 12.0, kind="sun", label="Host Star", label_offset=(0, 24))
    c.point(px, py, label="Perihelion", color="crimson", r=5.4, offset=(0, -16), anchor="middle", avoid_collisions=False, label_size=9.8, label_color="crimson")
    c.point(ax, ay, label="Aphelion", color="teal", r=5.4, offset=(0, -16), anchor="middle", avoid_collisions=False, label_size=9.8, label_color="teal")

    c.vector((fx, cy + 44.0), (px, cy + 44.0), color="crimson", width=1.8, double_arrow=True, label="1.50 AU", label_offset=(0, 16), label_size=9.8)
    c.vector((ax, cy + 44.0), (fx, cy + 44.0), color="teal", width=1.8, double_arrow=True, label="4.50 AU", label_offset=(0, 16), label_size=9.8)
    c.label(310.0, 366.0, "Host star sits at the true focus (c = ae); find total area enclosed by the orbit", color="muted", size=9.4, italic=True, anchor="middle")
    return c


def fr2016_q2_sol() -> GGBCanvas:
    """2016 FR Q2 Sol: Exact elliptical area pi*a*b = 7.794*pi AU^2 (+ official 6.00*pi erratum)."""
    c = GGBCanvas(800, 440, theme="ggb_match", title="2016 FR Q2 Solution")
    c.label(238.0, 28.0, "Exact Elliptical Orbit Area (a = 3.00 AU, b = 2.60 AU)", color="black", size=12.0, bold=True, anchor="middle")

    sc = 62.0
    a_px = 3.0 * sc
    e_val = 0.50
    b_px = a_px * math.sqrt(1.0 - e_val**2)  # 161.1 px
    cx, cy = 238.0, 224.0
    fx, fy = cx + a_px * e_val, cy

    # Shaded interior of exact ellipse
    c.ellipse(cx, cy, a_px, b_px, stroke="blue", fill="sky", width=2.4, fill_opacity=0.14)
    orb = Orbit2D(c, fx=fx, fy=fy, a=a_px, e=e_val, omega_deg=0.0)
    px, py = orb.periapsis()
    ax, ay = orb.apoapsis()

    # Major & minor axes
    c.dashed((ax, cy), (px, cy), color="muted", width=1.4, dash="5,4")
    c.segment((cx, cy), (cx, cy - b_px), color="purple", width=2.2)
    c.segment((cx, cy), (px, cy), color="blue", width=2.2)
    c.right_angle((cx, cy), (px, cy), (cx, cy - b_px), size=11.0, color="ink")

    c.point(cx, cy, label="O", color="black", r=4.0, offset=(-10, 14), anchor="end", avoid_collisions=False, label_size=9.8)
    c.body(fx, fy, 11.0, kind="sun", label="Star (focus)", label_offset=(0, 22))
    c.point(px, py, color="crimson", r=5.0, avoid_collisions=False)
    c.point(ax, ay, color="teal", r=5.0, avoid_collisions=False)

    # Labels for a, b, c, r_p, r_a
    c.label(cx + 10.0, cy - b_px * 0.56, "b = √(r_p r_a) = 2.60 AU", color="purple", size=9.5, bold=True, anchor="start")
    c.label(cx + a_px * 0.50, cy - 14.0, "a = 3.00 AU", color="blue", size=9.8, bold=True, anchor="middle")
    c.vector((ax, cy + 56.0), (fx, cy + 56.0), color="teal", width=1.6, double_arrow=True, label="r_a = 4.50 AU", label_offset=(0, 16), label_size=9.4)
    c.vector((fx, cy + 56.0), (px, cy + 56.0), color="crimson", width=1.6, double_arrow=True, label="r_p = 1.50 AU", label_offset=(0, 16), label_size=9.4)
    c.label(cx - 94.0, cy - 62.0, "Area = π a b = 7.79π AU²", color="blue", size=9.8, bold=True, anchor="middle")

    info_card(
        c, 474.0, 34.0, 304.0,
        "Ellipse Area & Key Erratum",
        [
            ("Semi-Major Axis", "a = (r_p + r_a)/2 = 3.00\\,\\mathrm{AU}"),
            ("Eccentricity & Focus", "e = (4.5 - 1.5)/6 = 0.50,\\; c = 1.50\\,\\mathrm{AU}"),
            ("Semi-Minor Axis", "b = \\sqrt{r_p r_a} = \\sqrt{6.75} = 2.598\\,\\mathrm{AU}"),
            ("Exact Area Swept per Orbit", "A = \\pi a b = 4.5\\sqrt{3}\\,\\pi = 7.794\\pi\\,\\mathrm{AU}^2"),
            ("Official 2016 Key Note", "\\text{Keyed (a) } 6.00\\pi (\\text{exact} = 7.79\\pi)"),
        ],
        row_h=58.0,
        eq_size=10.4,
    )
    return c


def fr2016_q3_sol() -> GGBCanvas:
    """2016 FR Q3: Exoplanet Transit Light Curve (F_min = 0.982) & Companion Disk Silhouette."""
    c = GGBCanvas(800, 440, theme="ggb_match", title="2016 FR Q3 Solution")
    c.label(248.0, 26.0, "Transit Photometry (ΔF/F = 1.8%) & Scaled Disk Silhouette", color="black", size=12.0, bold=True, anchor="middle")

    # Top panel: Exact Plot2D trapezoidal flat-bottom transit light curve
    p = Plot2D(
        c,
        rect=(74.0, 56.0, 386.0, 210.0),
        xlim=(-1.8, 1.8),
        ylim=(0.974, 1.006),
        xlabel="Orbital Phase (in transit half-widths)",
        ylabel="Normalized Flux F/F₀",
        xticks=[-1.5, -1.0, 0.0, 1.0, 1.5],
        yticks=[0.976, 0.982, 0.990, 1.000],
        xfmt="{:.1f}",
        yfmt="{:.3f}",
    )

    # Exact uniform-disk geometric overlap curve for k = R_p / R_* = sqrt(0.018) = 0.13416
    k = math.sqrt(0.018)
    ds = np.linspace(-1.75, 1.75, 360)
    flux = np.ones_like(ds)
    for i, d_val in enumerate(ds):
        r = abs(d_val)
        if r <= 1.0 - k:
            flux[i] = 1.0 - k * k
        elif r < 1.0 + k:
            c1 = np.clip((r * r + k * k - 1.0) / (2.0 * r * k), -1.0, 1.0)
            c2 = np.clip((r * r + 1.0 - k * k) / (2.0 * r), -1.0, 1.0)
            a_ov = k * k * math.acos(c1) + math.acos(c2) - 0.5 * math.sqrt(max(0.0, (-r + k + 1.0) * (r + k - 1.0) * (r - k + 1.0) * (r + k + 1.0)))
            flux[i] = 1.0 - a_ov / math.pi

    p.hline(1.0, color="muted", dash="4,3", width=1.1)
    p.hline(0.982, color="crimson", dash="4,3", width=1.3)
    p.curve(ds, flux, color="blue", width=2.5)
    c.vector((p.tx(0.0), p.ty(1.000)), (p.tx(0.0), p.ty(0.982)), color="crimson", width=2.0, double_arrow=True, label="ΔF/F = 0.018", label_offset=(48, 0), label_size=9.6)

    # Bottom panel: Scaled disk geometry (R_* = 52 px, R_p = 0.1342 * 52 = 7.0 px!)
    draw_box(c, 74.0, 304.0, 386.0, 114.0)
    sx, sy, rs = 216.0, 362.0, 46.0
    rp = k * rs  # 6.17 px exact!
    c.circle(sx, sy, rs, stroke="amber", fill="gold_fill", width=2.0, fill_opacity=0.35)
    c.dashed((sx - 86.0, sy), (sx + 86.0, sy), color="muted", width=1.3, dash="4,3")
    c.circle(sx + 10.0, sy, rp, stroke="black", fill="ink", width=1.4, fill_opacity=0.88)
    c.label(sx - 56.0, sy - 26.0, "Star R_*", color="amber", size=9.6, bold=True, anchor="end")
    c.vector((sx + 10.0 + rp + 26.0, sy - 24.0), (sx + 10.0 + rp + 2.0, sy - 4.0), color="crimson", width=1.6)
    multiline_label(c, sx + 10.0 + rp + 30.0, sy - 30.0, ["Dark companion", "R_p = 0.134 R_*"], line_h=13.5, color="crimson", size=9.2, bold=True, anchor="start")

    info_card(
        c, 480.0, 34.0, 300.0,
        "Transit Depth Solution",
        [
            ("Minimum Observed Flux", "F_{\\min} / F_0 = 0.982"),
            ("Fractional Transit Depth", "\\Delta F / F_0 = 1 - 0.982 = 0.018"),
            ("Uniform-Disk Area Ratio", "\\Delta F / F_0 = (R_p / R_*)^2"),
            ("Companion Radius Ratio", "R_p / R_* = \\sqrt{0.018} = 0.1342"),
            ("Correct Option", "0.134\\,R_* \\implies \\mathrm{Answer: (b)}"),
        ],
        row_h=58.0,
        eq_size=10.8,
    )
    return c


def fr2016_q4_desc() -> GGBCanvas:
    """2016 FR Q4 Desc: Neutral lunar surface launch into r_p = R_M, r_a = 7 R_M ellipse."""
    c = GGBCanvas(620, 380, theme="ggb_match", title="2016 FR Q4 Setup")
    c.label(310.0, 28.0, "Lunar Surface Launch into Elliptical Orbit (r_p = R_M, r_a = 7 R_M)", color="black", size=12.0, bold=True, anchor="middle")

    # Exact scale: 1 R_M = 50 px -> 2a = 8 R_M = 400 px, a = 200 px, e = 0.75, c = 150 px, b = 132.3 px
    rm = 50.0
    a_px = 4.0 * rm
    e_val = 0.75
    cx, cy = 310.0, 202.0
    fx, fy = cx + a_px * e_val, cy  # Moon center at right focus!

    orb = Orbit2D(c, fx=fx, fy=fy, a=a_px, e=e_val, omega_deg=0.0)
    orb.draw(stroke="blue", width=2.4)
    px, py = orb.periapsis()
    ax, ay = orb.apoapsis()

    # Moon disk of exact radius rm centered at focus (tangent to periapsis!)
    c.circle(fx, fy, rm, stroke="ink", fill="plane_fill", width=2.0, fill_opacity=0.35)
    c.point(fx, fy, label="Moon", color="ink", r=3.5, offset=(-6, 16), anchor="end", avoid_collisions=False, label_size=9.6)
    c.dashed((ax - 12.0, cy), (px + 12.0, cy), color="muted", width=1.4, dash="5,4")

    c.point(px, py, label="Launch (r_p = R_M)", color="crimson", r=5.2, offset=(6, -18), anchor="end", avoid_collisions=False, label_size=9.6, label_color="crimson")
    c.vector((px, py), (px, py - 66.0), color="crimson", width=2.4, label="v_p = ?", label_offset=(12, -26), math_label=True, label_size=10.4)
    c.point(ax, ay, label="Apolune (r_a = 7 R_M)", color="teal", r=5.2, offset=(6, -16), anchor="start", avoid_collisions=False, label_size=9.6, label_color="teal")
    c.label(310.0, 366.0, "Scaled lunar orbit (e = 0.75, Moon center at true focus); find tangential launch speed v_p", color="muted", size=9.2, italic=True, anchor="middle")
    return c


def fr2016_q4_sol() -> GGBCanvas:
    """2016 FR Q4 Sol: Exact lunar launch orbit (a = 4 R_M, e = 0.75) & v_p = 2.23 km/s."""
    c = GGBCanvas(800, 440, theme="ggb_match", title="2016 FR Q4 Solution")
    c.label(238.0, 28.0, "Lunar Surface Launch Orbit (a = 4 R_M, e = 0.75, v_p = 2.23 km/s)", color="black", size=11.8, bold=True, anchor="middle")

    rm = 44.0
    a_px = 4.0 * rm   # 176 px
    e_val = 0.75
    b_px = a_px * math.sqrt(1.0 - e_val**2)  # 116.4 px
    cx, cy = 232.0, 224.0
    fx, fy = cx + a_px * e_val, cy  # Moon center at right focus = 364

    orb = Orbit2D(c, fx=fx, fy=fy, a=a_px, e=e_val, omega_deg=0.0)
    orb.draw(stroke="blue", width=2.5)
    px, py = orb.periapsis()  # 408
    ax, ay = orb.apoapsis()   # 56

    c.circle(fx, fy, rm, stroke="ink", fill="plane_fill", width=2.0, fill_opacity=0.35)
    c.point(fx, fy, label="Moon", color="ink", r=3.6, offset=(-8, 16), anchor="end", avoid_collisions=False, label_size=9.2)
    c.dashed((ax - 8.0, cy), (px + 12.0, cy), color="muted", width=1.4, dash="5,4")

    c.point(px, py, color="crimson", r=5.2, avoid_collisions=False)
    c.vector((px, py), (px, py - 74.0), color="crimson", width=2.5, label="v_p = 2.23 km/s", label_offset=(-8, -42), label_size=9.6)
    c.point(ax, ay, label="Apolune", color="teal", r=5.0, offset=(8, -14), anchor="start", avoid_collisions=False, label_size=9.4, label_color="teal")

    # Dimension brackets
    c.vector((ax, cy + 74.0), (fx, cy + 74.0), color="teal", width=1.8, double_arrow=True, label="r_a = 7 R_M", label_offset=(0, 16), math_label=True, label_size=9.8)
    c.vector((fx, cy + 74.0), (px, cy + 74.0), color="crimson", width=1.8, double_arrow=True, label="R_M", label_offset=(0, 16), math_label=True, label_size=9.6)
    c.vector((cx, cy - b_px - 22.0), (px, cy - b_px - 22.0), color="blue", width=1.8, double_arrow=True, label="a = 4 R_M", label_offset=(0, -12), math_label=True, label_size=9.8)

    c.label(238.0, 408.0, "Compare: v_{circ} = 1.69 km/s < v_p = 2.23 km/s < v_{esc} = 2.39 km/s", color="muted", size=9.2, italic=True, anchor="middle")

    info_card(
        c, 474.0, 34.0, 304.0,
        "Vis-Viva Lunar Launch",
        [
            ("Semi-Major Axis", "a = (R_M + 7 R_M)/2 = 4 R_M"),
            ("Vis-Viva at Perilune (r = R_M)", "v_p = \\sqrt{G M_M (2/R_M - 1/4R_M)}"),
            ("Simplified Expression", "v_p = \\sqrt{7 G M_M / (4 R_M)}"),
            ("Substitute M_M, R_M", "v_p = \\sqrt{4.994 \\times 10^6} = 2235\\,\\mathrm{m/s}"),
            ("Correct Option", "v_p \\approx 2.23\\,\\mathrm{km/s} \\implies \\mathrm{Answer: (c)}"),
        ],
        row_h=58.0,
        eq_size=10.5,
    )
    return c


def fr2016_q5_sol() -> GGBCanvas:
    """2016 FR Q5: Minimum Bound Mass of a Galaxy (Escape vs Circular Threshold)."""
    c = GGBCanvas(800, 440, theme="ggb_match", title="2016 FR Q5 Solution")
    c.label(238.0, 28.0, "Gravitational Binding Threshold at Galaxy Edge (R = 40,000 ly)", color="black", size=11.8, bold=True, anchor="middle")

    cx, cy = 238.0, 224.0
    R = 134.0
    # Galactic halo/disk boundary
    c.circle(cx, cy, R, stroke="blue", fill="sky", width=2.2, fill_opacity=0.10)
    c.ellipse(cx, cy, R * 0.85, 34.0, stroke="amber", fill="gold_fill", width=1.6, fill_opacity=0.22)
    c.point(cx, cy, label="Galactic Center", color="amber", r=5.0, offset=(0, 18), anchor="middle", avoid_collisions=False, label_size=9.2, label_color="amber")

    # Star at edge (top of galaxy)
    sx, sy = cx, cy - R
    c.segment((cx, cy), (sx, sy), color="ink", width=1.8)
    c.label(cx - 10.0, cy - R * 0.52, "R = 40,000 ly", color="ink", size=9.6, bold=True, anchor="end")
    c.point(sx, sy, label="Edge Star", color="crimson", r=5.4, offset=(-12, -10), anchor="end", avoid_collisions=False, label_size=9.8, label_color="crimson")
    c.vector((sx, sy), (sx + 88.0, sy), color="crimson", width=2.5, label="v = 50 km/s", label_offset=(0, -14), label_size=9.8)

    # Dashed parabolic escape trajectory tangent at top
    xs_par = np.linspace(sx, sx + 150.0, 60)
    ys_par = sy + 0.0045 * (xs_par - sx) ** 2
    c.polyline(list(zip(xs_par, ys_par)), stroke="teal", width=2.0, dash="5,4")
    c.label(sx + 126.0, sy + 20.0, "Parabolic limit", color="teal", size=9.2, bold=True, anchor="start")
    c.label(sx + 126.0, sy + 34.0, "(v = v_{esc})", color="teal", size=9.0, anchor="start")

    # Bottom contrast box: Escape (M_min) vs Circular (2 M_min)
    draw_box(c, 50.0, 372.0, 378.0, 44.0)
    c.label(239.0, 398.0, "M_{\\min} = v^2 R / (2G) = 3.56\\times10^9 M_\\odot\\quad (\\text{vs circular } v^2 R / G = 7.12\\times10^9 M_\\odot)", color="ink", size=9.4, math=True, anchor="middle")

    info_card(
        c, 474.0, 34.0, 304.0,
        "Minimum Bound Mass",
        [
            ("Galaxy Radius in SI", "R = 4\\times10^4\\,\\mathrm{ly} = 3.784\\times10^{20}\\,\\mathrm{m}"),
            ("Bound Condition (E ≤ 0)", "v \\le v_{\\mathrm{esc}} = \\sqrt{2GM / R}"),
            ("Minimum Enclosed Mass", "M_{\\min} = v^2 R / (2G)"),
            ("Numerical Evaluation", "M_{\\min} = 7.087\\times10^{39}\\,\\mathrm{kg} = 3.56\\times10^9 M_\\odot"),
            ("Correct Option", "3.57 \\times 10^9\\,M_\\odot \\implies \\mathrm{Answer: (b)}"),
        ],
        row_h=58.0,
        eq_size=10.3,
    )
    return c


def fr2016_q7_desc() -> GGBCanvas:
    """2016 FR Q7 Desc: Neutral LEO (200 km) to GTO (35,786 km apogee) Hohmann transfer."""
    c = GGBCanvas(620, 380, theme="ggb_match", title="2016 FR Q7 Setup")
    c.label(310.0, 28.0, "Geostationary Transfer Orbit (LEO 200 km → Apogee 35,786 km)", color="black", size=11.8, bold=True, anchor="middle")

    # Exact scale: r1 = 6571 km, r2 = 42157 km -> 2a = 48728 km -> scale 420 / 48728 = 0.00862 px/km
    sc = 420.0 / 48728.0
    rE = 6371.0 * sc
    r1 = 6571.0 * sc   # 56.6 px
    r2 = 42157.0 * sc  # 363.4 px
    a_px = 0.5 * (r1 + r2)
    e_val = (r2 - r1) / (r2 + r1)  # 0.7303

    cx, cy = 310.0, 204.0
    fx, fy = cx + a_px * e_val, cy  # Earth at right focus!

    # LEO circle & GTO transfer half-ellipse
    c.circle(fx, fy, r1, stroke="blue", width=1.8)
    orb = Orbit2D(c, fx=fx, fy=fy, a=a_px, e=e_val, omega_deg=0.0)
    orb.draw(stroke="teal", width=2.4, dash="6,4", nu_range=(0.0, math.pi))

    # Earth disk at true focus
    c.circle(fx, fy, rE, stroke="teal", fill="sky", width=1.6, fill_opacity=0.25)
    c.point(fx, fy, label="Earth", color="teal", r=3.2, offset=(-8, 14), anchor="end", avoid_collisions=False, label_size=9.2, label_color="teal")

    px, py = orb.periapsis()
    ax, ay = orb.apoapsis()
    c.dashed((ax - 12.0, cy), (px + 12.0, cy), color="muted", width=1.3, dash="4,4")
    c.point(px, py, label="Perigee burn (Δv)", color="crimson", r=5.2, offset=(-4, -18), anchor="end", avoid_collisions=False, label_size=9.6, label_color="crimson")
    c.vector((px, py), (px, py - 56.0), color="crimson", width=2.4)
    c.point(ax, ay, label="GEO Apogee (h = 35,786 km)", color="teal", r=5.2, offset=(6, -16), anchor="start", avoid_collisions=False, label_size=9.4, label_color="teal")
    c.label(310.0, 366.0, "Exact scale (e = 0.730); find injection burn Δv from 200 km circular LEO onto GTO", color="muted", size=9.2, italic=True, anchor="middle")
    return c


def fr2016_q7_sol() -> GGBCanvas:
    """2016 FR Q7 Sol: Exact GTO Hohmann transfer (Delta v = 2456 m/s + official key note)."""
    c = GGBCanvas(800, 440, theme="ggb_match", title="2016 FR Q7 Solution")
    c.label(238.0, 28.0, "Exact GTO Injection Burn Geometry (e = 0.730, Δv = 2456 m/s)", color="black", size=11.8, bold=True, anchor="middle")

    sc = 368.0 / 48728.0
    rE = 6371.0 * sc
    r1 = 6571.0 * sc
    r2 = 42157.0 * sc
    a_px = 0.5 * (r1 + r2)
    e_val = (r2 - r1) / (r2 + r1)
    b_px = a_px * math.sqrt(1.0 - e_val**2)

    cx, cy = 236.0, 230.0
    fx, fy = cx + a_px * e_val, cy

    c.circle(fx, fy, r1, stroke="blue", width=1.8)
    orb = Orbit2D(c, fx=fx, fy=fy, a=a_px, e=e_val, omega_deg=0.0)
    orb.draw(stroke="teal", width=2.5, dash="6,4", nu_range=(0.0, math.pi))
    orb.draw(stroke="muted", width=1.2, dash="3,4", nu_range=(math.pi, 2.0 * math.pi))

    c.circle(fx, fy, rE, stroke="teal", fill="sky", width=1.5, fill_opacity=0.25)
    c.point(fx, fy, label="Earth", color="teal", r=3.0, offset=(-8, 14), anchor="end", avoid_collisions=False, label_size=9.0, label_color="teal")

    px, py = orb.periapsis()
    ax, ay = orb.apoapsis()
    c.dashed((ax - 8.0, cy), (px + 10.0, cy), color="muted", width=1.3, dash="4,3")
    c.point(px, py, color="crimson", r=5.0, avoid_collisions=False)

    # Stacked velocity vectors at perigee: v_{c1} (blue) + Delta v (crimson) = v_p
    c.vector((px, py), (px, py - 58.0), color="blue", width=2.6, label="v_{c1}", label_offset=(-18, 0), math_label=True, label_size=9.2)
    c.vector((px, py - 58.0), (px, py - 92.0), color="crimson", width=2.6, label="Δv", label_offset=(-18, 0), label_size=9.4)
    c.point(ax, ay, label="Apogee (r₂)", color="teal", r=5.0, offset=(6, -14), anchor="start", avoid_collisions=False, label_size=9.4, label_color="teal")

    c.vector((ax, cy + 72.0), (fx, cy + 72.0), color="teal", width=1.6, double_arrow=True, label="r₂ = 42,157 km", label_offset=(0, 16), label_size=9.4)
    c.vector((fx, cy + 72.0), (px, cy + 72.0), color="blue", width=1.6, double_arrow=True, label="r₁", label_offset=(0, 16), label_size=9.4)
    c.vector((cx, cy - b_px - 18.0), (px, cy - b_px - 18.0), color="ink", width=1.6, double_arrow=True, label="a_t = 24,364 km", label_offset=(0, -12), math_label=True, label_size=9.4)

    c.label(238.0, 410.0, "Exact Δv = 10,245 − 7,788 = 2,456 m/s (closest to 2441; 2016 key lists 2543)", color="muted", size=8.8, italic=True, anchor="middle")

    info_card(
        c, 474.0, 34.0, 304.0,
        "GTO Injection & Key Note",
        [
            ("Orbital Radii", "r_1 = 6571\\,\\mathrm{km},\\; r_2 = 42157\\,\\mathrm{km}"),
            ("Transfer Semi-Major Axis", "a_t = (r_1 + r_2)/2 = 24364\\,\\mathrm{km}"),
            ("Circular LEO Speed", "v_{c1} = \\sqrt{\\mu / r_1} = 7788.4\\,\\mathrm{m/s}"),
            ("Transfer Perigee Speed", "v_p = \\sqrt{\\mu(2/r_1 - 1/a_t)} = 10244.8\\,\\mathrm{m/s}"),
            ("Delta-V & Official Key", "\\Delta v = 2456\\,\\mathrm{m/s} (\\text{Key: (c) } 2543)"),
        ],
        row_h=58.0,
        eq_size=10.2,
    )
    return c


def fr2016_q8_sol() -> GGBCanvas:
    """2016 FR Q8: Solar Escape Velocity Curve v_{esc}(r) Classifying Hyperbolic Probe at 100 AU."""
    c = GGBCanvas(800, 440, theme="ggb_match", title="2016 FR Q8 Solution")
    c.label(248.0, 26.0, "Solar Escape Velocity Curve v_{esc}(r) & Probe at 100 AU", color="black", size=12.0, bold=True, anchor="middle")

    # Log-log Plot2D (x = log10(r/AU) from 0 to 2.3, y = log10(v / km/s) from 0.2 to 2.0)
    p = Plot2D(
        c,
        rect=(76.0, 58.0, 382.0, 310.0),
        xlim=(-0.15, 2.25),
        ylim=(0.35, 1.85),
        xlabel="Heliocentric Distance r (AU)",
        ylabel="Speed v (km/s)",
        xticks=[],
        yticks=[],
    )
    for r_val in [1, 10, 100]:
        px = p.tx(math.log10(r_val))
        c.segment((px, p.y0 + p.h), (px, p.y0 + p.h + 5.0), color="ink", width=1.3)
        c.label(px, p.y0 + p.h + 18.0, f"{r_val}", color="ink", size=11.0, anchor="middle", halo=False)
    for v_val in [4, 10, 20, 42]:
        py = p.ty(math.log10(v_val))
        c.segment((p.x0 - 5.0, py), (p.x0, py), color="ink", width=1.3)
        c.label(p.x0 - 9.0, py + 4.0, f"{v_val}", color="ink", size=11.0, anchor="end", halo=False)

    lx = np.linspace(-0.10, 2.22, 160)
    r_au = 10.0 ** lx
    v_esc = 42.14 / np.sqrt(r_au)
    v_circ = v_esc / math.sqrt(2.0)
    ly_esc = np.log10(v_esc)
    ly_circ = np.log10(v_circ)

    # Shaded hyperbolic (above v_{esc}) and bound (below v_{esc}) regions
    p.fill_between(lx, ly_esc, np.full_like(lx, 1.85), fill="crimson", fill_opacity=0.08)
    p.fill_between(lx, np.full_like(lx, 0.35), ly_esc, fill="sky", fill_opacity=0.08)

    p.curve(lx, ly_circ, color="teal", width=1.8, dash="5,4")
    p.curve(lx, ly_esc, color="blue", width=2.6)

    # Mark probe at (100 AU, 20 km/s) and local v_{esc}(100 AU) = 4.21 km/s
    p.vline(2.0, color="muted", dash="4,3", width=1.3)
    p.marker(2.0, math.log10(4.214), label="v_{esc} = 4.21 km/s", color="blue", r=4.6, offset=(-10, -14), label_size=9.2)
    p.marker(2.0, math.log10(20.0), label="Probe (100 AU, 20 km/s)", color="crimson", r=5.6, offset=(-10, -12), label_size=9.4)
    c.vector((p.tx(2.0), p.ty(math.log10(4.214))), (p.tx(2.0), p.ty(math.log10(20.0))), color="crimson", width=2.0)

    c.label(p.tx(1.15), p.ty(1.66), "Hyperbolic (E > 0, unbound)", color="crimson", size=9.6, bold=True, anchor="middle")
    c.label(p.tx(0.60), p.ty(0.64), "Bound Elliptic (E < 0)", color="blue", size=9.4, bold=True, anchor="middle")
    c.label(p.tx(0.32), p.ty(1.25), "v_{circ}", color="teal", size=9.0, math=True, anchor="end")

    info_card(
        c, 480.0, 34.0, 300.0,
        "Orbit Conic Classification",
        [
            ("Solar Escape Speed at 1 AU", "v_{\\mathrm{esc}}(1\\,\\mathrm{AU}) = 42.14\\,\\mathrm{km/s}"),
            ("Scaling at r = 100 AU", "v_{\\mathrm{esc}}(100\\,\\mathrm{AU}) = 42.14 / 10 = 4.21\\,\\mathrm{km/s}"),
            ("Compare Probe Speed", "v = 20\\,\\mathrm{km/s} \\gg 4.21\\,\\mathrm{km/s}"),
            ("Specific Orbital Energy", "E = v^2/2 - GM_\\odot/r > 0"),
            ("Unbound Conic Type", "\\mathrm{Hyperbolic} \\implies \\mathrm{Answer: (a)}"),
        ],
        row_h=58.0,
        eq_size=10.3,
    )
    return c


def fr2016_q10_sol() -> GGBCanvas:
    """2016 FR Q10: Mercury Vis-Viva Speed Curve v(r) Marking (0.34 AU, 54.1 km/s)."""
    c = GGBCanvas(800, 440, theme="ggb_match", title="2016 FR Q10 Solution")
    c.label(248.0, 26.0, "Mercury Orbital Speed via Vis-Viva Equation (a = 0.387 AU)", color="black", size=12.0, bold=True, anchor="middle")

    p = Plot2D(
        c,
        rect=(72.0, 58.0, 386.0, 310.0),
        xlim=(0.29, 0.49),
        ylim=(34.0, 64.0),
        xlabel="Heliocentric Distance r (AU)",
        ylabel="Orbital Speed v (km/s)",
        xticks=[0.30, 0.34, 0.387, 0.44, 0.48],
        yticks=[35, 45, 54, 60],
        xfmt="{:.2f}",
        yfmt="{:.0f}",
    )

    # Exact vis-viva for a = 0.387 AU, e = 0.2056 -> r_p = 0.3075, r_a = 0.4666
    mu_au = (6.6743e-11 * 1.99e30) / 1.495978707e11  # m^2/s^2 per AU^-1
    r_arr = np.linspace(0.3075, 0.4666, 180)
    v_arr = np.sqrt(mu_au * (2.0 / r_arr - 1.0 / 0.387)) / 1000.0
    v_034 = math.sqrt(mu_au * (2.0 / 0.34 - 1.0 / 0.387)) / 1000.0  # 54.11 km/s
    v_mean = math.sqrt(mu_au / 0.387) / 1000.0  # 47.9 km/s

    p.curve(r_arr, v_arr, color="blue", width=2.6)
    p.vline(0.34, color="crimson", dash="4,3", width=1.5)
    p.hline(v_034, color="crimson", dash="4,3", width=1.5)

    p.marker(0.3075, float(v_arr[0]), label="Perihelion", color="teal", r=4.2, offset=(8, -6), label_size=8.8)
    p.marker(0.387, v_mean, label="r = a (47.9)", color="muted", r=4.0, offset=(8, -10), label_size=8.6)
    p.marker(0.4666, float(v_arr[-1]), color="teal", r=4.2)
    c.label(p.tx(0.4666) - 6.0, p.ty(float(v_arr[-1])) - 10.0, "Aphelion", color="teal", size=8.8, bold=True, anchor="end")
    p.marker(0.34, v_034, label="(0.34 AU, 54.1 km/s)", color="crimson", r=5.6, offset=(10, -10), label_size=9.4)

    info_card(
        c, 480.0, 34.0, 300.0,
        "Mercury Vis-Viva Speed",
        [
            ("Orbital Parameters", "a = 0.387\\,\\mathrm{AU},\\quad r = 0.34\\,\\mathrm{AU}"),
            ("Vis-Viva Equation", "v = \\sqrt{G M_\\odot (2/r - 1/a)}"),
            ("Bracket Evaluation", "2/0.34 - 1/0.387 = 3.298\\,\\mathrm{AU}^{-1}"),
            ("Exact Orbital Speed", "v = \\sqrt{2.928\\times10^9}\\,\\mathrm{m/s} = 54.1\\,\\mathrm{km/s}"),
            ("Correct Option", "v \\approx 54\\,\\mathrm{km/s} \\implies \\mathrm{Answer: (c)}"),
        ],
        row_h=58.0,
        eq_size=10.4,
    )
    return c


def fr2016_q11_desc() -> GGBCanvas:
    """2016 FR Q11 Desc: Neutral circular orbits of Mercury (0.387 AU) and Venus (0.719 AU)."""
    c = GGBCanvas(620, 380, theme="ggb_match", title="2016 FR Q11 Setup")
    c.label(310.0, 28.0, "Concentric Circular Orbits of Mercury (0.387 AU) & Venus (0.719 AU)", color="black", size=11.8, bold=True, anchor="middle")

    sx, sy = 310.0, 204.0
    sc = 195.0  # px per AU -> r_V = 140.2 px, r_M = 75.5 px
    rV = 0.719 * sc
    rM = 0.387 * sc

    c.circle(sx, sy, rV, stroke="amber", width=2.2)
    c.circle(sx, sy, rM, stroke="blue", width=2.2)
    c.body(sx, sy, 13.0, kind="sun", label="Sun", label_offset=(0, 24))

    c.point(sx + rV, sy, label="Venus (0.719 AU)", color="amber", r=5.8, offset=(12, 4), anchor="start", avoid_collisions=False, label_size=10.0, label_color="amber")
    c.point(sx + rM * 0.54, sy - rM * 0.84, label="Mercury (0.387 AU)", color="blue", r=5.4, offset=(0, -16), anchor="middle", avoid_collisions=False, label_size=9.8, label_color="blue")
    c.label(310.0, 366.0, "Find maximum angular separation between Mercury and the Sun as seen from Venus", color="muted", size=9.4, italic=True, anchor="middle")
    return c


def fr2016_q11_sol() -> GGBCanvas:
    """2016 FR Q11 Sol: Exact greatest elongation right triangle (sin theta = 0.387/0.719 -> 32.6 deg)."""
    c = GGBCanvas(800, 440, theme="ggb_match", title="2016 FR Q11 Solution")
    c.label(238.0, 28.0, "Greatest Elongation Tangent Geometry (Mercury from Venus)", color="black", size=12.0, bold=True, anchor="middle")

    sx, sy = 232.0, 232.0
    sc = 212.0  # r_V = 152.4 px, r_M = 82.0 px
    rV = 0.719 * sc
    rM = 0.387 * sc

    c.circle(sx, sy, rV, stroke="amber", width=2.0)
    c.circle(sx, sy, rM, stroke="blue", width=2.0)

    # Exact tangent point M when Venus V is at (sx + rV, sy):
    # cos(alpha) = rM / rV -> alpha = arccos(0.387 / 0.719) = 57.44 deg!
    alpha = math.acos(0.387 / 0.719)
    vx, vy = sx + rV, sy
    mx, my = sx + rM * math.cos(alpha), sy - rM * math.sin(alpha)

    # Right triangle Sun - Mercury - Venus
    c.polygon([(sx, sy), (mx, my), (vx, vy)], stroke="none", fill="crimson", fill_opacity=0.09, layer="fills")
    c.segment((sx, sy), (vx, vy), color="ink", width=2.0)
    c.segment((sx, sy), (mx, my), color="blue", width=2.2)
    c.segment((vx, vy), (mx, my), color="crimson", width=2.4)
    c.right_angle((mx, my), (sx, sy), (vx, vy), size=12.0, color="blue")
    c.angle_arc((vx, vy), (mx, my), (sx, sy), r=52.0, label="\\theta_{\\max} = 32.6^\\circ", color="crimson", label_size=9.6, label_radius_factor=1.65)

    c.body(sx, sy, 12.0, kind="sun", label="Sun", label_offset=(-18, 16))
    c.point(mx, my, label="Mercury (tangent)", color="blue", r=5.4, offset=(-8, -14), anchor="end", avoid_collisions=False, label_size=9.8, label_color="blue")
    c.point(vx, vy, label="Venus", color="amber", r=5.8, offset=(12, 4), anchor="start", avoid_collisions=False, label_size=10.0, label_color="amber")

    c.label((sx + mx) / 2.0 - 10.0, (sy + my) / 2.0 - 6.0, "0.387 AU", color="blue", size=9.4, bold=True, anchor="end")
    c.label((sx + vx) / 2.0, sy + 18.0, "0.719 AU", color="ink", size=9.6, bold=True, anchor="middle")

    info_card(
        c, 474.0, 34.0, 304.0,
        "Greatest Elongation",
        [
            ("Tangent Right-Triangle Condition", "\\angle(\\mathrm{Sun}\\text{–}\\mathrm{Mercury}\\text{–}\\mathrm{Venus}) = 90^\\circ"),
            ("Sine of Max Elongation", "\\sin\\theta_{\\max} = a_{\\mathrm{Mer}} / a_{\\mathrm{Ven}}"),
            ("Substitute Orbital Radii", "\\sin\\theta_{\\max} = 0.387 / 0.719 = 0.5382"),
            ("Inverse Sine", "\\theta_{\\max} = \\arcsin(0.5382) = 32.56^\\circ"),
            ("Correct Option", "\\theta_{\\max} \\approx 32.6^\\circ \\implies \\mathrm{Answer: (c)}"),
        ],
        row_h=58.0,
        eq_size=10.4,
    )
    return c


def fr2016_q12_sol() -> GGBCanvas:
    """2016 FR Q12: Geostationary Satellite Moving East Along Celestial Equator (1 Sidereal Day)."""
    c = GGBCanvas(800, 440, theme="ggb_match", title="2016 FR Q12 Solution")
    c.label(238.0, 28.0, "Geostationary Satellite Motion on Celestial Equator (North Polar View)", color="black", size=11.6, bold=True, anchor="middle")

    cx, cy = 238.0, 230.0
    R_sky = 152.0
    R_geo = 96.0
    R_e = 36.0

    # Celestial equator (fixed background stars)
    c.circle(cx, cy, R_sky, stroke="ink", fill="plane_fill", width=1.8, fill_opacity=0.04)
    for h in [0, 6, 12, 18]:
        ang = math.radians(h * 15.0)
        c.segment((cx + (R_sky - 5.0) * math.cos(ang), cy - (R_sky - 5.0) * math.sin(ang)),
                  (cx + (R_sky + 5.0) * math.cos(ang), cy - (R_sky + 5.0) * math.sin(ang)), color="ink", width=1.4)
        c.label(cx + (R_sky + 18.0) * math.cos(ang), cy - (R_sky + 18.0) * math.sin(ang) + 4.0, f"RA {h}h", color="muted", size=9.0, anchor="middle")

    # GEO orbit & Earth
    c.circle(cx, cy, R_geo, stroke="blue", width=2.0, dash="5,4")
    c.circle(cx, cy, R_e, stroke="teal", fill="sky", width=2.0, fill_opacity=0.25)
    c.point(cx, cy, label="NP", color="teal", r=3.2, offset=(0, 14), anchor="middle", avoid_collisions=False, label_size=8.8, label_color="teal")

    # Two snapshots t1 (20 deg) and t2 (75 deg) showing synchronous eastward rotation!
    for deg, col, tag in [(20.0, "blue", "t₁"), (75.0, "crimson", "t₂")]:
        a = math.radians(deg)
        pe = (cx + R_e * math.cos(a), cy - R_e * math.sin(a))
        pg = (cx + R_geo * math.cos(a), cy - R_geo * math.sin(a))
        ps = (cx + R_sky * math.cos(a), cy - R_sky * math.sin(a))
        c.dashed((cx, cy), ps, color=col, width=1.5, dash="4,3")
        c.point(pe[0], pe[1], color=col, r=4.0, avoid_collisions=False)
        c.point(pg[0], pg[1], label=f"Sat ({tag})", color=col, r=5.2, offset=(12, -4 if tag == "t₁" else -10), anchor="start", avoid_collisions=False, label_size=9.2, label_color=col)
        c.point(ps[0], ps[1], color=col, r=4.2, hollow=True, avoid_collisions=False)

    # Eastward (CCW) sweep arcs on Earth, GEO, and Celestial Equator
    c.arc(cx, cy, R_e + 11.0, 20.0, 75.0, stroke="teal", width=2.0, arrow_end=True, small_arrow=True)
    c.arc(cx, cy, R_sky, 20.0, 75.0, stroke="crimson", width=3.0, arrow_end=True)
    c.label(cx + 112.0, cy - 118.0, "Eastward (increasing RA)", color="crimson", size=9.4, bold=True, anchor="start")
    c.label(238.0, 412.0, "Fixed above equator (δ = 0°) ⇒ sweeps 0h → 24h Eastward once per sidereal day", color="muted", size=9.0, italic=True, anchor="middle")

    info_card(
        c, 474.0, 34.0, 304.0,
        "Celestial Sphere Trajectory",
        [
            ("Observer Latitude (Equator)", "\\phi = 0^\\circ \\implies \\delta_{\\mathrm{sat}} = \\delta_Z = 0^\\circ"),
            ("Great Circle Traced", "\\text{Celestial Equator } (\\delta = 0^\\circ)"),
            ("Earth's Rotation Direction", "\\mathrm{Eastward} (\\text{RA increases } 0^{\\mathrm{h}} \\to 24^{\\mathrm{h}})"),
            ("Orbital & Sidereal Period", "P = 1\\,\\mathrm{sidereal day} (23^{\\mathrm{h}}56^{\\mathrm{m}})"),
            ("Correct Option", "\\text{East on equator / sidereal day} \\implies \\mathrm{(a)}"),
        ],
        row_h=58.0,
        eq_size=10.2,
    )
    return c


def fr2016_q14_sol() -> GGBCanvas:
    """2016 FR Q14: Sphere3D Showing Celestial Equator (delta = 0) Rising Strictly Due East."""
    c = GGBCanvas(800, 440, theme="ggb_match", title="2016 FR Q14 Solution")
    c.label(244.0, 28.0, "Celestial Sphere at φ = +37° N — Stars Rising Due East", color="black", size=12.0, bold=True, anchor="middle")

    sp = Sphere3D(c, cx=244.0, cy=234.0, radius=166.0, az_deg=-34.0, el_deg=20.0)
    sp.draw_outline(stroke="ink", fill="plane_fill", width=2.1, fill_opacity=0.06)
    # Horizon plane (normal = [0, 0, 1])
    sp.draw_great_circle([0, 0, 1], color="ink", front_width=2.2, back_width=1.4, fill="plane_fill", fill_opacity=0.28)

    # Local meridian & NCP (phi = 37 deg)
    phi = math.radians(37.0)
    ncp = np.array([0.0, math.cos(phi), math.sin(phi)])
    z_vec = np.array([0.0, 0.0, 1.0])
    e_vec = np.array([1.0, 0.0, 0.0])
    w_vec = np.array([-1.0, 0.0, 0.0])
    n_vec = np.array([0.0, 1.0, 0.0])
    s_vec = np.array([0.0, -1.0, 0.0])

    # Local meridian
    sp.draw_great_circle([1, 0, 0], color="muted", front_width=1.3, back_width=1.0, back_dash="4,4")
    # Celestial Equator (normal = NCP) -> guaranteed to intersect horizon at E=[1,0,0] and W=[-1,0,0]!
    sp.draw_great_circle(ncp, color="crimson", front_width=2.6, back_width=1.5, back_dash="5,4")

    # Example northern declination track (delta = +30 deg) rising North of East
    dec_n = math.radians(30.0)
    # Unit basis orthogonal to ncp: u1 = E = [1, 0, 0], u2 = ncp x E = [0, sin phi, -cos phi]
    u1 = np.array([1.0, 0.0, 0.0])
    u2 = np.array([0.0, -math.sin(phi), math.cos(phi)])
    ts = np.linspace(0.0, 2.0 * math.pi, 140)
    pts_n = np.array([math.sin(dec_n) * ncp + math.cos(dec_n) * (math.cos(t) * u1 + math.sin(t) * u2) for t in ts])
    sp.draw_curve_3d(pts_n, color="blue", front_width=1.8, back_width=1.1, back_dash="4,4", back_opacity=0.55)

    # Polar axis
    sp.vector_3d(np.zeros(3), ncp, color="blue", width=1.8)

    # Cardinal & key points
    def mark(v3: np.ndarray, lbl: str, col: str, off: tuple[float, float], anc: str = "middle", r: float = 4.6) -> None:
        sx, sy, _ = sp.project(v3)
        c.point(sx, sy, label=lbl, color=col, r=r, offset=off, anchor=anc, avoid_collisions=False, label_size=9.8, label_color=col)

    mark(z_vec, "Z", "black", (0, -14))
    mark(ncp, "NCP (h=37°)", "blue", (10, -8), "start")
    mark(n_vec, "N", "ink", (12, 4), "start", r=3.8)
    mark(s_vec, "S", "ink", (-12, 8), "end", r=3.8)
    mark(e_vec, "Due East (A=90°)", "crimson", (12, 6), "start", r=5.6)
    mark(w_vec, "W", "ink", (-12, 4), "end", r=3.8)

    # Label curves cleanly
    c.label(134.0, 88.0, "Celestial Equator (δ = 0°)", color="crimson", size=9.4, bold=True, anchor="end")
    c.label(92.0, 134.0, "δ > 0° rises NE", color="blue", size=9.0, anchor="end")

    info_card(
        c, 474.0, 34.0, 304.0,
        "Due-East Rising Condition",
        [
            ("Spherical Law of Cosines", "\\sin\\delta = \\sin\\phi\\sin h + \\cos\\phi\\cos h\\cos A"),
            ("Rising on Horizon", "h = 0^\\circ \\implies \\sin\\delta = \\cos\\phi\\cos A"),
            ("Due East Azimuth", "A = 90^\\circ \\implies \\cos(90^\\circ) = 0"),
            ("Exact Declination (Any φ, λ)", "\\sin\\delta = 0 \\implies \\delta = 0^\\circ"),
            ("Correct Option", "\\delta = 0^\\circ \\implies \\mathrm{Answer: (d)}"),
        ],
        row_h=58.0,
        eq_size=10.3,
    )
    return c


def fr2016_q15_sol() -> GGBCanvas:
    """2016 FR Q15: Mars Retrograde Opposition Repeat via Synodic Period (2 yr 50 d -> Apr 22, 2014)."""
    c = GGBCanvas(800, 440, theme="ggb_match", title="2016 FR Q15 Solution")
    c.label(238.0, 28.0, "Mars Opposition & Retrograde Cycle (S = 2.136 yr ≈ 2 yr 50 d)", color="black", size=11.8, bold=True, anchor="middle")

    cx, cy = 238.0, 232.0
    sc = 98.0  # r_E = 98 px, r_M = 149.4 px
    rE = 1.00 * sc
    rM = 1.524 * sc

    c.circle(cx, cy, rM, stroke="rust", width=2.0)
    c.circle(cx, cy, rE, stroke="blue", width=2.0)
    c.body(cx, cy, 12.0, kind="sun", label="Sun", label_offset=(0, 22))

    # Opp 1 at 0 deg (Mar 3, 2012); Opp 2 after S = 1.88/0.88 = 2.13636 yr:
    # Earth completes 2.13636 rev -> +49.09 deg CCW; Mars completes 1.13636 rev -> +49.09 deg CCW!
    d_deg = 360.0 * ((1.88 / 0.88) % 1.0)  # 49.09 deg
    d_rad = math.radians(d_deg)

    # Rays for both oppositions
    c.dashed((cx, cy), (cx + rM + 14.0, cy), color="muted", width=1.6, dash="5,4")
    c.segment((cx, cy), (cx + (rM + 14.0) * math.cos(d_rad), cy - (rM + 14.0) * math.sin(d_rad)), color="crimson", width=2.0)

    c.angle_arc((cx, cy), (cx + rM, cy), (cx + rM * math.cos(d_rad), cy - rM * math.sin(d_rad)), r=46.0, label="+49.1^\\circ", color="crimson", label_size=9.6, label_radius_factor=1.55)
    c.arc(cx, cy, rM, 0.0, d_deg, stroke="rust", width=2.8, arrow_end=True)
    c.arc(cx, cy, rE, 0.0, d_deg, stroke="blue", width=2.6, arrow_end=True)

    # Points
    c.point(cx + rE, cy, color="blue", r=4.8, hollow=True, avoid_collisions=False)
    c.point(cx + rM, cy, label="Opp 1 (Mar 3, 2012)", color="rust", r=5.2, offset=(-8, 18), anchor="end", avoid_collisions=False, label_size=9.2, label_color="rust")
    c.point(cx + rE * math.cos(d_rad), cy - rE * math.sin(d_rad), label="Earth", color="blue", r=5.2, offset=(-10, -10), anchor="end", avoid_collisions=False, label_size=9.4, label_color="blue")
    c.point(cx + rM * math.cos(d_rad), cy - rM * math.sin(d_rad), label="Opp 2 (Apr 22, 2014)", color="crimson", r=5.6, offset=(-8, -14), anchor="end", avoid_collisions=False, label_size=9.4, label_color="crimson")

    c.label(238.0, 408.0, "Earth laps Mars every 780 days: 2.136 Earth orbits = 1.136 Mars orbits", color="muted", size=9.2, italic=True, anchor="middle")

    info_card(
        c, 474.0, 34.0, 304.0,
        "Synodic Opposition Date",
        [
            ("Orbital Periods", "P_\\oplus = 1.00\\,\\mathrm{yr},\\quad P_{\\mathrm{Mars}} = 1.88\\,\\mathrm{yr}"),
            ("Synodic Period Equation", "1/S = 1/P_\\oplus - 1/P_{\\mathrm{Mars}} = 0.88 / 1.88"),
            ("Synodic Interval S", "S = 1.88 / 0.88 = 2.136\\,\\mathrm{yr} \\approx 780\\,\\mathrm{d}"),
            ("Calendar Shift (+2 yr 50 d)", "\\mathrm{Mar 3, 2012} + 2\\,\\mathrm{yr} 50\\,\\mathrm{d}"),
            ("Next Retrograde Opposition", "\\mathrm{April 22, 2014} \\implies \\mathrm{Answer: (c)}"),
        ],
        row_h=58.0,
        eq_size=10.4,
    )
    return c


def fr2016_q17_sol() -> GGBCanvas:
    """2016 FR Q17: Relativistic vs Classical Doppler Curve at AGN Ly-alpha z = 4.65."""
    c = GGBCanvas(800, 440, theme="ggb_match", title="2016 FR Q17 Solution")
    c.label(250.0, 26.0, "Relativistic vs Classical Doppler Shift (AGN Ly-α, z = 4.65)", color="black", size=12.0, bold=True, anchor="middle")

    p = Plot2D(
        c,
        rect=(72.0, 58.0, 386.0, 310.0),
        xlim=(0.0, 5.4),
        ylim=(0.0, 1.35),
        xlabel="Redshift z = (λ_{obs} − λ₀) / λ₀",
        ylabel="Recessional Speed β = v / c",
        xticks=[0, 1, 2, 3, 4, 5],
        yticks=[0.0, 0.25, 0.50, 0.75, 1.00, 1.25],
        xfmt="{:.0f}",
        yfmt="{:.2f}",
    )

    zs = np.linspace(0.0, 5.35, 220)
    beta_rel = ((1.0 + zs) ** 2 - 1.0) / ((1.0 + zs) ** 2 + 1.0)
    z_cl = np.linspace(0.0, 1.32, 80)

    p.hline(1.0, color="muted", dash="5,4", width=1.6, label="Speed of light (β = 1)", label_x_frac=0.56, anchor="middle", dy=-8.0)
    p.curve(z_cl, z_cl, color="amber", width=2.0, dash="5,3")
    p.curve(zs, beta_rel, color="blue", width=2.8)

    z_agn = 687.2 / 121.6 - 1.0  # 4.6513
    b_agn = ((1.0 + z_agn) ** 2 - 1.0) / ((1.0 + z_agn) ** 2 + 1.0)  # 0.9393
    p.vline(z_agn, color="crimson", dash="4,3", width=1.5)
    p.hline(b_agn, color="crimson", dash="4,3", width=1.4)
    p.marker(z_agn, b_agn, color="crimson", r=5.6)
    c.label(p.tx(z_agn) - 10.0, p.ty(b_agn) + 18.0, "AGN (z=4.65, β=0.939)", color="crimson", size=9.4, bold=True, anchor="end")

    c.label(p.tx(1.15), p.ty(1.22), "Classical β = z (unphysical!)", color="amber", size=9.0, bold=True, anchor="start")
    c.label(p.tx(2.2), p.ty(0.68), "Relativistic β(z)", color="blue", size=9.6, bold=True, anchor="start")

    info_card(
        c, 480.0, 34.0, 300.0,
        "Relativistic Doppler Shift",
        [
            ("Ly-α Wavelength Ratio", "1 + z = 687.2 / 121.6 = 5.6513"),
            ("Special-Relativistic Formula", "1 + z = \\sqrt{(1 + \\beta)/(1 - \\beta)}"),
            ("Solve for β = v / c", "\\beta = [(1+z)^2 - 1] / [(1+z)^2 + 1]"),
            ("Evaluate (z = 4.651)", "\\beta = 30.94 / 32.94 = 0.9393"),
            ("Recessional Velocity", "v = 0.9393c = 2.82\\times10^5\\,\\mathrm{km/s} \\implies \\mathrm{(d)}"),
        ],
        row_h=58.0,
        eq_size=10.3,
    )
    return c


# ===========================================================================
# 2017 FIRST ROUND (16 SVGs)
# ===========================================================================


def fr2017_q2_3_sol() -> GGBCanvas:
    """2017 FR Q2-3: Comet SMukherjee2017 Orbit (a = 4 AU, e = 0.12, P = 8 yr) with Earth."""
    c = GGBCanvas(800, 440, theme="ggb_match", title="2017 FR Q2-3 Solution")
    c.label(238.0, 28.0, "Comet SMukherjee2017 Orbit (a = 4.0 AU, e = 0.12, P = 8 yr)", color="black", size=12.0, bold=True, anchor="middle")

    sc = 37.0  # px per AU -> a = 148 px, r_E = 37 px, r_p = 130.2 px, r_a = 165.8 px
    a_px = 4.0 * sc
    e_val = 0.12
    cx, cy = 236.0, 228.0
    fx, fy = cx + a_px * e_val, cy

    orb = Orbit2D(c, fx=fx, fy=fy, a=a_px, e=e_val, omega_deg=0.0)
    orb.draw(stroke="blue", width=2.4)
    # Earth 1 AU orbit to exact scale!
    c.circle(fx, fy, 1.0 * sc, stroke="teal", width=1.8)

    px, py = orb.periapsis()
    ax, ay = orb.apoapsis()
    c.dashed((ax - 12.0, cy), (px + 12.0, cy), color="muted", width=1.3, dash="5,4")

    c.body(fx, fy, 10.0, kind="sun", label="Sun", label_offset=(0, 20))
    c.point(fx, fy - sc, label="Earth (1 AU)", color="teal", r=4.4, offset=(0, -14), anchor="middle", avoid_collisions=False, label_size=9.0, label_color="teal")
    c.point(px, py, label="Perihelion", color="crimson", r=5.4, offset=(8, -14), anchor="start", avoid_collisions=False, label_size=9.6, label_color="crimson")
    c.point(ax, ay, label="Aphelion", color="blue", r=5.0, offset=(-8, -14), anchor="end", avoid_collisions=False, label_size=9.4, label_color="blue")

    c.vector((fx, cy + 56.0), (px, cy + 56.0), color="crimson", width=1.8, double_arrow=True, label="r_p = 3.52 AU", label_offset=(0, 16), math_label=True, label_size=9.6)
    c.vector((ax, cy + 88.0), (fx, cy + 88.0), color="blue", width=1.8, double_arrow=True, label="r_a = 4.48 AU", label_offset=(0, 16), math_label=True, label_size=9.6)
    c.label(238.0, 408.0, "True scale: Sun at focus c = 0.48 AU; returns every P = 8 yr (2017 → 2025)", color="muted", size=9.2, italic=True, anchor="middle")

    info_card(
        c, 474.0, 34.0, 304.0,
        "Comet Return & Perihelion",
        [
            ("Orbital Parameters", "a = 4.0\\,\\mathrm{AU},\\quad e = 0.12"),
            ("Kepler's Third Law (Q2)", "P = a^{3/2} = 4^{3/2} = 8.0\\,\\mathrm{yr}"),
            ("Next Return Year", "2017 + 8 = 2025 \\implies \\mathrm{Q2: (e)}"),
            ("Perihelion Distance (Q3)", "r_p = a(1 - e) = 4(0.88) = 3.52\\,\\mathrm{AU}"),
            ("Closest Option (Q3)", "r_p \\approx 3.5\\,\\mathrm{AU} \\implies \\mathrm{Q3: (b)}"),
        ],
        row_h=58.0,
        eq_size=10.5,
    )
    return c


def fr2017_q4_sol() -> GGBCanvas:
    """2017 FR Q4: Conic Section Family Showing Unbound Hyperbolic Comet LQi2017 (e = 1.2)."""
    c = GGBCanvas(800, 440, theme="ggb_match", title="2017 FR Q4 Solution")
    c.label(238.0, 28.0, "Keplerian Conic Family by Eccentricity (e = 0, 0.5, 1.0, 1.2)", color="black", size=12.0, bold=True, anchor="middle")

    # Shared perihelion r_p = 74 px to the right of Sun focus!
    fx, fy = 264.0, 232.0
    rp = 74.0
    clip_id = c.add_clip_rect(26.0, 48.0, 424.0, 352.0)

    def draw_conic(e_val: float, col: str, width: float, dash: str | None = None) -> None:
        # r(nu) = rp*(1 + e) / (1 + e cos nu)
        p_slr = rp * (1.0 + e_val)
        if e_val < 1.0:
            nus = np.linspace(0.0, 2.0 * math.pi, 240)
        else:
            nu_max = math.acos(-1.0 / e_val) - 0.14 if e_val > 1.0 else math.pi - 0.34
            nus = np.linspace(-nu_max, nu_max, 220)
        rs = p_slr / (1.0 + e_val * np.cos(nus))
        pts = [(fx + r * math.cos(nu), fy - r * math.sin(nu)) for r, nu in zip(rs, nus) if r < 600.0]
        c.polyline(pts, stroke=col, width=width, dash=dash, clip_id=clip_id)

    draw_conic(0.0, "muted", 1.7, dash="4,4")
    draw_conic(0.5, "blue", 2.0)
    draw_conic(1.0, "teal", 2.0, dash="5,3")
    draw_conic(1.2, "crimson", 2.8)

    # Perihelion point & Sun
    c.body(fx, fy, 11.0, kind="sun", label="Sun", label_offset=(-18, 16))
    c.point(fx + rp, fy, label="Perihelion", color="ink", r=4.8, offset=(10, 14), anchor="start", avoid_collisions=False, label_size=9.2)

    # Clean curve labels inside left domain
    c.label(fx + 50.0, fy - 78.0, "Circle (e = 0)", color="muted", size=9.0, anchor="start")
    c.label(fx - 134.0, fy - 92.0, "Ellipse (e = 0.5)", color="blue", size=9.4, bold=True, anchor="middle")
    c.label(fx - 104.0, fy - 146.0, "Parabola (e = 1.0)", color="teal", size=9.4, bold=True, anchor="middle")
    c.label(fx + 26.0, fy - 166.0, "Hyperbola (e = 1.2, LQi2017)", color="crimson", size=9.8, bold=True, anchor="middle")

    c.label(238.0, 414.0, "For e > 1, orbit is open and unbound — comet escapes Solar System forever", color="muted", size=9.2, italic=True, anchor="middle")

    info_card(
        c, 474.0, 34.0, 304.0,
        "Conic Classification (e = 1.2)",
        [
            ("Bound Orbits (E < 0)", "e = 0 (\\text{circle}),\\quad 0 < e < 1 (\\text{ellipse})"),
            ("Escape Threshold (E = 0)", "e = 1 (\\text{parabola})"),
            ("Unbound Orbits (E > 0)", "e > 1 (\\text{hyperbola})"),
            ("Comet LQi2017 Eccentricity", "e = 1.2 > 1 \\implies \\mathrm{hyperbolic}"),
            ("Return Prediction", "\\text{Never returns} \\implies \\mathrm{Answer: (e)}"),
        ],
        row_h=58.0,
        eq_size=10.3,
    )
    return c


def fr2017_q5_sol() -> GGBCanvas:
    """2017 FR Q5: Geometric Distance to the Horizon (h = 1.8 m -> d = 4.8 km)."""
    c = GGBCanvas(800, 440, theme="ggb_match", title="2017 FR Q5 Solution")
    c.label(238.0, 28.0, "Tangent-Line Right Triangle to Geometric Horizon", color="black", size=12.2, bold=True, anchor="middle")

    cx, cy = 226.0, 272.0
    R = 132.0
    # Earth circle (exaggerated observer height h_px = 58 px for crisp triangle geometry)
    c.circle(cx, cy, R, stroke="teal", fill="sky", width=2.2, fill_opacity=0.18)

    # Observer vertically above Earth center at (cx, cy - R - h_px)
    h_px = 68.0
    obs = (cx, cy - R - h_px)
    # Exact tangent point T on right side: cos(theta) = R / (R + h_px)
    theta = math.acos(R / (R + h_px))
    tx = cx + R * math.sin(theta)
    ty = cy - R * math.cos(theta)

    # Shaded right triangle O - T - Observer
    c.polygon([(cx, cy), (tx, ty), obs], stroke="none", fill="crimson", fill_opacity=0.10, layer="fills")
    c.segment((cx, cy), obs, color="blue", width=2.0)
    c.segment((cx, cy), (tx, ty), color="teal", width=2.2)
    c.segment(obs, (tx, ty), color="crimson", width=2.6)
    c.right_angle((tx, ty), (cx, cy), obs, size=12.0, color="teal")

    c.point(cx, cy, label="O (Earth center)", color="ink", r=4.0, offset=(0, 18), anchor="middle", avoid_collisions=False, label_size=9.4)
    c.point(cx, cy - R, label="Surface", color="teal", r=4.0, offset=(-12, 4), anchor="end", avoid_collisions=False, label_size=9.0, label_color="teal")
    c.point(obs[0], obs[1], label="Observer (h = 1.8 m)", color="crimson", r=5.2, offset=(12, -4), anchor="start", avoid_collisions=False, label_size=9.6, label_color="crimson")
    c.point(tx, ty, label="Horizon (tangent)", color="teal", r=5.2, offset=(12, 4), anchor="start", avoid_collisions=False, label_size=9.6, label_color="teal")

    # Side labels
    c.label(cx - 10.0, cy - R * 0.55, "R_⊕", color="blue", size=10.6, math=True, anchor="end")
    c.label(cx - 10.0, cy - R - h_px * 0.5, "h", color="crimson", size=10.4, math=True, anchor="end")
    c.label((cx + tx) / 2.0 + 10.0, (cy + ty) / 2.0 + 12.0, "R_⊕", color="teal", size=10.6, math=True, anchor="start")
    c.label((obs[0] + tx) / 2.0 + 12.0, (obs[1] + ty) / 2.0 - 8.0, "d = 4.8 km", color="crimson", size=10.4, bold=True, anchor="start")
    c.label(238.0, 418.0, "(Height h exaggerated for geometric clarity; h ≪ R_⊕)", color="muted", size=9.0, italic=True, anchor="middle")

    info_card(
        c, 474.0, 34.0, 304.0,
        "Horizon Distance Derivation",
        [
            ("Pythagorean Right Triangle", "d^2 + R_\\oplus^2 = (R_\\oplus + h)^2"),
            ("Small-Height Approximation", "d = \\sqrt{h(2R_\\oplus + h)} \\approx \\sqrt{2 R_\\oplus h}"),
            ("Given Parameters", "R_\\oplus = 6.371\\times10^6\\,\\mathrm{m},\\quad h = 1.8\\,\\mathrm{m}"),
            ("Computed Distance", "d = \\sqrt{2.294\\times10^7}\\,\\mathrm{m} = 4789\\,\\mathrm{m}"),
            ("Correct Option", "d \\approx 4.8\\,\\mathrm{km} \\implies \\mathrm{Answer: (b)}"),
        ],
        row_h=58.0,
        eq_size=10.5,
    )
    return c


def fr2017_q6_sol() -> GGBCanvas:
    """2017 FR Q6: Combined Magnitude of Star Split into N Constant-Density Identical Stars."""
    c = GGBCanvas(800, 440, theme="ggb_match", title="2017 FR Q6 Solution")
    c.label(248.0, 26.0, "Magnitude Brightening Δm(N) for a Star Split into N Stars", color="black", size=11.8, bold=True, anchor="middle")

    p = Plot2D(
        c,
        rect=(74.0, 56.0, 384.0, 224.0),
        xlim=(0.0, 2.1),
        ylim=(-5.4, 0.3),
        xlabel="Number of Split Stars N (log scale)",
        ylabel="Magnitude Shift m − m₀",
        xticks=[],
        yticks=[-5, -4, -3, -2, -1, 0],
        yfmt="{:.0f}",
    )
    for n_val in [1, 3, 10, 30, 100]:
        px = p.tx(math.log10(n_val))
        c.segment((px, p.y0 + p.h), (px, p.y0 + p.h + 5.0), color="ink", width=1.3)
        c.label(px, p.y0 + p.h + 18.0, f"{n_val}", color="ink", size=11.0, anchor="middle", halo=False)
    lx = np.linspace(0.0, 2.05, 120)
    p.curve(lx, -2.5 * lx, color="muted", width=1.6, dash="5,4")
    p.curve(lx, -1.0 * lx, color="amber", width=1.6, dash="4,4")
    p.curve(lx, -(2.5 / 3.0) * lx, color="crimson", width=2.8)
    p.marker(1.0, -2.5 / 3.0, color="crimson", r=4.6)
    c.label(p.tx(1.0) - 8.0, p.ty(-2.5 / 3.0) + 18.0, "N=10: Δm = −0.83", color="crimson", size=9.0, bold=True, anchor="end")
    p.marker(2.0, -5.0 / 3.0, color="crimson", r=4.6)

    c.label(p.tx(1.52), p.ty(-0.42), "Exact: −(2.5/3) log₁₀ N", color="crimson", size=9.2, bold=True, anchor="middle")
    c.label(p.tx(1.42), p.ty(-2.05), "−log₁₀ N", color="amber", size=8.8, anchor="start")
    c.label(p.tx(1.48), p.ty(-4.25), "−2.5 log₁₀ N (fixed R)", color="muted", size=8.8, anchor="middle")

    # Bottom schematic: 1 sphere of radius R -> N=8 spheres of radius R/2 (double total area!)
    draw_box(c, 74.0, 326.0, 384.0, 88.0)
    c.label(266.0, 344.0, "Example N = 8 (Constant ρ, T): r = R/2 ⇒ Total Area = 8(R/2)² = 2×", color="black", size=9.4, bold=True, anchor="middle")
    c.circle(136.0, 382.0, 24.0, stroke="amber", fill="gold_fill", width=2.0, fill_opacity=0.40)
    c.label(136.0, 386.0, "R", color="ink", size=10.2, math=True, anchor="middle")
    c.vector((176.0, 382.0), (222.0, 382.0), color="crimson", width=2.2, label="Split (N)", label_offset=(0, -12), label_size=8.8)
    for idx in range(8):
        col_i = idx % 4
        row_i = idx // 4
        c.circle(254.0 + col_i * 28.0, 369.0 + row_i * 26.0, 10.0, stroke="amber", fill="gold_fill", width=1.6, fill_opacity=0.40)
    c.label(372.0, 386.0, "r = R N⁻¹/³", color="crimson", size=9.6, bold=True, anchor="start")

    info_card(
        c, 480.0, 34.0, 300.0,
        "Constant-Density Splitting",
        [
            ("Volume Conservation (Fixed ρ)", "R^3 = N r^3 \\implies r = R N^{-1/3}"),
            ("Combined Surface Area", "A_{\\mathrm{tot}} = N(4\\pi r^2) = N^{1/3} A_0"),
            ("Luminosity Ratio (Same T)", "L / L_0 = A_{\\mathrm{tot}} / A_0 = N^{1/3}"),
            ("Pogson's Magnitude Formula", "m = m_0 - 2.5\\log_{10}(N^{1/3})"),
            ("Correct Option", "m = m_0 - (2.5/3)\\log N \\implies \\mathrm{(c)}"),
        ],
        row_h=58.0,
        eq_size=10.4,
    )
    return c


def fr2017_q7_8_sol() -> GGBCanvas:
    """2017 FR Q7-8: Black Hole Horizon Area & Split Hawking Luminosity Scaling (L = N^3 L_0)."""
    c = GGBCanvas(800, 440, theme="ggb_match", title="2017 FR Q7-8 Solution")
    c.label(248.0, 26.0, "Hawking Radiation Scaling for N Split Black Holes (m = M/N)", color="black", size=11.8, bold=True, anchor="middle")

    p = Plot2D(
        c,
        rect=(76.0, 58.0, 382.0, 310.0),
        xlim=(0.0, 2.05),
        ylim=(-4.2, 6.2),
        xlabel="log₁₀(N)  (number of split black holes)",
        ylabel="log₁₀(Ratio to Original BH)",
        xticks=[0.0, 0.5, 1.0, 1.5, 2.0],
        yticks=[-4, -2, 0, 2, 4, 6],
        xfmt="{:.1f}",
        yfmt="{:.0f}",
    )

    lx = np.linspace(0.0, 2.0, 120)
    p.hline(0.0, color="muted", dash="4,3", width=1.1)
    p.curve(lx, -2.0 * lx, color="muted", width=1.8, dash="5,4")
    p.curve(lx, -1.0 * lx, color="blue", width=2.2)
    p.curve(lx, 1.0 * lx, color="teal", width=2.2)
    p.curve(lx, 3.0 * lx, color="crimson", width=2.8)

    p.marker(1.0, 3.0, label="N=10: L = 1000 L₀", color="crimson", r=5.0, offset=(-8, -14), label_size=9.2)
    c.label(p.tx(1.38), p.ty(4.85), "L_{tot} / L₀ = N³", color="crimson", size=9.8, bold=True, anchor="end")
    c.label(p.tx(1.62), p.ty(2.15), "T_H / T₀ = N", color="teal", size=9.4, bold=True, anchor="middle")
    c.label(p.tx(1.62), p.ty(-1.05), "A_{tot} / A₀ = N⁻¹", color="blue", size=9.4, bold=True, anchor="middle")
    c.label(p.tx(1.52), p.ty(-3.60), "A_{each} / A₀ = N⁻²", color="muted", size=9.0, anchor="middle")

    info_card(
        c, 480.0, 34.0, 300.0,
        "Horizon Area & Hawking Power",
        [
            ("Horizon Area (Q7: R_s = 2GM/c²)", "A = 4\\pi R_s^2 = 16\\pi G^2 M^2 / c^4"),
            ("Each Split BH (m = M / N)", "A_{\\mathrm{small}} = A_0 / N^2,\\quad T_{\\mathrm{small}} = N T_0"),
            ("Single-BH Hawking Luminosity", "L_{\\mathrm{small}} = A_{\\mathrm{small}} \\sigma T_{\\mathrm{small}}^4 = N^2 L_0"),
            ("Total Combined Luminosity (Q8)", "L = N \\cdot (N^2 L_0) = N^3 L_0"),
            ("Correct Options", "\\mathrm{Q7: (a)},\\qquad \\mathrm{Q8: (e)} L = N^3 L_0"),
        ],
        row_h=58.0,
        eq_size=10.3,
    )
    return c


def fr2017_q9_sol() -> GGBCanvas:
    """2017 FR Q9: Quasar Causality Size Upper Bound (D <= c Delta t = 173 AU)."""
    c = GGBCanvas(800, 440, theme="ggb_match", title="2017 FR Q9 Solution")
    c.label(244.0, 28.0, "Relativistic Light-Travel Causality Constraint on Quasar Size", color="black", size=11.8, bold=True, anchor="middle")

    # Left: Quasar emitting sphere of diameter D
    qx, qy, rq = 148.0, 174.0, 68.0
    c.circle(qx, qy, rq, stroke="purple", fill="purple", width=2.2, fill_opacity=0.14)
    c.circle(qx, qy, 12.0, stroke="black", fill="black", width=1.6, fill_opacity=0.85)
    c.label(qx, qy + 26.0, "SMBH + Disk", color="purple", size=9.0, bold=True, anchor="middle")

    # Near edge & far edge points
    p_far = (qx - rq, qy)
    p_near = (qx + rq, qy)
    c.point(p_far[0], p_far[1], label="Far edge", color="crimson", r=5.0, offset=(0, -14), anchor="middle", avoid_collisions=False, label_size=9.2, label_color="crimson")
    c.point(p_near[0], p_near[1], label="Near edge", color="teal", r=5.0, offset=(0, -14), anchor="middle", avoid_collisions=False, label_size=9.2, label_color="teal")

    # Light-crossing diameter bracket
    c.vector((qx - rq, qy + rq + 22.0), (qx + rq, qy + rq + 22.0), color="crimson", width=2.0, double_arrow=True, label="D ≤ c Δt = 173 AU", label_offset=(0, 18), label_size=9.8)

    # Wavefronts traveling right toward Earth observer
    obs_x = 428.0
    c.vector((p_near[0] + 10.0, qy - 18.0), (obs_x - 16.0, qy - 18.0), color="teal", width=2.0, label="t_{near}", label_offset=(0, -12), math_label=True, label_size=9.4)
    c.vector((p_far[0] + 10.0, qy + 18.0), (obs_x - 16.0, qy + 18.0), color="crimson", width=2.0, dash="5,3", label="t_{far} = t_{near} + D/c", label_offset=(48, 16), math_label=True, label_size=9.2)
    c.point(obs_x, qy, label="Earth", color="blue", r=5.6, offset=(0, -16), anchor="middle", avoid_collisions=False, label_size=9.8, label_color="blue")

    # Bottom schematic pulse box showing coherent variability timescale Delta t < 1 day
    draw_box(c, 50.0, 304.0, 392.0, 108.0)
    c.label(246.0, 324.0, "Observed Quasar Light Curve (Coherent Variation Δt ≤ 1 day)", color="black", size=9.8, bold=True, anchor="middle")
    xs = np.linspace(80.0, 412.0, 180)
    ys = 392.0 - 44.0 * np.exp(-((xs - 246.0) / 38.0) ** 2)
    c.segment((74.0, 394.0), (420.0, 394.0), color="ink", width=1.3)
    c.polyline(list(zip(xs, ys)), stroke="purple", width=2.4)
    c.vector((208.0, 368.0), (284.0, 368.0), color="crimson", width=1.8, double_arrow=True, label="Δt < 1 day", label_offset=(0, -12), label_size=9.2)

    info_card(
        c, 474.0, 34.0, 304.0,
        "Causality Upper Bound",
        [
            ("Variability Timescale", "\\Delta t = 1\\,\\mathrm{day} = 86,400\\,\\mathrm{s}"),
            ("Light-Crossing Constraint", "D \\le c\\,\\Delta t"),
            ("Maximum Diameter (Meters)", "D \\le 2.590 \\times 10^{13}\\,\\mathrm{m}"),
            ("Convert to AU (1.496×10¹¹ m)", "D \\le 173.1\\,\\mathrm{AU}"),
            ("Best Upper Bound Option", "170\\,\\mathrm{AU} \\implies \\mathrm{Answer: (b)}"),
        ],
        row_h=58.0,
        eq_size=10.5,
    )
    return c


def fr2017_q10_desc() -> GGBCanvas:
    """2017 FR Q10 Desc: Neutral Sphere3D globe with Caltech and MIT locations."""
    c = GGBCanvas(620, 400, theme="ggb_match", title="2017 FR Q10 Setup")
    c.label(310.0, 28.0, "Spherical Earth Geodesic: Caltech → Great Dome of MIT", color="black", size=12.2, bold=True, anchor="middle")

    sp = Sphere3D(c, cx=310.0, cy=214.0, radius=154.0, az_deg=-96.0, el_deg=26.0)
    sp.draw_outline(stroke="ink", fill="sky", width=2.2, fill_opacity=0.10)
    # Equator
    sp.draw_great_circle([0, 0, 1], color="muted", front_width=1.4, back_width=1.0, back_dash="4,4")

    def latlon(lat_deg: float, lon_deg: float) -> np.ndarray:
        la, lo = math.radians(lat_deg), math.radians(lon_deg)
        return np.array([math.cos(la) * math.cos(lo), math.cos(la) * math.sin(lo), math.sin(la)])

    np_vec = np.array([0.0, 0.0, 1.0])
    cal = latlon(34.1377, -118.1253)
    mit = latlon(42.3601, -71.0942)

    # Meridians & great-circle geodesic
    sp.draw_geodesic_arc(np_vec, cal, color="muted", front_width=1.4)
    sp.draw_geodesic_arc(np_vec, mit, color="muted", front_width=1.4)
    sp.draw_geodesic_arc(cal, mit, color="crimson", front_width=2.8)

    for v, lbl, col, off, anc in [
        (np_vec, "North Pole", "ink", (0, -14), "middle"),
        (cal, "Caltech (34.1°N, 118.1°W)", "blue", (-12, 8), "end"),
        (mit, "MIT (42.4°N, 71.1°W)", "teal", (12, -6), "start"),
    ]:
        sx, sy, _ = sp.project(v)
        c.point(sx, sy, label=lbl, color=col, r=5.2, offset=off, anchor=anc, avoid_collisions=False, label_size=9.6, label_color=col)

    c.label(310.0, 386.0, "Spherical Earth (R_⊕ = 6371 km); find shortest great-circle flight distance", color="muted", size=9.4, italic=True, anchor="middle")
    return c


def fr2017_q10_sol() -> GGBCanvas:
    """2017 FR Q10 Sol: Exact Sphere3D Spherical Triangle N-Caltech-MIT (d = 4153 km)."""
    c = GGBCanvas(800, 440, theme="ggb_match", title="2017 FR Q10 Solution")
    c.label(238.0, 28.0, "Spherical Triangle N–Caltech–MIT (Great-Circle Geodesic)", color="black", size=12.0, bold=True, anchor="middle")

    sp = Sphere3D(c, cx=238.0, cy=234.0, radius=164.0, az_deg=-96.0, el_deg=26.0)
    sp.draw_outline(stroke="ink", fill="sky", width=2.1, fill_opacity=0.09)
    sp.draw_great_circle([0, 0, 1], color="muted", front_width=1.4, back_width=1.0, back_dash="4,4")

    def latlon(lat_deg: float, lon_deg: float) -> np.ndarray:
        la, lo = math.radians(lat_deg), math.radians(lon_deg)
        return np.array([math.cos(la) * math.cos(lo), math.cos(la) * math.sin(lo), math.sin(la)])

    np_vec = np.array([0.0, 0.0, 1.0])
    cal = latlon(34.1377, -118.1253)
    mit = latlon(42.3601, -71.0942)

    # Full spherical triangle sides
    sp.draw_geodesic_arc(np_vec, cal, color="blue", front_width=2.4)
    sp.draw_geodesic_arc(np_vec, mit, color="teal", front_width=2.4)
    sp.draw_geodesic_arc(cal, mit, color="crimson", front_width=3.0)

    # Vertices
    for v, lbl, col, off, anc in [
        (np_vec, "N (Pole)", "black", (0, -14), "middle"),
        (cal, "Caltech", "blue", (-12, 10), "end"),
        (mit, "MIT", "teal", (12, -4), "start"),
    ]:
        sx, sy, _ = sp.project(v)
        c.point(sx, sy, label=lbl, color=col, r=5.2, offset=off, anchor=anc, avoid_collisions=False, label_size=9.8, label_color=col)

    # Midpoint arc labels
    m_nc = sp.project((np_vec + cal) / np.linalg.norm(np_vec + cal))
    m_nm = sp.project((np_vec + mit) / np.linalg.norm(np_vec + mit))
    m_cm = sp.project((cal + mit) / np.linalg.norm(cal + mit))
    p_np = sp.project(np_vec)

    c.label(m_nc[0] - 12.0, m_nc[1] - 4.0, "90°−φ₂ = 55.9°", color="blue", size=9.0, bold=True, anchor="end")
    c.label(m_nm[0] + 12.0, m_nm[1] - 4.0, "90°−φ₁ = 47.6°", color="teal", size=9.0, bold=True, anchor="start")
    c.label(m_cm[0] + 4.0, m_cm[1] + 22.0, "θ = 37.35° (4153 km)", color="crimson", size=9.6, bold=True, anchor="middle")
    c.label(p_np[0], p_np[1] + 28.0, "Δλ = 47.03°", color="purple", size=9.2, bold=True, anchor="middle")

    info_card(
        c, 474.0, 34.0, 304.0,
        "Spherical Law of Cosines",
        [
            ("Latitudes & Δλ", "\\phi_1 = 42.36^\\circ,\\; \\phi_2 = 34.14^\\circ,\\; \\Delta\\lambda = 47.03^\\circ"),
            ("Great-Circle Cosine Formula", "\\cos\\theta = \\sin\\phi_1\\sin\\phi_2 + \\cos\\phi_1\\cos\\phi_2\\cos\\Delta\\lambda"),
            ("Evaluate cos θ", "\\cos\\theta = 0.3781 + 0.4169 = 0.7950"),
            ("Angular Separation θ", "\\theta = 0.6518\\,\\mathrm{rad} (37.35^\\circ)"),
            ("Geodesic Distance (R_⊕ θ)", "d = 4153\\,\\mathrm{km} \\approx 4160\\,\\mathrm{km} \\implies \\mathrm{(b)}"),
        ],
        row_h=58.0,
        eq_size=10.1,
    )
    return c


def fr2017_q11_desc() -> GGBCanvas:
    """2017 FR Q11 Desc: Neutral elliptical rocket trajectory around Earth focus."""
    c = GGBCanvas(620, 380, theme="ggb_match", title="2017 FR Q11 Setup")
    c.label(310.0, 28.0, "Elliptical Rocket Trajectory (Semi-Major Axis a, Earth at Focus)", color="black", size=12.0, bold=True, anchor="middle")

    a_px = 166.0
    e_val = 0.58
    cx, cy = 310.0, 206.0
    fx, fy = cx + a_px * e_val, cy

    orb = Orbit2D(c, fx=fx, fy=fy, a=a_px, e=e_val, omega_deg=0.0)
    orb.draw(stroke="blue", width=2.4)

    # Earth disk centered at focus (slightly larger than r_p to reflect ballistic suborbital intersection visually, or tangent!)
    c.circle(fx, fy, 42.0, stroke="teal", fill="sky", width=2.0, fill_opacity=0.25)
    c.point(fx, fy, label="Earth (M)", color="teal", r=3.5, offset=(0, 16), anchor="middle", avoid_collisions=False, label_size=9.4, label_color="teal")

    # Rocket on bound ellipse at nu = 115 deg
    nu_r = math.radians(115.0)
    rx, ry = orb.pos_from_nu(nu_r)
    c.point(rx, ry, label="Caltech rocket (m)", color="crimson", r=5.4, offset=(12, 16), anchor="start", avoid_collisions=False, label_size=9.8, label_color="crimson")
    orb.draw_velocity_vector(nu_r, length=56.0, prograde=True, color="blue", label="v_i")

    c.dashed((cx - a_px, cy), (cx + a_px, cy), color="muted", width=1.3, dash="4,4")
    c.vector((cx, cy + 126.0), (cx + a_px, cy + 126.0), color="ink", width=1.6, double_arrow=True, label="Semi-major axis a", label_offset=(0, 18), label_size=9.8)
    c.label(310.0, 366.0, "Find minimum collision energy transfer ΔE needed for the rocket to escape Earth", color="muted", size=9.4, italic=True, anchor="middle")
    return c


def fr2017_q11_sol() -> GGBCanvas:
    """2017 FR Q11 Sol: Deflecting Bound Ellipse (E = -GMm/2a) to Parabolic Escape (E = 0)."""
    c = GGBCanvas(800, 440, theme="ggb_match", title="2017 FR Q11 Solution")
    c.label(238.0, 28.0, "Minimum Energy Transfer: Ellipse (E_i) → Parabolic Escape (E_f = 0)", color="black", size=11.6, bold=True, anchor="middle")

    a_px = 148.0
    e_val = 0.56
    cx, cy = 224.0, 232.0
    fx, fy = cx + a_px * e_val, cy
    clip_id = c.add_clip_rect(26.0, 48.0, 424.0, 344.0)

    orb = Orbit2D(c, fx=fx, fy=fy, a=a_px, e=e_val, omega_deg=0.0)
    orb.draw(stroke="blue", width=2.4)

    # Earth at true focus
    c.circle(fx, fy, 38.0, stroke="teal", fill="sky", width=2.0, fill_opacity=0.25)
    c.point(fx, fy, label="Earth (M)", color="teal", r=3.4, offset=(0, 15), anchor="middle", avoid_collisions=False, label_size=9.0, label_color="teal")

    # Collision point at periapsis-adjacent angle nu = 70 deg -> boost tangentially onto parabolic escape!
    nu_hit = math.radians(78.0)
    rx, ry = orb.pos_from_nu(nu_hit)
    r_hit = math.hypot(rx - fx, ry - fy)
    # Parabolic trajectory tangent to ellipse at (rx, ry): simple clean escape curve curving outward away from focus!
    tx, ty = orb.tangent_unit(nu_hit, prograde=True)
    # Outward normal from focus at hit point:
    ux, uy = (rx - fx) / r_hit, (ry - fy) / r_hit
    s_arr = np.linspace(0.0, 240.0, 80)
    px_par = rx + s_arr * tx + 0.0020 * (s_arr ** 2) * (-ux * 0.25 + tx * 0.0)
    py_par = ry + s_arr * ty + 0.0020 * (s_arr ** 2) * (-uy * 0.25)
    c.polyline(list(zip(px_par, py_par)), stroke="crimson", width=2.6, dash="6,3", clip_id=clip_id)

    c.point(rx, ry, label="Collision boost (+ΔE)", color="crimson", r=5.6, offset=(12, -10), anchor="start", avoid_collisions=False, label_size=9.4, label_color="crimson")
    c.vector((rx, ry), (rx + 46.0 * tx, ry + 46.0 * ty), color="blue", width=2.2)
    c.vector((rx + 46.0 * tx, ry + 46.0 * ty), (rx + 84.0 * tx, ry + 84.0 * ty), color="crimson", width=2.5)

    c.label(112.0, 108.0, "Parabolic escape (E_f = 0)", color="crimson", size=9.6, bold=True, anchor="middle")
    c.label(144.0, 344.0, "Bound ellipse (E_i = −GMm/2a)", color="blue", size=9.4, bold=True, anchor="middle")
    c.label(238.0, 412.0, "Total mechanical energy depends ONLY on semi-major axis a, not collision location", color="muted", size=9.0, italic=True, anchor="middle")

    info_card(
        c, 474.0, 34.0, 304.0,
        "Orbital Energy Balance",
        [
            ("Initial Bound Ellipse Energy", "E_i = -GMm / (2a)"),
            ("Minimum Escape Condition", "E_f = 0 (\\text{parabolic, } v_\\infty = 0)"),
            ("Energy Conservation", "\\Delta E = E_f - E_i"),
            ("Required Energy Transfer", "\\Delta E = 0 - (-GMm / 2a) = GMm / (2a)"),
            ("Correct Option", "\\Delta E = GMm/(2a) \\implies \\mathrm{Answer: (c)}"),
        ],
        row_h=58.0,
        eq_size=10.5,
    )
    return c


def fr2017_q13_desc() -> GGBCanvas:
    """2017 FR Q13 Desc: Neutral Sphere3D sky dome at Geographic South Pole (phi = -90 deg)."""
    c = GGBCanvas(620, 400, theme="ggb_match", title="2017 FR Q13 Setup")
    c.label(310.0, 28.0, "Observer's Sky Dome at the Geographic South Pole (φ = −90°)", color="black", size=12.0, bold=True, anchor="middle")

    sp = Sphere3D(c, cx=310.0, cy=206.0, radius=146.0, az_deg=-32.0, el_deg=22.0)
    sp.draw_outline(stroke="ink", fill="plane_fill", width=2.1, fill_opacity=0.06)
    sp.draw_great_circle([0, 0, 1], color="ink", front_width=2.2, back_width=1.4, fill="plane_fill", fill_opacity=0.28)
    sp.vector_3d(np.zeros(3), np.array([0.0, 0.0, 1.0]), color="blue", width=2.0)

    p_z = sp.project(np.array([0.0, 0.0, 1.0]))
    p_o = sp.project(np.zeros(3))
    c.point(p_z[0], p_z[1], label="Zenith = SCP", color="blue", r=5.0, offset=(0, -14), anchor="middle", avoid_collisions=False, label_size=10.2, label_color="blue")
    c.point(p_o[0], p_o[1], label="Observer", color="crimson", r=4.8, offset=(12, 12), anchor="start", avoid_collisions=False, label_size=9.8, label_color="crimson")
    c.label(486.0, 232.0, "Horizon = Celestial Equator", color="ink", size=9.6, bold=True, anchor="start")
    c.label(310.0, 386.0, "Date: December 21 (Southern Summer Solstice, δ_⊙ = −23.44°); describe shadow motion", color="muted", size=9.2, italic=True, anchor="middle")
    return c


def fr2017_q13_sol() -> GGBCanvas:
    """2017 FR Q13 Sol: Sphere3D South Pole Dec 21 Constant Sun Altitude (23.44 deg) & 360 deg Shadow."""
    c = GGBCanvas(800, 440, theme="ggb_match", title="2017 FR Q13 Solution")
    c.label(238.0, 28.0, "South Pole on Dec 21: Constant h_⊙ = 23.44° & 360° Shadow", color="black", size=11.8, bold=True, anchor="middle")

    sp = Sphere3D(c, cx=238.0, cy=234.0, radius=164.0, az_deg=-32.0, el_deg=22.0)
    sp.draw_outline(stroke="ink", fill="plane_fill", width=2.1, fill_opacity=0.06)
    sp.draw_great_circle([0, 0, 1], color="ink", front_width=2.2, back_width=1.4, fill="plane_fill", fill_opacity=0.28)
    sp.vector_3d(np.zeros(3), np.array([0.0, 0.0, 1.0]), color="blue", width=1.8)

    # Exact diurnal Sun circle at constant altitude h = 23.44 deg!
    h_rad = math.radians(23.44)
    ts = np.linspace(0.0, 2.0 * math.pi, 160)
    sun_circle = np.array([[math.cos(h_rad) * math.cos(t), math.cos(h_rad) * math.sin(t), math.sin(h_rad)] for t in ts])
    sp.draw_curve_3d(sun_circle, color="amber", front_width=2.6, back_width=1.5, back_dash="5,4")

    # 360-degree constant-radius ground shadow circle on horizon plane (radius 0.44 R)
    sh_r = 0.44
    sh_circle = np.array([[sh_r * math.cos(t), sh_r * math.sin(t), 0.0] for t in ts])
    sp.draw_curve_3d(sh_circle, color="crimson", front_width=2.2, back_width=1.8, back_dash="4,3")

    # Sun at azimuth 40 deg, ray through observer to opposite shadow tip!
    az = math.radians(38.0)
    s_pos = np.array([math.cos(h_rad) * math.cos(az), math.cos(h_rad) * math.sin(az), math.sin(h_rad)])
    sh_tip = np.array([-sh_r * math.cos(az), -sh_r * math.sin(az), 0.0])
    ps = sp.project(s_pos)
    po = sp.project(np.zeros(3))
    pt = sp.project(sh_tip)
    pz = sp.project(np.array([0.0, 0.0, 1.0]))

    c.dashed((ps[0], ps[1]), (pt[0], pt[1]), color="amber", width=1.6, dash="4,3")
    c.segment((po[0], po[1]), (pt[0], pt[1]), color="crimson", width=3.2)
    c.body(ps[0], ps[1], 9.5, kind="sun")
    c.label(ps[0] + 10.0, ps[1] - 16.0, "Sun (h = 23.44°)", color="amber", size=9.2, bold=True, anchor="start")
    c.point(pz[0], pz[1], label="Z = SCP", color="blue", r=4.6, offset=(0, -14), anchor="middle", avoid_collisions=False, label_size=9.8, label_color="blue")
    c.point(po[0], po[1], label="You", color="black", r=4.2, offset=(12, 8), anchor="start", avoid_collisions=False, label_size=9.2)
    c.label(pt[0] - 8.0, pt[1] + 22.0, "360° shadow circle", color="crimson", size=9.4, bold=True, anchor="middle")
    c.label(112.0, 178.0, "24h parallel track", color="amber", size=9.2, bold=True, anchor="end")

    info_card(
        c, 474.0, 34.0, 304.0,
        "South Pole Solstice Sky",
        [
            ("South Pole Geometry", "\\phi = -90^\\circ \\implies \\text{SCP at Zenith}"),
            ("Altitude–Declination Identity", "h_\\odot = -\\delta_\\odot"),
            ("December 21 Solstice", "\\delta_\\odot = -23.44^\\circ \\implies h_\\odot = +23.44^\\circ"),
            ("24-Hour Shadow Path", "\\text{Constant length, sweeps } 360^\\circ\\text{ circle}"),
            ("Correct Option", "\\text{Up all day, } 360^\\circ\\text{ shadow} \\implies \\mathrm{(d)}"),
        ],
        row_h=58.0,
        eq_size=10.3,
    )
    return c


def fr2017_q14_sol() -> GGBCanvas:
    """2017 FR Q14 Sol (Additive for Bucket A): Lunar Transit Angular Ratio -> 1.12x10^6 km."""
    c = GGBCanvas(800, 440, theme="ggb_match", title="2017 FR Q14 Solution")
    c.label(244.0, 28.0, "Lunar Solar Transit Angular Ratio Geometry (θ_⊙ / θ_{Moon} = 3.0)", color="black", size=11.6, bold=True, anchor="middle")

    # Left: Apparent disk comparison (exact 3:1 ratio!)
    sx, sy = 96.0, 198.0
    r_sun = 54.0
    r_moon = r_sun / 3.0  # Exact 18.0 px!
    c.circle(sx, sy, r_sun, stroke="amber", fill="gold_fill", width=2.2, fill_opacity=0.35)
    c.circle(sx + 8.0, sy - 6.0, r_moon, stroke="black", fill="ink", width=1.6, fill_opacity=0.88)
    c.label(sx, sy - r_sun - 14.0, "Image ratio 3 : 1", color="amber", size=9.6, bold=True, anchor="middle")
    c.label(sx, sy + r_sun + 18.0, "θ_⊙ = 32′", color="amber", size=9.4, bold=True, anchor="middle")
    c.label(sx, sy + r_sun + 34.0, "θ_{Moon} = 10.67′", color="crimson", size=9.4, bold=True, anchor="middle")

    # Right: Side-view cone from Satellite (right) to Moon (middle) to Sun (far left)
    sat = (434.0, 204.0)
    mx = 276.0
    rm_side = 28.0
    c.circle(mx, 204.0, rm_side, stroke="black", fill="plane_fill", width=2.0, fill_opacity=0.45)
    c.label(mx, 204.0 - rm_side - 14.0, "Moon (D = 3475 km)", color="ink", size=9.4, bold=True, anchor="middle")

    c.segment((mx, 204.0 - rm_side), sat, color="crimson", width=2.2)
    c.segment((mx, 204.0 + rm_side), sat, color="crimson", width=2.2)
    c.dashed((mx - 76.0, 204.0), sat, color="muted", width=1.3, dash="4,4")
    c.point(sat[0], sat[1], label="Satellite", color="blue", r=5.4, offset=(0, -16), anchor="middle", avoid_collisions=False, label_size=9.8, label_color="blue")
    c.angle_arc(sat, (mx, 204.0 - rm_side), (mx, 204.0 + rm_side), r=56.0, label="10.67'", color="crimson", label_size=9.6, label_radius_factor=1.45)

    c.vector((mx, 286.0), (sat[0], 286.0), color="blue", width=2.0, double_arrow=True, label="d = D_{Moon} / θ_{Moon} = 1.12×10⁶ km", label_offset=(0, 18), label_size=9.6)
    c.label(244.0, 396.0, "Official exam transit image preserved above; diagram shows exact distance inversion", color="muted", size=9.0, italic=True, anchor="middle")

    info_card(
        c, 474.0, 34.0, 304.0,
        "Satellite–Moon Distance",
        [
            ("Measured Image Diameter Ratio", "\\theta_\\odot / \\theta_{\\mathrm{Moon}} \\approx 3.0"),
            ("Apparent Lunar Diameter", "\\theta_{\\mathrm{Moon}} = 32' / 3 = 10.67'"),
            ("Convert to Radians", "\\theta_{\\mathrm{Moon}} = 3.103 \\times 10^{-3}\\,\\mathrm{rad}"),
            ("Lunar Diameter (2 R_Moon)", "D_{\\mathrm{Moon}} = 3474.8\\,\\mathrm{km}"),
            ("Satellite–Moon Distance", "d = D / \\theta = 1.12 \\times 10^6\\,\\mathrm{km} \\implies \\mathrm{(b)}"),
        ],
        row_h=58.0,
        eq_size=10.4,
    )
    return c


def fr2017_q15_sol() -> GGBCanvas:
    """2017 FR Q15: Spring Tide (Syzygy Constructive) vs Neap Tide (Quadrature Destructive)."""
    c = GGBCanvas(800, 440, theme="ggb_match", title="2017 FR Q15 Solution")
    c.label(240.0, 26.0, "Superposition of Lunar & Solar Quadrupolar Tidal Bulges", color="black", size=12.0, bold=True, anchor="middle")

    # Top panel: Spring Tide at Full Moon (Sun left, Earth center, Full Moon right)
    draw_box(c, 32.0, 48.0, 418.0, 166.0)
    c.label(241.0, 68.0, "Spring Tide (Full Moon Syzygy): Bulges Add Constructively", color="crimson", size=10.4, bold=True, anchor="middle")
    ex, ey = 241.0, 138.0
    # Combined large horizontal bulge
    c.ellipse(ex, ey, 68.0, 32.0, stroke="crimson", fill="sky", width=2.2, fill_opacity=0.28)
    c.circle(ex, ey, 26.0, stroke="teal", fill="teal", width=1.8, fill_opacity=0.35)
    c.label(ex, ey + 4.0, "Earth", color="black", size=8.8, bold=True, anchor="middle")
    c.body(86.0, ey, 16.0, kind="sun", label="Sun", label_offset=(0, 28))
    c.circle(394.0, ey, 10.5, stroke="ink", fill="gold_fill", width=1.8, fill_opacity=0.65)
    c.label(394.0, ey + 26.0, "Full Moon", color="crimson", size=9.2, bold=True, anchor="middle")
    c.vector((ex + 68.0, ey), (ex + 96.0, ey), color="crimson", width=2.0)
    c.vector((ex - 68.0, ey), (ex - 96.0, ey), color="crimson", width=2.0)
    c.label(ex, ey + 52.0, "Max tidal amplitude = A_{Moon} + A_{Sun} (≈ 1.46 A_{Moon})", color="crimson", size=9.0, anchor="middle")

    # Bottom panel: Neap Tide at First Quarter (Sun left, Moon top -> orthogonal)
    draw_box(c, 32.0, 232.0, 418.0, 178.0)
    c.label(241.0, 252.0, "Neap Tide (First Quarter): Orthogonal Bulges Partially Cancel", color="blue", size=10.4, bold=True, anchor="middle")
    ey2 = 338.0
    c.ellipse(ex, ey2, 42.0, 48.0, stroke="blue", fill="sky", width=2.0, fill_opacity=0.22)
    c.circle(ex, ey2, 26.0, stroke="teal", fill="teal", width=1.8, fill_opacity=0.35)
    c.label(ex, ey2 + 4.0, "Earth", color="black", size=8.8, bold=True, anchor="middle")
    c.body(86.0, ey2, 16.0, kind="sun", label="Sun", label_offset=(0, 28))
    c.circle(ex, ey2 - 64.0, 9.5, stroke="ink", fill="plane_fill", width=1.6, fill_opacity=0.55)
    c.label(ex + 16.0, ey2 - 60.0, "1st Quarter", color="blue", size=9.0, bold=True, anchor="start")
    c.label(ex, ey2 + 60.0, "Min tidal amplitude = A_{Moon} − A_{Sun} (≈ 0.54 A_{Moon})", color="blue", size=9.0, anchor="middle")

    info_card(
        c, 474.0, 34.0, 304.0,
        "Quadrupolar Tidal Physics",
        [
            ("Tidal Potential Angular Form", "\\Phi_{\\mathrm{tidal}} \\propto (M / d^3)\\cos(2\\theta)"),
            ("Solar vs Lunar Tidal Strength", "F_{\\mathrm{Sun}} / F_{\\mathrm{Moon}} \\approx 0.46"),
            ("Constructive Alignment (Syzygy)", "\\mathrm{New or Full Moon} (\\theta = 0^\\circ, 180^\\circ)"),
            ("Destructive Alignment (Quadrature)", "\\mathrm{1st / 3rd Quarter} (\\theta = 90^\\circ)"),
            ("Largest Bulge Among Choices", "\\mathrm{Full Moon} \\implies \\mathrm{Answer: (a)}"),
        ],
        row_h=58.0,
        eq_size=10.4,
    )
    return c


def fr2017_q19_22_sol() -> GGBCanvas:
    """2017 FR Q19-22 Sol (Additive for Bucket A): Calibrated 8000 K / 6000 K Planck Spectra + Balmer Ticks."""
    c = GGBCanvas(800, 440, theme="ggb_match", title="2017 FR Q19-22 Solution")
    c.label(248.0, 26.0, "Balmer-Calibrated Binary Blackbody Spectra (8000 K & 6000 K)", color="black", size=11.8, bold=True, anchor="middle")

    p = Plot2D(
        c,
        rect=(70.0, 54.0, 388.0, 286.0),
        xlim=(100.0, 1250.0),
        ylim=(0.0, 18.2),
        xlabel="Calibrated Wavelength λ (nm)  [1 grid unit = 50 nm]",
        ylabel="Relative Spectral Flux F_λ (grid units)",
        xticks=[200, 400, 600, 800, 1000, 1200],
        yticks=[0, 5, 10, 15],
        xfmt="{:.0f}",
        yfmt="{:.0f}",
    )

    lams = np.linspace(110.0, 1240.0, 320)
    # Exact Planck curves with R_hot / R_cold = 0.61 -> H_{hot} = 15.3, H_{cold} = 9.7 (exact ratio 1.58!)
    b_hot = planck_b_lambda(lams, 8000.0)
    b_cold = planck_b_lambda(lams, 6000.0)
    # Scale so H_{cold} peaks at 9.70 -> H_{hot} with (R_hot/R_cold)^2 = (0.61)^2 = 0.3721 peaks at 15.29!
    scale_f = 9.70 / b_cold.max()
    f_cold = b_cold * scale_f
    f_hot = b_hot * scale_f * (0.61 ** 2)

    # Vertical Hydrogen Balmer calibration ticks
    for lam_b, lbl, y_frac, anc, dx in [
        (364.6, "Balmer lim", 0.95, "end", -5.0),
        (486.1, "Hβ (486)", 0.12, "start", 4.0),
        (656.3, "Hα (656)", 0.84, "start", 4.0),
    ]:
        p.vline(lam_b, color="muted", dash="3,3", width=1.2)
        c.label(p.tx(lam_b) + dx, p.ty(18.2 * y_frac), lbl, color="muted", size=8.4, anchor=anc)

    p.curve(lams, f_hot, color="blue", width=2.5)
    p.curve(lams, f_cold, color="rust", width=2.5)

    p.marker(362.2, float(f_hot.max()), color="blue", r=4.8)
    c.label(p.tx(362.2) + 12.0, p.ty(float(f_hot.max())) - 2.0, "Hot: 8000 K (H=15.3)", color="blue", size=8.8, bold=True, anchor="start")
    p.marker(483.0, float(f_cold.max()), color="rust", r=4.8)
    c.label(p.tx(483.0) + 12.0, p.ty(float(f_cold.max())) - 2.0, "Cold: 6000 K (H=9.7)", color="rust", size=8.8, bold=True, anchor="start")
    c.label(248.0, 418.0, "Official spectrum image preserved above; exact Planck peaks give H_{hot}/H_{cold} = 1.58", color="muted", size=8.8, italic=True, anchor="middle")

    info_card(
        c, 480.0, 34.0, 300.0,
        "Q19–Q22 Spectral Derivation",
        [
            ("Q19: Balmer + Wien Peaks", "362\\,\\mathrm{nm} \\to 8000\\,\\mathrm{K},\\; 483\\,\\mathrm{nm} \\to 6000\\,\\mathrm{K} \\mathrm{(b)}"),
            ("Q20: Peak Flux F_max ∝ R² T⁵", "R_{\\mathrm{hot}}/R_{\\mathrm{cold}} = \\sqrt{1.58(6/8)^5} = 0.6 \\mathrm{(e)}"),
            ("Q21: Luminosity Share (53.2%)", "m_{\\mathrm{hot}} = 8.2 - 2.5\\log(0.532) = 8.9 \\mathrm{(c)}"),
            ("Q22: Exact Stefan–Boltzmann", "L_{\\mathrm{tot}} = 27.7\\,L_\\odot \\implies d = 259\\,\\mathrm{pc}"),
            ("Q22 Official Key Note", "\\text{Keyed (b) } 85\\,\\mathrm{pc} (\\text{author erratum noted})"),
        ],
        row_h=58.0,
        eq_size=10.0,
    )
    return c


def fr2017_q28_sol() -> GGBCanvas:
    """2017 FR Q28: Solar Depression Angles for Civil (-6), Nautical (-12), Astronomical (-18) Twilight."""
    c = GGBCanvas(800, 440, theme="ggb_match", title="2017 FR Q28 Solution")
    c.label(240.0, 28.0, "Solar Depression Angles Below Horizon for Twilight Regimes", color="black", size=11.8, bold=True, anchor="middle")

    # Observer at left edge looking toward western horizon, Sun arcs downward at 0, -6, -12, -18 deg (scaled 2.5x angularly for crisp sector legibility while labeled exact -6, -12, -18!)
    ox, oy = 76.0, 128.0
    R = 326.0
    # Wait: use exact 18 deg? Wait: at R = 340, 6 deg = 35.6 px — super legible even at 2.0x? Let's check exact 1.0x vs 1.5x:
    # At R = 330 px, 6 deg = 34.5 px, 12 deg = 68.6 px, 18 deg = 102 px, 24 deg = 134 px!
    # Wait: 34.5 px per band at TRUE 1:1 angle scale is PLENTY of room (2.5x font height!) — zero distortion needed!
    # Let's check: at true angle 6 deg, y drops by 330*sin(6°) = 34.5 px; at 12° -> 68.6 px; at 18° -> 102.0 px; at 26° -> 144.7 px.
    # Let's double-check 1.5x vs 1.0x: at TRUE 1:1 angles (with R = 340 px, oy = 110 px):
    # -6° -> y = 145.5, -12° -> y = 180.7, -18° -> y = 215.1, -26° -> y = 259.0! Wait: 35 px vertical gap is super crisp AND 100% angle-faithful!
    oy = 118.0
    R = 348.0

    # Sky above horizon
    c.polygon([(36.0, 52.0), (452.0, 52.0), (452.0, oy), (36.0, oy)], stroke="none", fill="sky", fill_opacity=0.14, layer="fills")

    # Shaded twilight wedges below horizon at exact angles!
    wedges = [
        (0.0, 6.0, "gold_fill", 0.34, "Civil Twilight (0° to −6°)", "amber"),
        (6.0, 12.0, "sky", 0.24, "Nautical Twilight (−6° to −12°)", "blue"),
        (12.0, 18.0, "purple", 0.20, "Astronomical Twilight (−12° to −18°)", "purple"),
        (18.0, 32.0, "ink", 0.20, "Full Astronomical Night (h_⊙ < −18°)", "ink"),
    ]
    for a1, a2, fcol, fop, lbl, lcol in wedges:
        angs = np.linspace(math.radians(a1), math.radians(a2), 25)
        pts = [(ox, oy)] + [(ox + R * math.cos(a), oy + R * math.sin(a)) for a in angs]
        c.polygon(pts, stroke="none", fill=fcol, fill_opacity=fop, layer="fills")
        am = math.radians(0.5 * (a1 + a2))
        c.label(ox + 0.60 * R * math.cos(am), oy + 0.60 * R * math.sin(am) + 4.0, lbl, color=lcol, size=9.2, bold=True, anchor="middle")

    # Geometric horizon line & depression boundary rays
    c.segment((36.0, oy), (452.0, oy), color="black", width=2.4)
    c.label(446.0, oy - 10.0, "Horizon (h_⊙ = 0°)", color="black", size=9.6, bold=True, anchor="end")

    for deg, col in [(6.0, "amber"), (12.0, "blue"), (18.0, "purple")]:
        ar = math.radians(deg)
        px, py = ox + R * math.cos(ar), oy + R * math.sin(ar)
        c.dashed((ox, oy), (px, py), color=col, width=1.8, dash="5,3")
        c.body(px, py, 7.5, kind="sun")
        c.label(px + 12.0, py + 4.0, f"−{int(deg)}°", color=col, size=9.8, bold=True, anchor="start")

    c.point(ox, oy, label="Observer", color="crimson", r=5.0, offset=(0, -14), anchor="middle", avoid_collisions=False, label_size=9.6, label_color="crimson")

    # Bottom visual milestone summary strip
    draw_box(c, 36.0, 342.0, 416.0, 68.0)
    multiline_label(
        c, 50.0, 360.0,
        [
            "−6° (Civil): brightest stars visible; sea horizon still clear",
            "−12° (Nautical): sea horizon lost; sextant altitude impossible",
            "−18° (Astronomical): scattered sunlight drops below zodiacal light",
        ],
        line_h=17.0, color="ink", size=9.1, anchor="start",
    )

    info_card(
        c, 474.0, 34.0, 304.0,
        "Standard Twilight Thresholds",
        [
            ("Uniform Step Increment", "\\Delta h = 6^\\circ\\text{ per twilight tier}"),
            ("Civil Twilight (x)", "0^\\circ \\to -6^\\circ (x = 6^\\circ)"),
            ("Nautical Twilight (y)", "-6^\\circ \\to -12^\\circ (y = 12^\\circ)"),
            ("Astronomical Twilight (z)", "-12^\\circ \\to -18^\\circ (z = 18^\\circ)"),
            ("Correct Option", "(6^\\circ, 12^\\circ, 18^\\circ) \\implies \\mathrm{Answer: (b)}"),
        ],
        row_h=58.0,
        eq_size=10.5,
    )
    return c


# ===========================================================================
# COMPLETE WAVE F4D REGISTRY (60 SVGs: 11 + 17 + 16 + 16)
# ===========================================================================

GENERATORS_2015P: dict[str, callable] = {
    "q3_usaaao_2015_practice_sol": fr2015p_q3_sol,
    "q4_usaaao_2015_practice_sol": fr2015p_q4_sol,
    "q8_usaaao_2015_practice_desc": fr2015p_q8_desc,
    "q8_usaaao_2015_practice_sol": fr2015p_q8_sol,
    "q12_usaaao_2015_practice_sol": fr2015p_q12_sol,
    "q13_usaaao_2015_practice_desc": fr2015p_q13_desc,
    "q13_usaaao_2015_practice_sol": fr2015p_q13_sol,
    "q17_usaaao_2015_practice_sol": fr2015p_q17_sol,
    "q18_usaaao_2015_practice_sol": fr2015p_q18_sol,
    "q19_usaaao_2015_practice_sol": fr2015p_q19_sol,
    "q20_usaaao_2015_practice_sol": fr2015p_q20_sol,
}

GENERATORS_2015: dict[str, callable] = {
    "q3_usaaao_2015_sol": fr2015_q3_sol,
    "q4_usaaao_2015_desc": fr2015_q4_desc,
    "q4_usaaao_2015_sol": fr2015_q4_sol,
    "q5_6_usaaao_2015_desc": fr2015_q5_6_desc,
    "q5_6_usaaao_2015_sol": fr2015_q5_6_sol,
    "q10_usaaao_2015_sol": fr2015_q10_sol,
    "q17_usaaao_2015_sol": fr2015_q17_sol,
    "q20_usaaao_2015_sol": fr2015_q20_sol,
    "q22_usaaao_2015_sol": fr2015_q22_sol,
    "q23_usaaao_2015_desc": fr2015_q23_desc,
    "q23_usaaao_2015_sol": fr2015_q23_sol,
    "q24_usaaao_2015_sol": fr2015_q24_sol,
    "q25_usaaao_2015_sol": fr2015_q25_sol,
    "q26_usaaao_2015_sol": fr2015_q26_sol,
    "q29_usaaao_2015_desc": fr2015_q29_desc,
    "q29_usaaao_2015_sol": fr2015_q29_sol,
    "q30_usaaao_2015_sol": fr2015_q30_sol,
}

GENERATORS_2016: dict[str, callable] = {
    "q2_usaaao_2016_desc": fr2016_q2_desc,
    "q2_usaaao_2016_sol": fr2016_q2_sol,
    "q3_usaaao_2016_sol": fr2016_q3_sol,
    "q4_usaaao_2016_desc": fr2016_q4_desc,
    "q4_usaaao_2016_sol": fr2016_q4_sol,
    "q5_usaaao_2016_sol": fr2016_q5_sol,
    "q7_usaaao_2016_desc": fr2016_q7_desc,
    "q7_usaaao_2016_sol": fr2016_q7_sol,
    "q8_usaaao_2016_sol": fr2016_q8_sol,
    "q10_usaaao_2016_sol": fr2016_q10_sol,
    "q11_usaaao_2016_desc": fr2016_q11_desc,
    "q11_usaaao_2016_sol": fr2016_q11_sol,
    "q12_usaaao_2016_sol": fr2016_q12_sol,
    "q14_usaaao_2016_sol": fr2016_q14_sol,
    "q15_usaaao_2016_sol": fr2016_q15_sol,
    "q17_usaaao_2016_sol": fr2016_q17_sol,
}

GENERATORS_2017: dict[str, callable] = {
    "q2_3_usaaao_2017_sol": fr2017_q2_3_sol,
    "q4_usaaao_2017_sol": fr2017_q4_sol,
    "q5_usaaao_2017_sol": fr2017_q5_sol,
    "q6_usaaao_2017_sol": fr2017_q6_sol,
    "q7_8_usaaao_2017_sol": fr2017_q7_8_sol,
    "q9_usaaao_2017_sol": fr2017_q9_sol,
    "q10_usaaao_2017_desc": fr2017_q10_desc,
    "q10_usaaao_2017_sol": fr2017_q10_sol,
    "q11_usaaao_2017_desc": fr2017_q11_desc,
    "q11_usaaao_2017_sol": fr2017_q11_sol,
    "q13_usaaao_2017_desc": fr2017_q13_desc,
    "q13_usaaao_2017_sol": fr2017_q13_sol,
    "q14_usaaao_2017_sol": fr2017_q14_sol,
    "q15_usaaao_2017_sol": fr2017_q15_sol,
    "q19_22_usaaao_2017_sol": fr2017_q19_22_sol,
    "q28_usaaao_2017_sol": fr2017_q28_sol,
}

GENERATORS: dict[str, callable] = {
    **GENERATORS_2015P,
    **GENERATORS_2015,
    **GENERATORS_2016,
    **GENERATORS_2017,
}


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    targets = sys.argv[1:] if len(sys.argv) > 1 else list(GENERATORS.keys())
    for name in targets:
        if name not in GENERATORS:
            raise KeyError(f"Unknown figure name: {name}")
        canvas = GENERATORS[name]()
        out_path = OUT_DIR / f"{name}.svg"
        canvas.save(out_path)
        print(f"Wrote {out_path.relative_to(REPO_ROOT)} ({out_path.stat().st_size:,} B)")


if __name__ == "__main__":
    main()
