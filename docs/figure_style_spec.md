# GeoGebra-Faithful Vector Figure Style Specification (`docs/figure_style_spec.md`)

> Derived empirically from all 26 existing hand-made GeoGebra `user-diagram` figures in `assets/img/USAAAO_2018..2026/` (`docs/figure_style_refs/` is currently absent; `scripts/figures/ggb_engine.py` also includes a `.ggb` ZIP/`geogebra.xml` parser if source `.ggb` files are added later).

---

## 1. Canvas & Layout Grammar

| Property | `theme="ggb_match"` (Default — 1:1 Site Parity) | `theme="observatory_dark"` (Optional Dark Theme) |
|---|---|---|
| Canvas background | `#FFFFFF` (pure white, matching 24/26 reference JPEGs) | `#11131A` (deep space card surface) |
| Standard `viewBox` | `960 × 560` (aspect `1.71`; range `1.45–2.20` per layout) | Same (`960 × 560`) |
| Safe outer margins | `36–48 px` on all sides (zero clipped strokes or labels) | Same |
| Standard 2-column textbook layout | Geometric figure in left `62–68%`; key equations / legend stacked cleanly in right `30–35%` (`_sol.svg` only; `_desc.svg` omits derivation equations so nothing is spoiled) | Same |
| File size budget | `3–20 KB` self-contained SVG (no external `<image>` or CDN font dependencies) | Same |

---

## 2. Exact Color Palette (Measured from Reference JPEGs)

| Semantic Role | `ggb_match` Hex | Measured Reference Example(s) | `observatory_dark` Hex |
|---|---|---|---|
| Primary ink / orbits / axes | `#333333` (`#181818` bold) | `Q04_2025`, `Q05_2025`, `Q10_2026`, `Q01_2025` | `#E8ECF5` |
| Muted / auxiliary construction | `#7A7A7A` (`#888888`) | `Q04_2025` apsidal axis, `Q12_2023` auxiliary circle | `#7E8AA2` |
| Gridlines (plot mode) | `#DCDCDC` (major), `#EFEFEF` (minor) | `Q11-12_2025` Desmos/GeoGebra grid | `#23293A` / `#1A1F2E` |
| Reference plane / Earth fill | `#BDBDBD` (`opacity: 0.72`) | `Q26_2025` ecliptic disk, `Q10_2026` Earth | `#2B3348` (`opacity: 0.65`) |
| Accent 1 — Crimson / Velocity / Primary curve | `#C63636` (deep `#A00018`) | `Q26_2025` Orbit A, `Q01_2026` $\vec{v}(t)$, `Q05_2025` $l$ | `#FF6B6B` |
| Accent 2 — Cobalt Blue / Force / Normal / Secondary curve | `#1D63B8` (`#2E6DB4`) | `Q26_2025` Orbit B, `Q10_2026` $\vec{F}_g$, `Q01_2026` $\hat{n}$ | `#35E6FF` |
| Accent 3 — Teal-Green / Focal chord / Accel | `#2E7D6B` (`#4A7C72`) | `Q05_2025` $r'$, `Q01_2026` $\vec{a}(t)$, `Q16_2024` orbit | `#2BE38A` |
| Accent 4 — Emerald Fill / Swept Sector | stroke `#1B9E29`, fill `#5CE068` (`opacity: 0.36`) | `Q12_2023` $r > \frac{5}{2}r_{\min}$ sector | stroke `#2BE38A`, fill `#2BE38A` (`opacity: 0.20`) |
| Accent 5 — Solar Gold / Star Disc | stroke `#E0B000`, fill `#FFE066` (`opacity: 0.55`) | `Q26_2023` Sun, `Q16_2024` Sun, `Q07_2022` Sun | stroke `#FFCF5C`, fill `#FFCF5C` (`opacity: 0.35`) |
| Accent 6 — Violet / Observer / Alternate Branch | `#8E3EC4` (`#6050D0`) | `Q06_2024` DDP ellipse axis, `Q19_2023` observer | `#B39CD0` |
| Accent 7 — Rust / Highlight Arc | `#B55012` | `Q07_2022` transit path | `#FFA94D` |

---

## 3. Stroke Weights, Dash Patterns & Geometric Primitives

All measurements normalized to a `960 px` wide `viewBox`:

| Primitive | Stroke Width (`px`) | Dash Array / Geometry | Notes |
|---|---|---|---|
| Primary orbit / conic / curve | `2.3` | solid (`stroke-linecap: round; stroke-linejoin: round`) | `2.8` for foreground 3D orbits (`Q26_2025`) |
| Auxiliary / construction line | `1.6` | solid or dashed `7,5` | Axis lines, projections, asymptotes |
| Dotted orbit / transfer ellipse | `2.1` | dotted `2.4,3.8` (`stroke-linecap: round`) | Matches `Q04_2025`, `Q10_2026`, `Q01_2026` |
| Back-hemisphere 3D arc (`sphere3d`) | `1.9` | dashed `6,5` (`opacity: 0.72`) | Automatic depth-split at $z = 0$ horizon |
| Vector shaft (`vector()`) | `2.2` | solid; slender GeoGebra triangle tip (`L = 11.5 px`, `half-W = 3.5 px`, notch `1.8 px`) | Tip terminates *strictly* at target `(x2, y2)` |
| Point dot (`point()`) | border `1.1` | filled circle `r = 4.2 px` (`r = 5.2 px` for primary body center; hollow uses `#FFFFFF` fill + `1.8 px` stroke) | Matches `F1, F2, O, C, P` dots in `Q04/Q05_2025` |
| Angle arc (`angle_arc()`) | `1.4` | radius `26–38 px`, sector fill `opacity: 0.18`, optional micro-arrow (`L = 6.5 px`) | Matches $E$ in `Q12_2023` & $\omega t$ in `Q01_2026` |
| Right-angle square (`right_angle()`) | `1.3` | `14 × 14 px` square, neutral fill `#DCDCDC` (`opacity: 0.45`), optional `90°` label | Matches `Q05_2025` & `Q21_2023` |

---

## 4. Typography & Math Rendering

- **Plain English Annotations (`label(..., math=False)`):**
  - Font stack: `'Helvetica Neue', 'Liberation Sans', 'DejaVu Sans', Arial, sans-serif`
  - Size: `13.5–15 px` (titles/panel headings `15.5–17 px`, plot tick labels `12 px`)
  - Halo: optional `paint-order: stroke; stroke: <canvas_bg>; stroke-width: 3.5px` when a label sits near a curve so strokes never slice through letters.
- **Math Symbols & Equations (`label(..., math=True)` / `formula()`):**
  - Font stack: `'STIX Two Math', 'Latin Modern Math', 'Cambria Math', 'Liberation Serif', 'DejaVu Serif', 'Times New Roman', Georgia, serif`
  - Italic variables (`font-style="italic"`), upright roman operators/digits/subscripts (`sin`, `cos`, `min`, `max`, `trans`, `tot`, `0–9`), Greek Unicode glyphs (`α β γ δ ε θ κ λ μ ν π ρ σ τ φ χ ψ ω Δ Θ Λ Ω ⊙ ⊕ ∞ ± × · ≈ ≤ ≥ →`), `<tspan>` subscripts/superscripts (`font-size: 72%`, baseline shifts `dy`), crisp vector over-arrows (`\vec{v}`), unit hats (`\hat{n}`), stacked horizontal-bar fractions, and SVG radical paths (`√`) with exact vinculum bars.
- **Collision Avoidance:**
  - Every placed label registers its estimated bounding box `(x0, y0, x1, y1)` in the canvas registry; `point()` and `label()` automatically test 8 compass candidate offsets (`NE, E, SE, N, S, NW, W, SW`) to pick the nearest collision-free position inside safe `viewBox` margins.
