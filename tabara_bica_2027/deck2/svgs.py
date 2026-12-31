#!/usr/bin/env python3
"""
Bespoke, mathematically accurate inline SVGs (100% Romanian labels) on pure #000000 black
for Tabăra Națională „Marin Dacian Bica” 2027 — Deck 2 (Sistemul Soare–Pământ–Lună, Faze și Eclipse).

All 12 visual QA refinements applied: zero overlaps, zero clipping, proper <tspan> subscripts,
clean black text halos over reference axes, and smooth space-black fades.
"""

import math


def _sub(base: str, sub: str) -> str:
    return f'{base}<tspan dy="5" font-size="72%">{sub}</tspan><tspan dy="-5"></tspan>'


def _moon_phase_disc(cx: float, cy: float, r: float, phase_deg: float, uid: str,
                     stroke_col: str = "#94A3B8", stroke_w: float = 1.6) -> str:
    """Exact Northern-Hemisphere apparent Moon phase disc at (cx, cy) with radius r."""
    deg = phase_deg % 360.0
    dark = "#111622"
    lit = "#E5E7EB"
    parts = [f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r:.1f}" fill="{dark}" stroke="{stroke_col}" stroke-width="{stroke_w}"/>']
    if abs(deg) < 1e-3 or abs(deg - 360.0) < 1e-3:
        return "\n".join(parts)
    if abs(deg - 180.0) < 1e-3:
        parts.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r - 0.5:.1f}" fill="{lit}"/>')
        return "\n".join(parts)

    rx = r * abs(math.cos(math.radians(deg)))
    x_top, y_top = cx, cy - r
    x_bot, y_bot = cx, cy + r

    if deg < 180.0:
        if abs(deg - 90.0) < 1e-3:
            d = f"M {x_top:.2f},{y_top:.2f} A {r:.2f},{r:.2f} 0 0,1 {x_bot:.2f},{y_bot:.2f} L {x_top:.2f},{y_top:.2f} Z"
        else:
            sweep_t = 0 if deg < 90.0 else 1
            d = (f"M {x_top:.2f},{y_top:.2f} "
                 f"A {r:.2f},{r:.2f} 0 0,1 {x_bot:.2f},{y_bot:.2f} "
                 f"A {rx:.2f},{r:.2f} 0 0,{sweep_t} {x_top:.2f},{y_top:.2f} Z")
    else:
        if abs(deg - 270.0) < 1e-3:
            d = f"M {x_top:.2f},{y_top:.2f} A {r:.2f},{r:.2f} 0 0,0 {x_bot:.2f},{y_bot:.2f} L {x_top:.2f},{y_top:.2f} Z"
        else:
            sweep_t = 0 if deg < 270.0 else 1
            d = (f"M {x_top:.2f},{y_top:.2f} "
                 f"A {r:.2f},{r:.2f} 0 0,0 {x_bot:.2f},{y_bot:.2f} "
                 f"A {rx:.2f},{r:.2f} 0 0,{sweep_t} {x_top:.2f},{y_top:.2f} Z")

    parts.append(f'<path d="{d}" fill="{lit}"/>')
    parts.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r:.1f}" fill="none" stroke="{stroke_col}" stroke-width="{stroke_w}"/>')
    return "\n".join(parts)


def _space_moon_half_lit(cx: float, cy: float, r: float, lit_side: str = "right",
                         stroke_col: str = "#CBD5E1", stroke_w: float = 1.5) -> str:
    """Draws a Moon viewed from above the North Pole with one half lit toward the Sun."""
    dark = "#111622"
    lit = "#E5E7EB"
    if lit_side == "right":
        d = f"M {cx:.1f},{cy - r:.1f} A {r:.1f},{r:.1f} 0 0,1 {cx:.1f},{cy + r:.1f} Z"
    elif lit_side == "left":
        d = f"M {cx:.1f},{cy - r:.1f} A {r:.1f},{r:.1f} 0 0,0 {cx:.1f},{cy + r:.1f} Z"
    else:
        d = f"M {cx - r:.1f},{cy:.1f} A {r:.1f},{r:.1f} 0 0,1 {cx + r:.1f},{cy:.1f} Z"
    return (
        f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r:.1f}" fill="{dark}"/>'
        f'<path d="{d}" fill="{lit}"/>'
        f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r:.1f}" fill="none" stroke="{stroke_col}" stroke-width="{stroke_w}"/>'
    )


def svg_daily_delay() -> str:
    """Slide 03: Why the Moon rises ~50 minutes later each day (zero label collisions!)."""
    W, H = 880, 680
    cx, cy = 225.0, 350.0
    R_orb = 318.0
    R_e = 62.0

    a1 = 0.0
    a2 = math.radians(-27.0)
    m1x, m1y = cx + R_orb * math.cos(a1), cy + R_orb * math.sin(a1)
    m2x, m2y = cx + R_orb * math.cos(a2), cy + R_orb * math.sin(a2)

    o1x, o1y = cx + R_e * math.cos(a1), cy + R_e * math.sin(a1)
    o2x, o2y = cx + R_e * math.cos(a2), cy + R_e * math.sin(a2)

    arc_start = math.radians(34)
    arc_end = math.radians(-58)
    asx, asy = cx + R_orb * math.cos(arc_start), cy + R_orb * math.sin(arc_start)
    aex, aey = cx + R_orb * math.cos(arc_end), cy + R_orb * math.sin(arc_end)

    ar = 118.0
    ax1, ay1 = cx + ar, cy
    ax2, ay2 = cx + ar * math.cos(a2), cy + ar * math.sin(a2)

    rr = R_e + 20
    rsx, rsy = cx + rr * math.cos(math.radians(150)), cy + rr * math.sin(math.radians(150))
    rex, rey = cx + rr * math.cos(math.radians(75)), cy + rr * math.sin(math.radians(75))

    return f'''<svg viewBox="0 0 {W} {H}" width="100%" height="100%" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Întârzierea zilnică a răsăritului Lunii cu aproximativ 50 de minute">
  <defs>
    <marker id="arrSky3" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="#5CB8FF"/>
    </marker>
    <marker id="arrGold3" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="#FFD166"/>
    </marker>
  </defs>

  <!-- Lunar orbit arc -->
  <path d="M {asx:.1f},{asy:.1f} A {R_orb:.1f},{R_orb:.1f} 0 0,0 {aex:.1f},{aey:.1f}"
        fill="none" stroke="rgba(255,255,255,0.28)" stroke-width="2.2" stroke-dasharray="7 6"/>
  <!-- Highlighted 1-day arc -->
  <path d="M {m1x:.1f},{m1y:.1f} A {R_orb:.1f},{R_orb:.1f} 0 0,0 {m2x + 4:.1f},{m2y + 18:.1f}"
        fill="none" stroke="#FFD166" stroke-width="3.6" marker-end="url(#arrGold3)"/>

  <!-- Lines of sight -->
  <line x1="{cx}" y1="{cy}" x2="{m1x - 24:.1f}" y2="{m1y:.1f}" stroke="rgba(255,255,255,0.45)" stroke-width="1.8" stroke-dasharray="5 5"/>
  <line x1="{cx}" y1="{cy}" x2="{m2x - 22:.1f}" y2="{m2y + 11:.1f}" stroke="#FFD166" stroke-width="2.0" stroke-dasharray="5 5"/>

  <!-- Angle arc & cleanly separated label well inside sector -->
  <path d="M {ax1:.1f},{ay1:.1f} A {ar:.1f},{ar:.1f} 0 0,0 {ax2:.1f},{ay2:.1f}"
        fill="none" stroke="#FFD166" stroke-width="2.8"/>
  <text x="{cx + ar + 18:.1f}" y="{cy - 26:.1f}" font-family="Inter, sans-serif" font-size="22" font-weight="700" fill="#FFD166">~12,2° / zi</text>
  <text x="{cx + ar + 18:.1f}" y="{cy - 3:.1f}" font-family="Inter, sans-serif" font-size="16" fill="#94A3B8" stroke="#000000" stroke-width="4" paint-order="stroke">(față de Soare)</text>

  <!-- Earth -->
  <circle cx="{cx}" cy="{cy}" r="{R_e + 12}" fill="rgba(92,184,255,0.12)"/>
  <circle cx="{cx}" cy="{cy}" r="{R_e}" fill="#0F294A" stroke="#5CB8FF" stroke-width="2.6"/>
  <text x="{cx}" y="{cy + 7}" text-anchor="middle" font-family="Inter, sans-serif" font-size="21" font-weight="700" fill="#FFFFFF">Pământ</text>

  <!-- Earth rotation arrow -->
  <path d="M {rsx:.1f},{rsy:.1f} A {rr:.1f},{rr:.1f} 0 0,0 {rex:.1f},{rey:.1f}"
        fill="none" stroke="#5CB8FF" stroke-width="2.8" marker-end="url(#arrSky3)"/>
  <text x="{cx - 75:.1f}" y="{cy + 126:.1f}" text-anchor="middle" font-family="Inter, sans-serif" font-size="19" font-weight="600" fill="#5CB8FF">Rotație proprie</text>
  <text x="{cx - 75:.1f}" y="{cy + 150:.1f}" text-anchor="middle" font-family="Inter, sans-serif" font-size="17" fill="#94A3B8">(15° / oră · 24 h)</text>

  <!-- Extra rotation callout -->
  <circle cx="{o1x:.1f}" cy="{o1y:.1f}" r="6" fill="#FFFFFF"/>
  <circle cx="{o2x:.1f}" cy="{o2y:.1f}" r="6.5" fill="#FFD166"/>
  <line x1="{o2x - 4:.1f}" y1="{o2y - 10:.1f}" x2="{cx - 20:.1f}" y2="{cy - 128:.1f}" stroke="#FFD166" stroke-width="1.6"/>
  <text x="{cx - 24:.1f}" y="{cy - 156:.1f}" text-anchor="middle" font-family="Inter, sans-serif" font-size="21" font-weight="700" fill="#FFD166">+ ~50 min</text>
  <text x="{cx - 24:.1f}" y="{cy - 132:.1f}" text-anchor="middle" font-family="Inter, sans-serif" font-size="17" fill="#CBD5E1">rotație suplimentară</text>

  <!-- Moon Day 1 -->
  <circle cx="{m1x:.1f}" cy="{m1y:.1f}" r="21" fill="#CBD5E1" stroke="#FFFFFF" stroke-width="2"/>
  <text x="{m1x + 32:.1f}" y="{m1y - 4:.1f}" font-family="Inter, sans-serif" font-size="22" font-weight="700" fill="#FFFFFF">Ziua 1</text>
  <text x="{m1x + 32:.1f}" y="{m1y + 22:.1f}" font-family="Inter, sans-serif" font-size="18" fill="#94A3B8">Luna la orizont</text>

  <!-- Moon Day 2 -->
  <circle cx="{m2x:.1f}" cy="{m2y:.1f}" r="21" fill="#FFD166" stroke="#FFFFFF" stroke-width="2"/>
  <text x="{m2x + 30:.1f}" y="{m2y - 6:.1f}" font-family="Inter, sans-serif" font-size="22" font-weight="700" fill="#FFD166">Ziua 2</text>
  <text x="{m2x + 30:.1f}" y="{m2y + 20:.1f}" font-family="Inter, sans-serif" font-size="18" fill="#CBD5E1">Luna avansează spre Est</text>

  <text x="{W/2:.1f}" y="{H - 16}" text-anchor="middle" font-family="Inter, sans-serif" font-size="17" fill="#94A3B8">Vedere de deasupra Polului Nord · unghiul de 12,2° este mărit pentru claritate</text>
</svg>'''


def svg_lunar_ellipse() -> str:
    """Slide 04: First approximation — Moon's elliptical orbit with Earth in focus F1."""
    W, H = 920, 640
    cx, cy = 460.0, 330.0
    a = 248.0
    e = 0.42
    b = a * math.sqrt(1 - e * e)
    c = a * e
    f1x = cx - c
    f2x = cx + c

    ang_m = math.radians(-38)
    mx = cx + a * math.cos(ang_m)
    my = cy + b * math.sin(ang_m)

    tx = -a * math.sin(ang_m)
    ty = b * math.cos(ang_m)
    tlen = math.hypot(tx, ty)
    tx, ty = -tx / tlen * 68, -ty / tlen * 68

    return f'''<svg viewBox="0 0 {W} {H}" width="100%" height="100%" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Orbita eliptică a Lunii cu Pământul într-un focar">
  <defs>
    <marker id="arrW4" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="#FFFFFF"/>
    </marker>
    <marker id="arrG4" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="#FFD166"/>
    </marker>
  </defs>

  <!-- Perturbation cue cleanly at top-right, well above the ellipse! -->
  <line x1="{W - 210}" y1="48" x2="{W - 36}" y2="48" stroke="#FFD166" stroke-width="2.6" stroke-dasharray="7 5" marker-end="url(#arrG4)"/>
  <text x="{W - 224}" y="44" text-anchor="end" font-family="Inter, sans-serif" font-size="19" font-weight="700" fill="#FFD166">Atracția Soarelui</text>
  <text x="{W - 224}" y="68" text-anchor="end" font-family="Inter, sans-serif" font-size="16" fill="#94A3B8">(perturbații orbitale)</text>

  <!-- Major axis -->
  <line x1="{cx - a - 20:.1f}" y1="{cy}" x2="{cx + a + 20:.1f}" y2="{cy}" stroke="rgba(255,255,255,0.20)" stroke-width="1.4" stroke-dasharray="6 6"/>

  <!-- Orbit ellipse -->
  <ellipse cx="{cx}" cy="{cy}" rx="{a:.1f}" ry="{b:.1f}" fill="rgba(92,184,255,0.05)" stroke="#5CB8FF" stroke-width="3.2"/>

  <!-- Radius vector Earth-Moon -->
  <line x1="{f1x:.1f}" y1="{cy}" x2="{mx:.1f}" y2="{my:.1f}" stroke="rgba(255,255,255,0.45)" stroke-width="1.8" stroke-dasharray="5 5"/>

  <!-- Earth at focus F1 -->
  <circle cx="{f1x:.1f}" cy="{cy}" r="30" fill="rgba(92,184,255,0.20)"/>
  <circle cx="{f1x:.1f}" cy="{cy}" r="18" fill="#5CB8FF" stroke="#FFFFFF" stroke-width="1.5"/>
  <text x="{f1x:.1f}" y="{cy + 48}" text-anchor="middle" font-family="Inter, sans-serif" font-size="21" font-weight="700" fill="#5CB8FF">Pământ (F₁)</text>

  <!-- Empty focus F2 -->
  <circle cx="{f2x:.1f}" cy="{cy}" r="6" fill="#000000" stroke="#94A3B8" stroke-width="2"/>
  <text x="{f2x:.1f}" y="{cy + 36}" text-anchor="middle" font-family="Inter, sans-serif" font-size="18" fill="#94A3B8">F₂ (focar gol)</text>

  <!-- Perigee cleanly OUTSIDE left vertex -->
  <circle cx="{cx - a:.1f}" cy="{cy}" r="8" fill="#FFD166"/>
  <text x="{cx - a - 20:.1f}" y="{cy - 6}" text-anchor="end" font-family="Inter, sans-serif" font-size="22" font-weight="700" fill="#FFD166">Perigeu</text>
  <text x="{cx - a - 20:.1f}" y="{cy + 20}" text-anchor="end" font-family="Inter, sans-serif" font-size="17" fill="#94A3B8">cel mai aproape</text>

  <!-- Apogee cleanly OUTSIDE right vertex -->
  <circle cx="{cx + a:.1f}" cy="{cy}" r="8" fill="#5CB8FF"/>
  <text x="{cx + a + 20:.1f}" y="{cy - 6}" text-anchor="start" font-family="Inter, sans-serif" font-size="22" font-weight="700" fill="#5CB8FF">Apogeu</text>
  <text x="{cx + a + 20:.1f}" y="{cy + 20}" text-anchor="start" font-family="Inter, sans-serif" font-size="17" fill="#94A3B8">cel mai departe</text>

  <!-- Moon + velocity vector -->
  <line x1="{mx:.1f}" y1="{my:.1f}" x2="{mx + tx:.1f}" y2="{my + ty:.1f}" stroke="#FFFFFF" stroke-width="2.6" marker-end="url(#arrW4)"/>
  <circle cx="{mx:.1f}" cy="{my:.1f}" r="14" fill="#E2E8F0" stroke="#FFFFFF" stroke-width="2"/>
  <text x="{mx + 22:.1f}" y="{my - 10:.1f}" font-family="Inter, sans-serif" font-size="22" font-weight="700" fill="#FFFFFF">Luna</text>

  <text x="{W/2:.1f}" y="{H - 16}" text-anchor="middle" font-family="Inter, sans-serif" font-size="17" fill="#94A3B8">Excentricitatea reală a Lunii (e = 0,0549) este exagerată în desen pentru claritate</text>
</svg>'''


def svg_orbital_tilt() -> str:
    """Slide 05: Side view of Moon's orbital plane tilted by 5.145 deg (zero clipping!)."""
    W, H = 920, 620
    sx, sy = 96.0, 310.0
    ex, ey = 568.0, 310.0
    L_half = 178.0
    tilt = math.radians(19.5)
    dx = L_half * math.cos(tilt)
    dy = L_half * math.sin(tilt)

    m_high_x, m_high_y = ex - dx, ey - dy
    m_low_x, m_low_y = ex + dx, ey + dy

    ar = 122.0
    a_ex, a_ey = ex - ar, ey
    a_mx, a_my = ex - ar * math.cos(tilt), ey - ar * math.sin(tilt)

    return f'''<svg viewBox="0 0 {W} {H}" width="100%" height="100%" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Înclinarea orbitei Lunii cu 5,145 grade față de ecliptică">
  <!-- Ecliptic plane line -->
  <line x1="{sx + 56}" y1="{sy}" x2="{W - 44}" y2="{ey}" stroke="#FFD166" stroke-width="2.4" stroke-dasharray="10 7"/>
  <text x="332" y="{ey + 38}" text-anchor="middle" font-family="Inter, sans-serif" font-size="20" font-weight="600" fill="#FFD166">Planul eclipticii</text>
  <text x="332" y="{ey + 62}" text-anchor="middle" font-family="Inter, sans-serif" font-size="16" fill="#94A3B8">(Pământ–Soare)</text>

  <!-- Subtle Earth shadow corridor along ecliptic -->
  <polygon points="{ex},{ey - 15} {W - 44},{ey - 7} {W - 44},{ey + 7} {ex},{ey + 15}" fill="rgba(148,163,184,0.16)"/>
  <text x="{ex + 155}" y="{ey - 22}" text-anchor="middle" font-family="Inter, sans-serif" font-size="16" fill="#94A3B8">Umbra Pământului</text>

  <!-- Tilted Lunar orbital plane -->
  <line x1="{m_high_x - 22:.1f}" y1="{m_high_y - 8:.1f}" x2="{m_low_x + 22:.1f}" y2="{m_low_y + 8:.1f}" stroke="#5CB8FF" stroke-width="3.6"/>
  <text x="{m_low_x - 36:.1f}" y="{m_low_y + 52:.1f}" text-anchor="middle" font-family="Inter, sans-serif" font-size="20" font-weight="600" fill="#5CB8FF">Planul orbitei Lunii</text>

  <!-- 5.145 deg angle arc -->
  <path d="M {a_ex:.1f},{a_ey:.1f} A {ar:.1f},{ar:.1f} 0 0,1 {a_mx:.1f},{a_my:.1f}" fill="none" stroke="#FFFFFF" stroke-width="2.6"/>
  <text x="{ex - ar - 16:.1f}" y="{ey - 18:.1f}" text-anchor="end" font-family="Inter, sans-serif" font-size="26" font-weight="700" fill="#FFFFFF">5,145°</text>

  <!-- Sun -->
  <circle cx="{sx}" cy="{sy}" r="60" fill="rgba(255,209,102,0.16)"/>
  <circle cx="{sx}" cy="{sy}" r="40" fill="#FFD166"/>
  <text x="{sx}" y="{sy + 74}" text-anchor="middle" font-family="Inter, sans-serif" font-size="22" font-weight="700" fill="#FFD166">Soare</text>

  <!-- Earth -->
  <circle cx="{ex}" cy="{ey}" r="26" fill="rgba(92,184,255,0.22)"/>
  <circle cx="{ex}" cy="{ey}" r="16" fill="#5CB8FF" stroke="#FFFFFF" stroke-width="1.5"/>
  <text x="{ex}" y="{ey + 48}" text-anchor="middle" font-family="Inter, sans-serif" font-size="21" font-weight="700" fill="#FFFFFF">Pământ</text>

  <!-- Moon at New Moon (above ecliptic) -->
  {_space_moon_half_lit(m_high_x, m_high_y, 13, lit_side="left")}
  <text x="{m_high_x:.1f}" y="{m_high_y - 46:.1f}" text-anchor="middle" font-family="Inter, sans-serif" font-size="20" font-weight="700" fill="#FFFFFF">Lună Nouă</text>
  <text x="{m_high_x:.1f}" y="{m_high_y - 22:.1f}" text-anchor="middle" font-family="Inter, sans-serif" font-size="16" fill="#94A3B8">trece deasupra (fără eclipsă)</text>

  <!-- Moon at Full Moon (below ecliptic — safely inside right margin!) -->
  {_space_moon_half_lit(m_low_x, m_low_y, 13, lit_side="left")}
  <text x="{m_low_x:.1f}" y="{m_low_y - 26:.1f}" text-anchor="middle" font-family="Inter, sans-serif" font-size="20" font-weight="700" fill="#FFFFFF">Lună Plină</text>
  <text x="{m_low_x - 36:.1f}" y="{m_low_y + 82:.1f}" text-anchor="middle" font-family="Inter, sans-serif" font-size="16" fill="#94A3B8">trece sub umbră (fără eclipsă)</text>

  <text x="{W/2:.1f}" y="{H - 16}" text-anchor="middle" font-family="Inter, sans-serif" font-size="17" fill="#94A3B8">Vedere din profil · unghiul de 5,145° este exagerat pentru lizibilitate</text>
</svg>'''


def svg_line_of_nodes() -> str:
    """Slide 06: True open 3D-perspective intersection of Ecliptic plane & tilted Lunar orbital plane!"""
    W, H = 920, 650
    cx, cy = 460.0, 330.0
    R = 265.0
    # True 3D projection: looking from slight elevation (32 deg) so Ecliptic opens into a clear horizontal oval,
    # while Lunar orbit tilts UPWARD toward the viewer's back-top (+z on y < 0 side, -z on y > 0 side)!
    # Wait: let y_3d < 0 be BACK (screen UP) and y_3d > 0 be FRONT (screen DOWN).
    # For Ecliptic (z=0): screen_y = cy + y_3d * sin(30°) -> y_3d = -R gives cy - 0.50*R (UP), y_3d = +R gives cy + 0.50*R (DOWN).
    # For Tilted Lunar Orbit: tilt +28° so BACK half (y_3d < 0) rises HIGH (+z -> screen_y goes EVEN HIGHER = cy - 0.85*R!),
    # and FRONT half (y_3d > 0) dips DEEP (-z -> screen_y goes EVEN LOWER = cy + 0.85*R!)!
    elev = math.radians(28.0)
    inc = math.radians(27.0)
    phi = math.radians(-12.0)  # subtle skew of line of nodes so 3D depth reads effortlessly

    def proj(x, y, z):
        xr = x * math.cos(phi) - y * math.sin(phi)
        yr = x * math.sin(phi) + y * math.cos(phi)
        sx = cx + xr
        sy = cy + yr * math.sin(elev) - z * math.cos(elev)
        return sx, sy

    # Ecliptic plane (z=0, slightly wider disk)
    ecl_pts = [proj(R * 1.15 * math.cos(2 * math.pi * i / 120), R * 1.15 * math.sin(2 * math.pi * i / 120), 0) for i in range(121)]
    ecl_d = f"M {ecl_pts[0][0]:.1f},{ecl_pts[0][1]:.1f} " + " ".join(f"L {x:.1f},{y:.1f}" for x, y in ecl_pts[1:]) + " Z"

    # Lunar orbit parameterized by angle t (CCW viewed from North: t=0 right node -> t=pi/2 back-top -> t=pi left node -> t=3pi/2 front-bottom):
    # x = R cos(t), y = -R sin(t) cos(inc), z = +R sin(t) sin(inc)
    # Check:
    #   t=0 (right): (R, 0, 0) -> Ascending Node! Moving t: 0 -> pi/2 gives z increasing from 0 to +R sin(inc) (UP above ecliptic!)
    #   t=pi/2 (back): (0, -R cos(inc), +R sin(inc)) -> screen_y = cy - R*cos(inc)*sin(elev) - R*sin(inc)*cos(elev) = cy - R*sin(elev+inc) = cy - 217!
    #   t=pi (left): (-R, 0, 0) -> Descending Node! Moving t: pi -> 3pi/2 gives z decreasing below 0 (DOWN below ecliptic!)
    #   t=3pi/2 (front): (0, +R cos(inc), -R sin(inc)) -> screen_y = cy + R*sin(elev+inc) = cy + 217!
    # THAT OPENS UP INTO A STUNNING, TEXTBOOK-PERFECT 3D INTERSECTION!
    def moon_pt(t):
        return proj(R * math.cos(t), -R * math.sin(t) * math.cos(inc), R * math.sin(t) * math.sin(inc))

    up_pts = [moon_pt(math.pi * i / 80) for i in range(81)]
    dn_pts = [moon_pt(math.pi + math.pi * i / 80) for i in range(81)]
    up_d = f"M {up_pts[0][0]:.1f},{up_pts[0][1]:.1f} " + " ".join(f"L {x:.1f},{y:.1f}" for x, y in up_pts[1:])
    dn_d = f"M {dn_pts[0][0]:.1f},{dn_pts[0][1]:.1f} " + " ".join(f"L {x:.1f},{y:.1f}" for x, y in dn_pts[1:])

    n_asc = proj(R, 0, 0)
    n_desc = proj(-R, 0, 0)
    n_ext1 = proj(R * 1.24, 0, 0)
    n_ext2 = proj(-R * 1.24, 0, 0)

    # Moon cleanly near apex of upper arc (t = 76 deg)
    tm = math.radians(76.0)
    mx, my = moon_pt(tm)
    m_proj_x, m_proj_y = proj(R * math.cos(tm), -R * math.sin(tm) * math.cos(inc), 0)

    # Direction arrow along upper arc (t = 28 -> 40 deg)
    ar1 = moon_pt(math.radians(26.0))
    ar2 = moon_pt(math.radians(38.0))

    return f'''<svg viewBox="0 0 {W} {H}" width="100%" height="100%" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Linia nodurilor lunare: nodul ascendent și nodul descendent">
  <defs>
    <marker id="arrSky6" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="#5CB8FF"/>
    </marker>
  </defs>

  <!-- Lower half of lunar orbit (below ecliptic — dashed) -->
  <path d="{dn_d}" fill="none" stroke="#5CB8FF" stroke-width="2.8" stroke-dasharray="8 7" opacity="0.62"/>

  <!-- Ecliptic plane disc -->
  <path d="{ecl_d}" fill="rgba(255,209,102,0.08)" stroke="#FFD166" stroke-width="2.2"/>
  <text x="{cx - 210}" y="{cy + 148}" text-anchor="middle" font-family="Inter, sans-serif" font-size="20" font-weight="600" fill="#FFD166">Planul eclipticii</text>

  <!-- Line of nodes -->
  <line x1="{n_ext2[0]:.1f}" y1="{n_ext2[1]:.1f}" x2="{n_ext1[0]:.1f}" y2="{n_ext1[1]:.1f}" stroke="#FFFFFF" stroke-width="2.8" stroke-dasharray="10 6"/>
  <text x="{cx + 128:.1f}" y="{cy - 18:.1f}" text-anchor="middle" font-family="Inter, sans-serif" font-size="20" font-weight="700" fill="#FFFFFF" stroke="#000000" stroke-width="5" paint-order="stroke">Linia nodurilor</text>

  <!-- Upper half of lunar orbit (above ecliptic — solid bright sky blue) -->
  <path d="{up_d}" fill="none" stroke="#5CB8FF" stroke-width="3.8"/>
  <line x1="{ar1[0]:.1f}" y1="{ar1[1]:.1f}" x2="{ar2[0]:.1f}" y2="{ar2[1]:.1f}" stroke="#5CB8FF" stroke-width="3.6" marker-end="url(#arrSky6)"/>

  <!-- Vertical height line from Moon down to ecliptic -->
  <line x1="{mx:.1f}" y1="{my:.1f}" x2="{m_proj_x:.1f}" y2="{m_proj_y:.1f}" stroke="rgba(255,255,255,0.48)" stroke-width="1.6" stroke-dasharray="4 4"/>
  <circle cx="{m_proj_x:.1f}" cy="{m_proj_y:.1f}" r="3.5" fill="#94A3B8"/>

  <!-- Earth at center -->
  <circle cx="{cx}" cy="{cy}" r="26" fill="rgba(92,184,255,0.22)"/>
  <circle cx="{cx}" cy="{cy}" r="15" fill="#5CB8FF" stroke="#FFFFFF" stroke-width="1.5"/>
  <text x="{cx}" y="{cy + 44}" text-anchor="middle" font-family="Inter, sans-serif" font-size="20" font-weight="700" fill="#FFFFFF" stroke="#000000" stroke-width="4" paint-order="stroke">Pământ</text>

  <!-- Moon high above ecliptic -->
  <circle cx="{mx:.1f}" cy="{my:.1f}" r="13.5" fill="#E2E8F0" stroke="#FFFFFF" stroke-width="2"/>
  <text x="{mx + 20:.1f}" y="{my - 24:.1f}" font-family="Inter, sans-serif" font-size="21" font-weight="700" fill="#FFFFFF" stroke="#000000" stroke-width="5" paint-order="stroke">Luna</text>
  <text x="{mx + 20:.1f}" y="{my - 2:.1f}" font-family="Inter, sans-serif" font-size="17" fill="#5CB8FF" stroke="#000000" stroke-width="5" paint-order="stroke">Nord de ecliptică (+5,145°)</text>

  <!-- Ascending Node (right) -->
  <circle cx="{n_asc[0]:.1f}" cy="{n_asc[1]:.1f}" r="9.5" fill="#FFD166" stroke="#000000" stroke-width="2.5"/>
  <text x="{n_asc[0] + 18:.1f}" y="{n_asc[1] + 44:.1f}" text-anchor="middle" font-family="Inter, sans-serif" font-size="21" font-weight="700" fill="#FFD166" stroke="#000000" stroke-width="5" paint-order="stroke">Nod ascendent (Ω)</text>
  <text x="{n_asc[0] + 18:.1f}" y="{n_asc[1] + 68:.1f}" text-anchor="middle" font-family="Inter, sans-serif" font-size="16" fill="#CBD5E1" stroke="#000000" stroke-width="5" paint-order="stroke">urcă spre Nord</text>

  <!-- Descending Node (left) -->
  <circle cx="{n_desc[0]:.1f}" cy="{n_desc[1]:.1f}" r="9.5" fill="#FFFFFF" stroke="#000000" stroke-width="2.5"/>
  <text x="{n_desc[0] - 12:.1f}" y="{n_desc[1] - 46:.1f}" text-anchor="middle" font-family="Inter, sans-serif" font-size="21" font-weight="700" fill="#FFFFFF" stroke="#000000" stroke-width="5" paint-order="stroke">Nod descendent (☋)</text>
  <text x="{n_desc[0] - 12:.1f}" y="{n_desc[1] - 22:.1f}" text-anchor="middle" font-family="Inter, sans-serif" font-size="16" fill="#CBD5E1" stroke="#000000" stroke-width="5" paint-order="stroke">coboară spre Sud</text>

  <!-- Lower arc caption -->
  <text x="{cx + 20}" y="{cy + 258}" text-anchor="middle" font-family="Inter, sans-serif" font-size="18" fill="#94A3B8">Sud de ecliptică (linie punctată)</text>
</svg>'''


def svg_synodic_month() -> str:
    """Slide 09: Sidereal month (27.32 d) vs Synodic month (29.53 d) geometric diagram."""
    W, H = 880, 680
    sx, sy = 430.0, 600.0
    R_earth_orb = 440.0

    a1 = math.radians(-72.0)
    a2 = math.radians(-108.0)
    e1x, e1y = sx + R_earth_orb * math.cos(a1), sy + R_earth_orb * math.sin(a1)
    e2x, e2y = sx + R_earth_orb * math.cos(a2), sy + R_earth_orb * math.sin(a2)

    r_m = 104.0
    u1 = math.atan2(sy - e1y, sx - e1x)
    u2 = math.atan2(sy - e2y, sx - e2x)
    m1x, m1y = e1x + r_m * math.cos(u1), e1y + r_m * math.sin(u1)
    m2_sid_x, m2_sid_y = e2x + r_m * math.cos(u1), e2y + r_m * math.sin(u1)
    m2_syn_x, m2_syn_y = e2x + r_m * math.cos(u2), e2y + r_m * math.sin(u2)

    eo_s, eo_e = math.radians(-136.0), math.radians(-46.0)
    eos_x, eos_y = sx + R_earth_orb * math.cos(eo_s), sy + R_earth_orb * math.sin(eo_s)
    eoe_x, eoe_y = sx + R_earth_orb * math.cos(eo_e), sy + R_earth_orb * math.sin(eo_e)

    star1_x, star1_y = e1x + 195 * math.cos(u1), e1y + 195 * math.sin(u1)
    star2_x, star2_y = e2x + 195 * math.cos(u1), e2y + 195 * math.sin(u1)

    sa_r = 140.0
    sa1x, sa1y = sx + sa_r * math.cos(a1), sy + sa_r * math.sin(a1)
    sa2x, sa2y = sx + sa_r * math.cos(a2), sy + sa_r * math.sin(a2)

    return f'''<svg viewBox="0 0 {W} {H}" width="100%" height="100%" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Diferența dintre perioada siderală și perioada sinodică a Lunii">
  <defs>
    <marker id="arrG9" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="#FFD166"/>
    </marker>
    <marker id="arrS9" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="#5CB8FF"/>
    </marker>
  </defs>

  <path d="M {eoe_x:.1f},{eoe_y:.1f} A {R_earth_orb:.1f},{R_earth_orb:.1f} 0 0,0 {eos_x:.1f},{eos_y:.1f}"
        fill="none" stroke="rgba(92,184,255,0.28)" stroke-width="2.2" stroke-dasharray="8 6"/>
  <path d="M {e1x:.1f},{e1y:.1f} A {R_earth_orb:.1f},{R_earth_orb:.1f} 0 0,0 {e2x + 22:.1f},{e2y - 6:.1f}"
        fill="none" stroke="#5CB8FF" stroke-width="3.2" marker-end="url(#arrS9)"/>
  <text x="{sx}" y="110" text-anchor="middle" font-family="Inter, sans-serif" font-size="20" font-weight="600" fill="#5CB8FF">Pământul avansează cu ~27°</text>

  <line x1="{sx}" y1="{sy}" x2="{e1x:.1f}" y2="{e1y:.1f}" stroke="rgba(255,209,102,0.55)" stroke-width="2"/>
  <line x1="{sx}" y1="{sy}" x2="{e2x:.1f}" y2="{e2y:.1f}" stroke="rgba(255,209,102,0.55)" stroke-width="2"/>

  <path d="M {sa1x:.1f},{sa1y:.1f} A {sa_r:.1f},{sa_r:.1f} 0 0,0 {sa2x:.1f},{sa2y:.1f}" fill="none" stroke="#FFD166" stroke-width="2.4"/>
  <text x="{sx}" y="{sy - sa_r - 14:.1f}" text-anchor="middle" font-family="Inter, sans-serif" font-size="21" font-weight="700" fill="#FFD166">~27°</text>

  <line x1="{e1x:.1f}" y1="{e1y:.1f}" x2="{star1_x:.1f}" y2="{star1_y:.1f}" stroke="rgba(255,255,255,0.40)" stroke-width="1.6" stroke-dasharray="5 5"/>
  <line x1="{e2x:.1f}" y1="{e2y:.1f}" x2="{star2_x:.1f}" y2="{star2_y:.1f}" stroke="rgba(255,255,255,0.75)" stroke-width="2.0" stroke-dasharray="5 5"/>
  <text x="{star2_x - 14:.1f}" y="{star2_y + 24:.1f}" text-anchor="middle" font-family="Inter, sans-serif" font-size="18" fill="#CBD5E1">Aceeași stea fixă</text>
  <text x="{star2_x - 14:.1f}" y="{star2_y + 46:.1f}" text-anchor="middle" font-family="Inter, sans-serif" font-size="16" fill="#94A3B8">(direcții paralele)</text>

  <circle cx="{e1x:.1f}" cy="{e1y:.1f}" r="{r_m}" fill="none" stroke="rgba(255,255,255,0.30)" stroke-width="2"/>
  <circle cx="{e2x:.1f}" cy="{e2y:.1f}" r="{r_m}" fill="none" stroke="rgba(255,255,255,0.30)" stroke-width="2"/>

  <path d="M {m2_sid_x:.1f},{m2_sid_y:.1f} A {r_m:.1f},{r_m:.1f} 0 0,0 {m2_syn_x - 10:.1f},{m2_syn_y + 3:.1f}"
        fill="none" stroke="#FFD166" stroke-width="4.2" marker-end="url(#arrG9)"/>

  <circle cx="{e1x:.1f}" cy="{e1y:.1f}" r="18" fill="#5CB8FF" stroke="#FFFFFF" stroke-width="1.5"/>
  <text x="{e1x + 28:.1f}" y="{e1y - 14:.1f}" font-family="Inter, sans-serif" font-size="21" font-weight="700" fill="#FFFFFF">t = 0</text>
  <text x="{e1x + 28:.1f}" y="{e1y + 10:.1f}" font-family="Inter, sans-serif" font-size="18" fill="#FFD166">Lună Nouă</text>

  <circle cx="{m1x:.1f}" cy="{m1y:.1f}" r="11" fill="#FFD166" stroke="#000000" stroke-width="2"/>

  <circle cx="{e2x:.1f}" cy="{e2y:.1f}" r="18" fill="#5CB8FF" stroke="#FFFFFF" stroke-width="1.5"/>
  <text x="{e2x - 28:.1f}" y="{e2y - 16:.1f}" text-anchor="end" font-family="Inter, sans-serif" font-size="21" font-weight="700" fill="#FFFFFF">După o lună</text>

  <circle cx="{m2_sid_x:.1f}" cy="{m2_sid_y:.1f}" r="11" fill="#FFFFFF" stroke="#000000" stroke-width="2"/>
  <text x="{m2_sid_x - 20:.1f}" y="{m2_sid_y + 6:.1f}" text-anchor="end" font-family="Inter, sans-serif" font-size="19" font-weight="700" fill="#FFFFFF">27,32 zile</text>
  <text x="{m2_sid_x - 20:.1f}" y="{m2_sid_y + 28:.1f}" text-anchor="end" font-family="Inter, sans-serif" font-size="16" fill="#94A3B8">(360° față de stele)</text>

  <circle cx="{m2_syn_x:.1f}" cy="{m2_syn_y:.1f}" r="11" fill="#FFD166" stroke="#000000" stroke-width="2"/>
  <text x="{m2_syn_x + 26:.1f}" y="{m2_syn_y - 4:.1f}" font-family="Inter, sans-serif" font-size="19" font-weight="700" fill="#FFD166" stroke="#000000" stroke-width="4" paint-order="stroke">29,53 zile</text>
  <text x="{m2_syn_x + 26:.1f}" y="{m2_syn_y + 18:.1f}" font-family="Inter, sans-serif" font-size="16" fill="#CBD5E1" stroke="#000000" stroke-width="4" paint-order="stroke">din nou Lună Nouă</text>
  <text x="{(m2_sid_x + m2_syn_x)/2 - 4:.1f}" y="{m2_sid_y + 52:.1f}" text-anchor="middle" font-family="Inter, sans-serif" font-size="17" font-weight="700" fill="#FFD166" stroke="#000000" stroke-width="4" paint-order="stroke">+2,21 zile</text>

  <circle cx="{sx}" cy="{sy}" r="56" fill="rgba(255,209,102,0.18)"/>
  <circle cx="{sx}" cy="{sy}" r="36" fill="#FFD166"/>
  <text x="{sx}" y="{sy + 62}" text-anchor="middle" font-family="Inter, sans-serif" font-size="22" font-weight="700" fill="#FFD166">Soare</text>
</svg>'''


def svg_angular_coincidence() -> str:
    """Slide 10: Similar triangles showing why Sun and Moon share ~0.5 deg (both brackets 100% visible!)."""
    W, H = 1660, 490
    ox, oy = 140.0, 200.0
    mx = 580.0
    sx = 1440.0
    alpha = math.radians(7.3)
    rm = (mx - ox) * math.tan(alpha)
    rs = (sx - ox) * math.tan(alpha)

    top_x, top_y = sx + 26, oy - (sx + 26 - ox) * math.tan(alpha)
    bot_x, bot_y = sx + 26, oy + (sx + 26 - ox) * math.tan(alpha)

    ar = 145.0
    ax1, ay1 = ox + ar * math.cos(-alpha), oy + ar * math.sin(-alpha)
    ax2, ay2 = ox + ar * math.cos(alpha), oy + ar * math.sin(alpha)

    y_dim_m = oy + rs + 36
    y_dim_s = oy + rs + 86

    return f'''<svg viewBox="0 0 {W} {H}" width="100%" height="100%" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Coincidența diametrelor unghiulare ale Lunii și Soarelui">
  <line x1="{ox}" y1="{oy}" x2="{sx + 26}" y2="{oy}" stroke="rgba(255,255,255,0.22)" stroke-width="1.5" stroke-dasharray="6 6"/>
  <polygon points="{ox},{oy} {sx},{oy - rs:.1f} {sx},{oy + rs:.1f}" fill="rgba(255,209,102,0.06)"/>

  <line x1="{ox}" y1="{oy}" x2="{top_x:.1f}" y2="{top_y:.1f}" stroke="#FFD166" stroke-width="2.4"/>
  <line x1="{ox}" y1="{oy}" x2="{bot_x:.1f}" y2="{bot_y:.1f}" stroke="#FFD166" stroke-width="2.4"/>

  <path d="M {ax1:.1f},{ay1:.1f} A {ar:.1f},{ar:.1f} 0 0,1 {ax2:.1f},{ay2:.1f}" fill="none" stroke="#FFFFFF" stroke-width="2.6"/>
  <text x="{ox + ar + 22:.1f}" y="{oy + 8:.1f}" font-family="Inter, sans-serif" font-size="25" font-weight="700" fill="#FFFFFF">θ ≈ 0,5° (30')</text>

  <circle cx="{ox}" cy="{oy}" r="24" fill="rgba(92,184,255,0.22)"/>
  <circle cx="{ox}" cy="{oy}" r="14" fill="#5CB8FF" stroke="#FFFFFF" stroke-width="1.6"/>
  <text x="{ox}" y="{oy - 36}" text-anchor="middle" font-family="Inter, sans-serif" font-size="22" font-weight="700" fill="#5CB8FF">Pământ</text>

  <circle cx="{mx}" cy="{oy}" r="{rm:.1f}" fill="#CBD5E1" stroke="#FFFFFF" stroke-width="2.2"/>
  <line x1="{mx}" y1="{oy - rm:.1f}" x2="{mx}" y2="{oy + rm:.1f}" stroke="#5CB8FF" stroke-width="2.6"/>
  <text x="{mx}" y="{oy - rm - 42:.1f}" text-anchor="middle" font-family="Inter, sans-serif" font-size="22" font-weight="700" fill="#FFFFFF">Luna</text>
  <text x="{mx}" y="{oy - rm - 16:.1f}" text-anchor="middle" font-family="Inter, sans-serif" font-size="19" fill="#5CB8FF">{_sub("D", "L")} ≈ 3 475 km</text>

  <circle cx="{sx}" cy="{oy}" r="{rs + 16:.1f}" fill="rgba(255,209,102,0.12)"/>
  <circle cx="{sx}" cy="{oy}" r="{rs:.1f}" fill="#FFD166" stroke="#F59E0B" stroke-width="2.2"/>
  <line x1="{sx}" y1="{oy - rs:.1f}" x2="{sx}" y2="{oy + rs:.1f}" stroke="#000000" stroke-width="2.0" stroke-dasharray="6 5" opacity="0.22"/>
  <text x="{sx}" y="{oy - 12:.1f}" text-anchor="middle" font-family="Inter, sans-serif" font-size="26" font-weight="800" fill="#000000">Soare</text>
  <text x="{sx}" y="{oy + 20:.1f}" text-anchor="middle" font-family="Inter, sans-serif" font-size="20" font-weight="700" fill="#000000">{_sub("D", "☉")} ≈ 1 391 400 km</text>
  <text x="{sx}" y="{oy + 46:.1f}" text-anchor="middle" font-family="Inter, sans-serif" font-size="18" font-weight="600" fill="#3B2300">(de ~400× mai mare)</text>

  <!-- Vertical drop guides -->
  <line x1="{ox}" y1="{oy + 20}" x2="{ox}" y2="{y_dim_s + 8}" stroke="rgba(255,255,255,0.22)" stroke-width="1.3" stroke-dasharray="4 4"/>
  <line x1="{mx}" y1="{oy + rm + 8:.1f}" x2="{mx}" y2="{y_dim_m + 8}" stroke="rgba(92,184,255,0.45)" stroke-width="1.3" stroke-dasharray="4 4"/>
  <line x1="{sx}" y1="{oy + rs + 8:.1f}" x2="{sx}" y2="{y_dim_s + 8}" stroke="rgba(255,209,102,0.45)" stroke-width="1.3" stroke-dasharray="4 4"/>

  <!-- d_L bracket -->
  <line x1="{ox}" y1="{y_dim_m}" x2="{(ox+mx)/2 - 110:.1f}" y2="{y_dim_m}" stroke="#5CB8FF" stroke-width="2.4"/>
  <line x1="{(ox+mx)/2 + 110:.1f}" y1="{y_dim_m}" x2="{mx}" y2="{y_dim_m}" stroke="#5CB8FF" stroke-width="2.4"/>
  <line x1="{ox}" y1="{y_dim_m - 7}" x2="{ox}" y2="{y_dim_m + 7}" stroke="#5CB8FF" stroke-width="2.4"/>
  <line x1="{mx}" y1="{y_dim_m - 7}" x2="{mx}" y2="{y_dim_m + 7}" stroke="#5CB8FF" stroke-width="2.4"/>
  <text x="{(ox+mx)/2:.1f}" y="{y_dim_m + 7}" text-anchor="middle" font-family="Inter, sans-serif" font-size="20" font-weight="600" fill="#5CB8FF">{_sub("d", "L")} ≈ 384 400 km</text>

  <!-- D_Earth bracket -->
  <line x1="{ox}" y1="{y_dim_s}" x2="{(ox+sx)/2 - 268:.1f}" y2="{y_dim_s}" stroke="#FFD166" stroke-width="2.4"/>
  <line x1="{(ox+sx)/2 + 268:.1f}" y1="{y_dim_s}" x2="{sx}" y2="{y_dim_s}" stroke="#FFD166" stroke-width="2.4"/>
  <line x1="{ox}" y1="{y_dim_s - 7}" x2="{ox}" y2="{y_dim_s + 7}" stroke="#FFD166" stroke-width="2.4"/>
  <line x1="{sx}" y1="{y_dim_s - 7}" x2="{sx}" y2="{y_dim_s + 7}" stroke="#FFD166" stroke-width="2.4"/>
  <text x="{(ox+sx)/2:.1f}" y="{y_dim_s + 7}" text-anchor="middle" font-family="Inter, sans-serif" font-size="21" font-weight="700" fill="#FFD166">{_sub("D", "⊕")} ≈ 149 600 000 km  (de ~400× mai departe)</text>
</svg>'''


def svg_half_lit_moon() -> str:
    """Slide 13: Sunlight illuminates half the Moon at all times; viewing angle creates phases."""
    W, H = 860, 680
    cx, cy = 330.0, 340.0
    R = 205.0

    rays = []
    for y_r in range(110, 580, 76):
        rays.append(f'<line x1="815" y1="{y_r}" x2="670" y2="{y_r}" stroke="#FFD166" stroke-width="2.4" marker-end="url(#arrSun13)" opacity="0.82"/>')

    pos = [
        (cx + R, cy, "Lună Nouă", "vedem fața întunecată", 0, 54),
        (cx, cy - R, "Primul Pătrar", "vedem jumătate", 0, -48),
        (cx - R, cy, "Lună Plină", "vedem toată fața luminată", 0, 54),
        (cx, cy + R, "Ultimul Pătrar", "vedem cealaltă jumătate", 0, 52),
    ]
    moons = []
    for mx, my, lbl, sub, dx, dy in pos:
        moons.append(f'<line x1="{cx}" y1="{cy}" x2="{mx:.1f}" y2="{my:.1f}" stroke="rgba(92,184,255,0.35)" stroke-width="1.6" stroke-dasharray="5 5"/>')
        moons.append(_space_moon_half_lit(mx, my, 25, lit_side="right", stroke_col="#FFFFFF", stroke_w=1.8))
        if dy < 0:
            moons.append(f'<text x="{mx + dx:.1f}" y="{my + dy - 18:.1f}" text-anchor="middle" font-family="Inter, sans-serif" font-size="21" font-weight="700" fill="#FFFFFF">{lbl}</text>')
            moons.append(f'<text x="{mx + dx:.1f}" y="{my + dy + 6:.1f}" text-anchor="middle" font-family="Inter, sans-serif" font-size="16" fill="#94A3B8">{sub}</text>')
        else:
            moons.append(f'<text x="{mx + dx:.1f}" y="{my + dy:.1f}" text-anchor="middle" font-family="Inter, sans-serif" font-size="21" font-weight="700" fill="#FFFFFF">{lbl}</text>')
            moons.append(f'<text x="{mx + dx:.1f}" y="{my + dy + 22:.1f}" text-anchor="middle" font-family="Inter, sans-serif" font-size="16" fill="#94A3B8">{sub}</text>')

    return f'''<svg viewBox="0 0 {W} {H}" width="100%" height="100%" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Jumătate din Lună este mereu iluminată de Soare">
  <defs>
    <marker id="arrSun13" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="#FFD166"/>
    </marker>
  </defs>

  <circle cx="{cx}" cy="{cy}" r="{R}" fill="none" stroke="rgba(255,255,255,0.28)" stroke-width="2.2" stroke-dasharray="7 6"/>
  {''.join(rays)}
  <text x="745" y="72" text-anchor="middle" font-family="Inter, sans-serif" font-size="22" font-weight="700" fill="#FFD166">Lumina</text>
  <text x="745" y="96" text-anchor="middle" font-family="Inter, sans-serif" font-size="22" font-weight="700" fill="#FFD166">Soarelui</text>

  <circle cx="{cx}" cy="{cy}" r="36" fill="#0B1324"/>
  <path d="M {cx},{cy - 36} A 36,36 0 0,1 {cx},{cy + 36} Z" fill="#5CB8FF"/>
  <circle cx="{cx}" cy="{cy}" r="36" fill="none" stroke="#FFFFFF" stroke-width="1.8"/>
  <text x="{cx}" y="{cy + 62}" text-anchor="middle" font-family="Inter, sans-serif" font-size="20" font-weight="700" fill="#5CB8FF">Pământ</text>

  {''.join(moons)}
</svg>'''


def svg_moon_phases_diagram(stage: int = 4) -> str:
    """Slides 14–17: Vector-redrawn Romanian Moon phases diagram (clean Ultimul Pătrar spacing + axis halos)."""
    W, H = 1660, 610
    cx, cy = 720.0, 305.0
    Rx, Ry = 415.0, 214.0
    sun_x, sun_y = 1525.0, 305.0

    phases = [
        (0,    0.0,    "Lună Nouă",             "conj", -124,   6, "middle"),
        (45,  -45.0,   "Seceră crescătoare",    "oct",    48, -36, "start"),
        (90,  -90.0,   "Primul Pătrar",         "quad",    0,  62, "middle"),
        (135, -135.0,  "Giboasă crescătoare",   "oct",   -48, -36, "end"),
        (180,  180.0,  "Lună Plină",            "opp",   118,   6, "middle"),
        (225,  135.0,  "Giboasă descrescătoare","oct",   -48,  48, "end"),
        (270,   90.0,  "Ultimul Pătrar",        "quad",    0, -68, "middle"),
        (315,   45.0,  "Seceră descrescătoare", "oct",    48,  48, "start"),
    ]

    def group_opacity(grp: str) -> float:
        if stage == 1:
            return 1.0 if grp == "conj" else 0.18
        if stage == 2:
            return 1.0 if grp == "opp" else (0.34 if grp == "conj" else 0.16)
        if stage == 3:
            return 1.0 if grp == "quad" else (0.36 if grp in ("conj", "opp") else 0.15)
        return 1.0

    def group_color(grp: str) -> str:
        if stage == 1 and grp == "conj":
            return "#FFD166"
        if stage == 2 and grp == "opp":
            return "#FFD166"
        if stage == 3 and grp == "quad":
            return "#5CB8FF"
        if stage == 4 and grp == "oct":
            return "#FFD166"
        return "#FFFFFF"

    axes_svg = []
    op_horiz = "0.55" if stage in (1, 2, 4) else "0.18"
    op_vert = "0.55" if stage in (3, 4) else "0.18"
    axes_svg.append(f'<line x1="{cx - Rx - 42:.1f}" y1="{cy}" x2="{cx + Rx + 42:.1f}" y2="{cy}" stroke="#E05A47" stroke-width="1.6" stroke-dasharray="7 7" opacity="{op_horiz}"/>')
    axes_svg.append(f'<line x1="{cx}" y1="{cy - Ry - 36:.1f}" x2="{cx}" y2="{cy + Ry + 36:.1f}" stroke="#5CB8FF" stroke-width="1.6" stroke-dasharray="7 7" opacity="{op_vert}"/>')

    if stage == 4:
        for deg_s in (-45.0, -135.0, 135.0, 45.0):
            rad = math.radians(deg_s)
            px, py = cx + Rx * math.cos(rad), cy + Ry * math.sin(rad)
            axes_svg.append(f'<line x1="{cx}" y1="{cy}" x2="{px:.1f}" y2="{py:.1f}" stroke="rgba(255,209,102,0.24)" stroke-width="1.3" stroke-dasharray="4 6"/>')

    phase_nodes = []
    for pdeg, sang, name, grp, ldx, ldy, anc in phases:
        rad = math.radians(sang)
        mx = cx + Rx * math.cos(rad)
        my = cy + Ry * math.sin(rad)
        op = group_opacity(grp)
        col = group_color(grp)
        is_hi = (stage == 1 and grp == "conj") or (stage == 2 and grp == "opp") or (stage == 3 and grp == "quad") or (stage == 4 and grp == "oct")
        sc = col if is_hi else "#94A3B8"
        sw = 2.6 if is_hi else 1.5
        glow = f'<circle cx="{mx:.1f}" cy="{my:.1f}" r="42" fill="rgba(255,209,102,0.12)"/>' if (is_hi and col == "#FFD166") else (
               f'<circle cx="{mx:.1f}" cy="{my:.1f}" r="42" fill="rgba(92,184,255,0.14)"/>' if (is_hi and col == "#5CB8FF") else "")
        disc = _moon_phase_disc(mx, my, 31.0, pdeg, f"ph{stage}_{pdeg}", stroke_col=sc, stroke_w=sw)
        deg_str = f"{pdeg}°"
        if grp in ("conj", "opp", "quad"):
            lbl_svg = (f'<text x="{mx + ldx:.1f}" y="{my + ldy:.1f}" text-anchor="{anc}" font-family="Inter, sans-serif" font-size="22" font-weight="700" fill="{col}" stroke="#000000" stroke-width="6" paint-order="stroke">{name}</text>'
                       f'<text x="{mx + ldx:.1f}" y="{my + ldy + 24:.1f}" text-anchor="{anc}" font-family="Inter, sans-serif" font-size="17" fill="#94A3B8" stroke="#000000" stroke-width="5" paint-order="stroke">({deg_str})</text>')
        else:
            lbl_svg = (f'<text x="{mx + ldx:.1f}" y="{my + ldy:.1f}" text-anchor="{anc}" font-family="Inter, sans-serif" font-size="20" font-weight="700" fill="{col}">{name}</text>'
                       f'<text x="{mx + ldx:.1f}" y="{my + ldy + 22:.1f}" text-anchor="{anc}" font-family="Inter, sans-serif" font-size="16" fill="#94A3B8">octant · {deg_str}</text>')
        phase_nodes.append(f'<g opacity="{op:.2f}">{glow}{disc}{lbl_svg}</g>')

    sun_rays = []
    for i in range(16):
        a = 2 * math.pi * i / 16
        sun_rays.append(f'<line x1="{sun_x + 56 * math.cos(a):.1f}" y1="{sun_y + 56 * math.sin(a):.1f}" x2="{sun_x + 76 * math.cos(a):.1f}" y2="{sun_y + 76 * math.sin(a):.1f}" stroke="#FFD166" stroke-width="2.4" stroke-linecap="round"/>')

    vis_notes = ""
    if stage == 4:
        vis_notes = f'''
  <text x="154" y="{cy - 8}" text-anchor="middle" font-family="Inter, sans-serif" font-size="19" font-weight="600" fill="#CBD5E1">Vizibilă</text>
  <text x="154" y="{cy + 16}" text-anchor="middle" font-family="Inter, sans-serif" font-size="19" font-weight="600" fill="#CBD5E1">toată noaptea</text>
  <text x="1285" y="{cy - 8}" text-anchor="middle" font-family="Inter, sans-serif" font-size="19" font-weight="600" fill="#94A3B8">Nu este</text>
  <text x="1285" y="{cy + 16}" text-anchor="middle" font-family="Inter, sans-serif" font-size="19" font-weight="600" fill="#94A3B8">vizibilă</text>
'''

    arr_t1, arr_t2 = math.radians(-68), math.radians(112)
    a1x, a1y = cx + Rx * math.cos(arr_t1), cy + Ry * math.sin(arr_t1)
    a2x, a2y = cx + Rx * math.cos(arr_t2), cy + Ry * math.sin(arr_t2)

    return f'''<svg viewBox="0 0 {W} {H}" width="100%" height="100%" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Configurațiile și fazele Lunii">
  <defs>
    <marker id="arrOrb14" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="#5CB8FF"/>
    </marker>
  </defs>

  {''.join(axes_svg)}
  <ellipse cx="{cx}" cy="{cy}" rx="{Rx}" ry="{Ry}" fill="none" stroke="rgba(92,184,255,0.42)" stroke-width="2.4"/>
  <line x1="{a1x + 12:.1f}" y1="{a1y + 4:.1f}" x2="{a1x - 14:.1f}" y2="{a1y - 4:.1f}" stroke="#5CB8FF" stroke-width="2.8" marker-end="url(#arrOrb14)"/>
  <line x1="{a2x - 12:.1f}" y1="{a2y - 4:.1f}" x2="{a2x + 14:.1f}" y2="{a2y + 4:.1f}" stroke="#5CB8FF" stroke-width="2.8" marker-end="url(#arrOrb14)"/>

  <circle cx="{cx}" cy="{cy}" r="50" fill="#0B1324"/>
  <path d="M {cx},{cy - 50} A 50,50 0 0,1 {cx},{cy + 50} Z" fill="#5CB8FF"/>
  <circle cx="{cx}" cy="{cy}" r="50" fill="none" stroke="#FFFFFF" stroke-width="2.0"/>
  <text x="{cx}" y="{cy + 78}" text-anchor="middle" font-family="Inter, sans-serif" font-size="20" font-weight="700" fill="#FFFFFF" stroke="#000000" stroke-width="5" paint-order="stroke">Pământ</text>

  {''.join(phase_nodes)}
  {vis_notes}

  <circle cx="{sun_x}" cy="{sun_y}" r="88" fill="rgba(255,209,102,0.12)"/>
  {''.join(sun_rays)}
  <circle cx="{sun_x}" cy="{sun_y}" r="48" fill="#FFD166"/>
  <text x="{sun_x}" y="{sun_y + 114}" text-anchor="middle" font-family="Inter, sans-serif" font-size="25" font-weight="700" fill="#FFD166">Soarele</text>
</svg>'''


def svg_clock_method() -> str:
    """Slide 18: The Clock Method — local solar times on Earth & phase culmination/rise/set."""
    W, H = 900, 720
    cx, cy = 385.0, 360.0
    R_e = 112.0
    R_m = 258.0

    rays = []
    for yr in (180, 270, 360, 450, 540):
        rays.append(f'<line x1="870" y1="{yr}" x2="775" y2="{yr}" stroke="#FFD166" stroke-width="2.4" marker-end="url(#arrSun18)" opacity="0.82"/>')

    hz_y = cy - R_e
    return f'''<svg viewBox="0 0 {W} {H}" width="100%" height="100%" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Metoda ceasului pentru orele de răsărit, culminație și apus ale Lunii">
  <defs>
    <marker id="arrSun18" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="#FFD166"/>
    </marker>
    <marker id="arrRot18" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="#5CB8FF"/>
    </marker>
  </defs>

  <circle cx="{cx}" cy="{cy}" r="{R_m}" fill="none" stroke="rgba(255,255,255,0.24)" stroke-width="2.2" stroke-dasharray="7 6"/>
  <line x1="{cx + R_e}" y1="{cy}" x2="{cx + R_m - 30}" y2="{cy}" stroke="rgba(255,209,102,0.45)" stroke-width="1.8" stroke-dasharray="5 5"/>
  <line x1="{cx}" y1="{cy - R_e}" x2="{cx}" y2="{cy - R_m + 30}" stroke="rgba(92,184,255,0.55)" stroke-width="2.0" stroke-dasharray="5 5"/>
  <line x1="{cx - R_e}" y1="{cy}" x2="{cx - R_m + 30}" y2="{cy}" stroke="rgba(255,255,255,0.45)" stroke-width="1.8" stroke-dasharray="5 5"/>
  <line x1="{cx}" y1="{cy + R_e}" x2="{cx}" y2="{cy + R_m - 30}" stroke="rgba(255,255,255,0.35)" stroke-width="1.8" stroke-dasharray="5 5"/>

  {''.join(rays)}
  <text x="822" y="138" text-anchor="middle" font-family="Inter, sans-serif" font-size="22" font-weight="700" fill="#FFD166">Soare</text>

  <circle cx="{cx}" cy="{cy}" r="{R_e}" fill="#0D1729"/>
  <path d="M {cx},{cy - R_e} A {R_e},{R_e} 0 0,1 {cx},{cy + R_e} Z" fill="#1E4B7A"/>
  <circle cx="{cx}" cy="{cy}" r="{R_e}" fill="none" stroke="#5CB8FF" stroke-width="3.0"/>

  <path d="M {cx - 32},{cy + 14} A 36,36 0 1,0 {cx + 16},{cy - 32}" fill="none" stroke="#5CB8FF" stroke-width="2.4" marker-end="url(#arrRot18)"/>
  <text x="{cx}" y="{cy + 7}" text-anchor="middle" font-family="Inter, sans-serif" font-size="16" font-weight="600" fill="#CBD5E1">Polul N</text>

  <text x="{cx + R_e - 12}" y="{cy + 8}" text-anchor="end" font-family="Montserrat, sans-serif" font-size="23" font-weight="800" fill="#FFD166">12:00</text>
  <text x="{cx}" y="{cy - R_e + 34}" text-anchor="middle" font-family="Montserrat, sans-serif" font-size="23" font-weight="800" fill="#5CB8FF">18:00</text>
  <text x="{cx - R_e + 12}" y="{cy + 8}" text-anchor="start" font-family="Montserrat, sans-serif" font-size="23" font-weight="800" fill="#FFFFFF">00:00</text>
  <text x="{cx}" y="{cy + R_e - 16}" text-anchor="middle" font-family="Montserrat, sans-serif" font-size="23" font-weight="800" fill="#CBD5E1">06:00</text>

  <line x1="{cx - 168}" y1="{hz_y}" x2="{cx + 168}" y2="{hz_y}" stroke="#5CB8FF" stroke-width="2.6"/>
  <circle cx="{cx}" cy="{hz_y}" r="6.5" fill="#FFFFFF" stroke="#5CB8FF" stroke-width="2.5"/>
  <text x="{cx - 176}" y="{hz_y + 7}" text-anchor="end" font-family="Inter, sans-serif" font-size="18" font-weight="700" fill="#5CB8FF">Est (răsărit)</text>
  <text x="{cx + 176}" y="{hz_y + 7}" text-anchor="start" font-family="Inter, sans-serif" font-size="18" font-weight="700" fill="#FFD166">Vest (apus)</text>

  {_moon_phase_disc(cx + R_m, cy, 24, 0, "clk0", "#FFD166", 2.0)}
  <text x="{cx + R_m}" y="{cy - 38}" text-anchor="middle" font-family="Inter, sans-serif" font-size="20" font-weight="700" fill="#FFD166">Lună Nouă</text>
  <text x="{cx + R_m}" y="{cy + 50}" text-anchor="middle" font-family="Inter, sans-serif" font-size="17" fill="#CBD5E1">culm. 12:00</text>

  {_moon_phase_disc(cx, cy - R_m, 24, 90, "clk90", "#5CB8FF", 2.2)}
  <text x="{cx}" y="{cy - R_m - 42}" text-anchor="middle" font-family="Inter, sans-serif" font-size="21" font-weight="700" fill="#5CB8FF">Primul Pătrar</text>
  <text x="{cx + 38}" y="{cy - R_m + 7}" font-family="Inter, sans-serif" font-size="18" font-weight="600" fill="#5CB8FF">culm. 18:00</text>

  {_moon_phase_disc(cx - R_m, cy, 24, 180, "clk180", "#FFFFFF", 2.2)}
  <text x="{cx - R_m}" y="{cy - 38}" text-anchor="middle" font-family="Inter, sans-serif" font-size="20" font-weight="700" fill="#FFFFFF">Lună Plină</text>
  <text x="{cx - R_m}" y="{cy + 50}" text-anchor="middle" font-family="Inter, sans-serif" font-size="17" fill="#CBD5E1">culm. 00:00</text>

  {_moon_phase_disc(cx, cy + R_m, 24, 270, "clk270", "#CBD5E1", 2.0)}
  <text x="{cx}" y="{cy + R_m + 54}" text-anchor="middle" font-family="Inter, sans-serif" font-size="20" font-weight="700" fill="#CBD5E1">Ultimul Pătrar</text>
  <text x="{cx + 38}" y="{cy + R_m + 7}" font-family="Inter, sans-serif" font-size="18" fill="#94A3B8">culm. 06:00</text>

  <text x="{cx}" y="{H - 12}" text-anchor="middle" font-family="Inter, sans-serif" font-size="17" fill="#94A3B8">Ex.: la ora 18:00, Soarele apune (Vest), Primul Pătrar culminează, iar Luna Plină răsare (Est)!</text>
</svg>'''


def svg_dc_mnemonic() -> str:
    """Slide 19: Clean visual mnemonic 'Luna minte' (D = crește, C = descrește)."""
    W, H = 740, 340
    r = 68.0
    lx, ly = 185.0, 140.0
    rx_c, ry_c = 555.0, 140.0
    return f'''<svg viewBox="0 0 {W} {H}" width="100%" height="100%" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Regula Luna minte: litera D crește, litera C descrește">
  {_moon_phase_disc(lx, ly, r, 90, "mnD", "#5CB8FF", 2.4)}
  <line x1="{lx}" y1="{ly - r - 18}" x2="{lx}" y2="{ly + r + 18}" stroke="#5CB8FF" stroke-width="2.6" stroke-dasharray="6 5"/>
  <text x="{lx}" y="{ly + r + 58}" text-anchor="middle" font-family="Montserrat, sans-serif" font-size="28" font-weight="800" fill="#5CB8FF">Litera „D”</text>
  <text x="{lx}" y="{ly + r + 90}" text-anchor="middle" font-family="Inter, sans-serif" font-size="22" font-weight="600" fill="#FFFFFF">Luna CREȘTE</text>
  <text x="{lx}" y="{ly + r + 118}" text-anchor="middle" font-family="Inter, sans-serif" font-size="17" fill="#94A3B8">(partea dreaptă luminată)</text>

  {_moon_phase_disc(rx_c, ry_c, r, 295, "mnC", "#FFD166", 2.4)}
  <text x="{rx_c}" y="{ry_c + r + 58}" text-anchor="middle" font-family="Montserrat, sans-serif" font-size="28" font-weight="800" fill="#FFD166">Litera „C”</text>
  <text x="{rx_c}" y="{ry_c + r + 90}" text-anchor="middle" font-family="Inter, sans-serif" font-size="22" font-weight="600" fill="#FFFFFF">Luna DESCREȘTE</text>
  <text x="{rx_c}" y="{ry_c + r + 118}" text-anchor="middle" font-family="Inter, sans-serif" font-size="17" fill="#94A3B8">(partea stângă luminată)</text>
</svg>'''


def svg_app2_clock() -> str:
    """Slide 21: Solution clock diagram for Aplicația 2 (120° Est label cleanly outside arc!)."""
    W, H = 780, 640
    cx, cy = 355.0, 325.0
    R_e = 96.0
    R_m = 226.0

    ang_20 = math.radians(-120.0)
    mx, my = cx + R_m * math.cos(ang_20), cy + R_m * math.sin(ang_20)
    ex20, ey20 = cx + R_e * math.cos(ang_20), cy + R_e * math.sin(ang_20)

    ar = 144.0
    ax1, ay1 = cx + ar, cy
    ax2, ay2 = cx + ar * math.cos(ang_20), cy + ar * math.sin(ang_20)

    return f'''<svg viewBox="0 0 {W} {H}" width="100%" height="100%" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Culminația la ora 20:00 corespunde fazei Giboasă crescătoare">
  <circle cx="{cx}" cy="{cy}" r="{R_m}" fill="none" stroke="rgba(255,255,255,0.24)" stroke-width="2.2" stroke-dasharray="6 6"/>
  <line x1="{cx - R_m - 12}" y1="{cy}" x2="{cx + R_m + 34}" y2="{cy}" stroke="rgba(255,255,255,0.24)" stroke-width="1.6" stroke-dasharray="5 5"/>
  <line x1="{cx}" y1="{cy - R_m - 10}" x2="{cx}" y2="{cy + R_m + 10}" stroke="rgba(255,255,255,0.20)" stroke-width="1.6" stroke-dasharray="5 5"/>

  <line x1="{cx}" y1="{cy}" x2="{mx:.1f}" y2="{my:.1f}" stroke="#FFD166" stroke-width="3.0"/>

  <!-- 120 deg arc & label cleanly OUTSIDE the arc! -->
  <path d="M {ax1:.1f},{ay1:.1f} A {ar:.1f},{ar:.1f} 0 0,0 {ax2:.1f},{ay2:.1f}" fill="none" stroke="#FFD166" stroke-width="3.0"/>
  <text x="{cx + 128}" y="{cy - 124}" font-family="Inter, sans-serif" font-size="23" font-weight="700" fill="#FFD166" stroke="#000000" stroke-width="5" paint-order="stroke">120° Est</text>
  <text x="{cx + 128}" y="{cy - 98}" font-family="Inter, sans-serif" font-size="18" fill="#CBD5E1" stroke="#000000" stroke-width="5" paint-order="stroke">(+8 ore față de Soare)</text>

  <circle cx="{cx}" cy="{cy}" r="{R_e}" fill="#0D1729"/>
  <path d="M {cx},{cy - R_e} A {R_e},{R_e} 0 0,1 {cx},{cy + R_e} Z" fill="#1E4B7A"/>
  <circle cx="{cx}" cy="{cy}" r="{R_e}" fill="none" stroke="#5CB8FF" stroke-width="2.6"/>
  <text x="{cx + R_e - 10}" y="{cy + 7}" text-anchor="end" font-family="Montserrat, sans-serif" font-size="20" font-weight="700" fill="#FFD166">12:00</text>
  <text x="{cx}" y="{cy - R_e + 28}" text-anchor="middle" font-family="Montserrat, sans-serif" font-size="20" font-weight="700" fill="#5CB8FF">18:00</text>
  <text x="{cx - R_e + 10}" y="{cy + 7}" text-anchor="start" font-family="Montserrat, sans-serif" font-size="20" font-weight="700" fill="#FFFFFF">00:00</text>
  <text x="{cx}" y="{cy + R_e - 14}" text-anchor="middle" font-family="Montserrat, sans-serif" font-size="20" font-weight="700" fill="#94A3B8">06:00</text>

  <circle cx="{ex20:.1f}" cy="{ey20:.1f}" r="7" fill="#FFD166"/>

  {_moon_phase_disc(cx, cy - R_m, 20, 90, "a2_90", "#5CB8FF", 1.8)}
  <text x="{cx}" y="{cy - R_m - 32}" text-anchor="middle" font-family="Inter, sans-serif" font-size="18" font-weight="600" fill="#5CB8FF">Primul Pătrar (18:00)</text>

  {_moon_phase_disc(cx - R_m, cy, 20, 180, "a2_180", "#FFFFFF", 1.8)}
  <text x="{cx - R_m}" y="{cy + 46}" text-anchor="middle" font-family="Inter, sans-serif" font-size="18" font-weight="600" fill="#FFFFFF">Lună Plină</text>
  <text x="{cx - R_m}" y="{cy + 68}" text-anchor="middle" font-family="Inter, sans-serif" font-size="16" fill="#94A3B8">(00:00)</text>

  <circle cx="{mx:.1f}" cy="{my:.1f}" r="38" fill="rgba(255,209,102,0.16)"/>
  {_moon_phase_disc(mx, my, 27, 120, "a2_120", "#FFD166", 2.8)}
  <text x="{mx - 38:.1f}" y="{my - 14:.1f}" text-anchor="end" font-family="Inter, sans-serif" font-size="22" font-weight="700" fill="#FFD166">Ora 20:00</text>
  <text x="{mx - 38:.1f}" y="{my + 14:.1f}" text-anchor="end" font-family="Inter, sans-serif" font-size="20" font-weight="600" fill="#FFFFFF">Giboasă</text>
  <text x="{mx - 38:.1f}" y="{my + 38:.1f}" text-anchor="end" font-family="Inter, sans-serif" font-size="20" font-weight="600" fill="#FFFFFF">crescătoare</text>

  <text x="{W - 20}" y="{cy - 16}" text-anchor="end" font-family="Inter, sans-serif" font-size="20" font-weight="700" fill="#FFD166">→ Soare</text>
</svg>'''


def svg_synchronous_rotation() -> str:
    """Slide 23: Synchronous rotation — clean margins on all 4 sides, zero clipping or overlap!"""
    W, H = 940, 680
    cx, cy = 470.0, 324.0
    R = 198.0

    positions = [
        (0.0,    "t = 0",        "0°",    54,  -6, "start"),
        (-90.0,  "t = T / 4",   "90°",     0, -76, "middle"),
        (180.0,  "t = T / 2",  "180°",   -54,  -6, "end"),
        (90.0,   "t = 3T / 4", "270°",     0,  64, "middle"),
    ]
    nodes = []
    for sang, tlbl, albl, ldx, ldy, anc in positions:
        rad = math.radians(sang)
        mx = cx + R * math.cos(rad)
        my = cy + R * math.sin(rad)
        ux, uy = -math.cos(rad), -math.sin(rad)
        r_m = 33.0
        ang_to_e = math.atan2(uy, ux)
        a_start, a_end = ang_to_e - math.pi / 2, ang_to_e + math.pi / 2
        p1x, p1y = mx + r_m * math.cos(a_start), my + r_m * math.sin(a_start)
        p2x, p2y = mx + r_m * math.cos(a_end), my + r_m * math.sin(a_end)

        nodes.append(f'''
  <circle cx="{mx:.1f}" cy="{my:.1f}" r="{r_m}" fill="#242C3D" stroke="#94A3B8" stroke-width="2"/>
  <path d="M {p1x:.1f},{p1y:.1f} A {r_m},{r_m} 0 0,1 {p2x:.1f},{p2y:.1f} Z" fill="#CBD5E1"/>
  <line x1="{mx:.1f}" y1="{my:.1f}" x2="{mx + ux * (r_m + 18):.1f}" y2="{my + uy * (r_m + 18):.1f}" stroke="#FFD166" stroke-width="3.4" marker-end="url(#arrG23)"/>
  <circle cx="{mx + ux * r_m:.1f}" cy="{my + uy * r_m:.1f}" r="5.5" fill="#FFD166"/>
  <text x="{mx + ldx:.1f}" y="{my + ldy:.1f}" text-anchor="{anc}" font-family="Inter, sans-serif" font-size="21" font-weight="700" fill="#FFFFFF">{tlbl}</text>
  <text x="{mx + ldx:.1f}" y="{my + ldy + 24:.1f}" text-anchor="{anc}" font-family="Inter, sans-serif" font-size="18" fill="#FFD166">rotație {albl}</text>
''')

    arc1_s, arc1_e = math.radians(-22), math.radians(-68)
    arc2_s, arc2_e = math.radians(-112), math.radians(-158)
    return f'''<svg viewBox="0 0 {W} {H}" width="100%" height="100%" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Rotația sincronă a Lunii în jurul propriei axe">
  <defs>
    <marker id="arrG23" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="#FFD166"/>
    </marker>
    <marker id="arrS23" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="#5CB8FF"/>
    </marker>
  </defs>

  <circle cx="{cx}" cy="{cy}" r="{R}" fill="none" stroke="rgba(92,184,255,0.34)" stroke-width="2.6"/>
  <path d="M {cx + R*math.cos(arc1_s):.1f},{cy + R*math.sin(arc1_s):.1f} A {R},{R} 0 0,0 {cx + R*math.cos(arc1_e):.1f},{cy + R*math.sin(arc1_e):.1f}"
        fill="none" stroke="#5CB8FF" stroke-width="3.0" marker-end="url(#arrS23)"/>
  <path d="M {cx + R*math.cos(arc2_s):.1f},{cy + R*math.sin(arc2_s):.1f} A {R},{R} 0 0,0 {cx + R*math.cos(arc2_e):.1f},{cy + R*math.sin(arc2_e):.1f}"
        fill="none" stroke="#5CB8FF" stroke-width="3.0" marker-end="url(#arrS23)"/>

  <circle cx="{cx}" cy="{cy}" r="52" fill="rgba(92,184,255,0.16)"/>
  <circle cx="{cx}" cy="{cy}" r="35" fill="#5CB8FF" stroke="#FFFFFF" stroke-width="2"/>
  <text x="{cx}" y="{cy + 7}" text-anchor="middle" font-family="Inter, sans-serif" font-size="19" font-weight="700" fill="#000000">Pământ</text>

  {''.join(nodes)}

  <text x="{cx}" y="{H - 14}" text-anchor="middle" font-family="Inter, sans-serif" font-size="18" fill="#CBD5E1">Săgeata aurie arată spre Pământ la fiecare pas → se rotește cu 360° o dată la 27,32 zile!</text>
</svg>'''


def svg_libration_long() -> str:
    """Slide 25 (left): Longitudinal libration — entire ellipse + T/4 Moon cleanly inside frame!"""
    W, H = 760, 420
    cx, cy = 365.0, 178.0
    a = 178.0
    e = 0.42
    b = a * math.sqrt(1 - e * e)  # 161.6 -> spans y = [16.4, 339.6], well above caption at 406!
    c = a * e
    fx = cx - c

    # At T/4 after perigee (moving CCW -> screen angle 64 deg from focus):
    nu = math.radians(116.0)
    r_nu = a * (1 - e * e) / (1 + e * math.cos(nu))
    mx = fx + r_nu * math.cos(math.radians(64.0))
    my = cy + r_nu * math.sin(math.radians(64.0))
    px, py = cx - a, cy

    return f'''<svg viewBox="0 0 {W} {H}" width="100%" height="100%" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Librația în longitudine">
  <defs>
    <marker id="arrG25" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="#FFD166"/>
    </marker>
  </defs>

  <ellipse cx="{cx}" cy="{cy}" rx="{a:.1f}" ry="{b:.1f}" fill="rgba(92,184,255,0.05)" stroke="#5CB8FF" stroke-width="2.6"/>

  <circle cx="{fx:.1f}" cy="{cy}" r="18" fill="#5CB8FF" stroke="#FFFFFF" stroke-width="1.6"/>
  <text x="{fx:.1f}" y="{cy - 28}" text-anchor="middle" font-family="Inter, sans-serif" font-size="19" font-weight="700" fill="#5CB8FF">Pământ</text>

  <line x1="{fx:.1f}" y1="{cy}" x2="{mx:.1f}" y2="{my:.1f}" stroke="rgba(255,255,255,0.48)" stroke-width="1.8" stroke-dasharray="5 5"/>

  <!-- Moon at Perigee -->
  <circle cx="{px:.1f}" cy="{py:.1f}" r="19" fill="#CBD5E1" stroke="#FFFFFF" stroke-width="1.8"/>
  <line x1="{px:.1f}" y1="{py:.1f}" x2="{px + 34:.1f}" y2="{py:.1f}" stroke="#FFD166" stroke-width="3" marker-end="url(#arrG25)"/>
  <text x="{px - 26:.1f}" y="{py - 4:.1f}" text-anchor="end" font-family="Inter, sans-serif" font-size="18" font-weight="700" fill="#FFFFFF">Perigeu</text>
  <text x="{px - 26:.1f}" y="{py + 18:.1f}" text-anchor="end" font-family="Inter, sans-serif" font-size="16" fill="#94A3B8">(t = 0)</text>

  <!-- Moon at T/4: uniform spin arrow straight UP, Earth is UP-LEFT! -->
  <circle cx="{mx:.1f}" cy="{my:.1f}" r="20" fill="#CBD5E1" stroke="#FFFFFF" stroke-width="1.8"/>
  <line x1="{mx:.1f}" y1="{my:.1f}" x2="{mx:.1f}" y2="{my - 42:.1f}" stroke="#FFD166" stroke-width="3.2" marker-end="url(#arrG25)"/>
  <line x1="{mx + 22:.1f}" y1="{my + 2:.1f}" x2="508" y2="{my + 2:.1f}" stroke="rgba(255,209,102,0.55)" stroke-width="1.6" stroke-dasharray="4 4"/>
  <text x="518" y="{my - 18:.1f}" font-family="Inter, sans-serif" font-size="19" font-weight="700" fill="#FFD166" stroke="#000000" stroke-width="5" paint-order="stroke">t = T / 4</text>
  <text x="518" y="{my + 6:.1f}" font-family="Inter, sans-serif" font-size="16" fill="#CBD5E1" stroke="#000000" stroke-width="5" paint-order="stroke">rotație proprie: 90°</text>
  <text x="518" y="{my + 28:.1f}" font-family="Inter, sans-serif" font-size="16" fill="#5CB8FF" stroke="#000000" stroke-width="5" paint-order="stroke">orbită parcursă: &gt; 90°</text>

  <text x="{W/2:.1f}" y="{H - 12}" text-anchor="middle" font-family="Inter, sans-serif" font-size="17" fill="#94A3B8">Săgeata aurie nu mai țintește exact spre Pământ → vedem până la ±7,9° în Est/Vest</text>
</svg>'''


def svg_libration_lat() -> str:
    """Slide 25 (right): Latitudinal libration — 6.68 deg axial tilt relative to orbital normal."""
    W, H = 760, 420
    cx, cy = 380.0, 200.0
    m1x, m1y = 140.0, 200.0
    m2x, m2y = 620.0, 200.0
    r_m = 46.0
    tilt = math.radians(22.0)
    dx, dy = (r_m + 28) * math.sin(tilt), (r_m + 28) * math.cos(tilt)

    return f'''<svg viewBox="0 0 {W} {H}" width="100%" height="100%" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Librația în latitudine datorată înclinării axei Lunii cu 6,68 grade">
  <line x1="65" y1="{cy}" x2="{W - 65}" y2="{cy}" stroke="rgba(92,184,255,0.45)" stroke-width="2.4" stroke-dasharray="8 6"/>

  <circle cx="{cx}" cy="{cy}" r="22" fill="#5CB8FF" stroke="#FFFFFF" stroke-width="1.8"/>
  <text x="{cx}" y="{cy + 50}" text-anchor="middle" font-family="Inter, sans-serif" font-size="19" font-weight="700" fill="#5CB8FF">Pământ</text>

  <line x1="{m1x}" y1="{m1y - r_m - 32}" x2="{m1x}" y2="{m1y + r_m + 32}" stroke="rgba(255,255,255,0.25)" stroke-width="1.4" stroke-dasharray="4 4"/>
  <circle cx="{m1x}" cy="{m1y}" r="{r_m}" fill="#CBD5E1" stroke="#FFFFFF" stroke-width="2"/>
  <line x1="{m1x - dx:.1f}" y1="{m1y + dy:.1f}" x2="{m1x + dx:.1f}" y2="{m1y - dy:.1f}" stroke="#FFD166" stroke-width="3.0"/>
  <circle cx="{m1x + r_m*math.sin(tilt):.1f}" cy="{m1y - r_m*math.cos(tilt):.1f}" r="5.5" fill="#FFD166"/>
  <text x="{m1x + dx + 8:.1f}" y="{m1y - dy + 4:.1f}" font-family="Inter, sans-serif" font-size="18" font-weight="700" fill="#FFD166">Pol N</text>
  <text x="{m1x}" y="{m1y + r_m + 62}" text-anchor="middle" font-family="Inter, sans-serif" font-size="18" font-weight="600" fill="#FFFFFF">Vedem peste Polul Nord</text>

  <line x1="{m2x}" y1="{m2y - r_m - 32}" x2="{m2x}" y2="{m2y + r_m + 32}" stroke="rgba(255,255,255,0.25)" stroke-width="1.4" stroke-dasharray="4 4"/>
  <circle cx="{m2x}" cy="{m2y}" r="{r_m}" fill="#CBD5E1" stroke="#FFFFFF" stroke-width="2"/>
  <line x1="{m2x - dx:.1f}" y1="{m2y + dy:.1f}" x2="{m2x + dx:.1f}" y2="{m2y - dy:.1f}" stroke="#FFD166" stroke-width="3.0"/>
  <circle cx="{m2x - r_m*math.sin(tilt):.1f}" cy="{m2y + r_m*math.cos(tilt):.1f}" r="5.5" fill="#5CB8FF"/>
  <text x="{m2x - dx - 10:.1f}" y="{m2y + dy + 4:.1f}" text-anchor="end" font-family="Inter, sans-serif" font-size="18" font-weight="700" fill="#5CB8FF">Pol S</text>
  <text x="{m2x}" y="{m2y + r_m + 62}" text-anchor="middle" font-family="Inter, sans-serif" font-size="18" font-weight="600" fill="#FFFFFF">Vedem peste Polul Sud</text>

  <text x="{m1x - 16}" y="{m1y - r_m - 42}" text-anchor="middle" font-family="Inter, sans-serif" font-size="19" font-weight="700" fill="#FFD166">6,68°</text>
  <text x="{W/2:.1f}" y="{H - 12}" text-anchor="middle" font-family="Inter, sans-serif" font-size="17" fill="#94A3B8">Axa de rotație își păstrează orientarea în spațiu (paralelă cu ea însăși)</text>
</svg>'''


def svg_eclipse_seasons() -> str:
    """Slide 26: Why eclipses occur only during ~2 eclipse seasons per year."""
    W, H = 900, 680
    cx, cy = 450.0, 340.0
    Rx, Ry = 315.0, 215.0

    def lunar_mini(ex, ey, aligned: bool):
        col = "#FFD166" if aligned else "#5CB8FF"
        node_col = "#FFD166" if aligned else "#94A3B8"
        op = "1.0" if aligned else "0.65"
        return f'''
  <g opacity="{op}">
    <ellipse cx="{ex:.1f}" cy="{ey:.1f}" rx="86" ry="30" transform="rotate(-14 {ex:.1f} {ey:.1f})" fill="none" stroke="{col}" stroke-width="2.4"/>
    <line x1="{ex - 96:.1f}" y1="{ey:.1f}" x2="{ex + 96:.1f}" y2="{ey:.1f}" stroke="{node_col}" stroke-width="2.2" stroke-dasharray="6 4"/>
    <circle cx="{ex - 84:.1f}" cy="{ey:.1f}" r="5.5" fill="{node_col}"/>
    <circle cx="{ex + 84:.1f}" cy="{ey:.1f}" r="5.5" fill="{node_col}"/>
    <circle cx="{ex:.1f}" cy="{ey:.1f}" r="14" fill="#5CB8FF" stroke="#FFFFFF" stroke-width="1.5"/>
  </g>'''

    return f'''<svg viewBox="0 0 {W} {H}" width="100%" height="100%" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Cele două sezoane de eclipse pe an">
  <ellipse cx="{cx}" cy="{cy}" rx="{Rx}" ry="{Ry}" fill="none" stroke="rgba(255,255,255,0.26)" stroke-width="2.2" stroke-dasharray="8 6"/>
  <line x1="{cx - Rx - 95}" y1="{cy}" x2="{cx + Rx + 95}" y2="{cy}" stroke="rgba(255,209,102,0.34)" stroke-width="2.0" stroke-dasharray="10 6"/>

  <circle cx="{cx}" cy="{cy}" r="54" fill="rgba(255,209,102,0.16)"/>
  <circle cx="{cx}" cy="{cy}" r="34" fill="#FFD166"/>
  <text x="{cx}" y="{cy + 60}" text-anchor="middle" font-family="Inter, sans-serif" font-size="22" font-weight="700" fill="#FFD166">Soare</text>

  {lunar_mini(cx - Rx, cy, True)}
  <text x="{cx - Rx}" y="{cy - 68}" text-anchor="middle" font-family="Inter, sans-serif" font-size="21" font-weight="700" fill="#FFD166">Sezon de eclipse</text>
  <text x="{cx - Rx}" y="{cy + 74}" text-anchor="middle" font-family="Inter, sans-serif" font-size="17" fill="#CBD5E1">linia nodurilor spre Soare</text>

  {lunar_mini(cx + Rx, cy, True)}
  <text x="{cx + Rx}" y="{cy - 68}" text-anchor="middle" font-family="Inter, sans-serif" font-size="21" font-weight="700" fill="#FFD166">Sezon de eclipse</text>
  <text x="{cx + Rx}" y="{cy + 74}" text-anchor="middle" font-family="Inter, sans-serif" font-size="17" fill="#CBD5E1">(~6 luni mai târziu)</text>

  {lunar_mini(cx, cy - Ry, False)}
  <text x="{cx}" y="{cy - Ry - 56}" text-anchor="middle" font-family="Inter, sans-serif" font-size="20" font-weight="600" fill="#94A3B8">Fără eclipse</text>
  <text x="{cx + 108}" y="{cy - Ry + 6}" font-family="Inter, sans-serif" font-size="16" fill="#94A3B8">nodurile nu vizează Soarele</text>

  {lunar_mini(cx, cy + Ry, False)}
  <text x="{cx}" y="{cy + Ry + 68}" text-anchor="middle" font-family="Inter, sans-serif" font-size="20" font-weight="600" fill="#94A3B8">Fără eclipse</text>

  <text x="{cx}" y="{H - 12}" text-anchor="middle" font-family="Inter, sans-serif" font-size="17" fill="#94A3B8">Linia nodurilor își păstrează aproape constant direcția în spațiu pe parcursul anului</text>
</svg>'''


def svg_solar_eclipse_geometry() -> str:
    """Slide 27: Solar eclipse umbra & penumbra geometry (generous bottom separation!)."""
    W, H = 1640, 490
    cy = 220.0
    sx, rs = 195.0, 122.0
    mx = 920.0
    ex, re = 1355.0, 94.0

    x_apex = 1296.0
    rm = rs * (x_apex - mx) / (x_apex - sx)
    x_hit = ex - re + 2
    y_hit_u = rs * (x_apex - x_hit) / (x_apex - sx)

    slope_p = (rs + rm) / (mx - sx)
    y_pen_e = rm + slope_p * (x_hit - mx)

    return f'''<svg viewBox="0 0 {W} {H}" width="100%" height="100%" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Geometria eclipsei de Soare: umbră și penumbră">
  <polygon points="{mx},{cy - rm:.1f} {x_hit},{cy - y_pen_e:.1f} {x_hit},{cy + y_pen_e:.1f} {mx},{cy + rm:.1f}" fill="rgba(148,163,184,0.16)"/>
  <polygon points="{mx},{cy - rm:.1f} {x_hit},{cy - y_hit_u:.1f} {x_hit},{cy + y_hit_u:.1f} {mx},{cy + rm:.1f}" fill="rgba(8,10,18,0.92)" stroke="#FFFFFF" stroke-width="2.0"/>

  <line x1="{sx}" y1="{cy - rs}" x2="{x_hit}" y2="{cy - y_hit_u:.1f}" stroke="#FFD166" stroke-width="2.2"/>
  <line x1="{sx}" y1="{cy + rs}" x2="{x_hit}" y2="{cy + y_hit_u:.1f}" stroke="#FFD166" stroke-width="2.2"/>

  <line x1="{sx}" y1="{cy - rs}" x2="{x_hit}" y2="{cy + y_pen_e:.1f}" stroke="#FFD166" stroke-width="1.5" stroke-dasharray="7 6" opacity="0.58"/>
  <line x1="{sx}" y1="{cy + rs}" x2="{x_hit}" y2="{cy - y_pen_e:.1f}" stroke="#FFD166" stroke-width="1.5" stroke-dasharray="7 6" opacity="0.58"/>

  <circle cx="{sx}" cy="{cy}" r="{rs + 20}" fill="rgba(255,209,102,0.12)"/>
  <circle cx="{sx}" cy="{cy}" r="{rs}" fill="#FFD166" stroke="#F59E0B" stroke-width="2"/>
  <text x="{sx}" y="{cy + 9}" text-anchor="middle" font-family="Montserrat, sans-serif" font-size="28" font-weight="800" fill="#000000">Soare</text>

  {_space_moon_half_lit(mx, cy, rm, lit_side="left", stroke_col="#FFFFFF", stroke_w=2.0)}
  <text x="{mx}" y="{cy - rm - 26:.1f}" text-anchor="middle" font-family="Inter, sans-serif" font-size="23" font-weight="700" fill="#FFFFFF">Luna</text>
  <text x="{mx}" y="{cy + rm + 38:.1f}" text-anchor="middle" font-family="Inter, sans-serif" font-size="18" fill="#94A3B8">(Lună Nouă)</text>

  <circle cx="{ex}" cy="{cy}" r="{re}" fill="#0D192B"/>
  <path d="M {ex},{cy - re} A {re},{re} 0 0,0 {ex},{cy + re} Z" fill="#2A6FB0"/>
  <circle cx="{ex}" cy="{cy}" r="{re}" fill="none" stroke="#5CB8FF" stroke-width="2.4"/>
  <ellipse cx="{x_hit + 2:.1f}" cy="{cy}" rx="5" ry="{max(y_hit_u, 9):.1f}" fill="#000000" stroke="#FFD166" stroke-width="2.2"/>
  <text x="{ex + 22}" y="{cy + 8}" text-anchor="middle" font-family="Inter, sans-serif" font-size="23" font-weight="700" fill="#FFFFFF">Pământ</text>

  <line x1="1120" y1="{cy}" x2="1120" y2="{cy - 118}" stroke="#FFFFFF" stroke-width="1.6"/>
  <text x="1120" y="{cy - 152}" text-anchor="middle" font-family="Inter, sans-serif" font-size="23" font-weight="700" fill="#FFFFFF">Con de umbră</text>
  <text x="1120" y="{cy - 126}" text-anchor="middle" font-family="Inter, sans-serif" font-size="18" fill="#FFD166">eclipsă totală (bandă ~100–250 km)</text>

  <line x1="1145" y1="{cy + 62}" x2="1145" y2="{cy + 136}" stroke="#94A3B8" stroke-width="1.6"/>
  <text x="1145" y="{cy + 166}" text-anchor="middle" font-family="Inter, sans-serif" font-size="23" font-weight="700" fill="#CBD5E1">Penumbră</text>
  <text x="1145" y="{cy + 192}" text-anchor="middle" font-family="Inter, sans-serif" font-size="18" fill="#94A3B8">eclipsă parțială (zonă de mii de km)</text>

  <text x="{W/2:.1f}" y="{H - 12}" text-anchor="middle" font-family="Inter, sans-serif" font-size="16" fill="#94A3B8">Schemă neproporțională — distanțele și dimensiunile sunt ajustate pentru a evidenția conurile de umbră</text>
</svg>'''


def svg_app3_umbra_triangles() -> str:
    """Slide 32: Similar triangles for Aplicația 3 + scale bar comparing r_p, d_max, a, r_a."""
    W, H = 840, 680
    ox, oy = 740.0, 210.0
    sx = 120.0
    mx = 560.0
    rs = 135.0
    rm = rs * (ox - mx) / (ox - sx)

    y_bar = 540.0
    x_min, x_max = 80.0, 760.0
    v_min, v_max = 355000.0, 412000.0
    def vx(km):
        return x_min + (km - v_min) / (v_max - v_min) * (x_max - x_min)

    xp = vx(363300)
    xd = vx(373400)
    xa = vx(384400)
    xap = vx(405500)

    return f'''<svg viewBox="0 0 {W} {H}" width="100%" height="100%" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Triunghiuri asemenea pentru distanța maximă a eclipsei totale de Soare">
  <polygon points="{ox},{oy} {sx},{oy - rs} {sx},{oy}" fill="rgba(255,209,102,0.08)"/>
  <polygon points="{ox},{oy} {mx},{oy - rm:.1f} {mx},{oy}" fill="rgba(92,184,255,0.16)"/>

  <line x1="{sx}" y1="{oy}" x2="{ox}" y2="{oy}" stroke="#FFFFFF" stroke-width="2.2"/>
  <line x1="{sx}" y1="{oy - rs}" x2="{ox}" y2="{oy}" stroke="#FFD166" stroke-width="2.8"/>

  <line x1="{sx}" y1="{oy}" x2="{sx}" y2="{oy - rs}" stroke="#FFD166" stroke-width="3.2"/>
  <rect x="{sx}" y="{oy - 14}" width="14" height="14" fill="none" stroke="#FFD166" stroke-width="1.6"/>
  <text x="{sx - 16}" y="{oy - rs/2 + 7:.1f}" text-anchor="end" font-family="Inter, sans-serif" font-size="22" font-weight="700" fill="#FFD166">{_sub("R", "☉")}</text>

  <line x1="{mx}" y1="{oy}" x2="{mx}" y2="{oy - rm:.1f}" stroke="#5CB8FF" stroke-width="3.2"/>
  <rect x="{mx}" y="{oy - 12}" width="12" height="12" fill="none" stroke="#5CB8FF" stroke-width="1.6"/>
  <text x="{mx - 14}" y="{oy - rm/2 + 5:.1f}" text-anchor="end" font-family="Inter, sans-serif" font-size="22" font-weight="700" fill="#5CB8FF">{_sub("R", "L")}</text>

  <circle cx="{sx}" cy="{oy}" r="7" fill="#FFD166"/>
  <text x="{sx}" y="{oy + 32}" text-anchor="middle" font-family="Inter, sans-serif" font-size="19" font-weight="700" fill="#FFD166">Soare</text>

  <circle cx="{mx}" cy="{oy}" r="6.5" fill="#FFFFFF"/>
  <text x="{mx}" y="{oy + 32}" text-anchor="middle" font-family="Inter, sans-serif" font-size="19" font-weight="700" fill="#FFFFFF">Lună</text>

  <circle cx="{ox}" cy="{oy}" r="8" fill="#5CB8FF"/>
  <text x="{ox}" y="{oy + 32}" text-anchor="middle" font-family="Inter, sans-serif" font-size="19" font-weight="700" fill="#5CB8FF">Pământ</text>

  <line x1="{mx}" y1="{oy + 56}" x2="{ox}" y2="{oy + 56}" stroke="#5CB8FF" stroke-width="2.4"/>
  <line x1="{mx}" y1="{oy + 49}" x2="{mx}" y2="{oy + 63}" stroke="#5CB8FF" stroke-width="2.4"/>
  <line x1="{ox}" y1="{oy + 49}" x2="{ox}" y2="{oy + 63}" stroke="#5CB8FF" stroke-width="2.4"/>
  <text x="{(mx+ox)/2:.1f}" y="{oy + 84}" text-anchor="middle" font-family="Inter, sans-serif" font-size="20" font-weight="700" fill="#5CB8FF">{_sub("d", "max")}</text>

  <line x1="{sx}" y1="{oy + 106}" x2="{ox}" y2="{oy + 106}" stroke="#FFD166" stroke-width="2.2"/>
  <line x1="{sx}" y1="{oy + 99}" x2="{sx}" y2="{oy + 113}" stroke="#FFD166" stroke-width="2.2"/>
  <line x1="{ox}" y1="{oy + 99}" x2="{ox}" y2="{oy + 113}" stroke="#FFD166" stroke-width="2.2"/>
  <text x="{(sx+ox)/2:.1f}" y="{oy + 136}" text-anchor="middle" font-family="Inter, sans-serif" font-size="20" font-weight="700" fill="#FFD166">{_sub("D", "⊕")} = 1 UA</text>

  <text x="{W/2:.1f}" y="424" text-anchor="middle" font-family="Montserrat, sans-serif" font-size="21" font-weight="700" fill="#FFFFFF">Comparație pe axa distanțelor Pământ–Lună</text>

  <line x1="{xp:.1f}" y1="{y_bar}" x2="{xd:.1f}" y2="{y_bar}" stroke="#5CB8FF" stroke-width="10" stroke-linecap="round"/>
  <line x1="{xd:.1f}" y1="{y_bar}" x2="{xap:.1f}" y2="{y_bar}" stroke="#FFD166" stroke-width="10" stroke-linecap="round"/>

  <text x="{(xp+xd)/2:.1f}" y="{y_bar - 22}" text-anchor="middle" font-family="Inter, sans-serif" font-size="18" font-weight="700" fill="#5CB8FF">Totală</text>
  <text x="{(xd+xap)/2:.1f}" y="{y_bar - 22}" text-anchor="middle" font-family="Inter, sans-serif" font-size="18" font-weight="700" fill="#FFD166">Inelară</text>

  <circle cx="{xp:.1f}" cy="{y_bar}" r="8" fill="#5CB8FF" stroke="#000000" stroke-width="2"/>
  <text x="{xp:.1f}" y="{y_bar + 34}" text-anchor="middle" font-family="Inter, sans-serif" font-size="18" font-weight="700" fill="#5CB8FF">{_sub("r", "p")}</text>
  <text x="{xp:.1f}" y="{y_bar + 56}" text-anchor="middle" font-family="Inter, sans-serif" font-size="16" fill="#CBD5E1">363 300</text>

  <circle cx="{xd:.1f}" cy="{y_bar}" r="9" fill="#FFFFFF" stroke="#000000" stroke-width="2.5"/>
  <line x1="{xd:.1f}" y1="{y_bar - 48}" x2="{xd:.1f}" y2="{y_bar + 12}" stroke="#FFFFFF" stroke-width="2" stroke-dasharray="4 4"/>
  <text x="{xd:.1f}" y="{y_bar - 58}" text-anchor="middle" font-family="Inter, sans-serif" font-size="19" font-weight="700" fill="#FFFFFF">{_sub("d", "max")} = 373 400 km</text>

  <circle cx="{xa:.1f}" cy="{y_bar}" r="6.5" fill="#94A3B8" stroke="#000000" stroke-width="2"/>
  <text x="{xa + 12:.1f}" y="{y_bar + 34}" text-anchor="middle" font-family="Inter, sans-serif" font-size="18" font-weight="600" fill="#94A3B8">a (medie)</text>
  <text x="{xa + 12:.1f}" y="{y_bar + 56}" text-anchor="middle" font-family="Inter, sans-serif" font-size="16" fill="#94A3B8">384 400</text>

  <circle cx="{xap:.1f}" cy="{y_bar}" r="8" fill="#FFD166" stroke="#000000" stroke-width="2"/>
  <text x="{xap:.1f}" y="{y_bar + 34}" text-anchor="middle" font-family="Inter, sans-serif" font-size="18" font-weight="700" fill="#FFD166">{_sub("r", "a")}</text>
  <text x="{xap:.1f}" y="{y_bar + 56}" text-anchor="middle" font-family="Inter, sans-serif" font-size="16" fill="#CBD5E1">405 500</text>
</svg>'''


def svg_lunar_eclipse_geometry() -> str:
    """Slide 33: Lunar eclipse geometry (smooth faded penumbra cone + crisp Moon label below!)."""
    W, H = 1640, 485
    cy = 225.0
    sx, rs = 180.0, 122.0
    ex, re = 760.0, 69.0
    slope_u = (rs - re) / (ex - sx)
    x_apex = ex + re / slope_u
    mx = 1150.0
    rm = 14.5

    slope_p = (rs + re) / (ex - sx)
    x_end = 1495.0
    y_p_end = min(re + slope_p * (x_end - ex), cy - 18)

    return f'''<svg viewBox="0 0 {W} {H}" width="100%" height="100%" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Geometria eclipsei de Lună: umbra și penumbra Pământului">
  <defs>
    <linearGradient id="penFade33" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#94A3B8" stop-opacity="0.18"/>
      <stop offset="72%" stop-color="#94A3B8" stop-opacity="0.11"/>
      <stop offset="100%" stop-color="#94A3B8" stop-opacity="0.0"/>
    </linearGradient>
  </defs>

  <!-- Penumbra cone fading smoothly into pure black space -->
  <polygon points="{ex},{cy - re} {x_end},{cy - y_p_end:.1f} {x_end},{cy + y_p_end:.1f} {ex},{cy + re}" fill="url(#penFade33)"/>

  <!-- Umbra cone (copper-red atmospheric tint) -->
  <polygon points="{ex},{cy - re} {x_apex:.1f},{cy} {ex},{cy + re}" fill="rgba(224,90,71,0.18)" stroke="#E05A47" stroke-width="2.0"/>

  <!-- Outer tangent rays (Umbra) -->
  <line x1="{sx}" y1="{cy - rs}" x2="{x_apex:.1f}" y2="{cy}" stroke="#FFD166" stroke-width="2.2"/>
  <line x1="{sx}" y1="{cy + rs}" x2="{x_apex:.1f}" y2="{cy}" stroke="#FFD166" stroke-width="2.2"/>

  <!-- Inner crossed rays (Penumbra) -->
  <line x1="{sx}" y1="{cy - rs}" x2="{x_end}" y2="{cy + y_p_end:.1f}" stroke="#FFD166" stroke-width="1.4" stroke-dasharray="7 6" opacity="0.48"/>
  <line x1="{sx}" y1="{cy + rs}" x2="{x_end}" y2="{cy - y_p_end:.1f}" stroke="#FFD166" stroke-width="1.4" stroke-dasharray="7 6" opacity="0.48"/>

  <!-- Lunar orbital path -->
  <line x1="{mx}" y1="36" x2="{mx}" y2="{H - 52}" stroke="rgba(255,255,255,0.28)" stroke-width="2.0" stroke-dasharray="6 6"/>

  <!-- Sun -->
  <circle cx="{sx}" cy="{cy}" r="{rs + 20}" fill="rgba(255,209,102,0.12)"/>
  <circle cx="{sx}" cy="{cy}" r="{rs}" fill="#FFD166" stroke="#F59E0B" stroke-width="2"/>
  <text x="{sx}" y="{cy + 9}" text-anchor="middle" font-family="Montserrat, sans-serif" font-size="28" font-weight="800" fill="#000000">Soare</text>

  <!-- Earth -->
  <circle cx="{ex}" cy="{cy}" r="{re + 5}" fill="none" stroke="rgba(224,90,71,0.55)" stroke-width="3.5"/>
  <circle cx="{ex}" cy="{cy}" r="{re}" fill="#0D192B"/>
  <path d="M {ex},{cy - re} A {re},{re} 0 0,0 {ex},{cy + re} Z" fill="#2A6FB0"/>
  <circle cx="{ex}" cy="{cy}" r="{re}" fill="none" stroke="#5CB8FF" stroke-width="2.2"/>
  <text x="{ex}" y="{cy - re - 24}" text-anchor="middle" font-family="Inter, sans-serif" font-size="23" font-weight="700" fill="#5CB8FF">Pământ</text>

  <!-- Moon inside Earth's umbra -->
  <circle cx="{mx}" cy="{cy}" r="{rm}" fill="#E05A47" stroke="#FCA5A5" stroke-width="2"/>
  <text x="{mx + 28}" y="{cy - 122}" font-family="Inter, sans-serif" font-size="22" font-weight="700" fill="#E05A47">Umbra Pământului</text>
  <text x="{mx + 28}" y="{cy - 96}" font-family="Inter, sans-serif" font-size="18" fill="#CBD5E1">de ~2,7× mai lată decât Luna</text>
  <line x1="{mx + 22}" y1="{cy - 114}" x2="{mx - 58}" y2="{cy - 28}" stroke="#E05A47" stroke-width="1.6"/>

  <!-- Moon label placed cleanly BELOW the umbra edge with halo! -->
  <text x="{mx}" y="{cy + 74}" text-anchor="middle" font-family="Inter, sans-serif" font-size="21" font-weight="700" fill="#FFFFFF" stroke="#000000" stroke-width="6" paint-order="stroke">Luna (Lună Plină)</text>

  <text x="1390" y="{cy + 132}" text-anchor="middle" font-family="Inter, sans-serif" font-size="22" font-weight="700" fill="#CBD5E1">Penumbră</text>
  <text x="1390" y="{cy + 158}" text-anchor="middle" font-family="Inter, sans-serif" font-size="17" fill="#94A3B8">iluminare solară parțială</text>

  <text x="{W/2:.1f}" y="{H - 12}" text-anchor="middle" font-family="Inter, sans-serif" font-size="16" fill="#94A3B8">Întreaga emisferă nocturnă a Pământului privește spre Lună → eclipsa este vizibilă de pe jumătate de glob</text>
</svg>'''


def svg_lunar_eclipse_types() -> str:
    """Slide 35: Cross-section of Earth's shadow showing Total, Partial, and Penumbral lunar eclipses."""
    W, H = 740, 460
    cx, cy = 370.0, 228.0
    R_pen = 186.0
    R_umb = 104.0
    rm = 34.0

    t_x, t_y = cx - 26.0, cy + 22.0
    p_x, p_y = cx + 106.0, cy - 18.0
    n_x, n_y = cx - 128.0, cy - 82.0

    return f'''<svg viewBox="0 0 {W} {H}" width="100%" height="100%" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Tipuri de eclipse de Lună în secțiunea umbrei Pământului">
  <defs>
    <clipPath id="clipUmbra35">
      <circle cx="{cx}" cy="{cy}" r="{R_umb}"/>
    </clipPath>
  </defs>

  <circle cx="{cx}" cy="{cy}" r="{R_pen}" fill="rgba(148,163,184,0.16)" stroke="#64748B" stroke-width="2.0" stroke-dasharray="8 6"/>
  <circle cx="{cx}" cy="{cy}" r="{R_umb}" fill="rgba(224,90,71,0.24)" stroke="#E05A47" stroke-width="2.6"/>

  <text x="{cx}" y="{cy + R_pen - 16}" text-anchor="middle" font-family="Inter, sans-serif" font-size="18" font-weight="600" fill="#94A3B8">Penumbră</text>
  <text x="{cx - 4}" y="{cy + R_umb - 14}" text-anchor="middle" font-family="Inter, sans-serif" font-size="18" font-weight="700" fill="#E05A47">Umbră</text>

  <circle cx="{t_x}" cy="{t_y}" r="{rm}" fill="#C84433" stroke="#FCA5A5" stroke-width="2.2"/>
  <text x="{t_x}" y="{t_y + 6}" text-anchor="middle" font-family="Inter, sans-serif" font-size="16" font-weight="700" fill="#FFFFFF">Totală</text>

  <circle cx="{p_x}" cy="{p_y}" r="{rm}" fill="#E2E8F0" stroke="#FFFFFF" stroke-width="2"/>
  <circle cx="{p_x}" cy="{p_y}" r="{rm}" fill="#8B2D22" clip-path="url(#clipUmbra35)"/>
  <circle cx="{p_x}" cy="{p_y}" r="{rm}" fill="none" stroke="#FFFFFF" stroke-width="2"/>
  <line x1="{p_x + 28}" y1="{p_y - 22}" x2="{p_x + 115}" y2="{p_y - 60}" stroke="#FFFFFF" stroke-width="1.6"/>
  <text x="{p_x + 122}" y="{p_y - 54}" font-family="Inter, sans-serif" font-size="20" font-weight="700" fill="#FFFFFF">Parțială</text>

  <circle cx="{n_x}" cy="{n_y}" r="{rm}" fill="#94A3B8" stroke="#CBD5E1" stroke-width="2"/>
  <line x1="{n_x - 28}" y1="{n_y - 20}" x2="{n_x - 105}" y2="{n_y - 56}" stroke="#CBD5E1" stroke-width="1.6"/>
  <text x="{n_x - 112}" y="{n_y - 62}" text-anchor="end" font-family="Inter, sans-serif" font-size="20" font-weight="700" fill="#CBD5E1">Prin</text>
  <text x="{n_x - 112}" y="{n_y - 38}" text-anchor="end" font-family="Inter, sans-serif" font-size="20" font-weight="700" fill="#CBD5E1">penumbră</text>

  <text x="{cx}" y="{H - 10}" text-anchor="middle" font-family="Inter, sans-serif" font-size="16" fill="#94A3B8">Secțiune transversală prin conul de umbră al Pământului la distanța Lunii</text>
</svg>'''


def svg_saros_shift() -> str:
    """Slide 36: Saros cycle 120 deg westward shift (+8 ore label cleanly clear of gold arrow!)."""
    W, H = 780, 440
    cx, cy = 385.0, 212.0
    R = 148.0

    pts = [
        (-90.0,  "Eclipsa inițială", "t = 0",          "#FFD166",  0, -34, "middle"),
        (30.0,   "+1 Saros",         "−120° spre Vest","#5CB8FF", 26,  14, "start"),
        (150.0,  "+2 Saros",         "−240° spre Vest","#CBD5E1",-26,  14, "end"),
    ]
    nodes = []
    for deg, t1, t2, col, dx, dy, anc in pts:
        rad = math.radians(deg)
        x, y = cx + R * math.cos(rad), cy + R * math.sin(rad)
        nodes.append(f'<line x1="{cx}" y1="{cy}" x2="{x:.1f}" y2="{y:.1f}" stroke="{col}" stroke-width="2.0" stroke-dasharray="5 5" opacity="0.55"/>')
        nodes.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="11" fill="{col}" stroke="#000000" stroke-width="2.5"/>')
        nodes.append(f'<text x="{x + dx:.1f}" y="{y + dy:.1f}" text-anchor="{anc}" font-family="Inter, sans-serif" font-size="20" font-weight="700" fill="{col}">{t1}</text>')
        nodes.append(f'<text x="{x + dx:.1f}" y="{y + dy + 23:.1f}" text-anchor="{anc}" font-family="Inter, sans-serif" font-size="16" fill="#94A3B8">{t2}</text>')

    Ro = R + 28
    def arc_cw(d1, d2):
        r1, r2 = math.radians(d1), math.radians(d2)
        return f"M {cx + Ro*math.cos(r1):.1f},{cy + Ro*math.sin(r1):.1f} A {Ro},{Ro} 0 0,1 {cx + Ro*math.cos(r2):.1f},{cy + Ro*math.sin(r2):.1f}"

    return f'''<svg viewBox="0 0 {W} {H}" width="100%" height="100%" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Deplasarea cu 120 de grade spre Vest la fiecare ciclu Saros">
  <defs>
    <marker id="arrG36" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="#FFD166"/>
    </marker>
    <marker id="arrS36" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="#5CB8FF"/>
    </marker>
  </defs>

  <circle cx="{cx}" cy="{cy}" r="{R}" fill="rgba(92,184,255,0.10)" stroke="#5CB8FF" stroke-width="2.6"/>
  <circle cx="{cx}" cy="{cy}" r="5" fill="#FFFFFF"/>
  <text x="{cx}" y="{cy + 26}" text-anchor="middle" font-family="Inter, sans-serif" font-size="16" font-weight="600" fill="#CBD5E1">Polul Nord</text>

  <path d="{arc_cw(-78, 18)}" fill="none" stroke="#FFD166" stroke-width="2.8" marker-end="url(#arrG36)"/>
  <path d="{arc_cw(42, 138)}" fill="none" stroke="#5CB8FF" stroke-width="2.8" marker-end="url(#arrS36)"/>
  <path d="{arc_cw(162, 258)}" fill="none" stroke="rgba(255,255,255,0.45)" stroke-width="2.4" stroke-dasharray="6 5" marker-end="url(#arrG36)"/>

  <text x="{cx + 180}" y="{cy - 90}" font-family="Inter, sans-serif" font-size="19" font-weight="700" fill="#FFD166">+8 ore</text>
  <text x="{cx + 180}" y="{cy - 67}" font-family="Inter, sans-serif" font-size="17" fill="#CBD5E1">(≈ 120°)</text>

  {''.join(nodes)}

  <text x="{cx}" y="{H - 12}" text-anchor="middle" font-family="Inter, sans-serif" font-size="17" fill="#94A3B8">După 3 cicluri Saros (54 ani și 1 lună), eclipsa revine aproape la aceeași longitudine</text>
</svg>'''


def svg_app4_earth_umbra() -> str:
    """Slide 38: Similar triangles geometry for Aplicația 4 (zero overlaps with rays!)."""
    W, H = 820, 560
    cy = 285.0
    sx, rs = 100.0, 185.0
    ex, re = 460.0, 84.0
    slope = (rs - re) / (ex - sx)
    x_apex = ex + re / slope
    mx = 610.0
    r_u = re - slope * (mx - ex)
    rm = r_u / 2.72

    return f'''<svg viewBox="0 0 {W} {H}" width="100%" height="100%" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Triunghiuri asemenea pentru raza umbrei Pământului la distanța Lunii">
  <polygon points="{sx},{cy} {sx},{cy - rs} {x_apex:.1f},{cy}" fill="rgba(255,209,102,0.06)"/>
  <polygon points="{ex},{cy} {ex},{cy - re} {x_apex:.1f},{cy}" fill="rgba(224,90,71,0.18)"/>

  <line x1="{sx}" y1="{cy - re}" x2="{ex}" y2="{cy - re}" stroke="rgba(255,255,255,0.40)" stroke-width="1.6" stroke-dasharray="6 5"/>
  <line x1="{ex}" y1="{cy - r_u:.1f}" x2="{mx}" y2="{cy - r_u:.1f}" stroke="rgba(224,90,71,0.55)" stroke-width="1.6" stroke-dasharray="5 5"/>

  <line x1="{sx}" y1="{cy}" x2="{x_apex + 22:.1f}" y2="{cy}" stroke="#FFFFFF" stroke-width="2.2"/>
  <line x1="{sx}" y1="{cy - rs}" x2="{x_apex:.1f}" y2="{cy}" stroke="#FFD166" stroke-width="2.8"/>
  <line x1="{ex}" y1="{cy + re}" x2="{x_apex:.1f}" y2="{cy}" stroke="rgba(224,90,71,0.45)" stroke-width="1.8" stroke-dasharray="5 5"/>

  <line x1="{sx}" y1="{cy}" x2="{sx}" y2="{cy - rs}" stroke="#FFD166" stroke-width="3.2"/>
  <text x="{sx - 16}" y="{cy - rs/2 + 7:.1f}" text-anchor="end" font-family="Inter, sans-serif" font-size="22" font-weight="700" fill="#FFD166">{_sub("R", "☉")}</text>
  <text x="{sx + 12}" y="{cy - re - (rs - re)/2 + 6:.1f}" font-family="Inter, sans-serif" font-size="18" font-weight="600" fill="#FFD166">{_sub("R", "☉")} − {_sub("R", "⊕")}</text>

  <line x1="{ex}" y1="{cy}" x2="{ex}" y2="{cy - re}" stroke="#5CB8FF" stroke-width="3.2"/>
  <text x="{ex - 14}" y="{cy - re/2 + 7:.1f}" text-anchor="end" font-family="Inter, sans-serif" font-size="22" font-weight="700" fill="#5CB8FF">{_sub("R", "⊕")}</text>

  <!-- r_umbră callout cleanly above the upper ray! -->
  <line x1="{mx}" y1="{cy}" x2="{mx}" y2="{cy - r_u:.1f}" stroke="#E05A47" stroke-width="3.6"/>
  <line x1="{mx}" y1="{cy - r_u - 4:.1f}" x2="{mx + 22}" y2="{cy - r_u - 42:.1f}" stroke="#E05A47" stroke-width="1.6"/>
  <text x="{mx + 28}" y="{cy - r_u - 40:.1f}" font-family="Inter, sans-serif" font-size="21" font-weight="700" fill="#E05A47">{_sub("r", "umbră")}</text>

  <!-- Moon inside umbra + haloed label cleanly below -->
  <circle cx="{mx}" cy="{cy}" r="{rm:.1f}" fill="#E05A47" stroke="#FFFFFF" stroke-width="1.8"/>
  <text x="{mx}" y="{cy + 44}" text-anchor="middle" font-family="Inter, sans-serif" font-size="18" font-weight="700" fill="#FFFFFF" stroke="#000000" stroke-width="5" paint-order="stroke">Luna</text>
  <text x="{mx}" y="{cy + 67}" text-anchor="middle" font-family="Inter, sans-serif" font-size="16" fill="#CBD5E1" stroke="#000000" stroke-width="5" paint-order="stroke">({_sub("R", "L")} = 1737 km)</text>

  <circle cx="{sx}" cy="{cy}" r="7" fill="#FFD166"/>
  <text x="{sx}" y="{cy + 34}" text-anchor="middle" font-family="Inter, sans-serif" font-size="19" font-weight="700" fill="#FFD166">Soare</text>

  <circle cx="{ex}" cy="{cy}" r="7.5" fill="#5CB8FF"/>
  <text x="{ex}" y="{cy + 34}" text-anchor="middle" font-family="Inter, sans-serif" font-size="19" font-weight="700" fill="#5CB8FF">Pământ</text>

  <circle cx="{x_apex:.1f}" cy="{cy}" r="5.5" fill="#94A3B8"/>
  <text x="{x_apex:.1f}" y="{cy + 32}" text-anchor="middle" font-family="Inter, sans-serif" font-size="16" fill="#94A3B8">vârf umbră</text>

  <line x1="{sx}" y1="425" x2="{ex}" y2="425" stroke="#FFD166" stroke-width="2.2"/>
  <line x1="{sx}" y1="418" x2="{sx}" y2="432" stroke="#FFD166" stroke-width="2.2"/>
  <line x1="{ex}" y1="418" x2="{ex}" y2="432" stroke="#FFD166" stroke-width="2.2"/>
  <text x="{(sx+ex)/2:.1f}" y="454" text-anchor="middle" font-family="Inter, sans-serif" font-size="20" font-weight="700" fill="#FFD166">{_sub("D", "⊕")} = 1,472 × 10⁸ km</text>

  <line x1="{ex}" y1="425" x2="{mx}" y2="425" stroke="#5CB8FF" stroke-width="2.4"/>
  <line x1="{mx}" y1="418" x2="{mx}" y2="432" stroke="#5CB8FF" stroke-width="2.4"/>
  <text x="{(ex+mx)/2:.1f}" y="454" text-anchor="middle" font-family="Inter, sans-serif" font-size="20" font-weight="700" fill="#5CB8FF">{_sub("d", "L")}</text>

  <text x="{W/2:.1f}" y="{H - 18}" text-anchor="middle" font-family="Inter, sans-serif" font-size="17" fill="#CBD5E1">Conul umbrei se îngustează liniar cu rata ({_sub("R", "☉")} − {_sub("R", "⊕")}) / {_sub("D", "⊕")}</text>
</svg>'''
