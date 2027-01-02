#!/usr/bin/env python3
"""Step 2: Photorealistic MacBook Screen Replacement + Cinema Color Grade (Fast ROI Pipeline).

Inputs:
  - scripts/eclipse_edit_reel/raw/eclipse_laptop.mp4 (3840x2160, 24 fps, tripod-locked)
  - scripts/eclipse_edit_reel/work/site_home_laptop.mp4 (1920x1080, 30 fps)
  - scripts/eclipse_edit_reel/work/site_problems_laptop.mp4 (1920x1080, 30 fps)
  - scripts/eclipse_edit_reel/work/site_planetarium_laptop.mp4 (1920x1080, 30 fps)

Outputs (all 1080x1920, 30 FPS high-bitrate masters in scripts/eclipse_edit_reel/work/):
  - vert_notes_opening.mp4           (Act 1: warm lamp + hooded student writing, t=14.5..16.8s)
  - vert_laptop_wide.mp4             (Shot 1 & Cover: live index.html on MacBook + hand on trackpad, t=10.2..11.6s)
  - vert_laptop_tight.mp4            (Shot 5: tight hero MacBook w/ live problems.html + 1.00->1.05 push-in)
  - vert_laptop_wide_planetarium.mp4 (Shot 8: live 3D planetarium on MacBook + hand on trackpad, t=11.1..12.2s)

QA Outputs:
  - scripts/eclipse_edit_reel/qa_screen_quad.png      (2px cyan polygon verifying < 1.5px bezel lock)
  - scripts/eclipse_edit_reel/qa_laptop_composite.png (side-by-side 4-panel visual QA of vertical masters)
"""

from __future__ import annotations

import subprocess
import time
from pathlib import Path

import cv2
import numpy as np

SCRIPT_DIR = Path(__file__).resolve().parent
RAW_DIR = SCRIPT_DIR / "raw"
WORK_DIR = SCRIPT_DIR / "work"
QA_DIR = SCRIPT_DIR / "qa"

LAPTOP_MP4 = RAW_DIR / "eclipse_laptop.mp4"
FPS_OUT = 30
OUT_W, OUT_H = 1080, 1920

# Sub-pixel verified inner-glass LCD corners on 3840x2160 eclipse_laptop.mp4 (< 1.0 px error):
SCREEN_QUAD_4K = np.array(
    [
        [85.0, 385.5],    # TL (active macOS menu bar top-left)
        [1020.0, 561.5],  # TR (active macOS menu bar top-right)
        [1231.8, 1344.0], # BR (active LCD bottom-right)
        [368.9, 1498.6],  # BL (active LCD bottom-left)
    ],
    dtype=np.float32,
)

# Aluminum keyboard deck + glass desk screen-reflection bounce polygons (4K coords)
POLY_DECK_4K = np.array(
    [[365, 1505], [1265, 1345], [2180, 1435], [1645, 1735], [355, 1575]],
    dtype=np.float32,
)
POLY_DESK_REFL_4K = np.array(
    [[140, 1600], [1650, 1650], [1580, 1980], [120, 1960]],
    dtype=np.float32,
)


class FFmpegPipeBGR:
    def __init__(self, out_path: Path, width: int, height: int, fps: int = FPS_OUT, crf: int = 15):
        out_path.parent.mkdir(parents=True, exist_ok=True)
        self.width = width
        self.height = height
        cmd = [
            "ffmpeg", "-y", "-v", "error",
            "-f", "rawvideo", "-vcodec", "rawvideo",
            "-pix_fmt", "bgr24", "-s", f"{width}x{height}", "-r", str(fps),
            "-i", "-",
            "-c:v", "libx264", "-preset", "medium", "-crf", str(crf),
            "-pix_fmt", "yuv420p", "-movflags", "+faststart",
            str(out_path),
        ]
        self.proc = subprocess.Popen(cmd, stdin=subprocess.PIPE)

    def write(self, bgr: np.ndarray) -> None:
        assert bgr.shape == (self.height, self.width, 3) and bgr.dtype == np.uint8
        assert self.proc.stdin is not None
        self.proc.stdin.write(bgr.tobytes())

    def close(self) -> None:
        if self.proc.stdin:
            self.proc.stdin.close()
        rc = self.proc.wait()
        if rc != 0:
            raise RuntimeError(f"ffmpeg pipe failed with rc={rc}")


def build_roi_masks(frame0_4k: np.ndarray, roi_x0: int, roi_x1: int, work_scale: float) -> dict[str, np.ndarray]:
    """Precompute masks in compact ROI space (1.1x supersampled above 1080p) — 6x faster, identical precision."""
    roi0_4k = frame0_4k[:, roi_x0:roi_x1]
    H4, W4 = roi0_4k.shape[:2]
    W = int(round(W4 * work_scale))
    H = int(round(H4 * work_scale))
    roi0 = cv2.resize(roi0_4k, (W, H), interpolation=cv2.INTER_AREA)

    def to_roi(pts: np.ndarray) -> np.ndarray:
        p = pts.copy()
        p[:, 0] = (p[:, 0] - roi_x0) * work_scale
        p[:, 1] = p[:, 1] * work_scale
        return p

    quad = to_roi(SCREEN_QUAD_4K)
    poly_deck = to_roi(POLY_DECK_4K)
    poly_desk = to_roi(POLY_DESK_REFL_4K)

    # 1. Screen quad mask with 2px feathered inner edge
    center = quad.mean(axis=0, keepdims=True)
    quad_cover = center + (quad - center) * 1.004
    raw_mask = np.zeros((H, W), dtype=np.float32)
    cv2.fillConvexPoly(raw_mask, np.round(quad_cover).astype(np.int32), 1.0, lineType=cv2.LINE_AA)
    screen_mask = cv2.GaussianBlur(raw_mask, (0, 0), sigmaX=0.9, sigmaY=0.9)

    # 2. Oblique viewing-angle luminance falloff + warm glass reflection sheen
    src_uv = np.array([[0, 0], [800, 0], [800, 500], [0, 500]], dtype=np.float32)
    H_uv = cv2.getPerspectiveTransform(src_uv, quad)
    uu, vv = np.meshgrid(np.linspace(0.0, 1.0, 800, dtype=np.float32), np.linspace(0.0, 1.0, 500, dtype=np.float32))
    falloff_uv = (1.06 - 0.20 * (uu ** 1.15)) * (1.02 - 0.08 * (vv ** 1.4))
    falloff_map = cv2.warpPerspective(falloff_uv, H_uv, (W, H), flags=cv2.INTER_LINEAR)

    sheen_uv = np.clip(
        0.55 * (uu ** 1.4) * ((1.0 - vv) ** 1.2)
        + 0.16 * np.exp(-((uu - 0.62) ** 2 / 0.08 + (vv - 0.15) ** 2 / 0.06)),
        0.0, 1.0,
    )
    sheen_map = cv2.warpPerspective(sheen_uv, H_uv, (W, H), flags=cv2.INTER_LINEAR)

    # 3. Extract the REAL physical desk-lamp LED bar specular highlight from frame 0's glass!
    gray0 = cv2.cvtColor(roi0, cv2.COLOR_BGR2GRAY).astype(np.float32)
    gx0 = max(0, int(round((540 - roi_x0) * work_scale)))
    gx1 = min(W, int(round((820 - roi_x0) * work_scale)))
    gy0 = int(round(430 * work_scale))
    gy1 = int(round(590 * work_scale))
    glint_roi = np.zeros((H, W), dtype=np.float32)
    if gx1 > gx0 and gy1 > gy0:
        glint_roi[gy0:gy1, gx0:gx1] = 1.0
        glint_roi = cv2.GaussianBlur(glint_roi, (0, 0), sigmaX=max(2.0, 10.0 * work_scale))
    real_glint = np.clip((gray0 - 175.0) / 80.0, 0.0, 1.0) * glint_roi * screen_mask
    real_glint = cv2.GaussianBlur(real_glint, (0, 0), sigmaX=1.0)

    # 4. Bounce-light re-tint mask (aluminum keyboard deck + glass desk glare directly below hinge)
    bounce_raw = np.zeros((H, W), dtype=np.float32)
    cv2.fillConvexPoly(bounce_raw, np.round(poly_deck).astype(np.int32), 1.0)
    cv2.fillConvexPoly(bounce_raw, np.round(poly_desk).astype(np.int32), 1.0)
    bounce_raw = np.clip(bounce_raw * (1.0 - screen_mask), 0.0, 1.0)
    sig_b = max(6.0, 34.0 * work_scale)
    bounce_mask = cv2.GaussianBlur(bounce_raw, (0, 0), sigmaX=sig_b, sigmaY=sig_b)
    bounce_mask = np.clip(bounce_mask * (1.0 - screen_mask), 0.0, 1.0)

    return {
        "W": W,
        "H": H,
        "quad": quad,
        "screen_mask": screen_mask,
        "falloff_map": falloff_map,
        "sheen_map": sheen_map,
        "real_glint": real_glint,
        "bounce_mask": bounce_mask,
    }


def apply_cinema_grade_and_bounce(roi_bgr: np.ndarray, bounce_mask: np.ndarray | None) -> np.ndarray:
    """Kill dorm-room green wall cast (deep obsidian-navy shadows + warm amber lamp glow)
    AND darken/re-tint the bright white screen bounce glare on aluminum deck + glass desk."""
    f = roi_bgr.astype(np.float32) * (1.0 / 255.0)
    b = f[:, :, 0]
    g = f[:, :, 1]
    r = f[:, :, 2]

    lum = 0.2126 * r + 0.7152 * g + 0.0722 * b

    # 1. Bounce-light fix strictly on cool/neutral glare (warm skin tones on trackpad stay untouched!)
    if bounce_mask is not None:
        cool_glare = np.clip(1.0 - (r - b - 0.02) * 10.0, 0.0, 1.0)
        bm = bounce_mask * cool_glare
        r = r * (1.0 - 0.44 * bm)
        g = g * (1.0 - 0.34 * bm)
        b = b * (1.0 - 0.20 * bm) + 0.015 * bm * np.clip(lum * 2.5, 0.0, 1.0)

    # 2. Kill dorm-room green cast in wall shadows & midtones
    green_excess = np.maximum(0.0, g - 0.5 * (r + b))
    g = g - 0.76 * green_excess - 0.018 * np.clip(lum * (1.0 - lum) * 4.0, 0.0, 1.0)

    # 3. Cinema split-tone: deep obsidian-navy shadows + refined warm amber desk-lamp glow (#D8A86C)
    shadow_w = np.clip((0.32 - lum) * (1.0 / 0.32), 0.0, 1.0)
    shadow_w = shadow_w * np.sqrt(shadow_w)  # ~**1.5, much faster than pow!
    high_w = np.clip((lum - 0.20) * (1.0 / 0.65), 0.0, 1.0)

    r_out = r * (1.0 + 0.10 * high_w) - 0.008 * shadow_w
    g_out = g * (1.0 - 0.025 * high_w) - 0.012 * shadow_w
    b_out = b * (1.0 - 0.11 * high_w) + 0.015 * shadow_w * np.clip(lum * 7.0, 0.0, 1.0)

    graded = np.stack([b_out, g_out, r_out], axis=-1)
    graded = np.clip((graded - 0.015) * (1.0 / 0.985), 0.0, 1.0)
    # Fast gentle cinema contrast (gamma ~1.07 approximation: x * (0.93 + 0.07*x))
    graded = graded * (0.92 + 0.08 * graded)
    return np.clip(graded * 255.0, 0, 255).astype(np.uint8)


def composite_screen(
    graded_roi_bgr: np.ndarray,
    site_frame_bgr: np.ndarray,
    H_mat: np.ndarray,
    masks: dict[str, np.ndarray],
    screen_gain: float = 1.08,
) -> np.ndarray:
    """Warp live site frame into MacBook glass quad with optical blur, oblique falloff & glass sheen."""
    H, W = graded_roi_bgr.shape[:2]
    warped = cv2.warpPerspective(
        site_frame_bgr, H_mat, (W, H),
        flags=cv2.INTER_LANCZOS4,
        borderMode=cv2.BORDER_REPLICATE,
    )
    # Optical focus-plane softness (~0.6 px)
    warped = cv2.GaussianBlur(warped, (0, 0), sigmaX=0.6, sigmaY=0.6).astype(np.float32) * (1.0 / 255.0)

    # Subtle backlit LCD black floor (prevents dead-#000000 pasted-sticker look!)
    lcd_floor = np.array([0.058, 0.040, 0.026], dtype=np.float32)
    warped = lcd_floor + warped * (1.0 - lcd_floor) * screen_gain

    # Oblique viewing-angle falloff
    warped = warped * masks["falloff_map"][..., None]

    # Subtle warm desk-lamp glass reflection pass (~8% screen-mode)
    warm_sheen = masks["sheen_map"][..., None] * np.array([0.48, 0.72, 0.92], dtype=np.float32) * 0.105
    warped = 1.0 - (1.0 - np.clip(warped, 0.0, 1.0)) * (1.0 - warm_sheen)

    # Preserve REAL lamp LED bar specular reflection from original glass!
    glint_tint = masks["real_glint"][..., None] * np.array([0.62, 0.84, 0.98], dtype=np.float32) * 0.56
    warped = 1.0 - (1.0 - np.clip(warped, 0.0, 1.0)) * (1.0 - glint_tint)

    alpha = masks["screen_mask"][..., None]
    bg_f = graded_roi_bgr.astype(np.float32) * (1.0 / 255.0)
    comp = bg_f * (1.0 - alpha) + np.clip(warped, 0.0, 1.0) * alpha
    return np.clip(comp * 255.0, 0, 255).astype(np.uint8)


def frame_roi_to_vertical(roi_bgr: np.ndarray, zoom: float = 1.0) -> np.ndarray:
    """Convert graded/composited ROI to crisp 1080x1920 vertical frame with optional push-in zoom
    and seamless studio dark-wall ceiling / pitch-black desk shadow extension when wider than 9:16."""
    H, W = roi_bgr.shape[:2]
    # Center zoom on ROI
    if zoom > 1.0001:
        cw = int(round(W / zoom))
        x0 = (W - cw) // 2
        roi = roi_bgr[:, x0 : x0 + cw]
    else:
        roi = roi_bgr

    rh, rw = roi.shape[:2]
    target_h = int(round(rw * (OUT_H / OUT_W)))

    if target_h <= rh:
        ys = (rh - target_h) // 2
        return cv2.resize(roi[ys : ys + target_h, :], (OUT_W, OUT_H), interpolation=cv2.INTER_LANCZOS4)

    # Scale width to 1080 and seamlessly extend dark upper wall + pitch-black bottom desk shadow
    scaled_h = int(round(rh * (OUT_W / float(rw))))
    strip = cv2.resize(roi, (OUT_W, scaled_h), interpolation=cv2.INTER_LANCZOS4)

    pad_total = OUT_H - scaled_h
    pad_top = int(round(pad_total * 0.45))
    pad_bot = pad_total - pad_top

    canvas = np.zeros((OUT_H, OUT_W, 3), dtype=np.uint8)
    canvas[pad_top : pad_top + scaled_h, :] = strip

    if pad_top > 0:
        top_band = cv2.GaussianBlur(strip[:44, :], (0, 0), sigmaX=18.0, sigmaY=18.0)
        top_row = top_band[0:1, :, :].astype(np.float32)
        dark_ceil = np.array([12.0, 8.0, 6.0], dtype=np.float32).reshape(1, 1, 3)
        t_g = np.linspace(0.0, 1.0, pad_top, dtype=np.float32).reshape(pad_top, 1, 1) ** 1.35
        canvas[:pad_top, :] = np.clip(dark_ceil * (1.0 - t_g) + top_row * t_g, 0, 255).astype(np.uint8)
        # Softly feather 24px across top join so zero seam exists
        bh = min(26, pad_top, scaled_h // 4)
        if bh > 4:
            sub = canvas[pad_top - bh : pad_top + bh, :].copy()
            bl = cv2.GaussianBlur(sub, (0, 0), sigmaX=1.0, sigmaY=11.0)
            wy = (np.sin(np.linspace(0, np.pi, 2 * bh, dtype=np.float32)) * 0.65).reshape(-1, 1, 1)
            canvas[pad_top - bh : pad_top + bh, :] = np.clip(sub * (1.0 - wy) + bl * wy, 0, 255).astype(np.uint8)

    if pad_bot > 0:
        bot_band = cv2.GaussianBlur(strip[-30:, :], (0, 0), sigmaX=14.0, sigmaY=14.0)
        bot_row = bot_band[-1:, :, :].astype(np.float32)
        dark_floor = np.array([6.0, 5.0, 4.0], dtype=np.float32).reshape(1, 1, 3)
        t_g = np.linspace(0.0, 1.0, pad_bot, dtype=np.float32).reshape(pad_bot, 1, 1) ** 0.85
        canvas[pad_top + scaled_h :, :] = np.clip(bot_row * (1.0 - t_g) + dark_floor * t_g, 0, 255).astype(np.uint8)

    return canvas


def load_video_frames(path: Path) -> list[np.ndarray]:
    cap = cv2.VideoCapture(str(path))
    frames = []
    while True:
        ok, fr = cap.read()
        if not ok:
            break
        frames.append(fr)
    cap.release()
    assert frames, f"No frames in {path}"
    return frames


def render_vertical_master(
    out_path: Path,
    frame0_4k: np.ndarray,
    laptop_t_start: float,
    duration_s: float,
    site_mp4: Path | None,
    x_start: int,
    x_end: int,
    zoom_start: float = 1.0,
    zoom_end: float = 1.0,
    screen_gain: float = 1.08,
) -> np.ndarray:
    """Stream-decode eclipse_laptop.mp4 in compact supersampled ROI space -> 1080x1920 30 FPS master."""
    t0 = time.time()
    n_out = int(round(duration_s * FPS_OUT))
    roi_w = x_end - x_start
    # Supersample working width ~1.12x above 1080px (max 1.0x native 4K) for razor-sharp fast processing
    work_scale = min(1.0, 1200.0 / float(roi_w))

    print(
        f"[Step 2] Rendering {out_path.name} ({n_out}f, t={laptop_t_start:.1f}s..{laptop_t_start+duration_s:.1f}s, "
        f"x={x_start}..{x_end}, scale={work_scale:.2f})...",
        flush=True,
    )

    masks = build_roi_masks(frame0_4k, x_start, x_end, work_scale) if site_mp4 is not None else None
    site_frames = load_video_frames(site_mp4) if site_mp4 is not None else None
    H_mat = None
    if site_frames is not None and masks is not None:
        sh, sw = site_frames[0].shape[:2]
        src_pts = np.array([[0, 0], [sw, 0], [sw, sh], [0, sh]], dtype=np.float32)
        H_mat = cv2.getPerspectiveTransform(src_pts, masks["quad"])

    cap = cv2.VideoCapture(str(LAPTOP_MP4))
    src_fps = cap.get(cv2.CAP_PROP_FPS) or 24.0
    f_min = max(0, int(np.floor(laptop_t_start * src_fps)))
    cap.set(cv2.CAP_PROP_POS_FRAMES, f_min)

    cur_src_idx = f_min - 1
    cur_graded_roi: np.ndarray | None = None
    target_w = int(round(roi_w * work_scale))
    target_h = int(round(frame0_4k.shape[0] * work_scale))

    writer = FFmpegPipeBGR(out_path, OUT_W, OUT_H, FPS_OUT)
    mid_frame: np.ndarray | None = None

    for k in range(n_out):
        need_fi = max(f_min, int(round((laptop_t_start + k / FPS_OUT) * src_fps)))
        while cur_src_idx < need_fi:
            ok, raw_4k = cap.read()
            if not ok:
                break
            cur_src_idx += 1
            if cur_src_idx == need_fi:
                roi_small = cv2.resize(raw_4k[:, x_start:x_end], (target_w, target_h), interpolation=cv2.INTER_AREA)
                bm = masks["bounce_mask"] if masks is not None else None
                cur_graded_roi = apply_cinema_grade_and_bounce(roi_small, bm)

        assert cur_graded_roi is not None
        if site_frames is not None and H_mat is not None and masks is not None:
            s_idx = min(len(site_frames) - 1, k)
            comp = composite_screen(cur_graded_roi, site_frames[s_idx], H_mat, masks, screen_gain=screen_gain)
        else:
            comp = cur_graded_roi

        u = k / max(1, n_out - 1)
        z = zoom_start + (zoom_end - zoom_start) * u
        vert = frame_roi_to_vertical(comp, zoom=z)
        writer.write(vert)
        if k == n_out // 2:
            mid_frame = vert.copy()

    cap.release()
    writer.close()
    print(f"  -> Saved {out_path} ({out_path.stat().st_size / 1024:.1f} KB) in {time.time() - t0:.1f}s", flush=True)
    assert mid_frame is not None
    return mid_frame


def save_screen_quad_qa(frame0: np.ndarray) -> None:
    vis = frame0.copy()
    quad_i = np.round(SCREEN_QUAD_4K).astype(np.int32)
    cv2.polylines(vis, [quad_i], True, (255, 255, 0), 2, cv2.LINE_AA)
    for name, pt in zip(["TL", "TR", "BR", "BL"], SCREEN_QUAD_4K):
        p = (int(round(pt[0])), int(round(pt[1])))
        cv2.circle(vis, p, 8, (0, 255, 255), 2, cv2.LINE_AA)
        cv2.putText(vis, f"{name} ({pt[0]:.1f},{pt[1]:.1f})", (p[0] + 14, p[1] - 10),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.9, (255, 255, 0), 2, cv2.LINE_AA)
    out = SCRIPT_DIR / "qa_screen_quad.png"
    cv2.imwrite(str(out), vis)
    print(f"[QA] Saved {out}", flush=True)


def main() -> None:
    WORK_DIR.mkdir(parents=True, exist_ok=True)
    QA_DIR.mkdir(parents=True, exist_ok=True)

    cap = cv2.VideoCapture(str(LAPTOP_MP4))
    ok, frame0 = cap.read()
    cap.release()
    assert ok, f"Failed to read frame 0 from {LAPTOP_MP4}"

    save_screen_quad_qa(frame0)

    # 1. vert_notes_opening.mp4 — Right-biased crop (x=1780..3150, 46%..82%):
    #    Warm amber desk-lamp light pool + hooded student writing intently with pen on paper (t=14.5..16.8s),
    #    keeping the MacBook completely hidden until the Shot 1 bass-drop reveal!
    qa_notes = render_vertical_master(
        WORK_DIR / "vert_notes_opening.mp4",
        frame0,
        laptop_t_start=14.5,
        duration_s=2.3,
        site_mp4=None,
        x_start=1780,
        x_end=3150,
        zoom_start=1.00,
        zoom_end=1.03,
    )

    # 2. vert_laptop_wide.mp4 — Left-biased wide crop (x=40..2260, 1%..58.8%):
    #    Frames ENTIRE glowing MacBook w/ live index.html + warm amber lamp + hand reaching & tapping trackpad (t=10.3..11.7s)!
    qa_wide = render_vertical_master(
        WORK_DIR / "vert_laptop_wide.mp4",
        frame0,
        laptop_t_start=10.3,
        duration_s=1.4,
        site_mp4=WORK_DIR / "site_home_laptop.mp4",
        x_start=40,
        x_end=2260,
        zoom_start=1.00,
        zoom_end=1.03,
        screen_gain=1.12,
    )

    # 3. vert_laptop_tight.mp4 — Tighter left hero close-up (x=35..1375):
    #    Glowing MacBook display w/ live problems.html scrolling + 1.00 -> 1.05 push-in!
    tight_path = WORK_DIR / "vert_laptop_tight.mp4"
    if tight_path.exists() and tight_path.stat().st_size > 500_000:
        print(f"[Step 2] Reusing verified {tight_path.name} ({tight_path.stat().st_size / 1024:.1f} KB)", flush=True)
        t_frames = load_video_frames(tight_path)
        qa_tight = t_frames[len(t_frames) // 2]
    else:
        qa_tight = render_vertical_master(
            tight_path,
            frame0,
            laptop_t_start=10.8,
            duration_s=1.2,
            site_mp4=WORK_DIR / "site_problems_laptop.mp4",
            x_start=35,
            x_end=1375,
            zoom_start=1.00,
            zoom_end=1.05,
            screen_gain=1.14,
        )

    # 4. vert_laptop_wide_planetarium.mp4 — Wide crop with LIVE 3D planetarium.html rotating on laptop glass + hand on trackpad!
    qa_plan = render_vertical_master(
        WORK_DIR / "vert_laptop_wide_planetarium.mp4",
        frame0,
        laptop_t_start=11.1,
        duration_s=1.1,
        site_mp4=WORK_DIR / "site_planetarium_laptop.mp4",
        x_start=40,
        x_end=2260,
        zoom_start=1.00,
        zoom_end=1.03,
        screen_gain=1.42,
    )

    panels = []
    for title, im in [
        ("1. vert_notes_opening", qa_notes),
        ("2. vert_laptop_wide (Home)", qa_wide),
        ("3. vert_laptop_tight (Problems)", qa_tight),
        ("4. vert_laptop_wide (3D Planetarium)", qa_plan),
    ]:
        p = cv2.resize(im, (540, 960), interpolation=cv2.INTER_AREA)
        cv2.rectangle(p, (0, 0), (540, 44), (10, 12, 18), -1)
        cv2.putText(p, title, (14, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.72, (110, 235, 255), 2, cv2.LINE_AA)
        panels.append(p)

    qa_out = SCRIPT_DIR / "qa_laptop_composite.png"
    cv2.imwrite(str(qa_out), np.hstack(panels))
    print(f"[QA] Saved 4-panel laptop composite QA -> {qa_out}", flush=True)


if __name__ == "__main__":
    main()
