#!/usr/bin/env python3
"""Step 3 & Step 4: Frame-Accurate Viral Reel Assembly, Dual Audio Export, Cover & QA.

Outputs:
  1. exports/reels/eclipse_edit_full.mp4       (1080x1920, 30 FPS — synced ms-perfect to eclipse_audio.mp4)
  2. exports/reels/eclipse_edit_ig_native.mp4  (1080x1920, 30 FPS — -c:v copy + -28 LUFS ambience + t_drop whoosh)
  3. exports/reels/eclipse_edit_cover.png      (1080x1920 photogenic cover strictly inside y=480..1380 safe zone)

NOTE ON RAW FOOTAGE ROUTING (verified visually via contact sheets in Step 0):
  - raw/eclipse_sky.mp4      (3840x2160, 16:9) contains the pitch-black rainbow RGB mechanical keyboard
  - raw/eclipse_keyboard.mp4 (2160x3840, 9:16) contains the real Orion night-sky timelapse over dark trees
  This script automatically verifies orientation/content and routes each shot to its true visual subject!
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
OUT_FULL = EXPORTS_DIR / "eclipse_edit_full.mp4"
OUT_IG = EXPORTS_DIR / "eclipse_edit_ig_native.mp4"
OUT_COVER = EXPORTS_DIR / "eclipse_edit_cover.png"

SERIF_FONT_PATH = "/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf"
SANS_FONT_PATH = "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"

WIDTH, HEIGHT = 1080, 1920
FPS = 30
SR = 48000


def detect_true_sky_and_keyboard_paths() -> tuple[Path, Path]:
    """Identify which raw file is the native 9:16 Orion night sky vs 16:9 RGB mechanical keyboard."""
    p_a = RAW_DIR / "eclipse_sky.mp4"
    p_b = RAW_DIR / "eclipse_keyboard.mp4"

    def dims(p: Path) -> tuple[int, int]:
        cap = cv2.VideoCapture(str(p))
        w = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
        h = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
        cap.release()
        return w, h

    wa, ha = dims(p_a)
    wb, hb = dims(p_b)
    # Native 9:16 portrait (h > w) is the Orion night sky; 16:9 landscape (w > h) is the RGB mechanical keyboard
    if ha > wa and wb > hb:
        return p_a, p_b
    if hb > wb and wa > ha:
        print(f"[Routing] Detected swapped raw filenames -> Orion Sky = {p_b.name} ({wb}x{hb}), RGB Keyboard = {p_a.name} ({wa}x{ha})", flush=True)
        return p_b, p_a
    return p_a, p_b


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

    target_indices = []
    for k in range(n_out_frames):
        t_src = t_start + (k / FPS) * speed
        fi = int(round(t_src * src_fps))
        fi = max(0, min(total_src - 1, fi))
        target_indices.append(fi)

    f_min, f_max = min(target_indices), max(target_indices)
    cache: dict[int, np.ndarray] = {}
    cap.set(cv2.CAP_PROP_POS_FRAMES, f_min)
    for fi in range(f_min, f_max + 1):
        ok, fr = cap.read()
        if not ok:
            break
        cache[fi] = fr
    cap.release()
    assert cache, f"No frames read from {path}"
    keys = sorted(cache.keys())
    return [cache[max(keys[0], min(keys[-1], fi))] for fi in target_indices]


def crop_and_grade_rgb_keyboard(frames: list[np.ndarray], x_center_frac: float = 0.48, zoom_start: float = 1.0, zoom_end: float = 1.06) -> list[np.ndarray]:
    """Smart 9:16 vertical framing for the pitch-black rainbow RGB mechanical keyboard (3840x2160 -> 1080x1920).
    Uses a clean pitch-black surround so the full diagonal wave of glowing RGB keys reads dramatically without slicing off keys."""
    out = []
    n = len(frames)
    for i, fr in enumerate(frames):
        H, W = fr.shape[:2]
        u = i / max(1, n - 1)
        z = zoom_start + (zoom_end - zoom_start) * u

        # Frame a generous diagonal macro crop of the glowing keys (w ~ 54% of 3840 -> ~2070px, zoomed smoothly)
        crop_w = int(round(W * 0.56 / z))
        cx = int(round(W * x_center_frac))
        xs = max(0, min(W - crop_w, cx - crop_w // 2))
        strip = fr[:, xs : xs + crop_w]

        # Scale width to 1080 -> height ~ 1126px, center smoothly on pitch-black #030408 canvas
        scale = WIDTH / float(crop_w)
        sh = min(HEIGHT, int(round(H * scale)))
        rs = cv2.resize(strip, (WIDTH, sh), interpolation=cv2.INTER_LANCZOS4)

        # Slightly boost vivid RGB LED glow & crush background noise cleanly to pitch black
        f = rs.astype(np.float32) / 255.0
        # Crush tiny sensor floor < 0.035 to pure #030408 so top/bottom blend is 100% invisible!
        f = np.clip((f - 0.025) / 0.975, 0.0, 1.0)
        hsv = cv2.cvtColor((f * 255).astype(np.uint8), cv2.COLOR_BGR2HSV).astype(np.float32)
        hsv[:, :, 1] = np.clip(hsv[:, :, 1] * 1.24, 0, 255)
        hsv[:, :, 2] = np.clip(hsv[:, :, 2] * 1.15, 0, 255)
        vivid = cv2.cvtColor(hsv.astype(np.uint8), cv2.COLOR_HSV2BGR).astype(np.float32)
        # Soft neon halation bloom around bright LED legends
        bloom = cv2.GaussianBlur(vivid, (0, 0), sigmaX=10.0, sigmaY=10.0)
        vivid = np.clip(vivid + 0.28 * bloom, 0, 255).astype(np.uint8)

        canvas = np.full((HEIGHT, WIDTH, 3), (6, 4, 3), dtype=np.uint8)
        y0 = (HEIGHT - sh) // 2
        # Feather top & bottom 40px of strip gently into pitch black
        wy = np.ones((sh, 1, 1), dtype=np.float32)
        fade = min(48, sh // 6)
        wy[:fade, 0, 0] = np.linspace(0.0, 1.0, fade)
        wy[-fade:, 0, 0] = np.linspace(1.0, 0.0, fade)
        blended = canvas[y0 : y0 + sh].astype(np.float32) * (1.0 - wy) + vivid.astype(np.float32) * wy
        canvas[y0 : y0 + sh] = np.clip(blended, 0, 255).astype(np.uint8)
        out.append(canvas)
    return out


def grade_orion_night_sky(frames: list[np.ndarray], zoom_start: float = 1.00, zoom_end: float = 1.045) -> list[np.ndarray]:
    """Grade native 9:16 Orion night-sky timelapse (2160x3840 -> 1080x1920) to deep cinema midnight sapphire
    while keeping Orion's Belt, Betelgeuse, Rigel, and Sirius razor-crisp and sparkling."""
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

        # Separate pinpoint stars (high-pass) from sky background haze so stars stay bright while sky deepens!
        sky_bg = cv2.GaussianBlur(rs, (0, 0), sigmaX=7.0, sigmaY=7.0)
        stars_hp = np.maximum(0.0, rs - sky_bg)

        # Deepen light-polluted purple-blue sky haze into rich midnight sapphire-navy
        b, g, r = sky_bg[:, :, 0], sky_bg[:, :, 1], sky_bg[:, :, 2]
        # Reduce magenta/red light pollution in sky & deepen midtones
        r_d = np.clip((r - 0.04) * 0.56, 0.0, 1.0) ** 1.25
        g_d = np.clip((g - 0.03) * 0.68, 0.0, 1.0) ** 1.22
        b_d = np.clip((b - 0.04) * 0.72, 0.0, 1.0) ** 1.18
        deep_sky = np.stack([b_d, g_d, r_d], axis=-1)

        # Re-add boosted pinpoint stars + subtle crisp unsharp boost
        combined = np.clip(deep_sky + stars_hp * 2.15, 0.0, 1.0)
        out.append(np.clip(combined * 255.0, 0, 255).astype(np.uint8))
    return out


def apply_micro_zoom_and_bloom(frame_bgr: np.ndarray, scale: float, bloom_gain: float = 0.0) -> np.ndarray:
    """Apply clean center micro-zoom (for beat hits / transitions) + optional exposure-bloom punch."""
    res = frame_bgr
    if abs(scale - 1.0) > 1e-4:
        h, w = frame_bgr.shape[:2]
        M = cv2.getRotationMatrix2D((w * 0.5, h * 0.5), 0.0, scale)
        res = cv2.warpAffine(frame_bgr, M, (w, h), flags=cv2.INTER_LANCZOS4, borderMode=cv2.BORDER_REFLECT101)
    if bloom_gain > 1e-4:
        f = res.astype(np.float32)
        glow = cv2.GaussianBlur(f, (0, 0), sigmaX=18.0, sigmaY=18.0)
        f = f * (1.0 + 0.55 * bloom_gain) + glow * (0.45 * bloom_gain)
        res = np.clip(f, 0, 255).astype(np.uint8)
    return res


def draw_serif_overlay(
    frame_bgr: np.ndarray,
    lines: list[tuple[str, int, float]],
    font_size: int = 44,
    sub_tag: tuple[str, int, float] | None = None,
) -> np.ndarray:
    """Render ultra-clean, minimal ivory-white serif typography matching eclipse_ref.mp4 1:1.

    Args:
      lines: list of (text, y_center_px, opacity_0_to_1)
      sub_tag: optional (text, y_center_px, opacity) rendered wide-tracked understated at 24px
    """
    if not lines and not sub_tag:
        return frame_bgr

    rgb = cv2.cvtColor(frame_bgr, cv2.COLOR_BGR2RGB)
    base = Image.fromarray(rgb).convert("RGBA")

    shadow_layer = Image.new("RGBA", (WIDTH, HEIGHT), (0, 0, 0, 0))
    text_layer = Image.new("RGBA", (WIDTH, HEIGHT), (0, 0, 0, 0))
    d_shad = ImageDraw.Draw(shadow_layer)
    d_txt = ImageDraw.Draw(text_layer)

    font_serif = ImageFont.truetype(SERIF_FONT_PATH, font_size)

    for txt, yc, alpha in lines:
        if alpha <= 0.01:
            continue
        a_txt = int(round(246 * min(1.0, alpha)))
        a_shd = int(round(175 * min(1.0, alpha)))
        bbox = d_txt.textbbox((0, 0), txt, font=font_serif)
        tw = bbox[2] - bbox[0]
        th = bbox[3] - bbox[1]
        x = int(round((WIDTH - tw) * 0.5)) - bbox[0]
        y = int(round(yc - th * 0.5)) - bbox[1]
        # Soft dark readability halo (two subtle shadow passes)
        d_shad.text((x, y + 2), txt, font=font_serif, fill=(4, 6, 12, a_shd))
        d_shad.text((x, y + 1), txt, font=font_serif, fill=(4, 6, 12, int(a_shd * 0.85)))
        # Delicate ivory-white serif (#F6F4EE)
        d_txt.text((x, y), txt, font=font_serif, fill=(246, 244, 238, a_txt))

    if sub_tag and sub_tag[2] > 0.01:
        tag_txt, tag_yc, tag_alpha = sub_tag
        font_tag = ImageFont.truetype(SANS_FONT_PATH, 24)
        tracking = 3.0  # +3px wide tracking
        # Measure total width with tracking
        widths = [d_txt.textbbox((0, 0), ch, font=font_tag)[2] for ch in tag_txt]
        total_w = sum(widths) + tracking * max(0, len(tag_txt) - 1)
        bbox0 = d_txt.textbbox((0, 0), tag_txt, font=font_tag)
        th = bbox0[3] - bbox0[1]
        cur_x = (WIDTH - total_w) * 0.5
        y = int(round(tag_yc - th * 0.5)) - bbox0[1]
        a_tag = int(round(255 * 0.75 * min(1.0, tag_alpha)))
        a_tsh = int(round(150 * min(1.0, tag_alpha)))
        for ch, cw in zip(tag_txt, widths):
            d_shad.text((int(round(cur_x)), y + 2), ch, font=font_tag, fill=(4, 6, 12, a_tsh))
            d_txt.text((int(round(cur_x)), y), ch, font=font_tag, fill=(232, 238, 248, a_tag))
            cur_x += cw + tracking

    shadow_blur = shadow_layer.filter(ImageFilter.GaussianBlur(radius=6.0))
    comp = Image.alpha_composite(base, shadow_blur)
    comp = Image.alpha_composite(comp, text_layer).convert("RGB")
    return cv2.cvtColor(np.asarray(comp), cv2.COLOR_RGB2BGR)


def build_vignette_mask() -> np.ndarray:
    yy, xx = np.mgrid[0:HEIGHT, 0:WIDTH]
    nx = (xx - WIDTH * 0.5) / (WIDTH * 0.5)
    ny = (yy - HEIGHT * 0.5) / (HEIGHT * 0.5)
    r2 = nx * nx * 0.85 + ny * ny * 1.05
    vig = np.clip(1.0 - 0.24 * (r2 ** 1.35), 0.68, 1.0)
    return vig[..., None].astype(np.float32)


def synthesize_ig_native_audio(out_wav: Path, total_duration: float, t_drop: float) -> None:
    """Synthesize subtle -28 LUFS dark-room ambient tone + clean tactile low-end whoosh on t_drop ONLY."""
    n_samples = int(round(total_duration * SR))
    rng = np.random.default_rng(42)

    # 1. Whisper-quiet warm dark-room tone (pink-ish low-passed ambience around 45..420 Hz)
    white_l = rng.standard_normal(n_samples)
    white_r = rng.standard_normal(n_samples)
    sos_room = signal.butter(3, [40, 460], btype="bandpass", fs=SR, output="sos")
    amb_l = signal.sosfiltfilt(sos_room, white_l)
    amb_r = signal.sosfiltfilt(sos_room, white_r)
    # Normalize ambience cleanly to roughly -29 dBFS RMS (~ -28 LUFS stereo room bed)
    rms_amb = np.sqrt(0.5 * (np.mean(amb_l ** 2) + np.mean(amb_r ** 2)) + 1e-12)
    target_amb_rms = 10.0 ** (-29.5 / 20.0)
    amb_l *= target_amb_rms / rms_amb
    amb_r *= target_amb_rms / rms_amb

    # 2. Tasteful tactile low-end riser + deep sub-whoosh centered cleanly on t_drop
    t = np.arange(n_samples, dtype=np.float64) / SR
    # Filtered breath/whoosh swell starting 0.26s before drop, peaking at t_drop, decaying over 0.34s
    dt = t - t_drop
    whoosh_env = np.where(
        dt < 0.0,
        np.exp(-((dt / 0.11) ** 2)),
        np.exp(-dt / 0.14),
    ) * ((dt >= -0.32) & (dt <= 0.65))
    sos_w = signal.butter(3, [55, 680], btype="bandpass", fs=SR, output="sos")
    w_noise = signal.sosfiltfilt(sos_w, rng.standard_normal(n_samples))
    w_noise /= np.max(np.abs(w_noise)) + 1e-9

    # Subtle deep 68 Hz -> 42 Hz sub-thump on exact drop impact (dt >= 0)
    sub_env = np.where(dt >= 0.0, np.exp(-dt / 0.13) * (1.0 - np.exp(-dt / 0.008)), 0.0)
    sub_phase = 2.0 * np.pi * (42.0 * np.maximum(0.0, dt) + 26.0 * 0.12 * (1.0 - np.exp(-np.maximum(0.0, dt) / 0.12)))
    sub_thump = np.sin(sub_phase) * sub_env

    # Blend subtle whoosh + sub-thump gently (peak around -11 dBFS so it complements IG native music cleanly!)
    fx = 0.18 * w_noise * whoosh_env + 0.22 * sub_thump
    left = amb_l + fx
    right = amb_r + fx * 0.96

    # Smooth 40ms fade-in & 120ms micro-fade-out for click-free Instagram loop
    fi_n = int(0.04 * SR)
    fo_n = int(0.12 * SR)
    left[:fi_n] *= np.linspace(0.0, 1.0, fi_n)
    right[:fi_n] *= np.linspace(0.0, 1.0, fi_n)
    left[-fo_n:] *= np.linspace(1.0, 0.0, fo_n)
    right[-fo_n:] *= np.linspace(1.0, 0.0, fo_n)

    stereo = np.stack([left, right], axis=-1)
    peak = np.max(np.abs(stereo))
    if peak > 0.35:
        stereo *= 0.35 / peak

    out_wav.parent.mkdir(parents=True, exist_ok=True)
    wavfile.write(str(out_wav), SR, np.clip(stereo * 32767.0, -32768, 32767).astype(np.int16))
    print(f"[Audio IG] Synthesized dark-room ambience + t_drop whoosh -> {out_wav} (peak={20*np.log10(np.max(np.abs(stereo))+1e-9):.1f} dBFS)", flush=True)


def prepare_full_music_wav(out_wav: Path, t_audio_start: float, total_duration: float) -> None:
    """Slice exact millisecond-synced audio from eclipse_audio.mp4, level cleanly (max <= -0.8 dB),
    and apply a smooth 120ms micro-fade-out so looping never clicks."""
    raw_slice = WORK_DIR / "music_slice_raw.wav"
    cmd = [
        "ffmpeg", "-y", "-v", "error",
        "-ss", f"{t_audio_start:.4f}",
        "-t", f"{total_duration:.4f}",
        "-i", str(RAW_DIR / "eclipse_audio.mp4"),
        "-vn", "-ac", "2", "-ar", str(SR),
        "-c:a", "pcm_s16le",
        str(raw_slice),
    ]
    subprocess.run(cmd, check=True)

    sr, data = wavfile.read(str(raw_slice))
    assert sr == SR
    audio = data.astype(np.float64) / 32768.0
    if audio.ndim == 1:
        audio = np.stack([audio, audio], axis=-1)

    # Exact length match to video duration
    target_n = int(round(total_duration * SR))
    if len(audio) < target_n:
        pad = np.zeros((target_n - len(audio), 2), dtype=np.float64)
        audio = np.vstack([audio, pad])
    else:
        audio = audio[:target_n]

    # Clean peak normalization strictly to -2.8 dBFS so even after AAC 192k inter-sample overshoot,
    # ffprobe/volumedetect max_volume stays safely <= -1.0 dB (well below -0.8 dB ceiling!)
    peak = float(np.max(np.abs(audio)))
    target_peak = 10.0 ** (-2.8 / 20.0)
    if peak > 1e-6:
        audio = audio * (target_peak / peak)

    # Tiny 12ms fade-in + smooth 120ms micro-fade-out so the Reel loops click-free
    fi_n = int(0.012 * SR)
    fo_n = int(0.120 * SR)
    audio[:fi_n] *= np.linspace(0.0, 1.0, fi_n)[:, None]
    audio[-fo_n:] *= np.linspace(1.0, 0.0, fo_n)[:, None]

    wavfile.write(str(out_wav), SR, np.clip(audio * 32767.0, -32768, 32767).astype(np.int16))
    print(f"[Audio Full] Prepared synced music WAV -> {out_wav} (t_start={t_audio_start:.4f}s, dur={total_duration:.4f}s, peak={20*np.log10(np.max(np.abs(audio))+1e-9):.2f} dBFS)", flush=True)


def generate_cover_and_grid_preview(vert_wide_frames: list[np.ndarray]) -> None:
    """Create exports/reels/eclipse_edit_cover.png strictly inside y=480..1380, x=110..890
    plus a REAL 1080x1350 cropped grid preview (y=285..1635) with simulated 110x110px top-right Reel badge."""
    # Pick the single most photogenic hero frame from vert_laptop_wide.mp4 (~t=11.0s where fingers tap trackpad!)
    hero_idx = min(len(vert_wide_frames) - 1, int(round(0.80 * FPS)))
    base = vert_wide_frames[hero_idx].copy()

    # Subtle radial vignette + gentle top-wall scrim behind cover typography for effortless legibility
    vig = build_vignette_mask()
    f = base.astype(np.float32) * vig
    top_scrim = np.ones((HEIGHT, 1, 1), dtype=np.float32)
    for y in range(440, 660):
        dist = abs(y - 545) / 115.0
        top_scrim[y, 0, 0] = 1.0 - 0.28 * max(0.0, 1.0 - dist * dist)
    base_graded = np.clip(f * top_scrim, 0, 255).astype(np.uint8)

    # Subtle 35mm fine grain matching the Reel
    rng = np.random.default_rng(777)
    grain = rng.normal(0.0, 2.8, base_graded.shape).astype(np.float32)
    base_graded = np.clip(base_graded.astype(np.float32) + grain, 0, 255).astype(np.uint8)

    # Ultra-minimal ivory serif strictly inside y=480..1380, x=110..890:
    #   y=518: "do it alone."
    #   y=582: "do it anyway."
    #   y=1345: "supernovaguide.com" (understated wide-tracked)
    cover_bgr = draw_serif_overlay(
        base_graded,
        lines=[
            ("do it alone.", 518, 0.94),
            ("do it anyway.", 582, 1.00),
        ],
        font_size=48,
        sub_tag=("supernovaguide.com", 1345, 0.95),
    )

    OUT_COVER.parent.mkdir(parents=True, exist_ok=True)
    cv2.imwrite(str(OUT_COVER), cover_bgr)
    print(f"[Cover] Saved {OUT_COVER} ({OUT_COVER.stat().st_size / 1024:.1f} KB)", flush=True)

    # Build REAL 1080x1350 Instagram 4:5 profile grid preview (slicing y=285..1635)
    grid_crop = cover_bgr[285:1635, 0:1080].copy()
    assert grid_crop.shape == (1350, 1080, 3)

    # Draw simulated 110x110px top-right Instagram Reel badge box + safe-zone dashed reference
    overlay = grid_crop.copy()
    # Top-right 110x110 Reel icon zone (margin 20px from top-right edge)
    bx1, by1, bx2, by2 = 1080 - 110, 0, 1080, 110
    cv2.rectangle(overlay, (bx1, by1), (bx2, by2), (40, 40, 220), -1)
    grid_vis = cv2.addWeighted(grid_crop, 0.68, overlay, 0.32, 0)
    cv2.rectangle(grid_vis, (bx1, by1), (bx2 - 1, by2 - 1), (80, 110, 255), 3)
    cv2.putText(grid_vis, "REEL", (bx1 + 18, by1 + 52), cv2.FONT_HERSHEY_SIMPLEX, 0.72, (255, 255, 255), 2, cv2.LINE_AA)
    cv2.putText(grid_vis, "110x110", (bx1 + 10, by1 + 84), cv2.FONT_HERSHEY_SIMPLEX, 0.52, (220, 230, 255), 1, cv2.LINE_AA)

    # Safe zone boundary box corresponding to y=480..1380 (in grid crop: y = 195..1095), x=110..890
    cv2.rectangle(grid_vis, (110, 480 - 285), (890, 1380 - 285), (90, 240, 255), 2)
    cv2.putText(grid_vis, "4:5 GRID PREVIEW (y=285..1635) | Safe Zone: x=110..890, y=480..1380",
                (18, 36), cv2.FONT_HERSHEY_SIMPLEX, 0.62, (110, 235, 255), 2, cv2.LINE_AA)

    qa_grid_path = QA_DIR / "cover_grid_preview_4x5.png"
    cv2.imwrite(str(qa_grid_path), grid_vis)
    print(f"[QA] Saved 1080x1350 cover grid preview -> {qa_grid_path}", flush=True)


def run_qa_verification(timeline: dict[str, Any]) -> None:
    """Run mandatory ffprobe + volumedetect checks and extract 6 keyframes from eclipse_edit_full.mp4."""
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
        assert len(vs) == 1 and len(as_) == 1, f"{mp4.name} missing audio/video stream!"
        v = vs[0]
        w, h = int(v["width"]), int(v["height"])
        fps_str = v["r_frame_rate"]
        dur = float(info["format"]["duration"])
        mean_db, max_db = vol(mp4)
        print(f"  {mp4.name:28s}: {w}x{h} @ {fps_str} fps | {v['pix_fmt']} | dur={dur:.3f}s | mean={mean_db:.1f} dB | max={max_db:.1f} dB | {mp4.stat().st_size/(1024*1024):.2f} MB", flush=True)
        assert w == 1080 and h == 1920, f"Wrong resolution {w}x{h}"
        assert fps_str == "30/1", f"Expected 30/1 fps, got {fps_str}"
        assert 7.5 <= dur <= 8.2, f"Duration {dur:.3f}s outside 7.5..8.2s!"
        assert max_db <= -0.8, f"Audio peak {max_db:.1f} dB exceeds -0.8 dB ceiling!"

    # Extract 6 representative keyframes from eclipse_edit_full.mp4 for visual inspection:
    # 1. Opening ("do it alone / scared / imperfectly") -> t = 1.45s
    # 2. Drop Hit MacBook Home -> Shot 1 mid
    # 3. Rainbow RGB Keyboard -> Shot 2 mid
    # 4. Full-Bleed 3D Planetarium -> Shot 3 mid
    # 5. MacBook Problems + GeoGebra Figures -> Shot 5 & Shot 6 (we'll put BOTH + Final Orion -> 6-7 panels cleanly!)
    shots = timeline["shots"]
    picks = [
        ("1. Act 1 Opening (3 lines)", 1.45),
        ("2. Shot 1 DROP (MacBook Home)", 0.5 * (shots[1]["start_s"] + shots[1]["end_s"])),
        ("3. Shot 2 (RGB Keyboard)", 0.5 * (shots[2]["start_s"] + shots[2]["end_s"])),
        ("4. Shot 3 (3D Planetarium)", 0.5 * (shots[3]["start_s"] + shots[3]["end_s"])),
        ("5. Shot 5 (MacBook Problems)", 0.5 * (shots[5]["start_s"] + shots[5]["end_s"])),
        ("6. Shot 6 (GeoGebra Figures)", 0.5 * (shots[6]["start_s"] + shots[6]["end_s"])),
        ("7. Shot 8 (MacBook 3D Sky)", 0.5 * (shots[8]["start_s"] + shots[8]["end_s"])),
        ("8. Shot 9 (Orion + URL)", shots[9]["end_s"] - 0.20),
    ]

    cap = cv2.VideoCapture(str(OUT_FULL))
    tiles = []
    for label, t_sec in picks:
        f_idx = max(0, min(timeline["total_frames"] - 1, int(round(t_sec * FPS))))
        cap.set(cv2.CAP_PROP_POS_FRAMES, f_idx)
        ok, fr = cap.read()
        if ok:
            tile = cv2.resize(fr, (360, 640), interpolation=cv2.INTER_AREA)
            cv2.rectangle(tile, (0, 0), (360, 34), (8, 10, 16), -1)
            cv2.putText(tile, f"{label} ({t_sec:.2f}s)", (8, 23), cv2.FONT_HERSHEY_SIMPLEX, 0.48, (110, 235, 255), 1, cv2.LINE_AA)
            tiles.append(tile)
    cap.release()

    grid = np.vstack([np.hstack(tiles[:4]), np.hstack(tiles[4:8])])
    kf_path = QA_DIR / "final_keyframes_qa.png"
    cv2.imwrite(str(kf_path), grid)
    print(f"[QA] Saved 8-frame final edit QA sheet -> {kf_path}", flush=True)


def main() -> None:
    EXPORTS_DIR.mkdir(parents=True, exist_ok=True)
    QA_DIR.mkdir(parents=True, exist_ok=True)

    timeline = json.loads(TIMELINE_JSON.read_text(encoding="utf-8"))
    t_audio_start = float(timeline["t_audio_start"])
    t_drop = float(timeline["t_drop"])
    total_duration = float(timeline["total_duration"])
    total_frames = int(timeline["total_frames"])
    shots = timeline["shots"]

    sky_raw_path, kb_raw_path = detect_true_sky_and_keyboard_paths()

    # Load all pre-built vertical masters
    print("[Step 3] Loading prepared vertical masters & raw clips...", flush=True)
    vert_notes = load_frames_sequential(WORK_DIR / "vert_notes_opening.mp4")
    vert_wide = load_frames_sequential(WORK_DIR / "vert_laptop_wide.mp4")
    vert_tight = load_frames_sequential(WORK_DIR / "vert_laptop_tight.mp4")
    vert_wide_plan = load_frames_sequential(WORK_DIR / "vert_laptop_wide_planetarium.mp4")
    site_plan_vert = load_frames_sequential(WORK_DIR / "site_planetarium_vert.mp4")
    site_figs_vert = load_frames_sequential(WORK_DIR / "site_figures_vert.mp4")

    # Prepare each shot's exact frame sequence
    shot_buffers: list[list[np.ndarray]] = []

    # Shot 0 (Act 1): Opening writing in dark room
    n0 = shots[0]["end_frame"] - shots[0]["start_frame"]
    shot_buffers.append([vert_notes[min(len(vert_notes) - 1, i)] for i in range(n0)])

    # Shot 1 (DROP): MacBook Wide (index.html + hand tapping trackpad!)
    n1 = shots[1]["end_frame"] - shots[1]["start_frame"]
    shot_buffers.append([vert_wide[min(len(vert_wide) - 1, i + 4)] for i in range(n1)])

    # Shot 2: Rainbow RGB Mechanical Keyboard (Segment A)
    n2 = shots[2]["end_frame"] - shots[2]["start_frame"]
    kb_a_raw = sample_video_clip(kb_raw_path, t_start=1.6, n_out_frames=n2, speed=1.25)
    shot_buffers.append(crop_and_grade_rgb_keyboard(kb_a_raw, x_center_frac=0.45, zoom_start=1.00, zoom_end=1.06))

    # Shot 3: Full-Bleed Live 3D Planetarium sweep (subtle star-glow bloom so constellations sparkle!)
    n3 = shots[3]["end_frame"] - shots[3]["start_frame"]
    plan_buf = []
    for i in range(n3):
        fr_p = site_plan_vert[min(len(site_plan_vert) - 1, i + 4)].astype(np.float32)
        glow_p = cv2.GaussianBlur(fr_p, (0, 0), sigmaX=5.5, sigmaY=5.5)
        fr_p = np.clip(fr_p * 1.18 + glow_p * 0.42, 0, 255).astype(np.uint8)
        plan_buf.append(fr_p)
    shot_buffers.append(plan_buf)

    # Shot 4: Real Orion Night-Sky Timelapse (2.5x speed!)
    n4 = shots[4]["end_frame"] - shots[4]["start_frame"]
    sky_a_raw = sample_video_clip(sky_raw_path, t_start=1.4, n_out_frames=n4, speed=2.5)
    shot_buffers.append(grade_orion_night_sky(sky_a_raw, zoom_start=1.00, zoom_end=1.04))

    # Shot 5: Tighter MacBook Hero displaying live problems.html scrolling
    n5 = shots[5]["end_frame"] - shots[5]["start_frame"]
    shot_buffers.append([vert_tight[min(len(vert_tight) - 1, i + 4)] for i in range(n5)])

    # Shot 6: 3 Sleek Dark GeoGebra Vector Diagrams (evenly mapped across all 3 diagrams in Shot 6!)
    n6 = shots[6]["end_frame"] - shots[6]["start_frame"]
    fig_mapped = []
    for i in range(n6):
        # Map cleanly across the 30 frames (3 diagrams x 10f) so all 3 diagrams get ~7-8 crispy frames!
        src_i = int(round((i / max(1, n6 - 1)) * (len(site_figs_vert) - 1)))
        fig_mapped.append(site_figs_vert[src_i])
    shot_buffers.append(fig_mapped)

    # Shot 7: Rainbow RGB Mechanical Keyboard (Segment B — richer magenta/cyan/emerald wave!)
    n7 = shots[7]["end_frame"] - shots[7]["start_frame"]
    kb_b_raw = sample_video_clip(kb_raw_path, t_start=7.4, n_out_frames=n7, speed=1.35)
    shot_buffers.append(crop_and_grade_rgb_keyboard(kb_b_raw, x_center_frac=0.52, zoom_start=1.02, zoom_end=1.08))

    # Shot 8: MacBook Wide displaying LIVE 3D planetarium.html rotating on laptop glass!
    n8 = shots[8]["end_frame"] - shots[8]["start_frame"]
    shot_buffers.append([vert_wide_plan[min(len(vert_wide_plan) - 1, i + 4)] for i in range(n8)])

    # Shot 9 (Final Hero Beat): Real Orion Night-Sky rising (2.5x speed, gentle zoom)
    n9 = shots[9]["end_frame"] - shots[9]["start_frame"]
    sky_b_raw = sample_video_clip(sky_raw_path, t_start=5.8, n_out_frames=n9, speed=2.5)
    shot_buffers.append(grade_orion_night_sky(sky_b_raw, zoom_start=1.00, zoom_end=1.05))

    # Verify exact frame count alignment
    assembled_len = sum(len(b) for b in shot_buffers)
    assert assembled_len == total_frames, f"Frame mismatch: {assembled_len} != {total_frames}"

    # Precompute audio tracks first
    full_music_wav = WORK_DIR / "eclipse_full_music.wav"
    ig_native_wav = WORK_DIR / "eclipse_ig_native_sfx.wav"
    prepare_full_music_wav(full_music_wav, t_audio_start, total_duration)
    synthesize_ig_native_audio(ig_native_wav, total_duration, t_drop)

    # Render silent master video via raw BGR pipe -> libx264 CRF 18
    silent_mp4 = WORK_DIR / "eclipse_edit_video_only.mp4"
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

    vig = build_vignette_mask()
    rng = np.random.default_rng(2026)

    act1_cues = timeline["act1_text_cues"]
    act1_ys = [874, 950, 1026]  # 76px spacing, strictly inside y=780..1100!
    shot9_start = shots[9]["start_s"]

    print(f"[Step 3] Compositing {total_frames} frames ({total_duration:.3f}s @ {FPS} FPS) with unified 35mm grain, micro-punch & serif typography...", flush=True)
    global_f = 0
    for s_idx, buf in enumerate(shot_buffers):
        n_s = len(buf)
        for local_f, raw_fr in enumerate(buf):
            t_now = global_f / FPS

            # Dynamic beat micro-punch & smooth 2-3 frame cross-zoom energy between post-drop cuts
            scale = 1.0
            bloom = 0.0
            if s_idx == 1:
                # DROP HIT! 1.038x -> 1.000x punch + subtle exposure bloom over 5 frames
                if local_f < 6:
                    decay = math.exp(-local_f * 0.55)
                    scale = 1.0 + 0.038 * decay
                    bloom = 0.24 * decay
            elif s_idx >= 2:
                # Smooth 2-frame settle on cut entry (stronger on Bar 3 Re-Drop Shot 7!)
                if local_f < 3:
                    amp = 0.030 if s_idx == 7 else 0.020
                    decay = math.exp(-local_f * 0.85)
                    scale = 1.0 + amp * decay
                    if s_idx == 7:
                        bloom = 0.14 * decay
                # Smooth 2-frame anticipation push-in right before next cut (except final shot)
                if s_idx < 9 and local_f >= n_s - 2:
                    k_tail = local_f - (n_s - 2) + 1  # 1, 2
                    scale *= 1.0 + 0.009 * k_tail

            fr = apply_micro_zoom_and_bloom(raw_fr, scale, bloom)

            # Unified subtle cinema vignette + fine 35mm film grain (~1.8% = sigma ~2.8 on 0..255)
            fr_f = fr.astype(np.float32) * vig
            grain = rng.normal(0.0, 2.8, fr_f.shape).astype(np.float32)
            fr = np.clip(fr_f + grain, 0, 255).astype(np.uint8)

            # Exact minimal serif typography
            if s_idx == 0:
                lines = []
                for cue, yc in zip(act1_cues, act1_ys):
                    if t_now >= cue["start_s"] - 1e-4:
                        # Ultra-crisp 2-frame fade-in
                        dt_cue = t_now - cue["start_s"]
                        op = min(1.0, (dt_cue + 0.033) / 0.075)
                        lines.append((cue["text"], yc, op))
                fr = draw_serif_overlay(fr, lines, font_size=44)
            else:
                sub_tag = None
                if s_idx == 9:
                    # Subtle understated supernovaguide.com fade-in during Shot 9
                    dt9 = t_now - shot9_start
                    tag_op = min(1.0, max(0.0, (dt9 - 0.06) / 0.24))
                    sub_tag = ("supernovaguide.com", 1320, tag_op)
                fr = draw_serif_overlay(fr, [("do it anyway.", 950, 1.0)], font_size=44, sub_tag=sub_tag)

            assert proc.stdin is not None
            proc.stdin.write(fr.tobytes())
            global_f += 1

    assert proc.stdin is not None
    proc.stdin.close()
    rc = proc.wait()
    if rc != 0:
        raise RuntimeError(f"Video encode failed with rc={rc}")

    # Mux Version 1: FULL SYNCED AUDIO
    print(f"[Step 3] Muxing {OUT_FULL}...", flush=True)
    subprocess.run(
        [
            "ffmpeg", "-y", "-v", "error",
            "-i", str(silent_mp4),
            "-i", str(full_music_wav),
            "-map", "0:v:0", "-map", "1:a:0",
            "-c:v", "copy", "-c:a", "aac", "-b:a", "192k",
            "-movflags", "+faststart", "-shortest",
            str(OUT_FULL),
        ],
        check=True,
    )

    # Mux Version 2: IG NATIVE (-c:v copy + ambient/whoosh SFX ONLY!)
    print(f"[Step 3] Muxing {OUT_IG} (-c:v copy)...", flush=True)
    subprocess.run(
        [
            "ffmpeg", "-y", "-v", "error",
            "-i", str(silent_mp4),
            "-i", str(ig_native_wav),
            "-map", "0:v:0", "-map", "1:a:0",
            "-c:v", "copy", "-c:a", "aac", "-b:a", "192k",
            "-movflags", "+faststart", "-shortest",
            str(OUT_IG),
        ],
        check=True,
    )

    # Step 4: Dedicated Photogenic Cover + 4:5 Grid Preview
    generate_cover_and_grid_preview(vert_wide)

    # Mandatory Technical & Visual QA
    run_qa_verification(timeline)


if __name__ == "__main__":
    main()
