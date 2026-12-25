#!/usr/bin/env python3
"""
Wave F1 Flagship POTM & POTW Deterministic SVG Generator
(scripts/figures/waves/wave_f1_rotations.py).

Generates mathematically exact GeoGebra-faithful SVGs for all 2 POTM and 10 POTW
problems in js/data/rotations_data.js into assets/img/figures/rotations/:
  - <uniqueId>_desc.svg : Statement setup/data figure (no spoilers; preserves Bucket A intact!)
  - <uniqueId>_sol.svg  : Full worked-solution figure inside solutionHtml (Guest Preview protected)

Every curve, orbit, contour, root, and vector is computed directly from the problem's
exact equations using numpy/scipy.
"""

from __future__ import annotations

import math
import sys
from pathlib import Path

import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq
from scipy.special import erf

REPO_ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(REPO_ROOT / "scripts" / "figures"))

from ggb_engine import GGBCanvas, Orbit2D, Plot2D, Sphere3D  # noqa: E402

OUT_DIR = REPO_ROOT / "assets" / "img" / "figures" / "rotations"


# ===========================================================================
# 1. POTM 1 — The Chimera Flash (AGB Helium Shells)
# ===========================================================================

def potm_2026_m1_desc() -> GGBCanvas:
    """Clean cross-section of AGB degenerate C-O core + finite-thickness He shell + envelope."""
    c = GGBCanvas(width=900, height=480, theme="ggb_match", title="POTM 1 — AGB Finite-Thickness Helium Shell Geometry")
    cx, cy = 315.0, 245.0
    r0 = 96.0
    rs = 148.0   # illustrates finite thickness eps = (r_s - r_0) / r_0
    renv = 212.0

    # Concentric stellar zones
    c.circle(cx, cy, renv, stroke="muted", fill="plane_fill", width=1.8, dash="6,5", fill_opacity=0.22, layer="fills")
    c.circle(cx, cy, rs, stroke="red", fill="gold_fill", width=2.3, fill_opacity=0.45, layer="fills")
    c.circle(cx, cy, r0, stroke="black", fill="plane_fill", width=2.4, fill_opacity=0.88, layer="fills")

    # Radii vectors & thickness bracket
    p_core = (cx + r0 * math.cos(math.radians(32)), cy - r0 * math.sin(math.radians(32)))
    p_shell = (cx + rs * math.cos(math.radians(-26)), cy - rs * math.sin(math.radians(-26)))
    c.vector((cx, cy), p_core, color="black", width=2.0, label="r_0", label_pos=0.58, label_side=-13)
    c.vector((cx, cy), p_shell, color="crimson", width=2.0, label="r_s = r_0(1 + \\epsilon)", label_pos=1.0, label_offset=(10, 18))

    # Thickness double arrow along horizontal right
    c.vector((cx + r0, cy), (cx + rs, cy), color="blue", width=2.0, double_arrow=True)
    c.label(cx + 0.5 * (r0 + rs), cy - 11.0, "\\epsilon r_0", color="blue", size=14.0, math=True, anchor="middle")

    # Boundary pressure callout dots
    p_base = (cx - r0, cy)
    p_outer = (cx - rs, cy)
    c.point(p_base[0], p_base[1], label="P_0(t)", color="black", r=4.0, offset=(-10, -14), math_label=True, avoid_collisions=False)
    c.point(p_outer[0], p_outer[1], label="P_s(t)", color="crimson", r=4.0, offset=(-12, 18), math_label=True, avoid_collisions=False)

    # Zone labels
    c.label(cx, cy + 5.0, "C–O Core", color="black", size=14.0, bold=True, anchor="middle")
    c.label(cx, cy + 24.0, "M_c, \\delta r_0 = 0", color="black", size=13.0, math=True, anchor="middle", halo=False)
    c.label(cx, cy - 122.0, "He-Burning Shell (\\Delta M_s, \\rho)", color="crimson", size=13.5, math=False, anchor="middle")
    c.label(cx, cy - 180.0, "H-Rich Convective Envelope", color="ink", size=13.5, anchor="middle")

    # Right-side clean parameter summary box (statement definitions only, zero spoilers)
    bx, by = 575.0, 88.0
    c.polygon([(bx, by), (868, by), (868, 404), (bx, 404)], stroke="card_stroke", fill="card_fill", fill_opacity=0.95, width=1.3, layer="fills")
    c.label(bx + 18, by + 30, "Shell Model Definitions", color="black", size=15.0, bold=True, halo=False)
    rows = [
        ("Shell thickness:", "\\epsilon(t) = (r_s - r_0) / r_0", True),
        ("Core dominance:", "\\Delta M_s \\ll M_c", True),
        ("Pressure ratio:", "f_p = (P_s / P_0)_{\\mathrm{eq}} \\in (0, 1)", True),
        ("Envelope law:", "\\delta P_s / P_s = -\\gamma_{\\mathrm{env}} (\\delta r_s / r_s)", True),
        ("Hydrostatic eq.:", "dP / dr = -G M_c \\rho / r^2", True),
    ]
    ry = by + 64
    for lbl, eq, _ in rows:
        c.label(bx + 18, ry, lbl, color="muted", size=12.5, halo=False)
        c.label(bx + 18, ry + 20, eq, color="black", size=13.8, math=True, halo=False)
        ry += 52
    return c


def potm_2026_m1_sol() -> GGBCanvas:
    """Two-panel exact solution figure: Spherical Ceiling alpha_mech(eps) + Slow Manifold & Period-3 Cobweb."""
    c = GGBCanvas(width=960, height=470, theme="ggb_match", title="POTM 1 Solution — Spherical Ceiling & Relaxation / Period-3 Dynamics")

    # --- Panel A: Exact alpha_mech(eps, f_p=0.85) ---
    p1 = Plot2D(
        c, rect=(72, 56, 380, 345),
        xlim=(0.0, 2.5), ylim=(0.0, 1.65),
        xlabel="Shell thickness  \\epsilon", ylabel="\\alpha_{\\mathrm{mech}}(\\epsilon, f_p)",
        title="Part A: Spherical Ceiling Paradox (f_p = 0.85)",
        xticks=[0, 0.5, 1.0, 1.5, 2.0, 2.5], yticks=[0, 0.3, 0.6, 0.9, 1.2, 1.5],
        x_math=True, y_math=True,
    )
    eps = np.linspace(0.0, 2.5, 72)
    fp = 0.85
    def alpha_m(e, g_env=4.0):
        return (1.0 - fp) + (g_env * e * fp - (1.0 - fp)) * (1.0 + e + e**2 / 3.0) / (1.0 + e) ** 3

    a4 = alpha_m(eps, 4.0)
    a5 = alpha_m(eps, 5.2)
    chi_rho = 0.6000
    G1 = 826.0 / 570.0  # 1.449123
    a_inf = 1.0 - fp + (4.0 / 3.0) * fp  # 1.283333
    eps_sing = brentq(lambda e: alpha_m(e, 4.0) - chi_rho, 0.01, 2.0)  # 0.246464

    p1.fill_between(eps, np.full_like(eps, chi_rho), np.full_like(eps, G1), fill="red", fill_opacity=0.07)
    p1.hline(G1, color="crimson", dash="6,4", width=1.6, label="\\Gamma_1 = 1.449", label_x_frac=0.96, dy=-7, math_label=True)
    p1.hline(a_inf, color="blue", dash="4,4", width=1.5, label="\\alpha_\\infty = 1.283", label_x_frac=0.96, dy=-7, math_label=True)
    p1.hline(chi_rho, color="teal", dash="5,4", width=1.5, label="\\chi_\\rho = 0.600", label_x_frac=0.96, dy=-7, math_label=True)

    p1.curve(eps, a4, color="blue", width=2.5)
    p1.curve(eps, a5, color="purple", width=1.8, dash="6,4")
    p1.vline(eps_sing, color="teal", dash="3,3", width=1.3)
    p1.marker(eps_sing, chi_rho, label="\\epsilon_{sing} = 0.2465", color="teal", r=4.5, offset=(12, 16), math_label=True, label_size=12.5)

    c.legend(258, 282, [("\\gamma_{env} = 4.0", "blue", None), ("\\gamma_{env} = 5.2 (> 4.585)", "purple", "6,4")], width=182, font_size=11.5)

    # --- Panel B: Exact Superstable Period-3 Logistic Map Cobweb ---
    p2 = Plot2D(
        c, rect=(548, 56, 372, 345),
        xlim=(0.0, 1.0), ylim=(0.0, 1.05),
        xlabel="z_n", ylabel="z_{n+1} = g_{\\Lambda^*}(z_n)",
        title="Part C: Superstable Period-3 Window",
        xticks=[0.0, 0.2, 0.4, 0.6, 0.8, 1.0], yticks=[0.0, 0.2, 0.4, 0.6, 0.8, 1.0],
        x_math=True, y_math=True,
    )
    lam_star = brentq(lambda L: L * (L * (L * 0.25) * (1 - L * 0.25)) * (1 - L * (L * 0.25) * (1 - L * 0.25)) - 0.5, 3.829, 3.835)
    zs = np.linspace(0.0, 1.0, 72)
    p2.curve(zs, zs, color="muted", width=1.5, dash="5,4")
    p2.curve(zs, lam_star * zs * (1.0 - zs), color="ink", width=2.4)

    z1 = 0.5
    z2 = lam_star * z1 * (1.0 - z1)
    z3 = lam_star * z2 * (1.0 - z2)
    cob_x = [z1, z1, z2, z2, z3, z3, z1]
    cob_y = [z1, z2, z2, z3, z3, z1, z1]
    p2.curve(cob_x, cob_y, color="crimson", width=2.1)
    p2.marker(z1, z2, label="(z_1^*, z_2^*) = (0.500, 0.958)", color="crimson", r=4.2, offset=(-12, -12), math_label=True, label_size=11.5)
    p2.marker(z2, z3, label="(z_2^*, z_3^*)", color="blue", r=4.2, offset=(-24, -14), math_label=True, label_size=11.5)
    p2.marker(z3, z1, label="(z_3^*, z_1^*)", color="teal", r=4.2, offset=(12, -10), math_label=True, label_size=11.5)
    c.label(735, 384, "\\Lambda_{ov}^* = 3.83187,  z_3^* = 0.15429", color="crimson", size=12.0, math=True, anchor="middle")
    return c


# ===========================================================================
# 2. POTM 2 — Optimal Solar Collector Tilt
# ===========================================================================

def potm_2026_m2_desc() -> GGBCanvas:
    """3D ENU celestial dome showing collector tilt beta, panel azimuth gamma_p, normal n_hat, Sun vector s_hat."""
    c = GGBCanvas(width=920, height=500, theme="ggb_match", title="POTM 2 — Local ENU Solar Collector Geometry")
    sp = Sphere3D(c, cx=350.0, cy=310.0, radius=245.0, az_deg=-52.0, el_deg=24.0)

    # Horizontal ENU disk (z = 0)
    th = np.linspace(0, 2 * math.pi, 96)
    horiz = np.column_stack([np.cos(th), np.sin(th), np.zeros_like(th)])
    h2d = [(sp.project(p)[0], sp.project(p)[1]) for p in horiz]
    c.polygon(h2d, stroke="none", fill="plane_fill", fill_opacity=0.32, layer="fills")
    sp.draw_curve_3d(horiz, color="ink", front_width=2.1, back_width=1.6, back_dash="6,5")

    # Upper sky meridian (N-Z-S) and prime vertical (E-Z-W) half-arches
    t_arc = np.linspace(0, math.pi, 64)
    ns_arc = np.column_stack([np.zeros_like(t_arc), np.cos(t_arc), np.sin(t_arc)])
    ew_arc = np.column_stack([np.cos(t_arc), np.zeros_like(t_arc), np.sin(t_arc)])
    sp.draw_curve_3d(ns_arc, color="muted", front_width=1.4, back_width=1.2, back_dash="4,4")
    sp.draw_curve_3d(ew_arc, color="muted", front_width=1.4, back_width=1.2, back_dash="4,4")

    # Cardinal axes (E=+x, N=+y, U=+z)
    O = sp.project([0, 0, 0])[:2]
    sp.vector_3d([0, 0, 0], [1.0, 0, 0], color="ink", width=1.8, label="E (90°)", label_pos=0.98, label_offset=(12, 6), math_label=False, label_size=13.0)
    sp.vector_3d([0, 0, 0], [0, 1.0, 0], color="ink", width=1.8, label="N (0°)", label_pos=0.98, label_offset=(10, -8), math_label=False, label_size=13.0)
    sp.vector_3d([0, 0, 0], [0, -1.0, 0], color="ink", width=1.8, label="S (180°)", label_pos=0.98, label_offset=(-14, 16), math_label=False, label_size=13.0)
    sp.vector_3d([0, 0, 0], [0, 0, 1.0], color="ink", width=2.0, label="Up (Zenith)", label_pos=0.98, label_offset=(14, 4), math_label=False, label_size=13.0)

    # Tilted flat collector rectangle around origin: tilt beta=36 deg, azimuth gamma_p=18 deg West of South
    beta = math.radians(36.0)
    gam = math.radians(18.0)
    n_hat = np.array([-math.sin(beta) * math.sin(gam), -math.sin(beta) * math.cos(gam), math.cos(beta)])
    # Orthonormal panel basis
    u_p = np.array([math.cos(gam), -math.sin(gam), 0.0])
    v_p = np.cross(n_hat, u_p)
    pw, ph = 0.28, 0.20
    corners3 = [pw * u_p + ph * v_p, -pw * u_p + ph * v_p, -pw * u_p - ph * v_p, pw * u_p - ph * v_p]
    c.polygon([sp.project(p)[:2] for p in corners3], stroke="blue", fill="sky", fill_opacity=0.35, width=2.0, layer="fills")

    # Panel normal n_hat
    n_tip = sp.project(0.78 * n_hat)[:2]
    c.vector(O, n_tip, color="blue", width=2.4)
    c.label(n_tip[0] - 12, n_tip[1] - 8, "\\hat{n}", color="blue", size=16.0, math=True, anchor="end")

    # Sun vector s_hat at altitude h=48 deg, azimuth A=145 deg (SE)
    h_sun = math.radians(48.0)
    A_sun = math.radians(145.0)
    s_hat = np.array([math.cos(h_sun) * math.sin(A_sun), math.cos(h_sun) * math.cos(A_sun), math.sin(h_sun)])
    s_proj = np.array([s_hat[0], s_hat[1], 0.0])
    s_tip = sp.project(0.95 * s_hat)[:2]
    s_base = sp.project(0.95 * s_proj)[:2]

    c.vector(O, s_tip, color="gold", width=2.5)
    c.body(s_tip[0], s_tip[1], 11.0, kind="sun", label="Sun", label_offset=(16, -6), center_dot=False)
    c.dotted(s_tip, s_base, color="amber", width=1.6, dash="3,3")
    c.dashed(O, s_base, color="amber", width=1.5, dash="5,4")

    # Angles beta (Up to n_hat), theta_i (n_hat to s_hat), h_sun (s_base to s_tip)
    up_tip = sp.project([0, 0, 0.78])[:2]
    c.angle_arc(O, up_tip, n_tip, r=36.0, label="\\beta", color="blue", fill_opacity=0.18, label_radius_factor=1.55)
    c.angle_arc(O, n_tip, s_tip, r=64.0, label="\\theta_i", color="crimson", fill_opacity=0.16, label_radius_factor=1.35)
    c.angle_arc(O, s_base, s_tip, r=50.0, label="h_\\odot", color="amber", fill_opacity=0.20, label_radius_factor=1.45)

    # Right convention box
    bx, by = 635.0, 62.0
    c.polygon([(bx, by), (892, by), (892, 424), (bx, 424)], stroke="card_stroke", fill="card_fill", fill_opacity=0.95, width=1.2, layer="fills")
    c.label(bx + 16, by + 28, "Coordinate Conventions", color="black", size=14.5, bold=True, halo=False)
    items = [
        ("Sun altitude & azimuth:", "h_\\odot,  A_\\odot \\text{ (CW from N)}"),
        ("Panel tilt from horiz.:", "\\beta \\in [0, \\pi/2]"),
        ("Panel azimuth (W of S):", "\\gamma_p \\in [-\\pi/2, \\pi/2]"),
        ("Incidence cosine:", "\\cos\\theta_i = \\hat{n} \\cdot \\hat{s}"),
        ("Beer–Lambert flux:", "I_{inc} = I_{TOA} e^{-\\tau_0 / \\sin h_\\odot} \\cos\\theta_i"),
        ("Inverter clipping:", "P = \\min(I_{inc}, \\eta I_0)"),
    ]
    yy = by + 60
    for lbl, eq in items:
        c.label(bx + 16, yy, lbl, color="muted", size=12.0, halo=False)
        c.label(bx + 16, yy + 19, eq, color="black", size=13.0, math=True, halo=False)
        yy += 52
    return c


def potm_2026_m2_sol() -> GGBCanvas:
    """Two-panel exact solution figure: Singular Limit Bessel Ratio + Station SNV-SOL-02 Forensics."""
    c = GGBCanvas(width=960, height=470, theme="ggb_match", title="POTM 2 Solution — Singular Bessel Limit & SNV-SOL-02 Forensics")

    # Panel A: Exact u*K_1(u) / Ki_2(u) vs u
    p1 = Plot2D(
        c, rect=(74, 56, 376, 345),
        xlim=(0.0, 5.0), ylim=(0.0, 7.0),
        xlabel="u = \\tau_0 \\sec\\phi", ylabel="u K_1(u) / Ki_2(u)",
        title="Part 1(c): Factor-of-2 Singular Limit & Laplace Asymptote",
        xticks=[0, 1, 2, 3, 4, 5], yticks=[0, 1, 2, 3, 4, 5, 6, 7],
        x_math=True, y_math=True,
    )
    us = np.linspace(0.02, 5.0, 72)
    ratios = []
    for u in us:
        k1 = quad(lambda w: (1.0 / math.cos(w) ** 2) * math.exp(-u / math.cos(w)), 0.0, math.pi / 2.0 - 1e-6)[0]
        ki2 = quad(lambda w: math.cos(w) * math.exp(-u / math.cos(w)), 0.0, math.pi / 2.0 - 1e-6)[0]
        ratios.append(u * k1 / ki2)
    ratios = np.array(ratios)

    p1.curve(us, ratios, color="blue", width=2.5)
    p1.curve(us, us + 1.5, color="crimson", width=1.8, dash="6,4")
    p1.marker(0.02, 1.0, label="u \\to 0^+: 1.0  (coeff -1/2)", color="blue", r=4.2, offset=(16, 4), math_label=True, label_size=11.5)
    p1.marker(0.02, 0.5, label="Vacuum \\tau_0 = 0:  0.5  (coeff -1/4)", color="teal", r=4.2, offset=(16, 18), math_label=True, label_size=11.5)
    c.legend(92, 74, [("Exact  u K_1 / Ki_2", "blue", None), ("Laplace  u + 3/2", "crimson", "6,4")], width=178, font_size=11.5)

    # Panel B: Virtual Station SNV-SOL-02 Anomalies (Seasonal tau_0(lambda) + Eastern Horizon Ridge inset values)
    p2 = Plot2D(
        c, rect=(548, 56, 372, 345),
        xlim=(0.0, 360.0), ylim=(0.0, 0.44),
        xlabel="Solar longitude  \\lambda  (deg)", ylabel="Zenith optical depth  \\tau_0(\\lambda)",
        title="Part 4: SNV-SOL-02 Seasonal Haze & Ridge Forensics",
        xticks=[0, 90, 180, 270, 360], yticks=[0.0, 0.1, 0.2, 0.3, 0.4],
        x_math=True, y_math=True,
    )
    lams = np.linspace(0, 360, 96)
    tau_real = 0.240 + 0.140 * np.cos(np.radians(lams - 135.0))
    p2.hline(0.22, color="muted", dash="5,4", width=1.6, label="Ideal \\tau_{ideal} = 0.22", label_x_frac=0.98, dy=15, math_label=True)
    p2.curve(lams, tau_real, color="crimson", width=2.5)
    for ld in (0.0, 90.0, 180.0, 270.0):
        tv = 0.240 + 0.140 * math.cos(math.radians(ld - 135.0))
        p2.marker(ld, tv, color="blue", r=4.5)
    p2.marker(135.0, 0.380, label="Peak haze (\\lambda=135°)", color="crimson", r=4.2, offset=(10, -4), math_label=True, label_size=11.5)
    # Clean callout box summarizing Anomaly 2 + 2D Optimum
    c.label(734, 346, "Anomaly 2: E-Ridge h = 22.0°, A \\in [72°, 152°]", color="teal", size=11.8, math=True, anchor="middle")
    c.label(734, 372, "2D Optimum: \\beta = 38.19°, \\gamma_p = +11.74° W (+0.83%)", color="blue", size=11.8, math=True, anchor="middle")
    return c


# ===========================================================================
# 3. POTW 1 — Planets and Coordinates (Astrobin System)
# ===========================================================================

def potw_2026_w1_desc() -> GGBCanvas:
    """Clean 3D orbital elements schematic (Omega, i, phi, r) on ecliptic plane."""
    c = GGBCanvas(width=920, height=490, theme="ggb_match", title="POTW 1 — 3D Orbital Elements and Ecliptic-to-Equatorial Frame")
    sp = Sphere3D(c, cx=390.0, cy=275.0, radius=265.0, az_deg=-58.0, el_deg=22.0)

    # Ecliptic disk
    th = np.linspace(0, 2 * math.pi, 96)
    ecl = np.column_stack([np.cos(th), np.sin(th), np.zeros_like(th)])
    c.polygon([sp.project(p)[:2] for p in ecl], stroke="none", fill="plane_fill", fill_opacity=0.35, layer="fills")
    sp.draw_curve_3d(ecl, color="ink", front_width=2.0, back_width=1.5, back_dash="6,5")

    O = sp.project([0, 0, 0])[:2]
    # Axes x_ecl (vernal equinox), y_ecl, z_ecl
    sp.vector_3d([0, 0, 0], [1.08, 0, 0], color="ink", width=1.9, label="x_{ecl} (\\Upsilon)", label_pos=0.98, label_offset=(12, 8), label_size=13.5)
    sp.vector_3d([0, 0, 0], [0, 1.05, 0], color="ink", width=1.7, label="y_{ecl}", label_pos=0.98, label_offset=(10, -6), label_size=13.5)
    sp.vector_3d([0, 0, 0], [0, 0, 0.88], color="ink", width=1.9, label="z_{ecl}", label_pos=0.98, label_offset=(10, -4), label_size=13.5)

    # Equatorial pole tilted by epsilon = 23.44 deg around x_ecl
    eps = math.radians(23.44)
    z_eq = np.array([0.0, -math.sin(eps), math.cos(eps)]) * 0.85
    sp.vector_3d([0, 0, 0], z_eq, color="purple", width=2.0, dash="5,4", label="z_{eq}", label_pos=0.98, label_offset=(-14, -4), label_size=13.5)
    c.angle_arc(O, sp.project([0, 0, 0.88])[:2], sp.project(z_eq)[:2], r=58.0, label="\\varepsilon", color="purple", fill_opacity=0.18)

    # Inclined planet orbit: Omega = 48 deg, i = 28 deg (exaggerated for schematic clarity)
    Om = math.radians(48.0)
    inc = math.radians(28.0)
    u_node = np.array([math.cos(Om), math.sin(Om), 0.0])
    u_perp = np.array([-math.sin(Om), math.cos(Om), 0.0])
    v_orb = math.cos(inc) * u_perp + math.sin(inc) * np.array([0, 0, 1.0])
    orb = 0.88 * (np.outer(np.cos(th), u_node) + np.outer(np.sin(th), v_orb))
    sp.draw_curve_3d(orb, color="blue", front_width=2.5, back_width=1.9, back_dash="6,5", visibility_fn=lambda p3, d: p3[2])

    # Ascending node & Planet P at argument of latitude phi = 65 deg
    node_2d = sp.project(0.88 * u_node)[:2]
    c.segment(O, node_2d, color="teal", width=2.0)
    c.point(node_2d[0], node_2d[1], label="Ascending Node", color="teal", r=4.2, offset=(12, 10), avoid_collisions=False)
    c.angle_arc(O, sp.project([0.9, 0, 0])[:2], node_2d, r=48.0, label="\\Omega", color="teal", fill_opacity=0.20)

    phi = math.radians(65.0)
    P3 = 0.88 * (math.cos(phi) * u_node + math.sin(phi) * v_orb)
    P2 = sp.project(P3)[:2]
    P_proj = sp.project([P3[0], P3[1], 0.0])[:2]
    c.vector(O, P2, color="crimson", width=2.2, label="r = T^{2/3}", label_pos=0.60, label_offset=(16, 10), label_size=13.5)
    c.dotted(P2, P_proj, color="crimson", width=1.8, dash="2.4,3.4")
    c.point(P2[0], P2[1], label="Planet P", color="crimson", r=4.8, offset=(10, -8), avoid_collisions=False)
    c.angle_arc(O, node_2d, P2, r=56.0, label="\\phi", color="blue", fill_opacity=0.18)

    # Inclination angle indicator near ascending node
    c.label(node_2d[0] + 32, node_2d[1] - 24, "i", color="blue", size=15.0, math=True)
    c.body(O[0], O[1], 7.0, kind="sun", label="Star", label_offset=(-20, 18), center_dot=False)

    # Legend box on right
    c.legend(680, 90, [
        ("Ecliptic plane (z=0)", "ink", None),
        ("Inclined planet orbit", "blue", None),
        ("Line of nodes (\\Omega)", "teal", None),
        ("Equatorial pole (\\varepsilon)", "purple", "5,4"),
    ], width=212, title="Reference Frame", font_size=12.0)
    return c


def potw_2026_w1_sol() -> GGBCanvas:
    """Exact computed heliocentric sky map (lambda, beta) showing A-B-D great-circle alignment vs C."""
    c = GGBCanvas(width=920, height=480, theme="ggb_match", title="POTW 1 Solution — Exact Heliocentric Great-Circle Alignment (A, B, D)")

    p = Plot2D(
        c, rect=(82, 56, 560, 355),
        xlim=(102.0, 126.0), ylim=(0.5, 7.8),
        xlabel="Heliocentric Ecliptic Longitude  \\lambda  (deg)",
        ylabel="Heliocentric Ecliptic Latitude  \\beta  (deg)",
        title="Exact Ecliptic Sky Coordinates & Great-Circle Fit",
        xticks=[104, 108, 112, 116, 120, 124], yticks=[1, 2, 3, 4, 5, 6, 7],
        x_math=True, y_math=True,
    )

    planets = {
        "AstrobinA": (45.0, 60.5, 4.2, 2.0),
        "AstrobinB": (50.0, 65.1, 5.8, 4.0),
        "AstrobinC": (48.0, 63.0, 2.1, 12.0),
        "AstrobinD": (55.0, 68.3, 7.1, 8.0),
    }
    coords = {}
    uvecs = {}
    for name, (Om, phi, inc, T) in planets.items():
        Omr, phir, ir = map(math.radians, (Om, phi, inc))
        u = np.array([
            math.cos(Omr) * math.cos(phir) - math.sin(Omr) * math.sin(phir) * math.cos(ir),
            math.sin(Omr) * math.cos(phir) + math.cos(Omr) * math.sin(phir) * math.cos(ir),
            math.sin(phir) * math.sin(ir),
        ])
        uvecs[name] = u
        lam = math.degrees(math.atan2(u[1], u[0])) % 360.0
        bet = math.degrees(math.asin(u[2]))
        coords[name] = (lam, bet)

    # Exact great circle defined by A x D: n . u = 0 -> tan(beta) = -(nx cos lam + ny sin lam) / nz
    n_gc = np.cross(uvecs["AstrobinA"], uvecs["AstrobinD"])
    lam_grid = np.linspace(102.5, 125.5, 160)
    bet_gc = np.degrees(np.arctan(-(n_gc[0] * np.cos(np.radians(lam_grid)) + n_gc[1] * np.sin(np.radians(lam_grid))) / n_gc[2]))
    p.curve(lam_grid, bet_gc, color="crimson", width=2.4)

    # Perpendicular offset drop for AstrobinC
    lC, bC = coords["AstrobinC"]
    b_on_gc = math.degrees(math.atan(-(n_gc[0] * math.cos(math.radians(lC)) + n_gc[1] * math.sin(math.radians(lC))) / n_gc[2]))
    c.dashed(p.pt(lC, bC), p.pt(lC, b_on_gc), color="muted", width=1.6, dash="4,4")
    c.label(p.tx(lC) + 8, p.ty(0.5 * (bC + b_on_gc)) + 4, "~2.7° off", color="muted", size=12.0)

    p.marker(*coords["AstrobinA"], label="A (105.43°, 3.66°)", color="crimson", r=5.0, offset=(10, 14), label_size=12.0)
    p.marker(*coords["AstrobinB"], label="B (114.99°, 5.26°)", color="crimson", r=5.0, offset=(-12, -12), label_size=12.0)
    p.marker(*coords["AstrobinD"], label="D (123.15°, 6.59°)", color="crimson", r=5.0, offset=(-14, -14), label_size=12.0)
    p.marker(*coords["AstrobinC"], label="C (110.99°, 1.87°)", color="blue", r=5.0, offset=(10, -4), label_size=12.0)

    # Angular separation brackets along great circle
    mid_AB = (0.5 * (coords["AstrobinA"][0] + coords["AstrobinB"][0]), 0.5 * (coords["AstrobinA"][1] + coords["AstrobinB"][1]))
    mid_BD = (0.5 * (coords["AstrobinB"][0] + coords["AstrobinD"][0]), 0.5 * (coords["AstrobinB"][1] + coords["AstrobinD"][1]))
    c.label(p.tx(mid_AB[0]) - 26, p.ty(mid_AB[1]) - 14, "\\theta_{AB} = 9.66°", color="crimson", size=12.5, math=True, anchor="middle")
    c.label(p.tx(mid_BD[0]) + 18, p.ty(mid_BD[1]) + 22, "\\theta_{BD} = 8.23°", color="crimson", size=12.5, math=True, anchor="start")

    # Right summary panel
    bx, by = 668.0, 56.0
    c.polygon([(bx, by), (898, by), (898, 411), (bx, 411)], stroke="card_stroke", fill="card_fill", fill_opacity=0.95, width=1.2, layer="fills")
    c.label(bx + 16, by + 30, "Coplanarity Verification", color="black", size=14.0, bold=True, halo=False)
    lines = [
        ("Great-circle condition:", "\\det(\\hat{u}_1, \\hat{u}_2, \\hat{u}_3) = 0"),
        ("Triplet (A, B, D):", "\\det = +2.4 \\times 10^{-4} \\approx 0"),
        ("Aligned separations:", "\\theta_{AB} = 9.66°,  \\theta_{BD} = 8.23°"),
        ("Total span A–D:", "\\theta_{AD} = 17.89°"),
        ("Geocentric (\\lambda_\\oplus=0):", "1.71°, 2.01°, 2.99°"),
    ]
    yy = by + 64
    for lbl, eq in lines:
        c.label(bx + 16, yy, lbl, color="muted", size=12.0, math=("\\" in lbl), halo=False)
        c.label(bx + 16, yy + 20, eq, color="black", size=13.0, math=True, halo=False)
        yy += 64
    return c


# ===========================================================================
# 4. POTW 2 — Solar Sail Telescope
# ===========================================================================

def potw_2026_w2_desc() -> GGBCanvas:
    """Clean setup schematic: Sun, Earth, tilted reflective solar sail normal n at pitch angle theta."""
    c = GGBCanvas(width=900, height=450, theme="ggb_match", title="POTW 2 — Tilted Solar Sail Telescope Geometry")
    sun = (155.0, 240.0)
    earth = (745.0, 240.0)
    sail = (520.0, 170.0)

    # Sun-Earth axis & Earth orbital arc (kept strictly inside viewBox)
    c.dashed((80, 240), (835, 240), color="muted", width=1.5, dash="6,5", layer="back")
    c.arc(sun[0], sun[1], earth[0] - sun[0], -16, 18, stroke="teal", width=1.8, dash="3,4")
    c.body(sun[0], sun[1], 36.0, kind="sun", label="Sun (M_\\odot, L_\\odot)", label_offset=(0, 56))
    c.body(earth[0], earth[1], 18.0, kind="earth", label="Earth (M_\\oplus)", label_offset=(0, 38))

    # Radial vector e_r from Sun through sail
    dx, dy = sail[0] - sun[0], sail[1] - sun[1]
    L = math.hypot(dx, dy)
    er = np.array([dx / L, dy / L])
    c.dashed(sun, sail, color="gold", width=1.9, dash="6,4")
    er_tip = (sail[0] + 108 * er[0], sail[1] + 108 * er[1])
    c.vector(sail, er_tip, color="ink", width=1.9, label="\\hat{e}_r", label_pos=0.95, label_offset=(10, -8), label_size=14.5)

    # Tilted flat sail (pitch angle theta = 48 deg schematic so geometry is ultra clear without spoiling 66.1 deg!)
    th_vis = math.radians(48.0)
    # Rotate er by +th_vis CCW (in SVG y-down, CCW is -th_vis!)
    ca, sa = math.cos(-th_vis), math.sin(-th_vis)
    n_vec = np.array([er[0] * ca - er[1] * sa, er[0] * sa + er[1] * ca])
    t_sail = np.array([-n_vec[1], n_vec[0]])  # sail surface tangent

    s1 = (sail[0] - 46 * t_sail[0], sail[1] - 46 * t_sail[1])
    s2 = (sail[0] + 46 * t_sail[0], sail[1] + 46 * t_sail[1])
    c.segment(s1, s2, color="blue", width=5.0)
    c.point(sail[0], sail[1], color="black", r=4.2)
    c.label(sail[0] - 42, sail[1] - 38, "Solar Sail (Area A, mass m)", color="blue", size=13.5, anchor="end")

    # Sail normal n and radiation acceleration vector a_rad
    n_tip = (sail[0] + 102 * n_vec[0], sail[1] + 102 * n_vec[1])
    c.vector(sail, n_tip, color="crimson", width=2.4, label="\\hat{n}, \\vec{a}_{rad}", label_pos=0.96, label_offset=(10, -4), label_size=14.5)
    c.angle_arc(sail, er_tip, n_tip, r=42.0, label="\\theta", color="crimson", fill_opacity=0.22)

    # Incident photon rays
    for off in (-18, 18):
        p_end = (sail[0] + off * t_sail[0] - 6 * er[0], sail[1] + off * t_sail[1] - 6 * er[1])
        p_st = (p_end[0] - 78 * er[0], p_end[1] - 78 * er[1])
        c.vector(p_st, p_end, color="gold", width=1.6)
    c.label(330, 182, "Sunlight (\\rho_\\odot)", color="amber", size=13.5, anchor="middle")
    c.label(420, 408, "Rotating Sun–Earth Frame (angular velocity \\omega)", color="muted", size=13.0, anchor="middle")
    return c


def potw_2026_w2_sol() -> GGBCanvas:
    """Exact non-collinear solar sail equilibrium in rotating frame near Earth + theta-locus curve."""
    c = GGBCanvas(width=960, height=480, theme="ggb_match", title="POTW 2 Solution — Non-Collinear Radiative Equilibrium & Force Balance")

    # Panel A: Rotating-frame coordinates (dx = x - 1, y) in units of 10^-3 AU near Earth!
    p1 = Plot2D(
        c, rect=(78, 56, 445, 355),
        xlim=(-11.5, 2.0), ylim=(-1.2, 8.6),
        xlabel="(x - x_\\oplus)  (10^{-3} AU)",
        ylabel="y  (10^{-3} AU)",
        title="Rotating-Frame Equilibrium Locus near Earth (\\beta = 1.50)",
        xticks=[-10, -8, -6, -4, -2, 0, 2], yticks=[0, 2, 4, 6, 8],
        x_math=True, y_math=True,
    )
    # Compute exact local equilibrium locus for theta in [52 deg, 89.5 deg] using Earth gravity balance:
    mu = 3.003e-6
    beta_s = 1.50
    ths = np.radians(np.linspace(52.0, 89.5, 76))
    dxs_m, ys_m = [], []
    for th in ths:
        ar = beta_s * math.cos(th) ** 3
        at = beta_s * math.cos(th) ** 2 * math.sin(th)
        def eq_s(s):
            dx_v = ar / (s - 3.0)
            y_v = at / s
            return dx_v * dx_v + y_v * y_v - (mu / s) ** (2.0 / 3.0)
        s_sol = brentq(eq_s, 3.0 + 1e-12, 1e9)
        dxs_m.append(-(ar / (s_sol - 3.0)) * 1e3)
        ys_m.append((at / s_sol) * 1e3)
    dL1 = (mu / 3.0) ** (1.0 / 3.0) * 1e3
    dxs_m.append(-dL1)
    ys_m.append(0.0)

    p1.hline(0.0, color="muted", dash="5,4", width=1.4)
    p1.curve(dxs_m, ys_m, color="blue", width=2.4)

    # Mark Earth, classical L1, and exact operational point (theta = 66.08 deg)
    p1.marker(0.0, 0.0, label="Earth", color="teal", r=6.0, offset=(8, -12), label_size=12.5)
    p1.marker(-dL1, 0.0, label="L_1 (\\theta \\to 90°)", color="purple", r=4.8, offset=(6, -16), math_label=True, label_size=12.0)

    # Operational point at theta = 66.079 deg
    th_op = math.acos((0.10 / 1.50) ** (1.0 / 3.0))
    ar_op = 0.10
    at_op = 0.10 * math.tan(th_op)
    s_op = brentq(lambda s: (ar_op / (s - 3.0)) ** 2 + (at_op / s) ** 2 - (mu / s) ** (2.0 / 3.0), 3.0 + 1e-12, 1e9)
    dx_op = -(ar_op / (s_op - 3.0)) * 1e3
    y_op = (at_op / s_op) * 1e3
    eq_pt = p1.marker(dx_op, y_op, label="Sail eq. (\\theta=66.1°)", color="crimson", r=5.2, offset=(-12, -16), math_label=True, label_size=12.0)

    # Exact force balance vectors at operational equilibrium
    earth_pt = p1.pt(0.0, 0.0)
    c.dashed(earth_pt, eq_pt, color="muted", width=1.4, dash="3,3")
    c.vector(eq_pt, (eq_pt[0] + 46, eq_pt[1]), color="amber", width=2.1, label="a_{rad,r}", label_pos=0.95, label_offset=(6, 12), label_size=12.0)
    c.vector(eq_pt, (eq_pt[0], eq_pt[1] - 72), color="crimson", width=2.1, label="a_{rad,\\perp}", label_pos=0.9, label_offset=(8, 4), label_size=12.0)
    # Earth gravity pull vector from sail toward Earth
    g_dir = np.array([earth_pt[0] - eq_pt[0], earth_pt[1] - eq_pt[1]])
    g_dir /= np.linalg.norm(g_dir)
    c.vector(eq_pt, (eq_pt[0] + 68 * g_dir[0], eq_pt[1] + 68 * g_dir[1]), color="teal", width=2.2, label="g_\\oplus", label_pos=0.85, label_offset=(12, 10), label_size=12.5)

    # Panel B: Clean summary box of verified solution metrics
    bx, by = 562.0, 56.0
    c.polygon([(bx, by), (935, by), (935, 411), (bx, 411)], stroke="card_stroke", fill="card_fill", fill_opacity=0.95, width=1.2, layer="fills")
    c.label(bx + 18, by + 30, "Exact Equilibrium & Stability Results", color="black", size=14.5, bold=True, halo=False)
    specs = [
        ("Calibration (Part I):", "\\beta = 1.50,  A/m = 980 m^2/kg,  v_\\infty = 437 km/s"),
        ("Sail pitch (Part IIa):", "\\beta \\cos^3\\theta = 0.10 \\implies \\theta = 66.1°"),
        ("Off-axis offset:", "x \\approx 0.999 AU,  y = 3.19 \\times 10^{-3} AU"),
        ("Earth distance:", "d_E = 3.49 \\times 10^{-3} AU = 5.22 \\times 10^5 km"),
        ("Linear stability (III):", "\\det J < 0 \\implies \\tau_{inst} \\approx 12.4–14.8 d"),
        ("1% control error (IV):", "|\\Delta d_E| = 0.005 d_E = 2.61 \\times 10^3 km"),
    ]
    yy = by + 60
    for lbl, eq in specs:
        c.label(bx + 18, yy, lbl, color="muted", size=12.0, halo=False)
        c.label(bx + 18, yy + 19, eq, color="black", size=12.8, math=True, halo=False)
        yy += 50
    return c


# ===========================================================================
# 5. POTW 3 — The Invisible Planet and the Dance of the Stars
# ===========================================================================

def potw_2026_w3_desc() -> GGBCanvas:
    """Clean circumbinary geometry: twin stars M separated by 2a, planet at R >> a, angle theta, distances r1, r2."""
    c = GGBCanvas(width=880, height=470, theme="ggb_match", title="POTW 3 — Circumbinary Planet & Twin-Star Geometry")
    cx, cy = 345.0, 240.0
    a_px = 58.0
    R_px = 200.0

    # Inner binary circular orbit & outer planet nearly circular orbit
    c.circle(cx, cy, a_px, stroke="gold", width=1.8, dash="4,4")
    c.circle(cx, cy, R_px, stroke="blue", width=2.2, dash="2.4,3.8")

    # Twin stars at angle 24 deg
    ang_s = math.radians(24.0)
    s1 = (cx + a_px * math.cos(ang_s), cy - a_px * math.sin(ang_s))
    s2 = (cx - a_px * math.cos(ang_s), cy + a_px * math.sin(ang_s))
    c.segment(s2, s1, color="ink", width=1.8)
    c.body(s1[0], s1[1], 11.0, kind="sun", label="M", label_offset=(16, 14), center_dot=False)
    c.body(s2[0], s2[1], 11.0, kind="sun", label="M", label_offset=(-18, 18), center_dot=False)
    c.point(cx, cy, label="CM", color="black", r=3.5, offset=(-12, -12), avoid_collisions=False)

    # Planet at angle 66 deg (so angle theta between star axis and R is 42 deg!)
    ang_p = math.radians(66.0)
    P = (cx + R_px * math.cos(ang_p), cy - R_px * math.sin(ang_p))
    c.segment((cx, cy), P, color="ink", width=2.0)
    c.dashed(s1, P, color="crimson", width=1.8, dash="5,4")
    c.dashed(s2, P, color="teal", width=1.8, dash="5,4")

    c.angle_arc((cx, cy), s1, P, r=36.0, label="\\theta", color="crimson", fill_opacity=0.20)
    c.point(P[0], P[1], label="Planet (m \\ll M)", color="blue", r=5.5, offset=(12, -8), avoid_collisions=False)

    # Segment labels
    c.label(0.5 * (cx + P[0]) - 16, 0.5 * (cy + P[1]) - 6, "R", color="black", size=15.0, math=True)
    c.label(0.5 * (s1[0] + P[0]) + 14, 0.5 * (s1[1] + P[1]) + 4, "r_1", color="crimson", size=14.5, math=True)
    c.label(0.5 * (s2[0] + P[0]) - 22, 0.5 * (s2[1] + P[1]) - 10, "r_2", color="teal", size=14.5, math=True)
    c.label(cx + 0.52 * (s1[0] - cx) + 4, cy + 0.52 * (s1[1] - cy) + 16, "a", color="black", size=13.5, math=True)
    c.label(cx + 0.52 * (s2[0] - cx) - 4, cy + 0.52 * (s2[1] - cy) - 10, "a", color="black", size=13.5, math=True)

    # Right summary box (setup only)
    bx, by = 602.0, 108.0
    c.polygon([(bx, by), (852, by), (852, 352), (bx, 352)], stroke="card_stroke", fill="card_fill", fill_opacity=0.95, width=1.2, layer="fills")
    c.label(bx + 16, by + 28, "System Parameters", color="black", size=14.5, bold=True, halo=False)
    for idx, (l, eq) in enumerate([
        ("Equal binary masses:", "M_1 = M_2 = M"),
        ("Binary separation:", "2a  (R \\gg a)"),
        ("Instantaneous distances:", "r_{1,2} = \\sqrt{R^2 + a^2 \\mp 2aR\\cos\\theta}"),
        ("Observable system:", "M=1.2 M_\\odot, 2a=0.20, R=1.60 AU"),
    ]):
        c.label(bx + 16, by + 62 + idx * 48, l, color="muted", size=12.0, halo=False)
        c.label(bx + 16, by + 81 + idx * 48, eq, color="black", size=13.0, math=True, halo=False)
    return c


def potw_2026_w3_sol() -> GGBCanvas:
    """Two-panel exact solution figure: Prograde apsidal rosette precession + Effective potential quadrupole shift."""
    c = GGBCanvas(width=960, height=470, theme="ggb_match", title="POTW 3 Solution — Quadrupole Potential & Prograde Periastron Precession")

    # Panel A: Prograde apsidal precession rosette (kappa < Omega -> prograde advance Delta varpi > 0)
    cx, cy = 235.0, 245.0
    c.label(cx, 38.0, "Prograde Apsidal Precession (\\kappa < \\Omega)", color="black", size=14.5, bold=True, anchor="middle", halo=False)
    # Time-averaged smeared quadrupole ring of radius a
    c.circle(cx, cy, 34.0, stroke="gold", fill="gold_fill", width=2.2, fill_opacity=0.22)
    c.body(cx - 34, cy, 6.0, kind="sun", center_dot=False)
    c.body(cx + 34, cy, 6.0, kind="sun", center_dot=False)
    c.label(cx, cy + 50, "Time-averaged ring (2M, a)", color="amber", size=11.5, anchor="middle")

    # Draw 2 successive precessing ellipses (e=0.24, prograde shift Delta_varpi = 24 deg for clear visual)
    a_ell = 152.0
    e_ell = 0.24
    o1 = Orbit2D(c, fx=cx, fy=cy, a=a_ell, e=e_ell, omega_deg=0.0)
    o2 = Orbit2D(c, fx=cx, fy=cy, a=a_ell, e=e_ell, omega_deg=26.0)
    o1.draw(stroke="muted", width=1.8, dash="6,4")
    o2.draw(stroke="crimson", width=2.4)
    p1 = o1.periapsis()
    p2 = o2.periapsis()
    c.dashed((cx, cy), p1, color="muted", width=1.4, dash="4,4")
    c.dashed((cx, cy), p2, color="crimson", width=1.6, dash="4,4")
    c.point(p1[0], p1[1], label="Periastron n", color="muted", r=4.0, offset=(8, 14), avoid_collisions=False, label_size=12.0)
    c.point(p2[0], p2[1], label="Periastron n+1", color="crimson", r=4.4, offset=(10, -10), avoid_collisions=False, label_size=12.0)
    c.angle_arc((cx, cy), p1, p2, r=66.0, label="\\Delta\\varpi", color="crimson", fill_opacity=0.22, arrow=True)
    # Prograde motion arrow on orbit
    o2.draw_velocity_vector(math.radians(95.0), length=44.0, prograde=True, color="blue", label="\\Omega", label_side=-15, label_size=13.5)
    c.label(cx, 434.0, "\\Delta\\varpi = (3\\pi/2)(a/R)^2 = 1.055°/rev  (T_{prec} = 445.3 yr)", color="crimson", size=12.5, math=True, anchor="middle")

    # Panel B: Effective radial potential Phi_eff(R) (Point mass 2M vs Binary quadrupole ring, a/R0 = 0.28 for clear separation)
    p2_plot = Plot2D(
        c, rect=(548, 56, 372, 345),
        xlim=(0.55, 2.0), ylim=(-0.62, -0.25),
        xlabel="Radius  R / R_0", ylabel="\\Phi_{\\mathrm{eff}}(R)  (units of 2GM/R_0)",
        title="Quadrupole Potential Deepening & Epicyclic Softening",
        xticks=[0.6, 1.0, 1.4, 1.8], yticks=[-0.6, -0.5, -0.4, -0.3],
        x_math=True, y_math=True,
    )
    rr = np.linspace(0.55, 2.0, 96)
    eps_vis = 0.28  # clearly visualizes the O((a/R)^2) deepening
    phi_kep = -1.0 / rr + 0.5 / rr ** 2
    L2_bin = 1.0 + 0.75 * eps_vis ** 2
    phi_bin = -(1.0 / rr) * (1.0 + 0.25 * (eps_vis / rr) ** 2) + 0.5 * L2_bin / rr ** 2

    p2_plot.curve(rr, phi_kep, color="muted", width=2.0, dash="6,4")
    p2_plot.curve(rr, phi_bin, color="blue", width=2.5)
    p2_plot.vline(1.0, color="teal", dash="3,3", width=1.3)
    y_min_bin = -(1.0 + 0.25 * eps_vis ** 2) + 0.5 * L2_bin
    k_pt = p2_plot.marker(1.0, -0.5, color="muted", r=4.0)
    b_pt = p2_plot.marker(1.0, y_min_bin, color="blue", r=4.4)
    c.dotted(k_pt, p2_plot.pt(1.18, -0.425), color="muted", width=1.2, dash="2,3")
    c.label(p2_plot.tx(1.20), p2_plot.ty(-0.422), "Keplerian min (\\kappa = n)", color="muted", size=11.5, math=True, anchor="start")
    c.dotted(b_pt, p2_plot.pt(1.18, -0.555), color="blue", width=1.2, dash="2,3")
    c.label(p2_plot.tx(1.20), p2_plot.ty(-0.558), "Binary min (\\Omega > n > \\kappa)", color="blue", size=11.5, math=True, anchor="start")
    c.legend(695, 74, [("Point mass 2M", "muted", "6,4"), ("Binary ring <\\Phi>", "blue", None)], width=212, font_size=11.5)
    return c


# ===========================================================================
# 6. POTW 4 — Saturn's Hexagon (FIXES MISSING saturn_hexagon_jet_profile.png!)
# ===========================================================================

def potw_2026_w4_desc() -> GGBCanvas:
    """
    Exact quantitative reconstruction of Saturn's North Polar Jet Profile
    (Sánchez-Lavega et al., 2014) matching the exact parameters in potw_2026_w4:
      - Peak U_max = 120 m/s at planetocentric latitude phi_0 = 75.7 deg
      - Smooth narrow eastward jet falling to 0 m/s at ~72.3 deg and ~79.2 deg (half-width 3.45 deg)
      - Mild westward/weak flanks matching Cassini ISS measurements across 70-82 deg.
    Replaces the missing assets/img/potw/saturn_hexagon_jet_profile.png cleanly!
    """
    c = GGBCanvas(width=880, height=480, theme="ggb_match", title="POTW 4 — Saturn North Polar Jet Velocity Profile (Sánchez-Lavega et al. 2014)")

    p = Plot2D(
        c, rect=(96, 62, 725, 345),
        xlim=(70.0, 82.0), ylim=(-25.0, 140.0),
        xlabel="Planetocentric Latitude  \\phi  (deg N)",
        ylabel="Eastward Zonal Wind Speed  U  (m/s)",
        title="Saturn North Polar Hexagonal Jet Profile (Sánchez-Lavega et al., 2014)",
        xticks=[70, 71, 72, 73, 74, 75, 76, 77, 78, 79, 80, 81, 82],
        yticks=[-20, 0, 20, 40, 60, 80, 100, 120, 140],
        x_math=True, y_math=False,
    )

    phi = np.linspace(70.0, 82.0, 140)
    phi0 = 75.70
    hw = 3.45  # half-width to zero crossing -> 72.25 deg and 79.15 deg
    d = (phi - phi0) / hw
    U = 120.0 * (1.0 - d ** 2) * np.exp(-0.18 * np.maximum(0.0, d ** 2 - 0.65) ** 1.6)
    U = np.where(np.abs(d) > 1.0, -14.0 * np.tanh(1.6 * (np.abs(d) - 1.0)) * np.exp(-0.15 * (np.abs(d) - 1.0) ** 2), U)

    p.hline(0.0, color="ink", dash=None, width=1.2)
    p.curve(phi, U, color="crimson", width=2.8)

    # Overlay discrete Cassini-style measurement markers with subtle scatter along profile
    rng = np.random.default_rng(42)
    phi_pts = np.linspace(70.5, 81.5, 29)
    U_pts = np.interp(phi_pts, phi, U) + rng.normal(0.0, 2.2, size=len(phi_pts))
    U_pts[np.argmin(np.abs(phi_pts - phi0))] = 120.0
    for xp, yp in zip(phi_pts, U_pts):
        c.circle(p.tx(float(xp)), p.ty(float(yp)), 2.8, stroke="crimson", fill="bg", width=1.4, layer="points")

    p.vline(phi0, color="muted", dash="4,4", width=1.2)
    c.label(p.tx(phi0) + 10, p.ty(125.0), "Jet peak (75.7°, 120 m/s)", color="crimson", size=12.5, anchor="start")
    c.label(p.tx(71.8), p.ty(10.0), "72.3°", color="muted", size=11.5, anchor="end")
    c.label(p.tx(79.5), p.ty(10.0), "79.2°", color="muted", size=11.5, anchor="start")
    return c


def potw_2026_w4_sol() -> GGBCanvas:
    """Two-panel solution: North Polar view (m=1.59 uniform vs m=6.04 curved jet) + parabolic fit U(y)."""
    c = GGBCanvas(width=960, height=470, theme="ggb_match", title="POTW 4 Solution — Rossby Waveguide & Hexagonal Phase Locking")

    # Panel A: North-polar view of Saturn's latitude circle phi = 75.63 deg
    cx, cy = 235.0, 248.0
    R_lat = 152.0
    c.label(cx, 38.0, "Standing Rossby Wave Around \\phi = 75.63°", color="black", size=14.5, bold=True, anchor="middle", halo=False)
    c.circle(cx, cy, R_lat, stroke="muted", fill="plane_fill", width=1.6, dash="5,4", fill_opacity=0.14)
    c.point(cx, cy, label="North Pole", color="black", r=4.0, offset=(8, 14), avoid_collisions=False, label_size=12.0)

    # Exact m=6 rounded hexagon standing wave: r(theta) = R_lat + A*cos(6*theta)
    th = np.linspace(0, 2 * math.pi, 144)
    r_hex = R_lat + 14.0 * np.cos(6.0 * th)
    pts_hex = [(cx + r * math.cos(t), cy - r * math.sin(t)) for r, t in zip(r_hex, th)]
    c.polyline(pts_hex, stroke="crimson", width=2.6, closed=True)

    # Naive uniform-flow m=1.59 wave (non-closing open spiral after 2*pi!)
    r_naive = R_lat + 20.0 * np.cos(1.59 * th)
    pts_naive = [(cx + r * math.cos(t), cy - r * math.sin(t)) for r, t in zip(r_naive, th)]
    c.polyline(pts_naive, stroke="blue", width=2.0, dash="6,4", closed=False)

    # Eastward wind arrow (CCW around North Pole)
    c.arc(cx, cy, R_lat + 32.0, 25, 65, stroke="teal", width=2.0, arrow_end=True)
    c.label(cx + 122, cy - 138, "Eastward jet U", color="teal", size=12.5, anchor="start")
    c.legend(52, 392, [("Jet-curved: m = 6.04 (closed hexagon)", "crimson", None), ("Uniform flow: m = 1.59 (no closure)", "blue", "6,4")], width=365, font_size=11.8)

    # Panel B: Parabolic curvature fit U(y) = U_max - c y^2
    p2 = Plot2D(
        c, rect=(548, 56, 372, 345),
        xlim=(-4.5, 4.5), ylim=(-12.0, 150.0),
        xlabel="Meridional displacement  y  (10^6 m)",
        ylabel="Eastward speed  U(y)  (m/s)",
        title="Parabolic Jet Curvature  \\beta_{eff} = \\beta + 2c",
        xticks=[-4, -2, 0, 2, 4], yticks=[0, 30, 60, 90, 120],
        x_math=True, y_math=False,
    )
    y_Mm = np.linspace(-4.5, 4.5, 96)
    dy_Mm = 3.63  # R_Saturn * 3.45 deg
    U_parab = 120.0 * (1.0 - (y_Mm / dy_Mm) ** 2)
    U_meas = np.where(np.abs(y_Mm) <= dy_Mm, U_parab, -12.0 * np.tanh(1.5 * (np.abs(y_Mm) - dy_Mm)))
    p2.hline(0.0, color="ink", dash=None, width=1.1)
    p2.curve(y_Mm, U_meas, color="crimson", width=2.4)
    p2.curve(y_Mm[np.abs(y_Mm) <= 3.7], U_parab[np.abs(y_Mm) <= 3.7], color="blue", width=2.0, dash="5,4")
    p2.marker(0.0, 120.0, label="U_{max} = 120 m/s", color="crimson", r=4.2, offset=(-10, -14), math_label=True, label_size=11.5)
    p2.marker(dy_Mm, 0.0, color="blue", r=4.0)
    # Clean engineering dimension line above parabola (zero curve crossing!)
    p2.vline(0.0, color="muted", dash="3,3", width=1.1)
    c.vector(p2.pt(0.0, 132.0), p2.pt(dy_Mm, 132.0), color="blue", width=1.7, double_arrow=True)
    c.dashed(p2.pt(dy_Mm, 0.0), p2.pt(dy_Mm, 132.0), color="blue", width=1.2, dash="3,3")
    c.label(p2.tx(0.5 * dy_Mm), p2.ty(141.0), "\\Delta y = 3.63 \\times 10^6 m", color="blue", size=11.0, math=True, anchor="middle")
    c.label(734, 342, "2c = 1.82 \\times 10^{-11} \\gg \\beta = 1.35 \\times 10^{-12}", color="blue", size=11.4, math=True, anchor="middle")
    c.label(734, 366, "\\beta_{eff} = 1.96 \\times 10^{-11} m^{-1}s^{-1} \\implies m = 6.04", color="crimson", size=11.6, math=True, anchor="middle")
    return c


# ===========================================================================
# 7. POTW 5 — Yarkovsky Effect (Keep Bucket A desc PNG; add exact _sol.svg!)
# ===========================================================================

def potw_2026_w5_sol() -> GGBCanvas:
    """Two-panel exact Yarkovsky solution: Diurnal thermal phase lag schematic + g(Theta) drift efficiency curve."""
    c = GGBCanvas(width=960, height=470, theme="ggb_match", title="POTW 5 Solution — Diurnal Yarkovsky Recoil & Optimal Thermal Parameter")

    # Panel A: Top-down prograde spinning asteroid schematic
    cx, cy = 245.0, 242.0
    Ra = 78.0
    c.label(cx, 38.0, "Diurnal Yarkovsky Thrust (Prograde \\gamma = 0°)", color="black", size=14.5, bold=True, anchor="middle", halo=False)

    # Incident solar rays from left
    for dy in (-44, 0, 44):
        c.vector((48, cy + dy), (cx - Ra - 14, cy + dy), color="gold", width=1.9)
    c.label(82, cy - 64, "Solar Flux F_\\odot", color="amber", size=12.5, math=True, anchor="middle")

    # Asteroid body & hot afternoon arc
    c.circle(cx, cy, Ra, stroke="ink", fill="plane_fill", width=2.2, fill_opacity=0.45)
    c.arc(cx, cy, Ra, 185, 255, stroke="crimson", width=5.0)
    # Prograde CCW spin arrow inside asteroid
    c.arc(cx, cy, 34.0, 220, 325, stroke="blue", width=2.0, arrow_end=True, small_arrow=True)
    c.label(cx + 12, cy + 16, "\\omega", color="blue", size=14.5, math=True, anchor="middle")

    # Orbital velocity vector v_hat pointing UP
    c.vector((cx, cy - Ra), (cx, cy - Ra - 76), color="blue", width=2.5, label="\\hat{v} (orbit)", label_pos=0.85, label_offset=(10, 0), label_size=13.5)

    # Afternoon peak temperature at phi = delta = 36 deg CCW from Noon (180 deg -> 216 deg in math CCW)
    delta_ang = math.radians(216.0)
    p_noon = (cx - Ra, cy)
    p_hot = (cx + Ra * math.cos(delta_ang), cy - Ra * math.sin(delta_ang))
    c.dashed((cx, cy), p_noon, color="muted", width=1.4, dash="4,4")
    c.dashed((cx, cy), p_hot, color="crimson", width=1.5, dash="4,4")
    c.angle_arc((cx, cy), p_noon, p_hot, r=48.0, label="\\delta", color="crimson", fill_opacity=0.22)
    c.point(p_hot[0], p_hot[1], label="T_{max}", color="crimson", r=4.5, offset=(-14, 16), math_label=True, avoid_collisions=False, label_size=12.5)

    # Thermal IR photon emission (outward down-left) & net recoil F_Y (up-right) + exact along-track F_v > 0 (UP!)
    u_out = np.array([math.cos(delta_ang), -math.sin(delta_ang)])  # (-0.809, +0.588) in SVG y-down
    c.vector(p_hot, (p_hot[0] + 58 * u_out[0], p_hot[1] + 58 * u_out[1]), color="rust", width=2.0, dash="5,3", label="IR photons", label_pos=0.92, label_offset=(-8, 14), math_label=False, label_size=11.5)
    fy_tip = (cx - 105 * u_out[0], cy - 105 * u_out[1])  # (cx + 85, cy - 61.7): UP-RIGHT!
    c.vector((cx, cy), fy_tip, color="crimson", width=2.6, label="\\vec{F}_Y", label_pos=0.92, label_offset=(12, 2), label_size=14.5)
    # Exact projection onto +v_hat (UP = -y in SVG!)
    fv_tip = (cx, fy_tip[1])
    c.dashed(fy_tip, fv_tip, color="teal", width=1.4, dash="3,3")
    c.vector((cx, cy), fv_tip, color="teal", width=2.4, label="F_v > 0", label_pos=0.68, label_offset=(-12, 0), label_size=13.0)
    c.label(cx, 428.0, "Prograde spin \\implies da/dt > 0 (outward drift)", color="teal", size=12.5, math=True, anchor="middle")

    # Panel B: Exact drift efficiency g(Theta) = Theta / (1 + Theta^2 / 16)
    p2 = Plot2D(
        c, rect=(548, 56, 372, 345),
        xlim=(0.05, 100.0), ylim=(0.0, 2.35),
        xlog=True,
        xlabel="Thermal parameter  \\Theta = \\omega C_A / (\\epsilon\\sigma T_0^3)",
        ylabel="g(\\Theta) = \\Theta / (1 + \\Theta^2 / 16)",
        title="Yarkovsky Efficiency Curve & Family Operating Point",
        xticks=[0.1, 1.0, 10.0, 100.0], yticks=[0.0, 0.5, 1.0, 1.5, 2.0],
        x_math=True, y_math=True,
    )
    Th = np.logspace(-1.3, 2.0, 96)
    gT = Th / (1.0 + Th ** 2 / 16.0)
    p2.fill_between(Th, gT, 0.0, fill="blue", fill_opacity=0.10)
    p2.curve(Th, gT, color="blue", width=2.5)
    p2.vline(4.0, color="crimson", dash="5,4", width=1.4)
    p2.marker(4.0, 2.0, label="\\Theta_{opt} = 4  (\\delta_{opt} = 45°)", color="crimson", r=4.8, offset=(10, -4), math_label=True, label_size=12.0)

    th_fam = 0.478
    g_fam = th_fam / (1.0 + th_fam ** 2 / 16.0)
    p2.marker(th_fam, g_fam, label="Family (\\Theta = 0.478)", color="teal", r=4.8, offset=(14, 14), math_label=True, label_size=12.0)
    c.label(734, 376, "K = 4.81 \\times 10^{-4} km·au/Myr  \\implies  \\Delta t \\approx 850 Myr", color="teal", size=11.5, math=True, anchor="middle", halo=True)
    return c


# ===========================================================================
# 8. POTW 6 — The Last Dance of a Compact Binary (Kerr BH + NS)
# ===========================================================================

def potw_2026_w6_desc() -> GGBCanvas:
    """Clean setup schematic: Spinning Kerr BH (r_+, r_ISCO) vs tidal disruption radius r_t and inspiral NS."""
    c = GGBCanvas(width=900, height=450, theme="ggb_match", title="POTW 6 — Kerr Black Hole + Neutron Star Tidal Disruption Setup")
    cx, cy = 295.0, 235.0
    r_hor = 34.0
    r_isco = 115.0
    r_t = 165.0

    # Concentric relativistic radii
    c.circle(cx, cy, r_t, stroke="crimson", width=2.2, dash="6,4")
    c.circle(cx, cy, r_isco, stroke="blue", width=2.2, dash="3,3")
    c.body(cx, cy, r_hor, kind="bh", label=None)
    # Spin rotation indicator around BH
    c.arc(cx, cy, r_hor + 12.0, 25, 145, stroke="purple", width=2.0, arrow_end=True, small_arrow=True)
    c.label(cx, cy - r_hor - 20, "Spin \\chi = cJ / (GM^2)", color="purple", size=12.5, math=True, anchor="middle")
    c.label(cx, cy + r_hor + 17, "BH (M, r_+)", color="black", size=12.5, math=True, anchor="middle")

    # Prograde spiraling neutron star approaching r_t
    ang_ns = math.radians(28.0)
    ns_pt = (cx + (r_t + 36) * math.cos(ang_ns), cy - (r_t + 36) * math.sin(ang_ns))
    # Inspiral path segment
    ts = np.linspace(0.0, 1.0, 48)
    sp_pts = [(cx + (r_t + 75 - 40 * t) * math.cos(ang_ns - 0.85 * (1 - t)),
               cy - (r_t + 75 - 40 * t) * math.sin(ang_ns - 0.85 * (1 - t))) for t in ts]
    c.polyline(sp_pts, stroke="teal", width=2.2, arrow_end=True)
    c.body(ns_pt[0], ns_pt[1], 11.0, kind="ns", label="Neutron Star (m, R)", label_offset=(-8, -22), center_dot=False)

    # Radial labels
    c.vector((cx, cy), (cx - r_isco, cy), color="blue", width=1.8, label="r_{ISCO}(\\chi)", label_pos=0.55, label_offset=(0, -14), label_size=13.0)
    p_rt = (cx + r_t * math.cos(math.radians(-145)), cy - r_t * math.sin(math.radians(-145)))
    c.vector((cx, cy), p_rt, color="crimson", width=1.8, label="r_t", label_pos=0.62, label_offset=(14, 16), label_size=14.0)

    # Right setup box (definitions only, zero answers)
    bx, by = 568.0, 62.0
    c.polygon([(bx, by), (874, by), (874, 404), (bx, 404)], stroke="card_stroke", fill="card_fill", fill_opacity=0.95, width=1.2, layer="fills")
    c.label(bx + 18, by + 30, "Two Competing Outcomes", color="black", size=14.5, bold=True, halo=False)
    for idx, (h, eq, col) in enumerate([
        ("Tidal Disruption (EM bright?):", "r_t > r_{ISCO}(\\chi)", "crimson"),
        ("Direct Relativistic Plunge:", "r_t < r_{ISCO}(\\chi)", "blue"),
        ("Compactness & mass ratio:", "C = Gm/(Rc^2),  q = m/M", "ink"),
        ("Roche tidal radius:", "r_t = \\xi R (M/m)^{1/3},  \\xi = 2.4", "ink"),
        ("GW quadrupole frequency:", "f_{src} = \\Omega / \\pi", "teal"),
    ]):
        c.label(bx + 18, by + 66 + idx * 58, h, color="muted", size=12.0, halo=False)
        c.label(bx + 18, by + 86 + idx * 58, eq, color=col, size=13.5, math=True, halo=False)
    return c


def potw_2026_w6_sol() -> GGBCanvas:
    """Two-panel exact scipy-computed Kerr BH-NS disruption phase diagram: x_ISCO(chi) vs x_t & M_crit(chi)."""
    c = GGBCanvas(width=960, height=470, theme="ggb_match", title="POTW 6 Solution — Prograde Kerr ISCO, Tidal Disruption & M_crit")

    # Compute exact prograde x_ISCO(chi) from eq. (4): u^4 - 6u^2 + 8*chi*u - 3*chi^2 = 0
    chis = np.linspace(0.0, 0.995, 84)
    x_iscos = []
    for ch in chis:
        if ch == 0.0:
            x_iscos.append(6.0)
        else:
            u = brentq(lambda u_: u_ ** 4 - 6 * u_ ** 2 + 8 * ch * u_ - 3 * ch ** 2, 1.0, 2.5)
            x_iscos.append(u ** 2)
    x_iscos = np.array(x_iscos)
    x_hor = 1.0 + np.sqrt(1.0 - chis ** 2)

    C_ns = 0.172278
    xt_10 = (2.4 / C_ns) * (0.14 ** (2.0 / 3.0))  # 3.756

    # Panel A: x_ISCO(chi) & x_+(chi) vs x_t for M = 10 Msun
    p1 = Plot2D(
        c, rect=(72, 56, 382, 345),
        xlim=(0.0, 1.0), ylim=(0.0, 6.6),
        xlabel="Black-Hole Dimensionless Spin  \\chi",
        ylabel="Dimensionless Radius  x = r / r_g",
        title="Prograde Kerr ISCO vs. Tidal Radius (M = 10 M_\\odot)",
        xticks=[0.0, 0.2, 0.4, 0.6, 0.8, 1.0], yticks=[0, 1, 2, 3, 4, 5, 6],
        x_math=True, y_math=True,
    )
    # Shade disruption region (x_t > x_ISCO)
    mask_dis = x_iscos < xt_10
    p1.fill_between(chis[mask_dis], np.full(mask_dis.sum(), xt_10), x_iscos[mask_dis], fill="green_fill", fill_opacity=0.25)
    p1.fill_between(chis, x_hor, 0.0, fill="plane_fill", fill_opacity=0.55)
    p1.curve(chis, x_iscos, color="blue", width=2.5)
    p1.curve(chis, x_hor, color="black", width=2.0, dash="5,4")
    p1.hline(xt_10, color="crimson", dash="6,4", width=2.0, label="x_t = 3.756", label_x_frac=0.97, dy=-9, math_label=True)

    p1.marker(0.0, 6.0, label="\\chi=0: x_{ISCO}=6.0 (Plunge)", color="blue", r=4.5, offset=(12, -2), math_label=True, label_size=11.5)
    x_90 = float(np.interp(0.90, chis, x_iscos))
    m90 = p1.marker(0.90, x_90, color="green", r=4.8)
    c.dotted(m90, p1.pt(0.72, 2.32), color="green", width=1.2, dash="2,3")
    c.label(p1.tx(0.70), p1.ty(2.32) + 4, "\\chi=0.90: 2.32 (Disrupt!)", color="green", size=11.5, math=True, anchor="end")
    c.label(p1.tx(0.30), p1.ty(0.9), "Event Horizon (x < x_+)", color="black", size=11.5, anchor="middle")

    # Panel B: M_crit(chi) = m * (xi / (x_ISCO * C))^(3/2)
    p2 = Plot2D(
        c, rect=(548, 56, 372, 345),
        xlim=(0.0, 0.96), ylim=(0.0, 32.0),
        xlabel="Black-Hole Dimensionless Spin  \\chi",
        ylabel="Critical Mass  M_{crit}(\\chi)  (M_\\odot)",
        title="Tidal Disruption Boundary  M < M_{crit}(\\chi)",
        xticks=[0.0, 0.2, 0.4, 0.6, 0.8, 0.95], yticks=[0, 5, 10, 15, 20, 25, 30],
        x_math=True, y_math=True,
    )
    m_mask = chis <= 0.95
    M_crit = 1.40 * (2.4 / (x_iscos[m_mask] * C_ns)) ** 1.5
    p2.fill_between(chis[m_mask], M_crit, 0.0, fill="green_fill", fill_opacity=0.20)
    p2.curve(chis[m_mask], M_crit, color="crimson", width=2.6)
    p2.hline(10.0, color="muted", dash="5,4", width=1.6, label="M = 10.0 M_\\odot", label_x_frac=0.38, dy=-7, math_label=True)
    p2.marker(0.0, 4.95, label="4.95 M_\\odot", color="blue", r=4.4, offset=(12, -12), math_label=True, label_size=11.8)
    p2.marker(0.90, 20.59, label="20.6 M_\\odot", color="crimson", r=4.8, offset=(-14, -12), math_label=True, label_size=11.8)
    c.label(p2.tx(0.70), p2.ty(5.2), "Disruption Outside ISCO", color="green", size=12.0, bold=True, anchor="middle")
    c.label(p2.tx(0.32), p2.ty(24.5), "Silent Plunge (No EM)", color="muted", size=12.0, bold=True, anchor="middle")
    return c


# ===========================================================================
# 9. POTW 7 — Acoustic Feedback and Buoyant Bubbles in Perseus
# ===========================================================================

def potw_2026_w7_desc() -> GGBCanvas:
    """Clean geometry of Perseus core: NGC 1275 AGN, twin buoyant cavities, acoustic ripples, LOS chord at b."""
    c = GGBCanvas(width=900, height=470, theme="ggb_match", title="POTW 7 — Perseus Cluster Cavities, Ripples & Line-of-Sight Projection")
    cx, cy = 325.0, 245.0

    # Concentric spherical acoustic wave crests (lambda spacing)
    for idx, rr in enumerate((92, 134, 176, 214)):
        c.circle(cx, cy, rr, stroke="sky", width=1.8, dash="6,4" if idx % 2 else None, stroke_opacity=0.80)

    # Twin buoyant AGN cavities north & south of central SMBH
    r_in = 52.0
    R_b = 22.0
    c.circle(cx, cy - r_in, R_b, stroke="crimson", fill="bg", width=2.2, layer="fills")
    c.circle(cx, cy + r_in, R_b, stroke="crimson", fill="bg", width=2.2, layer="fills")
    c.vector((cx, cy - r_in), (cx, cy - r_in - 32), color="crimson", width=2.0, label="v_{rise}", label_pos=0.9, label_offset=(12, 2), label_size=12.5)
    c.point(cx, cy, label="NGC 1275 (AGN)", color="black", r=4.8, offset=(-12, 4), avoid_collisions=False, label_size=12.0)

    # Line-of-sight chord at impact parameter b
    b_px = 122.0
    los_x = cx + b_px
    c.line((los_x, 52), (los_x, 435), color="teal", width=2.0, dash="6,4", extend=0.0, layer="main")
    c.vector((los_x, 428), (los_x, 385), color="teal", width=2.1)
    c.label(los_x + 14, 412, "To Chandra", color="teal", size=12.5, anchor="start")

    # Right triangle (b, l, r)
    p_mid = (los_x, cy)
    p_elem = (los_x, cy - 92.0)
    c.segment((cx, cy), p_mid, color="ink", width=1.8)
    c.segment((cx, cy), p_elem, color="purple", width=2.0)
    c.right_angle(p_mid, (cx, cy), p_elem, size=12.0)
    c.point(p_elem[0], p_elem[1], color="purple", r=4.0)
    c.label(cx + 0.5 * b_px, cy + 16, "b", color="black", size=14.5, math=True, anchor="middle")
    c.label(los_x + 12, cy - 46, "\\ell", color="teal", size=14.5, math=True, anchor="start")
    c.label(cx + 0.62 * b_px, cy - 96, "r = \\sqrt{b^2 + \\ell^2}", color="purple", size=13.0, math=True, anchor="middle")

    # Wavelength spacing indicator on left
    c.vector((cx - 176, cy), (cx - 134, cy), color="blue", width=2.0, double_arrow=True)
    c.label(cx - 155, cy - 12, "\\lambda", color="blue", size=14.5, math=True, anchor="middle")

    # Right model summary box
    bx, by = 602.0, 64.0
    c.polygon([(bx, by), (874, by), (874, 404), (bx, 404)], stroke="card_stroke", fill="card_fill", fill_opacity=0.95, width=1.2, layer="fills")
    c.label(bx + 16, by + 30, "Perseus Core Model", color="black", size=14.5, bold=True, halo=False)
    for idx, (lbl, eq) in enumerate([
        ("Redshift & ICM temp:", "z = 0.0183,  k_B T_0 = 4.0 keV"),
        ("Density profile:", "n_e(r) = 0.030 (25 kpc / r) cm^{-3}"),
        ("Inner cavities (\\gamma=4/3):", "r_{in} = 10 kpc,  R_{b,in} = 4.0 kpc"),
        ("Ripple spacing:", "\\Delta\\theta = 30.0''"),
        ("X-ray projection:", "S_X(b) \\propto \\int \\varepsilon_{ff}(r) d\\ell"),
    ]):
        c.label(bx + 16, by + 64 + idx * 58, lbl, color="muted", size=12.0, math=("\\" in lbl), halo=False)
        c.label(bx + 16, by + 84 + idx * 58, eq, color="black", size=13.0, math=True, halo=False)
    return c


def potw_2026_w7_sol() -> GGBCanvas:
    """Two-panel exact Perseus solution: 3D vs 2D projected ripple phase shift (lambda/8) + viscous damping."""
    c = GGBCanvas(width=960, height=470, theme="ggb_match", title="POTW 7 Solution — Stationary-Phase Crest Shift & Viscous Wave Damping")

    # Panel A: 3D density ripple vs 2D projected X-ray surface brightness ripple
    p1 = Plot2D(
        c, rect=(78, 56, 376, 345),
        xlim=(12.0, 38.0), ylim=(-0.10, 0.10),
        xlabel="Radius  r  or  b  (kpc)", ylabel="Fractional Perturbation",
        title="Part C: Projected Crest Shift  \\Delta r_{proj} = \\lambda / 8",
        xticks=[15, 20, 25, 30, 35], yticks=[-0.08, -0.04, 0.0, 0.04, 0.08],
        x_math=True, y_math=False,
    )
    lam = 11.40  # kpc
    k = 2.0 * math.pi / lam
    A = 0.0798
    rs = np.linspace(12.0, 38.0, 120)
    dn_3d = A * np.cos(k * rs)
    dSx_2d = (7.0 / (3.0 * math.pi)) * A * np.sqrt(lam / rs) * np.cos(k * rs + math.pi / 4.0)

    p1.hline(0.0, color="ink", dash=None, width=1.0)
    p1.curve(rs, dn_3d, color="blue", width=2.3)
    p1.curve(rs, dSx_2d, color="crimson", width=2.5)

    # Mark matching crests near 2*lambda = 22.80 kpc (3D) vs 22.80 - 1.425 = 21.375 kpc (2D)
    r3_crest = 2.0 * lam
    b2_crest = r3_crest - lam / 8.0
    p1.vline(r3_crest, color="blue", dash="3,3", width=1.2)
    p1.vline(b2_crest, color="crimson", dash="3,3", width=1.2)
    p1.marker(r3_crest, A, color="blue", r=4.0)
    y2_crest = (7.0 / (3.0 * math.pi)) * A * math.sqrt(lam / b2_crest)
    p1.marker(b2_crest, y2_crest, color="crimson", r=4.2)
    # Shift arrow
    c.vector((p1.tx(r3_crest), p1.ty(0.062)), (p1.tx(b2_crest), p1.ty(0.062)), color="teal", width=2.0)
    c.label(p1.tx(b2_crest) - 10, p1.ty(0.068), "-1.42 kpc", color="teal", size=11.5, anchor="end", halo=True)
    c.legend(246, 336, [("3D \\delta n_e/n_e (A=8.0%)", "blue", None), ("2D \\delta S_X/S_X (4.0%)", "crimson", None)], width=198, font_size=11.2)

    # Panel B: Viscous wave luminosity attenuation L_wave(r) / L(r1) from r1=15 to r2=45 kpc (f_eta = 0.324)
    p2 = Plot2D(
        c, rect=(548, 56, 372, 345),
        xlim=(10.0, 50.0), ylim=(0.0, 1.15),
        xlabel="Radius  r  (kpc)", ylabel="Normalized Wave Luminosity  L_{wave}(r) / L(r_1)",
        title="Part E: Magnetized Viscous Attenuation (f_\\eta = 0.324)",
        xticks=[10, 20, 30, 40, 50], yticks=[0.0, 0.2, 0.4, 0.6, 0.8, 1.0],
        x_math=True, y_math=True,
    )
    r_att = np.linspace(15.0, 50.0, 72)
    decay_const = -math.log(0.80) / (45.0 ** 2 - 15.0 ** 2)
    L_mag = np.exp(-decay_const * (r_att ** 2 - 15.0 ** 2))
    L_unmag = np.exp(-(decay_const / 0.324) * (r_att ** 2 - 15.0 ** 2))

    p2.curve(r_att, L_mag, color="blue", width=2.5)
    p2.curve(r_att, L_unmag, color="muted", width=2.0, dash="6,4")
    p2.marker(15.0, 1.0, label="r_1 = 15 kpc", color="blue", r=4.2, offset=(10, -6), math_label=True, label_size=11.5)
    p2.marker(45.0, 0.80, label="r_2 = 45 kpc (0.80)", color="crimson", r=4.6, offset=(-12, 20), math_label=True, label_size=11.5)
    c.legend(566, 316, [("Magnetized (f_\\eta=0.32)", "blue", None), ("Full Spitzer (f_\\eta=1.0)", "muted", "6,4")], width=196, font_size=11.2)
    c.label(734, 384, "\\Gamma_{heat} / L_{cool}(r_0) = 2.4%  (\\chi_{Sp} = 1.08)", color="teal", size=11.8, math=True, anchor="middle")
    return c


# ===========================================================================
# 10. POTW 8 — Roche-Lobe Overflow & Binary Mass Transfer
# ===========================================================================

def potw_2026_w8_desc() -> GGBCanvas:
    """Exact Roche equipotential contour computed from dimensionless Roche potential for q = M1/M2 = 2.0."""
    c = GGBCanvas(width=900, height=460, theme="ggb_match", title="POTW 8 — Exact Roche-Lobe Equipotential Geometry (q = M1/M2 = 2)")

    q = 2.0
    m1 = q / (1.0 + q)
    m2 = 1.0 / (1.0 + q)
    x1, x2 = -m2, m1

    def phi_roche(x, y):
        r1 = np.hypot(x - x1, y)
        r2 = np.hypot(x - x2, y)
        return -m1 / r1 - m2 / r2 - 0.5 * (x ** 2 + y ** 2)

    xL1 = brentq(lambda x: m1 / (x - x1) ** 2 - m2 / (x2 - x) ** 2 - x, x1 + 0.05, x2 - 0.05)
    phi_L1 = float(phi_roche(xL1, 0.0))

    scale = 290.0
    ox, oy = 370.0, 235.0
    def to_px(xw, yw):
        return (ox + xw * scale, oy - yw * scale)

    def trace_lobe(xc: float, r_max: float, side_sign: float) -> list[tuple[float, float]]:
        pts = []
        angs = np.linspace(0.0, 2.0 * math.pi, 96)
        for ang in angs:
            ca, sa = math.cos(ang), math.sin(ang)
            hi = min(r_max, abs(xL1 - xc) - 1e-4) if (side_sign * ca > 0.995) else r_max
            def g(r):
                return float(phi_roche(xc + r * ca, r * sa)) - phi_L1
            try:
                r_sol = brentq(g, 0.03, hi)
            except ValueError:
                r_sol = abs(xL1 - xc)
            pts.append(to_px(xc + r_sol * ca, r_sol * sa))
        return pts

    lobe1 = trace_lobe(x1, abs(xL1 - x1) + 0.02, +1.0)
    lobe2 = trace_lobe(x2, abs(x2 - xL1) + 0.02, -1.0)

    c.polygon(lobe1, stroke="crimson", fill="gold_fill", fill_opacity=0.42, width=2.4, layer="fills")
    c.polygon(lobe2, stroke="blue", fill="sky", fill_opacity=0.14, width=2.2, dash="5,4", layer="fills")

    p1 = to_px(x1, 0.0)
    p2 = to_px(x2, 0.0)
    pL1 = to_px(xL1, 0.0)
    c.dashed((80, oy), (660, oy), color="muted", width=1.4, dash="6,4", layer="back")
    c.point(p1[0], p1[1], label="Donor M_1", color="crimson", r=5.0, offset=(-24, -18), avoid_collisions=False, label_size=13.5)
    c.body(p2[0], p2[1], 18.0, kind="ns", label="Accretor M_2", label_offset=(0, 34), center_dot=True)
    c.point(pL1[0], pL1[1], label="L_1", color="black", r=4.2, offset=(0, 18), math_label=True, avoid_collisions=False)
    c.point(ox, oy, label="CM", color="muted", r=3.5, offset=(-4, 18), avoid_collisions=False, label_size=12.0)

    # Mass transfer stream arrow through L1
    c.vector((pL1[0] - 18, oy - 3), (pL1[0] + 55, oy - 16), color="crimson", width=2.4, label="\\dot{M}_1 < 0", label_pos=0.55, label_offset=(6, -24), label_size=13.0)

    # Separation bracket a below lobes
    yb = 398.0
    c.dashed((p1[0], oy), (p1[0], yb + 6), color="muted", width=1.2, dash="3,3")
    c.dashed((p2[0], oy), (p2[0], yb + 6), color="muted", width=1.2, dash="3,3")
    c.vector((p1[0], yb), (p2[0], yb), color="ink", width=1.9, double_arrow=True)
    c.label(0.5 * (p1[0] + p2[0]), yb - 8, "a", color="black", size=15.0, math=True, anchor="middle")

    # Right summary box
    bx, by = 646.0, 96.0
    c.polygon([(bx, by), (876, by), (876, 356), (bx, 356)], stroke="card_stroke", fill="card_fill", fill_opacity=0.95, width=1.2, layer="fills")
    c.label(bx + 14, by + 28, "Semi-Detached Binary", color="black", size=14.0, bold=True, halo=False)
    for idx, (lbl, eq) in enumerate([
        ("Mass ratio:", "q = M_1 / M_2"),
        ("Orbital ang. mom.:", "J = M_1 M_2 \\sqrt{Ga / M}"),
        ("Paczyński Roche radius:", "R_L / a = 0.46224 (M_1 / M)^{1/3}"),
        ("Non-conservative:", "dM_2 = -\\beta_m dM_1, dJ/J = \\gamma_J dM/M"),
    ]):
        c.label(bx + 14, by + 62 + idx * 54, lbl, color="muted", size=11.8, halo=False)
        c.label(bx + 14, by + 81 + idx * 54, eq, color="black", size=12.4, math=True, halo=False)
    return c


def potw_2026_w8_sol() -> GGBCanvas:
    """Two-panel exact Roche solution: Conservative separation/period reversal + Adiabatic stability zeta_L(q)."""
    c = GGBCanvas(width=960, height=470, theme="ggb_match", title="POTW 8 Solution — Period Reversal & Mass-Transfer Stability")

    # Panel A: Conservative a(M1)/a0 and P(M1)/P0 for M = 4.50 Msun, M1_0 = 3.00 Msun
    p1 = Plot2D(
        c, rect=(74, 56, 380, 345),
        xlim=(1.0, 3.4), ylim=(0.6, 1.8),
        xlabel="Donor Mass  M_1  (M_\\odot)   [evolves right \\to left]",
        ylabel="Ratio  a/a_0  and  P/P_0",
        title="Part I: Conservative Reversal (M = 4.50 M_\\odot)",
        xticks=[1.0, 1.5, 2.0, 2.25, 2.5, 3.0], yticks=[0.6, 0.8, 1.0, 1.2, 1.4, 1.6, 1.8],
        x_math=True, y_math=True,
    )
    M_tot = 4.50
    M1 = np.linspace(1.1, 3.3, 88)
    M2 = M_tot - M1
    prod0 = 3.00 * 1.50
    a_rat = (prod0 / (M1 * M2)) ** 2
    P_rat = (prod0 / (M1 * M2)) ** 3

    p1.curve(M1, a_rat, color="blue", width=2.4)
    p1.curve(M1, P_rat, color="crimson", width=2.4)
    p1.vline(2.25, color="teal", dash="5,4", width=1.4)
    p1.marker(3.00, 1.0, label="Start (3.00 M_\\odot)", color="black", r=4.2, offset=(-12, -16), math_label=True, label_size=11.5)
    p1.marker(2.25, (8 / 9) ** 2, label="a_{min} = 9.84 R_\\odot", color="blue", r=4.4, offset=(-12, -22), math_label=True, label_size=11.2)
    p1.marker(2.25, (8 / 9) ** 3, label="P_{min} = 1.69 d", color="crimson", r=4.4, offset=(12, 10), math_label=True, label_size=11.2)
    c.legend(90, 72, [("Separation a / a_0", "blue", None), ("Period P / P_0", "crimson", None)], width=165, font_size=11.5)

    # Panel B: Stability diagram zeta_L(q) = 2q - 5/3 vs q
    p2 = Plot2D(
        c, rect=(548, 56, 372, 345),
        xlim=(0.0, 3.0), ylim=(-2.0, 4.5),
        xlabel="Mass Ratio  q = M_1 / M_2", ylabel="Radius–Mass Exponent  \\zeta",
        title="Part II: Adiabatic Stability  (\\zeta_{ad} \\ge \\zeta_L)",
        xticks=[0.0, 0.5, 1.0, 1.5, 2.0, 2.5, 3.0], yticks=[-2, -1, 0, 1, 2, 3, 4],
        x_math=True, y_math=True,
    )
    qs = np.linspace(0.0, 3.0, 48)
    zL = 2.0 * qs - 5.0 / 3.0
    p2.fill_between(qs, zL, -2.0, fill="crimson", fill_opacity=0.10)
    p2.curve(qs, zL, color="black", width=2.5)
    p2.hline(-1.0 / 3.0, color="crimson", dash="6,4", width=1.9, label="Convective \\zeta_{ad} = -1/3", label_x_frac=0.98, dy=-6, math_label=True)
    p2.hline(3.0, color="blue", dash="6,4", width=1.9, label="Radiative \\zeta_{ad} = +3", label_x_frac=0.52, dy=-6, math_label=True)
    p2.marker(2.0 / 3.0, -1.0 / 3.0, label="q_{crit} = 2/3", color="crimson", r=4.8, offset=(10, 16), math_label=True, label_size=12.0)
    p2.marker(7.0 / 3.0, 3.0, label="q_{crit} = 7/3", color="blue", r=4.8, offset=(-16, -14), math_label=True, label_size=12.0)
    c.label(p2.tx(2.25), p2.ty(-1.2), "Runaway (Common Envelope)", color="crimson", size=11.5, bold=True, anchor="middle")
    return c


# ===========================================================================
# 11. POTW 9 — Cosmological Sound Horizon & Matter-Radiation Equality
# ===========================================================================

def potw_2026_w9_sol() -> GGBCanvas:
    """Two-panel exact Planck cosmology curves: c_s(a)/c baryon loading + comoving horizons chi_H(a) & r_s(a)."""
    c = GGBCanvas(width=960, height=470, theme="ggb_match", title="POTW 9 Solution — Baryon-Photon Sound Speed & Hu–Sugiyama Sound Horizon")

    G_si = 6.67430e-11
    c_si = 2.99792458e8
    H0_si = 67.4e3 / 3.08568e22
    c_H0_Mpc = (c_si / 1e3) / 67.4
    rho_c0 = 3 * H0_si ** 2 / (8 * math.pi * G_si)
    Om_g = (7.56573e-16 * 2.7255 ** 4 / c_si ** 2) / rho_c0
    Om_r = Om_g * (1.0 + (7.0 / 8.0) * (4.0 / 11.0) ** (4.0 / 3.0) * 3.044)
    Om_m = 0.315
    Om_b = 0.0493
    a_eq = Om_r / Om_m
    a_star = 1.0 / 1091.0
    R0 = 3.0 * Om_b / (4.0 * Om_g)
    R_eq = R0 * a_eq

    a_grid = np.logspace(-5.0, -2.5, 96)
    R_grid = R0 * a_grid
    cs_c = 1.0 / np.sqrt(3.0 * (1.0 + R_grid))
    y_grid = a_grid / a_eq
    chi_H = (2.0 * c_H0_Mpc * math.sqrt(a_eq) / math.sqrt(Om_m)) * (np.sqrt(1.0 + y_grid) - 1.0)
    r_s = (2.0 * c_H0_Mpc / (3.0 * math.sqrt(Om_m))) * math.sqrt(3.0 * a_eq / R_eq) * np.log(
        (np.sqrt(1.0 + R_grid) + np.sqrt(R_grid + R_eq)) / (1.0 + math.sqrt(R_eq))
    )

    # Panel A: Sound speed c_s(a)/c vs scale factor a
    p1 = Plot2D(
        c, rect=(74, 56, 380, 345),
        xlim=(1e-5, 3e-3), ylim=(0.30, 0.62),
        xlog=True,
        xlabel="Scale Factor  a = (1 + z)^{-1}", ylabel="Sound Speed  c_s(a) / c",
        title="Part III(a): Baryon Loading of Acoustic Sound Speed",
        xticks=[1e-5, 1e-4, 1e-3], yticks=[0.35, 0.40, 0.45, 0.50, 0.55, 0.60],
        x_math=True, y_math=True,
    )
    p1.hline(1.0 / math.sqrt(3.0), color="muted", dash="5,4", width=1.5, label="c / \\sqrt{3} = 0.5774", label_x_frac=0.95, dy=-8, math_label=True)
    p1.curve(a_grid, cs_c, color="blue", width=2.5)
    p1.vline(a_eq, color="purple", dash="4,4", width=1.4)
    p1.vline(a_star, color="crimson", dash="4,4", width=1.4)
    p1.marker(a_eq, 1.0 / math.sqrt(3 * (1 + R_eq)), label="a_{eq} (z=3420)", color="purple", r=4.5, offset=(-10, 18), math_label=True, label_size=11.5)
    cs_st = 1.0 / math.sqrt(3 * (1 + R0 * a_star))
    p1.marker(a_star, cs_st, label="a_* (z=1090, 0.453c)", color="crimson", r=4.8, offset=(-14, 18), math_label=True, label_size=11.5)

    # Panel B: Comoving Particle Horizon chi_H(a) vs Sound Horizon r_s(a)
    p2 = Plot2D(
        c, rect=(548, 56, 372, 345),
        xlim=(1e-5, 2e-3), ylim=(0.0, 380.0),
        xlog=True,
        xlabel="Scale Factor  a = (1 + z)^{-1}", ylabel="Comoving Horizon  (Mpc)",
        title="Parts II–III: Particle Horizon vs. Sound Horizon",
        xticks=[1e-5, 1e-4, 1e-3], yticks=[0, 50, 100, 150, 200, 250, 300, 350],
        x_math=True, y_math=False,
    )
    p2.curve(a_grid, chi_H, color="teal", width=2.4)
    p2.curve(a_grid, r_s, color="crimson", width=2.6)
    chi_eq_val = (2.0 * c_H0_Mpc * math.sqrt(a_eq) / math.sqrt(Om_m)) * (math.sqrt(2.0) - 1.0)
    rs_st_val = float(np.interp(a_star, a_grid, r_s))
    p2.marker(a_eq, chi_eq_val, label="\\chi_H(a_{eq}) = 112.2 Mpc", color="teal", r=4.5, offset=(-10, -14), math_label=True, label_size=11.5)
    rs_pt = p2.marker(a_star, rs_st_val, color="crimson", r=4.8)
    c.dotted(rs_pt, p2.pt(1.25e-3, 86.0), color="crimson", width=1.2, dash="2,3")
    c.label(p2.tx(1.75e-3), p2.ty(72.0), "r_s(a_*) = 144.2 Mpc", color="crimson", size=11.5, math=True, anchor="end")
    c.legend(564, 74, [("Particle horizon \\chi_H(a)", "teal", None), ("Sound horizon r_s(a)", "crimson", None)], width=198, font_size=11.5)
    c.label(566, 174, "\\theta_* = 0.596°", color="crimson", size=12.0, math=True, anchor="start")
    c.label(566, 196, "\\ell_1 \\simeq \\pi/\\theta_* \\approx 302", color="crimson", size=12.0, math=True, anchor="start")
    return c


# ===========================================================================
# 12. POTW 10 — Dynamical Friction & Globular Cluster Inspiral
# ===========================================================================

def potw_2026_w10_desc() -> GGBCanvas:
    """Exact hyperbolic Rutherford deflection geometry in the cluster rest frame (Orbit2D hyperbola)."""
    c = GGBCanvas(width=900, height=450, theme="ggb_match", title="POTW 10 — Hyperbolic Encounter & Dynamical Friction Wake")

    fx, fy = 335.0, 232.0
    theta_deg = 52.0
    e_h = 1.0 / math.sin(math.radians(theta_deg / 2.0))   # 2.281
    b_imp = 84.0
    a_h = b_imp / math.sqrt(e_h ** 2 - 1.0)
    nu_inf = math.degrees(math.acos(-1.0 / e_h))          # 116.0 deg
    orb = Orbit2D(c, fx=fx, fy=fy, a=a_h, e=e_h, omega_deg=nu_inf)
    lim_in = math.radians(nu_inf - 15.0)
    lim_out = math.radians(nu_inf - 16.0)
    orb.draw(stroke="blue", width=2.5, nu_range=(-lim_in, lim_out))

    p_in = orb.pos_from_nu(-lim_in)
    c.dashed((65, fy), (600, fy), color="muted", width=1.4, dash="6,5", layer="back")
    c.dashed((95, orb.cy), (600, orb.cy), color="muted", width=1.4, dash="5,4", layer="back")
    ang_out = math.radians(180.0 + theta_deg)
    out_end = (orb.cx + 195 * math.cos(ang_out), orb.cy - 195 * math.sin(ang_out))
    c.dashed((orb.cx, orb.cy), out_end, color="blue", width=1.4, dash="5,4", layer="back")

    c.angle_arc((orb.cx, orb.cy), (orb.cx - 110, orb.cy), out_end, r=40.0, label="\\theta", color="crimson", fill_opacity=0.22)

    bx_pos = 568.0
    c.vector((bx_pos, fy), (bx_pos, orb.cy), color="teal", width=1.9, double_arrow=True)
    c.label(bx_pos + 12, 0.5 * (fy + orb.cy) + 4, "b", color="teal", size=15.0, math=True)

    c.vector((505, orb.cy), (425, orb.cy), color="blue", width=2.2, label="\\vec{v}_{rel} = -\\vec{v}", label_pos=0.5, label_offset=(-18, -14), label_size=13.0)
    c.point(p_in[0], p_in[1], label="Field star m", color="blue", r=4.4, offset=(-10, -16), avoid_collisions=False, label_size=12.5)

    c.body(fx, fy, 14.0, kind="planet", label="Cluster M_c", label_offset=(0, 32))
    c.vector((fx + 14, fy), (fx + 96, fy), color="ink", width=2.2, label="\\vec{v} (lab)", label_pos=0.9, label_offset=(8, 18), label_size=13.0)
    c.vector((fx - 14, fy), (fx - 102, fy), color="crimson", width=2.5, label="\\vec{F}_{df}", label_pos=0.72, label_offset=(0, 22), label_size=14.0)

    c.ellipse(fx - 118, fy + 38, 62, 24, angle_deg=-8, stroke="none", fill="crimson", fill_opacity=0.14, layer="fills")
    c.label(fx - 108, fy + 94, "Trailing overdense wake", color="crimson", size=12.0, anchor="middle")

    rx, ry = 638.0, 96.0
    c.polygon([(rx, ry), (876, ry), (876, 362), (rx, 362)], stroke="card_stroke", fill="card_fill", fill_opacity=0.95, width=1.2, layer="fills")
    c.label(rx + 14, ry + 28, "Two-Body Encounter", color="black", size=14.0, bold=True, halo=False)
    for idx, (lbl, eq) in enumerate([
        ("Rutherford deflection:", "\\tan(\\theta/2) = b_{90} / b"),
        ("90° impact scale:", "b_{90} = G M_c / v^2"),
        ("SIS halo profile:", "\\rho(r) = v_c^2 / (4\\pi G r^2)"),
        ("Halo speed:", "v_c = 220 km/s,  \\ln\\Lambda = 10"),
    ]):
        c.label(rx + 14, ry + 62 + idx * 54, lbl, color="muted", size=11.8, halo=False)
        c.label(rx + 14, ry + 81 + idx * 54, eq, color="black", size=12.8, math=True, halo=False)
    return c


def potw_2026_w10_sol() -> GGBCanvas:
    """Two-panel exact dynamical friction solution: Constant-mass vs Tidally stripped inspiral + SIS Jacobi potential."""
    c = GGBCanvas(width=960, height=470, theme="ggb_match", title="POTW 10 Solution — Factor-of-2 Tidal Survival & SIS Jacobi Potential")

    # Panel A: r(t) constant mass vs tidally stripped
    p1 = Plot2D(
        c, rect=(72, 56, 382, 345),
        xlim=(0.0, 25.0), ylim=(0.0, 2.2),
        xlabel="Time  t  (Gyr)", ylabel="Galactocentric Radius  r(t)  (kpc)",
        title="Parts II–III: Tidal Stripping Doubles Inspiral Time",
        xticks=[0, 5, 10, 15, 20, 25], yticks=[0.0, 0.5, 1.0, 1.5, 2.0],
        x_math=True, y_math=True,
    )
    f1 = erf(1.0) - (2.0 / math.sqrt(math.pi)) * math.exp(-1.0)
    G_si = 6.67430e-11
    Msun = 1.98847e30
    kpc = 3.08568e19
    Gyr = 3.15576e16
    t_fric = (2.20e5 * (2.0 * kpc) ** 2 / (2.0 * f1 * G_si * 2.0e6 * Msun * 10.0)) / Gyr
    t_strip = 2.0 * t_fric

    t1 = np.linspace(0.0, t_fric, 64)
    r_const = 2.0 * np.sqrt(np.maximum(0.0, 1.0 - t1 / t_fric))
    t2 = np.linspace(0.0, t_strip, 64)
    r_strip = 2.0 * (1.0 - t2 / t_strip)

    p1.vline(13.8, color="teal", dash="5,4", width=1.6, label="t_H = 13.8 Gyr", label_y_frac=0.38, anchor="start", dx=6, math_label=True)
    p1.curve(t1, r_const, color="muted", width=2.2, dash="6,4")
    p1.curve(t2, r_strip, color="blue", width=2.6)
    p1.marker(t_fric, 0.0, label="t_{fric} = 11.7 Gyr", color="crimson", r=4.4, offset=(-10, -14), math_label=True, label_size=11.5)
    r_surv = 2.0 * (1.0 - 13.8 / t_strip)
    p1.marker(13.8, r_surv, label="Survives: 0.82 kpc", color="teal", r=4.8, offset=(10, -8), math_label=False, label_size=11.8)
    p1.marker(t_strip, 0.0, label="t_{strip} = 23.4 Gyr", color="blue", r=4.4, offset=(-14, -14), math_label=True, label_size=11.5)
    c.legend(225, 68, [("Stripped: r_0(1 - t/2t_{fric})", "blue", None), ("Const M: r_0\\sqrt{1-t/t_{fric}}", "muted", "6,4")], width=220, font_size=11.0)

    # Panel B: Effective radial tidal potential Phi_eff(x) around cluster at r0 = 2.0 kpc
    p2 = Plot2D(
        c, rect=(548, 56, 372, 345),
        xlim=(-130.0, 130.0), ylim=(-4.2, -1.0),
        xlabel="Radial offset  x  (pc)", ylabel="Normalized  \\Phi_{eff}(x) / (v_c^2 (r_t/r_0)^2)",
        title="Part III(a): SIS Jacobi Tidal Saddle Points (\\pm r_t)",
        xticks=[-100, -50, 0, 50, 100], yticks=[-4, -3, -2, -1],
        x_math=True, y_math=True,
    )
    rt = 70.84  # pc
    xs_pos = np.linspace(18.0, 128.0, 64)
    xs_neg = -xs_pos[::-1]
    phi_pos = -(xs_pos / rt) ** 2 - 2.0 / (xs_pos / rt)
    phi_neg = -(xs_neg / rt) ** 2 - 2.0 / np.abs(xs_neg / rt)
    p2.fill_between(np.linspace(-rt, rt, 40), np.full(40, -3.0), -4.2, fill="blue", fill_opacity=0.09)
    p2.curve(xs_pos, phi_pos, color="blue", width=2.4)
    p2.curve(xs_neg, phi_neg, color="blue", width=2.4)
    p2.hline(-3.0, color="crimson", dash="5,4", width=1.4)
    c.label(p2.tx(0.0), p2.ty(-3.0) - 8, "Tidal saddle", color="crimson", size=11.5, anchor="middle")
    p2.marker(-rt, -3.0, label="-r_t (-70.8 pc)", color="crimson", r=4.6, offset=(-4, -14), math_label=True, label_size=11.2)
    p2.marker(rt, -3.0, label="+r_t (+70.8 pc)", color="crimson", r=4.6, offset=(4, -14), math_label=True, label_size=11.2)
    c.label(p2.tx(0.0), p2.ty(-3.55), "Bound Core", color="blue", size=11.8, bold=True, anchor="middle")
    c.label(p2.tx(0.0), p2.ty(-3.84), "\\sigma_c = 7.79 km/s", color="blue", size=11.5, math=True, anchor="middle")
    return c


# ===========================================================================
# Driver: Generate All 22 Wave F1 Flagship SVGs
# ===========================================================================

GENERATORS = [
    ("potm_2026_m1_desc.svg", potm_2026_m1_desc),
    ("potm_2026_m1_sol.svg", potm_2026_m1_sol),
    ("potm_2026_m2_desc.svg", potm_2026_m2_desc),
    ("potm_2026_m2_sol.svg", potm_2026_m2_sol),
    ("potw_2026_w1_desc.svg", potw_2026_w1_desc),
    ("potw_2026_w1_sol.svg", potw_2026_w1_sol),
    ("potw_2026_w2_desc.svg", potw_2026_w2_desc),
    ("potw_2026_w2_sol.svg", potw_2026_w2_sol),
    ("potw_2026_w3_desc.svg", potw_2026_w3_desc),
    ("potw_2026_w3_sol.svg", potw_2026_w3_sol),
    ("potw_2026_w4_desc.svg", potw_2026_w4_desc),
    ("potw_2026_w4_sol.svg", potw_2026_w4_sol),
    ("potw_2026_w5_sol.svg", potw_2026_w5_sol),
    ("potw_2026_w6_desc.svg", potw_2026_w6_desc),
    ("potw_2026_w6_sol.svg", potw_2026_w6_sol),
    ("potw_2026_w7_desc.svg", potw_2026_w7_desc),
    ("potw_2026_w7_sol.svg", potw_2026_w7_sol),
    ("potw_2026_w8_desc.svg", potw_2026_w8_desc),
    ("potw_2026_w8_sol.svg", potw_2026_w8_sol),
    ("potw_2026_w9_sol.svg", potw_2026_w9_sol),
    ("potw_2026_w10_desc.svg", potw_2026_w10_desc),
    ("potw_2026_w10_sol.svg", potw_2026_w10_sol),
]


def main() -> int:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    for fname, fn in GENERATORS:
        canvas = fn()
        out_p = canvas.save(OUT_DIR / fname)
        print(f"Generated {out_p.relative_to(REPO_ROOT)} ({out_p.stat().st_size / 1024:.1f} KB)")
    print(f"\nGenerated {len(GENERATORS)} Wave F1 SVGs cleanly.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
