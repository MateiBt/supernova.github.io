#!/usr/bin/env python3
"""
Wave F4C Deterministic SVG Generator — USAAAO First Round 2018, 2019, 2020
(scripts/figures/waves/wave_f4c_usaaao_fr_2018_2020.py).

Imports exclusively from scripts/figures/ggb_engine.py (`theme="ggb_match"`) so
every First Round figure maintains 1:1 GeoGebra visual parity with Waves F1–F4B
while preserving the pre-existing Bucket A hand-made GeoGebra figure
(`assets/img/USAAAO_2018/Q01_USAAAO_2018.jpeg`) and all canceled/voided exam
notices completely untouched.

Outputs 55 deterministic SVGs (13 _desc.svg + 42 _sol.svg) across 42 figured
problems in js/data/usaaao_2018.js, usaaao_2019.js, and usaaao_2020.js into
assets/img/figures/usaaao_fr/.
"""

from __future__ import annotations

import math
import sys
from pathlib import Path

import numpy as np
from scipy.special import j1 as bessel_j1

REPO_ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(REPO_ROOT / "scripts" / "figures"))

from ggb_engine import GGBCanvas, Optics2D, Orbit2D, Plot2D, Sphere3D  # noqa: E402

OUT_DIR = REPO_ROOT / "assets" / "img" / "figures" / "usaaao_fr"


# ---------------------------------------------------------------------------
# Shared clean GeoGebra layout helpers (matching Wave F4B conventions)
# ---------------------------------------------------------------------------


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


def planck_lambda_norm(lam_m: np.ndarray, temp_k: float) -> np.ndarray:
    """Compute Planck spectral radiance B_lambda(T) normalized to its peak = 1."""
    h = 6.62607015e-34
    c_light = 2.99792458e8
    k_b = 1.380649e-23
    x = (h * c_light) / (lam_m * k_b * temp_k)
    x = np.clip(x, 1e-6, 700.0)
    raw = (lam_m ** -5) / np.expm1(x)
    return raw / np.max(raw)


def planck_lambda_si(lam_m: np.ndarray, temp_k: float) -> np.ndarray:
    """Compute physical Planck spectral radiance B_lambda(T) in W m^-2 sr^-1 m^-1."""
    h = 6.62607015e-34
    c_light = 2.99792458e8
    k_b = 1.380649e-23
    x = (h * c_light) / (lam_m * k_b * temp_k)
    x = np.clip(x, 1e-6, 700.0)
    return (2.0 * h * c_light ** 2) / (lam_m ** 5 * np.expm1(x))


def draw_meridian_dome(
    c: GGBCanvas,
    cx: float,
    cy: float,
    r: float,
    title: str,
    show_lower: bool = True,
) -> None:
    """Draw a standard 2D local meridian cross-section dome (N left, S right, Z top)."""
    c.label(cx, 28.0, title, color="black", size=12.4, bold=True, anchor="middle")
    # Upper celestial hemisphere semicircle
    th = np.linspace(0.0, math.pi, 160)
    pts = [(cx - r * math.cos(t), cy - r * math.sin(t)) for t in th]
    c.polyline(pts, stroke="ink", width=2.2)
    # Optional dashed lower hemisphere (below horizon)
    if show_lower:
        th_low = np.linspace(0.0, math.pi, 120)
        pts_low = [(cx - r * math.cos(t), cy + r * math.sin(t)) for t in th_low]
        c.polyline(pts_low, stroke="muted", width=1.4, dash="5,4", opacity=0.65)
        z_bot = cy + r * 0.55
    else:
        z_bot = cy + 20.0
    # Horizon diameter & zenith vertical
    c.segment((cx - r - 18.0, cy), (cx + r + 18.0, cy), color="ink", width=2.2)
    c.dashed((cx, z_bot), (cx, cy - r - 12.0), color="muted", width=1.4, dash="5,4")
    c.point(cx, cy, color="black", r=3.8, avoid_collisions=False)
    c.label(cx - r - 24.0, cy + 4.0, "N", color="black", size=13.0, bold=True, anchor="end")
    c.label(cx + r + 24.0, cy + 4.0, "S", color="black", size=13.0, bold=True, anchor="start")
    c.point(cx, cy - r, label="Z (Zenith)", color="black", r=4.0, offset=(0, -14), anchor="middle", avoid_collisions=False, label_size=11.0)


def dome_pt(cx: float, cy: float, r: float, alt_from_north_deg: float) -> tuple[float, float]:
    """Point on meridian circle at angle measured clockwise from North (N=0°, Z=90°, S=180°)."""
    ang = math.radians(alt_from_north_deg)
    return (cx - r * math.cos(ang), cy - r * math.sin(ang))


def draw_angle_wedge(
    c: GGBCanvas,
    cx: float,
    cy: float,
    rad: float,
    deg1: float,
    deg2: float,
    color: str = "blue",
    fill_opacity: float = 0.16,
    width: float = 1.6,
    mode: str = "math",
) -> tuple[float, float]:
    """Draw a filled circular sector wedge & arc; returns unit bisector direction (ux, uy) in SVG coords."""
    if mode == "dome":
        # Angles clockwise from North (left): x = cx - r cos(a), y = cy - r sin(a)
        a1, a2 = math.radians(deg1), math.radians(deg2)
        ts = np.linspace(a1, a2, 48)
        arc_pts = [(cx - rad * math.cos(t), cy - rad * math.sin(t)) for t in ts]
        mid = 0.5 * (a1 + a2)
        ux, uy = -math.cos(mid), -math.sin(mid)
    else:
        # Standard SVG math angles: +x right, +y UP -> svg_y = cy - r sin(a)
        a1, a2 = math.radians(deg1), math.radians(deg2)
        ts = np.linspace(a1, a2, 48)
        arc_pts = [(cx + rad * math.cos(t), cy - rad * math.sin(t)) for t in ts]
        mid = 0.5 * (a1 + a2)
        ux, uy = math.cos(mid), -math.sin(mid)
    poly = [(cx, cy)] + arc_pts
    c.polygon(poly, stroke="none", fill=color, fill_opacity=fill_opacity, layer="fills")
    c.polyline(arc_pts, stroke=color, width=width, layer="main")
    return (ux, uy)


def draw_half_lit_disk(
    c: GGBCanvas,
    cx: float,
    cy: float,
    r: float,
    lit_side: str = "left",
    lit_color: str = "gold",
    dark_color: str = "ink",
) -> None:
    """Draw a crisp half-illuminated Quarter phase planetary disk."""
    c.circle(cx, cy, r, stroke="ink", fill=dark_color, fill_opacity=0.78, width=1.8)
    if lit_side == "left":
        ts = np.linspace(math.pi / 2.0, 3.0 * math.pi / 2.0, 60)
    else:
        ts = np.linspace(-math.pi / 2.0, math.pi / 2.0, 60)
    pts = [(cx + r * math.cos(t), cy - r * math.sin(t)) for t in ts]
    c.polygon(pts, stroke="ink", fill=lit_color, fill_opacity=0.88, width=1.6, layer="main")
    c.segment((cx, cy - r), (cx, cy + r), color="ink", width=1.4)


# ===========================================================================
# USAAAO 2018 FIRST ROUND — 13 SVGs (2 _desc + 11 _sol across 11 entries)
# (Bucket A untouched: q1_usaaao_2018 -> Q01_USAAAO_2018.jpeg)
# ===========================================================================


def fr2018_q3_sol() -> GGBCanvas:
    """Wien's Displacement Law Planck curves: T = 10,000 K (peak 2,900 Å UV) vs Sun 5,800 K."""
    c = GGBCanvas(width=920, height=456, theme="ggb_match", title="USAAAO 2018 Q3 Solution — Wien's Law Peak Wavelength at 10,000 K")
    p = Plot2D(
        c,
        rect=(78.0, 56.0, 444.0, 332.0),
        xlim=(500.0, 11500.0), ylim=(0.0, 1.18),
        xlabel="Wavelength  λ (Å)",
        ylabel="Normalized Radiance  B_{λ} / B_{λ,max}",
        title="Blackbody Spectrum & Wien Shift (10,000 K vs. 5,800 K Sun)",
        xticks=[1000, 2900, 5000, 7000, 9000, 11000],
        yticks=[0.0, 0.25, 0.5, 0.75, 1.0],
    )
    # Shade visible band 4000–7000 Å
    vx0, vy1 = p.pt(4000.0, 1.16)
    vx1, vy0 = p.pt(7000.0, 0.0)
    c.polygon([(vx0, vy0), (vx1, vy0), (vx1, vy1), (vx0, vy1)], stroke="none", fill="gold_fill", fill_opacity=0.35, layer="fills")
    c.label(0.5 * (vx0 + vx1), vy1 + 16.0, "Visible (4,000–7,000 Å)", color="amber", size=9.4, bold=True, anchor="middle")
    c.label(p.tx(2200.0), vy1 + 16.0, "UV", color="purple", size=9.6, bold=True, anchor="middle")
    c.label(p.tx(9300.0), vy1 + 16.0, "Near-IR", color="rust", size=9.4, bold=True, anchor="middle")

    lam_A = np.linspace(550.0, 11500.0, 500)
    lam_m = lam_A * 1e-10
    b_10k = planck_lambda_norm(lam_m, 10000.0)
    b_sun = planck_lambda_norm(lam_m, 5800.0)

    p.curve(lam_A, b_10k, color="blue", width=2.7)
    p.curve(lam_A, b_sun, color="amber", width=2.2, dash="6,4")

    p.vline(2897.8, color="blue", dash="3,3", width=1.4)
    p.vline(4996.2, color="amber", dash="3,3", width=1.3)
    p.marker(2897.8, 1.0, color="blue", r=5.0)
    p.marker(4996.2, 1.0, color="amber", r=4.6)

    px1, py1 = p.pt(2897.8, 1.0)
    multiline_label(c, px1 - 8.0, py1 - 6.0, ["10,000 K star", "λ_{max} = 2,900 Å"], line_h=12.5, color="blue", size=9.5, bold=True, anchor="end")
    px2, py2 = p.pt(4996.2, 1.0)
    multiline_label(c, px2 + 12.0, py2 + 2.0, ["Sun (5,800 K)", "λ_{max} ≈ 5,000 Å"], line_h=12.5, color="amber", size=9.3, bold=True, anchor="start")

    # Curve labels along tails
    c.label(*p.pt(7600.0, 0.72), "T = 5,800 K", color="amber", size=9.6, bold=True, anchor="start")
    c.label(*p.pt(6000.0, 0.25), "T = 10,000 K", color="blue", size=9.6, bold=True, anchor="start")

    info_card(
        c, 548.0, 56.0, 344.0, "Wien's Displacement Law",
        [
            ("Wien's constant in Å·K:", "b ≈ 2.898 × 10^{7} Å·K ≈ 2.9 × 10^{7} Å·K"),
            ("Star surface temperature:", "T = 10,000 K = 10^{4} K"),
            ("Peak wavelength:", "λ_{max} = b / T = (2.9 × 10^{7}) / 10^{4}"),
            ("Exact result (Ultraviolet):", "λ_{max} = 2,900 Å  (290 nm)"),
            ("Comparison (5,800 K Sun):", "λ_{max,☉} ≈ 5,000 Å  (visible)"),
            ("Answer:", "(b)  2,900 Å"),
        ],
        row_h=51.0,
        eq_size=11.0,
    )
    return c


def fr2018_q4_sol() -> GGBCanvas:
    """3D Celestial Sphere showing Capella culminating at zenith Z (φ = δ = +45°58') -> azimuth undefined."""
    c = GGBCanvas(width=920, height=460, theme="ggb_match", title="USAAAO 2018 Q4 Solution — Azimuth Singularity of Capella at the Zenith")
    c.label(268.0, 28.0, "Celestial Sphere at φ = +45°58' N (Zenith Culmination)", color="black", size=12.4, bold=True, anchor="middle")

    sp = Sphere3D(c, cx=268.0, cy=246.0, radius=176.0, az_deg=-34.0, el_deg=20.0)
    sp.draw_outline(stroke="ink", fill="plane_fill", width=2.2, fill_opacity=0.06)

    # Horizon plane (normal = Z = [0, 0, 1])
    sp.draw_great_circle([0, 0, 1], color="ink", front_width=2.2, back_width=1.5, fill="plane_fill", fill_opacity=0.28)

    # Converging vertical circles (azimuthal planes A = 0°, 45°, 90°, 135°) all meeting at Z!
    for az_deg, col in [(0.0, "teal"), (45.0, "purple"), (90.0, "amber"), (135.0, "sky")]:
        rad = math.radians(az_deg)
        normal = np.array([math.cos(rad), -math.sin(rad), 0.0])
        # Draw upper hemisphere vertical semicircle only (z >= 0)
        u = np.array([math.sin(rad), math.cos(rad), 0.0])
        v = np.array([0.0, 0.0, 1.0])
        ts = np.linspace(0.0, math.pi, 90)
        pts3 = np.array([math.cos(t) * u + math.sin(t) * v for t in ts])
        sp.draw_curve_3d(pts3, color=col, front_width=1.6, back_width=1.1, back_dash="4,4", back_opacity=0.55)

    # Celestial Equator (normal = NCP)
    phi = math.radians(45.967)
    ncp = np.array([0.0, math.cos(phi), math.sin(phi)])
    sp.draw_great_circle(ncp, color="muted", front_width=1.6, back_width=1.2, back_dash="4,4")

    # Capella diurnal small circle (dec = +45°58' = phi -> passes right through Z!)
    dec = phi
    e1 = np.array([1.0, 0.0, 0.0])
    e2 = np.cross(ncp, e1)
    ts = np.linspace(0.0, 2.0 * math.pi, 160)
    cap_pts = np.array([
        math.sin(dec) * ncp + math.cos(dec) * (math.cos(t) * e1 + math.sin(t) * e2)
        for t in ts
    ])
    sp.draw_curve_3d(cap_pts, color="crimson", front_width=2.6, back_width=1.8, back_dash="6,4", back_opacity=0.72)

    # Observer center + Zenith axis
    sp.point_3d([0, 0, 0], label="O", color="black", r=3.5, offset=(-12, 12), avoid_collisions=False, label_size=10.5)
    sp.vector_3d([0, 0, 0], [0, 0, 1], color="black", width=1.8)
    sp.vector_3d([0, 0, 0], ncp, color="blue", width=1.9)

    # Cardinal points
    sp.point_3d([0, 1, 0], label="N", color="black", r=3.8, offset=(14, -4), avoid_collisions=False, label_size=11.5)
    sp.point_3d([0, -1, 0], label="S", color="black", r=3.8, offset=(-16, 12), avoid_collisions=False, label_size=11.5)
    sp.point_3d([1, 0, 0], label="E", color="black", r=3.5, offset=(14, 12), avoid_collisions=False, label_size=11.0)
    sp.point_3d([-1, 0, 0], label="W", color="black", r=3.5, offset=(-18, -6), avoid_collisions=False, label_size=11.0)

    # NCP & Capella at Z
    sp.point_3d(ncp, label="NCP (h = φ)", color="blue", r=4.6, offset=(14, -10), avoid_collisions=False, label_size=10.6, label_color="blue")
    zx, zy = sp.point_3d([0, 0, 1], color="crimson", r=6.0, avoid_collisions=False)
    multiline_label(c, zx - 10.0, zy - 26.0, ["Capella at Zenith Z", "(h = 90°, all A converge)"], line_h=12.5, color="crimson", size=10.0, bold=True, anchor="middle")

    # Diurnal path label placed cleanly left of diurnal track well below Z label
    cx_p, cy_p, _ = sp.project(eq_to_enu(45.967, 45.967, 118.0))
    multiline_label(c, cx_p - 34.0, cy_p + 18.0, ["Capella track", "δ = +45°58'"], line_h=12.0, color="crimson", size=9.6, bold=True, anchor="end")
    c.label(112.0, 398.0, "Vertical circles (A = 0°, 45°, 90°, 135°)", color="teal", size=9.4, bold=True, anchor="start")

    info_card(
        c, 534.0, 48.0, 358.0, "Zenith Azimuth Singularity",
        [
            ("Observer latitude:", "φ = +45°58' N"),
            ("Capella (α Aurigae) dec:", "δ ≈ +45°58'  (δ = φ)"),
            ("Upper culmination altitude:", "h_{max} = 90° − |φ − δ| = 90°"),
            ("Horizontal coordinate pole:", "All vertical circles (every A) meet at Z"),
            ("Azimuth at h = 90°:", "Coordinate singularity → Undefined"),
            ("Answer:", "(c)  Undefined"),
        ],
        row_h=52.0,
        eq_size=11.0,
    )
    return c


def fr2018_q5_sol() -> GGBCanvas:
    """Meridian dome showing Antares (δ = -26°19') tangent to South horizon at φ = 63°41' N."""
    c = GGBCanvas(width=920, height=460, theme="ggb_match", title="USAAAO 2018 Q5 Solution — Latitude Where Antares Never Rises")
    cx, cy, r = 266.0, 266.0, 174.0
    draw_meridian_dome(c, cx, cy, r, "Meridian Cross-Section: Never-Rising Threshold (φ = 63°41' N)")

    phi = 63.6833
    dec = -26.3167
    eq_alt_from_n = 180.0 - (90.0 - phi)  # 90 + phi = 153.68° from N (i.e. 26.32° above S)

    # NCP ray & point
    ncp_pt = dome_pt(cx, cy, r, phi)
    scp_pt = dome_pt(cx, cy, r, phi + 180.0)
    c.segment((cx, cy), ncp_pt, color="blue", width=2.3)
    c.dashed((cx, cy), scp_pt, color="blue", width=1.4, dash="5,4", opacity=0.6)
    c.point(*ncp_pt, label="NCP", color="blue", r=4.6, offset=(-16, -12), avoid_collisions=False, label_size=11.0, label_color="blue")

    # Celestial Equator diameter
    eq_s = dome_pt(cx, cy, r, eq_alt_from_n)
    eq_n = dome_pt(cx, cy, r, eq_alt_from_n + 180.0)
    c.segment(eq_n, eq_s, color="teal", width=2.2)
    c.point(*eq_s, color="teal", r=4.0, avoid_collisions=False)
    multiline_label(c, eq_s[0] + 10.0, eq_s[1] - 18.0, ["Celestial", "Equator"], line_h=12.0, color="teal", size=9.8, bold=True, anchor="start")

    # Antares diurnal chord parallel to Celestial Equator at dec = -26°19' -> upper culmination at S (alt=0)
    # Upper culmination is at dome angle 180° (point S), lower culmination at dome angle 180° + 2*(90 - |dec|) = 307.37°
    ant_upper = dome_pt(cx, cy, r, 180.0)
    ant_lower = dome_pt(cx, cy, r, 180.0 + 2.0 * (90.0 + dec))
    c.segment(ant_upper, ant_lower, color="crimson", width=2.6, dash="6,4")
    c.point(*ant_upper, color="crimson", r=5.4, avoid_collisions=False)
    multiline_label(c, ant_upper[0] - 8.0, ant_upper[1] + 22.0, ["Antares upper culm.", "(h_{max} = 0° at S)"], line_h=12.5, color="crimson", size=9.8, bold=True, anchor="end")

    # Angle wedges: phi (from N to NCP) and |delta| = 90 - phi (from S to Equator)
    ux1, uy1 = draw_angle_wedge(c, cx, cy, 56.0, 0.0, phi, color="blue", fill_opacity=0.16, mode="dome")
    c.label(cx + ux1 * 76.0, cy + uy1 * 76.0, "φ = 63°41'", color="blue", size=10.5, bold=True, anchor="middle")

    ux2, uy2 = draw_angle_wedge(c, cx, cy, 68.0, eq_alt_from_n, 180.0, color="crimson", fill_opacity=0.18, mode="dome")
    c.label(cx + ux2 * 96.0, cy + uy2 * 96.0, "|δ| = 26°19'", color="crimson", size=10.2, bold=True, anchor="middle")

    # Right angle between NCP and Celestial Equator
    c.right_angle((cx, cy), ncp_pt, eq_s, size=13.0, color="muted")

    # Shade never-rises region note
    c.label(cx - 24.0, cy + 122.0, "Below horizon (never visible)", color="muted", size=9.8, italic=True, anchor="middle")

    info_card(
        c, 536.0, 50.0, 356.0, "Never-Rising Condition",
        [
            ("Antares (α Scorpii) dec:", "δ = −26°19'"),
            ("Max southern altitude:", "h_{max} = 90° − φ + δ"),
            ("Threshold (h_{max} ≤ 0°):", "φ ≥ 90° + δ"),
            ("Exact calculation:", "φ ≥ 89°60' − 26°19' = 63°41' N"),
            ("Geometric meaning:", "Equator alt (90° − φ) ≤ |δ|"),
            ("Answer:", "(b)  63°41'"),
        ],
        row_h=52.0,
        eq_size=11.0,
    )
    return c


def fr2018_q6_desc() -> GGBCanvas:
    """Neutral meridian dome for 2018 Q6: Summer Solstice Sun at h = 72°50' above Northern horizon."""
    c = GGBCanvas(width=640, height=390, theme="ggb_match", title="USAAAO 2018 Q6 Setup — Summer Solstice Northern Culmination")
    cx, cy, r = 320.0, 320.0, 212.0
    draw_meridian_dome(c, cx, cy, r, "Local Meridian Setup — Summer Solstice Culmination", show_lower=False)

    h_deg = 72.8333
    sun_pt = dome_pt(cx, cy, r, h_deg)
    c.segment((cx, cy), sun_pt, color="amber", width=2.4)
    c.body(sun_pt[0], sun_pt[1], 11.0, kind="sun")
    multiline_label(c, sun_pt[0] - 18.0, sun_pt[1] - 16.0, ["Summer Solstice Sun", "(δ_{☉} = +23°27')"], line_h=12.5, color="amber", size=10.5, bold=True, anchor="end")

    ux, uy = draw_angle_wedge(c, cx, cy, 74.0, 0.0, h_deg, color="amber", fill_opacity=0.18, mode="dome")
    c.label(cx + ux * 106.0, cy + uy * 106.0, "h = 72°50'", color="amber", size=11.4, bold=True, anchor="middle")

    multiline_label(c, cx + 106.0, cy - 110.0, ["Find observer", "latitude φ = ?"], line_h=14.0, color="muted", size=11.2, italic=True, anchor="middle")
    return c


def fr2018_q6_sol() -> GGBCanvas:
    """Solved meridian dome for 2018 Q6: z = 17°10' N, δ_☉ = +23°27' => φ = +6°17' N."""
    c = GGBCanvas(width=920, height=460, theme="ggb_match", title="USAAAO 2018 Q6 Solution — Observer Latitude from Solstice Culmination")
    cx, cy, r = 264.0, 336.0, 198.0
    draw_meridian_dome(c, cx, cy, r, "Solved Meridian Geometry (φ = +6°17' N)", show_lower=False)

    h_deg = 72.8333
    phi = 6.2833
    eq_from_n = 90.0 + phi  # 96.28° from N (6.28° south of Z!)

    # NCP (low above N)
    ncp_pt = dome_pt(cx, cy, r, phi)
    c.segment((cx, cy), ncp_pt, color="blue", width=2.2)
    c.point(*ncp_pt, label="NCP", color="blue", r=4.2, offset=(-16, -12), avoid_collisions=False, label_size=10.5, label_color="blue")

    # Celestial Equator (6°17' south of Zenith!)
    eq_pt = dome_pt(cx, cy, r, eq_from_n)
    c.segment((cx, cy), eq_pt, color="teal", width=2.3)
    c.point(*eq_pt, color="teal", r=4.2, avoid_collisions=False)
    multiline_label(c, eq_pt[0] + 12.0, eq_pt[1] - 6.0, ["Celestial Equator", "(6°17' S of Z)"], line_h=12.2, color="teal", size=9.8, bold=True, anchor="start")

    # Sun at h = 72°50' above N (z = 17°10' north of Z)
    sun_pt = dome_pt(cx, cy, r, h_deg)
    c.segment((cx, cy), sun_pt, color="amber", width=2.5)
    c.body(sun_pt[0], sun_pt[1], 10.5, kind="sun")
    multiline_label(c, sun_pt[0] - 14.0, sun_pt[1] - 14.0, ["Solstice Sun", "h = 72°50' N"], line_h=12.2, color="amber", size=9.8, bold=True, anchor="end")

    # Angle wedges: h (N to Sun), z (Sun to Z), phi (Z to Equator), and outer arc delta_sun (Sun to Equator)
    ux_h, uy_h = draw_angle_wedge(c, cx, cy, 52.0, 0.0, h_deg, color="amber", fill_opacity=0.14, mode="dome")
    c.label(cx + ux_h * 78.0, cy + uy_h * 78.0, "h = 72°50'", color="amber", size=9.8, bold=True, anchor="middle")

    ux_z, uy_z = draw_angle_wedge(c, cx, cy, 108.0, h_deg, 90.0, color="crimson", fill_opacity=0.22, mode="dome")
    c.label(cx + ux_z * 136.0, cy + uy_z * 132.0, "z = 17°10'", color="crimson", size=9.8, bold=True, anchor="end")

    ux_p, uy_p = draw_angle_wedge(c, cx, cy, 126.0, 90.0, eq_from_n, color="blue", fill_opacity=0.25, mode="dome")
    c.label(cx + ux_p * 150.0 + 18.0, cy + uy_p * 150.0 + 12.0, "φ = 6°17'", color="blue", size=9.8, bold=True, anchor="start")

    # Outer dashed brace arc for delta_sun = z + phi = 23°27'
    ts = np.linspace(math.radians(h_deg), math.radians(eq_from_n), 40)
    arc_d = [(cx - 166.0 * math.cos(t), cy - 166.0 * math.sin(t)) for t in ts]
    c.polyline(arc_d, stroke="teal", width=1.8, dash="4,3")
    c.label(cx + 8.0, cy - 150.0, "δ_{☉} = 23°27'", color="teal", size=9.6, bold=True, anchor="start")

    info_card(
        c, 534.0, 48.0, 358.0, "Solstice Culmination Latitude",
        [
            ("Summer solstice dec:", "δ_{☉} = +23°27'"),
            ("Culmination north of Z:", "h = 72°50'  (above N horizon)"),
            ("Zenith distance:", "z = 90° − h = 17°10'  (N of Z)"),
            ("Since δ_{☉} > φ (north of Z):", "φ = δ_{☉} − z"),
            ("Observer latitude:", "φ = 23°27' − 17°10' = +6°17' N"),
            ("Answer:", "(a)  0° – 15°"),
        ],
        row_h=52.0,
        eq_size=11.0,
    )
    return c


def fr2018_q7_sol() -> GGBCanvas:
    """Polar sidereal meridian dial for Pollux upper culmination at Greenwich (Feb 10)."""
    c = GGBCanvas(width=920, height=456, theme="ggb_match", title="USAAAO 2018 Q7 Solution — Upper Culmination Time of Pollux at Greenwich")
    cx, cy, r = 258.0, 238.0, 162.0
    c.label(cx, 28.0, "Celestial Equator Dial (View from NCP, RA Increases CCW)", color="black", size=11.8, bold=True, anchor="middle")

    c.circle(cx, cy, r, stroke="ink", fill="plane_fill", fill_opacity=0.14, width=2.2)
    c.point(cx, cy, label="NCP", color="black", r=4.0, offset=(0, 16), anchor="middle", avoid_collisions=False, label_size=10.2)

    # 24-hour RA ticks (0h at top, CCW Eastward -> angle_math = 90° + 15°*hr)
    for hr in range(0, 24, 3):
        ang = math.radians(90.0 + 15.0 * hr)
        p0 = (cx + (r - 6.0) * math.cos(ang), cy - (r - 6.0) * math.sin(ang))
        p1 = (cx + (r + 5.0) * math.cos(ang), cy - (r + 5.0) * math.sin(ang))
        c.segment(p0, p1, color="muted", width=1.4)
        lx = cx + (r + 22.0) * math.cos(ang)
        ly = cy - (r + 22.0) * math.sin(ang) + 4.0
        c.label(lx, ly, f"{hr}h", color="muted", size=10.2, bold=(hr % 6 == 0), anchor="middle")

    s0_h = 9.0 + 17.0 / 60.0 + 48.0 / 3600.0   # 9.2967 h
    pol_h = 7.0 + 42.0 / 60.0 + 16.0 / 3600.0  # 7.7044 h
    a_s0 = 90.0 + 15.0 * s0_h
    a_pol = 90.0 + 15.0 * pol_h

    # Rays for GMST(0h UT) and Pollux RA
    p_s0 = (cx + r * math.cos(math.radians(a_s0)), cy - r * math.sin(math.radians(a_s0)))
    p_pol = (cx + r * math.cos(math.radians(a_pol)), cy - r * math.sin(math.radians(a_pol)))
    c.segment((cx, cy), p_s0, color="teal", width=2.4)
    c.segment((cx, cy), p_pol, color="crimson", width=2.5)
    c.point(*p_s0, color="teal", r=5.0, avoid_collisions=False)
    c.point(*p_pol, color="crimson", r=5.4, avoid_collisions=False)

    multiline_label(c, p_s0[0] - 14.0, p_s0[1] + 22.0, ["Greenwich 0h UT", "s_{0} = 9h 17m 48s"], line_h=12.5, color="teal", size=9.6, bold=True, anchor="end")
    multiline_label(c, p_pol[0] - 14.0, p_pol[1] - 28.0, ["Pollux culmination", "α = 7h 42m 16s"], line_h=12.5, color="crimson", size=9.6, bold=True, anchor="end")

    # CCW sweep arc of 22h 24m 28s = 336.12° from s0 around to Pollux
    sweep_deg = (pol_h - s0_h + 24.0) * 15.0
    ts = np.linspace(math.radians(a_s0), math.radians(a_s0 + sweep_deg), 160)
    arc_r = 96.0
    arc_pts = [(cx + arc_r * math.cos(t), cy - arc_r * math.sin(t)) for t in ts]
    c.polyline(arc_pts, stroke="blue", width=2.4, arrow_end=True)
    multiline_label(c, cx + 26.0, cy - 18.0, ["Earth rotates CCW", "Δs = 22h 24m 28s", "(336.1°)"], line_h=12.5, color="blue", size=9.5, bold=True, anchor="start")

    info_card(
        c, 534.0, 48.0, 358.0, "Greenwich Sidereal → UT",
        [
            ("GMST at 0h UT (Feb 10):", "s_{0} = 9^{h} 17^{m} 48^{s}"),
            ("Pollux upper culmination:", "GMST = α = 7^{h} 42^{m} 16^{s}"),
            ("Elapsed sidereal time:", "Δs = (α + 24^{h}) − s_{0} = 22^{h} 24^{m} 28^{s}"),
            ("Solar / sidereal ratio:", "1 sidereal day = 0.9972696 solar day"),
            ("Universal Time (UT):", "UT = Δs × 0.99727 = 22^{h} 20^{m} 48^{s}"),
            ("Answer:", "(e)  10 pm – 12 am  (10:21 pm)"),
        ],
        row_h=52.0,
        eq_size=11.0,
    )
    return c


def fr2018_q10_desc() -> GGBCanvas:
    """Neutral circular-orbit setup for Venus at greatest elongation (no right angle or phase shown)."""
    c = GGBCanvas(width=640, height=390, theme="ggb_match", title="USAAAO 2018 Q10 Setup — Venus at Greatest Elongation")
    cx, cy = 310.0, 206.0
    r_e = 148.0
    r_v = r_e * 0.7233

    c.label(320.0, 28.0, "Coplanar Circular Orbits: Sun, Venus, and Earth", color="black", size=12.4, bold=True, anchor="middle")
    c.circle(cx, cy, r_e, stroke="blue", width=1.9, dash="6,4")
    c.circle(cx, cy, r_v, stroke="amber", width=2.0)

    c.body(cx, cy, 14.0, kind="sun", label="Sun", label_offset=(0, 24))
    ex, ey = cx + r_e, cy
    # Place Venus at exact greatest elongation angle cos(phi_v) = r_v / r_e
    cos_v = r_v / r_e
    sin_v = math.sqrt(1.0 - cos_v ** 2)
    vx, vy = cx + r_v * cos_v, cy - r_v * sin_v

    c.dashed((ex, ey), (vx, vy), color="teal", width=2.0, dash="6,4")
    c.point(ex, ey, label="Earth", color="blue", r=6.0, offset=(16, 4), avoid_collisions=False, label_size=11.5, label_color="blue")
    c.point(vx, vy, label="Venus", color="amber", r=5.6, offset=(0, -16), anchor="middle", avoid_collisions=False, label_size=11.5, label_color="amber")
    c.label(cx - r_v - 10.0, cy - 52.0, "Venus orbit (0.72 AU)", color="amber", size=9.8, anchor="end")
    c.label(cx - r_e - 8.0, cy + 72.0, "Earth orbit (1.00 AU)", color="blue", size=9.8, anchor="end")
    multiline_label(c, 502.0, 96.0, ["Line of sight tangent", "to Venus's orbit", "(max elongation)"], line_h=13.0, color="teal", size=10.0, italic=True, anchor="middle")
    return c


def fr2018_q10_sol() -> GGBCanvas:
    """Solved greatest elongation geometry for Venus: ∠SVE = 90°, phase angle α = 90°, Quarter phase."""
    c = GGBCanvas(width=920, height=456, theme="ggb_match", title="USAAAO 2018 Q10 Solution — Venus Quarter Phase at Greatest Elongation")
    cx, cy = 200.0, 240.0
    r_e = 166.0
    r_v = r_e * 0.7233

    c.label(268.0, 28.0, "Greatest Elongation Right Triangle & Illuminated Disk", color="black", size=12.0, bold=True, anchor="middle")
    c.circle(cx, cy, r_e, stroke="blue", width=1.8, dash="6,4")
    c.circle(cx, cy, r_v, stroke="amber", width=2.0)

    cos_v = r_v / r_e
    sin_v = math.sqrt(1.0 - cos_v ** 2)
    ex, ey = cx + r_e, cy
    vx, vy = cx + r_v * cos_v, cy - r_v * sin_v

    # Triangle S-V-E with right angle at V
    c.polygon([(cx, cy), (vx, vy), (ex, ey)], stroke="none", fill="teal", fill_opacity=0.10, layer="fills")
    c.segment((cx, cy), (ex, ey), color="muted", width=1.6, dash="4,4")
    c.segment((cx, cy), (vx, vy), color="amber", width=2.3)
    c.segment((vx, vy), (ex, ey), color="teal", width=2.5)
    c.right_angle((vx, vy), (cx, cy), (ex, ey), size=14.0, color="crimson")

    c.body(cx, cy, 13.5, kind="sun", label="Sun", label_offset=(-24, 18))
    c.point(ex, ey, label="Earth", color="blue", r=6.0, offset=(14, 16), avoid_collisions=False, label_size=11.0, label_color="blue")
    c.point(vx, vy, color="amber", r=5.6, avoid_collisions=False)
    multiline_label(c, vx - 6.0, vy - 26.0, ["Venus (α = 90°)", "Dichotomy"], line_h=12.2, color="crimson", size=10.2, bold=True, anchor="middle")

    # Elongation angle at Earth
    e_max = math.degrees(math.asin(0.7233))  # 46.3°
    ux, uy = draw_angle_wedge(c, ex, ey, 48.0, 180.0 - e_max, 180.0, color="blue", fill_opacity=0.18)
    c.label(ex + ux * 74.0, ey + uy * 68.0, "θ_{max} = 46.3°", color="blue", size=9.6, bold=True, anchor="end")

    # Inset box: View of Venus from Earth (Quarter phase)
    draw_box(c, 376.0, 56.0, 146.0, 136.0)
    c.label(449.0, 76.0, "View from Earth", color="black", size=10.4, bold=True, anchor="middle")
    draw_half_lit_disk(c, 449.0, 124.0, 28.0, lit_side="left", lit_color="gold")
    multiline_label(c, 449.0, 168.0, ["Quarter Phase", "(k = 50% lit)"], line_h=12.0, color="crimson", size=9.6, bold=True, anchor="middle")

    info_card(
        c, 542.0, 48.0, 350.0, "Venus Dichotomy Geometry",
        [
            ("Tangent condition:", "Earth–Venus line tangent to Venus orbit"),
            ("Phase angle at Venus:", "α = ∠Sun–Venus–Earth = 90°"),
            ("Illuminated fraction:", "k = (1 + cos α) / 2"),
            ("Evaluate at α = 90°:", "k = (1 + 0) / 2 = 1/2  (50% disk)"),
            ("Greatest elongation:", "sin θ_{max} = r_{V} / r_{E} = 0.723 → 46.3°"),
            ("Answer:", "(c)  Quarter"),
        ],
        row_h=52.0,
        eq_size=11.0,
    )
    return c


def fr2018_q14_sol() -> GGBCanvas:
    """Kraft Break (~1.3–1.6 M_☉) internal energy-transport inversion: side-by-side star cross-sections."""
    c = GGBCanvas(width=920, height=456, theme="ggb_match", title="USAAAO 2018 Q14 Solution — Internal Structure Transition at the Kraft Break")
    c.label(272.0, 28.0, "Stellar Interior Flip Across the Kraft Break (~1.3–1.6 M_{☉})", color="black", size=12.0, bold=True, anchor="middle")

    # Left star: M < 1.3 M_sun (Radiative core r < 0.71 R, Convective outer envelope)
    lx, ly, rl = 148.0, 214.0, 108.0
    c.circle(lx, ly, rl, stroke="crimson", fill="crimson", fill_opacity=0.14, width=2.2)
    c.circle(lx, ly, rl * 0.71, stroke="amber", fill="gold_fill", fill_opacity=0.58, width=2.0)
    c.circle(lx, ly, rl * 0.25, stroke="amber", fill="amber", fill_opacity=0.32, width=1.4, dash="4,3")
    # Radiative arrows outward in inner zone
    for deg in [35, 145, 215, 325]:
        a = math.radians(deg)
        c.vector(
            (lx + 22.0 * math.cos(a), ly - 22.0 * math.sin(a)),
            (lx + 68.0 * math.cos(a), ly - 68.0 * math.sin(a)),
            color="amber", width=1.8,
        )
    # Convective eddies in outer 29% shell
    for deg in [0, 90, 180, 270]:
        a = math.radians(deg)
        ex, ey = lx + 92.0 * math.cos(a), ly - 92.0 * math.sin(a)
        c.circle(ex, ey, 10.5, stroke="crimson", fill="none", width=1.5, dash="4,2")
    multiline_label(c, lx, 68.0, ["M ≲ 1.3 M_{☉} (pp-chain)", "Slow rotators (magnetic braking)"], line_h=13.0, color="crimson", size=10.0, bold=True, anchor="middle")
    c.label(lx, ly + 4.0, "Radiative Core", color="amber", size=9.6, bold=True, anchor="middle")
    multiline_label(c, lx, ly + rl + 24.0, ["Outer Convective Envelope", "(r > 0.71 R: strong dynamo)"], line_h=12.5, color="crimson", size=9.5, bold=True, anchor="middle")

    # Right star: M > 1.6 M_sun (Convective core r < 0.25 R, Radiative outer envelope)
    rx, ry, rr = 398.0, 214.0, 108.0
    c.circle(rx, ry, rr, stroke="blue", fill="sky", fill_opacity=0.14, width=2.2)
    c.circle(rx, ry, rr * 0.30, stroke="crimson", fill="crimson", fill_opacity=0.28, width=2.0)
    # Convective loops inside core
    for dx, dy in [(-11, 0), (11, 0)]:
        c.circle(rx + dx, ry + dy, 9.5, stroke="crimson", fill="none", width=1.5, dash="4,2")
    # Radiative arrows outward through outer envelope
    for deg in [35, 145, 215, 325]:
        a = math.radians(deg)
        c.vector(
            (rx + 42.0 * math.cos(a), ry - 42.0 * math.sin(a)),
            (rx + 98.0 * math.cos(a), ry - 98.0 * math.sin(a)),
            color="blue", width=1.8,
        )
    multiline_label(c, rx, 68.0, ["M ≳ 1.6 M_{☉} (CNO cycle)", "Fast rotators (no convective brake)"], line_h=13.0, color="blue", size=10.0, bold=True, anchor="middle")
    c.label(rx, ry - 42.0, "Convective Core", color="crimson", size=9.4, bold=True, anchor="middle")
    multiline_label(c, rx, ry + rr + 24.0, ["Outer Radiative Envelope", "(steep T^{16} CNO core → convection)"], line_h=12.5, color="blue", size=9.5, bold=True, anchor="middle")

    # Divider with Kraft Break marker
    c.dashed((273.0, 86.0), (273.0, 386.0), color="muted", width=1.6, dash="5,4")
    c.label(273.0, 408.0, "Kraft Break (~1.3–1.6 M_{☉}, ~F5)", color="black", size=10.2, bold=True, anchor="middle")

    info_card(
        c, 540.0, 48.0, 352.0, "Kraft Break Structure Flip",
        [
            ("Below break (M ≲ 1.3 M_{☉}):", "Radiative core + convective envelope"),
            ("Spin evolution (low mass):", "Magnetic wind braking → slow spin"),
            ("Above break (M ≳ 1.6 M_{☉}):", "Convective core + radiative envelope"),
            ("Why core turns convective:", "Steep CNO cycle (ε_{CNO} ∝ T^{16})"),
            ("Spin evolution (high mass):", "No deep dynamo → rapid rotation"),
            ("Answer:", "(b)  Energy transport mechanism flips"),
        ],
        row_h=52.0,
        eq_size=10.8,
    )
    return c


def fr2018_q17_sol() -> GGBCanvas:
    """Quantitative H–R diagram (log T_eff reversed vs log L/L_☉) highlighting Lower-Right cool/dim Red Dwarfs."""
    c = GGBCanvas(width=920, height=462, theme="ggb_match", title="USAAAO 2018 Q17 Solution — Hertzsprung–Russell Diagram Axes & Red Dwarfs")
    p = Plot2D(
        c,
        rect=(78.0, 58.0, 446.0, 336.0),
        xlim=(4.55, 3.38), ylim=(-4.4, 6.2),
        xlabel="log_{10}(T_{eff} / K)   [Hot ←  Temperature  → Cool]",
        ylabel="log_{10}(L / L_{☉})",
        title="Hertzsprung–Russell Diagram (Temperature Increases to Left)",
        xticks=[4.5, 4.2, 3.9, 3.6, 3.4],
        yticks=[-4, -2, 0, 2, 4, 6],
    )

    # Highlight Lower-Right quadrant (cool & dim)
    qx0, qy1 = p.pt(3.72, -0.3)
    qx1, qy0 = p.pt(3.40, -4.2)
    c.polygon([(qx0, qy0), (qx1, qy0), (qx1, qy1), (qx0, qy1)], stroke="crimson", fill="crimson", fill_opacity=0.14, width=1.8, dash="5,3", layer="fills")

    # Main Sequence realistic track (log T, log L)
    ms_logT = np.array([4.48, 4.30, 4.10, 3.98, 3.86, 3.76, 3.68, 3.58, 3.48])
    ms_logL = np.array([5.1, 3.5, 2.0, 1.3, 0.65, 0.0, -0.55, -1.6, -3.1])
    p.curve(ms_logT, ms_logL, color="blue", width=3.0)

    # Giant branch + Supergiants + White Dwarfs
    gb_logT = np.array([3.73, 3.68, 3.62, 3.56, 3.50])
    gb_logL = np.array([0.8, 1.5, 2.2, 2.8, 3.3])
    p.curve(gb_logT, gb_logL, color="amber", width=2.4)

    sg_logT = np.array([4.35, 4.05, 3.80, 3.55])
    sg_logL = np.array([5.5, 5.2, 4.9, 4.7])
    p.curve(sg_logT, sg_logL, color="purple", width=2.2, dash="6,3")

    wd_logT = np.array([4.40, 4.20, 4.02, 3.85])
    wd_logL = np.array([-1.6, -2.3, -3.0, -3.7])
    p.curve(wd_logT, wd_logL, color="teal", width=2.3, dash="5,3")

    # Mark Sun
    p.marker(3.761, 0.0, label="Sun (5,772 K)", color="amber", r=5.0, offset=(-16, 18), label_size=9.4)
    # Mark Red Dwarf exemplar in lower-right
    p.marker(3.50, -2.8, color="crimson", r=5.4)

    # Region labels cleanly placed in each quadrant
    c.label(*p.pt(4.15, 5.75), "Supergiants (hot–cool, bright)", color="purple", size=9.2, bold=True, anchor="middle")
    c.label(*p.pt(3.59, 3.70), "Red Giants", color="amber", size=9.6, bold=True, anchor="middle")
    c.label(*p.pt(4.18, 2.85), "Main Sequence", color="blue", size=10.0, bold=True, anchor="middle")
    c.label(*p.pt(4.22, -3.45), "White Dwarfs (hot, dim)", color="teal", size=9.2, bold=True, anchor="middle")
    multiline_label(c, *p.pt(3.56, -1.05), ["Lower Right:", "Cool & Dim", "(M Red Dwarfs)"], line_h=12.5, color="crimson", size=9.8, bold=True, anchor="middle")

    info_card(
        c, 548.0, 56.0, 344.0, "H–R Diagram Orientation",
        [
            ("Horizontal axis (reversed):", "Hot O/B left → Cool K/M right"),
            ("Vertical axis (luminosity):", "Bright top ↑  /  Dim bottom ↓"),
            ("Upper Left:", "Hot & Luminous (O/B MS stars)"),
            ("Upper Right:", "Cool & Luminous (Red Giants/SGs)"),
            ("Lower Right:", "Cool & Dim (M-type Red Dwarfs)"),
            ("Answer:", "(b)  Lower right"),
        ],
        row_h=52.0,
        eq_size=10.8,
    )
    return c


def fr2018_q21_sol() -> GGBCanvas:
    """Combined visual magnitude of α Piscium (4.3 + 5.2 -> 3.91): flux sum bars + Pogson curve."""
    c = GGBCanvas(width=920, height=468, theme="ggb_match", title="USAAAO 2018 Q21 Solution — Combined Magnitude of Binary α Piscium")

    # Top panel: Linear flux addition schematic
    draw_box(c, 56.0, 22.0, 466.0, 128.0)
    c.label(289.0, 42.0, "Linear Flux Addition Before Converting Back to Magnitudes", color="black", size=10.8, bold=True, anchor="middle")
    x0 = 152.0
    scale = 205.0  # pixels per F1
    bars = [
        ("Component A (m_{1} = 4.3)", 1.000, "blue", 58.0),
        ("Component B (m_{2} = 5.2)", 10 ** (-0.4 * 0.9), "teal", 86.0),
        ("Combined (m_{tot} = 3.91)", 1.0 + 10 ** (-0.4 * 0.9), "crimson", 114.0),
    ]
    for lbl, val, col, yy in bars:
        c.label(x0 - 8.0, yy + 13.0, lbl, color="black", size=9.2, anchor="end")
        draw_box(c, x0, yy, val * scale, 18.0, stroke=col, fill=col, fill_opacity=0.25, width=1.6, layer="main")
        c.label(x0 + val * scale + 6.0, yy + 13.0, f"{val:.3f} F_{{1}}", color=col, size=9.2, bold=True, anchor="start")

    # Bottom plot: Exact brightening curve m_tot - m_1 = -2.5 log10(1 + 10^(-0.4 Δm))
    p = Plot2D(
        c,
        rect=(78.0, 192.0, 444.0, 214.0),
        xlim=(0.0, 4.0), ylim=(-0.88, 0.08),
        xlabel="Component Magnitude Difference  Δm = m_{2} − m_{1}",
        ylabel="Brightening  m_{tot} − m_{1} (mag)",
        title="Binary Brightening Curve: −2.5 log_{10}(1 + 10^{−0.4 Δm})",
        xticks=[0.0, 0.9, 2.0, 3.0, 4.0],
        yticks=[-0.75, -0.50, -0.25, 0.00],
    )
    dm = np.linspace(0.0, 4.0, 300)
    bright = -2.5 * np.log10(1.0 + 10.0 ** (-0.4 * dm))
    p.hline(0.0, color="muted", dash="none", width=1.2)
    p.curve(dm, bright, color="crimson", width=2.6)

    y_eq = -2.5 * math.log10(2.0)  # -0.7526
    y_ap = -2.5 * math.log10(1.0 + 10.0 ** (-0.4 * 0.9))  # -0.3932
    p.marker(0.0, y_eq, color="blue", r=4.6)
    c.label(*p.pt(0.14, y_eq - 0.04), "Equal pair: −0.753 mag", color="blue", size=9.2, bold=True, anchor="start")
    p.vline(0.9, color="crimson", dash="3,3", width=1.4)
    p.hline(y_ap, color="crimson", dash="3,3", width=1.3)
    p.marker(0.9, y_ap, color="crimson", r=5.2)
    multiline_label(c, *p.pt(1.12, y_ap - 0.14), ["α Piscium (Δm = 0.9)", "Δm_{tot} = −0.393 → m_{tot} = 3.91"], line_h=12.5, color="crimson", size=9.5, bold=True, anchor="start")

    info_card(
        c, 548.0, 46.0, 344.0, "α Piscium Combined Mag",
        [
            ("Component magnitudes:", "m_{1} = 4.3,   m_{2} = 5.2   (Δm = 0.9)"),
            ("Flux ratio F_{2} / F_{1}:", "10^{−0.4(0.9)} = 0.4365"),
            ("Total flux F_{tot} / F_{1}:", "1 + 0.4365 = 1.4365"),
            ("Pogson brightening:", "−2.5 log_{10}(1.4365) = −0.393 mag"),
            ("Combined magnitude:", "m_{tot} = 4.3 − 0.393 = 3.91"),
            ("Answer:", "(d)  3 – 4"),
        ],
        row_h=52.0,
        eq_size=11.0,
    )
    return c


def fr2018_q24_sol() -> GGBCanvas:
    """True-scale exoplanet transit disk (R_p/R_* = 0.1414) + exact 2% transit light curve."""
    c = GGBCanvas(width=920, height=468, theme="ggb_match", title="USAAAO 2018 Q24 Solution — Exoplanet Radius from 2% Transit Depth")

    # Top panel: True-scale disk overlay (R_* = 56 px -> R_p = 56 * sqrt(0.02) = 7.92 px)
    draw_box(c, 56.0, 22.0, 466.0, 148.0)
    c.label(289.0, 42.0, "True-Scale Transit Geometry (R_{p} / R_{*} = √0.02 = 0.1414)", color="black", size=10.8, bold=True, anchor="middle")
    sx, sy = 250.0, 106.0
    r_star = 50.0
    r_pl = r_star * math.sqrt(0.02)
    c.circle(sx, sy, r_star, stroke="amber", fill="gold_fill", fill_opacity=0.68, width=2.2)
    c.dashed((sx - 125.0, sy), (sx + 145.0, sy), color="blue", width=1.6, dash="5,4")
    c.circle(sx + 12.0, sy, r_pl, stroke="black", fill="ink", fill_opacity=0.88, width=1.4)
    c.vector((sx, sy), (sx - r_star * 0.72, sy - r_star * 0.69), color="amber", width=1.8)
    c.label(sx - 60.0, sy - 22.0, "R_{*} = 0.72 R_{☉}", color="amber", size=9.6, bold=True, anchor="end")
    c.vector((sx + 74.0, sy - 24.0), (sx + 20.0, sy - 5.0), color="crimson", width=1.6)
    multiline_label(c, sx + 80.0, sy - 30.0, ["Transiting planet", "R_{p} = 0.102 R_{☉}", "(blocks 2% of disk area)"], line_h=12.0, color="crimson", size=9.2, bold=True, anchor="start")

    # Bottom plot: Exact flat-bottom transit light curve
    p = Plot2D(
        c,
        rect=(78.0, 206.0, 444.0, 202.0),
        xlim=(-0.3, 17.5), ylim=(0.970, 1.008),
        xlabel="Time  t (days)",
        ylabel="Normalized Flux  F / F_{0}",
        title="Periodic Transit Light Curve (Period P = 13.8 d, Depth ΔF = 2%)",
        xticks=[0, 2, 6, 10, 14, 15.8],
        yticks=[0.975, 0.980, 0.990, 1.000],
    )
    # Build crisp ingress/egress boxcar transits centered at t = 2.0 d and t = 15.8 d
    def transit_flux(t_arr: np.ndarray) -> np.ndarray:
        f = np.ones_like(t_arr)
        for tc in (2.0, 15.8):
            dt = np.abs(t_arr - tc)
            # Flat bottom half-width 0.35 d, ingress/egress 0.15 d
            dip = np.clip((0.50 - dt) / 0.15, 0.0, 1.0)
            f -= 0.02 * dip
        return f

    ts = np.linspace(-0.2, 17.4, 700)
    fs = transit_flux(ts)
    p.hline(1.0, color="muted", dash="4,4", width=1.1)
    p.hline(0.98, color="crimson", dash="4,4", width=1.3)
    p.curve(ts, fs, color="blue", width=2.4)

    # Period double arrow between transit centers
    c.vector(p.pt(2.0, 0.994), p.pt(15.8, 0.994), color="teal", width=1.8, double_arrow=True)
    c.label(*p.pt(8.9, 0.9965), "Period  P = 13.8 days", color="teal", size=9.8, bold=True, anchor="middle")
    # Depth arrow
    c.vector(p.pt(4.6, 1.000), p.pt(4.6, 0.980), color="crimson", width=1.8, double_arrow=True)
    c.label(*p.pt(5.0, 0.989), "ΔF = 0.02  (2%)", color="crimson", size=9.6, bold=True, anchor="start")

    info_card(
        c, 548.0, 46.0, 344.0, "Transit Photometry Depth",
        [
            ("Host star radius:", "R_{*} = 0.72 R_{☉}"),
            ("Normalized dip flux:", "F / F_{0} = 0.98  →  ΔF = 0.02"),
            ("Area-blocking law:", "ΔF / F_{0} = (R_{p} / R_{*})^{2}"),
            ("Radius ratio:", "R_{p} / R_{*} = √0.02 = 0.1414"),
            ("Exoplanet radius:", "R_{p} = 0.72 × 0.1414 = 0.102 R_{☉}"),
            ("Answer:", "(b)  0.102 solar radii"),
        ],
        row_h=52.0,
        eq_size=11.0,
    )
    return c


def fr2018_q28_sol() -> GGBCanvas:
    """Exact Airy diffraction profile I(θ) = [2J_1(x)/x]^2 for D = 20 cm, λ = 5500 Å (θ_R = 0.69")."""
    c = GGBCanvas(width=920, height=462, theme="ggb_match", title="USAAAO 2018 Q28 Solution — Airy Diffraction Limit of a 20 cm Telescope")
    p = Plot2D(
        c,
        rect=(78.0, 58.0, 444.0, 336.0),
        xlim=(-1.4, 2.2), ylim=(-0.06, 1.18),
        xlabel="Angular Offset  θ (arcsec)",
        ylabel="Relative Intensity  I(θ) / I_{0}",
        title="Rayleigh Criterion for D = 20 cm at λ = 5,500 Å",
        xticks=[-1.0, 0.0, 0.69, 1.4, 2.0],
        yticks=[0.0, 0.25, 0.5, 0.75, 1.0],
    )
    D = 0.20
    lam = 5.5e-7
    rad2arcsec = 206264.8062
    theta_R = 1.21967 * (lam / D) * rad2arcsec  # 0.6919"

    def airy(th_arcsec: np.ndarray) -> np.ndarray:
        x = math.pi * D * (th_arcsec / rad2arcsec) / lam
        out = np.ones_like(x)
        nz = np.abs(x) > 1e-8
        out[nz] = (2.0 * bessel_j1(x[nz]) / x[nz]) ** 2
        return out

    th = np.linspace(-1.4, 2.2, 600)
    i1 = airy(th)
    i2 = airy(th - theta_R)
    i_sum = i1 + i2

    p.curve(th, i_sum, color="muted", width=1.6, dash="3,3")
    p.curve(th, i1, color="blue", width=2.6)
    p.curve(th, i2, color="crimson", width=2.2, dash="6,4")

    p.vline(0.0, color="blue", dash="3,3", width=1.2)
    p.vline(theta_R, color="crimson", dash="3,3", width=1.4)
    p.marker(0.0, 1.0, color="blue", r=4.8)
    p.marker(theta_R, 0.0, color="crimson", r=4.8)
    p.marker(theta_R, 1.0, color="crimson", r=4.8)

    c.vector(p.pt(0.0, 1.09), p.pt(theta_R, 1.09), color="teal", width=2.0, double_arrow=True)
    c.label(*p.pt(0.5 * theta_R, 1.135), "θ_{R} = 0.69\"", color="teal", size=10.2, bold=True, anchor="middle")

    c.label(*p.pt(-0.62, 0.88), "Star 1 Airy", color="blue", size=9.6, bold=True, anchor="middle")
    c.label(*p.pt(1.36, 0.88), "Star 2 (shifted θ_{R})", color="crimson", size=9.4, bold=True, anchor="middle")
    c.label(*p.pt(1.50, 0.24), "1st zero of Star 1", color="crimson", size=9.2, anchor="middle")
    c.vector(p.pt(1.22, 0.19), p.pt(theta_R + 0.05, 0.03), color="crimson", width=1.4)

    info_card(
        c, 548.0, 56.0, 344.0, "Rayleigh Diffraction Limit",
        [
            ("Aperture & wavelength:", "D = 0.20 m,   λ = 5.5 × 10^{−7} m"),
            ("Rayleigh formula:", "θ_{R} = 1.22 λ / D"),
            ("Angle in radians:", "θ_{R} = 1.22(5.5×10^{−7}) / 0.20 = 3.355×10^{−6} rad"),
            ("Convert to arcseconds:", "θ_{R} = 3.355×10^{−6} × 206,265\""),
            ("Angular resolution:", "θ_{R} = 0.692\" ≈ 0.69 arcsec"),
            ("Answer:", "(b)  0.69 arcsec"),
        ],
        row_h=52.0,
        eq_size=10.8,
    )
    return c


# ===========================================================================
# USAAAO 2019 FIRST ROUND — 23 SVGs (6 _desc + 17 _sol across 17 entries)
# ===========================================================================


def fr2019_q3_4_sol() -> GGBCanvas:
    """Flat-FLRW distance curves d_L(z), χ(z), d_A(z) marking z = 1.5 (11.0, 4.4, 1.76 Gpc) & 5" scale."""
    c = GGBCanvas(width=920, height=462, theme="ggb_match", title="USAAAO 2019 Q3–4 Solution — Flat-FLRW Cosmological Distances at z = 1.5")
    p = Plot2D(
        c,
        rect=(78.0, 58.0, 444.0, 336.0),
        xlim=(0.0, 2.8), ylim=(0.0, 25.0),
        xlabel="Cosmological Redshift  z",
        ylabel="Distance  (Gpc)",
        title="Flat-FLRW Distance Measures: d_{L} = (1+z)χ,  d_{A} = χ/(1+z)",
        xticks=[0.0, 0.5, 1.0, 1.5, 2.0, 2.5],
        yticks=[0, 5, 10, 15, 20, 25],
    )
    # Compute flat-ΛCDM comoving distance scaled cleanly so χ(1.5) = 4.40 Gpc
    z_grid = np.linspace(0.0, 2.8, 360)
    Ez = np.sqrt(0.30 * (1.0 + z_grid) ** 3 + 0.70)
    inv_E = 1.0 / Ez
    cum = np.zeros_like(z_grid)
    cum[1:] = np.cumsum(0.5 * (inv_E[:-1] + inv_E[1:]) * np.diff(z_grid))
    chi_15_raw = float(np.interp(1.5, z_grid, cum))
    chi = cum * (4.40 / chi_15_raw)
    d_L = (1.0 + z_grid) * chi
    d_A = chi / (1.0 + z_grid)

    p.curve(z_grid, d_L, color="crimson", width=2.6)
    p.curve(z_grid, chi, color="blue", width=2.3, dash="6,4")
    p.curve(z_grid, d_A, color="teal", width=2.5)

    p.vline(1.5, color="muted", dash="4,3", width=1.4)
    p.marker(1.5, 11.0, color="crimson", r=5.0)
    p.marker(1.5, 4.4, color="blue", r=4.8)
    p.marker(1.5, 1.76, color="teal", r=4.8)

    c.label(*p.pt(1.56, 11.8), "d_{L}(1.5) = 11.0 Gpc", color="crimson", size=9.4, bold=True, anchor="start")
    c.label(*p.pt(1.56, 5.2), "χ(1.5) = 4.4 Gpc", color="blue", size=9.4, bold=True, anchor="start")
    c.label(*p.pt(1.56, 0.55), "d_{A}(1.5) = 1.76 Gpc", color="teal", size=9.4, bold=True, anchor="start")

    c.label(*p.pt(2.38, 22.8), "d_{L}(z)", color="crimson", size=10.2, bold=True, anchor="end")
    c.label(*p.pt(2.55, 7.6), "χ(z)", color="blue", size=10.0, bold=True, anchor="end")
    c.label(*p.pt(2.55, 2.5), "d_{A}(z)", color="teal", size=10.0, bold=True, anchor="end")

    # Small angular separation inset in upper left of plot
    draw_box(c, 92.0, 74.0, 178.0, 82.0)
    c.label(181.0, 92.0, "Q4 Companion Scale (z = 1.5)", color="black", size=9.2, bold=True, anchor="middle")
    c.segment((114.0, 122.0), (218.0, 106.0), color="teal", width=1.6)
    c.segment((114.0, 122.0), (218.0, 138.0), color="teal", width=1.6)
    c.segment((218.0, 106.0), (218.0, 138.0), color="crimson", width=2.2)
    c.label(164.0, 125.0, "θ = 5\"", color="teal", size=8.8, bold=True, anchor="middle")
    c.label(224.0, 125.0, "s = 43 kpc", color="crimson", size=8.8, bold=True, anchor="start")
    c.label(181.0, 149.0, "s = d_{A} θ = 1.76 Gpc × 5\"", color="muted", size=8.5, anchor="middle")

    info_card(
        c, 548.0, 48.0, 344.0, "Flat FLRW Distances (z = 1.5)",
        [
            ("Given at z = 1.5:", "χ = 4.4 Gpc,  F = 10^{−15} W/m^{2}"),
            ("Q3 Luminosity distance:", "d_{L} = (1+z)χ = 2.5 × 4.4 = 11.0 Gpc"),
            ("Q3 Quasar luminosity:", "L = 4π d_{L}^{2} F = 3.78 × 10^{12} L_{☉}"),
            ("Q4 Angular-diam. dist.:", "d_{A} = χ / (1+z) = 4.4 / 2.5 = 1.76 Gpc"),
            ("Q4 Linear separation:", "s = d_{A} (5\" / 206,265) = 42.7 ≈ 43 kpc"),
            ("Answers:", "Q3: (b) 3.8×10^{12} L_{☉}   |   Q4: (d) 43 kpc"),
        ],
        row_h=52.0,
        eq_size=10.6,
    )
    return c


def fr2019_q5_desc() -> GGBCanvas:
    """Neutral Burj Khalifa noon shadow setup (h = 830 m, φ = 25.2° N) without spoiling lengths/angles."""
    c = GGBCanvas(width=640, height=390, theme="ggb_match", title="USAAAO 2019 Q5 Setup — Burj Khalifa Annual Noon Shadows")
    c.label(320.0, 28.0, "Burj Khalifa (h = 830 m, φ = 25.2° N) — Local Noon Shadows", color="black", size=12.0, bold=True, anchor="middle")

    gy = 326.0
    bx = 166.0
    bh = 200.0
    # Ground plane
    c.segment((54.0, gy), (586.0, gy), color="ink", width=2.4)
    c.label(78.0, gy + 22.0, "South", color="muted", size=10.5, bold=True, anchor="middle")
    c.label(556.0, gy + 22.0, "North", color="muted", size=10.5, bold=True, anchor="middle")

    # Tapered Burj Khalifa silhouette
    tower = [(bx - 16.0, gy), (bx - 10.0, gy - 85.0), (bx - 5.0, gy - 155.0), (bx, gy - bh), (bx + 5.0, gy - 155.0), (bx + 10.0, gy - 85.0), (bx + 16.0, gy)]
    c.polygon(tower, stroke="ink", fill="plane_fill", fill_opacity=0.85, width=1.8, layer="main")
    c.label(bx - 24.0, gy - 104.0, "h = 830 m", color="black", size=11.0, bold=True, anchor="end")

    # Two unmeasured solstice noon rays (coming from South, casting shadow Northward)
    # Summer (high Sun, short shadow) & Winter (lower Sun, long shadow)
    s_tip = (bx + 30.0, gy)
    w_tip = (bx + 290.0, gy)
    c.dashed((bx - 24.0, gy - bh - 56.0), s_tip, color="amber", width=2.0, dash="6,4")
    c.dashed((bx - 96.0, gy - bh - 66.0), w_tip, color="blue", width=2.0, dash="6,4")
    c.body(bx - 26.0, gy - bh - 62.0, 9.5, kind="sun")
    c.label(bx + 42.0, gy - bh - 56.0, "Summer Solstice Noon Sun", color="amber", size=10.0, bold=True, anchor="start")
    c.body(bx - 102.0, gy - bh - 70.0, 9.5, kind="sun")
    c.label(bx - 84.0, gy - bh - 78.0, "Winter Solstice", color="blue", size=10.0, bold=True, anchor="start")

    # Shadows highlighted on ground
    c.segment((bx, gy), w_tip, color="blue", width=4.0, opacity=0.45)
    c.segment((bx, gy), s_tip, color="crimson", width=4.5)
    c.label(bx + 28.0, gy + 22.0, "L_{min} = ?", color="crimson", size=10.5, bold=True, anchor="middle")
    c.label(bx + 210.0, gy + 22.0, "L_{max} = ?", color="blue", size=10.5, bold=True, anchor="middle")
    return c


def fr2019_q5_sol() -> GGBCanvas:
    """Solved true-angle Burj Khalifa noon shadows: z_min = 1.76° -> 25.5 m, z_max = 48.64° -> 943 m."""
    c = GGBCanvas(width=920, height=456, theme="ggb_match", title="USAAAO 2019 Q5 Solution — Solstice Noon Shadows of the Burj Khalifa")
    c.label(268.0, 28.0, "True-Scale Solstice Noon Shadow Geometry (φ = 25.2° N)", color="black", size=12.0, bold=True, anchor="middle")

    gy = 352.0
    bx = 136.0
    scale = 236.0 / 830.0  # 236 px = 830 m (true 1:1 aspect ratio!)
    bh = 830.0 * scale
    l_min = 830.0 * math.tan(math.radians(25.2 - 23.44)) * scale  # 25.5 m -> 7.25 px
    l_max = 830.0 * math.tan(math.radians(25.2 + 23.44)) * scale  # 943.3 m -> 268.2 px

    c.segment((44.0, gy), (506.0, gy), color="ink", width=2.4)
    c.dashed((bx, gy - bh - 46.0), (bx, gy), color="muted", width=1.4, dash="4,4")
    c.label(bx, gy - bh - 54.0, "Zenith (Z)", color="muted", size=9.6, bold=True, anchor="middle")

    # Tower
    tower = [(bx - 10.0, gy), (bx - 5.0, gy - bh * 0.55), (bx, gy - bh), (bx + 5.0, gy - bh * 0.55), (bx + 10.0, gy)]
    c.polygon(tower, stroke="ink", fill="plane_fill", fill_opacity=0.85, width=1.8, layer="main")
    c.right_angle((bx, gy), (bx, gy - bh), (bx + 60.0, gy), size=12.0, color="ink")
    c.label(bx - 16.0, gy - 114.0, "h = 830 m", color="black", size=10.6, bold=True, anchor="end")

    # True-angle Winter Solstice ray (z_max = 48.64°)
    top = (bx, gy - bh)
    w_tip = (bx + l_max, gy)
    w_src = (bx - 64.0 * math.sin(math.radians(48.64)), gy - bh - 64.0 * math.cos(math.radians(48.64)))
    c.polygon([top, (bx, gy), w_tip], stroke="none", fill="blue", fill_opacity=0.10, layer="fills")
    c.segment(w_src, w_tip, color="blue", width=2.3)
    c.body(w_src[0], w_src[1], 9.0, kind="sun")
    c.label(w_src[0] - 8.0, w_src[1] - 14.0, "Winter Sun", color="blue", size=9.6, bold=True, anchor="middle")

    # True-angle Summer Solstice ray (z_min = 1.76°)
    s_tip = (bx + l_min, gy)
    s_src = (bx - 36.0 * math.sin(math.radians(1.76)), gy - bh - 36.0 * math.cos(math.radians(1.76)))
    c.segment(s_src, s_tip, color="crimson", width=2.4)
    c.body(s_src[0], s_src[1], 8.5, kind="sun")
    c.label(s_src[0] + 30.0, s_src[1] + 2.0, "Summer Sun (z_{min} = 1.76°)", color="crimson", size=9.5, bold=True, anchor="start")

    # Angle wedge at top for z_max = 48.64°
    ux, uy = draw_angle_wedge(c, bx, gy - bh, 52.0, -90.0, -90.0 + 48.64, color="blue", fill_opacity=0.18)
    c.label(bx + ux * 84.0 + 10.0, gy - bh + uy * 82.0, "z_{max} = 48.64°", color="blue", size=9.8, bold=True, anchor="start")

    # Ground shadow annotations
    c.segment((bx, gy), w_tip, color="blue", width=3.8, opacity=0.45)
    c.segment((bx, gy), s_tip, color="crimson", width=5.0)
    c.vector((bx + 2.0, gy + 24.0), (w_tip[0], gy + 24.0), color="blue", width=1.8, double_arrow=True)
    c.label(bx + 0.5 * l_max, gy + 42.0, "L_{max} = 830 tan(48.64°) = 943 m ≈ 950 m", color="blue", size=9.8, bold=True, anchor="middle")

    # Callout for narrow L_min = 25.5 m
    c.vector((bx + 76.0, gy - 26.0), (bx + l_min + 2.0, gy - 4.0), color="crimson", width=1.5)
    c.label(bx + 80.0, gy - 24.0, "L_{min} = 25.5 m ≈ 25 m", color="crimson", size=9.8, bold=True, anchor="start")

    info_card(
        c, 536.0, 48.0, 356.0, "Burj Khalifa Noon Shadows",
        [
            ("Tower & latitude:", "h = 830 m,   φ = 25.2° N  (> ε = 23.44°)"),
            ("Noon zenith distance:", "z = φ − δ_{☉},   L = h tan z"),
            ("Summer solstice (+23.44°):", "z_{min} = 1.76°  →  L_{min} = 25.5 m"),
            ("Winter solstice (−23.44°):", "z_{max} = 48.64°  →  L_{max} = 943 m"),
            ("Closest pair:", "25 m,  950 m"),
            ("Answer:", "(b)  25 m, 950 m"),
        ],
        row_h=52.0,
        eq_size=11.0,
    )
    return c


def fr2019_q6_desc() -> GGBCanvas:
    """Neutral planetary horizon tangent geometry (no right-angle or d = sqrt(2Rh+h^2) formula)."""
    c = GGBCanvas(width=640, height=390, theme="ggb_match", title="USAAAO 2019 Q6 Setup — Geometric Distance to the Horizon")
    c.label(320.0, 28.0, "Geometric Line of Sight from Mountain Peak to Planetary Horizon", color="black", size=12.0, bold=True, anchor="middle")

    cx, cy = 264.0, 246.0
    r = 122.0
    h_px = 40.0
    c.circle(cx, cy, r, stroke="blue", fill="plane_fill", fill_opacity=0.22, width=2.2)
    c.point(cx, cy, label="Planet Center", color="black", r=4.0, offset=(0, 18), anchor="middle", avoid_collisions=False, label_size=10.5)

    # Mountain peak at top (cx, cy - r - h_px)
    peak = (cx, cy - r - h_px)
    base_l = (cx - 18.0, cy - math.sqrt(r ** 2 - 324.0))
    base_r = (cx + 18.0, cy - math.sqrt(r ** 2 - 324.0))
    c.polygon([base_l, peak, base_r], stroke="ink", fill="muted", fill_opacity=0.35, width=1.8, layer="main")

    # Exact tangent point from peak to circle of radius r
    cos_t = r / (r + h_px)
    sin_t = math.sqrt(1.0 - cos_t ** 2)
    tx, ty = cx + r * sin_t, cy - r * cos_t
    c.dashed(peak, (tx + 38.0 * cos_t, ty + 38.0 * sin_t), color="teal", width=2.2, dash="6,4")
    c.point(*peak, label="Peak (height h)", color="crimson", r=4.8, offset=(-14, -10), anchor="end", avoid_collisions=False, label_size=10.6, label_color="crimson")
    c.point(tx, ty, label="Horizon", color="teal", r=4.8, offset=(16, -6), avoid_collisions=False, label_size=10.6, label_color="teal")
    c.segment((cx, cy), (cx - r * 0.72, cy - r * 0.69), color="blue", width=1.8)
    c.label(cx - 70.0, cy - 46.0, "R", color="blue", size=12.0, math=True, bold=True, anchor="end")
    multiline_label(c, 492.0, 118.0, ["Everest (8.8 km, Earth)", "vs.", "Olympus Mons (25 km, Mars)"], line_h=14.0, color="black", size=10.2, anchor="middle")
    return c


def fr2019_q6_sol() -> GGBCanvas:
    """Side-by-side Earth (Everest 335 km) vs Mars (Olympus Mons 412 km) right-triangle horizon geometry."""
    c = GGBCanvas(width=920, height=456, theme="ggb_match", title="USAAAO 2019 Q6 Solution — Horizon Distance Ratio: Everest vs. Olympus Mons")
    c.label(270.0, 28.0, "Pythagorean Horizon Right Triangles (Scaled Planet Radii)", color="black", size=12.0, bold=True, anchor="middle")

    def draw_planet_horizon(cx: float, cy: float, r_px: float, h_vis: float, title: str, col: str, r_lbl: str, h_lbl: str, d_lbl: str) -> None:
        c.label(cx, 66.0, title, color=col, size=11.0, bold=True, anchor="middle")
        c.circle(cx, cy, r_px, stroke=col, fill=col, fill_opacity=0.10, width=2.2)
        peak = (cx, cy - r_px - h_vis)
        cos_t = r_px / (r_px + h_vis)
        sin_t = math.sqrt(1.0 - cos_t ** 2)
        tp = (cx + r_px * sin_t, cy - r_px * cos_t)
        c.polygon([(cx, cy), peak, tp], stroke="none", fill=col, fill_opacity=0.14, layer="fills")
        c.segment((cx, cy), peak, color="ink", width=1.8)
        c.segment((cx, cy), tp, color=col, width=2.2)
        c.segment(peak, tp, color="crimson", width=2.5)
        c.right_angle(tp, (cx, cy), peak, size=11.0, color="crimson")
        c.point(cx, cy, color="black", r=3.4, avoid_collisions=False)
        c.point(*peak, color="crimson", r=4.4, avoid_collisions=False)
        c.point(*tp, color="teal", r=4.4, avoid_collisions=False)
        c.label(cx, cy + 20.0, r_lbl, color=col, size=9.4, bold=True, anchor="middle")
        c.label(cx - 8.0, cy - r_px - h_vis * 0.55, h_lbl, color="black", size=9.2, bold=True, anchor="end")
        mx, my = 0.5 * (peak[0] + tp[0]), 0.5 * (peak[1] + tp[1])
        c.label(mx + 10.0, my - 10.0, d_lbl, color="crimson", size=9.8, bold=True, anchor="start")

    # Radii true to Earth/Mars ratio 6371/3390 = 1.88 (112 px vs 60 px); peak heights magnified for clarity
    draw_planet_horizon(150.0, 266.0, 108.0, 34.0, "Earth — Mt. Everest", "blue", "R_{⊕} = 6,371 km", "h = 8.8 km", "d = 335 km")
    draw_planet_horizon(386.0, 290.0, 58.0, 48.0, "Mars — Olympus Mons", "rust", "R_{M} = 3,390 km", "h = 25 km", "d = 412 km")
    c.label(270.0, 412.0, "Larger Mars peak (2.8× taller) offsets smaller Mars radius (0.53× Earth) → ratio ≈ 0.81 ≈ 1", color="muted", size=9.6, italic=True, anchor="middle")

    info_card(
        c, 536.0, 48.0, 356.0, "Horizon Distance Comparison",
        [
            ("Pythagorean right triangle:", "(R + h)^{2} = R^{2} + d^{2}"),
            ("Exact horizon distance:", "d = √(2Rh + h^{2})"),
            ("Everest (Earth):", "d_{E} = √(2·6371·8.8 + 8.8^{2}) = 335 km"),
            ("Olympus Mons (Mars):", "d_{O} = √(2·3390·25 + 25^{2}) = 412 km"),
            ("Exact ratio d_{E} / d_{O}:", "335 / 412 = 0.813 ≈ 1"),
            ("Answer:", "(b)  1"),
        ],
        row_h=52.0,
        eq_size=10.8,
    )
    return c


def fr2019_q7_sol() -> GGBCanvas:
    """Exact log-log Planck curves for 3000 K and 6000 K with Rayleigh–Jeans slope c = -4 and b = 1 offset."""
    c = GGBCanvas(width=920, height=462, theme="ggb_match", title="USAAAO 2019 Q7 Solution — Rayleigh–Jeans Power-Law Exponents")
    p = Plot2D(
        c,
        rect=(80.0, 58.0, 442.0, 336.0),
        xlim=(-1.0, 2.0), ylim=(6.0, 14.8),
        xlabel="log_{10}(λ / μm)",
        ylabel="log_{10}(B_{λ}  [W m^{−2} sr^{−1} m^{−1}])",
        title="Log-Log Planck Spectra & Rayleigh–Jeans Asymptotes (hc ≪ λk_{B}T)",
        xticks=[-1.0, -0.5, 0.0, 0.5, 1.0, 1.5, 2.0],
        yticks=[6, 8, 10, 12, 14],
    )
    log_lam_um = np.linspace(-0.95, 1.98, 450)
    lam_m = (10.0 ** log_lam_um) * 1e-6
    b_6k = np.log10(planck_lambda_si(lam_m, 6000.0))
    b_3k = np.log10(planck_lambda_si(lam_m, 3000.0))

    # Exact Rayleigh–Jeans asymptote: 2 c k_B T lambda^-4
    c_l = 2.99792458e8
    k_b = 1.380649e-23
    rj_x = np.linspace(0.25, 1.98, 150)
    rj_m = (10.0 ** rj_x) * 1e-6
    rj_6k = np.log10(2.0 * c_l * k_b * 6000.0 * rj_m ** -4)
    rj_3k = np.log10(2.0 * c_l * k_b * 3000.0 * rj_m ** -4)

    # Filter curves inside y-range cleanly
    m6 = b_6k >= 6.0
    m3 = b_3k >= 6.0
    p.curve(log_lam_um[m6], b_6k[m6], color="blue", width=2.6)
    p.curve(log_lam_um[m3], b_3k[m3], color="crimson", width=2.6)
    p.curve(rj_x, rj_6k, color="blue", width=1.6, dash="5,4", opacity=0.8)
    p.curve(rj_x, rj_3k, color="crimson", width=1.6, dash="5,4", opacity=0.8)

    # Slope triangle on Rayleigh–Jeans tail (Δlog λ = +0.5 -> Δlog B = -2.0 -> slope = -4)
    x_s0 = 1.0
    y_s0 = float(np.interp(x_s0, rj_x, rj_6k))
    x_s1 = 1.5
    y_s1 = y_s0 - 2.0
    p1 = p.pt(x_s0, y_s0)
    p2 = p.pt(x_s1, y_s0)
    p3 = p.pt(x_s1, y_s1)
    c.polyline([p1, p2, p3], stroke="teal", width=2.0)
    c.label(0.5 * (p1[0] + p2[0]), p1[1] - 8.0, "Δlog λ = +0.5", color="teal", size=9.0, bold=True, anchor="middle")
    c.label(p2[0] + 6.0, 0.5 * (p2[1] + p3[1]) + 4.0, "Δlog I = −2.0", color="teal", size=9.0, bold=True, anchor="start")
    c.label(p2[0] + 6.0, 0.5 * (p2[1] + p3[1]) + 17.0, "slope c = −4", color="teal", size=9.6, bold=True, anchor="start")

    # Vertical spacing arrow for b = 1 (2x T -> +0.301 dex)
    y_t6 = float(np.interp(0.75, rj_x, rj_6k))
    y_t3 = float(np.interp(0.75, rj_x, rj_3k))
    c.vector(p.pt(0.75, y_t3 - 0.6), p.pt(0.75, y_t3), color="purple", width=1.6)
    c.label(*p.pt(0.68, y_t3 - 1.15), "2×T → +0.30 dex (b = 1)", color="purple", size=9.2, bold=True, anchor="end")

    c.label(*p.pt(-0.32, 14.15), "T = 6,000 K", color="blue", size=9.8, bold=True, anchor="start")
    c.label(*p.pt(-0.08, 12.10), "T = 3,000 K", color="crimson", size=9.8, bold=True, anchor="end")

    info_card(
        c, 548.0, 48.0, 344.0, "Rayleigh–Jeans Limit",
        [
            ("Planck spectral radiance:", "B_{λ}(T) = (2hc^{2}/λ^{5}) / (e^{x} − 1)"),
            ("Long-wavelength regime:", "x = hc / (λk_{B}T) ≪ 1  ⇒  e^{x} − 1 ≈ x"),
            ("Asymptotic power law:", "B_{λ}(T) ≈ 2 c k_{B} · T^{1} · λ^{−4}"),
            ("Take base-10 logarithm:", "log I = a + 1·log T − 4·log λ"),
            ("Read off exponents:", "b = 1,   c = −4"),
            ("Answer:", "(a)  1, −4"),
        ],
        row_h=52.0,
        eq_size=10.8,
    )
    return c


def fr2019_q8_9_desc() -> GGBCanvas:
    """Neutral 2-panel setup for 2019 Q8–9: Earth–Mars Hohmann transfer + Mars-baseline parallax."""
    c = GGBCanvas(width=760, height=390, theme="ggb_match", title="USAAAO 2019 Q8–9 Setup — Trans-Mars Injection & Martian Parallax")

    # Left panel: Hohmann transfer
    draw_box(c, 22.0, 20.0, 354.0, 350.0)
    c.label(199.0, 42.0, "Q8: Earth (1.00 AU) → Mars (1.52 AU) Transfer", color="black", size=11.0, bold=True, anchor="middle")
    sx, sy = 208.0, 206.0
    sc = 82.0  # px per AU
    c.circle(sx, sy, 1.00 * sc, stroke="blue", width=1.8)
    c.circle(sx, sy, 1.523 * sc, stroke="rust", width=1.8)
    # Exact Hohmann semi-ellipse from Earth (+x) to Mars (-x)
    a_t = 1.2617 * sc
    e_t = (1.5234 - 1.0) / (1.5234 + 1.0)
    orb = Orbit2D(c, fx=sx, fy=sy, a=a_t, e=e_t, omega_deg=0.0)
    orb.draw(stroke="teal", width=2.4, dash="6,4", nu_range=(0.0, math.pi))
    c.body(sx, sy, 11.0, kind="sun", label="Sun", label_offset=(0, 20))
    c.point(sx + sc, sy, label="Earth (LEO 400 km)", color="blue", r=5.2, offset=(-8, 22), anchor="middle", avoid_collisions=False, label_size=9.4, label_color="blue")
    c.point(sx - 1.523 * sc, sy, label="Mars arrival", color="rust", r=5.2, offset=(6, 20), anchor="start", avoid_collisions=False, label_size=9.4, label_color="rust")
    c.label(sx - 16.0, sy - 114.0, "Transfer ellipse", color="teal", size=9.8, bold=True, anchor="middle")

    # Right panel: Martian annual parallax setup
    draw_box(c, 392.0, 20.0, 346.0, 350.0)
    c.label(565.0, 42.0, "Q9: Martian-Baseline Annual Parallax", color="black", size=11.0, bold=True, anchor="middle")
    mx, my = 565.0, 294.0
    mrx, mry = 98.0, 26.0
    c.ellipse(mx, my, mrx, mry, stroke="rust", width=2.0)
    c.body(mx, my, 9.5, kind="sun", label="Sun", label_offset=(0, 20))
    m1 = (mx - mrx, my)
    m2 = (mx + mrx, my)
    star = (mx, 96.0)
    c.dashed(m1, star, color="teal", width=1.8, dash="5,4")
    c.dashed(m2, star, color="teal", width=1.8, dash="5,4")
    c.dashed((mx, my), star, color="muted", width=1.4, dash="3,3")
    c.point(*m1, label="Mars (t = 0)", color="rust", r=4.8, offset=(0, 20), anchor="middle", avoid_collisions=False, label_size=9.2, label_color="rust")
    c.point(*m2, label="Mars (½ yr)", color="rust", r=4.8, offset=(0, 20), anchor="middle", avoid_collisions=False, label_size=9.2, label_color="rust")
    c.point(*star, label="Star A (d = ?)", color="crimson", r=5.4, offset=(0, -14), anchor="middle", avoid_collisions=False, label_size=10.2, label_color="crimson")
    c.label(mx, 168.0, "Total annual shift = 613.7 mas", color="teal", size=9.8, bold=True, anchor="middle")
    return c


def fr2019_q8_9_sol() -> GGBCanvas:
    """Solved 2-panel Oberth TMI hyperbola (Δv = 3.57 km/s) + Martian parallax (d = 4.965 pc)."""
    c = GGBCanvas(width=920, height=476, theme="ggb_match", title="USAAAO 2019 Q8–9 Solution — Patched-Conics TMI & Martian Parallax")

    # Top-left: Patched-conics LEO Oberth escape hyperbola
    draw_box(c, 28.0, 22.0, 488.0, 212.0)
    c.label(272.0, 42.0, "Q8: Patched-Conics LEO Escape Hyperbola (Oberth Effect)", color="black", size=11.0, bold=True, anchor="middle")
    ex, ey = 178.0, 146.0
    c.circle(ex, ey, 34.0, stroke="blue", fill="sky", fill_opacity=0.28, width=1.8)
    c.circle(ex, ey, 50.0, stroke="blue", width=1.9, dash="5,3")
    c.label(ex, ey + 4.0, "Earth", color="blue", size=9.4, bold=True, anchor="middle")
    c.label(ex - 58.0, ey + 4.0, "LEO (400 km)", color="blue", size=9.0, anchor="end")

    # True escape hyperbola passing through perigee (ex, ey - 50) going rightward to v_inf
    # Hyperbola r(theta) = p / (1 + e cos theta), e = 1 + r_p v_inf^2 / (GM) = 1.147
    # Draw crisp visual hyperbolic branch matching perigee tangent at top (ex, ey - 50)
    u = np.linspace(-0.25, 1.38, 120)
    hx = ex + 150.0 * np.sinh(u)
    hy = ey - 50.0 - 46.0 * (np.cosh(u) - 1.0)
    mask = (hx >= ex - 20.0) & (hx <= 488.0) & (hy >= 54.0)
    c.polyline(list(zip(hx[mask], hy[mask])), stroke="crimson", width=2.5)
    c.point(ex, ey - 50.0, color="crimson", r=4.8, avoid_collisions=False)
    c.vector((ex, ey - 50.0), (ex + 54.0, ey - 50.0), color="blue", width=2.0)
    c.vector((ex + 54.0, ey - 50.0), (ex + 96.0, ey - 50.0), color="crimson", width=2.6)
    c.label(ex + 62.0, ey - 30.0, "v_{LEO} = 7.67", color="blue", size=8.8, bold=True, anchor="start")
    c.label(ex + 76.0, ey - 60.0, "Δv = 3.57 km/s", color="crimson", size=9.2, bold=True, anchor="middle")

    # Asymptote v_inf
    c.vector((384.0, 108.0), (464.0, 90.0), color="teal", width=2.2)
    multiline_label(c, 424.0, 122.0, ["Escape excess", "v_{∞} = 2.94 km/s"], line_h=12.0, color="teal", size=9.2, bold=True, anchor="middle")
    c.label(272.0, 218.0, "v_{inj} = √(v_{∞}^{2} + 2 v_{LEO}^{2}) = 11.24 km/s  ⇒  Δv = 3.57 km/s", color="black", size=9.8, bold=True, anchor="middle")

    # Bottom-left: Martian annual parallax triangle
    draw_box(c, 28.0, 248.0, 488.0, 206.0)
    c.label(272.0, 268.0, "Q9: Martian Annual Parallax Baseline (2p_{Mars} = 613.7 mas)", color="black", size=11.0, bold=True, anchor="middle")
    sx2, sy2 = 134.0, 360.0
    stx, sty = 460.0, 360.0
    by_off = 56.0
    c.ellipse(sx2, sy2, 22.0, by_off, stroke="rust", width=1.9)
    c.body(sx2, sy2, 8.5, kind="sun", label="Sun", label_offset=(-24, 4))
    c.segment((sx2, sy2 - by_off), (sx2, sy2 + by_off), color="rust", width=1.6, dash="4,3")
    c.segment((sx2, sy2), (stx, sty), color="muted", width=1.4, dash="4,3")
    c.segment((sx2, sy2 - by_off), (stx, sty), color="teal", width=2.1)
    c.segment((sx2, sy2 + by_off), (stx, sty), color="teal", width=2.1)
    c.right_angle((sx2, sy2), (sx2, sy2 - by_off), (stx, sty), size=10.0, color="muted")
    c.point(sx2, sy2 - by_off, label="Mars", color="rust", r=4.6, offset=(-24, -4), avoid_collisions=False, label_size=9.2, label_color="rust")
    c.point(sx2, sy2 + by_off, color="rust", r=4.6, avoid_collisions=False)
    c.point(stx, sty, label="Star A", color="crimson", r=5.2, offset=(0, -14), anchor="middle", avoid_collisions=False, label_size=9.8, label_color="crimson")
    c.label(sx2 + 46.0, sy2 - 30.0, "a_{M} = 1.523 AU", color="rust", size=9.2, bold=True, anchor="start")
    c.label(292.0, sy2 + 16.0, "d = a_{M} / p_{M} = 4.965 pc", color="blue", size=10.0, bold=True, anchor="middle")
    c.label(stx - 68.0, sty - 16.0, "p_{M} = 306.85 mas", color="teal", size=9.2, bold=True, anchor="end")
    c.label(272.0, 440.0, "Peak-to-peak annual shift = 2p_{Mars} = 613.7 mas", color="muted", size=9.4, anchor="middle")

    info_card(
        c, 536.0, 44.0, 356.0, "TMI & Martian Parallax",
        [
            ("Hohmann transfer a_{t}:", "a_{t} = (1.496 + 2.279)/2 = 1.888×10^{8} km"),
            ("Heliocentric excess v_{∞}:", "v_{t} − v_{⊕} = 32.73 − 29.79 = 2.944 km/s"),
            ("LEO speed (r = 6,771 km):", "v_{LEO} = √(GM_{⊕}/r) = 7.673 km/s"),
            ("Q8 TMI burn Δv:", "√(v_{∞}^{2} + 2v_{LEO}^{2}) − v_{LEO} = 3.57 km/s"),
            ("Q9 Parallax distance:", "d = 1.5234 AU / 0.30685\" = 4.965 pc"),
            ("Answers:", "Q8: (b) 3.57 km/s   |   Q9: (d) 4.965 pc"),
        ],
        row_h=54.0,
        eq_size=10.6,
    )
    return c


def fr2019_q10_sol() -> GGBCanvas:
    """Edge-on reflex orbit + exact Doppler RV curve for Star A (3.5 M_☉, K = 24.2 m/s, P = 23.22 yr -> 5.60 M_J)."""
    c = GGBCanvas(width=920, height=468, theme="ggb_match", title="USAAAO 2019 Q10 Solution — Exoplanet Mass from Stellar Radial Velocity")

    # Top panel: Reflex orbit
    draw_box(c, 42.0, 22.0, 474.0, 140.0)
    c.label(279.0, 42.0, "Edge-On Circular Reflex Orbit (i = 90°, M_{*} = 3.5 M_{☉}, P = 23.22 yr)", color="black", size=10.6, bold=True, anchor="middle")
    bx, by = 266.0, 104.0
    c.ellipse(bx, by, 132.0, 24.0, stroke="blue", width=1.8, dash="5,3")
    c.ellipse(bx, by, 28.0, 6.5, stroke="crimson", width=2.0)
    c.point(bx, by, label="COM", color="black", r=3.5, offset=(0, 20), avoid_collisions=False, label_size=9.2)
    c.body(bx - 28.0, by, 11.5, kind="sun")
    multiline_label(c, bx - 44.0, by - 26.0, ["Star A", "(3.5 M_{☉})"], line_h=12.0, color="amber", size=9.2, bold=True, anchor="end")
    c.point(bx + 132.0, by, color="blue", r=5.4, avoid_collisions=False)
    multiline_label(c, bx + 132.0, by - 34.0, ["Exoplanet", "(5.60 M_{J})"], line_h=12.0, color="blue", size=9.2, bold=True, anchor="middle")
    c.vector((bx - 28.0, by + 16.0), (bx - 28.0, by + 44.0), color="crimson", width=2.2)
    c.label(bx - 36.0, by + 38.0, "v_{r} = −K", color="crimson", size=9.2, bold=True, anchor="end")
    c.vector((454.0, 148.0), (454.0, 120.0), color="teal", width=1.9)
    c.label(454.0, 158.0, "To Earth", color="teal", size=9.0, bold=True, anchor="middle")

    # Bottom plot: Exact sinusoid
    p = Plot2D(
        c,
        rect=(78.0, 196.0, 438.0, 210.0),
        xlim=(0.0, 35.0), ylim=(-32.0, 32.0),
        xlabel="Time  t (years)",
        ylabel="Radial Velocity  v_{r} (m/s)",
        title="Observed Stellar Radial Velocity Curve (K = 24.2 m/s)",
        xticks=[0.0, 11.61, 23.22, 34.83],
        yticks=[-24.2, 0.0, 24.2],
    )
    P_yr = 23.22
    K = 24.2
    t = np.linspace(0.0, 35.0, 420)
    vr = K * np.sin(2.0 * math.pi * t / P_yr)
    p.hline(0.0, color="muted", dash="none", width=1.2)
    p.hline(K, color="crimson", dash="4,4", width=1.2)
    p.hline(-K, color="blue", dash="4,4", width=1.2)
    p.curve(t, vr, color="crimson", width=2.6)
    p.vline(P_yr, color="teal", dash="3,3", width=1.3)
    p.marker(0.25 * P_yr, K, label="+K = +24.2 m/s", color="crimson", r=4.8, offset=(68, 12), label_size=9.2)
    p.marker(0.75 * P_yr, -K, label="−K = −24.2 m/s", color="blue", r=4.8, offset=(-74, -14), label_size=9.2)
    c.label(*p.pt(P_yr + 0.8, -12.0), "P = 23.22 yr", color="teal", size=9.4, bold=True, anchor="start")

    info_card(
        c, 536.0, 46.0, 356.0, "RV Exoplanet Mass",
        [
            ("Edge-on circular RV law:", "M_{p} = K (P / 2πG)^{1/3} M_{*}^{2/3}"),
            ("Given parameters:", "K = 24.2 m/s,  M_{*} = 3.5 M_{☉}"),
            ("Period in seconds:", "P = 23.22 yr = 7.328 × 10^{8} s"),
            ("Mass in kg:", "M_{p} = 1.063 × 10^{28} kg"),
            ("In Jupiter masses:", "M_{p} / M_{J} = 1.063×10^{28} / 1.898×10^{27} = 5.60"),
            ("Answer:", "(c)  5.6 M_{J}"),
        ],
        row_h=52.0,
        eq_size=10.8,
    )
    return c


def fr2019_q11_sol() -> GGBCanvas:
    """Direct imaging geometry & Rayleigh aperture D = 0.877 m for β Pictoris b (9.2 AU at 19.44 pc, 1650 nm)."""
    c = GGBCanvas(width=920, height=488, theme="ggb_match", title="USAAAO 2019 Q11 Solution — Minimum Aperture to Resolve β Pictoris b")
    c.label(270.0, 28.0, "Direct Imaging Resolution Cone & Rayleigh Criterion (λ = 1,650 nm)", color="black", size=11.8, bold=True, anchor="middle")

    # Top panel: Star-planet separation subtending θ = 0.473" at Telescope D = 0.877 m
    draw_box(c, 34.0, 48.0, 480.0, 206.0)
    sx, sy = 104.0, 146.0
    tx, ty = 434.0, 146.0
    # Star & planet separated vertically
    p_y = sy - 58.0
    c.segment((sx, sy), (sx, p_y), color="crimson", width=2.2)
    c.body(sx, sy, 10.5, kind="sun")
    c.label(sx, sy + 24.0, "β Pictoris", color="amber", size=9.6, bold=True, anchor="middle")
    c.point(sx, p_y, color="blue", r=5.0, avoid_collisions=False)
    c.label(sx, p_y - 14.0, "β Pic b", color="blue", size=9.6, bold=True, anchor="middle")
    c.label(sx - 12.0, 0.5 * (sy + p_y) + 4.0, "9.2 AU", color="crimson", size=9.6, bold=True, anchor="end")

    # Rays to telescope aperture
    c.segment((sx, sy), (tx, ty), color="amber", width=1.9)
    c.segment((sx, p_y), (tx, ty), color="blue", width=1.9)
    # Telescope primary mirror / lens of diameter D
    c.ellipse(tx, ty, 8.0, 44.0, stroke="teal", fill="sky", fill_opacity=0.35, width=2.2)
    c.vector((tx + 24.0, ty - 44.0), (tx + 24.0, ty + 44.0), color="teal", width=1.8, double_arrow=True)
    multiline_label(c, tx + 32.0, ty - 6.0, ["D_{min}", "0.877 m"], line_h=12.5, color="teal", size=9.6, bold=True, anchor="start")

    # Angle arc at telescope
    ux, uy = draw_angle_wedge(c, tx, ty, 78.0, 180.0 - 10.0, 180.0, color="crimson", fill_opacity=0.22)
    c.label(tx - 104.0, ty - 24.0, "θ = 0.473\"", color="crimson", size=10.2, bold=True, anchor="end")
    c.vector((sx + 20.0, sy + 54.0), (tx - 14.0, sy + 54.0), color="muted", width=1.6, double_arrow=True)
    c.label(0.5 * (sx + tx), sy + 72.0, "Distance  d = 19.44 pc  (NIR λ = 1,650 nm)", color="muted", size=9.8, bold=True, anchor="middle")

    # Bottom panel: Exact Rayleigh resolved Airy pair at θ = 0.473"
    p = Plot2D(
        c,
        rect=(78.0, 294.0, 424.0, 128.0),
        xlim=(-0.6, 1.1), ylim=(-0.05, 1.18),
        xlabel="Angular Separation on Sky (arcsec)",
        ylabel="Airy I/I_{0}",
        title="Resolved Airy Profiles (D = 0.877 m, θ = 0.473\")",
        xticks=[-0.5, 0.0, 0.473, 1.0],
        yticks=[0.0, 0.5, 1.0],
    )
    D_val = 0.8774
    lam = 1.65e-6
    r2a = 206264.8062
    th_sep = 9.2 / 19.44
    th_arr = np.linspace(-0.6, 1.1, 400)
    def airy_fn(a_arr: np.ndarray) -> np.ndarray:
        x = math.pi * D_val * (a_arr / r2a) / lam
        out = np.ones_like(x)
        nz = np.abs(x) > 1e-8
        out[nz] = (2.0 * bessel_j1(x[nz]) / x[nz]) ** 2
        return out
    p.curve(th_arr, airy_fn(th_arr), color="amber", width=2.4)
    p.curve(th_arr, airy_fn(th_arr - th_sep), color="blue", width=2.2, dash="5,3")
    p.vline(th_sep, color="crimson", dash="3,3", width=1.3)
    p.marker(th_sep, 0.0, color="crimson", r=4.2)

    info_card(
        c, 536.0, 48.0, 356.0, "β Pictoris b Direct Imaging",
        [
            ("Projected angular sep.:", "θ = 9.2 AU / 19.44 pc = 0.4733\""),
            ("Convert to radians:", "θ = 0.4733 / 206,265 = 2.294 × 10^{−6} rad"),
            ("Near-IR wavelength:", "λ = 1,650 nm = 1.65 × 10^{−6} m"),
            ("Rayleigh criterion:", "D = 1.22 λ / θ"),
            ("Minimum aperture:", "D = 1.22(1.65×10^{−6}) / (2.294×10^{−6}) = 0.877 m"),
            ("Answer:", "(b)  0.877 m"),
        ],
        row_h=52.0,
        eq_size=10.6,
    )
    return c


def fr2019_q12_sol() -> GGBCanvas:
    """Polar equatorial RA / Local Solar Time dial for Orion Nebula meridian transit on Feb 1 (08:40 PM)."""
    c = GGBCanvas(width=920, height=456, theme="ggb_match", title="USAAAO 2019 Q12 Solution — Orion Nebula Meridian Transit on February 1")
    cx, cy, r = 258.0, 238.0, 162.0
    c.label(cx, 28.0, "Equatorial RA Clock Dial — Feb 1, 2019 (47 Days Before Equinox)", color="black", size=11.6, bold=True, anchor="middle")

    c.circle(cx, cy, r, stroke="ink", fill="plane_fill", fill_opacity=0.14, width=2.2)
    c.point(cx, cy, label="NCP", color="black", r=3.8, offset=(0, 16), anchor="middle", avoid_collisions=False, label_size=10.0)

    # 24-hour RA ticks (0h Vernal Equinox at top, CCW Eastward)
    for hr in range(0, 24, 3):
        ang = math.radians(90.0 + 15.0 * hr)
        p0 = (cx + (r - 6.0) * math.cos(ang), cy - (r - 6.0) * math.sin(ang))
        p1 = (cx + (r + 5.0) * math.cos(ang), cy - (r + 5.0) * math.sin(ang))
        c.segment(p0, p1, color="muted", width=1.4)
        c.label(cx + (r + 22.0) * math.cos(ang), cy - (r + 22.0) * math.sin(ang) + 4.0, f"{hr}h", color="muted", size=10.2, bold=(hr % 6 == 0), anchor="middle")

    # Vernal Equinox 0h marker
    p_ve = (cx, cy - r)
    c.point(*p_ve, color="teal", r=4.4, avoid_collisions=False)
    c.label(cx + 14.0, cy - r - 12.0, "♈ Mar 20 (0h)", color="teal", size=9.4, bold=True, anchor="start")

    # Sun on Feb 1: RA_sun = 20h 55m = 20.9167 h
    ra_sun = 20.0 + 55.0 / 60.0
    ra_m42 = 5.0 + 35.0 / 60.0
    a_sun = 90.0 + 15.0 * ra_sun
    a_m42 = 90.0 + 15.0 * ra_m42

    p_sun = (cx + r * math.cos(math.radians(a_sun)), cy - r * math.sin(math.radians(a_sun)))
    p_m42 = (cx + r * math.cos(math.radians(a_m42)), cy - r * math.sin(math.radians(a_m42)))
    c.segment((cx, cy), p_sun, color="amber", width=2.5)
    c.segment((cx, cy), p_m42, color="crimson", width=2.5)
    c.body(p_sun[0], p_sun[1], 8.5, kind="sun")
    c.point(*p_m42, color="crimson", r=5.4, avoid_collisions=False)

    multiline_label(c, p_sun[0] + 28.0, p_sun[1] + 24.0, ["Sun (Feb 1)", "RA_{☉} = 20h 55m", "(12:00 PM noon)"], line_h=12.0, color="amber", size=9.4, bold=True, anchor="start")
    multiline_label(c, p_m42[0] - 14.0, p_m42[1] - 8.0, ["Orion Nebula", "RA = 5h 35m"], line_h=12.0, color="crimson", size=9.6, bold=True, anchor="end")

    # CCW sweep from Sun (20h55m) through 0h to M42 (5h35m): ΔRA = 8h 40m = 130°
    ts = np.linspace(math.radians(a_sun), math.radians(a_sun + 130.0), 100)
    arc_pts = [(cx + 92.0 * math.cos(t), cy - 92.0 * math.sin(t)) for t in ts]
    c.polyline(arc_pts, stroke="blue", width=2.5, arrow_end=True)
    multiline_label(c, cx + 6.0, cy - 52.0, ["ΔRA = +8h 40m", "after solar noon"], line_h=12.5, color="blue", size=9.6, bold=True, anchor="middle")

    info_card(
        c, 536.0, 48.0, 356.0, "Meridian Transit Timing",
        [
            ("Days before Vernal Equinox:", "Feb 1 → Mar 20 = 47 days"),
            ("Solar RA drift rate:", "24^{h} / 365.25 d = 3.943 min/day"),
            ("Sun's RA on Feb 1:", "24^{h} − 47(3.943^{m}) = 20^{h} 55^{m}"),
            ("Eastward RA offset:", "ΔRA = (5^{h}35^{m} − 20^{h}55^{m}) mod 24^{h} = 8^{h}40^{m}"),
            ("Local solar transit time:", "12:00 PM + 8^{h}40^{m} = 08:40 PM"),
            ("Answer:", "(a)  08:40 PM"),
        ],
        row_h=52.0,
        eq_size=10.8,
    )
    return c


def fr2019_q13_sol() -> GGBCanvas:
    """Extinction-corrected magnitude waterfall & reddening curve A_λ/A_V (R_V = 3.1) for yellow hypergiant."""
    c = GGBCanvas(width=920, height=468, theme="ggb_match", title="USAAAO 2019 Q13 Solution — Interstellar Extinction & Absolute Magnitude")

    # Top panel: Magnitude budget ladder from m_V = +1.49 to M_V = -9.49
    draw_box(c, 42.0, 22.0, 474.0, 146.0)
    c.label(279.0, 42.0, "Extinction-Corrected Distance Modulus Budget (d = 1.04 kpc)", color="black", size=10.8, bold=True, anchor="middle")
    # Horizontal magnitude scale from -10.5 to +2.5
    def mx(val: float) -> float:
        return 72.0 + (val + 10.8) / 13.5 * 412.0
    by = 104.0
    c.segment((64.0, by), (492.0, by), color="ink", width=1.6)
    for tick in [-10, -8, -6, -4, -2, 0, 2]:
        tx = mx(tick)
        c.segment((tx, by - 5.0), (tx, by + 5.0), color="muted", width=1.3)
        c.label(tx, by + 19.0, f"{tick}", color="muted", size=8.8, anchor="middle")
    c.label(279.0, by + 35.0, "Visual Magnitude Scale  (brighter ←  mag  → fainter)", color="muted", size=9.0, anchor="middle")

    # Step arrows: m_V = +1.49 -> -8.595 (-mu) -> -9.494 (-A_V)
    x_m = mx(1.49)
    x_uncorr = mx(-8.595)
    x_M = mx(-9.494)
    c.point(x_m, by, color="blue", r=4.8, avoid_collisions=False)
    c.label(x_m, by - 14.0, "m_{V} = +1.49", color="blue", size=9.2, bold=True, anchor="middle")
    c.vector((x_m, by - 26.0), (x_uncorr, by - 26.0), color="teal", width=2.2)
    c.label(0.5 * (x_m + x_uncorr), by - 34.0, "−μ = −5 log(104) = −10.085", color="teal", size=9.2, bold=True, anchor="middle")
    c.point(x_uncorr, by, color="teal", r=4.2, avoid_collisions=False)
    c.vector((x_uncorr, by - 12.0), (x_M, by - 12.0), color="crimson", width=2.4)
    c.point(x_M, by, color="crimson", r=5.2, avoid_collisions=False)
    c.label(x_M + 4.0, by - 44.0, "−A_{V} = −0.90", color="crimson", size=9.0, bold=True, anchor="start")
    c.label(x_M + 26.0, by + 50.0, "M_{V} = −9.49 ≈ −9.5", color="crimson", size=9.8, bold=True, anchor="start")

    # Bottom plot: Galactic extinction curve A_λ / A_V vs wavelength (0.32–1.05 μm)
    p = Plot2D(
        c,
        rect=(78.0, 202.0, 438.0, 206.0),
        xlim=(0.30, 1.05), ylim=(0.0, 1.85),
        xlabel="Wavelength  λ (μm)",
        ylabel="Extinction  A_{λ} (mag)",
        title="Interstellar Dust Extinction Curve (R_{V} = 3.1, E(B−V) = 0.29)",
        xticks=[0.35, 0.44, 0.55, 0.70, 0.90, 1.05],
        yticks=[0.0, 0.5, 1.0, 1.5],
    )
    lam = np.linspace(0.32, 1.04, 240)
    # Standard optical-NIR dust curve matching A_V = 0.899 at 0.55 μm and A_B = 1.189 at 0.44 μm (alpha ≈ 1.25)
    A_V = 0.899
    A_lam = A_V * (0.55 / lam) ** 1.25
    p.curve(lam, A_lam, color="rust", width=2.6)
    A_B = A_V + 0.29  # 1.189
    p.vline(0.44, color="blue", dash="3,3", width=1.3)
    p.vline(0.55, color="amber", dash="3,3", width=1.3)
    p.marker(0.44, A_B, color="blue", r=4.8)
    p.marker(0.55, A_V, color="amber", r=4.8)
    c.label(*p.pt(0.455, A_B + 0.16), "B-band (0.44 μm): A_{B} = 1.19", color="blue", size=9.2, bold=True, anchor="start")
    c.label(*p.pt(0.57, A_V + 0.04), "V-band (0.55 μm): A_{V} = 0.90", color="amber", size=9.2, bold=True, anchor="start")
    c.vector(p.pt(0.40, A_V), p.pt(0.40, A_B), color="crimson", width=1.8, double_arrow=True)
    c.label(*p.pt(0.39, 1.04), "E(B−V)", color="crimson", size=8.8, bold=True, anchor="end")

    info_card(
        c, 536.0, 46.0, 356.0, "Extinction & Distance Modulus",
        [
            ("Given values:", "d = 1,040 pc,  m_{V} = 1.49,  E(B−V) = 0.29"),
            ("Visual extinction A_{V}:", "A_{V} = R_{V} E(B−V) = 3.1 × 0.29 = 0.899"),
            ("Distance modulus μ:", "μ = 5 log_{10}(1040 / 10) = 10.085"),
            ("Absolute magnitude:", "M_{V} = m_{V} − μ − A_{V}"),
            ("Numerical result:", "M_{V} = 1.49 − 10.085 − 0.899 = −9.49"),
            ("Answer:", "(a)  −9.5"),
        ],
        row_h=52.0,
        eq_size=10.8,
    )
    return c


def fr2019_q17_desc() -> GGBCanvas:
    """Neutral rotating Sun with two sunspots aligned along central meridian at φ = 0° and 40°."""
    c = GGBCanvas(width=640, height=390, theme="ggb_match", title="USAAAO 2019 Q17 Setup — Sunspots Under Solar Differential Rotation")
    c.label(320.0, 28.0, "Two Sunspots Initially Aligned on the Same Solar Meridian (t = 0)", color="black", size=11.8, bold=True, anchor="middle")

    cx, cy, r = 300.0, 212.0, 134.0
    c.circle(cx, cy, r, stroke="amber", fill="gold_fill", fill_opacity=0.45, width=2.4)
    # Rotation axis
    c.dashed((cx, cy - r - 24.0), (cx, cy + r + 20.0), color="ink", width=1.6, dash="5,4")
    c.label(cx, cy - r - 30.0, "Solar North Pole", color="black", size=10.0, bold=True, anchor="middle")

    # Latitude parallels (0°, ±20°, ±40°, ±60°)
    for lat in [-40, -20, 0, 20, 40, 60]:
        yy = cy - r * math.sin(math.radians(lat))
        hw = r * math.cos(math.radians(lat))
        w = 2.0 if lat == 0 else 1.2
        dash = None if lat == 0 else "5,4"
        c.segment((cx - hw, yy), (cx + hw, yy), color="amber" if lat == 0 else "muted", width=w, dash=dash)

    # Central meridian & two aligned sunspots at 0° and 40°
    c.segment((cx, cy - r), (cx, cy + r), color="crimson", width=1.8, dash="4,3")
    y0 = cy
    y40 = cy - r * math.sin(math.radians(40.0))
    c.point(cx, y0, color="black", r=6.0, avoid_collisions=False)
    c.point(cx, y40, color="black", r=6.0, avoid_collisions=False)

    # Eastward rotation arrows (equator faster than 40°)
    c.vector((cx + 12.0, y0), (cx + 88.0, y0), color="blue", width=2.4)
    c.vector((cx + 12.0, y40), (cx + 68.0, y40), color="teal", width=2.2)
    c.label(cx + r + 18.0, y0 + 4.0, "Spot 1 (φ = 0°, faster ω)", color="blue", size=10.0, bold=True, anchor="start")
    c.label(cx + r * math.cos(math.radians(40.0)) + 16.0, y40 + 4.0, "Spot 2 (φ = 40°, slower ω)", color="teal", size=10.0, bold=True, anchor="start")
    c.label(cx - r - 16.0, cy + 4.0, "Equator", color="amber", size=9.8, bold=True, anchor="end")
    c.label(320.0, 370.0, "When does the equatorial spot lap the 40° spot by 360°?", color="muted", size=10.0, italic=True, anchor="middle")
    return c


def fr2019_q17_sol() -> GGBCanvas:
    """Exact solar differential rotation ω(φ) curve + relative phase drift Δθ(t) hitting 360° at 262 d."""
    c = GGBCanvas(width=920, height=508, theme="ggb_match", title="USAAAO 2019 Q17 Solution — Solar Differential Rotation & Realignment Period")

    # Top plot: ω(φ) = 15 - 2.5 sin^2(φ) - 2 sin^4(φ)
    p1 = Plot2D(
        c,
        rect=(78.0, 44.0, 438.0, 146.0),
        xlim=(0.0, 90.0), ylim=(10.0, 15.8),
        xlabel="Solar Latitude  φ (deg)",
        ylabel="ω(φ)  (°/day)",
        title="Differential Rotation Profile: ω(φ) = 15 − 2.5 sin^{2}φ − 2 sin^{4}φ",
        xticks=[0, 20, 40, 60, 80, 90],
        yticks=[10.5, 12.0, 13.5, 15.0],
    )
    phis = np.linspace(0.0, 90.0, 250)
    s = np.sin(np.radians(phis))
    om = 15.0 - 2.5 * s ** 2 - 2.0 * s ** 4
    w0 = 15.0
    w40 = 15.0 - 2.5 * math.sin(math.radians(40.0)) ** 2 - 2.0 * math.sin(math.radians(40.0)) ** 4
    p1.curve(phis, om, color="blue", width=2.6)
    p1.marker(0.0, w0, color="crimson", r=4.8)
    p1.marker(40.0, w40, color="teal", r=4.8)
    p1.hline(w0, color="crimson", dash="3,3", width=1.1)
    p1.hline(w40, color="teal", dash="3,3", width=1.1)
    c.label(*p1.pt(5.0, 15.25), "ω(0°) = 15.00°/d", color="crimson", size=9.2, bold=True, anchor="start")
    c.label(*p1.pt(43.0, w40 + 0.35), "ω(40°) = 13.63°/d", color="teal", size=9.2, bold=True, anchor="start")
    c.vector(p1.pt(22.0, w40), p1.pt(22.0, w0), color="purple", width=1.7, double_arrow=True)
    c.label(*p1.pt(24.5, 14.22), "Δω = 1.374°/d", color="purple", size=9.0, bold=True, anchor="start")

    # Bottom plot: Cumulative longitude separation Δθ(t) = Δω * t reaching 360° at 262 d
    p2 = Plot2D(
        c,
        rect=(78.0, 276.0, 438.0, 162.0),
        xlim=(0.0, 320.0), ylim=(0.0, 420.0),
        xlabel="Elapsed Time  t (days)",
        ylabel="Relative Drift  Δθ (°)",
        title="Meridian Realignment (Equatorial Spot Laps 40° Spot by 360°)",
        xticks=[0, 65, 131, 196, 262, 320],
        yticks=[0, 120, 240, 360],
    )
    dw = w0 - w40
    t_lap = 360.0 / dw
    ts = np.linspace(0.0, 305.0, 200)
    p2.curve(ts, dw * ts, color="crimson", width=2.6)
    p2.hline(360.0, color="teal", dash="4,3", width=1.4)
    p2.vline(t_lap, color="crimson", dash="4,3", width=1.4)
    p2.marker(t_lap, 360.0, color="crimson", r=5.2)
    multiline_label(c, *p2.pt(t_lap - 10.0, 315.0), ["Realignment:", "T = 261.9 ≈ 262 d"], line_h=12.5, color="crimson", size=9.6, bold=True, anchor="end")

    info_card(
        c, 536.0, 46.0, 356.0, "Differential Rotation Lapping",
        [
            ("Equatorial rate (φ = 0°):", "ω(0°) = 15.000° / day"),
            ("At φ = 40° (sin 40° = 0.6428):", "ω(40°) = 15 − 2.5(0.4132) − 2(0.1707)"),
            ("Evaluated ω(40°):", "ω(40°) = 13.626° / day"),
            ("Relative angular drift:", "Δω = ω(0°) − ω(40°) = 1.3744° / day"),
            ("360° synodic lap period:", "T = 360° / 1.3744 = 261.94 ≈ 262 d"),
            ("Answer:", "(c)  262 days"),
        ],
        row_h=52.0,
        eq_size=10.8,
    )
    return c


def fr2019_q18_sol() -> GGBCanvas:
    """Exact circular eclipsing-binary light curve (P/2 = 285.7 d, P = 571.4 d -> M1+M2 = 28 M_☉)."""
    c = GGBCanvas(width=920, height=462, theme="ggb_match", title="USAAAO 2019 Q18 Solution — Eclipsing Binary Period & Total Mass")
    p = Plot2D(
        c,
        rect=(78.0, 58.0, 444.0, 336.0),
        xlim=(-40.0, 960.0), ylim=(0.64, 1.08),
        xlabel="Time  t (days)",
        ylabel="Normalized Flux  F / F_{0}",
        title="Circular Eclipsing Binary Light Curve (Alternating Minima)",
        xticks=[0, 285.7, 571.4, 857.1],
        yticks=[0.70, 0.80, 0.90, 1.00],
    )
    P_d = 571.4
    ts = np.linspace(-40.0, 960.0, 750)
    fl = np.ones_like(ts)
    # Primary eclipses at 0 and 571.4 d (deeper dip 0.28); Secondary at 285.7 and 857.1 d (shallower dip 0.14)
    for tc, depth in [(0.0, 0.28), (285.7, 0.14), (571.4, 0.28), (857.1, 0.14)]:
        dt = np.abs(ts - tc)
        fl -= depth * np.exp(-0.5 * (dt / 18.0) ** 2)
    p.hline(1.0, color="muted", dash="4,4", width=1.1)
    p.curve(ts, fl, color="blue", width=2.5)

    p.marker(0.0, 0.72, color="crimson", r=4.8)
    p.marker(285.7, 0.86, color="teal", r=4.8)
    p.marker(571.4, 0.72, color="crimson", r=4.8)
    p.marker(857.1, 0.86, color="teal", r=4.8)

    c.label(*p.pt(16.0, 0.685), "1st Min (Primary)", color="crimson", size=9.2, bold=True, anchor="start")
    c.label(*p.pt(285.7, 0.815), "2nd Min (Secondary)", color="teal", size=9.2, bold=True, anchor="middle")
    c.label(*p.pt(571.4, 0.685), "Next Primary", color="crimson", size=9.2, bold=True, anchor="middle")

    # Double arrows for P/2 and full P
    c.vector(p.pt(0.0, 1.035), p.pt(285.7, 1.035), color="teal", width=1.8, double_arrow=True)
    c.label(*p.pt(142.8, 1.055), "P/2 = 285.7 d", color="teal", size=9.6, bold=True, anchor="middle")
    c.vector(p.pt(0.0, 0.945), p.pt(571.4, 0.945), color="crimson", width=2.0, double_arrow=True)
    c.label(*p.pt(285.7, 0.962), "Full Orbital Period  P = 571.4 d = 1.564 yr", color="crimson", size=9.6, bold=True, anchor="middle")

    info_card(
        c, 548.0, 48.0, 344.0, "Eclipsing Binary Total Mass",
        [
            ("Alternating minima:", "Circular orbit → spacing = P / 2"),
            ("Full orbital period:", "P = 2 × 285.7 d = 571.4 d"),
            ("Convert to years:", "P = 571.4 / 365.25 = 1.5644 yr"),
            ("Mean separation:", "a = 4.1 AU"),
            ("Kepler's Third Law:", "M_{1} + M_{2} = a^{3}/P^{2} = 68.92 / 2.447 = 28.2 M_{☉}"),
            ("Answer:", "(c)  28 M_{☉}"),
        ],
        row_h=52.0,
        eq_size=10.8,
    )
    return c


def fr2019_q19_sol() -> GGBCanvas:
    """3D celestial sphere (Sphere3D) showing Z–NCP–Eltanin spherical triangle (φ=50°, δ=51.5°, H=-59° -> h=53.7°)."""
    c = GGBCanvas(width=920, height=462, theme="ggb_match", title="USAAAO 2019 Q19 Solution — Altitude of Eltanin via Spherical Trigonometry")
    c.label(268.0, 28.0, "Celestial Sphere & Navigational Triangle (φ = +50° N, LST = 14:00)", color="black", size=11.8, bold=True, anchor="middle")

    sp = Sphere3D(c, cx=268.0, cy=246.0, radius=176.0, az_deg=-26.0, el_deg=22.0)
    sp.draw_outline(stroke="ink", fill="plane_fill", width=2.2, fill_opacity=0.06)
    sp.draw_great_circle([0, 0, 1], color="ink", front_width=2.2, back_width=1.5, fill="plane_fill", fill_opacity=0.28)

    phi_deg, dec_deg, ha_deg = 50.0, 51.5, -59.0
    z_vec = np.array([0.0, 0.0, 1.0])
    ncp_vec = np.array([0.0, math.cos(math.radians(phi_deg)), math.sin(math.radians(phi_deg))])
    elt_vec = eq_to_enu(phi_deg, dec_deg, ha_deg)
    # Foot on horizon directly beneath Eltanin
    foot_vec = np.array([elt_vec[0], elt_vec[1], 0.0])
    foot_vec /= np.linalg.norm(foot_vec)

    # Celestial equator & local meridian
    sp.draw_great_circle(ncp_vec, color="muted", front_width=1.5, back_width=1.2, back_dash="4,4")
    sp.draw_great_circle([1, 0, 0], color="muted", front_width=1.3, back_width=1.0, back_dash="4,4")

    # Spherical triangle Z - NCP - Eltanin
    sp.draw_geodesic_arc(z_vec, ncp_vec, color="blue", front_width=2.8)
    sp.draw_geodesic_arc(ncp_vec, elt_vec, color="teal", front_width=2.8)
    sp.draw_geodesic_arc(z_vec, elt_vec, color="crimson", front_width=2.8)
    # Altitude arc from horizon foot to Eltanin
    sp.draw_geodesic_arc(foot_vec, elt_vec, color="amber", front_width=2.6)

    # Cardinal markers
    sp.point_3d([0, 1, 0], label="N", color="black", r=3.6, offset=(14, -4), avoid_collisions=False, label_size=11.0)
    sp.point_3d([0, -1, 0], label="S", color="black", r=3.6, offset=(-16, 12), avoid_collisions=False, label_size=11.0)
    sp.point_3d([1, 0, 0], label="E", color="black", r=3.6, offset=(14, 12), avoid_collisions=False, label_size=11.0)
    sp.point_3d([-1, 0, 0], label="W", color="black", r=3.6, offset=(-16, -6), avoid_collisions=False, label_size=11.0)

    # Key vertices
    sp.point_3d(z_vec, label="Z", color="black", r=4.6, offset=(-18, -10), avoid_collisions=False, label_size=11.5)
    sp.point_3d(ncp_vec, label="NCP", color="blue", r=4.8, offset=(14, -10), avoid_collisions=False, label_size=11.0, label_color="blue")
    ex, ey = sp.point_3d(elt_vec, color="crimson", r=5.8, avoid_collisions=False)
    c.label(ex + 12.0, ey - 10.0, "Eltanin", color="crimson", size=10.8, bold=True, anchor="start")
    sp.point_3d(foot_vec, color="amber", r=3.8, avoid_collisions=False)

    # Side & angle labels placed cleanly near arc midpoints
    m1 = 0.5 * (z_vec + ncp_vec); m1 /= np.linalg.norm(m1)
    p1x, p1y, _ = sp.project(m1)
    c.label(p1x + 6.0, p1y - 16.0, "90°−φ = 40°", color="blue", size=9.2, bold=True, anchor="middle")

    m2 = 0.5 * (ncp_vec + elt_vec); m2 /= np.linalg.norm(m2)
    p2x, p2y, _ = sp.project(m2)
    c.label(p2x + 12.0, p2y - 4.0, "90°−δ = 38.5°", color="teal", size=9.2, bold=True, anchor="start")

    m3 = 0.5 * (z_vec + elt_vec); m3 /= np.linalg.norm(m3)
    p3x, p3y, _ = sp.project(m3)
    c.label(p3x - 8.0, p3y + 18.0, "90°−h", color="crimson", size=9.4, bold=True, anchor="end")

    mh = 0.5 * (foot_vec + elt_vec); mh /= np.linalg.norm(mh)
    phx, phy, _ = sp.project(mh)
    c.label(phx - 10.0, phy + 10.0, "h = 53.7°", color="amber", size=10.0, bold=True, anchor="end")

    c.label(272.0, 440.0, "Hour Angle at NCP:  |H| = |14h00m − 17h56m| = 3h56m = 59.0° E", color="teal", size=9.6, bold=True, anchor="middle")

    info_card(
        c, 536.0, 48.0, 356.0, "Spherical Law of Cosines",
        [
            ("Hour Angle H = LST − α:", "14^{h}00^{m} − 17^{h}56^{m} = −3^{h}56^{m} = −59.0°"),
            ("Spherical altitude law:", "sin h = sin φ sin δ + cos φ cos δ cos H"),
            ("First term (50°, 51.5°):", "sin(50°) sin(51.5°) = 0.5995"),
            ("Second term (H = −59°):", "cos(50°) cos(51.5°) cos(−59°) = 0.2061"),
            ("Altitude h:", "sin h = 0.8056  ⇒  h = 53.67° ≈ 54°"),
            ("Answer:", "(b)  54°"),
        ],
        row_h=52.0,
        eq_size=10.6,
    )
    return c


def fr2019_q22_sol() -> GGBCanvas:
    """Coplanar Sun–Earth–Mars quadrature right triangle (∠SEM = 90° -> Earth Quarter phase seen from Mars)."""
    c = GGBCanvas(width=920, height=456, theme="ggb_match", title="USAAAO 2019 Q22 Solution — Earth Phase Viewed from Mars at Quadrature")
    cx, cy = 198.0, 250.0
    r_e = 112.0
    r_m = r_e * 1.5237  # 170.65 px

    c.label(268.0, 28.0, "Reciprocal Quadrature Geometry: ∠Sun–Earth–Mars = 90°", color="black", size=12.0, bold=True, anchor="middle")
    c.circle(cx, cy, r_e, stroke="blue", width=2.0)
    c.circle(cx, cy, r_m, stroke="rust", width=1.9, dash="6,4")

    # Exact quadrature: Earth at (cx + r_e, cy), Mars straight up at x = cx + r_e on Mars circle
    ex, ey = cx + r_e, cy
    dy_m = math.sqrt(r_m ** 2 - r_e ** 2)
    mx, my = ex, cy - dy_m

    c.polygon([(cx, cy), (ex, ey), (mx, my)], stroke="none", fill="teal", fill_opacity=0.11, layer="fills")
    c.segment((cx, cy), (ex, ey), color="amber", width=2.3)
    c.segment((ex, ey), (mx, my), color="teal", width=2.5)
    c.segment((cx, cy), (mx, my), color="muted", width=1.6, dash="4,4")
    c.right_angle((ex, ey), (cx, cy), (mx, my), size=14.0, color="crimson")

    c.body(cx, cy, 13.0, kind="sun", label="Sun", label_offset=(-24, 16))
    c.point(ex, ey, color="blue", r=6.0, avoid_collisions=False)
    multiline_label(c, ex - 10.0, ey + 18.0, ["Earth (α = 90°)", "1.00 AU"], line_h=12.0, color="blue", size=10.0, bold=True, anchor="end")
    c.point(mx, my, color="rust", r=5.6, avoid_collisions=False)
    multiline_label(c, mx + 12.0, my - 10.0, ["Mars (Quadrature)", "1.52 AU"], line_h=12.0, color="rust", size=10.0, bold=True, anchor="start")

    # Inset: Earth as seen from Mars
    draw_box(c, 376.0, 260.0, 146.0, 136.0)
    c.label(449.0, 280.0, "Earth from Mars", color="black", size=10.2, bold=True, anchor="middle")
    draw_half_lit_disk(c, 449.0, 328.0, 26.0, lit_side="left", lit_color="sky")
    multiline_label(c, 449.0, 372.0, ["Quarter Phase", "(k = 50% lit)"], line_h=12.0, color="crimson", size=9.6, bold=True, anchor="middle")

    info_card(
        c, 540.0, 48.0, 352.0, "Reciprocal Phase Geometry",
        [
            ("Mars at quadrature:", "∠Sun–Earth–Mars = 90°"),
            ("View from Mars:", "Earth is at greatest elongation!"),
            ("Earth's phase angle α:", "α = ∠Sun–Earth–Mars = 90°"),
            ("Illuminated fraction:", "k = (1 + cos α) / 2 = 1/2"),
            ("Observed Earth phase:", "Half-lit disk → Quarter phase"),
            ("Answer:", "(c)  Quarter"),
        ],
        row_h=52.0,
        eq_size=11.0,
    )
    return c


def fr2019_q24_desc() -> GGBCanvas:
    """Neutral Equatorial cross-section for 2019 Q24: Observer A (91° W, 0 m) vs B (78° W, 5790 m) on Equinox."""
    c = GGBCanvas(width=640, height=390, theme="ggb_match", title="USAAAO 2019 Q24 Setup — Galapagos vs. Volcán Cayambe at Equinox Noon")
    c.label(320.0, 28.0, "Equatorial Cross-Section at Vernal Equinox (Local Noon at Observer B)", color="black", size=11.6, bold=True, anchor="middle")

    cx, cy, r = 240.0, 224.0, 126.0
    c.circle(cx, cy, r, stroke="blue", fill="plane_fill", fill_opacity=0.22, width=2.2)
    c.point(cx, cy, label="Earth Center", color="black", r=3.6, offset=(-12, 18), anchor="end", avoid_collisions=False, label_size=9.8)

    # Parallel Vernal Equinox Sun rays from right
    for dy in [-66, 0, 66]:
        c.vector((568.0, cy + dy), (484.0, cy + dy), color="amber", width=2.2)
    multiline_label(c, 534.0, cy - 114.0, ["Parallel Vernal", "Equinox Sunlight", "(δ_{☉} = 0°)"], line_h=12.5, color="amber", size=10.0, bold=True, anchor="middle")

    # Observer B on right (78° W, elevated on Volcán Cayambe h = 5790 m, magnified visually)
    b_base = (cx + r, cy)
    b_top = (cx + r + 32.0, cy)
    c.polygon([(cx + r - 3.0, cy - 14.0), b_top, (cx + r - 3.0, cy + 14.0)], stroke="rust", fill="rust", fill_opacity=0.35, width=1.6, layer="main")
    c.point(*b_top, color="crimson", r=4.8, avoid_collisions=False)
    multiline_label(c, b_top[0] + 8.0, b_top[1] - 32.0, ["Observer B (78° W)", "Volcán Cayambe", "(h = 5,790 m)"], line_h=12.2, color="crimson", size=9.6, bold=True, anchor="start")

    # Observer A 13° west (drawn at 24° for crisp angular legibility while labeled 13°)
    ang_vis = math.radians(28.0)
    a_pt = (cx + r * math.cos(ang_vis), cy - r * math.sin(ang_vis))
    c.segment((cx, cy), b_base, color="muted", width=1.4, dash="4,3")
    c.segment((cx, cy), a_pt, color="muted", width=1.4, dash="4,3")
    c.point(*a_pt, color="blue", r=4.8, avoid_collisions=False)
    multiline_label(c, a_pt[0] + 10.0, a_pt[1] - 28.0, ["Observer A (91° W)", "Galapagos (h = 0 m)"], line_h=12.2, color="blue", size=9.6, bold=True, anchor="start")

    ux, uy = draw_angle_wedge(c, cx, cy, 48.0, 0.0, 28.0, color="teal", fill_opacity=0.18)
    c.label(cx + ux * 74.0, cy + uy * 74.0 + 4.0, "Δλ = 13°", color="teal", size=10.2, bold=True, anchor="start")
    return c


def fr2019_q24_sol() -> GGBCanvas:
    """Solved Equatorial horizon-dip & zenith-distance geometry for 2019 Q24 (exact 15.4° vs official key 11°)."""
    c = GGBCanvas(width=920, height=470, theme="ggb_match", title="USAAAO 2019 Q24 Solution — Zenith Distance & Horizon Dip Geometry")
    c.label(266.0, 26.0, "Equatorial Noon Zenith Distance (13°) & Horizon Dip (θ_{dip} = 2.44°)", color="black", size=11.6, bold=True, anchor="middle")

    cx, cy, r = 176.0, 250.0, 124.0
    c.circle(cx, cy, r, stroke="blue", fill="plane_fill", fill_opacity=0.18, width=2.2)
    c.point(cx, cy, label="O", color="black", r=3.5, offset=(-12, 12), avoid_collisions=False, label_size=10.0)

    # Observer B on right with elevated peak (magnified so dip angle is crystal clear)
    h_vis = 44.0
    b_top = (cx + r + h_vis, cy)
    # Astronomical horizontal plane at B (vertical line through B)
    c.dashed((b_top[0], cy - 122.0), (b_top[0], cy + 126.0), color="muted", width=1.6, dash="5,4")
    c.label(b_top[0] + 8.0, cy + 62.0, "Astro. horizon", color="muted", size=9.0, anchor="start")

    # Exact tangent from b_top to circle of radius r (lower tangent to show dip below horizontal)
    cos_dip = r / (r + h_vis)
    sin_dip = math.sqrt(1.0 - cos_dip ** 2)
    tp = (cx + r * cos_dip, cy + r * sin_dip)
    c.segment((cx, cy), tp, color="teal", width=1.9)
    c.segment(b_top, (tp[0] - 32.0 * sin_dip, tp[1] + 32.0 * cos_dip), color="crimson", width=2.3)
    c.right_angle(tp, (cx, cy), b_top, size=10.0, color="teal")
    c.label(tp[0] + 8.0, tp[1] + 24.0, "Visible horizon (dips θ_{dip} = 2.44°)", color="crimson", size=9.2, bold=True, anchor="start")

    # Zenith / Sunlight ray at B (z_B = 0°)
    c.vector((b_top[0], cy), (b_top[0] + 84.0, cy), color="amber", width=2.4)
    c.label(b_top[0] + 46.0, cy - 10.0, "Sun (z_{B} = 0°)", color="amber", size=9.4, bold=True, anchor="middle")
    c.point(*b_top, color="crimson", r=5.0, avoid_collisions=False)
    c.label(b_top[0] + 8.0, cy + 18.0, "B (5,790 m)", color="crimson", size=9.6, bold=True, anchor="start")

    # Dip angle wedge at B between astro horizontal (-90°) and visible tangent (-90° - dip_vis)
    dip_vis_deg = math.degrees(math.acos(cos_dip))
    ux_d, uy_d = draw_angle_wedge(c, b_top[0], cy, 48.0, -90.0 - dip_vis_deg, -90.0, color="crimson", fill_opacity=0.22)
    c.label(b_top[0] + ux_d * 68.0 - 12.0, cy + uy_d * 68.0 + 10.0, "θ_{dip}", color="crimson", size=9.8, bold=True, anchor="end")

    # Observer A at 34° visual (labeled 13°) with local zenith & solar ray
    ang_a = math.radians(34.0)
    a_pt = (cx + r * math.cos(ang_a), cy - r * math.sin(ang_a))
    c.segment((cx, cy), b_top, color="muted", width=1.4, dash="4,3")
    c.segment((cx, cy), (cx + (r + 74.0) * math.cos(ang_a), cy - (r + 74.0) * math.sin(ang_a)), color="blue", width=1.9)
    c.vector(a_pt, (a_pt[0] + 78.0, a_pt[1]), color="amber", width=2.2)
    c.point(*a_pt, color="blue", r=5.0, avoid_collisions=False)
    c.label(a_pt[0] - 10.0, a_pt[1] - 12.0, "A (0 m)", color="blue", size=9.6, bold=True, anchor="end")
    c.label(a_pt[0] + 64.0, a_pt[1] - 32.0, "z_{A} = 13°", color="blue", size=9.6, bold=True, anchor="start")
    c.label(a_pt[0] + 40.0, a_pt[1] + 15.0, "a_{A} = 77°", color="amber", size=9.2, bold=True, anchor="start")

    ux_c, uy_c = draw_angle_wedge(c, cx, cy, 42.0, 0.0, 34.0, color="blue", fill_opacity=0.16)
    c.label(cx + ux_c * 62.0, cy + uy_c * 62.0 + 4.0, "13°", color="blue", size=9.6, bold=True, anchor="start")

    # Bottom summary banner explaining exact vs official key
    draw_box(c, 34.0, 404.0, 482.0, 46.0, stroke="amber", fill="gold_fill", fill_opacity=0.22)
    multiline_label(c, 275.0, 421.0, [
        "Exact geometry: a_{B} = 90° + 2.44° = 92.4°  ⇒  Δa = 15.4° (Choice a)",
        "Official 2019 Key subtracted √(h/R) ≈ 1.7°  ⇒  Δa ≈ 11° (Keyed Choice d)",
    ], line_h=15.0, color="black", size=9.2, bold=True, anchor="middle")

    info_card(
        c, 536.0, 46.0, 356.0, "Equinox Zenith & Dip",
        [
            ("Longitude separation:", "Δλ = 91° W − 78° W = 13°"),
            ("Zenith distance diff.:", "|z_{A} − z_{B}| = |13° − 0°| = 13°"),
            ("Sea-level altitude (A):", "a_{A} = 90° − 13° = 77°"),
            ("True horizon dip (B):", "θ_{dip} = √(2h / R_{⊕}) = 2.44°"),
            ("Exact vs. Official Key:", "92.4° − 77° = 15.4°  (Keyed: 11°)"),
            ("Official Key:", "(d)  Δa = 11°, Δz = 13°  [Exact: (a)]"),
        ],
        row_h=52.0,
        eq_size=10.6,
    )
    return c


def fr2019_q26_desc() -> GGBCanvas:
    """Neutral eccentric Mercury orbit (e = 0.21, true focus) with opposite 100 AU transit observers."""
    c = GGBCanvas(width=640, height=390, theme="ggb_match", title="USAAAO 2019 Q26 Setup — Mercury Perihelion vs. Aphelion Transits")
    c.label(320.0, 28.0, "Mercury Orbit (e = 0.21) Viewed by Opposite Distant Observers (100 AU)", color="black", size=11.6, bold=True, anchor="middle")

    a_px = 132.0
    e_val = 0.21
    fx, fy = 320.0 + a_px * e_val, 208.0  # Sun at right focus -> perihelion on right, aphelion on left
    orb = Orbit2D(c, fx=fx, fy=fy, a=a_px, e=e_val, omega_deg=0.0)
    orb.draw(stroke="blue", width=2.3)

    px, py = orb.periapsis()
    ax, ay = orb.apoapsis()
    c.dashed((ax - 92.0, fy), (px + 92.0, fy), color="muted", width=1.4, dash="5,4")
    c.body(fx, fy, 15.0, kind="sun", label="Sun", label_offset=(0, 26))

    c.point(px, py, label="Perihelion", color="crimson", r=5.4, offset=(0, -16), anchor="middle", avoid_collisions=False, label_size=10.0, label_color="crimson")
    c.point(ax, ay, label="Aphelion", color="teal", r=5.4, offset=(0, -16), anchor="middle", avoid_collisions=False, label_size=10.0, label_color="teal")

    # Distant observers on right (watching perihelion transit) and left (watching aphelion transit)
    c.point(582.0, fy, color="crimson", r=5.0, avoid_collisions=False)
    multiline_label(c, 578.0, fy + 22.0, ["Observer 1", "(100 AU)", "Perihelion transit"], line_h=12.5, color="crimson", size=9.2, bold=True, anchor="middle")
    c.point(58.0, fy, color="teal", r=5.0, avoid_collisions=False)
    multiline_label(c, 64.0, fy + 22.0, ["Observer 2", "(100 AU)", "Aphelion transit"], line_h=12.5, color="teal", size=9.2, bold=True, anchor="middle")
    c.label(320.0, 366.0, "At 100 AU ≫ 0.387 AU, both observers see Mercury cross the 2R_{☉} solar diameter", color="muted", size=9.6, italic=True, anchor="middle")
    return c


def fr2019_q26_sol() -> GGBCanvas:
    """Solved true-focus Mercury orbit (e = 0.21) with exact tangent speeds v_p/v_a = r_a/r_p = 1.53."""
    c = GGBCanvas(width=920, height=456, theme="ggb_match", title="USAAAO 2019 Q26 Solution — Mercury Aphelion vs. Perihelion Transit Duration")
    c.label(270.0, 28.0, "Kepler's 2nd Law at Apsides: r_{p} v_{p} = r_{a} v_{a}  (e = 0.21)", color="black", size=12.0, bold=True, anchor="middle")

    a_px = 148.0
    e_val = 0.21
    fx, fy = 264.0 + a_px * e_val, 232.0
    orb = Orbit2D(c, fx=fx, fy=fy, a=a_px, e=e_val, omega_deg=0.0)
    orb.draw(stroke="blue", width=2.4)

    px, py = orb.periapsis()
    ax, ay = orb.apoapsis()
    # Semi-major axis & true focus offset c = ae
    c.dashed((ax - 36.0, fy), (px + 42.0, fy), color="muted", width=1.4, dash="5,4")
    # Parallel transit rays (2 R_sun chord) across Sun
    c.dashed((ax - 32.0, fy - 15.0), (px + 38.0, fy - 15.0), color="amber", width=1.2, dash="3,3")
    c.dashed((ax - 32.0, fy + 15.0), (px + 38.0, fy + 15.0), color="amber", width=1.2, dash="3,3")

    c.body(fx, fy, 15.0, kind="sun", label="Sun (focus)", label_offset=(-8, 30))
    c.point(px, py, color="crimson", r=5.6, avoid_collisions=False)
    c.point(ax, ay, color="teal", r=5.6, avoid_collisions=False)

    # Tangent velocity vectors with exact ratio v_p / v_a = (1+0.21)/(1-0.21) = 1.5316
    v_a_len = 56.0
    v_p_len = v_a_len * (1.21 / 0.79)  # 85.8 px
    c.vector((px, py), (px, py - v_p_len), color="crimson", width=2.6)
    c.vector((ax, ay), (ax, ay + v_a_len), color="teal", width=2.6)

    multiline_label(c, px + 10.0, py - v_p_len + 10.0, ["v_{p} (fast)", "short transit t_{p}"], line_h=12.5, color="crimson", size=9.6, bold=True, anchor="start")
    multiline_label(c, ax - 10.0, ay + v_a_len - 10.0, ["v_{a} (slow)", "long transit t_{a}"], line_h=12.5, color="teal", size=9.6, bold=True, anchor="end")

    # Distance brackets r_p and r_a
    c.vector((fx + 16.0, fy + 56.0), (px, fy + 56.0), color="crimson", width=1.6, double_arrow=True)
    c.label(0.5 * (fx + 16.0 + px), fy + 74.0, "r_{p} = 0.79 a", color="crimson", size=9.6, bold=True, anchor="middle")
    c.vector((ax, fy + 56.0), (fx - 16.0, fy + 56.0), color="teal", width=1.6, double_arrow=True)
    c.label(0.5 * (ax + fx - 16.0), fy + 74.0, "r_{a} = 1.21 a", color="teal", size=9.6, bold=True, anchor="middle")

    c.label(270.0, 412.0, "Chord = 2R_{☉} for both transits (100 AU ≫ a)  ⇒  t_{a} / t_{p} = v_{p} / v_{a} = 1.53", color="black", size=9.8, bold=True, anchor="middle")

    info_card(
        c, 536.0, 48.0, 356.0, "Apsidal Transit Duration",
        [
            ("Distant observer (100 AU):", "Parallel rays → chord = 2R_{☉}"),
            ("Transit duration:", "t ≈ 2R_{☉} / v  ∝  1 / v"),
            ("Angular momentum (K2):", "h = r_{p} v_{p} = r_{a} v_{a}"),
            ("Duration ratio t_{a} / t_{p}:", "v_{p}/v_{a} = r_{a}/r_{p} = (1+e)/(1−e)"),
            ("Substitute e = 0.21:", "1.21 / 0.79 = 1.53 : 1  (closest: 2:1)"),
            ("Answer:", "(b)  2:1"),
        ],
        row_h=52.0,
        eq_size=10.8,
    )
    return c


def fr2019_q28_sol() -> GGBCanvas:
    """Radiative-balance schematic for Arrokoth (2014 MU69, 44.58 AU): subsolar 58.9 K vs global 41.7 K."""
    c = GGBCanvas(width=920, height=456, theme="ggb_match", title="USAAAO 2019 Q28 Solution — Maximum Subsolar Temperature of 2014 MU69 (Arrokoth)")
    c.label(270.0, 28.0, "Local Subsolar Radiative Balance vs. Global Isothermal Averaging", color="black", size=11.8, bold=True, anchor="middle")

    # Top panel: Subsolar maximum temperature (local balance: σT_max^4 = F_sun)
    draw_box(c, 34.0, 48.0, 482.0, 184.0)
    c.label(275.0, 68.0, "Case 1 (Asked): Subsolar Point — No Lateral Redistribution", color="crimson", size=10.6, bold=True, anchor="middle")
    sx, sy, rs = 266.0, 146.0, 56.0
    for dy in [-34, 0, 34]:
        c.vector((62.0, sy + dy), (sx - rs - 16.0, sy + dy), color="amber", width=2.2)
    c.label(116.0, sy - 46.0, "Solar flux  F_{☉}(44.58 AU)", color="amber", size=9.6, bold=True, anchor="middle")
    c.circle(sx, sy, rs, stroke="ink", fill="plane_fill", fill_opacity=0.65, width=2.1)
    # Highlight subsolar hot patch on left limb
    ts = np.linspace(math.pi - 0.36, math.pi + 0.36, 30)
    patch = [(sx + rs * math.cos(t), sy - rs * math.sin(t)) for t in ts]
    c.polyline(patch, stroke="crimson", width=6.0)
    c.vector((sx - rs - 4.0, sy - 14.0), (sx - rs - 42.0, sy - 30.0), color="crimson", width=2.0)
    c.vector((sx - rs - 4.0, sy + 14.0), (sx - rs - 42.0, sy + 30.0), color="crimson", width=2.0)
    multiline_label(c, sx + rs + 18.0, sy - 18.0, ["Local balance (A = 0):", "σ T_{max}^{4} = F_{☉}(a)", "T_{max} = 58.9 K"], line_h=15.0, color="crimson", size=10.2, bold=True, anchor="start")

    # Bottom panel: Global isothermal equilibrium (4pi R^2 emission -> factor 4^(-1/4))
    draw_box(c, 34.0, 248.0, 482.0, 184.0)
    c.label(275.0, 268.0, "Comparison (Distractor a): Fast-Rotator Global Isothermal Average", color="blue", size=10.6, bold=True, anchor="middle")
    gy = 346.0
    for dy in [-34, 0, 34]:
        c.vector((62.0, gy + dy), (sx - rs - 16.0, gy + dy), color="amber", width=2.0)
    c.circle(sx, gy, rs, stroke="blue", fill="sky", fill_opacity=0.22, width=2.1)
    # Isotropic re-emission arrows around all 4pi
    for deg in [0, 45, 90, 135, 180, 225, 270, 315]:
        a = math.radians(deg)
        c.vector(
            (sx + (rs + 2.0) * math.cos(a), gy - (rs + 2.0) * math.sin(a)),
            (sx + (rs + 20.0) * math.cos(a), gy - (rs + 20.0) * math.sin(a)),
            color="blue", width=1.4,
        )
    multiline_label(c, sx + rs + 28.0, gy - 18.0, ["4πR^{2} vs πR^{2} cross-section:", "σ T_{eq}^{4} = F_{☉}(a) / 4", "T_{eq} = T_{max} / √2 = 41.7 K"], line_h=15.0, color="blue", size=10.0, bold=True, anchor="start")

    info_card(
        c, 536.0, 48.0, 356.0, "Arrokoth Subsolar Temp.",
        [
            ("Semi-major axis & albedo:", "a = 44.58 AU = 6.669×10^{12} m,  A = 0"),
            ("Subsolar flux balance:", "σ T_{max}^{4} = σ T_{☉}^{4} (R_{☉} / a)^{2}"),
            ("Subsolar formula:", "T_{max} = T_{☉} √(R_{☉} / a)"),
            ("Evaluate (T_{☉} = 5,772 K):", "5772 √(6.957×10^{8} / 6.669×10^{12})"),
            ("Maximum temperature:", "T_{max} = 58.95 K ≈ 58.9 K"),
            ("Answer:", "(b)  58.9 Kelvin"),
        ],
        row_h=52.0,
        eq_size=10.6,
    )
    return c


def fr2019_q29_sol() -> GGBCanvas:
    """Hydrostatic shell schematic + exact parabolic pressure profile P(r) = P_c(1 - (r/R)^2) for HD 209458b."""
    c = GGBCanvas(width=920, height=468, theme="ggb_match", title="USAAAO 2019 Q29 Solution — Central Hydrostatic Pressure of HD 209458b")

    # Top panel: Hydrostatic shell force balance
    draw_box(c, 42.0, 22.0, 474.0, 142.0)
    c.label(279.0, 42.0, "Uniform-Density Self-Gravitating Sphere: dP/dr = −G M(r) ρ / r^{2}", color="black", size=10.6, bold=True, anchor="middle")
    sx, sy = 166.0, 104.0
    c.circle(sx, sy, 48.0, stroke="blue", fill="sky", fill_opacity=0.14, width=2.0)
    c.circle(sx, sy, 28.0, stroke="teal", fill="teal", fill_opacity=0.16, width=1.8, dash="4,3")
    c.point(sx, sy, color="black", r=3.2, avoid_collisions=False)
    c.vector((sx + 28.0, sy), (sx + 10.0, sy), color="crimson", width=2.0)
    c.vector((sx + 28.0, sy - 10.0), (sx + 46.0, sy - 10.0), color="teal", width=2.0)
    multiline_label(c, 236.0, 74.0, [
        "Enclosed mass: M(r) = (4/3)π r^{3} ρ",
        "Inward gravity balanced by −dP/dr",
        "Integrate from r = R (P = 0) to r = 0:",
        "P_{c} = 3 G M^{2} / (8π R^{4}) = 1.58 × 10^{6} bar",
    ], line_h=16.5, color="black", size=9.6, anchor="start")

    # Bottom plot: Exact parabolic pressure profile P(r) in Mbar (10^6 bar)
    p = Plot2D(
        c,
        rect=(78.0, 198.0, 438.0, 210.0),
        xlim=(0.0, 1.05), ylim=(0.0, 1.85),
        xlabel="Fractional Radius  r / R",
        ylabel="Pressure  P(r)  (10^{6} bar)",
        title="Radial Hydrostatic Pressure Profile: P(r) = P_{c}(1 − r^{2}/R^{2})",
        xticks=[0.0, 0.25, 0.50, 0.75, 1.0],
        yticks=[0.0, 0.5, 1.0, 1.58],
    )
    rr = np.linspace(0.0, 1.0, 220)
    P_c = 1.582  # in 10^6 bar
    pr = P_c * (1.0 - rr ** 2)
    p.fill_between(rr, pr, 0.0, fill="blue", fill_opacity=0.14)
    p.curve(rr, pr, color="blue", width=2.7)
    p.hline(P_c, color="crimson", dash="4,3", width=1.3)
    p.marker(0.0, P_c, color="crimson", r=5.4)
    p.marker(1.0, 0.0, color="teal", r=4.6)
    c.label(*p.pt(0.08, P_c + 0.09), "Center: P_{c} = 1.58 × 10^{6} bar  (~10^{6} bars)", color="crimson", size=9.5, bold=True, anchor="start")
    c.label(*p.pt(0.96, 0.24), "Surface (P = 0)", color="teal", size=9.2, bold=True, anchor="end")

    info_card(
        c, 536.0, 46.0, 356.0, "HD 209458b Core Pressure",
        [
            ("Planet mass & radius:", "M = 0.69 M_{J} = 1.311×10^{27} kg"),
            ("Inflated Hot Jupiter R:", "R = 1.38 R_{J} = 9.646×10^{7} m"),
            ("Uniform-density integral:", "P_{c} = 3 G M^{2} / (8π R^{4})"),
            ("Pressure in Pascals:", "P_{c} = 1.58 × 10^{11} Pa"),
            ("Convert (1 bar = 10^{5} Pa):", "P_{c} = 1.58 × 10^{6} bars ≈ 10^{6} bars"),
            ("Answer:", "(b)  10^{6} bars"),
        ],
        row_h=52.0,
        eq_size=10.8,
    )
    return c


# ===========================================================================
# USAAAO 2020 FIRST ROUND — 19 SVGs (5 _desc + 14 _sol across 14 entries)
# ===========================================================================


def fr2020_q1_sol() -> GGBCanvas:
    """Exact log-log Planck spectra comparing 6000 K Sun (0.48 μm) vs 310 K Human (9.35 ≈ 10 μm)."""
    c = GGBCanvas(width=920, height=468, theme="ggb_match", title="USAAAO 2020 Q1 Solution — Blackbody Peak Wavelength of a Human Body")
    p = Plot2D(
        c,
        rect=(82.0, 56.0, 438.0, 342.0),
        xlim=(-0.85, 2.25), ylim=(4.0, 14.8),
        xlabel="log_{10}(λ / μm)   [0.1 μm ←  λ  → 100 μm]",
        ylabel="log_{10}(B_{λ}  [W m^{−2} sr^{−1} m^{−1}])",
        title="Planck Blackbody Comparison: Sun (6,000 K) vs. Human (310 K)",
        xticks=[-0.5, 0.0, 0.5, 1.0, 1.5, 2.0],
        yticks=[4, 6, 8, 10, 12, 14],
    )
    # Visible band shading 0.4–0.7 μm -> log10 in [-0.398, -0.155]
    vx0, vy1 = p.pt(math.log10(0.40), 14.6)
    vx1, vy0 = p.pt(math.log10(0.70), 4.0)
    c.polygon([(vx0, vy0), (vx1, vy0), (vx1, vy1), (vx0, vy1)], stroke="none", fill="gold_fill", fill_opacity=0.38, layer="fills")
    c.label(0.5 * (vx0 + vx1), vy1 + 14.0, "Visible", color="amber", size=8.8, bold=True, anchor="middle")

    log_lam_um = np.linspace(-0.82, 2.22, 480)
    lam_m = (10.0 ** log_lam_um) * 1e-6
    b_sun = np.log10(planck_lambda_si(lam_m, 6000.0))
    b_hum = np.log10(planck_lambda_si(lam_m, 310.0))

    ms = b_sun >= 4.0
    mh = b_hum >= 4.0
    p.curve(log_lam_um[ms], b_sun[ms], color="amber", width=2.6)
    p.curve(log_lam_um[mh], b_hum[mh], color="crimson", width=2.6)

    # Exact Wien peaks
    x_sun = math.log10(2897.8 / 6000.0)  # -0.316 (0.483 μm)
    y_sun = float(np.log10(planck_lambda_si(np.array([2.8978e-3 / 6000.0]), 6000.0)[0]))
    x_hum = math.log10(2897.8 / 310.0)   # +0.971 (9.35 μm)
    y_hum = float(np.log10(planck_lambda_si(np.array([2.8978e-3 / 310.0]), 310.0)[0]))

    p.vline(x_sun, color="amber", dash="3,3", width=1.3)
    p.vline(x_hum, color="crimson", dash="3,3", width=1.4)
    p.marker(x_sun, y_sun, color="amber", r=5.0)
    p.marker(x_hum, y_hum, color="crimson", r=5.2)

    c.label(*p.pt(x_sun + 0.14, y_sun + 0.15), "Sun (6,000 K): 0.48 μm", color="amber", size=9.4, bold=True, anchor="start")
    multiline_label(c, *p.pt(x_hum + 0.12, y_hum + 1.05), ["Human (310 K)", "λ_{max} = 9.35 μm ≈ 10 μm", "(Mid-IR)"], line_h=12.5, color="crimson", size=9.4, bold=True, anchor="start")

    # 20x wavelength shift arrow
    c.vector(p.pt(x_sun, 11.2), p.pt(x_hum, 11.2), color="blue", width=2.0)
    c.label(*p.pt(0.5 * (x_sun + x_hum), 11.55), "≈ 20× longer λ_{max}", color="blue", size=9.6, bold=True, anchor="middle")

    info_card(
        c, 542.0, 48.0, 350.0, "Human Thermal Peak",
        [
            ("Wien's Displacement Law:", "λ_{max} = b / T,   b = 2.898 × 10^{−3} m·K"),
            ("Solar benchmark:", "T_{☉} = 6,000 K  →  λ_{max} ≈ 0.5 μm"),
            ("Human temperature:", "T_{human} ≈ 310 K  (≈ T_{☉} / 20)"),
            ("Direct calculation:", "λ_{max} = 2.898×10^{−3} / 310 = 9.35 μm"),
            ("Scaling check:", "20 × 0.5 μm = 10 μm  (Mid-Infrared)"),
            ("Answer:", "(b)  10 μm"),
        ],
        row_h=52.0,
        eq_size=10.8,
    )
    return c


def fr2020_q2_3_sol() -> GGBCanvas:
    """Sun–Jupiter barycentric reflex orbit + exact 11.86 yr RV & H-alpha Doppler shift curve."""
    c = GGBCanvas(width=920, height=484, theme="ggb_match", title="USAAAO 2020 Q2–3 Solution — Solar Reflex Speed from Jupiter & H-α Shift")

    # Top panel: Barycentric reflex orbit
    draw_box(c, 42.0, 22.0, 474.0, 144.0)
    c.label(279.0, 42.0, "Sun–Jupiter Edge-On Reflex Orbit (a_{J} = 5.2 AU, P = 11.86 yr)", color="black", size=10.6, bold=True, anchor="middle")
    bx, by = 266.0, 104.0
    c.ellipse(bx, by, 134.0, 24.0, stroke="blue", width=1.8, dash="5,3")
    c.ellipse(bx, by, 26.0, 6.5, stroke="crimson", width=2.0)
    c.point(bx, by, label="COM", color="black", r=3.5, offset=(0, 20), avoid_collisions=False, label_size=9.2)
    c.body(bx - 26.0, by, 11.5, kind="sun")
    multiline_label(c, bx - 44.0, by - 26.0, ["Sun", "v_{☉} = 12.5 m/s"], line_h=12.0, color="amber", size=9.2, bold=True, anchor="end")
    c.point(bx + 134.0, by, color="blue", r=5.6, avoid_collisions=False)
    multiline_label(c, bx + 134.0, by - 34.0, ["Jupiter (5.2 AU)", "v_{J} = 13.06 km/s"], line_h=12.0, color="blue", size=9.2, bold=True, anchor="middle")
    c.vector((bx - 26.0, by + 16.0), (bx - 26.0, by + 44.0), color="crimson", width=2.2)
    c.label(bx - 36.0, by + 38.0, "toward α Cen", color="crimson", size=9.0, bold=True, anchor="end")
    c.vector((454.0, 150.0), (454.0, 122.0), color="teal", width=1.9)
    c.label(454.0, 160.0, "α Centauri", color="teal", size=9.0, bold=True, anchor="middle")

    # Bottom plot: Exact sinusoid showing v_sun (m/s) and H-α Doppler shift Δλ = ±2.73×10^-5 nm
    p = Plot2D(
        c,
        rect=(78.0, 200.0, 438.0, 214.0),
        xlim=(0.0, 18.0), ylim=(-16.5, 16.5),
        xlabel="Time  t (years)",
        ylabel="Solar Radial Velocity  v_{☉} (m/s)",
        title="Periodic Solar RV & H-α Shift (λ_{0} = 656.281 nm)",
        xticks=[0.0, 5.93, 11.86, 17.79],
        yticks=[-12.5, 0.0, 12.5],
    )
    P_yr = 11.86
    K = 12.48
    t = np.linspace(0.0, 18.0, 400)
    vr = K * np.sin(2.0 * math.pi * t / P_yr)
    p.hline(0.0, color="muted", dash="none", width=1.2)
    p.hline(K, color="crimson", dash="4,4", width=1.2)
    p.hline(-K, color="blue", dash="4,4", width=1.2)
    p.curve(t, vr, color="crimson", width=2.6)
    p.vline(P_yr, color="teal", dash="3,3", width=1.3)
    p.marker(0.25 * P_yr, K, color="crimson", r=4.8)
    p.marker(0.75 * P_yr, -K, color="blue", r=4.8)
    c.label(*p.pt(0.25 * P_yr + 0.5, K + 1.8), "+12.5 m/s  (Δλ = +2.73×10^{−5} nm)", color="crimson", size=9.2, bold=True, anchor="start")
    c.label(*p.pt(0.75 * P_yr - 0.5, -K - 2.4), "−12.5 m/s  (Δλ = −2.73×10^{−5} nm)", color="blue", size=9.2, bold=True, anchor="end")
    c.label(*p.pt(P_yr + 0.4, 5.0), "P = 11.86 yr", color="teal", size=9.2, bold=True, anchor="start")

    info_card(
        c, 536.0, 48.0, 356.0, "Sun–Jupiter Doppler Shift",
        [
            ("Jupiter orbital speed:", "v_{J} = √(GM_{☉} / 5.2 AU) = 13,062 m/s"),
            ("Momentum conservation:", "M_{☉} v_{☉} = M_{J} v_{J}"),
            ("Q2 Solar reflex speed:", "v_{☉} = 13,062 (1.9×10^{27}/1.989×10^{30}) = 12.5 m/s"),
            ("Non-relativistic Doppler:", "Δλ = λ_{0} (v_{☉} / c)"),
            ("Q3 H-α shift amplitude:", "656.281 (12.48 / 2.998×10^{8}) = 2.73×10^{−5} nm"),
            ("Answers:", "Q2: (b) 12 m/s   |   Q3: (a) 2.7×10^{−5} nm"),
        ],
        row_h=54.0,
        eq_size=10.4,
    )
    return c


def fr2020_q5_desc() -> GGBCanvas:
    """Neutral precession circle around NEP showing Polaris & future North Star A separated by 26°11'."""
    c = GGBCanvas(width=640, height=390, theme="ggb_match", title="USAAAO 2020 Q5 Setup — Axial Precession Circle of the North Celestial Pole")
    c.label(320.0, 28.0, "Precession Path of Earth's North Celestial Pole (Period = 26,000 yr)", color="black", size=11.6, bold=True, anchor="middle")

    cx, cy, r = 320.0, 212.0, 126.0
    c.circle(cx, cy, r, stroke="blue", fill="plane_fill", fill_opacity=0.14, width=2.2, dash="6,4")
    c.point(cx, cy, label="NEP", color="black", r=4.4, offset=(0, 18), anchor="middle", avoid_collisions=False, label_size=10.8)

    # Polaris at angle 135° (upper left) and Star A at 135° - 69.42° = 65.58° (upper right)
    a1 = math.radians(128.0)
    a2 = math.radians(128.0 - 69.42)
    p_pol = (cx + r * math.cos(a1), cy - r * math.sin(a1))
    p_a = (cx + r * math.cos(a2), cy - r * math.sin(a2))

    # Precession direction arrow along top arc
    ts = np.linspace(a1, a2, 50)
    arc_top = [(cx + r * math.cos(t), cy - r * math.sin(t)) for t in ts]
    c.polyline(arc_top, stroke="crimson", width=2.6, arrow_end=True)

    # Great-circle chord separation label (c = 26°11')
    c.dashed(p_pol, p_a, color="teal", width=2.0, dash="5,3")
    c.label(0.5 * (p_pol[0] + p_a[0]) + 4.0, 0.5 * (p_pol[1] + p_a[1]) + 18.0, "26°11' separation", color="teal", size=10.0, bold=True, anchor="middle")

    c.point(*p_pol, label="Polaris (Today)", color="blue", r=5.4, offset=(-14, -8), anchor="end", avoid_collisions=False, label_size=10.5, label_color="blue")
    c.point(*p_a, label="Star A (Future NCP)", color="crimson", r=5.4, offset=(14, -8), anchor="start", avoid_collisions=False, label_size=10.5, label_color="crimson")

    # Radius ε label on lower-left
    a_rad = math.radians(215.0)
    c.segment((cx, cy), (cx + r * math.cos(a_rad), cy - r * math.sin(a_rad)), color="muted", width=1.6)
    c.label(cx - 56.0, cy + 54.0, "ε = 23.44°", color="muted", size=10.0, bold=True, anchor="end")
    c.label(320.0, 366.0, "How many years until Earth's precessing North Pole reaches Star A?", color="muted", size=9.8, italic=True, anchor="middle")
    return c


def fr2020_q5_sol() -> GGBCanvas:
    """Solved 3D spherical precession cap (Sphere3D) with exact isosceles spherical triangle NEP–Polaris–Star A."""
    c = GGBCanvas(width=920, height=462, theme="ggb_match", title="USAAAO 2020 Q5 Solution — Precession Epoch via Spherical Trigonometry")
    c.label(268.0, 28.0, "Isosceles Spherical Triangle on the Precession Cone (ε = 23.44°)", color="black", size=11.8, bold=True, anchor="middle")

    # View from high northern ecliptic latitude so precession circle & spherical triangle fill the globe clearly
    sp = Sphere3D(c, cx=268.0, cy=246.0, radius=176.0, az_deg=-25.0, el_deg=54.0)
    sp.draw_outline(stroke="ink", fill="plane_fill", width=2.2, fill_opacity=0.07)

    # Ecliptic plane & precession small circle of exact angular radius eps = 23.44° around NEP = [0, 0, 1]
    eps = math.radians(23.44)
    nep = np.array([0.0, 0.0, 1.0])
    # Draw exaggerated visual angular radius 36°? NO — NEVER fake! Let's zoom in slightly or draw exact 23.44° on a 180px sphere:
    # At eps = 23.44°, sin(23.44°) = 0.398 -> radius = 70 px, super clear AND 100% mathematically exact!
    # Also draw 60° ecliptic latitude parallel & ecliptic equator for 3D depth!
    sp.draw_great_circle([0, 0, 1], color="muted", front_width=1.4, back_width=1.0, back_dash="4,4")
    ts = np.linspace(0.0, 2.0 * math.pi, 180)
    prec_pts = np.array([[math.sin(eps) * math.cos(t), math.sin(eps) * math.sin(t), math.cos(eps)] for t in ts])
    sp.draw_curve_3d(prec_pts, color="blue", front_width=2.2, back_width=1.6, back_dash="5,4")

    # Exact spherical triangle vertices (γ = 69.42°)
    gamma = math.radians(69.422)
    phi0 = math.radians(-115.0)
    phi1 = phi0 + gamma
    pol = np.array([math.sin(eps) * math.cos(phi0), math.sin(eps) * math.sin(phi0), math.cos(eps)])
    star_a = np.array([math.sin(eps) * math.cos(phi1), math.sin(eps) * math.sin(phi1), math.cos(eps)])
    mid_arc = pol + star_a
    mid_arc /= np.linalg.norm(mid_arc)

    sp.draw_geodesic_arc(nep, pol, color="blue", front_width=2.8)
    sp.draw_geodesic_arc(nep, star_a, color="blue", front_width=2.8)
    sp.draw_geodesic_arc(pol, star_a, color="crimson", front_width=2.8)
    sp.draw_geodesic_arc(nep, mid_arc, color="teal", front_width=2.0)

    # Points & labels
    nx, ny = sp.point_3d(nep, label="NEP", color="black", r=4.8, offset=(0, -16), anchor="middle", avoid_collisions=False, label_size=11.0)
    px, py = sp.point_3d(pol, color="blue", r=5.4, avoid_collisions=False)
    ax, ay = sp.point_3d(star_a, color="crimson", r=5.4, avoid_collisions=False)
    mx, my = sp.point_3d(mid_arc, color="teal", r=3.8, avoid_collisions=False)

    multiline_label(c, px - 14.0, py + 8.0, ["Polaris", "(current NCP)"], line_h=12.0, color="blue", size=9.6, bold=True, anchor="end")
    multiline_label(c, ax + 14.0, ay + 8.0, ["Star A", "(future NCP)"], line_h=12.0, color="crimson", size=9.6, bold=True, anchor="start")
    c.label(mx, my + 26.0, "c = 26°11'  (c/2 = 13.09°)", color="crimson", size=9.6, bold=True, anchor="middle")

    # Side labels ε = 23.44° and angle γ = 69.42°
    m_left = 0.5 * (nep + pol); m_left /= np.linalg.norm(m_left)
    lx, ly, _ = sp.project(m_left)
    c.label(lx - 14.0, ly - 6.0, "ε = 23.44°", color="blue", size=9.2, bold=True, anchor="end")
    m_right = 0.5 * (nep + star_a); m_right /= np.linalg.norm(m_right)
    rx, ry, _ = sp.project(m_right)
    c.label(rx + 26.0, ry - 12.0, "ε = 23.44°", color="blue", size=9.2, bold=True, anchor="start")

    # Label γ cleanly near NEP bisector
    c.label(nx + 4.0, ny + 28.0, "γ = 69.42°", color="teal", size=9.6, bold=True, anchor="middle")
    c.label(268.0, 442.0, "Right spherical half-triangle at M:  sin(γ/2) = sin(c/2) / sin(ε)", color="teal", size=9.6, bold=True, anchor="middle")

    info_card(
        c, 536.0, 48.0, 356.0, "Precession Spherical Triangle",
        [
            ("Precession cone radius:", "a = b = ε = 23.44°  (around NEP)"),
            ("Great-circle separation:", "c = 26°11' = 26.183°  (c/2 = 13.092°)"),
            ("Bisected right triangle:", "sin(γ/2) = sin(13.092°) / sin(23.44°)"),
            ("Precession azimuth γ:", "γ/2 = 34.71°  ⇒  γ = 69.42°"),
            ("Time to reach Star A:", "t = (69.42°/360°) × 26,000 = 5,014 yr"),
            ("Answer:", "(d)  5,000 years"),
        ],
        row_h=52.0,
        eq_size=10.8,
    )
    return c


def fr2020_q6_desc() -> GGBCanvas:
    """Neutral 3D symmetric tripod supporting a 13 kg telescope with 30° between any two legs."""
    c = GGBCanvas(width=640, height=390, theme="ggb_match", title="USAAAO 2020 Q6 Setup — Symmetric 3-Leg Telescope Tripod")
    c.label(320.0, 28.0, "Symmetric Tripod Supporting a 13 kg Telescope (30° Between Legs)", color="black", size=11.6, bold=True, anchor="middle")

    # Exact 3D projection of symmetric tripod (theta = 17.39° from vertical -> slightly wider visual cone 26°? NO, use exact 17.39° with generous leg length L = 240 px so legs are 72 px apart!)
    L = 240.0
    th = math.acos(math.sqrt((math.sqrt(3.0) + 1.0) / 3.0))  # 17.391° exact!
    ax, ay = 320.0, 96.0  # Apex
    # Orthographic projection with camera elevation 20°, azimuth -18°
    az = math.radians(-18.0)
    el = math.radians(20.0)
    def proj(x: float, y: float, z: float) -> tuple[float, float]:
        xr = x * math.cos(az) - y * math.sin(az)
        yr = x * math.sin(az) + y * math.cos(az)
        u = ax + xr
        v = ay - (z * math.cos(el) - yr * math.sin(el))
        return (u, v)

    # Foot positions on ground z = -L cos(th)
    r_base = L * math.sin(th)
    z_base = -L * math.cos(th)
    feet = []
    for deg in [0.0, 120.0, 240.0]:
        a = math.radians(deg)
        feet.append(proj(r_base * math.cos(a), r_base * math.sin(a), z_base))

    # Ground base triangle & ellipse
    c.polygon(feet, stroke="muted", fill="plane_fill", fill_opacity=0.35, width=1.4, dash="5,4", layer="fills")
    # Legs (back leg first, then two front legs)
    c.segment((ax, ay), feet[1], color="muted", width=2.4, dash="5,3")
    c.segment((ax, ay), feet[0], color="ink", width=3.0)
    c.segment((ax, ay), feet[2], color="ink", width=3.0)
    for idx, ft in enumerate(feet, 1):
        c.point(ft[0], ft[1], label=f"Leg {idx}", color="ink", r=4.4, offset=(16 if idx == 1 else (-16 if idx == 3 else 18), 10), avoid_collisions=False, label_size=9.8)

    # Simple telescope mount + tube silhouette at apex
    c.polygon([(ax - 44.0, ay - 20.0), (ax + 44.0, ay - 36.0), (ax + 48.0, ay - 16.0), (ax - 40.0, ay)], stroke="blue", fill="sky", fill_opacity=0.35, width=2.0, layer="main")
    c.point(ax, ay, color="crimson", r=5.4, avoid_collisions=False)
    c.label(ax + 62.0, ay - 24.0, "Telescope (m = 13 kg)", color="blue", size=10.4, bold=True, anchor="start")

    # Angle marker 30° between front two legs (feet[2] and feet[0])
    ang0 = math.degrees(math.atan2(-(feet[0][1] - ay), feet[0][0] - ax))
    ang2 = math.degrees(math.atan2(-(feet[2][1] - ay), feet[2][0] - ax))
    ux, uy = draw_angle_wedge(c, ax, ay, 72.0, ang2, ang0, color="crimson", fill_opacity=0.20)
    c.label(ax + ux * 96.0, ay + uy * 96.0 + 4.0, "α = 30°", color="crimson", size=10.6, bold=True, anchor="middle")
    c.label(320.0, 368.0, "All three legs are symmetric with 30° between each adjacent pair (F = ?)", color="muted", size=9.8, italic=True, anchor="middle")
    return c


def fr2020_q6_sol() -> GGBCanvas:
    """Solved 3D symmetric tripod cone (exact cos θ = 0.9543, θ = 17.39°) + vertical static equilibrium."""
    c = GGBCanvas(width=920, height=462, theme="ggb_match", title="USAAAO 2020 Q6 Solution — Force on Each Leg of a Telescope Tripod")
    c.label(268.0, 28.0, "3D Unit-Vector Cone (120° Azimuth) & Vertical Equilibrium", color="black", size=11.8, bold=True, anchor="middle")

    L = 248.0
    th = math.acos(math.sqrt((math.sqrt(3.0) + 1.0) / 3.0))  # 17.391° exact!
    ax, ay = 194.0, 86.0
    az = math.radians(-22.0)
    el = math.radians(18.0)
    def proj(x: float, y: float, z: float) -> tuple[float, float]:
        xr = x * math.cos(az) - y * math.sin(az)
        yr = x * math.sin(az) + y * math.cos(az)
        return (ax + xr, ay - (z * math.cos(el) - yr * math.sin(el)))

    r_base = L * math.sin(th)
    z_base = -L * math.cos(th)
    center_base = proj(0.0, 0.0, z_base)
    feet = [proj(r_base * math.cos(math.radians(d)), r_base * math.sin(math.radians(d)), z_base) for d in (0.0, 120.0, 240.0)]

    # Base equilateral triangle & vertical axis
    c.polygon(feet, stroke="teal", fill="teal", fill_opacity=0.10, width=1.6, dash="5,4", layer="fills")
    c.dashed((ax, ay), center_base, color="blue", width=1.9, dash="5,4")
    c.point(*center_base, color="blue", r=3.6, avoid_collisions=False)

    # Legs + reaction force vectors along legs
    c.segment((ax, ay), feet[1], color="muted", width=2.0, dash="5,3")
    c.segment((ax, ay), feet[0], color="ink", width=2.6)
    c.segment((ax, ay), feet[2], color="ink", width=2.6)

    # Force vectors: downward mg and upward leg reaction F along leg 1
    c.vector((ax, ay), (ax, ay + 82.0), color="crimson", width=2.8)
    c.label(ax - 10.0, ay + 64.0, "mg = 127.4 N", color="crimson", size=9.8, bold=True, anchor="end")
    # Axial compression arrow F along leg 0
    u0 = (feet[0][0] - ax, feet[0][1] - ay)
    norm0 = math.hypot(*u0)
    p_mid = (ax + 0.56 * u0[0], ay + 0.56 * u0[1])
    c.vector(p_mid, (p_mid[0] - 52.0 * u0[0] / norm0, p_mid[1] - 52.0 * u0[1] / norm0), color="teal", width=2.6)
    c.label(p_mid[0] + 10.0, p_mid[1] - 8.0, "F = 44.5 N", color="teal", size=9.8, bold=True, anchor="start")

    # Angle θ between vertical axis and leg 0
    ang_v = math.degrees(math.atan2(-(center_base[1] - ay), center_base[0] - ax))
    ang_0 = math.degrees(math.atan2(-(feet[0][1] - ay), feet[0][0] - ax))
    ux, uy = draw_angle_wedge(c, ax, ay, 118.0, ang_v, ang_0, color="blue", fill_opacity=0.18)
    c.label(ax + ux * 144.0 + 12.0, ay + uy * 144.0 + 2.0, "θ = 17.4°", color="blue", size=9.6, bold=True, anchor="start")

    # Points
    c.point(ax, ay, color="black", r=5.0, avoid_collisions=False)
    for idx, ft in enumerate(feet, 1):
        c.point(ft[0], ft[1], color="ink", r=4.2, avoid_collisions=False)

    # Top-view azimuth symmetry inset on middle-right
    draw_box(c, 354.0, 74.0, 162.0, 180.0)
    c.label(435.0, 94.0, "Top View (120° Azimuth)", color="black", size=9.8, bold=True, anchor="middle")
    tx, ty, tr = 435.0, 174.0, 48.0
    c.circle(tx, ty, tr, stroke="blue", width=1.6, dash="4,3")
    pts_top = [(tx + tr * math.cos(math.radians(d)), ty - tr * math.sin(math.radians(d))) for d in (90.0, 210.0, 330.0)]
    c.polygon(pts_top, stroke="teal", fill="teal", fill_opacity=0.10, width=1.6, layer="fills")
    for idx, pt in enumerate(pts_top, 1):
        c.segment((tx, ty), pt, color="ink", width=1.8)
        c.point(pt[0], pt[1], color="crimson", r=4.0, avoid_collisions=False)
    c.label(tx + 18.0, ty - 14.0, "120°", color="teal", size=9.4, bold=True, anchor="start")
    c.label(435.0, 240.0, "u_{1} · u_{2} = cos 30°", color="black", size=9.2, bold=True, anchor="middle")

    c.label(268.0, 434.0, "3 F cos θ = mg   ⇒   F = 127.4 / (3 × 0.9543) = 44.50 N", color="black", size=9.8, bold=True, anchor="middle")

    info_card(
        c, 536.0, 48.0, 356.0, "Symmetric Tripod Statics",
        [
            ("Unit vectors (120° apart):", "u_{1}·u_{2} = cos^{2}θ + sin^{2}θ cos 120°"),
            ("Set dot product = cos 30°:", "(3/2) cos^{2}θ − 1/2 = √3 / 2"),
            ("Solve for cos θ:", "cos^{2}θ = (√3 + 1)/3 = 0.9107"),
            ("Angle from vertical:", "cos θ = 0.9543   (θ = 17.39°)"),
            ("Vertical force balance:", "F = mg / (3 cos θ) = 127.4 / 2.863 = 44.5 N"),
            ("Answer:", "(b)  44.5 N"),
        ],
        row_h=52.0,
        eq_size=10.6,
    )
    return c


def fr2020_q7_sol() -> GGBCanvas:
    """Exact 3D celestial sphere (Sphere3D) for Capella from Boston at Vernal Equinox midnight (h = +23.1°)."""
    c = GGBCanvas(width=920, height=462, theme="ggb_match", title="USAAAO 2020 Q7 Solution — Altitude of Capella from Boston at Vernal Equinox Midnight")
    c.label(268.0, 28.0, "Boston Celestial Sphere (φ = 42.36° N, LST = 12h 00m, H = +100.5° W)", color="black", size=11.4, bold=True, anchor="middle")

    # Azimuth rotated so the Western sky (Capella at H = +100.45° W) faces the front cleanly!
    sp = Sphere3D(c, cx=268.0, cy=246.0, radius=176.0, az_deg=38.0, el_deg=22.0)
    sp.draw_outline(stroke="ink", fill="plane_fill", width=2.2, fill_opacity=0.06)
    sp.draw_great_circle([0, 0, 1], color="ink", front_width=2.2, back_width=1.5, fill="plane_fill", fill_opacity=0.28)

    phi_deg, dec_deg, ha_deg = 42.3601, 46.0166, 100.447
    z_vec = np.array([0.0, 0.0, 1.0])
    ncp_vec = np.array([0.0, math.cos(math.radians(phi_deg)), math.sin(math.radians(phi_deg))])
    cap_vec = eq_to_enu(phi_deg, dec_deg, ha_deg)
    foot_vec = np.array([cap_vec[0], cap_vec[1], 0.0])
    foot_vec /= np.linalg.norm(foot_vec)

    sp.draw_great_circle(ncp_vec, color="muted", front_width=1.5, back_width=1.2, back_dash="4,4")
    sp.draw_great_circle([1, 0, 0], color="muted", front_width=1.3, back_width=1.0, back_dash="4,4")

    # Spherical triangle Z - NCP - Capella + altitude arc
    sp.draw_geodesic_arc(z_vec, ncp_vec, color="blue", front_width=2.8)
    sp.draw_geodesic_arc(ncp_vec, cap_vec, color="teal", front_width=2.8)
    sp.draw_geodesic_arc(z_vec, cap_vec, color="crimson", front_width=2.8)
    sp.draw_geodesic_arc(foot_vec, cap_vec, color="amber", front_width=2.6)

    # Cardinals
    sp.point_3d([0, 1, 0], label="N", color="black", r=3.6, offset=(-16, -4), avoid_collisions=False, label_size=11.0)
    sp.point_3d([0, -1, 0], label="S", color="black", r=3.6, offset=(16, 12), avoid_collisions=False, label_size=11.0)
    sp.point_3d([1, 0, 0], label="E", color="black", r=3.6, offset=(16, -6), avoid_collisions=False, label_size=11.0)
    sp.point_3d([-1, 0, 0], label="W", color="black", r=3.6, offset=(-16, 14), avoid_collisions=False, label_size=11.0)

    # Vertices
    sp.point_3d(z_vec, label="Z", color="black", r=4.6, offset=(14, -12), avoid_collisions=False, label_size=11.5)
    sp.point_3d(ncp_vec, label="NCP", color="blue", r=4.8, offset=(-14, -10), avoid_collisions=False, label_size=11.0, label_color="blue")
    cx_s, cy_s = sp.point_3d(cap_vec, color="crimson", r=5.8, avoid_collisions=False)
    c.label(cx_s - 12.0, cy_s - 10.0, "Capella", color="crimson", size=10.8, bold=True, anchor="end")
    sp.point_3d(foot_vec, color="amber", r=3.8, avoid_collisions=False)

    # Midpoint arc annotations cleanly spaced
    m1 = 0.5 * (z_vec + ncp_vec); m1 /= np.linalg.norm(m1)
    p1x, p1y, _ = sp.project(m1)
    c.label(p1x - 10.0, p1y - 10.0, "90°−φ = 47.6°", color="blue", size=9.2, bold=True, anchor="end")

    m2 = 0.5 * (ncp_vec + cap_vec); m2 /= np.linalg.norm(m2)
    p2x, p2y, _ = sp.project(m2)
    c.label(p2x + 14.0, p2y + 16.0, "90°−δ = 44.0°", color="teal", size=9.2, bold=True, anchor="start")

    m3 = 0.5 * (z_vec + cap_vec); m3 /= np.linalg.norm(m3)
    p3x, p3y, _ = sp.project(m3)
    c.label(p3x + 16.0, p3y - 6.0, "90°−h = 66.9°", color="crimson", size=9.2, bold=True, anchor="start")

    mh = 0.5 * (foot_vec + cap_vec); mh /= np.linalg.norm(mh)
    phx, phy, _ = sp.project(mh)
    c.label(phx - 12.0, phy + 12.0, "h = +23.1°", color="amber", size=10.0, bold=True, anchor="end")

    c.label(268.0, 442.0, "Vernal Equinox Midnight:  LST = 12h 00m  ⇒  H = +6h 41.8m = +100.45° W", color="teal", size=9.4, bold=True, anchor="middle")

    info_card(
        c, 536.0, 48.0, 356.0, "Capella Altitude (Boston)",
        [
            ("Vernal Equinox midnight:", "RA_{☉} = 0^{h},  HA_{☉} = 12^{h}  →  LST = 12^{h}"),
            ("Capella Hour Angle:", "H = 12^{h} − 5^{h}18^{m}13^{s} = +100.45°"),
            ("Spherical altitude law:", "sin h = sin φ sin δ + cos φ cos δ cos H"),
            ("Terms (φ=42.36°, δ=46.02°):", "0.4848 + (0.7389)(0.6945)(−0.1813)"),
            ("Evaluated altitude:", "sin h = 0.3918  ⇒  h = +23.06° ≈ +23°"),
            ("Answer:", "(d)  +23°"),
        ],
        row_h=52.0,
        eq_size=10.5,
    )
    return c


def fr2020_q8_desc() -> GGBCanvas:
    """Neutral celestial equator vs ecliptic crossing at ε = 42° on exoplanet Kerbyn (Vernal Equinox)."""
    c = GGBCanvas(width=640, height=390, theme="ggb_match", title="USAAAO 2020 Q8 Setup — Kerbyn Ecliptic Inclined at ε = 42°")
    c.label(320.0, 28.0, "Apparent Solar Motion Along Kerbyn's Ecliptic at Vernal Equinox (ε = 42°)", color="black", size=11.4, bold=True, anchor="middle")

    ox, oy = 136.0, 272.0
    # Celestial Equator (horizontal)
    c.vector((ox - 54.0, oy), (566.0, oy), color="blue", width=2.3)
    c.label(554.0, oy + 22.0, "Celestial Equator (RA α)", color="blue", size=10.4, bold=True, anchor="end")

    # Ecliptic inclined at exact 42° above Celestial Equator
    eps = math.radians(42.0)
    L_ec = 282.0
    ex = ox + L_ec * math.cos(eps)
    ey = oy - L_ec * math.sin(eps)
    c.vector((ox - 40.0 * math.cos(eps), oy + 40.0 * math.sin(eps)), (ex, ey), color="amber", width=2.5)
    c.label(ex + 10.0, ey + 6.0, "Ecliptic (λ_{☉})", color="amber", size=10.6, bold=True, anchor="start")

    # Angle wedge ε = 42°
    ux, uy = draw_angle_wedge(c, ox, oy, 76.0, 0.0, 42.0, color="crimson", fill_opacity=0.18)
    c.label(ox + ux * 106.0, oy + uy * 106.0 + 4.0, "ε = 42°", color="crimson", size=11.0, bold=True, anchor="start")

    # Sun at Vernal Equinox
    c.body(ox, oy, 11.5, kind="sun")
    c.label(ox, oy + 28.0, "Vernal Equinox (♈)", color="black", size=10.2, bold=True, anchor="middle")

    multiline_label(c, 452.0, 174.0, [
        "Circular orbit around 0.2 M_{☉} star",
        "a = 0.1 AU,  P_{sid} = 5h 59m 9.4s",
        "Find apparent solar day T_{app} = ?",
    ], line_h=15.0, color="muted", size=10.0, italic=True, anchor="middle")
    return c


def fr2020_q8_sol() -> GGBCanvas:
    """Solved obliquity projection dα/dt = λ̇ cos 42° + sidereal-to-apparent-solar day diagram for Kerbyn."""
    c = GGBCanvas(width=920, height=476, theme="ggb_match", title="USAAAO 2020 Q8 Solution — Apparent Solar Day on Tilted Exoplanet Kerbyn")

    # Top-left: Infinitesimal ecliptic right triangle at Vernal Equinox (exact 42° slope)
    draw_box(c, 34.0, 22.0, 484.0, 218.0)
    c.label(276.0, 42.0, "Step 1: Projecting Ecliptic Speed λ̇_{☉} onto Right Ascension at ♈", color="black", size=10.8, bold=True, anchor="middle")
    ox, oy = 114.0, 202.0
    eps = math.radians(42.0)
    ds = 196.0
    dx = ds * math.cos(eps)
    dy = ds * math.sin(eps)

    c.segment((ox - 30.0, oy), (ox + dx + 130.0, oy), color="blue", width=1.8, dash="5,3")
    c.vector((ox, oy), (ox + dx, oy - dy), color="amber", width=2.8)
    c.vector((ox, oy), (ox + dx, oy), color="blue", width=2.6)
    c.dashed((ox + dx, oy - dy), (ox + dx, oy), color="teal", width=1.9, dash="4,3")
    c.right_angle((ox + dx, oy), (ox, oy), (ox + dx, oy - dy), size=12.0, color="teal")

    ux, uy = draw_angle_wedge(c, ox, oy, 54.0, 0.0, 42.0, color="crimson", fill_opacity=0.20)
    c.label(ox + ux * 78.0, oy + uy * 78.0 + 4.0, "ε = 42°", color="crimson", size=10.0, bold=True, anchor="start")
    c.body(ox, oy, 9.5, kind="sun")
    c.label(ox - 10.0, oy + 20.0, "♈ (λ_{☉} = 0)", color="black", size=9.4, bold=True, anchor="end")
    c.label(ox + 0.5 * dx - 16.0, oy - 0.5 * dy - 14.0, "dλ_{☉} / dt = 2π / P_{orb}", color="amber", size=9.6, bold=True, anchor="end")
    c.label(ox + 0.62 * dx, oy + 20.0, "dα_{☉}/dt = (dλ_{☉}/dt) cos 42°", color="blue", size=9.6, bold=True, anchor="middle")
    multiline_label(c, ox + dx + 14.0, oy - 0.5 * dy - 8.0, ["Declination drift", "dδ/dt = λ̇ sin 42°", "(doesn't shift noon!)"], line_h=12.5, color="teal", size=9.0, bold=True, anchor="start")

    # Bottom-left: Prograde rotation extra arc diagram
    draw_box(c, 34.0, 254.0, 484.0, 200.0)
    c.label(276.0, 274.0, "Step 2: Extra Daily Rotation Needed for Next Solar Meridian Crossing", color="black", size=10.6, bold=True, anchor="middle")
    px, py, pr = 186.0, 368.0, 56.0
    c.circle(px, py, pr, stroke="blue", fill="sky", fill_opacity=0.16, width=2.0)
    c.segment((px, py), (px + pr + 76.0, py), color="muted", width=1.6, dash="4,3")
    c.label(px + pr + 82.0, py + 4.0, "To distant star (P_{sid} = 5h59m09.4s)", color="muted", size=9.0, anchor="start")
    a_extra = math.radians(16.0)
    c.segment((px, py), (px + (pr + 74.0) * math.cos(a_extra), py - (pr + 74.0) * math.sin(a_extra)), color="amber", width=2.3)
    c.label(px + (pr + 78.0) * math.cos(a_extra), py - (pr + 78.0) * math.sin(a_extra), "Next day Sun (+Δα_{☉})", color="amber", size=9.2, bold=True, anchor="start")
    draw_angle_wedge(c, px, py, 86.0, 0.0, 16.0, color="crimson", fill_opacity=0.22)
    c.label(px + 96.0, py - 8.0, "+2m 35.8s", color="crimson", size=9.2, bold=True, anchor="start")
    c.label(px, py + 4.0, "Kerbyn", color="blue", size=9.4, bold=True, anchor="middle")
    c.label(276.0, 440.0, "T_{app} = 6h 01m 45.2s  (shorter than mean solar day 6h 02m 39.5s!)", color="crimson", size=9.6, bold=True, anchor="middle")

    info_card(
        c, 536.0, 48.0, 356.0, "Kerbyn Apparent Solar Day",
        [
            ("Orbital period (K3):", "P_{orb} = √(0.1^{3} / 0.2) = 0.07071 yr"),
            ("In seconds:", "P_{orb} = 2.2316 × 10^{6} s"),
            ("Equinox RA drift rate:", "dα_{☉}/dt = (2π / P_{orb}) cos 42°"),
            ("Synodic frequency:", "1/T_{app} = 1/P_{sid} − cos(42°) / P_{orb}"),
            ("Apparent solar day:", "T_{app} = 21,705.2 s = 06^{h} 01^{m} 45.2^{s}"),
            ("Answer:", "(d)  06^{h} 01^{m} 45.1^{s}"),
        ],
        row_h=54.0,
        eq_size=10.6,
    )
    return c


def fr2020_q12_desc() -> GGBCanvas:
    """Neutral 2-panel Uranus setup: tilted orbit (19.19 AU) + mid-latitude 30°5' N at δ = +10° N."""
    c = GGBCanvas(width=760, height=390, theme="ggb_match", title="USAAAO 2020 Q12 Setup — Uranus Polar Daylight & Mid-Latitude Daytime")

    # Left panel: Uranus orbit with extreme ~98° axial tilt
    draw_box(c, 22.0, 22.0, 350.0, 346.0)
    c.label(197.0, 44.0, "Part I: Uranus Orbit (a = 2.87×10^{9} km)", color="black", size=10.8, bold=True, anchor="middle")
    sx, sy, ro = 197.0, 206.0, 108.0
    c.circle(sx, sy, ro, stroke="teal", width=2.0, dash="6,4")
    c.body(sx, sy, 12.0, kind="sun", label="Sun", label_offset=(0, 22))
    # Show Uranus at 4 cardinal orbital positions with spin axis fixed horizontally
    for px, py, tag in [(sx - ro, sy, "S Pole Solstice"), (sx + ro, sy, "N Pole Solstice"), (sx, sy - ro, "Equinox"), (sx, sy + ro, "Equinox")]:
        c.circle(px, py, 10.0, stroke="teal", fill="sky", fill_opacity=0.45, width=1.8)
        c.segment((px - 17.0, py), (px + 17.0, py), color="crimson", width=1.8)
        dy_t = -18.0 if py <= sy else 22.0
        if py == sy:
            dy_t = -22.0
        c.label(px, py + dy_t, tag, color="black", size=8.8, bold=True, anchor="middle")
    c.label(197.0, 352.0, "South Pole sunlit for half an orbit (T_{I} = ?)", color="muted", size=9.4, italic=True, anchor="middle")

    # Right panel: Latitude 30°5' N observer with δ_☉ = +10° N
    draw_box(c, 388.0, 22.0, 350.0, 346.0)
    c.label(563.0, 44.0, "Part II: φ = 30°5' N,  δ_{☉} = +10° N", color="black", size=10.8, bold=True, anchor="middle")
    gx, gy, rg = 552.0, 206.0, 96.0
    c.circle(gx, gy, rg, stroke="teal", fill="sky", fill_opacity=0.22, width=2.1)
    c.dashed((gx, gy - rg - 20.0), (gx, gy + rg + 18.0), color="ink", width=1.5, dash="5,4")
    c.label(gx, gy - rg - 26.0, "North Pole", color="black", size=9.4, bold=True, anchor="middle")
    c.segment((gx - rg, gy), (gx + rg, gy), color="muted", width=1.4, dash="4,3")
    # Latitude parallel 30°5' N
    y30 = gy - rg * math.sin(math.radians(30.083))
    w30 = rg * math.cos(math.radians(30.083))
    c.segment((gx - w30, y30), (gx + w30, y30), color="blue", width=2.4)
    c.label(gx - w30 - 6.0, y30 + 4.0, "φ = 30°5' N", color="blue", size=9.4, bold=True, anchor="end")
    # Sunlight coming from +10° N
    a10 = math.radians(10.0)
    for off in [-34, 0, 34]:
        p_end = (gx + rg + 10.0, gy + off)
        p_st = (p_end[0] + 54.0 * math.cos(a10), p_end[1] - 54.0 * math.sin(a10))
        c.vector(p_st, p_end, color="amber", width=2.0)
    multiline_label(c, gx + rg + 46.0, gy - 68.0, ["Sunlight", "δ_{☉} = +10°"], line_h=12.5, color="amber", size=9.6, bold=True, anchor="middle")
    c.label(563.0, 352.0, "Rotation period T_{rot} = 17h 14m  (daytime T_{II} = ?)", color="muted", size=9.4, italic=True, anchor="middle")
    return c


def fr2020_q12_sol() -> GGBCanvas:
    """Solved Uranus polar daylight (P/2 = 42 yr) + exact solar altitude curve h(H) for φ=30°5' N, δ=+10°."""
    c = GGBCanvas(width=920, height=484, theme="ggb_match", title="USAAAO 2020 Q12 Solution — Uranus Polar Daylight & Diurnal Solar Curve")

    # Top-left: Uranus orbital season ring (P = 84.0 yr -> P/2 = 42 yr continuous South Pole day)
    draw_box(c, 38.0, 22.0, 480.0, 146.0)
    c.label(278.0, 42.0, "Part I: Kepler's 3rd Law → P = 19.19^{3/2} = 84.0 yr  ⇒  Polar Day = 42 yr", color="black", size=10.4, bold=True, anchor="middle")
    ox, oy, rx, ry = 216.0, 108.0, 104.0, 36.0
    # Left sunlit half-orbit shaded amber, right dark half dashed
    ts_day = np.linspace(math.pi / 2.0, 3.0 * math.pi / 2.0, 90)
    ts_night = np.linspace(-math.pi / 2.0, math.pi / 2.0, 90)
    c.polyline([(ox + rx * math.cos(t), oy - ry * math.sin(t)) for t in ts_day], stroke="amber", width=3.2)
    c.polyline([(ox + rx * math.cos(t), oy - ry * math.sin(t)) for t in ts_night], stroke="blue", width=2.0, dash="5,4")
    c.body(ox, oy, 9.5, kind="sun")
    c.label(ox - rx - 10.0, oy - 6.0, "South Pole", color="amber", size=9.2, bold=True, anchor="end")
    c.label(ox - rx - 10.0, oy + 9.0, "Day (42 yr)", color="amber", size=9.2, bold=True, anchor="end")
    multiline_label(c, ox + rx + 12.0, oy - 6.0, ["South Pole Night", "(42 yr, other half)"], line_h=12.5, color="blue", size=9.2, bold=True, anchor="start")

    # Bottom-left: Exact diurnal altitude curve h(H) at φ = 30.083° N, δ = +10°
    p = Plot2D(
        c,
        rect=(78.0, 204.0, 440.0, 212.0),
        xlim=(-180.0, 180.0), ylim=(-55.0, 78.0),
        xlabel="Solar Hour Angle  H (deg)",
        ylabel="Solar Altitude  h (deg)",
        title="Part II: Solar Altitude at φ = 30°5' N, δ = +10° (H_{0} = 95.86°)",
        xticks=[-180, -95.9, 0, 95.9, 180],
        yticks=[-40, 0, 35, 70],
    )
    phi = math.radians(30.0 + 5.0 / 60.0)
    dec = math.radians(10.0)
    H_deg = np.linspace(-180.0, 180.0, 400)
    sin_h = math.sin(phi) * math.sin(dec) + math.cos(phi) * math.cos(dec) * np.cos(np.radians(H_deg))
    h_deg = np.degrees(np.arcsin(np.clip(sin_h, -1.0, 1.0)))
    H0 = math.degrees(math.acos(-math.tan(phi) * math.tan(dec)))  # 95.863°

    p.hline(0.0, color="ink", dash="none", width=1.4)
    day_mask = h_deg >= 0.0
    p.fill_between(H_deg[day_mask], h_deg[day_mask], 0.0, fill="gold_fill", fill_opacity=0.45)
    p.curve(H_deg, h_deg, color="crimson", width=2.6)
    p.vline(-H0, color="teal", dash="3,3", width=1.3)
    p.vline(H0, color="teal", dash="3,3", width=1.3)
    p.marker(-H0, 0.0, color="teal", r=4.6)
    p.marker(H0, 0.0, color="teal", r=4.6)
    c.vector(p.pt(-H0, 26.0), p.pt(H0, 26.0), color="teal", width=1.9, double_arrow=True)
    c.label(*p.pt(0.0, 35.0), "2H_{0} = 191.7°  →  9h 11m daylight", color="teal", size=9.6, bold=True, anchor="middle")
    c.label(*p.pt(0.0, 72.5), "Noon: h_{max} = 69.9°", color="crimson", size=9.2, bold=True, anchor="middle")

    info_card(
        c, 536.0, 48.0, 356.0, "Uranus Daylight Intervals",
        [
            ("Uranus semi-major axis:", "a = 2.87×10^{9} km = 19.185 AU"),
            ("Part I Polar Day:", "P = a^{3/2} = 84.0 yr  ⇒  P/2 = 42 yr"),
            ("Sunrise/sunset equation:", "cos H_{0} = −tan(30.08°) tan(10°) = −0.1021"),
            ("Semi-diurnal hour angle:", "H_{0} = arccos(−0.1021) = 95.86°"),
            ("Part II Daylight duration:", "17^{h}14^{m} × (95.86° / 180°) = 9^{h} 11^{m}"),
            ("Closest choice:", "(c)  I = 42 yr,  II = 9h 28m"),
        ],
        row_h=54.0,
        eq_size=10.6,
    )
    return c


def fr2020_q16_17_sol() -> GGBCanvas:
    """Reference schematic + exact Roemer delay τ(t) & companion Doppler curve v_A(t) for canceled 2020 Q16–17."""
    c = GGBCanvas(width=920, height=508, theme="ggb_match", title="USAAAO 2020 Q16–17 Reference — Pulsar Roemer Delay & Binary Mass Ratio")

    # Top plot: Pulsar Roemer light-travel time delay τ(t) = -(a_N sin i / c) cos(2pi t / P)
    p1 = Plot2D(
        c,
        rect=(78.0, 44.0, 438.0, 146.0),
        xlim=(0.0, 1.5), ylim=(-1.35, 1.35),
        xlabel="Orbital Phase  t / P",
        ylabel="Delay  τ / (a_{N} sin i / c)",
        title="Reference Graph 1: Pulsar Roemer Timing Delay  τ(t)",
        xticks=[0.0, 0.25, 0.5, 0.75, 1.0, 1.5],
        yticks=[-1.0, 0.0, 1.0],
    )
    ph = np.linspace(0.0, 1.5, 360)
    tau = -np.cos(2.0 * math.pi * ph)
    p1.hline(0.0, color="muted", dash="none", width=1.1)
    p1.hline(1.0, color="blue", dash="3,3", width=1.1)
    p1.hline(-1.0, color="blue", dash="3,3", width=1.1)
    p1.curve(ph, tau, color="blue", width=2.6)
    c.vector(p1.pt(1.00, -1.0), p1.pt(1.00, 1.0), color="crimson", width=2.0, double_arrow=True)
    multiline_label(c, *p1.pt(1.03, 0.42), ["Δτ =", "2a_{N} sin i / c"], line_h=12.5, color="crimson", size=9.2, bold=True, anchor="start")
    c.label(*p1.pt(0.50, 1.15), "Far side (+delay)", color="blue", size=8.8, bold=True, anchor="middle")

    # Bottom plot: Star A Doppler curve v_A(t) = K_A sin(2pi t / P) (90° phase offset from Roemer delay!)
    p2 = Plot2D(
        c,
        rect=(78.0, 278.0, 438.0, 158.0),
        xlim=(0.0, 1.5), ylim=(-1.35, 1.35),
        xlabel="Orbital Phase  t / P",
        ylabel="Star A RV  v_{A} / K_{A}",
        title="Reference Graph 2: Companion Star A Doppler Curve  v_{A}(t)",
        xticks=[0.0, 0.25, 0.5, 0.75, 1.0, 1.5],
        yticks=[-1.0, 0.0, 1.0],
    )
    vr_a = np.sin(2.0 * math.pi * ph)
    p2.hline(0.0, color="muted", dash="none", width=1.1)
    p2.hline(1.0, color="teal", dash="3,3", width=1.1)
    p2.curve(ph, vr_a, color="teal", width=2.6)
    p2.marker(0.25, 1.0, color="crimson", r=4.6)
    c.label(*p2.pt(0.32, 1.12), "K_{A} = v_{A} sin i  (quadrature)", color="crimson", size=9.2, bold=True, anchor="start")
    c.label(*p2.pt(0.95, -1.12), "90° phase shift from τ(t)", color="muted", size=9.0, italic=True, anchor="middle")

    info_card(
        c, 536.0, 44.0, 356.0, "Pulsar–Star Binary (Study Ref.)",
        [
            ("Official exam status:", "VOIDED / CANCELED (Graphs omitted)"),
            ("Peak-to-peak Roemer delay:", "Δτ = 2 a_{N} sin i / c"),
            ("Projected pulsar speed:", "v_{N} sin i = 2π a_{N} sin i / P = π c Δτ / P"),
            ("Companion RV amplitude:", "K_{A} = v_{A} sin i"),
            ("Exact mass ratio (sin i cancels):", "M_{N} / M_{A} = v_{A}/v_{N} = K_{A} P / (π c Δτ)"),
            ("Note:", "Exact physics preserved for study"),
        ],
        row_h=56.0,
        eq_size=10.4,
    )
    return c


def fr2020_q18_19_sol() -> GGBCanvas:
    """Proxima Centauri b inner orbit schematic + exact isothermal T_eq(a) curve marking 235–239 K."""
    c = GGBCanvas(width=920, height=484, theme="ggb_match", title="USAAAO 2020 Q18–19 Solution — Proxima Centauri b Orbit & Equilibrium Temperature")

    # Top-left: Inner orbit schematic comparing Proxima b (0.0486 AU) and conservative HZ (0.04–0.08 AU)
    draw_box(c, 38.0, 22.0, 480.0, 144.0)
    c.label(278.0, 42.0, "Q18: Proxima Centauri b Orbit Around M5.5V Red Dwarf (M = 0.122 M_{☉})", color="black", size=10.4, bold=True, anchor="middle")
    sx, sy = 152.0, 108.0
    # Shaded habitable zone annulus (0.04–0.08 AU -> scaled 40–80 px)
    c.circle(sx, sy, 68.0, stroke="none", fill="green_fill", fill_opacity=0.28, layer="fills")
    c.circle(sx, sy, 36.0, stroke="none", fill="card_fill", fill_opacity=0.95, layer="fills")
    c.circle(sx, sy, 48.6, stroke="blue", width=2.2)
    c.body(sx, sy, 9.0, kind="sun")
    c.point(sx + 48.6, sy, color="blue", r=5.0, avoid_collisions=False)
    c.label(sx - 56.0, sy + 4.0, "HZ band", color="green", size=9.0, bold=True, anchor="end")
    multiline_label(c, sx + 82.0, sy - 24.0, [
        "Proxima Centauri b",
        "P = 11.19 d  (0.03064 yr)",
        "a = (M_{*} P^{2})^{1/3} = 0.0486 AU ≈ 0.05 AU",
        "Compact orbit: ~1/8 of Mercury's distance!",
    ], line_h=15.0, color="blue", size=9.3, bold=True, anchor="start")

    # Bottom-left: Exact isothermal equilibrium temperature T_eq(a) for A = 0.3
    p = Plot2D(
        c,
        rect=(78.0, 204.0, 440.0, 212.0),
        xlim=(0.02, 0.12), ylim=(130.0, 400.0),
        xlabel="Orbital Semi-Major Axis  a (AU)",
        ylabel="Equilibrium Temp.  T_{eq} (K)",
        title="Q19: Isothermal T_{eq}(a) = T_{*} √(R_{*} / 2a) (1 − A)^{1/4}  (A = 0.3)",
        xticks=[0.02, 0.04, 0.05, 0.08, 0.10, 0.12],
        yticks=[150, 200, 235, 300, 350, 400],
    )
    a_au = np.linspace(0.022, 0.118, 300)
    R_star_au = 0.154 * 6.957e8 / 1.4959787e11
    T_eq = 3042.0 * np.sqrt(R_star_au / (2.0 * a_au)) * (0.7 ** 0.25)
    a_exact = (0.122 * (11.19 / 365.25) ** 2) ** (1.0 / 3.0)  # 0.04856 AU
    T_exact = float(3042.0 * math.sqrt(R_star_au / (2.0 * a_exact)) * (0.7 ** 0.25))  # 238.9 K
    T_round = float(3042.0 * math.sqrt(R_star_au / (2.0 * 0.05)) * (0.7 ** 0.25))     # 235.4 K

    p.curve(a_au, T_eq, color="crimson", width=2.6)
    p.vline(a_exact, color="blue", dash="3,3", width=1.4)
    p.hline(T_round, color="crimson", dash="3,3", width=1.3)
    p.marker(a_exact, T_exact, color="blue", r=5.2)
    multiline_label(c, *p.pt(0.053, 272.0), ["Proxima b:", "a = 0.0486 AU → 239 K", "(using 0.05 AU → 235 K)"], line_h=12.8, color="blue", size=9.4, bold=True, anchor="start")

    info_card(
        c, 536.0, 48.0, 356.0, "Proxima Centauri b",
        [
            ("Host star properties:", "M_{*} = 0.122 M_{☉},  R_{*} = 0.154 R_{☉},  3042 K"),
            ("Period in years:", "P = 11.19 / 365.25 = 0.03064 yr"),
            ("Q18 Semi-major axis:", "a = (0.122 × 0.03064^{2})^{1/3} = 0.0486 AU"),
            ("Isothermal equilibrium:", "T_{eq} = T_{*} √(R_{*} / 2a) (1 − 0.3)^{1/4}"),
            ("Q19 Equilibrium temp.:", "T_{eq} = 238.9 K  (235.4 K at 0.05 AU)"),
            ("Answers:", "Q18: (b) 0.05 AU   |   Q19: (b) 235 K"),
        ],
        row_h=54.0,
        eq_size=10.5,
    )
    return c


def fr2020_q23_24_sol() -> GGBCanvas:
    """Compact BH binary virial energy schematic (Q23) + exact thin-disk T(r) ∝ r^(-3/4) curve (Q24 ref)."""
    c = GGBCanvas(width=920, height=484, theme="ggb_match", title="USAAAO 2020 Q23–24 Solution — Compact BH Binary Energy & Accretion Disk Profile")

    # Top-left: Compact BH + MS star binary with accretion disk & clump at r = 1 km
    draw_box(c, 38.0, 22.0, 480.0, 144.0)
    c.label(278.0, 42.0, "Q23: Compact BH Binary (23.2 M_{☉} + 15.6 M_{☉}, Sep. 1 AU)", color="black", size=10.6, bold=True, anchor="middle")
    bhx, bhy = 156.0, 108.0
    stx, sty = 420.0, 108.0
    # Accretion disk ellipses around BH
    c.ellipse(bhx, bhy, 76.0, 22.0, stroke="crimson", fill="gold_fill", fill_opacity=0.35, width=1.8)
    c.ellipse(bhx, bhy, 44.0, 13.0, stroke="amber", fill="amber", fill_opacity=0.30, width=1.5)
    c.circle(bhx, bhy, 11.0, stroke="black", fill="black", fill_opacity=0.95, width=1.6)
    c.body(stx, sty, 20.0, kind="sun")
    # Mass transfer stream curve from MS star to accretion disk
    ts = np.linspace(0.0, 1.0, 40)
    stream = [(stx - 22.0 - 170.0 * t, sty - 26.0 * math.sin(math.pi * t)) for t in ts]
    c.polyline(stream, stroke="teal", width=2.2, dash="5,3", arrow_end=True)
    c.label(bhx, bhy + 38.0, "BH (23.2 M_{☉})", color="black", size=9.4, bold=True, anchor="middle")
    c.label(stx, sty + 36.0, "MS Star (15.6 M_{☉})", color="amber", size=9.4, bold=True, anchor="middle")
    multiline_label(c, 306.0, 62.0, ["Accreting clump (1 M_{☉})", "at r = 1 km ≪ 1 AU"], line_h=12.0, color="teal", size=9.0, bold=True, anchor="middle")

    # Bottom-left: Exact thin accretion disk temperature profile T(r)/T_1 = (r/r_1)^(-3/4)
    p = Plot2D(
        c,
        rect=(78.0, 204.0, 440.0, 212.0),
        xlim=(0.5, 4.0), ylim=(0.0, 1.85),
        xlabel="Normalized Disk Radius  r / r_{1}",
        ylabel="Temperature Ratio  T(r) / T_{1}",
        title="Q24 (Canceled Ref.): Thin Accretion Disk Profile  T(r) ∝ r^{−3/4}",
        xticks=[0.5, 1.0, 2.0, 3.0, 4.0],
        yticks=[0.0, 0.595, 1.0, 1.5],
    )
    rr = np.linspace(0.52, 3.98, 300)
    tr = rr ** (-0.75)
    p.curve(rr, tr, color="crimson", width=2.7)
    p.vline(1.0, color="blue", dash="3,3", width=1.3)
    p.vline(2.0, color="teal", dash="3,3", width=1.4)
    p.hline(2.0 ** (-0.75), color="teal", dash="3,3", width=1.3)
    p.marker(1.0, 1.0, color="blue", r=4.8)
    p.marker(2.0, 2.0 ** (-0.75), color="teal", r=5.2)
    c.label(*p.pt(1.12, 1.08), "r = r_{1}  →  T = T_{1}", color="blue", size=9.4, bold=True, anchor="start")
    c.label(*p.pt(2.08, 0.69), "r_{2} = 2r_{1}  →  T_{2}/T_{1} = 2^{−3/4} = 0.595", color="teal", size=9.4, bold=True, anchor="start")

    info_card(
        c, 536.0, 48.0, 356.0, "BH Binary & Disk Scaling",
        [
            ("Q23 Virial orbital energy:", "E = −G M_{BH} m / (2r)"),
            ("Evaluate at r = 1,000 m:", "E = −3.06 × 10^{48} J  (Newtonian)"),
            ("Disk radiative balance:", "2(2π r dr) σ T^{4} ∝ (GM Ṁ / r^{2}) dr"),
            ("Thin-disk power law:", "T(r)^{4} ∝ r^{−3}  ⇒  T(r) ∝ r^{−3/4}"),
            ("Q24 Ratio at r_{2} = 2r_{1}:", "T_{2}/T_{1} = 2^{−3/4} = 0.595 ≈ 0.60"),
            ("Answers:", "Q23: (a) −3.06×10^{48} J  |  Q24: Canceled"),
        ],
        row_h=54.0,
        eq_size=10.5,
    )
    return c


def fr2020_q25_sol() -> GGBCanvas:
    """Exact comparison of Hubble distance formulas at z = 0.241 (H-α 656.28 -> 814.35 nm)."""
    c = GGBCanvas(width=920, height=468, theme="ggb_match", title="USAAAO 2020 Q25 Solution — Galaxy Distance from Redshifted H-α Line")
    p = Plot2D(
        c,
        rect=(80.0, 56.0, 440.0, 342.0),
        xlim=(0.0, 0.34), ylim=(0.0, 1520.0),
        xlabel="Cosmological Redshift  z = (λ − λ_{0}) / λ_{0}",
        ylabel="Inferred Distance  d (Mpc)  [H_{0} = 70]",
        title="Distance–Redshift Relations at z = 0.2409 (H-α: 656.3 → 814.4 nm)",
        xticks=[0.0, 0.08, 0.16, 0.241, 0.32],
        yticks=[0, 300, 600, 910, 1200, 1500],
    )
    c_kms = 299792.458
    H0 = 70.0
    z_g = np.linspace(0.0, 0.34, 300)
    d_lin = (c_kms / H0) * z_g
    d_rel = (c_kms / H0) * (((1.0 + z_g) ** 2 - 1.0) / ((1.0 + z_g) ** 2 + 1.0))
    # Flat ΛCDM comoving distance (Ω_m = 0.3, Ω_Λ = 0.7)
    inv_E = 1.0 / np.sqrt(0.3 * (1.0 + z_g) ** 3 + 0.7)
    cum = np.zeros_like(z_g)
    cum[1:] = np.cumsum(0.5 * (inv_E[:-1] + inv_E[1:]) * np.diff(z_g))
    d_lcdm = (c_kms / H0) * cum

    p.curve(z_g, d_lin, color="muted", width=2.0, dash="6,4")
    p.curve(z_g, d_lcdm, color="teal", width=2.2, dash="4,3")
    p.curve(z_g, d_rel, color="crimson", width=2.8)

    z0 = 814.35 / 656.28 - 1.0  # 0.24086
    d_rel_0 = (c_kms / H0) * (((1.0 + z0) ** 2 - 1.0) / ((1.0 + z0) ** 2 + 1.0))  # 910.2
    d_lin_0 = (c_kms / H0) * z0                                                   # 1031.5
    d_lc_0 = float(np.interp(z0, z_g, d_lcdm))                                    # 968.2

    p.vline(z0, color="crimson", dash="3,3", width=1.4)
    p.marker(z0, d_rel_0, color="crimson", r=5.4)
    p.marker(z0, d_lc_0, color="teal", r=4.4)
    p.marker(z0, d_lin_0, color="muted", r=4.4)

    c.label(*p.pt(z0 - 0.01, d_lin_0 + 70.0), "Linear cz/H_{0}: 1,032 Mpc", color="muted", size=9.0, bold=True, anchor="end")
    c.label(*p.pt(z0 - 0.01, d_lc_0 + 5.0), "Flat ΛCDM: 968 Mpc", color="teal", size=9.0, bold=True, anchor="end")
    c.label(*p.pt(z0 - 0.01, d_rel_0 - 80.0), "Relativistic v/H_{0}: 910 Mpc", color="crimson", size=9.6, bold=True, anchor="end")

    # Small spectral shift inset in upper-left
    draw_box(c, 92.0, 72.0, 206.0, 78.0)
    c.label(195.0, 90.0, "Observed H-α Redshift", color="black", size=9.2, bold=True, anchor="middle")
    c.segment((114.0, 118.0), (276.0, 118.0), color="ink", width=1.4)
    c.segment((146.0, 102.0), (146.0, 118.0), color="blue", width=2.4)
    c.segment((236.0, 102.0), (236.0, 118.0), color="crimson", width=2.4)
    c.vector((150.0, 108.0), (232.0, 108.0), color="crimson", width=1.8)
    c.label(146.0, 134.0, "656.3 nm", color="blue", size=8.6, bold=True, anchor="middle")
    c.label(236.0, 134.0, "814.4 nm", color="crimson", size=8.6, bold=True, anchor="middle")
    c.label(191.0, 103.0, "z = 0.241", color="crimson", size=8.6, bold=True, anchor="middle")

    info_card(
        c, 542.0, 48.0, 350.0, "Redshifted H-α Distance",
        [
            ("Redshift factor 1 + z:", "814.35 / 656.28 = 1.24086  (z = 0.241)"),
            ("Relativistic Doppler v:", "v = c [(1+z)^{2} − 1] / [(1+z)^{2} + 1]"),
            ("Evaluated recession v:", "v = 0.2125 c = 63,711 km/s"),
            ("Hubble's Law (H_{0} = 70):", "d = 63,711 / 70 = 910.2 Mpc"),
            ("Linear cz/H_{0} note:", "1,032 Mpc (choice e distractor)"),
            ("Answer:", "(d)  910 Mpc"),
        ],
        row_h=52.0,
        eq_size=10.6,
    )
    return c


def fr2020_q27_sol() -> GGBCanvas:
    """Global Earth-diameter Event Horizon Telescope VLBI baseline schematic resolving M87* (16.5 μas)."""
    c = GGBCanvas(width=920, height=456, theme="ggb_match", title="USAAAO 2020 Q27 Solution — Event Horizon Telescope VLBI Baseline for M87*")
    c.label(270.0, 28.0, "VLBI Interferometry: Earth-Scale Baseline to Resolve M87* (λ = 1.3 mm)", color="black", size=11.6, bold=True, anchor="middle")

    draw_box(c, 34.0, 48.0, 482.0, 356.0)
    # Left: M87* black hole photon ring / shadow (270 AU)
    bx, by = 114.0, 214.0
    c.circle(bx, by, 34.0, stroke="amber", fill="amber", fill_opacity=0.22, width=3.2)
    c.circle(bx, by, 20.0, stroke="black", fill="black", fill_opacity=0.95, width=1.6)
    c.vector((bx - 48.0, by - 34.0), (bx - 48.0, by + 34.0), color="crimson", width=1.8, double_arrow=True)
    multiline_label(c, bx - 48.0, by - 54.0, ["M87*", "270 AU"], line_h=12.0, color="crimson", size=9.6, bold=True, anchor="middle")

    # Right: Earth globe with separated VLBI stations spanning baseline B
    ex, ey, re = 386.0, 214.0, 62.0
    c.circle(ex, ey, re, stroke="blue", fill="sky", fill_opacity=0.24, width=2.2)
    c.label(ex, ey + 4.0, "Earth", color="blue", size=10.6, bold=True, anchor="middle")
    # Two antipodal / widely spaced radio dishes
    d1 = (ex - 22.0, ey - 56.0)
    d2 = (ex - 22.0, ey + 56.0)
    c.point(*d1, color="teal", r=5.2, avoid_collisions=False)
    c.point(*d2, color="teal", r=5.2, avoid_collisions=False)
    c.segment(d1, d2, color="teal", width=2.4, dash="5,3")
    c.vector((ex + re + 14.0, d1[1]), (ex + re + 14.0, d2[1]), color="teal", width=2.0, double_arrow=True)
    multiline_label(c, ex + re + 22.0, ey - 14.0, ["B ≈", "2×10^{4}", "km"], line_h=13.0, color="teal", size=9.2, bold=True, anchor="start")
    c.label(ex, ey - re - 16.0, "EHT VLBI Array (1.3 mm)", color="teal", size=9.6, bold=True, anchor="middle")

    # Angular resolution cone rays from M87* edges to Earth center
    c.segment((bx, by - 34.0), (ex - re, ey), color="amber", width=1.8, dash="6,4")
    c.segment((bx, by + 34.0), (ex - re, ey), color="amber", width=1.8, dash="6,4")
    draw_angle_wedge(c, ex - re, ey, 56.0, 171.0, 189.0, color="crimson", fill_opacity=0.22)
    multiline_label(c, 244.0, by - 12.0, ["θ = 16.5 μas", "(7.98 × 10^{−11} rad)"], line_h=13.0, color="crimson", size=9.8, bold=True, anchor="middle")

    # Distance arrow across bottom
    c.vector((bx, 344.0), (ex, 344.0), color="muted", width=1.8, double_arrow=True)
    c.label(0.5 * (bx + ex), 366.0, "Distance to M87:  d = 16.4 Mpc = 1.64 × 10^{7} pc", color="black", size=9.8, bold=True, anchor="middle")
    c.label(270.0, 390.0, "Earth diameter (~1.27×10^{4} km) matches ~10^{4} km VLBI baseline requirement", color="muted", size=9.2, italic=True, anchor="middle")

    info_card(
        c, 536.0, 48.0, 356.0, "EHT Resolution of M87*",
        [
            ("M87* size & distance:", "D_{BH} = 270 AU,   d = 16.4 Mpc"),
            ("Angular diameter θ:", "270 AU / 1.64×10^{7} pc = 16.46 μas"),
            ("Convert to radians:", "θ = 1.646×10^{−5} / 206,265 = 7.98×10^{−11} rad"),
            ("Rayleigh VLBI baseline:", "B = 1.22 λ / θ   (λ = 1.3 mm)"),
            ("Required baseline B:", "1.22(1.3×10^{−3}) / (7.98×10^{−11}) = 1.99×10^{4} km"),
            ("Answer:", "(b)  2 × 10^{4} km"),
        ],
        row_h=52.0,
        eq_size=10.5,
    )
    return c


def fr2020_q29_desc() -> GGBCanvas:
    """Neutral converging objective lens with opaque baffle covering half the aperture (anti-spoiler)."""
    c = GGBCanvas(width=640, height=390, theme="ggb_match", title="USAAAO 2020 Q29 Setup — Half-Covered Telescope Objective Lens")
    c.label(320.0, 28.0, "Telescope Objective Lens With Opaque Cover Over Half the Aperture", color="black", size=11.6, bold=True, anchor="middle")

    ay = 210.0
    lx = 330.0
    half_h = 98.0
    opt = Optics2D(c, x0=56.0, x1=584.0, axis_y=ay)
    opt.draw_thin_lens(lx=lx, half_h=half_h, f=165.0, label="", color="blue")
    c.label(lx, ay + half_h + 22.0, "Objective Lens", color="blue", size=10.2, bold=True, anchor="middle")

    # Opaque cover blocking upper half of lens (represents covering left/half of objective face)
    draw_box(c, lx - 14.0, ay - half_h - 4.0, 12.0, half_h + 4.0, stroke="black", fill="ink", fill_opacity=0.88, width=1.6, layer="main")
    multiline_label(c, lx - 8.0, ay - half_h - 26.0, ["Opaque cover", "(blocks half of lens)"], line_h=12.5, color="crimson", size=9.8, bold=True, anchor="middle")

    # Parallel incoming rays from Star 1 (on-axis) & Star 2 (off-axis) stopping at lens
    for y_off in [-68, -32, 32, 68]:
        c.vector((72.0, ay + y_off), (lx - 18.0, ay + y_off), color="amber", width=2.0)
    c.label(144.0, ay - 88.0, "Incoming parallel starlight", color="amber", size=10.0, bold=True, anchor="middle")

    # Focal plane dashed line with question mark
    fx = lx + 165.0
    c.dashed((fx, ay - 102.0), (fx, ay + 102.0), color="teal", width=1.8, dash="5,4")
    c.label(fx, ay - 112.0, "Focal Plane", color="teal", size=10.0, bold=True, anchor="middle")
    c.label(fx + 14.0, ay - 30.0, "Image = ?", color="muted", size=11.0, bold=True, italic=True, anchor="start")
    return c


def fr2020_q29_sol() -> GGBCanvas:
    """Exact multi-field ray trace proving covering half the objective preserves full FOV at 50% flux."""
    c = GGBCanvas(width=920, height=462, theme="ggb_match", title="USAAAO 2020 Q29 Solution — Multi-Field Ray Trace Through Half-Covered Lens")
    c.label(270.0, 28.0, "Every Uncovered Portion of the Lens Images the Entire Field of View", color="black", size=11.6, bold=True, anchor="middle")

    ay = 224.0
    lx = 266.0
    f_px = 186.0
    fx = lx + f_px
    half_h = 104.0

    opt = Optics2D(c, x0=36.0, x1=514.0, axis_y=ay)
    opt.draw_thin_lens(lx=lx, half_h=half_h, f=f_px, label="", color="blue")
    c.label(lx, ay + half_h + 15.0, "Objective", color="blue", size=9.6, bold=True, anchor="middle")

    # Opaque baffle blocking upper half
    draw_box(c, lx - 14.0, ay - half_h - 4.0, 12.0, half_h + 4.0, stroke="black", fill="ink", fill_opacity=0.88, width=1.6, layer="main")
    c.label(lx - 8.0, ay - half_h - 14.0, "Opaque cover (50% blocked)", color="black", size=9.4, bold=True, anchor="middle")

    # Focal plane
    c.dashed((fx, ay - 112.0), (fx, ay + 112.0), color="teal", width=1.8, dash="5,4")
    c.label(fx, ay - 122.0, "Focal Plane", color="teal", size=9.8, bold=True, anchor="middle")

    # Bundle 1: On-axis Star 1 (blue) -> focuses to (fx, ay)
    for dy in [-76.0, -38.0]:
        c.vector((52.0, ay + dy), (lx - 16.0, ay + dy), color="blue", width=1.6, dash="4,3")
    for dy in [24.0, 56.0, 86.0]:
        c.segment((52.0, ay + dy), (lx, ay + dy), color="blue", width=2.0)
        c.segment((lx, ay + dy), (fx, ay), color="blue", width=2.1)
    c.point(fx, ay, label="Star 1", color="blue", r=5.0, offset=(14, -22), avoid_collisions=False, label_size=9.6, label_color="blue")

    # Bundle 2: Off-axis Star 2 at angle alpha = +13° (crimson) -> focuses to (fx, ay + f tan alpha)
    slope = math.tan(math.radians(13.0))
    f2y = ay + f_px * slope  # +42.9 px below axis
    for dy in [-72.0, -34.0]:
        y_hit = ay + dy
        y_src = y_hit - (lx - 16.0 - 52.0) * slope
        if y_src >= 54.0:
            c.vector((52.0, y_src), (lx - 16.0, y_hit), color="crimson", width=1.6, dash="4,3")
    for dy in [16.0, 48.0, 80.0]:
        y_hit = ay + dy
        y_src = y_hit - (lx - 52.0) * slope
        c.segment((52.0, y_src), (lx, y_hit), color="crimson", width=2.0)
        c.segment((lx, y_hit), (fx, f2y), color="crimson", width=2.1)
    c.point(fx, f2y, label="Star 2", color="crimson", r=5.0, offset=(12, 8), avoid_collisions=False, label_size=9.6, label_color="crimson")

    c.label(54.0, ay + 150.0, "Solid rays pass through uncovered half → BOTH stars still imaged cleanly!", color="teal", size=9.6, bold=True, anchor="start")
    c.label(54.0, ay + 170.0, "Dashed rays blocked → collecting area halved (50% flux = +0.75 mag fainter)", color="muted", size=9.4, anchor="start")

    info_card(
        c, 536.0, 48.0, 356.0, "Half-Covered Objective",
        [
            ("Parallel rays from any star:", "Strike the entire objective face"),
            ("Effect of covering 50%:", "Uncovered half still refracts full FOV"),
            ("Image completeness:", "No half-sky cutoff — all stars remain!"),
            ("Collecting area change:", "A' = A / 2  (flux drops by 2×)"),
            ("Magnitude dimming:", "Δm = +2.5 log_{10}(2) = +0.75 mag"),
            ("Answer:", "(d)  Same full image, only fainter"),
        ],
        row_h=52.0,
        eq_size=10.8,
    )
    return c


def fr2020_q30_sol() -> GGBCanvas:
    """Resolution cone & log-distance comparison explaining 10× error in canceled 2020 Q30 (15×70 binoculars)."""
    c = GGBCanvas(width=920, height=474, theme="ggb_match", title="USAAAO 2020 Q30 Reference — 15×70 Binocular Resolution Limits (Canceled)")

    # Top-left: Headlight resolution cone (s = 2.10 m, D = 70 mm, λ = 550 nm)
    draw_box(c, 36.0, 22.0, 482.0, 174.0)
    c.label(277.0, 42.0, "15×70 Binoculars (D = 70 mm, M = 15×) Observing Truck Headlights", color="black", size=10.6, bold=True, anchor="middle")
    hx, hy = 104.0, 118.0
    bx, by = 436.0, 118.0
    c.segment((hx, hy - 34.0), (hx, hy + 34.0), color="amber", width=2.4)
    c.point(hx, hy - 34.0, color="amber", r=5.4, avoid_collisions=False)
    c.point(hx, hy + 34.0, color="amber", r=5.4, avoid_collisions=False)
    c.label(hx - 12.0, hy + 4.0, "s = 2.10 m", color="amber", size=9.6, bold=True, anchor="end")
    c.segment((hx, hy - 34.0), (bx, by), color="blue", width=1.9)
    c.segment((hx, hy + 34.0), (bx, by), color="blue", width=1.9)
    c.ellipse(bx, by, 7.0, 32.0, stroke="teal", fill="sky", fill_opacity=0.35, width=2.0)
    c.label(bx + 14.0, by - 4.0, "D = 70 mm", color="teal", size=9.4, bold=True, anchor="start")
    c.label(bx + 14.0, by + 12.0, "M = 15×", color="teal", size=9.4, bold=True, anchor="start")
    draw_angle_wedge(c, bx, by, 68.0, 174.0, 186.0, color="crimson", fill_opacity=0.22)
    c.label(bx - 88.0, by + 4.0, "θ_{R} = 1.98\"", color="crimson", size=9.6, bold=True, anchor="end")
    c.label(270.0, 178.0, "Rayleigh: d_{R} = s / θ_{R} = 219 km   |   Eye acuity (60\"/15 = 4\"): d_{eye} ≈ 110 km", color="black", size=9.2, bold=True, anchor="middle")

    # Bottom-left: Log10 distance number line comparing true limits vs 5 exam choices (showing exact 10x error!)
    draw_box(c, 36.0, 212.0, 482.0, 236.0)
    c.label(277.0, 234.0, "Why Q30 Was Canceled: True Physical Limits vs. Exam Choices (Log Scale)", color="black", size=10.4, bold=True, anchor="middle")
    y_ax = 332.0
    def lx_fn(d_m: float) -> float:
        return 68.0 + (math.log10(d_m) - 3.0) / 4.0 * 414.0  # 10^3 m to 10^7 m
    c.segment((60.0, y_ax), (492.0, y_ax), color="ink", width=2.0)
    for exp in [3, 4, 5, 6, 7]:
        tx = lx_fn(10.0 ** exp)
        c.segment((tx, y_ax - 6.0), (tx, y_ax + 6.0), color="ink", width=1.5)
        c.label(tx, y_ax + 22.0, f"10^{{{exp}}} m", color="black", size=9.4, bold=True, anchor="middle")

    # Plot 5 official exam choices BELOW the axis
    choices = [("a", 3.4e3), ("b", 1.6e4), ("c", 4.9e4), ("d", 1.1e6), ("e", 2.2e6)]
    for ch, val in choices:
        cx_p = lx_fn(val)
        c.point(cx_p, y_ax, color="muted", r=4.4, avoid_collisions=False)
        dy_c = 44.0 if ch in ("a", "c", "e") else 62.0
        c.segment((cx_p, y_ax + 6.0), (cx_p, y_ax + dy_c - 12.0), color="muted", width=1.1, dash="3,2")
        c.label(cx_p, y_ax + dy_c, f"({ch}) {val:.1e}".replace("e+0", "×10^{") + "}", color="muted", size=8.6, anchor="middle")

    # Plot 2 true physical distances ABOVE the axis with 10x shift arrows to (d) and (e)
    x_eye = lx_fn(1.08e5)
    x_ray = lx_fn(2.19e5)
    c.point(x_eye, y_ax, color="teal", r=5.4, avoid_collisions=False)
    c.point(x_ray, y_ax, color="crimson", r=5.6, avoid_collisions=False)
    c.segment((x_eye, y_ax - 6.0), (x_eye, y_ax - 36.0), color="teal", width=1.8)
    c.segment((x_ray, y_ax - 6.0), (x_ray, y_ax - 68.0), color="crimson", width=1.8)
    c.label(x_eye - 6.0, y_ax - 42.0, "Eye (15×): 1.1×10^{5} m", color="teal", size=9.2, bold=True, anchor="end")
    c.label(x_ray + 6.0, y_ax - 70.0, "Rayleigh: 2.19×10^{5} m", color="crimson", size=9.4, bold=True, anchor="start")

    # 10x gap brace arrow from true Rayleigh (2.19e5) to choice (e) (2.2e6)
    x_e = lx_fn(2.2e6)
    c.vector((x_ray, y_ax - 30.0), (x_e, y_ax - 30.0), color="crimson", width=1.8)
    c.label(0.5 * (x_ray + x_e), y_ax - 38.0, "Off by exactly 10×!", color="crimson", size=9.2, bold=True, anchor="middle")
    c.label(277.0, 428.0, "Choices (d) & (e) were miscalculated by 10× → Question officially voided", color="crimson", size=9.2, bold=True, anchor="middle")

    info_card(
        c, 536.0, 48.0, 356.0, "Binocular Limit (Canceled)",
        [
            ("Official exam status:", "VOIDED / CANCELED ON OFFICIAL EXAM"),
            ("Rayleigh diffraction:", "θ_{R} = 1.22(550 nm) / 70 mm = 1.98\""),
            ("Exact Rayleigh distance:", "d_{R} = 2.10 m / 9.59×10^{−6} = 2.19×10^{5} m"),
            ("15× human eye acuity:", "θ_{eye} ≈ 60\"/15 = 4\"  →  d ≈ 1.1×10^{5} m"),
            ("Exam key discrepancy:", "Choices (d),(e) are 1.1×10^{6}, 2.2×10^{6} m (10×)"),
            ("Outcome:", "Voided (Exact Rayleigh = 219 km)"),
        ],
        row_h=54.0,
        eq_size=10.4,
    )
    return c


# ===========================================================================
# Registry & CLI
# ===========================================================================

GENERATORS_2018_2019: dict[str, callable] = {
    # 2018 (13 SVGs)
    "q3_usaaao_2018_sol": fr2018_q3_sol,
    "q4_usaaao_2018_sol": fr2018_q4_sol,
    "q5_usaaao_2018_sol": fr2018_q5_sol,
    "q6_usaaao_2018_desc": fr2018_q6_desc,
    "q6_usaaao_2018_sol": fr2018_q6_sol,
    "q7_usaaao_2018_sol": fr2018_q7_sol,
    "q10_usaaao_2018_desc": fr2018_q10_desc,
    "q10_usaaao_2018_sol": fr2018_q10_sol,
    "q14_usaaao_2018_sol": fr2018_q14_sol,
    "q17_usaaao_2018_sol": fr2018_q17_sol,
    "q21_usaaao_2018_sol": fr2018_q21_sol,
    "q24_usaaao_2018_sol": fr2018_q24_sol,
    "q28_usaaao_2018_sol": fr2018_q28_sol,
    # 2019 (23 SVGs)
    "q3_4_usaaao_2019_sol": fr2019_q3_4_sol,
    "q5_usaaao_2019_desc": fr2019_q5_desc,
    "q5_usaaao_2019_sol": fr2019_q5_sol,
    "q6_usaaao_2019_desc": fr2019_q6_desc,
    "q6_usaaao_2019_sol": fr2019_q6_sol,
    "q7_usaaao_2019_sol": fr2019_q7_sol,
    "q8_9_usaaao_2019_desc": fr2019_q8_9_desc,
    "q8_9_usaaao_2019_sol": fr2019_q8_9_sol,
    "q10_usaaao_2019_sol": fr2019_q10_sol,
    "q11_usaaao_2019_sol": fr2019_q11_sol,
    "q12_usaaao_2019_sol": fr2019_q12_sol,
    "q13_usaaao_2019_sol": fr2019_q13_sol,
    "q17_usaaao_2019_desc": fr2019_q17_desc,
    "q17_usaaao_2019_sol": fr2019_q17_sol,
    "q18_usaaao_2019_sol": fr2019_q18_sol,
    "q19_usaaao_2019_sol": fr2019_q19_sol,
    "q22_usaaao_2019_sol": fr2019_q22_sol,
    "q24_usaaao_2019_desc": fr2019_q24_desc,
    "q24_usaaao_2019_sol": fr2019_q24_sol,
    "q26_usaaao_2019_desc": fr2019_q26_desc,
    "q26_usaaao_2019_sol": fr2019_q26_sol,
    "q28_usaaao_2019_sol": fr2019_q28_sol,
    "q29_usaaao_2019_sol": fr2019_q29_sol,
}

GENERATORS_2020: dict[str, callable] = {
    # 2020 (19 SVGs)
    "q1_usaaao_2020_sol": fr2020_q1_sol,
    "q2_3_usaaao_2020_sol": fr2020_q2_3_sol,
    "q5_usaaao_2020_desc": fr2020_q5_desc,
    "q5_usaaao_2020_sol": fr2020_q5_sol,
    "q6_usaaao_2020_desc": fr2020_q6_desc,
    "q6_usaaao_2020_sol": fr2020_q6_sol,
    "q7_usaaao_2020_sol": fr2020_q7_sol,
    "q8_usaaao_2020_desc": fr2020_q8_desc,
    "q8_usaaao_2020_sol": fr2020_q8_sol,
    "q12_usaaao_2020_desc": fr2020_q12_desc,
    "q12_usaaao_2020_sol": fr2020_q12_sol,
    "q16_17_usaaao_2020_sol": fr2020_q16_17_sol,
    "q18_19_usaaao_2020_sol": fr2020_q18_19_sol,
    "q23_24_usaaao_2020_sol": fr2020_q23_24_sol,
    "q25_usaaao_2020_sol": fr2020_q25_sol,
    "q27_usaaao_2020_sol": fr2020_q27_sol,
    "q29_usaaao_2020_desc": fr2020_q29_desc,
    "q29_usaaao_2020_sol": fr2020_q29_sol,
    "q30_usaaao_2020_sol": fr2020_q30_sol,
}

GENERATORS: dict[str, callable] = {**GENERATORS_2018_2019, **GENERATORS_2020}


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
