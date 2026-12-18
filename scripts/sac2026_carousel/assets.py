"""
Visual Asset Processing & Inline SVG Motifs for SAC 2026 Instagram Carousel
===========================================================================
1. Inspects and optimizes `assets/img/supernova_logo.png` and all 9 official
   sponsor logos in `assets/img/sponsors/` PURELY IN MEMORY (never mutating
   repository image files) so every logo renders crisply on dark translucent
   cosmos glass cards with zero raw white rectangles or checkerboards.
2. Provides crisp vector inline SVG country flags (12 participating nations),
   stylized autumn maple leaves cluster, textured cratered moon, golden
   celestial sparkles, hand-drawn white swipe/flow arrows, deterministic
   starfield dust, and the signature Slide 7 ringed-planet backdrop.
"""

from __future__ import annotations

import base64
import io
import math
import random
from collections import deque
from dataclasses import dataclass
from pathlib import Path
from typing import Dict, List, Tuple

from PIL import Image

REPO_ROOT = Path(__file__).resolve().parent.parent.parent
ASSETS_IMG = REPO_ROOT / "assets" / "img"
SPONSORS_DIR = ASSETS_IMG / "sponsors"


@dataclass
class ProcessedLogo:
    key: str
    filename: str
    data_uri: str
    width: int
    height: int
    notes: str


def _remove_outer_white_flood(
    im: Image.Image, white_thresh: int = 238, sat_thresh: int = 18
) -> Image.Image:
    """Flood-fill outer white/transparent border pixels to transparent, keeping interior white shapes."""
    im = im.convert("RGBA")
    w, h = im.size
    px = im.load()
    visited = bytearray(w * h)
    q: deque[Tuple[int, int]] = deque()

    def is_bg(r: int, g: int, b: int, a: int) -> bool:
        if a < 20:
            return True
        mx, mn = max(r, g, b), min(r, g, b)
        return mn >= white_thresh and (mx - mn) <= sat_thresh

    for x in range(w):
        for y in (0, h - 1):
            if is_bg(*px[x, y]):
                idx = y * w + x
                if not visited[idx]:
                    visited[idx] = 1
                    q.append((x, y))
    for y in range(h):
        for x in (0, w - 1):
            if is_bg(*px[x, y]):
                idx = y * w + x
                if not visited[idx]:
                    visited[idx] = 1
                    q.append((x, y))

    while q:
        x, y = q.popleft()
        px[x, y] = (255, 255, 255, 0)
        for nx, ny in ((x - 1, y), (x + 1, y), (x, y - 1), (x, y + 1)):
            if 0 <= nx < w and 0 <= ny < h:
                idx = ny * w + nx
                if not visited[idx] and is_bg(*px[nx, ny]):
                    visited[idx] = 1
                    q.append((nx, ny))
    return im


def _process_software_bisque(im: Image.Image) -> Image.Image:
    """Keep blue tilted SB mark + white interior SB; convert dark bottom lettering cleanly to bright white."""
    im = im.convert("RGBA")
    w, h = im.size
    px = im.load()

    # Locate the lowest row of the blue tilted SB square
    blue_max_y = 0
    for y in range(h):
        for x in range(w):
            r, g, b, a = px[x, y]
            if a > 120 and b > r + 40 and b > 100:
                if y > blue_max_y:
                    blue_max_y = y

    split_y = min(h - 1, blue_max_y + 10)

    # Top portion: flood-fill outer white around blue tilted rectangle, keeping interior white S & B
    top = _remove_outer_white_flood(im.crop((0, 0, w, split_y)), white_thresh=236, sat_thresh=20)
    # Soften any 1px light-fringe pixels around the blue box
    tpx = top.load()
    tw, th = top.size
    for y in range(th):
        for x in range(tw):
            r, g, b, a = tpx[x, y]
            if a > 0 and (max(r, g, b) - min(r, g, b)) < 20 and min(r, g, b) > 190:
                # Check if touching transparent pixel (outer anti-alias fringe)
                touches_trans = False
                for nx, ny in ((x - 1, y), (x + 1, y), (x, y - 1), (x, y + 1)):
                    if 0 <= nx < tw and 0 <= ny < th and tpx[nx, ny][3] == 0:
                        touches_trans = True
                        break
                if touches_trans:
                    tpx[x, y] = (0, 100, 157, 90)

    # Bottom portion: dark "SOFTWARE BISQUE" lettering on white -> crisp luminous white on alpha
    bot = im.crop((0, split_y, w, h)).convert("RGBA")
    bpx = bot.load()
    bw, bh = bot.size
    for y in range(bh):
        for x in range(bw):
            r, g, b, a = bpx[x, y]
            if a < 10:
                bpx[x, y] = (244, 247, 252, 0)
                continue
            lum = 0.299 * r + 0.587 * g + 0.114 * b
            alpha = int(max(0, min(255, (248.0 - lum) / 210.0 * 255.0)))
            bpx[x, y] = (244, 247, 252, alpha)

    out = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    out.paste(top, (0, 0))
    out.paste(bot, (0, split_y))
    return out


def _process_axilone(im: Image.Image) -> Image.Image:
    """Key out white background on Axilone and lift dark slate-blue wordmark into luminous sky-ice blue."""
    im = im.convert("RGBA")
    im.thumbnail((920, 320), Image.Resampling.LANCZOS)
    w, h = im.size
    px = im.load()
    for y in range(h):
        for x in range(w):
            r, g, b, _ = px[x, y]
            lum = 0.299 * r + 0.587 * g + 0.114 * b
            dist_white = 255.0 - min(r, g, b)
            if lum >= 248 and dist_white < 12:
                px[x, y] = (176, 206, 255, 0)
                continue
            # Smooth anti-aliased alpha derived from darkness against white bg
            alpha = int(max(0, min(255, (250.0 - lum) / 145.0 * 255.0)))
            if alpha <= 4:
                px[x, y] = (176, 206, 255, 0)
            else:
                # Preserve subtle light-to-deep gradient across the star-A emblem
                sheen = max(0.0, min(1.0, (lum - 65.0) / 115.0))
                nr = int(162 + sheen * 82)
                ng = int(196 + sheen * 54)
                nb = int(252 + sheen * 3)
                px[x, y] = (min(255, nr), min(255, ng), min(255, nb), alpha)
    return im


def _process_aops(im: Image.Image) -> Image.Image:
    """Keep green isometric cube faces; lift cube navy to cobalt and wordmark navy to crisp white."""
    im = im.convert("RGBA")
    w, h = im.size
    px = im.load()
    cube_split_x = int(w * 0.275)
    for y in range(h):
        for x in range(w):
            r, g, b, a = px[x, y]
            if a < 8:
                continue
            # Green cube faces: keep vivid & untouched
            if g > b + 12 and g > 95:
                continue
            # Dark navy pixels (wordmark & dark cube faces)
            lum = 0.299 * r + 0.587 * g + 0.114 * b
            if lum < 150 and b >= r:
                if x >= cube_split_x:
                    # Crisp bright off-white wordmark ("AoPS / Art of Problem Solving")
                    px[x, y] = (244, 248, 255, a)
                else:
                    # Bright cobalt-blue cube facets so 3D geometry pops on dark card
                    px[x, y] = (74, 144, 236, a)
    return im


def _process_ksp(im: Image.Image) -> Image.Image:
    """Strip fake checkerboard & corner watermark; keep iconic red KERBAL and brighten blue SPACE PROGRAM."""
    im = im.convert("RGBA")
    w, h = im.size
    px = im.load()
    for y in range(h):
        for x in range(w):
            r, g, b, _ = px[x, y]
            # Remove tiny neutral gray corner watermark in upper-left
            if x < int(w * 0.06) and y < int(h * 0.14):
                px[x, y] = (0, 0, 0, 0)
                continue
            sat = max(r, g, b) - min(r, g, b)
            lum = 0.299 * r + 0.587 * g + 0.114 * b
            if sat < 20 and lum > 165:
                px[x, y] = (0, 0, 0, 0)
                continue
            if sat < 48 and lum > 170:
                alpha = int(min(255, max(0, (sat - 14) / 34.0 * 255)))
                if alpha < 8:
                    px[x, y] = (0, 0, 0, 0)
                    continue
            else:
                alpha = 255

            # Lift indigo-blue "SPACE PROGRAM" lettering so it reads brightly on dark glass
            if b > r + 20 and b > g + 15:
                nr = min(255, int(r * 0.65 + 95))
                ng = min(255, int(g * 0.75 + 110))
                nb = min(255, int(b * 0.85 + 95))
                px[x, y] = (nr, ng, nb, alpha)
            elif r > b + 35:
                # Vivid crisp red rocket & KERBAL lettering
                nr = min(255, int(r * 1.08 + 14))
                ng = max(0, int(g * 0.9))
                nb = max(0, int(b * 0.9))
                px[x, y] = (nr, ng, nb, alpha)
            else:
                px[x, y] = (r, g, b, alpha)
    return im


def _process_jundroo(im: Image.Image) -> Image.Image:
    """Convert solid dark background into crisp alpha around the white/silver Jundroo wordmark."""
    im = im.convert("RGBA")
    w, h = im.size
    px = im.load()
    for y in range(h):
        for x in range(w):
            r, g, b, _ = px[x, y]
            lum = 0.299 * r + 0.587 * g + 0.114 * b
            if lum <= 22:
                px[x, y] = (255, 255, 255, 0)
            elif lum < 64:
                alpha = int((lum - 22.0) / 42.0 * 255.0)
                px[x, y] = (238, 242, 250, alpha)
            else:
                px[x, y] = (r, g, b, 255)
    return im


def load_all_logos() -> Dict[str, ProcessedLogo]:
    """Load, inspect, dark-mode optimize, tight-crop, and base64-encode all brand & sponsor logos."""
    specs = [
        ("supernova", ASSETS_IMG / "supernova_logo.png", (420, 420)),
        ("software_bisque", SPONSORS_DIR / "software_bisque.png", (420, 320)),
        ("aries_productions", SPONSORS_DIR / "aries_productions.png", (300, 300)),
        ("axilone", SPONSORS_DIR / "axilone.png", (480, 180)),
        ("siril", SPONSORS_DIR / "siril.png", (300, 300)),
        ("pavonis", SPONSORS_DIR / "pavonis.png", (320, 320)),
        ("universe_sandbox", SPONSORS_DIR / "universe_sandbox.png", (520, 220)),
        ("ksp", SPONSORS_DIR / "ksp.png", (520, 220)),
        ("jundroo", SPONSORS_DIR / "jundroo.png", (460, 180)),
        ("aops", SPONSORS_DIR / "aops.png", (480, 200)),
        ("photopills", SPONSORS_DIR / "photopills.png", (200, 200)),
    ]

    result: Dict[str, ProcessedLogo] = {}
    for key, path, max_dim in specs:
        if not path.exists():
            raise FileNotFoundError(f"Required logo asset missing: {path}")

        im = Image.open(path).convert("RGBA")
        notes = "native alpha"

        if key == "software_bisque":
            im = _process_software_bisque(im)
            notes = "outer white removed + dark lettering lifted to white"
        elif key == "axilone":
            im = _process_axilone(im)
            notes = "white bg keyed out + luminous ice-blue wordmark"
        elif key == "aops":
            im = _process_aops(im)
            notes = "green cube preserved + navy text lifted to white"
        elif key == "ksp":
            im = _process_ksp(im)
            notes = "checkerboard & corner stamp removed + blue lifted"
        elif key == "jundroo":
            im = _process_jundroo(im)
            notes = "dark square keyed to alpha"
        elif key == "universe_sandbox":
            im.thumbnail((640, 260), Image.Resampling.LANCZOS)
            alpha_mask = im.getchannel("A").point(lambda a: 255 if a > 55 else 0)
            tight = alpha_mask.getbbox()
            if tight:
                pad = 8
                tight = (
                    max(0, tight[0] - pad),
                    max(0, tight[1] - pad),
                    min(im.width, tight[2] + pad),
                    min(im.height, tight[3] + pad),
                )
                im = im.crop(tight)
            notes = "tight-cropped drop-shadow fringe"
        elif key == "photopills":
            notes = "yellow square app icon"

        if key not in ("universe_sandbox", "photopills"):
            bbox = im.getbbox()
            if bbox:
                im = im.crop(bbox)

        im.thumbnail(max_dim, Image.Resampling.LANCZOS)

        buf = io.BytesIO()
        im.save(buf, format="PNG", optimize=True)
        b64 = base64.b64encode(buf.getvalue()).decode("ascii")
        result[key] = ProcessedLogo(
            key=key,
            filename=path.name,
            data_uri=f"data:image/png;base64,{b64}",
            width=im.width,
            height=im.height,
            notes=notes,
        )
    return result


# =============================================================================
# CRISP INLINE VECTOR COUNTRY FLAGS (12 PARTICIPATING NATIONS)
# =============================================================================
def flag_svg(code: str, width: int = 24, height: int = 16) -> str:
    """Return a crisp, PDF-safe rounded-rectangle inline SVG flag for ISO-2 country code."""
    c = code.upper()
    uid = f"fl_{c}_{width}_{height}"
    inner = ""
    if c == "RO":  # Romania
        inner = (
            '<rect x="0" y="0" width="8" height="16" fill="#002B7F"/>'
            '<rect x="8" y="0" width="8" height="16" fill="#FCD116"/>'
            '<rect x="16" y="0" width="8" height="16" fill="#CE1126"/>'
        )
    elif c == "TR":  # Türkiye
        inner = (
            '<rect width="24" height="16" fill="#E30A17"/>'
            '<circle cx="10.2" cy="8" r="4.1" fill="#FFFFFF"/>'
            '<circle cx="11.3" cy="8" r="3.3" fill="#E30A17"/>'
            '<polygon points="15.8,8 17.5,8.55 16.45,7.1 16.45,8.9 17.5,7.45" fill="#FFFFFF"/>'
        )
    elif c == "MN":  # Mongolia
        inner = (
            '<rect x="0" y="0" width="8" height="16" fill="#DA2032"/>'
            '<rect x="8" y="0" width="8" height="16" fill="#0066B3"/>'
            '<rect x="16" y="0" width="8" height="16" fill="#DA2032"/>'
            '<circle cx="4" cy="5.6" r="1.15" fill="#FFD900"/>'
            '<rect x="2.6" y="7.2" width="2.8" height="4.8" rx="0.5" fill="#FFD900"/>'
        )
    elif c == "IN":  # India
        inner = (
            '<rect x="0" y="0" width="24" height="5.33" fill="#FF9933"/>'
            '<rect x="0" y="5.33" width="24" height="5.34" fill="#FFFFFF"/>'
            '<rect x="0" y="10.67" width="24" height="5.33" fill="#138808"/>'
            '<circle cx="12" cy="8" r="1.9" fill="none" stroke="#000080" stroke-width="0.7"/>'
            '<circle cx="12" cy="8" r="0.55" fill="#000080"/>'
        )
    elif c == "ID":  # Indonesia
        inner = (
            '<rect x="0" y="0" width="24" height="8" fill="#CE1126"/>'
            '<rect x="0" y="8" width="24" height="8" fill="#FFFFFF"/>'
        )
    elif c == "US":  # USA
        stripes = "".join(
            f'<rect x="0" y="{i * 16 / 13:.2f}" width="24" height="{16 / 13:.2f}" '
            f'fill="{"#B22234" if i % 2 == 0 else "#FFFFFF"}"/>'
            for i in range(13)
        )
        inner = (
            stripes
            + '<rect x="0" y="0" width="10.5" height="8.6" fill="#3C3B6E"/>'
            + '<circle cx="2.5" cy="2.2" r="0.55" fill="#FFFFFF"/>'
            + '<circle cx="5.2" cy="2.2" r="0.55" fill="#FFFFFF"/>'
            + '<circle cx="7.9" cy="2.2" r="0.55" fill="#FFFFFF"/>'
            + '<circle cx="3.8" cy="4.3" r="0.55" fill="#FFFFFF"/>'
            + '<circle cx="6.6" cy="4.3" r="0.55" fill="#FFFFFF"/>'
            + '<circle cx="2.5" cy="6.4" r="0.55" fill="#FFFFFF"/>'
            + '<circle cx="5.2" cy="6.4" r="0.55" fill="#FFFFFF"/>'
            + '<circle cx="7.9" cy="6.4" r="0.55" fill="#FFFFFF"/>'
        )
    elif c == "DZ":  # Algeria
        inner = (
            '<rect x="0" y="0" width="12" height="16" fill="#006633"/>'
            '<rect x="12" y="0" width="12" height="16" fill="#FFFFFF"/>'
            '<path d="M14.7,5.2 A3.9,3.9 0 1,0 14.7,10.8 A3.15,3.15 0 1,1 14.7,5.2 Z" fill="#D21034"/>'
            '<polygon points="14.1,8 15.6,8.5 14.7,7.2 14.7,8.8 15.6,7.5" fill="#D21034"/>'
        )
    elif c == "AU":  # Australia
        inner = (
            '<rect width="24" height="16" fill="#00008B"/>'
            '<rect x="0" y="0" width="11" height="7.5" fill="#012169"/>'
            '<path d="M0,0 L11,7.5 M11,0 L0,7.5" stroke="#FFFFFF" stroke-width="1.3"/>'
            '<path d="M0,0 L11,7.5 M11,0 L0,7.5" stroke="#C8102E" stroke-width="0.6"/>'
            '<path d="M5.5,0 V7.5 M0,3.75 H11" stroke="#FFFFFF" stroke-width="2.1"/>'
            '<path d="M5.5,0 V7.5 M0,3.75 H11" stroke="#C8102E" stroke-width="1.1"/>'
            '<circle cx="5.5" cy="11.8" r="1.4" fill="#FFFFFF"/>'
            '<circle cx="18.2" cy="3.8" r="0.9" fill="#FFFFFF"/>'
            '<circle cx="20.6" cy="7.2" r="0.8" fill="#FFFFFF"/>'
            '<circle cx="16.4" cy="8.0" r="0.8" fill="#FFFFFF"/>'
            '<circle cx="18.4" cy="12.2" r="0.95" fill="#FFFFFF"/>'
        )
    elif c == "ET":  # Ethiopia
        inner = (
            '<rect x="0" y="0" width="24" height="5.33" fill="#078930"/>'
            '<rect x="0" y="5.33" width="24" height="5.34" fill="#FCDD09"/>'
            '<rect x="0" y="10.67" width="24" height="5.33" fill="#DA121A"/>'
            '<circle cx="12" cy="8" r="3.4" fill="#0F47AF"/>'
            '<polygon points="12,5.6 12.7,7.4 14.5,7.4 13,8.5 13.6,10.2 12,9.2 10.4,10.2 11,8.5 9.5,7.4 11.3,7.4" '
            'fill="none" stroke="#FCDD09" stroke-width="0.7"/>'
        )
    elif c == "MD":  # Moldova
        inner = (
            '<rect x="0" y="0" width="8" height="16" fill="#0046AE"/>'
            '<rect x="8" y="0" width="8" height="16" fill="#FFD200"/>'
            '<rect x="16" y="0" width="8" height="16" fill="#CC092F"/>'
            '<circle cx="12" cy="8" r="2.1" fill="#8B5A2B"/>'
            '<circle cx="12" cy="8" r="1.1" fill="#CC092F"/>'
        )
    elif c == "PH":  # Philippines
        inner = (
            '<rect x="0" y="0" width="24" height="8" fill="#0038A8"/>'
            '<rect x="0" y="8" width="24" height="8" fill="#CE1126"/>'
            '<polygon points="0,0 10.5,8 0,16" fill="#FFFFFF"/>'
            '<circle cx="3.8" cy="8" r="1.7" fill="#FCD116"/>'
            '<circle cx="1.4" cy="2.6" r="0.6" fill="#FCD116"/>'
            '<circle cx="1.4" cy="13.4" r="0.6" fill="#FCD116"/>'
            '<circle cx="8.1" cy="8" r="0.6" fill="#FCD116"/>'
        )
    elif c == "BR":  # Brazil
        inner = (
            '<rect width="24" height="16" fill="#009B3A"/>'
            '<polygon points="12,2.1 21.2,8 12,13.9 2.8,8" fill="#FEDF00"/>'
            '<circle cx="12" cy="8" r="3.4" fill="#002776"/>'
            '<path d="M8.8,7.3 Q12,6.4 15.2,8.4" fill="none" stroke="#FFFFFF" stroke-width="0.7"/>'
        )
    else:
        inner = '<rect width="24" height="16" fill="#2A3248"/>'

    return (
        f'<svg class="flag-svg" width="{width}" height="{height}" viewBox="0 0 24 16" '
        f'xmlns="http://www.w3.org/2000/svg" aria-hidden="true">'
        f'<defs><clipPath id="{uid}"><rect width="24" height="16" rx="2.6"/></clipPath></defs>'
        f'<g clip-path="url(#{uid})">{inner}</g>'
        f'<rect x="0.35" y="0.35" width="23.3" height="15.3" rx="2.4" '
        f'fill="none" stroke="rgba(255,255,255,0.22)" stroke-width="0.7"/>'
        f"</svg>"
    )


# =============================================================================
# DETERMINISTIC COSMOS STARFIELD & CELESTIAL MOTIFS
# =============================================================================
def starfield_svg(seed: int, count: int = 165, width: int = 1080, height: int = 1350) -> str:
    """Generate a crisp multi-size starfield dust SVG layer."""
    rng = random.Random(seed)
    tints = ["#FFFFFF", "#FFFFFF", "#FFFFFF", "#D4F4FF", "#FFE8A8", "#DFC8FF"]
    parts: List[str] = []
    for _ in range(count):
        x = rng.uniform(12, width - 12)
        y = rng.uniform(12, height - 12)
        r = rng.choices([0.65, 1.0, 1.4, 1.9], weights=[48, 32, 15, 5])[0]
        op = rng.uniform(0.22, 0.85)
        col = rng.choice(tints)
        parts.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.2f}" fill="{col}" opacity="{op:.2f}"/>')

    # Add a few crisp 4-point star sparkles near outer margins
    sparkle_spots = [
        (rng.uniform(28, 120), rng.uniform(180, 420)),
        (rng.uniform(960, 1052), rng.uniform(220, 480)),
        (rng.uniform(24, 100), rng.uniform(860, 1140)),
        (rng.uniform(970, 1054), rng.uniform(860, 1120)),
        (rng.uniform(440, 640), rng.uniform(16, 46)),
    ]
    for sx, sy in sparkle_spots:
        sz = rng.uniform(6.5, 11.5)
        col = rng.choice(["#FFE599", "#C2F5FF", "#FFFFFF"])
        op = rng.uniform(0.45, 0.78)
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


def autumn_maple_leaves_svg() -> str:
    """Stylized warm autumn maple leaves vector cluster matching the SAC cover aesthetic."""
    maple_path = (
        "M0,-58 L7,-36 L22,-42 L16,-22 L38,-28 L30,-11 L48,-6 L32,8 L36,20 "
        "L15,16 L18,30 L3,24 L3,48 L-3,48 L-3,24 L-18,30 L-15,16 L-36,20 "
        "L-32,8 L-48,-6 L-30,-11 L-38,-28 L-16,-22 L-22,-42 L-7,-36 Z"
    )
    veins = (
        "M0,26 L0,-46 M0,10 L-28,-12 M0,10 L28,-12 M0,-8 L-18,-28 M0,-8 L18,-28"
    )
    return f"""
    <svg class="maple-cluster" width="330" height="126" viewBox="-165 -66 330 126"
         xmlns="http://www.w3.org/2000/svg" aria-hidden="true">
      <defs>
        <linearGradient id="leafAmber" x1="0%" y1="0%" x2="100%" y2="100%">
          <stop offset="0%" stop-color="#FFE066"/>
          <stop offset="52%" stop-color="#FF8C42"/>
          <stop offset="100%" stop-color="#D94452"/>
        </linearGradient>
        <linearGradient id="leafCoral" x1="0%" y1="0%" x2="100%" y2="100%">
          <stop offset="0%" stop-color="#FFB74D"/>
          <stop offset="55%" stop-color="#FF6B4A"/>
          <stop offset="100%" stop-color="#C83459"/>
        </linearGradient>
        <linearGradient id="leafGold" x1="0%" y1="0%" x2="100%" y2="100%">
          <stop offset="0%" stop-color="#FFF099"/>
          <stop offset="48%" stop-color="#FFA94D"/>
          <stop offset="100%" stop-color="#E8594F"/>
        </linearGradient>
        <filter id="leafGlow" x="-30%" y="-30%" width="160%" height="160%">
          <feDropShadow dx="0" dy="6" stdDeviation="9" flood-color="#FF7B54" flood-opacity="0.38"/>
        </filter>
      </defs>
      <g filter="url(#leafGlow)">
        <!-- Left tilted autumn leaf -->
        <g transform="translate(-76, 6) rotate(-32) scale(0.76)">
          <path d="{maple_path}" fill="url(#leafCoral)" stroke="#FFD180" stroke-width="1.3" stroke-opacity="0.55"/>
          <path d="{veins}" fill="none" stroke="#FFE8B0" stroke-width="1.4" stroke-opacity="0.45" stroke-linecap="round"/>
        </g>
        <!-- Right tilted autumn leaf -->
        <g transform="translate(76, 8) rotate(30) scale(0.76)">
          <path d="{maple_path}" fill="url(#leafAmber)" stroke="#FFD180" stroke-width="1.3" stroke-opacity="0.55"/>
          <path d="{veins}" fill="none" stroke="#FFE8B0" stroke-width="1.4" stroke-opacity="0.45" stroke-linecap="round"/>
        </g>
        <!-- Center hero autumn maple leaf -->
        <g transform="translate(0, -2) rotate(-3) scale(0.96)">
          <path d="{maple_path}" fill="url(#leafGold)" stroke="#FFF2B2" stroke-width="1.6" stroke-opacity="0.72"/>
          <path d="{veins}" fill="none" stroke="#FFF4C2" stroke-width="1.5" stroke-opacity="0.55" stroke-linecap="round"/>
        </g>
      </g>
      <!-- Tiny warm golden accent stars flanking leaves -->
      <path d="M-136,-18 Q-136,-10 -128,-10 Q-136,-10 -136,-2 Q-136,-10 -144,-10 Q-136,-10 -136,-18 Z" fill="#FFD166" opacity="0.88"/>
      <path d="M138,-14 Q138,-7 145,-7 Q138,-7 138,0 Q138,-7 131,-7 Q138,-7 138,-14 Z" fill="#FF92B4" opacity="0.85"/>
      <circle cx="-118" cy="24" r="2.6" fill="#FFD166" opacity="0.7"/>
      <circle cx="122" cy="26" r="2.4" fill="#35E6FF" opacity="0.65"/>
    </svg>
    """


def hand_drawn_arrow_right_svg(width: int = 86, height: int = 34, color: str = "#FFFFFF") -> str:
    """Clean hand-drawn white curved swipe arrow pointing right."""
    return (
        f'<svg class="swipe-arrow" width="{width}" height="{height}" viewBox="0 0 86 34" '
        f'xmlns="http://www.w3.org/2000/svg" aria-hidden="true">'
        f'<path d="M4,22 C24,9 52,8 78,17" fill="none" stroke="{color}" stroke-width="3.2" '
        f'stroke-linecap="round"/>'
        f'<path d="M64,8 C70,12 75,15 80,17 C74,20 69,24 64,29" fill="none" stroke="{color}" '
        f'stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round"/>'
        f"</svg>"
    )


def hand_drawn_flow_arrow_svg(width: int = 56, height: int = 28) -> str:
    """Compact curved hand-drawn white flow arrow for the Slide 5 tournament journey."""
    return (
        f'<svg class="flow-arrow" width="{width}" height="{height}" viewBox="0 0 56 28" '
        f'xmlns="http://www.w3.org/2000/svg" aria-hidden="true">'
        f'<path d="M3,17 C16,7 34,7 50,14" fill="none" stroke="#FFFFFF" stroke-width="2.6" '
        f'stroke-linecap="round" opacity="0.9"/>'
        f'<path d="M40,7 C44,10 48,12 52,14 C47,17 44,20 40,24" fill="none" stroke="#FFFFFF" '
        f'stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round" opacity="0.9"/>'
        f"</svg>"
    )


def celestial_stars_corner_svg(flip: bool = False) -> str:
    """Warm golden celestial sparkle stars for corner accents (Slides 2 & 5)."""
    transform = 'transform="scale(-1,1) translate(-120,0)"' if flip else ""
    return f"""
    <svg width="120" height="110" viewBox="0 0 120 110" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">
      <defs>
        <linearGradient id="goldStarG" x1="0%" y1="0%" x2="100%" y2="100%">
          <stop offset="0%" stop-color="#FFF5B8"/>
          <stop offset="55%" stop-color="#FFCF5C"/>
          <stop offset="100%" stop-color="#FF8C42"/>
        </linearGradient>
      </defs>
      <g {transform}>
        <path d="M74,10 Q74,34 98,34 Q74,34 74,58 Q74,34 50,34 Q74,34 74,10 Z" fill="url(#goldStarG)" opacity="0.92"/>
        <path d="M34,48 Q34,60 46,60 Q34,60 34,72 Q34,60 22,60 Q34,60 34,48 Z" fill="#FFE699" opacity="0.72"/>
        <path d="M90,68 Q90,76 98,76 Q90,76 90,84 Q90,76 82,76 Q90,76 90,68 Z" fill="#35E6FF" opacity="0.65"/>
        <circle cx="52" cy="84" r="2.6" fill="#FFCF5C" opacity="0.6"/>
      </g>
    </svg>
    """


def textured_moon_corner_svg(size: int = 165) -> str:
    """Playful subtle textured cratered Moon peeking in slide corners (Slide 3)."""
    return f"""
    <svg width="{size}" height="{size}" viewBox="0 0 180 180" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">
      <defs>
        <radialGradient id="moonSurf" cx="35%" cy="32%" r="70%">
          <stop offset="0%" stop-color="#F1F4FA"/>
          <stop offset="48%" stop-color="#C8D1E2"/>
          <stop offset="82%" stop-color="#7B87A0"/>
          <stop offset="100%" stop-color="#3E475F"/>
        </radialGradient>
        <radialGradient id="moonGlow" cx="50%" cy="50%" r="50%">
          <stop offset="68%" stop-color="#9BB8FF" stop-opacity="0.22"/>
          <stop offset="100%" stop-color="#9BB8FF" stop-opacity="0"/>
        </radialGradient>
      </defs>
      <circle cx="90" cy="90" r="88" fill="url(#moonGlow)"/>
      <circle cx="90" cy="90" r="64" fill="url(#moonSurf)" opacity="0.92"/>
      <!-- Lunar maria & craters -->
      <ellipse cx="72" cy="68" rx="16" ry="13" fill="#8B96B0" opacity="0.34" transform="rotate(-15 72 68)"/>
      <ellipse cx="108" cy="80" rx="13" ry="17" fill="#77829D" opacity="0.30" transform="rotate(12 108 80)"/>
      <circle cx="62" cy="102" r="10" fill="#6F7A95" opacity="0.28"/>
      <circle cx="98" cy="116" r="12" fill="#68738E" opacity="0.26"/>
      <circle cx="88" cy="54" r="6" fill="#9DA8C2" opacity="0.38"/>
      <circle cx="118" cy="104" r="5" fill="#5D6782" opacity="0.35"/>
      <circle cx="52" cy="82" r="4.5" fill="#9AA5BE" opacity="0.36"/>
      <circle cx="90" cy="90" r="64" fill="none" stroke="rgba(255,255,255,0.22)" stroke-width="1.2"/>
    </svg>
    """


def ringed_planet_outro_svg() -> str:
    """Signature Slide 7 dark ringed planet with luminous cyan-violet orbital rings."""
    return """
    <svg class="outro-planet-svg" width="1080" height="760" viewBox="0 0 1080 760"
         xmlns="http://www.w3.org/2000/svg" aria-hidden="true">
      <defs>
        <radialGradient id="planetHalo" cx="50%" cy="50%" r="50%">
          <stop offset="0%" stop-color="#35E6FF" stop-opacity="0.28"/>
          <stop offset="46%" stop-color="#7B5CFF" stop-opacity="0.16"/>
          <stop offset="78%" stop-color="#FF75C3" stop-opacity="0.06"/>
          <stop offset="100%" stop-color="#05060E" stop-opacity="0"/>
        </radialGradient>
        <radialGradient id="planetBody" cx="38%" cy="30%" r="72%">
          <stop offset="0%" stop-color="#1D264A"/>
          <stop offset="45%" stop-color="#0E1329"/>
          <stop offset="82%" stop-color="#070A16"/>
          <stop offset="100%" stop-color="#193A5C"/>
        </radialGradient>
        <linearGradient id="ringOuter" x1="0%" y1="0%" x2="100%" y2="0%">
          <stop offset="0%" stop-color="#35E6FF" stop-opacity="0.15"/>
          <stop offset="22%" stop-color="#35E6FF" stop-opacity="0.92"/>
          <stop offset="50%" stop-color="#B39CD0" stop-opacity="0.88"/>
          <stop offset="78%" stop-color="#FF75C3" stop-opacity="0.82"/>
          <stop offset="100%" stop-color="#35E6FF" stop-opacity="0.12"/>
        </linearGradient>
        <linearGradient id="ringInner" x1="0%" y1="0%" x2="100%" y2="0%">
          <stop offset="0%" stop-color="#7CFFB2" stop-opacity="0.1"/>
          <stop offset="30%" stop-color="#5BC0FF" stop-opacity="0.72"/>
          <stop offset="70%" stop-color="#D896FF" stop-opacity="0.72"/>
          <stop offset="100%" stop-color="#FFD166" stop-opacity="0.15"/>
        </linearGradient>
        <clipPath id="clipBackRing">
          <rect x="0" y="0" width="1080" height="380"/>
        </clipPath>
        <clipPath id="clipFrontRing">
          <rect x="0" y="380" width="1080" height="380"/>
        </clipPath>
        <filter id="ringGlow" x="-15%" y="-25%" width="130%" height="150%">
          <feGaussianBlur stdDeviation="5" result="blur"/>
          <feMerge>
            <feMergeNode in="blur"/>
            <feMergeNode in="SourceGraphic"/>
          </feMerge>
        </filter>
      </defs>

      <!-- Broad nebula halo behind planet -->
      <ellipse cx="540" cy="380" rx="480" ry="340" fill="url(#planetHalo)"/>

      <!-- Back orbital rings (behind planet sphere) -->
      <g transform="rotate(-14 540 380)">
        <g clip-path="url(#clipBackRing)" filter="url(#ringGlow)">
          <ellipse cx="540" cy="380" rx="465" ry="122" fill="none" stroke="url(#ringOuter)" stroke-width="11" opacity="0.58"/>
          <ellipse cx="540" cy="380" rx="412" ry="104" fill="none" stroke="url(#ringInner)" stroke-width="4.5" opacity="0.55"/>
          <ellipse cx="540" cy="380" rx="492" ry="132" fill="none" stroke="#35E6FF" stroke-width="1.6" stroke-dasharray="10 14" opacity="0.45"/>
        </g>
      </g>

      <!-- Dark shaded planet sphere -->
      <circle cx="540" cy="380" r="272" fill="url(#planetBody)"/>
      <!-- Atmospheric bands & rim sheen -->
      <path d="M300,305 Q540,260 780,305" fill="none" stroke="rgba(91,192,255,0.12)" stroke-width="18"/>
      <path d="M278,430 Q540,475 802,430" fill="none" stroke="rgba(179,156,208,0.10)" stroke-width="22"/>
      <circle cx="540" cy="380" r="272" fill="none" stroke="url(#ringOuter)" stroke-width="3.2" opacity="0.72"/>
      <circle cx="540" cy="380" r="264" fill="none" stroke="rgba(255,255,255,0.08)" stroke-width="1.2"/>

      <!-- Front orbital rings sweeping across the planet foreground -->
      <g transform="rotate(-14 540 380)">
        <g clip-path="url(#clipFrontRing)" filter="url(#ringGlow)">
          <ellipse cx="540" cy="380" rx="465" ry="122" fill="none" stroke="url(#ringOuter)" stroke-width="13" opacity="0.92"/>
          <ellipse cx="540" cy="380" rx="412" ry="104" fill="none" stroke="url(#ringInner)" stroke-width="5" opacity="0.82"/>
          <ellipse cx="540" cy="380" rx="492" ry="132" fill="none" stroke="#35E6FF" stroke-width="1.8" stroke-dasharray="10 14" opacity="0.55"/>
        </g>
      </g>

      <!-- Orbiting sparkling star nodes -->
      <circle cx="122" cy="482" r="5" fill="#35E6FF"/>
      <circle cx="122" cy="482" r="11" fill="#35E6FF" opacity="0.25"/>
      <circle cx="958" cy="274" r="5.5" fill="#FFD166"/>
      <circle cx="958" cy="274" r="12" fill="#FFD166" opacity="0.25"/>
      <path d="M210,162 Q210,178 226,178 Q210,178 210,194 Q210,178 194,178 Q210,178 210,162 Z" fill="#FFD166" opacity="0.88"/>
      <path d="M870,564 Q870,578 884,578 Q870,578 870,592 Q870,578 856,578 Q870,578 870,564 Z" fill="#7CFFB2" opacity="0.82"/>
    </svg>
    """
