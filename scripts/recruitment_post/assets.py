"""
Visual Assets & Bespoke Inline SVG Motifs for Supernova Guide Team Recruitment
==============================================================================
1. Loads and base64-encodes `assets/img/supernova_logo.png` cleanly in memory
   (never mutating repository assets).
2. Provides crisp, deterministic, PDF-safe inline SVG motifs matching the
   canonical Supernova Guide dark-cosmos visual system (#0A0A0C -> #0D111E,
   #35E6FF cyan, #FFCF5C gold, #B39CD0 violet, #FFC1CC rose, #2BE38A green):
   - Multi-size cosmic starfield dust (sparkles strictly clear of text regions)
   - Slide 1 ringed planet + subtle constellation horizon motif
   - Slide 2 Marketing minimalist vertical video frame & editing timeline SVG
   - Slide 3 Observational telescopic finder reticle, equatorial grid & constellation SVG
   - Story subtle horizon arc motif
"""

from __future__ import annotations

import base64
import io
import math
import random
from pathlib import Path
from typing import List

from PIL import Image

REPO_ROOT = Path(__file__).resolve().parent.parent.parent
SUPERNOVA_LOGO_PATH = REPO_ROOT / "assets" / "img" / "supernova_logo.png"


def load_supernova_logo_data_uri(max_size: int = 440) -> str:
    """Load, tight-crop, resize, and base64-encode `assets/img/supernova_logo.png` in memory."""
    if not SUPERNOVA_LOGO_PATH.exists():
        raise FileNotFoundError(f"Supernova logo missing: {SUPERNOVA_LOGO_PATH}")

    im = Image.open(SUPERNOVA_LOGO_PATH).convert("RGBA")
    bbox = im.getbbox()
    if bbox:
        im = im.crop(bbox)
    im.thumbnail((max_size, max_size), Image.Resampling.LANCZOS)

    buf = io.BytesIO()
    im.save(buf, format="PNG", optimize=True)
    b64 = base64.b64encode(buf.getvalue()).decode("ascii")
    return f"data:image/png;base64,{b64}"


def starfield_svg(seed: int, count: int = 160, width: int = 1080, height: int = 1350) -> str:
    """Deterministic multi-size starfield dust SVG layer with margin-safe 4-point sparkles."""
    rng = random.Random(seed)
    tints = ["#FFFFFF", "#FFFFFF", "#FFFFFF", "#D8F6FF", "#E2D4F5", "#FFE9AE"]
    parts: List[str] = []

    for _ in range(count):
        x = rng.uniform(14, width - 14)
        y = rng.uniform(14, height - 14)
        r = rng.choices([0.6, 0.95, 1.35, 1.85], weights=[52, 31, 13, 4])[0]
        op = rng.uniform(0.16, 0.72)
        col = rng.choice(tints)
        parts.append(
            f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.2f}" fill="{col}" opacity="{op:.2f}"/>'
        )

    # Keep 4-point sparkles strictly inside outer margins so they never overlap typography
    sparkle_spots = [
        (rng.uniform(width - 52, width - 22), rng.uniform(240, 420)),
        (rng.uniform(18, 42), rng.uniform(height * 0.72, height * 0.86)),
        (rng.uniform(width - 50, width - 20), rng.uniform(height * 0.70, height * 0.86)),
    ]
    for sx, sy in sparkle_spots:
        sz = rng.uniform(5.8, 8.8)
        col = rng.choice(["#C4F5FF", "#E2D4F5", "#FFE59E", "#FFFFFF"])
        op = rng.uniform(0.45, 0.75)
        parts.append(
            f'<path d="M{sx:.1f},{sy - sz:.1f} Q{sx:.1f},{sy:.1f} {sx + sz:.1f},{sy:.1f} '
            f'Q{sx:.1f},{sy:.1f} {sx:.1f},{sy + sz:.1f} Q{sx:.1f},{sy:.1f} {sx - sz:.1f},{sy:.1f} '
            f'Q{sx:.1f},{sy:.1f} {sx:.1f},{sy - sz:.1f} Z" fill="{col}" opacity="{op:.2f}"/>'
        )

    return (
        f'<svg class="bg-stars" width="{width}" height="{height}" viewBox="0 0 {width} {height}" '
        f'xmlns="http://www.w3.org/2000/svg" aria-hidden="true">'
        + "".join(parts)
        + "</svg>"
    )


def cover_planet_constellation_svg() -> str:
    """
    Slide 1 bottom celestial motif: clean dark ringed planet on the right-center
    balanced with a delicate constellation & orbital coordinate arc on the left.
    """
    return """
    <svg class="s1-motif-svg" width="952" height="390" viewBox="0 0 952 390"
         xmlns="http://www.w3.org/2000/svg" aria-hidden="true">
      <defs>
        <radialGradient id="s1PlanetGlow" cx="50%" cy="50%" r="50%">
          <stop offset="0%" stop-color="#35E6FF" stop-opacity="0.22"/>
          <stop offset="52%" stop-color="#B39CD0" stop-opacity="0.11"/>
          <stop offset="100%" stop-color="#0A0A0C" stop-opacity="0"/>
        </radialGradient>
        <radialGradient id="s1PlanetSphere" cx="34%" cy="28%" r="72%">
          <stop offset="0%" stop-color="#1E2848"/>
          <stop offset="50%" stop-color="#0F1426"/>
          <stop offset="86%" stop-color="#080A12"/>
          <stop offset="100%" stop-color="#1B3C59"/>
        </radialGradient>
        <linearGradient id="s1RingGrad" x1="0%" y1="0%" x2="100%" y2="0%">
          <stop offset="0%" stop-color="#35E6FF" stop-opacity="0.10"/>
          <stop offset="22%" stop-color="#35E6FF" stop-opacity="0.90"/>
          <stop offset="55%" stop-color="#B39CD0" stop-opacity="0.84"/>
          <stop offset="82%" stop-color="#FFCF5C" stop-opacity="0.68"/>
          <stop offset="100%" stop-color="#35E6FF" stop-opacity="0.08"/>
        </linearGradient>
        <linearGradient id="s1RingInner" x1="0%" y1="0%" x2="100%" y2="0%">
          <stop offset="0%" stop-color="#B39CD0" stop-opacity="0.08"/>
          <stop offset="35%" stop-color="#35E6FF" stop-opacity="0.60"/>
          <stop offset="72%" stop-color="#FFC1CC" stop-opacity="0.54"/>
          <stop offset="100%" stop-color="#35E6FF" stop-opacity="0.08"/>
        </linearGradient>
        <clipPath id="s1BackClip">
          <rect x="0" y="0" width="952" height="206"/>
        </clipPath>
        <clipPath id="s1FrontClip">
          <rect x="0" y="206" width="952" height="184"/>
        </clipPath>
      </defs>

      <!-- Subtle celestial coordinate horizon arcs spanning full width -->
      <path d="M 12,326 Q 476,158 940,326" fill="none" stroke="rgba(255,255,255,0.08)" stroke-width="1.2" stroke-dasharray="4 7"/>
      <path d="M 52,366 Q 476,228 900,366" fill="none" stroke="rgba(53,230,255,0.12)" stroke-width="1"/>

      <!-- Left constellation cluster (minimalist observatory chart style) -->
      <g opacity="0.95">
        <polyline points="42,248 124,180 218,224 304,148 394,186"
                  fill="none" stroke="rgba(179,156,208,0.44)" stroke-width="1.5" stroke-dasharray="3 4"/>
        <line x1="218" y1="224" x2="254" y2="312" stroke="rgba(53,230,255,0.32)" stroke-width="1.3" stroke-dasharray="3 4"/>
        <line x1="124" y1="180" x2="156" y2="96" stroke="rgba(255,207,92,0.24)" stroke-width="1.2" stroke-dasharray="3 5"/>

        <circle cx="42" cy="248" r="3.6" fill="#B39CD0"/>
        <circle cx="42" cy="248" r="9" fill="#B39CD0" opacity="0.18"/>

        <circle cx="124" cy="180" r="4.8" fill="#35E6FF"/>
        <circle cx="124" cy="180" r="12" fill="#35E6FF" opacity="0.22"/>

        <circle cx="156" cy="96" r="3.2" fill="#FFE599"/>
        <circle cx="156" cy="96" r="8" fill="#FFE599" opacity="0.16"/>

        <circle cx="218" cy="224" r="3.6" fill="#FFFFFF"/>

        <circle cx="304" cy="148" r="5.0" fill="#FFCF5C"/>
        <circle cx="304" cy="148" r="12.5" fill="#FFCF5C" opacity="0.22"/>

        <circle cx="394" cy="186" r="3.2" fill="#FFC1CC"/>
        <circle cx="254" cy="312" r="3.2" fill="#35E6FF" opacity="0.85"/>

        <!-- Tiny astronomical crosshair ticks around primary cyan star -->
        <g stroke="rgba(255,255,255,0.28)" stroke-width="1.1">
          <line x1="124" y1="158" x2="124" y2="166"/>
          <line x1="124" y1="194" x2="124" y2="202"/>
          <line x1="102" y1="180" x2="110" y2="180"/>
          <line x1="138" y1="180" x2="146" y2="180"/>
        </g>
      </g>

      <!-- Ringed Planet positioned gracefully on right-center (cx=668, cy=206) -->
      <ellipse cx="668" cy="206" rx="258" ry="160" fill="url(#s1PlanetGlow)"/>

      <!-- Back orbital rings -->
      <g transform="rotate(-14 668 206)">
        <g clip-path="url(#s1BackClip)">
          <ellipse cx="668" cy="206" rx="244" ry="60" fill="none" stroke="url(#s1RingGrad)" stroke-width="6.2" opacity="0.52"/>
          <ellipse cx="668" cy="206" rx="212" ry="50" fill="none" stroke="url(#s1RingInner)" stroke-width="2.5" opacity="0.50"/>
          <ellipse cx="668" cy="206" rx="264" ry="68" fill="none" stroke="#35E6FF" stroke-width="1.2" stroke-dasharray="6 9" opacity="0.34"/>
        </g>
      </g>

      <!-- Planet sphere -->
      <circle cx="668" cy="206" r="120" fill="url(#s1PlanetSphere)"/>
      <path d="M562,172 Q668,150 774,172" fill="none" stroke="rgba(53,230,255,0.12)" stroke-width="12"/>
      <path d="M554,232 Q668,254 782,232" fill="none" stroke="rgba(179,156,208,0.10)" stroke-width="14"/>
      <circle cx="668" cy="206" r="120" fill="none" stroke="url(#s1RingGrad)" stroke-width="2.0" opacity="0.74"/>
      <circle cx="668" cy="206" r="112" fill="none" stroke="rgba(255,255,255,0.07)" stroke-width="1"/>

      <!-- Front orbital rings -->
      <g transform="rotate(-14 668 206)">
        <g clip-path="url(#s1FrontClip)">
          <ellipse cx="668" cy="206" rx="244" ry="60" fill="none" stroke="url(#s1RingGrad)" stroke-width="7.4" opacity="0.95"/>
          <ellipse cx="668" cy="206" rx="212" ry="50" fill="none" stroke="url(#s1RingInner)" stroke-width="3.0" opacity="0.82"/>
          <ellipse cx="668" cy="206" rx="264" ry="68" fill="none" stroke="#35E6FF" stroke-width="1.3" stroke-dasharray="6 9" opacity="0.46"/>
        </g>
      </g>

      <!-- Orbiting moons & sparkle accents -->
      <circle cx="438" cy="264" r="4.8" fill="#35E6FF"/>
      <circle cx="438" cy="264" r="11.5" fill="#35E6FF" opacity="0.22"/>
      <circle cx="894" cy="148" r="5.0" fill="#FFCF5C"/>
      <circle cx="894" cy="148" r="12" fill="#FFCF5C" opacity="0.22"/>
      <path d="M858,288 Q858,298 868,298 Q858,298 858,308 Q858,298 848,298 Q858,298 858,288 Z" fill="#B39CD0" opacity="0.84"/>
      <path d="M492,98 Q492,107 501,107 Q492,107 492,116 Q492,107 483,107 Q492,107 492,98 Z" fill="#35E6FF" opacity="0.82"/>
    </svg>
    """


def marketing_studio_svg() -> str:
    """
    Slide 2 minimalist SVG accent: sleek floating 9:16 vertical reel frame &
    multi-track video timeline geometry in #35E6FF & #B39CD0.
    """
    rng = random.Random(2026)
    wave_bars: List[str] = []
    for i in range(44):
        bx = 344 + i * 12
        bh = rng.uniform(9, 34)
        by = 282 - bh / 2.0
        col = "#35E6FF" if i < 25 else "#B39CD0"
        op = "0.80" if i < 25 else "0.54"
        wave_bars.append(
            f'<rect x="{bx}" y="{by:.1f}" width="4.5" height="{bh:.1f}" rx="2.2" fill="{col}" opacity="{op}"/>'
        )

    ticks: List[str] = []
    for i in range(29):
        tx = 328 + i * 20
        th = 11 if i % 4 == 0 else 5.5
        op = "0.42" if i % 4 == 0 else "0.18"
        ticks.append(
            f'<line x1="{tx}" y1="78" x2="{tx}" y2="{78 + th}" stroke="#FFFFFF" stroke-width="1.2" opacity="{op}"/>'
        )

    return f"""
    <svg class="s2-visual-svg" width="952" height="368" viewBox="0 0 952 368"
         xmlns="http://www.w3.org/2000/svg" aria-hidden="true">
      <defs>
        <linearGradient id="mFrameGrad" x1="0%" y1="0%" x2="100%" y2="100%">
          <stop offset="0%" stop-color="#191D2C"/>
          <stop offset="100%" stop-color="#0E1019"/>
        </linearGradient>
        <linearGradient id="mClipViolet" x1="0%" y1="0%" x2="100%" y2="0%">
          <stop offset="0%" stop-color="#B39CD0" stop-opacity="0.34"/>
          <stop offset="100%" stop-color="#B39CD0" stop-opacity="0.14"/>
        </linearGradient>
        <linearGradient id="mClipCyan" x1="0%" y1="0%" x2="100%" y2="0%">
          <stop offset="0%" stop-color="#35E6FF" stop-opacity="0.32"/>
          <stop offset="100%" stop-color="#35E6FF" stop-opacity="0.12"/>
        </linearGradient>
        <linearGradient id="mClipRose" x1="0%" y1="0%" x2="100%" y2="0%">
          <stop offset="0%" stop-color="#FFC1CC" stop-opacity="0.28"/>
          <stop offset="100%" stop-color="#B39CD0" stop-opacity="0.12"/>
        </linearGradient>
      </defs>

      <!-- Outer minimalist workspace frame -->
      <rect x="1" y="1" width="950" height="366" rx="22" fill="rgba(17, 19, 27, 0.74)" stroke="rgba(255,255,255,0.09)" stroke-width="1.2"/>

      <!-- Subtle dot grid across top of studio canvas -->
      <g opacity="0.22" fill="#B39CD0">
        <circle cx="340" cy="36" r="1.2"/><circle cx="380" cy="36" r="1.2"/><circle cx="420" cy="36" r="1.2"/>
        <circle cx="460" cy="36" r="1.2"/><circle cx="500" cy="36" r="1.2"/><circle cx="540" cy="36" r="1.2"/>
        <circle cx="580" cy="36" r="1.2"/><circle cx="620" cy="36" r="1.2"/><circle cx="660" cy="36" r="1.2"/>
        <circle cx="700" cy="36" r="1.2"/><circle cx="740" cy="36" r="1.2"/><circle cx="780" cy="36" r="1.2"/>
        <circle cx="820" cy="36" r="1.2"/><circle cx="860" cy="36" r="1.2"/><circle cx="900" cy="36" r="1.2"/>
      </g>

      <!-- Left: Floating 9:16 Vertical Frame + Offset 4:5 Card Geometry -->
      <rect x="40" y="56" width="154" height="220" rx="18" fill="rgba(179,156,208,0.06)" stroke="rgba(179,156,208,0.34)" stroke-width="1.3" stroke-dasharray="5 5"/>
      <rect x="94" y="32" width="166" height="304" rx="22" fill="url(#mFrameGrad)" stroke="rgba(53,230,255,0.58)" stroke-width="1.8"/>
      <!-- Rule-of-thirds composition lines inside vertical frame -->
      <line x1="149" y1="42" x2="149" y2="326" stroke="rgba(255,255,255,0.06)" stroke-width="1"/>
      <line x1="205" y1="42" x2="205" y2="326" stroke="rgba(255,255,255,0.06)" stroke-width="1"/>
      <line x1="104" y1="132" x2="250" y2="132" stroke="rgba(255,255,255,0.06)" stroke-width="1"/>
      <line x1="104" y1="234" x2="250" y2="234" stroke="rgba(255,255,255,0.06)" stroke-width="1"/>
      <!-- Mini planet / star orbit inside frame preview -->
      <circle cx="177" cy="172" r="38" fill="rgba(53,230,255,0.08)" stroke="rgba(53,230,255,0.46)" stroke-width="1.4"/>
      <ellipse cx="177" cy="172" rx="60" ry="17" fill="none" stroke="#B39CD0" stroke-width="1.6" transform="rotate(-18 177 172)" opacity="0.84"/>
      <polygon points="170,161 170,183 190,172" fill="#FFFFFF" opacity="0.94"/>
      <!-- Bottom caption bars inside vertical preview -->
      <rect x="122" y="264" width="84" height="8" rx="4" fill="rgba(255,255,255,0.26)"/>
      <rect x="122" y="280" width="56" height="6.5" rx="3.2" fill="rgba(179,156,208,0.44)"/>
      <!-- Corner selection handles on frame -->
      <rect x="89" y="27" width="10" height="10" rx="2.5" fill="#0A0A0C" stroke="#35E6FF" stroke-width="1.8"/>
      <rect x="255" y="27" width="10" height="10" rx="2.5" fill="#0A0A0C" stroke="#35E6FF" stroke-width="1.8"/>
      <rect x="89" y="331" width="10" height="10" rx="2.5" fill="#0A0A0C" stroke="#35E6FF" stroke-width="1.8"/>
      <rect x="255" y="331" width="10" height="10" rx="2.5" fill="#0A0A0C" stroke="#35E6FF" stroke-width="1.8"/>

      <!-- Connector line between preview frame & timeline -->
      <line x1="266" y1="184" x2="306" y2="184" stroke="rgba(53,230,255,0.34)" stroke-width="1.4" stroke-dasharray="4 4"/>
      <circle cx="306" cy="184" r="4" fill="#35E6FF"/>

      <!-- Right: Multi-Track Video Timeline Scrubber -->
      <rect x="312" y="60" width="606" height="276" rx="18" fill="rgba(10, 12, 19, 0.86)" stroke="rgba(255,255,255,0.09)" stroke-width="1.1"/>
      <line x1="324" y1="94" x2="906" y2="94" stroke="rgba(255,255,255,0.12)" stroke-width="1"/>
      {"".join(ticks)}

      <!-- Track 1: Video clips -->
      <rect x="330" y="116" width="184" height="50" rx="10" fill="url(#mClipViolet)" stroke="#B39CD0" stroke-width="1.4"/>
      <rect x="524" y="116" width="212" height="50" rx="10" fill="url(#mClipCyan)" stroke="#35E6FF" stroke-width="1.4"/>
      <rect x="746" y="116" width="152" height="50" rx="10" fill="url(#mClipRose)" stroke="#FFC1CC" stroke-width="1.3"/>
      <polygon points="418,134 425,141 418,148 411,141" fill="#FFFFFF"/>
      <polygon points="628,134 635,141 628,148 621,141" fill="#35E6FF"/>
      <polygon points="814,134 821,141 814,148 807,141" fill="#FFC1CC"/>

      <!-- Track 2: Motion graphics / titles -->
      <rect x="372" y="182" width="132" height="40" rx="9" fill="rgba(53,230,255,0.14)" stroke="rgba(53,230,255,0.52)" stroke-width="1.2"/>
      <rect x="556" y="182" width="168" height="40" rx="9" fill="rgba(179,156,208,0.16)" stroke="rgba(179,156,208,0.56)" stroke-width="1.2"/>
      <rect x="772" y="182" width="108" height="40" rx="9" fill="rgba(255,207,92,0.14)" stroke="rgba(255,207,92,0.48)" stroke-width="1.2"/>

      <!-- Track 3: Audio waveform rail -->
      <rect x="330" y="242" width="568" height="76" rx="12" fill="rgba(255,255,255,0.03)" stroke="rgba(255,255,255,0.08)" stroke-width="1"/>
      {"".join(wave_bars)}

      <!-- Vertical Cyan Playhead Scrubber -->
      <line x1="636" y1="72" x2="636" y2="326" stroke="#35E6FF" stroke-width="2.2"/>
      <polygon points="627,68 645,68 645,77 636,86 627,77" fill="#35E6FF"/>
      <circle cx="636" cy="141" r="4.8" fill="#0A0A0C" stroke="#35E6FF" stroke-width="2"/>
    </svg>
    """


def observational_reticle_svg() -> str:
    """
    Slide 3 minimalist SVG accent: telescopic finder reticle, equatorial RA/Dec
    coordinate arcs, and crisp constellation vector geometry in #FFCF5C & #35E6FF.
    """
    cx, cy = 228.0, 184.0
    ticks: List[str] = []
    for deg in range(0, 360, 15):
        rad = math.radians(deg)
        r_in = 122.0 if deg % 45 == 0 else 129.0
        r_out = 138.0
        x1, y1 = cx + r_in * math.cos(rad), cy + r_in * math.sin(rad)
        x2, y2 = cx + r_out * math.cos(rad), cy + r_out * math.sin(rad)
        stroke = "#FFCF5C" if deg % 90 == 0 else "rgba(255,207,92,0.42)"
        sw = "1.8" if deg % 90 == 0 else "1.1"
        ticks.append(
            f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{stroke}" stroke-width="{sw}"/>'
        )

    return f"""
    <svg class="s3-visual-svg" width="952" height="368" viewBox="0 0 952 368"
         xmlns="http://www.w3.org/2000/svg" aria-hidden="true">
      <defs>
        <radialGradient id="obsGlow" cx="50%" cy="50%" r="50%">
          <stop offset="0%" stop-color="#FFCF5C" stop-opacity="0.16"/>
          <stop offset="55%" stop-color="#35E6FF" stop-opacity="0.06"/>
          <stop offset="100%" stop-color="#0A0A0C" stop-opacity="0"/>
        </radialGradient>
        <clipPath id="starMapClip">
          <rect x="408" y="28" width="516" height="312" rx="18"/>
        </clipPath>
      </defs>

      <!-- Outer observatory instrument frame -->
      <rect x="1" y="1" width="950" height="366" rx="22" fill="rgba(17, 19, 27, 0.74)" stroke="rgba(255,255,255,0.09)" stroke-width="1.2"/>

      <!-- Left: Telescopic Eyepiece / Finder Reticle -->
      <circle cx="{cx:.0f}" cy="{cy:.0f}" r="148" fill="url(#obsGlow)"/>
      <circle cx="{cx:.0f}" cy="{cy:.0f}" r="138" fill="rgba(9, 12, 20, 0.86)" stroke="rgba(255,207,92,0.58)" stroke-width="1.6"/>
      <circle cx="{cx:.0f}" cy="{cy:.0f}" r="96" fill="none" stroke="rgba(53,230,255,0.34)" stroke-width="1.2" stroke-dasharray="5 5"/>
      <circle cx="{cx:.0f}" cy="{cy:.0f}" r="50" fill="none" stroke="rgba(255,207,92,0.52)" stroke-width="1.2"/>
      {"".join(ticks)}

      <!-- Precision crosshair with open center gap -->
      <line x1="{cx - 126:.0f}" y1="{cy:.0f}" x2="{cx - 22:.0f}" y2="{cy:.0f}" stroke="rgba(255,207,92,0.68)" stroke-width="1.3"/>
      <line x1="{cx + 22:.0f}" y1="{cy:.0f}" x2="{cx + 126:.0f}" y2="{cy:.0f}" stroke="rgba(255,207,92,0.68)" stroke-width="1.3"/>
      <line x1="{cx:.0f}" y1="{cy - 126:.0f}" x2="{cx:.0f}" y2="{cy - 22:.0f}" stroke="rgba(255,207,92,0.68)" stroke-width="1.3"/>
      <line x1="{cx:.0f}" y1="{cy + 22:.0f}" x2="{cx:.0f}" y2="{cy + 126:.0f}" stroke="rgba(255,207,92,0.68)" stroke-width="1.3"/>

      <!-- Target deep-sky galaxy + star inside reticle -->
      <ellipse cx="{cx:.0f}" cy="{cy:.0f}" rx="22" ry="10.5" fill="rgba(53,230,255,0.16)" stroke="#35E6FF" stroke-width="1.4" transform="rotate(-28 {cx:.0f} {cy:.0f})"/>
      <circle cx="{cx:.0f}" cy="{cy:.0f}" r="3.6" fill="#FFFFFF"/>
      <circle cx="176" cy="132" r="2.5" fill="#FFCF5C" opacity="0.88"/>
      <circle cx="284" cy="146" r="2.2" fill="#35E6FF" opacity="0.84"/>
      <circle cx="188" cy="242" r="2.0" fill="#FFFFFF" opacity="0.72"/>
      <circle cx="274" cy="230" r="2.8" fill="#FFE6A3" opacity="0.84"/>

      <!-- Optical link line from reticle to star chart -->
      <line x1="368" y1="184" x2="408" y2="184" stroke="rgba(255,207,92,0.38)" stroke-width="1.4" stroke-dasharray="4 4"/>
      <circle cx="408" cy="184" r="4" fill="#FFCF5C"/>

      <!-- Right: Equatorial Coordinate Grid & MOTD Constellation Star Chart -->
      <rect x="408" y="28" width="516" height="312" rx="18" fill="rgba(9, 12, 20, 0.88)" stroke="rgba(53,230,255,0.28)" stroke-width="1.3"/>

      <g clip-path="url(#starMapClip)">
        <!-- Curved Equatorial RA / Dec grid arcs -->
        <path d="M 384,108 Q 666,54 948,108" fill="none" stroke="rgba(53,230,255,0.14)" stroke-width="1"/>
        <path d="M 384,188 Q 666,138 948,188" fill="none" stroke="rgba(53,230,255,0.16)" stroke-width="1"/>
        <path d="M 384,268 Q 666,222 948,268" fill="none" stroke="rgba(53,230,255,0.14)" stroke-width="1"/>
        <!-- Meridian lines -->
        <path d="M 492,24 Q 474,184 502,344" fill="none" stroke="rgba(255,255,255,0.08)" stroke-width="1"/>
        <path d="M 608,24 Q 602,184 612,344" fill="none" stroke="rgba(255,255,255,0.08)" stroke-width="1"/>
        <path d="M 724,24 Q 730,184 720,344" fill="none" stroke="rgba(255,255,255,0.08)" stroke-width="1"/>
        <path d="M 840,24 Q 858,184 830,344" fill="none" stroke="rgba(255,255,255,0.08)" stroke-width="1"/>
        <!-- Ecliptic dashed arc -->
        <path d="M 408,302 Q 668,172 924,74" fill="none" stroke="rgba(255,207,92,0.34)" stroke-width="1.3" stroke-dasharray="6 6"/>

        <!-- Orion constellation lines -->
        <g stroke="rgba(53,230,255,0.64)" stroke-width="1.7" fill="none">
          <polyline points="546,84 690,100 650,188 624,197 598,206 546,84"/>
          <polyline points="650,188 702,286 558,272 598,206"/>
          <polyline points="690,100 774,136 800,188 784,238"/>
        </g>

        <!-- Deep-sky dashed target box (M42 Orion Nebula marker) -->
        <rect x="606" y="224" width="26" height="26" rx="4.5" fill="rgba(255,207,92,0.10)" stroke="#FFCF5C" stroke-width="1.3" stroke-dasharray="3 2"/>
        <circle cx="619" cy="237" r="3.4" fill="#FFC1CC"/>

        <!-- Magnitude-scaled constellation stars -->
        <circle cx="546" cy="84" r="12" fill="#FFCF5C" opacity="0.22"/>
        <circle cx="546" cy="84" r="5.6" fill="#FFCF5C"/>

        <circle cx="690" cy="100" r="8.5" fill="#35E6FF" opacity="0.20"/>
        <circle cx="690" cy="100" r="4.0" fill="#D4F6FF"/>

        <circle cx="598" cy="206" r="3.8" fill="#FFFFFF"/>
        <circle cx="624" cy="197" r="4.3" fill="#35E6FF"/>
        <circle cx="650" cy="188" r="3.8" fill="#FFFFFF"/>

        <circle cx="702" cy="286" r="12.5" fill="#35E6FF" opacity="0.24"/>
        <circle cx="702" cy="286" r="5.8" fill="#35E6FF"/>
        <circle cx="702" cy="286" r="2.3" fill="#FFFFFF"/>

        <circle cx="558" cy="272" r="3.8" fill="#E8F0FF"/>
        <circle cx="774" cy="136" r="2.8" fill="#B39CD0"/>
        <circle cx="800" cy="188" r="3.0" fill="#FFFFFF"/>
        <circle cx="784" cy="238" r="2.6" fill="#B39CD0"/>

        <!-- Secondary background chart stars -->
        <circle cx="458" cy="76" r="2.2" fill="#FFFFFF" opacity="0.56"/>
        <circle cx="480" cy="238" r="1.9" fill="#35E6FF" opacity="0.56"/>
        <circle cx="862" cy="102" r="2.6" fill="#FFCF5C" opacity="0.64"/>
        <circle cx="878" cy="278" r="2.2" fill="#FFFFFF" opacity="0.50"/>
      </g>
    </svg>
    """


def story_bottom_cosmos_svg() -> str:
    """Subtle bottom cosmic horizon & tiny constellation arc for the 9:16 Story safe zone."""
    return """
    <svg class="story-horizon-svg" width="1080" height="260" viewBox="0 0 1080 260"
         xmlns="http://www.w3.org/2000/svg" aria-hidden="true">
      <defs>
        <radialGradient id="stHorizonGlow" cx="50%" cy="100%" r="72%">
          <stop offset="0%" stop-color="#35E6FF" stop-opacity="0.16"/>
          <stop offset="48%" stop-color="#B39CD0" stop-opacity="0.08"/>
          <stop offset="100%" stop-color="#0A0A0C" stop-opacity="0"/>
        </radialGradient>
      </defs>
      <ellipse cx="540" cy="255" rx="520" ry="180" fill="url(#stHorizonGlow)"/>
      <path d="M 40,224 Q 540,94 1040,224" fill="none" stroke="rgba(53,230,255,0.22)" stroke-width="1.3" stroke-dasharray="5 8"/>
      <path d="M 110,248 Q 540,144 970,248" fill="none" stroke="rgba(179,156,208,0.16)" stroke-width="1.1"/>
      <circle cx="196" cy="176" r="3.4" fill="#B39CD0"/>
      <circle cx="540" cy="158" r="4.2" fill="#35E6FF"/>
      <circle cx="540" cy="158" r="10" fill="#35E6FF" opacity="0.20"/>
      <circle cx="884" cy="176" r="3.4" fill="#FFCF5C"/>
    </svg>
    """
