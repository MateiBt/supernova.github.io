# Supernova Problem Archive Integrity Audit Report (Wave F0)

> Generated deterministically by `python3 scripts/audit_archive.py --write-report docs/archive_audit_report.md`.

## 1. Archive Totals & Overview

| Collection | Entries | Notes |
|---|---:|---|
| **USAAAO Practice Round (2015)** | 20 | `js/data/usaaao_2015_practice.js` (Q1–Q20) |
| **USAAAO First Round (2015–2026)** | 340 | 12 papers covering 365 individual MCQs (some combined multi-part entries) |
| **USAAAO NAO / Second Round (2014–2026)** | 145 | 13 papers (`usaaao_nao_2014.js` – `usaaao_nao_2026.js`, incl. 2025 & 2026 NAC) |
| **POTD (Daily Rotations)** | 88 | `js/data/rotations_data.js` |
| **POTW (Weekly Flagship)** | 12 | `js/data/rotations_data.js` (Weeks 1–12) |
| **POTM (Monthly Flagship)** | 2 | `js/data/rotations_data.js` (Months 1–2) |
| **Grand Total** | **607** | **100% registered in `js/auth.js` `difficultyMap` (647 total entries incl. legacy aliases)** |

### Per-Module Curriculum Breakdown (`T1–T12`, `D1–D2`, `O1–O2`)

| Module | Curriculum Topic | USAAAO | Rotations (primary) | Total |
|---|---|---:|---:|---:|
| `T1` | Positional & Celestial Mechanics | 163 | 17 | **180** |
| `T2` | Radiation Physics & Relativity | 30 | 10 | **40** |
| `T3` | Astronomical Instrumentation | 31 | 7 | **38** |
| `T4` | Stellar Parameters & Spectra | 43 | 8 | **51** |
| `T5` | Stellar Structure & Atmospheres | 26 | 7 | **33** |
| `T6` | Interstellar Medium & Star Formation | 8 | 8 | **16** |
| `T7` | Stellar Evolution | 25 | 4 | **29** |
| `T8` | Stellar Remnants & GR | 20 | 10 | **30** |
| `T9` | Planetary Systems & Exoplanets | 59 | 6 | **65** |
| `T10` | Galactic Structure | 22 | 5 | **27** |
| `T11` | Galactic Evolution & AGN | 4 | 5 | **9** |
| `T12` | Cosmology & Universe Structure | 37 | 6 | **43** |
| `D1` | Data Analysis: Methods & Plotting | 1 | 3 | **4** |
| `D2` | Data Analysis: Full Data Sets | 1 | 2 | **3** |
| `O1` | Observational: Blind Map Practice | 31 | 2 | **33** |
| `O2` | Observational: Telescope Practice | 4 | 2 | **6** |

## 2. Year-by-Year Completeness & Missing-Exam Check

| Round | Year | Data Entries | Question Numbers Covered | Range | Audit Status |
|---|---:|---:|---:|---|---|
| Practice Round | 2015 | 20 | 20 | 1–20 | Complete |
| First Round | 2015 | 29 | 30 | 1–30 | Combined entries (29 entries covering 30 questions) |
| First Round | 2016 | 33 | 34 | 1–34 | Combined entries (33 entries covering 34 questions) |
| First Round | 2017 | 26 | 31 | 1–31 | Combined entries (26 entries covering 31 questions) |
| First Round | 2018 | 30 | 30 | 1–30 | Complete |
| First Round | 2019 | 28 | 30 | 1–30 | Combined entries (28 entries covering 30 questions) |
| First Round | 2020 | 26 | 30 | 1–30 | Combined entries (26 entries covering 30 questions) |
| First Round | 2021 | 30 | 30 | 1–30 | Complete |
| First Round | 2022 | 27 | 30 | 1–30 | Combined entries (27 entries covering 30 questions) |
| First Round | 2023 | 28 | 30 | 1–30 | Combined entries (28 entries covering 30 questions) |
| First Round | 2024 | 27 | 30 | 1–30 | Combined entries (27 entries covering 30 questions) |
| First Round | 2025 | 26 | 30 | 1–30 | Combined entries (26 entries covering 30 questions) |
| First Round | 2026 | 30 | 30 | 1–30 | Complete |
| NAO / Second Round | 2014 | 19 | 19 | 1–19 | Complete |
| NAO / Second Round | 2015 | 14 | 14 | 1–14 | Complete |
| NAO / Second Round | 2016 | 14 | 14 | 1–14 | Complete |
| NAO / Second Round | 2017 | 9 | 9 | 1–9 | Complete |
| NAO / Second Round | 2018 | 14 | 14 | 1–14 | Complete |
| NAO / Second Round | 2019 | 11 | 11 | 1–11 | Complete |
| NAO / Second Round | 2020 | 12 | 12 | 1–12 | Complete |
| NAO / Second Round | 2021 | 10 | 10 | 1–10 | Complete |
| NAO / Second Round | 2022 | 9 | 9 | 1–9 | Complete |
| NAO / Second Round | 2023 | 9 | 9 | 1–9 | Complete |
| NAO / Second Round | 2024 | 8 | 8 | 1–8 | Complete |
| NAO / Second Round | 2025 | 7 | 7 | 1–7 | Complete |
| NAO / Second Round | 2026 | 9 | 9 | 1–9 | Complete |

### Explicit Verification of High-Priority Exams

- **2025 NAC (NAO / Second Round)** — **`INCLUDED`**: 7 problems (P1–P7, 180 pts) in js/data/usaaao_nao_2025.js
- **2026 NAC (NAO / Second Round)** — **`INCLUDED`**: 9 problems (P1–P9, 300 pts) in js/data/usaaao_nao_2026.js
- **2026 Third Exam (Theory / Practical)** — **`MISSING`**: No 2026 Third Exam (Theory or Practical) JS data module or PDF extraction exists in js/data/ yet.

> **Note on First Round entry counts `< 30`:** Every First Round paper from 2015–2026 covers **100% of official question numbers** (`1–30`, plus `1–34` in 2016 and `1–31` in 2017) with **zero gaps**. Years with `26–29` JS entries group linked stem-and-subquestion MCQs (e.g., `Q14–16`, `Q17–18`, `Q29–30`) into single cards while retaining all individual answers.

## 3. Deep Syntax, LaTeX, Asset & Physics-Integrity Audit

### Automated Validator Matrix (Current State)

| Check | Findings | Status |
|---|---:|---|
| `duplicate_unique_ids` | 0 | PASS |
| `difficulty_map_duplicate_keys` | 0 | PASS |
| `difficulty_map_missing` | 0 | PASS |
| `difficulty_map_mismatch` | 0 | PASS |
| `difficulty_map_invalid_value` | 0 | PASS |
| `invalid_module` | 0 | PASS |
| `math_delimiters` | 0 | PASS |
| `bm_commands` | 0 | PASS |
| `runtime_control_chars` | 0 | PASS |
| `raw_single_backslashes` | 0 | PASS |
| `empty_or_placeholder_solutions` | 0 | PASS |
| `broken_images` | 0 | PASS |
| `mcq_answer_mismatch` | 0 | PASS |
| `orphan_or_missing_index_files` | 0 | PASS |

### Confirmed Bugs Caught & Fixed in This PR

1. **HTML-unsafe `<x` inside MathJax (`js/data/usaaao_nao_2014.js`, `p19_usaaao_nao_2014`):** `M(<x)` appeared twice inside `solutionHtml` (`\(M(<x) = ...\)` and display `$$...M(<x)...$$`), which the browser HTML5 parser interprets as an unclosed `<x)` tag before MathJax executes. **Fixed:** Escaped to `M(\lt x)`.
2. **Broken image asset (`js/data/rotations_data.js`, `potw_2026_w4` — *Saturn's Hexagon*):** Referenced `assets/img/potw/saturn_hexagon_jet_profile.png`, which did not exist on disk or in git history. **Fixed (Wave F1):** Replaced with an exact quantitative vector SVG (`assets/img/figures/rotations/potw_2026_w4_desc.svg`) reproducing the Sánchez-Lavega et al. (2014) north polar jet velocity profile matching the problem parameters (`U_max = 120 m/s` at `75.7°`, parabolic half-width `3.45°`).
3. **Stray raw Markdown in HTML (`js/data/rotations_data.js`, `potw_2026_w4`):** `*(Accepting \(m \in [5.5, 6.5]\) ...).*` rendered literal asterisks in HTML. **Fixed:** Converted to `<em>...</em>`.
4. **Numerical root error in POTM 1 Part A2(b) (`js/data/rotations_data.js`, `potm_2026_m1`):** Cubic `0.45(1+\epsilon)^3 - (3.4\epsilon - 0.15)(1 + \epsilon + \epsilon^2/3) = 0` was printed as `0.2339 (0.23388)` (residual `+0.0375`, `\alpha_{\mathrm{mech}} = 0.5800 \ne 0.6000`). **Fixed:** Exact unique positive root `0.2465 (0.24646)` verified via `scipy.optimize.brentq`.
5. **4th-sig-fig arithmetic slip in POTM 1 Part C2(b) & C3(b) (`js/data/rotations_data.js`, `potm_2026_m1`):** For `\Lambda_{\mathrm{ov}}^* = 3.83187406` and `z_2^* = 0.95796851`, `z_3^* = \Lambda_{\mathrm{ov}}^* z_2^*(1 - z_2^*) = 0.15428980` (`0.15429`), not `0.15445` (which gives `g(z_3^*) = 0.50042 \ne 0.50000`). **Fixed:** Updated `z_3^*` and verification vector `V` to `0.15429`.
6. **Determinant sign typo in POTW 1 Part II.2 (`js/data/rotations_data.js`, `potw_2026_w1`):** Right-handed ecliptic unit-vector determinant `det(u_A, u_B, u_D) = +2.43 \times 10^{-4}` (printed as `-2.4 \times 10^{-4}`). **Fixed:** Updated sign to `+2.4 \times 10^{-4}`.
7. **10× decimal-point slip & plot alignment in POTW 5 Part 3b–3d (`js/data/rotations_data.js`, `potw_2026_w5`):** `|da/dt|_{1\text{ km}}` was printed as `2.33 \times 10^{-7}\text{ m/s}` instead of `2.33 \times 10^{-6}\text{ m/s}` (`K` off by 10×), and the V-shape vertex/slope (`2.42 au`, `1.25 km^-1 au^-1`) did not match the attached Eulalia plot `yarkovsky_v_shape_family.png` (`a_c \approx 2.37\text{ au}`, `m \approx 2.45\text{ km}^{-1}\text{ au}^{-1}`). **Fixed:** Aligned 3b–3d with the plot and corrected `|da/dt|_{1\text{ km}} = 2.28 \times 10^{-6}\text{ m/s}`, `K = 4.81 \times 10^{-4}\text{ km}\cdot\text{au}\cdot\text{Myr}^{-1}`, and family age `\Delta t \approx 850\text{ Myr}` (matching the published Eulalia family age `~830 Myr`).

### Python Numerical Verification Summary

- **All 2 POTM + 10 POTW problems:** 75 individual numerical checks executed with `numpy`/`scipy`; 71 passed immediately and the 4 discrepancies above were traced, verified from first principles, and corrected (75/75 PASS post-fix).
- **USAAAO First Round MCQ answer-consistency scan:** All 360 First Round & Practice cards verified (349 single-answer MCQs + multi-part `Answers:` blocks + officially `VOIDED` exam questions); **0** option-letter or numerical-answer mismatches.
- **USAAAO sampled quantitative recalculation (17 problems across 2015–2026 First Round & NAO):** 17/17 PASS within `< 0.4%` (`p1_usaaao_nao_2015`–`2026`, `q5_6_usaaao_2015`, `q2_3_usaaao_2017`, `q8_9_usaaao_2019`, `q2_3_usaaao_2020`, `q12_usaaao_2023`, `q11_12_usaaao_2024`, `q4_usaaao_2025`, `q10_usaaao_2026`).
- **Unverified / Missing Exam PDFs:** **2026 Third Exam (Theory / Practical)** is not yet present in `js/data/`.

## 4. Figure Classification Inventory (All 607 Problems)

Every problem is sorted into one of four mutually exclusive figure buckets:
- **Bucket A (Keep Intact):** Already has a hand-made GeoGebra `user-diagram` or authentic official exam photo, star chart, or data plot.
- **Bucket B (Geometric / Physical Schematic SVG):** Benefits from an exact GeoGebra-faithful vector construction (orbits, spherical triangles, optics, vectors, binaries, relativity).
- **Bucket C (Quantitative Plot SVG):** Benefits from a `numpy`/`scipy`-computed plot (light curves, jet profiles, dispersion/phase-space curves, spectra, horizons, inspiral tracks).
- **Bucket D (Skip — Text/Definition MCQ):** Pure conceptual/terminology/trivia question where a diagram adds zero pedagogical value.

| Collection | Bucket A (Keep) | Bucket B (Schematic) | Bucket C (Plot) | Bucket D (Skip) | Total |
|---|---:|---:|---:|---:|---:|
| POTD | 87 | 0 | 0 | 1 | 88 |
| POTM | 2 | 0 | 0 | 0 | 2 |
| POTW | 12 | 0 | 0 | 0 | 12 |
| USAAAO First Round | 200 | 0 | 0 | 140 | 340 |
| USAAAO NAO / Second Round | 139 | 0 | 0 | 6 | 145 |
| USAAAO Practice Round | 9 | 0 | 0 | 11 | 20 |
| **TOTAL** | **449** | **0** | **0** | **158** | **607** |

### Wave F1 Target Roster (POTM & POTW Breakdown)

| Problem ID | Module | Bucket | Existing Asset | Wave F1 Deliverable |
|---|---|---|---|---|
| `potm_2026_m1` | `T5 & T7` | **Bucket A** | `assets/img/figures/rotations/potm_2026_m1_desc.svg`, `assets/img/figures/rotations/potm_2026_m1_sol.svg` | Wave F1 deterministic SVG(s) (`_desc.svg` / `_sol.svg`) |
| `potm_2026_m2` | `T1 & T2` | **Bucket A** | `assets/img/figures/rotations/potm_2026_m2_desc.svg`, `assets/img/figures/rotations/potm_2026_m2_sol.svg` | Wave F1 deterministic SVG(s) (`_desc.svg` / `_sol.svg`) |
| `potw_2026_w1` | `T1` | **Bucket A** | `assets/img/figures/rotations/potw_2026_w1_desc.svg`, `assets/img/figures/rotations/potw_2026_w1_sol.svg` | Wave F1 deterministic SVG(s) (`_desc.svg` / `_sol.svg`) |
| `potw_2026_w2` | `T1` | **Bucket A** | `assets/img/figures/rotations/potw_2026_w2_desc.svg`, `assets/img/figures/rotations/potw_2026_w2_sol.svg` | Wave F1 deterministic SVG(s) (`_desc.svg` / `_sol.svg`) |
| `potw_2026_w3` | `T1` | **Bucket A** | `assets/img/figures/rotations/potw_2026_w3_desc.svg`, `assets/img/figures/rotations/potw_2026_w3_sol.svg` | Wave F1 deterministic SVG(s) (`_desc.svg` / `_sol.svg`) |
| `potw_2026_w4` | `T9` | **Bucket A** | `assets/img/figures/rotations/potw_2026_w4_desc.svg`, `assets/img/figures/rotations/potw_2026_w4_sol.svg` | Wave F1 deterministic SVG(s) (`_desc.svg` / `_sol.svg`) |
| `potw_2026_w5` | `T1 & T9` | **Bucket A** | `assets/img/potw/yarkovsky_v_shape_family.png`, `assets/img/figures/rotations/potw_2026_w5_sol.svg` | Wave F1 deterministic SVG(s) (`_desc.svg` / `_sol.svg`) |
| `potw_2026_w6` | `T8` | **Bucket A** | `assets/img/figures/rotations/potw_2026_w6_desc.svg`, `assets/img/figures/rotations/potw_2026_w6_sol.svg` | Wave F1 deterministic SVG(s) (`_desc.svg` / `_sol.svg`) |
| `potw_2026_w7` | `T11 & T12` | **Bucket A** | `assets/img/figures/rotations/potw_2026_w7_desc.svg`, `assets/img/figures/rotations/potw_2026_w7_sol.svg` | Wave F1 deterministic SVG(s) (`_desc.svg` / `_sol.svg`) |
| `potw_2026_w8` | `T7` | **Bucket A** | `assets/img/figures/rotations/potw_2026_w8_desc.svg`, `assets/img/figures/rotations/potw_2026_w8_sol.svg` | Wave F1 deterministic SVG(s) (`_desc.svg` / `_sol.svg`) |
| `potw_2026_w9` | `T12` | **Bucket A** | `assets/img/figures/rotations/potw_2026_w9_sol.svg` | Wave F1 deterministic SVG(s) (`_desc.svg` / `_sol.svg`) |
| `potw_2026_w10` | `T10` | **Bucket A** | `assets/img/figures/rotations/potw_2026_w10_desc.svg`, `assets/img/figures/rotations/potw_2026_w10_sol.svg` | Wave F1 deterministic SVG(s) (`_desc.svg` / `_sol.svg`) |
| `potw_2026_w11` | `T3` | **Bucket A** | `assets/img/figures/rotations/potw_2026_w11_desc.svg`, `assets/img/figures/rotations/potw_2026_w11_sol.svg` | Wave F1 deterministic SVG(s) (`_desc.svg` / `_sol.svg`) |
| `potw_2027_w12` | `T6` | **Bucket A** | `assets/img/figures/rotations/potw_2027_w12_desc.svg`, `assets/img/figures/rotations/potw_2027_w12_sol.svg` | Wave F1 deterministic SVG(s) (`_desc.svg` / `_sol.svg`) |

### Full Bucket ID Index (Collapsible by Bucket)

<details>
<summary><strong>Bucket A — Existing Intact Figures (Keep Untouched) (449 problems)</strong></summary>

| `uniqueId` | Collection | Module | Classification Basis |
|---|---|---|---|
| `p1_usaaao_nao_2026` | USAAAO NAO / Second Round | `T2` | Existing user-diagram / GeoGebra figure (1 intact asset(s)) |
| `p2_usaaao_nao_2026` | USAAAO NAO / Second Round | `T1` | Existing user-diagram / GeoGebra figure (2 intact asset(s)) |
| `p3_usaaao_nao_2026` | USAAAO NAO / Second Round | `O1` | Existing official exam figure / chart / photo (3 intact asset(s)) |
| `p4_usaaao_nao_2026` | USAAAO NAO / Second Round | `T1` | Existing official exam figure / chart / photo (1 intact asset(s)) |
| `p5_usaaao_nao_2026` | USAAAO NAO / Second Round | `T9` | Existing user-diagram / GeoGebra figure (2 intact asset(s)) |
| `p6_usaaao_nao_2026` | USAAAO NAO / Second Round | `T7` | Existing official exam figure / chart / photo (2 intact asset(s)) |
| `p7_usaaao_nao_2026` | USAAAO NAO / Second Round | `T1` | Existing user-diagram / GeoGebra figure (2 intact asset(s)) |
| `p8_usaaao_nao_2026` | USAAAO NAO / Second Round | `T2` | Existing user-diagram / GeoGebra figure (2 intact asset(s)) |
| `p9_usaaao_nao_2026` | USAAAO NAO / Second Round | `T8` | Existing official exam figure / chart / photo (3 intact asset(s)) |
| `q1_usaaao_2026` | USAAAO First Round | `T1` | Existing user-diagram / GeoGebra figure (1 intact asset(s)) |
| `q3_usaaao_2026` | USAAAO First Round | `T10` | Existing user-diagram / GeoGebra figure (1 intact asset(s)) |
| `q4_usaaao_2026` | USAAAO First Round | `O1` | Existing official exam figure / chart / photo (1 intact asset(s)) |
| `q5_usaaao_2026` | USAAAO First Round | `O1` | Existing official exam figure / chart / photo (1 intact asset(s)) |
| `q6_usaaao_2026` | USAAAO First Round | `O1` | Existing official exam figure / chart / photo (1 intact asset(s)) |
| `q8_usaaao_2026` | USAAAO First Round | `T8` | Existing user-diagram / GeoGebra figure (1 intact asset(s)) |
| `q9_usaaao_2026` | USAAAO First Round | `T1` | Existing user-diagram / GeoGebra figure (1 intact asset(s)) |
| `q10_usaaao_2026` | USAAAO First Round | `T1` | Existing user-diagram / GeoGebra figure (1 intact asset(s)) |
| `q11_usaaao_2026` | USAAAO First Round | `O1` | Existing official exam figure / chart / photo (1 intact asset(s)) |
| `q12_usaaao_2026` | USAAAO First Round | `T9` | Existing user-diagram / GeoGebra figure (6 intact asset(s)) |
| `q13_usaaao_2026` | USAAAO First Round | `T1` | Existing user-diagram / GeoGebra figure (2 intact asset(s)) |
| `q14_usaaao_2026` | USAAAO First Round | `T2` | Existing user-diagram / GeoGebra figure (1 intact asset(s)) |
| `q16_usaaao_2026` | USAAAO First Round | `T1` | Existing user-diagram / GeoGebra figure (1 intact asset(s)) |
| `q17_usaaao_2026` | USAAAO First Round | `T7` | Existing user-diagram / GeoGebra figure (1 intact asset(s)) |
| `q19_usaaao_2026` | USAAAO First Round | `T5` | Existing user-diagram / GeoGebra figure (1 intact asset(s)) |
| `q21_usaaao_2026` | USAAAO First Round | `T10` | Existing official exam figure / chart / photo (1 intact asset(s)) |
| `q22_usaaao_2026` | USAAAO First Round | `T10` | Existing official exam figure / chart / photo (1 intact asset(s)) |
| `q23_usaaao_2026` | USAAAO First Round | `T6` | Existing official exam figure / chart / photo (1 intact asset(s)) |
| `q24_usaaao_2026` | USAAAO First Round | `T12` | Existing user-diagram / GeoGebra figure (2 intact asset(s)) |
| `q25_usaaao_2026` | USAAAO First Round | `T2` | Existing user-diagram / GeoGebra figure (1 intact asset(s)) |
| `q26_usaaao_2026` | USAAAO First Round | `T4` | Existing user-diagram / GeoGebra figure (1 intact asset(s)) |
| `q27_usaaao_2026` | USAAAO First Round | `T1` | Existing user-diagram / GeoGebra figure (2 intact asset(s)) |
| `q28_usaaao_2026` | USAAAO First Round | `T7` | Existing official exam figure / chart / photo (1 intact asset(s)) |
| `q29_usaaao_2026` | USAAAO First Round | `T2` | Existing user-diagram / GeoGebra figure (1 intact asset(s)) |
| `p1_usaaao_nao_2025` | USAAAO NAO / Second Round | `T1` | Existing user-diagram / GeoGebra figure (2 intact asset(s)) |
| `p2_usaaao_nao_2025` | USAAAO NAO / Second Round | `T3` | Existing user-diagram / GeoGebra figure (1 intact asset(s)) |
| `p3_usaaao_nao_2025` | USAAAO NAO / Second Round | `T2` | Existing user-diagram / GeoGebra figure (2 intact asset(s)) |
| `p4_usaaao_nao_2025` | USAAAO NAO / Second Round | `T8` | Existing user-diagram / GeoGebra figure (2 intact asset(s)) |
| `p5_usaaao_nao_2025` | USAAAO NAO / Second Round | `T1` | Existing official exam figure / chart / photo (2 intact asset(s)) |
| `p6_usaaao_nao_2025` | USAAAO NAO / Second Round | `T10` | Existing user-diagram / GeoGebra figure (2 intact asset(s)) |
| `p7_usaaao_nao_2025` | USAAAO NAO / Second Round | `T1` | Existing official exam figure / chart / photo (3 intact asset(s)) |
| `q1_usaaao_2025` | USAAAO First Round | `T1` | Existing user-diagram / GeoGebra figure (1 intact asset(s)) |
| `q2_3_usaaao_2025` | USAAAO First Round | `T2` | Existing user-diagram / GeoGebra figure (1 intact asset(s)) |
| `q4_usaaao_2025` | USAAAO First Round | `T1` | Existing user-diagram / GeoGebra figure (1 intact asset(s)) |
| `q5_usaaao_2025` | USAAAO First Round | `T1` | Existing user-diagram / GeoGebra figure (2 intact asset(s)) |
| `q6_usaaao_2025` | USAAAO First Round | `T1` | Existing user-diagram / GeoGebra figure (2 intact asset(s)) |
| `q7_usaaao_2025` | USAAAO First Round | `T1` | Existing user-diagram / GeoGebra figure (1 intact asset(s)) |
| `q8_usaaao_2025` | USAAAO First Round | `T2` | Existing user-diagram / GeoGebra figure (1 intact asset(s)) |
| `q10_usaaao_2025` | USAAAO First Round | `O1` | Existing official exam figure / chart / photo (1 intact asset(s)) |
| `q11_12_usaaao_2025` | USAAAO First Round | `D1` | Existing user-diagram / GeoGebra figure (1 intact asset(s)) |
| `q13_usaaao_2025` | USAAAO First Round | `T1` | Existing user-diagram / GeoGebra figure (1 intact asset(s)) |
| `q14_16_usaaao_2025` | USAAAO First Round | `T1` | Existing user-diagram / GeoGebra figure (2 intact asset(s)) |
| `q17_usaaao_2025` | USAAAO First Round | `T5` | Existing user-diagram / GeoGebra figure (1 intact asset(s)) |
| `q18_usaaao_2025` | USAAAO First Round | `T1` | Existing user-diagram / GeoGebra figure (2 intact asset(s)) |
| `q20_usaaao_2025` | USAAAO First Round | `T1` | Existing user-diagram / GeoGebra figure (1 intact asset(s)) |
| `q21_usaaao_2025` | USAAAO First Round | `T1` | Existing user-diagram / GeoGebra figure (2 intact asset(s)) |
| `q22_usaaao_2025` | USAAAO First Round | `T1` | Existing user-diagram / GeoGebra figure (2 intact asset(s)) |
| `q25_usaaao_2025` | USAAAO First Round | `T4` | Existing user-diagram / GeoGebra figure (1 intact asset(s)) |
| `q26_usaaao_2025` | USAAAO First Round | `T1` | Existing user-diagram / GeoGebra figure (1 intact asset(s)) |
| `p1_usaaao_nao_2024` | USAAAO NAO / Second Round | `T7` | Existing user-diagram / GeoGebra figure (1 intact asset(s)) |
| `p2_usaaao_nao_2024` | USAAAO NAO / Second Round | `T9` | Existing user-diagram / GeoGebra figure (2 intact asset(s)) |
| `p3_usaaao_nao_2024` | USAAAO NAO / Second Round | `T1` | Existing official exam figure / chart / photo (2 intact asset(s)) |
| `p4_usaaao_nao_2024` | USAAAO NAO / Second Round | `T1` | Existing official exam figure / chart / photo (2 intact asset(s)) |
| `p5_usaaao_nao_2024` | USAAAO NAO / Second Round | `T12` | Existing user-diagram / GeoGebra figure (1 intact asset(s)) |
| `p6_usaaao_nao_2024` | USAAAO NAO / Second Round | `T9` | Existing user-diagram / GeoGebra figure (1 intact asset(s)) |
| `p7_usaaao_nao_2024` | USAAAO NAO / Second Round | `T3` | Existing user-diagram / GeoGebra figure (3 intact asset(s)) |
| `p8_usaaao_nao_2024` | USAAAO NAO / Second Round | `T1` | Existing official exam figure / chart / photo (3 intact asset(s)) |
| `q1_usaaao_2024` | USAAAO First Round | `T1` | Existing user-diagram / GeoGebra figure (2 intact asset(s)) |
| `q3_usaaao_2024` | USAAAO First Round | `T9` | Existing user-diagram / GeoGebra figure (1 intact asset(s)) |
| `q4_usaaao_2024` | USAAAO First Round | `O2` | Existing official exam figure / chart / photo (2 intact asset(s)) |
| `q6_usaaao_2024` | USAAAO First Round | `T1` | Existing user-diagram / GeoGebra figure (2 intact asset(s)) |
| `q7_usaaao_2024` | USAAAO First Round | `T1` | Existing user-diagram / GeoGebra figure (1 intact asset(s)) |
| `q8_usaaao_2024` | USAAAO First Round | `T10` | Existing user-diagram / GeoGebra figure (1 intact asset(s)) |
| `q9_usaaao_2024` | USAAAO First Round | `T4` | Existing user-diagram / GeoGebra figure (1 intact asset(s)) |
| `q10_usaaao_2024` | USAAAO First Round | `T1` | Existing user-diagram / GeoGebra figure (2 intact asset(s)) |
| `q11_12_usaaao_2024` | USAAAO First Round | `T1` | Existing user-diagram / GeoGebra figure (2 intact asset(s)) |
| `q13_usaaao_2024` | USAAAO First Round | `T4` | Existing user-diagram / GeoGebra figure (2 intact asset(s)) |
| `q14_usaaao_2024` | USAAAO First Round | `T1` | Existing user-diagram / GeoGebra figure (1 intact asset(s)) |
| `q15_usaaao_2024` | USAAAO First Round | `T2` | Existing user-diagram / GeoGebra figure (1 intact asset(s)) |
| `q16_usaaao_2024` | USAAAO First Round | `T1` | Existing user-diagram / GeoGebra figure (1 intact asset(s)) |
| `q17_usaaao_2024` | USAAAO First Round | `T3` | Existing user-diagram / GeoGebra figure (1 intact asset(s)) |
| `q18_19_usaaao_2024` | USAAAO First Round | `T1` | Existing user-diagram / GeoGebra figure (2 intact asset(s)) |
| `q20_usaaao_2024` | USAAAO First Round | `T1` | Existing user-diagram / GeoGebra figure (1 intact asset(s)) |
| `q23_usaaao_2024` | USAAAO First Round | `T2` | Existing user-diagram / GeoGebra figure (1 intact asset(s)) |
| `q26_usaaao_2024` | USAAAO First Round | `T3` | Existing user-diagram / GeoGebra figure (1 intact asset(s)) |
| `q28_usaaao_2024` | USAAAO First Round | `T1` | Existing user-diagram / GeoGebra figure (2 intact asset(s)) |
| `q29_30_usaaao_2024` | USAAAO First Round | `T1` | Existing user-diagram / GeoGebra figure (2 intact asset(s)) |
| `p1_usaaao_nao_2023` | USAAAO NAO / Second Round | `T8` | Existing user-diagram / GeoGebra figure (1 intact asset(s)) |
| `p2_usaaao_nao_2023` | USAAAO NAO / Second Round | `T12` | Existing user-diagram / GeoGebra figure (1 intact asset(s)) |
| `p3_usaaao_nao_2023` | USAAAO NAO / Second Round | `T1` | Existing user-diagram / GeoGebra figure (1 intact asset(s)) |
| `p4_usaaao_nao_2023` | USAAAO NAO / Second Round | `T6` | Existing user-diagram / GeoGebra figure (2 intact asset(s)) |
| `p5_usaaao_nao_2023` | USAAAO NAO / Second Round | `T5` | Existing user-diagram / GeoGebra figure (2 intact asset(s)) |
| `p6_usaaao_nao_2023` | USAAAO NAO / Second Round | `T9` | Existing user-diagram / GeoGebra figure (1 intact asset(s)) |
| `p7_usaaao_nao_2023` | USAAAO NAO / Second Round | `T1` | Existing official exam figure / chart / photo (2 intact asset(s)) |
| `p8_usaaao_nao_2023` | USAAAO NAO / Second Round | `T1` | Existing user-diagram / GeoGebra figure (2 intact asset(s)) |
| `p9_usaaao_nao_2023` | USAAAO NAO / Second Round | `T1` | Existing official exam figure / chart / photo (1 intact asset(s)) |
| `q2_usaaao_2023` | USAAAO First Round | `T3` | Existing user-diagram / GeoGebra figure (1 intact asset(s)) |
| `q8_usaaao_2023` | USAAAO First Round | `T1` | Existing user-diagram / GeoGebra figure (1 intact asset(s)) |
| `q9_usaaao_2023` | USAAAO First Round | `T10` | Existing user-diagram / GeoGebra figure (1 intact asset(s)) |
| `q10_usaaao_2023` | USAAAO First Round | `T1` | Existing user-diagram / GeoGebra figure (1 intact asset(s)) |
| `q12_usaaao_2023` | USAAAO First Round | `T1` | Existing user-diagram / GeoGebra figure (1 intact asset(s)) |
| `q13_usaaao_2023` | USAAAO First Round | `T9` | Existing user-diagram / GeoGebra figure (1 intact asset(s)) |
| `q15_usaaao_2023` | USAAAO First Round | `T2` | Existing user-diagram / GeoGebra figure (1 intact asset(s)) |
| `q16_usaaao_2023` | USAAAO First Round | `O1` | Existing official exam figure / chart / photo (1 intact asset(s)) |
| `q17_18_usaaao_2023` | USAAAO First Round | `T1` | Existing user-diagram / GeoGebra figure (2 intact asset(s)) |
| `q19_usaaao_2023` | USAAAO First Round | `T9` | Existing user-diagram / GeoGebra figure (1 intact asset(s)) |
| `q21_usaaao_2023` | USAAAO First Round | `T4` | Existing user-diagram / GeoGebra figure (1 intact asset(s)) |
| `q22_usaaao_2023` | USAAAO First Round | `T9` | Existing user-diagram / GeoGebra figure (1 intact asset(s)) |
| `q23_usaaao_2023` | USAAAO First Round | `T1` | Existing user-diagram / GeoGebra figure (2 intact asset(s)) |
| `q24_usaaao_2023` | USAAAO First Round | `T3` | Existing user-diagram / GeoGebra figure (2 intact asset(s)) |
| `q25_usaaao_2023` | USAAAO First Round | `T1` | Existing user-diagram / GeoGebra figure (2 intact asset(s)) |
| `q26_usaaao_2023` | USAAAO First Round | `T1` | Existing user-diagram / GeoGebra figure (1 intact asset(s)) |
| `q28_usaaao_2023` | USAAAO First Round | `T1` | Existing user-diagram / GeoGebra figure (2 intact asset(s)) |
| `q29_30_usaaao_2023` | USAAAO First Round | `T1` | Existing user-diagram / GeoGebra figure (2 intact asset(s)) |
| `p1_usaaao_nao_2022` | USAAAO NAO / Second Round | `T12` | Existing user-diagram / GeoGebra figure (1 intact asset(s)) |
| `p2_usaaao_nao_2022` | USAAAO NAO / Second Round | `T4` | Existing user-diagram / GeoGebra figure (1 intact asset(s)) |
| `p3_usaaao_nao_2022` | USAAAO NAO / Second Round | `T9` | Existing user-diagram / GeoGebra figure (1 intact asset(s)) |
| `p4_usaaao_nao_2022` | USAAAO NAO / Second Round | `T1` | Existing user-diagram / GeoGebra figure (2 intact asset(s)) |
| `p5_usaaao_nao_2022` | USAAAO NAO / Second Round | `T2` | Existing user-diagram / GeoGebra figure (1 intact asset(s)) |
| `p6_usaaao_nao_2022` | USAAAO NAO / Second Round | `T2` | Existing user-diagram / GeoGebra figure (2 intact asset(s)) |
| `p7_usaaao_nao_2022` | USAAAO NAO / Second Round | `T1` | Existing user-diagram / GeoGebra figure (2 intact asset(s)) |
| `p8_usaaao_nao_2022` | USAAAO NAO / Second Round | `T1` | Existing user-diagram / GeoGebra figure (2 intact asset(s)) |
| `p9_usaaao_nao_2022` | USAAAO NAO / Second Round | `T1` | Existing official exam figure / chart / photo (2 intact asset(s)) |
| `q1_usaaao_2022` | USAAAO First Round | `T11` | Existing user-diagram / GeoGebra figure (5 intact asset(s)) |
| `q2_usaaao_2022` | USAAAO First Round | `T1` | Existing user-diagram / GeoGebra figure (1 intact asset(s)) |
| `q3_usaaao_2022` | USAAAO First Round | `T1` | Existing user-diagram / GeoGebra figure (1 intact asset(s)) |
| `q4_usaaao_2022` | USAAAO First Round | `T1` | Existing user-diagram / GeoGebra figure (2 intact asset(s)) |
| `q5_usaaao_2022` | USAAAO First Round | `T1` | Existing user-diagram / GeoGebra figure (1 intact asset(s)) |
| `q6_usaaao_2022` | USAAAO First Round | `T3` | Existing user-diagram / GeoGebra figure (1 intact asset(s)) |
| `q7_usaaao_2022` | USAAAO First Round | `T9` | Existing user-diagram / GeoGebra figure (1 intact asset(s)) |
| `q9_usaaao_2022` | USAAAO First Round | `T10` | Existing user-diagram / GeoGebra figure (1 intact asset(s)) |
| `q11_usaaao_2022` | USAAAO First Round | `O1` | Existing user-diagram / GeoGebra figure (1 intact asset(s)) |
| `q12_usaaao_2022` | USAAAO First Round | `T7` | Existing user-diagram / GeoGebra figure (1 intact asset(s)) |
| `q14_usaaao_2022` | USAAAO First Round | `D2` | Existing user-diagram / GeoGebra figure (2 intact asset(s)) |
| `q16_usaaao_2022` | USAAAO First Round | `T1` | Existing user-diagram / GeoGebra figure (1 intact asset(s)) |
| `q17_18_usaaao_2022` | USAAAO First Round | `T4` | Existing user-diagram / GeoGebra figure (2 intact asset(s)) |
| `q20_usaaao_2022` | USAAAO First Round | `T9` | Existing user-diagram / GeoGebra figure (1 intact asset(s)) |
| `q21_22_usaaao_2022` | USAAAO First Round | `T1` | Existing user-diagram / GeoGebra figure (2 intact asset(s)) |
| `q24_25_usaaao_2022` | USAAAO First Round | `T1` | Existing user-diagram / GeoGebra figure (2 intact asset(s)) |
| `q26_usaaao_2022` | USAAAO First Round | `O1` | Existing user-diagram / GeoGebra figure (1 intact asset(s)) |
| `q28_usaaao_2022` | USAAAO First Round | `T1` | Existing user-diagram / GeoGebra figure (1 intact asset(s)) |
| `q30_usaaao_2022` | USAAAO First Round | `T1` | Existing user-diagram / GeoGebra figure (2 intact asset(s)) |
| `p1_usaaao_nao_2021` | USAAAO NAO / Second Round | `T9` | Existing user-diagram / GeoGebra figure (1 intact asset(s)) |
| `p2_usaaao_nao_2021` | USAAAO NAO / Second Round | `T5` | Existing user-diagram / GeoGebra figure (1 intact asset(s)) |
| `p3_usaaao_nao_2021` | USAAAO NAO / Second Round | `T10` | Existing user-diagram / GeoGebra figure (1 intact asset(s)) |
| `p4_usaaao_nao_2021` | USAAAO NAO / Second Round | `T1` | Existing user-diagram / GeoGebra figure (2 intact asset(s)) |
| `p5_usaaao_nao_2021` | USAAAO NAO / Second Round | `T1` | Existing user-diagram / GeoGebra figure (1 intact asset(s)) |
| `p6_usaaao_nao_2021` | USAAAO NAO / Second Round | `T2` | Existing user-diagram / GeoGebra figure (2 intact asset(s)) |
| `p7_usaaao_nao_2021` | USAAAO NAO / Second Round | `T1` | Existing user-diagram / GeoGebra figure (3 intact asset(s)) |
| `p8_usaaao_nao_2021` | USAAAO NAO / Second Round | `T1` | Existing user-diagram / GeoGebra figure (2 intact asset(s)) |
| `p9_usaaao_nao_2021` | USAAAO NAO / Second Round | `T12` | Existing user-diagram / GeoGebra figure (1 intact asset(s)) |
| `p10_usaaao_nao_2021` | USAAAO NAO / Second Round | `T1` | Existing user-diagram / GeoGebra figure (2 intact asset(s)) |
| `q3_usaaao_2021` | USAAAO First Round | `T9` | Existing user-diagram / GeoGebra figure (1 intact asset(s)) |
| `q7_usaaao_2021` | USAAAO First Round | `T1` | Existing user-diagram / GeoGebra figure (1 intact asset(s)) |
| `q9_usaaao_2021` | USAAAO First Round | `T10` | Existing user-diagram / GeoGebra figure (1 intact asset(s)) |
| `q10_usaaao_2021` | USAAAO First Round | `T1` | Existing user-diagram / GeoGebra figure (1 intact asset(s)) |
| `q11_usaaao_2021` | USAAAO First Round | `T7` | Existing user-diagram / GeoGebra figure (1 intact asset(s)) |
| `q12_usaaao_2021` | USAAAO First Round | `T4` | Existing user-diagram / GeoGebra figure (1 intact asset(s)) |
| `q14_usaaao_2021` | USAAAO First Round | `O1` | Existing official exam figure / chart / photo (1 intact asset(s)) |
| `q15_usaaao_2021` | USAAAO First Round | `T1` | Existing user-diagram / GeoGebra figure (1 intact asset(s)) |
| `q16_usaaao_2021` | USAAAO First Round | `T1` | Existing user-diagram / GeoGebra figure (1 intact asset(s)) |
| `q18_usaaao_2021` | USAAAO First Round | `T9` | Existing user-diagram / GeoGebra figure (1 intact asset(s)) |
| `q21_usaaao_2021` | USAAAO First Round | `T1` | Existing user-diagram / GeoGebra figure (2 intact asset(s)) |
| `q22_usaaao_2021` | USAAAO First Round | `T4` | Existing user-diagram / GeoGebra figure (1 intact asset(s)) |
| `q23_usaaao_2021` | USAAAO First Round | `T6` | Existing user-diagram / GeoGebra figure (1 intact asset(s)) |
| `q27_usaaao_2021` | USAAAO First Round | `T8` | Existing user-diagram / GeoGebra figure (1 intact asset(s)) |
| `q30_usaaao_2021` | USAAAO First Round | `T3` | Existing user-diagram / GeoGebra figure (1 intact asset(s)) |
| `p1_usaaao_nao_2020` | USAAAO NAO / Second Round | `T1` | Existing user-diagram / GeoGebra figure (2 intact asset(s)) |
| `p2_usaaao_nao_2020` | USAAAO NAO / Second Round | `T7` | Existing user-diagram / GeoGebra figure (1 intact asset(s)) |
| `p3_usaaao_nao_2020` | USAAAO NAO / Second Round | `T12` | Existing user-diagram / GeoGebra figure (1 intact asset(s)) |
| `p4_usaaao_nao_2020` | USAAAO NAO / Second Round | `T9` | Existing user-diagram / GeoGebra figure (1 intact asset(s)) |
| `p5_usaaao_nao_2020` | USAAAO NAO / Second Round | `T9` | Existing user-diagram / GeoGebra figure (1 intact asset(s)) |
| `p6_usaaao_nao_2020` | USAAAO NAO / Second Round | `T3` | Existing user-diagram / GeoGebra figure (2 intact asset(s)) |
| `p7_usaaao_nao_2020` | USAAAO NAO / Second Round | `T10` | Existing user-diagram / GeoGebra figure (1 intact asset(s)) |
| `p8_usaaao_nao_2020` | USAAAO NAO / Second Round | `T1` | Existing official exam figure / chart / photo (2 intact asset(s)) |
| `p9_usaaao_nao_2020` | USAAAO NAO / Second Round | `T8` | Existing user-diagram / GeoGebra figure (1 intact asset(s)) |
| `p10_usaaao_nao_2020` | USAAAO NAO / Second Round | `T4` | Existing user-diagram / GeoGebra figure (1 intact asset(s)) |
| `p11_usaaao_nao_2020` | USAAAO NAO / Second Round | `T7` | Existing user-diagram / GeoGebra figure (2 intact asset(s)) |
| `p12_usaaao_nao_2020` | USAAAO NAO / Second Round | `T5` | Existing user-diagram / GeoGebra figure (8 intact asset(s)) |
| `q1_usaaao_2020` | USAAAO First Round | `T2` | Existing user-diagram / GeoGebra figure (1 intact asset(s)) |
| `q2_3_usaaao_2020` | USAAAO First Round | `T9` | Existing user-diagram / GeoGebra figure (1 intact asset(s)) |
| `q5_usaaao_2020` | USAAAO First Round | `T1` | Existing user-diagram / GeoGebra figure (2 intact asset(s)) |
| `q6_usaaao_2020` | USAAAO First Round | `O2` | Existing user-diagram / GeoGebra figure (2 intact asset(s)) |
| `q7_usaaao_2020` | USAAAO First Round | `T1` | Existing user-diagram / GeoGebra figure (1 intact asset(s)) |
| `q8_usaaao_2020` | USAAAO First Round | `T1` | Existing user-diagram / GeoGebra figure (2 intact asset(s)) |
| `q12_usaaao_2020` | USAAAO First Round | `T1` | Existing user-diagram / GeoGebra figure (2 intact asset(s)) |
| `q16_17_usaaao_2020` | USAAAO First Round | `T8` | Existing user-diagram / GeoGebra figure (1 intact asset(s)) |
| `q18_19_usaaao_2020` | USAAAO First Round | `T9` | Existing user-diagram / GeoGebra figure (1 intact asset(s)) |
| `q23_24_usaaao_2020` | USAAAO First Round | `T8` | Existing user-diagram / GeoGebra figure (1 intact asset(s)) |
| `q25_usaaao_2020` | USAAAO First Round | `T12` | Existing user-diagram / GeoGebra figure (1 intact asset(s)) |
| `q27_usaaao_2020` | USAAAO First Round | `T3` | Existing user-diagram / GeoGebra figure (1 intact asset(s)) |
| `q29_usaaao_2020` | USAAAO First Round | `T3` | Existing user-diagram / GeoGebra figure (2 intact asset(s)) |
| `q30_usaaao_2020` | USAAAO First Round | `T3` | Existing user-diagram / GeoGebra figure (1 intact asset(s)) |
| `p1_usaaao_nao_2019` | USAAAO NAO / Second Round | `T12` | Existing user-diagram / GeoGebra figure (1 intact asset(s)) |
| `p2_usaaao_nao_2019` | USAAAO NAO / Second Round | `T1` | Existing user-diagram / GeoGebra figure (2 intact asset(s)) |
| `p3_usaaao_nao_2019` | USAAAO NAO / Second Round | `T1` | Existing user-diagram / GeoGebra figure (2 intact asset(s)) |
| `p4_usaaao_nao_2019` | USAAAO NAO / Second Round | `T5` | Existing user-diagram / GeoGebra figure (1 intact asset(s)) |
| `p5_usaaao_nao_2019` | USAAAO NAO / Second Round | `T1` | Existing user-diagram / GeoGebra figure (2 intact asset(s)) |
| `p6_usaaao_nao_2019` | USAAAO NAO / Second Round | `T9` | Existing user-diagram / GeoGebra figure (2 intact asset(s)) |
| `p7_usaaao_nao_2019` | USAAAO NAO / Second Round | `T8` | Existing user-diagram / GeoGebra figure (1 intact asset(s)) |
| `p8_usaaao_nao_2019` | USAAAO NAO / Second Round | `T12` | Existing user-diagram / GeoGebra figure (1 intact asset(s)) |
| `p9_usaaao_nao_2019` | USAAAO NAO / Second Round | `T1` | Existing user-diagram / GeoGebra figure (2 intact asset(s)) |
| `p10_usaaao_nao_2019` | USAAAO NAO / Second Round | `T9` | Existing user-diagram / GeoGebra figure (2 intact asset(s)) |
| `p11_usaaao_nao_2019` | USAAAO NAO / Second Round | `T8` | Existing user-diagram / GeoGebra figure (2 intact asset(s)) |
| `q3_4_usaaao_2019` | USAAAO First Round | `T12` | Existing user-diagram / GeoGebra figure (1 intact asset(s)) |
| `q5_usaaao_2019` | USAAAO First Round | `T1` | Existing user-diagram / GeoGebra figure (2 intact asset(s)) |
| `q6_usaaao_2019` | USAAAO First Round | `T1` | Existing user-diagram / GeoGebra figure (2 intact asset(s)) |
| `q7_usaaao_2019` | USAAAO First Round | `T2` | Existing user-diagram / GeoGebra figure (1 intact asset(s)) |
| `q8_9_usaaao_2019` | USAAAO First Round | `T1` | Existing user-diagram / GeoGebra figure (2 intact asset(s)) |
| `q10_usaaao_2019` | USAAAO First Round | `T9` | Existing user-diagram / GeoGebra figure (1 intact asset(s)) |
| `q11_usaaao_2019` | USAAAO First Round | `T3` | Existing user-diagram / GeoGebra figure (1 intact asset(s)) |
| `q12_usaaao_2019` | USAAAO First Round | `T1` | Existing user-diagram / GeoGebra figure (1 intact asset(s)) |
| `q13_usaaao_2019` | USAAAO First Round | `T6` | Existing user-diagram / GeoGebra figure (1 intact asset(s)) |
| `q17_usaaao_2019` | USAAAO First Round | `T5` | Existing user-diagram / GeoGebra figure (2 intact asset(s)) |
| `q18_usaaao_2019` | USAAAO First Round | `T4` | Existing user-diagram / GeoGebra figure (1 intact asset(s)) |
| `q19_usaaao_2019` | USAAAO First Round | `T1` | Existing user-diagram / GeoGebra figure (1 intact asset(s)) |
| `q22_usaaao_2019` | USAAAO First Round | `T1` | Existing user-diagram / GeoGebra figure (1 intact asset(s)) |
| `q24_usaaao_2019` | USAAAO First Round | `T1` | Existing user-diagram / GeoGebra figure (2 intact asset(s)) |
| `q26_usaaao_2019` | USAAAO First Round | `T1` | Existing user-diagram / GeoGebra figure (2 intact asset(s)) |
| `q28_usaaao_2019` | USAAAO First Round | `T9` | Existing user-diagram / GeoGebra figure (1 intact asset(s)) |
| `q29_usaaao_2019` | USAAAO First Round | `T9` | Existing user-diagram / GeoGebra figure (1 intact asset(s)) |
| `p1_usaaao_nao_2018` | USAAAO NAO / Second Round | `T9` | Existing user-diagram / GeoGebra figure (1 intact asset(s)) |
| `p2_usaaao_nao_2018` | USAAAO NAO / Second Round | `T1` | Existing user-diagram / GeoGebra figure (1 intact asset(s)) |
| `p3_usaaao_nao_2018` | USAAAO NAO / Second Round | `T7` | Existing user-diagram / GeoGebra figure (1 intact asset(s)) |
| `p4_usaaao_nao_2018` | USAAAO NAO / Second Round | `T3` | Existing user-diagram / GeoGebra figure (1 intact asset(s)) |
| `p5_usaaao_nao_2018` | USAAAO NAO / Second Round | `T3` | Existing user-diagram / GeoGebra figure (1 intact asset(s)) |
| `p6_usaaao_nao_2018` | USAAAO NAO / Second Round | `T2` | Existing user-diagram / GeoGebra figure (1 intact asset(s)) |
| `p7_usaaao_nao_2018` | USAAAO NAO / Second Round | `T1` | Existing user-diagram / GeoGebra figure (2 intact asset(s)) |
| `p8_usaaao_nao_2018` | USAAAO NAO / Second Round | `T5` | Existing user-diagram / GeoGebra figure (1 intact asset(s)) |
| `p9_usaaao_nao_2018` | USAAAO NAO / Second Round | `T9` | Existing user-diagram / GeoGebra figure (1 intact asset(s)) |
| `p10_usaaao_nao_2018` | USAAAO NAO / Second Round | `T9` | Existing user-diagram / GeoGebra figure (1 intact asset(s)) |
| `p11_usaaao_nao_2018` | USAAAO NAO / Second Round | `T10` | Existing user-diagram / GeoGebra figure (1 intact asset(s)) |
| `p12_usaaao_nao_2018` | USAAAO NAO / Second Round | `T9` | Existing user-diagram / GeoGebra figure (3 intact asset(s)) |
| `p13_usaaao_nao_2018` | USAAAO NAO / Second Round | `T1` | Existing user-diagram / GeoGebra figure (2 intact asset(s)) |
| `p14_usaaao_nao_2018` | USAAAO NAO / Second Round | `T12` | Existing user-diagram / GeoGebra figure (1 intact asset(s)) |
| `q1_usaaao_2018` | USAAAO First Round | `T1` | Existing user-diagram / GeoGebra figure (1 intact asset(s)) |
| `q3_usaaao_2018` | USAAAO First Round | `T2` | Existing user-diagram / GeoGebra figure (1 intact asset(s)) |
| `q4_usaaao_2018` | USAAAO First Round | `T1` | Existing user-diagram / GeoGebra figure (1 intact asset(s)) |
| `q5_usaaao_2018` | USAAAO First Round | `T1` | Existing user-diagram / GeoGebra figure (1 intact asset(s)) |
| `q6_usaaao_2018` | USAAAO First Round | `T1` | Existing user-diagram / GeoGebra figure (2 intact asset(s)) |
| `q7_usaaao_2018` | USAAAO First Round | `T1` | Existing user-diagram / GeoGebra figure (1 intact asset(s)) |
| `q10_usaaao_2018` | USAAAO First Round | `T1` | Existing user-diagram / GeoGebra figure (2 intact asset(s)) |
| `q14_usaaao_2018` | USAAAO First Round | `T5` | Existing user-diagram / GeoGebra figure (1 intact asset(s)) |
| `q17_usaaao_2018` | USAAAO First Round | `T4` | Existing user-diagram / GeoGebra figure (1 intact asset(s)) |
| `q21_usaaao_2018` | USAAAO First Round | `T4` | Existing user-diagram / GeoGebra figure (1 intact asset(s)) |
| `q24_usaaao_2018` | USAAAO First Round | `T9` | Existing user-diagram / GeoGebra figure (1 intact asset(s)) |
| `q28_usaaao_2018` | USAAAO First Round | `T3` | Existing user-diagram / GeoGebra figure (1 intact asset(s)) |
| `p1_usaaao_nao_2017` | USAAAO NAO / Second Round | `T8` | Existing user-diagram / GeoGebra figure (1 intact asset(s)) |
| `p2_usaaao_nao_2017` | USAAAO NAO / Second Round | `T9` | Existing user-diagram / GeoGebra figure (1 intact asset(s)) |
| `p3_usaaao_nao_2017` | USAAAO NAO / Second Round | `T11` | Existing user-diagram / GeoGebra figure (2 intact asset(s)) |
| `p4_usaaao_nao_2017` | USAAAO NAO / Second Round | `T12` | Existing user-diagram / GeoGebra figure (2 intact asset(s)) |
| `p5_usaaao_nao_2017` | USAAAO NAO / Second Round | `T5` | Existing user-diagram / GeoGebra figure (1 intact asset(s)) |
| `p6_usaaao_nao_2017` | USAAAO NAO / Second Round | `T1` | Existing user-diagram / GeoGebra figure (2 intact asset(s)) |
| `p7_usaaao_nao_2017` | USAAAO NAO / Second Round | `T9` | Existing user-diagram / GeoGebra figure (2 intact asset(s)) |
| `p8_usaaao_nao_2017` | USAAAO NAO / Second Round | `T1` | Existing user-diagram / GeoGebra figure (2 intact asset(s)) |
| `p9_usaaao_nao_2017` | USAAAO NAO / Second Round | `T10` | Existing official exam figure / chart / photo (4 intact asset(s)) |
| `q2_3_usaaao_2017` | USAAAO First Round | `T1` | Existing user-diagram / GeoGebra figure (1 intact asset(s)) |
| `q4_usaaao_2017` | USAAAO First Round | `T1` | Existing user-diagram / GeoGebra figure (1 intact asset(s)) |
| `q5_usaaao_2017` | USAAAO First Round | `T1` | Existing user-diagram / GeoGebra figure (1 intact asset(s)) |
| `q6_usaaao_2017` | USAAAO First Round | `T4` | Existing user-diagram / GeoGebra figure (1 intact asset(s)) |
| `q7_8_usaaao_2017` | USAAAO First Round | `T8` | Existing user-diagram / GeoGebra figure (1 intact asset(s)) |
| `q9_usaaao_2017` | USAAAO First Round | `T11` | Existing user-diagram / GeoGebra figure (1 intact asset(s)) |
| `q10_usaaao_2017` | USAAAO First Round | `T1` | Existing user-diagram / GeoGebra figure (2 intact asset(s)) |
| `q11_usaaao_2017` | USAAAO First Round | `T1` | Existing user-diagram / GeoGebra figure (2 intact asset(s)) |
| `q12_usaaao_2017` | USAAAO First Round | `T1` | Existing official exam figure / chart / photo (1 intact asset(s)) |
| `q13_usaaao_2017` | USAAAO First Round | `T1` | Existing user-diagram / GeoGebra figure (2 intact asset(s)) |
| `q14_usaaao_2017` | USAAAO First Round | `T1` | Existing user-diagram / GeoGebra figure (2 intact asset(s)) |
| `q15_usaaao_2017` | USAAAO First Round | `T9` | Existing user-diagram / GeoGebra figure (1 intact asset(s)) |
| `q16_usaaao_2017` | USAAAO First Round | `T10` | Existing official exam figure / chart / photo (1 intact asset(s)) |
| `q19_22_usaaao_2017` | USAAAO First Round | `T4` | Existing user-diagram / GeoGebra figure (2 intact asset(s)) |
| `q25_usaaao_2017` | USAAAO First Round | `T12` | Existing official exam figure / chart / photo (1 intact asset(s)) |
| `q28_usaaao_2017` | USAAAO First Round | `T1` | Existing user-diagram / GeoGebra figure (1 intact asset(s)) |
| `q30_usaaao_2017` | USAAAO First Round | `O1` | Existing official exam figure / chart / photo (1 intact asset(s)) |
| `p1_usaaao_nao_2016` | USAAAO NAO / Second Round | `T1` | Existing user-diagram / GeoGebra figure (1 intact asset(s)) |
| `p2_usaaao_nao_2016` | USAAAO NAO / Second Round | `T3` | Existing user-diagram / GeoGebra figure (1 intact asset(s)) |
| `p3_usaaao_nao_2016` | USAAAO NAO / Second Round | `T9` | Existing user-diagram / GeoGebra figure (1 intact asset(s)) |
| `p4_usaaao_nao_2016` | USAAAO NAO / Second Round | `T6` | Existing user-diagram / GeoGebra figure (1 intact asset(s)) |
| `p5_usaaao_nao_2016` | USAAAO NAO / Second Round | `T1` | Existing user-diagram / GeoGebra figure (2 intact asset(s)) |
| `p6_usaaao_nao_2016` | USAAAO NAO / Second Round | `T2` | Existing user-diagram / GeoGebra figure (1 intact asset(s)) |
| `p7_usaaao_nao_2016` | USAAAO NAO / Second Round | `T4` | Existing user-diagram / GeoGebra figure (1 intact asset(s)) |
| `p8_usaaao_nao_2016` | USAAAO NAO / Second Round | `T2` | Existing user-diagram / GeoGebra figure (1 intact asset(s)) |
| `p9_usaaao_nao_2016` | USAAAO NAO / Second Round | `T4` | Existing user-diagram / GeoGebra figure (1 intact asset(s)) |
| `p10_usaaao_nao_2016` | USAAAO NAO / Second Round | `T4` | Existing user-diagram / GeoGebra figure (2 intact asset(s)) |
| `p11_usaaao_nao_2016` | USAAAO NAO / Second Round | `T4` | Existing user-diagram / GeoGebra figure (1 intact asset(s)) |
| `p12_usaaao_nao_2016` | USAAAO NAO / Second Round | `T9` | Existing user-diagram / GeoGebra figure (1 intact asset(s)) |
| `p13_usaaao_nao_2016` | USAAAO NAO / Second Round | `T1` | Existing user-diagram / GeoGebra figure (2 intact asset(s)) |
| `p14_usaaao_nao_2016` | USAAAO NAO / Second Round | `T12` | Existing user-diagram / GeoGebra figure (1 intact asset(s)) |
| `q2_usaaao_2016` | USAAAO First Round | `T1` | Existing user-diagram / GeoGebra figure (2 intact asset(s)) |
| `q3_usaaao_2016` | USAAAO First Round | `T9` | Existing user-diagram / GeoGebra figure (1 intact asset(s)) |
| `q4_usaaao_2016` | USAAAO First Round | `T1` | Existing user-diagram / GeoGebra figure (2 intact asset(s)) |
| `q5_usaaao_2016` | USAAAO First Round | `T10` | Existing user-diagram / GeoGebra figure (1 intact asset(s)) |
| `q7_usaaao_2016` | USAAAO First Round | `T1` | Existing user-diagram / GeoGebra figure (2 intact asset(s)) |
| `q8_usaaao_2016` | USAAAO First Round | `T1` | Existing user-diagram / GeoGebra figure (1 intact asset(s)) |
| `q10_usaaao_2016` | USAAAO First Round | `T1` | Existing user-diagram / GeoGebra figure (1 intact asset(s)) |
| `q11_usaaao_2016` | USAAAO First Round | `T1` | Existing user-diagram / GeoGebra figure (2 intact asset(s)) |
| `q12_usaaao_2016` | USAAAO First Round | `T1` | Existing user-diagram / GeoGebra figure (1 intact asset(s)) |
| `q14_usaaao_2016` | USAAAO First Round | `T1` | Existing user-diagram / GeoGebra figure (1 intact asset(s)) |
| `q15_usaaao_2016` | USAAAO First Round | `T1` | Existing user-diagram / GeoGebra figure (1 intact asset(s)) |
| `q17_usaaao_2016` | USAAAO First Round | `T2` | Existing user-diagram / GeoGebra figure (1 intact asset(s)) |
| `p1_usaaao_nao_2015` | USAAAO NAO / Second Round | `T4` | Existing user-diagram / GeoGebra figure (1 intact asset(s)) |
| `p2_usaaao_nao_2015` | USAAAO NAO / Second Round | `T9` | Existing user-diagram / GeoGebra figure (1 intact asset(s)) |
| `p3_usaaao_nao_2015` | USAAAO NAO / Second Round | `T9` | Existing user-diagram / GeoGebra figure (1 intact asset(s)) |
| `p4_usaaao_nao_2015` | USAAAO NAO / Second Round | `T7` | Existing user-diagram / GeoGebra figure (1 intact asset(s)) |
| `p5_usaaao_nao_2015` | USAAAO NAO / Second Round | `T12` | Existing user-diagram / GeoGebra figure (1 intact asset(s)) |
| `p6_usaaao_nao_2015` | USAAAO NAO / Second Round | `T4` | Existing user-diagram / GeoGebra figure (1 intact asset(s)) |
| `p7_usaaao_nao_2015` | USAAAO NAO / Second Round | `T12` | Existing user-diagram / GeoGebra figure (1 intact asset(s)) |
| `p8_usaaao_nao_2015` | USAAAO NAO / Second Round | `T9` | Existing user-diagram / GeoGebra figure (2 intact asset(s)) |
| `p9_usaaao_nao_2015` | USAAAO NAO / Second Round | `T3` | Existing user-diagram / GeoGebra figure (1 intact asset(s)) |
| `p10_usaaao_nao_2015` | USAAAO NAO / Second Round | `T1` | Existing user-diagram / GeoGebra figure (2 intact asset(s)) |
| `p11_usaaao_nao_2015` | USAAAO NAO / Second Round | `T1` | Existing user-diagram / GeoGebra figure (2 intact asset(s)) |
| `p12_usaaao_nao_2015` | USAAAO NAO / Second Round | `T1` | Existing user-diagram / GeoGebra figure (2 intact asset(s)) |
| `p13_usaaao_nao_2015` | USAAAO NAO / Second Round | `T1` | Existing user-diagram / GeoGebra figure (2 intact asset(s)) |
| `p14_usaaao_nao_2015` | USAAAO NAO / Second Round | `T4` | Existing user-diagram / GeoGebra figure (2 intact asset(s)) |
| `q3_usaaao_2015` | USAAAO First Round | `T1` | Existing user-diagram / GeoGebra figure (1 intact asset(s)) |
| `q4_usaaao_2015` | USAAAO First Round | `O2` | Existing user-diagram / GeoGebra figure (2 intact asset(s)) |
| `q5_6_usaaao_2015` | USAAAO First Round | `T3` | Existing user-diagram / GeoGebra figure (2 intact asset(s)) |
| `q10_usaaao_2015` | USAAAO First Round | `T4` | Existing user-diagram / GeoGebra figure (1 intact asset(s)) |
| `q12_usaaao_2015` | USAAAO First Round | `T1` | Existing official exam figure / chart / photo (1 intact asset(s)) |
| `q17_usaaao_2015` | USAAAO First Round | `T12` | Existing user-diagram / GeoGebra figure (1 intact asset(s)) |
| `q20_usaaao_2015` | USAAAO First Round | `T2` | Existing user-diagram / GeoGebra figure (1 intact asset(s)) |
| `q22_usaaao_2015` | USAAAO First Round | `T9` | Existing user-diagram / GeoGebra figure (1 intact asset(s)) |
| `q23_usaaao_2015` | USAAAO First Round | `T1` | Existing user-diagram / GeoGebra figure (2 intact asset(s)) |
| `q24_usaaao_2015` | USAAAO First Round | `T9` | Existing user-diagram / GeoGebra figure (1 intact asset(s)) |
| `q25_usaaao_2015` | USAAAO First Round | `T1` | Existing user-diagram / GeoGebra figure (1 intact asset(s)) |
| `q26_usaaao_2015` | USAAAO First Round | `T1` | Existing user-diagram / GeoGebra figure (1 intact asset(s)) |
| `q29_usaaao_2015` | USAAAO First Round | `T9` | Existing user-diagram / GeoGebra figure (2 intact asset(s)) |
| `q30_usaaao_2015` | USAAAO First Round | `T3` | Existing user-diagram / GeoGebra figure (1 intact asset(s)) |
| `q3_usaaao_2015_practice` | USAAAO Practice Round | `T5` | Existing user-diagram / GeoGebra figure (1 intact asset(s)) |
| `q4_usaaao_2015_practice` | USAAAO Practice Round | `T1` | Existing user-diagram / GeoGebra figure (1 intact asset(s)) |
| `q8_usaaao_2015_practice` | USAAAO Practice Round | `T1` | Existing user-diagram / GeoGebra figure (2 intact asset(s)) |
| `q12_usaaao_2015_practice` | USAAAO Practice Round | `T3` | Existing user-diagram / GeoGebra figure (1 intact asset(s)) |
| `q13_usaaao_2015_practice` | USAAAO Practice Round | `T1` | Existing user-diagram / GeoGebra figure (2 intact asset(s)) |
| `q17_usaaao_2015_practice` | USAAAO Practice Round | `T4` | Existing user-diagram / GeoGebra figure (1 intact asset(s)) |
| `q18_usaaao_2015_practice` | USAAAO Practice Round | `T1` | Existing user-diagram / GeoGebra figure (1 intact asset(s)) |
| `q19_usaaao_2015_practice` | USAAAO Practice Round | `T4` | Existing user-diagram / GeoGebra figure (1 intact asset(s)) |
| `q20_usaaao_2015_practice` | USAAAO Practice Round | `T9` | Existing user-diagram / GeoGebra figure (1 intact asset(s)) |
| `p3_usaaao_nao_2014` | USAAAO NAO / Second Round | `T1` | Existing user-diagram / GeoGebra figure (1 intact asset(s)) |
| `p4_usaaao_nao_2014` | USAAAO NAO / Second Round | `T7` | Existing user-diagram / GeoGebra figure (1 intact asset(s)) |
| `p6_usaaao_nao_2014` | USAAAO NAO / Second Round | `T3` | Existing user-diagram / GeoGebra figure (1 intact asset(s)) |
| `p8_usaaao_nao_2014` | USAAAO NAO / Second Round | `T3` | Existing user-diagram / GeoGebra figure (1 intact asset(s)) |
| `p9_usaaao_nao_2014` | USAAAO NAO / Second Round | `T3` | Existing user-diagram / GeoGebra figure (1 intact asset(s)) |
| `p10_usaaao_nao_2014` | USAAAO NAO / Second Round | `O2` | Existing user-diagram / GeoGebra figure (1 intact asset(s)) |
| `p12_usaaao_nao_2014` | USAAAO NAO / Second Round | `T1` | Existing user-diagram / GeoGebra figure (1 intact asset(s)) |
| `p13_usaaao_nao_2014` | USAAAO NAO / Second Round | `T1` | Existing user-diagram / GeoGebra figure (1 intact asset(s)) |
| `p14_usaaao_nao_2014` | USAAAO NAO / Second Round | `T1` | Existing user-diagram / GeoGebra figure (1 intact asset(s)) |
| `p16_usaaao_nao_2014` | USAAAO NAO / Second Round | `T1` | Existing user-diagram / GeoGebra figure (1 intact asset(s)) |
| `p17_usaaao_nao_2014` | USAAAO NAO / Second Round | `T1` | Existing user-diagram / GeoGebra figure (2 intact asset(s)) |
| `p18_usaaao_nao_2014` | USAAAO NAO / Second Round | `T1` | Existing user-diagram / GeoGebra figure (1 intact asset(s)) |
| `p19_usaaao_nao_2014` | USAAAO NAO / Second Round | `T12` | Existing user-diagram / GeoGebra figure (1 intact asset(s)) |
| `potd_2026_10_19` | POTD | `T1` | Existing user-diagram / GeoGebra figure (1 intact asset(s)) |
| `potd_2026_10_20` | POTD | `T1` | Existing user-diagram / GeoGebra figure (2 intact asset(s)) |
| `potd_2026_10_21` | POTD | `T4` | Existing user-diagram / GeoGebra figure (2 intact asset(s)) |
| `potd_2026_10_22` | POTD | `T3` | Existing user-diagram / GeoGebra figure (2 intact asset(s)) |
| `potd_2026_10_23` | POTD | `T6` | Existing user-diagram / GeoGebra figure (1 intact asset(s)) |
| `potd_2026_10_24` | POTD | `T7` | Existing user-diagram / GeoGebra figure (1 intact asset(s)) |
| `potd_2026_10_25` | POTD | `T1` | Existing user-diagram / GeoGebra figure (2 intact asset(s)) |
| `potd_2026_10_26` | POTD | `T1` | Existing user-diagram / GeoGebra figure (2 intact asset(s)) |
| `potd_2026_10_27` | POTD | `T1` | Existing user-diagram / GeoGebra figure (2 intact asset(s)) |
| `potd_2026_10_29` | POTD | `T8` | Existing user-diagram / GeoGebra figure (2 intact asset(s)) |
| `potd_2026_10_30` | POTD | `T1` | Existing user-diagram / GeoGebra figure (2 intact asset(s)) |
| `potd_2026_10_31` | POTD | `T9` | Existing user-diagram / GeoGebra figure (2 intact asset(s)) |
| `potd_2026_11_01` | POTD | `T12` | Existing user-diagram / GeoGebra figure (2 intact asset(s)) |
| `potd_2026_11_02` | POTD | `T5` | Existing user-diagram / GeoGebra figure (1 intact asset(s)) |
| `potd_2026_11_03` | POTD | `T10` | Existing user-diagram / GeoGebra figure (1 intact asset(s)) |
| `potd_2026_11_04` | POTD | `T1` | Existing user-diagram / GeoGebra figure (2 intact asset(s)) |
| `potd_2026_11_05` | POTD | `T11` | Existing user-diagram / GeoGebra figure (1 intact asset(s)) |
| `potd_2026_11_06` | POTD | `T6` | Existing user-diagram / GeoGebra figure (2 intact asset(s)) |
| `potd_2026_11_07` | POTD | `T3` | Existing user-diagram / GeoGebra figure (2 intact asset(s)) |
| `potd_2026_11_08` | POTD | `T8` | Existing user-diagram / GeoGebra figure (2 intact asset(s)) |
| `potd_2026_11_09` | POTD | `T8` | Existing user-diagram / GeoGebra figure (2 intact asset(s)) |
| `potd_2026_11_10` | POTD | `T2 & T11` | Existing user-diagram / GeoGebra figure (2 intact asset(s)) |
| `potd_2026_11_11` | POTD | `T9 & T2` | Existing user-diagram / GeoGebra figure (2 intact asset(s)) |
| `potd_2026_11_12` | POTD | `T4 & T7` | Existing user-diagram / GeoGebra figure (1 intact asset(s)) |
| `potd_2026_11_13` | POTD | `T11 & T12` | Existing user-diagram / GeoGebra figure (1 intact asset(s)) |
| `potd_2026_11_14` | POTD | `T8 & T12` | Existing user-diagram / GeoGebra figure (1 intact asset(s)) |
| `potd_2026_11_15` | POTD | `T2 & T5` | Existing user-diagram / GeoGebra figure (2 intact asset(s)) |
| `potd_2026_11_16` | POTD | `T4 & T5` | Existing user-diagram / GeoGebra figure (1 intact asset(s)) |
| `potd_2026_11_17` | POTD | `T6 & T12` | Existing user-diagram / GeoGebra figure (1 intact asset(s)) |
| `potd_2026_11_18` | POTD | `T2 & T11` | Existing user-diagram / GeoGebra figure (1 intact asset(s)) |
| `potd_2026_11_19` | POTD | `T5 & T8` | Existing user-diagram / GeoGebra figure (1 intact asset(s)) |
| `potd_2026_11_20` | POTD | `T5 & T7` | Existing user-diagram / GeoGebra figure (1 intact asset(s)) |
| `potd_2026_11_21` | POTD | `T8 & T11` | Existing user-diagram / GeoGebra figure (2 intact asset(s)) |
| `potd_2026_11_22` | POTD | `T5` | Existing user-diagram / GeoGebra figure (1 intact asset(s)) |
| `potd_2026_11_23` | POTD | `T10` | Existing user-diagram / GeoGebra figure (2 intact asset(s)) |
| `potd_2026_11_24` | POTD | `D1` | Existing user-diagram / GeoGebra figure (1 intact asset(s)) |
| `potd_2026_11_25` | POTD | `O1` | Existing user-diagram / GeoGebra figure (2 intact asset(s)) |
| `potd_2026_11_26` | POTD | `T3 & T9` | Existing user-diagram / GeoGebra figure (1 intact asset(s)) |
| `potd_2026_11_27` | POTD | `O2` | Existing user-diagram / GeoGebra figure (2 intact asset(s)) |
| `potd_2026_11_28` | POTD | `D2` | Existing user-diagram / GeoGebra figure (2 intact asset(s)) |
| `potd_2026_11_29` | POTD | `T12 & T7` | Existing user-diagram / GeoGebra figure (1 intact asset(s)) |
| `potd_2026_11_30` | POTD | `T6 & T11` | Existing user-diagram / GeoGebra figure (1 intact asset(s)) |
| `potd_2026_12_01` | POTD | `T2` | Existing user-diagram / GeoGebra figure (1 intact asset(s)) |
| `potd_2026_12_02` | POTD | `O1` | Existing user-diagram / GeoGebra figure (2 intact asset(s)) |
| `potd_2026_12_03` | POTD | `D1` | Existing user-diagram / GeoGebra figure (1 intact asset(s)) |
| `potd_2026_12_04` | POTD | `T1 & T9` | Existing user-diagram / GeoGebra figure (2 intact asset(s)) |
| `potd_2026_12_05` | POTD | `O2` | Existing user-diagram / GeoGebra figure (1 intact asset(s)) |
| `potd_2026_12_06` | POTD | `D2` | Existing user-diagram / GeoGebra figure (1 intact asset(s)) |
| `potd_2026_12_07` | POTD | `T1` | Existing user-diagram / GeoGebra figure (2 intact asset(s)) |
| `potd_2026_12_08` | POTD | `T4` | Existing user-diagram / GeoGebra figure (1 intact asset(s)) |
| `potd_2026_12_09` | POTD | `T12` | Existing user-diagram / GeoGebra figure (1 intact asset(s)) |
| `potd_2026_12_10` | POTD | `T2` | Existing user-diagram / GeoGebra figure (2 intact asset(s)) |
| `potd_2026_12_11` | POTD | `T2 & T4` | Existing user-diagram / GeoGebra figure (1 intact asset(s)) |
| `potd_2026_12_12` | POTD | `T4` | Existing user-diagram / GeoGebra figure (2 intact asset(s)) |
| `potd_2026_12_13` | POTD | `T8` | Existing user-diagram / GeoGebra figure (1 intact asset(s)) |
| `potd_2026_12_14` | POTD | `T3` | Existing user-diagram / GeoGebra figure (2 intact asset(s)) |
| `potd_2026_12_15` | POTD | `T6` | Existing user-diagram / GeoGebra figure (1 intact asset(s)) |
| `potd_2026_12_16` | POTD | `T9` | Existing user-diagram / GeoGebra figure (1 intact asset(s)) |
| `potd_2026_12_17` | POTD | `T10` | Existing user-diagram / GeoGebra figure (1 intact asset(s)) |
| `potd_2026_12_18` | POTD | `T5` | Existing user-diagram / GeoGebra figure (1 intact asset(s)) |
| `potd_2026_12_19` | POTD | `T1` | Existing user-diagram / GeoGebra figure (2 intact asset(s)) |
| `potd_2026_12_20` | POTD | `T11` | Existing user-diagram / GeoGebra figure (1 intact asset(s)) |
| `potd_2026_12_21` | POTD | `T4` | Existing user-diagram / GeoGebra figure (1 intact asset(s)) |
| `potd_2026_12_22` | POTD | `T2` | Existing user-diagram / GeoGebra figure (2 intact asset(s)) |
| `potd_2026_12_23` | POTD | `T7` | Existing user-diagram / GeoGebra figure (1 intact asset(s)) |
| `potd_2026_12_24` | POTD | `T8` | Existing user-diagram / GeoGebra figure (2 intact asset(s)) |
| `potd_2026_12_25` | POTD | `T9` | Existing user-diagram / GeoGebra figure (1 intact asset(s)) |
| `potd_2026_12_26` | POTD | `D1` | Existing user-diagram / GeoGebra figure (1 intact asset(s)) |
| `potd_2026_12_27` | POTD | `T12` | Existing user-diagram / GeoGebra figure (1 intact asset(s)) |
| `potd_2026_12_28` | POTD | `T3` | Existing user-diagram / GeoGebra figure (2 intact asset(s)) |
| `potd_2026_12_29` | POTD | `T6` | Existing user-diagram / GeoGebra figure (2 intact asset(s)) |
| `potd_2026_12_30` | POTD | `T1` | Existing user-diagram / GeoGebra figure (2 intact asset(s)) |
| `potd_2026_12_31` | POTD | `T4` | Existing user-diagram / GeoGebra figure (1 intact asset(s)) |
| `potd_2027_01_01` | POTD | `T2` | Existing user-diagram / GeoGebra figure (2 intact asset(s)) |
| `potd_2027_01_02` | POTD | `T8` | Existing user-diagram / GeoGebra figure (1 intact asset(s)) |
| `potd_2027_01_03` | POTD | `T11` | Existing user-diagram / GeoGebra figure (2 intact asset(s)) |
| `potd_2027_01_04` | POTD | `T9` | Existing user-diagram / GeoGebra figure (2 intact asset(s)) |
| `potd_2027_01_05` | POTD | `T7` | Existing user-diagram / GeoGebra figure (2 intact asset(s)) |
| `potd_2027_01_06` | POTD | `T10` | Existing user-diagram / GeoGebra figure (2 intact asset(s)) |
| `potd_2027_01_07` | POTD | `T1` | Existing user-diagram / GeoGebra figure (2 intact asset(s)) |
| `potd_2027_01_08` | POTD | `T4` | Existing user-diagram / GeoGebra figure (2 intact asset(s)) |
| `potd_2027_01_09` | POTD | `T8 & T12` | Existing user-diagram / GeoGebra figure (2 intact asset(s)) |
| `potd_2027_01_10` | POTD | `T12` | Existing user-diagram / GeoGebra figure (2 intact asset(s)) |
| `potd_2027_01_11` | POTD | `T3` | Existing user-diagram / GeoGebra figure (2 intact asset(s)) |
| `potd_2027_01_12` | POTD | `T6` | Existing user-diagram / GeoGebra figure (2 intact asset(s)) |
| `potd_2027_01_13` | POTD | `T2` | Existing user-diagram / GeoGebra figure (2 intact asset(s)) |
| `potd_2027_01_14` | POTD | `T5` | Existing user-diagram / GeoGebra figure (2 intact asset(s)) |
| `potw_2026_w1` | POTW | `T1` | Existing user-diagram / GeoGebra figure (2 intact asset(s)) |
| `potw_2026_w2` | POTW | `T1` | Existing user-diagram / GeoGebra figure (2 intact asset(s)) |
| `potw_2026_w3` | POTW | `T1` | Existing user-diagram / GeoGebra figure (2 intact asset(s)) |
| `potw_2026_w4` | POTW | `T9` | Existing user-diagram / GeoGebra figure (2 intact asset(s)) |
| `potw_2026_w5` | POTW | `T1 & T9` | Existing user-diagram / GeoGebra figure (2 intact asset(s)) |
| `potw_2026_w6` | POTW | `T8` | Existing user-diagram / GeoGebra figure (2 intact asset(s)) |
| `potw_2026_w7` | POTW | `T11 & T12` | Existing user-diagram / GeoGebra figure (2 intact asset(s)) |
| `potw_2026_w8` | POTW | `T7` | Existing user-diagram / GeoGebra figure (2 intact asset(s)) |
| `potw_2026_w9` | POTW | `T12` | Existing user-diagram / GeoGebra figure (1 intact asset(s)) |
| `potw_2026_w10` | POTW | `T10` | Existing user-diagram / GeoGebra figure (2 intact asset(s)) |
| `potw_2026_w11` | POTW | `T3` | Existing user-diagram / GeoGebra figure (2 intact asset(s)) |
| `potw_2027_w12` | POTW | `T6` | Existing user-diagram / GeoGebra figure (2 intact asset(s)) |
| `potm_2026_m1` | POTM | `T5 & T7` | Existing user-diagram / GeoGebra figure (2 intact asset(s)) |
| `potm_2026_m2` | POTM | `T1 & T2` | Existing user-diagram / GeoGebra figure (2 intact asset(s)) |

</details>

<details>
<summary><strong>Bucket B — Geometric / Physical Schematic SVGs Needed (0 problems)</strong></summary>

| `uniqueId` | Collection | Module | Classification Basis |
|---|---|---|---|

</details>

<details>
<summary><strong>Bucket C — Quantitative Plot SVGs Needed (0 problems)</strong></summary>

| `uniqueId` | Collection | Module | Classification Basis |
|---|---|---|---|

</details>

<details>
<summary><strong>Bucket D — Pure Text / Definition MCQs (Skip) (158 problems)</strong></summary>

| `uniqueId` | Collection | Module | Classification Basis |
|---|---|---|---|
| `q2_usaaao_2026` | USAAAO First Round | `T1` | Pure text / conceptual / factual MCQ (diagram adds zero pedagogical value) |
| `q7_usaaao_2026` | USAAAO First Round | `T8` | Pure text / conceptual / factual MCQ (diagram adds zero pedagogical value) |
| `q15_usaaao_2026` | USAAAO First Round | `T1` | Pure text / conceptual / factual MCQ (diagram adds zero pedagogical value) |
| `q18_usaaao_2026` | USAAAO First Round | `T12` | Pure text / conceptual / factual MCQ (diagram adds zero pedagogical value) |
| `q20_usaaao_2026` | USAAAO First Round | `T7` | Pure text / conceptual / factual MCQ (diagram adds zero pedagogical value) |
| `q30_usaaao_2026` | USAAAO First Round | `T11` | Pure text / conceptual / factual MCQ (diagram adds zero pedagogical value) |
| `q9_usaaao_2025` | USAAAO First Round | `T7` | Pure text / conceptual / factual MCQ (diagram adds zero pedagogical value) |
| `q19_usaaao_2025` | USAAAO First Round | `T1` | Pure text / conceptual / factual MCQ (diagram adds zero pedagogical value) |
| `q23_usaaao_2025` | USAAAO First Round | `T2` | Pure text / conceptual / factual MCQ (diagram adds zero pedagogical value) |
| `q24_usaaao_2025` | USAAAO First Round | `T5` | Pure text / conceptual / factual MCQ (diagram adds zero pedagogical value) |
| `q27_usaaao_2025` | USAAAO First Round | `T12` | Pure text / conceptual / factual MCQ (diagram adds zero pedagogical value) |
| `q28_usaaao_2025` | USAAAO First Round | `T1` | Pure text / conceptual / factual MCQ (diagram adds zero pedagogical value) |
| `q29_usaaao_2025` | USAAAO First Round | `T9` | Pure text / conceptual / factual MCQ (diagram adds zero pedagogical value) |
| `q30_usaaao_2025` | USAAAO First Round | `T3` | Pure text / conceptual / factual MCQ (diagram adds zero pedagogical value) |
| `q2_usaaao_2024` | USAAAO First Round | `T4` | Pure text / conceptual / factual MCQ (diagram adds zero pedagogical value) |
| `q5_usaaao_2024` | USAAAO First Round | `T8` | Pure text / conceptual / factual MCQ (diagram adds zero pedagogical value) |
| `q21_usaaao_2024` | USAAAO First Round | `T12` | Pure text / conceptual / factual MCQ (diagram adds zero pedagogical value) |
| `q22_usaaao_2024` | USAAAO First Round | `T5` | Pure text / conceptual / factual MCQ (diagram adds zero pedagogical value) |
| `q24_usaaao_2024` | USAAAO First Round | `T10` | Pure text / conceptual / factual MCQ (diagram adds zero pedagogical value) |
| `q25_usaaao_2024` | USAAAO First Round | `T12` | Pure text / conceptual / factual MCQ (diagram adds zero pedagogical value) |
| `q27_usaaao_2024` | USAAAO First Round | `T12` | Pure text / conceptual / factual MCQ (diagram adds zero pedagogical value) |
| `q1_usaaao_2023` | USAAAO First Round | `T1` | Pure text / conceptual / factual MCQ (diagram adds zero pedagogical value) |
| `q3_usaaao_2023` | USAAAO First Round | `T9` | Pure text / conceptual / factual MCQ (diagram adds zero pedagogical value) |
| `q4_usaaao_2023` | USAAAO First Round | `T2` | Pure text / conceptual / factual MCQ (diagram adds zero pedagogical value) |
| `q5_usaaao_2023` | USAAAO First Round | `T4` | Pure text / conceptual / factual MCQ (diagram adds zero pedagogical value) |
| `q6_usaaao_2023` | USAAAO First Round | `T8` | Pure text / conceptual / factual MCQ (diagram adds zero pedagogical value) |
| `q7_usaaao_2023` | USAAAO First Round | `T6` | Pure text / conceptual / factual MCQ (diagram adds zero pedagogical value) |
| `q11_usaaao_2023` | USAAAO First Round | `T7` | Pure text / conceptual / factual MCQ (diagram adds zero pedagogical value) |
| `q14_usaaao_2023` | USAAAO First Round | `T7` | Pure text / conceptual / factual MCQ (diagram adds zero pedagogical value) |
| `q20_usaaao_2023` | USAAAO First Round | `T2` | Pure text / conceptual / factual MCQ (diagram adds zero pedagogical value) |
| `q27_usaaao_2023` | USAAAO First Round | `T12` | Pure text / conceptual / factual MCQ (diagram adds zero pedagogical value) |
| `q8_usaaao_2022` | USAAAO First Round | `T9` | Pure text / conceptual / factual MCQ (diagram adds zero pedagogical value) |
| `q10_usaaao_2022` | USAAAO First Round | `T9` | Pure text / conceptual / factual MCQ (diagram adds zero pedagogical value) |
| `q13_usaaao_2022` | USAAAO First Round | `T1` | Pure text / conceptual / factual MCQ (diagram adds zero pedagogical value) |
| `q15_usaaao_2022` | USAAAO First Round | `T7` | Pure text / conceptual / factual MCQ (diagram adds zero pedagogical value) |
| `q19_usaaao_2022` | USAAAO First Round | `T3` | Pure text / conceptual / factual MCQ (diagram adds zero pedagogical value) |
| `q23_usaaao_2022` | USAAAO First Round | `T9` | Pure text / conceptual / factual MCQ (diagram adds zero pedagogical value) |
| `q27_usaaao_2022` | USAAAO First Round | `T3` | Pure text / conceptual / factual MCQ (diagram adds zero pedagogical value) |
| `q29_usaaao_2022` | USAAAO First Round | `T12` | Pure text / conceptual / factual MCQ (diagram adds zero pedagogical value) |
| `q1_usaaao_2021` | USAAAO First Round | `O1` | Pure text / conceptual / factual MCQ (diagram adds zero pedagogical value) |
| `q2_usaaao_2021` | USAAAO First Round | `T4` | Pure text / conceptual / factual MCQ (diagram adds zero pedagogical value) |
| `q4_usaaao_2021` | USAAAO First Round | `T2` | Pure text / conceptual / factual MCQ (diagram adds zero pedagogical value) |
| `q5_usaaao_2021` | USAAAO First Round | `T9` | Pure text / conceptual / factual MCQ (diagram adds zero pedagogical value) |
| `q6_usaaao_2021` | USAAAO First Round | `T12` | Pure text / conceptual / factual MCQ (diagram adds zero pedagogical value) |
| `q8_usaaao_2021` | USAAAO First Round | `T10` | Pure text / conceptual / factual MCQ (diagram adds zero pedagogical value) |
| `q13_usaaao_2021` | USAAAO First Round | `T3` | Pure text / conceptual / factual MCQ (diagram adds zero pedagogical value) |
| `q17_usaaao_2021` | USAAAO First Round | `T7` | Pure text / conceptual / factual MCQ (diagram adds zero pedagogical value) |
| `q19_usaaao_2021` | USAAAO First Round | `T9` | Pure text / conceptual / factual MCQ (diagram adds zero pedagogical value) |
| `q20_usaaao_2021` | USAAAO First Round | `T5` | Pure text / conceptual / factual MCQ (diagram adds zero pedagogical value) |
| `q24_usaaao_2021` | USAAAO First Round | `T2` | Pure text / conceptual / factual MCQ (diagram adds zero pedagogical value) |
| `q25_usaaao_2021` | USAAAO First Round | `T1` | Pure text / conceptual / factual MCQ (diagram adds zero pedagogical value) |
| `q26_usaaao_2021` | USAAAO First Round | `T12` | Pure text / conceptual / factual MCQ (diagram adds zero pedagogical value) |
| `q28_usaaao_2021` | USAAAO First Round | `T5` | Pure text / conceptual / factual MCQ (diagram adds zero pedagogical value) |
| `q29_usaaao_2021` | USAAAO First Round | `T12` | Pure text / conceptual / factual MCQ (diagram adds zero pedagogical value) |
| `q4_usaaao_2020` | USAAAO First Round | `T7` | Pure text / conceptual / factual MCQ (diagram adds zero pedagogical value) |
| `q9_usaaao_2020` | USAAAO First Round | `T5` | Pure text / conceptual / factual MCQ (diagram adds zero pedagogical value) |
| `q10_usaaao_2020` | USAAAO First Round | `T1` | Pure text / conceptual / factual MCQ (diagram adds zero pedagogical value) |
| `q11_usaaao_2020` | USAAAO First Round | `T9` | Pure text / conceptual / factual MCQ (diagram adds zero pedagogical value) |
| `q13_usaaao_2020` | USAAAO First Round | `T4` | Pure text / conceptual / factual MCQ (diagram adds zero pedagogical value) |
| `q14_usaaao_2020` | USAAAO First Round | `T5` | Pure text / conceptual / factual MCQ (diagram adds zero pedagogical value) |
| `q15_usaaao_2020` | USAAAO First Round | `T7` | Pure text / conceptual / factual MCQ (diagram adds zero pedagogical value) |
| `q20_usaaao_2020` | USAAAO First Round | `T7` | Pure text / conceptual / factual MCQ (diagram adds zero pedagogical value) |
| `q21_usaaao_2020` | USAAAO First Round | `T6` | Pure text / conceptual / factual MCQ (diagram adds zero pedagogical value) |
| `q22_usaaao_2020` | USAAAO First Round | `T12` | Pure text / conceptual / factual MCQ (diagram adds zero pedagogical value) |
| `q26_usaaao_2020` | USAAAO First Round | `T12` | Pure text / conceptual / factual MCQ (diagram adds zero pedagogical value) |
| `q28_usaaao_2020` | USAAAO First Round | `T6` | Pure text / conceptual / factual MCQ (diagram adds zero pedagogical value) |
| `q1_usaaao_2019` | USAAAO First Round | `T10` | Pure text / conceptual / factual MCQ (diagram adds zero pedagogical value) |
| `q2_usaaao_2019` | USAAAO First Round | `T10` | Pure text / conceptual / factual MCQ (diagram adds zero pedagogical value) |
| `q14_usaaao_2019` | USAAAO First Round | `T5` | Pure text / conceptual / factual MCQ (diagram adds zero pedagogical value) |
| `q15_usaaao_2019` | USAAAO First Round | `T7` | Pure text / conceptual / factual MCQ (diagram adds zero pedagogical value) |
| `q16_usaaao_2019` | USAAAO First Round | `T8` | Pure text / conceptual / factual MCQ (diagram adds zero pedagogical value) |
| `q20_usaaao_2019` | USAAAO First Round | `T4` | Pure text / conceptual / factual MCQ (diagram adds zero pedagogical value) |
| `q21_usaaao_2019` | USAAAO First Round | `T12` | Pure text / conceptual / factual MCQ (diagram adds zero pedagogical value) |
| `q23_usaaao_2019` | USAAAO First Round | `O1` | Pure text / conceptual / factual MCQ (diagram adds zero pedagogical value) |
| `q25_usaaao_2019` | USAAAO First Round | `T4` | Pure text / conceptual / factual MCQ (diagram adds zero pedagogical value) |
| `q27_usaaao_2019` | USAAAO First Round | `T4` | Pure text / conceptual / factual MCQ (diagram adds zero pedagogical value) |
| `q30_usaaao_2019` | USAAAO First Round | `T1` | Pure text / conceptual / factual MCQ (diagram adds zero pedagogical value) |
| `q2_usaaao_2018` | USAAAO First Round | `T2` | Pure text / conceptual / factual MCQ (diagram adds zero pedagogical value) |
| `q8_usaaao_2018` | USAAAO First Round | `T5` | Pure text / conceptual / factual MCQ (diagram adds zero pedagogical value) |
| `q9_usaaao_2018` | USAAAO First Round | `T5` | Pure text / conceptual / factual MCQ (diagram adds zero pedagogical value) |
| `q11_usaaao_2018` | USAAAO First Round | `T9` | Pure text / conceptual / factual MCQ (diagram adds zero pedagogical value) |
| `q12_usaaao_2018` | USAAAO First Round | `T9` | Pure text / conceptual / factual MCQ (diagram adds zero pedagogical value) |
| `q13_usaaao_2018` | USAAAO First Round | `T4` | Pure text / conceptual / factual MCQ (diagram adds zero pedagogical value) |
| `q15_usaaao_2018` | USAAAO First Round | `T7` | Pure text / conceptual / factual MCQ (diagram adds zero pedagogical value) |
| `q16_usaaao_2018` | USAAAO First Round | `T7` | Pure text / conceptual / factual MCQ (diagram adds zero pedagogical value) |
| `q18_usaaao_2018` | USAAAO First Round | `T5` | Pure text / conceptual / factual MCQ (diagram adds zero pedagogical value) |
| `q19_usaaao_2018` | USAAAO First Round | `T5` | Pure text / conceptual / factual MCQ (diagram adds zero pedagogical value) |
| `q20_usaaao_2018` | USAAAO First Round | `T8` | Pure text / conceptual / factual MCQ (diagram adds zero pedagogical value) |
| `q22_usaaao_2018` | USAAAO First Round | `T9` | Pure text / conceptual / factual MCQ (diagram adds zero pedagogical value) |
| `q23_usaaao_2018` | USAAAO First Round | `T9` | Pure text / conceptual / factual MCQ (diagram adds zero pedagogical value) |
| `q25_usaaao_2018` | USAAAO First Round | `O1` | Pure text / conceptual / factual MCQ (diagram adds zero pedagogical value) |
| `q26_usaaao_2018` | USAAAO First Round | `T10` | Pure text / conceptual / factual MCQ (diagram adds zero pedagogical value) |
| `q27_usaaao_2018` | USAAAO First Round | `T10` | Pure text / conceptual / factual MCQ (diagram adds zero pedagogical value) |
| `q29_usaaao_2018` | USAAAO First Round | `T3` | Pure text / conceptual / factual MCQ (diagram adds zero pedagogical value) |
| `q30_usaaao_2018` | USAAAO First Round | `T4` | Pure text / conceptual / factual MCQ (diagram adds zero pedagogical value) |
| `q1_usaaao_2017` | USAAAO First Round | `T8` | Pure text / conceptual / factual MCQ (diagram adds zero pedagogical value) |
| `q17_usaaao_2017` | USAAAO First Round | `T7` | Pure text / conceptual / factual MCQ (diagram adds zero pedagogical value) |
| `q18_usaaao_2017` | USAAAO First Round | `T7` | Pure text / conceptual / factual MCQ (diagram adds zero pedagogical value) |
| `q23_usaaao_2017` | USAAAO First Round | `T12` | Pure text / conceptual / factual MCQ (diagram adds zero pedagogical value) |
| `q24_usaaao_2017` | USAAAO First Round | `T12` | Pure text / conceptual / factual MCQ (diagram adds zero pedagogical value) |
| `q26_usaaao_2017` | USAAAO First Round | `T3` | Pure text / conceptual / factual MCQ (diagram adds zero pedagogical value) |
| `q27_usaaao_2017` | USAAAO First Round | `T3` | Pure text / conceptual / factual MCQ (diagram adds zero pedagogical value) |
| `q29_usaaao_2017` | USAAAO First Round | `O1` | Pure text / conceptual / factual MCQ (diagram adds zero pedagogical value) |
| `q31_usaaao_2017` | USAAAO First Round | `O1` | Pure text / conceptual / factual MCQ (diagram adds zero pedagogical value) |
| `q1_usaaao_2016` | USAAAO First Round | `T4` | Pure text / conceptual / factual MCQ (diagram adds zero pedagogical value) |
| `q6_usaaao_2016` | USAAAO First Round | `T10` | Pure text / conceptual / factual MCQ (diagram adds zero pedagogical value) |
| `q9_usaaao_2016` | USAAAO First Round | `T1` | Pure text / conceptual / factual MCQ (diagram adds zero pedagogical value) |
| `q13_usaaao_2016` | USAAAO First Round | `T1` | Pure text / conceptual / factual MCQ (diagram adds zero pedagogical value) |
| `q16_usaaao_2016` | USAAAO First Round | `T4` | Pure text / conceptual / factual MCQ (diagram adds zero pedagogical value) |
| `q18_usaaao_2016` | USAAAO First Round | `T2` | Pure text / conceptual / factual MCQ (diagram adds zero pedagogical value) |
| `q19_usaaao_2016` | USAAAO First Round | `T4` | Pure text / conceptual / factual MCQ (diagram adds zero pedagogical value) |
| `q20_usaaao_2016` | USAAAO First Round | `T12` | Pure text / conceptual / factual MCQ (diagram adds zero pedagogical value) |
| `q21_usaaao_2016` | USAAAO First Round | `T4` | Pure text / conceptual / factual MCQ (diagram adds zero pedagogical value) |
| `q22_usaaao_2016` | USAAAO First Round | `T9` | Pure text / conceptual / factual MCQ (diagram adds zero pedagogical value) |
| `q23_usaaao_2016` | USAAAO First Round | `O1` | Pure text / conceptual / factual MCQ (diagram adds zero pedagogical value) |
| `q24_usaaao_2016` | USAAAO First Round | `O1` | Pure text / conceptual / factual MCQ (diagram adds zero pedagogical value) |
| `q25_usaaao_2016` | USAAAO First Round | `O1` | Pure text / conceptual / factual MCQ (diagram adds zero pedagogical value) |
| `q26_usaaao_2016` | USAAAO First Round | `O1` | Pure text / conceptual / factual MCQ (diagram adds zero pedagogical value) |
| `q27_usaaao_2016` | USAAAO First Round | `O1` | Pure text / conceptual / factual MCQ (diagram adds zero pedagogical value) |
| `q28_usaaao_2016` | USAAAO First Round | `O1` | Pure text / conceptual / factual MCQ (diagram adds zero pedagogical value) |
| `q29_usaaao_2016` | USAAAO First Round | `O1` | Pure text / conceptual / factual MCQ (diagram adds zero pedagogical value) |
| `q30_31_usaaao_2016` | USAAAO First Round | `O1` | Pure text / conceptual / factual MCQ (diagram adds zero pedagogical value) |
| `q32_usaaao_2016` | USAAAO First Round | `O1` | Pure text / conceptual / factual MCQ (diagram adds zero pedagogical value) |
| `q33_usaaao_2016` | USAAAO First Round | `O1` | Pure text / conceptual / factual MCQ (diagram adds zero pedagogical value) |
| `q34_usaaao_2016` | USAAAO First Round | `O1` | Pure text / conceptual / factual MCQ (diagram adds zero pedagogical value) |
| `q1_usaaao_2015` | USAAAO First Round | `O1` | Pure text / conceptual / factual MCQ (diagram adds zero pedagogical value) |
| `q2_usaaao_2015` | USAAAO First Round | `T1` | Pure text / conceptual / factual MCQ (diagram adds zero pedagogical value) |
| `q7_usaaao_2015` | USAAAO First Round | `T1` | Pure text / conceptual / factual MCQ (diagram adds zero pedagogical value) |
| `q8_usaaao_2015` | USAAAO First Round | `T9` | Pure text / conceptual / factual MCQ (diagram adds zero pedagogical value) |
| `q9_usaaao_2015` | USAAAO First Round | `T10` | Pure text / conceptual / factual MCQ (diagram adds zero pedagogical value) |
| `q11_usaaao_2015` | USAAAO First Round | `T2` | Pure text / conceptual / factual MCQ (diagram adds zero pedagogical value) |
| `q13_usaaao_2015` | USAAAO First Round | `T1` | Pure text / conceptual / factual MCQ (diagram adds zero pedagogical value) |
| `q14_usaaao_2015` | USAAAO First Round | `T5` | Pure text / conceptual / factual MCQ (diagram adds zero pedagogical value) |
| `q15_usaaao_2015` | USAAAO First Round | `T4` | Pure text / conceptual / factual MCQ (diagram adds zero pedagogical value) |
| `q16_usaaao_2015` | USAAAO First Round | `T4` | Pure text / conceptual / factual MCQ (diagram adds zero pedagogical value) |
| `q18_usaaao_2015` | USAAAO First Round | `T12` | Pure text / conceptual / factual MCQ (diagram adds zero pedagogical value) |
| `q19_usaaao_2015` | USAAAO First Round | `T5` | Pure text / conceptual / factual MCQ (diagram adds zero pedagogical value) |
| `q21_usaaao_2015` | USAAAO First Round | `T5` | Pure text / conceptual / factual MCQ (diagram adds zero pedagogical value) |
| `q27_usaaao_2015` | USAAAO First Round | `T1` | Pure text / conceptual / factual MCQ (diagram adds zero pedagogical value) |
| `q28_usaaao_2015` | USAAAO First Round | `T1` | Pure text / conceptual / factual MCQ (diagram adds zero pedagogical value) |
| `q1_usaaao_2015_practice` | USAAAO Practice Round | `T12` | Pure text / conceptual / factual MCQ (diagram adds zero pedagogical value) |
| `q2_usaaao_2015_practice` | USAAAO Practice Round | `T4` | Pure text / conceptual / factual MCQ (diagram adds zero pedagogical value) |
| `q5_usaaao_2015_practice` | USAAAO Practice Round | `T1` | Pure text / conceptual / factual MCQ (diagram adds zero pedagogical value) |
| `q6_usaaao_2015_practice` | USAAAO Practice Round | `T8` | Pure text / conceptual / factual MCQ (diagram adds zero pedagogical value) |
| `q7_usaaao_2015_practice` | USAAAO Practice Round | `T1` | Pure text / conceptual / factual MCQ (diagram adds zero pedagogical value) |
| `q9_usaaao_2015_practice` | USAAAO Practice Round | `T9` | Pure text / conceptual / factual MCQ (diagram adds zero pedagogical value) |
| `q10_usaaao_2015_practice` | USAAAO Practice Round | `T1` | Pure text / conceptual / factual MCQ (diagram adds zero pedagogical value) |
| `q11_usaaao_2015_practice` | USAAAO Practice Round | `T8` | Pure text / conceptual / factual MCQ (diagram adds zero pedagogical value) |
| `q14_usaaao_2015_practice` | USAAAO Practice Round | `T12` | Pure text / conceptual / factual MCQ (diagram adds zero pedagogical value) |
| `q15_usaaao_2015_practice` | USAAAO Practice Round | `O1` | Pure text / conceptual / factual MCQ (diagram adds zero pedagogical value) |
| `q16_usaaao_2015_practice` | USAAAO Practice Round | `T4` | Pure text / conceptual / factual MCQ (diagram adds zero pedagogical value) |
| `p1_usaaao_nao_2014` | USAAAO NAO / Second Round | `O1` | Pure text / conceptual / factual MCQ (diagram adds zero pedagogical value) |
| `p2_usaaao_nao_2014` | USAAAO NAO / Second Round | `O1` | Pure text / conceptual / factual MCQ (diagram adds zero pedagogical value) |
| `p5_usaaao_nao_2014` | USAAAO NAO / Second Round | `T9` | Pure text / conceptual / factual MCQ (diagram adds zero pedagogical value) |
| `p7_usaaao_nao_2014` | USAAAO NAO / Second Round | `T9` | Pure text / conceptual / factual MCQ (diagram adds zero pedagogical value) |
| `p11_usaaao_nao_2014` | USAAAO NAO / Second Round | `T4` | Pure text / conceptual / factual MCQ (diagram adds zero pedagogical value) |
| `p15_usaaao_nao_2014` | USAAAO NAO / Second Round | `T5` | Pure text / conceptual / factual MCQ (diagram adds zero pedagogical value) |
| `potd_2026_10_28` | POTD | `T2` | Pure text / conceptual / factual MCQ (diagram adds zero pedagogical value) |

</details>
