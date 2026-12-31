#!/usr/bin/env python3
"""Step 3 & Step 4: Unified Dark-Cinema Grade, Frame-Accurate 11.73s Reel Assembly,
Dual Audio Export, 2 Real-Frame Photogenic Covers & Mandatory QA Verification.

Outputs (4 deliverables in exports/reels/):
  1. exports/reels/jdi_edit_full.mp4         (1080x1920, 30 FPS, 11.733s — synced ms-perfect to jdi_ref.mp4 audio)
  2. exports/reels/jdi_edit_ig_native.mp4    (1080x1920, 30 FPS, -c:v copy + -28 LUFS room bed + t_1 & t_just_do_it whoosh)
  3. exports/reels/jdi_edit_cover_stairs.png (1080x1920 Milky Way stairs cover, 'just do it.' @ y=560)
  4. exports/reels/jdi_edit_cover_moon.png   (1080x1920 Stormy full moon cover, 'just do it.' @ y=540)
"""

from __future__ import annotations

import json
import math
import re
import subprocess
from pathlib import Path
from typing import Any

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont
from scipy import signal
from scipy.io import wavfile

SCRIPT_DIR = Path(__file__).resolve().parent
REPO_ROOT = SCRIPT_DIR.parent.parent
RAW_DIR = SCRIPT_DIR / "raw"
WORK_DIR = SCRIPT_DIR / "work"
QA_DIR = SCRIPT_DIR / "qa"
EXPORTS_DIR = REPO_ROOT / "exports" / "reels"

TIMELINE_JSON = SCRIPT_DIR / "timeline.json"
OUT_FULL = EXPORTS_DIR / "jdi_edit_full.mp4"
OUT_IG = EXPORTS_DIR / "jdi_edit_ig_native.mp4"
OUT_COVER_STAIRS = EXPORTS_DIR / "jdi_edit_cover_stairs.png"
OUT_COVER_MOON = EXPORTS_DIR / "jdi_edit_cover_moon.png"

SERIF_FONT_PATH = "/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf"
SANS_FONT_PATH = "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"

WIDTH, HEIGHT = 1080, 1920
FPS = 30
SR = 48000


def load_frames_sequential(path: Path) -> list[np.ndarray]:
    cap = cv2.VideoCapture(str(path))
    frames = []
    while True:
        ok, fr = cap.read()
        if not ok:
            break
        frames.append(fr)
    cap.release()
    assert frames, f"Failed to decode frames from {path}"
    return frames


def sample_video_clip(
    path: Path,
    t_start: float,
    n_out_frames: int,
    speed: float = 1.0,
) -> list[np.ndarray]:
    """Sample `n_out_frames` at 30 FPS from `path` starting at `t_start` with playback `speed`."""
    cap = cv2.VideoCapture(str(path))
    src_fps = cap.get(cv2.CAP_PROP_FPS) or 30.0
    total_src = int(cap.get(cv2.CAP_PROP_FRAME_COUNT)) or 1
    if total_src <= 1:
        # Fallback if container has N/A nb_frames
        total_src = 999999

    target_indices = []
    for k in range(n_out_frames):
        t_src = t_start + (k / FPS) * speed
        fi = max(0, min(total_src - 1, int(round(t_src * src_fps))))
        target_indices.append(fi)

    f_min, f_max = min(target_indices), max(target_indices)
    target_set = set(target_indices)
    cache: dict[int, np.ndarray] = {}
    cap.set(cv2.CAP_PROP_POS_FRAMES, f_min)
    for fi in range(f_min, f_max + 1):
        if fi in target_set:
            ok, fr = cap.read()
            if not ok:
                break
            cache[fi] = fr
        else:
            if not cap.grab():
                break
    cap.release()
    assert cache, f"No frames decoded from {path}"
    keys = sorted(cache.keys())
    return [cache[max(keys[0], min(keys[-1], fi))] for fi in target_indices]


def apply_obsidian_palette(bgr: np.ndarray, shadow_cool: float = 1.0, contrast: float = 1.04) -> np.ndarray:
    """Unify clip into deep obsidian-navy (#070910) shadows & crisp luminous highlights."""
    f = bgr.astype(np.float32) * (1.0 / 255.0)
    b, g, r = f[:, :, 0], f[:, :, 1], f[:, :, 2]
    lum = 0.2126 * r + 0.7152 * g + 0.0722 * b

    # Gentle S-curve contrast around midtones
    if abs(contrast - 1.0) > 1e-3:
        r = np.clip((r - 0.5) * contrast + 0.5, 0.0, 1.0)
        g = np.clip((g - 0.5) * contrast + 0.5, 0.0, 1.0)
        b = np.clip((b - 0.5) * contrast + 0.5, 0.0, 1.0)

    # Subtle obsidian-navy tint strictly in deep shadows
    sh = np.clip(1.0 - lum * 3.0, 0.0, 1.0) * shadow_cool
    r = np.clip(r * (1.0 - 0.05 * sh) + 0.008 * sh, 0.0, 1.0)
    g = np.clip(g * (1.0 - 0.02 * sh) + 0.014 * sh, 0.0, 1.0)
    b = np.clip(b * (1.0 + 0.04 * sh) + 0.028 * sh, 0.0, 1.0)
    return np.clip(np.stack([b, g, r], axis=-1) * 255.0, 0.0, 255.0).astype(np.uint8)


def grade_stairs_opener(
    frames: list[np.ndarray],
    zoom_start: float = 1.00,
    zoom_end: float = 1.08,
    upper_core_only: bool = False,
) -> list[np.ndarray]:
    """Grade jdi_stairs.mp4 (2160x3242 -> 1080x1920):
      - Opener mode: centered wooden stairway ascending into blazing Milky Way core, eased push-in 1.00->1.08,
        enhanced Milky Way dust-lane contrast & deep obsidian shadows so Frame 0 stops scrollers instantly.
      - Upper core mode (Shot 13): tight crop on blazing Milky Way core with fast-gliding clouds.
    """
    out = []
    n = len(frames)
    for i, fr in enumerate(frames):
        H, W = fr.shape[:2]
        u = i / max(1, n - 1)
        ease = 0.5 - 0.5 * math.cos(math.pi * u)
        z = zoom_start + (zoom_end - zoom_start) * ease

        if upper_core_only:
            # Tight crop strictly on upper Milky Way core & gliding night clouds (9:16 exact)
            ch = int(round(H * 0.60 / z))
            cw = int(round(ch * (WIDTH / HEIGHT)))
            cw = min(W, cw)
            ch = int(round(cw * (HEIGHT / WIDTH)))
            x0 = (W - cw) // 2
            y0 = max(0, int(round(H * 0.02)))
            crop = fr[y0 : y0 + ch, x0 : x0 + cw]
        else:
            # Full-height cover-fit 9:16 centered symmetrically on the wooden stairs & Milky Way spine
            base_cw = int(round(H * (WIDTH / HEIGHT)))  # ~1824px out of 2160px
            cw = int(round(base_cw / z))
            ch = int(round(H / z))
            x0 = (W - cw) // 2
            # Keep stairway base anchored slightly toward bottom while zooming gently toward the Milky Way core
            y0 = int(round((H - ch) * 0.42))
            crop = fr[y0 : y0 + ch, x0 : x0 + cw]

        rs = cv2.resize(crop, (WIDTH, HEIGHT), interpolation=cv2.INTER_LANCZOS4)

        # Enhance Milky Way dust lanes via gentle LAB L-channel CLAHE + starlight micro-sharpness
        lab = cv2.cvtColor(rs, cv2.COLOR_BGR2LAB)
        l_ch, a_ch, b_ch = cv2.split(lab)
        clahe = cv2.createCLAHE(clipLimit=2.2, tileGridSize=(8, 8))
        l_enh = clahe.apply(l_ch)
        # Blend 48% CLAHE into upper sky half (where Milky Way core lives), 22% on lower wooden stairs
        yy = np.linspace(0.52, 0.22, HEIGHT, dtype=np.float32)[:, None]
        l_mix = np.clip(l_ch.astype(np.float32) * (1.0 - yy) + l_enh.astype(np.float32) * yy, 0, 255).astype(np.uint8)
        enh = cv2.cvtColor(cv2.merge([l_mix, a_ch, b_ch]), cv2.COLOR_LAB2BGR)

        # Subtle unsharp mask for crisp stars & Milky Way dust filaments
        blur = cv2.GaussianBlur(enh, (0, 0), sigmaX=1.8)
        sharp = cv2.addWeighted(enh, 1.32, blur, -0.32, 0)

        # Deep obsidian-navy night grade + slight highlight pop on the core
        f = sharp.astype(np.float32) / 255.0
        f = np.clip((f - 0.015) / 0.965, 0.0, 1.0)
        b_c, g_c, r_c = f[:, :, 0], f[:, :, 1], f[:, :, 2]
        # Rich cool-midnight sky with warm galactic dust core nuance
        b_c = np.clip(b_c * 1.08 + 0.010, 0.0, 1.0)
        g_c = np.clip(g_c * 1.01 + 0.004, 0.0, 1.0)
        r_c = np.clip(r_c * 1.02 + 0.002, 0.0, 1.0)
        graded = np.clip(np.stack([b_c, g_c, r_c], axis=-1) * 255.0, 0, 255).astype(np.uint8)
        out.append(apply_obsidian_palette(graded, shadow_cool=0.9, contrast=1.06))
    return out


def crop_and_grade_chalk(
    frames: list[np.ndarray],
    x_center_frac: float = 0.36,
    zoom_start: float = 1.00,
    zoom_end: float = 1.05,
) -> list[np.ndarray]:
    """Smart 9:16 crop on jdi_chalk.mp4 (3840x2160) centered strictly on the chalk hand & white equations,
    darkening exposure -18% with rich cool dark-slate shadows and crisp white chalk contrast."""
    out = []
    n = len(frames)
    for i, fr in enumerate(frames):
        H, W = fr.shape[:2]
        u = i / max(1, n - 1)
        z = zoom_start + (zoom_end - zoom_start) * u

        # Native full-bleed 9:16 vertical crop (1215x2160 at zoom=1.0) centered tightly on hand & equations!
        ch = int(round(H / z))
        cw = int(round(ch * (WIDTH / HEIGHT)))
        cx = int(round(W * x_center_frac))
        x0 = max(0, min(W - cw, cx - cw // 2))
        y0 = max(0, min(H - ch, (H - ch) // 2))
        crop = fr[y0 : y0 + ch, x0 : x0 + cw]
        rs = cv2.resize(crop, (WIDTH, HEIGHT), interpolation=cv2.INTER_LANCZOS4).astype(np.float32) / 255.0

        b, g, r = rs[:, :, 0], rs[:, :, 1], rs[:, :, 2]
        lum = 0.2126 * r + 0.7152 * g + 0.0722 * b

        # Darken overall exposure ~-18% while protecting bright white chalk strokes!
        chalk_mask = np.clip((lum - 0.52) / 0.32, 0.0, 1.0)
        # Slate board (non-chalk, non-warm-skin) pulled deep cool dark-slate
        skin_mask = np.clip((r - b - 0.08) * 5.0, 0.0, 1.0)
        slate_mask = (1.0 - chalk_mask) * (1.0 - skin_mask * 0.75)

        exp_mul = 0.80 * (1.0 - chalk_mask) + 1.08 * chalk_mask
        r = r * exp_mul * (1.0 - 0.14 * slate_mask)
        g = g * exp_mul * (1.0 - 0.06 * slate_mask)
        b = b * exp_mul * (1.0 + 0.10 * slate_mask)

        # Contrast curve to crush slate blacks cleanly toward #070910 while keeping chalk razor-white
        graded = np.stack([b, g, r], axis=-1)
        graded = np.clip((graded - 0.035) / 0.94, 0.0, 1.0)
        graded = np.power(graded, 1.08)

        # Subtle crispness on chalk strokes
        u8 = np.clip(graded * 255.0, 0, 255).astype(np.uint8)
        blur = cv2.GaussianBlur(u8, (0, 0), sigmaX=1.2)
        sharp = cv2.addWeighted(u8, 1.22, blur, -0.22, 0)
        out.append(apply_obsidian_palette(sharp, shadow_cool=1.1, contrast=1.05))
    return out


def grade_star_trails(frames: list[np.ndarray], zoom_start: float = 1.00, zoom_end: float = 1.045) -> list[np.ndarray]:
    """Grade native 9:16 jdi_trails.mp4 (2160x3840 -> 1080x1920) to rich deep cobalt-indigo
    with crisp glowing concentric star arcs and obsidian pine silhouettes."""
    out = []
    n = len(frames)
    for i, fr in enumerate(frames):
        H, W = fr.shape[:2]
        u = i / max(1, n - 1)
        z = zoom_start + (zoom_end - zoom_start) * u
        cw = int(round(W / z))
        ch = int(round(H / z))
        x0 = (W - cw) // 2
        y0 = (H - ch) // 2
        crop = fr[y0 : y0 + ch, x0 : x0 + cw]
        rs = cv2.resize(crop, (WIDTH, HEIGHT), interpolation=cv2.INTER_LANCZOS4).astype(np.float32) / 255.0

        # Separate bright star arcs (high-pass) from sky haze so trails pop brilliantly on deep indigo!
        blur = cv2.GaussianBlur(rs, (0, 0), sigmaX=3.2)
        arcs_hp = np.maximum(0.0, rs - blur)

        b, g, r = rs[:, :, 0], rs[:, :, 1], rs[:, :, 2]
        # Deepen dark sky & silhouette trees toward obsidian-cobalt
        r = np.clip(np.power(np.clip(r, 0, 1), 1.18) * 0.86, 0.0, 1.0)
        g = np.clip(np.power(np.clip(g, 0, 1), 1.12) * 0.94, 0.0, 1.0)
        b = np.clip(np.power(np.clip(b, 0, 1), 1.02) * 1.12, 0.0, 1.0)
        res = np.stack([b, g, r], axis=-1) + arcs_hp * 0.85
        u8 = np.clip(res * 255.0, 0, 255).astype(np.uint8)
        out.append(apply_obsidian_palette(u8, shadow_cool=1.0, contrast=1.05))
    return out


def grade_aerial_city(
    frames: list[np.ndarray],
    zoom_start: float = 1.00,
    zoom_end: float = 1.04,
    drift_y_px: float = -18.0,
) -> list[np.ndarray]:
    """Grade native 9:16 jdi_city.mp4 (1080x1920) with deep midnight obsidian sky,
    crisp luminous golden/silver city grids & illuminated bridge, and smooth aerial drift."""
    out = []
    n = len(frames)
    for i, fr in enumerate(frames):
        H, W = fr.shape[:2]
        u = i / max(1, n - 1)
        ease = 0.5 - 0.5 * math.cos(math.pi * u)
        z = zoom_start + (zoom_end - zoom_start) * ease
        cw = int(round(W / z))
        ch = int(round(H / z))
        x0 = (W - cw) // 2
        y0 = int(round((H - ch) * 0.5 + drift_y_px * ease))
        y0 = max(0, min(H - ch, y0))
        crop = fr[y0 : y0 + ch, x0 : x0 + cw]
        rs = cv2.resize(crop, (WIDTH, HEIGHT), interpolation=cv2.INTER_LANCZOS4).astype(np.float32) / 255.0

        # Subtle sparkle boost on city lights while crushing upper pitch-black noise cleanly
        blur = cv2.GaussianBlur(rs, (0, 0), sigmaX=2.0)
        lights_hp = np.maximum(0.0, rs - blur)
        f = np.clip((rs - 0.012) / 0.98, 0.0, 1.0)
        f = np.clip(f * 1.12 + lights_hp * 0.65, 0.0, 1.0)
        u8 = np.clip(f * 255.0, 0, 255).astype(np.uint8)
        out.append(apply_obsidian_palette(u8, shadow_cool=1.0, contrast=1.04))
    return out


def grade_stormy_moon(
    frames: list[np.ndarray],
    zoom_start: float = 1.00,
    zoom_end: float = 1.05,
    y_anchor: float = 0.42,
) -> list[np.ndarray]:
    """Grade native 9:16 jdi_moon.mp4 (2160x3840 -> 1080x1920):
    dramatic silver-lit storm clouds, razor-crisp lunar maria & highlights, deep obsidian sky."""
    out = []
    n = len(frames)
    for i, fr in enumerate(frames):
        H, W = fr.shape[:2]
        u = i / max(1, n - 1)
        ease = 0.5 - 0.5 * math.cos(math.pi * u)
        z = zoom_start + (zoom_end - zoom_start) * ease
        cw = int(round(W / z))
        ch = int(round(H / z))
        x0 = (W - cw) // 2
        y0 = max(0, min(H - ch, int(round((H - ch) * y_anchor))))
        crop = fr[y0 : y0 + ch, x0 : x0 + cw]
        rs = cv2.resize(crop, (WIDTH, HEIGHT), interpolation=cv2.INTER_LANCZOS4).astype(np.float32) / 255.0

        # Subtle cool moonlight silver-indigo grading + crisp lunar surface detail
        b, g, r = rs[:, :, 0], rs[:, :, 1], rs[:, :, 2]
        lum = 0.2126 * r + 0.7152 * g + 0.0722 * b
        # Cool dark storm clouds slightly toward steel-indigo while keeping lunar disc luminous silver-ivory
        cloud_w = np.clip((0.55 - lum) * 2.2, 0.0, 1.0)
        b = np.clip(b * (1.0 + 0.14 * cloud_w) * 1.04, 0.0, 1.0)
        g = np.clip(g * (1.0 + 0.03 * cloud_w) * 1.02, 0.0, 1.0)
        r = np.clip(r * (1.0 - 0.04 * cloud_w) * 1.00, 0.0, 1.0)
        graded = np.clip(np.stack([b, g, r], axis=-1) * 255.0, 0, 255).astype(np.uint8)

        # Gentle unsharp mask for crisp lunar texture + subtle atmospheric bloom
        blur_s = cv2.GaussianBlur(graded, (0, 0), sigmaX=1.6)
        sharp = cv2.addWeighted(graded, 1.24, blur_s, -0.24, 0)
        bloom = cv2.GaussianBlur(sharp.astype(np.float32), (0, 0), sigmaX=14.0)
        mixed = np.clip(sharp.astype(np.float32) + bloom * 0.12, 0, 255).astype(np.uint8)
        out.append(apply_obsidian_palette(mixed, shadow_cool=1.0, contrast=1.05))
    return out


def grade_site_vertical(frames: list[np.ndarray], bloom_amt: float = 0.14) -> list[np.ndarray]:
    """Unify live Playwright 9:16 captures (planetarium, figures, challenges) into the dark-cinema palette."""
    out = []
    for fr in frames:
        f = fr.astype(np.float32)
        if bloom_amt > 0.0:
            glow = cv2.GaussianBlur(f, (0, 0), sigmaX=5.5, sigmaY=5.5)
            f = np.clip(f * 1.06 + glow * bloom_amt, 0.0, 255.0)
        out.append(apply_obsidian_palette(f.astype(np.uint8), shadow_cool=0.5, contrast=1.03))
    return out


def build_vignette_mask() -> np.ndarray:
    yy, xx = np.mgrid[0:HEIGHT, 0:WIDTH]
    nx = (xx - WIDTH * 0.5) / (WIDTH * 0.5)
    ny = (yy - HEIGHT * 0.5) / (HEIGHT * 0.5)
    r2 = nx * nx * 0.85 + ny * ny * 1.05
    vig = np.clip(1.0 - 0.25 * (r2 ** 1.35), 0.66, 1.0)
    return vig[..., None].astype(np.float32)


def compute_outro_word_layout(font_size: int = 44, word_gap: int = 62, y_center: int = 950) -> dict[str, Any]:
    """Precompute exact horizontal pixel positions for 'just   do   it.' so words NEVER jump horizontally
    between Shot 14 ('just'), Shot 15 ('just   do'), and Shot 16 ('just   do   it.')."""
    font = ImageFont.truetype(SERIF_FONT_PATH, font_size)
    dummy = ImageDraw.Draw(Image.new("RGBA", (WIDTH, HEIGHT), (0, 0, 0, 0)))
    words = ["just", "do", "it."]
    # Measure exact advance width of each word + shared ascender/baseline bbox on full phrase
    full_bbox = dummy.textbbox((0, 0), "just do it.", font=font)
    th = full_bbox[3] - full_bbox[1]
    y_draw = int(round(y_center - th * 0.5)) - full_bbox[1]

    widths = []
    for w in words:
        bb = dummy.textbbox((0, 0), w, font=font)
        widths.append(bb[2] - bb[0])

    total_w = sum(widths) + word_gap * (len(words) - 1)
    x_cur = (WIDTH - total_w) * 0.5
    positions = []
    for w, ww in zip(words, widths):
        bb = dummy.textbbox((0, 0), w, font=font)
        positions.append((w, int(round(x_cur - bb[0])), y_draw))
        x_cur += ww + word_gap

    return {"font_size": font_size, "positions": positions, "total_w": total_w}


def draw_serif_text(
    bgr: np.ndarray,
    text: str | None = None,
    y_center: int = 950,
    font_size: int = 44,
    alpha: float = 1.0,
    outro_words: list[tuple[str, int, int]] | None = None,
    sub_tag: tuple[str, int, float] | None = None,
) -> np.ndarray:
    """Render minimal ivory-white lowercase serif typography (#F6F4EE) with soft 0 2px 10px rgba(0,0,0,0.65)
    drop shadow — zero neon boxes, zero gimmicks, 100% legible over Milky Way, chalk, and live UI."""
    rgb = cv2.cvtColor(bgr, cv2.COLOR_BGR2RGB)
    base = Image.fromarray(rgb).convert("RGBA")
    shadow_layer = Image.new("RGBA", (WIDTH, HEIGHT), (0, 0, 0, 0))
    text_layer = Image.new("RGBA", (WIDTH, HEIGHT), (0, 0, 0, 0))
    d_shad = ImageDraw.Draw(shadow_layer)
    d_txt = ImageDraw.Draw(text_layer)

    font_serif = ImageFont.truetype(SERIF_FONT_PATH, font_size)
    a_txt = int(round(255 * min(1.0, max(0.0, alpha))))
    a_shd = int(round(255 * 0.86 * min(1.0, max(0.0, alpha))))

    if outro_words:
        for word, x, y in outro_words:
            # Soft multi-pass depth drop shadow (0 2px 10px rgba(0,0,0,0.65)+) for 100% crisp legibility
            for dx, dy in [(0, 2), (0, 3), (-1, 2), (1, 2), (0, 0)]:
                d_shad.text((x + dx, y + dy), word, font=font_serif, fill=(0, 0, 0, a_shd))
            d_txt.text((x, y), word, font=font_serif, fill=(246, 244, 238, a_txt))
    elif text:
        bbox = d_txt.textbbox((0, 0), text, font=font_serif)
        tw = bbox[2] - bbox[0]
        th = bbox[3] - bbox[1]
        x = int(round((WIDTH - tw) * 0.5)) - bbox[0]
        y = int(round(y_center - th * 0.5)) - bbox[1]
        for dx, dy in [(0, 2), (0, 3), (-1, 2), (1, 2), (0, 0)]:
            d_shad.text((x + dx, y + dy), text, font=font_serif, fill=(0, 0, 0, a_shd))
        d_txt.text((x, y), text, font=font_serif, fill=(246, 244, 238, a_txt))

    if sub_tag and sub_tag[2] > 0.01:
        tag_txt, tag_yc, tag_alpha = sub_tag
        font_tag = ImageFont.truetype(SANS_FONT_PATH, 23)
        tracking = 2.2
        advs = [d_txt.textlength(ch, font=font_tag) for ch in tag_txt]
        total_w = sum(advs) + tracking * max(0, len(tag_txt) - 1)
        bbox0 = d_txt.textbbox((0, 0), tag_txt, font=font_tag)
        th = bbox0[3] - bbox0[1]
        cur_x = (WIDTH - total_w) * 0.5
        y = int(round(tag_yc - th * 0.5)) - bbox0[1]
        a_tag = int(round(255 * 0.75 * min(1.0, tag_alpha)))
        a_tsh = int(round(185 * min(1.0, tag_alpha)))
        for ch, adv in zip(tag_txt, advs):
            d_shad.text((int(round(cur_x)), y + 2), ch, font=font_tag, fill=(0, 0, 0, a_tsh))
            d_txt.text((int(round(cur_x)), y), ch, font=font_tag, fill=(232, 238, 248, a_tag))
            cur_x += adv + tracking

    shadow_blur = shadow_layer.filter(ImageFilter.GaussianBlur(radius=7.5))
    comp = Image.alpha_composite(base, shadow_blur)
    comp = Image.alpha_composite(comp, text_layer).convert("RGB")
    return cv2.cvtColor(np.asarray(comp), cv2.COLOR_RGB2BGR)


def prepare_ref_music_wav(out_wav: Path, total_duration: float) -> None:
    """Extract exact 11.733s audio cleanly from jdi_ref.mp4, apply loudnorm + peak ceiling <= -1.2 dB
    (guaranteeing max_volume <= -0.8 dB after AAC encoding), and smooth 80ms tail fade."""
    raw_wav = WORK_DIR / "ref_audio_48k_raw.wav"
    cmd_ext = [
        "ffmpeg", "-y", "-v", "error",
        "-i", str(RAW_DIR / "jdi_ref.mp4"),
        "-vn", "-t", f"{total_duration:.4f}",
        "-ac", "2", "-ar", str(SR),
        "-af", "loudnorm=I=-14:TP=-1.8:LRA=11",
        "-c:a", "pcm_s16le",
        str(raw_wav),
    ]
    subprocess.run(cmd_ext, check=True)

    sr, data = wavfile.read(str(raw_wav))
    assert sr == SR
    audio = data.astype(np.float64) / 32768.0
    if audio.ndim == 1:
        audio = np.stack([audio, audio], axis=-1)

    target_n = int(round(total_duration * SR))
    if len(audio) < target_n:
        # Smooth tiny pad at tail if HE-AAC decoded 5ms shorter
        pad = np.zeros((target_n - len(audio), 2), dtype=np.float64)
        audio = np.vstack([audio, pad])
    else:
        audio = audio[:target_n]

    # Enforce safe peak ceiling <= -1.8 dBFS so even after AAC 192k inter-sample peaks, max_volume <= -0.8 dB!
    peak = float(np.max(np.abs(audio)))
    ceiling = 10.0 ** (-1.8 / 20.0)
    if peak > ceiling:
        audio *= ceiling / peak

    # Tiny 10ms head fade + smooth 80ms tail fade so looping never clicks
    fi_n = int(0.010 * SR)
    fo_n = int(0.080 * SR)
    audio[:fi_n] *= np.linspace(0.0, 1.0, fi_n)[:, None]
    audio[-fo_n:] *= np.linspace(1.0, 0.0, fo_n)[:, None]

    out_wav.parent.mkdir(parents=True, exist_ok=True)
    wavfile.write(str(out_wav), SR, np.clip(audio * 32767.0, -32768, 32767).astype(np.int16))
    print(f"[Audio Full] Prepared loudnorm ref audio -> {out_wav} (dur={total_duration:.4f}s, peak={20*np.log10(np.max(np.abs(audio))+1e-9):.2f} dBFS)", flush=True)


def synthesize_ig_native_audio(out_wav: Path, total_duration: float, t_first_cut: float, t_just_do_it: float) -> None:
    """Synthesize whisper-quiet -28 LUFS dark-room ambient bed + subtle soft breath/whoosh on
    t_1 (first rapid cut) and t_just_do_it (finale reveal) ONLY — ready for Instagram native audio."""
    n_samples = int(round(total_duration * SR))
    rng = np.random.default_rng(2026)

    # 1. Whisper-quiet warm dark-room ambient bed (-28 LUFS)
    sos_room = signal.butter(3, [40, 440], btype="bandpass", fs=SR, output="sos")
    amb_l = signal.sosfiltfilt(sos_room, rng.standard_normal(n_samples))
    amb_r = signal.sosfiltfilt(sos_room, rng.standard_normal(n_samples))
    rms_amb = np.sqrt(0.5 * (np.mean(amb_l ** 2) + np.mean(amb_r ** 2)) + 1e-12)
    target_amb_rms = 10.0 ** (-29.0 / 20.0)
    amb_l *= target_amb_rms / rms_amb
    amb_r *= target_amb_rms / rms_amb

    # 2. Subtle soft breath/whoosh strictly on t_first_cut and t_just_do_it
    t = np.arange(n_samples, dtype=np.float64) / SR
    sos_w = signal.butter(3, [60, 620], btype="bandpass", fs=SR, output="sos")
    w_noise = signal.sosfiltfilt(sos_w, rng.standard_normal(n_samples))
    w_noise /= np.max(np.abs(w_noise)) + 1e-9

    fx = np.zeros(n_samples, dtype=np.float64)
    for t_hit, gain in [(t_first_cut, 0.16), (t_just_do_it, 0.19)]:
        dt = t - t_hit
        dt_pos = np.maximum(0.0, dt)
        env = np.where(dt < 0.0, np.exp(-((dt / 0.10) ** 2)), np.exp(-dt_pos / 0.14))
        env *= (dt >= -0.28) & (dt <= 0.60)
        # Soft sub-breath swell (clamped dt_pos avoids overflow warning)
        sub_env = np.where(dt >= 0.0, np.exp(-dt_pos / 0.14) * (1.0 - np.exp(-dt_pos / 0.012)), 0.0)
        sub_tone = np.sin(2.0 * np.pi * 48.0 * dt_pos) * sub_env
        fx += gain * w_noise * env + (gain * 0.72) * sub_tone

    left = amb_l + fx
    right = amb_r + fx * 0.96

    fi_n = int(0.040 * SR)
    fo_n = int(0.080 * SR)
    left[:fi_n] *= np.linspace(0.0, 1.0, fi_n)
    right[:fi_n] *= np.linspace(0.0, 1.0, fi_n)
    left[-fo_n:] *= np.linspace(1.0, 0.0, fo_n)
    right[-fo_n:] *= np.linspace(1.0, 0.0, fo_n)

    stereo = np.stack([left, right], axis=-1)
    peak = np.max(np.abs(stereo))
    if peak > 0.30:
        stereo *= 0.30 / peak

    out_wav.parent.mkdir(parents=True, exist_ok=True)
    wavfile.write(str(out_wav), SR, np.clip(stereo * 32767.0, -32768, 32767).astype(np.int16))
    print(f"[Audio IG] Synthesized dark-room ambient + soft whooshes @ {t_first_cut:.3f}s & {t_just_do_it:.3f}s -> {out_wav} (peak={20*np.log10(np.max(np.abs(stereo))+1e-9):.1f} dBFS)", flush=True)


def make_grid_preview(cover_bgr: np.ndarray, out_qa: Path, title_label: str) -> None:
    """Build REAL 1080x1350 Instagram 4:5 grid preview (y=285..1635) with simulated 110x110px
    top-right Reel badge box and safe-zone rectangle (x=110..890, y=480..1380)."""
    grid_crop = cover_bgr[285:1635, 0:1080].copy()
    assert grid_crop.shape == (1350, 1080, 3)

    overlay = grid_crop.copy()
    bx1, by1, bx2, by2 = 1080 - 110, 0, 1080, 110
    cv2.rectangle(overlay, (bx1, by1), (bx2, by2), (40, 40, 220), -1)
    vis = cv2.addWeighted(grid_crop, 0.68, overlay, 0.32, 0)
    cv2.rectangle(vis, (bx1, by1), (bx2 - 1, by2 - 1), (80, 110, 255), 3)
    cv2.putText(vis, "REEL", (bx1 + 18, by1 + 52), cv2.FONT_HERSHEY_SIMPLEX, 0.72, (255, 255, 255), 2, cv2.LINE_AA)
    cv2.putText(vis, "110x110", (bx1 + 10, by1 + 84), cv2.FONT_HERSHEY_SIMPLEX, 0.52, (220, 230, 255), 1, cv2.LINE_AA)

    # Safe zone x=110..890, y=480..1380 mapped into grid coordinates (subtract 285 from y)
    cv2.rectangle(vis, (110, 480 - 285), (890, 1380 - 285), (90, 240, 255), 2)
    cv2.putText(vis, f"{title_label} | 4:5 GRID (y=285..1635) | Safe: x=110..890, y=480..1380",
                (16, 36), cv2.FONT_HERSHEY_SIMPLEX, 0.56, (110, 235, 255), 2, cv2.LINE_AA)

    out_qa.parent.mkdir(parents=True, exist_ok=True)
    cv2.imwrite(str(out_qa), vis)
    print(f"[QA] Saved 1080x1350 4:5 cover grid preview -> {out_qa}", flush=True)


def generate_covers() -> None:
    """Step 4.1: Generate 2 real-frame photogenic 1080x1920 covers + REAL 1080x1350 4:5 grid previews."""
    vig = build_vignette_mask()
    rng = np.random.default_rng(777)

    # 1. Cover A: Sharpest enhanced frame of jdi_stairs.mp4 (t ~ 0.6s: crisp wooden stairs -> Milky Way core)
    stairs_candidates = sample_video_clip(RAW_DIR / "jdi_stairs.mp4", t_start=0.2, n_out_frames=36, speed=1.0)
    # Pick sharpest frame by Laplacian variance on upper Milky Way core
    best_s = max(stairs_candidates, key=lambda fr: float(cv2.Laplacian(cv2.cvtColor(fr[:1800, :], cv2.COLOR_BGR2GRAY), cv2.CV_64F).var()))
    stairs_graded = grade_stairs_opener([best_s], zoom_start=1.02, zoom_end=1.02)[0].astype(np.float32) * vig
    # Subtle localized top scrim behind y=560 so ivory serif pops effortlessly without darkening Milky Way
    scrim_s = np.ones((HEIGHT, 1, 1), dtype=np.float32)
    for y in range(470, 650):
        d = abs(y - 560) / 90.0
        scrim_s[y, 0, 0] = 1.0 - 0.16 * max(0.0, 1.0 - d * d)
    stairs_f = np.clip(stairs_graded * scrim_s + rng.normal(0.0, 2.2, stairs_graded.shape), 0, 255).astype(np.uint8)
    cover_stairs = draw_serif_text(stairs_f, text="just do it.", y_center=560, font_size=56, alpha=1.0)
    OUT_COVER_STAIRS.parent.mkdir(parents=True, exist_ok=True)
    cv2.imwrite(str(OUT_COVER_STAIRS), cover_stairs)
    print(f"[Cover A] Saved {OUT_COVER_STAIRS} ({OUT_COVER_STAIRS.stat().st_size / 1024:.1f} KB)", flush=True)
    make_grid_preview(cover_stairs, QA_DIR / "cover_stairs_grid_4x5.png", "COVER STAIRS")

    # 2. Cover B: Peak dramatic frame of jdi_moon.mp4 (t ~ 9.2s..9.6s: full moon emerging through storm clouds!)
    moon_cand = sample_video_clip(RAW_DIR / "jdi_moon.mp4", t_start=9.35, n_out_frames=1, speed=1.0)[0]
    moon_graded = grade_stormy_moon([moon_cand], zoom_start=1.02, zoom_end=1.02)[0].astype(np.float32) * vig
    scrim_m = np.ones((HEIGHT, 1, 1), dtype=np.float32)
    for y in range(450, 630):
        d = abs(y - 540) / 90.0
        scrim_m[y, 0, 0] = 1.0 - 0.18 * max(0.0, 1.0 - d * d)
    moon_f = np.clip(moon_graded * scrim_m + rng.normal(0.0, 2.2, moon_graded.shape), 0, 255).astype(np.uint8)
    cover_moon = draw_serif_text(moon_f, text="just do it.", y_center=540, font_size=56, alpha=1.0)
    cv2.imwrite(str(OUT_COVER_MOON), cover_moon)
    print(f"[Cover B] Saved {OUT_COVER_MOON} ({OUT_COVER_MOON.stat().st_size / 1024:.1f} KB)", flush=True)
    make_grid_preview(cover_moon, QA_DIR / "cover_moon_grid_4x5.png", "COVER MOON")

    # Also save a side-by-side 4:5 grid comparison sheet for fast visual QA
    g1 = cv2.imread(str(QA_DIR / "cover_stairs_grid_4x5.png"))
    g2 = cv2.imread(str(QA_DIR / "cover_moon_grid_4x5.png"))
    both = np.hstack([cv2.resize(g1, (540, 675), interpolation=cv2.INTER_AREA),
                      cv2.resize(g2, (540, 675), interpolation=cv2.INTER_AREA)])
    cv2.imwrite(str(QA_DIR / "covers_4x5_qa.png"), both)
    print(f"[QA] Saved side-by-side 4:5 cover previews -> {QA_DIR / 'covers_4x5_qa.png'}", flush=True)


def run_qa_verification(timeline: dict[str, Any]) -> None:
    """Step 4.2: Mandatory ffprobe + volumedetect + 8-keyframe visual contact sheet on jdi_edit_full.mp4."""
    def probe(path: Path) -> dict[str, Any]:
        p = subprocess.run(
            ["ffprobe", "-v", "error", "-show_format", "-show_streams", "-of", "json", str(path)],
            capture_output=True, text=True, check=True,
        )
        return json.loads(p.stdout)

    def vol(path: Path) -> tuple[float, float]:
        p = subprocess.run(
            ["ffmpeg", "-hide_banner", "-i", str(path), "-af", "volumedetect", "-f", "null", "-"],
            capture_output=True, text=True, check=True,
        )
        m_mean = re.search(r"mean_volume:\s*([-0-9.]+)\s*dB", p.stderr)
        m_max = re.search(r"max_volume:\s*([-0-9.]+)\s*dB", p.stderr)
        assert m_mean and m_max, f"volumedetect failed:\n{p.stderr}"
        return float(m_mean.group(1)), float(m_max.group(1))

    print("\n================ TECHNICAL QA VERIFICATION ================", flush=True)
    for mp4 in [OUT_FULL, OUT_IG]:
        info = probe(mp4)
        vs = [s for s in info["streams"] if s["codec_type"] == "video"]
        as_ = [s for s in info["streams"] if s["codec_type"] == "audio"]
        assert len(vs) == 1 and len(as_) == 1, f"{mp4.name} missing video/audio stream!"
        v = vs[0]
        w, h = int(v["width"]), int(v["height"])
        fps_str = v["r_frame_rate"]
        dur = float(info["format"]["duration"])
        mean_db, max_db = vol(mp4)
        print(
            f"  {mp4.name:28s}: {w}x{h} @ {fps_str} fps | {v['pix_fmt']} | "
            f"dur={dur:.3f}s | mean={mean_db:.1f} dB | max={max_db:.1f} dB | {mp4.stat().st_size/(1024*1024):.2f} MB",
            flush=True,
        )
        assert w == 1080 and h == 1920, f"Wrong resolution {w}x{h}"
        assert fps_str == "30/1", f"Expected 30/1 fps, got {fps_str}"
        assert 11.70 <= dur <= 11.78, f"Duration {dur:.3f}s does not match exact 11.73s!"
        assert max_db <= -0.8, f"Audio peak {max_db:.1f} dB exceeds -0.8 dB ceiling!"

    # Extract 8 required keyframes from jdi_edit_full.mp4:
    # 1. Frame 0 Milky Way Opener ("i can't do it")
    # 2. Cut 1 MacBook Home ("do it scared.")
    # 3. Cut 3 Graded Chalkboard ("do it sad.")
    # 4. Cut 4 Full-Bleed 3D Planetarium ("do it nervous.")
    # 5. Cut 6 Tight MacBook Problems ("do it awkwardly.")
    # 6. Cut 8 GeoGebra Figures ("do it unmotivated.")
    # 7. Outro 'just   do' Aerial City (Shot 15)
    # 8. Finale 'just   do   it.' Stormy Moon + supernovaguide.com (Shot 16)
    shots = timeline["shots"]
    picks = [
        ("1. F0 Milky Way Opener", 0),
        ("2. Cut 1 MacBook Home", shots[1]["start_frame"] + shots[1]["n_frames"] // 2),
        ("3. Cut 3 Graded Chalk", shots[3]["start_frame"] + shots[3]["n_frames"] // 2),
        ("4. Cut 4 3D Planetarium", shots[4]["start_frame"] + shots[4]["n_frames"] // 2),
        ("5. Cut 6 Tight Problems", shots[6]["start_frame"] + shots[6]["n_frames"] // 2),
        ("6. Cut 8 GeoGebra Figs", shots[8]["start_frame"] + shots[8]["n_frames"] // 2),
        ("7. Outro 'just do' City", shots[15]["start_frame"] + shots[15]["n_frames"] // 2),
        ("8. Finale Moon + URL", shots[16]["end_frame"] - 6),
    ]

    cap = cv2.VideoCapture(str(OUT_FULL))
    tiles = []
    for label, f_idx in picks:
        f_idx = max(0, min(timeline["total_frames"] - 1, f_idx))
        cap.set(cv2.CAP_PROP_POS_FRAMES, f_idx)
        ok, fr = cap.read()
        if ok:
            tile = cv2.resize(fr, (360, 640), interpolation=cv2.INTER_AREA)
            cv2.rectangle(tile, (0, 0), (360, 34), (8, 10, 16), -1)
            cv2.putText(tile, f"{label} (f{f_idx} {f_idx/FPS:.2f}s)", (8, 23), cv2.FONT_HERSHEY_SIMPLEX, 0.45, (110, 235, 255), 1, cv2.LINE_AA)
            tiles.append(tile)
    cap.release()

    grid = np.vstack([np.hstack(tiles[:4]), np.hstack(tiles[4:8])])
    kf_path = QA_DIR / "final_keyframes_qa.png"
    cv2.imwrite(str(kf_path), grid)
    print(f"[QA] Saved 8-keyframe final edit QA sheet -> {kf_path}", flush=True)


def main() -> None:
    EXPORTS_DIR.mkdir(parents=True, exist_ok=True)
    QA_DIR.mkdir(parents=True, exist_ok=True)

    timeline = json.loads(TIMELINE_JSON.read_text(encoding="utf-8"))
    total_frames = int(timeline["total_frames"])
    total_duration = total_frames / float(FPS)  # Exact 352 / 30 = 11.733333s
    t_first_cut = float(timeline["t_first_cut"])
    t_just_do_it = float(timeline["t_just_do_it"])
    shots = timeline["shots"]

    print("[Step 3] Loading prepared vertical masters & raw clips...", flush=True)
    vert_wide_home = load_frames_sequential(WORK_DIR / "vert_laptop_wide.mp4")
    vert_tight_probs = load_frames_sequential(WORK_DIR / "vert_laptop_tight.mp4")
    vert_wide_plan = load_frames_sequential(WORK_DIR / "vert_laptop_wide_planetarium.mp4")
    site_plan_vert = grade_site_vertical(load_frames_sequential(WORK_DIR / "site_planetarium_vert.mp4"), bloom_amt=0.32)
    site_figs_vert = grade_site_vertical(load_frames_sequential(WORK_DIR / "site_figures_vert.mp4"), bloom_amt=0.10)
    site_chal_vert = grade_site_vertical(load_frames_sequential(WORK_DIR / "site_challenges_vert.mp4"), bloom_amt=0.08)

    def map_seq(seq: list[np.ndarray], n_out: int, offset: int = 0) -> list[np.ndarray]:
        if len(seq) <= offset + 1:
            offset = 0
        sub = seq[offset:]
        return [sub[min(len(sub) - 1, int(round((i / max(1, n_out - 1)) * (len(sub) - 1))))] for i in range(n_out)]

    shot_buffers: list[list[np.ndarray]] = []
    for s in shots:
        n_s = int(s["n_frames"])
        src = s["source"]
        if src == "jdi_stairs_opener":
            raw = sample_video_clip(RAW_DIR / "jdi_stairs.mp4", t_start=0.2, n_out_frames=n_s, speed=1.15)
            buf = grade_stairs_opener(raw, zoom_start=1.00, zoom_end=1.08, upper_core_only=False)
        elif src == "vert_laptop_wide_home":
            buf = map_seq(vert_wide_home, n_s, offset=3)
        elif src == "jdi_trails_a1":
            raw = sample_video_clip(RAW_DIR / "jdi_trails.mp4", t_start=18.0, n_out_frames=n_s, speed=4.8)
            buf = grade_star_trails(raw, zoom_start=1.00, zoom_end=1.04)
        elif src == "jdi_chalk_a":
            raw = sample_video_clip(RAW_DIR / "jdi_chalk.mp4", t_start=0.8, n_out_frames=n_s, speed=1.5)
            buf = crop_and_grade_chalk(raw, x_center_frac=0.38, zoom_start=1.00, zoom_end=1.05)
        elif src == "site_planetarium_vert":
            buf = map_seq(site_plan_vert, n_s, offset=2)
        elif src == "jdi_trails_a2":
            raw = sample_video_clip(RAW_DIR / "jdi_trails.mp4", t_start=20.2, n_out_frames=n_s, speed=5.0)
            buf = grade_star_trails(raw, zoom_start=1.01, zoom_end=1.05)
        elif src == "vert_laptop_tight_problems":
            buf = map_seq(vert_tight_probs, n_s, offset=3)
        elif src == "jdi_chalk_b":
            raw = sample_video_clip(RAW_DIR / "jdi_chalk.mp4", t_start=5.5, n_out_frames=n_s, speed=1.6)
            buf = crop_and_grade_chalk(raw, x_center_frac=0.45, zoom_start=1.00, zoom_end=1.05)
        elif src == "site_figures_vert":
            buf = map_seq(site_figs_vert, n_s, offset=0)
        elif src == "vert_laptop_wide_planetarium":
            buf = map_seq(vert_wide_plan, n_s, offset=3)
        elif src == "jdi_chalk_c":
            raw = sample_video_clip(RAW_DIR / "jdi_chalk.mp4", t_start=10.3, n_out_frames=n_s, speed=1.5)
            buf = crop_and_grade_chalk(raw, x_center_frac=0.40, zoom_start=1.00, zoom_end=1.05)
        elif src == "site_challenges_vert":
            # Soft subtle center-band readability darkening behind y=950 serif text so POTD UI never fights text
            scrim = np.ones((HEIGHT, 1, 1), dtype=np.float32)
            for yy_i in range(850, 1050):
                d = abs(yy_i - 950) / 100.0
                scrim[yy_i, 0, 0] = 1.0 - 0.34 * max(0.0, 1.0 - d * d)
            buf = [np.clip(fr.astype(np.float32) * scrim, 0, 255).astype(np.uint8) for fr in map_seq(site_chal_vert, n_s, offset=0)]
        elif src == "jdi_trails_b":
            raw = sample_video_clip(RAW_DIR / "jdi_trails.mp4", t_start=32.8, n_out_frames=n_s, speed=5.0)
            buf = grade_star_trails(raw, zoom_start=1.00, zoom_end=1.05)
        elif src == "jdi_stairs_mw_core":
            raw = sample_video_clip(RAW_DIR / "jdi_stairs.mp4", t_start=5.6, n_out_frames=n_s, speed=3.5)
            buf = grade_stairs_opener(raw, zoom_start=1.02, zoom_end=1.10, upper_core_only=True)
        elif src == "jdi_city_a":
            raw = sample_video_clip(RAW_DIR / "jdi_city.mp4", t_start=1.0, n_out_frames=n_s, speed=1.5)
            buf = grade_aerial_city(raw, zoom_start=1.00, zoom_end=1.03, drift_y_px=-14.0)
        elif src == "jdi_city_b":
            raw = sample_video_clip(RAW_DIR / "jdi_city.mp4", t_start=12.6, n_out_frames=n_s, speed=1.5)
            buf = grade_aerial_city(raw, zoom_start=1.00, zoom_end=1.04, drift_y_px=-20.0)
        elif src == "jdi_moon_finale":
            raw = sample_video_clip(RAW_DIR / "jdi_moon.mp4", t_start=6.5, n_out_frames=n_s, speed=1.58)
            # Lift moon cleanly into y~600..850 so 'just   do   it.' sits crisp in dark storm clouds directly beneath it!
            buf = grade_stormy_moon(raw, zoom_start=1.12, zoom_end=1.18, y_anchor=0.98)
        else:
            raise ValueError(f"Unknown source key: {src}")
        assert len(buf) == n_s
        shot_buffers.append(buf)

    assembled_len = sum(len(b) for b in shot_buffers)
    assert assembled_len == total_frames, f"Frame mismatch: {assembled_len} != {total_frames}"

    # Prepare both audio tracks first
    full_music_wav = WORK_DIR / "jdi_full_ref_audio.wav"
    ig_native_wav = WORK_DIR / "jdi_ig_native_sfx.wav"
    prepare_ref_music_wav(full_music_wav, total_duration)
    synthesize_ig_native_audio(ig_native_wav, total_duration, t_first_cut, t_just_do_it)

    # Precompute exact zero-jump horizontal coordinates for 'just   do   it.'
    outro_layout = compute_outro_word_layout(font_size=44, word_gap=62, y_center=950)
    outro_pos = outro_layout["positions"]
    print(f"[Typography] Locked outro word coordinates: {outro_pos}", flush=True)

    # Render silent master video via raw BGR pipe -> libx264 CRF 18
    silent_mp4 = WORK_DIR / "jdi_edit_video_only.mp4"
    cmd_v = [
        "ffmpeg", "-y", "-v", "error",
        "-f", "rawvideo", "-vcodec", "rawvideo",
        "-pix_fmt", "bgr24", "-s", f"{WIDTH}x{HEIGHT}", "-r", str(FPS),
        "-i", "-",
        "-c:v", "libx264", "-preset", "slow", "-crf", "18",
        "-pix_fmt", "yuv420p", "-movflags", "+faststart",
        str(silent_mp4),
    ]
    proc = subprocess.Popen(cmd_v, stdin=subprocess.PIPE)
    assert proc.stdin is not None

    vig = build_vignette_mask()
    rng = np.random.default_rng(2026)

    print(f"[Step 3] Rendering {total_frames} frames ({total_duration:.4f}s @ {FPS} FPS)...", flush=True)
    global_f = 0
    for s_idx, buf in enumerate(shot_buffers):
        spec = shots[s_idx]
        role = spec["role"]
        txt = spec["text"]

        for local_f, raw_fr in enumerate(buf):
            # Subtle 1.02 -> 1.00 micro-punch on rapid middle cuts; gentle settle on finale
            scale = 1.0
            if role == "middle" and local_f < 3:
                decay = math.exp(-local_f * 0.95)
                scale = 1.0 + 0.022 * decay
            elif role == "outro_3" and local_f < 4:
                decay = math.exp(-local_f * 0.85)
                scale = 1.0 + 0.016 * decay

            if scale > 1.0005:
                cw = int(round(WIDTH / scale))
                ch = int(round(HEIGHT / scale))
                x0 = (WIDTH - cw) // 2
                y0 = (HEIGHT - ch) // 2
                fr = cv2.resize(raw_fr[y0 : y0 + ch, x0 : x0 + cw], (WIDTH, HEIGHT), interpolation=cv2.INTER_LANCZOS4)
            else:
                fr = raw_fr

            # Unified subtle dark edge vignette + ultra-fine 2% 35mm film grain
            f_arr = fr.astype(np.float32) * vig
            grain = rng.normal(0.0, 2.3, f_arr.shape).astype(np.float32)
            fr_graded = np.clip(f_arr + grain, 0.0, 255.0).astype(np.uint8)

            # Minimal lowercase ivory serif typography
            if role == "outro_1":
                fr_out = draw_serif_text(fr_graded, outro_words=outro_pos[:1], font_size=44, alpha=1.0)
            elif role == "outro_2":
                fr_out = draw_serif_text(fr_graded, outro_words=outro_pos[:2], font_size=44, alpha=1.0)
            elif role == "outro_3":
                # Smooth fade-in of understated wide-tracked tagline at y=1320px
                t_in_finale = local_f / float(FPS)
                tag_alpha = max(0.0, min(1.0, (t_in_finale - 0.22) / 0.48))
                tag_alpha = tag_alpha * tag_alpha * (3.0 - 2.0 * tag_alpha)  # smoothstep
                fr_out = draw_serif_text(
                    fr_graded,
                    outro_words=outro_pos[:3],
                    font_size=44,
                    alpha=1.0,
                    sub_tag=("free astrophysics prep · supernovaguide.com", 1320, tag_alpha),
                )
            else:
                # Opener ('“i can’t do it”' visible immediately from Frame 0!) & 13 rapid middle cuts
                fr_out = draw_serif_text(fr_graded, text=txt, y_center=950, font_size=44, alpha=1.0)

            proc.stdin.write(fr_out.tobytes())
            global_f += 1

    proc.stdin.close()
    rc = proc.wait()
    if rc != 0:
        raise RuntimeError(f"Video render ffmpeg failed rc={rc}")
    print(f"  -> Rendered silent master: {silent_mp4} ({silent_mp4.stat().st_size / (1024*1024):.2f} MB)", flush=True)

    # Mux Deliverable 1: jdi_edit_full.mp4 (exact synced ref audio)
    subprocess.run(
        [
            "ffmpeg", "-y", "-v", "error",
            "-i", str(silent_mp4),
            "-i", str(full_music_wav),
            "-map", "0:v:0", "-map", "1:a:0",
            "-c:v", "copy",
            "-c:a", "aac", "-b:a", "192k", "-ar", str(SR),
            "-shortest", "-movflags", "+faststart",
            str(OUT_FULL),
        ],
        check=True,
    )
    print(f"[Export 1] {OUT_FULL} ({OUT_FULL.stat().st_size / (1024*1024):.2f} MB)", flush=True)

    # Mux Deliverable 2: jdi_edit_ig_native.mp4 (-c:v copy + subtle dark-room ambient & soft whooshes ONLY)
    subprocess.run(
        [
            "ffmpeg", "-y", "-v", "error",
            "-i", str(silent_mp4),
            "-i", str(ig_native_wav),
            "-map", "0:v:0", "-map", "1:a:0",
            "-c:v", "copy",
            "-c:a", "aac", "-b:a", "192k", "-ar", str(SR),
            "-shortest", "-movflags", "+faststart",
            str(OUT_IG),
        ],
        check=True,
    )
    print(f"[Export 2] {OUT_IG} ({OUT_IG.stat().st_size / (1024*1024):.2f} MB)", flush=True)

    # Deliverables 3 & 4: 2 Real-frame photogenic covers + REAL 1080x1350 4:5 grid previews
    generate_covers()

    # Mandatory technical & keyframe QA
    run_qa_verification(timeline)


if __name__ == "__main__":
    main()
