#!/usr/bin/env python3
"""
GeoGebra-Faithful Astronomical Vector Figure Engine (scripts/figures/ggb_engine.py).

Generates crisp, lightweight, self-contained SVG diagrams matching the exact visual
grammar of the existing hand-made GeoGebra Classic figures in assets/img/USAAAO_*.

Supports:
  - Themes:
      * "ggb_match" (default): pure white #FFFFFF canvas + measured GeoGebra palette
      * "observatory_dark": #11131A deep-space canvas + Supernova neon-academic palette
  - Core GeoGebra primitives:
      point, segment, line, vector, dashed, dotted, circle, ellipse, arc,
      angle_arc, right_angle, polygon, polyline, body, label, formula_fraction,
      formula_sqrt, legend
  - Domain modules:
      * Sphere3D     (exact 3D -> 2D orthographic projection with front/back visibility split)
      * Orbit2D      (exact Keplerian conics with true focus c = a*e, tangents, sectors)
      * Optics2D     (exact thin-lens / mirror principal ray tracing & focal planes)
      * Plot2D       (exact numpy-computed quantitative plots with gridlines, ticks, shading)
      * Relativity2D (light cones, wavefronts, parallax triangles, spacetime geometry)
  - Optional .ggb ZIP/XML style extractor (parse_ggb_style).
"""

from __future__ import annotations

import math
import re
import xml.etree.ElementTree as ET
import zipfile
from dataclasses import dataclass
from html import escape as xml_escape
from pathlib import Path
from typing import Iterable, Sequence

import numpy as np

# ---------------------------------------------------------------------------
# Themes & Typography
# ---------------------------------------------------------------------------

FONT_SANS = "'Helvetica Neue', 'Liberation Sans', 'DejaVu Sans', Arial, sans-serif"
FONT_MATH = "'STIX Two Math', 'Latin Modern Math', 'Cambria Math', 'Liberation Serif', 'DejaVu Serif', 'Times New Roman', Georgia, serif"

THEMES: dict[str, dict[str, str]] = {
    "ggb_match": {
        "bg": "#FFFFFF",
        "ink": "#2E2E2E",
        "black": "#151515",
        "muted": "#7A7A7A",
        "grid_major": "#DCDCDC",
        "grid_minor": "#EFEFEF",
        "plane_fill": "#BDBDBD",
        "plane_stroke": "#2E2E2E",
        "right_angle_fill": "#DCDCDC",
        "red": "#C63636",
        "crimson": "#A00018",
        "blue": "#1D63B8",
        "sky": "#3B7DD8",
        "teal": "#2E7D6B",
        "green": "#1B9E29",
        "green_fill": "#5CE068",
        "gold": "#D9A300",
        "amber": "#B07800",
        "gold_fill": "#FFE066",
        "purple": "#8E3EC4",
        "rust": "#B55012",
        "card_fill": "#F8F9FB",
        "card_stroke": "#D5DAE2",
    },
    "observatory_dark": {
        "bg": "#11131A",
        "ink": "#E8ECF5",
        "black": "#F4F7FF",
        "muted": "#8A95AE",
        "grid_major": "#262C3D",
        "grid_minor": "#1A1F2E",
        "plane_fill": "#2C354C",
        "plane_stroke": "#9FB0D0",
        "right_angle_fill": "#2E3850",
        "red": "#FF6B6B",
        "crimson": "#FF5C77",
        "blue": "#35E6FF",
        "sky": "#60B6FF",
        "teal": "#2BE38A",
        "green": "#2BE38A",
        "green_fill": "#2BE38A",
        "gold": "#FFCF5C",
        "amber": "#FFCF5C",
        "gold_fill": "#FFCF5C",
        "purple": "#B39CD0",
        "rust": "#FFA94D",
        "card_fill": "#171B26",
        "card_stroke": "#2E364D",
    },
}

GREEK_MAP: dict[str, str] = {
    "alpha": "α", "beta": "β", "gamma": "γ", "delta": "δ", "epsilon": "ε",
    "varepsilon": "ε", "zeta": "ζ", "eta": "η", "theta": "θ", "vartheta": "ϑ",
    "iota": "ι", "kappa": "κ", "lambda": "λ", "mu": "μ", "nu": "ν", "xi": "ξ",
    "pi": "π", "rho": "ρ", "sigma": "σ", "tau": "τ", "upsilon": "υ", "phi": "φ",
    "varphi": "φ", "chi": "χ", "psi": "ψ", "omega": "ω",
    "Gamma": "Γ", "Delta": "Δ", "Theta": "Θ", "Lambda": "Λ", "Xi": "Ξ",
    "Pi": "Π", "Sigma": "Σ", "Upsilon": "Υ", "Phi": "Φ", "Psi": "Ψ", "Omega": "Ω",
    "odot": "⊙", "oplus": "⊕", "infty": "∞", "approx": "≈", "sim": "∼", "simeq": "≃",
    "equiv": "≡", "le": "≤", "leq": "≤", "ge": "≥", "geq": "≥", "neq": "≠", "ne": "≠",
    "ll": "≪", "gg": "≫", "int": "∫", "sum": "∑",
    "pm": "±", "mp": "∓", "times": "×", "cdot": "·", "circ": "°", "deg": "°",
    "to": "→", "rightarrow": "→", "leftarrow": "←", "leftrightarrow": "↔",
    "implies": "⇒", "propto": "∝", "partial": "∂",
    "nabla": "∇", "ell": "ℓ", "hbar": "ℏ", "langle": "⟨", "rangle": "⟩",
    "in": "∈", "perp": "⊥", "parallel": "∥", "angle": "∠", "star": "★",
    "varpi": "ϖ", "ast": "∗", "bullet": "•",
}

_DOT_PRECOMPOSED = {"M": "Ṁ", "m": "ṁ", "R": "Ṙ", "r": "ṙ", "x": "ẋ", "X": "Ẋ", "E": "Ė", "e": "ė", "A": "Ȧ", "a": "ȧ"}


def parse_ggb_style(ggb_path: Path) -> dict:
    """Unzip a GeoGebra .ggb file and parse geogebra.xml palette/stroke defaults."""
    info: dict = {"colors": [], "line_thickness": [], "point_sizes": []}
    with zipfile.ZipFile(ggb_path, "r") as zf:
        if "geogebra.xml" not in zf.namelist():
            return info
        root = ET.fromstring(zf.read("geogebra.xml"))
    for elem in root.findall(".//element"):
        oc = elem.find("objColor")
        if oc is not None and all(k in oc.attrib for k in ("r", "g", "b")):
            r, g, b = int(oc.attrib["r"]), int(oc.attrib["g"]), int(oc.attrib["b"])
            info["colors"].append(f"#{r:02X}{g:02X}{b:02X}")
        ls = elem.find("lineStyle")
        if ls is not None and "thickness" in ls.attrib:
            info["line_thickness"].append(int(ls.attrib["thickness"]))
        ps = elem.find("pointSize")
        if ps is not None and "val" in ps.attrib:
            info["point_sizes"].append(int(ps.attrib["val"]))
    return info


def _fmt(v: float) -> str:
    """Compact coordinate formatter keeping SVGs light (3-20 KB)."""
    if abs(v) < 1e-6:
        return "0"
    s = f"{v:.2f}".rstrip("0").rstrip(".")
    return "0" if s == "-0" else s


TEX_OPERATORS = (
    "arcsin", "arccos", "arctan", "sinh", "cosh", "tanh",
    "sin", "cos", "tan", "cot", "sec", "csc",
    "ln", "log", "exp", "det", "min", "max", "lim", "erf", "sgn", "Tr",
)


def replace_tex_symbols(s: str) -> str:
    """Replace \\alpha, \\odot, \\dot{M}, spacing commands, etc. with clean Unicode math characters."""
    s = s.replace(r"\,", "\u2009").replace(r"\;", " ").replace(r"\:", "\u2009").replace(r"\!", "")
    s = s.replace(r"\quad", "  ").replace(r"\qquad", "   ")
    s = re.sub(r"\\dot\{([A-Za-z])\}", lambda m: _DOT_PRECOMPOSED.get(m.group(1), m.group(1) + "\u0307"), s)
    s = re.sub(r"\\ddot\{([A-Za-z])\}", lambda m: m.group(1) + "\u0308", s)
    s = re.sub(r"\\bar\{([A-Za-z])\}", lambda m: m.group(1) + "\u0304", s)
    s = re.sub(r"\\tilde\{([A-Za-z])\}", lambda m: m.group(1) + "\u0303", s)
    def _sub(m: re.Match) -> str:
        cmd = m.group(1)
        return GREEK_MAP.get(cmd, m.group(0))
    return re.sub(r"\\([A-Za-z]+)", _sub, s)


def _math_to_tspans(text: str, base_size: float) -> tuple[str, str]:
    """
    Convert lightweight TeX-like inline math string into SVG <tspan> markup.
    Supports:
      - Greek commands (\\alpha, \\Delta, \\odot, \\omega, ...)
      - Upright operators (\\sin, \\cos, \\tan, \\ln, \\log, \\det, ...)
      - Inline \\sqrt{...} -> √(...)
      - Subscripts: x_0, r_{min}, v_{c1}
      - Superscripts: R^3, 10^{-4}, ^\\circ
      - Upright text: \\mathrm{...}, \\text{...}, \\operatorname{...}
    Returns (svg_inner_markup, plain_text_for_bbox).
    """
    work = text
    work = re.sub(r"\\(?:mathrm|text|operatorname)\{([^}]*)\}", lambda m: f"\x01R{m.group(1)}\x02", work)
    # Upright trig/log/algebra operators
    op_pat = r"\\(" + "|".join(TEX_OPERATORS) + r")(?![A-Za-z])"
    work = re.sub(op_pat, lambda m: f"\x01R{m.group(1)}\x02", work)
    # Inline \sqrt{...} (handles one level of nested braces)
    def _rep_sqrt(m: re.Match) -> str:
        inner = m.group(1)
        return f"√({inner})" if any(ch in inner for ch in "+- ") else f"√{inner}"
    work = re.sub(r"\\sqrt\{((?:[^{}]|\{[^{}]*\})*)\}", _rep_sqrt, work)
    # Inline \vec{x} / \hat{x} inside longer equations (Unicode combining arrow/hat)
    work = re.sub(r"\\vec\{([A-Za-z])\}", lambda m: m.group(1) + "\u20d7", work)
    work = re.sub(r"\\hat\{([A-Za-z])\}", lambda m: m.group(1) + "\u0302", work)
    work = replace_tex_symbols(work)

    sub_size = base_size * 0.72
    out: list[str] = []
    plain: list[str] = []
    i = 0
    n = len(work)

    def read_group(idx: int) -> tuple[str, int]:
        if idx >= n:
            return "", idx
        if work[idx] == "{":
            depth = 1
            j = idx + 1
            while j < n and depth > 0:
                if work[j] == "{":
                    depth += 1
                elif work[j] == "}":
                    depth -= 1
                j += 1
            return work[idx + 1 : j - 1], j
        if work[idx] == "\x01":
            end = work.find("\x02", idx)
            if end != -1:
                return work[idx + 2 : end], end + 1
        return work[idx], idx + 1

    upright_chars = r"[0-9=+\-×·/()\[\]|,.;:<>≤≥≪≫≈∼≃≡±∓°∞⊙⊕→←↔⇒%√∫∑]"
    while i < n:
        ch = work[i]
        if ch == "\x01" and i + 1 < n and work[i + 1] == "R":
            end = work.find("\x02", i)
            seg = work[i + 2 : end] if end != -1 else work[i + 2 :]
            i = (end + 1) if end != -1 else n
            out.append(f'<tspan font-style="normal">{xml_escape(seg)}</tspan>')
            plain.append(seg)
            continue
        if ch in ("_", "^"):
            grp, i = read_group(i + 1)
            grp_clean = grp.replace("\x01R", "").replace("\x02", "")
            dy = base_size * (0.28 if ch == "_" else -0.38)
            reset_dy = -dy
            is_upright = bool(re.fullmatch(r"[0-9+\-°∗*·∞⊙⊕,.\s]+", grp_clean)) or (len(grp_clean) >= 3 and grp_clean.isalpha())
            style_attr = ' font-style="normal"' if is_upright else ""
            out.append(f'<tspan font-size="{_fmt(sub_size)}" dy="{_fmt(dy)}"{style_attr}>{xml_escape(grp_clean)}</tspan><tspan dy="{_fmt(reset_dy)}" font-size="{_fmt(base_size)}">&#8203;</tspan>')
            plain.append(grp_clean)
            continue
        if re.match(upright_chars, ch):
            j = i + 1
            while j < n and re.match(upright_chars, work[j]):
                j += 1
            seg = work[i:j]
            out.append(f'<tspan font-style="normal">{xml_escape(seg)}</tspan>')
            plain.append(seg)
            i = j
            continue
        j = i + 1
        while j < n and work[j] not in ("_", "^", "\x01") and not re.match(upright_chars, work[j]):
            j += 1
        seg = work[i:j]
        out.append(xml_escape(seg))
        plain.append(seg)
        i = j

    return "".join(out), "".join(plain)


@dataclass
class BBox:
    x0: float
    y0: float
    x1: float
    y1: float

    def intersects(self, other: "BBox", pad: float = 2.0) -> bool:
        return not (
            self.x1 + pad <= other.x0
            or other.x1 + pad <= self.x0
            or self.y1 + pad <= other.y0
            or other.y1 + pad <= self.y0
        )


class GGBCanvas:
    """Core GeoGebra-faithful SVG canvas with automatic arrow markers and label collision avoidance."""

    def __init__(
        self,
        width: float = 960,
        height: float = 560,
        theme: str = "ggb_match",
        margin: float = 16.0,
        title: str = "",
    ) -> None:
        if theme not in THEMES:
            raise ValueError(f"Unknown theme {theme!r}; expected one of {list(THEMES)}")
        self.width = float(width)
        self.height = float(height)
        self.theme_name = theme
        self.palette = dict(THEMES[theme])
        self.margin = float(margin)
        self.title = title

        self._defs: list[str] = []
        self._layers: dict[str, list[str]] = {
            "bg": [],
            "grid": [],
            "fills": [],
            "back": [],
            "main": [],
            "vectors": [],
            "points": [],
            "labels": [],
        }
        self._markers: dict[tuple[str, str], str] = {}
        self._clip_counter = 0
        self._label_boxes: list[BBox] = []
        self._point_boxes: list[BBox] = []

        # Solid canvas background
        self._layers["bg"].append(
            f'<rect x="0" y="0" width="{_fmt(self.width)}" height="{_fmt(self.height)}" fill="{self.palette["bg"]}"/>'
        )

    def color(self, c: str) -> str:
        """Resolve semantic color token or pass through hex/rgb/none."""
        return self.palette.get(c, c)

    def add_clip_rect(self, x: float, y: float, w: float, h: float) -> str:
        self._clip_counter += 1
        cid = f"clip_{self._clip_counter}"
        self._defs.append(
            f'<clipPath id="{cid}"><rect x="{_fmt(x)}" y="{_fmt(y)}" width="{_fmt(w)}" height="{_fmt(h)}"/></clipPath>'
        )
        return cid

    def _get_arrow_marker(self, color_hex: str, size: str = "std") -> str:
        key = (color_hex, size)
        if key in self._markers:
            return self._markers[key]
        mid = f"arr_{size}_{len(self._markers)}"
        if size == "small":
            # Compact angle-arc arrowhead (GeoGebra angle arrow)
            self._defs.append(
                f'<marker id="{mid}" viewBox="0 0 10 8" refX="8.5" refY="4" '
                f'markerWidth="7" markerHeight="5.5" orient="auto-start-reverse" markerUnits="userSpaceOnUse">'
                f'<path d="M 0.5 1 L 9 4 L 0.5 7 L 2.2 4 Z" fill="{color_hex}"/></marker>'
            )
        else:
            # Slender swept GeoGebra Classic vector arrowhead (11.2 x 6.8 px)
            self._defs.append(
                f'<marker id="{mid}" viewBox="0 0 14 9" refX="12.4" refY="4.5" '
                f'markerWidth="11.2" markerHeight="6.8" orient="auto-start-reverse" markerUnits="userSpaceOnUse">'
                f'<path d="M 0.5 1.0 L 13.3 4.5 L 0.5 8.0 L 2.7 4.5 Z" fill="{color_hex}"/></marker>'
            )
        self._markers[key] = mid
        return mid

    def _estimate_text_bbox(self, x: float, y: float, plain: str, size: float, anchor: str) -> BBox:
        # Conservative character-width estimate matching serif/sans rendering in Chromium
        w = max(size * 0.65, len(plain) * size * 0.57)
        h = size * 1.12
        if anchor == "middle":
            x0, x1 = x - w / 2.0, x + w / 2.0
        elif anchor == "end":
            x0, x1 = x - w, x
        else:
            x0, x1 = x, x + w
        y0 = y - h * 0.78
        y1 = y + h * 0.24
        return BBox(x0, y0, x1, y1)

    def _clamp_inside(self, x: float, y: float, plain: str, size: float, anchor: str) -> tuple[float, float]:
        bb = self._estimate_text_bbox(x, y, plain, size, anchor)
        dx, dy = 0.0, 0.0
        if bb.x0 < self.margin:
            dx = self.margin - bb.x0
        elif bb.x1 > self.width - self.margin:
            dx = (self.width - self.margin) - bb.x1
        if bb.y0 < self.margin:
            dy = self.margin - bb.y0
        elif bb.y1 > self.height - self.margin:
            dy = (self.height - self.margin) - bb.y1
        return x + dx, y + dy

    def _find_clear_position(
        self,
        ax: float,
        ay: float,
        plain: str,
        size: float,
        preferred_offset: tuple[float, float] | None = None,
        anchor: str | None = None,
        dist: float = 12.0,
    ) -> tuple[float, float, str]:
        candidates: list[tuple[float, float, str]] = []
        if preferred_offset is not None:
            ox, oy = preferred_offset
            anc = anchor or ("start" if ox > 2 else ("end" if ox < -2 else "middle"))
            candidates.append((ax + ox, ay + oy, anc))
        # 8 compass fallbacks around anchor point
        d = dist
        candidates.extend([
            (ax + d, ay - d * 0.55, "start"),
            (ax + d, ay + d * 0.85, "start"),
            (ax - d, ay - d * 0.55, "end"),
            (ax - d, ay + d * 0.85, "end"),
            (ax, ay - d * 1.15, "middle"),
            (ax, ay + d * 1.45, "middle"),
            (ax + d * 1.5, ay + 4.0, "start"),
            (ax - d * 1.5, ay + 4.0, "end"),
        ])
        best = candidates[0]
        best_penalty = 1e9
        for cx, cy, anc in candidates:
            cx, cy = self._clamp_inside(cx, cy, plain, size, anc)
            bb = self._estimate_text_bbox(cx, cy, plain, size, anc)
            pen = 0.0
            for ob in self._label_boxes:
                if bb.intersects(ob, pad=3.0):
                    pen += 100.0
            for pb in self._point_boxes:
                if bb.intersects(pb, pad=2.0):
                    pen += 40.0
            if pen == 0.0:
                return cx, cy, anc
            if pen < best_penalty:
                best_penalty = pen
                best = (cx, cy, anc)
        return best

    # ------------------------------------------------------------------
    # Core GeoGebra Primitives
    # ------------------------------------------------------------------

    def segment(
        self,
        p1: tuple[float, float],
        p2: tuple[float, float],
        color: str = "ink",
        width: float = 2.0,
        dash: str | None = None,
        opacity: float = 1.0,
        layer: str = "main",
        clip_id: str | None = None,
    ) -> None:
        c = self.color(color)
        attrs = [
            f'x1="{_fmt(p1[0])}"', f'y1="{_fmt(p1[1])}"',
            f'x2="{_fmt(p2[0])}"', f'y2="{_fmt(p2[1])}"',
            f'stroke="{c}"', f'stroke-width="{_fmt(width)}"',
            'stroke-linecap="round"',
        ]
        if dash:
            attrs.append(f'stroke-dasharray="{dash}"')
        if opacity < 0.999:
            attrs.append(f'stroke-opacity="{_fmt(opacity)}"')
        if clip_id:
            attrs.append(f'clip-path="url(#{clip_id})"')
        self._layers[layer].append(f"<line {' '.join(attrs)}/>")

    def dashed(self, p1: tuple[float, float], p2: tuple[float, float], color: str = "muted", width: float = 1.7, dash: str = "7,5", opacity: float = 1.0, layer: str = "main") -> None:
        self.segment(p1, p2, color=color, width=width, dash=dash, opacity=opacity, layer=layer)

    def dotted(self, p1: tuple[float, float], p2: tuple[float, float], color: str = "muted", width: float = 1.9, dash: str = "2.2,3.8", opacity: float = 1.0, layer: str = "main") -> None:
        self.segment(p1, p2, color=color, width=width, dash=dash, opacity=opacity, layer=layer)

    def line(
        self,
        p1: tuple[float, float],
        p2: tuple[float, float],
        color: str = "muted",
        width: float = 1.5,
        dash: str | None = "7,5",
        extend: float = 1.0,
        layer: str = "back",
    ) -> None:
        dx, dy = p2[0] - p1[0], p2[1] - p1[1]
        a = (p1[0] - extend * dx, p1[1] - extend * dy)
        b = (p2[0] + extend * dx, p2[1] + extend * dy)
        self.segment(a, b, color=color, width=width, dash=dash, layer=layer)

    def vector(
        self,
        p1: tuple[float, float],
        p2: tuple[float, float],
        color: str = "ink",
        width: float = 2.2,
        label: str | None = None,
        label_pos: float = 0.55,
        label_offset: tuple[float, float] | None = None,
        label_side: float = 15.0,
        math_label: bool = True,
        label_size: float = 15.5,
        dash: str | None = None,
        double_arrow: bool = False,
        layer: str = "vectors",
    ) -> None:
        c = self.color(color)
        dx, dy = p2[0] - p1[0], p2[1] - p1[1]
        L = math.hypot(dx, dy)
        if L < 1e-4:
            return
        ux, uy = dx / L, dy / L
        # Shorten shaft slightly so arrowhead tip sits cleanly at p2
        trim = min(2.0, L * 0.15)
        x2_end, y2_end = p2[0] - ux * trim, p2[1] - uy * trim
        x1_start, y1_start = (p1[0] + ux * trim, p1[1] + uy * trim) if double_arrow else p1
        mid = self._get_arrow_marker(c, "std")
        attrs = [
            f'x1="{_fmt(x1_start)}"', f'y1="{_fmt(y1_start)}"',
            f'x2="{_fmt(x2_end)}"', f'y2="{_fmt(y2_end)}"',
            f'stroke="{c}"', f'stroke-width="{_fmt(width)}"',
            'stroke-linecap="round"',
            f'marker-end="url(#{mid})"',
        ]
        if double_arrow:
            attrs.append(f'marker-start="url(#{mid})"')
        if dash:
            attrs.append(f'stroke-dasharray="{dash}"')
        self._layers[layer].append(f"<line {' '.join(attrs)}/>")

        if label:
            mx = p1[0] + dx * label_pos
            my = p1[1] + dy * label_pos
            if label_offset is not None:
                lx, ly = mx + label_offset[0], my + label_offset[1]
                anc = "start" if label_offset[0] > 2 else ("end" if label_offset[0] < -2 else "middle")
            else:
                # Normal to vector pointing "left" of direction
                nx, ny = -uy, ux
                lx, ly = mx + nx * label_side, my + ny * label_side + 4.0
                anc = "middle"
            self.label(lx, ly, label, color=c, size=label_size, math=math_label, anchor=anc, halo=True, avoid_collisions=True)

    def circle(
        self,
        cx: float,
        cy: float,
        r: float,
        stroke: str = "ink",
        fill: str = "none",
        width: float = 2.2,
        dash: str | None = None,
        fill_opacity: float = 1.0,
        stroke_opacity: float = 1.0,
        layer: str = "main",
        clip_id: str | None = None,
    ) -> None:
        st = self.color(stroke) if stroke != "none" else "none"
        fl = self.color(fill) if fill != "none" else "none"
        attrs = [f'cx="{_fmt(cx)}"', f'cy="{_fmt(cy)}"', f'r="{_fmt(r)}"', f'fill="{fl}"', f'stroke="{st}"']
        if st != "none":
            attrs.append(f'stroke-width="{_fmt(width)}"')
            attrs.append('stroke-linecap="round"')
        if dash:
            attrs.append(f'stroke-dasharray="{dash}"')
        if fl != "none" and fill_opacity < 0.999:
            attrs.append(f'fill-opacity="{_fmt(fill_opacity)}"')
        if st != "none" and stroke_opacity < 0.999:
            attrs.append(f'stroke-opacity="{_fmt(stroke_opacity)}"')
        if clip_id:
            attrs.append(f'clip-path="url(#{clip_id})"')
        self._layers[layer].append(f"<circle {' '.join(attrs)}/>")

    def ellipse(
        self,
        cx: float,
        cy: float,
        rx: float,
        ry: float,
        angle_deg: float = 0.0,
        stroke: str = "ink",
        fill: str = "none",
        width: float = 2.2,
        dash: str | None = None,
        fill_opacity: float = 1.0,
        stroke_opacity: float = 1.0,
        layer: str = "main",
    ) -> None:
        st = self.color(stroke) if stroke != "none" else "none"
        fl = self.color(fill) if fill != "none" else "none"
        attrs = [f'cx="{_fmt(cx)}"', f'cy="{_fmt(cy)}"', f'rx="{_fmt(rx)}"', f'ry="{_fmt(ry)}"', f'fill="{fl}"', f'stroke="{st}"']
        if st != "none":
            attrs.append(f'stroke-width="{_fmt(width)}"')
            attrs.append('stroke-linecap="round"')
        if dash:
            attrs.append(f'stroke-dasharray="{dash}"')
        if fl != "none" and fill_opacity < 0.999:
            attrs.append(f'fill-opacity="{_fmt(fill_opacity)}"')
        if st != "none" and stroke_opacity < 0.999:
            attrs.append(f'stroke-opacity="{_fmt(stroke_opacity)}"')
        if abs(angle_deg) > 1e-4:
            attrs.append(f'transform="rotate({_fmt(angle_deg)} {_fmt(cx)} {_fmt(cy)})"')
        self._layers[layer].append(f"<ellipse {' '.join(attrs)}/>")

    def polyline(
        self,
        pts: Sequence[tuple[float, float]],
        stroke: str = "ink",
        width: float = 2.2,
        dash: str | None = None,
        opacity: float = 1.0,
        closed: bool = False,
        fill: str = "none",
        fill_opacity: float = 1.0,
        layer: str = "main",
        clip_id: str | None = None,
        arrow_end: bool = False,
    ) -> None:
        if len(pts) < 2:
            return
        st = self.color(stroke) if stroke != "none" else "none"
        fl = self.color(fill) if fill != "none" else "none"
        d_parts = [f"M {_fmt(pts[0][0])} {_fmt(pts[0][1])}"]
        for x, y in pts[1:]:
            d_parts.append(f"L {_fmt(x)} {_fmt(y)}")
        if closed:
            d_parts.append("Z")
        attrs = [f'd="{" ".join(d_parts)}"', f'fill="{fl}"', f'stroke="{st}"']
        if st != "none":
            attrs.append(f'stroke-width="{_fmt(width)}"')
            attrs.append('stroke-linecap="round" stroke-linejoin="round"')
        if dash:
            attrs.append(f'stroke-dasharray="{dash}"')
        if fl != "none" and fill_opacity < 0.999:
            attrs.append(f'fill-opacity="{_fmt(fill_opacity)}"')
        if st != "none" and opacity < 0.999:
            attrs.append(f'stroke-opacity="{_fmt(opacity)}"')
        if clip_id:
            attrs.append(f'clip-path="url(#{clip_id})"')
        if arrow_end and st != "none":
            mid = self._get_arrow_marker(st, "std")
            attrs.append(f'marker-end="url(#{mid})"')
        self._layers[layer].append(f"<path {' '.join(attrs)}/>")

    def polygon(
        self,
        pts: Sequence[tuple[float, float]],
        stroke: str = "ink",
        fill: str = "blue",
        fill_opacity: float = 0.16,
        width: float = 1.8,
        dash: str | None = None,
        layer: str = "fills",
        clip_id: str | None = None,
    ) -> None:
        self.polyline(pts, stroke=stroke, width=width, dash=dash, closed=True, fill=fill, fill_opacity=fill_opacity, layer=layer, clip_id=clip_id)

    def arc(
        self,
        cx: float,
        cy: float,
        r: float,
        start_deg: float,
        end_deg: float,
        stroke: str = "ink",
        width: float = 2.0,
        dash: str | None = None,
        arrow_end: bool = False,
        small_arrow: bool = False,
        layer: str = "main",
        n_pts: int = 64,
    ) -> None:
        """Draw circular arc (math CCW angles in degrees: 0=right, 90=up in standard math y-up)."""
        thetas = np.linspace(math.radians(start_deg), math.radians(end_deg), max(8, n_pts))
        pts = [(cx + r * math.cos(t), cy - r * math.sin(t)) for t in thetas]
        st = self.color(stroke)
        d_parts = [f"M {_fmt(pts[0][0])} {_fmt(pts[0][1])}"] + [f"L {_fmt(x)} {_fmt(y)}" for x, y in pts[1:]]
        attrs = [
            f'd="{" ".join(d_parts)}"',
            'fill="none"',
            f'stroke="{st}"',
            f'stroke-width="{_fmt(width)}"',
            'stroke-linecap="round"',
        ]
        if dash:
            attrs.append(f'stroke-dasharray="{dash}"')
        if arrow_end:
            mid = self._get_arrow_marker(st, "small" if small_arrow else "std")
            attrs.append(f'marker-end="url(#{mid})"')
        self._layers[layer].append(f"<path {' '.join(attrs)}/>")

    def angle_arc(
        self,
        vertex: tuple[float, float],
        p1: tuple[float, float],
        p2: tuple[float, float],
        r: float = 30.0,
        label: str | None = None,
        color: str = "teal",
        fill_opacity: float = 0.20,
        arrow: bool = False,
        math_label: bool = True,
        label_size: float = 14.5,
        label_radius_factor: float = 1.48,
        reflex: bool = False,
        label_color: str | None = None,
    ) -> None:
        """Exact GeoGebra angle sector + arc between rays vertex->p1 and vertex->p2."""
        vx, vy = vertex
        a1 = math.atan2(-(p1[1] - vy), p1[0] - vx)
        a2 = math.atan2(-(p2[1] - vy), p2[0] - vx)
        da = (a2 - a1) % (2 * math.pi)
        if not reflex and da > math.pi:
            a1, a2 = a2, a1
            da = (a2 - a1) % (2 * math.pi)
        elif reflex and da < math.pi:
            da = 2 * math.pi - da
            a1, a2 = a2, a1

        thetas = np.linspace(a1, a1 + da, 40)
        arc_pts = [(vx + r * math.cos(t), vy - r * math.sin(t)) for t in thetas]
        sector_pts = [(vx, vy)] + arc_pts
        c = self.color(color)
        self.polygon(sector_pts, stroke="none", fill=c, fill_opacity=fill_opacity, layer="fills")
        # Draw crisp outer arc
        d_parts = [f"M {_fmt(arc_pts[0][0])} {_fmt(arc_pts[0][1])}"] + [f"L {_fmt(x)} {_fmt(y)}" for x, y in arc_pts[1:]]
        attrs = [f'd="{" ".join(d_parts)}"', 'fill="none"', f'stroke="{c}"', 'stroke-width="1.5"', 'stroke-linecap="round"']
        if arrow:
            mid = self._get_arrow_marker(c, "small")
            attrs.append(f'marker-end="url(#{mid})"')
        self._layers["main"].append(f"<path {' '.join(attrs)}/>")

        if label:
            amid = a1 + 0.5 * da
            lr = r * label_radius_factor
            lx = vx + lr * math.cos(amid)
            ly = vy - lr * math.sin(amid) + 4.5
            lc = self.color(label_color) if label_color else (self.palette["black"] if color == "muted" else c)
            self.label(lx, ly, label, color=lc, size=label_size, math=math_label, anchor="middle", halo=True, avoid_collisions=True)

    def right_angle(
        self,
        vertex: tuple[float, float],
        p1: tuple[float, float],
        p2: tuple[float, float],
        size: float = 14.0,
        show_90: bool = False,
        color: str = "ink",
    ) -> None:
        """Exact GeoGebra filled right-angle square at vertex between rays vertex->p1 and vertex->p2."""
        vx, vy = vertex
        u1 = np.array([p1[0] - vx, p1[1] - vy], dtype=float)
        u2 = np.array([p2[0] - vx, p2[1] - vy], dtype=float)
        u1 /= np.linalg.norm(u1) + 1e-12
        u2 /= np.linalg.norm(u2) + 1e-12
        c1 = (vx + size * u1[0], vy + size * u1[1])
        c2 = (vx + size * (u1[0] + u2[0]), vy + size * (u1[1] + u2[1]))
        c3 = (vx + size * u2[0], vy + size * u2[1])
        self.polygon([(vx, vy), c1, c2, c3], stroke=color, fill=self.palette["right_angle_fill"], fill_opacity=0.55, width=1.35, layer="fills")
        if show_90:
            bis = u1 + u2
            bis /= np.linalg.norm(bis) + 1e-12
            lx = vx + (size * 1.95) * bis[0]
            ly = vy + (size * 1.95) * bis[1] + 4.0
            self.label(lx, ly, "90°", color=color, size=12.5, math=False, anchor="middle", halo=True)

    def point(
        self,
        x: float,
        y: float,
        label: str | None = None,
        color: str = "black",
        r: float = 4.2,
        hollow: bool = False,
        offset: tuple[float, float] | None = None,
        anchor: str | None = None,
        math_label: bool = False,
        label_color: str | None = None,
        label_size: float = 14.0,
        halo: bool = True,
        avoid_collisions: bool = True,
    ) -> tuple[float, float]:
        c = self.color(color)
        fill = self.palette["bg"] if hollow else c
        stroke = c if hollow else self.palette["black"]
        sw = 1.9 if hollow else 1.0
        self._layers["points"].append(
            f'<circle cx="{_fmt(x)}" cy="{_fmt(y)}" r="{_fmt(r)}" fill="{fill}" stroke="{stroke}" stroke-width="{_fmt(sw)}"/>'
        )
        self._point_boxes.append(BBox(x - r - 2, y - r - 2, x + r + 2, y + r + 2))
        if label:
            lc = self.color(label_color) if label_color else (c if c not in (self.palette["black"], self.palette["ink"]) else self.palette["black"])
            if avoid_collisions:
                _, plain = _math_to_tspans(label, label_size) if math_label else ("", label)
                lx, ly, anc = self._find_clear_position(x, y, plain, label_size, preferred_offset=offset, anchor=anchor, dist=r + 9.0)
            else:
                ox, oy = offset if offset else (r + 7.0, -r - 4.0)
                lx, ly = x + ox, y + oy
                anc = anchor or ("start" if ox > 2 else ("end" if ox < -2 else "middle"))
            self.label(lx, ly, label, color=lc, size=label_size, math=math_label, anchor=anc, halo=halo, avoid_collisions=False)
        return (x, y)

    def body(
        self,
        cx: float,
        cy: float,
        r: float,
        kind: str = "sun",
        label: str | None = None,
        label_offset: tuple[float, float] | None = None,
        center_dot: bool = True,
    ) -> tuple[float, float]:
        """Draw astronomical bodies matching GeoGebra style (Sun, Earth, Planet, BH, NS)."""
        if kind == "sun":
            self.circle(cx, cy, r, stroke="gold", fill="gold_fill", width=2.0, fill_opacity=0.58, layer="fills")
            if center_dot:
                self.circle(cx, cy, max(2.8, min(4.5, r * 0.12)), stroke="black", fill="gold", width=1.1, layer="points")
            lc = "gold" if self.theme_name == "observatory_dark" else "black"
        elif kind == "earth":
            self.circle(cx, cy, r, stroke="ink", fill="plane_fill", width=2.0, fill_opacity=0.85, layer="fills")
            if center_dot:
                self.circle(cx, cy, 3.6, stroke="black", fill="black", width=1.0, layer="points")
            lc = "ink"
        elif kind == "bh":
            self.circle(cx, cy, r, stroke="ink", fill="black" if self.theme_name == "ggb_match" else "#050609", width=2.0, fill_opacity=0.92, layer="fills")
            lc = "ink"
        elif kind == "ns":
            self.circle(cx, cy, r, stroke="blue", fill="sky", width=1.8, fill_opacity=0.35, layer="fills")
            if center_dot:
                self.circle(cx, cy, 2.8, stroke="blue", fill="blue", width=1.0, layer="points")
            lc = "blue"
        else:  # planet / cluster
            self.circle(cx, cy, r, stroke="teal", fill="teal", width=1.8, fill_opacity=0.25, layer="fills")
            if center_dot:
                self.circle(cx, cy, 3.4, stroke="black", fill="teal", width=1.0, layer="points")
            lc = "teal"

        if label:
            ox, oy = label_offset if label_offset else (0.0, -(r + 10.0))
            anc = "start" if ox > 4 else ("end" if ox < -4 else "middle")
            self.label(cx + ox, cy + oy, label, color=lc, size=14.0, math=False, anchor=anc, halo=True)
        return (cx, cy)

    def _draw_accent_glyph(self, x: float, y: float, base_char: str, accent: str, color: str, size: float) -> float:
        """Render \\vec{v} or \\hat{n} cleanly with crisp SVG accent mark above base letter."""
        c = self.color(color)
        w = size * 0.62
        # Base italic or bold-italic glyph
        style = 'font-style="italic"'
        weight = 'font-weight="600"' if accent == "hat" else 'font-weight="400"'
        self._layers["labels"].append(
            f'<text x="{_fmt(x)}" y="{_fmt(y)}" fill="{c}" font-family="{FONT_MATH}" '
            f'font-size="{_fmt(size)}" {style} {weight}>{xml_escape(base_char)}</text>'
        )
        top_y = y - size * 0.88
        if accent == "vec":
            x1 = x - size * 0.04
            x2 = x + w * 1.12
            self._layers["labels"].append(
                f'<path d="M {_fmt(x1)} {_fmt(top_y)} L {_fmt(x2)} {_fmt(top_y)} '
                f'M {_fmt(x2 - 3.2)} {_fmt(top_y - 2.3)} L {_fmt(x2)} {_fmt(top_y)} L {_fmt(x2 - 3.2)} {_fmt(top_y + 2.3)}" '
                f'fill="none" stroke="{c}" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>'
            )
        elif accent == "hat":
            xm = x + w * 0.50
            self._layers["labels"].append(
                f'<path d="M {_fmt(xm - 4.0)} {_fmt(top_y + 2.5)} L {_fmt(xm)} {_fmt(top_y - 1.5)} L {_fmt(xm + 4.0)} {_fmt(top_y + 2.5)}" '
                f'fill="none" stroke="{c}" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round"/>'
            )
        return w * 1.05

    def label(
        self,
        x: float,
        y: float,
        text: str,
        color: str = "ink",
        size: float = 14.5,
        math: bool = False,
        anchor: str = "start",
        bold: bool = False,
        italic: bool = False,
        halo: bool = True,
        avoid_collisions: bool = False,
        rotate_deg: float = 0.0,
    ) -> BBox:
        """Render clean prose (sans-serif) or math (STIX/serif with subscripts, superscripts, Greek, \\vec, \\hat)."""
        c = self.color(color)

        # Special clean handling for \vec{x}... or \hat{x}... tokens
        vec_m = re.match(r"^\\(vec|hat)\{([A-Za-z0-9\\]+)\}(.*)$", text.strip()) if math else None
        if vec_m:
            accent, base_raw, rest = vec_m.group(1), replace_tex_symbols(vec_m.group(2)), vec_m.group(3)
            rest_svg, rest_plain = _math_to_tspans(rest, size)
            plain_full = base_raw + rest_plain
            est_w = max(size * 0.7, len(plain_full) * size * 0.58)
            start_x = x - est_w / 2.0 if anchor == "middle" else (x - est_w if anchor == "end" else x)
            adv = self._draw_accent_glyph(start_x, y, base_raw, accent, c, size)
            if rest_svg:
                halo_attr = f' paint-order="stroke" stroke="{self.palette["bg"]}" stroke-width="3.2" stroke-linejoin="round"' if halo else ""
                self._layers["labels"].append(
                    f'<text x="{_fmt(start_x + adv)}" y="{_fmt(y)}" fill="{c}" font-family="{FONT_MATH}" '
                    f'font-size="{_fmt(size)}" font-style="italic"{halo_attr}>{rest_svg}</text>'
                )
            bb = BBox(start_x, y - size * 1.05, start_x + est_w, y + size * 0.25)
            self._label_boxes.append(bb)
            return bb

        if math:
            inner, plain = _math_to_tspans(text, size)
            family = FONT_MATH
            fstyle = "italic"
        elif any(tok in text for tok in ("_", "^", "\\sqrt", "\\vec", "\\hat", "\\dot", "\\mathrm")):
            inner, plain = _math_to_tspans(text, size)
            family = FONT_SANS
            fstyle = "italic" if italic else "normal"
        else:
            plain = replace_tex_symbols(text)
            inner = xml_escape(plain)
            family = FONT_SANS
            fstyle = "italic" if italic else "normal"

        if avoid_collisions and abs(rotate_deg) < 1e-4:
            x, y, anchor = self._find_clear_position(x, y, plain, size, preferred_offset=(0.0, 0.0), anchor=anchor, dist=10.0)
        elif abs(rotate_deg) < 1e-4:
            x, y = self._clamp_inside(x, y, plain, size, anchor)

        attrs = [
            f'x="{_fmt(x)}"', f'y="{_fmt(y)}"',
            f'fill="{c}"',
            f'font-family="{family}"',
            f'font-size="{_fmt(size)}"',
            f'font-style="{fstyle}"',
            f'text-anchor="{anchor}"',
        ]
        if bold:
            attrs.append('font-weight="700"')
        if halo:
            attrs.append(f'paint-order="stroke" stroke="{self.palette["bg"]}" stroke-width="3.4" stroke-linejoin="round"')
        if abs(rotate_deg) > 1e-4:
            attrs.append(f'transform="rotate({_fmt(rotate_deg)} {_fmt(x)} {_fmt(y)})"')

        self._layers["labels"].append(f"<text {' '.join(attrs)}>{inner}</text>")
        bb = self._estimate_text_bbox(x, y, plain, size, anchor)
        if abs(rotate_deg) < 1e-4:
            self._label_boxes.append(bb)
        return bb

    def formula_fraction(
        self,
        cx: float,
        cy: float,
        num: str,
        den: str,
        lhs: str = "",
        rhs: str = "",
        sqrt: bool = False,
        color: str = "black",
        size: float = 16.5,
    ) -> None:
        """Render textbook GeoGebra right-column equation with stacked fraction & optional square root."""
        c = self.color(color)
        _, num_p = _math_to_tspans(num, size * 0.90)
        _, den_p = _math_to_tspans(den, size * 0.90)
        frac_w = max(len(num_p), len(den_p)) * size * 0.48 + 14.0
        _, lhs_p = _math_to_tspans(lhs.strip(), size) if lhs else ("", "")
        _, rhs_p = _math_to_tspans(rhs.strip(), size) if rhs else ("", "")
        lhs_w = len(lhs_p) * size * 0.46 + (6.0 if lhs else 0.0)
        rhs_w = len(rhs_p) * size * 0.46 + (6.0 if rhs else 0.0)
        rad_w = 13.0 if sqrt else 0.0
        total_w = lhs_w + rad_w + frac_w + rhs_w

        frac_left = cx - total_w / 2.0 + lhs_w + rad_w
        if lhs:
            # Right-align LHS cleanly right beside the radical or fraction bar
            lhs_x = frac_left - rad_w - 5.0
            self.label(lhs_x, cy + 5.0, lhs.strip(), color=c, size=size, math=True, anchor="end", halo=False)

        if sqrt:
            rx0 = frac_left - rad_w
            ry_top = cy - size * 1.48
            ry_bot = cy + size * 1.12
            self._layers["labels"].append(
                f'<path d="M {_fmt(rx0)} {_fmt(cy + 1)} L {_fmt(rx0 + 3.2)} {_fmt(cy - 1)} '
                f'L {_fmt(rx0 + 6.8)} {_fmt(ry_bot)} L {_fmt(rx0 + 12.2)} {_fmt(ry_top)} '
                f'L {_fmt(frac_left + frac_w + 2)} {_fmt(ry_top)}" '
                f'fill="none" stroke="{c}" stroke-width="1.35" stroke-linecap="round" stroke-linejoin="round"/>'
            )

        fcx = frac_left + frac_w / 2.0
        self._layers["labels"].append(
            f'<line x1="{_fmt(frac_left + 1)}" y1="{_fmt(cy)}" x2="{_fmt(frac_left + frac_w - 1)}" y2="{_fmt(cy)}" '
            f'stroke="{c}" stroke-width="1.2"/>'
        )
        self.label(fcx, cy - 6.5, num, color=c, size=size * 0.90, math=True, anchor="middle", halo=False)
        self.label(fcx, cy + size * 1.02, den, color=c, size=size * 0.90, math=True, anchor="middle", halo=False)

        if rhs:
            self.label(frac_left + frac_w + 5.0, cy + 5.0, rhs.strip(), color=c, size=size, math=True, anchor="start", halo=False)

    def legend(
        self,
        x: float,
        y: float,
        items: Sequence[tuple[str, str, str | None]],
        width: float = 190.0,
        title: str | None = None,
        font_size: float = 12.5,
    ) -> None:
        """Compact crisp legend box: items = [(label, color, dash_or_None), ...]."""
        row_h = 20.0
        pad_y = 10.0
        h = pad_y * 2 + row_h * len(items) + (20.0 if title else 0.0)
        self._layers["labels"].append(
            f'<rect x="{_fmt(x)}" y="{_fmt(y)}" width="{_fmt(width)}" height="{_fmt(h)}" rx="6" '
            f'fill="{self.palette["bg"]}" fill-opacity="0.94" stroke="{self.palette["card_stroke"]}" stroke-width="1.1"/>'
        )
        cur_y = y + pad_y + 12.0
        if title:
            self.label(x + 12.0, cur_y, title, color="ink", size=font_size, bold=True, math=False, halo=False)
            cur_y += 20.0
        for lbl, col, dash in items:
            c = self.color(col)
            dash_attr = f' stroke-dasharray="{dash}"' if dash else ""
            self._layers["labels"].append(
                f'<line x1="{_fmt(x + 12)}" y1="{_fmt(cur_y - 4)}" x2="{_fmt(x + 34)}" y2="{_fmt(cur_y - 4)}" '
                f'stroke="{c}" stroke-width="2.4" stroke-linecap="round"{dash_attr}/>'
            )
            use_math = ("_" in lbl) or ("^" in lbl) or ("\\sqrt" in lbl)
            if use_math:
                # Render legend item with clean subscripts/superscripts in upright sans-serif
                inner, plain = _math_to_tspans(lbl, font_size)
                self._layers["labels"].append(
                    f'<text x="{_fmt(x + 42.0)}" y="{_fmt(cur_y)}" fill="{self.palette["ink"]}" '
                    f'font-family="{FONT_SANS}" font-size="{_fmt(font_size)}" font-style="normal" text-anchor="start">{inner}</text>'
                )
                self._label_boxes.append(self._estimate_text_bbox(x + 42.0, cur_y, plain, font_size, "start"))
            else:
                self.label(x + 42.0, cur_y, lbl, color="ink", size=font_size, math=False, halo=False)
            cur_y += row_h

    def to_svg(self) -> str:
        parts = [
            f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {_fmt(self.width)} {_fmt(self.height)}" '
            f'width="{_fmt(self.width)}" height="{_fmt(self.height)}" role="img">'
        ]
        if self.title:
            parts.append(f"<title>{xml_escape(self.title)}</title>")
        if self._defs:
            parts.append("<defs>" + "".join(self._defs) + "</defs>")
        for lname in ("bg", "grid", "fills", "back", "main", "vectors", "points", "labels"):
            if self._layers[lname]:
                parts.append(f'<g id="layer-{lname}">' + "".join(self._layers[lname]) + "</g>")
        parts.append("</svg>")
        return "\n".join(parts) + "\n"

    def save(self, out_path: Path | str) -> Path:
        p = Path(out_path)
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(self.to_svg(), encoding="utf-8")
        return p


# ---------------------------------------------------------------------------
# Domain Primitive 1: Sphere3D — Exact 3D -> 2D Orthographic Projection
# ---------------------------------------------------------------------------

class Sphere3D:
    """
    True 3D -> 2D orthographic celestial-sphere & 3D-orbit projector.
    Automatically splits any 3D curve into front solid segments and back dashed
    segments using exact sign crossings of visibility depth (or z-plane crossings).
    """

    def __init__(
        self,
        canvas: GGBCanvas,
        cx: float,
        cy: float,
        radius: float,
        az_deg: float = -35.0,
        el_deg: float = 22.0,
    ) -> None:
        self.canvas = canvas
        self.cx = float(cx)
        self.cy = float(cy)
        self.R = float(radius)
        az = math.radians(az_deg)
        el = math.radians(el_deg)
        # Orthonormal camera basis: right (u), screen-up (v), towards-viewer (w)
        self.w = np.array([math.cos(el) * math.cos(az), math.cos(el) * math.sin(az), math.sin(el)])
        world_up = np.array([0.0, 0.0, 1.0])
        self.u = np.cross(world_up, self.w)
        self.u /= np.linalg.norm(self.u)
        self.v = np.cross(self.w, self.u)

    def project(self, p3: Sequence[float] | np.ndarray) -> tuple[float, float, float]:
        """Return (svg_x, svg_y, depth_towards_viewer)."""
        p = np.asarray(p3, dtype=float)
        sx = self.cx + self.R * float(np.dot(p, self.u))
        sy = self.cy - self.R * float(np.dot(p, self.v))
        depth = float(np.dot(p, self.w))
        return sx, sy, depth

    def draw_outline(self, stroke: str = "ink", fill: str = "none", width: float = 2.2, fill_opacity: float = 0.05) -> None:
        self.canvas.circle(self.cx, self.cy, self.R, stroke=stroke, fill=fill, width=width, fill_opacity=fill_opacity, layer="main")

    def draw_curve_3d(
        self,
        pts3d: np.ndarray,
        color: str = "ink",
        front_width: float = 2.3,
        back_width: float = 1.8,
        back_dash: str = "6,5",
        back_opacity: float = 0.72,
        visibility_fn=None,
    ) -> None:
        """
        Project a 3D curve (N, 3) and split cleanly at visibility=0 transitions.
        Default visibility_fn(p3, depth) is `depth >= 0` (front hemisphere of sphere).
        """
        proj = [self.project(p) for p in pts3d]
        if visibility_fn is None:
            vis = [d >= 0.0 for _, _, d in proj]
            vals = [d for _, _, d in proj]
        else:
            vals = [float(visibility_fn(pts3d[i], proj[i][2])) for i in range(len(pts3d))]
            vis = [v >= 0.0 for v in vals]

        seg: list[tuple[float, float]] = [(proj[0][0], proj[0][1])]
        cur_v = vis[0]

        def flush(points: list[tuple[float, float]], is_front: bool) -> None:
            if len(points) < 2:
                return
            if is_front:
                self.canvas.polyline(points, stroke=color, width=front_width, layer="main")
            else:
                self.canvas.polyline(points, stroke=color, width=back_width, dash=back_dash, opacity=back_opacity, layer="back")

        for i in range(1, len(proj)):
            if vis[i] == cur_v:
                seg.append((proj[i][0], proj[i][1]))
            else:
                v0, v1 = vals[i - 1], vals[i]
                t = abs(v0) / (abs(v0) + abs(v1) + 1e-12)
                xc = proj[i - 1][0] + t * (proj[i][0] - proj[i - 1][0])
                yc = proj[i - 1][1] + t * (proj[i][1] - proj[i - 1][1])
                seg.append((xc, yc))
                flush(seg, cur_v)
                seg = [(xc, yc), (proj[i][0], proj[i][1])]
                cur_v = vis[i]
        flush(seg, cur_v)

    def draw_great_circle(
        self,
        normal: Sequence[float],
        color: str = "ink",
        radius_scale: float = 1.0,
        front_width: float = 2.2,
        back_width: float = 1.7,
        back_dash: str = "6,5",
        fill: str | None = None,
        fill_opacity: float = 0.25,
        visibility_fn=None,
        n_pts: int = 180,
    ) -> np.ndarray:
        nvec = np.asarray(normal, dtype=float)
        nvec /= np.linalg.norm(nvec)
        ref = np.array([1.0, 0.0, 0.0]) if abs(nvec[0]) < 0.9 else np.array([0.0, 1.0, 0.0])
        e1 = np.cross(nvec, ref); e1 /= np.linalg.norm(e1)
        e2 = np.cross(nvec, e1)
        thetas = np.linspace(0.0, 2.0 * math.pi, n_pts)
        pts3 = radius_scale * (np.outer(np.cos(thetas), e1) + np.outer(np.sin(thetas), e2))
        if fill:
            p2 = [(self.project(p)[0], self.project(p)[1]) for p in pts3]
            self.canvas.polygon(p2, stroke="none", fill=fill, fill_opacity=fill_opacity, layer="fills")
        self.draw_curve_3d(pts3, color=color, front_width=front_width, back_width=back_width, back_dash=back_dash, visibility_fn=visibility_fn)
        return pts3

    def draw_geodesic_arc(
        self,
        p1: Sequence[float],
        p2: Sequence[float],
        color: str = "blue",
        front_width: float = 2.4,
        n_pts: int = 60,
    ) -> np.ndarray:
        """Exact spherical geodesic (slerp) connecting two unit vectors on the celestial sphere."""
        a = np.asarray(p1, dtype=float); a /= np.linalg.norm(a)
        b = np.asarray(p2, dtype=float); b /= np.linalg.norm(b)
        dot = float(np.clip(np.dot(a, b), -1.0, 1.0))
        omega = math.acos(dot)
        ts = np.linspace(0.0, 1.0, n_pts)
        if omega < 1e-6:
            pts3 = np.outer(1 - ts, a) + np.outer(ts, b)
        else:
            pts3 = np.array([(math.sin((1 - t) * omega) * a + math.sin(t * omega) * b) / math.sin(omega) for t in ts])
        self.draw_curve_3d(pts3, color=color, front_width=front_width)
        return pts3

    def point_3d(self, p3: Sequence[float], label: str | None = None, **kwargs) -> tuple[float, float]:
        sx, sy, _ = self.project(p3)
        return self.canvas.point(sx, sy, label=label, **kwargs)

    def vector_3d(self, p1: Sequence[float], p2: Sequence[float], **kwargs) -> None:
        a = self.project(p1)[:2]
        b = self.project(p2)[:2]
        self.canvas.vector(a, b, **kwargs)


# ---------------------------------------------------------------------------
# Domain Primitive 2: Orbit2D — Exact Keplerian Conics (Primary at Focus!)
# ---------------------------------------------------------------------------

class Orbit2D:
    """
    Exact Keplerian orbit geometry in 2D SVG coordinates.
    Central attracting body is strictly placed at the true focus (fx, fy),
    with periapsis at angle omega_deg (standard math CCW: 0=right, 180=left).
    """

    def __init__(
        self,
        canvas: GGBCanvas,
        fx: float,
        fy: float,
        a: float,
        e: float = 0.0,
        omega_deg: float = 0.0,
    ) -> None:
        self.canvas = canvas
        self.fx = float(fx)
        self.fy = float(fy)
        self.a = float(a)
        self.e = float(e)
        self.omega = math.radians(omega_deg)
        self.c = self.a * self.e
        self.b = self.a * math.sqrt(abs(1.0 - self.e * self.e))
        # Geometric center of ellipse (or hyperbola): shifted opposite periapsis by c
        self.cx = self.fx - self.c * math.cos(self.omega) if self.e < 1.0 else self.fx + self.c * math.cos(self.omega)
        self.cy = self.fy + self.c * math.sin(self.omega) if self.e < 1.0 else self.fy - self.c * math.sin(self.omega)

    def pos_from_nu(self, nu_rad: float) -> tuple[float, float]:
        """Exact conic point at true anomaly nu_rad (0 = periapsis)."""
        if self.e < 1.0:
            p = self.a * (1.0 - self.e * self.e)
            r = p / (1.0 + self.e * math.cos(nu_rad))
        else:
            p = self.a * (self.e * self.e - 1.0)
            r = p / (1.0 + self.e * math.cos(nu_rad))
        ang = self.omega + nu_rad
        return (self.fx + r * math.cos(ang), self.fy - r * math.sin(ang))

    def pos_from_E(self, E_rad: float) -> tuple[float, float]:
        """Exact ellipse point from eccentric anomaly E_rad."""
        x_orb = self.a * (math.cos(E_rad) - self.e)
        y_orb = self.b * math.sin(E_rad)
        co, so = math.cos(self.omega), math.sin(self.omega)
        return (self.fx + x_orb * co - y_orb * so, self.fy - (x_orb * so + y_orb * co))

    def tangent_unit(self, nu_rad: float, prograde: bool = True) -> tuple[float, float]:
        """Exact analytical unit velocity tangent vector at true anomaly nu_rad."""
        # dr/dnu and r in orbital frame
        s, co = math.sin(nu_rad), math.cos(nu_rad)
        # In orbital frame (periapsis along +x): velocity dir proportional to (-sin nu, e + cos nu)
        vx_o = -s
        vy_o = self.e + co
        if not prograde:
            vx_o, vy_o = -vx_o, -vy_o
        # Rotate by omega and flip y for SVG
        cw, sw = math.cos(self.omega), math.sin(self.omega)
        vx = vx_o * cw - vy_o * sw
        vy = -(vx_o * sw + vy_o * cw)
        L = math.hypot(vx, vy)
        return (vx / L, vy / L)

    def periapsis(self) -> tuple[float, float]:
        return self.pos_from_nu(0.0)

    def apoapsis(self) -> tuple[float, float]:
        return self.pos_from_nu(math.pi)

    def other_focus(self) -> tuple[float, float]:
        return (2.0 * self.cx - self.fx, 2.0 * self.cy - self.fy)

    def draw(
        self,
        stroke: str = "ink",
        width: float = 2.2,
        dash: str | None = None,
        nu_range: tuple[float, float] | None = None,
        n_pts: int = 180,
        layer: str = "main",
    ) -> None:
        if self.e < 1.0 and nu_range is None:
            ts = np.linspace(0.0, 2.0 * math.pi, n_pts)
            pts = [self.pos_from_E(float(t)) for t in ts]
            self.canvas.polyline(pts, stroke=stroke, width=width, dash=dash, closed=True, layer=layer)
        else:
            if nu_range is None:
                lim = math.acos(-1.0 / self.e) - 0.12
                nu_range = (-lim, lim)
            ts = np.linspace(nu_range[0], nu_range[1], n_pts)
            pts = [self.pos_from_nu(float(t)) for t in ts]
            self.canvas.polyline(pts, stroke=stroke, width=width, dash=dash, closed=False, layer=layer)

    def draw_swept_sector(
        self,
        E1_rad: float,
        E2_rad: float,
        fill: str = "green_fill",
        stroke: str = "green",
        fill_opacity: float = 0.36,
        width: float = 1.8,
        n_pts: int = 80,
    ) -> None:
        """Exact Keplerian focal sector between eccentric anomalies E1 and E2."""
        Es = np.linspace(E1_rad, E2_rad, n_pts)
        pts = [(self.fx, self.fy)] + [self.pos_from_E(float(E)) for E in Es]
        self.canvas.polygon(pts, stroke=stroke, fill=fill, fill_opacity=fill_opacity, width=width, layer="fills")

    def draw_velocity_vector(
        self,
        nu_rad: float,
        length: float = 65.0,
        prograde: bool = True,
        color: str = "red",
        label: str | None = None,
        **kwargs,
    ) -> None:
        p = self.pos_from_nu(nu_rad)
        tx, ty = self.tangent_unit(nu_rad, prograde=prograde)
        p2 = (p[0] + length * tx, p[1] + length * ty)
        self.canvas.vector(p, p2, color=color, label=label, **kwargs)


# ---------------------------------------------------------------------------
# Domain Primitive 3: Optics2D — Exact Thin-Lens & Mirror Ray Tracing
# ---------------------------------------------------------------------------

class Optics2D:
    """Exact thin-lens and spherical-mirror optical bench with principal ray tracing."""

    def __init__(self, canvas: GGBCanvas, x0: float, x1: float, axis_y: float) -> None:
        self.canvas = canvas
        self.x0 = float(x0)
        self.x1 = float(x1)
        self.y = float(axis_y)
        self.canvas.dashed((x0, axis_y), (x1, axis_y), color="muted", width=1.4, dash="6,4", layer="back")

    def draw_thin_lens(self, lx: float, half_h: float, f: float, label: str = "Objective", color: str = "blue") -> tuple[float, float]:
        """Draw converging (f>0) or diverging (f<0) thin lens + focal markers."""
        c = self.canvas.color(color)
        # Lens vertical spine with outward (converging) or inward (diverging) chevrons
        self.canvas.segment((lx, self.y - half_h), (lx, self.y + half_h), color=c, width=2.4)
        s = 7.0 if f > 0 else -7.0
        for sign in (-1, 1):
            yt = self.y + sign * half_h
            self.canvas.polyline([(lx - 6.0, yt - sign * s), (lx, yt), (lx + 6.0, yt - sign * s)], stroke=c, width=2.0)
        self.canvas.point(lx - abs(f), self.y, label="F", color=c, r=3.5, math_label=True, offset=(0, 16))
        self.canvas.point(lx + abs(f), self.y, label="F'", color=c, r=3.5, math_label=True, offset=(0, 16))
        if label:
            self.canvas.label(lx, self.y - half_h - 10.0, label, color=c, size=13.5, anchor="middle")
        return (lx - f, lx + f)

    def trace_object_rays(self, lx: float, f: float, obj_x: float, obj_h: float, ray_color: str = "red") -> tuple[float, float]:
        """Exact Gaussian thin-lens equation 1/s + 1/s' = 1/f with 3 principal rays."""
        s = lx - obj_x
        s_prime = 1.0 / (1.0 / f - 1.0 / s)
        img_x = lx + s_prime
        img_h = -obj_h * (s_prime / s)
        obj_top = (obj_x, self.y - obj_h)
        img_top = (img_x, self.y - img_h)
        # Object & image arrows
        self.canvas.vector((obj_x, self.y), obj_top, color="ink", width=2.3, label="h", label_side=-12)
        self.canvas.vector((img_x, self.y), img_top, color="teal", width=2.3, label="h'", label_side=12)
        # Ray 1: parallel -> focus -> image
        self.canvas.segment(obj_top, (lx, obj_top[1]), color=ray_color, width=1.6)
        self.canvas.segment((lx, obj_top[1]), img_top, color=ray_color, width=1.6)
        # Ray 2: optical center undeviated
        self.canvas.segment(obj_top, img_top, color="gold", width=1.6)
        return (img_x, img_h)


# ---------------------------------------------------------------------------
# Domain Primitive 4: Plot2D — Exact Quantitative Scientific Plots
# ---------------------------------------------------------------------------

class Plot2D:
    """
    Exact numpy-computed quantitative plot inside any rectangular region of GGBCanvas.
    Matches GeoGebra/textbook scientific plotting style with clean ticks, clipped curves,
    shaded regions, vertical/horizontal reference markers, and annotations.
    """

    def __init__(
        self,
        canvas: GGBCanvas,
        rect: tuple[float, float, float, float],
        xlim: tuple[float, float],
        ylim: tuple[float, float],
        xlabel: str = "",
        ylabel: str = "",
        title: str = "",
        xlog: bool = False,
        ylog: bool = False,
        xticks: Sequence[float] | None = None,
        yticks: Sequence[float] | None = None,
        xfmt: str = "{:g}",
        yfmt: str = "{:g}",
        grid: bool = True,
        x_math: bool = False,
        y_math: bool = False,
    ) -> None:
        self.canvas = canvas
        self.x0, self.y0, self.w, self.h = [float(v) for v in rect]
        self.xlim = (float(xlim[0]), float(xlim[1]))
        self.ylim = (float(ylim[0]), float(ylim[1]))
        self.xlog = xlog
        self.ylog = ylog
        self.clip_id = canvas.add_clip_rect(self.x0, self.y0, self.w, self.h)

        # Compute clean ticks if omitted
        if xticks is None:
            xticks = self._auto_ticks(self.xlim, xlog)
        if yticks is None:
            yticks = self._auto_ticks(self.ylim, ylog)

        # Gridlines
        if grid:
            for xv in xticks:
                px = self.tx(xv)
                if self.x0 + 1 < px < self.x0 + self.w - 1:
                    canvas.segment((px, self.y0), (px, self.y0 + self.h), color="grid_major", width=1.0, layer="grid")
            for yv in yticks:
                py = self.ty(yv)
                if self.y0 + 1 < py < self.y0 + self.h - 1:
                    canvas.segment((self.x0, py), (self.x0 + self.w, py), color="grid_major", width=1.0, layer="grid")

        # Frame box
        canvas.polygon(
            [(self.x0, self.y0), (self.x0 + self.w, self.y0), (self.x0 + self.w, self.y0 + self.h), (self.x0, self.y0 + self.h)],
            stroke="ink", fill="none", width=1.5, layer="main",
        )

        # Ticks & tick labels
        for xv in xticks:
            px = self.tx(xv)
            if self.x0 - 0.5 <= px <= self.x0 + self.w + 0.5:
                canvas.segment((px, self.y0 + self.h), (px, self.y0 + self.h + 5.0), color="ink", width=1.3)
                txt = self._format_tick(xv, xfmt, xlog)
                canvas.label(px, self.y0 + self.h + 18.0, txt, color="ink", size=12.0, math=xlog, anchor="middle", halo=False)

        for yv in yticks:
            py = self.ty(yv)
            if self.y0 - 0.5 <= py <= self.y0 + self.h + 0.5:
                canvas.segment((self.x0 - 5.0, py), (self.x0, py), color="ink", width=1.3)
                txt = self._format_tick(yv, yfmt, ylog)
                canvas.label(self.x0 - 9.0, py + 4.0, txt, color="ink", size=12.0, math=ylog, anchor="end", halo=False)

        if xlabel:
            canvas.label(self.x0 + self.w / 2.0, self.y0 + self.h + 38.0, xlabel, color="ink", size=13.5, math=x_math, anchor="middle", halo=False)
        if ylabel:
            canvas.label(self.x0 - 48.0, self.y0 + self.h / 2.0, ylabel, color="ink", size=13.5, math=y_math, anchor="middle", halo=False, rotate_deg=-90.0)
        if title:
            canvas.label(self.x0 + self.w / 2.0, self.y0 - 12.0, title, color="black", size=14.5, bold=True, math=False, anchor="middle", halo=False)

    @staticmethod
    def _auto_ticks(lim: tuple[float, float], is_log: bool) -> list[float]:
        lo, hi = lim
        if is_log:
            e0 = math.ceil(math.log10(lo))
            e1 = math.floor(math.log10(hi))
            return [10.0 ** e for e in range(e0, e1 + 1)]
        span = hi - lo
        raw_step = span / 5.0
        mag = 10.0 ** math.floor(math.log10(abs(raw_step) + 1e-12))
        for mult in (1.0, 2.0, 2.5, 5.0, 10.0):
            step = mult * mag
            if span / step <= 6.5:
                break
        start = math.ceil((lo - 1e-9) / step) * step
        vals = []
        v = start
        while v <= hi + 1e-9:
            vals.append(round(v, 9))
            v += step
        return vals

    @staticmethod
    def _format_tick(v: float, fmt: str, is_log: bool) -> str:
        if is_log and v > 0:
            exp = round(math.log10(v))
            if abs(10.0 ** exp - v) / v < 1e-4:
                return f"10^{{{exp}}}"
        return fmt.format(v)

    def tx(self, x: float) -> float:
        if self.xlog:
            u = (math.log10(x) - math.log10(self.xlim[0])) / (math.log10(self.xlim[1]) - math.log10(self.xlim[0]))
        else:
            u = (x - self.xlim[0]) / (self.xlim[1] - self.xlim[0])
        return self.x0 + u * self.w

    def ty(self, y: float) -> float:
        if self.ylog:
            v = (math.log10(y) - math.log10(self.ylim[0])) / (math.log10(self.ylim[1]) - math.log10(self.ylim[0]))
        else:
            v = (y - self.ylim[0]) / (self.ylim[1] - self.ylim[0])
        return self.y0 + self.h - v * self.h

    def pt(self, x: float, y: float) -> tuple[float, float]:
        return (self.tx(x), self.ty(y))

    def curve(
        self,
        xs: Sequence[float] | np.ndarray,
        ys: Sequence[float] | np.ndarray,
        color: str = "blue",
        width: float = 2.3,
        dash: str | None = None,
        opacity: float = 1.0,
    ) -> None:
        pts = []
        for xv, yv in zip(xs, ys):
            if np.isfinite(xv) and np.isfinite(yv):
                if (not self.xlog or xv > 0) and (not self.ylog or yv > 0):
                    pts.append((self.tx(float(xv)), self.ty(float(yv))))
        self.canvas.polyline(pts, stroke=color, width=width, dash=dash, opacity=opacity, layer="main", clip_id=self.clip_id)

    def fill_between(
        self,
        xs: Sequence[float] | np.ndarray,
        y1s: Sequence[float] | np.ndarray,
        y2s: Sequence[float] | np.ndarray | float,
        fill: str = "blue",
        fill_opacity: float = 0.14,
    ) -> None:
        xs_arr = np.asarray(xs, dtype=float)
        y1_arr = np.asarray(y1s, dtype=float)
        y2_arr = np.full_like(xs_arr, float(y2s)) if np.ndim(y2s) == 0 else np.asarray(y2s, dtype=float)
        top = [(self.tx(float(x)), self.ty(float(y))) for x, y in zip(xs_arr, y1_arr)]
        bot = [(self.tx(float(x)), self.ty(float(y))) for x, y in zip(xs_arr[::-1], y2_arr[::-1])]
        self.canvas.polygon(top + bot, stroke="none", fill=fill, fill_opacity=fill_opacity, layer="fills", clip_id=self.clip_id)

    def vline(self, x: float, color: str = "muted", dash: str = "5,4", width: float = 1.4, label: str | None = None, label_y_frac: float = 0.08, anchor: str = "start", dx: float = 5.0, math_label: bool = False) -> None:
        px = self.tx(x)
        self.canvas.segment((px, self.y0), (px, self.y0 + self.h), color=color, width=width, dash=dash, layer="back", clip_id=self.clip_id)
        if label:
            ly = self.y0 + self.h * label_y_frac
            self.canvas.label(px + dx, ly, label, color=color, size=12.5, math=math_label, anchor=anchor, halo=True)

    def hline(self, y: float, color: str = "muted", dash: str = "5,4", width: float = 1.4, label: str | None = None, label_x_frac: float = 0.98, anchor: str = "end", dy: float = -6.0, math_label: bool = False) -> None:
        py = self.ty(y)
        self.canvas.segment((self.x0, py), (self.x0 + self.w, py), color=color, width=width, dash=dash, layer="back", clip_id=self.clip_id)
        if label:
            lx = self.x0 + self.w * label_x_frac
            self.canvas.label(lx, py + dy, label, color=color, size=12.5, math=math_label, anchor=anchor, halo=True)

    def marker(self, x: float, y: float, label: str | None = None, color: str = "red", r: float = 4.2, offset: tuple[float, float] | None = None, math_label: bool = False, label_size: float = 12.5) -> tuple[float, float]:
        px, py = self.tx(x), self.ty(y)
        return self.canvas.point(px, py, label=label, color=color, r=r, offset=offset, math_label=math_label, label_size=label_size)


# ---------------------------------------------------------------------------
# Domain Primitive 5: Relativity2D — Light Cones, Wavefronts & Parallax
# ---------------------------------------------------------------------------

class Relativity2D:
    """Spacetime light cones, relativistic wavefronts, and parallax triangles."""

    def __init__(self, canvas: GGBCanvas) -> None:
        self.canvas = canvas

    def draw_light_cone(self, ox: float, oy: float, half_span: float = 120.0) -> None:
        c = self.canvas
        # Axes x and ct
        c.vector((ox - half_span * 1.1, oy), (ox + half_span * 1.1, oy), color="ink", width=1.8, label="x", label_pos=0.96, label_offset=(6, 14))
        c.vector((ox, oy + half_span * 0.5), (ox, oy - half_span * 1.1), color="ink", width=1.8, label="ct", label_pos=0.96, label_offset=(10, 4))
        # Shaded future light cone
        c.polygon([(ox, oy), (ox - half_span, oy - half_span), (ox + half_span, oy - half_span)], stroke="none", fill="gold_fill", fill_opacity=0.22, layer="fills")
        c.dashed((ox - half_span, oy - half_span), (ox + half_span * 0.45, oy + half_span * 0.45), color="gold", width=1.8, dash="6,4")
        c.dashed((ox + half_span, oy - half_span), (ox - half_span * 0.45, oy + half_span * 0.45), color="gold", width=1.8, dash="6,4")

    def draw_parallax_triangle(self, sun: tuple[float, float], earth: tuple[float, float], star: tuple[float, float], p_label: str = "p") -> None:
        c = self.canvas
        c.segment(sun, earth, color="ink", width=2.0)
        c.segment(sun, star, color="ink", width=2.0)
        c.segment(earth, star, color="ink", width=2.0)
        c.right_angle(sun, earth, star, size=14.0)
        c.angle_arc(star, sun, earth, r=36.0, label=p_label, color="blue")
        c.body(sun[0], sun[1], 7.0, kind="sun", label="Sun", label_offset=(-18, 18))
        c.point(earth[0], earth[1], label="Earth", color="blue", offset=(10, 5))
        c.point(star[0], star[1], label="Star", color="black", offset=(10, -6))
