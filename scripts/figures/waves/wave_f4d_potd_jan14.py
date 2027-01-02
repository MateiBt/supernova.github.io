#!/usr/bin/env python3
"""
Wave F4D POTD Extension SVG Generator — Days 81–88 (07.01.2027 – 14.01.2027)
(scripts/figures/waves/wave_f4d_potd_jan14.py).

Generates 16 calibrated GeoGebra-faithful SVGs (8 _desc.svg + 8 _sol.svg) into
assets/img/figures/potd/ importing exclusively from scripts/figures/ggb_engine.py
(`theme="ggb_match"`):
  - Days 81–84 (Albert): Lost Beneath the Stars, Project JANUS, The Last Chirp,
    Beyond the Cosmic Horizon.
  - Days 85–88 (Matei): ALMA Radio Interferometry of Betelgeuse, Bonnor–Ebert
    & Magnetic Flux-Freezing, Blazar Synchrotron & SSC, Eddington–Barbier Limb Darkening.
"""

from __future__ import annotations

import math
import sys
from pathlib import Path

import numpy as np
from scipy.integrate import quad
from scipy.special import j1 as bessel_j1

REPO_ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(REPO_ROOT / "scripts" / "figures"))

from ggb_engine import GGBCanvas, Plot2D, Sphere3D  # noqa: E402

OUT_DIR = REPO_ROOT / "assets" / "img" / "figures" / "potd"


def info_card(
    c: GGBCanvas,
    x: float,
    y: float,
    w: float,
    title: str,
    rows: list[tuple[str, str]],
    row_h: float = 52.0,
    eq_size: float = 10.6,
) -> float:
    """Clean GeoGebra side summary box."""
    h = 44.0 + len(rows) * row_h + 12.0
    c.polygon(
        [(x, y), (x + w, y), (x + w, y + h), (x, y + h)],
        stroke="card_stroke",
        fill="card_fill",
        fill_opacity=0.95,
        width=1.2,
        layer="fills",
    )
    c.label(x + 14.0, y + 26.0, title, color="black", size=12.6, bold=True, halo=False)
    yy = y + 52.0
    for lbl, eq in rows:
        c.label(
            x + 14.0,
            yy,
            lbl,
            color="muted",
            size=10.2,
            math=("\\" in lbl or "_" in lbl or "^" in lbl),
            halo=False,
        )
        c.label(x + 14.0, yy + 17.5, eq, color="black", size=eq_size, math=True, halo=False)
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
    width: float = 1.3,
    fill_opacity: float = 0.95,
    layer: str = "fills",
) -> None:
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
    line_h: float = 13.5,
    **kwargs,
) -> None:
    for idx, text in enumerate(lines):
        c.label(x, y + idx * line_h, text, **kwargs)


def radec_unit(ra_deg: float, dec_deg: float) -> np.ndarray:
    a, d = math.radians(ra_deg), math.radians(dec_deg)
    return np.array([math.cos(d) * math.cos(a), math.cos(d) * math.sin(a), math.sin(d)])


def small_circle_3d(center: np.ndarray, radius_deg: float, n_pts: int = 160) -> np.ndarray:
    """Exact 3D small circle on unit sphere centered on unit vector `center` with angular radius `radius_deg`."""
    c_hat = center / np.linalg.norm(center)
    ref = np.array([0.0, 0.0, 1.0]) if abs(c_hat[2]) < 0.9 else np.array([1.0, 0.0, 0.0])
    u = np.cross(c_hat, ref)
    u /= np.linalg.norm(u)
    v = np.cross(c_hat, u)
    r = math.radians(radius_deg)
    ts = np.linspace(0.0, 2.0 * math.pi, n_pts)
    return np.array([math.cos(r) * c_hat + math.sin(r) * (math.cos(t) * u + math.sin(t) * v) for t in ts])


# ===========================================================================
# DAY 81 (07.01.2027, Albert) — Lost Beneath the Stars
# ===========================================================================


def potd_2027_01_07_desc() -> GGBCanvas:
    """Day 81 Desc: Neutral Sphere3D celestial sphere showing Aldebaran, Mirfak, Sirius & zenith-distance ring concept."""
    c = GGBCanvas(620, 410, theme="ggb_match", title="POTD Day 81 Setup")
    c.label(310.0, 26.0, "Celestial Sphere: Reference Stars & Circle of Equal Altitude Concept", color="black", size=11.8, bold=True, anchor="middle")

    # View centered around RA ~ 70 deg (az_deg = 70 - 90 = -20? Wait: Sphere3D camera looks from az_deg, el_deg!)
    # Let's check: Sphere3D views from direction [cos el cos az, cos el sin az, sin el] -> wait let's center Aldebaran (RA 69.4) & Mirfak (51.6) right in front!
    sp = Sphere3D(c, cx=310.0, cy=212.0, radius=154.0, az_deg=65.0, el_deg=24.0)
    sp.draw_outline(stroke="ink", fill="plane_fill", width=2.1, fill_opacity=0.06)
    sp.draw_great_circle([0, 0, 1], color="muted", front_width=1.5, back_width=1.0, back_dash="4,4")

    u_ncp = np.array([0.0, 0.0, 1.0])
    u_ald = radec_unit(69.3667, 16.5625)
    u_mir = radec_unit(51.5625, 49.9547)
    u_sir = radec_unit(101.5875, -16.7458)

    # Show only conceptual single-star zenith-distance ring around Aldebaran (not spoiling intersection!)
    ring_ald = small_circle_3d(u_ald, 30.20, 140)
    sp.draw_curve_3d(ring_ald, color="crimson", front_width=2.0, back_width=1.2, back_dash="5,4")

    # Equator meridian tick
    for v, lbl, col, off, anc in [
        (u_ncp, "NCP", "ink", (0, -14), "middle"),
        (u_ald, "Aldebaran (h = 59°48′)", "crimson", (12, 8), "start"),
        (u_mir, "Mirfak (h = 70°42′)", "blue", (-12, -8), "end"),
        (u_sir, "Sirius (h = 24°40′)", "teal", (12, 8), "start"),
    ]:
        sx, sy, _ = sp.project(v)
        c.point(sx, sy, label=lbl, color=col, r=5.2, offset=off, anchor=anc, avoid_collisions=False, label_size=9.6, label_color=col)

    # Radius indicator z = 90 - h on Aldebaran ring
    p_a = sp.project(u_ald)
    p_r = sp.project(ring_ald[18])
    c.dashed((p_a[0], p_a[1]), (p_r[0], p_r[1]), color="crimson", width=1.6, dash="4,3")
    c.label(0.5 * (p_a[0] + p_r[0]) - 8.0, 0.5 * (p_a[1] + p_r[1]) - 8.0, "z = 90° − h", color="crimson", size=9.4, bold=True, anchor="end")

    c.label(310.0, 392.0, "Epoch: 00:00:00 UTC, Nov 15, 2026 (GMST = 03h 36m 23s) — locate the observer's zenith", color="muted", size=9.2, italic=True, anchor="middle")
    return c


def potd_2027_01_07_sol() -> GGBCanvas:
    """Day 81 Sol: Exact Sphere3D 3-circle intersection (Z1 rejected, Z2 accepted) + Romania settlement map pinning Predeal."""
    c = GGBCanvas(820, 460, theme="ggb_match", title="POTD Day 81 Solution")
    c.label(410.0, 24.0, "Circles of Equal Altitude Intersection (Z₁ vs Z₂) & Predeal Geographic Fix", color="black", size=12.0, bold=True, anchor="middle")

    # Left: Exact 3D celestial sphere with ALL THREE true small circles!
    sp = Sphere3D(c, cx=222.0, cy=236.0, radius=166.0, az_deg=65.0, el_deg=30.0)
    sp.draw_outline(stroke="ink", fill="plane_fill", width=2.0, fill_opacity=0.05)
    sp.draw_great_circle([0, 0, 1], color="muted", front_width=1.2, back_width=0.9, back_dash="4,4")

    u_ncp = np.array([0.0, 0.0, 1.0])
    u_ald = radec_unit(69.3667, 16.5625)
    u_mir = radec_unit(51.5625, 49.9547)
    u_sir = radec_unit(101.5875, -16.7458)
    u_z1 = radec_unit(40.8891, 32.3572)  # Rejected branch
    u_z2 = radec_unit(79.6712, 45.5045)  # Accepted branch (Predeal!)

    sp.draw_curve_3d(small_circle_3d(u_ald, 30.20, 160), color="crimson", front_width=2.1, back_width=1.1, back_dash="5,4")
    sp.draw_curve_3d(small_circle_3d(u_mir, 19.30, 160), color="blue", front_width=2.1, back_width=1.1, back_dash="5,4")
    sp.draw_curve_3d(small_circle_3d(u_sir, 65.3333, 180), color="teal", front_width=2.0, back_width=1.0, back_dash="5,4")

    # Great circle joining Aldebaran and Mirfak (axis of symmetry between Z1 & Z2!)
    sp.draw_geodesic_arc(u_ald, u_mir, color="muted", front_width=1.3)

    for v, lbl, col, off, anc, r in [
        (u_ncp, "NCP", "ink", (0, -14), "middle", 3.8),
        (u_ald, "Aldebaran", "crimson", (10, 12), "start", 4.6),
        (u_mir, "Mirfak", "blue", (-10, -10), "end", 4.6),
        (u_sir, "Sirius", "teal", (10, 6), "start", 4.6),
        (u_z1, "Z₁ (rejected)", "muted", (-10, 14), "end", 5.2),
        (u_z2, "Z₂ (accepted!)", "green", (12, -8), "start", 5.8),
    ]:
        sx, sy, _ = sp.project(v)
        c.point(sx, sy, label=lbl, color=col, r=r, offset=off, anchor=anc, avoid_collisions=False, label_size=9.2, label_color=col)

    c.label(222.0, 424.0, "Sirius circle (z = 65°20′) passes through Z₂ and misses Z₁ by >10°", color="muted", size=8.8, italic=True, anchor="middle")

    # Right top: Exact Plot2D geographic map of the 5 Romanian settlements + Astronomical Fix!
    p = Plot2D(
        c,
        rect=(486.0, 56.0, 304.0, 212.0),
        xlim=(25.42, 26.15),
        ylim=(44.82, 46.02),
        xlabel="East Longitude λ (°E)",
        ylabel="Latitude φ (°N)",
        title="Railway Settlements vs Astronomical Fix",
        xticks=[25.5, 25.7, 25.9, 26.1],
        yticks=[44.9, 45.2, 45.5, 45.8],
        xfmt="{:.1f}",
        yfmt="{:.1f}",
    )
    settlements = [
        ("Predeal", 25 + 35 / 60, 45 + 30 / 60, "green", (12, -4)),
        ("Brașov", 25 + 36 / 60, 45 + 39 / 60, "muted", (10, -4)),
        ("Sinaia", 25 + 33 / 60, 45 + 21 / 60, "muted", (10, 16)),
        ("Ploiești", 26 + 2 / 60, 44 + 56 / 60, "muted", (-10, -10)),
        ("Sf. Gheorghe", 25 + 47 / 60, 45 + 52 / 60, "muted", (8, -6)),
    ]
    for name, lon, lat, col, off in settlements:
        p.marker(lon, lat, color=col, r=(4.8 if col == "green" else 3.8))
        anc = "start" if off[0] > 0 else "end"
        c.label(p.tx(lon) + off[0], p.ty(lat) + off[1], name, color=col, size=8.8, bold=(col == "green"), anchor=anc)

    # Plot astronomical fix (25.5754°E, 45.5045°N) right on top of Predeal!
    p.marker(25.5754, 45.5045, color="crimson", r=6.6)
    c.label(p.tx(25.5754) + 12.0, p.ty(45.5045) + 11.0, "Fix: 45°30′N, 25°35′E", color="crimson", size=8.4, bold=True, anchor="start")

    # Right bottom summary box
    draw_box(c, 454.0, 314.0, 344.0, 124.0)
    c.label(468.0, 334.0, "Exact Zenith & Geographic Fix Summary", color="black", size=10.8, bold=True, halo=False)
    multiline_label(
        c, 468.0, 354.0,
        [
            "Z₁: α = 02h43m33s, δ = +32°21′ → pred h_{Sir} = 13°59′ (reject)",
            "Z₂: α = 05h18m41s, δ = +45°30′ → pred h_{Sir} = 24°39′ (accept)",
            "φ = δ_Z = 45°30′ N;  λ = α_Z − GMST = 25°35′ E",
            "Closest settlement: Predeal (exact to <1 km)",
        ],
        line_h=19.0, color="ink", size=9.2, anchor="start",
    )
    return c


# ===========================================================================
# DAY 82 (08.01.2027, Albert) — Project JANUS
# ===========================================================================


def potd_2027_01_08_desc() -> GGBCanvas:
    """Day 82 Desc: Neutral edge-on eclipsing binary orbit & 4-contact primary eclipse setup."""
    c = GGBCanvas(620, 400, theme="ggb_match", title="POTD Day 82 Setup")
    c.label(310.0, 26.0, "JANUS-1: Edge-On Circular Eclipsing Binary & Four Eclipse Contacts", color="black", size=11.8, bold=True, anchor="middle")

    # Top: Edge-on circular binary schematic (viewed slightly tilted for clarity)
    draw_box(c, 34.0, 46.0, 552.0, 146.0)
    cx, cy = 310.0, 118.0
    c.ellipse(cx, cy, 168.0, 30.0, stroke="rust", width=1.9)
    c.ellipse(cx, cy, 56.0, 10.0, stroke="blue", width=1.9)
    c.point(cx, cy, label="CM", color="black", r=3.6, offset=(0, 16), anchor="middle", avoid_collisions=False, label_size=9.2)
    c.circle(cx - 56.0, cy, 8.0, stroke="blue", fill="sky", width=1.8, fill_opacity=0.65)
    c.label(cx - 56.0, cy - 16.0, "A (faint, K_A = 100 km/s)", color="blue", size=9.2, bold=True, anchor="middle")
    c.circle(cx + 168.0, cy, 15.0, stroke="rust", fill="rust", width=1.8, fill_opacity=0.35)
    c.label(cx + 168.0, cy - 24.0, "B (red star, K_B = 300 km/s)", color="rust", size=9.2, bold=True, anchor="middle")
    c.vector((cx, cy + 56.0), (cx, cy + 36.0), color="teal", width=2.0)
    c.label(cx, cy + 68.0, "Line of sight to Earth (i = 90°, P = 2h 24m)", color="teal", size=9.2, bold=True, anchor="middle")

    # Bottom: Four contact geometry (B passing in front of smaller A)
    draw_box(c, 34.0, 210.0, 552.0, 152.0)
    c.label(310.0, 230.0, "Primary Eclipse Contacts (B Passes Directly in Front of A)", color="black", size=10.4, bold=True, anchor="middle")
    y_e = 294.0
    rB = 34.0
    rA = 9.0
    c.circle(310.0, y_e, rB, stroke="rust", fill="rust", width=2.0, fill_opacity=0.22)
    c.label(310.0, y_e + 4.0, "Star B", color="rust", size=9.6, bold=True, anchor="middle")

    # 4 positions of Star A relative to B: t1 (-rB-rA), t2 (-rB+rA), t3 (+rB-rA), t4 (+rB+rA)
    for dx, lbl, col, dy_l in [
        (-rB - rA, "t₁", "blue", -22.0),
        (-rB + rA, "t₂", "teal", 26.0),
        (rB - rA, "t₃", "teal", 26.0),
        (rB + rA, "t₄", "blue", -22.0),
    ]:
        c.circle(310.0 + dx, y_e, rA, stroke=col, fill="sky", width=1.6, dash="3,2", fill_opacity=0.40)
        c.label(310.0 + dx, y_e + dy_l, lbl, color=col, size=9.6, bold=True, anchor="middle")

    c.vector((310.0 - 94.0, y_e), (310.0 - 52.0, y_e), color="ink", width=1.8, label="v_{rel}", label_offset=(0, -14), label_size=9.6)
    c.label(310.0, 350.0, "Measured durations: t₁ → t₄ = 12.30 min,  t₂ → t₃ = 10.80 min", color="ink", size=9.4, anchor="middle")
    c.label(310.0, 386.0, "Additional gravitational redshift measured on A: v_{gr} = 24.5 km/s", color="muted", size=9.4, italic=True, anchor="middle")
    return c


def potd_2027_01_08_sol() -> GGBCanvas:
    """Day 82 Sol: Exact SB2 Radial Velocity curves + Primary Eclipse Light Curve & White Dwarf Confirmation."""
    c = GGBCanvas(820, 460, theme="ggb_match", title="POTD Day 82 Solution")
    c.label(252.0, 24.0, "JANUS-1 Radial Velocities (3:1) & Primary Eclipse Light Curve", color="black", size=11.8, bold=True, anchor="middle")

    # Left top: Exact SB2 RV curves
    p1 = Plot2D(
        c,
        rect=(70.0, 48.0, 388.0, 162.0),
        xlim=(0.0, 1.0),
        ylim=(-360.0, 380.0),
        xlabel="",
        ylabel="RV (km/s)",
        xticks=[0.0, 0.25, 0.50, 0.75, 1.0],
        yticks=[-300, -100, 0, 100, 300],
        xfmt="{:.2f}",
        yfmt="{:.0f}",
    )
    ph = np.linspace(0.0, 1.0, 200)
    p1.hline(0.0, color="muted", dash="4,3", width=1.1)
    p1.curve(ph, 100.0 * np.sin(2.0 * math.pi * ph), color="blue", width=2.3)
    p1.curve(ph, -300.0 * np.sin(2.0 * math.pi * ph), color="rust", width=2.3)
    c.label(p1.tx(0.75), p1.ty(322.0), "B: K_B = 300 km/s", color="rust", size=9.0, bold=True, anchor="middle")
    c.label(p1.tx(0.25), p1.ty(148.0), "A: K_A = 100 km/s", color="blue", size=9.0, bold=True, anchor="middle")
    c.label(70.0 + 388.0 / 2.0, 48.0 + 162.0 + 34.0, "Orbital Phase φ  (P = 2h 24m = 8640 s)", color="ink", size=10.2, anchor="middle")

    # Left bottom: Exact 4-contact trapezoidal flat-bottom primary eclipse light curve
    p2 = Plot2D(
        c,
        rect=(70.0, 264.0, 388.0, 140.0),
        xlim=(-8.5, 8.5),
        ylim=(0.76, 1.06),
        xlabel="",
        ylabel="Rel. Flux",
        xticks=[-8, -6, -4, -2, 0, 2, 4, 6, 8],
        yticks=[0.80, 0.90, 1.00],
        xfmt="{:.0f}",
        yfmt="{:.2f}",
    )
    t_lc = np.array([-8.4, -6.15, -5.40, 5.40, 6.15, 8.4])
    f_lc = np.array([1.00, 1.00, 0.82, 0.82, 1.00, 1.00])
    p2.curve(t_lc, f_lc, color="crimson", width=2.5)
    for tx_v, lbl, col in [(-6.15, "t₁", "blue"), (-5.40, "t₂", "teal"), (5.40, "t₃", "teal"), (6.15, "t₄", "blue")]:
        p2.vline(tx_v, color=col, dash="3,3", width=1.1)
    c.vector((p2.tx(-6.15), p2.ty(0.955)), (p2.tx(6.15), p2.ty(0.955)), color="blue", width=1.7, double_arrow=True, label="t₁₄ = 12.30 min", label_offset=(0, -10), label_size=8.8)
    c.vector((p2.tx(-5.40), p2.ty(0.865)), (p2.tx(5.40), p2.ty(0.865)), color="teal", width=1.7, double_arrow=True, label="t₂₃ = 10.80 min", label_offset=(0, -10), label_size=8.8)
    c.label(70.0 + 388.0 / 2.0, 264.0 + 140.0 + 35.0, "Time From Mid-Eclipse (min)  [ingress = 45 s]", color="ink", size=10.0, anchor="middle")

    info_card(
        c, 480.0, 32.0, 318.0,
        "JANUS-1 White Dwarf Solution",
        [
            ("Mass Ratio & Separation", "M_A/M_B = 3.00,\\; a = 5.50\\times10^5\\,\\mathrm{km}"),
            ("Individual Masses (Kepler III)", "M_A = 0.497\\,M_\\odot,\\; M_B = 0.166\\,M_\\odot"),
            ("Contact Radii (v_{rel} = 400 km/s)", "R_A = 9000\\,\\mathrm{km},\\; R_B = 1.386\\times10^5\\,\\mathrm{km}"),
            ("Mean Densities", "ρ̄_A = 3.24\\times10^8,\\; ρ̄_B = 2.96\\times10^4\\,\\mathrm{kg\\,m}^{-3}"),
            ("Grav. Redshift Radius Check", "R_{A,\\mathrm{gr}} = GM_A/(c v_{\\mathrm{gr}}) = 8986\\,\\mathrm{km}"),
            ("Remnant Identification", "\\mathrm{Component A = White Dwarf}"),
        ],
        row_h=56.0,
        eq_size=10.0,
    )
    return c


# ===========================================================================
# DAY 83 (09.01.2027, Albert) — The Last Chirp
# ===========================================================================


def potd_2027_01_09_desc() -> GGBCanvas:
    """Day 83 Desc: Neutral inspiraling equal-mass compact binary & qualitative chirp waveform."""
    c = GGBCanvas(620, 400, theme="ggb_match", title="POTD Day 83 Setup")
    c.label(310.0, 26.0, "GW-2026-JANUS: Coalescing Equal-Mass Compact Binary & Chirp Signal", color="black", size=11.6, bold=True, anchor="middle")

    # Left: Inspiraling binary schematic (face-on)
    draw_box(c, 34.0, 48.0, 240.0, 210.0)
    cx, cy = 154.0, 154.0
    th_sp = np.linspace(0.0, 3.6 * math.pi, 180)
    r_sp = np.linspace(78.0, 16.0, 180)
    c.polyline([(cx + r * math.cos(t), cy - r * math.sin(t)) for r, t in zip(r_sp, th_sp)], stroke="blue", width=1.6, dash="4,3")
    c.polyline([(cx - r * math.cos(t), cy + r * math.sin(t)) for r, t in zip(r_sp, th_sp)], stroke="crimson", width=1.6, dash="4,3")
    c.circle(cx + 68.0, cy, 10.0, stroke="blue", fill="sky", width=1.8, fill_opacity=0.65)
    c.circle(cx - 68.0, cy, 10.0, stroke="crimson", fill="crimson", width=1.8, fill_opacity=0.45)
    c.dashed((cx - 68.0, cy), (cx + 68.0, cy), color="ink", width=1.3, dash="4,3")
    c.label(cx, cy - 12.0, "a(t)", color="ink", size=10.2, math=True, anchor="middle")
    c.label(cx + 68.0, cy + 24.0, "m", color="blue", size=10.4, math=True, anchor="middle")
    c.label(cx - 68.0, cy + 24.0, "m", color="crimson", size=10.4, math=True, anchor="middle")
    c.label(cx, 66.0, "Face-On Circular Inspiral", color="black", size=10.0, bold=True, anchor="middle")

    # Right: Qualitative GW chirp strain h(t) rising in freq & amplitude
    draw_box(c, 294.0, 48.0, 292.0, 210.0)
    c.label(440.0, 66.0, "Detector Strain Waveform h(t)", color="black", size=10.0, bold=True, anchor="middle")
    ts = np.linspace(0.0, 0.96, 400)
    tau = 1.0 - ts
    amp = 10.0 * tau ** (-0.25)
    amp = np.minimum(amp, 46.0)
    phase = -16.0 * tau ** (5.0 / 8.0)
    xs = 312.0 + ts * 252.0
    ys = 158.0 - amp * np.sin(3.4 * phase)
    c.segment((308.0, 158.0), (572.0, 158.0), color="muted", width=1.2, dash="4,3")
    c.polyline(list(zip(xs, ys)), stroke="teal", width=2.0)
    c.dashed((560.0, 92.0), (560.0, 224.0), color="crimson", width=1.6, dash="4,3")
    c.label(554.0, 238.0, "Contact (1628.3 Hz)", color="crimson", size=9.0, bold=True, anchor="end")
    c.label(318.0, 238.0, "30 Hz → 35 Hz → 100 Hz", color="teal", size=9.0, bold=True, anchor="start")

    # Bottom contact tangent-sphere schematic
    draw_box(c, 34.0, 276.0, 552.0, 86.0)
    c.label(310.0, 296.0, "First Contact Configuration (Tangent Identical Spheres)", color="black", size=10.2, bold=True, anchor="middle")
    c.circle(282.0, 330.0, 22.0, stroke="blue", fill="sky", width=2.0, fill_opacity=0.35)
    c.circle(326.0, 330.0, 22.0, stroke="crimson", fill="crimson", width=2.0, fill_opacity=0.25)
    c.vector((282.0, 330.0), (326.0, 330.0), color="ink", width=1.6, double_arrow=True)
    c.label(364.0, 334.0, "a_{contact} = 2 R_{NS}", color="ink", size=10.2, math=True, anchor="start")
    c.label(246.0, 334.0, "f_{GW} = 2 f_{orb}", color="teal", size=10.0, math=True, anchor="end")
    c.label(310.0, 386.0, "Observed host galaxy recession speed v = 2800 km/s; strain h(100 Hz) = 8.92×10⁻²³", color="muted", size=9.2, italic=True, anchor="middle")
    return c


def potd_2027_01_09_sol() -> GGBCanvas:
    """Day 83 Sol: Exact GW chirp frequency curve f(tau) + linearized f^(-8/3) fit & NS contact parameters."""
    c = GGBCanvas(820, 460, theme="ggb_match", title="POTD Day 83 Solution")
    c.label(252.0, 24.0, "GW-2026-JANUS Chirp Evolution f(τ) & Linearized f⁻⁸/³ Fit", color="black", size=11.8, bold=True, anchor="middle")

    G3, c3, Msun3 = 6.67430e-11, 2.99792458e8, 1.98847e30
    Mc_det = 1.22027 * Msun3
    K_c = (256.0 / 5.0) * (math.pi ** (8.0 / 3.0)) * ((G3 * Mc_det / c3**3) ** (5.0 / 3.0))

    # Top Plot2D: f(tau) from tau = 60 s down to 0.5 s
    p1 = Plot2D(
        c,
        rect=(70.0, 48.0, 388.0, 162.0),
        xlim=(62.0, 0.0),
        ylim=(0.0, 130.0),
        xlabel="",
        ylabel="f_{GW} (Hz)",
        xticks=[60, 45, 30, 15, 0],
        yticks=[0, 30, 60, 100],
        xfmt="{:.0f}",
        yfmt="{:.0f}",
        y_math=True,
    )
    taus = np.linspace(0.65, 60.0, 260)
    freqs = (K_c * taus) ** (-3.0 / 8.0)
    mask = freqs <= 128.0
    p1.curve(taus[mask], freqs[mask], color="blue", width=2.5)
    tau_100 = (100.0 ** (-8.0 / 3.0)) / K_c  # 2.15 s!

    p1.marker(53.45, 30.00, color="crimson", r=4.8)
    c.label(p1.tx(53.45) + 6.0, p1.ty(30.0) - 12.0, "(53.45 s, 30 Hz)", color="crimson", size=8.6, bold=True, anchor="start")
    p1.marker(35.44, 35.00, color="crimson", r=4.8)
    c.label(p1.tx(35.44) + 6.0, p1.ty(35.0) + 14.0, "(35.44 s, 35 Hz)", color="crimson", size=8.6, bold=True, anchor="start")
    p1.marker(tau_100, 100.0, color="teal", r=4.8)
    c.label(p1.tx(tau_100) - 10.0, p1.ty(100.0) + 4.0, "100 Hz (h = 8.92×10⁻²³)", color="teal", size=8.6, bold=True, anchor="end")
    c.label(70.0 + 388.0 / 2.0, 48.0 + 162.0 + 34.0, "Time Before Coalescence τ (s)  [merges at f = 1628.3 Hz]", color="ink", size=10.0, anchor="middle")

    # Bottom Plot2D: Linearized f^(-8/3) (in units of 10^-5 Hz^(-8/3)) vs tau
    p2 = Plot2D(
        c,
        rect=(70.0, 264.0, 388.0, 140.0),
        xlim=(0.0, 60.0),
        ylim=(0.0, 13.5),
        xlabel="",
        ylabel="10⁵ f⁻⁸/³",
        xticks=[0, 15, 30, 45, 60],
        yticks=[0, 4, 8, 12],
        xfmt="{:.0f}",
        yfmt="{:.0f}",
    )
    t_lin = np.linspace(0.0, 58.0, 100)
    y_lin = 1e5 * K_c * t_lin
    p2.curve(t_lin, y_lin, color="purple", width=2.4)
    p2.marker(53.45, 1e5 * 30.0 ** (-8.0 / 3.0), color="crimson", r=4.8)
    p2.marker(35.44, 1e5 * 35.0 ** (-8.0 / 3.0), color="crimson", r=4.8)
    p2.marker(tau_100, 1e5 * 100.0 ** (-8.0 / 3.0), color="teal", r=4.2)
    c.label(p2.tx(26.0), p2.ty(8.8), "Slope K = 2.139×10⁻⁶ s⁵/³ → M_{c,det} = 1.220 M⊙", color="purple", size=8.8, bold=True, anchor="middle")
    c.label(70.0 + 388.0 / 2.0, 264.0 + 140.0 + 35.0, "Time Before Coalescence τ (s)  [exact zero intercept at τ = 0]", color="ink", size=10.0, anchor="middle")

    info_card(
        c, 480.0, 32.0, 318.0,
        "Standard-Siren BNS Solution",
        [
            ("Detector-Frame Chirp Mass", "M_{c,\\mathrm{det}} = 1.220\\,M_\\odot"),
            ("Luminosity Distance (100 Hz)", "d_L = 40.0\\,\\mathrm{Mpc}"),
            ("Redshift & Hubble Constant", "z = 0.00934,\\; H_0 = 70.0\\,\\mathrm{km\\,s}^{-1}\\,\\mathrm{Mpc}^{-1}"),
            ("Source-Frame NS Mass (Equal)", "M_{c,\\mathrm{src}} = 1.209\\,M_\\odot \\implies m = 1.389\\,M_\\odot"),
            ("Contact Frequency & Radius", "f_{\\mathrm{src}} = 1643.5\\,\\mathrm{Hz} \\implies R_{\\mathrm{NS}} = 12.00\\,\\mathrm{km}"),
            ("Nuclear-Density Confirmation", "ρ̄_{\\mathrm{NS}} = 3.81\\times10^{17}\\,\\mathrm{kg\\,m}^{-3}\\; (\\mathrm{BNS})"),
        ],
        row_h=56.0,
        eq_size=9.9,
    )
    return c


# ===========================================================================
# DAY 84 (10.01.2027, Albert) — Beyond the Cosmic Horizon
# ===========================================================================


def potd_2027_01_10_desc() -> GGBCanvas:
    """Day 84 Desc: Neutral five-component FLRW power-law scalings & closed-universe observation setup."""
    c = GGBCanvas(620, 400, theme="ggb_match", title="POTD Day 84 Setup")
    c.label(310.0, 24.0, "Five-Component FLRW Cosmology: Component Scalings & Distant Galaxy", color="black", size=11.6, bold=True, anchor="middle")

    # Left: Normalized component scaling (1+z)^(3(1+w)) vs z (log y, purely schematic without revealing Omega values!)
    p = Plot2D(
        c,
        rect=(66.0, 72.0, 290.0, 250.0),
        xlim=(0.0, 4.2),
        ylim=(0.0, 2.95),
        xlabel="Redshift z",
        ylabel="log₁₀[ρ_i(z) / ρ_i(0)]",
        title="Component Scaling Laws",
        xticks=[0, 1, 2, 3, 4],
        yticks=[0, 1, 2],
        xfmt="{:.0f}",
        yfmt="{:.0f}",
    )
    zs = np.linspace(0.0, 4.1, 140)
    u = 1.0 + zs
    for pow_n, col, lbl, z_l in [
        (4, "amber", "Rad (w=1/3): (1+z)⁴", 2.55),
        (3, "blue", "Matter (w=0): (1+z)³", 2.75),
        (2, "muted", "Curv (k): (1+z)²", 2.75),
        (1, "purple", "Walls (w=−2/3): (1+z)¹", 2.55),
        (0, "crimson", "Vacuum (w=−1): const", 2.35),
    ]:
        y_l = pow_n * np.log10(u)
        p.curve(zs, y_l, color=col, width=2.2, dash=("4,3" if col == "muted" else None))
        c.label(p.tx(z_l), p.ty(pow_n * math.log10(1 + z_l)) - 8.0, lbl, color=col, size=8.2, bold=True, anchor="middle")

    # Right: Observational dataset box + galaxy z=2 sketch
    draw_box(c, 382.0, 72.0, 206.0, 250.0)
    c.label(485.0, 92.0, "Measured Expansion Data", color="black", size=10.6, bold=True, anchor="middle")
    multiline_label(
        c, 398.0, 114.0,
        [
            "H₀ = 80.000 km s⁻¹ Mpc⁻¹",
            "z = 0.5 :  H/H₀ = 1.554228",
            "z = 1.0 :  H/H₀ = 2.280351",
            "z = 2.0 :  H/H₀ = 4.110961",
            "z = 4.0 :  H/H₀ = 8.935323",
        ],
        line_h=19.0, color="ink", size=9.2, anchor="start",
    )
    c.segment((396.0, 214.0), (574.0, 214.0), color="card_stroke", width=1.2)
    c.label(485.0, 234.0, "Target Galaxy (z = 2)", color="teal", size=10.2, bold=True, anchor="middle")
    c.ellipse(485.0, 264.0, 32.0, 11.0, angle_deg=-15.0, stroke="teal", fill="sky", width=1.8, fill_opacity=0.35)
    multiline_label(c, 485.0, 290.0, ["Proper diameter d = 25.0 kpc", "Find θ, fate & event horizon"], line_h=15.0, color="ink", size=9.0, anchor="middle")

    c.label(310.0, 382.0, "Five parameters sum to unity: Ω_{r,0} + Ω_{m,0} + Ω_{k,0} + Ω_{w,0} + Ω_{Λ,0} = 1", color="muted", size=9.4, italic=True, anchor="middle")
    return c


def potd_2027_01_10_sol() -> GGBCanvas:
    """Day 84 Sol: Exact H(z)/H0 fit + deceleration transition z_tr = 0.108 & Closed-Universe Event Horizon."""
    c = GGBCanvas(820, 460, theme="ggb_match", title="POTD Day 84 Solution")
    c.label(252.0, 24.0, "Reconstructed FLRW Expansion E(z) & Closed-Universe Event Horizon", color="black", size=11.6, bold=True, anchor="middle")

    om_r, om_m, om_k, om_w, om_l = 0.01, 0.60, -0.10, 0.15, 0.34
    dH = 2.99792458e5 / 80.0  # 3747.41 Mpc
    R_curv = dH / math.sqrt(0.10)  # 11850.3 Mpc

    def E_z(z: float) -> float:
        u = 1.0 + z
        return math.sqrt(om_r * u**4 + om_m * u**3 + om_k * u**2 + om_w * u + om_l)

    # Top Plot2D: H(z)/H0 exact curve passing through the 4 exact observations!
    p1 = Plot2D(
        c,
        rect=(70.0, 48.0, 388.0, 158.0),
        xlim=(0.0, 4.3),
        ylim=(0.0, 10.0),
        xlabel="",
        ylabel="H(z) / H₀",
        xticks=[0, 1, 2, 3, 4],
        yticks=[0, 2, 4, 6, 8, 10],
        xfmt="{:.0f}",
        yfmt="{:.0f}",
    )
    zs = np.linspace(0.0, 4.2, 180)
    Es = np.array([E_z(z) for z in zs])
    p1.curve(zs, Es, color="blue", width=2.5)
    for zv, Ev in [(0.5, 1.554228), (1.0, 2.280351), (2.0, 4.110961), (4.0, 8.935323)]:
        p1.marker(zv, Ev, color="crimson", r=4.4)
    p1.vline(0.108, color="teal", dash="3,3", width=1.4)
    c.label(p1.tx(0.22), p1.ty(8.5), "z_{tr} = 0.108 (q = 0)", color="teal", size=8.8, bold=True, anchor="start")
    c.label(p1.tx(2.15), p1.ty(4.11) - 10.0, "Exact 5-param fit", color="crimson", size=8.8, bold=True, anchor="start")
    c.label(70.0 + 388.0 / 2.0, 48.0 + 158.0 + 34.0, "Redshift z  [4 exact data nodes + H(0)/H₀ = 1]", color="ink", size=10.0, anchor="middle")

    # Bottom Plot2D: Comoving distance chi(z), transverse D_M(z), angular diameter D_A(z) vs Event Horizon chi_EH!
    p2 = Plot2D(
        c,
        rect=(70.0, 264.0, 388.0, 140.0),
        xlim=(0.0, 4.2),
        ylim=(0.0, 6.2),
        xlabel="",
        ylabel="Dist (Gpc)",
        xticks=[0, 1, 2, 3, 4],
        yticks=[0, 2, 4, 6],
        xfmt="{:.0f}",
        yfmt="{:.0f}",
    )
    z2s = np.linspace(0.0, 4.0, 80)
    chis = np.array([dH * quad(lambda t: 1.0 / E_z(t), 0.0, z)[0] / 1000.0 for z in z2s])
    DMs = (R_curv / 1000.0) * np.sin(chis / (R_curv / 1000.0))
    DAs = DMs / (1.0 + z2s)

    p2.hline(5.333, color="crimson", dash="5,3", width=2.0)
    p2.curve(z2s, chis, color="blue", width=2.4)
    p2.curve(z2s, DMs, color="purple", width=1.8, dash="4,3")
    p2.curve(z2s, DAs, color="teal", width=2.2)

    p2.vline(2.0, color="muted", dash="3,3", width=1.2)
    p2.marker(2.0, 3.728, color="blue", r=4.6)
    p2.marker(2.0, 1.222, color="teal", r=4.6)
    c.label(p2.tx(0.15), p2.ty(5.333) - 8.0, "Future Event Horizon χ_{EH} = 5.33 Gpc", color="crimson", size=8.8, bold=True, anchor="start")
    c.label(p2.tx(1.88), p2.ty(4.18), "χ(2) = 3.73 Gpc < χ_{EH}", color="blue", size=8.6, bold=True, anchor="end")
    c.label(p2.tx(2.12), p2.ty(1.222) + 4.0, "D_A(2) = 1.22 Gpc", color="teal", size=8.6, bold=True, anchor="start")
    c.label(70.0 + 388.0 / 2.0, 264.0 + 140.0 + 35.0, "Redshift z  [closed k = +1: D_M = R_{curv} sin(χ/R_{curv})]", color="ink", size=10.0, anchor="middle")

    info_card(
        c, 480.0, 32.0, 318.0,
        "Cosmological Inversion Results",
        [
            ("Reconstructed Density Params", "\\Omega_r=0.01,\\;\\Omega_m=0.60,\\;\\Omega_k=-0.10"),
            ("Exotic & Vacuum Components", "\\Omega_w=0.15,\\;\\Omega_\\Lambda=0.34\\; (\\Sigma=1.00)"),
            ("Closed Curvature & Age", "R_{\\mathrm{curv}}=11.85\\,\\mathrm{Gpc},\\; t_0=9.51\\,\\mathrm{Gyr}"),
            ("Acceleration & Transition", "q_0=-0.105<0,\\; z_{\\mathrm{tr}}=0.108"),
            ("z = 2 Galaxy Angular Size", "D_A=1222\\,\\mathrm{Mpc} \\implies \\theta=4.22''"),
            ("Fate & Event Horizon", "\\mathrm{Expands forever;}\\; \\chi(2) < \\chi_{\\mathrm{EH}}\\; (\\mathrm{Yes!})"),
        ],
        row_h=56.0,
        eq_size=9.9,
    )
    return c


# ===========================================================================
# DAY 85 (11.01.2027, Matei) — ALMA Radio Interferometry of Betelgeuse
# ===========================================================================


def potd_2027_01_11_desc() -> GGBCanvas:
    """Day 85 Desc: Neutral East-West two-element radio interferometer path-delay geometry."""
    c = GGBCanvas(620, 400, theme="ggb_match", title="POTD Day 85 Setup")
    c.label(310.0, 26.0, "Two-Element East–West Millimeter Interferometer (ALMA, 345 GHz)", color="black", size=11.8, bold=True, anchor="middle")

    # Ground line & two 12m dishes separated by baseline B = 3.00 km
    gy = 296.0
    x1, x2 = 148.0, 472.0
    c.segment((60.0, gy), (560.0, gy), color="ink", width=2.0)
    c.label(552.0, gy + 16.0, "East", color="muted", size=9.4, anchor="end")
    c.label(68.0, gy + 16.0, "West", color="muted", size=9.4, anchor="start")

    # Incoming wavefronts tilted at angle H = 30 deg from zenith (coming from upper-right, math angle 60 deg)
    ang = math.radians(30.0)
    sx, sy = math.sin(ang), -math.cos(ang)
    p1 = (x1, gy - 20.0)
    p2 = (x2, gy - 20.0)

    for px, py, lbl in [(x1, gy - 20.0, "Dish 1 (W, D=12 m)"), (x2, gy - 20.0, "Dish 2 (E, D=12 m)")]:
        c.segment((px, gy), (px, py), color="ink", width=3.0)
        # Parabolic dish vertex sits at (px, py), opening concave toward Betelgeuse (60 deg math angle)
        c.arc(px + 24.0 * sx, py + 24.0 * sy, 24.0, 192.0, 288.0, stroke="blue", width=3.2)
        c.label(px, gy + 24.0, lbl, color="blue", size=9.6, bold=True, anchor="middle")

    # Parallel rays to Dish 1 and Dish 2
    r_len = 212.0
    c.vector((p1[0] + r_len * sx, p1[1] + r_len * sy), p1, color="teal", width=2.0)
    c.vector((p2[0] + r_len * sx, p2[1] + r_len * sy), p2, color="teal", width=2.0)
    c.label(p2[0] + 100.0 * sx + 14.0, p2[1] + 100.0 * sy, "To Betelgeuse", color="teal", size=10.0, bold=True, anchor="start")

    # Wavefront perpendicular from Dish 2 to Ray 1
    B_px = x2 - x1
    extra = B_px * sx
    wf_pt = (p1[0] + extra * sx, p1[1] + extra * sy)
    c.dashed(p2, wf_pt, color="crimson", width=2.0, dash="5,3")
    c.segment(p1, wf_pt, color="crimson", width=3.0)
    c.right_angle(wf_pt, p2, p1, size=11.0, color="crimson")

    c.label(0.5 * (p1[0] + wf_pt[0]) - 12.0, 0.5 * (p1[1] + wf_pt[1]) - 6.0, "c τ_g = B cos δ sin H", color="crimson", size=9.6, bold=True, anchor="end")
    c.label(0.5 * (p2[0] + wf_pt[0]) + 10.0, 0.5 * (p2[1] + wf_pt[1]) - 12.0, "Projected baseline B_{proj}", color="crimson", size=9.4, bold=True, anchor="start")

    c.vector((x1, gy + 44.0), (x2, gy + 44.0), color="ink", width=1.8, double_arrow=True, label="E–W Baseline B = 3.00 km", label_offset=(0, 16), label_size=9.8)
    c.label(310.0, 386.0, "Uniform circular disk model: θ_d = 44.0 mas, T_B = 3400 K at ν = 345.0 GHz", color="muted", size=9.2, italic=True, anchor="middle")
    return c


def potd_2027_01_11_sol() -> GGBCanvas:
    """Day 85 Sol: Exact Bessel visibility curve |V(B)| = |2 J1(x)/x| for Betelgeuse at 345 GHz."""
    c = GGBCanvas(820, 450, theme="ggb_match", title="POTD Day 85 Solution")
    c.label(250.0, 26.0, "Fringe Visibility |V(B)| of Betelgeuse (θ_d = 44 mas, 345 GHz)", color="black", size=11.8, bold=True, anchor="middle")

    c_l = 2.99792458e8
    lam = c_l / 345.0e9
    th_d = 44.0e-3 / 206265.0

    p = Plot2D(
        c,
        rect=(70.0, 56.0, 388.0, 306.0),
        xlim=(0.0, 10.5),
        ylim=(0.0, 1.12),
        xlabel="Projected Baseline B_{proj} (km)",
        ylabel="Visibility Amplitude |V|",
        xticks=[0, 2, 4, 6, 8, 10],
        yticks=[0.0, 0.2, 0.4, 0.6, 0.8, 1.0],
        xfmt="{:.0f}",
        yfmt="{:.1f}",
    )

    bs = np.linspace(0.01, 10.4, 400)
    xs = math.pi * (bs * 1e3 / lam) * th_d
    vis = np.abs(2.0 * bessel_j1(xs) / xs)
    p.curve(bs, vis, color="blue", width=2.6)

    b_null1 = 3.83170597 * lam / (math.pi * th_d) / 1e3  # 4.968 km
    b_null2 = 7.01558667 * lam / (math.pi * th_d) / 1e3  # 9.097 km
    v_3 = abs(2.0 * bessel_j1(math.pi * (3000.0 / lam) * th_d) / (math.pi * (3000.0 / lam) * th_d))
    v_65 = abs(2.0 * bessel_j1(math.pi * (6500.0 / lam) * th_d) / (math.pi * (6500.0 / lam) * th_d))

    p.vline(b_null1, color="crimson", dash="4,3", width=1.6)
    p.marker(3.0, v_3, color="teal", r=5.2)
    c.label(p.tx(3.0) + 10.0, p.ty(v_3) - 6.0, "3.00 km (|V|=0.465)", color="teal", size=9.0, bold=True, anchor="start")
    p.marker(b_null1, 0.0, color="crimson", r=5.4)
    c.label(p.tx(b_null1) + 6.0, p.ty(0.92), "1st Null: B_{null} = 4.97 km", color="crimson", size=9.2, bold=True, anchor="start")
    p.marker(6.5, v_65, color="purple", r=5.0)
    c.label(p.tx(6.5) + 8.0, p.ty(v_65) - 14.0, "6.50 km (|V|=0.131)", color="purple", size=8.8, bold=True, anchor="start")
    p.marker(b_null2, 0.0, color="muted", r=4.0)
    c.label(p.tx(b_null2), p.ty(0.0) - 12.0, "2nd null", color="muted", size=8.4, anchor="middle")

    info_card(
        c, 480.0, 34.0, 318.0,
        "ALMA Interferometry Results",
        [
            ("Wavelength & Beam Scales", "\\lambda=0.869\\,\\mathrm{mm},\\; \\theta_{\\mathrm{PB}}=15.2'',\\; \\theta_f=59.8\\,\\mathrm{mas}"),
            ("At H = +2.00 h (δ = +7.41°)", "B_{\\mathrm{proj}}=2.61\\,\\mathrm{km},\\; \\tau_g=4.96\\,\\mu\\mathrm{s}"),
            ("Natural Fringe Frequency", "\\nu_{\\mathrm{fr}} = 216.2\\,\\mathrm{Hz}"),
            ("First Bessel Visibility Null", "B_{\\mathrm{null}} = 1.22\\,\\lambda/\\theta_d = 4.97\\,\\mathrm{km}"),
            ("Rayleigh–Jeans Disk Flux", "S_\\nu = 444\\,\\mathrm{mJy}\\; (T_B = 3400\\,\\mathrm{K})"),
            ("40-Antenna Array Sensitivity", "\\sigma_{40} = 0.0684\\,\\mathrm{mJy} \\implies \\mathrm{SNR} \\approx 6500"),
        ],
        row_h=56.0,
        eq_size=9.9,
    )
    return c


# ===========================================================================
# DAY 86 (12.01.2027, Matei) — Bonnor-Ebert & Magnetic Flux-Freezing
# ===========================================================================


def potd_2027_01_12_desc() -> GGBCanvas:
    """Day 86 Desc: Neutral magnetized spherical molecular core under ambient cloud pressure."""
    c = GGBCanvas(620, 400, theme="ggb_match", title="POTD Day 86 Setup")
    c.label(310.0, 26.0, "Isothermal Magnetized Prestellar Core Under External Cloud Pressure", color="black", size=11.6, bold=True, anchor="middle")

    cx, cy, R = 310.0, 206.0, 108.0
    # Uniform vertical magnetic field lines B_0 (spaced around core labels for clean readability)
    for dx in [-88.0, -48.0, 48.0, 88.0]:
        c.vector((cx + dx, cy + 148.0), (cx + dx, cy - 148.0), color="blue", width=1.6)
    c.label(cx + 98.0, cy - 134.0, "B₀ = 35.0 μG", color="blue", size=10.2, bold=True, anchor="start")

    # Spherical molecular core
    c.circle(cx, cy, R, stroke="teal", fill="sky", width=2.4, fill_opacity=0.22)
    c.segment((cx, cy), (cx + R, cy), color="ink", width=1.8, dash="4,3")
    c.label(cx + R * 0.50, cy - 10.0, "R₀ = 0.070 pc", color="ink", size=9.8, bold=True, anchor="middle")

    # Inward ambient pressure arrows P_ext around sphere
    for deg in [25, 155, 205, 335]:
        a = math.radians(deg)
        p_out = (cx + (R + 48.0) * math.cos(a), cy - (R + 48.0) * math.sin(a))
        p_in = (cx + (R + 8.0) * math.cos(a), cy - (R + 8.0) * math.sin(a))
        c.vector(p_out, p_in, color="crimson", width=2.2)
    c.label(cx - R - 54.0, cy - 58.0, "P_{ext}/k_B = 4.5×10⁴ K cm⁻³", color="crimson", size=9.4, bold=True, anchor="end")
    c.label(cx, cy + 28.0, "T = 10.0 K,  μ = 2.33", color="teal", size=9.8, bold=True, anchor="middle")
    c.label(cx, cy + 46.0, "n = 4.00×10⁴ cm⁻³", color="teal", size=9.6, bold=True, anchor="middle")

    c.label(310.0, 384.0, "Test Jeans, Bonnor–Ebert, and magnetic criticality, then track flux-frozen collapse to 200 AU", color="muted", size=9.1, italic=True, anchor="middle")
    return c


def potd_2027_01_12_sol() -> GGBCanvas:
    """Day 86 Sol: Bonnor-Ebert Stability Curve M_BE(P_ext) + Flux-Freezing B(n) ∝ n^(2/3) Scaling."""
    c = GGBCanvas(820, 460, theme="ggb_match", title="POTD Day 86 Solution")
    c.label(252.0, 24.0, "Bonnor–Ebert Instability & Ideal-MHD Flux-Freezing (B ∝ n²/³)", color="black", size=11.6, bold=True, anchor="middle")

    # Top Plot2D: log10(M_BE/Msun) vs log10(P_ext/kB in K cm^-3) for T=10 K
    p1 = Plot2D(
        c,
        rect=(70.0, 48.0, 388.0, 158.0),
        xlim=(3.5, 6.0),
        ylim=(-0.4, 1.0),
        xlabel="",
        ylabel="log₁₀(M/M⊙)",
        xticks=[3.5, 4.0, 4.5, 5.0, 5.5, 6.0],
        yticks=[-0.2, 0.2, 0.6, 1.0],
        xfmt="{:.1f}",
        yfmt="{:.1f}",
    )
    lp = np.linspace(3.55, 5.95, 120)
    # M_BE = 1.734 * (P / 4.5e4)^(-1/2)
    lm_be = math.log10(1.734) - 0.5 * (lp - math.log10(4.5e4))
    p1.fill_between(lp, lm_be, np.full_like(lp, 1.0), fill="crimson", fill_opacity=0.09)
    p1.curve(lp, lm_be, color="crimson", width=2.4)
    p1.marker(math.log10(4.5e4), math.log10(3.311), color="blue", r=5.4)
    c.label(p1.tx(math.log10(4.5e4)) + 10.0, p1.ty(math.log10(3.311)) - 4.0, "Core (3.31 M⊙ > M_{BE})", color="blue", size=8.8, bold=True, anchor="start")
    p1.marker(math.log10(4.5e4), math.log10(1.734), color="crimson", r=4.4)
    c.label(p1.tx(math.log10(4.5e4)) - 8.0, p1.ty(math.log10(1.734)) + 14.0, "M_{BE} = 1.73 M⊙", color="crimson", size=8.6, bold=True, anchor="end")
    c.label(p1.tx(5.45), p1.ty(0.76), "Unstable Collapse", color="crimson", size=8.8, bold=True, anchor="middle")
    c.label(70.0 + 388.0 / 2.0, 48.0 + 158.0 + 34.0, "log₁₀(P_{ext}/k_B  [K cm⁻³])  [T = 10 K isotherm]", color="ink", size=10.0, anchor="middle")

    # Bottom Plot2D: Flux freezing log10(B / uG) vs log10(n / cm^-3)
    p2 = Plot2D(
        c,
        rect=(70.0, 264.0, 388.0, 140.0),
        xlim=(4.0, 10.8),
        ylim=(1.0, 5.8),
        xlabel="",
        ylabel="log₁₀(B / μG)",
        xticks=[4, 6, 8, 10],
        yticks=[1, 2, 3, 4, 5],
        xfmt="{:.0f}",
        yfmt="{:.0f}",
    )
    ln = np.linspace(4.2, 10.5, 120)
    lb = math.log10(35.0) + (2.0 / 3.0) * (ln - math.log10(4.0e4))
    lb_crit = math.log10(72.9) + (2.0 / 3.0) * (ln - math.log10(4.0e4))
    p2.curve(ln, lb_crit, color="muted", width=1.6, dash="4,3")
    p2.curve(ln, lb, color="blue", width=2.5)
    n0_l, n1_l = math.log10(4.0e4), math.log10(4.0e4 * 72.19**3)
    p2.marker(n0_l, math.log10(35.0), color="teal", r=5.0)
    c.label(p2.tx(n0_l) + 8.0, p2.ty(math.log10(35.0)) + 10.0, "Core: 35 μG (0.07 pc)", color="teal", size=8.6, bold=True, anchor="start")
    p2.marker(n1_l, math.log10(1.824e5), color="crimson", r=5.0)
    c.label(p2.tx(n1_l) - 8.0, p2.ty(math.log10(1.824e5)) + 14.0, "200 AU: 182 mG", color="crimson", size=8.6, bold=True, anchor="end")
    c.label(p2.tx(7.2), p2.ty(4.5), "B_{crit} (λ_B = 1)", color="muted", size=8.6, anchor="end")
    c.label(70.0 + 388.0 / 2.0, 264.0 + 140.0 + 35.0, "log₁₀(n / cm⁻³)  [ideal flux-freezing: B ∝ R⁻² ∝ ρ²/³]", color="ink", size=10.0, anchor="middle")

    info_card(
        c, 480.0, 32.0, 318.0,
        "Core Collapse & MHD Results",
        [
            ("Sound Speed & Free-Fall Time", "c_s = 188.2\\,\\mathrm{m/s},\\; t_{\\mathrm{ff}} = 168.5\\,\\mathrm{kyr}"),
            ("Core vs Jeans Mass", "M = 3.31\\,M_\\odot > M_J = 2.69\\,M_\\odot"),
            ("Bonnor–Ebert Critical Mass", "M_{\\mathrm{BE}} = 1.73\\,M_\\odot\\; (\\mathrm{Unstable!})"),
            ("Magnetic Criticality Ratio", "\\lambda_B = 2.08 > 1\\; (\\mathrm{Supercritical})"),
            ("Critical Supporting Field", "B_{\\mathrm{crit}} = 72.9\\,\\mu\\mathrm{G}"),
            ("Collapse to 200 AU (U_B/|U_g|=const)", "B_1 = 182\\,\\mathrm{mG}\\; (B \\propto \\rho^{2/3})"),
        ],
        row_h=56.0,
        eq_size=10.0,
    )
    return c


# ===========================================================================
# DAY 87 (13.01.2027, Matei) — Blazar Synchrotron & SSC
# ===========================================================================


def potd_2027_01_13_desc() -> GGBCanvas:
    """Day 87 Desc: Neutral relativistic blazar jet cone, emission blob & beaming angle."""
    c = GGBCanvas(620, 400, theme="ggb_match", title="POTD Day 87 Setup")
    c.label(310.0, 26.0, "Relativistic Blazar Jet (Γ = 12.0, θ_{obs} = 3.50°) & Emission Blob", color="black", size=11.8, bold=True, anchor="middle")

    # SMBH & Accretion Disk on left
    bx, by = 92.0, 232.0
    c.ellipse(bx, by, 16.0, 56.0, stroke="amber", fill="gold_fill", width=2.0, fill_opacity=0.30)
    c.circle(bx, by, 14.0, stroke="black", fill="black", width=1.8, fill_opacity=0.88)
    c.label(bx, by + 76.0, "SMBH + Disk", color="ink", size=9.6, bold=True, anchor="middle")

    # Jet axis tilted up-right at 18 deg (schematic angle for clarity, annotated true 3.50 deg)
    j_ang = math.radians(18.0)
    jx, jy = math.cos(j_ang), -math.sin(j_ang)
    c.polygon(
        [(bx + 12.0, by - 4.0), (bx + 360.0 * jx - 24.0 * jy, by + 360.0 * jy + 24.0 * jx),
         (bx + 360.0 * jx + 24.0 * jy, by + 360.0 * jy - 24.0 * jx)],
        stroke="blue", fill="sky", width=1.6, fill_opacity=0.14, layer="fills",
    )
    c.dashed((bx, by), (bx + 420.0 * jx, by + 420.0 * jy), color="blue", width=1.8, dash="5,3")
    c.label(bx + 360.0 * jx, by + 360.0 * jy - 24.0, "Jet axis (Γ = 12.0)", color="blue", size=9.8, bold=True, anchor="middle")

    # Line of sight horizontal rightward to Earth
    c.dashed((bx, by), (556.0, by), color="teal", width=1.8, dash="5,4")
    c.point(556.0, by, label="Earth (z = 0.30)", color="teal", r=5.6, offset=(0, 20), anchor="middle", avoid_collisions=False, label_size=9.8, label_color="teal")
    c.angle_arc((bx, by), (556.0, by), (bx + 360.0 * jx, by + 360.0 * jy), r=92.0, label="\\theta_{\\mathrm{obs}} = 3.50^\\circ", color="crimson", label_size=9.8, label_radius_factor=1.50)

    # Spherical emission blob along jet
    mx, my = bx + 205.0 * jx, by + 205.0 * jy
    c.circle(mx, my, 24.0, stroke="crimson", fill="crimson", width=2.0, fill_opacity=0.22)
    c.label(mx - 8.0, my - 34.0, "Blob (R′, B′ = 0.80 G)", color="crimson", size=9.6, bold=True, anchor="middle")
    c.label(mx + 42.0, my + 42.0, "Relativistic electrons (γ = 10⁴)", color="purple", size=9.2, bold=True, anchor="start")

    c.label(310.0, 382.0, "Viewing angle lies inside beaming cone (1/Γ ≈ 4.8°); compute δ, synchrotron break & SSC peak", color="muted", size=9.2, italic=True, anchor="middle")
    return c


def potd_2027_01_13_sol() -> GGBCanvas:
    """Day 87 Sol: Double-humped Blazar Synchrotron + SSC SED & Doppler Factor Beaming Curve."""
    c = GGBCanvas(820, 460, theme="ggb_match", title="POTD Day 87 Solution")
    c.label(252.0, 24.0, "Blazar Double-Humped SED (Synchrotron + SSC) & Doppler Beaming", color="black", size=11.6, bold=True, anchor="middle")

    # Top Plot2D: Schematic-to-scale double-humped log(nu F_nu) vs log10(nu_obs / Hz)
    p1 = Plot2D(
        c,
        rect=(70.0, 48.0, 388.0, 158.0),
        xlim=(11.5, 25.5),
        ylim=(-2.2, 0.8),
        xlabel="",
        ylabel="log₁₀(ν F_ν)",
        xticks=[12, 15, 18, 21, 24],
        yticks=[-2, -1, 0],
        xfmt="{:.0f}",
        yfmt="{:.0f}",
    )
    lnu = np.linspace(11.6, 25.4, 300)
    syn_y = -0.22 * (lnu - 15.61) ** 2 - 0.15 * np.maximum(0.0, lnu - 15.61) ** 2
    ssc_y = 0.27 - 0.20 * (lnu - 23.73) ** 2 - 0.25 * np.maximum(0.0, lnu - 23.73) ** 2
    tot_y = np.log10(10.0 ** syn_y + 10.0 ** ssc_y)
    m_s = syn_y > -2.2
    m_c = ssc_y > -2.2
    p1.curve(lnu[m_s], syn_y[m_s], color="blue", width=2.1, dash="4,3")
    p1.curve(lnu[m_c], ssc_y[m_c], color="crimson", width=2.1, dash="4,3")
    p1.curve(lnu, np.maximum(tot_y, -2.2), color="black", width=2.2)

    p1.vline(14.37, color="teal", dash="3,3", width=1.4)
    p1.marker(15.61, 0.0, color="blue", r=4.6)
    p1.marker(23.73, 0.27, color="crimson", r=4.6)
    c.label(p1.tx(14.37) - 5.0, p1.ty(-1.85), "ν_{break}", color="teal", size=8.6, bold=True, anchor="end")
    c.label(p1.tx(15.61), p1.ty(0.28), "Synch (16.7 eV)", color="blue", size=8.6, bold=True, anchor="middle")
    c.label(p1.tx(23.2), p1.ty(0.50), "SSC (2.22 GeV)", color="crimson", size=8.6, bold=True, anchor="end")
    c.label(70.0 + 388.0 / 2.0, 48.0 + 158.0 + 34.0, "log₁₀(Observed Frequency ν_{obs} / Hz)  [L_{SSC}/L_{syn} = 1.85]", color="ink", size=9.8, anchor="middle")

    # Bottom Plot2D: Exact Doppler factor delta(theta) & superluminal beta_app(theta) for Gamma = 12
    p2 = Plot2D(
        c,
        rect=(70.0, 264.0, 388.0, 140.0),
        xlim=(0.0, 15.0),
        ylim=(0.0, 26.0),
        xlabel="",
        ylabel="δ,  β_{app}",
        xticks=[0, 3.5, 7, 11, 15],
        yticks=[0, 8, 16, 24],
        xfmt="{:.1f}",
        yfmt="{:.0f}",
    )
    Gam = 12.0
    beta = math.sqrt(1.0 - 1.0 / Gam**2)
    ths = np.linspace(0.05, 14.8, 180)
    th_r = np.radians(ths)
    deltas = 1.0 / (Gam * (1.0 - beta * np.cos(th_r)))
    bapps = beta * np.sin(th_r) / (1.0 - beta * np.cos(th_r))

    p2.curve(ths, deltas, color="blue", width=2.4)
    p2.curve(ths, bapps, color="crimson", width=2.2, dash="5,3")
    p2.vline(3.5, color="teal", dash="3,3", width=1.4)
    p2.marker(3.5, 15.61, color="blue", r=4.8)
    p2.marker(3.5, 11.40, color="crimson", r=4.8)
    c.label(p2.tx(4.1), p2.ty(17.5), "δ(3.5°) = 15.61", color="blue", size=8.8, bold=True, anchor="start")
    c.label(p2.tx(4.3), p2.ty(6.2), "β_{app}(3.5°) = 11.40", color="crimson", size=8.8, bold=True, anchor="start")
    c.label(70.0 + 388.0 / 2.0, 264.0 + 140.0 + 35.0, "Viewing Angle θ_{obs} (deg)  [Γ = 12.0]", color="ink", size=10.0, anchor="middle")

    info_card(
        c, 480.0, 32.0, 318.0,
        "Blazar Jet & SSC Results",
        [
            ("Beaming & Superluminal Speed", "\\delta = 15.61,\\; \\beta_{\\mathrm{app}} = 11.40"),
            ("Causal Flare Timescale (z=0.3)", "\\Delta t_{\\mathrm{obs}} = R'(1+z)/(c\\delta) = 11.57\\,\\mathrm{hr}"),
            ("Observed Synchrotron Peak", "\\nu_{c,\\mathrm{obs}} = 4.04\\times10^{15}\\,\\mathrm{Hz}\\; (16.7\\,\\mathrm{eV})"),
            ("Cooling vs Escape Times", "t_{\\mathrm{cool}}' = 33.6\\,\\mathrm{hr} < t_{\\mathrm{esc}}' = 139\\,\\mathrm{hr}"),
            ("Cooling Break (γ_{break} = 2417)", "\\nu_{\\mathrm{break,obs}} = 2.36\\times10^{14}\\,\\mathrm{Hz}\\; (0.97\\,\\mathrm{eV})"),
            ("SSC Peak & Dominance (x_{KN}=0.11)", "E_{\\mathrm{SSC}} = 2.22\\,\\mathrm{GeV},\\; L_{\\mathrm{SSC}}/L_{\\mathrm{syn}} = 1.85"),
        ],
        row_h=56.0,
        eq_size=9.8,
    )
    return c


# ===========================================================================
# DAY 88 (14.01.2027, Matei) — Eddington-Barbier Limb Darkening
# ===========================================================================


def potd_2027_01_14_desc() -> GGBCanvas:
    """Day 88 Desc: Neutral plane-parallel photosphere slab showing slant optical depth τ/μ = 1."""
    c = GGBCanvas(620, 400, theme="ggb_match", title="POTD Day 88 Setup")
    c.label(310.0, 26.0, "Plane-Parallel Solar Photosphere: Disk-Center vs Limb Sightlines", color="black", size=11.8, bold=True, anchor="middle")

    # Atmospheric slab layers (tau = 0 top, increasing downward)
    x0, x1 = 70.0, 550.0
    y_top, y_bot = 118.0, 326.0
    # Warm gradient bands
    c.polygon([(x0, y_top), (x1, y_top), (x1, y_top + 60.0), (x0, y_top + 60.0)], stroke="none", fill="gold_fill", fill_opacity=0.14, layer="fills")
    c.polygon([(x0, y_top + 60.0), (x1, y_top + 60.0), (x1, y_top + 140.0), (x0, y_top + 140.0)], stroke="none", fill="gold_fill", fill_opacity=0.28, layer="fills")
    c.polygon([(x0, y_top + 140.0), (x1, y_top + 140.0), (x1, y_bot), (x0, y_bot)], stroke="none", fill="rust", fill_opacity=0.20, layer="fills")

    c.segment((x0, y_top), (x1, y_top), color="black", width=2.4)
    c.label(x0 - 8.0, y_top + 4.0, "τ = 0", color="black", size=10.0, bold=True, anchor="end")
    c.dashed((x0, y_top + 56.0), (x1, y_top + 56.0), color="blue", width=1.3, dash="4,4")
    c.label(x0 - 8.0, y_top + 60.0, "τ = μ", color="blue", size=9.8, bold=True, anchor="end")
    c.dashed((x0, y_top + 168.0), (x1, y_top + 168.0), color="crimson", width=1.3, dash="4,4")
    c.label(x0 - 8.0, y_top + 172.0, "τ = 1", color="crimson", size=9.8, bold=True, anchor="end")

    # Vertical ray (disk center, mu = 1)
    vx = 204.0
    c.vector((vx, y_top + 168.0), (vx, 58.0), color="crimson", width=2.5)
    c.point(vx, y_top + 168.0, label="Deep, hotter layer", color="crimson", r=5.2, offset=(12, 6), anchor="start", avoid_collisions=False, label_size=9.4, label_color="crimson")
    c.label(vx, 50.0, "Disk Center (μ = 1, θ = 0°)", color="crimson", size=9.8, bold=True, anchor="middle")

    # Slant ray (near limb)
    sx = 398.0
    th_vis = math.radians(62.0)
    p_start = (sx - 56.0 * math.tan(th_vis), y_top + 56.0)
    p_end = (sx + 62.0 * math.tan(th_vis), y_top - 62.0)
    c.dashed((sx, y_top - 68.0), (sx, y_top + 30.0), color="muted", width=1.4, dash="4,3")
    c.vector(p_start, p_end, color="blue", width=2.5)
    c.point(p_start[0], p_start[1], label="Shallow, cooler layer", color="blue", r=5.2, offset=(-10, 14), anchor="end", avoid_collisions=False, label_size=9.4, label_color="blue")
    c.angle_arc((sx, y_top), (sx, y_top - 68.0), p_end, r=36.0, label="\\theta", color="blue", label_size=10.4, label_radius_factor=1.40)
    c.label(p_end[0] - 4.0, p_end[1] - 10.0, "Limb Ray (μ = cos θ)", color="blue", size=9.6, bold=True, anchor="end")

    c.label(310.0, 354.0, "Both sightlines traverse unit slant optical depth (Δτ/μ = 1) to escape", color="ink", size=9.8, bold=True, anchor="middle")
    c.label(310.0, 380.0, "Solar photosphere (T_{eff} = 5772 K, R_{⊙,ang} = 960″): derive I(0, μ) & wavelength dependence", color="muted", size=9.2, italic=True, anchor="middle")
    return c


def potd_2027_01_14_sol() -> GGBCanvas:
    """Day 88 Sol: Exact Wavelength-Dependent Solar Limb Darkening & Grey Photospheric T(tau) Profile."""
    c = GGBCanvas(820, 460, theme="ggb_match", title="POTD Day 88 Solution")
    c.label(252.0, 24.0, "Solar Limb Darkening I_λ(μ)/I_λ(1) & Grey Eddington T(τ)", color="black", size=11.8, bold=True, anchor="middle")

    Teff = 5772.0
    h_pl, c_l, kB = 6.62607015e-34, 2.99792458e8, 1.380649e-23

    def T_tau(tau: np.ndarray | float):
        return Teff * (0.75 * (tau + 2.0 / 3.0)) ** 0.25

    def B_lam(lam_nm: float, T):
        lam = lam_nm * 1e-9
        return (2.0 * h_pl * c_l**2 / lam**5) / np.expm1(h_pl * c_l / (lam * kB * T))

    # Top Plot2D: Exact limb darkening I(mu)/I(1) vs mu
    p1 = Plot2D(
        c,
        rect=(70.0, 48.0, 388.0, 158.0),
        xlim=(0.0, 1.04),
        ylim=(0.15, 1.08),
        xlabel="",
        ylabel="I(μ) / I(1)",
        xticks=[0.0, 0.2, 0.4, 0.6, 0.8, 1.0],
        yticks=[0.2, 0.4, 0.6, 0.8, 1.0],
        xfmt="{:.1f}",
        yfmt="{:.1f}",
    )
    mus = np.linspace(0.0, 1.0, 160)
    T_m = T_tau(mus)
    i400 = B_lam(400.0, T_m) / B_lam(400.0, T_tau(1.0))
    i1600 = B_lam(1600.0, T_m) / B_lam(1600.0, T_tau(1.0))
    ibol = 1.0 - 0.600 * (1.0 - mus)

    p1.curve(mus, i1600, color="rust", width=2.4)
    p1.curve(mus, ibol, color="ink", width=2.0, dash="5,3")
    p1.curve(mus, i400, color="blue", width=2.5)
    p1.vline(0.20, color="muted", dash="3,3", width=1.3)
    p1.marker(0.20, float(B_lam(400.0, T_tau(0.2)) / B_lam(400.0, T_tau(1.0))), color="blue", r=4.6)
    p1.marker(0.20, float(B_lam(1600.0, T_tau(0.2)) / B_lam(1600.0, T_tau(1.0))), color="rust", r=4.6)
    c.label(p1.tx(0.24), p1.ty(0.84), "1600 nm (0.720)", color="rust", size=8.6, bold=True, anchor="start")
    c.label(p1.tx(0.57), p1.ty(0.58), "Bolometric (u=0.60)", color="ink", size=8.4, anchor="start")
    c.label(p1.tx(0.25), p1.ty(0.32), "400 nm (0.351)", color="blue", size=8.6, bold=True, anchor="start")
    c.label(70.0 + 388.0 / 2.0, 48.0 + 158.0 + 34.0, "Direction Cosine μ = cos θ  (Limb = 0 → Center = 1)", color="ink", size=10.0, anchor="middle")

    # Bottom Plot2D: Exact Eddington photospheric T(tau)
    p2 = Plot2D(
        c,
        rect=(70.0, 264.0, 388.0, 140.0),
        xlim=(0.0, 1.5),
        ylim=(4600.0, 6600.0),
        xlabel="",
        ylabel="Temp T (K)",
        xticks=[0.0, 0.2, 0.67, 1.0, 1.4],
        yticks=[4800, 5400, 6000, 6600],
        xfmt="{:.2f}",
        yfmt="{:.0f}",
    )
    taus = np.linspace(0.0, 1.48, 160)
    p2.curve(taus, T_tau(taus), color="crimson", width=2.5)
    p2.marker(0.0, T_tau(0.0), color="blue", r=4.6)
    c.label(p2.tx(0.05), p2.ty(T_tau(0.0)) + 14.0, "T₀ = 4854 K", color="blue", size=8.6, bold=True, anchor="start")
    p2.marker(2.0 / 3.0, Teff, color="teal", r=4.8)
    c.label(p2.tx(2.0 / 3.0) + 8.0, p2.ty(Teff) + 12.0, "τ=2/3: T_{eff}=5772 K", color="teal", size=8.6, bold=True, anchor="start")
    p2.marker(1.0, T_tau(1.0), color="crimson", r=4.6)
    c.label(p2.tx(1.0) - 8.0, p2.ty(T_tau(1.0)) - 12.0, "T(1) = 6103 K", color="crimson", size=8.6, bold=True, anchor="end")
    c.label(70.0 + 388.0 / 2.0, 264.0 + 140.0 + 35.0, "Vertical Optical Depth τ  [T(τ)⁴ = (3/4) T_{eff}⁴ (τ + 2/3)]", color="ink", size=10.0, anchor="middle")

    info_card(
        c, 480.0, 32.0, 318.0,
        "Eddington–Barbier Results",
        [
            ("Formal Solution & Limb Coeff", "I(0,\\mu) = S(\\tau=\\mu),\\; u = b/(a+b)"),
            ("Grey Eddington Photosphere", "T(2/3) = T_{\\mathrm{eff}},\\; u_{\\mathrm{bol}} = 3/5 = 0.600"),
            ("Solar Layer Temperatures", "T_0 = 4854\\,\\mathrm{K},\\; T(1) = 6103\\,\\mathrm{K}"),
            ("Violet vs Near-IR at μ = 0.20", "400\\,\\mathrm{nm}: 0.351\\; (u=0.81),\\; 1600\\,\\mathrm{nm}: 0.720"),
            ("Disk Position at μ = 0.20", "r = 0.9798\\,R_\\odot = 940.6''"),
            ("Disk-Averaged Flux Ratio", "F/(\\pi I(1)) = 1 - u/3 = 0.800"),
        ],
        row_h=56.0,
        eq_size=9.9,
    )
    return c


GENERATORS: dict[str, callable] = {
    "potd_2027_01_07_desc": potd_2027_01_07_desc,
    "potd_2027_01_07_sol": potd_2027_01_07_sol,
    "potd_2027_01_08_desc": potd_2027_01_08_desc,
    "potd_2027_01_08_sol": potd_2027_01_08_sol,
    "potd_2027_01_09_desc": potd_2027_01_09_desc,
    "potd_2027_01_09_sol": potd_2027_01_09_sol,
    "potd_2027_01_10_desc": potd_2027_01_10_desc,
    "potd_2027_01_10_sol": potd_2027_01_10_sol,
    "potd_2027_01_11_desc": potd_2027_01_11_desc,
    "potd_2027_01_11_sol": potd_2027_01_11_sol,
    "potd_2027_01_12_desc": potd_2027_01_12_desc,
    "potd_2027_01_12_sol": potd_2027_01_12_sol,
    "potd_2027_01_13_desc": potd_2027_01_13_desc,
    "potd_2027_01_13_sol": potd_2027_01_13_sol,
    "potd_2027_01_14_desc": potd_2027_01_14_desc,
    "potd_2027_01_14_sol": potd_2027_01_14_sol,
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
