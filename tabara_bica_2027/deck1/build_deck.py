#!/usr/bin/env python3
"""
Builds tabara_bica_2027/deck1/deck1.html — Editorial-Grade 16:9 Lecture Deck (20 slides)
for Tabăra Națională „Marin Dacian Bica” 2027 (Juniori J2).

Visual system: Swiss Editorial × Quanta Magazine × ESO Keynote.
All mathematical curves, equal-area Kepler sectors, tangent triangles, and synodic angles
are computed analytically from first principles.
"""

import math
import os
from pathlib import Path

OUT_HTML = Path(__file__).parent / "deck1.html"


# ==============================================================================
# 1. EXACT ANALYTICAL INLINE SVGs (QUANTA / TUFTE EDITORIAL PRECISION)
# ==============================================================================

def svg_conics_family() -> str:
    """
    SVG #1 (Slide 3): Exact confocal conics e = 0, 0.6, 1.0, 1.4 sharing
    focus F and perihelion distance q, opening toward the right.
    Every label leader line terminates analytically on its exact curve point.
    """
    W, H = 1040, 680
    fx, fy = 235.0, 340.0
    q = 102.0  # common perihelion distance in px

    def conic_xy(e: float, t: float):
        r = q * (1.0 + e) / (1.0 + e * math.cos(t))
        return (fx - r * math.cos(t), fy - r * math.sin(t))

    def conic_path(e: float, t_min: float, t_max: float, steps: int = 360, closed: bool = False) -> str:
        pts = []
        for i in range(steps + 1):
            t = t_min + (t_max - t_min) * i / steps
            denom = 1.0 + e * math.cos(t)
            if denom <= 0.04:
                continue
            x, y = conic_xy(e, t)
            if -40 <= x <= W + 40 and -40 <= y <= H + 40:
                pts.append((x, y))
        if not pts:
            return ""
        d = f"M {pts[0][0]:.2f},{pts[0][1]:.2f} " + " ".join(f"L {x:.2f},{y:.2f}" for x, y in pts[1:])
        if closed:
            d += " Z"
        return d

    def clipped_open(e: float, x_max: float = 985.0, y_pad: float = 28.0) -> str:
        t_asym = math.acos(-1.0 / e) if e > 1.0 else math.pi
        t_lim = t_asym - 0.02
        pts = []
        steps = 600
        for i in range(steps + 1):
            t = -t_lim + 2.0 * t_lim * i / steps
            denom = 1.0 + e * math.cos(t)
            if denom <= 1e-4:
                continue
            x, y = conic_xy(e, t)
            if x <= x_max and y_pad <= y <= H - y_pad:
                pts.append((x, y))
        return f"M {pts[0][0]:.2f},{pts[0][1]:.2f} " + " ".join(f"L {x:.2f},{y:.2f}" for x, y in pts[1:])

    p_circ = conic_path(0.0, 0, 2 * math.pi, 240, closed=True)
    p_ell = conic_path(0.60, 0, 2 * math.pi, 360, closed=True)
    p_par = clipped_open(1.0, x_max=985.0, y_pad=28.0)
    p_hyp = clipped_open(1.4, x_max=985.0, y_pad=24.0)

    # Exact analytical anchor points on upper branches (t > 0 => y < fy)
    ell_pt = conic_xy(0.60, math.radians(146))   # upper-right of ellipse
    par_pt = conic_xy(1.00, math.radians(104))   # upper branch of parabola
    hyp_pt = conic_xy(1.40, math.radians(82))    # upper branch of hyperbola

    px_peri = fx - q

    return f'''<svg viewBox="0 0 {W} {H}" width="100%" height="100%" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Secțiunile conice cu focar comun">
  <!-- Subtle architectural axis -->
  <line x1="42" y1="{fy}" x2="995" y2="{fy}" stroke="#D8D4CA" stroke-width="1.2"/>
  <line x1="{fx}" y1="30" x2="{fx}" y2="{H-30}" stroke="#D8D4CA" stroke-width="1" stroke-dasharray="4 5"/>

  <!-- Filled subtle tints for closed orbits -->
  <path d="{p_ell}" fill="rgba(27, 77, 255, 0.045)" stroke="none"/>
  <path d="{p_circ}" fill="rgba(18, 20, 23, 0.035)" stroke="none"/>

  <!-- Conic curves -->
  <path d="{p_hyp}" fill="none" stroke="#D9480F" stroke-width="2.5" stroke-linecap="round"/>
  <path d="{p_par}" fill="none" stroke="#525866" stroke-width="2.3" stroke-dasharray="9 6" stroke-linecap="round"/>
  <path d="{p_ell}" fill="none" stroke="#1B4DFF" stroke-width="2.7" stroke-linecap="round"/>
  <path d="{p_circ}" fill="none" stroke="#121417" stroke-width="2.2" stroke-linecap="round"/>

  <!-- Common perihelion point P -->
  <circle cx="{px_peri:.1f}" cy="{fy}" r="5.5" fill="#F6F4EF" stroke="#121417" stroke-width="2.2"/>
  <text x="{px_peri - 14:.1f}" y="{fy - 14:.1f}" text-anchor="end" font-family="Inter, sans-serif" font-size="17" font-weight="600" fill="#121417">Periheliu</text>
  <text x="{px_peri - 14:.1f}" y="{fy + 22:.1f}" text-anchor="end" font-family="JetBrains Mono, monospace" font-size="14" fill="#525866">rₚ comun</text>

  <!-- Common Focus F (Sun) -->
  <circle cx="{fx}" cy="{fy}" r="14" fill="rgba(217, 72, 15, 0.15)"/>
  <circle cx="{fx}" cy="{fy}" r="7.5" fill="#D9480F"/>
  <text x="{fx + 14}" y="{fy - 13}" font-family="Inter, sans-serif" font-size="18" font-weight="700" fill="#D9480F">F</text>
  <text x="{fx}" y="{fy + 30}" text-anchor="middle" font-family="Inter, sans-serif" font-size="14" font-weight="500" fill="#525866" stroke="#F6F4EF" stroke-width="4" paint-order="stroke">Soare (focar)</text>

  <!-- Analytically anchored curve labels (zero overlap!) -->
  <!-- Circle -->
  <text x="{fx + 12}" y="{fy - q - 14:.1f}" font-family="JetBrains Mono, monospace" font-size="16" font-weight="600" fill="#121417">e = 0</text>
  <text x="{fx + 72}" y="{fy - q - 14:.1f}" font-family="Inter, sans-serif" font-size="16" font-weight="500" fill="#525866">Cerc</text>

  <!-- Ellipse -->
  <circle cx="{ell_pt[0]:.1f}" cy="{ell_pt[1]:.1f}" r="4" fill="#1B4DFF"/>
  <line x1="{ell_pt[0]:.1f}" y1="{ell_pt[1]:.1f}" x2="{ell_pt[0] + 54:.1f}" y2="{ell_pt[1] - 32:.1f}" stroke="#1B4DFF" stroke-width="1.4"/>
  <text x="{ell_pt[0] + 62:.1f}" y="{ell_pt[1] - 34:.1f}" font-family="JetBrains Mono, monospace" font-size="17" font-weight="600" fill="#1B4DFF">e = 0,6</text>
  <text x="{ell_pt[0] + 62:.1f}" y="{ell_pt[1] - 12:.1f}" font-family="Inter, sans-serif" font-size="16" font-weight="500" fill="#1B4DFF">Elipsă</text>

  <!-- Parabola -->
  <circle cx="{par_pt[0]:.1f}" cy="{par_pt[1]:.1f}" r="4" fill="#525866"/>
  <line x1="{par_pt[0]:.1f}" y1="{par_pt[1]:.1f}" x2="{par_pt[0] + 56:.1f}" y2="{par_pt[1] - 24:.1f}" stroke="#525866" stroke-width="1.4"/>
  <text x="{par_pt[0] + 64:.1f}" y="{par_pt[1] - 20:.1f}" font-family="JetBrains Mono, monospace" font-size="17" font-weight="600" fill="#525866">e = 1</text>
  <text x="{par_pt[0] + 126:.1f}" y="{par_pt[1] - 20:.1f}" font-family="Inter, sans-serif" font-size="16" font-weight="500" fill="#525866">Parabolă</text>

  <!-- Hyperbola -->
  <circle cx="{hyp_pt[0]:.1f}" cy="{hyp_pt[1]:.1f}" r="4" fill="#D9480F"/>
  <line x1="{hyp_pt[0]:.1f}" y1="{hyp_pt[1]:.1f}" x2="{hyp_pt[0] - 42:.1f}" y2="{hyp_pt[1] - 16:.1f}" stroke="#D9480F" stroke-width="1.4"/>
  <text x="{hyp_pt[0] - 50:.1f}" y="{hyp_pt[1] - 22:.1f}" text-anchor="end" font-family="JetBrains Mono, monospace" font-size="17" font-weight="600" fill="#D9480F">e = 1,4</text>
  <text x="{hyp_pt[0] - 50:.1f}" y="{hyp_pt[1] + 0:.1f}" text-anchor="end" font-family="Inter, sans-serif" font-size="16" font-weight="500" fill="#D9480F">Hiperbolă</text>

  <!-- Quiet bottom caption inside plot -->
  <text x="985" y="652" text-anchor="end" font-family="Inter, sans-serif" font-size="15" fill="#525866">Orbite închise (e &lt; 1) vs. traiectorii deschise (e ≥ 1)</text>
</svg>'''


def svg_ellipse_anatomy() -> str:
    """
    SVG #2 (Slide 4): Exact ellipse with e = 0.65, Sun strictly at focus F1.
    Dimension brackets for a (above) and r_p / r_a (below the bottom edge) sit
    strictly OUTSIDE the blue curve with zero text-line intersections.
    """
    W, H = 1744, 530
    cx, cy = 872.0, 242.0
    e = 0.65
    a = 248.0
    b = a * math.sqrt(1.0 - e**2)   # 188.45 px
    c = a * e                       # 161.20 px
    f1x = cx - c
    f2x = cx + c
    px_left = cx - a
    px_right = cx + a

    t_pl = math.radians(-46)
    plx = cx + a * math.cos(t_pl)
    ply = cy + b * math.sin(t_pl)

    y_dim_top = cy - b - 28.0       # ~25.5
    y_dim_bot = cy + b + 36.0       # ~466.5 (completely OUTSIDE the ellipse!)

    return f'''<svg viewBox="0 0 {W} {H}" width="100%" height="100%" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Anatomia geometrică a elipsei">
  <!-- Architectural axes -->
  <line x1="{px_left - 84:.1f}" y1="{cy}" x2="{px_right + 84:.1f}" y2="{cy}" stroke="#C9C4B8" stroke-width="1.3"/>
  <line x1="{cx}" y1="{cy - b - 36:.1f}" x2="{cx}" y2="{cy + b + 20:.1f}" stroke="#C9C4B8" stroke-width="1.3" stroke-dasharray="5 5"/>

  <!-- Ellipse fill & outline -->
  <ellipse cx="{cx}" cy="{cy}" rx="{a:.2f}" ry="{b:.2f}" fill="rgba(27, 77, 255, 0.04)" stroke="#1B4DFF" stroke-width="3"/>

  <!-- Radius vectors from F1 & F2 to Planet -->
  <line x1="{f1x:.2f}" y1="{cy}" x2="{plx:.2f}" y2="{ply:.2f}" stroke="#525866" stroke-width="1.4" stroke-dasharray="4 4"/>
  <line x1="{f2x:.2f}" y1="{cy}" x2="{plx:.2f}" y2="{ply:.2f}" stroke="#C9C4B8" stroke-width="1.2" stroke-dasharray="4 4"/>

  <!-- Semi-minor axis b vertical callout -->
  <line x1="{cx}" y1="{cy}" x2="{cx}" y2="{cy - b:.2f}" stroke="#121417" stroke-width="2.4"/>
  <line x1="{cx - 7}" y1="{cy - b:.2f}" x2="{cx + 7}" y2="{cy - b:.2f}" stroke="#121417" stroke-width="2"/>
  <text x="{cx - 18}" y="{cy - b/2 + 6:.1f}" text-anchor="end" font-family="Instrument Serif, serif" font-style="italic" font-size="30" fill="#121417">b</text>

  <!-- Semi-major axis a top callout (from O to A) -->
  <line x1="{cx}" y1="{y_dim_top:.1f}" x2="{px_right:.1f}" y2="{y_dim_top:.1f}" stroke="#121417" stroke-width="1.8"/>
  <line x1="{cx}" y1="{y_dim_top - 8:.1f}" x2="{cx}" y2="{y_dim_top + 8:.1f}" stroke="#121417" stroke-width="1.8"/>
  <line x1="{px_right:.1f}" y1="{y_dim_top + 8:.1f}" x2="{px_right:.1f}" y2="{cy - 10:.1f}" stroke="#C9C4B8" stroke-width="1.1" stroke-dasharray="3 4"/>
  <line x1="{px_right:.1f}" y1="{y_dim_top - 8:.1f}" x2="{px_right:.1f}" y2="{y_dim_top + 8:.1f}" stroke="#121417" stroke-width="1.8"/>
  <rect x="{(cx + px_right)/2 - 22:.1f}" y="{y_dim_top - 16:.1f}" width="44" height="28" fill="#F6F4EF"/>
  <text x="{(cx + px_right)/2:.1f}" y="{y_dim_top + 7:.1f}" text-anchor="middle" font-family="Instrument Serif, serif" font-style="italic" font-size="30" fill="#121417">a</text>

  <!-- Focal distance c = ae callout (above axis between F1 and O) -->
  <line x1="{f1x:.1f}" y1="{cy - 44:.1f}" x2="{cx:.1f}" y2="{cy - 44:.1f}" stroke="#525866" stroke-width="1.6"/>
  <line x1="{f1x:.1f}" y1="{cy - 51:.1f}" x2="{f1x:.1f}" y2="{cy - 16:.1f}" stroke="#525866" stroke-width="1.1" stroke-dasharray="3 3"/>
  <line x1="{f1x:.1f}" y1="{cy - 51:.1f}" x2="{f1x:.1f}" y2="{cy - 37:.1f}" stroke="#525866" stroke-width="1.6"/>
  <line x1="{cx:.1f}" y1="{cy - 51:.1f}" x2="{cx:.1f}" y2="{cy - 37:.1f}" stroke="#525866" stroke-width="1.6"/>
  <rect x="{(f1x + cx)/2 - 42:.1f}" y="{cy - 62:.1f}" width="84" height="26" fill="#F6F4EF"/>
  <text x="{(f1x + cx)/2:.1f}" y="{cy - 41:.1f}" text-anchor="middle" font-family="Inter, sans-serif" font-size="18" font-weight="600" fill="#525866">c = a · e</text>

  <!-- Vertical extension lines down to clean external dimension bar below ellipse -->
  <line x1="{px_left:.1f}" y1="{cy + 12}" x2="{px_left:.1f}" y2="{y_dim_bot + 7}" stroke="#D9480F" stroke-width="1.2" stroke-dasharray="3 4" opacity="0.55"/>
  <line x1="{f1x:.1f}" y1="{cy + 46}" x2="{f1x:.1f}" y2="{y_dim_bot + 7}" stroke="#525866" stroke-width="1.2" stroke-dasharray="3 4" opacity="0.55"/>
  <line x1="{px_right:.1f}" y1="{cy + 12}" x2="{px_right:.1f}" y2="{y_dim_bot + 7}" stroke="#1B4DFF" stroke-width="1.2" stroke-dasharray="3 4" opacity="0.55"/>

  <!-- Perihelion r_p bracket (completely outside below ellipse) -->
  <line x1="{px_left:.1f}" y1="{y_dim_bot:.1f}" x2="{f1x - 4:.1f}" y2="{y_dim_bot:.1f}" stroke="#D9480F" stroke-width="2.4"/>
  <line x1="{px_left:.1f}" y1="{y_dim_bot - 7:.1f}" x2="{px_left:.1f}" y2="{y_dim_bot + 7:.1f}" stroke="#D9480F" stroke-width="2.4"/>
  <line x1="{f1x - 4:.1f}" y1="{y_dim_bot - 7:.1f}" x2="{f1x - 4:.1f}" y2="{y_dim_bot + 7:.1f}" stroke="#D9480F" stroke-width="2.4"/>
  <text x="{(px_left + f1x)/2:.1f}" y="{y_dim_bot + 34:.1f}" text-anchor="middle" font-family="Inter, sans-serif" font-size="20" font-weight="700" fill="#D9480F">rₚ = a(1 − e)</text>

  <!-- Aphelion r_a bracket (completely outside below ellipse) -->
  <line x1="{f1x + 4:.1f}" y1="{y_dim_bot:.1f}" x2="{px_right:.1f}" y2="{y_dim_bot:.1f}" stroke="#1B4DFF" stroke-width="2.4"/>
  <line x1="{f1x + 4:.1f}" y1="{y_dim_bot - 7:.1f}" x2="{f1x + 4:.1f}" y2="{y_dim_bot + 7:.1f}" stroke="#1B4DFF" stroke-width="2.4"/>
  <line x1="{px_right:.1f}" y1="{y_dim_bot - 7:.1f}" x2="{px_right:.1f}" y2="{y_dim_bot + 7:.1f}" stroke="#1B4DFF" stroke-width="2.4"/>
  <text x="{(f1x + px_right)/2:.1f}" y="{y_dim_bot + 34:.1f}" text-anchor="middle" font-family="Inter, sans-serif" font-size="20" font-weight="700" fill="#1B4DFF">rₐ = a(1 + e)</text>

  <!-- Sun at F1 -->
  <circle cx="{f1x:.2f}" cy="{cy}" r="18" fill="rgba(217, 72, 15, 0.16)"/>
  <circle cx="{f1x:.2f}" cy="{cy}" r="9.5" fill="#D9480F"/>
  <text x="{f1x:.2f}" y="{cy + 36}" text-anchor="middle" font-family="Inter, sans-serif" font-size="17" font-weight="700" fill="#D9480F">F₁ (Soare)</text>

  <!-- Center O -->
  <circle cx="{cx}" cy="{cy}" r="4.5" fill="#121417"/>
  <text x="{cx + 12}" y="{cy + 24}" font-family="Inter, sans-serif" font-size="17" font-weight="600" fill="#121417">O</text>

  <!-- Empty Focus F2 -->
  <circle cx="{f2x:.2f}" cy="{cy}" r="6" fill="#F6F4EF" stroke="#525866" stroke-width="2"/>
  <text x="{f2x:.2f}" y="{cy + 34}" text-anchor="middle" font-family="Inter, sans-serif" font-size="16" font-weight="500" fill="#525866">F₂ (focar gol)</text>

  <!-- Perihelion & Aphelion endpoints -->
  <circle cx="{px_left:.2f}" cy="{cy}" r="6.5" fill="#D9480F"/>
  <text x="{px_left - 20:.1f}" y="{cy - 10}" text-anchor="end" font-family="Inter, sans-serif" font-size="21" font-weight="700" fill="#D9480F">Periheliu</text>
  <text x="{px_left - 20:.1f}" y="{cy + 16}" text-anchor="end" font-family="Inter, sans-serif" font-size="16" fill="#525866">cel mai aproape de Soare</text>

  <circle cx="{px_right:.2f}" cy="{cy}" r="6.5" fill="#1B4DFF"/>
  <text x="{px_right + 20:.1f}" y="{cy - 10}" text-anchor="start" font-family="Inter, sans-serif" font-size="21" font-weight="700" fill="#1B4DFF">Afeliu</text>
  <text x="{px_right + 20:.1f}" y="{cy + 16}" text-anchor="start" font-family="Inter, sans-serif" font-size="16" fill="#525866">cel mai departe de Soare</text>

  <!-- Planet dot on orbit -->
  <circle cx="{plx:.2f}" cy="{ply:.2f}" r="7.5" fill="#121417"/>
  <text x="{plx + 16:.1f}" y="{ply - 10:.1f}" font-family="Inter, sans-serif" font-size="17" font-weight="600" fill="#121417">Planetă</text>

  <!-- Subtle eccentricity annotation -->
  <text x="1690" y="34" text-anchor="end" font-family="JetBrains Mono, monospace" font-size="15" fill="#525866">Elipsă exactă · e = 0,65</text>
</svg>'''


def svg_kepler_equal_areas() -> str:
    """
    SVG #3 (Slide 5): Mathematically exact Kepler II equal-area sectors (e = 0.60)
    solved via Newton-Raphson on Kepler's equation M = E - e*sin(E).
    """
    W, H = 960, 720
    cx, cy = 490.0, 355.0
    e = 0.60
    a = 330.0
    b = a * math.sqrt(1.0 - e**2)  # 264.0 px
    c = a * e                      # 198.0 px
    f1x, f1y = cx - c, cy

    def solve_E(M_target: float) -> float:
        E = M_target
        for _ in range(40):
            E -= (E - e * math.sin(E) - M_target) / (1.0 - e * math.cos(E))
        return E

    def pt(E: float):
        return (cx - a * math.cos(E), cy + b * math.sin(E))

    dM = 0.52
    Ep = solve_E(dM / 2.0)
    Ea1 = solve_E(math.pi - dM / 2.0)
    Ea2 = solve_E(math.pi + dM / 2.0)

    def sector_path(E_start: float, E_end: float, n: int = 80) -> str:
        pts = [pt(E_start + (E_end - E_start) * i / n) for i in range(n + 1)]
        d = f"M {f1x:.2f},{f1y:.2f} L {pts[0][0]:.2f},{pts[0][1]:.2f} "
        d += " ".join(f"L {x:.2f},{y:.2f}" for x, y in pts[1:])
        d += " Z"
        return d

    sec_p = sector_path(-Ep, Ep, 90)
    sec_a = sector_path(Ea1, Ea2, 50)

    px_p, py_p = pt(0.0)
    px_a, py_a = pt(math.pi)
    vp_len = 160.0
    va_len = 40.0

    return f'''<svg viewBox="0 0 {W} {H}" width="100%" height="100%" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Legea a II-a a lui Kepler: arii egale în timpi egali">
  <defs>
    <marker id="arr-verm" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="#D9480F"/>
    </marker>
    <marker id="arr-cob" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="#1B4DFF"/>
    </marker>
  </defs>

  <!-- Subtle major axis -->
  <line x1="95" y1="{cy}" x2="885" y2="{cy}" stroke="#D8D4CA" stroke-width="1.2" stroke-dasharray="5 5"/>

  <!-- Equal-area sectors -->
  <path d="{sec_p}" fill="rgba(217, 72, 15, 0.17)" stroke="#D9480F" stroke-width="2"/>
  <path d="{sec_a}" fill="rgba(27, 77, 255, 0.15)" stroke="#1B4DFF" stroke-width="2"/>

  <!-- Full orbit ellipse -->
  <ellipse cx="{cx}" cy="{cy}" rx="{a:.1f}" ry="{b:.1f}" fill="none" stroke="#121417" stroke-width="2.5"/>

  <!-- Sun at left focus F1 -->
  <circle cx="{f1x:.1f}" cy="{f1y:.1f}" r="20" fill="rgba(217, 72, 15, 0.16)"/>
  <circle cx="{f1x:.1f}" cy="{f1y:.1f}" r="10.5" fill="#D9480F"/>
  <text x="{f1x + 16:.1f}" y="{f1y - 16:.1f}" font-family="Inter, sans-serif" font-size="18" font-weight="700" fill="#D9480F">Soare (F₁)</text>

  <!-- Planet at perihelion + exact 4x velocity arrow -->
  <line x1="{px_p:.1f}" y1="{py_p:.1f}" x2="{px_p:.1f}" y2="{py_p + vp_len:.1f}" stroke="#D9480F" stroke-width="3.2" marker-end="url(#arr-verm)"/>
  <circle cx="{px_p:.1f}" cy="{py_p:.1f}" r="7.5" fill="#D9480F"/>
  <text x="{px_p - 16:.1f}" y="{py_p - 14:.1f}" text-anchor="end" font-family="Inter, sans-serif" font-size="19" font-weight="700" fill="#D9480F">Periheliu</text>
  <text x="{px_p - 16:.1f}" y="{py_p + 10:.1f}" text-anchor="end" font-family="JetBrains Mono, monospace" font-size="15" fill="#525866">rₚ minim</text>
  <text x="{px_p - 16:.1f}" y="{py_p + 98:.1f}" text-anchor="end" font-family="Inter, sans-serif" font-size="21" font-weight="700" fill="#D9480F">vₚ</text>
  <text x="{px_p - 16:.1f}" y="{py_p + 122:.1f}" text-anchor="end" font-family="Inter, sans-serif" font-size="15" fill="#525866">4× mai rapidă</text>

  <!-- Planet at aphelion + exact 1x velocity arrow -->
  <line x1="{px_a:.1f}" y1="{py_a:.1f}" x2="{px_a:.1f}" y2="{py_a - va_len:.1f}" stroke="#1B4DFF" stroke-width="3.2" marker-end="url(#arr-cob)"/>
  <circle cx="{px_a:.1f}" cy="{py_a:.1f}" r="7.5" fill="#1B4DFF"/>
  <text x="{px_a + 16:.1f}" y="{py_a + 24:.1f}" text-anchor="start" font-family="Inter, sans-serif" font-size="19" font-weight="700" fill="#1B4DFF">Afeliu</text>
  <text x="{px_a + 16:.1f}" y="{py_a + 48:.1f}" text-anchor="start" font-family="JetBrains Mono, monospace" font-size="15" fill="#525866">rₐ maxim</text>
  <text x="{px_a + 18:.1f}" y="{py_a - 24:.1f}" text-anchor="start" font-family="Inter, sans-serif" font-size="21" font-weight="700" fill="#1B4DFF">vₐ</text>

  <!-- Sector area callouts -->
  <text x="{(f1x + px_p)/2 + 4:.1f}" y="{cy - 44:.1f}" text-anchor="middle" font-family="Inter, sans-serif" font-size="20" font-weight="700" fill="#D9480F">ΔA₁</text>
  <text x="{(f1x + px_a)/2 + 82:.1f}" y="{cy - 6:.1f}" text-anchor="middle" font-family="Inter, sans-serif" font-size="20" font-weight="700" fill="#1B4DFF">ΔA₂</text>

  <!-- Clean non-colliding top-left header and bottom-left technical note -->
  <text x="16" y="42" font-family="Inter, sans-serif" font-size="19" font-weight="600" fill="#121417">ΔA₁ = ΔA₂ în același interval Δt</text>
  <text x="16" y="694" font-family="JetBrains Mono, monospace" font-size="14" fill="#525866">Calcul exact (ec. lui Kepler, e = 0,60 ⇒ vₚ / vₐ = 4)</text>

  <!-- CCW direction arrow on top of ellipse -->
  <path d="M 526,91 A 330,264 0 0,0 454,92" fill="none" stroke="#525866" stroke-width="1.8" marker-end="url(#arr-cob)"/>
  <text x="490" y="70" text-anchor="middle" font-family="Inter, sans-serif" font-size="14" fill="#525866">sens prograd</text>
</svg>'''


def svg_configurations_inferior() -> str:
    """
    SVG #4A (Slide 12 Left): Exact inferior planet configurations —
    zero text-line overlaps, exact 90° tangent right triangle.
    """
    W, H = 800, 560
    sx, sy = 400.0, 265.0
    R_earth = 225.0
    r_inf = 148.0

    ex, ey = sx, sy + R_earth
    sin_eps = r_inf / R_earth
    eps_rad = math.asin(sin_eps)
    dy_p = (r_inf * r_inf) / R_earth
    dx_p = r_inf * math.sqrt(1.0 - sin_eps**2)
    pL_x, pL_y = sx - dx_p, sy + dy_p
    pR_x, pR_y = sx + dx_p, sy + dy_p

    def right_angle_box(px, py, ux, uy, vx, vy, sz=13.0):
        p1 = (px + ux * sz, py + uy * sz)
        p2 = (px + (ux + vx) * sz, py + (uy + vy) * sz)
        p3 = (px + vx * sz, py + vy * sz)
        return f"M {p1[0]:.1f},{p1[1]:.1f} L {p2[0]:.1f},{p2[1]:.1f} L {p3[0]:.1f},{p3[1]:.1f}"

    uL_x, uL_y = (sx - pL_x) / r_inf, (sy - pL_y) / r_inf
    d_ep = math.hypot(ex - pL_x, ey - pL_y)
    vL_x, vL_y = (ex - pL_x) / d_ep, (ey - pL_y) / d_ep
    ra_L = right_angle_box(pL_x, pL_y, uL_x, uL_y, vL_x, vL_y, 13.0)

    arc_r = 56.0
    a1x, a1y = ex, ey - arc_r
    a2x, a2y = ex - arc_r * math.sin(eps_rad), ey - arc_r * math.cos(eps_rad)

    return f'''<svg viewBox="0 0 {W} {H}" width="100%" height="100%" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Configurațiile unei planete interioare">
  <!-- Orbits -->
  <circle cx="{sx}" cy="{sy}" r="{R_earth}" fill="none" stroke="#C9C4B8" stroke-width="1.8" stroke-dasharray="6 5"/>
  <circle cx="{sx}" cy="{sy}" r="{r_inf}" fill="rgba(27, 77, 255, 0.035)" stroke="#1B4DFF" stroke-width="2.4"/>

  <!-- Sun-Earth axis & Conjunction line -->
  <line x1="{sx}" y1="{sy - r_inf - 22}" x2="{ex}" y2="{ey}" stroke="#525866" stroke-width="1.3" stroke-dasharray="4 4"/>

  <!-- Right triangle highlight on Left -->
  <polygon points="{sx},{sy} {pL_x:.1f},{pL_y:.1f} {ex},{ey}" fill="rgba(217, 72, 15, 0.08)" stroke="none"/>
  <line x1="{sx}" y1="{sy}" x2="{pL_x:.1f}" y2="{pL_y:.1f}" stroke="#D9480F" stroke-width="2.2"/>
  <line x1="{ex}" y1="{ey}" x2="{pL_x:.1f}" y2="{pL_y:.1f}" stroke="#D9480F" stroke-width="2.2"/>
  <path d="{ra_L}" fill="none" stroke="#D9480F" stroke-width="1.8"/>

  <!-- Faint symmetric tangent on Right -->
  <line x1="{ex}" y1="{ey}" x2="{pR_x:.1f}" y2="{pR_y:.1f}" stroke="#525866" stroke-width="1.3" stroke-dasharray="4 4"/>

  <!-- Angle arc ε_max cleanly labeled inside angle wedge -->
  <path d="M {a1x:.1f},{a1y:.1f} A {arc_r},{arc_r} 0 0,0 {a2x:.1f},{a2y:.1f}" fill="none" stroke="#D9480F" stroke-width="2.2"/>
  <text x="{ex - 28:.1f}" y="{ey - 64:.1f}" text-anchor="middle" font-family="Inter, sans-serif" font-size="18" font-weight="700" fill="#D9480F" stroke="#F6F4EF" stroke-width="4" paint-order="stroke">εₘₐₓ</text>

  <!-- Radius labels -->
  <text x="{(sx + pL_x)/2 - 8:.1f}" y="{(sy + pL_y)/2 - 12:.1f}" text-anchor="end" font-family="Instrument Serif, serif" font-style="italic" font-size="25" fill="#D9480F">r</text>
  <text x="{sx + 10:.1f}" y="{sy + 94:.1f}" font-family="Instrument Serif, serif" font-style="italic" font-size="24" fill="#525866">R</text>

  <!-- Sun -->
  <circle cx="{sx}" cy="{sy}" r="17" fill="rgba(217, 72, 15, 0.16)"/>
  <circle cx="{sx}" cy="{sy}" r="9" fill="#D9480F"/>
  <text x="{sx + 16}" y="{sy + 6}" font-family="Inter, sans-serif" font-size="16" font-weight="700" fill="#D9480F">Soare</text>

  <!-- Earth -->
  <circle cx="{ex}" cy="{ey}" r="8.5" fill="#1B4DFF"/>
  <text x="{ex}" y="{ey + 30}" text-anchor="middle" font-family="Inter, sans-serif" font-size="18" font-weight="700" fill="#1B4DFF">Pământ</text>

  <!-- Superior conjunction -->
  <circle cx="{sx}" cy="{sy - r_inf}" r="6" fill="#121417"/>
  <text x="{sx}" y="{sy - r_inf - 26}" text-anchor="middle" font-family="Inter, sans-serif" font-size="17" font-weight="600" fill="#121417">Conjuncție superioară</text>

  <!-- Inferior conjunction (clean cartographic halo so dashed line never cuts through text) -->
  <circle cx="{sx}" cy="{sy + r_inf}" r="6" fill="#121417"/>
  <text x="{sx + 14}" y="{sy + r_inf + 26}" text-anchor="start" font-family="Inter, sans-serif" font-size="16" font-weight="600" fill="#121417" stroke="#F6F4EF" stroke-width="5" paint-order="stroke">Conjuncție inferioară</text>

  <!-- Greatest Eastern Elongation (Left) -->
  <circle cx="{pL_x:.1f}" cy="{pL_y:.1f}" r="7" fill="#D9480F"/>
  <text x="{pL_x - 16:.1f}" y="{pL_y - 6:.1f}" text-anchor="end" font-family="Inter, sans-serif" font-size="17" font-weight="700" fill="#D9480F">Elongație maximă</text>
  <text x="{pL_x - 16:.1f}" y="{pL_y + 16:.1f}" text-anchor="end" font-family="Inter, sans-serif" font-size="15" fill="#525866">estică (seara) · 90°</text>

  <!-- Greatest Western Elongation (Right) -->
  <circle cx="{pR_x:.1f}" cy="{pR_y:.1f}" r="6" fill="#121417"/>
  <text x="{pR_x + 16:.1f}" y="{pR_y - 6:.1f}" text-anchor="start" font-family="Inter, sans-serif" font-size="17" font-weight="600" fill="#121417">Elongație maximă</text>
  <text x="{pR_x + 16:.1f}" y="{pR_y + 16:.1f}" text-anchor="start" font-family="Inter, sans-serif" font-size="15" fill="#525866">vestică (dimineața)</text>
</svg>'''


def svg_configurations_superior() -> str:
    """
    SVG #4B (Slide 12 Right): Exact superior planet configurations —
    Pământ label placed cleanly below-right of Earth dot in pure open space.
    """
    W, H = 800, 560
    sx, sy = 400.0, 265.0
    r_earth = 112.0
    R_sup = 225.0

    ex, ey = sx, sy + r_earth
    dx_q = math.sqrt(R_sup**2 - r_earth**2)
    qL_x, qL_y = sx - dx_q, ey
    qR_x, qR_y = sx + dx_q, ey

    opp_x, opp_y = sx, sy + R_sup
    conj_x, conj_y = sx, sy - R_sup

    return f'''<svg viewBox="0 0 {W} {H}" width="100%" height="100%" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Configurațiile unei planete exterioare">
  <!-- Orbits -->
  <circle cx="{sx}" cy="{sy}" r="{R_sup}" fill="rgba(18, 20, 23, 0.02)" stroke="#121417" stroke-width="2.4"/>
  <circle cx="{sx}" cy="{sy}" r="{r_earth}" fill="rgba(27, 77, 255, 0.04)" stroke="#1B4DFF" stroke-width="2"/>

  <!-- Conjunction - Opposition axis -->
  <line x1="{sx}" y1="{conj_y}" x2="{sx}" y2="{opp_y}" stroke="#525866" stroke-width="1.3" stroke-dasharray="4 4"/>

  <!-- Quadrature horizontal line through EARTH (exact 90° at Earth!) -->
  <line x1="{qL_x:.1f}" y1="{ey}" x2="{qR_x:.1f}" y2="{ey}" stroke="#1B4DFF" stroke-width="1.8" stroke-dasharray="5 4"/>
  <path d="M {ex - 13},{ey} L {ex - 13},{ey - 13} L {ex},{ey - 13}" fill="none" stroke="#1B4DFF" stroke-width="1.8"/>
  <path d="M {ex + 13},{ey} L {ex + 13},{ey - 13} L {ex},{ey - 13}" fill="none" stroke="#1B4DFF" stroke-width="1.8"/>

  <!-- Highlight Opposition distance segment -->
  <line x1="{ex}" y1="{ey}" x2="{opp_x}" y2="{opp_y}" stroke="#D9480F" stroke-width="3"/>

  <!-- Sun -->
  <circle cx="{sx}" cy="{sy}" r="17" fill="rgba(217, 72, 15, 0.16)"/>
  <circle cx="{sx}" cy="{sy}" r="9" fill="#D9480F"/>
  <text x="{sx + 16}" y="{sy + 6}" font-family="Inter, sans-serif" font-size="16" font-weight="700" fill="#D9480F">Soare</text>

  <!-- Earth (label cleanly in open space below-right!) -->
  <circle cx="{ex}" cy="{ey}" r="8.5" fill="#1B4DFF"/>
  <text x="{ex + 16}" y="{ey + 28}" font-family="Inter, sans-serif" font-size="17" font-weight="700" fill="#1B4DFF">Pământ</text>

  <!-- Conjunction -->
  <circle cx="{conj_x}" cy="{conj_y}" r="6.5" fill="#121417"/>
  <text x="{conj_x}" y="{conj_y - 18}" text-anchor="middle" font-family="Inter, sans-serif" font-size="17" font-weight="600" fill="#121417">Conjuncție (în spatele Soarelui)</text>

  <!-- Opposition -->
  <circle cx="{opp_x}" cy="{opp_y}" r="13" fill="rgba(217, 72, 15, 0.16)"/>
  <circle cx="{opp_x}" cy="{opp_y}" r="7.5" fill="#D9480F"/>
  <text x="{opp_x}" y="{opp_y + 30}" text-anchor="middle" font-family="Inter, sans-serif" font-size="19" font-weight="700" fill="#D9480F">Opoziție (180°)</text>
  <text x="{opp_x}" y="{opp_y + 52}" text-anchor="middle" font-family="Inter, sans-serif" font-size="15" fill="#525866">distanță minimă · vizibilă toată noaptea</text>

  <!-- Eastern Quadrature (Left) -->
  <circle cx="{qL_x:.1f}" cy="{qL_y:.1f}" r="6.5" fill="#1B4DFF"/>
  <text x="{qL_x - 14:.1f}" y="{qL_y - 6:.1f}" text-anchor="end" font-family="Inter, sans-serif" font-size="17" font-weight="600" fill="#1B4DFF">Cuadratură</text>
  <text x="{qL_x - 14:.1f}" y="{qL_y + 16:.1f}" text-anchor="end" font-family="Inter, sans-serif" font-size="15" fill="#525866">estică (90°)</text>

  <!-- Western Quadrature (Right) -->
  <circle cx="{qR_x:.1f}" cy="{qR_y:.1f}" r="6.5" fill="#1B4DFF"/>
  <text x="{qR_x + 14:.1f}" y="{qR_y - 6:.1f}" text-anchor="start" font-family="Inter, sans-serif" font-size="17" font-weight="600" fill="#1B4DFF">Cuadratură</text>
  <text x="{qR_x + 14:.1f}" y="{qR_y + 16:.1f}" text-anchor="start" font-family="Inter, sans-serif" font-size="15" fill="#525866">vestică (90°)</text>
</svg>'''


def svg_synodic_clock() -> str:
    """
    SVG #5 (Slide 16): Exact Earth-Mars synodic clock overtaking diagram.
    """
    W, H = 780, 620
    cx, cy = 390.0, 326.0
    r1 = 146.0
    r2 = 238.0

    def pos(r, deg_ccw):
        rad = math.radians(deg_ccw)
        return (cx - r * math.sin(rad), cy - r * math.cos(rad))

    e0 = pos(r1, 0)
    m0 = pos(r2, 0)
    ang_S = 49.0
    eS = pos(r1, ang_S)
    mS = pos(r2, ang_S)

    def ccw_arc(r, deg_start, deg_end):
        p1 = pos(r, deg_start)
        p2 = pos(r, deg_end)
        large = 1 if (deg_end - deg_start) > 180 else 0
        return f"M {p1[0]:.1f},{p1[1]:.1f} A {r},{r} 0 {large},0 {p2[0]:.1f},{p2[1]:.1f}"

    ang_v = 215.0
    ev_arc = ccw_arc(r1, ang_v, ang_v + 42)
    mv_arc = ccw_arc(r2, ang_v, ang_v + 22)
    ev_lbl = pos(r1 - 26, ang_v + 21)
    mv_lbl = pos(r2 + 28, ang_v + 12)

    w1 = pos(r2, 0)
    w2 = pos(r2, ang_S)

    return f'''<svg viewBox="0 0 {W} {H}" width="100%" height="100%" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Ceasul sinodic: depășirea între două planete">
  <defs>
    <marker id="arr-syn-cob" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6.5" markerHeight="6.5" orient="auto">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="#1B4DFF"/>
    </marker>
    <marker id="arr-syn-ink" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6.5" markerHeight="6.5" orient="auto">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="#525866"/>
    </marker>
  </defs>

  <path d="M {cx},{cy} L {w1[0]:.1f},{w1[1]:.1f} A {r2},{r2} 0 0,0 {w2[0]:.1f},{w2[1]:.1f} Z" fill="rgba(217, 72, 15, 0.08)"/>

  <circle cx="{cx}" cy="{cy}" r="{r2}" fill="none" stroke="#121417" stroke-width="2.2"/>
  <circle cx="{cx}" cy="{cy}" r="{r1}" fill="none" stroke="#1B4DFF" stroke-width="2.4"/>

  <line x1="{cx}" y1="{cy}" x2="{m0[0]:.1f}" y2="{m0[1] - 18:.1f}" stroke="#525866" stroke-width="1.6" stroke-dasharray="5 5"/>
  <line x1="{cx}" y1="{cy}" x2="{mS[0]:.1f}" y2="{mS[1]:.1f}" stroke="#D9480F" stroke-width="2.4"/>

  <path d="{ev_arc}" fill="none" stroke="#1B4DFF" stroke-width="3.2" marker-end="url(#arr-syn-cob)"/>
  <path d="{mv_arc}" fill="none" stroke="#525866" stroke-width="2.8" marker-end="url(#arr-syn-ink)"/>
  <text x="{ev_lbl[0]:.1f}" y="{ev_lbl[1]:.1f}" text-anchor="middle" font-family="Inter, sans-serif" font-size="18" font-weight="700" fill="#1B4DFF">ω₁</text>
  <text x="{mv_lbl[0]:.1f}" y="{mv_lbl[1]:.1f}" text-anchor="start" font-family="Inter, sans-serif" font-size="18" font-weight="700" fill="#525866">ω₂</text>

  <circle cx="{cx}" cy="{cy}" r="18" fill="rgba(217, 72, 15, 0.16)"/>
  <circle cx="{cx}" cy="{cy}" r="9.5" fill="#D9480F"/>
  <text x="{cx + 18}" y="{cy + 6}" font-family="Inter, sans-serif" font-size="16" font-weight="700" fill="#D9480F">Soare</text>

  <circle cx="{e0[0]:.1f}" cy="{e0[1]:.1f}" r="7" fill="#F6F4EF" stroke="#1B4DFF" stroke-width="2.6"/>
  <circle cx="{m0[0]:.1f}" cy="{m0[1]:.1f}" r="7" fill="#F6F4EF" stroke="#121417" stroke-width="2.6"/>
  <text x="{m0[0] + 14:.1f}" y="{m0[1] - 32:.1f}" text-anchor="start" font-family="Inter, sans-serif" font-size="18" font-weight="700" fill="#121417">Opoziția #1</text>
  <text x="{m0[0] + 14:.1f}" y="{m0[1] - 10:.1f}" text-anchor="start" font-family="JetBrains Mono, monospace" font-size="14" fill="#525866">t = 0</text>

  <circle cx="{eS[0]:.1f}" cy="{eS[1]:.1f}" r="8" fill="#1B4DFF"/>
  <circle cx="{mS[0]:.1f}" cy="{mS[1]:.1f}" r="8" fill="#D9480F"/>
  <text x="{mS[0] - 18:.1f}" y="{mS[1] - 12:.1f}" text-anchor="end" font-family="Inter, sans-serif" font-size="19" font-weight="700" fill="#D9480F">Opoziția #2</text>
  <text x="{mS[0] - 18:.1f}" y="{mS[1] + 12:.1f}" text-anchor="end" font-family="JetBrains Mono, monospace" font-size="15" font-weight="600" fill="#D9480F">t = S</text>

  <text x="390" y="604" text-anchor="middle" font-family="Inter, sans-serif" font-size="16" fill="#525866">Planeta interioară (ω₁ &gt; ω₂) câștigă exact 360° față de cea exterioară într-un timp S</text>
</svg>'''


def svg_solution_3_triangle() -> str:
    """
    Bonus SVG (Slide 15 — Rezolvare #3): Exact right-triangle geometry for Mercury viewed from Venus.
    Unclipped Venus orbit (sy=268, R_v=220) + clean non-overlapping dimension labels.
    """
    W, H = 680, 560
    sx, sy = 355.0, 268.0
    R_v = 218.0
    r_m = R_v * (0.387 / 0.719)  # 117.34 px — EXACT scale!

    vx, vy = sx, sy + R_v        # Venus at (355, 486)
    sin_e = 0.387 / 0.719
    dy_m = r_m * sin_e
    dx_m = r_m * math.sqrt(1.0 - sin_e**2)
    mx, my = sx - dx_m, sy + dy_m

    ux, uy = (sx - mx) / r_m, (sy - my) / r_m
    d_vm = math.hypot(vx - mx, vy - my)
    wx, wy = (vx - mx) / d_vm, (vy - my) / d_vm
    sz = 14.0
    ra = f"M {mx+ux*sz:.1f},{my+uy*sz:.1f} L {mx+(ux+wx)*sz:.1f},{my+(uy+wy)*sz:.1f} L {mx+wx*sz:.1f},{my+wy*sz:.1f}"

    eps = math.asin(sin_e)
    ar = 58.0
    ax1, ay1 = vx, vy - ar
    ax2, ay2 = vx - ar * math.sin(eps), vy - ar * math.cos(eps)

    return f'''<svg viewBox="0 0 {W} {H}" width="100%" height="100%" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Triunghiul dreptunghic Soare-Mercur-Venus">
  <!-- Orbits (100% unclipped inside viewBox!) -->
  <circle cx="{sx}" cy="{sy}" r="{R_v}" fill="none" stroke="#C9C4B8" stroke-width="1.8" stroke-dasharray="6 5"/>
  <circle cx="{sx}" cy="{sy}" r="{r_m:.1f}" fill="rgba(27, 77, 255, 0.04)" stroke="#1B4DFF" stroke-width="2.4"/>

  <!-- Exact right triangle -->
  <polygon points="{sx},{sy} {mx:.1f},{my:.1f} {vx},{vy}" fill="rgba(217, 72, 15, 0.09)"/>
  <line x1="{sx}" y1="{sy}" x2="{mx:.1f}" y2="{my:.1f}" stroke="#1B4DFF" stroke-width="2.8"/>
  <line x1="{sx}" y1="{sy}" x2="{vx}" y2="{vy}" stroke="#121417" stroke-width="2.4"/>
  <line x1="{vx}" y1="{vy}" x2="{mx:.1f}" y2="{my:.1f}" stroke="#D9480F" stroke-width="2.6"/>
  <path d="{ra}" fill="none" stroke="#D9480F" stroke-width="2.2"/>

  <!-- Angle arc -->
  <path d="M {ax1:.1f},{ay1:.1f} A {ar},{ar} 0 0,0 {ax2:.1f},{ay2:.1f}" fill="none" stroke="#D9480F" stroke-width="2.4"/>
  <!-- Angle label cleanly to the left with pointer -->
  <line x1="{vx - 24:.1f}" y1="{vy - 64:.1f}" x2="{vx - 78:.1f}" y2="{vy - 78:.1f}" stroke="#D9480F" stroke-width="1.3"/>
  <text x="{vx - 86:.1f}" y="{vy - 72:.1f}" text-anchor="end" font-family="Inter, sans-serif" font-size="20" font-weight="700" fill="#D9480F">εₘₐₓ = 32,6°</text>

  <!-- Clean non-overlapping side length labels -->
  <text x="{(sx+mx)/2 - 6:.1f}" y="{(sy+my)/2 - 14:.1f}" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="16" font-weight="600" fill="#1B4DFF" stroke="#F6F4EF" stroke-width="5" paint-order="stroke">0,387 UA</text>
  <text x="{sx + 16:.1f}" y="{sy + r_m + 36:.1f}" font-family="JetBrains Mono, monospace" font-size="17" font-weight="600" fill="#121417">0,719 UA</text>

  <!-- Nodes -->
  <circle cx="{sx}" cy="{sy}" r="16" fill="rgba(217, 72, 15, 0.16)"/>
  <circle cx="{sx}" cy="{sy}" r="9" fill="#D9480F"/>
  <text x="{sx + 18}" y="{sy - 4}" font-family="Inter, sans-serif" font-size="18" font-weight="700" fill="#D9480F">Soare</text>

  <circle cx="{mx:.1f}" cy="{my:.1f}" r="8" fill="#1B4DFF"/>
  <text x="{mx - 18:.1f}" y="{my + 4:.1f}" text-anchor="end" font-family="Inter, sans-serif" font-size="19" font-weight="700" fill="#1B4DFF">Mercur</text>
  <text x="{mx - 18:.1f}" y="{my + 26:.1f}" text-anchor="end" font-family="JetBrains Mono, monospace" font-size="14" fill="#525866">tangentă · 90°</text>

  <circle cx="{vx}" cy="{vy}" r="8.5" fill="#121417"/>
  <text x="{vx}" y="{vy + 34}" text-anchor="middle" font-family="Inter, sans-serif" font-size="19" font-weight="700" fill="#121417">Venus (observator)</text>
</svg>'''


def svg_solution_4_timeline() -> str:
    """
    Bonus SVG (Slide 18 — Rezolvare #4): Clean, generously spaced horizontal calendar ruler.
    """
    W, H = 1744, 210
    x0, x_end = 90.0, 1654.0
    y = 104.0
    def xd(days: float) -> float:
        return x0 + (x_end - x0) * (days / 835.0)

    x_start = xd(0)      # 3 mar 2012
    x_sid = xd(687)      # 19 ian 2014
    x_syn = xd(780)      # 22 apr 2014

    return f'''<svg viewBox="0 0 {W} {H}" width="100%" height="100%" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Axa calendaristică a opozițiilor lui Marte">
  <!-- Main architectural rule -->
  <line x1="{x0}" y1="{y}" x2="{x_end}" y2="{y}" stroke="#C9C4B8" stroke-width="2"/>
  <line x1="{x_start}" y1="{y}" x2="{x_syn:.1f}" y2="{y}" stroke="#1B4DFF" stroke-width="3.5"/>

  <!-- Start marker: 3 martie 2012 -->
  <line x1="{x_start}" y1="{y - 16}" x2="{x_start}" y2="{y + 16}" stroke="#121417" stroke-width="2.5"/>
  <circle cx="{x_start}" cy="{y}" r="7" fill="#121417"/>
  <text x="{x_start}" y="{y - 30}" text-anchor="start" font-family="JetBrains Mono, monospace" font-size="18" font-weight="600" fill="#121417">3 MAR 2012</text>
  <text x="{x_start}" y="{y + 42}" text-anchor="start" font-family="Inter, sans-serif" font-size="16" fill="#525866">Opoziția inițială</text>

  <!-- Sidereal trap marker: 19 ian 2014 (687 zile) -->
  <line x1="{x_sid:.1f}" y1="{y - 16}" x2="{x_sid:.1f}" y2="{y + 16}" stroke="#D9480F" stroke-width="2" stroke-dasharray="3 3"/>
  <circle cx="{x_sid:.1f}" cy="{y}" r="6" fill="#F6F4EF" stroke="#D9480F" stroke-width="2.4"/>
  <text x="{x_sid - 18:.1f}" y="{y - 30}" text-anchor="end" font-family="JetBrains Mono, monospace" font-size="16" font-weight="600" fill="#D9480F">+ Tₘ (687 zile) → 19 ian. 2014</text>
  <text x="{x_sid - 18:.1f}" y="{y + 42}" text-anchor="end" font-family="Inter, sans-serif" font-size="16" fill="#D9480F">Capcană: Pământul nu a ajuns încă din urmă</text>

  <!-- True synodic return: 22 apr 2014 (780 zile) -->
  <circle cx="{x_syn:.1f}" cy="{y}" r="14" fill="rgba(27, 77, 255, 0.16)"/>
  <circle cx="{x_syn:.1f}" cy="{y}" r="8" fill="#1B4DFF"/>
  <text x="{x_syn:.1f}" y="{y - 30}" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="20" font-weight="700" fill="#1B4DFF">22 APR 2014</text>
  <text x="{x_syn:.1f}" y="{y + 42}" text-anchor="middle" font-family="Inter, sans-serif" font-size="17" font-weight="600" fill="#1B4DFF">+ S = 780 zile (2 ani + 50 zile)</text>
</svg>'''


# ==============================================================================
# 2. SLIDE HELPER (ZERO PILLS, ZERO AI SLOP — CLEAN SWISS HAIRLINES)
# ==============================================================================

def ivory_header(section_label: str, num: int) -> str:
    return f'''<header class="slide-header">
      <span class="kicker">{section_label}</span>
      <span class="slide-num">{num:02d} / 20</span>
    </header>'''


def source_footer(text: str) -> str:
    return f'''<footer class="slide-footer">{text}</footer>'''


# ==============================================================================
# 3. ASSEMBLE ALL 20 EDITORIAL SLIDES
# ==============================================================================

def build_html() -> str:
    slides = []

    # ------------------------------------------------------------------
    # SLIDE 01 — COVER (Full-Bleed Real ESO Astrophotography)
    # ------------------------------------------------------------------
    slides.append('''
  <section class="slide slide-photo" id="slide-01">
    <img class="bg-photo" src="photos/cover_solar_system.jpg" alt="Cerul nopții deasupra observatorului ESO din Atacama" style="object-position: center 42%;"/>
    <div class="scrim-cover"></div>
    <div class="cover-content">
      <div class="cover-meta-top">TABĂRA NAȚIONALĂ „MARIN DACIAN BICA” &nbsp;·&nbsp; VATRA DORNEI 2027 &nbsp;·&nbsp; JUNIORI J2</div>
      <div class="accent-bar-verm"></div>
      <h1 class="cover-title">Legile lui Kepler &amp;<br/>Mișcările Planetelor</h1>
      <p class="cover-subtitle">De la 8 minute de arc pe orbita lui Marte la geometria sistemului solar.</p>
      <div class="cover-author">Matei Butnaru</div>
    </div>
    <div class="photo-credit">Foto: Y. Beletsky (LCO) / ESO</div>
  </section>
''')

    # ------------------------------------------------------------------
    # SLIDE 02 — 8 MINUTE DE ARC (Editorial 58/42 Split + Tycho Engraving)
    # ------------------------------------------------------------------
    slides.append(f'''
  <section class="slide slide-ivory" id="slide-02">
    {ivory_header("PARTEA I · DE LA OBSERVAȚIE LA LEGE", 2)}
    <div class="s02-grid">
      <div class="s02-left">
        <div class="hero-stat-row">
          <span class="giant-numeral">8′</span>
          <h2 class="slide-title" style="margin:0;">care au dărâmat<br/>2000 de ani</h2>
        </div>
        <div class="timeline-list">
          <div class="tl-item">
            <div class="tl-year">~150 d.Hr.</div>
            <div class="tl-body">
              <strong>Ptolemeu și dogmele cercului</strong>
              <p>Planetele trebuiau să meargă uniform pe cercuri — chiar dacă aveau nevoie de zeci de epicicluri.</p>
            </div>
          </div>
          <div class="tl-item">
            <div class="tl-year">1576–1597</div>
            <div class="tl-body">
              <strong>Tycho Brahe la Uraniborg</strong>
              <p>Două decenii de măsurători fără telescop, cu precizie de <code>~1′</code> — de zece ori mai fine decât tot ce exista.</p>
            </div>
          </div>
          <div class="tl-item tl-accent">
            <div class="tl-year">1609</div>
            <div class="tl-body">
              <strong>Kepler refuză să ignore 8′ pe Marte</strong>
              <p>Cea mai bună orbită circulară greșea cu doar 8 minute de arc. Kepler a avut încredere în date — și a descoperit elipsa.</p>
            </div>
          </div>
        </div>
      </div>
      <figure class="s02-right">
        <div class="archival-frame">
          <img src="photos/tycho_kepler.jpg" alt="Marele cuadran mural al lui Tycho Brahe la Uraniborg (1598)"/>
        </div>
        <figcaption>Marele cuadran mural din Uraniborg · Tycho Brahe, <em>Astronomiae instauratae mechanica</em> (1598)</figcaption>
      </figure>
    </div>
  </section>
''')

    # ------------------------------------------------------------------
    # SLIDE 03 — SECȚIUNILE CONICE (Ivory + Exact SVG #1 + Hairline Table)
    # ------------------------------------------------------------------
    slides.append(f'''
  <section class="slide slide-ivory" id="slide-03">
    {ivory_header("PARTEA I · GEOMETRIA ORBITELOR", 3)}
    <h2 class="slide-title">Secțiunile conice: Elipsa, Parabola, Hiperbola</h2>
    <div class="s03-grid">
      <div class="s03-svg">
        {svg_conics_family()}
      </div>
      <div class="s03-table">
        <div class="conic-row">
          <div class="conic-e" style="color:#121417;">$e = 0$</div>
          <div class="conic-info">
            <strong>Cerc</strong>
            <span>Caz particular de elipsă; orbită închisă cu viteză constantă.</span>
          </div>
        </div>
        <div class="conic-row">
          <div class="conic-e" style="color:#1B4DFF;">$0 &lt; e &lt; 1$</div>
          <div class="conic-info">
            <strong>Elipsă</strong>
            <span>Planete, asteroizi, comete periodice (ex. Halley, $e = 0{{,}}967$).</span>
          </div>
        </div>
        <div class="conic-row">
          <div class="conic-e" style="color:#525866;">$e = 1$</div>
          <div class="conic-info">
            <strong>Parabolă</strong>
            <span>Traiectorie deschisă — limita exactă de evadare ($v_\\infty = 0$).</span>
          </div>
        </div>
        <div class="conic-row">
          <div class="conic-e" style="color:#D9480F;">$e &gt; 1$</div>
          <div class="conic-info">
            <strong>Hiperbolă</strong>
            <span>Vizitatori interstelari: <code>1I/’Oumuamua</code> ($e \\approx 1{{,}}20$), <code>3I/ATLAS</code>.</span>
          </div>
        </div>
      </div>
    </div>
  </section>
''')

    # ------------------------------------------------------------------
    # SLIDE 04 — ANATOMIA ELIPSEI (Top Hero SVG #2 + Bottom Equation Ledger)
    # ------------------------------------------------------------------
    slides.append(f'''
  <section class="slide slide-ivory" id="slide-04">
    {ivory_header("PARTEA I · GEOMETRIA ORBITELOR", 4)}
    <h2 class="slide-title">Anatomia elipsei</h2>
    <div class="s04-diagram">
      {svg_ellipse_anatomy()}
    </div>
    <div class="s04-bottom">
      <div class="eq-ledger">
        <div class="eq-cell">
          <span class="eq-label">DISTANȚE EXTREME</span>
          <div class="eq-math">$r_p = a(1 - e) \\qquad r_a = a(1 + e)$</div>
        </div>
        <div class="eq-cell">
          <span class="eq-label">DIN $r_p$ ȘI $r_a$</span>
          <div class="eq-math">$a = \\dfrac{{r_p + r_a}}{{2}} \\qquad e = \\dfrac{{r_a - r_p}}{{r_a + r_p}}$</div>
        </div>
        <div class="eq-cell">
          <span class="eq-label">SEMIAXA MICĂ</span>
          <div class="eq-math">$b = a\\sqrt{{1 - e^2}} = \\sqrt{{r_p\\,r_a}}$</div>
        </div>
      </div>
      <aside class="margin-quote">
        „Dacă știi $r_p$ și $r_a$, știi deja toată elipsa.”
      </aside>
    </div>
  </section>
''')

    # ------------------------------------------------------------------
    # SLIDE 05 — LEGILE I ȘI II ALE LUI KEPLER (Left SVG #3 + Right Stacked)
    # ------------------------------------------------------------------
    slides.append(f'''
  <section class="slide slide-ivory" id="slide-05">
    {ivory_header("PARTEA I · LEGILE LUI KEPLER", 5)}
    <h2 class="slide-title">Legile I și a II-a ale lui Kepler</h2>
    <div class="s05-grid">
      <div class="s05-svg">
        {svg_kepler_equal_areas()}
      </div>
      <div class="s05-right">
        <div class="law-block">
          <div class="law-num">LEGEA I · ORBITELE</div>
          <p>Fiecare planetă descrie o <strong>elipsă</strong> cu Soarele situat într-unul dintre focare ($F_1$).</p>
        </div>
        <div class="law-block">
          <div class="law-num">LEGEA A II-A · ARIILE</div>
          <p>Raza vectoare Soare–planetă mătură <strong>arii egale în intervale de timp egale</strong>:</p>
          <div class="law-formula">$$\\frac{{\\Delta A}}{{\\Delta t}} = \\text{{const.}}$$</div>
        </div>
        <div class="corollary-box">
          <div class="cor-label">CONSECINȚĂ ESENȚIALĂ DE CONCURS</div>
          <div class="cor-math">$$r_p\\,v_p = r_a\\,v_a \\quad\\Longrightarrow\\quad \\frac{{v_p}}{{v_a}} = \\frac{{r_a}}{{r_p}} = \\frac{{1 + e}}{{1 - e}}$$</div>
        </div>
      </div>
    </div>
  </section>
''')

    # ------------------------------------------------------------------
    # SLIDE 06 — LEGEA A III-A (Monumental Centered Equation Hero)
    # ------------------------------------------------------------------
    slides.append(f'''
  <section class="slide slide-ivory" id="slide-06">
    {ivory_header("PARTEA I · LEGILE LUI KEPLER", 6)}
    <div class="s06-wrap">
      <div class="s06-top-note">Legea a III-a · Scurtătura Unităților Astronomice</div>
      <div class="s06-general">$$\\frac{{T^2}}{{a^3}} = \\text{{const.}}$$</div>
      <div class="s06-hero-eq">$$T^2 = a^3$$</div>
      <div class="s06-units">
        <span>$T$ măsurat în <strong>ani tereștri</strong></span>
        <span class="sep">·</span>
        <span>$a$ măsurat în <strong>unități astronomice ($\\text{{UA}}$)</strong></span>
      </div>
      <div class="s06-bottom-grid">
        <div class="s06-annot">
          <div class="annot-kicker">VERIFICARE RAPIDĂ</div>
          <p>Pentru Pământ: $a = 1\\,\\text{{UA}}$, $T = 1\\,\\text{{an}} \\implies 1^2 = 1^3$. De aceea constanta devine exact $1$ în jurul Soarelui.</p>
        </div>
        <div class="s06-annot s06-annot-accent">
          <div class="annot-kicker">PENTRU ALTĂ STEA DE MASĂ $M$ (ÎN $M_\\odot$)</div>
          <div class="annot-eq">$$T^2 = \\frac{{a^3}}{{M}}$$</div>
          <p>Stea mai masivă $\\Rightarrow$ gravitație mai puternică $\\Rightarrow$ perioadă $T$ mai mică.</p>
        </div>
      </div>
    </div>
  </section>
''')

    # ------------------------------------------------------------------
    # SLIDE 07 — APLICAȚIA #1 (Minimalist Problem Sheet — USAAAO 2021 Q7)
    # ------------------------------------------------------------------
    slides.append(f'''
  <section class="slide slide-ivory" id="slide-07">
    {ivory_header("APLICAȚIE · ELIPSĂ & KEPLER III", 7)}
    <div class="prob-sheet">
      <div class="prob-index">Aplicația #1</div>
      <h2 class="prob-title">Cât de aproape de Soare trece Cometa NEOWISE?</h2>
      <p class="prob-statement">
        Cometa <strong>C/2020 F3 (NEOWISE)</strong> a trecut la periheliu în iulie 2020.
        Orbita sa în jurul Soarelui are perioada $T \\approx 4400\\,\\text{{ani}}$ și excentricitatea $e = 0{{,}}99921$.
      </p>
      <p class="prob-question">Care este distanța la periheliu $r_p$ a cometei NEOWISE, în UA?</p>
      <div class="choices-row">
        <div class="choice-item"><span class="ch-let">a</span><span>$0{{,}}0123\\,\\text{{UA}}$</span></div>
        <div class="choice-item"><span class="ch-let">b</span><span>$0{{,}}212\\,\\text{{UA}}$</span></div>
        <div class="choice-item"><span class="ch-let">c</span><span>$2{{,}}69\\,\\text{{UA}}$</span></div>
        <div class="choice-item"><span class="ch-let">d</span><span>$26{{,}}8\\,\\text{{UA}}$</span></div>
      </div>
    </div>
    {source_footer("Sursă: Supernova Guide · USAAAO 2021, Q7 (tradusă și adaptată pentru J2)")}
  </section>
''')

    # ------------------------------------------------------------------
    # SLIDE 08 — REZOLVARE #1 (2-Zone Solution Sheet)
    # ------------------------------------------------------------------
    slides.append(f'''
  <section class="slide slide-ivory" id="slide-08">
    {ivory_header("REZOLVARE · APLICAȚIA #1", 8)}
    <h2 class="slide-title">Rezolvare #1 — Cometa NEOWISE</h2>
    <div class="sol-grid">
      <div class="sol-steps">
        <div class="step-row">
          <div class="step-n">01</div>
          <div class="step-content">
            <div class="step-desc">Aflăm semiaxa mare $a$ din Legea a III-a a lui Kepler ($T^2 = a^3$):</div>
            <div class="step-math">$$a = T^{{2/3}} = (4400)^{{2/3}} = \\sqrt[3]{{4400^2}} \\approx 268{{,}}5\\,\\text{{UA}}$$</div>
          </div>
        </div>
        <div class="step-row">
          <div class="step-n">02</div>
          <div class="step-content">
            <div class="step-desc">Calculăm distanța la periheliu cu $r_p = a(1 - e)$:</div>
            <div class="step-math">$$r_p = 268{{,}}5 \\cdot (1 - 0{{,}}99921) = 268{{,}}5 \\cdot 0{{,}}00079 \\approx 0{{,}}212\\,\\text{{UA}}$$</div>
          </div>
        </div>
        <div class="final-box">
          <span class="final-label">RĂSPUNS CORECT</span>
          <span class="final-val">(b) &nbsp;$r_p = 0{{,}}212\\,\\text{{UA}}$</span>
        </div>
      </div>
      <aside class="sol-aside">
        <div class="aside-kicker">CE REȚINEM</div>
        <p><strong>Mai aproape decât Mercur</strong> ($0{{,}}39\\,\\text{{UA}}$) — de aceea NEOWISE a dezvoltat o coadă spectaculoasă în 2020.</p>
        <div class="aside-rule"></div>
        <div class="aside-kicker">BONUS KEPLER II</div>
        <p>Raportul vitezelor extreme este:</p>
        <div class="aside-math">$$\\frac{{v_p}}{{v_a}} = \\frac{{1 + e}}{{1 - e}} \\approx 2530$$</div>
        <div class="aside-rule"></div>
        <div class="aside-kicker verm">CAPCANA DE CONCURS</div>
        <p>Nu rotunji $e = 0{{,}}99921$ la $0{{,}}999$ — pierzi $21\\%$ din factorul $(1 - e)$!</p>
      </aside>
    </div>
    {source_footer("Sursă: Supernova Guide · USAAAO 2021, Q7")}
  </section>
''')

    # ------------------------------------------------------------------
    # SLIDE 09 — APLICAȚIA #2 (Editorial Conceptual Trap Poster — USAAAO 2019 Q30)
    # ------------------------------------------------------------------
    slides.append(f'''
  <section class="slide slide-ivory" id="slide-09">
    {ivory_header("APLICAȚIE · CAPCANĂ CONCEPTUALĂ", 9)}
    <div class="trap-poster">
      <div class="trap-eyebrow">ADEVĂRAT SAU CAPCANĂ? &nbsp;·&nbsp; APLICAȚIA #2</div>
      <h2 class="trap-title">Dacă Soarele ar deveni brusc de două ori mai ușor…</h2>
      <p class="trap-statement">
        Imaginează-ți că Soarele este înlocuit cu o pitică roșie cu masa $M = 0{{,}}5\\,M_\\odot$,
        iar Pământul păstrează aceeași semiaxă mare $a = 1\\,\\text{{UA}}$ (indiferent cum s-ar schimba excentricitatea $e$).
      </p>
      <p class="prob-question" style="text-align:center;">Care ar fi noua perioadă de revoluție a Pământului?</p>
      <div class="choices-grid-2x2">
        <div class="choice-card"><span class="ch-let">a</span><span>$0{{,}}707\\,\\text{{ani}}$</span></div>
        <div class="choice-card"><span class="ch-let">b</span><span>$1\\,\\text{{an}}$</span></div>
        <div class="choice-card"><span class="ch-let">c</span><span>$1{{,}}414\\,\\text{{ani}}$</span></div>
        <div class="choice-card"><span class="ch-let">d</span><span>$2\\,\\text{{ani}}$</span></div>
      </div>
    </div>
    {source_footer("Sursă: Supernova Guide · USAAAO 2019, Q30")}
  </section>
''')

    # ------------------------------------------------------------------
    # SLIDE 10 — REZOLVARE #2 (Asymmetric Split Dismantling the Trap)
    # ------------------------------------------------------------------
    slides.append(f'''
  <section class="slide slide-ivory" id="slide-10">
    {ivory_header("REZOLVARE · APLICAȚIA #2", 10)}
    <h2 class="slide-title">Rezolvare #2 — Demontarea capcanei</h2>
    <div class="s10-grid">
      <div class="s10-left">
        <div class="step-row">
          <div class="step-n">01</div>
          <div class="step-content">
            <div class="step-desc">Scriem Legea a III-a extinsă pentru o stea de masă $M$ (în $M_\\odot$):</div>
            <div class="step-math">$$T^2 = \\frac{{a^3}}{{M}}$$</div>
          </div>
        </div>
        <div class="step-row">
          <div class="step-n">02</div>
          <div class="step-content">
            <div class="step-desc">Înlocuim $a = 1\\,\\text{{UA}}$ și $M = 0{{,}}5\\,M_\\odot$:</div>
            <div class="step-math">$$T = \\sqrt{{\\frac{{1^3}}{{0{{,}}5}}}} = \\sqrt{{2}} \\approx 1{{,}}414\\,\\text{{ani}}$$</div>
          </div>
        </div>
        <div class="final-box">
          <span class="final-label">RĂSPUNS CORECT</span>
          <span class="final-val">(c) &nbsp;$1{{,}}414\\,\\text{{ani}}$</span>
        </div>
      </div>
      <div class="s10-right">
        <div class="aside-kicker verm">DOUĂ REFLEXE GREȘITE DE EVITAT</div>
        <div class="trap-item">
          <div class="trap-x">×</div>
          <div>
            <strong>„Masa scade la jumătate ⇒ perioada se dublează”</strong>
            <p>Nu! În formulă apare $T^2$, deci $T \\propto 1/\\sqrt{{M}}$, nu $1/M$. Răspunsul $(d)\\;2\\,\\text{{ani}}$ este momeala clasică.</p>
          </div>
        </div>
        <div class="trap-item">
          <div class="trap-x">×</div>
          <div>
            <strong>„Excentricitatea $e$ schimbă perioada”</strong>
            <p>Fals! Două orbite cu aceeași semiaxă mare $a$ în jurul aceleiași stele au <strong>exact aceeași perioadă $T$</strong>, indiferent de $e$ și de masa planetei $(m \\ll M)$.</p>
          </div>
        </div>
      </div>
    </div>
    {source_footer("Sursă: Supernova Guide · USAAAO 2019, Q30")}
  </section>
''')

    # ------------------------------------------------------------------
    # SLIDE 11 — SECTION BREAK PARTEA II (Full-Bleed Real Comet NEOWISE Photo)
    # ------------------------------------------------------------------
    slides.append('''
  <section class="slide slide-photo" id="slide-11">
    <img class="bg-photo" src="photos/comet_neowise.jpg" alt="Cometa C/2020 F3 NEOWISE pe cerul înstelat" style="object-position: center 84%;"/>
    <div class="scrim-break"></div>
    <div class="break-content">
      <div class="break-kicker">PARTEA II</div>
      <div class="accent-bar-verm"></div>
      <h2 class="break-title">Cum se văd planetele<br/>și asteroizii de pe Pământ</h2>
      <p class="break-sub">Configurații planetare, bucle retrograde și ceasul sinodic.</p>
    </div>
    <div class="photo-credit">Foto: Cometa C/2020 F3 (NEOWISE) · SimgDe / CC BY-SA 4.0</div>
  </section>
''')

    # ------------------------------------------------------------------
    # SLIDE 12 — CONFIGURAȚII PLANETARE (Dual Architectural SVG Plates)
    # ------------------------------------------------------------------
    slides.append(f'''
  <section class="slide slide-ivory" id="slide-12">
    {ivory_header("PARTEA II · GEOMETRIA OBSERVAȚIEI", 12)}
    <h2 class="slide-title">Configurații planetare: Interioare vs. Exterioare</h2>
    <div class="s12-grid">
      <div class="s12-col">
        <div class="col-subhead">
          <span class="col-tag">PLANETE INTERIOARE</span>
          <span class="col-ex">Mercur, Venus &nbsp;($r &lt; 1\\,\\text{{UA}}$)</span>
        </div>
        <div class="s12-svg">{svg_configurations_inferior()}</div>
        <div class="s12-note">Nu ajung niciodată la opoziție. La elongație maximă: $\\sin\\varepsilon_{{\\max}} = \\dfrac{{r}}{{R}}$.</div>
      </div>
      <div class="s12-divider"></div>
      <div class="s12-col">
        <div class="col-subhead">
          <span class="col-tag">PLANETE EXTERIOARE</span>
          <span class="col-ex">Marte – Neptun &nbsp;($R &gt; 1\\,\\text{{UA}}$)</span>
        </div>
        <div class="s12-svg">{svg_configurations_superior()}</div>
        <div class="s12-note">La <strong>opoziție</strong> planeta culminează la miezul nopții și se află la distanța minimă $R - r$.</div>
      </div>
    </div>
  </section>
''')

    # ------------------------------------------------------------------
    # SLIDE 13 — MIȘCAREA RETROGRADĂ & ASTEROIZII (Editorial Split + Real Photos)
    # ------------------------------------------------------------------
    slides.append(f'''
  <section class="slide slide-ivory" id="slide-13">
    {ivory_header("PARTEA II · RETROGRADARE & CORPURI MICI", 13)}
    <h2 class="slide-title">Mișcarea retrogradă &amp; Asteroizii</h2>
    <div class="s13-grid">
      <div class="s13-left">
        <div class="s13-block">
          <div class="aside-kicker">DE CE MARTE „MERGE ÎNAPOI”?</div>
          <p>Nu își schimbă sensul pe orbită. În jurul <strong>opoziției</strong>, Pământul (mai rapid, pe banda interioară) depășește Marte — exact cum o mașină de pe banda alăturată pare să alunece înapoi când o depășești.</p>
        </div>
        <div class="s13-block">
          <div class="aside-kicker">FAMILII DE ASTEROIZI</div>
          <div class="ast-list">
            <div><strong>Centura Principală</strong> — între Marte și Jupiter ($2{{,}}1 - 3{{,}}3\\,\\text{{UA}}$), modelată de rezonanțele lui Jupiter.</div>
            <div><strong>Troieni</strong> — împart orbita lui Jupiter în punctele $L_4, L_5$ ($\\pm 60^\\circ$).</div>
            <div><strong>NEA</strong> — asteroizi apropiați de Pământ (ex. Bennu, $q &lt; 1{{,}}3\\,\\text{{UA}}$).</div>
          </div>
        </div>
        <div class="bica-strip">
          <img class="bica-thumb" src="photos/asteroid_bennu_or_belt.jpg" alt="Asteroidul Bennu — NASA OSIRIS-REx"/>
          <div class="bica-text">
            <div class="bica-name">Asteroidul (4633) Marinbica</div>
            <p>Centura Principală · $a = 3{{,}}18\\,\\text{{UA}}$, $e = 0{{,}}161 \\implies T = 3{{,}}18^{{3/2}} \\approx 5{{,}}68\\,\\text{{ani}}$.</p>
            <span class="bica-credit">Date orbitale: NASA JPL SBDB · Foto miniatură: Bennu (NASA/OSIRIS-REx)</span>
          </div>
        </div>
      </div>
      <figure class="s13-right">
        <div class="dark-aperture">
          <img src="photos/mars_retrograde.jpg" alt="Bucla retrogradă a lui Marte proiectată pe sfera cerească — NOIRLab"/>
        </div>
        <figcaption>Linia de viză Pământ–Marte trasează bucla retrogradă printre constelații · Credit: Gemini Obs. / NOIRLab / NSF / AURA / R. Proctor</figcaption>
      </figure>
    </div>
  </section>
''')

    # ------------------------------------------------------------------
    # SLIDE 14 — APLICAȚIA #3 (Left-Anchored Problem Sheet — USAAAO 2016 Q11)
    # ------------------------------------------------------------------
    slides.append(f'''
  <section class="slide slide-ivory" id="slide-14">
    {ivory_header("APLICAȚIE · ELONGAȚIA MAXIMĂ", 14)}
    <div class="prob-sheet">
      <div class="prob-index">Aplicația #3</div>
      <h2 class="prob-title">Mercur văzut de pe Venus</h2>
      <p class="prob-statement">
        Orbita lui Mercur are semiaxa mare $a_M = 0{{,}}387\\,\\text{{UA}}$, iar orbita lui Venus are
        semiaxa mare $a_V = 0{{,}}719\\,\\text{{UA}}$. Presupunem ambele orbite circulare și coplanare.
      </p>
      <p class="prob-question">Care este elongația maximă a lui Mercur față de Soare, observată de pe Venus?</p>
      <div class="choices-row choices-5">
        <div class="choice-item"><span class="ch-let">a</span><span>$15{{,}}5^\\circ$</span></div>
        <div class="choice-item"><span class="ch-let">b</span><span>$28{{,}}2^\\circ$</span></div>
        <div class="choice-item"><span class="ch-let">c</span><span>$32{{,}}6^\\circ$</span></div>
        <div class="choice-item"><span class="ch-let">d</span><span>$42{{,}}9^\\circ$</span></div>
        <div class="choice-item"><span class="ch-let">e</span><span>$57{{,}}4^\\circ$</span></div>
      </div>
    </div>
    {source_footer("Sursă: Supernova Guide · USAAAO 2016, Q11")}
  </section>
''')

    # ------------------------------------------------------------------
    # SLIDE 15 — REZOLVARE #3 (Diagram-Left / Math-Right Solution)
    # ------------------------------------------------------------------
    slides.append(f'''
  <section class="slide slide-ivory" id="slide-15">
    {ivory_header("REZOLVARE · APLICAȚIA #3", 15)}
    <h2 class="slide-title">Rezolvare #3 — Elongația maximă</h2>
    <div class="s15-grid">
      <div class="s15-svg">
        {svg_solution_3_triangle()}
      </div>
      <div class="s15-right">
        <div class="step-row">
          <div class="step-n">01</div>
          <div class="step-content">
            <div class="step-desc">La elongație maximă, linia de viză este tangentă la orbita lui Mercur, deci $\\angle(\\text{{Soare–Mercur–Venus}}) = 90^\\circ$.</div>
          </div>
        </div>
        <div class="step-row">
          <div class="step-n">02</div>
          <div class="step-content">
            <div class="step-desc">În triunghiul dreptunghic, cateta opusă este $a_M$, iar ipotenuza este $a_V$:</div>
            <div class="step-math">$$\\sin\\varepsilon_{{\\max}} = \\frac{{a_M}}{{a_V}} = \\frac{{0{{,}}387}}{{0{{,}}719}} \\approx 0{{,}}5382$$</div>
          </div>
        </div>
        <div class="step-row">
          <div class="step-n">03</div>
          <div class="step-content">
            <div class="step-math">$$\\varepsilon_{{\\max}} = \\arcsin(0{{,}}5382) \\approx 32{{,}}6^\\circ$$</div>
          </div>
        </div>
        <div class="final-box">
          <span class="final-label">RĂSPUNS CORECT</span>
          <span class="final-val">(c) &nbsp;$32{{,}}6^\\circ$</span>
        </div>
        <div class="trap-line">
          <strong>Capcana de concurs:</strong> Formula $\\sin\\varepsilon_{{\\max}} = r / 1\\,\\text{{UA}}$ e valabilă doar de pe Pământ — la numitor intră întotdeauna raza <em>observatorului</em>.
        </div>
      </div>
    </div>
    {source_footer("Sursă: Supernova Guide · USAAAO 2016, Q11")}
  </section>
''')

    # ------------------------------------------------------------------
    # SLIDE 16 — PERIOADA SIDERALĂ VS. SINODICĂ (SVG #5 + Formula Column)
    # ------------------------------------------------------------------
    slides.append(f'''
  <section class="slide slide-ivory" id="slide-16">
    {ivory_header("PARTEA II · CEASUL PLANETAR", 16)}
    <h2 class="slide-title">Perioada siderală ($T$) vs. Perioada sinodică ($S$)</h2>
    <div class="s16-grid">
      <div class="s16-svg">
        {svg_synodic_clock()}
      </div>
      <div class="s16-right">
        <div class="def-pair">
          <div>
            <strong>Perioada siderală ($T$)</strong>
            <p>O rotație completă ($360^\\circ$) în jurul Soarelui față de stelele fixe.</p>
          </div>
          <div>
            <strong>Perioada sinodică ($S$)</strong>
            <p>Timpul dintre două configurații identice (ex. două opoziții consecutive).</p>
          </div>
        </div>
        <div class="syn-deriv">
          <div class="aside-kicker">ANALOGIA ACELOR DE CEAS ($\\omega = 360^\\circ/T$)</div>
          <div class="step-math">$$\\omega_{{\\text{{rel}}}} = |\\omega_1 - \\omega_2| \\implies \\frac{{360^\\circ}}{{S}} = \\left|\\frac{{360^\\circ}}{{T_1}} - \\frac{{360^\\circ}}{{T_2}}\\right|$$</div>
          <div class="syn-hero">$$\\frac{{1}}{{S}} = \\left|\\frac{{1}}{{T_1}} - \\frac{{1}}{{T_2}}\\right|$$</div>
        </div>
        <div class="intuition-strip">
          <strong>Intuiție rapidă:</strong> Pentru o planetă îndepărtată ($T_2 \\gg 1\\,\\text{{an}}$), avem $\\tfrac{{1}}{{T_2}} \\to 0$, deci <strong>$S \\to 1\\,\\text{{an}}$</strong> (Neptun: $S = 367{{,}}5\\,\\text{{zile}}$).
        </div>
      </div>
    </div>
  </section>
''')

    # ------------------------------------------------------------------
    # SLIDE 17 — APLICAȚIA #4 (Calendar-Anchor Problem Sheet — USAAAO 2016 Q15)
    # ------------------------------------------------------------------
    slides.append(f'''
  <section class="slide slide-ivory" id="slide-17">
    {ivory_header("APLICAȚIE · PERIOADA SINODICĂ", 17)}
    <div class="prob-sheet">
      <div class="date-anchor-row">
        <span class="prob-index" style="margin:0;">Aplicația #4</span>
        <span class="date-anchor">3 MARTIE 2012</span>
      </div>
      <h2 class="prob-title">Când intră Marte din nou în mișcare retrogradă?</h2>
      <p class="prob-statement">
        Pe 3 martie 2012, Marte se afla în mișcare retrogradă (în jurul opoziției).
        Știind că perioada siderală a lui Marte este $T_M = 1{{,}}88\\,\\text{{ani}}$,
        configurația Soare–Pământ–Marte se repetă periodic.
      </p>
      <p class="prob-question">În jurul cărei date te aștepți ca Marte să reintre în mișcare retrogradă?</p>
      <div class="choices-row">
        <div class="choice-item"><span class="ch-let">a</span><span>27 noiembrie 2013</span></div>
        <div class="choice-item"><span class="ch-let">b</span><span>20 august 2012</span></div>
        <div class="choice-item"><span class="ch-let">c</span><span>22 aprilie 2014</span></div>
        <div class="choice-item"><span class="ch-let">d</span><span>13 iunie 2015</span></div>
      </div>
    </div>
    {source_footer("Sursă: Supernova Guide · USAAAO 2016, Q15")}
  </section>
''')

    # ------------------------------------------------------------------
    # SLIDE 18 — REZOLVARE #4 (Top Math + Bottom Calendar Vector Timeline)
    # ------------------------------------------------------------------
    slides.append(f'''
  <section class="slide slide-ivory" id="slide-18">
    {ivory_header("REZOLVARE · APLICAȚIA #4", 18)}
    <h2 class="slide-title">Rezolvare #4 — Următoarea opoziție a lui Marte</h2>
    <div class="s18-top">
      <div class="s18-math-col">
        <div class="step-row">
          <div class="step-n">01</div>
          <div class="step-content">
            <div class="step-desc">Mișcarea retrogradă se repetă o dată la o perioadă sinodică $S$:</div>
            <div class="step-math">$$\\frac{{1}}{{S}} = \\frac{{1}}{{T_\\oplus}} - \\frac{{1}}{{T_M}} = 1 - \\frac{{1}}{{1{{,}}88}} = \\frac{{0{{,}}88}}{{1{{,}}88}}\\,\\text{{ani}}^{{-1}}$$</div>
          </div>
        </div>
        <div class="step-row">
          <div class="step-n">02</div>
          <div class="step-content">
            <div class="step-math">$$S = \\frac{{1{{,}}88}}{{0{{,}}88}} \\approx 2{{,}}136\\,\\text{{ani}} \\approx 2\\,\\text{{ani}} + 50\\,\\text{{zile}} \\; (780\\,\\text{{zile}})$$</div>
          </div>
        </div>
      </div>
      <div class="s18-result-col">
        <div class="final-box" style="margin-top:0;">
          <span class="final-label">RĂSPUNS CORECT</span>
          <span class="final-val">(c) &nbsp;22 aprilie 2014</span>
        </div>
        <div class="trap-line" style="margin-top:22px;">
          <strong>Capcana de concurs:</strong> Nu aduna perioada siderală $T_M = 1{{,}}88\\,\\text{{ani}}$! Când Marte termină o tură, Pământul a trecut deja mai departe și are nevoie de încă ~3 luni ca să-l ajungă.
        </div>
      </div>
    </div>
    <div class="s18-timeline">
      {svg_solution_4_timeline()}
    </div>
    {source_footer("Sursă: Supernova Guide · USAAAO 2016, Q15")}
  </section>
''')

    # ------------------------------------------------------------------
    # SLIDE 19 — FIȘĂ DE BUZUNAR + KAHOOT BREAK (Clean 2-Column)
    # ------------------------------------------------------------------
    slides.append(f'''
  <section class="slide slide-ivory" id="slide-19">
    {ivory_header("SINTEZĂ & QUIZ INTERACTIV", 19)}
    <h2 class="slide-title">Fișă de buzunar — Cele 6 relații esențiale</h2>
    <div class="s19-grid">
      <div class="ledger-6">
        <div class="l6-row">
          <span class="l6-idx">01</span>
          <span class="l6-name">Periheliu &amp; Afeliu</span>
          <span class="l6-eq">$r_p = a(1 - e), \\quad r_a = a(1 + e)$</span>
        </div>
        <div class="l6-row">
          <span class="l6-idx">02</span>
          <span class="l6-name">Din distanțe extreme</span>
          <span class="l6-eq">$a = \\dfrac{{r_p + r_a}}{{2}}, \\quad e = \\dfrac{{r_a - r_p}}{{r_a + r_p}}$</span>
        </div>
        <div class="l6-row">
          <span class="l6-idx">03</span>
          <span class="l6-name">Kepler II (viteze extreme)</span>
          <span class="l6-eq">$r_p\\,v_p = r_a\\,v_a \\implies \\dfrac{{v_p}}{{v_a}} = \\dfrac{{1 + e}}{{1 - e}}$</span>
        </div>
        <div class="l6-row">
          <span class="l6-idx">04</span>
          <span class="l6-name">Kepler III (UA, ani, $M_\\odot$)</span>
          <span class="l6-eq">$T^2 = a^3 \\quad\\text{{(general: }}\\; T^2 = \\dfrac{{a^3}}{{M}}\\text{{)}}$</span>
        </div>
        <div class="l6-row">
          <span class="l6-idx">05</span>
          <span class="l6-name">Elongație maximă</span>
          <span class="l6-eq">$\\sin\\varepsilon_{{\\max}} = \\dfrac{{r_{{\\text{{inf}}}}}}{{r_{{\\text{{obs}}}}}}$</span>
        </div>
        <div class="l6-row">
          <span class="l6-idx">06</span>
          <span class="l6-name">Perioada sinodică</span>
          <span class="l6-eq">$\\dfrac{{1}}{{S}} = \\left|\\dfrac{{1}}{{T_1}} - \\dfrac{{1}}{{T_2}}\\right|$</span>
        </div>
      </div>
      <div class="kahoot-panel">
        <div class="kahoot-kicker">EXERCIȚIU LIVE</div>
        <div class="kahoot-title">Kahoot</div>
        <div class="accent-bar-verm" style="margin:22px 0;"></div>
        <p class="kahoot-sub">Pregătiți telefoanele.<br/><strong>10 întrebări rapide · 20 min</strong></p>
        <div class="kahoot-meta">
          <span>PIN pe ecran</span>
          <span>·</span>
          <span>Fără foi, doar intuiție &amp; calcul rapid</span>
        </div>
      </div>
    </div>
  </section>
''')

    # ------------------------------------------------------------------
    # SLIDE 20 — SUPERNOVA GUIDE (Clean Dark Editorial Closing + Real UI Capture)
    # ------------------------------------------------------------------
    slides.append('''
  <section class="slide slide-dark" id="slide-20">
    <header class="slide-header slide-header-dark">
      <span class="kicker">SUPERNOVA GUIDE · RESURSE DE ANTRENAMENT</span>
      <span class="slide-num">20 / 20</span>
    </header>
    <div class="s20-grid">
      <div class="s20-left">
        <div class="s20-brand">
          <img src="../../assets/img/supernova_logo.png" alt="Supernova Guide"/>
          <span>SUPERNOVA GUIDE</span>
        </div>
        <h2 class="s20-title">Vrei să continui<br/>și după tabără?</h2>
        <p class="s20-sub">Fără PDF-uri scanate din 2011 și link-uri moarte.</p>
        <div class="s20-list">
          <div class="s20-item">
            <span class="s20-num">01</span>
            <span><strong>Planetariu 3D &amp; 1v1 Arena</strong> — exersează cerul, constelațiile și obiectele Messier interactiv.</span>
          </div>
          <div class="s20-item">
            <span class="s20-num">02</span>
            <span><strong>Arhivă structurată cu rezolvări</strong> — inclusiv problemele de azi, ordonate pe dificultate.</span>
          </div>
          <div class="s20-item">
            <span class="s20-num">03</span>
            <span><strong>POTD zilnic</strong> — o problemă scurtă în fiecare zi ca să rămâi în formă până la județeană.</span>
          </div>
        </div>
        <div class="s20-bottom">
          <div>
            <div class="s20-url">supernovaguide.com</div>
            <div class="s20-handle">Gratuit · Matei Butnaru &amp; echipa Supernova</div>
          </div>
          <div class="qr-slot">
            <div class="qr-inner">QR CODE</div>
          </div>
        </div>
      </div>
      <figure class="s20-right">
        <div class="ui-frame">
          <img src="photos/ui_planetarium.png" alt="Interfața Planetariu 3D Supernova Guide"/>
        </div>
        <figcaption>supernovaguide.com/planetarium — captură reală din platformă</figcaption>
      </figure>
    </div>
  </section>
''')

    return f'''<!DOCTYPE html>
<html lang="ro">
<head>
  <meta charset="UTF-8"/>
  <meta name="viewport" content="width=1920, initial-scale=1.0"/>
  <link rel="icon" href="data:,"/>
  <title>Legile lui Kepler &amp; Mișcările Planetelor — Tabăra „Marin Dacian Bica” 2027 (J2)</title>

  <!-- Editorial Typography: Instrument Serif + Inter + JetBrains Mono -->
  <link rel="preconnect" href="https://fonts.googleapis.com"/>
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin/>
  <link href="https://fonts.googleapis.com/css2?family=Instrument+Serif:ital@0;1&family=Inter:wght@400;500;600;700&family=JetBrains+Mono:wght@400;500;600;700&display=swap" rel="stylesheet"/>

  <!-- Real Vector KaTeX -->
  <link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/katex.min.css"/>
  <script defer src="https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/katex.min.js"></script>
  <script defer src="https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/contrib/auto-render.min.js"></script>

  <style>
    :root {{
      --ivory: #F6F4EF;
      --ivory-tint: #EDEAE2;
      --ink: #121417;
      --slate: #525866;
      --rule: #D8D4CA;
      --cobalt: #1B4DFF;
      --vermilion: #D9480F;
      --space: #090A0D;
      --space-ink: #F8F9FA;
      --space-muted: #B6BCC8;
    }}

    @page {{
      size: 1920px 1080px;
      margin: 0;
    }}

    * {{
      box-sizing: border-box;
      margin: 0;
      padding: 0;
    }}

    html, body {{
      width: 1920px;
      background: #1B1D22;
      font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
      color: var(--ink);
      -webkit-font-smoothing: antialiased;
      print-color-adjust: exact;
      -webkit-print-color-adjust: exact;
    }}

    .slide {{
      width: 1920px;
      height: 1080px;
      position: relative;
      overflow: hidden;
      page-break-after: always;
      break-after: page;
    }}

    .slide-ivory {{
      background: var(--ivory);
      color: var(--ink);
      padding: 0 88px;
    }}

    .slide-photo {{
      background: var(--space);
      color: var(--space-ink);
    }}

    .slide-dark {{
      background: #0A0B0F;
      color: var(--space-ink);
      padding: 0 88px;
    }}

    /* Running Architectural Header */
    .slide-header {{
      height: 82px;
      display: flex;
      align-items: flex-end;
      justify-content: space-between;
      padding-bottom: 16px;
      border-bottom: 1px solid var(--rule);
    }}

    .slide-header-dark {{
      border-bottom-color: rgba(255, 255, 255, 0.14);
    }}

    .kicker {{
      font-family: 'Inter', sans-serif;
      font-size: 14px;
      font-weight: 600;
      letter-spacing: 0.13em;
      text-transform: uppercase;
      color: var(--slate);
    }}

    .slide-header-dark .kicker {{
      color: var(--space-muted);
    }}

    .slide-num {{
      font-family: 'JetBrains Mono', monospace;
      font-size: 14px;
      font-weight: 500;
      color: var(--slate);
    }}

    .slide-header-dark .slide-num {{
      color: var(--space-muted);
    }}

    .slide-footer {{
      position: absolute;
      left: 88px;
      bottom: 34px;
      font-size: 15px;
      color: var(--slate);
      letter-spacing: 0.01em;
    }}

    .slide-title {{
      font-family: 'Instrument Serif', Georgia, serif;
      font-weight: 400;
      font-size: 62px;
      line-height: 1.06;
      letter-spacing: -0.01em;
      color: var(--ink);
      margin-top: 34px;
      margin-bottom: 24px;
    }}

    .accent-bar-verm {{
      width: 56px;
      height: 3px;
      background: var(--vermilion);
    }}

    code {{
      font-family: 'JetBrains Mono', monospace;
      font-size: 0.88em;
      color: var(--ink);
    }}

    /* KaTeX typography polish */
    .katex {{
      font-size: 1.04em;
    }}
    .katex-display {{
      margin: 0 !important;
      text-align: left !important;
    }}
    .katex-display > .katex {{
      text-align: left !important;
    }}

    /* ================= SLIDE 01: COVER ================= */
    .bg-photo {{
      position: absolute;
      inset: 0;
      width: 100%;
      height: 100%;
      object-fit: cover;
    }}

    .scrim-cover {{
      position: absolute;
      inset: 0;
      background:
        linear-gradient(90deg, rgba(9,10,13,0.88) 0%, rgba(9,10,13,0.62) 48%, rgba(9,10,13,0.12) 100%),
        linear-gradient(0deg, rgba(9,10,13,0.86) 0%, rgba(9,10,13,0.22) 48%, rgba(9,10,13,0.08) 100%);
    }}

    .cover-content {{
      position: absolute;
      left: 96px;
      bottom: 108px;
      max-width: 1120px;
      z-index: 2;
    }}

    .cover-meta-top {{
      font-size: 16px;
      font-weight: 600;
      letter-spacing: 0.14em;
      text-transform: uppercase;
      color: #E2E5EC;
      margin-bottom: 26px;
    }}

    .cover-title {{
      font-family: 'Instrument Serif', Georgia, serif;
      font-weight: 400;
      font-size: 108px;
      line-height: 0.98;
      letter-spacing: -0.015em;
      color: #FFFFFF;
      margin-top: 24px;
      margin-bottom: 26px;
    }}

    .cover-subtitle {{
      font-size: 27px;
      font-weight: 400;
      line-height: 1.4;
      color: #D7DCE6;
      max-width: 780px;
      margin-bottom: 44px;
    }}

    .cover-author {{
      font-size: 22px;
      font-weight: 600;
      letter-spacing: 0.03em;
      color: #FFFFFF;
    }}

    .photo-credit {{
      position: absolute;
      right: 44px;
      bottom: 28px;
      z-index: 3;
      font-size: 14px;
      color: rgba(248, 249, 250, 0.72);
      letter-spacing: 0.02em;
    }}

    /* ================= SLIDE 02: 8 ARCMINUTES ================= */
    .s02-grid {{
      display: grid;
      grid-template-columns: 1.28fr 0.92fr;
      gap: 72px;
      margin-top: 42px;
      height: 890px;
      align-items: start;
    }}

    .hero-stat-row {{
      display: flex;
      align-items: center;
      gap: 34px;
      padding-bottom: 34px;
      border-bottom: 1px solid var(--rule);
    }}

    .giant-numeral {{
      font-family: 'Instrument Serif', Georgia, serif;
      font-size: 158px;
      line-height: 0.84;
      color: var(--vermilion);
      letter-spacing: -0.03em;
    }}

    .timeline-list {{
      margin-top: 12px;
    }}

    .tl-item {{
      display: grid;
      grid-template-columns: 165px 1fr;
      gap: 28px;
      padding: 30px 0;
      border-bottom: 1px solid var(--rule);
      align-items: baseline;
    }}

    .tl-item:last-child {{
      border-bottom: none;
    }}

    .tl-year {{
      font-family: 'JetBrains Mono', monospace;
      font-size: 20px;
      font-weight: 600;
      color: var(--slate);
    }}

    .tl-accent .tl-year {{
      color: var(--vermilion);
    }}

    .tl-body strong {{
      display: block;
      font-size: 27px;
      font-weight: 600;
      color: var(--ink);
      margin-bottom: 8px;
    }}

    .tl-body p {{
      font-size: 23px;
      line-height: 1.48;
      color: var(--slate);
    }}

    .tl-accent .tl-body p {{
      color: var(--ink);
    }}

    .s02-right {{
      display: flex;
      flex-direction: column;
      height: 868px;
    }}

    .archival-frame {{
      flex: 1;
      border: 1px solid var(--rule);
      background: #EAE6DC;
      padding: 14px;
      overflow: hidden;
      display: flex;
      align-items: center;
      justify-content: center;
    }}

    .archival-frame img {{
      width: 100%;
      height: 100%;
      object-fit: cover;
      object-position: center top;
    }}

    figcaption {{
      margin-top: 14px;
      font-size: 15px;
      line-height: 1.4;
      color: var(--slate);
    }}

    /* ================= SLIDE 03: CONICS ================= */
    .s03-grid {{
      display: grid;
      grid-template-columns: 1.62fr 0.94fr;
      gap: 56px;
      margin-top: 16px;
      height: 760px;
      align-items: center;
    }}

    .s03-svg {{
      width: 100%;
      height: 700px;
      border-right: 1px solid var(--rule);
      padding-right: 28px;
    }}

    .s03-table {{
      display: flex;
      flex-direction: column;
    }}

    .conic-row {{
      display: grid;
      grid-template-columns: 154px 1fr;
      gap: 20px;
      padding: 28px 0;
      border-bottom: 1px solid var(--rule);
      align-items: baseline;
    }}

    .conic-row:first-child {{
      border-top: 1px solid var(--rule);
    }}

    .conic-e {{
      font-size: 26px;
      font-weight: 600;
    }}

    .conic-info strong {{
      display: block;
      font-size: 26px;
      font-weight: 600;
      margin-bottom: 6px;
      color: var(--ink);
    }}

    .conic-info span {{
      font-size: 21px;
      line-height: 1.42;
      color: var(--slate);
    }}

    /* ================= SLIDE 04: ELLIPSE ANATOMY ================= */
    .s04-diagram {{
      width: 100%;
      height: 520px;
      margin-top: 6px;
    }}

    .s04-bottom {{
      margin-top: 22px;
      padding-top: 28px;
      border-top: 1px solid var(--rule);
      display: grid;
      grid-template-columns: 1fr 410px;
      gap: 52px;
      align-items: center;
    }}

    .eq-ledger {{
      display: grid;
      grid-template-columns: 1.05fr 1.05fr 1fr;
      gap: 32px;
    }}

    .eq-cell {{
      border-left: 2px solid var(--rule);
      padding-left: 22px;
    }}

    .eq-cell:first-child {{
      border-left-color: var(--cobalt);
    }}

    .eq-label {{
      display: block;
      font-size: 13px;
      font-weight: 600;
      letter-spacing: 0.11em;
      color: var(--slate);
      margin-bottom: 14px;
    }}

    .eq-math {{
      font-size: 25px;
      color: var(--ink);
    }}

    .margin-quote {{
      border-left: 3px solid var(--vermilion);
      padding: 6px 0 6px 26px;
      font-family: 'Instrument Serif', Georgia, serif;
      font-style: italic;
      font-size: 36px;
      line-height: 1.22;
      color: var(--ink);
    }}

    /* ================= SLIDE 05: KEPLER I & II ================= */
    .s05-grid {{
      display: grid;
      grid-template-columns: 1.25fr 0.95fr;
      gap: 56px;
      margin-top: 10px;
      height: 780px;
      align-items: center;
    }}

    .s05-svg {{
      width: 100%;
      height: 730px;
    }}

    .s05-right {{
      display: flex;
      flex-direction: column;
      gap: 32px;
      border-left: 1px solid var(--rule);
      padding-left: 52px;
    }}

    .law-block {{
      padding-bottom: 24px;
      border-bottom: 1px solid var(--rule);
    }}

    .law-num {{
      font-size: 14px;
      font-weight: 700;
      letter-spacing: 0.12em;
      color: var(--cobalt);
      margin-bottom: 12px;
    }}

    .law-block p {{
      font-size: 26px;
      line-height: 1.44;
      color: var(--ink);
    }}

    .law-formula {{
      margin-top: 18px;
      font-size: 32px;
      color: var(--ink);
    }}

    .corollary-box {{
      background: var(--ivory-tint);
      border-left: 4px solid var(--vermilion);
      padding: 26px 30px;
    }}

    .cor-label {{
      font-size: 14px;
      font-weight: 700;
      letter-spacing: 0.11em;
      color: var(--vermilion);
      margin-bottom: 16px;
    }}

    .cor-math {{
      font-size: 28px;
      color: var(--ink);
    }}

    /* ================= SLIDE 06: KEPLER III HERO ================= */
    .s06-wrap {{
      display: flex;
      flex-direction: column;
      align-items: center;
      text-align: center;
      padding-top: 56px;
      height: 960px;
    }}

    .s06-top-note {{
      font-family: 'Instrument Serif', Georgia, serif;
      font-size: 46px;
      color: var(--ink);
      margin-bottom: 26px;
    }}

    .s06-general {{
      font-size: 34px;
      color: var(--slate);
      margin-bottom: 14px;
    }}

    .s06-general .katex-display,
    .s06-general .katex-display > .katex,
    .s06-hero-eq .katex-display,
    .s06-hero-eq .katex-display > .katex {{
      text-align: center !important;
    }}

    .s06-hero-eq {{
      font-size: 124px;
      color: var(--cobalt);
      margin: 10px 0 26px;
    }}

    .s06-units {{
      display: flex;
      gap: 24px;
      align-items: center;
      font-size: 25px;
      color: var(--ink);
      padding-bottom: 58px;
      border-bottom: 1px solid var(--rule);
      width: 100%;
      justify-content: center;
    }}

    .s06-units .sep {{
      color: var(--slate);
    }}

    .s06-bottom-grid {{
      display: grid;
      grid-template-columns: 1fr 1fr;
      gap: 72px;
      width: 100%;
      margin-top: 48px;
      text-align: left;
    }}

    .s06-annot {{
      padding-left: 28px;
      border-left: 2px solid var(--rule);
    }}

    .s06-annot-accent {{
      border-left: 3px solid var(--vermilion);
    }}

    .annot-kicker {{
      font-size: 14px;
      font-weight: 700;
      letter-spacing: 0.12em;
      color: var(--slate);
      margin-bottom: 14px;
    }}

    .s06-annot-accent .annot-kicker {{
      color: var(--vermilion);
    }}

    .s06-annot p {{
      font-size: 24px;
      line-height: 1.48;
      color: var(--ink);
    }}

    .annot-eq {{
      font-size: 36px;
      margin: 8px 0 12px;
      color: var(--ink);
    }}

    .annot-eq .katex-display {{
      text-align: left !important;
    }}

    /* ================= PROBLEM SHEETS (SLIDES 07, 14, 17) ================= */
    .prob-sheet {{
      margin: 78px 0 0 88px;
      max-width: 1460px;
    }}

    .prob-index {{
      font-family: 'JetBrains Mono', monospace;
      font-size: 19px;
      font-weight: 600;
      color: var(--cobalt);
      letter-spacing: 0.06em;
      text-transform: uppercase;
      margin-bottom: 18px;
    }}

    .date-anchor-row {{
      display: flex;
      align-items: center;
      gap: 32px;
      margin-bottom: 20px;
    }}

    .date-anchor {{
      font-family: 'JetBrains Mono', monospace;
      font-size: 18px;
      font-weight: 600;
      color: var(--vermilion);
      padding-left: 24px;
      border-left: 2px solid var(--vermilion);
      letter-spacing: 0.08em;
    }}

    .prob-title {{
      font-family: 'Instrument Serif', Georgia, serif;
      font-weight: 400;
      font-size: 74px;
      line-height: 1.05;
      color: var(--ink);
      margin-bottom: 42px;
    }}

    .prob-statement {{
      font-size: 31px;
      line-height: 1.54;
      color: var(--ink);
      max-width: 1320px;
      margin-bottom: 34px;
    }}

    .prob-question {{
      font-size: 32px;
      font-weight: 600;
      line-height: 1.4;
      color: var(--cobalt);
      margin-bottom: 54px;
    }}

    .choices-row {{
      display: grid;
      grid-template-columns: repeat(4, 1fr);
      gap: 28px;
      border-top: 1px solid var(--rule);
      border-bottom: 1px solid var(--rule);
      padding: 34px 0;
    }}

    .choices-5 {{
      grid-template-columns: repeat(5, 1fr);
    }}

    .choice-item {{
      display: flex;
      align-items: baseline;
      gap: 16px;
      font-size: 28px;
      font-weight: 500;
      color: var(--ink);
    }}

    .ch-let {{
      font-family: 'JetBrains Mono', monospace;
      font-size: 20px;
      font-weight: 700;
      color: var(--slate);
      text-transform: uppercase;
    }}

    /* ================= SOLUTION SHEETS (SLIDES 08, 10, 15, 18) ================= */
    .sol-grid {{
      display: grid;
      grid-template-columns: 1.52fr 0.88fr;
      gap: 64px;
      margin-top: 32px;
      align-items: start;
    }}

    .sol-steps {{
      display: flex;
      flex-direction: column;
      gap: 34px;
    }}

    .step-row {{
      display: grid;
      grid-template-columns: 62px 1fr;
      gap: 22px;
      align-items: baseline;
      padding-bottom: 26px;
      border-bottom: 1px solid var(--rule);
    }}

    .step-n {{
      font-family: 'JetBrains Mono', monospace;
      font-size: 20px;
      font-weight: 600;
      color: var(--cobalt);
    }}

    .step-desc {{
      font-size: 25px;
      line-height: 1.44;
      color: var(--ink);
      margin-bottom: 16px;
    }}

    .step-math {{
      font-size: 32px;
      color: var(--ink);
    }}

    .final-box {{
      display: inline-flex;
      align-items: baseline;
      gap: 28px;
      background: var(--ivory-tint);
      border-left: 4px solid var(--cobalt);
      padding: 24px 36px;
      margin-top: 8px;
      align-self: flex-start;
    }}

    .final-label {{
      font-size: 14px;
      font-weight: 700;
      letter-spacing: 0.12em;
      color: var(--cobalt);
    }}

    .final-val {{
      font-size: 36px;
      font-weight: 700;
      color: var(--ink);
    }}

    .sol-aside {{
      border-left: 1px solid var(--rule);
      padding-left: 48px;
    }}

    .aside-kicker {{
      font-size: 14px;
      font-weight: 700;
      letter-spacing: 0.12em;
      color: var(--cobalt);
      margin-bottom: 12px;
    }}

    .aside-kicker.verm {{
      color: var(--vermilion);
    }}

    .sol-aside p {{
      font-size: 23px;
      line-height: 1.48;
      color: var(--ink);
    }}

    .aside-math {{
      font-size: 28px;
      margin-top: 12px;
      color: var(--ink);
    }}

    .aside-rule {{
      height: 1px;
      background: var(--rule);
      margin: 28px 0;
    }}

    /* ================= SLIDE 09: CONCEPTUAL TRAP POSTER ================= */
    .trap-poster {{
      max-width: 1280px;
      margin: 72px auto 0;
      text-align: center;
    }}

    .trap-eyebrow {{
      display: inline-block;
      font-family: 'JetBrains Mono', monospace;
      font-size: 17px;
      font-weight: 700;
      letter-spacing: 0.12em;
      color: var(--vermilion);
      border-top: 3px solid var(--vermilion);
      padding-top: 14px;
      margin-bottom: 24px;
    }}

    .trap-title {{
      font-family: 'Instrument Serif', Georgia, serif;
      font-weight: 400;
      font-size: 74px;
      line-height: 1.06;
      color: var(--ink);
      margin-bottom: 34px;
    }}

    .trap-statement {{
      font-size: 29px;
      line-height: 1.5;
      color: var(--ink);
      max-width: 1120px;
      margin: 0 auto 30px;
    }}

    .choices-grid-2x2 {{
      display: grid;
      grid-template-columns: 1fr 1fr;
      gap: 24px 44px;
      max-width: 920px;
      margin: 0 auto;
      border-top: 1px solid var(--rule);
      padding-top: 34px;
    }}

    .choice-card {{
      display: flex;
      align-items: baseline;
      gap: 22px;
      padding: 20px 26px;
      border-bottom: 1px solid var(--rule);
      font-size: 30px;
      font-weight: 500;
      text-align: left;
    }}

    /* ================= SLIDE 10: TRAP DISMANTLE ================= */
    .s10-grid {{
      display: grid;
      grid-template-columns: 1.08fr 1fr;
      gap: 72px;
      margin-top: 40px;
      align-items: start;
    }}

    .s10-left {{
      display: flex;
      flex-direction: column;
      gap: 32px;
    }}

    .s10-right {{
      border-left: 3px solid var(--vermilion);
      padding-left: 44px;
    }}

    .trap-item {{
      display: grid;
      grid-template-columns: 36px 1fr;
      gap: 18px;
      padding: 26px 0;
      border-bottom: 1px solid var(--rule);
      align-items: start;
    }}

    .trap-item:last-child {{
      border-bottom: none;
    }}

    .trap-x {{
      font-family: 'JetBrains Mono', monospace;
      font-size: 30px;
      font-weight: 700;
      color: var(--vermilion);
      line-height: 1.05;
    }}

    .trap-item > div > strong {{
      display: block;
      font-size: 25px;
      font-weight: 600;
      color: var(--ink);
      margin-bottom: 8px;
    }}

    .trap-item p {{
      font-size: 22px;
      line-height: 1.48;
      color: var(--slate);
    }}

    .trap-item p strong {{
      color: var(--ink);
      font-weight: 600;
    }}

    /* ================= SLIDE 11: SECTION BREAK ================= */
    .scrim-break {{
      position: absolute;
      inset: 0;
      background:
        linear-gradient(125deg, rgba(9,10,13,0.88) 0%, rgba(9,10,13,0.52) 48%, rgba(9,10,13,0.08) 100%);
    }}

    .break-content {{
      position: absolute;
      left: 96px;
      top: 128px;
      max-width: 1020px;
      z-index: 2;
    }}

    .break-kicker {{
      font-family: 'JetBrains Mono', monospace;
      font-size: 18px;
      font-weight: 600;
      letter-spacing: 0.16em;
      color: #D7DCE6;
      margin-bottom: 22px;
    }}

    .break-title {{
      font-family: 'Instrument Serif', Georgia, serif;
      font-weight: 400;
      font-size: 94px;
      line-height: 1.02;
      color: #FFFFFF;
      margin: 26px 0 28px;
    }}

    .break-sub {{
      font-size: 28px;
      line-height: 1.44;
      color: #D7DCE6;
      max-width: 760px;
    }}

    /* ================= SLIDE 12: DUAL CONFIGURATIONS ================= */
    .s12-grid {{
      display: grid;
      grid-template-columns: 1fr 1px 1fr;
      gap: 44px;
      margin-top: 16px;
      height: 785px;
      align-items: start;
    }}

    .s12-divider {{
      background: var(--rule);
      height: 100%;
    }}

    .col-subhead {{
      display: flex;
      justify-content: space-between;
      align-items: baseline;
      padding-bottom: 12px;
      border-bottom: 1px solid var(--rule);
      margin-bottom: 12px;
    }}

    .col-tag {{
      font-size: 15px;
      font-weight: 700;
      letter-spacing: 0.11em;
      color: var(--cobalt);
    }}

    .col-ex {{
      font-size: 20px;
      color: var(--slate);
    }}

    .s12-svg {{
      height: 575px;
      width: 100%;
    }}

    .s12-note {{
      font-size: 22px;
      line-height: 1.42;
      color: var(--ink);
      padding-top: 14px;
      border-top: 1px solid var(--rule);
    }}

    /* ================= SLIDE 13: RETROGRADE & ASTEROIDS ================= */
    .s13-grid {{
      display: grid;
      grid-template-columns: 1.12fr 0.96fr;
      gap: 56px;
      margin-top: 18px;
      height: 785px;
      align-items: stretch;
    }}

    .s13-left {{
      display: flex;
      flex-direction: column;
      justify-content: flex-start;
      gap: 38px;
    }}

    .s13-block p {{
      font-size: 23px;
      line-height: 1.46;
      color: var(--ink);
    }}

    .ast-list {{
      display: flex;
      flex-direction: column;
      gap: 14px;
      font-size: 22px;
      line-height: 1.42;
      color: var(--ink);
    }}

    .bica-strip {{
      margin-top: auto;
      display: grid;
      grid-template-columns: 118px 1fr;
      gap: 24px;
      align-items: center;
      background: var(--ivory-tint);
      border-left: 4px solid var(--vermilion);
      padding: 18px 24px;
    }}

    .bica-thumb {{
      width: 118px;
      height: 118px;
      object-fit: cover;
      background: #000;
    }}

    .bica-name {{
      font-family: 'Instrument Serif', Georgia, serif;
      font-size: 32px;
      color: var(--ink);
      margin-bottom: 4px;
    }}

    .bica-text p {{
      font-size: 21px;
      line-height: 1.4;
      color: var(--ink);
      margin-bottom: 6px;
    }}

    .bica-credit {{
      display: block;
      font-size: 13px;
      color: var(--slate);
    }}

    .s13-right {{
      display: flex;
      flex-direction: column;
    }}

    .dark-aperture {{
      flex: 1;
      background: #06070A;
      overflow: hidden;
      display: flex;
      align-items: center;
      justify-content: center;
      border: 1px solid var(--rule);
    }}

    .dark-aperture img {{
      width: 100%;
      height: 100%;
      object-fit: contain;
    }}

    /* ================= SLIDE 15: SOLUTION #3 ================= */
    .s15-grid {{
      display: grid;
      grid-template-columns: 0.92fr 1.18fr;
      gap: 56px;
      margin-top: 20px;
      align-items: center;
    }}

    .s15-svg {{
      height: 620px;
      border-right: 1px solid var(--rule);
      padding-right: 28px;
    }}

    .s15-right {{
      display: flex;
      flex-direction: column;
      gap: 24px;
    }}

    .trap-line {{
      font-size: 22px;
      line-height: 1.46;
      color: var(--ink);
      border-left: 3px solid var(--vermilion);
      padding-left: 20px;
      margin-top: 6px;
    }}

    .trap-line strong {{
      color: var(--vermilion);
    }}

    /* ================= SLIDE 16: SYNODIC CLOCK ================= */
    .s16-grid {{
      display: grid;
      grid-template-columns: 1.04fr 1fr;
      gap: 56px;
      margin-top: 14px;
      height: 775px;
      align-items: center;
    }}

    .s16-svg {{
      height: 680px;
      border-right: 1px solid var(--rule);
      padding-right: 24px;
    }}

    .s16-right {{
      display: flex;
      flex-direction: column;
      gap: 30px;
    }}

    .def-pair {{
      display: grid;
      grid-template-columns: 1fr 1fr;
      gap: 28px;
      padding-bottom: 26px;
      border-bottom: 1px solid var(--rule);
    }}

    .def-pair strong {{
      display: block;
      font-size: 24px;
      font-weight: 600;
      margin-bottom: 8px;
      color: var(--ink);
    }}

    .def-pair p {{
      font-size: 21px;
      line-height: 1.44;
      color: var(--slate);
    }}

    .syn-deriv {{
      padding-bottom: 24px;
      border-bottom: 1px solid var(--rule);
    }}

    .syn-hero {{
      margin-top: 24px;
      font-size: 46px;
      color: var(--cobalt);
    }}

    .intuition-strip {{
      background: var(--ivory-tint);
      border-left: 4px solid var(--vermilion);
      padding: 20px 26px;
      font-size: 23px;
      line-height: 1.46;
      color: var(--ink);
    }}

    /* ================= SLIDE 18: SOLUTION #4 ================= */
    .s18-top {{
      display: grid;
      grid-template-columns: 1.32fr 0.88fr;
      gap: 56px;
      margin-top: 26px;
      align-items: start;
    }}

    .s18-math-col {{
      display: flex;
      flex-direction: column;
      gap: 26px;
    }}

    .s18-result-col {{
      border-left: 1px solid var(--rule);
      padding-left: 44px;
    }}

    .s18-timeline {{
      margin-top: 38px;
      padding-top: 22px;
      border-top: 1px solid var(--rule);
      height: 235px;
    }}

    /* ================= SLIDE 19: SUMMARY + KAHOOT ================= */
    .s19-grid {{
      display: grid;
      grid-template-columns: 1.48fr 0.82fr;
      gap: 64px;
      margin-top: 26px;
      height: 760px;
      align-items: stretch;
    }}

    .ledger-6 {{
      display: flex;
      flex-direction: column;
      justify-content: space-between;
    }}

    .l6-row {{
      display: grid;
      grid-template-columns: 54px 310px 1fr;
      gap: 20px;
      align-items: center;
      padding: 20px 0;
      border-bottom: 1px solid var(--rule);
    }}

    .l6-row:first-child {{
      border-top: 1px solid var(--rule);
    }}

    .l6-idx {{
      font-family: 'JetBrains Mono', monospace;
      font-size: 18px;
      font-weight: 600;
      color: var(--cobalt);
    }}

    .l6-name {{
      font-size: 22px;
      font-weight: 600;
      color: var(--ink);
    }}

    .l6-eq {{
      font-size: 26px;
      color: var(--ink);
    }}

    .kahoot-panel {{
      background: var(--ink);
      color: var(--space-ink);
      padding: 62px 54px;
      display: flex;
      flex-direction: column;
      justify-content: center;
    }}

    .kahoot-kicker {{
      font-family: 'JetBrains Mono', monospace;
      font-size: 15px;
      font-weight: 600;
      letter-spacing: 0.16em;
      color: var(--space-muted);
      margin-bottom: 12px;
    }}

    .kahoot-title {{
      font-family: 'Instrument Serif', Georgia, serif;
      font-size: 92px;
      line-height: 0.96;
      color: #FFFFFF;
    }}

    .kahoot-sub {{
      font-size: 27px;
      line-height: 1.48;
      color: #E2E5EC;
      margin-bottom: 36px;
    }}

    .kahoot-meta {{
      display: flex;
      flex-wrap: wrap;
      gap: 12px;
      padding-top: 24px;
      border-top: 1px solid rgba(255, 255, 255, 0.16);
      font-family: 'JetBrains Mono', monospace;
      font-size: 15px;
      color: var(--space-muted);
    }}

    /* ================= SLIDE 20: SUPERNOVA GUIDE ================= */
    .s20-grid {{
      display: grid;
      grid-template-columns: 0.92fr 1.12fr;
      gap: 64px;
      margin-top: 46px;
      height: 870px;
      align-items: center;
    }}

    .s20-brand {{
      display: flex;
      align-items: center;
      gap: 16px;
      margin-bottom: 24px;
    }}

    .s20-brand img {{
      width: 52px;
      height: 52px;
      object-fit: contain;
    }}

    .s20-brand span {{
      font-family: 'JetBrains Mono', monospace;
      font-size: 16px;
      font-weight: 600;
      letter-spacing: 0.15em;
      color: #E2E5EC;
    }}

    .s20-title {{
      font-family: 'Instrument Serif', Georgia, serif;
      font-weight: 400;
      font-size: 76px;
      line-height: 1.02;
      color: #FFFFFF;
      margin-bottom: 18px;
    }}

    .s20-sub {{
      font-size: 24px;
      line-height: 1.42;
      color: #D9480F;
      font-weight: 500;
      margin-bottom: 34px;
    }}

    .s20-list {{
      display: flex;
      flex-direction: column;
      border-top: 1px solid rgba(255, 255, 255, 0.14);
      margin-bottom: 36px;
    }}

    .s20-item {{
      display: grid;
      grid-template-columns: 44px 1fr;
      gap: 16px;
      padding: 20px 0;
      border-bottom: 1px solid rgba(255, 255, 255, 0.14);
      font-size: 22px;
      line-height: 1.42;
      color: #D7DCE6;
    }}

    .s20-item strong {{
      color: #FFFFFF;
    }}

    .s20-num {{
      font-family: 'JetBrains Mono', monospace;
      font-size: 16px;
      font-weight: 600;
      color: #6B8AFF;
      padding-top: 3px;
    }}

    .s20-bottom {{
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 24px;
    }}

    .s20-url {{
      font-family: 'JetBrains Mono', monospace;
      font-size: 32px;
      font-weight: 600;
      color: #FFFFFF;
      margin-bottom: 6px;
    }}

    .s20-handle {{
      font-size: 16px;
      color: var(--space-muted);
    }}

    .qr-slot {{
      width: 122px;
      height: 122px;
      border: 1.5px dashed rgba(255, 255, 255, 0.42);
      display: flex;
      align-items: center;
      justify-content: center;
      flex-shrink: 0;
    }}

    .qr-inner {{
      font-family: 'JetBrains Mono', monospace;
      font-size: 13px;
      letter-spacing: 0.1em;
      color: rgba(255, 255, 255, 0.65);
    }}

    .s20-right {{
      display: flex;
      flex-direction: column;
    }}

    .ui-frame {{
      border: 1px solid rgba(255, 255, 255, 0.18);
      background: #06070A;
      overflow: hidden;
    }}

    .ui-frame img {{
      display: block;
      width: 100%;
      height: auto;
    }}

    .s20-right figcaption {{
      color: var(--space-muted);
      margin-top: 14px;
      font-size: 15px;
    }}
  </style>
</head>
<body>
{''.join(slides)}

  <script>
    window.__DECK_READY = false;
    window.addEventListener('load', async () => {{
      try {{
        if (window.renderMathInElement) {{
          renderMathInElement(document.body, {{
            delimiters: [
              {{ left: '$$', right: '$$', display: true }},
              {{ left: '$', right: '$', display: false }}
            ],
            throwOnError: true
          }});
        }}
        await document.fonts.ready;
        const imgs = Array.from(document.images);
        await Promise.all(imgs.map(img => img.complete ? Promise.resolve() : new Promise(res => {{ img.onload = res; img.onerror = res; }})));
        window.__DECK_READY = true;
      }} catch (err) {{
        window.__DECK_ERROR = String(err);
        console.error('Deck render error:', err);
      }}
    }});
  </script>
</body>
</html>
'''


if __name__ == "__main__":
    html = build_html()
    OUT_HTML.write_text(html, encoding="utf-8")
    print(f"Wrote {OUT_HTML} ({len(html):,} bytes)")
