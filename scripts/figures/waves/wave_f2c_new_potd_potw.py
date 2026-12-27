#!/usr/bin/env python3
"""
Wave F2C Deterministic SVG Generator — New Original POTDs (Days 78–80) & POTWs (Weeks 11–12)
(scripts/figures/waves/wave_f2c_new_potd_potw.py).

Imports exclusively from scripts/figures/ggb_engine.py (`theme="ggb_match"`) so every
figure maintains 1:1 visual parity with Wave F1, Wave F2A, and Wave F2B.
Computes all Keplerian orbits (true focus c = ae), Bateman decay curves, numerical
galactic rosette trajectories, Lindblad resonance curves, cross-dispersed echellograms,
Fisher information profiles, and Rankine-Hugoniot / Sedov-Taylor / snowplow tracks
directly from the exact Python-verified parameters in js/data/rotations_data.js.

Outputs 10 deterministic SVGs:
  - 6 POTD figures -> assets/img/figures/potd/
  - 4 POTW figures -> assets/img/figures/rotations/
"""

from __future__ import annotations

import math
import sys
from pathlib import Path

import numpy as np
from scipy.integrate import solve_ivp

REPO_ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(REPO_ROOT / "scripts" / "figures"))

from ggb_engine import GGBCanvas, Orbit2D, Plot2D  # noqa: E402

POTD_DIR = REPO_ROOT / "assets" / "img" / "figures" / "potd"
ROT_DIR = REPO_ROOT / "assets" / "img" / "figures" / "rotations"

# Canonical IAU / CODATA constants matching tools.html
G_SI = 6.67430e-11
C_SI = 2.99792458e8
K_B = 1.380649e-23
AU_SI = 1.495978707e11
PC_SI = 3.08567758e16
KPC_SI = 1e3 * PC_SI
M_SUN = 1.98847e30
L_SUN = 3.828e26
R_SUN = 6.957e8
T_SUN = 5772.0
DAY_SI = 86400.0
YR_SI = 365.25 * DAY_SI
KYR_SI = 1e3 * YR_SI
MYR_SI = 1e6 * YR_SI
M_P = 1.67262192e-27
M_U = 1.66053907e-27
EV_SI = 1.602176634e-19
MEV_SI = 1e6 * EV_SI
ARCSEC = math.pi / (180.0 * 3600.0)


def info_card(
    c: GGBCanvas,
    x: float,
    y: float,
    w: float,
    title: str,
    rows: list[tuple[str, str]],
    row_h: float = 52.0,
    eq_size: float = 12.6,
) -> float:
    """Draw a clean GeoGebra-style parameter card with generous spacing."""
    h = 46.0 + len(rows) * row_h + 12.0
    c.polygon(
        [(x, y), (x + w, y), (x + w, y + h), (x, y + h)],
        stroke="card_stroke",
        fill="card_fill",
        fill_opacity=0.95,
        width=1.2,
        layer="fills",
    )
    c.label(x + 15.0, y + 27.0, title, color="black", size=14.0, bold=True, halo=False)
    yy = y + 56.0
    for lbl, eq in rows:
        c.label(x + 15.0, yy, lbl, color="muted", size=11.6, math=("\\" in lbl), halo=False)
        c.label(x + 15.0, yy + 19.0, eq, color="black", size=eq_size, math=True, halo=False)
        yy += row_h
    return y + h


def eccentric_anomaly_from_nu(nu: float, e: float) -> float:
    """Exact eccentric anomaly E in [0, 2*pi) from true anomaly nu."""
    E = 2.0 * math.atan2(math.sqrt(1.0 - e) * math.sin(nu / 2.0), math.sqrt(1.0 + e) * math.cos(nu / 2.0))
    return E % (2.0 * math.pi)


# ===========================================================================
# 1. POTD DAY 78 — potd_2027_01_04 (T9, easy 3.2)
#    Eccentric Exoplanet Transits, Secondary Eclipse Timing & Heating Swing
# ===========================================================================

def potd_d78_desc() -> GGBCanvas:
    """Statement schematic: generic eccentric orbit (star at true focus), LOS, transit & secondary eclipse."""
    c = GGBCanvas(
        width=920, height=480, theme="ggb_match",
        title="POTD Day 78 — Eccentric Exoplanet Transit & Secondary Eclipse Geometry",
    )
    fx, fy = 285.0, 234.0
    orb = Orbit2D(c, fx=fx, fy=fy, a=176.0, e=0.34, omega_deg=38.0)
    orb.draw(stroke="blue", width=2.4)

    c.dashed((58.0, fy), (520.0, fy), color="muted", width=1.4, dash="6,5", layer="back")
    c.label(66.0, fy - 9.0, "Sky plane (ascending node)", color="muted", size=11.5, anchor="start")

    nu_tra = math.pi / 2.0 - orb.omega
    nu_sec = 3.0 * math.pi / 2.0 - orb.omega
    p_tra = orb.pos_from_nu(nu_tra)
    p_sec = orb.pos_from_nu(nu_sec)
    p_per = orb.periapsis()
    p_apo = orb.apoapsis()

    c.dashed((fx, 44.0), (fx, 444.0), color="crimson", width=1.5, dash="5,4", layer="back")
    c.vector((fx, 68.0), (fx, 34.0), color="crimson", width=2.0)
    c.label(fx + 10.0, 48.0, "To Earth (Observer, i = 90°)", color="crimson", size=12.5, bold=True, anchor="start")

    c.dashed(p_apo, p_per, color="muted", width=1.4, dash="4,4", layer="back")
    c.angle_arc((fx, fy), (fx + 110.0, fy), p_per, r=42.0, label="\\omega", color="purple", fill_opacity=0.22)

    c.segment((fx, fy), p_tra, color="teal", width=2.2)
    c.segment((fx, fy), p_sec, color="rust", width=2.2)
    c.label(fx - 20.0, 0.5 * (fy + p_tra[1]), "r_{tra}", color="teal", size=14.0, math=True, anchor="end")
    c.label(fx - 20.0, 0.5 * (fy + p_sec[1]), "r_{sec}", color="rust", size=14.0, math=True, anchor="end")

    c.body(fx, fy, 13.5, kind="star")
    c.label(fx + 22.0, fy + 24.0, "Star M_\\star", color="black", size=12.8, math=True, anchor="start")

    c.point(p_tra[0], p_tra[1], label="Primary Transit", color="teal", r=5.2, offset=(-14, -18), math_label=False, avoid_collisions=False)
    c.point(p_sec[0], p_sec[1], label="Secondary Eclipse", color="rust", r=5.2, offset=(16, 16), math_label=False, avoid_collisions=False)
    c.point(p_per[0], p_per[1], label="Periastron (rₚ)", color="purple", r=4.2, offset=(12, -12), math_label=False, avoid_collisions=False)
    c.point(p_apo[0], p_apo[1], label="Apastron (rₐ)", color="muted", r=4.0, offset=(-12, 16), math_label=False, avoid_collisions=False)

    orb.draw_velocity_vector(math.radians(95.0), length=44.0, prograde=True, color="blue", label="Orbit direction", label_pos=0.8, label_offset=(-58, -14), math_label=False, label_size=11.5)

    info_card(
        c, 588.0, 74.0, 304.0,
        "Measured Observables",
        [
            ("Orbital period (edge-on):", "P = 20.0\\;\\mathrm{d}, \\quad i = 90^\\circ"),
            ("Host star (solar-type):", "M_\\star = M_\\odot, \\quad T_\\star = 5772\\;\\mathrm{K}"),
            ("Transit & eclipse durations:", "T_{tra} = 4.16\\;\\mathrm{hr}, \\quad T_{sec} = 5.75\\;\\mathrm{hr}"),
            ("Mid-transit to eclipse lag:", "\\Delta t_{sec} = 11.53\\;\\mathrm{d} > P/2"),
            ("Planetary Bond albedo:", "A_B = 0.20 \\quad (f = 1/4)"),
        ],
        row_h=54.0,
        eq_size=12.4,
    )
    return c


def potd_d78_sol() -> GGBCanvas:
    """Two-panel exact solution: exact e=0.200, w=53.2 deg Keplerian orbit + T_eq(phase) curve."""
    c = GGBCanvas(
        width=960, height=470, theme="ggb_match",
        title="POTD Day 78 Solution — Exact Eccentric Orbit & Orbital Equilibrium Temperature Swing",
    )
    e = 0.20045
    w_deg = 53.17
    w_rad = math.radians(w_deg)
    nu_tra = math.pi / 2.0 - w_rad
    nu_sec = 3.0 * math.pi / 2.0 - w_rad

    fx, fy = 232.0, 232.0
    a_px = 148.0
    orb = Orbit2D(c, fx=fx, fy=fy, a=a_px, e=e, omega_deg=w_deg)

    E_tra = eccentric_anomaly_from_nu(nu_tra, e)
    E_sec = eccentric_anomaly_from_nu(nu_sec, e)
    if E_sec < E_tra:
        E_sec += 2.0 * math.pi
    orb.draw_swept_sector(E_tra, E_sec, fill="green_fill", stroke="green", fill_opacity=0.26, width=1.4)
    orb.draw(stroke="blue", width=2.4)

    c.dashed((52.0, fy), (425.0, fy), color="muted", width=1.2, dash="5,4", layer="back")
    c.dashed((fx, 44.0), (fx, 424.0), color="crimson", width=1.3, dash="5,4", layer="back")
    c.label(fx + 8.0, 44.0, "To Earth", color="crimson", size=12.0, bold=True, anchor="start")

    p_tra = orb.pos_from_nu(nu_tra)
    p_sec = orb.pos_from_nu(nu_sec)
    p_per = orb.periapsis()
    p_apo = orb.apoapsis()
    c.dashed(p_apo, p_per, color="purple", width=1.3, dash="4,4", layer="back")
    c.angle_arc((fx, fy), (fx + 85.0, fy), p_per, r=36.0, label="\\omega = 53.2^\\circ", color="purple", fill_opacity=0.22, label_size=11.5, label_radius_factor=1.65)

    orb.draw_velocity_vector(nu_tra, length=62.0, prograde=True, color="teal", width=2.3, label="\\vec{v}_{tra}", label_pos=0.9, label_offset=(-24, -14), label_size=12.5)
    orb.draw_velocity_vector(nu_sec, length=62.0 / 1.382, prograde=True, color="rust", width=2.3, label="\\vec{v}_{sec}", label_pos=0.9, label_offset=(14, 16), label_size=12.5)

    c.body(fx, fy, 11.5, kind="star", label="Star", label_offset=(18, 18))
    c.point(p_tra[0], p_tra[1], label="Transit", color="teal", r=4.8, offset=(12, -12), math_label=False, avoid_collisions=False, label_size=11.8)
    c.point(p_sec[0], p_sec[1], label="Sec. Eclipse", color="rust", r=4.8, offset=(-16, 16), math_label=False, avoid_collisions=False, label_size=11.8)
    c.point(p_per[0], p_per[1], label="r_p = 0.115 AU", color="purple", r=4.2, offset=(10, -14), math_label=True, avoid_collisions=False, label_size=11.2)
    c.point(p_apo[0], p_apo[1], label="r_a = 0.173 AU", color="muted", r=4.2, offset=(-12, 16), math_label=True, avoid_collisions=False, label_size=11.2)

    c.label(fx - 76.0, fy + 8.0, "57.7% of area", color="green", size=11.8, bold=True, anchor="middle")
    c.label(fx - 76.0, fy + 25.0, "\\Delta t_{sec} = 11.53\\;\\mathrm{d}", color="green", size=11.4, math=True, anchor="middle")
    c.label(232.0, 22.0, "Exact Orbit: e = 0.200, ω = 53.2° (Star at Focus)", color="black", size=14.0, bold=True, anchor="middle", halo=False)

    p2 = Plot2D(
        c, rect=(525, 62, 398, 336),
        xlim=(0.0, 1.0), ylim=(600.0, 815.0),
        xlabel="Orbital Phase  (t - t_{tra}) / P",
        ylabel="Equilibrium Temp  T_{eq}  (K)",
        title="Orbital Equilibrium Temperature Swing",
        xticks=[0.0, 0.2, 0.4, 0.6, 0.8, 1.0],
        yticks=[600, 650, 700, 750, 800],
        x_math=True, y_math=True,
    )
    P_d = 20.0
    a_m = (G_SI * M_SUN * (P_d * DAY_SI) ** 2 / (4.0 * math.pi ** 2)) ** (1.0 / 3.0)
    M_tra = (E_tra - e * math.sin(E_tra)) % (2.0 * math.pi)
    Es = np.linspace(0.0, 2.0 * math.pi, 100)
    Ms = (Es - e * np.sin(Es) - M_tra) % (2.0 * math.pi)
    phases = Ms / (2.0 * math.pi)
    rs = a_m * (1.0 - e * np.cos(Es))
    Teqs = T_SUN * (1.0 - 0.20) ** 0.25 * np.sqrt(R_SUN / (2.0 * rs))
    order = np.argsort(phases)
    phases, Teqs = phases[order], Teqs[order]

    p2.fill_between(phases, Teqs, 600.0, fill="gold_fill", fill_opacity=0.22)
    p2.curve(phases, Teqs, color="crimson", width=2.5)

    ph_per = ((-M_tra) % (2.0 * math.pi)) / (2.0 * math.pi)
    ph_apo = ((math.pi - M_tra) % (2.0 * math.pi)) / (2.0 * math.pi)
    ph_sec = 11.53 / 20.0
    Teq_p = T_SUN * (0.80 ** 0.25) * math.sqrt(R_SUN / (2.0 * a_m * (1.0 - e)))
    Teq_a = T_SUN * (0.80 ** 0.25) * math.sqrt(R_SUN / (2.0 * a_m * (1.0 + e)))

    p2.vline(0.5, color="muted", dash="4,4", width=1.2, label="0.50", label_y_frac=0.92, anchor="end", dx=-4)
    p2.vline(ph_sec, color="rust", dash="5,4", width=1.5, label="Sec. (0.577)", label_y_frac=0.14, anchor="start", dx=5)
    p2.marker(ph_per, Teq_p, label="T_{eq,p} = 775 K", color="purple", r=4.6, offset=(-52, -16), math_label=True, label_size=11.5)
    p2.marker(ph_apo, Teq_a, label="T_{eq,a} = 633 K", color="blue", r=4.6, offset=(-24, 18), math_label=True, label_size=11.5)
    c.label(p2.tx(0.24), p2.ty(758.0), "F_p / F_a = 2.25", color="crimson", size=12.5, math=True, anchor="middle")
    return c


# ===========================================================================
# 2. POTD DAY 79 — potd_2027_01_05 (T7, medium 5.0)
#    Radioactive Ni-56/Co-56 Heating, Photon Diffusion & Type Ia Light Curve
# ===========================================================================

def potd_d79_desc() -> GGBCanvas:
    """Statement schematic: homologously expanding Type Ia ejecta sphere & photon diffusion."""
    c = GGBCanvas(
        width=900, height=470, theme="ggb_match",
        title="POTD Day 79 — Homologous Type Ia Ejecta & Radioactive Photon Diffusion",
    )
    cx, cy = 278.0, 232.0
    R_out = 172.0
    R_core = 74.0

    c.circle(cx, cy, R_out, stroke="blue", fill="sky", width=2.4, fill_opacity=0.12, layer="fills")
    c.circle(cx, cy, R_core, stroke="crimson", fill="gold_fill", width=2.2, fill_opacity=0.45, layer="fills")

    for ang_deg in (35, 145, 215, 325):
        ang = math.radians(ang_deg)
        p1 = (cx + R_out * math.cos(ang), cy - R_out * math.sin(ang))
        p2 = (cx + (R_out + 38.0) * math.cos(ang), cy - (R_out + 38.0) * math.sin(ang))
        lbl = "v_{ej}" if ang_deg == 35 else None
        c.vector(p1, p2, color="blue", width=2.0, label=lbl, label_pos=0.95, label_offset=(12, -10), label_size=13.5)

    ang_r = math.radians(-18.0)
    p_rim = (cx + R_out * math.cos(ang_r), cy - R_out * math.sin(ang_r))
    c.vector((cx, cy), p_rim, color="ink", width=2.0, label="R(t) = v_{ej} t", label_pos=0.68, label_offset=(0, 18), label_size=13.0)

    rw_pts = [
        (cx + 12, cy - 18),
        (cx - 10, cy - 42),
        (cx + 22, cy - 64),
        (cx - 8, cy - 90),
        (cx + 30, cy - 112),
        (cx + 6, cy - 138),
        (cx + 28, cy - 170),
    ]
    c.polyline(rw_pts, stroke="crimson", width=2.0, layer="main")
    c.vector(rw_pts[-1], (cx + 54, cy - 204), color="crimson", width=2.2, label="Optical photon escape", label_pos=0.95, label_offset=(16, -6), math_label=False, label_size=12.0)
    c.label(cx + 46, cy - 102, "\\ell_{mfp} = 1 / (\\kappa\\rho)", color="crimson", size=12.2, math=True, anchor="start")

    c.label(cx, cy - 4, "⁵⁶Ni → ⁵⁶Co → ⁵⁶Fe", color="crimson", size=12.6, bold=True, anchor="middle")
    c.label(cx, cy + 16, "M_{Ni} = 0.60\\;M_\\odot", color="black", size=12.2, math=True, anchor="middle", halo=False)

    # Clean unobstructed label below sphere
    c.label(cx, cy + R_out + 24.0, "Uniform Ejecta:  \\rho(t) = 3 M_{ej} / (4\\pi R^3)", color="blue", size=12.2, math=True, anchor="middle", halo=False)

    info_card(
        c, 558.0, 68.0, 312.0,
        "Type Ia Ejecta Parameters",
        [
            ("Total ejecta mass:", "M_{ej} = 1.40\\;M_\\odot"),
            ("Expansion speed:", "v_{ej} = 1.00 \\times 10^4\\;\\mathrm{km/s}"),
            ("Effective opacity:", "\\kappa = 0.0100\\;\\mathrm{m}^2\\,\\mathrm{kg}^{-1}"),
            ("Mean lifetimes:", "\\tau_{Ni} = 8.80\\;\\mathrm{d}, \\quad \\tau_{Co} = 111.3\\;\\mathrm{d}"),
            ("Thermalized decay energy:", "Q_{Ni} = 1.75\\;\\mathrm{MeV}, \\quad Q_{Co} = 3.73\\;\\mathrm{MeV}"),
        ],
        row_h=56.0,
        eq_size=12.3,
    )
    return c


def potd_d79_sol() -> GGBCanvas:
    """Two-panel exact Bateman abundances & log-scale bolometric radioactive luminosity curve."""
    c = GGBCanvas(
        width=960, height=470, theme="ggb_match",
        title="POTD Day 79 Solution — Bateman Decay Chain & Arnett Bolometric Light Curve",
    )
    M_ej = 1.40 * M_SUN
    M_Ni0 = 0.600 * M_SUN
    v_ej = 1.00e7
    kappa = 0.0100
    tau_Ni = 8.80
    tau_Co = 111.3
    m_56 = 56.0 * M_U
    eps_Ni = (1.75 * MEV_SI) / (m_56 * tau_Ni * DAY_SI)
    eps_Co = (3.73 * MEV_SI) / (m_56 * tau_Co * DAY_SI)

    t_Co_max = (tau_Ni * tau_Co / (tau_Co - tau_Ni)) * math.log(tau_Co / tau_Ni)
    t_peak = math.sqrt(3.0 * kappa * M_ej / (4.0 * math.pi * C_SI * v_ej)) / DAY_SI

    ts = np.linspace(0.0, 120.0, 90)
    f_Ni = np.exp(-ts / tau_Ni)
    f_Co = (tau_Co / (tau_Co - tau_Ni)) * (np.exp(-ts / tau_Co) - np.exp(-ts / tau_Ni))
    f_Fe = 1.0 - f_Ni - f_Co

    p1 = Plot2D(
        c, rect=(68, 60, 386, 336),
        xlim=(0.0, 120.0), ylim=(0.0, 1.05),
        xlabel="Time since explosion  t  (days)",
        ylabel="Nuclide Fraction  N_i(t) / N_{Ni}(0)",
        title="Part (a): Bateman Decay Chain Abundances",
        xticks=[0, 20, 40, 60, 80, 100, 120],
        yticks=[0.0, 0.2, 0.4, 0.6, 0.8, 1.0],
        x_math=True, y_math=True,
    )
    p1.curve(ts, f_Ni, color="crimson", width=2.4)
    p1.curve(ts, f_Co, color="blue", width=2.6)
    p1.curve(ts, f_Fe, color="teal", width=2.3, dash="6,4")
    p1.vline(t_peak, color="amber", dash="5,4", width=1.5, label="t_{peak} = 17.2 d", label_y_frac=0.07, anchor="start", dx=5, math_label=True)
    f_Co_pk = (tau_Co / (tau_Co - tau_Ni)) * (math.exp(-t_Co_max / tau_Co) - math.exp(-t_Co_max / tau_Ni))
    p1.marker(t_Co_max, f_Co_pk, label="t_{Co,max} = 24.2 d", color="blue", r=4.6, offset=(12, -12), math_label=True, label_size=11.5)
    c.legend(292, 232, [("⁵⁶Ni", "crimson", None), ("⁵⁶Co", "blue", None), ("⁵⁶Fe", "teal", "6,4")], width=132, font_size=11.5)

    p2 = Plot2D(
        c, rect=(548, 60, 376, 336),
        xlim=(0.0, 120.0), ylim=(1e34, 1e37),
        xlabel="Time since explosion  t  (days)",
        ylabel="Heating Power  L_{rad}(t)  (W)",
        title="Parts (b)–(d): Arnett Peak & ⁵⁶Co Tail",
        ylog=True,
        xticks=[0, 20, 40, 60, 80, 100, 120],
        yticks=[1e34, 1e35, 1e36, 1e37],
        x_math=True, y_math=True,
    )
    L_Ni = M_Ni0 * eps_Ni * f_Ni
    L_Co = M_Ni0 * eps_Co * f_Co
    L_tot = L_Ni + L_Co
    mask_co = ts >= 1.0
    p2.curve(ts, L_tot, color="black", width=2.7)
    p2.curve(ts, np.maximum(L_Ni, 1e32), color="crimson", width=1.8, dash="6,4")
    p2.curve(ts[mask_co], L_Co[mask_co], color="blue", width=1.9, dash="4,3")

    f_Ni_pk = math.exp(-t_peak / tau_Ni)
    f_Co_at_pk = (tau_Co / (tau_Co - tau_Ni)) * (math.exp(-t_peak / tau_Co) - math.exp(-t_peak / tau_Ni))
    L_pk = M_Ni0 * (eps_Ni * f_Ni_pk + eps_Co * f_Co_at_pk)
    p2.vline(t_peak, color="amber", dash="5,4", width=1.4)
    p2.marker(t_peak, L_pk, label="L_{peak} = 1.29 \\times 10^{36} W", color="crimson", r=5.0, offset=(12, -10), math_label=True, label_size=11.3)
    c.label(p2.tx(36.0), p2.ty(4.8e36), "M_{bol,peak} = -19.08", color="crimson", size=11.8, math=True, anchor="start")
    c.label(p2.tx(84.0), p2.ty(1.25e36), "⁵⁶Co tail:", color="blue", size=11.8, bold=True, anchor="middle")
    c.label(p2.tx(84.0), p2.ty(7.6e35), "0.00976 mag/d", color="blue", size=11.6, anchor="middle")
    c.legend(562, 304, [("L_{rad} (total)", "black", None), ("⁵⁶Ni heating", "crimson", "6,4"), ("⁵⁶Co heating", "blue", "4,3")], width=155, font_size=11.0)
    return c


# ===========================================================================
# 3. POTD DAY 80 — potd_2027_01_06 (T10, hard 7.0)
#    Epicyclic Oscillations, Guiding-Center Ellipses & Lindblad Resonances
# ===========================================================================

def potd_d80_desc() -> GGBCanvas:
    """Statement schematic: circular guiding-center orbit R_g, radial x & azimuthal y offsets."""
    c = GGBCanvas(
        width=910, height=470, theme="ggb_match",
        title="POTD Day 80 — Galactic Guiding Center & Perturbed Disk Orbit Coordinates",
    )
    gc = (272.0, 244.0)
    Rg = 164.0

    c.circle(gc[0], gc[1], Rg, stroke="blue", width=2.2, dash="6,4")
    c.body(gc[0], gc[1], 8.0, kind="bh", label="Galactic Center", label_offset=(0, 26))

    # Separate guiding center (24 deg) and displaced star (56 deg) for clean, roomy labels!
    phi_g = math.radians(24.0)
    pg = (gc[0] + Rg * math.cos(phi_g), gc[1] - Rg * math.sin(phi_g))

    phi_s = math.radians(56.0)
    Rs = Rg + 42.0
    ps = (gc[0] + Rs * math.cos(phi_s), gc[1] - Rs * math.sin(phi_s))
    ps_proj = (gc[0] + Rg * math.cos(phi_s), gc[1] - Rg * math.sin(phi_s))

    c.dashed(gc, (gc[0] + 205.0, gc[1]), color="muted", width=1.2, dash="5,4", layer="back")
    c.segment(gc, pg, color="blue", width=2.0)
    c.segment(gc, ps, color="crimson", width=2.0)
    c.segment(ps_proj, ps, color="teal", width=2.6)

    c.arc(gc[0], gc[1], Rg, 24.0, 56.0, stroke="purple", width=3.2, arrow_end=True, small_arrow=True)
    c.angle_arc(gc, (gc[0] + 100.0, gc[1]), pg, r=42.0, label="\\Omega_g t", color="blue", fill_opacity=0.18, label_size=12.0, label_radius_factor=1.42)
    c.angle_arc(gc, pg, ps, r=76.0, label="\\Delta\\phi", color="purple", fill_opacity=0.16, label_size=12.0, label_radius_factor=1.35)

    tx, ty = -math.sin(phi_g), -math.cos(phi_g)
    c.vector(pg, (pg[0] + 64.0 * tx, pg[1] + 64.0 * ty), color="blue", width=2.2, label="v_c = R_g\\Omega_g", label_pos=0.95, label_offset=(14, -10), label_size=12.2)

    phi_0 = math.radians(-30.0)
    p0 = (gc[0] + Rg * math.cos(phi_0), gc[1] - Rg * math.sin(phi_0))
    rx0, ry0 = math.cos(phi_0), -math.sin(phi_0)
    c.vector(p0, (p0[0] + 50.0 * rx0, p0[1] + 50.0 * ry0), color="rust", width=2.2, label="u_0 = 32 km/s", label_pos=0.95, label_offset=(8, 16), label_size=12.0)
    c.point(p0[0], p0[1], label="t = 0", color="rust", r=4.2, offset=(-16, 16), math_label=True, avoid_collisions=False, label_size=11.8)

    c.point(pg[0], pg[1], label="Guiding center G", color="blue", r=4.6, offset=(16, 14), math_label=False, avoid_collisions=False, label_size=12.0)
    c.point(ps[0], ps[1], label="Star (R, φ)", color="crimson", r=5.0, offset=(14, -10), math_label=False, avoid_collisions=False, label_size=12.0)
    c.label(0.5 * (ps_proj[0] + ps[0]) - 14.0, 0.5 * (ps_proj[1] + ps[1]) - 6.0, "x", color="teal", size=14.0, math=True, anchor="end")
    c.label(gc[0] + 0.78 * Rg * math.cos(phi_g) - 6.0, gc[1] - 0.78 * Rg * math.sin(phi_g) + 22.0, "R_g", color="blue", size=13.5, math=True)

    info_card(
        c, 578.0, 74.0, 306.0,
        "Axisymmetric Disk Setup",
        [
            ("Effective radial potential:", "\\Phi_{eff}(R) = \\Phi(R) + L_z^2 / (2 R^2)"),
            ("Local displacements:", "x = R - R_g, \\quad y = R_g(\\phi - \\Omega_g t)"),
            ("Solar neighborhood:", "R_0 = 8.20\\;\\mathrm{kpc}, \\quad v_c = 230\\;\\mathrm{km/s}"),
            ("Initial radial speed:", "u_0 = 32.0\\;\\mathrm{km/s} \\quad (R = R_0)"),
            ("Two-armed spiral wave:", "m = 2, \\quad \\Omega_p = 25.0\\;\\mathrm{km}\\,\\mathrm{s}^{-1}\\,\\mathrm{kpc}^{-1}"),
        ],
        row_h=54.0,
        eq_size=12.1,
    )
    return c


def potd_d80_sol() -> GGBCanvas:
    """Two-panel exact solution: ODE-integrated rosette orbit + retrograde epicycle & Lindblad resonance plot."""
    c = GGBCanvas(
        width=960, height=470, theme="ggb_match",
        title="POTD Day 80 Solution — Galactic Rosette Orbit, Retrograde Epicycle & Lindblad Resonances",
    )
    R0 = 8.20
    vc = 230.0
    u0 = 32.0
    Omega_p = 25.0
    KMSKPC_TO_MYR = (1e3 / KPC_SI) * MYR_SI
    vc_k = vc * KMSKPC_TO_MYR
    u0_k = u0 * KMSKPC_TO_MYR
    Lz = R0 * vc_k
    Omega0 = vc / R0
    kappa0 = math.sqrt(2.0) * Omega0
    P_kappa = 2.0 * math.pi / (kappa0 * KMSKPC_TO_MYR)

    sol = solve_ivp(
        lambda t, y: [y[1], Lz ** 2 / y[0] ** 3 - vc_k ** 2 / y[0], Lz / y[0] ** 2],
        [0.0, 2.35 * P_kappa],
        [R0, u0_k, 0.0],
        t_eval=np.linspace(0.0, 2.35 * P_kappa, 160),
        rtol=1e-10, atol=1e-12,
    )
    R_arr, phi_arr = sol.y[0], sol.y[2]
    vR_arr = sol.y[1]
    peris = []
    for i in range(len(vR_arr) - 1):
        if vR_arr[i] < 0 and vR_arr[i + 1] >= 0:
            peris.append((float(R_arr[i]), float(phi_arr[i])))

    gcx, gcy = 188.0, 246.0
    scale = 14.5
    c.label(226.0, 24.0, "Parts (a)–(c): Flat-Disk Rosette & Retrograde Epicycle", color="black", size=14.0, bold=True, anchor="middle", halo=False)

    c.circle(gcx, gcy, R0 * scale, stroke="muted", width=1.6, dash="5,4", layer="back")
    pts_orb = [(gcx + float(r) * scale * math.cos(float(p)), gcy - float(r) * scale * math.sin(float(p))) for r, p in zip(R_arr, phi_arr)]
    c.polyline(pts_orb, stroke="blue", width=2.2, layer="main")
    c.body(gcx, gcy, 6.0, kind="bh")

    if len(peris) >= 2:
        p1_xy = (gcx + peris[0][0] * scale * math.cos(peris[0][1]), gcy - peris[0][0] * scale * math.sin(peris[0][1]))
        p2_xy = (gcx + peris[1][0] * scale * math.cos(peris[1][1]), gcy - peris[1][0] * scale * math.sin(peris[1][1]))
        c.dashed((gcx, gcy), p1_xy, color="crimson", width=1.3, dash="4,3")
        c.dashed((gcx, gcy), p2_xy, color="crimson", width=1.3, dash="4,3")
        c.point(p1_xy[0], p1_xy[1], label="Peri 1", color="crimson", r=4.2, offset=(-36, -12), math_label=False, avoid_collisions=False, label_size=11.0)
        c.point(p2_xy[0], p2_xy[1], label="Peri 2", color="crimson", r=4.2, offset=(10, 14), math_label=False, avoid_collisions=False, label_size=11.0)

    c.label(gcx, gcy + 26.0, "\\Delta\\phi_{per} = 254.6^\\circ", color="crimson", size=11.8, math=True, anchor="middle")
    c.label(gcx, gcy + 44.0, "P_\\kappa = 155\\;\\mathrm{Myr}", color="blue", size=11.4, math=True, anchor="middle")
    c.label(gcx, 412.0, "R_0 = 8.20\\;\\mathrm{kpc}, \\; X_0 = 0.81\\;\\mathrm{kpc}, \\; Y_0 = 1.14\\;\\mathrm{kpc}", color="ink", size=11.4, math=True, anchor="middle", halo=False)

    ex, ey = 386.0, 142.0
    c.polygon([(324, 54), (448, 54), (448, 232), (324, 232)], stroke="card_stroke", fill="card_fill", fill_opacity=0.95, width=1.1, layer="fills")
    c.label(ex, 72.0, "Guiding Frame", color="black", size=11.6, bold=True, anchor="middle", halo=False)
    c.vector((ex - 42, ey), (ex + 46, ey), color="muted", width=1.2)
    c.vector((ex, ey + 52), (ex, ey - 54), color="muted", width=1.2)
    c.label(ex + 46, ey + 14, "x", color="muted", size=11.5, math=True, anchor="end", halo=False)
    c.label(ex + 10, ey - 46, "y", color="muted", size=11.5, math=True, anchor="start", halo=False)
    rx_e, ry_e = 27.0, 27.0 * math.sqrt(2.0)
    c.ellipse(ex, ey, rx_e, ry_e, stroke="teal", width=2.2)
    th_a = math.radians(40.0)
    pa1 = (ex + rx_e * math.cos(th_a), ey - ry_e * math.sin(th_a))
    pa2 = (pa1[0] + 14.0 * math.sin(th_a), pa1[1] + 14.0 * math.cos(th_a))
    c.vector(pa1, pa2, color="crimson", width=2.0)
    c.label(ex, 206.0, "Retrograde", color="crimson", size=11.2, bold=True, anchor="middle", halo=False)
    c.label(ex, 222.0, "Y_0 / X_0 = \\sqrt{2}", color="teal", size=11.4, math=True, anchor="middle", halo=False)

    p2 = Plot2D(
        c, rect=(528, 60, 396, 336),
        xlim=(1.5, 18.0), ylim=(0.0, 95.0),
        xlabel="Galactocentric Radius  R  (kpc)",
        ylabel="Angular Frequency  (km s^{-1} kpc^{-1})",
        title="Part (d): m = 2 Lindblad Resonance Diagram",
        xticks=[2, 5, 8, 11, 14, 17],
        yticks=[0, 20, 40, 60, 80],
        x_math=True, y_math=True,
    )
    Rs = np.linspace(1.6, 18.0, 80)
    Om = vc / Rs
    kap = math.sqrt(2.0) * Om
    om_ilr = Om - 0.5 * kap
    om_olr = Om + 0.5 * kap

    R_CR = vc / Omega_p
    R_ILR = (1.0 - math.sqrt(2.0) / 2.0) * R_CR
    R_OLR = (1.0 + math.sqrt(2.0) / 2.0) * R_CR

    p2.fill_between(np.linspace(R_ILR, R_OLR, 40), np.full(40, 95.0), 0.0, fill="green_fill", fill_opacity=0.11)
    p2.curve(Rs, om_olr, color="crimson", width=2.2)
    p2.curve(Rs, Om, color="blue", width=2.6)
    p2.curve(Rs, om_ilr, color="teal", width=2.2)
    p2.hline(Omega_p, color="purple", dash="6,4", width=1.8, label="\\Omega_p = 25", label_x_frac=0.98, anchor="end", dy=-7, math_label=True)
    # Place Sun label cleanly near lower-right of R_0 line, totally clear of top-right legend
    p2.vline(R0, color="amber", dash="4,4", width=1.5, label="Sun (8.2 kpc)", label_y_frac=0.92, anchor="start", dx=5)

    p2.marker(R_ILR, Omega_p, label="ILR (2.69)", color="teal", r=4.6, offset=(6, 18), math_label=False, label_size=10.8)
    p2.marker(R_CR, Omega_p, label="CR (9.20)", color="blue", r=4.6, offset=(12, -16), math_label=False, label_size=10.8)
    p2.marker(R_OLR, Omega_p, label="OLR (15.7)", color="crimson", r=4.6, offset=(-16, 18), math_label=False, label_size=10.8)
    c.legend(748, 72, [("\\Omega + \\kappa/2", "crimson", None), ("\\Omega(R)", "blue", None), ("\\Omega - \\kappa/2", "teal", None)], width=162, font_size=11.0)
    return c


# ===========================================================================
# 4. POTW WEEK 11 — potw_2026_w11 (T3, medium 6.2)
#    Echelle Diffraction Gratings, Etendue Resolution Limits & RV Precision
# ===========================================================================

def potw_w11_desc() -> GGBCanvas:
    """Statement optical schematic: sawtooth echelle grating facets + cross-dispersed spectrograph layout."""
    c = GGBCanvas(
        width=940, height=475, theme="ggb_match",
        title="POTW 11 — Sawtooth Echelle Grating Geometry & Cross-Dispersed Optical Train",
    )
    c.label(245.0, 26.0, "Echelle Reflection Grating (Blaze Angle θ)", color="black", size=14.0, bold=True, anchor="middle", halo=False)

    y_base = 340.0
    step_d = 92.0
    th_v = math.radians(62.0)
    x_start = 74.0
    pts_grating = [(x_start, y_base + 30.0), (x_start, y_base)]
    peaks = []
    valleys = []
    for k in range(4):
        xv = x_start + k * step_d
        valleys.append((xv, y_base))
        xp = xv + step_d * (math.cos(th_v) ** 2)
        yp = y_base - step_d * math.sin(th_v) * math.cos(th_v)
        peaks.append((xp, yp))
        pts_grating.append((xp, yp))
        pts_grating.append((xv + step_d, y_base))
    pts_grating.append((x_start + 4 * step_d, y_base + 30.0))
    c.polygon(pts_grating, stroke="ink", fill="plane_fill", fill_opacity=0.65, width=2.2, layer="fills")
    c.dashed((x_start - 18, y_base), (x_start + 4 * step_d + 18, y_base), color="muted", width=1.2, dash="5,4", layer="back")

    v1, v2 = valleys[1], valleys[2]
    c.dashed(v1, (v1[0], 115.0), color="muted", width=1.4, dash="6,4", layer="back")
    c.dashed(v2, (v2[0], 115.0), color="muted", width=1.4, dash="6,4", layer="back")
    c.label(v1[0] - 8.0, 124.0, "Grating normal", color="muted", size=11.5, anchor="end")

    alpha_r = math.radians(56.0)
    beta_r = math.radians(40.0)
    ray_len = 165.0
    for v_pt, show_lbl in ((v1, True), (v2, False)):
        p_in = (v_pt[0] - ray_len * math.sin(alpha_r), v_pt[1] - ray_len * math.cos(alpha_r))
        p_out = (v_pt[0] - ray_len * math.sin(beta_r), v_pt[1] - ray_len * math.cos(beta_r))
        c.vector(p_in, v_pt, color="blue", width=2.2, label="Incident" if show_lbl else None, label_pos=0.35, label_offset=(-24, -12), math_label=False, label_size=11.8)
        c.vector(v_pt, p_out, color="crimson", width=2.2, label="Diffracted" if show_lbl else None, label_pos=0.78, label_offset=(14, -12), math_label=False, label_size=11.8)

    c.angle_arc(v2, (v2[0], v2[1] - 100.0), (v2[0] - 100.0 * math.sin(alpha_r), v2[1] - 100.0 * math.cos(alpha_r)), r=62.0, label="\\alpha", color="blue", fill_opacity=0.14, label_size=13.0, label_radius_factor=1.35)
    c.angle_arc(v2, (v2[0], v2[1] - 100.0), (v2[0] - 100.0 * math.sin(beta_r), v2[1] - 100.0 * math.cos(beta_r)), r=38.0, label="\\beta", color="crimson", fill_opacity=0.20, label_size=13.0, label_radius_factor=1.42)

    c.vector((v1[0], y_base + 48.0), (v2[0], y_base + 48.0), color="teal", width=1.9, double_arrow=True)
    c.label(0.5 * (v1[0] + v2[0]), y_base + 66.0, "d = 1 / \\sigma_g", color="teal", size=13.2, math=True, anchor="middle")

    v3, p3 = valleys[3], peaks[3]
    c.angle_arc(v3, (v3[0] + 60.0, v3[1]), p3, r=28.0, label="\\theta_B", color="purple", fill_opacity=0.26, label_size=12.5, label_radius_factor=1.65)
    c.label(245.0, 434.0, "Littrow autocollimation:  \\alpha = \\beta = \\theta_B  (\\tan\\theta_B = 4)", color="ink", size=12.2, math=True, anchor="middle")

    # --- Right Panel: Clean Cross-Dispersed Optical Train ---
    rx, ry = 510.0, 52.0
    c.polygon([(rx, ry), (912, ry), (912, 232), (rx, 232)], stroke="card_stroke", fill="card_fill", fill_opacity=0.95, width=1.2, layer="fills")
    c.label(711.0, ry + 24.0, "Cross-Dispersed Spectrograph Optical Path", color="black", size=13.2, bold=True, anchor="middle", halo=False)

    axis_y = 144.0
    c.dashed((524.0, axis_y), (894.0, axis_y), color="muted", width=1.2, dash="5,4", layer="back")
    # Clean converging lens symbols (Telescope primary, Collimator, Camera) without stray F dots
    for lx, hh, col, top_lbl, is_math in [
        (556.0, 32.0, "blue", "D_{tel}", True),
        (666.0, 26.0, "teal", "Collimator", False),
        (816.0, 26.0, "crimson", "f_{cam}", True),
    ]:
        c.segment((lx, axis_y - hh), (lx, axis_y + hh), color=col, width=2.4)
        for sign in (-1, 1):
            yt = axis_y + sign * hh
            c.polyline([(lx - 5.5, yt - sign * 6.5), (lx, yt), (lx + 5.5, yt - sign * 6.5)], stroke=col, width=1.9)
        c.label(lx, axis_y - hh - 10.0, top_lbl, color=col, size=11.4, math=is_math, anchor="middle", halo=False)

    # Slit plane at x = 610
    c.segment((610.0, axis_y - 34.0), (610.0, axis_y - 6.0), color="ink", width=2.8)
    c.segment((610.0, axis_y + 6.0), (610.0, axis_y + 34.0), color="ink", width=2.8)
    c.label(610.0, 198.0, "Slit (\\phi_s)", color="ink", size=11.2, math=True, anchor="middle", halo=False)

    # Rays
    for dy in (-22.0, 22.0):
        c.segment((526.0, axis_y + dy), (556.0, axis_y + dy), color="gold", width=1.5)
        c.segment((556.0, axis_y + dy), (610.0, axis_y), color="gold", width=1.5)
        c.segment((610.0, axis_y), (666.0, axis_y - 0.85 * dy), color="blue", width=1.5)
        c.segment((666.0, axis_y - 0.85 * dy), (724.0, axis_y - 0.85 * dy), color="blue", width=1.5)
        c.segment((776.0, axis_y - 0.85 * dy), (816.0, axis_y - 0.85 * dy), color="crimson", width=1.5)
        c.segment((816.0, axis_y - 0.85 * dy), (882.0, axis_y), color="crimson", width=1.5)

    c.polygon([(724, 116), (776, 116), (776, 172), (724, 172)], stroke="purple", fill="purple", fill_opacity=0.14, width=1.8, layer="main")
    c.label(750.0, 141.0, "Echelle", color="purple", size=10.6, bold=True, anchor="middle", halo=False)
    c.label(750.0, 156.0, "+ CD", color="purple", size=10.6, bold=True, anchor="middle", halo=False)
    c.segment((882.0, 120.0), (882.0, 168.0), color="black", width=3.2)
    c.label(882.0, 188.0, "2D CCD", color="black", size=11.0, bold=True, anchor="middle", halo=False)
    c.label(695.0, 198.0, "D_{col}", color="blue", size=11.8, math=True, anchor="middle", halo=False)

    info_card(
        c, 510.0, 248.0, 402.0,
        "Instrument Specifications",
        [
            ("R4 Echelle grating:", "\\sigma_g = 31.6\\;\\mathrm{mm}^{-1}, \\quad W = 400\\;\\mathrm{mm}, \\quad \\tan\\theta_B = 4"),
            ("Telescope & slit:", "D_{tel} = 3.60\\;\\mathrm{m}, \\quad \\phi_s = 0.50'', \\quad n_{px} = 3.0"),
            ("Cross-disperser & CCD:", "\\sigma_{cd} = 300\\;\\mathrm{mm}^{-1}\\;(m_{cd}=1), \\quad p = 15.0\\;\\mu\\mathrm{m}"),
        ],
        row_h=52.0,
        eq_size=12.0,
    )
    return c


def potw_w11_sol() -> GGBCanvas:
    """Two-panel exact solution: 2D cross-dispersed echellogram + Gaussian Fisher information RV kernel."""
    c = GGBCanvas(
        width=960, height=470, theme="ggb_match",
        title="POTW 11 Solution — Cross-Dispersed Echellogram & Fisher Information RV Precision",
    )
    thB = math.atan(4.0)
    sinB, cosB = math.sin(thB), math.cos(thB)
    d_g = 1.0 / 31.6e3
    W_g = 0.400
    D_col = W_g * cosB
    D_tel = 3.60
    phi_s = 0.50 * ARCSEC
    dalpha = (D_tel / D_col) * phi_s
    p_px = 15.0e-6
    f_cam = (3.0 * p_px) / dalpha
    sigma_cd = 300e3
    m0 = 104
    lam_Lit_m0 = 2.0 * d_g * sinB / m0

    p1 = Plot2D(
        c, rect=(72, 60, 384, 336),
        xlim=(-22.0, 28.0), ylim=(-2.9, 3.35),
        xlabel="Main Dispersion  x_{CCD}  (mm)",
        ylabel="Cross-Dispersion  y_{CCD}  (mm)",
        title="Part III(a–b): 2D Echellogram Around m = 104",
        xticks=[-20, -10, 0, 10, 20],
        yticks=[-2, -1, 0, 1, 2, 3],
        x_math=True, y_math=True,
    )
    orders = list(range(101, 108))
    colors_ord = ["rust", "amber", "teal", "crimson", "blue", "purple", "ink"]
    for idx, m_ord in enumerate(orders):
        lam_c = 2.0 * d_g * sinB / m_ord
        dlam_fsr = lam_c / (m_ord + 1.0)
        lams = np.linspace(lam_c - 0.5 * dlam_fsr, lam_c + 0.5 * dlam_fsr, 14)
        xs_mm = f_cam * (m_ord / (d_g * cosB)) * (lams - lam_c) * 1e3
        ys_mm = f_cam * sigma_cd * (lams - lam_Lit_m0) * 1e3
        w_line = 3.0 if m_ord == m0 else 2.1
        p1.curve(xs_mm, ys_mm, color=colors_ord[idx], width=w_line)
        c.label(p1.tx(float(xs_mm[-1])) + 4.0, p1.ty(float(ys_mm[-1])) + 4.0, f"m={m_ord}", color=colors_ord[idx], size=10.4, bold=(m_ord == m0), anchor="start", halo=False)

    lam_Na = 588.995e-9
    x_Na = f_cam * (m0 / (d_g * cosB)) * (lam_Na - lam_Lit_m0) * 1e3
    y_Na = f_cam * sigma_cd * (lam_Na - lam_Lit_m0) * 1e3
    p1.marker(x_Na, y_Na, label="Na D2", color="crimson", r=4.6, offset=(-12, -16), math_label=False, label_size=11.0)
    y_105 = f_cam * sigma_cd * (2.0 * d_g * sinB / 105.0 - lam_Lit_m0) * 1e3
    c.vector((p1.tx(-14.0), p1.ty(0.0)), (p1.tx(-14.0), p1.ty(y_105)), color="black", width=1.8, double_arrow=True)
    c.label(p1.tx(-12.5), p1.ty(0.5 * y_105) + 4.0, "\\Delta y_{ord} = 844\\;\\mu\\mathrm{m}\\;(56\\;\\mathrm{px})", color="black", size=10.8, math=True, anchor="start")
    c.label(p1.tx(-20.5), p1.ty(2.85), "FSR(104) = 5.62 nm", color="crimson", size=11.4, bold=True, anchor="start")

    p2 = Plot2D(
        c, rect=(546, 60, 378, 336),
        xlim=(-8.0, 8.0), ylim=(0.0, 1.28),
        xlabel="Velocity Offset  v  (km s^{-1})",
        ylabel="Normalized Flux & RV Weight",
        title="Part III(c): Line Profile & Fisher RV Weight",
        xticks=[-8, -4, 0, 4, 8],
        yticks=[0.0, 0.2, 0.4, 0.6, 0.8, 1.0, 1.2],
        x_math=True, y_math=False,
    )
    FWHM = 5.50
    sig0 = FWHM / (2.0 * math.sqrt(2.0 * math.log(2.0)))
    d0 = 0.30
    vs = np.linspace(-8.0, 8.0, 90)
    flux = 1.0 - d0 * np.exp(-0.5 * (vs / sig0) ** 2)
    w_raw = (vs / sig0) ** 2 * np.exp(-((vs / sig0) ** 2))
    w_norm = 0.50 * (w_raw / np.max(w_raw))

    p2.fill_between(vs, w_norm, 0.0, fill="teal", fill_opacity=0.22)
    p2.curve(vs, w_norm, color="teal", width=2.3)
    p2.curve(vs, flux, color="blue", width=2.6)
    p2.vline(-sig0, color="crimson", dash="4,4", width=1.3)
    p2.vline(sig0, color="crimson", dash="4,4", width=1.3)
    p2.marker(-sig0, 0.50, label="-\\sigma_0", color="crimson", r=4.2, offset=(-14, -12), math_label=True, label_size=11.5)
    p2.marker(sig0, 0.50, label="+\\sigma_0", color="crimson", r=4.2, offset=(12, -12), math_label=True, label_size=11.5)

    c.label(p2.tx(0.0), p2.ty(0.58), "Zero slope at core", color="muted", size=10.8, anchor="middle")
    c.label(p2.tx(0.0), p2.ty(0.95), "Single line: 127 m/s", color="blue", size=11.2, bold=True, anchor="middle")
    c.label(p2.tx(0.0), p2.ty(0.84), "2000 lines: 2.84 m/s", color="crimson", size=11.4, bold=True, anchor="middle")
    c.legend(558, 68, [("Flux I(v)/I_0", "blue", None), ("Fisher weight (\\partial I/\\partial v)^2", "teal", None)], width=204, font_size=10.6)
    return c


# ===========================================================================
# 5. POTW WEEK 12 — potw_2027_w12 (T6, hard 7.6)
#    Rankine-Hugoniot Shocks, Thin-Shell Sedov-Taylor & Radiative SNR
# ===========================================================================

def potw_w12_desc() -> GGBCanvas:
    """Statement schematic: spherical thin-shell SNR blast wave + 1D Rankine-Hugoniot shock frame."""
    c = GGBCanvas(
        width=940, height=475, theme="ggb_match",
        title="POTW 12 — Spherical Supernova Blast Wave & 1D Rankine–Hugoniot Shock Frame",
    )
    cx, cy = 248.0, 244.0
    R_sh = 166.0
    R_in = 142.0
    c.label(248.0, 26.0, "Thin-Shell Supernova Remnant Blast Wave", color="black", size=14.0, bold=True, anchor="middle", halo=False)

    c.circle(cx, cy, R_sh, stroke="crimson", fill="sky", width=2.8, fill_opacity=0.35, layer="fills")
    c.circle(cx, cy, R_in, stroke="blue", fill="gold_fill", width=1.8, dash="5,4", fill_opacity=0.28, layer="fills")
    c.point(cx, cy, label="Explosion E₀", color="crimson", r=4.8, offset=(0, 20), math_label=False, avoid_collisions=False, label_size=12.0)

    ang_r = math.radians(26.0)
    p_sh = (cx + R_sh * math.cos(ang_r), cy - R_sh * math.sin(ang_r))
    p_vs = (cx + (R_sh + 44.0) * math.cos(ang_r), cy - (R_sh + 44.0) * math.sin(ang_r))
    c.vector((cx, cy), p_sh, color="ink", width=2.0, label="R(t)", label_pos=0.58, label_offset=(10, 16), label_size=13.5)
    c.vector(p_sh, p_vs, color="crimson", width=2.4, label="v_s = \\dot{R}", label_pos=0.95, label_offset=(12, -12), label_size=13.0)

    c.label(cx - 18.0, cy - 82.0, "Hot Shocked Cavity", color="amber", size=12.6, bold=True, anchor="middle")
    c.label(cx - 18.0, cy - 62.0, "Uniform Pressure  P_c", color="black", size=12.2, math=True, anchor="middle", halo=False)
    c.label(cx - 115.0, cy + 128.0, "Swept shell M(R)", color="blue", size=12.2, bold=True, anchor="end")
    c.label(cx + 126.0, cy + 132.0, "Ambient ISM", color="muted", size=12.0, bold=True, anchor="start")
    c.label(cx + 126.0, cy + 150.0, "\\rho_0, \\; n_H = 1\\;\\mathrm{cm}^{-3}", color="muted", size=11.8, math=True, anchor="start", halo=False)

    rx, ry = 500.0, 56.0
    c.polygon([(rx, ry), (912, ry), (912, 232), (rx, 232)], stroke="card_stroke", fill="card_fill", fill_opacity=0.95, width=1.2, layer="fills")
    c.label(706.0, ry + 24.0, "1D Steady Shock Frame (Planar Jump)", color="black", size=13.4, bold=True, anchor="middle", halo=False)

    sx = 706.0
    c.polygon([(sx, ry + 52), (904, ry + 52), (904, 224), (sx, 224)], stroke="none", fill="crimson", fill_opacity=0.09, layer="fills")
    c.segment((sx, ry + 52), (sx, 224), color="crimson", width=3.2)
    c.label(sx, ry + 45.0, "Shock Front", color="crimson", size=11.4, bold=True, anchor="middle", halo=False)

    for yy in (144.0, 178.0):
        c.vector((526.0, yy), (674.0, yy), color="blue", width=2.2)
        c.vector((730.0, yy), (812.0, yy), color="crimson", width=2.2)
    c.label(602.0, 126.0, "Upstream (1): cold ISM", color="blue", size=11.6, bold=True, anchor="middle", halo=False)
    c.label(602.0, 210.0, "\\rho_1, \\; P_1, \\; v_1 = v_s", color="black", size=12.2, math=True, anchor="middle", halo=False)
    c.label(808.0, 126.0, "Downstream (2): hot gas", color="crimson", size=11.6, bold=True, anchor="middle", halo=False)
    c.label(808.0, 210.0, "\\rho_2, \\; P_2, \\; v_2, \\; T_2", color="black", size=12.2, math=True, anchor="middle", halo=False)

    info_card(
        c, 500.0, 248.0, 412.0,
        "Supernova & ISM Parameters",
        [
            ("Explosion & ejecta:", "E_0 = 1.00 \\times 10^{44}\\;\\mathrm{J}, \\quad M_{ej} = 5.00\\;M_\\odot"),
            ("ISM composition:", "n_H = 1.00\\;\\mathrm{cm}^{-3}, \\quad n_{He}/n_H = 0.10, \\quad \\gamma = 5/3"),
            ("Kahn cooling & ISM c_s:", "\\Lambda_0 = 1.30 \\times 10^{-35}\\;\\mathrm{W\\,m}^3, \\quad c_s = 10\\;\\mathrm{km/s}"),
        ],
        row_h=52.0,
        eq_size=12.0,
    )
    return c


def potw_w12_sol() -> GGBCanvas:
    """Two-panel exact solution: 3-phase SNR log-log R(t) evolution + Rankine-Hugoniot jump curve."""
    c = GGBCanvas(
        width=960, height=470, theme="ggb_match",
        title="POTW 12 Solution — Three-Phase SNR Expansion & Rankine–Hugoniot Compression",
    )
    n_H = 1.00e6
    rho0 = 1.40 * M_P * n_H
    mu_ion = 1.40 / 2.30
    E0 = 1.00e44
    M_ej = 5.00 * M_SUN
    xi0 = (50.0 / (9.0 * math.pi)) ** 0.2

    v_ej = math.sqrt(2.0 * E0 / M_ej)
    R_ST = (3.0 * M_ej / (4.0 * math.pi * rho0)) ** (1.0 / 3.0)
    t_ST = R_ST / v_ej

    Lambda0 = 1.30e-35
    T_ref = 1.0e6
    n_H2 = 4.0 * n_H
    n_e2 = 1.20 * n_H2
    n_tot2 = 2.30 * n_H2
    C_T = (3.0 / 16.0) * (mu_ion * M_P / K_B) * (0.4 * xi0) ** 2 * (E0 / rho0) ** 0.4
    C_cool = (2.5 * n_tot2 * K_B) / (n_e2 * n_H2 * Lambda0 * math.sqrt(T_ref))
    t_rad = (C_cool * C_T ** 1.5) ** (5.0 / 14.0)
    R_rad = xi0 * (E0 / rho0) ** 0.2 * t_rad ** 0.4
    vs_rad = 0.4 * R_rad / t_rad
    u_rad = 0.75 * vs_rad
    c_s_ism = 1.00e4
    R_merge = R_rad * (u_rad / c_s_ism) ** (1.0 / 3.0)
    t_merge = t_rad + (R_rad / (4.0 * u_rad)) * ((R_merge / R_rad) ** 4 - 1.0)

    p1 = Plot2D(
        c, rect=(74, 60, 392, 336),
        xlim=(1e2, 3e6), ylim=(0.3, 120.0),
        xlabel="Remnant Age  t  (yr)",
        ylabel="Shock Radius  R(t)  (pc)",
        title="Parts II–III: Three-Phase SNR Expansion",
        xlog=True, ylog=True,
        xticks=[1e2, 1e3, 1e4, 1e5, 1e6],
        yticks=[1, 10, 100],
        x_math=True, y_math=True,
    )
    t_fe = np.logspace(2.0, math.log10(t_ST / YR_SI), 24) * YR_SI
    R_fe = (v_ej * t_fe) / PC_SI

    t_st_arr = np.logspace(math.log10(t_ST / YR_SI), math.log10(t_rad / YR_SI), 28) * YR_SI
    R_st_arr = (xi0 * (E0 / rho0) ** 0.2 * t_st_arr ** 0.4) / PC_SI

    t_sp = np.logspace(math.log10(t_rad / YR_SI), math.log10(t_merge / YR_SI), 28) * YR_SI
    R_sp = (R_rad * (1.0 + 4.0 * (u_rad / R_rad) * (t_sp - t_rad)) ** 0.25) / PC_SI

    t_st_ext = np.logspace(math.log10(t_rad / YR_SI), math.log10(t_merge / YR_SI), 18) * YR_SI
    R_st_ext = (xi0 * (E0 / rho0) ** 0.2 * t_st_ext ** 0.4) / PC_SI

    p1.curve(t_fe / YR_SI, R_fe, color="blue", width=2.6)
    p1.curve(t_st_arr / YR_SI, R_st_arr, color="crimson", width=2.7)
    p1.curve(t_st_ext / YR_SI, R_st_ext, color="crimson", width=1.4, dash="5,4", opacity=0.55)
    p1.curve(t_sp / YR_SI, R_sp, color="teal", width=2.7)

    p1.marker(t_ST / YR_SI, R_ST / PC_SI, label="ST (710 yr, 3.3 pc)", color="blue", r=4.4, offset=(12, 16), math_label=False, label_size=10.6)
    p1.marker(t_rad / YR_SI, R_rad / PC_SI, label="Rad (30.4 kyr, 19 pc)", color="crimson", r=4.6, offset=(10, 22), math_label=False, label_size=10.6)
    p1.marker(t_merge / YR_SI, R_merge / PC_SI, label="Merge (1.23 Myr, 50 pc)", color="teal", r=4.6, offset=(-138, -16), math_label=False, label_size=10.6)

    c.label(p1.tx(1.8e2), p1.ty(2.5), "R \\propto t", color="blue", size=11.6, math=True, anchor="start")
    c.label(p1.tx(3.2e3), p1.ty(13.0), "R \\propto t^{2/5}", color="crimson", size=11.6, math=True, anchor="middle")
    c.label(p1.tx(2.6e5), p1.ty(22.0), "R \\propto t^{1/4}", color="teal", size=11.6, math=True, anchor="middle")

    p2 = Plot2D(
        c, rect=(548, 60, 376, 336),
        xlim=(1.0, 10.0), ylim=(1.0, 7.6),
        xlabel="Upstream Mach Number  M_1",
        ylabel="Density Jump  \\rho_2 / \\rho_1",
        title="Part I(a): Rankine–Hugoniot Compression",
        xticks=[1, 2, 4, 6, 8, 10],
        yticks=[1, 2, 3, 4, 5, 6, 7],
        x_math=True, y_math=True,
    )
    Ms = np.linspace(1.0, 10.0, 70)
    jump_53 = ((5.0 / 3.0 + 1.0) * Ms ** 2) / ((5.0 / 3.0 - 1.0) * Ms ** 2 + 2.0)
    jump_43 = ((4.0 / 3.0 + 1.0) * Ms ** 2) / ((4.0 / 3.0 - 1.0) * Ms ** 2 + 2.0)

    p2.hline(4.0, color="crimson", dash="5,4", width=1.4, label="Strong limit (\\gamma=5/3): 4", label_x_frac=0.98, anchor="end", dy=-9, math_label=True)
    p2.hline(7.0, color="muted", dash="4,4", width=1.3, label="Relativistic limit (\\gamma=4/3): 7", label_x_frac=0.98, anchor="end", dy=-7, math_label=True)
    p2.curve(Ms, jump_43, color="muted", width=2.0, dash="6,4")
    p2.curve(Ms, jump_53, color="crimson", width=2.7)

    bx, by = 678.0, 276.0
    c.polygon([(bx, by), (912, by), (912, 384), (bx, 384)], stroke="card_stroke", fill="card_fill", fill_opacity=0.96, width=1.1, layer="fills")
    c.label(bx + 12, by + 22, "Sedov & Snowplow Summary", color="black", size=11.4, bold=True, halo=False)
    c.label(bx + 12, by + 44, "\\xi_0 = (50 / 9\\pi)^{1/5} = 1.121", color="crimson", size=11.6, math=True, halo=False)
    c.label(bx + 12, by + 66, "E_{th}/E_0 = 2/3, \\; E_{kin}/E_0 = 1/3", color="blue", size=11.4, math=True, halo=False)
    c.label(bx + 12, by + 88, "Radiated by merge: 98.2%", color="teal", size=11.4, bold=True, halo=False)
    return c


GENERATORS = [
    (POTD_DIR / "potd_2027_01_04_desc.svg", potd_d78_desc),
    (POTD_DIR / "potd_2027_01_04_sol.svg", potd_d78_sol),
    (POTD_DIR / "potd_2027_01_05_desc.svg", potd_d79_desc),
    (POTD_DIR / "potd_2027_01_05_sol.svg", potd_d79_sol),
    (POTD_DIR / "potd_2027_01_06_desc.svg", potd_d80_desc),
    (POTD_DIR / "potd_2027_01_06_sol.svg", potd_d80_sol),
    (ROT_DIR / "potw_2026_w11_desc.svg", potw_w11_desc),
    (ROT_DIR / "potw_2026_w11_sol.svg", potw_w11_sol),
    (ROT_DIR / "potw_2027_w12_desc.svg", potw_w12_desc),
    (ROT_DIR / "potw_2027_w12_sol.svg", potw_w12_sol),
]


def main() -> int:
    POTD_DIR.mkdir(parents=True, exist_ok=True)
    ROT_DIR.mkdir(parents=True, exist_ok=True)
    for out_path, fn in GENERATORS:
        canvas = fn()
        saved = canvas.save(out_path)
        print(f"Generated {saved.relative_to(REPO_ROOT)} ({saved.stat().st_size / 1024:.1f} KB)")
    print(f"\nGenerated {len(GENERATORS)} Wave F2C SVGs cleanly.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
