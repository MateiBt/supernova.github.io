#!/usr/bin/env python3
"""
Wave F1 & Wave F2A Visual Contact Sheet Generator.

Renders every Wave F1 POTM/POTW SVG (default `--wave f1` -> `docs/contact_sheet_wave_f1.png`)
or every Wave F2A POTD Day 1–35 SVG (`--wave f2a` -> `docs/contact_sheet_wave_f2a.png`)
via headless Chromium at 2x resolution and arranges them in a clean paired grid
(Statement vs. Solution) with `dayNumber`, `uniqueId`, filename, and KB size stamped
above every tile.

Optionally emits zoomed page slices (`--slices-dir <dir>`) for full visual QA inspection.
"""

from __future__ import annotations

import argparse
import tempfile
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont
from playwright.sync_api import sync_playwright

REPO_ROOT = Path(__file__).resolve().parents[2]
FIGURES_DIR = REPO_ROOT / "assets" / "img" / "figures"
ROT_DIR = FIGURES_DIR / "rotations"
POTD_DIR = FIGURES_DIR / "potd"
NAO_DIR = FIGURES_DIR / "usaaao_nao"
FR_DIR = FIGURES_DIR / "usaaao_fr"
DEFAULT_OUT_F1 = REPO_ROOT / "docs" / "contact_sheet_wave_f1.png"
DEFAULT_OUT_F2A = REPO_ROOT / "docs" / "contact_sheet_wave_f2a.png"
DEFAULT_OUT_F2B = REPO_ROOT / "docs" / "contact_sheet_wave_f2b.png"
DEFAULT_OUT_F2C = REPO_ROOT / "docs" / "contact_sheet_new_potd_potw.png"
DEFAULT_OUT_F3A_P1 = REPO_ROOT / "docs" / "contact_sheet_wave_f3a_part1.png"
DEFAULT_OUT_F3A_P2 = REPO_ROOT / "docs" / "contact_sheet_wave_f3a_part2.png"
DEFAULT_OUT_F3B_P1 = REPO_ROOT / "docs" / "contact_sheet_wave_f3b_part1.png"
DEFAULT_OUT_F3B_P2 = REPO_ROOT / "docs" / "contact_sheet_wave_f3b_part2.png"
DEFAULT_OUT_F3B_P3 = REPO_ROOT / "docs" / "contact_sheet_wave_f3b_part3.png"
DEFAULT_OUT_F4A_P1 = REPO_ROOT / "docs" / "contact_sheet_wave_f4a_part1.png"
DEFAULT_OUT_F4A_P2 = REPO_ROOT / "docs" / "contact_sheet_wave_f4a_part2.png"
DEFAULT_OUT_F4B_P1 = REPO_ROOT / "docs" / "contact_sheet_wave_f4b_part1.png"
DEFAULT_OUT_F4B_P2 = REPO_ROOT / "docs" / "contact_sheet_wave_f4b_part2.png"
DEFAULT_OUT_F4C_P1 = REPO_ROOT / "docs" / "contact_sheet_wave_f4c_part1.png"
DEFAULT_OUT_F4C_P2 = REPO_ROOT / "docs" / "contact_sheet_wave_f4c_part2.png"
DEFAULT_OUT_F4D_P1 = REPO_ROOT / "docs" / "contact_sheet_wave_f4d_part1.png"
DEFAULT_OUT_F4D_P2 = REPO_ROOT / "docs" / "contact_sheet_wave_f4d_part2.png"
DEFAULT_OUT_F4D_POTD = REPO_ROOT / "docs" / "contact_sheet_potd_jan14.png"

ROWS_F1 = [
    ("potm_2026_m1", "POTM 1 — Chimera Flash (AGB He-Shell)", "potm_2026_m1_desc.svg", "potm_2026_m1_sol.svg"),
    ("potm_2026_m2", "POTM 2 — Optimal Solar Collector Tilt", "potm_2026_m2_desc.svg", "potm_2026_m2_sol.svg"),
    ("potw_2026_w1", "POTW W1 — Planets & Ecliptic Coplanarity", "potw_2026_w1_desc.svg", "potw_2026_w1_sol.svg"),
    ("potw_2026_w2", "POTW W2 — Solar Sail Telescope Equilibrium", "potw_2026_w2_desc.svg", "potw_2026_w2_sol.svg"),
    ("potw_2026_w3", "POTW W3 — Circumbinary Apsidal Precession", "potw_2026_w3_desc.svg", "potw_2026_w3_sol.svg"),
    ("potw_2026_w4", "POTW W4 — Saturn's Polar Hexagon Jet", "potw_2026_w4_desc.svg", "potw_2026_w4_sol.svg"),
    ("potw_2026_w5", "POTW W5 — Yarkovsky Asteroid Family V-Shape", "__BUCKET_A__:assets/img/potw/yarkovsky_v_shape_family.png", "potw_2026_w5_sol.svg"),
    ("potw_2026_w6", "POTW W6 — Kerr BH–NS Tidal Disruption", "potw_2026_w6_desc.svg", "potw_2026_w6_sol.svg"),
    ("potw_2026_w7", "POTW W7 — Perseus Cluster Acoustic Bubbles", "potw_2026_w7_desc.svg", "potw_2026_w7_sol.svg"),
    ("potw_2026_w8", "POTW W8 — Roche-Lobe Binary Mass Transfer", "potw_2026_w8_desc.svg", "potw_2026_w8_sol.svg"),
    ("potw_2026_w9", "POTW W9 — Cosmological Sound Horizon", None, "potw_2026_w9_sol.svg"),
    ("potw_2026_w10", "POTW W10 — Dynamical Friction & Inspiral", "potw_2026_w10_desc.svg", "potw_2026_w10_sol.svg"),
]

ROWS_F2A = [
    ("potd_2026_10_19", "Day 01 [potd_2026_10_19] — The Night of Two Stars", None, "potd_2026_10_19_sol.svg"),
    ("potd_2026_10_20", "Day 02 [potd_2026_10_20] — A Morning Comet", "potd_2026_10_20_desc.svg", "potd_2026_10_20_sol.svg"),
    ("potd_2026_10_21", "Day 03 [potd_2026_10_21] — The Eccentric Binary", "potd_2026_10_21_desc.svg", "potd_2026_10_21_sol.svg"),
    ("potd_2026_10_22", "Day 04 [potd_2026_10_22] — Exposure Time (3I/ATLAS)", "__BUCKET_A__:assets/img/potd/exposure_time_3i_atlas.png", "potd_2026_10_22_sol.svg"),
    ("potd_2026_10_23", "Day 05 [potd_2026_10_23] — Starlight Behind Dust", None, "potd_2026_10_23_sol.svg"),
    ("potd_2026_10_24", "Day 06 [potd_2026_10_24] — Fuel Gauge of a Massive Star", None, "potd_2026_10_24_sol.svg"),
    ("potd_2026_10_25", "Day 07 [potd_2026_10_25] — The Aberrated Star", "potd_2026_10_25_desc.svg", "potd_2026_10_25_sol.svg"),
    ("potd_2026_10_26", "Day 08 [potd_2026_10_26] — The Unequal Solar Days", "potd_2026_10_26_desc.svg", "potd_2026_10_26_sol.svg"),
    ("potd_2026_10_27", "Day 09 [potd_2026_10_27] — Planet's Retrograde Wander", "potd_2026_10_27_desc.svg", "potd_2026_10_27_sol.svg"),
    ("potd_2026_10_28", "Day 10 [potd_2026_10_28] — Colour, Luminosity & Size", "__BUCKET_D__", "__BUCKET_D__"),
    ("potd_2026_10_29", "Day 11 [potd_2026_10_29] — The Perfect Einstein Ring", "potd_2026_10_29_desc.svg", "potd_2026_10_29_sol.svg"),
    ("potd_2026_10_30", "Day 12 [potd_2026_10_30] — Recovering an Asteroid Orbit", "potd_2026_10_30_desc.svg", "potd_2026_10_30_sol.svg"),
    ("potd_2026_10_31", "Day 13 [potd_2026_10_31] — Radius & Mass of Transiting Giant", "potd_2026_10_31_desc.svg", "potd_2026_10_31_sol.svg"),
    ("potd_2026_11_01", "Day 14 [potd_2026_11_01] — Fate of MiAstroONF27", "potd_2026_11_01_desc.svg", "potd_2026_11_01_sol.svg"),
    ("potd_2026_11_02", "Day 15 [potd_2026_11_02] — Hydrostatic Balance & Virial Temp", None, "potd_2026_11_02_sol.svg"),
    ("potd_2026_11_03", "Day 16 [potd_2026_11_03] — Flat Rotation Curve & DM Halo", None, "potd_2026_11_03_sol.svg"),
    ("potd_2026_11_04", "Day 17 [potd_2026_11_04] — Hohmann Transfer & Roche Limit", "potd_2026_11_04_desc.svg", "potd_2026_11_04_sol.svg"),
    ("potd_2026_11_05", "Day 18 [potd_2026_11_05] — Feeding a Quasar (Eddington)", None, "potd_2026_11_05_sol.svg"),
    ("potd_2026_11_06", "Day 19 [potd_2026_11_06] — Strömgren Sphere & Jeans Collapse", "potd_2026_11_06_desc.svg", "potd_2026_11_06_sol.svg"),
    ("potd_2026_11_07", "Day 20 [potd_2026_11_07] — Designing a Cassegrain Observatory", "potd_2026_11_07_desc.svg", "potd_2026_11_07_sol.svg"),
    ("potd_2026_11_08", "Day 21 [potd_2026_11_08] — The MACHO Microlensing Event", "potd_2026_11_08_desc.svg", "potd_2026_11_08_sol.svg"),
    ("potd_2026_11_09", "Day 22 [potd_2026_11_09] — Braking of the Crab Pulsar", "potd_2026_11_09_desc.svg", "potd_2026_11_09_sol.svg"),
    ("potd_2026_11_10", "Day 23 [potd_2026_11_10] — Superluminal Quasar Jets", "potd_2026_11_10_desc.svg", "potd_2026_11_10_sol.svg"),
    ("potd_2026_11_11", "Day 24 [potd_2026_11_11] — Poynting–Robertson Drag & Blowout", "potd_2026_11_11_desc.svg", "potd_2026_11_11_sol.svg"),
    ("potd_2026_11_12", "Day 25 [potd_2026_11_12] — Algol's Paradox (Mass Transfer)", None, "potd_2026_11_12_sol.svg"),
    ("potd_2026_11_13", "Day 26 [potd_2026_11_13] — Sunyaev–Zel'dovich & X-Ray Mass", None, "potd_2026_11_13_sol.svg"),
    ("potd_2026_11_14", "Day 27 [potd_2026_11_14] — GW Siren BNS Inspiral & Merger", None, "potd_2026_11_14_sol.svg"),
    ("potd_2026_11_15", "Day 28 [potd_2026_11_15] — Eddington–Barbier Limb Darkening", "potd_2026_11_15_desc.svg", "potd_2026_11_15_sol.svg"),
    ("potd_2026_11_16", "Day 29 [potd_2026_11_16] — Saha Ionization & Balmer Peak", None, "potd_2026_11_16_sol.svg"),
    ("potd_2026_11_17", "Day 30 [potd_2026_11_17] — FRB Dispersion & Faraday Rotation", None, "potd_2026_11_17_sol.svg"),
    ("potd_2026_11_18", "Day 31 [potd_2026_11_18] — Synchrotron Cooling & Aging Break", None, "potd_2026_11_18_sol.svg"),
    ("potd_2026_11_19", "Day 32 [potd_2026_11_19] — Chandrasekhar White Dwarf", None, "potd_2026_11_19_sol.svg"),
    ("potd_2026_11_20", "Day 33 [potd_2026_11_20] — Solar Neutrinos & Borexino", None, "potd_2026_11_20_sol.svg"),
    ("potd_2026_11_21", "Day 34 [potd_2026_11_21] — Tidal Disruption by an SMBH", "potd_2026_11_21_desc.svg", "potd_2026_11_21_sol.svg"),
    ("potd_2026_11_22", "Day 35 [potd_2026_11_22] — Transonic Parker Solar Wind", None, "potd_2026_11_22_sol.svg"),
]

ROWS_F2B = [
    ("potd_2026_11_23", "Day 36 [potd_2026_11_23] — Oort Differential Rotation & Mass", "potd_2026_11_23_desc.svg", "potd_2026_11_23_sol.svg"),
    ("potd_2026_11_24", "Day 37 [potd_2026_11_24] — WLS Cepheid Period–Luminosity Law", None, "potd_2026_11_24_sol.svg"),
    ("potd_2026_11_25", "Day 38 [potd_2026_11_25] — Zenith Stars & Summer Triangle", "potd_2026_11_25_desc.svg", "potd_2026_11_25_sol.svg"),
    ("potd_2026_11_26", "Day 39 [potd_2026_11_26] — Hot Jupiter Transmission & Contrast", None, "potd_2026_11_26_sol.svg"),
    ("potd_2026_11_27", "Day 40 [potd_2026_11_27] — Drift Timing & Polar Alignment", "potd_2026_11_27_desc.svg", "potd_2026_11_27_sol.svg"),
    ("potd_2026_11_28", "Day 41 [potd_2026_11_28] — Detached Eclipsing SB2 Binary", "potd_2026_11_28_desc.svg", "potd_2026_11_28_sol.svg"),
    ("potd_2026_11_29", "Day 42 [potd_2026_11_29] — Flat ΛCDM Acceleration & Lookback", None, "potd_2026_11_29_sol.svg"),
    ("potd_2026_11_30", "Day 43 [potd_2026_11_30] — Star Formation & Salpeter IMF", None, "potd_2026_11_30_sol.svg"),
    ("potd_2026_12_01", "Day 44 [potd_2026_12_01] — Thermal Glow of Exoplanet & Star", None, "potd_2026_12_01_sol.svg"),
    ("potd_2026_12_02", "Day 45 [potd_2026_12_02] — Arctic Circumpolar & Midnight Sun", "potd_2026_12_02_desc.svg", "potd_2026_12_02_sol.svg"),
    ("potd_2026_12_03", "Day 46 [potd_2026_12_03] — Measuring H_0 from SNe Ia", None, "potd_2026_12_03_sol.svg"),
    ("potd_2026_12_04", "Day 47 [potd_2026_12_04] — Galilean Moons 1:2:4 Resonance", "potd_2026_12_04_desc.svg", "potd_2026_12_04_sol.svg"),
    ("potd_2026_12_05", "Day 48 [potd_2026_12_05] — CCD Plate Scale & Exposure Scaling", None, "potd_2026_12_05_sol.svg"),
    ("potd_2026_12_06", "Day 49 [potd_2026_12_06] — Open Cluster CMD & Turnoff Age", None, "potd_2026_12_06_sol.svg"),
    ("potd_2026_12_07", "Day 50 [potd_2026_12_07] — The Unexpected Impulse", "potd_2026_12_07_desc.svg", "potd_2026_12_07_sol.svg"),
    ("potd_2026_12_08", "Day 51 [potd_2026_12_08] — The Disappearing Star (Eclipse)", None, "potd_2026_12_08_sol.svg"),
    ("potd_2026_12_09", "Day 52 [potd_2026_12_09] — Looking Back in Time (EdS)", None, "potd_2026_12_09_sol.svg"),
    ("potd_2026_12_10", "Day 53 [potd_2026_12_10] — A Relativistic Messenger (Bondi k)", "potd_2026_12_10_desc.svg", "potd_2026_12_10_sol.svg"),
    ("potd_2026_12_11", "Day 54 [potd_2026_12_11] — Measuring an Impossible Star (H-R)", None, "potd_2026_12_11_sol.svg"),
    ("potd_2026_12_12", "Day 55 [potd_2026_12_12] — The Dance of Two Stars (Binary)", "potd_2026_12_12_desc.svg", "potd_2026_12_12_sol.svg"),
    ("potd_2026_12_13", "Day 56 [potd_2026_12_13] — The Clock in the Dark (Pulsar)", None, "potd_2026_12_13_sol.svg"),
    ("potd_2026_12_14", "Day 57 [potd_2026_12_14] — Diffraction-Limited Close Binary", "potd_2026_12_14_desc.svg", "potd_2026_12_14_sol.svg"),
    ("potd_2026_12_15", "Day 58 [potd_2026_12_15] — Expanding Strömgren Sphere (O6)", None, "potd_2026_12_15_sol.svg"),
    ("potd_2026_12_16", "Day 59 [potd_2026_12_16] — Warm Sub-Neptune Scale Height", None, "potd_2026_12_16_sol.svg"),
    ("potd_2026_12_17", "Day 60 [potd_2026_12_17] — Power-Law Disk & Oort Constants", None, "potd_2026_12_17_sol.svg"),
    ("potd_2026_12_18", "Day 61 [potd_2026_12_18] — Eddington Quartic & Upper Mass", None, "potd_2026_12_18_sol.svg"),
    ("potd_2026_12_19", "Day 62 [potd_2026_12_19] — Tromsø Midnight Sun & Refraction", "potd_2026_12_19_desc.svg", "potd_2026_12_19_sol.svg"),
    ("potd_2026_12_20", "Day 63 [potd_2026_12_20] — Superluminal Blazar Inversion", None, "potd_2026_12_20_sol.svg"),
    ("potd_2026_12_21", "Day 64 [potd_2026_12_21] — Thermal & Rotational Broadening", None, "potd_2026_12_21_sol.svg"),
    ("potd_2026_12_22", "Day 65 [potd_2026_12_22] — Inverse-Compton CMB & B_CMB(z)", "potd_2026_12_22_desc.svg", "potd_2026_12_22_sol.svg"),
    ("potd_2026_12_23", "Day 66 [potd_2026_12_23] — Kelvin–Helmholtz Hayashi Track", None, "potd_2026_12_23_sol.svg"),
    ("potd_2026_12_24", "Day 67 [potd_2026_12_24] — Millisecond Pulsar Shapiro Delay", "potd_2026_12_24_desc.svg", "potd_2026_12_24_sol.svg"),
    ("potd_2026_12_25", "Day 68 [potd_2026_12_25] — Hot Jupiter Darwin Stability", None, "potd_2026_12_25_sol.svg"),
    ("potd_2026_12_26", "Day 69 [potd_2026_12_26] — Bouguer Extinction Photometry", None, "potd_2026_12_26_sol.svg"),
    ("potd_2026_12_27", "Day 70 [potd_2026_12_27] — Spherical Top-Hat Cluster Collapse", None, "potd_2026_12_27_sol.svg"),
    ("potd_2026_12_28", "Day 71 [potd_2026_12_28] — Two-Element Radio Interferometer", "potd_2026_12_28_desc.svg", "potd_2026_12_28_sol.svg"),
    ("potd_2026_12_29", "Day 72 [potd_2026_12_29] — 21-cm Hyperfine H I Cloud Mass", "potd_2026_12_29_desc.svg", "potd_2026_12_29_sol.svg"),
    ("potd_2026_12_30", "Day 73 [potd_2026_12_30] — Parallax & Red Dwarf Closest App.", "potd_2026_12_30_desc.svg", "potd_2026_12_30_sol.svg"),
    ("potd_2026_12_31", "Day 74 [potd_2026_12_31] — Baade–Wesselink Cepheid Distance", None, "potd_2026_12_31_sol.svg"),
    ("potd_2027_01_01", "Day 75 [potd_2027_01_01] — SS 433 Twin-Jet Relativistic Doppler", "potd_2027_01_01_desc.svg", "potd_2027_01_01_sol.svg"),
    ("potd_2027_01_02", "Day 76 [potd_2027_01_02] — WD Gravitational Redshift & Mestel", None, "potd_2027_01_02_sol.svg"),
    ("potd_2027_01_03", "Day 77 [potd_2027_01_03] — Seyfert 1 Reverberation Mapping", "potd_2027_01_03_desc.svg", "potd_2027_01_03_sol.svg"),
]

ROWS_F2C = [
    ("potd_2027_01_04", "Day 78 [potd_2027_01_04] — Eccentric Exoplanet Transits (T9)", "potd/potd_2027_01_04_desc.svg", "potd/potd_2027_01_04_sol.svg"),
    ("potd_2027_01_05", "Day 79 [potd_2027_01_05] — Type Ia Ni-56/Co-56 Light Curve (T7)", "potd/potd_2027_01_05_desc.svg", "potd/potd_2027_01_05_sol.svg"),
    ("potd_2027_01_06", "Day 80 [potd_2027_01_06] — Epicycles & Lindblad Resonances (T10)", "potd/potd_2027_01_06_desc.svg", "potd/potd_2027_01_06_sol.svg"),
    ("potw_2026_w11", "Week 11 [potw_2026_w11] — Echelle Gratings & RV Precision (T3)", "rotations/potw_2026_w11_desc.svg", "rotations/potw_2026_w11_sol.svg"),
    ("potw_2027_w12", "Week 12 [potw_2027_w12] — Sedov–Taylor & Radiative SNR (T6)", "rotations/potw_2027_w12_desc.svg", "rotations/potw_2027_w12_sol.svg"),
]

ROWS_F3A_P1 = [
    ("p1_usaaao_nao_2020", "2020 P1 [p1_usaaao_nao_2020] — Mars Quadrature Dates in 2020", "p1_usaaao_nao_2020_desc.svg", "p1_usaaao_nao_2020_sol.svg"),
    ("p2_usaaao_nao_2020", "2020 P2 [p2_usaaao_nao_2020] — Betelgeuse Isothermal Radial Pulsat...", None, "p2_usaaao_nao_2020_sol.svg"),
    ("p3_usaaao_nao_2020", "2020 P3 [p3_usaaao_nao_2020] — Lyman-Break Galaxy Selection in the...", None, "p3_usaaao_nao_2020_sol.svg"),
    ("p4_usaaao_nao_2020", "2020 P4 [p4_usaaao_nao_2020] — TRAPPIST-1d Radial Velocity Semi-Am...", None, "p4_usaaao_nao_2020_sol.svg"),
    ("p5_usaaao_nao_2020", "2020 P5 [p5_usaaao_nao_2020] — Central Pressure & Metallic Hydroge...", None, "p5_usaaao_nao_2020_sol.svg"),
    ("p6_usaaao_nao_2020", "2020 P6 [p6_usaaao_nao_2020] — Telescope Optics & Binary Star Reso...", "p6_usaaao_nao_2020_desc.svg", "p6_usaaao_nao_2020_sol.svg"),
    ("p7_usaaao_nao_2020", "2020 P7 [p7_usaaao_nao_2020] — Exponential Galaxy Rotation Curve &...", None, "p7_usaaao_nao_2020_sol.svg"),
    ("p9_usaaao_nao_2020", "2020 P9 [p9_usaaao_nao_2020] — Black Hole Effective Potential, ISC...", None, "p9_usaaao_nao_2020_sol.svg"),
    ("p10_usaaao_nao_2020", "2020 P10 [p10_usaaao_nao_2020] — Interstellar Extinction, Ballestero...", None, "p10_usaaao_nao_2020_sol.svg"),
    ("p11_usaaao_nao_2020", "2020 P11 [p11_usaaao_nao_2020] — Globular Cluster M15 Color-Magnitud...", "__BUCKET_A__:assets/img/USAAAO_NAO_2020/P11_fig1_USAAAO_NAO_2020.jpeg", "p11_usaaao_nao_2020_sol.svg"),
    ("p12_usaaao_nao_2020", "2020 P12 [p12_usaaao_nao_2020] — Solar HMI Magnetograms, Hale Polari...", "__BUCKET_A__:assets/img/USAAAO_NAO_2020/P12_fig1_USAAAO_NAO_2020.jpeg", "p12_usaaao_nao_2020_sol.svg"),
    ("p1_usaaao_nao_2021", "2021 P1 [p1_usaaao_nao_2021] — Jupiter's Intrinsic Temperature & I...", None, "p1_usaaao_nao_2021_sol.svg"),
    ("p2_usaaao_nao_2021", "2021 P2 [p2_usaaao_nao_2021] — Solar Convection Zone Adiabatic Tem...", None, "p2_usaaao_nao_2021_sol.svg"),
    ("p3_usaaao_nao_2021", "2021 P3 [p3_usaaao_nao_2021] — Distance Independence of Galaxy Sur...", None, "p3_usaaao_nao_2021_sol.svg"),
    ("p4_usaaao_nao_2021", "2021 P4 [p4_usaaao_nao_2021] — Orbital Eccentricity from State Vec...", "p4_usaaao_nao_2021_desc.svg", "p4_usaaao_nao_2021_sol.svg"),
    ("p5_usaaao_nao_2021", "2021 P5 [p5_usaaao_nao_2021] — Wait Time Until Winter Solstice Sun...", None, "p5_usaaao_nao_2021_sol.svg"),
    ("p6_usaaao_nao_2021", "2021 P6 [p6_usaaao_nao_2021] — Relativistic Light Clock & Time Dil...", "__BUCKET_A__:assets/img/USAAAO_NAO_2021/P6_fig1_USAAAO_NAO_2021.jpeg", "p6_usaaao_nao_2021_sol.svg"),
    ("p7_usaaao_nao_2021", "2021 P7 [p7_usaaao_nao_2021] — Hohmann vs. Bi-Elliptic Transfer Or...", "__BUCKET_A__:assets/img/USAAAO_NAO_2021/P7_fig1_USAAAO_NAO_2021.jpeg", "p7_usaaao_nao_2021_sol.svg"),
    ("p8_usaaao_nao_2021", "2021 P8 [p8_usaaao_nao_2021] — Radial Satellite Ejection from a Ci...", "p8_usaaao_nao_2021_desc.svg", "p8_usaaao_nao_2021_sol.svg"),
    ("p9_usaaao_nao_2021", "2021 P9 [p9_usaaao_nao_2021] — Big Bang Nucleosynthesis, Deuterium...", None, "p9_usaaao_nao_2021_sol.svg"),
    ("p10_usaaao_nao_2021", "2021 P10 [p10_usaaao_nao_2021] — The 2020 Great Conjunction: Multi-P...", "p10_usaaao_nao_2021_desc.svg", "p10_usaaao_nao_2021_sol.svg"),
    ("p1_usaaao_nao_2022", "2022 P1 [p1_usaaao_nao_2022] — Lyman-Alpha Redshift and Hubble Dis...", None, "p1_usaaao_nao_2022_sol.svg"),
    ("p2_usaaao_nao_2022", "2022 P2 [p2_usaaao_nao_2022] — Eclipsing Binary Mass Function", None, "p2_usaaao_nao_2022_sol.svg"),
    ("p3_usaaao_nao_2022", "2022 P3 [p3_usaaao_nao_2022] — Exoplanet Radius from Transit Photo...", None, "p3_usaaao_nao_2022_sol.svg"),
    ("p4_usaaao_nao_2022", "2022 P4 [p4_usaaao_nao_2022] — Posidonius's Measurement of Earth's...", "p4_usaaao_nao_2022_desc.svg", "p4_usaaao_nao_2022_sol.svg"),
    ("p5_usaaao_nao_2022", "2022 P5 [p5_usaaao_nao_2022] — Classical Electron–Proton Coulomb O...", None, "p5_usaaao_nao_2022_sol.svg"),
    ("p6_usaaao_nao_2022", "2022 P6 [p6_usaaao_nao_2022] — The Speed of Light: Ole Rømer and I...", "p6_usaaao_nao_2022_desc.svg", "p6_usaaao_nao_2022_sol.svg"),
    ("p7_usaaao_nao_2022", "2022 P7 [p7_usaaao_nao_2022] — Meteorite–Space Station Inelastic C...", "p7_usaaao_nao_2022_desc.svg", "p7_usaaao_nao_2022_sol.svg"),
    ("p8_usaaao_nao_2022", "2022 P8 [p8_usaaao_nao_2022] — The Curious Orbit of James Webb (JW...", "p8_usaaao_nao_2022_desc.svg", "p8_usaaao_nao_2022_sol.svg"),
]

ROWS_F3A_P2 = [
    ("p1_usaaao_nao_2023", "2023 P1 [p1_usaaao_nao_2023] — White Dwarf Electron Degeneracy Den...", None, "p1_usaaao_nao_2023_sol.svg"),
    ("p2_usaaao_nao_2023", "2023 P2 [p2_usaaao_nao_2023] — Large Magellanic Cloud Redshift & V...", None, "p2_usaaao_nao_2023_sol.svg"),
    ("p3_usaaao_nao_2023", "2023 P3 [p3_usaaao_nao_2023] — Culmination Time of Vega & Equation...", None, "p3_usaaao_nao_2023_sol.svg"),
    ("p4_usaaao_nao_2023", "2023 P4 [p4_usaaao_nao_2023] — Hyperfine Splitting & Classical Est...", "p4_usaaao_nao_2023_desc.svg", "p4_usaaao_nao_2023_sol.svg"),
    ("p5_usaaao_nao_2023", "2023 P5 [p5_usaaao_nao_2023] — Quantum Tunneling and Proton–Proton...", "__BUCKET_A__:assets/img/USAAAO_NAO_2023/P5_fig1_USAAAO_NAO_2023.jpeg", "p5_usaaao_nao_2023_sol.svg"),
    ("p6_usaaao_nao_2023", "2023 P6 [p6_usaaao_nao_2023] — Into the Wilds: Miniature Solar Sys...", None, "p6_usaaao_nao_2023_sol.svg"),
    ("p8_usaaao_nao_2023", "2023 P8 [p8_usaaao_nao_2023] — Interstellar Comet 'Scratcher Crab'...", "__BUCKET_A__:assets/img/USAAAO_NAO_2023/P8_fig1_USAAAO_NAO_2023.jpeg", "p8_usaaao_nao_2023_sol.svg"),
    ("p1_usaaao_nao_2024", "2024 P1 [p1_usaaao_nao_2024] — Boomerang Nebula: Adiabatic Cooling...", None, "p1_usaaao_nao_2024_sol.svg"),
    ("p2_usaaao_nao_2024", "2024 P2 [p2_usaaao_nao_2024] — Gegenschein: Zodiacal Dust Surface...", "p2_usaaao_nao_2024_desc.svg", "p2_usaaao_nao_2024_sol.svg"),
    ("p5_usaaao_nao_2024", "2024 P5 [p5_usaaao_nao_2024] — Neutrino Decoupling & Piecewise Rad...", None, "p5_usaaao_nao_2024_sol.svg"),
    ("p6_usaaao_nao_2024", "2024 P6 [p6_usaaao_nao_2024] — Spiff's Adventures: Limb Darkening...", None, "p6_usaaao_nao_2024_sol.svg"),
    ("p7_usaaao_nao_2024", "2024 P7 [p7_usaaao_nao_2024] — TESS (Terrestrial Earth Stalking Sa...", "__BUCKET_A__:assets/img/USAAAO_NAO_2024/P7_fig1_USAAAO_NAO_2024.jpeg", "p7_usaaao_nao_2024_sol.svg"),
    ("p1_usaaao_nao_2025", "2025 P1 [p1_usaaao_nao_2025] — Tracking a Boötes Exoplanet via Kep...", "__BUCKET_A__:assets/img/USAAAO_NAO_2025/P1_fig1_USAAAO_NAO_2025.jpeg", "p1_usaaao_nao_2025_sol.svg"),
    ("p2_usaaao_nao_2025", "2025 P2 [p2_usaaao_nao_2025] — The Eye as a Camera: Naked-Eye Limi...", None, "p2_usaaao_nao_2025_sol.svg"),
    ("p3_usaaao_nao_2025", "2025 P3 [p3_usaaao_nao_2025] — Solar Sailing from the Solar Surfac...", "p3_usaaao_nao_2025_desc.svg", "p3_usaaao_nao_2025_sol.svg"),
    ("p4_usaaao_nao_2025", "2025 P4 [p4_usaaao_nao_2025] — Gravitational Waves & Binary Neutro...", "p4_usaaao_nao_2025_desc.svg", "p4_usaaao_nao_2025_sol.svg"),
    ("p6_usaaao_nao_2025", "2025 P6 [p6_usaaao_nao_2025] — Globular Star Cluster: Virial Contr...", "__BUCKET_A__:assets/img/USAAAO_NAO_2025/P6_fig1_USAAAO_NAO_2025.jpeg", "p6_usaaao_nao_2025_sol.svg"),
    ("p1_usaaao_nao_2026", "2026 P1 [p1_usaaao_nao_2026] — A 'Gravitational Atom': Bohr Radius...", None, "p1_usaaao_nao_2026_sol.svg"),
    ("p2_usaaao_nao_2026", "2026 P2 [p2_usaaao_nao_2026] — Celestial Sphere: Night at the Obse...", "p2_usaaao_nao_2026_desc.svg", "p2_usaaao_nao_2026_sol.svg"),
    ("p5_usaaao_nao_2026", "2026 P5 [p5_usaaao_nao_2026] — Enceladus Geysers: Escape Velocity...", "__BUCKET_A__:assets/img/USAAAO_NAO_2026/P5_fig1_USAAAO_NAO_2026.jpeg", "p5_usaaao_nao_2026_sol.svg"),
    ("p7_usaaao_nao_2026", "2026 P7 [p7_usaaao_nao_2026] — Interstellar Flight Across Crux: Ro...", "p7_usaaao_nao_2026_desc.svg", "p7_usaaao_nao_2026_sol.svg"),
    ("p8_usaaao_nao_2026", "2026 P8 [p8_usaaao_nao_2026] — Watch Out! Special Relativity, Dopp...", "p8_usaaao_nao_2026_desc.svg", "p8_usaaao_nao_2026_sol.svg"),
]

ROWS_F3B_P1 = [
    ("p3_usaaao_nao_2014", "2014 P3 [p3_usaaao_nao_2014] — Lunar Phase from Meridian Culminati...", None, "p3_usaaao_nao_2014_sol.svg"),
    ("p4_usaaao_nao_2014", "2014 P4 [p4_usaaao_nao_2014] — Evolutionary Sequence of a Solar-Ma...", None, "p4_usaaao_nao_2014_sol.svg"),
    ("p6_usaaao_nao_2014", "2014 P6 [p6_usaaao_nao_2014] — Advantage of the Sun–Earth L2 Orbit...", None, "p6_usaaao_nao_2014_sol.svg"),
    ("p8_usaaao_nao_2014", "2014 P8 [p8_usaaao_nao_2014] — Magnifying Power of an 8-inch f/6 D...", None, "p8_usaaao_nao_2014_sol.svg"),
    ("p9_usaaao_nao_2014", "2014 P9 [p9_usaaao_nao_2014] — Limiting Magnitude Gain of a 200 mm...", None, "p9_usaaao_nao_2014_sol.svg"),
    ("p10_usaaao_nao_2014", "2014 P10 [p10_usaaao_nao_2014] — Equatorial vs. Alt-Azimuth Telescop...", None, "p10_usaaao_nao_2014_sol.svg"),
    ("p12_usaaao_nao_2014", "2014 P12 [p12_usaaao_nao_2014] — Circumpolar Star Criterion from Rom...", None, "p12_usaaao_nao_2014_sol.svg"),
    ("p13_usaaao_nao_2014", "2014 P13 [p13_usaaao_nao_2014] — Next Perihelion Return of Halley's...", None, "p13_usaaao_nao_2014_sol.svg"),
    ("p14_usaaao_nao_2014", "2014 P14 [p14_usaaao_nao_2014] — Maximum Heliocentric Speed of a Par...", None, "p14_usaaao_nao_2014_sol.svg"),
    ("p16_usaaao_nao_2014", "2014 P16 [p16_usaaao_nao_2014] — Shortest Daylight Duration in Roman...", None, "p16_usaaao_nao_2014_sol.svg"),
    ("p17_usaaao_nao_2014", "2014 P17 [p17_usaaao_nao_2014] — Hohmann Transfer to Mars: Flight Ti...", "p17_usaaao_nao_2014_desc.svg", "p17_usaaao_nao_2014_sol.svg"),
    ("p18_usaaao_nao_2014", "2014 P18 [p18_usaaao_nao_2014] — Circumpolar Stars: Horizon Conditio...", None, "p18_usaaao_nao_2014_sol.svg"),
    ("p19_usaaao_nao_2014", "2014 P19 [p19_usaaao_nao_2014] — Newtonian Derivation of Critical De...", None, "p19_usaaao_nao_2014_sol.svg"),
    ("p1_usaaao_nao_2015", "2015 P1 [p1_usaaao_nao_2015] — Radius of a Hot Blue Star from Magn...", None, "p1_usaaao_nao_2015_sol.svg"),
    ("p2_usaaao_nao_2015", "2015 P2 [p2_usaaao_nao_2015] — Hot-Jupiter Mass from a 3-Day Radia...", None, "p2_usaaao_nao_2015_sol.svg"),
    ("p3_usaaao_nao_2015", "2015 P3 [p3_usaaao_nao_2015] — Comparing Angular Momentum of the S...", None, "p3_usaaao_nao_2015_sol.svg"),
    ("p4_usaaao_nao_2015", "2015 P4 [p4_usaaao_nao_2015] — Star Cluster Distance & Age from th...", None, "p4_usaaao_nao_2015_sol.svg"),
    ("p5_usaaao_nao_2015", "2015 P5 [p5_usaaao_nao_2015] — Future Cooling Time of an Einstein–...", None, "p5_usaaao_nao_2015_sol.svg"),
    ("p6_usaaao_nao_2015", "2015 P6 [p6_usaaao_nao_2015] — Luminosity & MK Spectral Classifica...", None, "p6_usaaao_nao_2015_sol.svg"),
    ("p7_usaaao_nao_2015", "2015 P7 [p7_usaaao_nao_2015] — CMB Blackbody Temperature Evolution...", None, "p7_usaaao_nao_2015_sol.svg"),
    ("p8_usaaao_nao_2015", "2015 P8 [p8_usaaao_nao_2015] — Derivation of Planetary Blackbody E...", "p8_usaaao_nao_2015_desc.svg", "p8_usaaao_nao_2015_sol.svg"),
    ("p9_usaaao_nao_2015", "2015 P9 [p9_usaaao_nao_2015] — CCD Pixel Plate Scale on an f/10 Te...", None, "p9_usaaao_nao_2015_sol.svg"),
    ("p10_usaaao_nao_2015", "2015 P10 [p10_usaaao_nao_2015] — Hohmann Transfer from Low Earth Orb...", "p10_usaaao_nao_2015_desc.svg", "p10_usaaao_nao_2015_sol.svg"),
    ("p11_usaaao_nao_2015", "2015 P11 [p11_usaaao_nao_2015] — Parallax Distance Using an Eccentri...", "p11_usaaao_nao_2015_desc.svg", "p11_usaaao_nao_2015_sol.svg"),
    ("p12_usaaao_nao_2015", "2015 P12 [p12_usaaao_nao_2015] — Time from Vernal Equinox to Solar R...", "p12_usaaao_nao_2015_desc.svg", "p12_usaaao_nao_2015_sol.svg"),
    ("p13_usaaao_nao_2015", "2015 P13 [p13_usaaao_nao_2015] — Rigel & Betelgeuse: Separation, Pos...", "p13_usaaao_nao_2015_desc.svg", "p13_usaaao_nao_2015_sol.svg"),
    ("p14_usaaao_nao_2015", "2015 P14 [p14_usaaao_nao_2015] — Eclipsing Spectroscopic Binary Orbi...", "__BUCKET_A__:assets/img/USAAAO_NAO_2015/P14_fig1_USAAAO_NAO_2015.jpeg", "p14_usaaao_nao_2015_sol.svg"),
]

ROWS_F3B_P2 = [
    ("p1_usaaao_nao_2016", "2016 P1 [p1_usaaao_nao_2016] — Long-Period Comet Aphelion Distance...", None, "p1_usaaao_nao_2016_sol.svg"),
    ("p2_usaaao_nao_2016", "2016 P2 [p2_usaaao_nao_2016] — E-ELT Direct-Imaging Distance Limit...", None, "p2_usaaao_nao_2016_sol.svg"),
    ("p3_usaaao_nao_2016", "2016 P3 [p3_usaaao_nao_2016] — Exoplanet Eccentricity from an Asym...", None, "p3_usaaao_nao_2016_sol.svg"),
    ("p4_usaaao_nao_2016", "2016 P4 [p4_usaaao_nao_2016] — Kirchhoff's Laws: Emission-Line vs....", None, "p4_usaaao_nao_2016_sol.svg"),
    ("p5_usaaao_nao_2016", "2016 P5 [p5_usaaao_nao_2016] — Vector Proof of the Equilateral Lag...", "p5_usaaao_nao_2016_desc.svg", "p5_usaaao_nao_2016_sol.svg"),
    ("p6_usaaao_nao_2016", "2016 P6 [p6_usaaao_nao_2016] — Apparent L-Band Magnitude of the Su...", None, "p6_usaaao_nao_2016_sol.svg"),
    ("p7_usaaao_nao_2016", "2016 P7 [p7_usaaao_nao_2016] — Individual Apparent Magnitudes of A...", None, "p7_usaaao_nao_2016_sol.svg"),
    ("p8_usaaao_nao_2016", "2016 P8 [p8_usaaao_nao_2016] — Relativistic Time Dilation of Cosmi...", None, "p8_usaaao_nao_2016_sol.svg"),
    ("p9_usaaao_nao_2016", "2016 P9 [p9_usaaao_nao_2016] — UBV Photometry, Interstellar Extinc...", None, "p9_usaaao_nao_2016_sol.svg"),
    ("p10_usaaao_nao_2016", "2016 P10 [p10_usaaao_nao_2016] — Eclipsing Binary Stellar Radius Rat...", "p10_usaaao_nao_2016_desc.svg", "p10_usaaao_nao_2016_sol.svg"),
    ("p11_usaaao_nao_2016", "2016 P11 [p11_usaaao_nao_2016] — Non-Eclipsed Apparent Magnitude of...", None, "p11_usaaao_nao_2016_sol.svg"),
    ("p12_usaaao_nao_2016", "2016 P12 [p12_usaaao_nao_2016] — Exoplanet Radius & Error Propagatio...", None, "p12_usaaao_nao_2016_sol.svg"),
    ("p13_usaaao_nao_2016", "2016 P13 [p13_usaaao_nao_2016] — Positional Astronomy from Jakarta:...", "p13_usaaao_nao_2016_desc.svg", "p13_usaaao_nao_2016_sol.svg"),
    ("p14_usaaao_nao_2016", "2016 P14 [p14_usaaao_nao_2016] — Cosmic Microwave Background, Matter...", None, "p14_usaaao_nao_2016_sol.svg"),
    ("p1_usaaao_nao_2017", "2017 P1 [p1_usaaao_nao_2017] — Central Pressure of a Constant-Dens...", None, "p1_usaaao_nao_2017_sol.svg"),
    ("p2_usaaao_nao_2017", "2017 P2 [p2_usaaao_nao_2017] — Solar Spin vs. Jupiter's Orbital An...", None, "p2_usaaao_nao_2017_sol.svg"),
    ("p3_usaaao_nao_2017", "2017 P3 [p3_usaaao_nao_2017] — Relativistic Quasar Jet Arrival Tim...", "__BUCKET_A__:assets/img/USAAAO_NAO_2017/P3_fig1_USAAAO_NAO_2017.jpeg", "p3_usaaao_nao_2017_sol.svg"),
    ("p4_usaaao_nao_2017", "2017 P4 [p4_usaaao_nao_2017] — Cosmological Redshift in a Piecewis...", "p4_usaaao_nao_2017_desc.svg", "p4_usaaao_nao_2017_sol.svg"),
    ("p5_usaaao_nao_2017", "2017 P5 [p5_usaaao_nao_2017] — Eddington Luminosity & Astrophysica...", None, "p5_usaaao_nao_2017_sol.svg"),
    ("p6_usaaao_nao_2017", "2017 P6 [p6_usaaao_nao_2017] — Equatorial-to-Horizontal Coordinate...", "p6_usaaao_nao_2017_desc.svg", "p6_usaaao_nao_2017_sol.svg"),
    ("p7_usaaao_nao_2017", "2017 P7 [p7_usaaao_nao_2017] — Protoplanetary Disk Alpha-Viscosity...", "p7_usaaao_nao_2017_desc.svg", "p7_usaaao_nao_2017_sol.svg"),
    ("p8_usaaao_nao_2017", "2017 P8 [p8_usaaao_nao_2017] — Mass-Transfer Gas Stream Apsides in...", "__BUCKET_A__:assets/img/USAAAO_NAO_2017/P8_fig1_USAAAO_NAO_2017.jpeg", "p8_usaaao_nao_2017_sol.svg"),
]

ROWS_F3B_P3 = [
    ("p1_usaaao_nao_2018", "2018 P1 [p1_usaaao_nao_2018] — Radial Velocity Semi-Amplitude of a...", None, "p1_usaaao_nao_2018_sol.svg"),
    ("p2_usaaao_nao_2018", "2018 P2 [p2_usaaao_nao_2018] — Orbital Eccentricity of Hypothesize...", None, "p2_usaaao_nao_2018_sol.svg"),
    ("p3_usaaao_nao_2018", "2018 P3 [p3_usaaao_nao_2018] — Main-Sequence Lifetimes Across Stel...", None, "p3_usaaao_nao_2018_sol.svg"),
    ("p4_usaaao_nao_2018", "2018 P4 [p4_usaaao_nao_2018] — VLA Radio Baseline vs. Optical Tele...", None, "p4_usaaao_nao_2018_sol.svg"),
    ("p5_usaaao_nao_2018", "2018 P5 [p5_usaaao_nao_2018] — Telescope Focal Ratio from Magnific...", None, "p5_usaaao_nao_2018_sol.svg"),
    ("p6_usaaao_nao_2018", "2018 P6 [p6_usaaao_nao_2018] — Human Body Blackbody Power & Peak W...", None, "p6_usaaao_nao_2018_sol.svg"),
    ("p7_usaaao_nao_2018", "2018 P7 [p7_usaaao_nao_2018] — Vernal Equinox Noon Shadow Latitude...", "p7_usaaao_nao_2018_desc.svg", "p7_usaaao_nao_2018_sol.svg"),
    ("p8_usaaao_nao_2018", "2018 P8 [p8_usaaao_nao_2018] — Proton–Deuterium Fusion Energy in t...", None, "p8_usaaao_nao_2018_sol.svg"),
    ("p9_usaaao_nao_2018", "2018 P9 [p9_usaaao_nao_2018] — Solar Wind Ram-Pressure Force on th...", None, "p9_usaaao_nao_2018_sol.svg"),
    ("p10_usaaao_nao_2018", "2018 P10 [p10_usaaao_nao_2018] — Total Solar Power Intercepted by Ma...", None, "p10_usaaao_nao_2018_sol.svg"),
    ("p11_usaaao_nao_2018", "2018 P11 [p11_usaaao_nao_2018] — Virialization Luminosity of a Colla...", None, "p11_usaaao_nao_2018_sol.svg"),
    ("p12_usaaao_nao_2018", "2018 P12 [p12_usaaao_nao_2018] — WASP-14b: Transit Photometry, Mean...", "__BUCKET_A__:assets/img/USAAAO_NAO_2018/P12_fig1_USAAAO_NAO_2018.jpeg", "p12_usaaao_nao_2018_sol.svg"),
    ("p13_usaaao_nao_2018", "2018 P13 [p13_usaaao_nao_2018] — Sualocin & Rotanev: 3D Interstellar...", "p13_usaaao_nao_2018_desc.svg", "p13_usaaao_nao_2018_sol.svg"),
    ("p14_usaaao_nao_2018", "2018 P14 [p14_usaaao_nao_2018] — Cosmic Nucleosynthesis Energy Budge...", None, "p14_usaaao_nao_2018_sol.svg"),
    ("p1_usaaao_nao_2019", "2019 P1 [p1_usaaao_nao_2019] — Baryonic Matter Density at Big Bang...", None, "p1_usaaao_nao_2019_sol.svg"),
    ("p2_usaaao_nao_2019", "2019 P2 [p2_usaaao_nao_2019] — Supermoon Total Lunar Eclipse Durat...", "p2_usaaao_nao_2019_desc.svg", "p2_usaaao_nao_2019_sol.svg"),
    ("p3_usaaao_nao_2019", "2019 P3 [p3_usaaao_nao_2019] — Rising & Setting Symmetry of Two St...", "p3_usaaao_nao_2019_desc.svg", "p3_usaaao_nao_2019_sol.svg"),
    ("p4_usaaao_nao_2019", "2019 P4 [p4_usaaao_nao_2019] — Hydrostatic Pressure Gradient for a...", None, "p4_usaaao_nao_2019_sol.svg"),
    ("p5_usaaao_nao_2019", "2019 P5 [p5_usaaao_nao_2019] — Hoover Dam Star Map: Axial Precessi...", "__BUCKET_A__:assets/img/USAAAO_NAO_2019/P5_fig1_USAAAO_NAO_2019.jpeg", "p5_usaaao_nao_2019_sol.svg"),
    ("p6_usaaao_nao_2019", "2019 P6 [p6_usaaao_nao_2019] — Spitzer Full-Phase Light Curve of H...", "__BUCKET_A__:assets/img/USAAAO_NAO_2019/P6_fig1_USAAAO_NAO_2019.jpeg", "p6_usaaao_nao_2019_sol.svg"),
    ("p7_usaaao_nao_2019", "2019 P7 [p7_usaaao_nao_2019] — Polytropic Mass–Radius Scaling, Haw...", None, "p7_usaaao_nao_2019_sol.svg"),
    ("p8_usaaao_nao_2019", "2019 P8 [p8_usaaao_nao_2019] — Varying-G Cosmology: Present Age &...", None, "p8_usaaao_nao_2019_sol.svg"),
    ("p9_usaaao_nao_2019", "2019 P9 [p9_usaaao_nao_2019] — Great-Circle Flight from Boston to...", "p9_usaaao_nao_2019_desc.svg", "p9_usaaao_nao_2019_sol.svg"),
    ("p10_usaaao_nao_2019", "2019 P10 [p10_usaaao_nao_2019] — Gyromagnetic Ratio & Magnetic Momen...", "__BUCKET_A__:assets/img/USAAAO_NAO_2019/P10_fig1_USAAAO_NAO_2019.jpeg", "p10_usaaao_nao_2019_sol.svg"),
    ("p11_usaaao_nao_2019", "2019 P11 [p11_usaaao_nao_2019] — Cygnus X-1 / HDE 226868: Binary Orb...", "__BUCKET_A__:assets/img/USAAAO_NAO_2019/P11_fig1_USAAAO_NAO_2019.jpeg", "p11_usaaao_nao_2019_sol.svg"),
]

ROWS_F4A_P1 = [
    ("q1_usaaao_2024", "2024 Q1 [q1_usaaao_2024] — MIThenge Corridor Solar Alignment", "q1_usaaao_2024_desc.svg", "q1_usaaao_2024_sol.svg"),
    ("q3_usaaao_2024", "2024 Q3 [q3_usaaao_2024] — Geometric Transit Probability of Earth", None, "q3_usaaao_2024_sol.svg"),
    ("q7_usaaao_2024", "2024 Q7 [q7_usaaao_2024] — Rocket Periapsis from Orbital Area", None, "q7_usaaao_2024_sol.svg"),
    ("q9_usaaao_2024", "2024 Q9 [q9_usaaao_2024] — Parallax Volume on Mars vs. Earth", None, "q9_usaaao_2024_sol.svg"),
    ("q10_usaaao_2024", "2024 Q10 [q10_usaaao_2024] — M52 on a Zero-Obliquity Planet", "q10_usaaao_2024_desc.svg", "q10_usaaao_2024_sol.svg"),
    ("q11_12_usaaao_2024", "2024 Q11-12 [q11_12_usaaao_2024] — Zenith Passage & Deep Shaft", "q11_12_usaaao_2024_desc.svg", "q11_12_usaaao_2024_sol.svg"),
    ("q13_usaaao_2024", "2024 Q13 [q13_usaaao_2024] — Binary Star Kinematics Snapshot", "__BUCKET_A__:assets/img/USAAAO_2024/Q13_USAAAO_2024.jpeg", "q13_usaaao_2024_sol.svg"),
    ("q14_usaaao_2024", "2024 Q14 [q14_usaaao_2024] — Solar Differential Rotation Lap", None, "q14_usaaao_2024_sol.svg"),
    ("q15_usaaao_2024", "2024 Q15 [q15_usaaao_2024] — Relativistic Proton Turning Point", None, "q15_usaaao_2024_sol.svg"),
    ("q17_usaaao_2024", "2024 Q17 [q17_usaaao_2024] — ELT Direct Imaging Resolution", None, "q17_usaaao_2024_sol.svg"),
    ("q18_19_usaaao_2024", "2024 Q18-19 [q18_19_usaaao_2024] — Sundial Shadow & Polar Gnomon", "q18_19_usaaao_2024_desc.svg", "q18_19_usaaao_2024_sol.svg"),
    ("q23_usaaao_2024", "2024 Q23 [q23_usaaao_2024] — Peak Frequency vs. Wavelength (Void)", None, "q23_usaaao_2024_sol.svg"),
    ("q26_usaaao_2024", "2024 Q26 [q26_usaaao_2024] — Telescope Focal Length for Moon FOV", None, "q26_usaaao_2024_sol.svg"),
    ("q28_usaaao_2024", "2024 Q28 [q28_usaaao_2024] — Great-Circle Flight Navigation Error", "q28_usaaao_2024_desc.svg", "q28_usaaao_2024_sol.svg"),
    ("q29_30_usaaao_2024", "2024 Q29-30 [q29_30_usaaao_2024] — LARES Altitude & Photometry", "q29_30_usaaao_2024_desc.svg", "q29_30_usaaao_2024_sol.svg"),
]

ROWS_F4A_P2 = [
    ("q2_3_usaaao_2025", "2025 Q2-3 [q2_3_usaaao_2025] — Gas Giant Radiative Cooling", None, "q2_3_usaaao_2025_sol.svg"),
    ("q6_usaaao_2025", "2025 Q6 [q6_usaaao_2025] — Galileo's Satellite Celestial Equator", "q6_usaaao_2025_desc.svg", "q6_usaaao_2025_sol.svg"),
    ("q7_usaaao_2025", "2025 Q7 [q7_usaaao_2025] — Geodesic Distance: Boston to Mumbai", None, "q7_usaaao_2025_sol.svg"),
    ("q8_usaaao_2025", "2025 Q8 [q8_usaaao_2025] — Spectral Line Broadening Mechanisms", None, "q8_usaaao_2025_sol.svg"),
    ("q14_16_usaaao_2025", "2025 Q14-16 [q14_16_usaaao_2025] — Rotating Station Coriolis Dynamics", "__BUCKET_A__:assets/img/USAAAO_2025/Q14-16_USAAAO_2025.jpeg", "q14_16_usaaao_2025_sol.svg"),
    ("q17_usaaao_2025", "2025 Q17 [q17_usaaao_2025] — Radiative vs. Conductive Core", None, "q17_usaaao_2025_sol.svg"),
    ("q18_usaaao_2025", "2025 Q18 [q18_usaaao_2025] — Sunrise & Sunset Shadow Azimuths", "q18_usaaao_2025_desc.svg", "q18_usaaao_2025_sol.svg"),
    ("q20_usaaao_2025", "2025 Q20 [q20_usaaao_2025] — Celestial Navigation & Eq. of Time", None, "q20_usaaao_2025_sol.svg"),
    ("q21_usaaao_2025", "2025 Q21 [q21_usaaao_2025] — Vertical Alignment: Rigel & Betelgeuse", "q21_usaaao_2025_desc.svg", "q21_usaaao_2025_sol.svg"),
    ("q22_usaaao_2025", "2025 Q22 [q22_usaaao_2025] — Maximum Evening Visibility of Venus", "q22_usaaao_2025_desc.svg", "q22_usaaao_2025_sol.svg"),
    ("q25_usaaao_2025", "2025 Q25 [q25_usaaao_2025] — Stellar T_eff from CCD Image Size", None, "q25_usaaao_2025_sol.svg"),
    ("q3_usaaao_2026", "2026 Q3 [q3_usaaao_2026] — Flat Galactic Rotation Curve", None, "q3_usaaao_2026_sol.svg"),
    ("q8_usaaao_2026", "2026 Q8 [q8_usaaao_2026] — Black Hole Mass Evaporation Curve", None, "q8_usaaao_2026_sol.svg"),
    ("q12_usaaao_2026", "2026 Q12 [q12_usaaao_2026] — Extraterrestrial Transit of Jupiter", "__BUCKET_A__:assets/img/USAAAO_2026/Q12_a_USAAAO_2026.jpeg", "q12_usaaao_2026_sol.svg"),
    ("q13_usaaao_2026", "2026 Q13 [q13_usaaao_2026] — Min Separation: Algol & the Sun", "q13_usaaao_2026_desc.svg", "q13_usaaao_2026_sol.svg"),
    ("q14_usaaao_2026", "2026 Q14 [q14_usaaao_2026] — Expanding Gas Cloud Optical Depth", None, "q14_usaaao_2026_sol.svg"),
    ("q17_usaaao_2026", "2026 Q17 [q17_usaaao_2026] — Dynamical Friction & Virial Cluster", None, "q17_usaaao_2026_sol.svg"),
    ("q19_usaaao_2026", "2026 Q19 [q19_usaaao_2026] — Stellar Density Profile Integration", None, "q19_usaaao_2026_sol.svg"),
    ("q24_usaaao_2026", "2026 Q24 [q24_usaaao_2026] — Chained Supernova Redshifts", "q24_usaaao_2026_desc.svg", "q24_usaaao_2026_sol.svg"),
    ("q25_usaaao_2026", "2026 Q25 [q25_usaaao_2026] — Hydrogen Spectral Lines Ordering", None, "q25_usaaao_2026_sol.svg"),
    ("q26_usaaao_2026", "2026 Q26 [q26_usaaao_2026] — Eclipsing Binary Temperature Ratio", None, "q26_usaaao_2026_sol.svg"),
    ("q27_usaaao_2026", "2026 Q27 [q27_usaaao_2026] — Kirkwood Gaps & Orbital Resonance", "__BUCKET_A__:assets/img/USAAAO_2026/Q27_USAAAO_2026.jpeg", "q27_usaaao_2026_sol.svg"),
    ("q29_usaaao_2026", "2026 Q29 [q29_usaaao_2026] — Solar vs. CMB Photon Flux Ratio", None, "q29_usaaao_2026_sol.svg"),
]

ROWS_F4B_P1 = [
    ("q3_usaaao_2021", "2021 Q3 [q3_usaaao_2021] — HD 209458 Radial Velocity Semi-Amp", None, "q3_usaaao_2021_sol.svg"),
    ("q7_usaaao_2021", "2021 Q7 [q7_usaaao_2021] — Comet NEOWISE Perihelion Distance", None, "q7_usaaao_2021_sol.svg"),
    ("q9_usaaao_2021", "2021 Q9 [q9_usaaao_2021] — Open Cluster Virial Velocity", None, "q9_usaaao_2021_sol.svg"),
    ("q10_usaaao_2021", "2021 Q10 [q10_usaaao_2021] — Zero-Obliquity Solar Analemma", None, "q10_usaaao_2021_sol.svg"),
    ("q11_usaaao_2021", "2021 Q11 [q11_usaaao_2021] — Core-to-Surface Temp Ratios", None, "q11_usaaao_2021_sol.svg"),
    ("q12_usaaao_2021", "2021 Q12 [q12_usaaao_2021] — Stellar Rotation from H-α Shift", None, "q12_usaaao_2021_sol.svg"),
    ("q15_usaaao_2021", "2021 Q15 [q15_usaaao_2021] — Parabolic Interstellar Comet Speed", None, "q15_usaaao_2021_sol.svg"),
    ("q16_usaaao_2021", "2021 Q16 [q16_usaaao_2021] — Chicago LST to Civil Time", None, "q16_usaaao_2021_sol.svg"),
    ("q18_usaaao_2021", "2021 Q18 [q18_usaaao_2021] — TESS Transit Epoch & Uncertainty", None, "q18_usaaao_2021_sol.svg"),
    ("q21_usaaao_2021", "2021 Q21 [q21_usaaao_2021] — Horizontal Sundial Shadow Area", "__BUCKET_A__:assets/img/USAAAO_2021/Q21_USAAAO_2021.jpeg", "q21_usaaao_2021_sol.svg"),
    ("q22_usaaao_2021", "2021 Q22 [q22_usaaao_2021] — Eclipsed Star Flux Contribution", None, "q22_usaaao_2021_sol.svg"),
    ("q23_usaaao_2021", "2021 Q23 [q23_usaaao_2021] — Distance With Linear Extinction", None, "q23_usaaao_2021_sol.svg"),
    ("q27_usaaao_2021", "2021 Q27 [q27_usaaao_2021] — Accretion Disk Energy (Canceled)", None, "q27_usaaao_2021_sol.svg"),
    ("q30_usaaao_2021", "2021 Q30 [q30_usaaao_2021] — Space-VLBI Baseline for NGC 253", None, "q30_usaaao_2021_sol.svg"),
]

ROWS_F4B_P2 = [
    ("q4_usaaao_2022", "2022 Q4 [q4_usaaao_2022] — Terrestrial Great-Circle Geodesic", "q4_usaaao_2022_desc.svg", "q4_usaaao_2022_sol.svg"),
    ("q6_usaaao_2022", "2022 Q6 [q6_usaaao_2022] — Open Cluster Diffraction Limit", None, "q6_usaaao_2022_sol.svg"),
    ("q9_usaaao_2022", "2022 Q9 [q9_usaaao_2022] — Virial Mass of Globular Cluster", None, "q9_usaaao_2022_sol.svg"),
    ("q12_usaaao_2022", "2022 Q12 [q12_usaaao_2022] — Solar Evolution HR Track Order", None, "q12_usaaao_2022_sol.svg"),
    ("q14_usaaao_2022", "2022 Q14 [q14_usaaao_2022] — Kepler CDPP & Detectability", "__BUCKET_A__:assets/img/USAAAO_2022/Q14_USAAAO_2022.jpeg", "q14_usaaao_2022_sol.svg"),
    ("q16_usaaao_2022", "2022 Q16 [q16_usaaao_2022] — Parker Solar Probe Perihelion", None, "q16_usaaao_2022_sol.svg"),
    ("q17_18_usaaao_2022", "2022 Q17-18 [q17_18_usaaao_2022] — Eclipsing Binary Mass & Radii", "__BUCKET_A__:assets/img/USAAAO_2022/Q17_USAAAO_2022.jpeg", "q17_18_usaaao_2022_sol.svg"),
    ("q20_usaaao_2022", "2022 Q20 [q20_usaaao_2022] — Pluto Max Magnitude Variation", None, "q20_usaaao_2022_sol.svg"),
    ("q21_22_usaaao_2022", "2022 Q21-22 [q21_22_usaaao_2022] — Orbital Impulse Maneuvers", "q21_22_usaaao_2022_desc.svg", "q21_22_usaaao_2022_sol.svg"),
    ("q24_25_usaaao_2022", "2022 Q24-25 [q24_25_usaaao_2022] — Deneb-Albireo 3D & Solar HA", "q24_25_usaaao_2022_desc.svg", "q24_25_usaaao_2022_sol.svg"),
    ("q28_usaaao_2022", "2022 Q28 [q28_usaaao_2022] — Circumpolar Condition for Dubhe", None, "q28_usaaao_2022_sol.svg"),
    ("q30_usaaao_2022", "2022 Q30 [q30_usaaao_2022] — San Francisco Solstice Daylight", "q30_usaaao_2022_desc.svg", "q30_usaaao_2022_sol.svg"),
    ("q2_usaaao_2023", "2023 Q2 [q2_usaaao_2023] — Cluster Distance & Objective f", None, "q2_usaaao_2023_sol.svg"),
    ("q13_usaaao_2023", "2023 Q13 [q13_usaaao_2023] — Exoplanet Radius from Transit", None, "q13_usaaao_2023_sol.svg"),
    ("q15_usaaao_2023", "2023 Q15 [q15_usaaao_2023] — Light Sail Proper Time (α Cen)", None, "q15_usaaao_2023_sol.svg"),
    ("q17_18_usaaao_2023", "2023 Q17-18 [q17_18_usaaao_2023] — Spherical Excess & Shadow Conics", "q17_18_usaaao_2023_desc.svg", "q17_18_usaaao_2023_sol.svg"),
    ("q23_usaaao_2023", "2023 Q23 [q23_usaaao_2023] — High-Obliquity Polar Day", "q23_usaaao_2023_desc.svg", "q23_usaaao_2023_sol.svg"),
    ("q24_usaaao_2023", "2023 Q24 [q24_usaaao_2023] — Parabolic Mirror Focal Ratio", "q24_usaaao_2023_desc.svg", "q24_usaaao_2023_sol.svg"),
    ("q25_usaaao_2023", "2023 Q25 [q25_usaaao_2023] — Tropical & Frigid Zone Overlap", "q25_usaaao_2023_desc.svg", "q25_usaaao_2023_sol.svg"),
    ("q28_usaaao_2023", "2023 Q28 [q28_usaaao_2023] — Confocal Aligned Orbits", "q28_usaaao_2023_desc.svg", "q28_usaaao_2023_sol.svg"),
    ("q29_30_usaaao_2023", "2023 Q29-30 [q29_30_usaaao_2023] — Harvard Bridge Solar Azimuth", "__BUCKET_A__:assets/img/USAAAO_2023/Q29-30_USAAAO_2023.jpeg", "q29_30_usaaao_2023_sol.svg"),
]

ROWS_F4C_P1 = [
    ("q3_usaaao_2018", "2018 Q3 [q3_usaaao_2018] — Wien's Law Peak at 10,000 K", None, "q3_usaaao_2018_sol.svg"),
    ("q4_usaaao_2018", "2018 Q4 [q4_usaaao_2018] — Capella Zenith Azimuth Singularity", None, "q4_usaaao_2018_sol.svg"),
    ("q5_usaaao_2018", "2018 Q5 [q5_usaaao_2018] — Antares Never-Rising Latitude", None, "q5_usaaao_2018_sol.svg"),
    ("q6_usaaao_2018", "2018 Q6 [q6_usaaao_2018] — Summer Solstice Northern Culmination", "q6_usaaao_2018_desc.svg", "q6_usaaao_2018_sol.svg"),
    ("q7_usaaao_2018", "2018 Q7 [q7_usaaao_2018] — Pollux Upper Culmination at Greenwich", None, "q7_usaaao_2018_sol.svg"),
    ("q10_usaaao_2018", "2018 Q10 [q10_usaaao_2018] — Venus Phase at Greatest Elongation", "q10_usaaao_2018_desc.svg", "q10_usaaao_2018_sol.svg"),
    ("q14_usaaao_2018", "2018 Q14 [q14_usaaao_2018] — Stellar Interior Flip at Kraft Break", None, "q14_usaaao_2018_sol.svg"),
    ("q17_usaaao_2018", "2018 Q17 [q17_usaaao_2018] — Cool Dim Stars on the H-R Diagram", None, "q17_usaaao_2018_sol.svg"),
    ("q21_usaaao_2018", "2018 Q21 [q21_usaaao_2018] — Combined Magnitude of α Piscium", None, "q21_usaaao_2018_sol.svg"),
    ("q24_usaaao_2018", "2018 Q24 [q24_usaaao_2018] — Exoplanet Radius from 2% Transit Dip", None, "q24_usaaao_2018_sol.svg"),
    ("q28_usaaao_2018", "2018 Q28 [q28_usaaao_2018] — 20 cm Telescope Airy Resolution", None, "q28_usaaao_2018_sol.svg"),
    ("q3_4_usaaao_2019", "2019 Q3-4 [q3_4_usaaao_2019] — Quasar d_L & d_A at z = 1.5", None, "q3_4_usaaao_2019_sol.svg"),
    ("q5_usaaao_2019", "2019 Q5 [q5_usaaao_2019] — Burj Khalifa Annual Noon Shadows", "q5_usaaao_2019_desc.svg", "q5_usaaao_2019_sol.svg"),
    ("q6_usaaao_2019", "2019 Q6 [q6_usaaao_2019] — Horizon Ratio: Everest vs Olympus Mons", "q6_usaaao_2019_desc.svg", "q6_usaaao_2019_sol.svg"),
    ("q7_usaaao_2019", "2019 Q7 [q7_usaaao_2019] — Rayleigh-Jeans Power-Law Exponents", None, "q7_usaaao_2019_sol.svg"),
    ("q8_9_usaaao_2019", "2019 Q8-9 [q8_9_usaaao_2019] — Trans-Mars Injection & Mars Parallax", "q8_9_usaaao_2019_desc.svg", "q8_9_usaaao_2019_sol.svg"),
    ("q10_usaaao_2019", "2019 Q10 [q10_usaaao_2019] — Exoplanet Mass from RV Curve", None, "q10_usaaao_2019_sol.svg"),
    ("q11_usaaao_2019", "2019 Q11 [q11_usaaao_2019] — β Pictoris b Direct Imaging Aperture", None, "q11_usaaao_2019_sol.svg"),
    ("q12_usaaao_2019", "2019 Q12 [q12_usaaao_2019] — Orion Nebula Transit on Feb 1", None, "q12_usaaao_2019_sol.svg"),
    ("q13_usaaao_2019", "2019 Q13 [q13_usaaao_2019] — Reddened Yellow Hypergiant M_V", None, "q13_usaaao_2019_sol.svg"),
    ("q17_usaaao_2019", "2019 Q17 [q17_usaaao_2019] — Sunspot Differential Rotation Lap", "q17_usaaao_2019_desc.svg", "q17_usaaao_2019_sol.svg"),
    ("q18_usaaao_2019", "2019 Q18 [q18_usaaao_2019] — Eclipsing Binary Mass from P/2", None, "q18_usaaao_2019_sol.svg"),
    ("q19_usaaao_2019", "2019 Q19 [q19_usaaao_2019] — Eltanin Altitude Spherical Triangle", None, "q19_usaaao_2019_sol.svg"),
    ("q22_usaaao_2019", "2019 Q22 [q22_usaaao_2019] — Earth Phase from Mars at Quadrature", None, "q22_usaaao_2019_sol.svg"),
    ("q24_usaaao_2019", "2019 Q24 [q24_usaaao_2019] — Galapagos vs Volcán Cayambe Dip", "q24_usaaao_2019_desc.svg", "q24_usaaao_2019_sol.svg"),
    ("q26_usaaao_2019", "2019 Q26 [q26_usaaao_2019] — Mercury Aphelion/Perihelion Transit", "q26_usaaao_2019_desc.svg", "q26_usaaao_2019_sol.svg"),
    ("q28_usaaao_2019", "2019 Q28 [q28_usaaao_2019] — Arrokoth Maximum Subsolar Temp", None, "q28_usaaao_2019_sol.svg"),
    ("q29_usaaao_2019", "2019 Q29 [q29_usaaao_2019] — HD 209458b Central Pressure Profile", None, "q29_usaaao_2019_sol.svg"),
]

ROWS_F4C_P2 = [
    ("q1_usaaao_2020", "2020 Q1 [q1_usaaao_2020] — Human vs Sun Blackbody Peak", None, "q1_usaaao_2020_sol.svg"),
    ("q2_3_usaaao_2020", "2020 Q2-3 [q2_3_usaaao_2020] — Solar Reflex & H-α Doppler Shift", None, "q2_3_usaaao_2020_sol.svg"),
    ("q5_usaaao_2020", "2020 Q5 [q5_usaaao_2020] — Axial Precession Future North Star", "q5_usaaao_2020_desc.svg", "q5_usaaao_2020_sol.svg"),
    ("q6_usaaao_2020", "2020 Q6 [q6_usaaao_2020] — Force on Telescope Tripod Legs", "q6_usaaao_2020_desc.svg", "q6_usaaao_2020_sol.svg"),
    ("q7_usaaao_2020", "2020 Q7 [q7_usaaao_2020] — Capella Altitude from Boston", None, "q7_usaaao_2020_sol.svg"),
    ("q8_usaaao_2020", "2020 Q8 [q8_usaaao_2020] — Kerbyn Apparent Solar Day (ε=42°)", "q8_usaaao_2020_desc.svg", "q8_usaaao_2020_sol.svg"),
    ("q12_usaaao_2020", "2020 Q12 [q12_usaaao_2020] — Uranus Polar Day & Diurnal Curve", "q12_usaaao_2020_desc.svg", "q12_usaaao_2020_sol.svg"),
    ("q16_17_usaaao_2020", "2020 Q16-17 [q16_17_usaaao_2020] — Pulsar Roemer Delay (Voided Ref)", None, "q16_17_usaaao_2020_sol.svg"),
    ("q18_19_usaaao_2020", "2020 Q18-19 [q18_19_usaaao_2020] — Proxima Centauri b Orbit & T_eq", None, "q18_19_usaaao_2020_sol.svg"),
    ("q23_24_usaaao_2020", "2020 Q23-24 [q23_24_usaaao_2020] — BH Binary & Thin-Disk T(r)", None, "q23_24_usaaao_2020_sol.svg"),
    ("q25_usaaao_2020", "2020 Q25 [q25_usaaao_2020] — Galaxy Distance from Redshifted H-α", None, "q25_usaaao_2020_sol.svg"),
    ("q27_usaaao_2020", "2020 Q27 [q27_usaaao_2020] — EHT VLBI Baseline for M87*", None, "q27_usaaao_2020_sol.svg"),
    ("q29_usaaao_2020", "2020 Q29 [q29_usaaao_2020] — Half-Covered Objective Ray Trace", "q29_usaaao_2020_desc.svg", "q29_usaaao_2020_sol.svg"),
    ("q30_usaaao_2020", "2020 Q30 [q30_usaaao_2020] — 15×70 Binoculars Limit (Voided Ref)", None, "q30_usaaao_2020_sol.svg"),
]


ROWS_F4D_P1 = [
    ("q3_usaaao_2015_practice", "2015P Q3 [q3_usaaao_2015_practice] — Internal Structure of the Sun", None, "q3_usaaao_2015_practice_sol.svg"),
    ("q4_usaaao_2015_practice", "2015P Q4 [q4_usaaao_2015_practice] — Never-Rising Declination Limit (LA)", None, "q4_usaaao_2015_practice_sol.svg"),
    ("q8_usaaao_2015_practice", "2015P Q8 [q8_usaaao_2015_practice] — Synodic Period of Two Exoplanets", "q8_usaaao_2015_practice_desc.svg", "q8_usaaao_2015_practice_sol.svg"),
    ("q12_usaaao_2015_practice", "2015P Q12 [q12_usaaao_2015_practice] — Hellas Planitia Rayleigh Aperture", None, "q12_usaaao_2015_practice_sol.svg"),
    ("q13_usaaao_2015_practice", "2015P Q13 [q13_usaaao_2015_practice] — Lunar Phase Rising After Sunset", "q13_usaaao_2015_practice_desc.svg", "q13_usaaao_2015_practice_sol.svg"),
    ("q17_usaaao_2015_practice", "2015P Q17 [q17_usaaao_2015_practice] — Visual Binary Mass & Erratum", None, "q17_usaaao_2015_practice_sol.svg"),
    ("q18_usaaao_2015_practice", "2015P Q18 [q18_usaaao_2015_practice] — Triangulum Galaxy Culmination", None, "q18_usaaao_2015_practice_sol.svg"),
    ("q19_usaaao_2015_practice", "2015P Q19 [q19_usaaao_2015_practice] — Wien 644 nm & H–R Radius", None, "q19_usaaao_2015_practice_sol.svg"),
    ("q20_usaaao_2015_practice", "2015P Q20 [q20_usaaao_2015_practice] — Astrometric Wobble of Jupiter", None, "q20_usaaao_2015_practice_sol.svg"),
    ("q3_usaaao_2015", "2015 Q3 [q3_usaaao_2015] — Mars Zodiac Constellation After 1 Year", None, "q3_usaaao_2015_sol.svg"),
    ("q4_usaaao_2015", "2015 Q4 [q4_usaaao_2015] — Telescope FOV via Capella Star-Drift", "q4_usaaao_2015_desc.svg", "q4_usaaao_2015_sol.svg"),
    ("q5_6_usaaao_2015", "2015 Q5-6 [q5_6_usaaao_2015] — Smartphone CCD FOV & Plate Scale", "q5_6_usaaao_2015_desc.svg", "q5_6_usaaao_2015_sol.svg"),
    ("q10_usaaao_2015", "2015 Q10 [q10_usaaao_2015] — Binary Star Barycenter Ratio (5:1)", None, "q10_usaaao_2015_sol.svg"),
    ("q17_usaaao_2015", "2015 Q17 [q17_usaaao_2015] — Cosmological Vacuum Dark Energy Density", None, "q17_usaaao_2015_sol.svg"),
    ("q20_usaaao_2015", "2015 Q20 [q20_usaaao_2015] — H-Alpha Doppler Shift & Sign Note", None, "q20_usaaao_2015_sol.svg"),
    ("q22_usaaao_2015", "2015 Q22 [q22_usaaao_2015] — Exoplanet Mass from RV Amplitude", None, "q22_usaaao_2015_sol.svg"),
    ("q23_usaaao_2015", "2015 Q23 [q23_usaaao_2015] — Earth→Venus Hohmann Transfer Phase", "q23_usaaao_2015_desc.svg", "q23_usaaao_2015_sol.svg"),
    ("q24_usaaao_2015", "2015 Q24 [q24_usaaao_2015] — Blackbody Equilibrium Temp of Mars", None, "q24_usaaao_2015_sol.svg"),
    ("q25_usaaao_2015", "2015 Q25 [q25_usaaao_2015] — Earth Satellite Vis-Viva Ellipse", None, "q25_usaaao_2015_sol.svg"),
    ("q26_usaaao_2015", "2015 Q26 [q26_usaaao_2015] — Dec 23–24 Lunar Occultation of Aldebaran", None, "q26_usaaao_2015_sol.svg"),
    ("q29_usaaao_2015", "2015 Q29 [q29_usaaao_2015] — Projected Angular Diameter of Exoplanet Orbit", "q29_usaaao_2015_desc.svg", "q29_usaaao_2015_sol.svg"),
    ("q30_usaaao_2015", "2015 Q30 [q30_usaaao_2015] — Rayleigh Aperture to Resolve 0.48\" Orbit", None, "q30_usaaao_2015_sol.svg"),
]

ROWS_F4D_P2 = [
    ("q2_usaaao_2016", "2016 Q2 [q2_usaaao_2016] — Area Swept by Elliptical Orbit & Erratum", "q2_usaaao_2016_desc.svg", "q2_usaaao_2016_sol.svg"),
    ("q3_usaaao_2016", "2016 Q3 [q3_usaaao_2016] — Companion Radius from 1.8% Transit Depth", None, "q3_usaaao_2016_sol.svg"),
    ("q4_usaaao_2016", "2016 Q4 [q4_usaaao_2016] — Lunar Launch Speed into 7 R_M Ellipse", "q4_usaaao_2016_desc.svg", "q4_usaaao_2016_sol.svg"),
    ("q5_usaaao_2016", "2016 Q5 [q5_usaaao_2016] — Minimum Bound Mass of a Galaxy", None, "q5_usaaao_2016_sol.svg"),
    ("q7_usaaao_2016", "2016 Q7 [q7_usaaao_2016] — GTO Hohmann Injection Delta-V", "q7_usaaao_2016_desc.svg", "q7_usaaao_2016_sol.svg"),
    ("q8_usaaao_2016", "2016 Q8 [q8_usaaao_2016] — Hyperbolic Conic Classification at 100 AU", None, "q8_usaaao_2016_sol.svg"),
    ("q10_usaaao_2016", "2016 Q10 [q10_usaaao_2016] — Mercury Orbital Speed at 0.34 AU", None, "q10_usaaao_2016_sol.svg"),
    ("q11_usaaao_2016", "2016 Q11 [q11_usaaao_2016] — Greatest Elongation of Mercury from Venus", "q11_usaaao_2016_desc.svg", "q11_usaaao_2016_sol.svg"),
    ("q12_usaaao_2016", "2016 Q12 [q12_usaaao_2016] — Geostationary Satellite Celestial Motion", None, "q12_usaaao_2016_sol.svg"),
    ("q14_usaaao_2016", "2016 Q14 [q14_usaaao_2016] — Declination of Stars Rising Due East", None, "q14_usaaao_2016_sol.svg"),
    ("q15_usaaao_2016", "2016 Q15 [q15_usaaao_2016] — Mars Retrograde Opposition Repeat", None, "q15_usaaao_2016_sol.svg"),
    ("q17_usaaao_2016", "2016 Q17 [q17_usaaao_2016] — Relativistic Doppler Velocity (AGN Ly-α)", None, "q17_usaaao_2016_sol.svg"),
    ("q2_3_usaaao_2017", "2017 Q2-3 [q2_3_usaaao_2017] — Comet SMukherjee2017 Orbit & Return", None, "q2_3_usaaao_2017_sol.svg"),
    ("q4_usaaao_2017", "2017 Q4 [q4_usaaao_2017] — Unbound Hyperbolic Comet LQi2017", None, "q4_usaaao_2017_sol.svg"),
    ("q5_usaaao_2017", "2017 Q5 [q5_usaaao_2017] — Geometric Distance to the Horizon", None, "q5_usaaao_2017_sol.svg"),
    ("q6_usaaao_2017", "2017 Q6 [q6_usaaao_2017] — Combined Magnitude of N Split Stars", None, "q6_usaaao_2017_sol.svg"),
    ("q7_8_usaaao_2017", "2017 Q7-8 [q7_8_usaaao_2017] — BH Area & Split Hawking Luminosity", None, "q7_8_usaaao_2017_sol.svg"),
    ("q9_usaaao_2017", "2017 Q9 [q9_usaaao_2017] — Quasar Causality Size Upper Bound", None, "q9_usaaao_2017_sol.svg"),
    ("q10_usaaao_2017", "2017 Q10 [q10_usaaao_2017] — Great-Circle Distance Caltech to MIT", "q10_usaaao_2017_desc.svg", "q10_usaaao_2017_sol.svg"),
    ("q11_usaaao_2017", "2017 Q11 [q11_usaaao_2017] — Minimum Energy to Deflect Rocket to Escape", "q11_usaaao_2017_desc.svg", "q11_usaaao_2017_sol.svg"),
    ("q13_usaaao_2017", "2017 Q13 [q13_usaaao_2017] — South Pole Dec 21 Diurnal Shadow", "q13_usaaao_2017_desc.svg", "q13_usaaao_2017_sol.svg"),
    ("q14_usaaao_2017", "2017 Q14 [q14_usaaao_2017] — Satellite-to-Moon Distance (Bucket A + Sol)", "__BUCKET_A__:assets/img/USAAAO_2017/Q14_USAAAO_2017.jpeg", "q14_usaaao_2017_sol.svg"),
    ("q15_usaaao_2017", "2017 Q15 [q15_usaaao_2017] — Spring vs. Neap Quadrupole Tidal Bulge", None, "q15_usaaao_2017_sol.svg"),
    ("q19_22_usaaao_2017", "2017 Q19-22 [q19_22_usaaao_2017] — Binary Blackbody Spectra (Bucket A + Sol)", "__BUCKET_A__:assets/img/USAAAO_2017/Q19-22_USAAAO_2017.jpeg", "q19_22_usaaao_2017_sol.svg"),
    ("q28_usaaao_2017", "2017 Q28 [q28_usaaao_2017] — Civil, Nautical & Astronomical Twilight", None, "q28_usaaao_2017_sol.svg"),
]

ROWS_F4D_POTD = [
    ("potd_2027_01_04", "Day 78 [potd_2027_01_04] — Eccentric Exoplanet Transits (Matei, T9)", "potd_2027_01_04_desc.svg", "potd_2027_01_04_sol.svg"),
    ("potd_2027_01_05", "Day 79 [potd_2027_01_05] — Type Ia Ni-56/Co-56 Light Curve (Matei, T7)", "potd_2027_01_05_desc.svg", "potd_2027_01_05_sol.svg"),
    ("potd_2027_01_06", "Day 80 [potd_2027_01_06] — Epicycles & Lindblad Resonances (Matei, T10)", "potd_2027_01_06_desc.svg", "potd_2027_01_06_sol.svg"),
    ("potd_2027_01_07", "Day 81 [potd_2027_01_07] — Lost Beneath the Stars (Albert, T1)", "potd_2027_01_07_desc.svg", "potd_2027_01_07_sol.svg"),
    ("potd_2027_01_08", "Day 82 [potd_2027_01_08] — Project JANUS (Albert, T4)", "potd_2027_01_08_desc.svg", "potd_2027_01_08_sol.svg"),
    ("potd_2027_01_09", "Day 83 [potd_2027_01_09] — The Last Chirp (Albert, T8 & T12)", "potd_2027_01_09_desc.svg", "potd_2027_01_09_sol.svg"),
    ("potd_2027_01_10", "Day 84 [potd_2027_01_10] — Beyond the Cosmic Horizon (Albert, T12)", "potd_2027_01_10_desc.svg", "potd_2027_01_10_sol.svg"),
    ("potd_2027_01_11", "Day 85 [potd_2027_01_11] — ALMA Interferometry of Betelgeuse (Matei, T3)", "potd_2027_01_11_desc.svg", "potd_2027_01_11_sol.svg"),
    ("potd_2027_01_12", "Day 86 [potd_2027_01_12] — Bonnor–Ebert & Flux-Freezing (Matei, T6)", "potd_2027_01_12_desc.svg", "potd_2027_01_12_sol.svg"),
    ("potd_2027_01_13", "Day 87 [potd_2027_01_13] — Blazar Synchrotron & SSC (Matei, T2)", "potd_2027_01_13_desc.svg", "potd_2027_01_13_sol.svg"),
    ("potd_2027_01_14", "Day 88 [potd_2027_01_14] — Eddington–Barbier Limb Darkening (Matei, T5)", "potd_2027_01_14_desc.svg", "potd_2027_01_14_sol.svg"),
]


def load_fonts():
    try:
        return (
            ImageFont.truetype("/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf", 24),
            ImageFont.truetype("/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf", 14),
            ImageFont.truetype("/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf", 13),
        )
    except OSError:
        d = ImageFont.load_default()
        return d, d, d


def rasterize_all_svgs(svg_paths: list[Path], out_dir: Path, scale: float = 2.0) -> dict[Path, Path]:
    mapping: dict[Path, Path] = {}
    with sync_playwright() as pw:
        browser = pw.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox"])
        page = browser.new_page(viewport={"width": 1600, "height": 1200}, device_scale_factor=scale)
        for sp in svg_paths:
            svg_txt = sp.read_text(encoding="utf-8")
            page.set_content(f"<!doctype html><html><body style='margin:0;padding:0;background:#fff'>{svg_txt}</body></html>")
            out_png = out_dir / f"{sp.stem}.png"
            page.locator("svg").first.screenshot(path=str(out_png))
            mapping[sp] = out_png
        browser.close()
    return mapping


def fit_tile(img: Image.Image, target_w: int, target_h: int) -> Image.Image:
    canvas = Image.new("RGB", (target_w, target_h), (255, 255, 255))
    im = img.convert("RGB")
    scale = min((target_w - 14) / im.width, (target_h - 14) / im.height)
    nw, nh = max(1, int(im.width * scale)), max(1, int(im.height * scale))
    resized = im.resize((nw, nh), Image.Resampling.LANCZOS)
    canvas.paste(resized, ((target_w - nw) // 2, (target_h - nh) // 2))
    return canvas


def build_sheet(
    rows_subset,
    svg_dir: Path,
    png_map: dict[Path, Path],
    title_text: str,
    tile_w: int = 780,
    tile_h: int = 440,
) -> Image.Image:
    font_title, font_sub, font_meta = load_fonts()
    hdr_h = 64
    sub_h = 32
    pad = 20
    total_w = pad * 3 + tile_w * 2
    total_h = hdr_h + len(rows_subset) * (sub_h + tile_h + pad) + pad

    sheet = Image.new("RGB", (total_w, total_h), (244, 246, 250))
    draw = ImageDraw.Draw(sheet)
    draw.text((pad, 18), title_text, fill=(20, 24, 34), font=font_title)

    y = hdr_h
    for uid, label, left_spec, right_spec in rows_subset:
        # Left header
        if left_spec == "__BUCKET_D__":
            left_hdr = f"{label}  |  Bucket D (Pure Algebraic Ratio — Skipped)"
            left_color = (128, 134, 148)
        elif left_spec is None:
            left_hdr = f"{label}  |  Statement (Text-Only)"
            left_color = (110, 118, 132)
        elif left_spec.startswith("__BUCKET_A__:"):
            rel = left_spec.split(":", 1)[1]
            left_hdr = f"{label}  |  Bucket A ({Path(rel).name.split("_USAAAO")[0]})"
            left_color = (30, 122, 70)
        else:
            sp = svg_dir / left_spec
            kb = sp.stat().st_size / 1024.0
            left_hdr = f"{label}  |  desc ({kb:.1f} KB)"
            left_color = (35, 42, 56)

        # Right header
        if right_spec == "__BUCKET_D__":
            right_hdr = f"{uid}  |  Skipped (Bucket D)"
            right_color = (128, 134, 148)
        else:
            sp_r = svg_dir / right_spec
            kb_r = sp_r.stat().st_size / 1024.0
            right_hdr = f"Solution  |  {right_spec} ({kb_r:.1f} KB)"
            right_color = (25, 92, 168)

        draw.text((pad, y + 7), left_hdr, fill=left_color, font=font_sub)
        draw.text((pad * 2 + tile_w, y + 7), right_hdr, fill=right_color, font=font_sub)
        y += sub_h

        # Left tile
        if left_spec == "__BUCKET_D__":
            left_tile = Image.new("RGB", (tile_w, tile_h), (249, 250, 252))
            td = ImageDraw.Draw(left_tile)
            td.text((tile_w // 2 - 140, tile_h // 2 - 16), "Bucket D — Intentionally Skipped", fill=(110, 118, 132), font=font_sub)
            td.text((tile_w // 2 - 205, tile_h // 2 + 12), "Pure Wien / Stefan-Boltzmann ratio problem; diagram adds zero value.", fill=(138, 144, 158), font=font_meta)
            border_l = (205, 212, 222)
        elif left_spec is None:
            left_tile = Image.new("RGB", (tile_w, tile_h), (250, 251, 253))
            td = ImageDraw.Draw(left_tile)
            td.text((tile_w // 2 - 150, tile_h // 2 - 16), "Intentional Text-Only Statement", fill=(100, 108, 122), font=font_sub)
            td.text((tile_w // 2 - 195, tile_h // 2 + 12), "Setup is self-contained prose; diagram placed in Solution only.", fill=(130, 138, 150), font=font_meta)
            border_l = (205, 212, 222)
        elif left_spec.startswith("__BUCKET_A__:"):
            orig_p = REPO_ROOT / left_spec.split(":", 1)[1]
            left_tile = fit_tile(Image.open(orig_p), tile_w, tile_h)
            border_l = (30, 135, 75)
        else:
            left_tile = fit_tile(Image.open(png_map[svg_dir / left_spec]), tile_w, tile_h)
            border_l = (190, 198, 210)

        # Right tile
        if right_spec == "__BUCKET_D__":
            right_tile = Image.new("RGB", (tile_w, tile_h), (249, 250, 252))
            td = ImageDraw.Draw(right_tile)
            td.text((tile_w // 2 - 115, tile_h // 2 - 8), "No Solution Figure (Bucket D)", fill=(118, 126, 140), font=font_sub)
            border_r = (205, 212, 222)
        else:
            right_tile = fit_tile(Image.open(png_map[svg_dir / right_spec]), tile_w, tile_h)
            border_r = (29, 99, 184)

        sheet.paste(left_tile, (pad, y))
        sheet.paste(right_tile, (pad * 2 + tile_w, y))
        draw.rectangle([pad, y, pad + tile_w, y + tile_h], outline=border_l, width=2)
        draw.rectangle([pad * 2 + tile_w, y, pad * 2 + tile_w * 2, y + tile_h], outline=border_r, width=2)
        y += tile_h + pad

    return sheet


def render_wave_job(
    wave_key: str,
    rows,
    svg_dir: Path,
    out_path: Path,
    title: str,
    full_tile: tuple[int, int],
    slice_rows: int,
    slices_dir: Path | None,
) -> None:
    svg_paths: list[Path] = []
    for _uid, _label, left_spec, right_spec in rows:
        if left_spec and not left_spec.startswith("__BUCKET_"):
            svg_paths.append(svg_dir / left_spec)
        if right_spec and not right_spec.startswith("__BUCKET_"):
            svg_paths.append(svg_dir / right_spec)

    with tempfile.TemporaryDirectory() as tmp:
        png_map = rasterize_all_svgs(svg_paths, Path(tmp), scale=2.0)

        full_sheet = build_sheet(rows, svg_dir, png_map, title, tile_w=full_tile[0], tile_h=full_tile[1])
        out_path.parent.mkdir(parents=True, exist_ok=True)
        full_sheet.save(out_path, format="PNG", optimize=True)
        print(f"Saved contact sheet -> {out_path} ({full_sheet.width}x{full_sheet.height}, {out_path.stat().st_size / 1024:.0f} KB)")

        if slices_dir is not None:
            slices_dir.mkdir(parents=True, exist_ok=True)
            total_slices = (len(rows) + slice_rows - 1) // slice_rows
            for idx in range(0, len(rows), slice_rows):
                chunk = rows[idx : idx + slice_rows]
                s_num = idx // slice_rows + 1
                sl = build_sheet(
                    chunk, svg_dir, png_map,
                    f"Wave {wave_key.upper()} QA Slice {s_num}/{total_slices} (Rows {idx + 1}-{idx + len(chunk)})",
                    tile_w=780, tile_h=410,
                )
                sp_out = slices_dir / f"wave_{wave_key}_slice_{s_num}.png"
                sl.save(sp_out, format="PNG", optimize=True)
                print(f"Saved QA slice -> {sp_out} ({sl.width}x{sl.height})")


def main() -> int:
    parser = argparse.ArgumentParser(description="Build Wave F1–F4C visual contact sheet PNG(s).")
    parser.add_argument(
        "--wave",
        choices=["f1", "f2a", "f2b", "f2c", "f3a", "f3a_p1", "f3a_p2", "f3b", "f3b_p1", "f3b_p2", "f3b_p3", "f4a", "f4a_p1", "f4a_p2", "f4b", "f4b_p1", "f4b_p2", "f4c", "f4c_p1", "f4c_p2", "f4d", "f4d_p1", "f4d_p2", "f4d_potd"],
        default="f1",
    )
    parser.add_argument("--out", type=Path, default=None)
    parser.add_argument("--slices-dir", type=Path, default=None, help="Optional dir for zoomed high-res QA slices.")
    args = parser.parse_args()

    if args.wave == "f1":
        render_wave_job("f1", ROWS_F1, ROT_DIR, args.out or DEFAULT_OUT_F1,
                        "Wave F1 Contact Sheet — Flagship POTM (2) & POTW (10) Vector Figures (22 SVGs + 1 Bucket A Preserved)",
                        (780, 440), 4, args.slices_dir)
    elif args.wave == "f2a":
        render_wave_job("f2a", ROWS_F2A, POTD_DIR, args.out or DEFAULT_OUT_F2A,
                        "Wave F2A Contact Sheet — POTD Days 1–35 Vector Figures (52 SVGs + 1 Bucket A Preserved, Day 10 Bucket D Skipped)",
                        (640, 330), 5, args.slices_dir)
    elif args.wave == "f2b":
        render_wave_job("f2b", ROWS_F2B, POTD_DIR, args.out or DEFAULT_OUT_F2B,
                        "Wave F2B Contact Sheet — POTD Days 36–77 Vector Figures (60 SVGs: 18 Statement + 42 Solution)",
                        (640, 330), 5, args.slices_dir)
    elif args.wave == "f2c":
        render_wave_job("f2c", ROWS_F2C, FIGURES_DIR, args.out or DEFAULT_OUT_F2C,
                        "Wave F2C Contact Sheet — New POTDs (Days 78–80) & POTWs (Weeks 11–12) Vector Figures (10 SVGs)",
                        (780, 440), 5, args.slices_dir)
    elif args.wave == "f3a_p1":
        render_wave_job("f3a_p1", ROWS_F3A_P1, NAO_DIR, args.out or DEFAULT_OUT_F3A_P1,
                        "Wave F3A Contact Sheet (Part 1/2) — USAAAO NAO 2020–2022 (38 SVGs: 9 Statement + 29 Solution; 4 Bucket A Preserved)",
                        (660, 340), 5, args.slices_dir)
    elif args.wave == "f3a_p2":
        render_wave_job("f3a_p2", ROWS_F3A_P2, NAO_DIR, args.out or DEFAULT_OUT_F3A_P2,
                        "Wave F3A Contact Sheet (Part 2/2) — USAAAO NAO / NAC 2023–2026 (29 SVGs: 7 Statement + 22 Solution; 6 Bucket A Preserved)",
                        (660, 340), 5, args.slices_dir)
    elif args.wave == "f3a":
        render_wave_job("f3a_p1", ROWS_F3A_P1, NAO_DIR, DEFAULT_OUT_F3A_P1,
                        "Wave F3A Contact Sheet (Part 1/2) — USAAAO NAO 2020–2022 (38 SVGs: 9 Statement + 29 Solution; 4 Bucket A Preserved)",
                        (660, 340), 5, args.slices_dir)
        render_wave_job("f3a_p2", ROWS_F3A_P2, NAO_DIR, DEFAULT_OUT_F3A_P2,
                        "Wave F3A Contact Sheet (Part 2/2) — USAAAO NAO / NAC 2023–2026 (29 SVGs: 7 Statement + 22 Solution; 6 Bucket A Preserved)",
                        (660, 340), 5, args.slices_dir)
    elif args.wave == "f3b_p1":
        render_wave_job("f3b_p1", ROWS_F3B_P1, NAO_DIR, args.out or DEFAULT_OUT_F3B_P1,
                        "Wave F3B Contact Sheet (Part 1/3) — USAAAO NAO 2014–2015 (33 SVGs: 6 Statement + 27 Solution; 1 Bucket A Preserved; 6 Bucket D Skipped)",
                        (660, 340), 5, args.slices_dir)
    elif args.wave == "f3b_p2":
        render_wave_job("f3b_p2", ROWS_F3B_P2, NAO_DIR, args.out or DEFAULT_OUT_F3B_P2,
                        "Wave F3B Contact Sheet (Part 2/3) — USAAAO NAO 2016–2017 (28 SVGs: 6 Statement + 22 Solution; 2 Bucket A + 2017 P9 Preserved)",
                        (660, 340), 5, args.slices_dir)
    elif args.wave == "f3b_p3":
        render_wave_job("f3b_p3", ROWS_F3B_P3, NAO_DIR, args.out or DEFAULT_OUT_F3B_P3,
                        "Wave F3B Contact Sheet (Part 3/3) — USAAAO NAO 2018–2019 (30 SVGs: 5 Statement + 25 Solution; 5 Bucket A Preserved)",
                        (660, 340), 5, args.slices_dir)
    elif args.wave == "f3b":
        render_wave_job("f3b_p1", ROWS_F3B_P1, NAO_DIR, DEFAULT_OUT_F3B_P1,
                        "Wave F3B Contact Sheet (Part 1/3) — USAAAO NAO 2014–2015 (33 SVGs: 6 Statement + 27 Solution; 1 Bucket A Preserved; 6 Bucket D Skipped)",
                        (660, 340), 5, args.slices_dir)
        render_wave_job("f3b_p2", ROWS_F3B_P2, NAO_DIR, DEFAULT_OUT_F3B_P2,
                        "Wave F3B Contact Sheet (Part 2/3) — USAAAO NAO 2016–2017 (28 SVGs: 6 Statement + 22 Solution; 2 Bucket A + 2017 P9 Preserved)",
                        (660, 340), 5, args.slices_dir)
        render_wave_job("f3b_p3", ROWS_F3B_P3, NAO_DIR, DEFAULT_OUT_F3B_P3,
                        "Wave F3B Contact Sheet (Part 3/3) — USAAAO NAO 2018–2019 (30 SVGs: 5 Statement + 25 Solution; 5 Bucket A Preserved)",
                        (660, 340), 5, args.slices_dir)
    elif args.wave == "f4a_p1":
        render_wave_job("f4a_p1", ROWS_F4A_P1, FR_DIR, args.out or DEFAULT_OUT_F4A_P1,
                        "Wave F4A Contact Sheet (Part 1/2) — USAAAO First Round 2024 (21 SVGs: 6 Statement + 15 Solution; 1 Bucket A Ref + 7 Bucket D Skipped)",
                        (660, 340), 5, args.slices_dir)
    elif args.wave == "f4a_p2":
        render_wave_job("f4a_p2", ROWS_F4A_P2, FR_DIR, args.out or DEFAULT_OUT_F4A_P2,
                        "Wave F4A Contact Sheet (Part 2/2) — USAAAO First Round 2025–2026 (29 SVGs: 6 Statement + 23 Solution; 3 Bucket A Refs + 14 Bucket D Skipped)",
                        (660, 340), 5, args.slices_dir)
    elif args.wave == "f4a":
        render_wave_job("f4a_p1", ROWS_F4A_P1, FR_DIR, DEFAULT_OUT_F4A_P1,
                        "Wave F4A Contact Sheet (Part 1/2) — USAAAO First Round 2024 (21 SVGs: 6 Statement + 15 Solution; 1 Bucket A Ref + 7 Bucket D Skipped)",
                        (660, 340), 5, args.slices_dir)
        render_wave_job("f4a_p2", ROWS_F4A_P2, FR_DIR, DEFAULT_OUT_F4A_P2,
                        "Wave F4A Contact Sheet (Part 2/2) — USAAAO First Round 2025–2026 (29 SVGs: 6 Statement + 23 Solution; 3 Bucket A Refs + 14 Bucket D Skipped)",
                        (660, 340), 5, args.slices_dir)
    elif args.wave == "f4b_p1":
        render_wave_job("f4b_p1", ROWS_F4B_P1, FR_DIR, args.out or DEFAULT_OUT_F4B_P1,
                        "Wave F4B Contact Sheet (Part 1/2) — USAAAO First Round 2021 (14 SVGs: 0 Statement + 14 Solution; 1 Bucket A Ref + 15 Bucket D Skipped)",
                        (660, 340), 5, args.slices_dir)
    elif args.wave == "f4b_p2":
        render_wave_job("f4b_p2", ROWS_F4B_P2, FR_DIR, args.out or DEFAULT_OUT_F4B_P2,
                        "Wave F4B Contact Sheet (Part 2/2) — USAAAO First Round 2022–2023 (30 SVGs: 9 Statement + 21 Solution; 3 Bucket A Refs + 18 Bucket D Skipped)",
                        (660, 340), 5, args.slices_dir)
    elif args.wave == "f4b":
        render_wave_job("f4b_p1", ROWS_F4B_P1, FR_DIR, DEFAULT_OUT_F4B_P1,
                        "Wave F4B Contact Sheet (Part 1/2) — USAAAO First Round 2021 (14 SVGs: 0 Statement + 14 Solution; 1 Bucket A Ref + 15 Bucket D Skipped)",
                        (660, 340), 5, args.slices_dir)
        render_wave_job("f4b_p2", ROWS_F4B_P2, FR_DIR, DEFAULT_OUT_F4B_P2,
                        "Wave F4B Contact Sheet (Part 2/2) — USAAAO First Round 2022–2023 (30 SVGs: 9 Statement + 21 Solution; 3 Bucket A Refs + 18 Bucket D Skipped)",
                        (660, 340), 5, args.slices_dir)
    elif args.wave == "f4c_p1":
        render_wave_job("f4c_p1", ROWS_F4C_P1, FR_DIR, args.out or DEFAULT_OUT_F4C_P1,
                        "Wave F4C Contact Sheet (Part 1/2) — USAAAO First Round 2018–2019 (36 SVGs: 8 Statement + 28 Solution; 1 Bucket A Untouched + 29 Bucket D Skipped)",
                        (640, 330), 6, args.slices_dir)
    elif args.wave == "f4c_p2":
        render_wave_job("f4c_p2", ROWS_F4C_P2, FR_DIR, args.out or DEFAULT_OUT_F4C_P2,
                        "Wave F4C Contact Sheet (Part 2/2) — USAAAO First Round 2020 (19 SVGs: 5 Statement + 14 Solution; 12 Bucket D Skipped)",
                        (660, 340), 5, args.slices_dir)
    elif args.wave == "f4c":
        render_wave_job("f4c_p1", ROWS_F4C_P1, FR_DIR, DEFAULT_OUT_F4C_P1,
                        "Wave F4C Contact Sheet (Part 1/2) — USAAAO First Round 2018–2019 (36 SVGs: 8 Statement + 28 Solution; 1 Bucket A Untouched + 29 Bucket D Skipped)",
                        (640, 330), 6, args.slices_dir)
        render_wave_job("f4c_p2", ROWS_F4C_P2, FR_DIR, DEFAULT_OUT_F4C_P2,
                        "Wave F4C Contact Sheet (Part 2/2) — USAAAO First Round 2020 (19 SVGs: 5 Statement + 14 Solution; 12 Bucket D Skipped)",
                        (660, 340), 5, args.slices_dir)
    elif args.wave == "f4d_p1":
        render_wave_job("f4d_p1", ROWS_F4D_P1, FR_DIR, args.out or DEFAULT_OUT_F4D_P1,
                        "Wave F4D Contact Sheet (Part 1/2) — USAAAO 2015 Practice & 2015 First Round (28 SVGs: 6 Statement + 22 Solution; 1 Bucket A Untouched + 26 Bucket D Skipped)",
                        (640, 330), 6, args.slices_dir)
    elif args.wave == "f4d_p2":
        render_wave_job("f4d_p2", ROWS_F4D_P2, FR_DIR, args.out or DEFAULT_OUT_F4D_P2,
                        "Wave F4D Contact Sheet (Part 2/2) — USAAAO 2016 & 2017 First Round (32 SVGs: 7 Statement + 25 Solution; 6 Bucket A Preserved + 30 Bucket D Skipped)",
                        (640, 330), 6, args.slices_dir)
    elif args.wave == "f4d_potd":
        render_wave_job("f4d_potd", ROWS_F4D_POTD, POTD_DIR, args.out or DEFAULT_OUT_F4D_POTD,
                        "POTD Extension Contact Sheet — Days 78–88 (04.01.2027 – 14.01.2027): 7 Matei + 4 Albert (22 SVGs)",
                        (700, 380), 4, args.slices_dir)
    else:
        render_wave_job("f4d_p1", ROWS_F4D_P1, FR_DIR, DEFAULT_OUT_F4D_P1,
                        "Wave F4D Contact Sheet (Part 1/2) — USAAAO 2015 Practice & 2015 First Round (28 SVGs: 6 Statement + 22 Solution; 1 Bucket A Untouched + 26 Bucket D Skipped)",
                        (640, 330), 6, args.slices_dir)
        render_wave_job("f4d_p2", ROWS_F4D_P2, FR_DIR, DEFAULT_OUT_F4D_P2,
                        "Wave F4D Contact Sheet (Part 2/2) — USAAAO 2016 & 2017 First Round (32 SVGs: 7 Statement + 25 Solution; 6 Bucket A Preserved + 30 Bucket D Skipped)",
                        (640, 330), 6, args.slices_dir)

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
