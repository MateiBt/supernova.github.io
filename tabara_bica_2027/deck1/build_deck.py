#!/usr/bin/env python3
"""
Builds tabara_bica_2027/deck1/deck1.html — Authentic Dark-Space 16:9 Astronomy Lecture Deck
(38 progressive-reveal slides) for Tabăra Națională „Marin Dacian Bica” 2027 (Juniori J2).

Visual style: Pure black (#000000) & deep night-sky space (#050814), human-made Keynote/PowerPoint
classroom lecture feel (inspired by Mihail Sandu's Astronomie și Astrofizică + NASA/ESO visuals).
Zero eyebrow tags, zero numbered step circles, zero slide counters, zero bordered UI cards.
All mathematical curves, equal-area Kepler sectors, tangent triangles, and orbits are exact.
"""

import math
from pathlib import Path

OUT_HTML = Path(__file__).parent / "deck1.html"


# ==============================================================================
# 1. EXACT ANALYTICAL INLINE SVGs FOR PURE #000000 BLACK SPACE
# Palette: White #FFFFFF, Sky-Blue #5CB8FF, Solar Gold #FFD166 / #F59E0B, Coral #FF7B72
# ==============================================================================

def svg_epicycle() -> str:
    """Slide 02: Ptolemy's geocentric deferent + epicycle schematic on pure black."""
    W, H = 760, 620
    cx, cy = 380.0, 292.0
    R_def = 188.0
    r_epi = 66.0
    ang_c = math.radians(-38)
    ex = cx + R_def * math.cos(ang_c)
    ey = cy + R_def * math.sin(ang_c)
    ang_p = math.radians(32)
    px = ex + r_epi * math.cos(ang_p)
    py = ey + r_epi * math.sin(ang_p)

    pts = []
    steps = 480
    for i in range(steps + 1):
        t = 2 * math.pi * i / steps
        x = cx + R_def * math.cos(t) + r_epi * math.cos(5.0 * t)
        y = cy + R_def * math.sin(t) + r_epi * math.sin(5.0 * t)
        pts.append((x, y))
    loop_d = f"M {pts[0][0]:.1f},{pts[0][1]:.1f} " + " ".join(f"L {x:.1f},{y:.1f}" for x, y in pts[1:]) + " Z"

    return f'''<svg viewBox="0 0 {W} {H}" width="100%" height="100%" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Modelul geocentric cu deferent și epiciclu">
  <path d="{loop_d}" fill="none" stroke="#FF7B72" stroke-width="1.6" stroke-dasharray="5 6" opacity="0.55"/>
  <circle cx="{cx}" cy="{cy}" r="{R_def}" fill="none" stroke="#5CB8FF" stroke-width="2.4"/>
  <circle cx="{ex:.1f}" cy="{ey:.1f}" r="{r_epi}" fill="rgba(255, 209, 102, 0.06)" stroke="#FFD166" stroke-width="2.4"/>

  <line x1="{cx}" y1="{cy}" x2="{ex:.1f}" y2="{ey:.1f}" stroke="#94A3B8" stroke-width="1.5" stroke-dasharray="5 5"/>
  <line x1="{ex:.1f}" y1="{ey:.1f}" x2="{px:.1f}" y2="{py:.1f}" stroke="#FFD166" stroke-width="1.8"/>

  <circle cx="{cx}" cy="{cy}" r="22" fill="rgba(92, 184, 255, 0.18)"/>
  <circle cx="{cx}" cy="{cy}" r="11" fill="#5CB8FF"/>
  <text x="{cx}" y="{cy + 38}" text-anchor="middle" font-family="Inter, sans-serif" font-size="21" font-weight="600" fill="#5CB8FF">Pământ</text>

  <circle cx="{ex:.1f}" cy="{ey:.1f}" r="4.5" fill="#FFD166"/>

  <circle cx="{px:.1f}" cy="{py:.1f}" r="9" fill="#FF7B72"/>
  <text x="{px + 18:.1f}" y="{py + 7:.1f}" font-family="Inter, sans-serif" font-size="21" font-weight="600" fill="#FF7B72">Planetă</text>

  <text x="{cx - R_def + 8:.1f}" y="{cy + R_def - 16:.1f}" text-anchor="end" font-family="Inter, sans-serif" font-size="20" font-weight="600" fill="#5CB8FF">Deferent</text>
  <text x="{ex + 10:.1f}" y="{ey - r_epi - 16:.1f}" text-anchor="middle" font-family="Inter, sans-serif" font-size="20" font-weight="600" fill="#FFD166">Epiciclu</text>
  <text x="{cx}" y="{H - 12}" text-anchor="middle" font-family="Inter, sans-serif" font-size="18" fill="#94A3B8">Traiectoria rezultantă forma bucle (linia punctată roșie)</text>
</svg>'''


def svg_conics_family(mode: str = "all") -> str:
    """
    Slides 05, 06, 07: Exact confocal conics e = 0, 0.6, 1.0, 1.4 on pure #000000 black.
    """
    W, H = 980, 720
    fx, fy = 240.0, 360.0
    q = 104.0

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
        d = f"M {pts[0][0]:.2f},{pts[0][1]:.2f} " + " ".join(f"L {x:.2f},{y:.2f}" for x, y in pts[1:])
        return d + (" Z" if closed else "")

    def clipped_open(e: float, x_max: float = 935.0, y_pad: float = 34.0) -> str:
        t_asym = math.acos(-1.0 / e) if e > 1.0 else math.pi
        t_lim = t_asym - 0.02
        pts = []
        for i in range(601):
            t = -t_lim + 2.0 * t_lim * i / 600
            denom = 1.0 + e * math.cos(t)
            if denom <= 1e-4:
                continue
            x, y = conic_xy(e, t)
            if x <= x_max and y_pad <= y <= H - y_pad:
                pts.append((x, y))
        return f"M {pts[0][0]:.2f},{pts[0][1]:.2f} " + " ".join(f"L {x:.2f},{y:.2f}" for x, y in pts[1:])

    p_circ = conic_path(0.0, 0, 2 * math.pi, 240, closed=True)
    p_ell = conic_path(0.60, 0, 2 * math.pi, 360, closed=True)
    p_par = clipped_open(1.0, x_max=935.0, y_pad=34.0)
    p_hyp = clipped_open(1.4, x_max=935.0, y_pad=28.0)

    ell_pt = conic_xy(0.60, math.radians(146))
    par_pt = conic_xy(1.00, math.radians(105))
    hyp_pt = conic_xy(1.40, math.radians(82))
    px_peri = fx - q

    op_closed = "1.0" if mode in ("all", "closed") else "0.22"
    op_open = "1.0" if mode in ("all", "open") else "0.22"
    fill_ell = "rgba(92, 184, 255, 0.08)" if mode in ("all", "closed") else "rgba(92, 184, 255, 0.02)"

    return f'''<svg viewBox="0 0 {W} {H}" width="100%" height="100%" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Secțiunile conice cu focar comun">
  <line x1="36" y1="{fy}" x2="940" y2="{fy}" stroke="rgba(255,255,255,0.16)" stroke-width="1.2"/>
  <line x1="{fx}" y1="36" x2="{fx}" y2="{H-36}" stroke="rgba(255,255,255,0.12)" stroke-width="1.1" stroke-dasharray="4 6"/>
  <path d="{p_ell}" fill="{fill_ell}" stroke="none"/>

  <g opacity="{op_open}">
    <path d="{p_hyp}" fill="none" stroke="#FF7B72" stroke-width="3.0" stroke-linecap="round"/>
    <path d="{p_par}" fill="none" stroke="#CBD5E1" stroke-width="2.6" stroke-dasharray="10 7" stroke-linecap="round"/>

    <circle cx="{par_pt[0]:.1f}" cy="{par_pt[1]:.1f}" r="4.5" fill="#CBD5E1"/>
    <line x1="{par_pt[0]:.1f}" y1="{par_pt[1]:.1f}" x2="{par_pt[0] + 58:.1f}" y2="{par_pt[1] - 24:.1f}" stroke="#CBD5E1" stroke-width="1.5"/>
    <text x="{par_pt[0] + 68:.1f}" y="{par_pt[1] - 18:.1f}" font-family="Inter, sans-serif" font-size="20" font-weight="600" fill="#E2E8F0">e = 1  (Parabolă)</text>

    <circle cx="{hyp_pt[0]:.1f}" cy="{hyp_pt[1]:.1f}" r="4.5" fill="#FF7B72"/>
    <line x1="{hyp_pt[0]:.1f}" y1="{hyp_pt[1]:.1f}" x2="{hyp_pt[0] - 46:.1f}" y2="{hyp_pt[1] - 14:.1f}" stroke="#FF7B72" stroke-width="1.5"/>
    <text x="{hyp_pt[0] - 56:.1f}" y="{hyp_pt[1] - 20:.1f}" text-anchor="end" font-family="Inter, sans-serif" font-size="20" font-weight="700" fill="#FF7B72">e = 1,4</text>
    <text x="{hyp_pt[0] - 56:.1f}" y="{hyp_pt[1] + 5:.1f}" text-anchor="end" font-family="Inter, sans-serif" font-size="18" fill="#FF7B72">Hiperbolă</text>
  </g>

  <g opacity="{op_closed}">
    <path d="{p_ell}" fill="none" stroke="#5CB8FF" stroke-width="3.2" stroke-linecap="round"/>
    <path d="{p_circ}" fill="none" stroke="#FFFFFF" stroke-width="2.6" stroke-linecap="round"/>

    <text x="{fx + 10}" y="{fy - q - 16:.1f}" font-family="Inter, sans-serif" font-size="19" font-weight="600" fill="#FFFFFF">e = 0  (Cerc)</text>

    <circle cx="{ell_pt[0]:.1f}" cy="{ell_pt[1]:.1f}" r="4.5" fill="#5CB8FF"/>
    <line x1="{ell_pt[0]:.1f}" y1="{ell_pt[1]:.1f}" x2="{ell_pt[0] + 56:.1f}" y2="{ell_pt[1] - 32:.1f}" stroke="#5CB8FF" stroke-width="1.5"/>
    <text x="{ell_pt[0] + 66:.1f}" y="{ell_pt[1] - 34:.1f}" font-family="Inter, sans-serif" font-size="20" font-weight="700" fill="#5CB8FF">e = 0,6</text>
    <text x="{ell_pt[0] + 66:.1f}" y="{ell_pt[1] - 10:.1f}" font-family="Inter, sans-serif" font-size="18" fill="#5CB8FF">Elipsă</text>
  </g>

  <circle cx="{px_peri:.1f}" cy="{fy}" r="6" fill="#000000" stroke="#FFFFFF" stroke-width="2.4"/>
  <text x="{px_peri - 16:.1f}" y="{fy - 14:.1f}" text-anchor="end" font-family="Inter, sans-serif" font-size="19" font-weight="600" fill="#F1F5F9">Periheliu</text>
  <text x="{px_peri - 16:.1f}" y="{fy + 22:.1f}" text-anchor="end" font-family="Inter, sans-serif" font-size="16" fill="#94A3B8">rₚ comun</text>

  <circle cx="{fx}" cy="{fy}" r="22" fill="rgba(255, 209, 102, 0.22)"/>
  <circle cx="{fx}" cy="{fy}" r="10" fill="#FFD166"/>
  <text x="{fx + 16}" y="{fy - 14}" font-family="Inter, sans-serif" font-size="21" font-weight="700" fill="#FFD166">F</text>
  <text x="{fx}" y="{fy + 34}" text-anchor="middle" font-family="Inter, sans-serif" font-size="16" font-weight="500" fill="#FFD166" stroke="#000000" stroke-width="4" paint-order="stroke">Soare (focar)</text>
</svg>'''


def svg_ellipse_anatomy(stage: int = 1) -> str:
    """
    Slides 08 & 09: Exact ellipse (e = 0.65) on pure #000000 black.
    Split brackets around text — zero background rectangles!
    """
    W, H = 1720, 500
    cx, cy = 860.0, 232.0
    e = 0.65
    a = 244.0
    b = a * math.sqrt(1.0 - e**2)
    c = a * e
    f1x = cx - c
    f2x = cx + c
    px_left = cx - a
    px_right = cx + a

    t_pl = math.radians(-46)
    plx = cx + a * math.cos(t_pl)
    ply = cy + b * math.sin(t_pl)

    y_dim_top = cy - b - 28.0
    y_dim_bot = cy + b + 34.0
    mid_c = (f1x + cx) / 2.0
    mid_a = (cx + px_right) / 2.0

    stage2_svg = ""
    if stage >= 2:
        stage2_svg = f'''
  <line x1="{px_left:.1f}" y1="{cy + 12}" x2="{px_left:.1f}" y2="{y_dim_bot + 8}" stroke="#FF7B72" stroke-width="1.3" stroke-dasharray="4 4" opacity="0.65"/>
  <line x1="{f1x:.1f}" y1="{cy + 46}" x2="{f1x:.1f}" y2="{y_dim_bot + 8}" stroke="#94A3B8" stroke-width="1.3" stroke-dasharray="4 4" opacity="0.65"/>
  <line x1="{px_right:.1f}" y1="{cy + 12}" x2="{px_right:.1f}" y2="{y_dim_bot + 8}" stroke="#5CB8FF" stroke-width="1.3" stroke-dasharray="4 4" opacity="0.65"/>

  <line x1="{px_left:.1f}" y1="{y_dim_bot:.1f}" x2="{f1x - 4:.1f}" y2="{y_dim_bot:.1f}" stroke="#FF7B72" stroke-width="2.8"/>
  <line x1="{px_left:.1f}" y1="{y_dim_bot - 8:.1f}" x2="{px_left:.1f}" y2="{y_dim_bot + 8:.1f}" stroke="#FF7B72" stroke-width="2.8"/>
  <line x1="{f1x - 4:.1f}" y1="{y_dim_bot - 8:.1f}" x2="{f1x - 4:.1f}" y2="{y_dim_bot + 8:.1f}" stroke="#FF7B72" stroke-width="2.8"/>
  <text x="{(px_left + f1x)/2:.1f}" y="{y_dim_bot + 36:.1f}" text-anchor="middle" font-family="Inter, sans-serif" font-size="22" font-weight="700" fill="#FF7B72">rₚ = a(1 − e)</text>

  <line x1="{f1x + 4:.1f}" y1="{y_dim_bot:.1f}" x2="{px_right:.1f}" y2="{y_dim_bot:.1f}" stroke="#5CB8FF" stroke-width="2.8"/>
  <line x1="{f1x + 4:.1f}" y1="{y_dim_bot - 8:.1f}" x2="{f1x + 4:.1f}" y2="{y_dim_bot + 8:.1f}" stroke="#5CB8FF" stroke-width="2.8"/>
  <line x1="{px_right:.1f}" y1="{y_dim_bot - 8:.1f}" x2="{px_right:.1f}" y2="{y_dim_bot + 8:.1f}" stroke="#5CB8FF" stroke-width="2.8"/>
  <text x="{(f1x + px_right)/2:.1f}" y="{y_dim_bot + 36:.1f}" text-anchor="middle" font-family="Inter, sans-serif" font-size="22" font-weight="700" fill="#5CB8FF">rₐ = a(1 + e)</text>
'''

    op_axes = "1.0" if stage == 1 else "0.52"
    op_ends = "0.55" if stage == 1 else "1.0"

    return f'''<svg viewBox="0 0 {W} {H}" width="100%" height="100%" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Elementele geometrice ale elipsei">
  <line x1="{px_left - 84:.1f}" y1="{cy}" x2="{px_right + 84:.1f}" y2="{cy}" stroke="rgba(255,255,255,0.20)" stroke-width="1.4"/>
  <line x1="{cx}" y1="{cy - b - 34:.1f}" x2="{cx}" y2="{cy + b + 18:.1f}" stroke="rgba(255,255,255,0.16)" stroke-width="1.3" stroke-dasharray="5 5"/>

  <ellipse cx="{cx}" cy="{cy}" rx="{a:.2f}" ry="{b:.2f}" fill="rgba(92, 184, 255, 0.05)" stroke="#5CB8FF" stroke-width="3.2"/>

  <g opacity="{op_axes}">
    <line x1="{f1x:.2f}" y1="{cy}" x2="{plx:.2f}" y2="{ply:.2f}" stroke="rgba(255,255,255,0.32)" stroke-width="1.4" stroke-dasharray="4 4"/>
    <line x1="{f2x:.2f}" y1="{cy}" x2="{plx:.2f}" y2="{ply:.2f}" stroke="rgba(255,255,255,0.18)" stroke-width="1.2" stroke-dasharray="4 4"/>

    <!-- Semi-minor axis b -->
    <line x1="{cx}" y1="{cy}" x2="{cx}" y2="{cy - b:.2f}" stroke="#FFFFFF" stroke-width="2.6"/>
    <line x1="{cx - 7}" y1="{cy - b:.2f}" x2="{cx + 7}" y2="{cy - b:.2f}" stroke="#FFFFFF" stroke-width="2.2"/>
    <text x="{cx - 18}" y="{cy - b/2 + 8:.1f}" text-anchor="end" font-family="Inter, sans-serif" font-style="italic" font-size="28" font-weight="600" fill="#FFFFFF">b</text>

    <!-- Semi-major axis a above (split line, zero rect!) -->
    <line x1="{cx}" y1="{y_dim_top:.1f}" x2="{mid_a - 22:.1f}" y2="{y_dim_top:.1f}" stroke="#FFFFFF" stroke-width="2"/>
    <line x1="{mid_a + 22:.1f}" y1="{y_dim_top:.1f}" x2="{px_right:.1f}" y2="{y_dim_top:.1f}" stroke="#FFFFFF" stroke-width="2"/>
    <line x1="{cx}" y1="{y_dim_top - 8:.1f}" x2="{cx}" y2="{y_dim_top + 8:.1f}" stroke="#FFFFFF" stroke-width="2"/>
    <line x1="{px_right:.1f}" y1="{y_dim_top + 8:.1f}" x2="{px_right:.1f}" y2="{cy - 10:.1f}" stroke="rgba(255,255,255,0.25)" stroke-width="1.2" stroke-dasharray="3 4"/>
    <line x1="{px_right:.1f}" y1="{y_dim_top - 8:.1f}" x2="{px_right:.1f}" y2="{y_dim_top + 8:.1f}" stroke="#FFFFFF" stroke-width="2"/>
    <text x="{mid_a:.1f}" y="{y_dim_top + 8:.1f}" text-anchor="middle" font-family="Inter, sans-serif" font-style="italic" font-size="28" font-weight="600" fill="#FFFFFF">a</text>

    <!-- Focal distance c = ae (split line cleanly around text, ZERO dark box!) -->
    <line x1="{f1x:.1f}" y1="{cy - 44:.1f}" x2="{mid_c - 44:.1f}" y2="{cy - 44:.1f}" stroke="#FFD166" stroke-width="2"/>
    <line x1="{mid_c + 44:.1f}" y1="{cy - 44:.1f}" x2="{cx:.1f}" y2="{cy - 44:.1f}" stroke="#FFD166" stroke-width="2"/>
    <line x1="{f1x:.1f}" y1="{cy - 51:.1f}" x2="{f1x:.1f}" y2="{cy - 18:.1f}" stroke="rgba(255,209,102,0.5)" stroke-width="1.2" stroke-dasharray="3 3"/>
    <line x1="{f1x:.1f}" y1="{cy - 51:.1f}" x2="{f1x:.1f}" y2="{cy - 37:.1f}" stroke="#FFD166" stroke-width="2"/>
    <line x1="{cx:.1f}" y1="{cy - 51:.1f}" x2="{cx:.1f}" y2="{cy - 37:.1f}" stroke="#FFD166" stroke-width="2"/>
    <text x="{mid_c:.1f}" y="{cy - 37:.1f}" text-anchor="middle" font-family="Inter, sans-serif" font-size="20" font-weight="600" fill="#FFD166">c = a · e</text>

    <!-- Planet -->
    <circle cx="{plx:.2f}" cy="{ply:.2f}" r="8" fill="#FFFFFF"/>
    <text x="{plx + 16:.1f}" y="{ply - 10:.1f}" font-family="Inter, sans-serif" font-size="19" font-weight="600" fill="#F1F5F9">Planetă</text>
  </g>

  <circle cx="{f1x:.2f}" cy="{cy}" r="22" fill="rgba(255, 209, 102, 0.24)"/>
  <circle cx="{f1x:.2f}" cy="{cy}" r="11" fill="#FFD166"/>
  <text x="{f1x:.2f}" y="{cy + 40}" text-anchor="middle" font-family="Inter, sans-serif" font-size="19" font-weight="700" fill="#FFD166">F₁ (Soare)</text>

  <circle cx="{cx}" cy="{cy}" r="5" fill="#FFFFFF"/>
  <text x="{cx + 14}" y="{cy + 26}" font-family="Inter, sans-serif" font-size="19" font-weight="600" fill="#FFFFFF">O</text>

  <circle cx="{f2x:.2f}" cy="{cy}" r="6.5" fill="#000000" stroke="#94A3B8" stroke-width="2.2"/>
  <text x="{f2x:.2f}" y="{cy + 36}" text-anchor="middle" font-family="Inter, sans-serif" font-size="18" fill="#94A3B8">F₂ (focar gol)</text>

  <g opacity="{op_ends}">
    <circle cx="{px_left:.2f}" cy="{cy}" r="8" fill="#FF7B72"/>
    <text x="{px_left - 22:.1f}" y="{cy - 8}" text-anchor="end" font-family="Inter, sans-serif" font-size="23" font-weight="700" fill="#FF7B72">Periheliu</text>
    <text x="{px_left - 22:.1f}" y="{cy + 20}" text-anchor="end" font-family="Inter, sans-serif" font-size="17" fill="#94A3B8">cel mai aproape de Soare</text>

    <circle cx="{px_right:.2f}" cy="{cy}" r="8" fill="#5CB8FF"/>
    <text x="{px_right + 22:.1f}" y="{cy - 8}" text-anchor="start" font-family="Inter, sans-serif" font-size="23" font-weight="700" fill="#5CB8FF">Afeliu</text>
    <text x="{px_right + 22:.1f}" y="{cy + 20}" text-anchor="start" font-family="Inter, sans-serif" font-size="17" fill="#94A3B8">cel mai departe de Soare</text>
  </g>

  {stage2_svg}
</svg>'''


def svg_kepler_first_law() -> str:
    """Slide 11: Unclipped large Kepler I orbital diagram on pure black space."""
    W, H = 1660, 460
    cx, cy = 830.0, 232.0
    e = 0.56
    a = 236.0
    b = a * math.sqrt(1.0 - e**2)   # 195.5 px -> top at y=36.5, bottom at y=427.5 (zero clipping!)
    c = a * e                       # 132.2 px
    f1x, f2x = cx - c, cx + c
    t_pl = math.radians(-34)
    plx = cx + a * math.cos(t_pl)
    ply = cy + b * math.sin(t_pl)

    return f'''<svg viewBox="0 0 {W} {H}" width="100%" height="100%" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Legea I a lui Kepler: orbita eliptică cu Soarele în focar">
  <defs>
    <radialGradient id="sun-glow-k1" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="#FFF3C4" stop-opacity="1"/>
      <stop offset="35%" stop-color="#FFD166" stop-opacity="0.9"/>
      <stop offset="100%" stop-color="#F59E0B" stop-opacity="0"/>
    </radialGradient>
    <marker id="arr-k1" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="#5CB8FF"/>
    </marker>
  </defs>

  <line x1="{cx - a - 70}" y1="{cy}" x2="{cx + a + 70}" y2="{cy}" stroke="rgba(255,255,255,0.14)" stroke-width="1.3" stroke-dasharray="6 6"/>

  <ellipse cx="{cx}" cy="{cy}" rx="{a:.1f}" ry="{b:.1f}" fill="rgba(92, 184, 255, 0.05)" stroke="#5CB8FF" stroke-width="3.2"/>

  <line x1="{f1x:.1f}" y1="{cy}" x2="{plx:.1f}" y2="{ply:.1f}" stroke="rgba(255,209,102,0.65)" stroke-width="2" stroke-dasharray="6 5"/>

  <circle cx="{f1x:.1f}" cy="{cy}" r="40" fill="url(#sun-glow-k1)"/>
  <circle cx="{f1x:.1f}" cy="{cy}" r="13.5" fill="#FFD166"/>
  <text x="{f1x:.1f}" y="{cy + 48}" text-anchor="middle" font-family="Inter, sans-serif" font-size="21" font-weight="700" fill="#FFD166">Soare (focarul F₁)</text>

  <circle cx="{cx}" cy="{cy}" r="4.5" fill="#94A3B8"/>
  <text x="{cx}" y="{cy + 30}" text-anchor="middle" font-family="Inter, sans-serif" font-size="18" fill="#94A3B8">Centrul O</text>

  <circle cx="{f2x:.1f}" cy="{cy}" r="6.5" fill="#000000" stroke="#94A3B8" stroke-width="2"/>
  <text x="{f2x:.1f}" y="{cy + 36}" text-anchor="middle" font-family="Inter, sans-serif" font-size="18" fill="#94A3B8">Focarul gol F₂</text>

  <circle cx="{plx:.1f}" cy="{ply:.1f}" r="10.5" fill="#FFFFFF"/>
  <text x="{plx + 22:.1f}" y="{ply - 10:.1f}" font-family="Inter, sans-serif" font-size="22" font-weight="600" fill="#FFFFFF">Planetă</text>

  <path d="M {cx + 42},{cy - b:.1f} A {a},{b:.1f} 0 0,0 {cx - 42},{cy - b:.1f}" fill="none" stroke="#5CB8FF" stroke-width="2.6" marker-end="url(#arr-k1)"/>
</svg>'''


def svg_kepler_equal_areas(stage: int = 1) -> str:
    """
    Slides 12 & 13: Exact Kepler II equal-area sectors (e = 0.60, ΔA1 = ΔA2 verified to 1e-7)
    on pure #000000 black.
    """
    W, H = 940, 700
    cx, cy = 485.0, 348.0
    e = 0.60
    a = 325.0
    b = a * math.sqrt(1.0 - e**2)
    c = a * e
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
        return f"M {f1x:.2f},{f1y:.2f} L {pts[0][0]:.2f},{pts[0][1]:.2f} " + " ".join(f"L {x:.2f},{y:.2f}" for x, y in pts[1:]) + " Z"

    sec_p = sector_path(-Ep, Ep, 90)
    sec_a = sector_path(Ea1, Ea2, 50)

    px_p, py_p = pt(0.0)
    px_a, py_a = pt(math.pi)
    vp_len = 160.0
    va_len = 40.0

    sec_op = "1.0" if stage == 1 else "0.52"
    vel_block = ""
    if stage >= 2:
        vel_block = f'''
  <line x1="{px_p:.1f}" y1="{py_p:.1f}" x2="{px_p:.1f}" y2="{py_p + vp_len:.1f}" stroke="#FF7B72" stroke-width="4" marker-end="url(#arr-k2-cor)"/>
  <text x="{px_p - 18:.1f}" y="{py_p + 96:.1f}" text-anchor="end" font-family="Inter, sans-serif" font-size="25" font-weight="700" fill="#FF7B72">vₚ</text>
  <text x="{px_p - 18:.1f}" y="{py_p + 124:.1f}" text-anchor="end" font-family="Inter, sans-serif" font-size="17" fill="#CBD5E1">viteză maximă</text>

  <line x1="{px_a:.1f}" y1="{py_a:.1f}" x2="{px_a:.1f}" y2="{py_a - va_len:.1f}" stroke="#5CB8FF" stroke-width="4" marker-end="url(#arr-k2-sky)"/>
  <text x="{px_a + 20:.1f}" y="{py_a - 24:.1f}" text-anchor="start" font-family="Inter, sans-serif" font-size="25" font-weight="700" fill="#5CB8FF">vₐ</text>
  <text x="{px_a + 20:.1f}" y="{py_a - 2:.1f}" text-anchor="start" font-family="Inter, sans-serif" font-size="17" fill="#CBD5E1">minimă</text>

  <path d="M {px_p + 14:.1f},{py_p:.1f} L {px_p + 14:.1f},{py_p + 14:.1f} L {px_p:.1f},{py_p + 14:.1f}" fill="none" stroke="#FF7B72" stroke-width="2"/>
  <path d="M {px_a - 14:.1f},{py_a:.1f} L {px_a - 14:.1f},{py_a - 14:.1f} L {px_a:.1f},{py_a - 14:.1f}" fill="none" stroke="#5CB8FF" stroke-width="2"/>
'''

    return f'''<svg viewBox="0 0 {W} {H}" width="100%" height="100%" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Legea a II-a a lui Kepler: arii egale în timpi egali">
  <defs>
    <marker id="arr-k2-cor" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="#FF7B72"/>
    </marker>
    <marker id="arr-k2-sky" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="#5CB8FF"/>
    </marker>
  </defs>

  <line x1="95" y1="{cy}" x2="875" y2="{cy}" stroke="rgba(255,255,255,0.16)" stroke-width="1.3" stroke-dasharray="5 5"/>

  <g opacity="{sec_op}">
    <path d="{sec_p}" fill="rgba(255, 123, 114, 0.24)" stroke="#FF7B72" stroke-width="2.2"/>
    <path d="{sec_a}" fill="rgba(92, 184, 255, 0.22)" stroke="#5CB8FF" stroke-width="2.2"/>
    <text x="{(f1x + px_p)/2 + 4:.1f}" y="{cy - 44:.1f}" text-anchor="middle" font-family="Inter, sans-serif" font-size="23" font-weight="700" fill="#FF7B72">ΔA₁</text>
    <text x="{(f1x + px_a)/2 + 86:.1f}" y="{cy - 6:.1f}" text-anchor="middle" font-family="Inter, sans-serif" font-size="23" font-weight="700" fill="#5CB8FF">ΔA₂</text>
  </g>

  <ellipse cx="{cx}" cy="{cy}" rx="{a:.1f}" ry="{b:.1f}" fill="none" stroke="#FFFFFF" stroke-width="2.8"/>

  <circle cx="{f1x:.1f}" cy="{f1y:.1f}" r="24" fill="rgba(255, 209, 102, 0.24)"/>
  <circle cx="{f1x:.1f}" cy="{f1y:.1f}" r="11.5" fill="#FFD166"/>
  <text x="{f1x + 18:.1f}" y="{f1y - 18:.1f}" font-family="Inter, sans-serif" font-size="20" font-weight="700" fill="#FFD166">Soare (F₁)</text>

  <circle cx="{px_p:.1f}" cy="{py_p:.1f}" r="8" fill="#FF7B72"/>
  <text x="{px_p - 18:.1f}" y="{py_p - 14:.1f}" text-anchor="end" font-family="Inter, sans-serif" font-size="21" font-weight="700" fill="#FF7B72">Periheliu</text>
  <text x="{px_p - 18:.1f}" y="{py_p + 14:.1f}" text-anchor="end" font-family="Inter, sans-serif" font-size="17" fill="#94A3B8">rₚ minim</text>

  <circle cx="{px_a:.1f}" cy="{py_a:.1f}" r="8" fill="#5CB8FF"/>
  <text x="{px_a + 18:.1f}" y="{py_a + 26:.1f}" text-anchor="start" font-family="Inter, sans-serif" font-size="21" font-weight="700" fill="#5CB8FF">Afeliu</text>
  <text x="{px_a + 18:.1f}" y="{py_a + 52:.1f}" text-anchor="start" font-family="Inter, sans-serif" font-size="17" fill="#94A3B8">rₐ maxim</text>

  {vel_block}

  <path d="M 526,88 A 325,260 0 0,0 448,89" fill="none" stroke="#94A3B8" stroke-width="2" marker-end="url(#arr-k2-sky)"/>
  <text x="485" y="66" text-anchor="middle" font-family="Inter, sans-serif" font-size="16" fill="#94A3B8">sensul de revoluție</text>
  <text x="485" y="680" text-anchor="middle" font-family="Inter, sans-serif" font-size="18" fill="#94A3B8">ΔA₁ = ΔA₂ în același interval de timp Δt (calcul exact pentru e = 0,60)</text>
</svg>'''


def svg_inner_vs_outer() -> str:
    """Slide 20: Clean Solar System overview with zero label-ring overlaps."""
    W, H = 900, 700
    cx, cy = 450.0, 328.0
    # (name, radius, color, angle_deg, is_earth, label_dx, label_dy, text_anchor)
    orbits = [
        ("Mercur", 76, "#94A3B8", -62, False, 0, -16, "middle"),
        ("Venus", 124, "#CBD5E1", 32, False, 0, 26, "middle"),
        ("Pământ (1 UA)", 182, "#5CB8FF", -90, True, 0, -18, "middle"),
        ("Marte", 238, "#FF7B72", 34, False, 0, 28, "middle"),
        ("Jupiter", 296, "#FFD166", -18, False, 18, 6, "start"),
    ]
    ring_els = []
    label_els = []
    for name, r, col, ang_deg, is_earth, ldx, ldy, anchor in orbits:
        sw = "3.4" if is_earth else "1.8"
        dash = "" if is_earth else 'stroke-dasharray="5 5"' if name in ("Mercur", "Venus") else ""
        rad = math.radians(ang_deg)
        px = cx + r * math.cos(rad)
        py = cy + r * math.sin(rad)
        pr = "9" if is_earth else "7"
        ring_els.append(
            f'  <circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{col}" stroke-width="{sw}" {dash} opacity="{"1" if is_earth else "0.75"}"/>'
        )
        label_els.append(f'''  <circle cx="{px:.1f}" cy="{py:.1f}" r="{pr}" fill="{col}"/>
  <text x="{px + ldx:.1f}" y="{py + ldy:.1f}" text-anchor="{anchor}" font-family="Inter, sans-serif" font-size="18" font-weight="{"700" if is_earth else "500"}" fill="{col}" stroke="#050814" stroke-width="5" paint-order="stroke">{name}</text>''')

    return f'''<svg viewBox="0 0 {W} {H}" width="100%" height="100%" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Planete interioare și planete exterioare față de orbita Pământului">
  <circle cx="{cx}" cy="{cy}" r="182" fill="rgba(92, 184, 255, 0.08)" stroke="none"/>

{chr(10).join(ring_els)}

{chr(10).join(label_els)}

  <circle cx="{cx}" cy="{cy}" r="22" fill="rgba(255, 209, 102, 0.25)"/>
  <circle cx="{cx}" cy="{cy}" r="11" fill="#FFD166"/>

  <!-- Clean non-overlapping zone labels -->
  <text x="{cx}" y="{cy + 154}" text-anchor="middle" font-family="Inter, sans-serif" font-size="16" font-weight="600" fill="#5CB8FF">Interioare (a &lt; 1 UA)</text>
  <text x="{cx}" y="{cy + 332}" text-anchor="middle" font-family="Inter, sans-serif" font-size="18" font-weight="600" fill="#FFD166">Planete exterioare (a &gt; 1 UA)</text>
</svg>'''


def svg_configurations_inferior(stage: int = 1) -> str:
    """
    Slides 21 & 22: Exact inferior planet configurations on pure #000000 black.
    stage=1: Highlights Inferior & Superior Conjunctions.
    stage=2: Highlights exact 90° tangent right triangles & Eastern/Western Greatest Elongation.
    """
    W, H = 860, 650
    sx, sy = 430.0, 300.0
    R_earth = 250.0
    r_inf = 162.0

    ex, ey = sx, sy + R_earth
    sin_eps = r_inf / R_earth
    eps_rad = math.asin(sin_eps)
    dy_p = (r_inf * r_inf) / R_earth
    dx_p = r_inf * math.sqrt(1.0 - sin_eps**2)
    pL_x, pL_y = sx - dx_p, sy + dy_p
    pR_x, pR_y = sx + dx_p, sy + dy_p

    uL_x, uL_y = (sx - pL_x) / r_inf, (sy - pL_y) / r_inf
    d_ep = math.hypot(ex - pL_x, ey - pL_y)
    vL_x, vL_y = (ex - pL_x) / d_ep, (ey - pL_y) / d_ep
    sz = 15.0
    ra_L = f"M {pL_x+uL_x*sz:.1f},{pL_y+uL_y*sz:.1f} L {pL_x+(uL_x+vL_x)*sz:.1f},{pL_y+(uL_y+vL_y)*sz:.1f} L {pL_x+vL_x*sz:.1f},{pL_y+vL_y*sz:.1f}"

    arc_r = 62.0
    a1x, a1y = ex, ey - arc_r
    a2x, a2y = ex - arc_r * math.sin(eps_rad), ey - arc_r * math.cos(eps_rad)

    op_conj = "1.0" if stage == 1 else "0.35"
    stage2_svg = ""
    if stage >= 2:
        stage2_svg = f'''
  <!-- Exact right triangle at Greatest Eastern Elongation -->
  <polygon points="{sx},{sy} {pL_x:.1f},{pL_y:.1f} {ex},{ey}" fill="rgba(255, 209, 102, 0.12)"/>
  <line x1="{sx}" y1="{sy}" x2="{pL_x:.1f}" y2="{pL_y:.1f}" stroke="#FFD166" stroke-width="2.8"/>
  <line x1="{ex}" y1="{ey}" x2="{pL_x:.1f}" y2="{pL_y:.1f}" stroke="#FFD166" stroke-width="2.8"/>
  <path d="{ra_L}" fill="none" stroke="#FFD166" stroke-width="2.2"/>

  <!-- Symmetric Western tangent -->
  <line x1="{ex}" y1="{ey}" x2="{pR_x:.1f}" y2="{pR_y:.1f}" stroke="rgba(255,255,255,0.42)" stroke-width="1.6" stroke-dasharray="5 5"/>

  <!-- Angle arc ε_max -->
  <path d="M {a1x:.1f},{a1y:.1f} A {arc_r},{arc_r} 0 0,0 {a2x:.1f},{a2y:.1f}" fill="none" stroke="#FFD166" stroke-width="2.6"/>
  <text x="{ex - 30:.1f}" y="{ey - 72:.1f}" text-anchor="middle" font-family="Inter, sans-serif" font-size="21" font-weight="700" fill="#FFD166" stroke="#000000" stroke-width="4" paint-order="stroke">εₘₐₓ</text>

  <!-- Side labels r and R -->
  <text x="{(sx + pL_x)/2 - 10:.1f}" y="{(sy + pL_y)/2 - 14:.1f}" text-anchor="end" font-family="Inter, sans-serif" font-style="italic" font-size="25" font-weight="600" fill="#FFD166">r</text>
  <text x="{sx + 14:.1f}" y="{sy + 102:.1f}" font-family="Inter, sans-serif" font-style="italic" font-size="24" fill="#CBD5E1">R</text>

  <!-- Greatest Elongation points & labels -->
  <circle cx="{pL_x:.1f}" cy="{pL_y:.1f}" r="8.5" fill="#FFD166"/>
  <text x="{pL_x - 18:.1f}" y="{pL_y - 8:.1f}" text-anchor="end" font-family="Inter, sans-serif" font-size="20" font-weight="700" fill="#FFD166">Elongație maximă</text>
  <text x="{pL_x - 18:.1f}" y="{pL_y + 18:.1f}" text-anchor="end" font-family="Inter, sans-serif" font-size="17" fill="#CBD5E1">estică (seara) · 90°</text>

  <circle cx="{pR_x:.1f}" cy="{pR_y:.1f}" r="7.5" fill="#FFFFFF"/>
  <text x="{pR_x + 18:.1f}" y="{pR_y - 8:.1f}" text-anchor="start" font-family="Inter, sans-serif" font-size="20" font-weight="600" fill="#FFFFFF">Elongație maximă</text>
  <text x="{pR_x + 18:.1f}" y="{pR_y + 18:.1f}" text-anchor="start" font-family="Inter, sans-serif" font-size="17" fill="#94A3B8">vestică (dimineața)</text>
'''

    return f'''<svg viewBox="0 0 {W} {H}" width="100%" height="100%" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Configurațiile planetelor interioare">
  <!-- Orbits -->
  <circle cx="{sx}" cy="{sy}" r="{R_earth}" fill="none" stroke="rgba(255,255,255,0.28)" stroke-width="2" stroke-dasharray="7 6"/>
  <circle cx="{sx}" cy="{sy}" r="{r_inf}" fill="rgba(92, 184, 255, 0.06)" stroke="#5CB8FF" stroke-width="2.8"/>

  <!-- Conjunction line -->
  <line x1="{sx}" y1="{sy - r_inf - 24}" x2="{ex}" y2="{ey}" stroke="rgba(255,255,255,0.35)" stroke-width="1.6" stroke-dasharray="5 5"/>

  <!-- Sun -->
  <circle cx="{sx}" cy="{sy}" r="22" fill="rgba(255, 209, 102, 0.24)"/>
  <circle cx="{sx}" cy="{sy}" r="11" fill="#FFD166"/>
  <text x="{sx + 20}" y="{sy + 7}" font-family="Inter, sans-serif" font-size="19" font-weight="700" fill="#FFD166">Soare</text>

  <!-- Earth -->
  <circle cx="{ex}" cy="{ey}" r="10" fill="#5CB8FF"/>
  <text x="{ex}" y="{ey + 36}" text-anchor="middle" font-family="Inter, sans-serif" font-size="21" font-weight="700" fill="#5CB8FF">Pământ</text>

  <!-- Conjunction points -->
  <g opacity="{op_conj}">
    <circle cx="{sx}" cy="{sy - r_inf}" r="8" fill="#FFFFFF"/>
    <text x="{sx}" y="{sy - r_inf - 28}" text-anchor="middle" font-family="Inter, sans-serif" font-size="21" font-weight="700" fill="#FFFFFF">Conjuncție superioară</text>

    <circle cx="{sx}" cy="{sy + r_inf}" r="8" fill="#FF7B72"/>
    <text x="{sx + 18}" y="{sy + r_inf + 30}" text-anchor="start" font-family="Inter, sans-serif" font-size="20" font-weight="700" fill="#FF7B72" stroke="#000000" stroke-width="5" paint-order="stroke">Conjuncție inferioară</text>
  </g>

  {stage2_svg}
</svg>'''


def svg_configurations_superior(stage: int = 1) -> str:
    """
    Slides 23 & 24: Exact superior planet configurations on pure #000000 black.
    stage=1: Highlights Opposition (180°) & Conjunction (0°).
    stage=2: Highlights exact East & West Quadratures (90° AT EARTH!).
    """
    W, H = 860, 650
    sx, sy = 430.0, 300.0
    r_earth = 122.0
    R_sup = 248.0

    ex, ey = sx, sy + r_earth
    dx_q = math.sqrt(R_sup**2 - r_earth**2)
    qL_x, qL_y = sx - dx_q, ey
    qR_x, qR_y = sx + dx_q, ey
    opp_x, opp_y = sx, sy + R_sup
    conj_x, conj_y = sx, sy - R_sup

    op_opp = "1.0" if stage == 1 else "0.38"
    stage2_svg = ""
    if stage >= 2:
        stage2_svg = f'''
  <!-- Exact Quadrature line through EARTH (90° at Earth!) -->
  <line x1="{qL_x:.1f}" y1="{ey}" x2="{qR_x:.1f}" y2="{ey}" stroke="#5CB8FF" stroke-width="2.4" stroke-dasharray="6 5"/>
  <path d="M {ex - 16},{ey} L {ex - 16},{ey - 16} L {ex},{ey - 16}" fill="none" stroke="#5CB8FF" stroke-width="2.2"/>
  <path d="M {ex + 16},{ey} L {ex + 16},{ey - 16} L {ex},{ey - 16}" fill="none" stroke="#5CB8FF" stroke-width="2.2"/>

  <circle cx="{qL_x:.1f}" cy="{qL_y:.1f}" r="8.5" fill="#5CB8FF"/>
  <text x="{qL_x - 16:.1f}" y="{qL_y - 8:.1f}" text-anchor="end" font-family="Inter, sans-serif" font-size="20" font-weight="700" fill="#5CB8FF">Cuadratură</text>
  <text x="{qL_x - 16:.1f}" y="{qL_y + 18:.1f}" text-anchor="end" font-family="Inter, sans-serif" font-size="17" fill="#CBD5E1">estică (90°)</text>

  <circle cx="{qR_x:.1f}" cy="{qR_y:.1f}" r="8.5" fill="#5CB8FF"/>
  <text x="{qR_x + 16:.1f}" y="{qR_y - 8:.1f}" text-anchor="start" font-family="Inter, sans-serif" font-size="20" font-weight="700" fill="#5CB8FF">Cuadratură</text>
  <text x="{qR_x + 16:.1f}" y="{qR_y + 18:.1f}" text-anchor="start" font-family="Inter, sans-serif" font-size="17" fill="#CBD5E1">vestică (90°)</text>
'''

    return f'''<svg viewBox="0 0 {W} {H}" width="100%" height="100%" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Configurațiile planetelor exterioare">
  <!-- Orbits -->
  <circle cx="{sx}" cy="{sy}" r="{R_sup}" fill="none" stroke="#FFFFFF" stroke-width="2.8"/>
  <circle cx="{sx}" cy="{sy}" r="{r_earth}" fill="rgba(92, 184, 255, 0.06)" stroke="#5CB8FF" stroke-width="2.4"/>

  <!-- Axis -->
  <line x1="{sx}" y1="{conj_y}" x2="{sx}" y2="{opp_y}" stroke="rgba(255,255,255,0.32)" stroke-width="1.6" stroke-dasharray="5 5"/>

  <!-- Opposition & Conjunction highlight -->
  <g opacity="{op_opp}">
    <line x1="{ex}" y1="{ey}" x2="{opp_x}" y2="{opp_y}" stroke="#FFD166" stroke-width="3.6"/>
    <circle cx="{conj_x}" cy="{conj_y}" r="8" fill="#FFFFFF"/>
    <text x="{conj_x}" y="{conj_y - 22}" text-anchor="middle" font-family="Inter, sans-serif" font-size="21" font-weight="700" fill="#FFFFFF">Conjuncție (în spatele Soarelui)</text>

    <circle cx="{opp_x}" cy="{opp_y}" r="16" fill="rgba(255, 209, 102, 0.24)"/>
    <circle cx="{opp_x}" cy="{opp_y}" r="8.5" fill="#FFD166"/>
    <text x="{opp_x}" y="{opp_y + 36}" text-anchor="middle" font-family="Inter, sans-serif" font-size="22" font-weight="700" fill="#FFD166">Opoziție (180°)</text>
    <text x="{opp_x}" y="{opp_y + 62}" text-anchor="middle" font-family="Inter, sans-serif" font-size="17" fill="#CBD5E1">distanța minimă R − r · vizibilă toată noaptea</text>
  </g>

  {stage2_svg}

  <!-- Sun -->
  <circle cx="{sx}" cy="{sy}" r="22" fill="rgba(255, 209, 102, 0.24)"/>
  <circle cx="{sx}" cy="{sy}" r="11" fill="#FFD166"/>
  <text x="{sx + 20}" y="{sy + 7}" font-family="Inter, sans-serif" font-size="19" font-weight="700" fill="#FFD166">Soare</text>

  <!-- Earth (clean open space below-right) -->
  <circle cx="{ex}" cy="{ey}" r="9.5" fill="#5CB8FF"/>
  <text x="{ex + 18}" y="{ey + 30}" font-family="Inter, sans-serif" font-size="19" font-weight="700" fill="#5CB8FF">Pământ</text>
</svg>'''


def svg_marinbica_orbit() -> str:
    """
    Slide 27: Exact scaled heliocentric orbit of Asteroid (4633) Marinbica (JPL SBDB: a=3.183 AU, e=0.161)
    compared to Earth (1.00 AU), Mars (1.524 AU), and Jupiter (5.204 AU) on pure #000000 black!
    """
    W, H = 820, 680
    sx, sy = 410.0, 340.0
    scale = 54.0  # px per AU -> Jupiter at 281 px

    r_earth = 1.00 * scale
    r_mars = 1.524 * scale
    r_jup = 5.204 * scale

    # Exact (4633) Marinbica ellipse (Sun at left focus sx, sy -> center shifted right by c = a*e!)
    a_mb = 3.1833 * scale
    e_mb = 0.1605
    b_mb = a_mb * math.sqrt(1.0 - e_mb**2)
    c_mb = a_mb * e_mb
    cx_mb = sx + c_mb  # perihelion at left (q = 2.67 AU), aphelion at right (Q = 3.69 AU)

    # Asteroid position on upper-right of ellipse
    t_ast = math.radians(-35)
    ax = cx_mb + a_mb * math.cos(t_ast)
    ay = sy + b_mb * math.sin(t_ast)

    return f'''<svg viewBox="0 0 {W} {H}" width="100%" height="100%" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Orbita asteroidului 4633 Marinbica la scară">
  <!-- Main Asteroid Belt subtle band (2.1 - 3.3 AU) -->
  <circle cx="{sx}" cy="{sy}" r="{2.7 * scale:.1f}" fill="none" stroke="rgba(255,255,255,0.06)" stroke-width="{1.2 * scale:.1f}"/>

  <!-- Jupiter orbit -->
  <circle cx="{sx}" cy="{sy}" r="{r_jup:.1f}" fill="none" stroke="rgba(255,255,255,0.28)" stroke-width="1.8" stroke-dasharray="6 6"/>
  <text x="{sx}" y="{sy - r_jup - 14:.1f}" text-anchor="middle" font-family="Inter, sans-serif" font-size="18" fill="#94A3B8">Jupiter (5,20 UA)</text>

  <!-- Mars orbit -->
  <circle cx="{sx}" cy="{sy}" r="{r_mars:.1f}" fill="none" stroke="rgba(255, 123, 114, 0.55)" stroke-width="1.8"/>
  <text x="{sx}" y="{sy + r_mars + 26:.1f}" text-anchor="middle" font-family="Inter, sans-serif" font-size="16" fill="#FF7B72">Marte (1,52 UA)</text>

  <!-- Earth orbit -->
  <circle cx="{sx}" cy="{sy}" r="{r_earth:.1f}" fill="none" stroke="#5CB8FF" stroke-width="2"/>
  <text x="{sx}" y="{sy - r_earth - 10:.1f}" text-anchor="middle" font-family="Inter, sans-serif" font-size="16" fill="#5CB8FF">Pământ (1 UA)</text>

  <!-- Exact (4633) Marinbica elliptical orbit -->
  <ellipse cx="{cx_mb:.1f}" cy="{sy}" rx="{a_mb:.1f}" ry="{b_mb:.1f}" fill="rgba(255, 209, 102, 0.06)" stroke="#FFD166" stroke-width="3.2"/>

  <!-- Perihelion q and Aphelion Q markers -->
  <circle cx="{cx_mb - a_mb:.1f}" cy="{sy}" r="5.5" fill="#FFD166"/>
  <text x="{cx_mb - a_mb - 14:.1f}" y="{sy + 24:.1f}" text-anchor="end" font-family="Inter, sans-serif" font-size="17" font-weight="600" fill="#FFD166">q = 2,67 UA</text>

  <circle cx="{cx_mb + a_mb:.1f}" cy="{sy}" r="5.5" fill="#FFD166"/>
  <text x="{cx_mb + a_mb + 14:.1f}" y="{sy + 6:.1f}" text-anchor="start" font-family="Inter, sans-serif" font-size="17" font-weight="600" fill="#FFD166">Q = 3,69 UA</text>

  <!-- Asteroid dot -->
  <circle cx="{ax:.1f}" cy="{ay:.1f}" r="14" fill="rgba(255, 209, 102, 0.25)"/>
  <circle cx="{ax:.1f}" cy="{ay:.1f}" r="7" fill="#FFFFFF"/>
  <text x="{ax + 16:.1f}" y="{ay - 12:.1f}" font-family="Inter, sans-serif" font-size="20" font-weight="700" fill="#FFD166">(4633) Marinbica</text>

  <!-- Sun -->
  <circle cx="{sx}" cy="{sy}" r="16" fill="rgba(255, 209, 102, 0.28)"/>
  <circle cx="{sx}" cy="{sy}" r="8" fill="#FFD166"/>

  <text x="{sx}" y="{H - 18}" text-anchor="middle" font-family="Inter, sans-serif" font-size="16" fill="#94A3B8">Orbite reprezentate exact la scară (date orbitale NASA JPL SBDB)</text>
</svg>'''


def svg_solution_3_triangle() -> str:
    """Slide 29: Exact right-triangle Sun-Mercury-Venus geometry on pure #000000 black."""
    W, H = 740, 620
    sx, sy = 385.0, 292.0
    R_v = 236.0
    r_m = R_v * (0.387 / 0.719)

    vx, vy = sx, sy + R_v
    sin_e = 0.387 / 0.719
    dy_m = r_m * sin_e
    dx_m = r_m * math.sqrt(1.0 - sin_e**2)
    mx, my = sx - dx_m, sy + dy_m

    ux, uy = (sx - mx) / r_m, (sy - my) / r_m
    d_vm = math.hypot(vx - mx, vy - my)
    wx, wy = (vx - mx) / d_vm, (vy - my) / d_vm
    sz = 15.0
    ra = f"M {mx+ux*sz:.1f},{my+uy*sz:.1f} L {mx+(ux+wx)*sz:.1f},{my+(uy+wy)*sz:.1f} L {mx+wx*sz:.1f},{my+wy*sz:.1f}"

    eps = math.asin(sin_e)
    ar = 62.0
    ax1, ay1 = vx, vy - ar
    ax2, ay2 = vx - ar * math.sin(eps), vy - ar * math.cos(eps)

    return f'''<svg viewBox="0 0 {W} {H}" width="100%" height="100%" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Triunghiul dreptunghic Soare-Mercur-Venus">
  <circle cx="{sx}" cy="{sy}" r="{R_v}" fill="none" stroke="rgba(255,255,255,0.28)" stroke-width="2" stroke-dasharray="7 6"/>
  <circle cx="{sx}" cy="{sy}" r="{r_m:.1f}" fill="rgba(92, 184, 255, 0.06)" stroke="#5CB8FF" stroke-width="2.8"/>

  <polygon points="{sx},{sy} {mx:.1f},{my:.1f} {vx},{vy}" fill="rgba(255, 209, 102, 0.12)"/>
  <line x1="{sx}" y1="{sy}" x2="{mx:.1f}" y2="{my:.1f}" stroke="#5CB8FF" stroke-width="3"/>
  <line x1="{sx}" y1="{sy}" x2="{vx}" y2="{vy}" stroke="#FFFFFF" stroke-width="2.6"/>
  <line x1="{vx}" y1="{vy}" x2="{mx:.1f}" y2="{my:.1f}" stroke="#FFD166" stroke-width="2.8"/>
  <path d="{ra}" fill="none" stroke="#FFD166" stroke-width="2.4"/>

  <path d="M {ax1:.1f},{ay1:.1f} A {ar},{ar} 0 0,0 {ax2:.1f},{ay2:.1f}" fill="none" stroke="#FFD166" stroke-width="2.6"/>
  <line x1="{vx - 26:.1f}" y1="{vy - 68:.1f}" x2="{vx - 82:.1f}" y2="{vy - 82:.1f}" stroke="#FFD166" stroke-width="1.5"/>
  <text x="{vx - 92:.1f}" y="{vy - 75:.1f}" text-anchor="end" font-family="Inter, sans-serif" font-size="22" font-weight="700" fill="#FFD166">εₘₐₓ = 32,6°</text>

  <text x="{(sx+mx)/2 - 8:.1f}" y="{(sy+my)/2 - 16:.1f}" text-anchor="middle" font-family="Inter, sans-serif" font-size="18" font-weight="600" fill="#5CB8FF" stroke="#000000" stroke-width="5" paint-order="stroke">0,387 UA</text>
  <text x="{sx + 18:.1f}" y="{sy + r_m + 42:.1f}" font-family="Inter, sans-serif" font-size="19" font-weight="600" fill="#FFFFFF">0,719 UA</text>

  <circle cx="{sx}" cy="{sy}" r="20" fill="rgba(255, 209, 102, 0.24)"/>
  <circle cx="{sx}" cy="{sy}" r="10.5" fill="#FFD166"/>
  <text x="{sx + 20}" y="{sy - 4}" font-family="Inter, sans-serif" font-size="20" font-weight="700" fill="#FFD166">Soare</text>

  <circle cx="{mx:.1f}" cy="{my:.1f}" r="9" fill="#5CB8FF"/>
  <text x="{mx - 18:.1f}" y="{my + 4:.1f}" text-anchor="end" font-family="Inter, sans-serif" font-size="21" font-weight="700" fill="#5CB8FF">Mercur</text>
  <text x="{mx - 18:.1f}" y="{my + 28:.1f}" text-anchor="end" font-family="Inter, sans-serif" font-size="16" fill="#94A3B8">tangentă · 90°</text>

  <circle cx="{vx}" cy="{vy}" r="9.5" fill="#FFFFFF"/>
  <text x="{vx}" y="{vy + 38}" text-anchor="middle" font-family="Inter, sans-serif" font-size="21" font-weight="700" fill="#FFFFFF">Venus (observator)</text>
</svg>'''


def svg_synodic_clock() -> str:
    """Slide 31: Exact Earth-Mars synodic clock overtaking diagram on pure #000000 black."""
    W, H = 780, 640
    cx, cy = 390.0, 328.0
    r1 = 148.0
    r2 = 240.0

    def pos(r, deg_ccw):
        rad = math.radians(deg_ccw)
        return (cx - r * math.sin(rad), cy - r * math.cos(rad))

    e0, m0 = pos(r1, 0), pos(r2, 0)
    ang_S = 49.0
    eS, mS = pos(r1, ang_S), pos(r2, ang_S)

    def ccw_arc(r, d1, d2):
        p1, p2 = pos(r, d1), pos(r, d2)
        return f"M {p1[0]:.1f},{p1[1]:.1f} A {r},{r} 0 0,0 {p2[0]:.1f},{p2[1]:.1f}"

    ang_v = 212.0
    ev_arc = ccw_arc(r1, ang_v, ang_v + 44)
    mv_arc = ccw_arc(r2, ang_v, ang_v + 24)
    ev_lbl = pos(r1 - 28, ang_v + 22)
    mv_lbl = pos(r2 + 30, ang_v + 12)
    w1, w2 = pos(r2, 0), pos(r2, ang_S)

    return f'''<svg viewBox="0 0 {W} {H}" width="100%" height="100%" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Ceasul orbital pentru perioada sinodică">
  <defs>
    <marker id="arr-s-sky" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6.5" markerHeight="6.5" orient="auto">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="#5CB8FF"/>
    </marker>
    <marker id="arr-s-wht" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6.5" markerHeight="6.5" orient="auto">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="#CBD5E1"/>
    </marker>
  </defs>

  <path d="M {cx},{cy} L {w1[0]:.1f},{w1[1]:.1f} A {r2},{r2} 0 0,0 {w2[0]:.1f},{w2[1]:.1f} Z" fill="rgba(255, 209, 102, 0.12)"/>

  <circle cx="{cx}" cy="{cy}" r="{r2}" fill="none" stroke="rgba(255,255,255,0.75)" stroke-width="2.4"/>
  <circle cx="{cx}" cy="{cy}" r="{r1}" fill="none" stroke="#5CB8FF" stroke-width="2.8"/>

  <line x1="{cx}" y1="{cy}" x2="{m0[0]:.1f}" y2="{m0[1] - 18:.1f}" stroke="rgba(255,255,255,0.38)" stroke-width="1.6" stroke-dasharray="5 5"/>
  <line x1="{cx}" y1="{cy}" x2="{mS[0]:.1f}" y2="{mS[1]:.1f}" stroke="#FFD166" stroke-width="2.8"/>

  <path d="{ev_arc}" fill="none" stroke="#5CB8FF" stroke-width="3.6" marker-end="url(#arr-s-sky)"/>
  <path d="{mv_arc}" fill="none" stroke="#CBD5E1" stroke-width="3.2" marker-end="url(#arr-s-wht)"/>
  <text x="{ev_lbl[0]:.1f}" y="{ev_lbl[1]:.1f}" text-anchor="middle" font-family="Inter, sans-serif" font-size="21" font-weight="700" fill="#5CB8FF">ω₁</text>
  <text x="{mv_lbl[0]:.1f}" y="{mv_lbl[1]:.1f}" text-anchor="start" font-family="Inter, sans-serif" font-size="21" font-weight="700" fill="#CBD5E1">ω₂</text>

  <circle cx="{cx}" cy="{cy}" r="20" fill="rgba(255, 209, 102, 0.24)"/>
  <circle cx="{cx}" cy="{cy}" r="10.5" fill="#FFD166"/>
  <text x="{cx + 20}" y="{cy + 7}" font-family="Inter, sans-serif" font-size="19" font-weight="700" fill="#FFD166">Soare</text>

  <circle cx="{e0[0]:.1f}" cy="{e0[1]:.1f}" r="8" fill="#000000" stroke="#5CB8FF" stroke-width="2.8"/>
  <circle cx="{m0[0]:.1f}" cy="{m0[1]:.1f}" r="8" fill="#000000" stroke="#FFFFFF" stroke-width="2.8"/>
  <text x="{m0[0] + 16:.1f}" y="{m0[1] - 34:.1f}" text-anchor="start" font-family="Inter, sans-serif" font-size="20" font-weight="700" fill="#FFFFFF">Opoziția 1</text>
  <text x="{m0[0] + 16:.1f}" y="{m0[1] - 10:.1f}" text-anchor="start" font-family="Inter, sans-serif" font-size="16" fill="#94A3B8">t = 0</text>

  <circle cx="{eS[0]:.1f}" cy="{eS[1]:.1f}" r="9" fill="#5CB8FF"/>
  <circle cx="{mS[0]:.1f}" cy="{mS[1]:.1f}" r="9" fill="#FFD166"/>
  <text x="{mS[0] - 20:.1f}" y="{mS[1] - 12:.1f}" text-anchor="end" font-family="Inter, sans-serif" font-size="21" font-weight="700" fill="#FFD166">Opoziția 2</text>
  <text x="{mS[0] - 20:.1f}" y="{mS[1] + 14:.1f}" text-anchor="end" font-family="Inter, sans-serif" font-size="17" font-weight="600" fill="#FFD166">t = S</text>

  <text x="390" y="618" text-anchor="middle" font-family="Inter, sans-serif" font-size="18" fill="#94A3B8">Planeta interioară (ω₁ &gt; ω₂) câștigă exact 360° față de cea exterioară într-un timp S</text>
</svg>'''


def svg_solution_4_timeline() -> str:
    """Slide 34: Clean dark calendar timeline comparing sidereal T_M vs synodic S."""
    W, H = 1640, 190
    x0, x_end = 70.0, 1570.0
    y = 92.0
    def xd(days: float) -> float:
        return x0 + (x_end - x0) * (days / 840.0)

    x_start = xd(0)
    x_sid = xd(687)
    x_syn = xd(780)

    return f'''<svg viewBox="0 0 {W} {H}" width="100%" height="100%" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Axa calendaristică a opozițiilor lui Marte">
  <line x1="{x0}" y1="{y}" x2="{x_end}" y2="{y}" stroke="rgba(255,255,255,0.22)" stroke-width="2.2"/>
  <line x1="{x_start}" y1="{y}" x2="{x_syn:.1f}" y2="{y}" stroke="#5CB8FF" stroke-width="4"/>

  <line x1="{x_start}" y1="{y - 16}" x2="{x_start}" y2="{y + 16}" stroke="#FFFFFF" stroke-width="2.6"/>
  <circle cx="{x_start}" cy="{y}" r="8" fill="#FFFFFF"/>
  <text x="{x_start}" y="{y - 32}" text-anchor="start" font-family="Inter, sans-serif" font-size="20" font-weight="700" fill="#FFFFFF">3 martie 2012</text>
  <text x="{x_start}" y="{y + 44}" text-anchor="start" font-family="Inter, sans-serif" font-size="18" fill="#94A3B8">Opoziția inițială</text>

  <line x1="{x_sid:.1f}" y1="{y - 16}" x2="{x_sid:.1f}" y2="{y + 16}" stroke="#FF7B72" stroke-width="2" stroke-dasharray="4 4"/>
  <circle cx="{x_sid:.1f}" cy="{y}" r="7" fill="#000000" stroke="#FF7B72" stroke-width="2.6"/>
  <text x="{x_sid - 18:.1f}" y="{y - 32}" text-anchor="end" font-family="Inter, sans-serif" font-size="18" font-weight="600" fill="#FF7B72">+ Tₘ (687 zile) → 19 ian. 2014</text>
  <text x="{x_sid - 18:.1f}" y="{y + 44}" text-anchor="end" font-family="Inter, sans-serif" font-size="17" fill="#FF7B72">Marte revine pe orbită, dar Pământul nu e încă acolo</text>

  <circle cx="{x_syn:.1f}" cy="{y}" r="16" fill="rgba(255, 209, 102, 0.24)"/>
  <circle cx="{x_syn:.1f}" cy="{y}" r="8.5" fill="#FFD166"/>
  <text x="{x_syn:.1f}" y="{y - 32}" text-anchor="middle" font-family="Inter, sans-serif" font-size="21" font-weight="700" fill="#FFD166">22 aprilie 2014</text>
  <text x="{x_syn:.1f}" y="{y + 44}" text-anchor="middle" font-family="Inter, sans-serif" font-size="18" font-weight="600" fill="#5CB8FF">+ S = 780 zile (2 ani și 50 zile)</text>
</svg>'''


# ==============================================================================
# 2. ASSEMBLE ALL 38 CLEAN PROGRESSIVE-REVEAL DARK-SPACE SLIDES
# ==============================================================================

def build_html() -> str:
    slides = []

    # ------------------------------------------------------------------
    # 01. COVER (Full-bleed real ESO night sky fading smoothly into #000000)
    # ------------------------------------------------------------------
    slides.append('''
  <section class="slide slide-cover" id="slide-01">
    <img class="cover-bg" src="photos/cover_solar_system.jpg" alt="Cerul nopții deasupra observatorului ESO"/>
    <div class="cover-scrim"></div>
    <div class="cover-body">
      <div class="cover-context">ASTRONOMIE &nbsp;·&nbsp; TABĂRA NAȚIONALĂ „MARIN DACIAN BICA” (JUNIORI J2)</div>
      <h1 class="cover-h1">Legile lui Kepler și<br/>Mișcările Planetelor</h1>
      <p class="cover-topics">Secțiunile conice &nbsp;·&nbsp; Legile lui Kepler &nbsp;·&nbsp; Mișcările planetelor și asteroizilor &nbsp;·&nbsp; Perioada siderală și perioada sinodică</p>
      <div class="cover-author">MATEI BUTNARU</div>
    </div>
    <div class="credit-corner">Foto: Y. Beletsky (LCO) / ESO</div>
  </section>
''')

    # ------------------------------------------------------------------
    # 02. MODELUL GEOCENTRIC ȘI CERCURILE PERFECTE
    # ------------------------------------------------------------------
    slides.append(f'''
  <section class="slide" id="slide-02">
    <h2 class="h2">Modelul geocentric și cercurile perfecte</h2>
    <div class="split-text-vis">
      <div class="prose">
        <p>Timp de aproape două milenii, astronomii au pornit de la ideea că mișcările corpurilor cerești trebuie să fie uniforme și circulare — cercul fiind considerat forma geometrică perfectă.</p>
        <p>În sistemul lui <strong>Claudius Ptolemeu</strong> (sec. II d.Hr.), Pământul era așezat în centru. Pentru a explica variațiile de viteză și mersul aparent înapoi al planetelor pe cer, fiecare planetă a fost pusă pe un cerc mic (<strong>epiciclu</strong>) care se deplasa pe un cerc mare (<strong>deferent</strong>).</p>
        <p class="muted">Pe măsură ce observațiile au devenit mai precise, modelul a avut nevoie de tot mai multe cercuri suprapuse — fără să ofere o explicație fizică simplă.</p>
      </div>
      <div class="vis-box">
        {svg_epicycle()}
      </div>
    </div>
  </section>
''')

    # ------------------------------------------------------------------
    # 03. OBSERVAȚIILE LUI TYCHO BRAHE
    # ------------------------------------------------------------------
    slides.append('''
  <section class="slide" id="slide-03">
    <h2 class="h2">Observațiile lui Tycho Brahe</h2>
    <div class="split-text-photo">
      <div class="prose">
        <p>La sfârșitul secolului al XVI-lea, astronomul danez <strong>Tycho Brahe</strong> a construit observatorul <em>Uraniborg</em>, dotat cu instrumente uriașe de măsură a unghiurilor pe bolta cerească — cu câteva decenii înainte de inventarea telescopului.</p>
        <p>Timp de peste 20 de ani (1576–1597), el a măsurat pozițiile stelelor și ale planetelor cu o precizie fără precedent, de ordinul a <strong>1–2 minute de arc</strong> ($1' = 1/60$ dintr-un grad) — de aproape zece ori mai bună decât toate cataloagele anterioare.</p>
        <p>Cele mai prețioase date din arhiva sa au fost pozițiile planetei <strong>Marte</strong>, a cărei orbită are o excentricitate relativ mare ($e \\approx 0{,}093$) și nu se potrivea ușor cu cercurile.</p>
      </div>
      <figure class="photo-col">
        <img class="photo-clean" src="photos/tycho_kepler.jpg" alt="Marele cuadran mural al lui Tycho Brahe la Uraniborg"/>
        <figcaption>Marele cuadran mural de la Uraniborg · Tycho Brahe, <em>Astronomiae instauratae mechanica</em> (1598)</figcaption>
      </figure>
    </div>
  </section>
''')

    # ------------------------------------------------------------------
    # 04. DIFERENȚA DE 8 MINUTE DE ARC PE ORBITA LUI MARTE
    # ------------------------------------------------------------------
    slides.append('''
  <section class="slide" id="slide-04">
    <h2 class="h2">Diferența de 8 minute de arc pe orbita lui Marte</h2>
    <div class="split-photo-text">
      <figure class="photo-col-center">
        <img class="photo-space-globe" src="photos/mars_globe.jpg" alt="Planeta Marte fotografiată de sonda Rosetta OSIRIS"/>
        <figcaption>Planeta Marte · Foto: ESA / Rosetta OSIRIS</figcaption>
      </figure>
      <div class="prose">
        <p>După moartea lui Tycho Brahe, asistentul său <strong>Johannes Kepler</strong> a preluat observațiile lui Marte cu scopul de a calcula orbita exactă a planetei în jurul Soarelui.</p>
        <p>Cea mai bună orbită circulară pe care Kepler a reușit să o potrivească prezicea poziția lui Marte cu o diferență de doar <strong class="gold">8 minute de arc ($8'$)</strong> față de măsurătorile lui Tycho — aproximativ un sfert din diametrul aparent al Lunii Pline.</p>
        <p>Pentru că știa că observațiile lui Tycho au o eroare de cel mult $1'–2'$, Kepler a refuzat să ignore această diferență. A abandonat cercul și a descoperit, în 1609, că orbitele planetelor sunt <strong>elipse</strong>.</p>
      </div>
    </div>
  </section>
''')

    # ------------------------------------------------------------------
    # 05. SECȚIUNILE CONICE — FAMILIA ORBITELOR (Progressive 1/3)
    # ------------------------------------------------------------------
    slides.append(f'''
  <section class="slide" id="slide-05">
    <h2 class="h2">Secțiunile conice — Familia orbitelor</h2>
    <div class="split-vis-text">
      <div class="vis-box">
        {svg_conics_family("all")}
      </div>
      <div class="prose">
        <p>Sub acțiunea gravitației Soarelui (aflat în focarul <strong class="gold">$F$</strong>), orice corp ceresc — planetă, asteroid sau cometă — se mișcă pe o curbă numită <strong>secțiune conică</strong>.</p>
        <p>Forma exactă a traiectoriei este determinată de un singur număr adimensional, numit <strong>excentricitate ($e$)</strong>, care măsoară cât de alungită sau de deschisă este orbita.</p>
        <p class="muted">În desenul alăturat, toate cele patru traiectorii trec prin același punct cel mai apropiat de Soare (periheliul $r_p$), dar corespund unor viteze tot mai mari — iar orbita se deschide treptat pe măsură ce $e$ crește.</p>
      </div>
    </div>
  </section>
''')

    # ------------------------------------------------------------------
    # 06. ORBITE ÎNCHISE: CERCUL ȘI ELIPSA (Progressive 2/3)
    # ------------------------------------------------------------------
    slides.append(f'''
  <section class="slide" id="slide-06">
    <h2 class="h2">Orbite închise: Cercul și Elipsa</h2>
    <div class="split-vis-text">
      <div class="vis-box">
        {svg_conics_family("closed")}
      </div>
      <div class="prose">
        <p>Când viteza corpului este suficient de mică pentru a rămâne legat gravitațional de Soare, excentricitatea este subunitară $(e &lt; 1)$, iar traiectoria se închide periodic.</p>
        <p><strong>Cercul $(e = 0)$:</strong> este cazul particular al unei elipse perfect simetrice. Distanța față de Soare și viteza orbitală rămân constante pe tot parcursul mișcării.</p>
        <p><strong class="sky">Elipsa $(0 &lt; e &lt; 1)$:</strong> toate planetele, asteroizii și cometele periodice descriu elipse. Planetele au excentricități mici (Pământul: $e = 0{{,}}017$; Marte: $e = 0{{,}}093$), în timp ce cometele periodice au orbite foarte alungite <span class="nw">(Cometa Halley: $e = 0{{,}}967$).</span></p>
      </div>
    </div>
  </section>
''')

    # ------------------------------------------------------------------
    # 07. TRAIECTORII DESCHISE: PARABOLA ȘI HIPERBOLA (Progressive 3/3)
    # ------------------------------------------------------------------
    slides.append(f'''
  <section class="slide" id="slide-07">
    <h2 class="h2">Traiectorii deschise: Parabola și Hiperbola</h2>
    <div class="split-vis-text">
      <div class="vis-box">
        {svg_conics_family("open")}
      </div>
      <div class="prose">
        <p>Dacă un corp trece pe lângă Soare cu o viteză cel puțin egală cu viteza de evadare, gravitația nu îl mai poate aduce înapoi: el ocolește Soarele o singură dată și părăsește Sistemul Solar pentru totdeauna.</p>
        <p><strong>Parabola ($e = 1$):</strong> reprezintă limita exactă de evadare. Corpul se îndepărtează la infinit, unde viteza sa tinde exact către zero ($v_\\infty = 0$).</p>
        <p><strong class="coral">Hiperbola ($e &gt; 1$):</strong> corpul are un exces de viteză chiar și foarte departe de Soare ($v_\\infty &gt; 0$). Pe astfel de traiectorii ne vizitează obiectele interstelare venite din jurul altor stele, precum <code>1I/’Oumuamua</code> ($e \\approx 1{{,}}20$) sau <code>3I/ATLAS</code>.</p>
      </div>
    </div>
  </section>
''')

    # ------------------------------------------------------------------
    # 08. ELEMENTELE GEOMETRICE ALE ELIPSEI (Progressive 1/3)
    # ------------------------------------------------------------------
    slides.append(f'''
  <section class="slide" id="slide-08">
    <h2 class="h2">Elementele geometrice ale elipsei</h2>
    <div class="top-vis">
      {svg_ellipse_anatomy(stage=1)}
    </div>
    <div class="bottom-prose-2col">
      <p>O elipsă are două puncte fixe numite <strong>focare</strong> ($F_1$ și $F_2$) și un centru geometric $O$. Pentru orice punct de pe elipsă, suma distanțelor la cele două focare este constantă și egală cu axa mare $2a$.</p>
      <p><strong>Semiaxa mare ($a$)</strong> este jumătate din diametrul cel mai lung, <strong>semiaxa mică ($b$)</strong> este jumătate din cel mai scurt, iar distanța de la centru la focar este <strong class="gold">$c = a \\cdot e$</strong>. Din $e = c/a$ vedem imediat că la $e = 0$ focarele coincid cu centrul (cerc).</p>
    </div>
  </section>
''')

    # ------------------------------------------------------------------
    # 09. PERIHELIU ȘI AFELIU (Progressive 2/3)
    # ------------------------------------------------------------------
    slides.append(f'''
  <section class="slide" id="slide-09">
    <h2 class="h2">Periheliu și Afeliu</h2>
    <div class="top-vis">
      {svg_ellipse_anatomy(stage=2)}
    </div>
    <div class="bottom-formula-split">
      <div class="prose-compact">
        <p>Deoarece Soarele se află în focarul $F_1$ (deplasat cu $c = ae$ față de centru), distanța planetei față de Soare variază între două valori extreme: <strong class="coral">periheliul</strong> (cel mai aproape) și <strong class="sky">afeliul</strong> (cel mai departe).</p>
      </div>
      <div class="eq-gold-inline">
        $$r_p = a(1 - e) \\qquad\\qquad r_a = a(1 + e)$$
      </div>
    </div>
  </section>
''')

    # ------------------------------------------------------------------
    # 10. DETERMINAREA ELIPSEI DIN r_p ȘI r_a (Progressive 3/3)
    # ------------------------------------------------------------------
    slides.append('''
  <section class="slide" id="slide-10">
    <h2 class="h2">Determinarea elipsei din $r_p$ și $r_a$</h2>
    <div class="center-derivation">
      <p class="lead-p">În foarte multe probleme de astronomie cunoaștem distanța minimă $r_p$ și distanța maximă $r_a$. Pornind de la $r_p = a(1 - e)$ și $r_a = a(1 + e)$, putem deduce imediat toate elementele elipsei:</p>

      <div class="deriv-row">
        <div class="deriv-explain">Adunând cele două relații, termenii în $e$ se reduc ($r_p + r_a = 2a$):<br/><span class="muted">semiaxa mare $a$ este media aritmetică a lui $r_p$ și $r_a$.</span></div>
        <div class="deriv-eq">$$a = \\frac{r_p + r_a}{2}$$</div>
      </div>

      <div class="deriv-row">
        <div class="deriv-explain">Scăzând relațiile obținem $r_a - r_p = 2ae$; împărțind la $2a = r_a + r_p$:</div>
        <div class="deriv-eq">$$e = \\frac{r_a - r_p}{r_a + r_p}$$</div>
      </div>

      <div class="deriv-row">
        <div class="deriv-explain">Din teorema lui Pitagora în triunghiul $(b, c, a)$ avem $b^2 = a^2 - c^2 = a^2(1 - e^2) = r_p r_a$:<br/><span class="muted">semiaxa mică $b$ este media geometrică a lui $r_p$ și $r_a$.</span></div>
        <div class="deriv-eq">$$b = a\\sqrt{1 - e^2} = \\sqrt{r_p\\,r_a}$$</div>
      </div>
    </div>
  </section>
''')

    # ------------------------------------------------------------------
    # 11. LEGEA I A LUI KEPLER (LEGEA ORBITELOR)
    # ------------------------------------------------------------------
    slides.append(f'''
  <section class="slide" id="slide-11">
    <h2 class="h2">Legea I a lui Kepler (Legea orbitelor)</h2>
    <p class="law-statement">Fiecare planetă se deplasează în jurul Soarelui pe o <strong class="sky">elipsă</strong>, iar Soarele ocupă unul dintre cele două focare ale acesteia.</p>
    <div class="mid-vis-k1">
      {svg_kepler_first_law()}
    </div>
    <p class="bottom-note">Observație importantă: Soarele nu se află în centrul geometric $O$ al elipsei, ci în focarul $F_1$, celălalt focar ($F_2$) rămânând gol. Pentru Pământ, excentricitatea este foarte mică ($e = 0{{,}}0167$), astfel încât orbita pare aproape circulară la prima vedere, dar distanța Pământ–Soare variază totuși cu aproximativ $5$ milioane de km între ianuarie (periheliu) și iulie (afeliu).</p>
  </section>
''')

    # ------------------------------------------------------------------
    # 12. LEGEA A II-A A LUI KEPLER (Progressive 1/2: Arii egale)
    # ------------------------------------------------------------------
    slides.append(f'''
  <section class="slide" id="slide-12">
    <h2 class="h2">Legea a II-a a lui Kepler (Legea ariilor)</h2>
    <div class="split-vis-text">
      <div class="vis-box">
        {svg_kepler_equal_areas(stage=1)}
      </div>
      <div class="prose">
        <p><strong>Enunț:</strong> Raza vectoare care unește Soarele cu o planetă mătură <strong>arii egale în intervale de timp egale</strong>.</p>
        <div class="eq-hero-left">$$\\frac{{\\Delta A}}{{\\Delta t}} = \\text{{const.}}$$</div>
        <p><strong>Ce înseamnă fizic?</strong> Când planeta trece prin apropierea Soarelui (la periheliu), brațul $r_p$ este scurt; pentru a mătura aceeași arie $\\Delta A_1$ în același timp $\\Delta t$, ea trebuie să parcurgă un arc mult mai lung — deci se mișcă <strong>mai repede</strong>.</p>
        <p class="muted">Departe de Soare (la afeliu), brațul $r_a$ este lung, așa că un arc scurt este suficient pentru aceeași arie $\\Delta A_2$: planeta încetinește.</p>
      </div>
    </div>
  </section>
''')

    # ------------------------------------------------------------------
    # 13. CONSECINȚA LEGII A II-A: VITEZELE EXTREME (Progressive 2/2)
    # ------------------------------------------------------------------
    slides.append(f'''
  <section class="slide" id="slide-13">
    <h2 class="h2">Consecința Legii a II-a: Vitezele la periheliu și afeliu</h2>
    <div class="split-vis-text">
      <div class="vis-box">
        {svg_kepler_equal_areas(stage=2)}
      </div>
      <div class="prose">
        <p>Exact la periheliu și la afeliu, vectorul viteză este <strong>perpendicular</strong> pe raza vectoare ($\\angle = 90^\\circ$). Într-un interval de timp foarte scurt $\\Delta t$, sectorul măturat este un triunghi dreptunghic subțire cu baza $v\\Delta t$ și înălțimea $r$:</p>
        <div class="eq-white-left">$$\\Delta A_p \\approx \\frac{{1}}{{2}}\\,r_p\\,(v_p\\Delta t) \\;=\\; \\frac{{1}}{{2}}\\,r_a\\,(v_a\\Delta t) \\approx \\Delta A_a$$</div>
        <p>Simplificând $\\frac{{1}}{{2}}$ și $\\Delta t$, obținem relația esențială dintre distanțele și vitezele extreme:</p>
        <div class="eq-hero-left">$$r_p\\,v_p = r_a\\,v_a \\quad\\Longrightarrow\\quad \\frac{{v_p}}{{v_a}} = \\frac{{r_a}}{{r_p}} = \\frac{{1 + e}}{{1 - e}}$$</div>
      </div>
    </div>
  </section>
''')

    # ------------------------------------------------------------------
    # 14. LEGEA A III-A A LUI KEPLER (Progressive 1/2)
    # ------------------------------------------------------------------
    slides.append('''
  <section class="slide" id="slide-14">
    <h2 class="h2">Legea a III-a a lui Kepler (Legea perioadelor)</h2>
    <div class="center-stack">
      <p class="law-statement-center">Pentru toate planetele care orbitează aceeași stea, <strong>pătratul perioadei de revoluție ($T$)</strong> este direct proporțional cu <strong>cubul semiaxei mari ($a$)</strong> a orbitei:</p>
      <div class="eq-giant-gold">$$\\frac{T^2}{a^3} = \\text{const.} \\qquad\\Longleftrightarrow\\qquad \\left(\\frac{T_1}{T_2}\\right)^2 = \\left(\\frac{a_1}{a_2}\\right)^3$$</div>
      <p class="explain-center">De ce crește perioada atât de repede cu distanța? O planetă mai îndepărtată are simultan două motive să termine o rotație mai greu: <strong>drumul orbital este mai lung</strong> (proporțional cu $a$), iar atracția gravitațională fiind mai slabă, <strong>viteza orbitală este mai mică</strong>.</p>
      <p class="explain-center muted">Observație fundamentală: perioada $T$ depinde doar de semiaxa mare $a$, nu și de excentricitatea $e$ a orbitei.</p>
    </div>
  </section>
''')

    # ------------------------------------------------------------------
    # 15. FORMA SIMPLĂ ÎN UA ȘI ANI — ȘI CAZUL ALTEI STELE (Progressive 2/2)
    # ------------------------------------------------------------------
    slides.append('''
  <section class="slide" id="slide-15">
    <h2 class="h2">Forma simplă în unități astronomice și ani</h2>
    <div class="two-col-clean">
      <div class="col-clean">
        <h3 class="h3-sky">În Sistemul Solar</h3>
        <p>Dacă măsurăm semiaxa mare $a$ în <strong>unități astronomice (UA)</strong> și perioada $T$ în <strong>ani tereștri</strong>, verificăm imediat constanta pe Pământ ($a = 1\\,\\text{UA}$, $T = 1\\,\\text{an}$):</p>
        <div class="eq-gold-big">$$\\frac{1^2}{1^3} = 1 \\quad\\Longrightarrow\\quad T^2 = a^3$$</div>
        <p class="muted">Această formă scutește toate calculele cu constantele $G$ și $M_\\odot$ ori de câte ori corpul orbitează Soarele.</p>
      </div>
      <div class="col-clean">
        <h3 class="h3-gold">În jurul altei stele de masă $M$</h3>
        <p>Din legea atracției universale a lui Newton, constanta depinde de masa stelei centrale. Exprimând masa stelei $M$ în <strong>mase solare ($M_\\odot$)</strong>, $a$ în UA și $T$ în ani:</p>
        <div class="eq-gold-big">$$T^2 = \\frac{a^3}{M}$$</div>
        <p class="muted">O stea mai masivă atrage mai puternic planeta, așa că aceasta trebuie să se miște mai rapid pe orbită — rezultând o perioadă $T$ mai mică.</p>
      </div>
    </div>
  </section>
''')

    # ------------------------------------------------------------------
    # 16. APLICAȚIA 1 — COMETA NEOWISE (Clean statement + real photo)
    # ------------------------------------------------------------------
    slides.append('''
  <section class="slide" id="slide-16">
    <h2 class="h2">Aplicația 1 — Cometa C/2020 F3 (NEOWISE)</h2>
    <div class="split-text-photo-wide">
      <div class="prose">
        <p>Cometa <strong>C/2020 F3 (NEOWISE)</strong> a trecut prin periheliu în iulie 2020, devenind vizibilă cu ochiul liber pe cerul nopții.</p>
        <p>Orbita sa eliptică în jurul Soarelui are o perioadă de revoluție $T \\approx 4400\\,\\text{ani}$ și o excentricitate $e = 0{,}99921$.</p>
        <p class="question-highlight">Care este distanța la periheliu $r_p$ a cometei NEOWISE, exprimată în unități astronomice (UA)?</p>
        <ul class="choices-clean">
          <li>(a) &nbsp;$0{,}0123\\,\\text{UA}$</li>
          <li>(b) &nbsp;$0{,}212\\,\\text{UA}$</li>
          <li>(c) &nbsp;$2{,}69\\,\\text{UA}$</li>
          <li>(d) &nbsp;$26{,}8\\,\\text{UA}$</li>
        </ul>
      </div>
      <figure class="photo-col-blend">
        <div class="comet-vignette">
          <img class="photo-fade-edges" src="photos/comet_neowise.jpg" alt="Cometa C/2020 F3 NEOWISE pe cerul înstelat"/>
        </div>
        <figcaption>Cometa C/2020 F3 (NEOWISE), 14 iulie 2020 · Foto: SimgDe / CC BY-SA 4.0</figcaption>
      </figure>
    </div>
    <div class="source-quiet">Sursă: Supernova Guide · USAAAO 2021, Q7</div>
  </section>
''')

    # ------------------------------------------------------------------
    # 17. APLICAȚIA 1 — REZOLVARE
    # ------------------------------------------------------------------
    slides.append('''
  <section class="slide" id="slide-17">
    <h2 class="h2">Aplicația 1 — Rezolvare</h2>
    <div class="sol-flow">
      <p>Deoarece cometa orbitează Soarele, aplicăm Legea a III-a a lui Kepler $(T^2 = a^3)$ pentru semiaxa mare <span class="nw">$a$:</span></p>
      <div class="eq-white-center">$$a = T^{2/3} = (4400)^{2/3} = \\sqrt[3]{4400^2} \\approx 268{,}5\\,\\text{UA}$$</div>

      <p>Apoi calculăm distanța la periheliu folosind relația geometrică a elipsei <span class="nw">$r_p = a(1 - e)$:</span></p>
      <div class="eq-gold-center">$$r_p = 268{,}5 \\cdot (1 - 0{,}99921) = 268{,}5 \\cdot 0{,}00079 \\approx 0{,}212\\,\\text{UA} \\quad\\longrightarrow\\quad \\text{varianta (b)}$$</div>

      <div class="sol-notes">
        <p>Cometa a trecut mult mai aproape de Soare decât planeta Mercur $(a_{\\text{Mercur}} = 0{,}39\\,\\text{UA})$, motiv pentru care gheața din nucleu a sublimat intens, formând o coadă spectaculoasă. Din Legea a II-a, raportul vitezelor extreme este $v_p / v_a = (1+e)/(1-e) \\approx 2530$.</p>
        <p class="muted">Atenție la rotunjiri: dacă am fi rotunjit $e = 0{,}99921$ la $0{,}999$, factorul $(1 - e)$ ar fi devenit $0{,}001$ în loc de $0{,}00079$ — introducând o eroare de peste $25\\%$!</p>
      </div>
    </div>
    <div class="source-quiet">Sursă: Supernova Guide · USAAAO 2021, Q7</div>
  </section>
''')

    # ------------------------------------------------------------------
    # 18. APLICAȚIA 2 — STEA DE 0,5 MASE SOLARE
    # ------------------------------------------------------------------
    slides.append('''
  <section class="slide" id="slide-18">
    <h2 class="h2">Aplicația 2 — Pământul în jurul unei stele mai ușoare</h2>
    <div class="problem-center-wrap">
      <p class="lead-p">Imaginează-ți că Soarele ar fi înlocuit brusc cu o stea pitică roșie având masa egală cu jumătate din masa Soarelui ($M = 0{,}5\\,M_\\odot$).</p>
      <p class="lead-p">Dacă Pământul și-ar păstra aceeași semiaxă mare $a = 1\\,\\text{UA}$ (indiferent cum s-ar modifica excentricitatea $e$ a orbitei sale), care ar deveni noua perioadă de revoluție?</p>
      <ul class="choices-clean choices-horiz">
        <li>(a) &nbsp;$0{,}707\\,\\text{ani}$</li>
        <li>(b) &nbsp;$1\\,\\text{an}$</li>
        <li>(c) &nbsp;$1{,}414\\,\\text{ani}$</li>
        <li>(d) &nbsp;$2\\,\\text{ani}$</li>
      </ul>
    </div>
    <div class="source-quiet">Sursă: Supernova Guide · USAAAO 2019, Q30</div>
  </section>
''')

    # ------------------------------------------------------------------
    # 19. APLICAȚIA 2 — REZOLVARE
    # ------------------------------------------------------------------
    slides.append('''
  <section class="slide" id="slide-19">
    <h2 class="h2">Aplicația 2 — Rezolvare</h2>
    <div class="sol-flow">
      <p>Folosim forma generală a Legii a III-a a lui Kepler pentru o stea cu masa $M$ exprimată în mase solare, cu $a = 1\\,\\text{UA}$ și $M = 0{,}5\\,M_\\odot$:</p>
      <div class="eq-gold-center">$$T^2 = \\frac{a^3}{M} = \\frac{1^3}{0{,}5} = 2 \\quad\\Longrightarrow\\quad T = \\sqrt{2} \\approx 1{,}414\\,\\text{ani} \\quad\\longrightarrow\\quad \\text{varianta (c)}$$</div>

      <div class="sol-notes">
        <p><strong>De ce nu este $2\\,\\text{ani}$?</strong> În Legea a III-a apare pătratul perioadei ($T^2 \\propto 1/M$), deci $T \\propto 1/\\sqrt{M}$. Înjumătățirea masei stelei multiplică perioada cu $\\sqrt{2}$, nu cu $2$.</p>
        <p><strong>De ce nu contează excentricitatea $e$?</strong> Două planete aflate pe orbite cu aceeași semiaxă mare $a$ în jurul aceleiași stele au <strong>exact aceeași perioadă de revoluție $T$</strong>, indiferent dacă una are orbită circulară ($e = 0$) și cealaltă o elipsă alungită (atât timp cât masa planetei este neglijabilă față de stea, $m \\ll M$).</p>
      </div>
    </div>
    <div class="source-quiet">Sursă: Supernova Guide · USAAAO 2019, Q30</div>
  </section>
''')

    # ------------------------------------------------------------------
    # 20. PLANETE INTERIOARE ȘI PLANETE EXTERIOARE (Deep-space transition)
    # ------------------------------------------------------------------
    slides.append(f'''
  <section class="slide slide-deep" id="slide-20">
    <h2 class="h2">Mișcările planetelor: interioare și exterioare</h2>
    <div class="split-vis-text">
      <div class="vis-box">
        {svg_inner_vs_outer()}
      </div>
      <div class="prose">
        <p>Până acum am privit Sistemul Solar „de sus”, din spațiu. Pentru un observator aflat pe Pământ, felul în care vedem o planetă pe cer depinde decisiv de poziția orbitei ei față de orbita Pământului ($1\\,\\text{{UA}}$).</p>
        <p><strong class="sky">Planete interioare ($a &lt; 1\\,\\text{{UA}}$):</strong> Mercur și Venus. Ele rămân mereu relativ aproape de Soare pe bolta cerească și nu pot fi văzute niciodată la miezul nopții.</p>
        <p><strong class="gold">Planete exterioare ($a &gt; 1\\,\\text{{UA}}$):</strong> Marte, Jupiter, Saturn, Uranus și Neptun. Ele se pot depărta la orice unghi față de Soare — inclusiv la $180^\\circ$, exact pe direcția opusă Soarelui.</p>
      </div>
    </div>
  </section>
''')

    # ------------------------------------------------------------------
    # 21. CONFIGURAȚII PLANETE INTERIOARE: CONJUNCȚIILE (Progressive 1/2)
    # ------------------------------------------------------------------
    slides.append(f'''
  <section class="slide" id="slide-21">
    <h2 class="h2">Planete interioare: Conjuncțiile</h2>
    <div class="split-vis-text">
      <div class="vis-box">
        {svg_configurations_inferior(stage=1)}
      </div>
      <div class="prose">
        <p>Pozițiile geometrice speciale ale unei planete față de Soare și Pământ se numesc <strong>configurații planetare</strong>.</p>
        <p><strong class="coral">Conjuncția inferioară:</strong> planeta trece între Pământ și Soare, la distanța minimă față de noi ($R - r$). De obicei este invizibilă în lumina Soarelui, iar în cazuri rare, când orbitele se aliniază exact, observăm un <strong>tranzit</strong> peste discul solar.</p>
        <p><strong>Conjuncția superioară:</strong> planeta se află dincolo de Soare, la distanța maximă față de Pământ ($R + r$), fiind din nou ascunsă în strălucirea solară.</p>
      </div>
    </div>
  </section>
''')

    # ------------------------------------------------------------------
    # 22. CONFIGURAȚII PLANETE INTERIOARE: ELONGAȚIA MAXIMĂ (Progressive 2/2)
    # ------------------------------------------------------------------
    slides.append(f'''
  <section class="slide" id="slide-22">
    <h2 class="h2">Planete interioare: Elongația maximă</h2>
    <div class="split-vis-text">
      <div class="vis-box">
        {svg_configurations_inferior(stage=2)}
      </div>
      <div class="prose">
        <p>Unghiul dintre direcția spre Soare și direcția spre planetă, văzut de pe Pământ, se numește <strong>elongație ($\\varepsilon$)</strong>.</p>
        <p>Elongația unei planete interioare atinge valoarea maximă <strong class="gold">$\\varepsilon_{{\\max}}$</strong> atunci când linia de viză de la Pământ este <strong>tangentă</strong> la orbita planetei — formând un triunghi dreptunghic cu unghiul de $90^\\circ$ la planetă:</p>
        <div class="eq-hero-left">$$\\sin\\varepsilon_{{\\max}} = \\frac{{r}}{{R}}$$</div>
        <p class="muted">La elongație maximă <strong>estică</strong> planeta se vede seara, după apus; la cea <strong>vestică</strong> se vede dimineața, înainte de răsărit. Pentru Venus ($r = 0{{,}}723\\,\\text{{UA}}$), $\\varepsilon_{{\\max}} \\approx 46^\\circ$.</p>
      </div>
    </div>
  </section>
''')

    # ------------------------------------------------------------------
    # 23. CONFIGURAȚII PLANETE EXTERIOARE: OPOZIȚIA ȘI CONJUNCȚIA (Progressive 1/2)
    # ------------------------------------------------------------------
    slides.append(f'''
  <section class="slide" id="slide-23">
    <h2 class="h2">Planete exterioare: Opoziția și Conjuncția</h2>
    <div class="split-vis-text">
      <div class="vis-box">
        {svg_configurations_superior(stage=1)}
      </div>
      <div class="prose">
        <p>Pentru o planetă cu orbita în exteriorul orbitei Pământului, unghiul de elongație poate lua orice valoare între $0^\\circ$ și $180^\\circ$.</p>
        <p><strong class="gold">Opoziția ($\\varepsilon = 180^\\circ$):</strong> Pământul se află chiar între Soare și planetă. Este momentul ideal pentru observații: distanța față de Pământ este minimă ($R - r$), planeta are diametrul aparent și strălucirea maxime, răsare la apusul Soarelui și este vizibilă toată noaptea.</p>
        <p><strong>Conjuncția ($\\varepsilon = 0^\\circ$):</strong> planeta se află în spatele Soarelui, la distanța maximă ($R + r$), și nu poate fi observată.</p>
      </div>
    </div>
  </section>
''')

    # ------------------------------------------------------------------
    # 24. CONFIGURAȚII PLANETE EXTERIOARE: CUADRATURILE (Progressive 2/2)
    # ------------------------------------------------------------------
    slides.append(f'''
  <section class="slide" id="slide-24">
    <h2 class="h2">Planete exterioare: Cuadraturile</h2>
    <div class="split-vis-text">
      <div class="vis-box">
        {svg_configurations_superior(stage=2)}
      </div>
      <div class="prose">
        <p>Între conjuncție și opoziție, o planetă exterioară trece prin două poziții în care direcția spre ea face exact $90^\\circ$ cu direcția spre Soare, văzute de pe Pământ.</p>
        <p><strong class="sky">Cuadratura estică și cuadratura vestică:</strong> unghiul drept este situat întotdeauna <strong>la Pământ</strong> <span class="nw">$(\\angle\\,\\text{{Soare–Pământ–Planetă}} = 90^\\circ)$.</span></p>
        <p>La cuadratură estică planeta se observă în prima jumătate a nopții (apune în jurul miezului nopții), iar la cuadratură vestică în a doua jumătate a nopții (răsare în jurul miezului nopții).</p>
      </div>
    </div>
  </section>
''')

    # ------------------------------------------------------------------
    # 25. MIȘCAREA APARENT RETROGRADĂ
    # ------------------------------------------------------------------
    slides.append('''
  <section class="slide" id="slide-25">
    <h2 class="h2">Mișcarea aparent retrogradă</h2>
    <div class="split-text-photo">
      <div class="prose">
        <p>În mod obișnuit, o planetă exterioară precum Marte se deplasează încet printre stele de la vest spre est (mișcare <strong>directă</strong> sau progradă).</p>
        <p>Însă timp de câteva săptămâni în jurul <strong>opoziției</strong>, planeta pare să încetinească, să se oprească și să meargă înapoi, de la est spre vest — descriind o <strong>buclă retrogradă</strong> pe cer.</p>
        <p>Explicația este pur geometrică: Marte nu își schimbă sensul pe orbită. Pământul se mișcă mai repede pe orbita interioară ($v_\\oplus \\approx 30\\,\\text{km/s}$ față de $v_{\\text{Marte}} \\approx 24\\,\\text{km/s}$) și <strong>depășește</strong> Marte — exact cum o mașină mai lentă pare să alunece înapoi față de peisajul îndepărtat atunci când treci pe lângă ea.</p>
      </div>
      <figure class="photo-col-center">
        <img class="photo-space-square" src="photos/mars_retrograde.jpg" alt="Bucla aparent retrogradă a lui Marte proiectată pe cer — NOIRLab"/>
        <figcaption>Linia de viză Pământ–Marte trasează bucla retrogradă printre constelații · Credit: Gemini Obs. / NOIRLab / NSF / AURA / R. Proctor</figcaption>
      </figure>
    </div>
  </section>
''')

    # ------------------------------------------------------------------
    # 26. ASTEROIZII DIN SISTEMUL SOLAR
    # ------------------------------------------------------------------
    slides.append('''
  <section class="slide" id="slide-26">
    <h2 class="h2">Asteroizii din Sistemul Solar</h2>
    <div class="split-text-photo">
      <div class="prose">
        <p>Pe lângă cele opt planete, milioane de corpuri stâncoase și metalice respectă exact aceleași legi ale lui Kepler. Principalele populații de asteroizi sunt:</p>
        <p><strong class="gold">Centura Principală:</strong> situată între orbitele lui Marte și Jupiter $(a \\approx 2{,}1\\text{–}3{,}3\\,\\text{UA})$. Atracția periodică a lui Jupiter golește zonele de rezonanță orbitală, formând celebrele <em>goluri Kirkwood</em>.</p>
        <p><strong class="sky">Asteroizii Troieni:</strong> împart orbita lui Jupiter în punctele stabile de echilibru Lagrange $L_4$ și $L_5$, aflate cu $60^\\circ$ înaintea și în urma planetei.</p>
        <p><strong>Asteroizii apropiați de Pământ (NEA):</strong> corpuri ale căror orbite ajung la periheliu sub $q &lt; 1{,}3\\,\\text{UA}$, precum asteroidul Bennu.</p>
      </div>
      <figure class="photo-col-center">
        <img class="photo-space-globe" src="photos/asteroid_bennu_or_belt.jpg" alt="Asteroidul Bennu fotografiat de sonda NASA OSIRIS-REx"/>
        <figcaption>Asteroidul (101955) Bennu · Foto: NASA / Goddard / Univ. of Arizona (OSIRIS-REx)</figcaption>
      </figure>
    </div>
  </section>
''')

    # ------------------------------------------------------------------
    # 27. ASTEROIDUL (4633) MARINBICA (Warm dedicated spotlight with exact orbit!)
    # ------------------------------------------------------------------
    slides.append(f'''
  <section class="slide" id="slide-27">
    <h2 class="h2">Un asteroid din Centura Principală: (4633) Marinbica</h2>
    <div class="split-vis-text">
      <div class="vis-box">
        {svg_marinbica_orbit()}
      </div>
      <div class="prose">
        <p>Chiar în Centura Principală orbitează asteroidul <strong class="gold">(4633) Marinbica</strong> (descoperit în 1988), numit în onoarea profesorului <strong>Marin Dacian Bica</strong> — fondatorul și mentorul generațiilor de olimpici români la astronomie.</p>
        <p>Elementele sale orbitale reale (din baza de date NASA JPL) sunt semiaxa mare $a \\approx 3{{,}}18\\,\\text{{UA}}$ și excentricitatea $e \\approx 0{{,}}161$ (periheliu $q = 2{{,}}67\\,\\text{{UA}}$, afeliu $Q = 3{{,}}69\\,\\text{{UA}}$).</p>
        <p>Aplicând imediat Legea a III-a a lui Kepler obținem perioada sa de revoluție în jurul Soarelui:</p>
        <div class="eq-hero-left">$$T = a^{{3/2}} = (3{{,}}183)^{{3/2}} \\approx 5{{,}}68\\,\\text{{ani}} \\; (2074{{,}}5\\,\\text{{zile}})$$</div>
      </div>
    </div>
  </section>
''')

    # ------------------------------------------------------------------
    # 28. APLICAȚIA 3 — MERCUR VĂZUT DE PE VENUS
    # ------------------------------------------------------------------
    slides.append('''
  <section class="slide" id="slide-28">
    <h2 class="h2">Aplicația 3 — Elongația maximă a lui Mercur văzut de pe Venus</h2>
    <div class="problem-center-wrap">
      <p class="lead-p">Orbita lui Mercur are semiaxa mare $a_M = 0{,}387\\,\\text{UA}$, iar orbita lui Venus are semiaxa mare $a_V = 0{,}719\\,\\text{UA}$. Presupunem că ambele orbite sunt circulare și situate în același plan.</p>
      <p class="question-highlight">Care este elongația maximă (distanța unghiulară maximă față de Soare) a lui Mercur observată de un astronaut aflat pe Venus?</p>
      <ul class="choices-clean choices-horiz-5">
        <li>(a) &nbsp;$15{,}5^\\circ$</li>
        <li>(b) &nbsp;$28{,}2^\\circ$</li>
        <li>(c) &nbsp;$32{,}6^\\circ$</li>
        <li>(d) &nbsp;$42{,}9^\\circ$</li>
        <li>(e) &nbsp;$57{,}4^\\circ$</li>
      </ul>
    </div>
    <div class="source-quiet">Sursă: Supernova Guide · USAAAO 2016, Q11</div>
  </section>
''')

    # ------------------------------------------------------------------
    # 29. APLICAȚIA 3 — REZOLVARE
    # ------------------------------------------------------------------
    slides.append(f'''
  <section class="slide" id="slide-29">
    <h2 class="h2">Aplicația 3 — Rezolvare</h2>
    <div class="split-vis-text">
      <div class="vis-box">
        {svg_solution_3_triangle()}
      </div>
      <div class="prose">
        <p>Văzut de pe Venus, Mercur este o planetă interioară. La elongație maximă, linia de viză este tangentă la orbita lui Mercur, deci triunghiul Soare–Mercur–Venus este dreptunghic în Mercur $(90^\\circ)$.</p>
        <p>Cateta opusă unghiului $\\varepsilon_{{\\max}}$ este raza orbitei lui Mercur $(a_M)$, iar ipotenuza este raza orbitei observatorului <span class="nw">$(a_V)$:</span></p>
        <div class="eq-white-left">$$\\sin\\varepsilon_{{\\max}} = \\frac{{a_M}}{{a_V}} = \\frac{{0{{,}}387}}{{0{{,}}719}} \\approx 0{{,}}5382$$</div>
        <div class="eq-hero-left">$$\\varepsilon_{{\\max}} = \\arcsin(0{{,}}5382) \\approx 32{{,}}6^\\circ \\;\\longrightarrow\\; \\text{{varianta (c)}}$$</div>
        <p class="muted">Reține: la numitor intră întotdeauna raza orbitei <em>observatorului</em> $(a_V)$, nu automat $1\\,\\text{{UA}}$!</p>
      </div>
    </div>
    <div class="source-quiet">Sursă: Supernova Guide · USAAAO 2016, Q11</div>
  </section>
''')

    # ------------------------------------------------------------------
    # 30. PERIOADA SIDERALĂ ȘI PERIOADA SINODICĂ (Progressive 1/3: Definiții)
    # ------------------------------------------------------------------
    slides.append('''
  <section class="slide" id="slide-30">
    <h2 class="h2">Perioada siderală și perioada sinodică</h2>
    <div class="two-col-clean">
      <div class="col-clean">
        <h3 class="h3-sky">Perioada siderală ($T$)</h3>
        <p>Este timpul real necesar unei planete pentru a efectua o rotație completă $(360^\\circ)$ în jurul Soarelui, raportat la stelele îndepărtate (fixe).</p>
        <p class="muted">Aceasta este perioada care intră în Legea a III-a a lui Kepler $(T^2 = a^3)$. De exemplu, pentru Pământ $T_\\oplus = 1\\,\\text{an}$, iar pentru Marte $T_M = 1{,}88\\,\\text{ani}$.</p>
      </div>
      <div class="col-clean">
        <h3 class="h3-gold">Perioada sinodică ($S$)</h3>
        <p>Este intervalul de timp scurs între două <strong>configurații identice consecutive</strong> ale aceleiași planete, văzute de pe Pământ — de exemplu între două opoziții consecutive ale lui Marte.</p>
        <p class="muted">De ce diferă $S$ de $T$? Pentru că în timp ce planeta se rotește în jurul Soarelui, se mișcă și Pământul! Configurația se repetă abia atunci când cele două planete se aliniază din nou.</p>
      </div>
    </div>
  </section>
''')

    # ------------------------------------------------------------------
    # 31. DEDUCEREA FORMULEI PERIOADEI SINODICE (Progressive 2/3)
    # ------------------------------------------------------------------
    slides.append(f'''
  <section class="slide" id="slide-31">
    <h2 class="h2">Cum deducem formula perioadei sinodice</h2>
    <div class="split-vis-text">
      <div class="vis-box">
        {svg_synodic_clock()}
      </div>
      <div class="prose">
        <p>Putem gândi cele două planete ca pe <strong>acele unui ceas</strong> care se rotesc în același sens, cu viteze unghiulare medii $\\omega_1 = \\frac{{360^\\circ}}{{T_1}}$ și $\\omega_2 = \\frac{{360^\\circ}}{{T_2}}$.</p>
        <p>Planeta interioară se mișcă mai repede $(\\omega_1 &gt; \\omega_2)$, așa că unghiul dintre ele crește cu viteza relativă $\\omega_{{\\text{{rel}}}} = |\\omega_1 - \\omega_2|$. Ele se aliniază din nou exact când planeta rapidă câștigă un tur complet <span class="nw">$(360^\\circ)$:</span></p>
        <div class="eq-white-left">$$|\\omega_1 - \\omega_2| \\cdot S = 360^\\circ \\implies \\left|\\frac{{360^\\circ}}{{T_1}} - \\frac{{360^\\circ}}{{T_2}}\\right| = \\frac{{360^\\circ}}{{S}}$$</div>
        <div class="eq-hero-left">$$\\frac{{1}}{{S}} = \\left|\\frac{{1}}{{T_1}} - \\frac{{1}}{{T_2}}\\right|$$</div>
      </div>
    </div>
  </section>
''')

    # ------------------------------------------------------------------
    # 32. INTUIȚIA PERIOADEI SINODICE: MARTE VS. NEPTUN (Progressive 3/3)
    # ------------------------------------------------------------------
    slides.append('''
  <section class="slide" id="slide-32">
    <h2 class="h2">Două exemple concrete: Marte și Neptun</h2>
    <div class="two-col-clean">
      <div class="col-clean">
        <h3 class="h3-coral">Marte ($T_M = 1{,}88\\,\\text{ani}$)</h3>
        <p>Marte este relativ aproape de Pământ, deci viteza lui unghiulară nu este cu mult mai mică decât a Pământului. După un an, Pământul revine la punctul de plecare, dar Marte a parcurs deja mai mult de jumătate de orbită.</p>
        <div class="eq-white-left">$$\\frac{1}{S} = 1 - \\frac{1}{1{,}88} \\implies S \\approx 2{,}14\\,\\text{ani} \\; (780\\,\\text{zile})$$</div>
        <p class="muted">De aceea opozițiile lui Marte sunt relativ rare — o dată la mai bine de doi ani.</p>
      </div>
      <div class="col-clean">
        <h3 class="h3-sky">Neptun ($T_N = 164{,}8\\,\\text{ani}$)</h3>
        <p>O planetă foarte îndepărtată se mișcă extrem de încet printre stele (Neptun parcurge doar ~$2{,}2^\\circ$ într-un an). În formulă, termenul $\\frac{1}{T_N}$ devine aproape zero:</p>
        <div class="eq-white-left">$$\\frac{1}{S} = 1 - \\frac{1}{164{,}8} \\implies S \\approx 1{,}006\\,\\text{ani} \\; (367{,}5\\,\\text{zile})$$</div>
        <p class="muted">Concluzie intuitivă: cu cât o planetă exterioară este mai departe de Soare, cu atât perioada ei sinodică se apropie mai mult de <strong>1 an</strong>!</p>
      </div>
    </div>
  </section>
''')

    # ------------------------------------------------------------------
    # 33. APLICAȚIA 4 — URMĂTOAREA MIȘCARE RETROGRADĂ A LUI MARTE
    # ------------------------------------------------------------------
    slides.append('''
  <section class="slide" id="slide-33">
    <h2 class="h2">Aplicația 4 — Când revine Marte în mișcare retrogradă?</h2>
    <div class="problem-center-wrap">
      <p class="lead-p">Pe data de <strong>3 martie 2012</strong>, planeta Marte se afla în mișcare aparent retrogradă (în jurul opoziției). Configurația Soare–Pământ–Marte care produce mișcarea retrogradă se repetă periodic.</p>
      <p class="question-highlight">Știind că perioada siderală a lui Marte este $T_M = 1{,}88\\,\\text{ani}$, în jurul cărei date te aștepți ca Marte să reintre în mișcare retrogradă?</p>
      <ul class="choices-clean choices-horiz">
        <li>(a) &nbsp;27 noiembrie 2013</li>
        <li>(b) &nbsp;20 august 2012</li>
        <li>(c) &nbsp;22 aprilie 2014</li>
        <li>(d) &nbsp;13 iunie 2015</li>
      </ul>
    </div>
    <div class="source-quiet">Sursă: Supernova Guide · USAAAO 2016, Q15</div>
  </section>
''')

    # ------------------------------------------------------------------
    # 34. APLICAȚIA 4 — REZOLVARE
    # ------------------------------------------------------------------
    slides.append(f'''
  <section class="slide" id="slide-34">
    <h2 class="h2">Aplicația 4 — Rezolvare</h2>
    <div class="sol-flow-tight">
      <p>Mișcarea retrogradă are loc în jurul opoziției, deci intervalul dintre două episoade consecutive este <span class="nw"><strong>perioada sinodică $S$</strong>:</span></p>
      <div class="eq-white-center">$$\\frac{{1}}{{S}} = \\frac{{1}}{{T_\\oplus}} - \\frac{{1}}{{T_M}} = 1 - \\frac{{1}}{{1{{,}}88}} = \\frac{{0{{,}}88}}{{1{{,}}88}}\\,\\text{{ani}}^{{-1}}$$</div>
      <div class="eq-gold-center">$$S = \\frac{{1{{,}}88}}{{0{{,}}88}} \\approx 2{{,}}136\\,\\text{{ani}} \\approx 780\\,\\text{{zile}} \\; (2\\,\\text{{ani și }} 50\\,\\text{{zile}}) \\;\\longrightarrow\\; \\mathbf{{22\\,\\text{{aprilie }} 2014}} \\; \\text{{(c)}}$$</div>
    </div>
    <div class="timeline-wrap">
      {svg_solution_4_timeline()}
    </div>
    <div class="source-quiet">Sursă: Supernova Guide · USAAAO 2016, Q15</div>
  </section>
''')

    # ------------------------------------------------------------------
    # 35. RECAPITULARE — RELAȚIILE ESENȚIALE (Clean 2-col on pure black, zero boxes!)
    # ------------------------------------------------------------------
    slides.append('''
  <section class="slide" id="slide-35">
    <h2 class="h2">Recapitulare — Relațiile esențiale</h2>
    <div class="recap-grid">
      <div class="recap-item">
        <div class="recap-name">Periheliu și afeliu</div>
        <div class="recap-eq">$$r_p = a(1 - e), \\qquad r_a = a(1 + e)$$</div>
      </div>
      <div class="recap-item">
        <div class="recap-name">Semiaxe și excentricitate din $r_p$ și $r_a$</div>
        <div class="recap-eq">$$a = \\frac{r_p + r_a}{2}, \\quad e = \\frac{r_a - r_p}{r_a + r_p}, \\quad b = \\sqrt{r_p\\,r_a}$$</div>
      </div>
      <div class="recap-item">
        <div class="recap-name">Legea a II-a a lui Kepler (viteze extreme)</div>
        <div class="recap-eq">$$r_p\\,v_p = r_a\\,v_a \\;\\Longrightarrow\\; \\frac{v_p}{v_a} = \\frac{1 + e}{1 - e}$$</div>
      </div>
      <div class="recap-item">
        <div class="recap-name">Legea a III-a a lui Kepler (UA, ani, $M_\\odot$)</div>
        <div class="recap-eq">$$T^2 = a^3 \\qquad \\left(\\text{în jurul altei stele: }\\; T^2 = \\frac{a^3}{M}\\right)$$</div>
      </div>
      <div class="recap-item">
        <div class="recap-name">Elongația maximă a unei planete interioare</div>
        <div class="recap-eq">$$\\sin\\varepsilon_{\\max} = \\frac{r_{\\text{inf}}}{r_{\\text{obs}}}$$</div>
      </div>
      <div class="recap-item">
        <div class="recap-name">Perioada sinodică</div>
        <div class="recap-eq">$$\\frac{1}{S} = \\left|\\frac{1}{T_1} - \\frac{1}{T_2}\\right|$$</div>
      </div>
    </div>
  </section>
''')

    # ------------------------------------------------------------------
    # 36. KAHOOT (Minimalist, friendly on deep space)
    # ------------------------------------------------------------------
    slides.append('''
  <section class="slide slide-center-hero" id="slide-36">
    <h2 class="hero-clean-title">Test rapid — Kahoot</h2>
    <p class="hero-clean-sub">10 întrebări de consolidare · aproximativ 20 de minute</p>
  </section>
''')

    # ------------------------------------------------------------------
    # 37. SUPERNOVA GUIDE (Modest, sincere, clean on pure black)
    # ------------------------------------------------------------------
    slides.append('''
  <section class="slide" id="slide-37">
    <h2 class="h2">Exerciții suplimentare</h2>
    <div class="split-supernova">
      <div class="sn-left">
        <div class="sn-brand">
          <img src="../../assets/img/supernova_logo.png" alt="Logo Supernova Guide"/>
          <span>supernovaguide.com</span>
        </div>
        <p>Pentru exerciții suplimentare după tabără: <strong class="gold">supernovaguide.com</strong> — platformă gratuită de pregătire pentru olimpiadele de astronomie și astrofizică.</p>
        <ul class="sn-list">
          <li>Arhivă de probleme rezolvate (USAAAO / IOAA), inclusiv aplicațiile lucrate astăzi;</li>
          <li>Planetariu 3D interactiv și exerciții de orientare pe bolta cerească;</li>
          <li>Probleme zilnice de antrenament (POTD).</li>
        </ul>
        <div class="qr-clean">
          <span>QR CODE</span>
        </div>
      </div>
      <figure class="sn-right">
        <img src="photos/ui_planetarium.png" alt="Planetariu 3D Supernova Guide"/>
        <figcaption>Planetariu 3D interactiv — supernovaguide.com</figcaption>
      </figure>
    </div>
  </section>
''')

    # ------------------------------------------------------------------
    # 38. SURSE ȘI CREDITE (Clean classic closing bibliography)
    # ------------------------------------------------------------------
    slides.append('''
  <section class="slide" id="slide-38">
    <h2 class="h2">Surse și credite</h2>
    <div class="credits-list">
      <div class="credit-group">
        <h3>Bibliografie și probleme</h3>
        <ul>
          <li>Mihail Sandu — <em>Astronomie și Astrofizică</em> (manual de pregătire pentru olimpiade)</li>
          <li>Supernova Guide &amp; arhiva oficială USAAAO (2016, 2019, 2021) — <em>supernovaguide.com</em></li>
          <li>NASA / JPL Small-Body Database — date orbitale pentru asteroidul <em>(4633) Marinbica</em></li>
        </ul>
      </div>
      <div class="credit-group">
        <h3>Imagini astronomice și istorice</h3>
        <ul>
          <li>European Southern Observatory (ESO) — Y. Beletsky (LCO), cerul nocturn deasupra Atacama</li>
          <li>European Space Agency (ESA) / MPS for OSIRIS Team — Planeta Marte (sonda Rosetta)</li>
          <li>NASA / Goddard Space Flight Center / University of Arizona — Asteroidul (101955) Bennu (OSIRIS-REx)</li>
          <li>International Gemini Observatory / NOIRLab / NSF / AURA / R. Proctor — Bucla retrogradă a lui Marte</li>
          <li>Wikimedia Commons — Tycho Brahe, <em>Astronomiae instauratae mechanica</em> (1598); Cometa C/2020 F3 (NEOWISE), SimgDe (CC BY-SA 4.0)</li>
        </ul>
      </div>
    </div>
  </section>
''')

    return f'''<!DOCTYPE html>
<html lang="ro">
<head>
  <meta charset="UTF-8"/>
  <meta name="viewport" content="width=1920, initial-scale=1.0"/>
  <link rel="icon" href="data:,"/>
  <title>Legile lui Kepler și Mișcările Planetelor — Tabăra Națională „Marin Dacian Bica” 2027 (J2)</title>

  <!-- Clean modern sans-serif typography (zero magazine serifs!) -->
  <link rel="preconnect" href="https://fonts.googleapis.com"/>
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin/>
  <link href="https://fonts.googleapis.com/css2?family=Inter:ital,wght@0,400;0,500;0,600;0,700;1,400&family=Montserrat:wght@600;700;800&display=swap" rel="stylesheet"/>

  <!-- Real Vector KaTeX -->
  <link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/katex.min.css"/>
  <script defer src="https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/katex.min.js"></script>
  <script defer src="https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/contrib/auto-render.min.js"></script>

  <style>
    :root {{
      --bg: #000000;
      --deep: #050814;
      --white: #FFFFFF;
      --text: #F1F5F9;
      --muted: #94A3B8;
      --sky: #5CB8FF;
      --gold: #FFD166;
      --coral: #FF7B72;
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
      background: #000000;
      font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
      color: var(--text);
      -webkit-font-smoothing: antialiased;
      print-color-adjust: exact;
      -webkit-print-color-adjust: exact;
    }}

    .slide {{
      width: 1920px;
      height: 1080px;
      position: relative;
      overflow: hidden;
      background: var(--bg);
      padding: 72px 100px 68px;
      page-break-after: always;
      break-after: page;
    }}

    .slide-deep {{
      background: radial-gradient(ellipse 90% 80% at 35% 50%, #070C1E 0%, #000000 75%);
    }}

    .slide-cover {{
      padding: 0;
    }}

    .slide-center-hero {{
      background: radial-gradient(ellipse 75% 70% at 50% 50%, #080E22 0%, #000000 72%);
      display: flex;
      flex-direction: column;
      align-items: center;
      justify-content: center;
      text-align: center;
    }}

    /* Clean Titles */
    .h2 {{
      font-family: 'Montserrat', sans-serif;
      font-weight: 700;
      font-size: 48px;
      line-height: 1.15;
      letter-spacing: -0.015em;
      color: var(--white);
      margin-bottom: 44px;
    }}

    .h3-sky {{
      font-family: 'Montserrat', sans-serif;
      font-weight: 700;
      font-size: 32px;
      color: var(--sky);
      margin-bottom: 24px;
    }}

    .h3-gold {{
      font-family: 'Montserrat', sans-serif;
      font-weight: 700;
      font-size: 32px;
      color: var(--gold);
      margin-bottom: 24px;
    }}

    .h3-coral {{
      font-family: 'Montserrat', sans-serif;
      font-weight: 700;
      font-size: 32px;
      color: var(--coral);
      margin-bottom: 24px;
    }}

    /* Accent text helpers */
    .gold {{ color: var(--gold); }}
    .sky {{ color: var(--sky); }}
    .coral {{ color: var(--coral); }}
    .muted {{ color: var(--muted); }}

    code {{
      font-family: 'Inter', sans-serif;
      font-weight: 600;
      color: var(--white);
    }}

    /* KaTeX dark-space polish */
    .katex {{
      font-size: 1.04em;
      white-space: nowrap;
    }}
    .katex-display {{
      margin: 0 !important;
    }}
    .nw {{
      white-space: nowrap;
    }}

    /* ================= COVER SLIDE ================= */
    .cover-bg {{
      position: absolute;
      inset: 0;
      width: 100%;
      height: 100%;
      object-fit: cover;
      object-position: center 40%;
    }}

    .cover-scrim {{
      position: absolute;
      inset: 0;
      background:
        linear-gradient(90deg, rgba(0,0,0,0.88) 0%, rgba(0,0,0,0.60) 52%, rgba(0,0,0,0.18) 100%),
        linear-gradient(0deg, rgba(0,0,0,0.88) 0%, rgba(0,0,0,0.18) 55%, rgba(0,0,0,0.12) 100%);
    }}

    .cover-body {{
      position: absolute;
      left: 104px;
      bottom: 118px;
      max-width: 1200px;
      z-index: 2;
    }}

    .cover-context {{
      font-family: 'Montserrat', sans-serif;
      font-size: 18px;
      font-weight: 600;
      letter-spacing: 0.14em;
      color: var(--gold);
      margin-bottom: 28px;
    }}

    .cover-h1 {{
      font-family: 'Montserrat', sans-serif;
      font-weight: 800;
      font-size: 82px;
      line-height: 1.06;
      letter-spacing: -0.02em;
      color: var(--white);
      margin-bottom: 30px;
    }}

    .cover-topics {{
      font-size: 27px;
      line-height: 1.48;
      color: #CBD5E1;
      max-width: 1020px;
      margin-bottom: 52px;
    }}

    .cover-author {{
      font-family: 'Montserrat', sans-serif;
      font-size: 22px;
      font-weight: 600;
      letter-spacing: 0.12em;
      color: var(--white);
    }}

    .credit-corner {{
      position: absolute;
      right: 48px;
      bottom: 32px;
      font-size: 15px;
      color: rgba(241, 245, 249, 0.65);
      z-index: 3;
    }}

    .source-quiet {{
      position: absolute;
      left: 100px;
      bottom: 42px;
      font-size: 17px;
      color: var(--muted);
    }}

    /* ================= PROSE & SPLIT LAYOUTS ================= */
    .prose {{
      display: flex;
      flex-direction: column;
      gap: 28px;
      font-size: 27px;
      line-height: 1.56;
      color: var(--text);
    }}

    .prose strong {{
      font-weight: 600;
      color: var(--white);
    }}
    .prose strong.gold {{ color: var(--gold); }}
    .prose strong.sky {{ color: var(--sky); }}
    .prose strong.coral {{ color: var(--coral); }}

    .split-text-vis {{
      display: grid;
      grid-template-columns: 1.02fr 0.98fr;
      gap: 72px;
      height: 820px;
      align-items: center;
    }}

    .split-vis-text {{
      display: grid;
      grid-template-columns: 1.06fr 0.94fr;
      gap: 68px;
      height: 820px;
      align-items: center;
    }}

    .split-text-photo {{
      display: grid;
      grid-template-columns: 1.08fr 0.88fr;
      gap: 72px;
      height: 820px;
      align-items: center;
    }}

    .split-photo-text {{
      display: grid;
      grid-template-columns: 0.84fr 1.12fr;
      gap: 76px;
      height: 820px;
      align-items: center;
    }}

    .split-text-photo-wide {{
      display: grid;
      grid-template-columns: 1.08fr 0.92fr;
      gap: 64px;
      height: 780px;
      align-items: center;
    }}

    .vis-box {{
      width: 100%;
      height: 740px;
      display: flex;
      align-items: center;
      justify-content: center;
    }}

    /* Photos integrated naturally on pure black (ZERO cards/borders!) */
    .photo-col,
    .photo-col-center,
    .photo-col-blend {{
      display: flex;
      flex-direction: column;
      align-items: center;
      justify-content: center;
      height: 780px;
    }}

    .photo-clean {{
      max-height: 700px;
      max-width: 100%;
      object-fit: contain;
      display: block;
    }}

    .photo-space-globe {{
      width: 640px;
      height: 640px;
      object-fit: contain;
      display: block;
    }}

    .photo-space-square {{
      width: 710px;
      height: 710px;
      object-fit: contain;
      display: block;
    }}

    .comet-vignette {{
      position: relative;
      width: 100%;
      overflow: hidden;
    }}

    .comet-vignette::after {{
      content: "";
      position: absolute;
      inset: 0;
      pointer-events: none;
      box-shadow: inset 0 0 64px 36px #000000;
    }}

    .photo-fade-edges {{
      width: 100%;
      max-height: 600px;
      object-fit: cover;
      display: block;
    }}

    figcaption {{
      margin-top: 18px;
      font-size: 16px;
      line-height: 1.4;
      color: var(--muted);
      text-align: center;
      max-width: 700px;
    }}

    /* ================= ELLIPSE PROGRESSIVE (SLIDES 08-10) ================= */
    .top-vis {{
      width: 100%;
      height: 500px;
      display: flex;
      align-items: center;
      justify-content: center;
    }}

    .bottom-prose-2col {{
      display: grid;
      grid-template-columns: 1fr 1fr;
      gap: 64px;
      margin-top: 38px;
      font-size: 26px;
      line-height: 1.56;
      color: var(--text);
    }}

    .bottom-formula-split {{
      display: grid;
      grid-template-columns: 1.1fr 0.9fr;
      gap: 64px;
      margin-top: 48px;
      align-items: center;
    }}

    .prose-compact p {{
      font-size: 27px;
      line-height: 1.56;
    }}

    .eq-gold-inline {{
      font-size: 40px;
      color: var(--gold);
    }}

    .center-derivation {{
      max-width: 1580px;
      margin-top: 18px;
      display: flex;
      flex-direction: column;
      gap: 44px;
    }}

    .lead-p {{
      font-size: 29px;
      line-height: 1.56;
      color: var(--text);
    }}

    .deriv-row {{
      display: grid;
      grid-template-columns: 1.25fr 0.75fr;
      gap: 56px;
      align-items: center;
      padding: 18px 0;
    }}

    .deriv-explain {{
      font-size: 26px;
      line-height: 1.55;
      color: var(--text);
    }}

    .deriv-eq {{
      font-size: 42px;
      color: var(--gold);
    }}

    /* ================= KEPLER LAWS (SLIDES 11-15) ================= */
    .law-statement {{
      font-size: 31px;
      line-height: 1.5;
      color: var(--text);
      max-width: 1520px;
      margin-bottom: 18px;
    }}

    .mid-vis-k1 {{
      width: 100%;
      height: 470px;
      display: flex;
      align-items: center;
      justify-content: center;
    }}

    .bottom-note {{
      font-size: 25px;
      line-height: 1.55;
      color: var(--muted);
      max-width: 1620px;
      margin-top: 22px;
    }}

    .eq-hero-left {{
      font-size: 38px;
      color: var(--gold);
      margin: 6px 0;
    }}
    .eq-hero-left .katex-display,
    .eq-hero-left .katex-display > .katex,
    .eq-white-left .katex-display,
    .eq-white-left .katex-display > .katex,
    .eq-gold-big .katex-display,
    .eq-gold-big .katex-display > .katex {{
      text-align: left !important;
    }}

    .eq-white-left {{
      font-size: 32px;
      color: var(--white);
      margin: 4px 0;
    }}

    .center-stack {{
      max-width: 1440px;
      margin: 64px auto 0;
      text-align: center;
      display: flex;
      flex-direction: column;
      gap: 44px;
      align-items: center;
    }}

    .law-statement-center {{
      font-size: 31px;
      line-height: 1.55;
      color: var(--text);
      max-width: 1320px;
    }}

    .eq-giant-gold {{
      font-size: 56px;
      color: var(--gold);
      margin: 14px 0;
    }}

    .explain-center {{
      font-size: 27px;
      line-height: 1.56;
      max-width: 1300px;
      color: var(--text);
    }}

    .two-col-clean {{
      display: grid;
      grid-template-columns: 1fr 1fr;
      gap: 100px;
      margin-top: 56px;
      align-items: start;
    }}

    .col-clean {{
      display: flex;
      flex-direction: column;
      gap: 28px;
      font-size: 27px;
      line-height: 1.58;
    }}

    .eq-gold-big {{
      font-size: 46px;
      color: var(--gold);
      margin: 14px 0;
    }}

    /* ================= PROBLEMS & SOLUTIONS ================= */
    .question-highlight {{
      font-size: 30px;
      font-weight: 600;
      line-height: 1.48;
      color: var(--gold);
    }}

    .choices-clean {{
      list-style: none;
      display: flex;
      flex-direction: column;
      gap: 18px;
      margin-top: 8px;
      font-size: 28px;
      color: var(--white);
    }}

    .choices-horiz {{
      display: grid;
      grid-template-columns: repeat(4, 1fr);
      gap: 28px;
      margin-top: 24px;
      font-size: 30px;
    }}

    .choices-horiz-5 {{
      display: grid;
      grid-template-columns: repeat(5, 1fr);
      gap: 24px;
      margin-top: 24px;
      font-size: 30px;
    }}

    .problem-center-wrap {{
      max-width: 1460px;
      margin-top: 90px;
      display: flex;
      flex-direction: column;
      gap: 40px;
    }}

    .sol-flow {{
      max-width: 1560px;
      margin-top: 28px;
      display: flex;
      flex-direction: column;
      gap: 32px;
      font-size: 28px;
      line-height: 1.56;
    }}

    .sol-flow-tight {{
      max-width: 1580px;
      margin-top: 16px;
      display: flex;
      flex-direction: column;
      gap: 26px;
      font-size: 28px;
      line-height: 1.54;
    }}

    .eq-white-center {{
      font-size: 40px;
      color: var(--white);
      margin: 8px 0;
    }}

    .eq-gold-center {{
      font-size: 42px;
      color: var(--gold);
      margin: 8px 0;
    }}

    .sol-notes {{
      margin-top: 26px;
      display: flex;
      flex-direction: column;
      gap: 22px;
      font-size: 25px;
      line-height: 1.56;
      color: var(--text);
    }}

    .timeline-wrap {{
      margin-top: 52px;
      height: 210px;
      width: 100%;
    }}

    /* ================= RECAP, KAHOOT, SUPERNOVA, CREDITS ================= */
    .recap-grid {{
      display: grid;
      grid-template-columns: 1fr 1fr;
      gap: 54px 96px;
      margin-top: 38px;
    }}

    .recap-item {{
      display: flex;
      flex-direction: column;
      gap: 16px;
    }}

    .recap-name {{
      font-family: 'Montserrat', sans-serif;
      font-size: 23px;
      font-weight: 600;
      color: var(--sky);
    }}

    .recap-eq {{
      font-size: 32px;
      color: var(--gold);
    }}
    .recap-eq .katex-display,
    .recap-eq .katex-display > .katex {{
      text-align: left !important;
    }}

    .hero-clean-title {{
      font-family: 'Montserrat', sans-serif;
      font-weight: 800;
      font-size: 76px;
      color: var(--white);
      margin-bottom: 24px;
    }}

    .hero-clean-sub {{
      font-size: 32px;
      color: var(--muted);
    }}

    .split-supernova {{
      display: grid;
      grid-template-columns: 0.92fr 1.08fr;
      gap: 72px;
      height: 800px;
      align-items: center;
    }}

    .sn-left {{
      display: flex;
      flex-direction: column;
      gap: 28px;
      font-size: 26px;
      line-height: 1.54;
    }}

    .sn-brand {{
      display: flex;
      align-items: center;
      gap: 18px;
    }}

    .sn-brand img {{
      width: 60px;
      height: 60px;
      object-fit: contain;
    }}

    .sn-brand span {{
      font-family: 'Montserrat', sans-serif;
      font-size: 30px;
      font-weight: 700;
      color: var(--white);
    }}

    .sn-list {{
      padding-left: 26px;
      display: flex;
      flex-direction: column;
      gap: 14px;
      font-size: 24px;
      line-height: 1.48;
      color: #CBD5E1;
    }}

    .qr-clean {{
      margin-top: 8px;
      width: 136px;
      height: 136px;
      border: 1.5px dashed rgba(255, 255, 255, 0.35);
      display: flex;
      align-items: center;
      justify-content: center;
      font-family: 'Montserrat', sans-serif;
      font-size: 14px;
      letter-spacing: 0.12em;
      color: var(--muted);
    }}

    .sn-right {{
      display: flex;
      flex-direction: column;
      align-items: center;
    }}

    .sn-right img {{
      width: 100%;
      height: auto;
      display: block;
    }}

    .credits-list {{
      display: flex;
      flex-direction: column;
      gap: 54px;
      margin-top: 32px;
      max-width: 1580px;
    }}

    .credit-group h3 {{
      font-family: 'Montserrat', sans-serif;
      font-size: 26px;
      font-weight: 700;
      color: var(--gold);
      margin-bottom: 20px;
    }}

    .credit-group ul {{
      padding-left: 28px;
      display: flex;
      flex-direction: column;
      gap: 16px;
      font-size: 24px;
      line-height: 1.5;
      color: #CBD5E1;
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
