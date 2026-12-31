"""
Visual Asset Loader & Dark-Cosmos Vector Motifs — Supernova Guide 2026 Year-in-Review
=====================================================================================
1. In-memory dark-mode optimization & base64 embedding of `assets/img/supernova_logo.png`
   and all official SAC 2026 sponsor logos from `assets/img/sponsors/` (never mutating
   any repository image file).
2. Auto-discovery & high-DPI base64 embedding of student portraits (`assets/img/interviews/`
   with fallback to `assets/img/`).
3. Base64 vector embedding of 3 real GeoGebra-faithful SVGs from `assets/img/figures/`
   for Slide 02's Visual Proof Panel.
4. Base64 embedding of the 3 live Playwright UI captures for Slide 03.
5. Crisp inline vector SVG country flags, deterministic starfield dust, minimalist
   celestial-orbit arc motif, and custom glowing rank/ambassador crests.
"""

from __future__ import annotations

import base64
import io
import math
import random
from collections import deque
from dataclasses import dataclass
from pathlib import Path
from typing import Dict, List, Optional, Tuple

from PIL import Image, ImageOps

SCRIPT_DIR = Path(__file__).resolve().parent
REPO_ROOT = SCRIPT_DIR.parent.parent
ASSETS_IMG = REPO_ROOT / "assets" / "img"
SPONSORS_DIR = ASSETS_IMG / "sponsors"
FIGURES_DIR = ASSETS_IMG / "figures"
CAPTURES_DIR = SCRIPT_DIR / "captures"


@dataclass
class ProcessedAsset:
    key: str
    filename: str
    data_uri: str
    width: int
    height: int
    notes: str = ""


# =============================================================================
# IN-MEMORY SPONSOR LOGO DARK-MODE OPTIMIZATION
# =============================================================================
def _remove_outer_white_flood(
    im: Image.Image, white_thresh: int = 238, sat_thresh: int = 18
) -> Image.Image:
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
    im = im.convert("RGBA")
    w, h = im.size
    px = im.load()
    blue_max_y = 0
    for y in range(h):
        for x in range(w):
            r, g, b, a = px[x, y]
            if a > 120 and b > r + 40 and b > 100:
                if y > blue_max_y:
                    blue_max_y = y

    split_y = min(h - 1, blue_max_y + 10)
    top = _remove_outer_white_flood(im.crop((0, 0, w, split_y)), white_thresh=236, sat_thresh=20)
    tpx = top.load()
    tw, th = top.size
    for y in range(th):
        for x in range(tw):
            r, g, b, a = tpx[x, y]
            if a > 0 and (max(r, g, b) - min(r, g, b)) < 20 and min(r, g, b) > 190:
                touches_trans = False
                for nx, ny in ((x - 1, y), (x + 1, y), (x, y - 1), (x, y + 1)):
                    if 0 <= nx < tw and 0 <= ny < th and tpx[nx, ny][3] == 0:
                        touches_trans = True
                        break
                if touches_trans:
                    tpx[x, y] = (0, 100, 157, 90)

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
            alpha = int(max(0, min(255, (250.0 - lum) / 145.0 * 255.0)))
            if alpha <= 4:
                px[x, y] = (176, 206, 255, 0)
            else:
                sheen = max(0.0, min(1.0, (lum - 65.0) / 115.0))
                nr = int(162 + sheen * 82)
                ng = int(196 + sheen * 54)
                nb = int(252 + sheen * 3)
                px[x, y] = (min(255, nr), min(255, ng), min(255, nb), alpha)
    return im


def _process_aops(im: Image.Image) -> Image.Image:
    im = im.convert("RGBA")
    w, h = im.size
    px = im.load()
    cube_split_x = int(w * 0.275)
    for y in range(h):
        for x in range(w):
            r, g, b, a = px[x, y]
            if a < 8:
                continue
            if g > b + 12 and g > 95:
                continue
            lum = 0.299 * r + 0.587 * g + 0.114 * b
            if lum < 150 and b >= r:
                if x >= cube_split_x:
                    px[x, y] = (244, 248, 255, a)
                else:
                    px[x, y] = (74, 144, 236, a)
    return im


def _process_ksp(im: Image.Image) -> Image.Image:
    im = im.convert("RGBA")
    w, h = im.size
    px = im.load()
    for y in range(h):
        for x in range(w):
            r, g, b, _ = px[x, y]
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

            if b > r + 20 and b > g + 15:
                nr = min(255, int(r * 0.65 + 95))
                ng = min(255, int(g * 0.75 + 110))
                nb = min(255, int(b * 0.85 + 95))
                px[x, y] = (nr, ng, nb, alpha)
            elif r > b + 35:
                nr = min(255, int(r * 1.08 + 14))
                ng = max(0, int(g * 0.9))
                nb = max(0, int(b * 0.9))
                px[x, y] = (nr, ng, nb, alpha)
            else:
                px[x, y] = (r, g, b, alpha)
    return im


def _process_jundroo(im: Image.Image) -> Image.Image:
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


def load_all_logos() -> Dict[str, ProcessedAsset]:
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

    result: Dict[str, ProcessedAsset] = {}
    for key, path, max_dim in specs:
        if not path.exists():
            if key == "photopills":
                continue
            raise FileNotFoundError(f"Required logo asset missing: {path}")

        im = Image.open(path).convert("RGBA")
        notes = "native alpha"
        if key == "software_bisque":
            im = _process_software_bisque(im)
            notes = "outer white removed + dark lettering lifted"
        elif key == "axilone":
            im = _process_axilone(im)
            notes = "white keyed out + ice-blue wordmark"
        elif key == "aops":
            im = _process_aops(im)
            notes = "green cube preserved + navy lifted to white"
        elif key == "ksp":
            im = _process_ksp(im)
            notes = "checkerboard removed + blue lifted"
        elif key == "jundroo":
            im = _process_jundroo(im)
            notes = "dark bg keyed to alpha"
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

        if key not in ("universe_sandbox", "photopills"):
            bbox = im.getbbox()
            if bbox:
                im = im.crop(bbox)

        im.thumbnail(max_dim, Image.Resampling.LANCZOS)
        buf = io.BytesIO()
        im.save(buf, format="PNG", optimize=True)
        b64 = base64.b64encode(buf.getvalue()).decode("ascii")
        result[key] = ProcessedAsset(
            key=key,
            filename=path.name,
            data_uri=f"data:image/png;base64,{b64}",
            width=im.width,
            height=im.height,
            notes=notes,
        )
    return result


# =============================================================================
# STUDENT PORTRAIT DISCOVERY & EMBEDDING
# =============================================================================
def _find_portrait_path(stem: str) -> Optional[Path]:
    search_dirs = [ASSETS_IMG / "interviews", ASSETS_IMG]
    exts = (".jpg", ".jpeg", ".png", ".webp")
    for d in search_dirs:
        if not d.exists():
            continue
        for ext in exts:
            cand = d / f"{stem}{ext}"
            if cand.exists():
                return cand
    return None


def load_portraits() -> Dict[str, ProcessedAsset]:
    """Scan assets/img/interviews/ (and assets/img/ fallback) for student portraits."""
    targets = [
        "asanache_david",
        "liviu_paunescu",
        "kerem_karagol",
        "barbu_mihai",
        "bertea_matei",
        "khalfani_susanto",
        "selma_hanifah",
    ]
    portraits: Dict[str, ProcessedAsset] = {}
    for stem in targets:
        path = _find_portrait_path(stem)
        if path is None:
            continue
        im = Image.open(path)
        im = ImageOps.exif_transpose(im).convert("RGB")
        im.thumbnail((840, 840), Image.Resampling.LANCZOS)
        buf = io.BytesIO()
        im.save(buf, format="JPEG", quality=92, optimize=True)
        b64 = base64.b64encode(buf.getvalue()).decode("ascii")
        portraits[stem] = ProcessedAsset(
            key=stem,
            filename=str(path.relative_to(REPO_ROOT)),
            data_uri=f"data:image/jpeg;base64,{b64}",
            width=im.width,
            height=im.height,
            notes="exif-normalized RGB JPEG",
        )
    return portraits


# =============================================================================
# REAL SVG SPECIMENS (SLIDE 02) & LIVE UI CAPTURES (SLIDE 03)
# =============================================================================
def load_specimen_svgs() -> Dict[str, ProcessedAsset]:
    """Load 3 visually striking real GeoGebra-faithful SVGs from assets/img/figures/."""
    specs = [
        (
            "spherical",
            FIGURES_DIR / "potd" / "potd_2027_01_07_desc.svg",
            "3D Celestial Sphere & Circles of Equal Altitude",
        ),
        (
            "orbital",
            FIGURES_DIR / "potd" / "potd_2027_01_04_desc.svg",
            "Eccentric Exoplanet Orbit & Transit Geometry",
        ),
        (
            "cosmology",
            FIGURES_DIR / "potd" / "potd_2027_01_10_sol.svg",
            "Five-Component FLRW Expansion H(z) & Event Horizon",
        ),
    ]
    out: Dict[str, ProcessedAsset] = {}
    for key, path, notes in specs:
        if not path.exists():
            raise FileNotFoundError(f"Specimen SVG missing: {path}")
        raw = path.read_bytes()
        b64 = base64.b64encode(raw).decode("ascii")
        out[key] = ProcessedAsset(
            key=key,
            filename=str(path.relative_to(REPO_ROOT)),
            data_uri=f"data:image/svg+xml;base64,{b64}",
            width=0,
            height=0,
            notes=notes,
        )
    return out


def load_ui_captures() -> Dict[str, ProcessedAsset]:
    """Load the 3 crisp headless Playwright UI screenshots captured in Step 0."""
    specs = [
        ("planetarium", CAPTURES_DIR / "cap_planetarium.png"),
        ("problems", CAPTURES_DIR / "cap_problems.png"),
        ("workbench", CAPTURES_DIR / "cap_workbench.png"),
    ]
    out: Dict[str, ProcessedAsset] = {}
    for key, path in specs:
        if not path.exists():
            raise FileNotFoundError(
                f"UI capture missing: {path}. Run `python3 scripts/nye_2026_showcase/capture_ui.py` first."
            )
        im = Image.open(path).convert("RGB")
        buf = io.BytesIO()
        im.save(buf, format="PNG", optimize=True)
        b64 = base64.b64encode(buf.getvalue()).decode("ascii")
        out[key] = ProcessedAsset(
            key=key,
            filename=path.name,
            data_uri=f"data:image/png;base64,{b64}",
            width=im.width,
            height=im.height,
        )
    return out


# =============================================================================
# CRISP VECTOR SVG FLAGS
# =============================================================================
def flag_svg(code: str, width: int = 26, height: int = 18) -> str:
    c = code.upper()
    uid = f"fl_{c}_{width}_{height}_{random.randint(100, 999)}"
    if c == "RO":
        inner = (
            '<rect x="0" y="0" width="8" height="16" fill="#002B7F"/>'
            '<rect x="8" y="0" width="8" height="16" fill="#FCD116"/>'
            '<rect x="16" y="0" width="8" height="16" fill="#CE1126"/>'
        )
    elif c == "TR":
        inner = (
            '<rect width="24" height="16" fill="#E30A17"/>'
            '<circle cx="10.2" cy="8" r="4.1" fill="#FFFFFF"/>'
            '<circle cx="11.3" cy="8" r="3.3" fill="#E30A17"/>'
            '<polygon points="15.8,8 17.5,8.55 16.45,7.1 16.45,8.9 17.5,7.45" fill="#FFFFFF"/>'
        )
    elif c == "ID":
        inner = (
            '<rect x="0" y="0" width="24" height="8" fill="#CE1126"/>'
            '<rect x="0" y="8" width="24" height="8" fill="#FFFFFF"/>'
        )
    elif c == "MN":
        inner = (
            '<rect x="0" y="0" width="8" height="16" fill="#DA2032"/>'
            '<rect x="8" y="0" width="8" height="16" fill="#0066B3"/>'
            '<rect x="16" y="0" width="8" height="16" fill="#DA2032"/>'
            '<circle cx="4" cy="5.6" r="1.15" fill="#FFD900"/>'
            '<rect x="2.6" y="7.2" width="2.8" height="4.8" rx="0.5" fill="#FFD900"/>'
        )
    else:
        inner = '<rect width="24" height="16" fill="#2A3248"/>'

    return (
        f'<svg class="flag-svg" width="{width}" height="{height}" viewBox="0 0 24 16" '
        f'xmlns="http://www.w3.org/2000/svg" aria-hidden="true">'
        f'<defs><clipPath id="{uid}"><rect width="24" height="16" rx="2.6"/></clipPath></defs>'
        f'<g clip-path="url(#{uid})">{inner}</g>'
        f'<rect x="0.35" y="0.35" width="23.3" height="15.3" rx="2.4" '
        f'fill="none" stroke="rgba(255,255,255,0.24)" stroke-width="0.7"/>'
        f"</svg>"
    )


# =============================================================================
# MINIMALIST DARK-COSMOS STARFIELD, ORBITAL ARCS & MEDAL CRESTS
# =============================================================================
def starfield_svg(seed: int, count: int = 165, width: int = 1080, height: int = 1350) -> str:
    rng = random.Random(seed)
    tints = ["#FFFFFF", "#FFFFFF", "#FFFFFF", "#CFF4FF", "#FFE8A8", "#DFC8FF"]
    parts: List[str] = []
    for _ in range(count):
        x = rng.uniform(14, width - 14)
        y = rng.uniform(14, height - 14)
        r = rng.choices([0.65, 1.0, 1.45, 2.0], weights=[58, 28, 11, 3])[0]
        op = rng.uniform(0.14, 0.72) if r < 1.5 else rng.uniform(0.45, 0.85)
        col = rng.choice(tints)
        parts.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.2f}" fill="{col}" opacity="{op:.2f}"/>')

    # 3 subtle 4-point star glints
    for _ in range(3):
        gx = rng.uniform(60, width - 60)
        gy = rng.uniform(60, height - 140)
        gs = rng.uniform(5.5, 9.5)
        col = rng.choice(["#FFFFFF", "#35E6FF", "#FFCF5C"])
        op = rng.uniform(0.32, 0.58)
        parts.append(
            f'<path d="M{gx:.1f} {gy - gs:.1f} Q{gx:.1f} {gy:.1f} {gx + gs:.1f} {gy:.1f} '
            f'Q{gx:.1f} {gy:.1f} {gx:.1f} {gy + gs:.1f} '
            f'Q{gx:.1f} {gy:.1f} {gx - gs:.1f} {gy:.1f} '
            f'Q{gx:.1f} {gy:.1f} {gx:.1f} {gy - gs:.1f} Z" fill="{col}" opacity="{op:.2f}"/>'
        )
    return (
        f'<svg class="starfield" width="{width}" height="{height}" '
        f'viewBox="0 0 {width} {height}" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">'
        + "".join(parts)
        + "</svg>"
    )


def cover_orbit_arc_svg() -> str:
    """Minimalist glowing celestial-orbit SVG arc for Slide 01 bottom."""
    return """
    <svg class="cover-orbit-svg" viewBox="0 0 960 190" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">
      <defs>
        <linearGradient id="orbGrad1" x1="0%" y1="50%" x2="100%" y2="50%">
          <stop offset="0%" stop-color="#35E6FF" stop-opacity="0.0"/>
          <stop offset="22%" stop-color="#35E6FF" stop-opacity="0.72"/>
          <stop offset="50%" stop-color="#FFCF5C" stop-opacity="0.92"/>
          <stop offset="78%" stop-color="#B39CD0" stop-opacity="0.68"/>
          <stop offset="100%" stop-color="#B39CD0" stop-opacity="0.0"/>
        </linearGradient>
        <linearGradient id="orbGrad2" x1="0%" y1="50%" x2="100%" y2="50%">
          <stop offset="0%" stop-color="#FFFFFF" stop-opacity="0.0"/>
          <stop offset="50%" stop-color="#35E6FF" stop-opacity="0.32"/>
          <stop offset="100%" stop-color="#FFFFFF" stop-opacity="0.0"/>
        </linearGradient>
        <radialGradient id="nodeGlowGold" cx="50%" cy="50%" r="50%">
          <stop offset="0%" stop-color="#FFEBA8" stop-opacity="1"/>
          <stop offset="40%" stop-color="#FFCF5C" stop-opacity="0.55"/>
          <stop offset="100%" stop-color="#FFCF5C" stop-opacity="0"/>
        </radialGradient>
        <radialGradient id="nodeGlowCyan" cx="50%" cy="50%" r="50%">
          <stop offset="0%" stop-color="#C8FAFF" stop-opacity="1"/>
          <stop offset="45%" stop-color="#35E6FF" stop-opacity="0.5"/>
          <stop offset="100%" stop-color="#35E6FF" stop-opacity="0"/>
        </radialGradient>
      </defs>
      <!-- Outer dashed ecliptic arc -->
      <path d="M 35 162 Q 480 -12 925 162" fill="none" stroke="url(#orbGrad2)" stroke-width="1.4" stroke-dasharray="5 7"/>
      <!-- Primary luminous celestial arc -->
      <path d="M 65 174 Q 480 24 895 174" fill="none" stroke="url(#orbGrad1)" stroke-width="2.6"/>
      <!-- Subtle inclined orbital ellipse -->
      <ellipse cx="480" cy="112" rx="340" ry="52" transform="rotate(-4.5 480 112)"
               fill="none" stroke="rgba(255,255,255,0.12)" stroke-width="1.1"/>
      <!-- Meridian ticks along primary arc -->
      <line x1="480" y1="86" x2="480" y2="112" stroke="rgba(255,207,92,0.45)" stroke-width="1.2"/>
      <!-- Glowing orbital nodes -->
      <circle cx="242" cy="121" r="18" fill="url(#nodeGlowCyan)"/>
      <circle cx="242" cy="121" r="4.5" fill="#E8FDFF"/>
      <circle cx="480" cy="99" r="26" fill="url(#nodeGlowGold)"/>
      <circle cx="480" cy="99" r="6.2" fill="#FFF7D6"/>
      <circle cx="718" cy="121" r="15" fill="url(#nodeGlowCyan)"/>
      <circle cx="718" cy="121" r="3.8" fill="#E2D6FF"/>
      <!-- Epoch coordinate labels -->
      <text x="242" y="152" fill="rgba(53,230,255,0.72)" font-family="'Space Mono', monospace" font-size="11.5" text-anchor="middle" letter-spacing="1.4">OCT 19, 2026</text>
      <text x="480" y="140" fill="rgba(255,207,92,0.85)" font-family="'Space Mono', monospace" font-size="11.5" text-anchor="middle" letter-spacing="1.4">DEC 31, 2026</text>
      <text x="718" y="152" fill="rgba(179,156,208,0.78)" font-family="'Space Mono', monospace" font-size="11.5" text-anchor="middle" letter-spacing="1.4">2027 ORBIT →</text>
    </svg>
    """


def story_cosmos_arc_svg() -> str:
    """Refined horizon glow arc for the bottom of the 9:16 Instagram Story."""
    return """
    <svg class="story-arc-svg" viewBox="0 0 1080 340" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">
      <defs>
        <radialGradient id="stHorGlow" cx="50%" cy="100%" r="72%">
          <stop offset="0%" stop-color="#35E6FF" stop-opacity="0.22"/>
          <stop offset="50%" stop-color="#B39CD0" stop-opacity="0.09"/>
          <stop offset="100%" stop-color="#0A0A0C" stop-opacity="0"/>
        </radialGradient>
        <linearGradient id="stArcStroke" x1="0%" y1="50%" x2="100%" y2="50%">
          <stop offset="0%" stop-color="#35E6FF" stop-opacity="0"/>
          <stop offset="25%" stop-color="#35E6FF" stop-opacity="0.65"/>
          <stop offset="50%" stop-color="#FFCF5C" stop-opacity="0.88"/>
          <stop offset="75%" stop-color="#FF75C3" stop-opacity="0.60"/>
          <stop offset="100%" stop-color="#B39CD0" stop-opacity="0"/>
        </linearGradient>
      </defs>
      <rect width="1080" height="340" fill="url(#stHorGlow)"/>
      <path d="M -40 278 Q 540 94 1120 278" fill="none" stroke="url(#stArcStroke)" stroke-width="2.4"/>
      <path d="M 40 302 Q 540 140 1040 302" fill="none" stroke="rgba(255,255,255,0.12)" stroke-width="1.2" stroke-dasharray="5 8"/>
      <circle cx="540" cy="186" r="5.5" fill="#FFF3C4"/>
      <circle cx="540" cy="186" r="18" fill="rgba(255,207,92,0.28)"/>
    </svg>
    """


def medal_crest_svg(rank_text: str, sub_label: str, accent: str, glow: str) -> str:
    """High-status editorial rank/ambassador orbital crest for text-only spotlight headers."""
    uid = f"crest_{abs(hash((rank_text, sub_label, accent))) % 99999}"
    sub_fs = "9.5" if len(sub_label) > 7 else "11.5"
    sub_ls = "0.9" if len(sub_label) > 7 else "1.6"
    return f"""
    <svg class="crest-svg" width="136" height="136" viewBox="0 0 136 136" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">
      <defs>
        <radialGradient id="{uid}_bg" cx="50%" cy="38%" r="65%">
          <stop offset="0%" stop-color="{accent}" stop-opacity="0.24"/>
          <stop offset="72%" stop-color="#141724" stop-opacity="0.96"/>
          <stop offset="100%" stop-color="#0C0E17" stop-opacity="0.98"/>
        </radialGradient>
        <linearGradient id="{uid}_ring" x1="0%" y1="0%" x2="100%" y2="100%">
          <stop offset="0%" stop-color="{accent}" stop-opacity="0.95"/>
          <stop offset="50%" stop-color="#FFFFFF" stop-opacity="0.45"/>
          <stop offset="100%" stop-color="{glow}" stop-opacity="0.85"/>
        </linearGradient>
      </defs>
      <!-- Outer orbital reticle -->
      <circle cx="68" cy="68" r="63" fill="none" stroke="{accent}" stroke-opacity="0.24" stroke-width="1.2" stroke-dasharray="4 5"/>
      <ellipse cx="68" cy="68" rx="60" ry="24" transform="rotate(-24 68 68)" fill="none" stroke="{accent}" stroke-opacity="0.30" stroke-width="1.2"/>
      <!-- Main disc -->
      <circle cx="68" cy="68" r="53" fill="url(#{uid}_bg)" stroke="url(#{uid}_ring)" stroke-width="2.2"/>
      <circle cx="68" cy="68" r="46" fill="none" stroke="rgba(255,255,255,0.10)" stroke-width="1"/>
      <!-- Orbiting glint dot -->
      <circle cx="114" cy="48" r="4" fill="{accent}"/>
      <circle cx="114" cy="48" r="9" fill="{accent}" fill-opacity="0.28"/>
      <!-- Rank text -->
      <text x="68" y="72" fill="#FFFFFF" font-family="'Bricolage Grotesque', sans-serif" font-weight="800" font-size="36" text-anchor="middle" letter-spacing="-0.5">{rank_text}</text>
      <text x="68" y="94" fill="{accent}" font-family="'Space Mono', monospace" font-weight="700" font-size="{sub_fs}" text-anchor="middle" letter-spacing="{sub_ls}">{sub_label}</text>
    </svg>
    """
