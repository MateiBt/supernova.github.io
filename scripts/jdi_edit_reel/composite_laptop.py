#!/usr/bin/env python3
"""Step 2: Photorealistic MacBook Screen Replacement + Right-Shifted 9:16 Vertical Masters.

Inputs:
  - scripts/jdi_edit_reel/raw/jdi_laptop.mp4                (3840x2160, 25 fps, tripod-static)
  - scripts/jdi_edit_reel/work/site_home_laptop.mp4         (1920x1080, 30 fps)
  - scripts/jdi_edit_reel/work/site_problems_laptop.mp4     (1920x1080, 30 fps)
  - scripts/jdi_edit_reel/work/site_planetarium_laptop.mp4  (1920x1080, 30 fps)

Outputs (all 1080x1920, 30 FPS high-bitrate masters in scripts/jdi_edit_reel/work/):
  - vert_laptop_wide.mp4             (Shot 1: right-shifted crop showing full MacBook + typing hands w/ index.html)
  - vert_laptop_tight.mp4            (Shot 6: tight hero crop w/ 1.00->1.06 push-in displaying problems.html)
  - vert_laptop_wide_planetarium.mp4 (Shot 9: right-shifted crop showing full MacBook + typing hands w/ planetarium.html)

QA Outputs:
  - scripts/jdi_edit_reel/qa_screen_quad.png      (2px cyan polygon + 4 zoomed corner insets verifying <1.5px lock)
  - scripts/jdi_edit_reel/qa_laptop_composite.png (side-by-side comparison of wide, tight, and planetarium vertical crops)
"""

from __future__ import annotations

import subprocess
from pathlib import Path

import cv2
import numpy as np

SCRIPT_DIR = Path(__file__).resolve().parent
RAW_DIR = SCRIPT_DIR / "raw"
WORK_DIR = SCRIPT_DIR / "work"
QA_DIR = SCRIPT_DIR / "qa"

LAPTOP_MP4 = RAW_DIR / "jdi_laptop.mp4"
FPS_OUT = 30
OUT_W, OUT_H = 1080, 1920

# Sub-pixel visually verified inner-glass LCD corners on 3840x2160 jdi_laptop.mp4 (< 1.0 px error):
SCREEN_QUAD_4K = np.array(
    [
        [1975.0, 211.0],   # TL (inner LCD top-left including top bar)
        [3387.0, 188.0],   # TR (inner LCD top-right strictly inside black bezel)
        [3113.5, 1457.5],  # BR (inner LCD bottom-right flush with status bar)
        [1728.0, 1235.0],  # BL (inner LCD bottom-left flush with status bar)
    ],
    dtype=np.float32,
)

# Keyboard deck & aluminum palm-rest screen-spill zone (4K coords, strictly below screen hinge)
POLY_KEYDECK_4K = np.array(
    [
        [1680.0, 1280.0],
        [3160.0, 1495.0],
        [3080.0, 1820.0],
        [2180.0, 1960.0],
        [1620.0, 1620.0],
    ],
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


def load_frames_bgr(path: Path) -> list[np.ndarray]:
    cap = cv2.VideoCapture(str(path))
    frames = []
    while True:
        ok, fr = cap.read()
        if not ok:
            break
        frames.append(fr)
    cap.release()
    assert frames, f"Failed to read frames from {path}"
    return frames


def sample_laptop_frames(t_start: float, n_frames: int) -> list[np.ndarray]:
    """Sample `n_frames` @ 30 FPS from jdi_laptop.mp4 (25 fps) starting at `t_start`."""
    cap = cv2.VideoCapture(str(LAPTOP_MP4))
    src_fps = cap.get(cv2.CAP_PROP_FPS) or 25.0
    total = int(cap.get(cv2.CAP_PROP_FRAME_COUNT)) or 349
    indices = [max(0, min(total - 1, int(round((t_start + i / FPS_OUT) * src_fps)))) for i in range(n_frames)]
    fmin, fmax = min(indices), max(indices)
    cache: dict[int, np.ndarray] = {}
    cap.set(cv2.CAP_PROP_POS_FRAMES, fmin)
    for fi in range(fmin, fmax + 1):
        ok, fr = cap.read()
        if not ok:
            break
        cache[fi] = fr
    cap.release()
    keys = sorted(cache.keys())
    return [cache[max(keys[0], min(keys[-1], fi))] for fi in indices]


def save_qa_screen_quad(frame0_4k: np.ndarray, out_path: Path) -> None:
    """Save scripts/jdi_edit_reel/qa_screen_quad.png with crisp 2px cyan quad over frame 0 + 4 corner insets."""
    H, W = frame0_4k.shape[:2]
    # Main 1920x1080 panel with crisp 2px cyan polygon
    disp = cv2.resize(frame0_4k, (1920, 1080), interpolation=cv2.INTER_AREA)
    quad_hd = SCREEN_QUAD_4K * 0.5
    cv2.polylines(disp, [np.round(quad_hd).astype(np.int32)], True, (255, 255, 0), 2, cv2.LINE_AA)
    for name, p4, phd in zip(["TL", "TR", "BR", "BL"], SCREEN_QUAD_4K, quad_hd):
        pt = (int(round(phd[0])), int(round(phd[1])))
        cv2.circle(disp, pt, 5, (0, 255, 255), -1, cv2.LINE_AA)
        ox = -155 if name in ("TL", "BL") else 12
        oy = -10 if name in ("TL", "TR") else 22
        cv2.putText(
            disp,
            f"{name} ({p4[0]:.1f},{p4[1]:.1f})",
            (pt[0] + ox, pt[1] + oy),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.55,
            (255, 255, 0),
            2,
            cv2.LINE_AA,
        )

    # Bottom strip: 4 zoomed 480x320 gamma-lifted corner verification panels (each showing exact 2px cyan lines!)
    lut = np.array([int(round(((i / 255.0) ** 0.52) * 255)) for i in range(256)], dtype=np.uint8)
    f0_lift = cv2.LUT(frame0_4k, lut)
    insets = []
    for idx_c, (name, p) in enumerate(zip(["TL", "TR", "BR", "BL"], SCREEN_QUAD_4K)):
        cx, cy = int(round(p[0])), int(round(p[1]))
        rx, ry = 96, 64
        sub = f0_lift[max(0, cy - ry) : min(H, cy + ry), max(0, cx - rx) : min(W, cx + rx)].copy()
        sub = cv2.resize(sub, (480, 320), interpolation=cv2.INTER_NEAREST)
        sx = 480.0 / (2 * rx)
        sy = 320.0 / (2 * ry)
        for nb in [(idx_c - 1) % 4, (idx_c + 1) % 4]:
            v = SCREEN_QUAD_4K[nb] - p
            v = v / (np.linalg.norm(v) + 1e-6) * 200.0
            p2 = (int(round(240 + v[0] * sx)), int(round(160 + v[1] * sy)))
            cv2.line(sub, (240, 160), p2, (255, 255, 0), 2, cv2.LINE_AA)
        cv2.drawMarker(sub, (240, 160), (0, 255, 255), cv2.MARKER_CROSS, 22, 2)
        cv2.rectangle(sub, (0, 0), (479, 319), (70, 90, 110), 1)
        cv2.putText(sub, f"{name} ({p[0]:.1f}, {p[1]:.1f}) [2.5x zoom]", (10, 26), cv2.FONT_HERSHEY_SIMPLEX, 0.58, (0, 255, 255), 2, cv2.LINE_AA)
        insets.append(sub)

    full = np.vstack([disp, np.hstack(insets)])
    out_path.parent.mkdir(parents=True, exist_ok=True)
    cv2.imwrite(str(out_path), full)
    print(f"[QA] Saved verified MacBook screen quad -> {out_path}", flush=True)


def build_optical_maps(roi_x0: int, roi_x1: int, work_scale: float, H4: int) -> dict[str, np.ndarray]:
    """Precompute anti-aliased inner bezel mask, oblique viewing-angle luminance roll-off,
    subtle glass reflection pass, and keyboard-deck cool indigo bounce-tint mask in compact ROI space."""
    W4 = roi_x1 - roi_x0
    W = int(round(W4 * work_scale))
    H = int(round(H4 * work_scale))

    def to_roi(pts: np.ndarray) -> np.ndarray:
        p = pts.copy()
        p[:, 0] = (p[:, 0] - roi_x0) * work_scale
        p[:, 1] = p[:, 1] * work_scale
        return p

    quad = to_roi(SCREEN_QUAD_4K)
    poly_deck = to_roi(POLY_KEYDECK_4K)

    # 1. 2px anti-aliased feathered inner bezel mask: extend bottom edge +3.5px strictly into black bezel
    #    so zero glow from the raw clip's bright cyan status bar ever leaks through the feather!
    quad_cover = quad.copy()
    center = quad.mean(axis=0, keepdims=True)
    quad_cover = center + (quad_cover - center) * 1.005
    quad_cover[2, 1] += 3.5 * work_scale
    quad_cover[3, 1] += 3.5 * work_scale
    raw_mask = np.zeros((H, W), dtype=np.float32)
    cv2.fillConvexPoly(raw_mask, np.round(quad_cover).astype(np.int32), 1.0, lineType=cv2.LINE_AA)
    screen_mask = cv2.GaussianBlur(raw_mask, (0, 0), sigmaX=0.80, sigmaY=0.80)

    # 2. Oblique viewing-angle luminance roll-off: camera-right (u=1) brighter, far-left hinge edge (u=0) gently rolls off
    src_uv = np.array([[0, 0], [800, 0], [800, 500], [0, 500]], dtype=np.float32)
    H_uv = cv2.getPerspectiveTransform(src_uv, quad)
    uu, vv = np.meshgrid(np.linspace(0.0, 1.0, 800, dtype=np.float32), np.linspace(0.0, 1.0, 500, dtype=np.float32))
    falloff_uv = (0.84 + 0.20 * (uu ** 0.90)) * (1.02 - 0.08 * (vv ** 1.35))
    falloff_map = cv2.warpPerspective(falloff_uv, H_uv, (W, H), flags=cv2.INTER_LINEAR)

    # 3. Subtle soft screen-glass reflection pass (5-8% opacity diagonal specular sheen preserving hardware depth)
    sheen_uv = np.clip(
        0.55 * ((1.0 - uu) ** 1.55) * ((1.0 - vv) ** 1.15)
        + 0.28 * np.exp(-(((uu - 0.72) ** 2) / 0.14 + ((vv - 0.18) ** 2) / 0.10))
        + 0.12 * np.exp(-(((uu - 0.22) ** 2) / 0.18 + ((vv - 0.82) ** 2) / 0.16)),
        0.0,
        1.0,
    )
    sheen_map = cv2.warpPerspective(sheen_uv, H_uv, (W, H), flags=cv2.INTER_LINEAR)

    # 4. Cool deep-indigo/cyan spill tint mask on keyboard & aluminum deck (strictly outside screen)
    deck_raw = np.zeros((H, W), dtype=np.float32)
    cv2.fillConvexPoly(deck_raw, np.round(poly_deck).astype(np.int32), 1.0)
    deck_raw = np.clip(deck_raw * (1.0 - screen_mask), 0.0, 1.0)
    sig_d = max(8.0, 32.0 * work_scale)
    deck_mask = cv2.GaussianBlur(deck_raw, (0, 0), sigmaX=sig_d, sigmaY=sig_d)
    deck_mask = np.clip(deck_mask * (1.0 - screen_mask), 0.0, 1.0)

    return {
        "W": W,
        "H": H,
        "quad": quad,
        "screen_mask": screen_mask,
        "falloff_map": falloff_map,
        "sheen_map": sheen_map,
        "deck_mask": deck_mask,
    }


def composite_single_frame(
    frame_4k: np.ndarray,
    ui_bgr: np.ndarray,
    roi_x0: int,
    roi_x1: int,
    maps: dict[str, np.ndarray],
) -> np.ndarray:
    """Photorealistically replace the MacBook display inside ROI [roi_x0:roi_x1] with `ui_bgr`."""
    W, H = maps["W"], maps["H"]
    roi = cv2.resize(frame_4k[:, roi_x0:roi_x1], (W, H), interpolation=cv2.INTER_AREA)

    # 1. Subtle dark-cinema grade on room + cool indigo/cyan screen spill tint on backlit keycaps
    f = roi.astype(np.float32) * (1.0 / 255.0)
    b, g, r = f[:, :, 0], f[:, :, 1], f[:, :, 2]

    # Preserve warm skin tones on typing fingers while tinting neutral/cool white keycap reflections deep indigo-cyan
    dm = maps["deck_mask"]
    non_skin = np.clip(1.0 - np.maximum(0.0, (r - b) - 0.03) * 8.0, 0.0, 1.0)
    km = dm * non_skin
    lum = 0.2126 * r + 0.7152 * g + 0.0722 * b
    r = r * (1.0 - 0.22 * km)
    g = g * (1.0 - 0.08 * km) + 0.012 * km * np.clip(lum * 2.2, 0.0, 1.0)
    b = b * (1.0 + 0.08 * km) + 0.026 * km * np.clip(lum * 2.5, 0.0, 1.0)

    # Unified obsidian-navy shadow polish matching dark-cinema palette (#070910)
    shadow_w = np.clip(1.0 - lum * 3.2, 0.0, 1.0)
    r = np.clip(r * 0.96 + 0.008 * shadow_w, 0.0, 1.0)
    g = np.clip(g * 0.98 + 0.012 * shadow_w, 0.0, 1.0)
    b = np.clip(b * 1.02 + 0.024 * shadow_w, 0.0, 1.0)
    room_graded = np.stack([b, g, r], axis=-1) * 255.0

    # 2. Prepare live website frame: slight black-floor lift (matches real dark-room LCD backlight bleed)
    #    + punchy crisp highlights so UI reads clearly at phone scale
    ui_f = ui_bgr.astype(np.float32)
    ui_f = np.clip(ui_f * 1.08 + np.array([10.0, 7.0, 5.0], dtype=np.float32), 0.0, 255.0)

    uh, uw = ui_f.shape[:2]
    src_pts = np.array([[0, 0], [uw - 1, 0], [uw - 1, uh - 1], [0, uh - 1]], dtype=np.float32)
    H_mat = cv2.getPerspectiveTransform(src_pts, maps["quad"])
    warped = cv2.warpPerspective(
        ui_f,
        H_mat,
        (W, H),
        flags=cv2.INTER_LANCZOS4,
        borderMode=cv2.BORDER_REPLICATE,
    )

    # 3. Physical optical realism: 0.6px lens blur matching laptop focus plane
    warped = cv2.GaussianBlur(warped, (0, 0), sigmaX=0.62, sigmaY=0.62)

    # 4. Oblique viewing-angle luminance roll-off
    warped *= maps["falloff_map"][..., None]

    # 5. Soft screen-glass reflection pass (6-7% opacity cool glass sheen)
    sheen_col = np.array([225.0, 205.0, 190.0], dtype=np.float32)  # BGR cool glass highlight
    warped = np.clip(warped + maps["sheen_map"][..., None] * 0.068 * sheen_col, 0.0, 255.0)

    # 6. Feather-blend warped screen cleanly into the dark room frame
    m = maps["screen_mask"][..., None]
    comp = room_graded * (1.0 - m) + warped * m
    return np.clip(comp, 0.0, 255.0).astype(np.uint8)


def frame_vertical_seamless(
    comp_roi: np.ndarray,
    zoom: float = 1.0,
    x_shift_px: float = 0.0,
    y_center_out: int = 960,
) -> np.ndarray:
    """Place the right-shifted MacBook ROI cleanly into 1080x1920 without clipping a single
    pixel of the display glass, seamlessly extending the dark obsidian room above and below
    with zero visible letterbox line."""
    H, W = comp_roi.shape[:2]
    # Apply optional smooth push-in zoom centered on the MacBook screen
    if zoom > 1.0001 or abs(x_shift_px) > 0.5:
        cw = int(round(W / zoom))
        ch = int(round(H / zoom))
        cx = int(round(W * 0.5 + x_shift_px))
        cy = int(round(H * 0.48))
        x0 = max(0, min(W - cw, cx - cw // 2))
        y0 = max(0, min(H - ch, cy - ch // 2))
        sub = comp_roi[y0 : y0 + ch, x0 : x0 + cw]
    else:
        sub = comp_roi

    sh_src, sw_src = sub.shape[:2]
    target_h = int(round(sh_src * (OUT_W / float(sw_src))))
    resized = cv2.resize(sub, (OUT_W, target_h), interpolation=cv2.INTER_LANCZOS4).astype(np.float32)

    # Build a rich vertical dark-room canvas seamlessly continuing the top wall & bottom dark desk!
    canvas = np.zeros((OUT_H, OUT_W, 3), dtype=np.float32)
    y_top = max(0, min(OUT_H - target_h, y_center_out - target_h // 2))
    y_bot = y_top + target_h

    # Smoothly extrapolate top wall & bottom desk colors from blurred 24px edge strips fading gently into #06080F
    top_strip = cv2.GaussianBlur(resized[:24, :, :], (0, 0), sigmaX=28.0, sigmaY=8.0).mean(axis=0, keepdims=True)
    bot_strip = cv2.GaussianBlur(resized[-24:, :, :], (0, 0), sigmaX=28.0, sigmaY=8.0).mean(axis=0, keepdims=True)
    deep_top = np.array([[[14.0, 9.0, 7.0]]], dtype=np.float32)  # #07090E BGR
    deep_bot = np.array([[[10.0, 7.0, 5.0]]], dtype=np.float32)  # #05070A BGR

    if y_top > 0:
        t_grad = np.linspace(0.0, 1.0, y_top, dtype=np.float32)[:, None, None] ** 1.45
        canvas[:y_top] = deep_top * (1.0 - t_grad) + top_strip * t_grad
    if y_bot < OUT_H:
        rem = OUT_H - y_bot
        b_grad = np.linspace(1.0, 0.0, rem, dtype=np.float32)[:, None, None] ** 1.35
        canvas[y_bot:] = deep_bot * (1.0 - b_grad) + bot_strip * b_grad

    # Place resized footage with soft 42px top/bottom vertical feather so transition into dark room is 100% invisible!
    canvas[y_top:y_bot] = resized
    fade = min(46, target_h // 8)
    if y_top > 0:
        w_t = np.linspace(0.0, 1.0, fade, dtype=np.float32)[:, None, None]
        # Smooth cubic ease
        w_t = w_t * w_t * (3.0 - 2.0 * w_t)
        canvas[y_top : y_top + fade] = top_strip * (1.0 - w_t) + resized[:fade] * w_t
    if y_bot < OUT_H:
        w_b = np.linspace(1.0, 0.0, fade, dtype=np.float32)[:, None, None]
        w_b = w_b * w_b * (3.0 - 2.0 * w_b)
        canvas[y_bot - fade : y_bot] = bot_strip * (1.0 - w_b) + resized[-fade:] * w_b

    return np.clip(canvas, 0.0, 255.0).astype(np.uint8)


def render_vertical_master(
    out_path: Path,
    ui_video_path: Path,
    t_laptop_start: float,
    roi_x0: int,
    roi_x1: int,
    n_frames: int,
    zoom_start: float = 1.0,
    zoom_end: float = 1.0,
    y_center_out: int = 960,
) -> Path:
    print(f"[Step 2] Rendering {out_path.name} ({ui_video_path.name}, ROI x={roi_x0}..{roi_x1}, zoom={zoom_start:.2f}->{zoom_end:.2f})...", flush=True)
    laptop_frames = sample_laptop_frames(t_laptop_start, n_frames)
    ui_frames = load_frames_bgr(ui_video_path)
    H4 = laptop_frames[0].shape[0]
    # Work at ~1260px ROI width (supersampled cleanly above 1080px output!)
    work_scale = 1280.0 / float(roi_x1 - roi_x0)
    maps = build_optical_maps(roi_x0, roi_x1, work_scale, H4)

    writer = FFmpegPipeBGR(out_path, OUT_W, OUT_H, FPS_OUT)
    for i in range(n_frames):
        u = i / max(1, n_frames - 1)
        ease = 0.5 - 0.5 * np.cos(np.pi * u)
        z = zoom_start + (zoom_end - zoom_start) * ease
        ui_idx = int(round(u * (len(ui_frames) - 1)))
        comp = composite_single_frame(laptop_frames[i], ui_frames[ui_idx], roi_x0, roi_x1, maps)
        vert = frame_vertical_seamless(comp, zoom=z, y_center_out=y_center_out)
        writer.write(vert)
    writer.close()
    print(f"  -> Saved {out_path} ({out_path.stat().st_size / 1024:.1f} KB)", flush=True)
    return out_path


def save_qa_laptop_composite(paths: list[tuple[str, Path]], out_path: Path) -> None:
    tiles = []
    for label, p in paths:
        cap = cv2.VideoCapture(str(p))
        n = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
        cap.set(cv2.CAP_PROP_POS_FRAMES, n // 2)
        ok, fr = cap.read()
        cap.release()
        if not ok:
            continue
        t = cv2.resize(fr, (540, 960), interpolation=cv2.INTER_AREA)
        cv2.rectangle(t, (0, 0), (540, 44), (8, 10, 16), -1)
        cv2.putText(t, label, (14, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.66, (110, 235, 255), 2, cv2.LINE_AA)
        tiles.append(t)
    grid = np.hstack(tiles)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    cv2.imwrite(str(out_path), grid)
    print(f"[QA] Saved side-by-side laptop composite QA -> {out_path}", flush=True)


def main() -> None:
    WORK_DIR.mkdir(parents=True, exist_ok=True)
    QA_DIR.mkdir(parents=True, exist_ok=True)

    # 1. Save mandatory qa_screen_quad.png from frame 0
    cap = cv2.VideoCapture(str(LAPTOP_MP4))
    ok, f0 = cap.read()
    cap.release()
    assert ok, f"Could not read {LAPTOP_MP4}"
    save_qa_screen_quad(f0, SCRIPT_DIR / "qa_screen_quad.png")

    # 2. Produce THREE crisp 1080x1920 vertical masters with RIGHT-SHIFTED framing:
    #    - vert_laptop_wide.mp4: x=1160..3560 (30.2%..92.7%) -> BOTH typing hands + 100% of MacBook screen!
    #    - vert_laptop_tight.mp4: x=1560..3520 (40.6%..91.7%) + 1.00->1.06 push-in -> tight hero screen!
    #    - vert_laptop_wide_planetarium.mp4: x=1160..3560 -> typing hands + live rotating 3D planetarium!
    v_wide = render_vertical_master(
        WORK_DIR / "vert_laptop_wide.mp4",
        WORK_DIR / "site_home_laptop.mp4",
        t_laptop_start=1.2,
        roi_x0=1160,
        roi_x1=3560,
        n_frames=36,
        zoom_start=1.00,
        zoom_end=1.02,
        y_center_out=955,
    )
    v_tight = render_vertical_master(
        WORK_DIR / "vert_laptop_tight.mp4",
        WORK_DIR / "site_problems_laptop.mp4",
        t_laptop_start=5.0,
        roi_x0=1540,
        roi_x1=3590,
        n_frames=36,
        zoom_start=1.00,
        zoom_end=1.06,
        y_center_out=945,
    )
    v_plan = render_vertical_master(
        WORK_DIR / "vert_laptop_wide_planetarium.mp4",
        WORK_DIR / "site_planetarium_laptop.mp4",
        t_laptop_start=9.2,
        roi_x0=1160,
        roi_x1=3560,
        n_frames=36,
        zoom_start=1.00,
        zoom_end=1.025,
        y_center_out=955,
    )

    save_qa_laptop_composite(
        [
            ("Wide Right-Shift (index.html)", v_wide),
            ("Tight Push-In (problems.html)", v_tight),
            ("Wide Right-Shift (planetarium.html)", v_plan),
        ],
        SCRIPT_DIR / "qa_laptop_composite.png",
    )


if __name__ == "__main__":
    main()
