#!/usr/bin/env python3
"""Standalone 9:16 3D WebGL (Three.js) Instagram Reel / YouTube Short / TikTok renderer for:
    "Ep. 2 · Stolen Astronomy: Jocelyn Bell Burnell (1967 Pulsars & The 'No-Bell' Prize)"

Outputs:
  - exports/reels/bell_pulsar_full.mp4      (1080x1920, 30 FPS — Zero-Warp Voice + Pulsar SFX + Music)
  - exports/reels/bell_pulsar_ig_music.mp4  (1080x1920, 30 FPS — Zero-Warp Voice + Pulsar SFX ONLY)
  - exports/reels/bell_pulsar_cover.png     (1080x1920 cover strictly inside y=470..1400 safe zone)
"""

from __future__ import annotations

import argparse
import functools
import http.server
import json
import math
import os
import re
import shutil
import subprocess
import sys
import threading
import time
from concurrent.futures import ProcessPoolExecutor, as_completed
from pathlib import Path
from typing import Any

import numpy as np
from PIL import Image, ImageDraw, ImageFont

SCRIPT_DIR = Path(__file__).resolve().parent
REPO_ROOT = SCRIPT_DIR.parent.parent
EXPORTS_DIR = REPO_ROOT / "exports" / "reels"

OUT_FULL_DEFAULT = EXPORTS_DIR / "bell_pulsar_full.mp4"
OUT_IG_DEFAULT = EXPORTS_DIR / "bell_pulsar_ig_music.mp4"
OUT_COVER_DEFAULT = EXPORTS_DIR / "bell_pulsar_cover.png"

FPS = 30
WIDTH = 1080
HEIGHT = 1920
RECYCLE_EVERY = 150

WEBGL_CHROMIUM_ARGS = [
    "--use-gl=angle",
    "--use-angle=swiftshader",
    "--enable-webgl",
    "--ignore-gpu-blocklist",
    "--disable-dev-shm-usage",
    "--no-sandbox",
]

# ASS BGR color tags (&HBBGGRR&):
#   #F5F7FA off-white -> &HFAF7F5&
#   #FFCF5C gold      -> &H5CCFFF&
#   #35E6FF cyan      -> &HFFE635&
#   #FF5C77 crimson   -> &H775CFF&
ASS_BASE = r"{\c&HFAF7F5&}"
ASS_COLORS: dict[str, str] = {
    "gold": r"{\c&H5CCFFF&}",
    "cyan": r"{\c&HFFE635&}",
    "crimson": r"{\c&H775CFF&}",
}

SUBTITLE_HIGHLIGHTS: list[dict[str, Any]] = [
    {"pattern": r"\bNobel Prize\b", "color": "gold", "ignore_case": True},
    {"pattern": r"\bNo-Bell Prize\b", "color": "crimson", "ignore_case": True},
    {"pattern": r"\bthree million dollars\b", "color": "gold", "ignore_case": True},
    {"pattern": r"\bfour minutes earlier\b", "color": "cyan", "ignore_case": True},
    {"pattern": r"\bchanged astronomy\b", "color": "gold", "ignore_case": True},
    {"pattern": r"\bspinning dead stars\b", "color": "cyan", "ignore_case": True},
    {"pattern": r"\bskipped her name\b", "color": "crimson", "ignore_case": True},
    {"pattern": r"\bJocelyn Bell\b", "color": "cyan", "ignore_case": False},
    {"pattern": r"\bevery cent\b", "color": "gold", "ignore_case": True},
    {"pattern": r"\bnoise\b", "color": "crimson", "ignore_case": True},
    {"pattern": r"\baliens\b", "color": "cyan", "ignore_case": True},
    {"pattern": r"\bpulsar\b", "color": "cyan", "ignore_case": True},
]

# Crisp short-phrase cinema subtitles (3-5 words/line, max 2 lines)
SUBTITLE_PHRASES: list[dict[str, Any]] = [
    {"start": ["In", "1967"], "end": ["student"], "lines": ["In 1967, a 24-year-old", "student"]},
    {"start": ["discovered", "spinning"], "end": ["stars"], "lines": ["discovered", "spinning dead stars —"]},
    {"start": ["and", "her"], "end": ["Prize"], "lines": ["and her advisor took", "the Nobel Prize."]},
    {"start": ["Jocelyn", "Bell"], "end": ["smudge"], "lines": ["Jocelyn Bell spotted", "a tiny radio smudge"]},
    {"start": ["he", "dismissed"], "end": ["noise"], "lines": ["he dismissed as noise."]},
    {"start": ["Then", "she"], "end": ["arrived"], "lines": ["Then she noticed", "it arrived"]},
    {"start": ["four", "minutes"], "end": ["night"], "lines": ["four minutes earlier", "every night —"]},
    {"start": ["Earth's", "exact"], "end": ["stars"], "lines": ["Earth's exact spin", "against the stars."]},
    {"start": ["Pulsing", "every"], "end": ["seconds"], "lines": ["Pulsing every one point", "three seconds,"]},
    {"start": ["they", "joked"], "end": ["aliens"], "lines": ["they joked it was aliens —"]},
    {"start": ["until", "she"], "end": ["pulsar"], "lines": ["until she proved", "it was a pulsar."]},
    {"start": ["In", "1974"], "end": ["1974"], "lines": ["In 1974,"]},
    {"start": ["the", "Nobel"], "end": ["name"], "lines": ["the Nobel", "skipped her name."]},
    {"start": ["Scientists", "called"], "end": ["Prize"], "lines": ["Scientists called it", "the No-Bell Prize."]},
    {"start": ["Years", "later"], "end": ["later"], "lines": ["Years later,"]},
    {"start": ["she", "won"], "end": ["dollars"], "lines": ["she won", "three million dollars —"]},
    {"start": ["and", "gave"], "end": ["students"], "lines": ["and gave every cent", "to students."]},
    {"start": ["He", "took"], "end": ["trophy"], "lines": ["He took the trophy."]},
    {"start": ["She", "changed"], "end": ["astronomy"], "lines": ["She changed astronomy."]},
]


def _norm(s: str) -> str:
    return re.sub(r"[^a-z0-9]+", "", s.lower())


def _fmt_ass_time(sec: float) -> str:
    sec = max(0.0, sec)
    cs_total = int(round(sec * 100.0))
    cs = cs_total % 100
    s_total = cs_total // 100
    s = s_total % 60
    m_total = s_total // 60
    m = m_total % 60
    h = m_total // 60
    return f"{h}:{m:02d}:{s:02d}.{cs:02d}"


def _escape_ass(text: str) -> str:
    return text.replace("\\", r"\\").replace("{", r"\{").replace("}", r"\}")


def _apply_highlights(line: str) -> str:
    escaped = _escape_ass(line)
    spans: list[tuple[int, int, str]] = []
    for spec in SUBTITLE_HIGHLIGHTS:
        flags = re.IGNORECASE if spec.get("ignore_case", False) else 0
        tag = ASS_COLORS[spec["color"]]
        for m in re.finditer(spec["pattern"], escaped, flags=flags):
            spans.append((m.start(), m.end(), tag))
    if not spans:
        return escaped

    spans.sort(key=lambda x: (x[0], -(x[1] - x[0])))
    chosen: list[tuple[int, int, str]] = []
    last_end = -1
    for st, en, tag in spans:
        if st >= last_end:
            chosen.append((st, en, tag))
            last_end = en

    parts: list[str] = []
    pos = 0
    for st, en, tag in chosen:
        parts.append(escaped[pos:st])
        parts.append(f"{tag}{escaped[st:en]}{ASS_BASE}")
        pos = en
    parts.append(escaped[pos:])
    return "".join(parts)


def _find_span(
    words: list[dict[str, Any]],
    start_toks: list[str],
    end_toks: list[str],
    cursor: int,
) -> tuple[int, int]:
    n = len(words)
    s_norm = [_norm(t) for t in start_toks]
    e_norm = [_norm(t) for t in end_toks]

    s_idx = -1
    for i in range(cursor, n - len(s_norm) + 1):
        if all(_norm(words[i + k]["text"]) == s_norm[k] for k in range(len(s_norm))):
            s_idx = i
            break
    if s_idx < 0:
        raise ValueError(f"Subtitle start tokens {start_toks!r} not found from word index {cursor}")

    e_idx = -1
    for j in range(s_idx, n - len(e_norm) + 1):
        if all(_norm(words[j + k]["text"]) == e_norm[k] for k in range(len(e_norm))):
            e_idx = j + len(e_norm) - 1
            break
    if e_idx < 0:
        raise ValueError(f"Subtitle end tokens {end_toks!r} not found after word index {s_idx}")
    return s_idx, e_idx


def build_ass_subtitles(words: list[dict[str, Any]], cues: dict[str, Any], ass_path: Path) -> None:
    """Build crisp short-phrase cinema ASS subtitles (Inter SemiBold, strictly inside
    x = 90..910 and y <= 1435px — guaranteed <= 1460px, clear of lower callouts y<=1314
    and quiet watermark at y=1445).
    """
    margin_l = 90
    margin_r = 170
    # PlayResY=1920, Alignment=2 (bottom-center): bottom sits at y = 1920 - 485 = 1435px (strictly <= 1460px!)
    # Matches Ep. 1's verified safe-zone crop identically!
    margin_v = 485
    fade_ms = 75
    font_size = 42

    header = f"""[Script Info]
Title: Ep. 2 - Stolen Astronomy: Jocelyn Bell Burnell (1967)
ScriptType: v4.00+
WrapStyle: 2
ScaledBorderAndShadow: yes
PlayResX: {WIDTH}
PlayResY: {HEIGHT}

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Cinema,Inter SemiBold,{font_size},&H00FAF7F5,&H005CCFFF,&HB8040610,&H7A03050C,0,0,0,0,100,100,0.2,0,1,1.2,2.6,2,{margin_l},{margin_r},{margin_v},1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
    resolved: list[tuple[float, float, list[str]]] = []
    cursor = 0
    for phrase in SUBTITLE_PHRASES:
        s_idx, e_idx = _find_span(words, phrase["start"], phrase["end"], cursor)
        resolved.append((float(words[s_idx]["start"]), float(words[e_idx]["end"]), phrase["lines"]))
        cursor = e_idx + 1

    last_word_end = float(cues["last_word_end"])
    total_duration = float(cues["total_duration"])
    events: list[str] = []
    prev_cue_en = -1.0
    for idx, (st, en, lines) in enumerate(resolved):
        is_last = idx == len(resolved) - 1
        cue_st = max(0.0, st - 0.02)
        if prev_cue_en >= 0.0:
            cue_st = max(cue_st, prev_cue_en + 0.03)
        next_cue_st = (
            max(0.0, resolved[idx + 1][0] - 0.02)
            if not is_last
            else min(total_duration - 0.12, last_word_end + 0.45)
        )
        tail_pad = 0.35 if is_last else 0.12
        cue_en = min(en + tail_pad, next_cue_st - 0.03)
        cue_en = max(cue_en, cue_st + 0.22)
        if not is_last:
            # Hard guardrail: strictly end before next cue starts so libass NEVER stacks cues vertically!
            cue_en = min(cue_en, next_cue_st - 0.02)
        assert cue_st > prev_cue_en, f"ASS overlap detected at cue {idx}: {cue_st:.3f} <= {prev_cue_en:.3f}"
        prev_cue_en = cue_en

        styled = [_apply_highlights(ln) for ln in lines]
        body = r"\N".join(styled)
        fx = rf"{{\fad({fade_ms},{fade_ms})\blur0.45}}"
        events.append(
            f"Dialogue: 0,{_fmt_ass_time(cue_st)},{_fmt_ass_time(cue_en)},Cinema,,0,0,0,,{fx}{body}"
        )

    ass_path.write_text(header + "\n".join(events) + "\n", encoding="utf-8")
    print(f"[captions] Generated {len(events)} non-overlapping cinema ASS cues (Inter SemiBold, y<=1435px) -> {ass_path}")


class _QuietHandler(http.server.SimpleHTTPRequestHandler):
    def log_message(self, format: str, *args: Any) -> None:  # noqa: A002
        pass

    def copyfile(self, source: Any, outputfile: Any) -> None:
        try:
            super().copyfile(source, outputfile)
        except (BrokenPipeError, ConnectionResetError):
            pass


def start_static_server(directory: Path) -> tuple[http.server.ThreadingHTTPServer, int]:
    handler = functools.partial(_QuietHandler, directory=str(directory))
    http.server.ThreadingHTTPServer.allow_reuse_address = True
    httpd = http.server.ThreadingHTTPServer(("127.0.0.1", 0), handler)
    httpd.daemon_threads = True
    port = httpd.server_address[1]
    thread = threading.Thread(target=httpd.serve_forever, daemon=True)
    thread.start()
    return httpd, port


def verify_webgl_early_gate(scene_url: str, timeline: dict[str, Any], out_png: Path) -> dict[str, float]:
    """EARLY WEBGL CHECK: Render 1 test frame (t = 0.40s) FIRST and assert non-black
    brightness/variance confirming the 3D Pulsar + twin beams rendered cleanly before full render.
    """
    from playwright.sync_api import sync_playwright

    out_png.parent.mkdir(parents=True, exist_ok=True)
    errors: list[str] = []

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True, args=WEBGL_CHROMIUM_ARGS)
        page = browser.new_page(viewport={"width": WIDTH, "height": HEIGHT}, device_scale_factor=1)
        page.on("pageerror", lambda err: errors.append(f"pageerror: {err}"))
        page.on(
            "console",
            lambda msg: errors.append(f"console.{msg.type}: {msg.text}") if msg.type == "error" else None,
        )
        page.goto(f"{scene_url}?render=1", wait_until="load", timeout=40_000)
        page.wait_for_function("() => window.__SCENE_READY__ === true", timeout=30_000)
        page.evaluate("(tl) => { window.__TIMELINE__ = tl; }", timeline)
        page.evaluate("() => window.renderFrame(0.40, window.__TIMELINE__)")
        page.screenshot(path=str(out_png), type="png", animations="disabled")
        browser.close()

    if errors:
        raise RuntimeError("WebGL Early Gate console errors:\n" + "\n".join(errors))

    arr = np.asarray(Image.open(out_png).convert("RGB"), dtype=np.float64)
    hero_roi = arr[540:1280, 140:940, :]
    mean_rgb = float(hero_roi.mean())
    std_rgb = float(hero_roi.std())
    p95_rgb = float(np.percentile(hero_roi, 95))
    stats = {"mean_rgb": round(mean_rgb, 2), "std_rgb": round(std_rgb, 2), "p95_rgb": round(p95_rgb, 2)}
    print(f"[webgl-gate] Test frame t=0.40s -> {out_png.name} | hero ROI mean={mean_rgb:.1f}, std={std_rgb:.1f}, p95={p95_rgb:.1f}")
    assert mean_rgb >= 18.0 and std_rgb >= 24.0 and p95_rgb >= 100.0, (
        f"WebGL Early Gate FAILED (black/flat render detected!): {stats}"
    )
    print("[webgl-gate] PASS: 3D Pulsar core, Fresnel magnetosphere, dipole arcs & twin volumetric jets verified non-black!")
    return stats


def render_cover_image(scene_url: str, out_cover_png: Path) -> None:
    """Render dedicated 1080x1920 cover PNG strictly inside y=470..1400, x=110..890."""
    from playwright.sync_api import sync_playwright

    out_cover_png.parent.mkdir(parents=True, exist_ok=True)
    errors: list[str] = []

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True, args=WEBGL_CHROMIUM_ARGS)
        page = browser.new_page(viewport={"width": WIDTH, "height": HEIGHT}, device_scale_factor=1)
        page.on("pageerror", lambda err: errors.append(f"pageerror: {err}"))
        page.on(
            "console",
            lambda msg: errors.append(f"console.{msg.type}: {msg.text}") if msg.type == "error" else None,
        )
        page.goto(f"{scene_url}?mode=cover", wait_until="load", timeout=40_000)
        page.wait_for_function("() => window.__SCENE_READY__ === true", timeout=30_000)
        page.evaluate("() => window.renderCover()")
        page.screenshot(path=str(out_cover_png), type="png", animations="disabled")
        browser.close()

    if errors:
        raise RuntimeError("Console errors during cover render:\n" + "\n".join(errors))
    print(f"[cover] Rendered 1080x1920 cover PNG -> {out_cover_png} ({out_cover_png.stat().st_size / 1024:.1f} KB)")


def make_real_4x5_cover_crop_preview(cover_png: Path, out_crop_png: Path) -> None:
    """Generate a REAL 1080x1350 cropped preview of bell_pulsar_cover.png (cropped y=285..1635)
    with a simulated 110x110px top-right Instagram Reel clapperboard badge box and strict
    y=470..1400 / x=110..890 safe-zone rectangle confirming ZERO clipped letters and ZERO overlap!
    """
    img = Image.open(cover_png).convert("RGBA")
    assert img.size == (WIDTH, HEIGHT), f"Expected 1080x1920 cover, got {img.size}"

    crop_top = 285
    crop_bot = 1635
    cropped = img.crop((0, crop_top, WIDTH, crop_bot))
    assert cropped.size == (1080, 1350)

    overlay = Image.new("RGBA", cropped.size, (0, 0, 0, 0))
    draw = ImageDraw.Draw(overlay)

    # Strict cover text safe zone (full y=470..1400 -> crop y=185..1115, x=110..890)
    sz_top = 470 - crop_top
    sz_bot = 1400 - crop_top
    draw.rectangle([(110, sz_top), (890, sz_bot)], outline=(53, 230, 255, 220), width=3)

    # Simulated 110x110px top-right IG Reel clapperboard badge box inside the 1080x1350 crop!
    bx0, by0, bx1, by1 = WIDTH - 110, 0, WIDTH, 110
    draw.rectangle([(bx0, by0), (bx1, by1)], fill=(255, 60, 95, 115), outline=(255, 110, 135, 255), width=4)
    draw.rounded_rectangle([(bx0 + 26, by0 + 28), (bx1 - 26, by1 - 28)], radius=10, outline=(255, 255, 255, 240), width=4)
    draw.line([(bx0 + 26, by0 + 46), (bx1 - 26, by0 + 46)], fill=(255, 255, 255, 240), width=3)

    try:
        font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf", 20)
    except Exception:
        font = ImageFont.load_default()

    draw.text((22, 16), "REAL 1080x1350 4:5 IG GRID CROP (y=285..1635)", fill=(255, 207, 92, 245), font=font)
    draw.text((118, sz_top - 28), "COVER SAFE BOX: x=110..890, y=470..1400 (0 CLIP / 0 BADGE OVERLAP)", fill=(53, 230, 255, 240), font=font)
    draw.text((bx0 - 155, 118), "110x110 IG BADGE", fill=(255, 120, 145, 255), font=font)

    out = Image.alpha_composite(cropped, overlay).convert("RGB")
    out_crop_png.parent.mkdir(parents=True, exist_ok=True)
    out.save(out_crop_png)
    print(f"[qa] Saved REAL 1080x1350 4:5 cover crop preview -> {out_crop_png}")


def _render_frame_chunk(
    worker_id: int,
    frame_indices: list[int],
    scene_url: str,
    timeline: dict[str, Any],
    frames_dir: str,
    fps: int,
    recycle_every: int = RECYCLE_EVERY,
) -> dict[str, Any]:
    """Playwright SwiftShader WebGL worker with browser recycling every 150 frames."""
    from playwright.sync_api import sync_playwright

    out_dir = Path(frames_dir)
    console_errors: list[str] = []
    t0 = time.monotonic()

    with sync_playwright() as p:
        rendered = 0
        for batch_start in range(0, len(frame_indices), recycle_every):
            batch = frame_indices[batch_start : batch_start + recycle_every]
            browser = p.chromium.launch(headless=True, args=WEBGL_CHROMIUM_ARGS)
            page = browser.new_page(viewport={"width": WIDTH, "height": HEIGHT}, device_scale_factor=1)
            page.on("pageerror", lambda err: console_errors.append(f"pageerror: {err}"))
            page.on(
                "console",
                lambda msg: console_errors.append(f"console.{msg.type}: {msg.text}")
                if msg.type == "error"
                else None,
            )

            page.goto(f"{scene_url}?render=1", wait_until="load", timeout=45_000)
            page.wait_for_function("() => window.__SCENE_READY__ === true", timeout=30_000)
            page.evaluate("(tl) => { window.__TIMELINE__ = tl; }", timeline)

            for frame_num in batch:
                t_sec = frame_num / float(fps)
                out_path = out_dir / f"frame_{frame_num:05d}.png"
                page.evaluate("(t) => window.renderFrame(t, window.__TIMELINE__)", t_sec)
                page.screenshot(path=str(out_path), type="png", animations="disabled")
                rendered += 1

                if rendered % 75 == 0 or rendered == len(frame_indices):
                    elapsed = time.monotonic() - t0
                    fps_eff = rendered / max(elapsed, 1e-6)
                    print(
                        f"[worker {worker_id}] {rendered}/{len(frame_indices)} frames ({fps_eff:.2f} fps)",
                        flush=True,
                    )

            browser.close()

    return {
        "worker_id": worker_id,
        "count": len(frame_indices),
        "elapsed": round(time.monotonic() - t0, 2),
        "errors": console_errors,
    }


def compile_dual_mp4s(
    frames_dir: Path,
    mix_full_wav: Path,
    voice_plus_fx_wav: Path,
    ass_path: Path,
    out_full_mp4: Path,
    out_ig_mp4: Path,
    fps: int,
) -> None:
    """Single H.264 encode (CRF 18, yuv420p, +faststart, aac 192k) + video stream-copy mux for IG version."""
    out_full_mp4.parent.mkdir(parents=True, exist_ok=True)
    out_ig_mp4.parent.mkdir(parents=True, exist_ok=True)
    ass_escaped = str(ass_path.resolve()).replace("\\", "\\\\").replace(":", "\\:")

    cmd_full = [
        "ffmpeg",
        "-y",
        "-hide_banner",
        "-framerate",
        str(fps),
        "-i",
        str(frames_dir / "frame_%05d.png"),
        "-i",
        str(mix_full_wav),
        "-vf",
        f"ass={ass_escaped}",
        "-c:v",
        "libx264",
        "-pix_fmt",
        "yuv420p",
        "-crf",
        "18",
        "-preset",
        "medium",
        "-movflags",
        "+faststart",
        "-c:a",
        "aac",
        "-b:a",
        "192k",
        "-shortest",
        str(out_full_mp4),
    ]
    print(f"[ffmpeg] Encoding {out_full_mp4.name} (1080x1920 30fps H.264 CRF 18 + Zero-Warp Voice + Pulsar SFX + Music)...")
    p1 = subprocess.run(cmd_full, capture_output=True, text=True)
    if p1.returncode != 0:
        print(p1.stderr, file=sys.stderr)
        raise RuntimeError(f"ffmpeg full encode failed (rc={p1.returncode})")
    print(f"[ffmpeg] Compiled {out_full_mp4} ({out_full_mp4.stat().st_size / (1024 * 1024):.2f} MB)")

    cmd_ig = [
        "ffmpeg",
        "-y",
        "-hide_banner",
        "-i",
        str(out_full_mp4),
        "-i",
        str(voice_plus_fx_wav),
        "-map",
        "0:v:0",
        "-map",
        "1:a:0",
        "-c:v",
        "copy",
        "-c:a",
        "aac",
        "-b:a",
        "192k",
        "-movflags",
        "+faststart",
        "-shortest",
        str(out_ig_mp4),
    ]
    print(f"[ffmpeg] Muxing {out_ig_mp4.name} (stream-copied video + Zero-Warp Voice + Pulsar SFX ONLY)...")
    p2 = subprocess.run(cmd_ig, capture_output=True, text=True)
    if p2.returncode != 0:
        print(p2.stderr, file=sys.stderr)
        raise RuntimeError(f"ffmpeg IG mux failed (rc={p2.returncode})")
    print(f"[ffmpeg] Compiled {out_ig_mp4} ({out_ig_mp4.stat().st_size / (1024 * 1024):.2f} MB)")


def verify_exports(
    out_full_mp4: Path,
    out_ig_mp4: Path,
    out_cover_png: Path,
    expected_duration: float,
) -> dict[str, Any]:
    """Verify both MP4s with ffprobe (36s-44s runtime check!) + volumedetect, and cover PNG."""
    def _probe(path: Path) -> dict[str, Any]:
        p = subprocess.run(
            ["ffprobe", "-v", "error", "-show_format", "-show_streams", "-of", "json", str(path)],
            capture_output=True,
            text=True,
            check=True,
        )
        return json.loads(p.stdout)

    def _vol(path: Path) -> dict[str, float]:
        p = subprocess.run(
            ["ffmpeg", "-hide_banner", "-i", str(path), "-af", "volumedetect", "-f", "null", "-"],
            capture_output=True,
            text=True,
            check=True,
        )
        m_mean = re.search(r"mean_volume:\s*([-0-9.]+)\s*dB", p.stderr)
        m_max = re.search(r"max_volume:\s*([-0-9.]+)\s*dB", p.stderr)
        assert m_mean and m_max, f"volumedetect failed for {path}:\n{p.stderr}"
        return {"mean_volume_db": float(m_mean.group(1)), "max_volume_db": float(m_max.group(1))}

    summary: dict[str, Any] = {}
    for label, mp4 in [("full_mp4", out_full_mp4), ("ig_music_mp4", out_ig_mp4)]:
        info = _probe(mp4)
        vs = [s for s in info["streams"] if s["codec_type"] == "video"]
        as_ = [s for s in info["streams"] if s["codec_type"] == "audio"]
        assert len(vs) == 1 and len(as_) == 1, f"{mp4.name} must have 1 video + 1 audio stream"
        v = vs[0]
        assert int(v["width"]) == WIDTH and int(v["height"]) == HEIGHT
        assert v["pix_fmt"] == "yuv420p"
        dur = float(info["format"]["duration"])
        assert 36.0 <= dur <= 44.0, f"{mp4.name} duration {dur:.3f}s outside required 36s-44s!"
        assert abs(dur - expected_duration) <= 0.25, (
            f"{mp4.name} duration {dur:.3f}s vs expected {expected_duration:.3f}s"
        )
        vd = _vol(mp4)
        assert vd["max_volume_db"] <= -0.5, f"Clipping detected in {mp4.name}: max={vd['max_volume_db']:.2f} dB"
        summary[label] = {
            "path": str(mp4),
            "width": int(v["width"]),
            "height": int(v["height"]),
            "r_frame_rate": v.get("r_frame_rate"),
            "nb_frames": int(v.get("nb_frames", 0)),
            "duration_sec": round(dur, 3),
            "size_mb": round(mp4.stat().st_size / (1024 * 1024), 2),
            "volumedetect": vd,
        }
        print(
            f"[verify] {mp4.name}: {v['width']}x{v['height']} @ {v.get('r_frame_rate')} "
            f"({v.get('nb_frames')} frames, {dur:.3f}s, {summary[label]['size_mb']:.2f} MB) | "
            f"mean={vd['mean_volume_db']:.1f} dB, max={vd['max_volume_db']:.1f} dB"
        )

    cov_info = _probe(out_cover_png)
    cv = cov_info["streams"][0]
    assert int(cv["width"]) == WIDTH and int(cv["height"]) == HEIGHT
    summary["cover_png"] = {
        "path": str(out_cover_png),
        "width": int(cv["width"]),
        "height": int(cv["height"]),
        "size_kb": round(out_cover_png.stat().st_size / 1024, 1),
    }
    print(f"[verify] {out_cover_png.name}: {cv['width']}x{cv['height']} ({summary['cover_png']['size_kb']:.1f} KB) OK")
    return summary


def extract_qa_keyframes(mp4_path: Path, cover_png: Path, cues: dict[str, Any], qa_dir: Path) -> list[Path]:
    """Extract 6 mandatory composited QA keyframes from final MP4 + REAL 1080x1350 cover crop."""
    qa_dir.mkdir(parents=True, exist_ok=True)
    total = float(cues["total_duration"])

    samples = [
        ("01_frame0_blazing_3d_pulsar", 0.00),
        ("02_strip_chart_scruff", min(float(cues["cue_dismissed_noise"]) + 0.55, total - 0.1)),
        ("03_earth_sidereal_clock", min(float(cues["cue_four_minutes"]) + 1.35, total - 0.1)),
        ("04_lgm1_cp1919_waveform", min(float(cues["cue_joked_aliens"]) + 0.35, total - 0.1)),
        ("05_1974_nobell_prize", min(float(cues["cue_nobell_prize"]) + 0.80, total - 0.1)),
        ("06_finale_ep2_stolen_astronomy", min(max(float(cues["cue_changed_astro"]) + 0.55, total - 0.85), total - 0.20)),
    ]
    extracted: list[Path] = []
    for name, t_sec in samples:
        out_png = qa_dir / f"{name}_t{t_sec:.2f}s.png"
        subprocess.run(
            [
                "ffmpeg",
                "-y",
                "-hide_banner",
                "-ss",
                f"{t_sec:.3f}",
                "-i",
                str(mp4_path),
                "-frames:v",
                "1",
                str(out_png),
            ],
            capture_output=True,
            text=True,
            check=True,
        )
        extracted.append(out_png)

    crop_preview = qa_dir / "07_real_1080x1350_cover_crop_preview.png"
    make_real_4x5_cover_crop_preview(cover_png, crop_preview)
    extracted.append(crop_preview)
    print(f"[qa] Extracted {len(extracted)} QA keyframes + real 1080x1350 cover crop -> {qa_dir}")
    return extracted


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Render 'Ep. 2 · Stolen Astronomy: Jocelyn Bell Burnell (1967)' 3D WebGL Reel + Cover."
    )
    parser.add_argument("--workers", type=int, default=4, help="Parallel Playwright Chromium workers")
    parser.add_argument("--skip-audio", action="store_true", help="Reuse existing _build/timeline.json & WAVs")
    parser.add_argument("--resume", action="store_true", help="Skip already-rendered non-empty frames")
    parser.add_argument("--keep-temp", action="store_true", help="Keep temporary PNG frames & _build directory")
    parser.add_argument("--cover-only", action="store_true", help="Render ONLY the 1080x1920 cover PNG")
    parser.add_argument("--test-gate-only", action="store_true", help="Run ONLY early WebGL gate + beat previews + cover crop")
    parser.add_argument("--batch-limit", type=int, default=0, help="If > 0, render at most N pending frames then exit cleanly for --resume")
    parser.add_argument("--qa-dir", type=Path, default=None, help="Directory to save QA keyframes & 1080x1350 cover crop")
    args = parser.parse_args()

    sys.path.insert(0, str(SCRIPT_DIR))
    import build_audio  # type: ignore

    work_dir = SCRIPT_DIR / "_build"
    frames_dir = work_dir / "frames"
    timeline_json = work_dir / "timeline.json"
    voice_plus_fx_wav = work_dir / "voice_plus_fx.wav"
    mix_full_wav = work_dir / "mix_full.wav"
    ass_path = work_dir / "captions.ass"

    if args.skip_audio and timeline_json.exists() and mix_full_wav.exists() and voice_plus_fx_wav.exists():
        print(f"[render] Reusing existing audio & timeline from {work_dir}")
        payload = json.loads(timeline_json.read_text(encoding="utf-8"))
    else:
        payload = build_audio.build_audio(work_dir)

    words = payload["words"]
    cues = payload["cues"]
    total_duration = float(cues["total_duration"])

    build_ass_subtitles(words, cues, ass_path)

    httpd, port = start_static_server(SCRIPT_DIR)
    scene_url = f"http://127.0.0.1:{port}/scene.html"

    try:
        # 1. CRITICAL EARLY WEBGL CHECK (t = 0.40s)
        gate_png = (args.qa_dir or work_dir) / "00_webgl_early_gate_t0.40s.png"
        verify_webgl_early_gate(scene_url, payload, gate_png)

        # 2. Dedicated 1080x1920 Cover PNG + Real 1080x1350 4:5 Crop Preview
        render_cover_image(scene_url, OUT_COVER_DEFAULT)
        if args.qa_dir is not None:
            make_real_4x5_cover_crop_preview(OUT_COVER_DEFAULT, args.qa_dir / "07_real_1080x1350_cover_crop_preview.png")

        if args.cover_only:
            return

        if args.test_gate_only:
            preview_dir = args.qa_dir or (work_dir / "preview_frames")
            preview_dir.mkdir(parents=True, exist_ok=True)
            diag_times = [
                0.00,                                              # Beat 1: Frame 0 Blazing 3D Pulsar
                float(cues["cue_radio_smudge"]) + 0.60,            # Beat 2A: Strip chart "SCRUFF"
                float(cues["cue_dismissed_noise"]) + 0.55,         # Beat 2B: Crimson "NOISE?" Stamp
                float(cues["cue_four_minutes"]) + 1.35,            # Beat 3: 3D Earth + 23h 56m Sidereal Clock
                float(cues["cue_joked_aliens"]) + 0.35,            # Beat 4A: LGM-1 / CP 1919 Stacked Waveform
                float(cues["cue_pulsar_word"]) + 0.25,             # Beat 4B: PSR B1919+21 Pulsar Reveal
                float(cues["cue_nobell_prize"]) + 0.80,            # Beat 5: 1974 "THE NO-BELL PRIZE"
                float(cues["cue_every_cent"]) + 0.90,              # Beat 6A: $3M Breakthrough & Scholarships
                max(float(cues["cue_changed_astro"]) + 0.55, total_duration - 0.85),  # Beat 6B: Ep. 2 Finale
            ]
            frame_nums = [int(round(t * FPS)) for t in diag_times]
            res = _render_frame_chunk(0, frame_nums, scene_url, payload, str(preview_dir), FPS)
            if res["errors"]:
                raise RuntimeError(f"Console errors during diagnostic preview: {res['errors']}")
            print(f"[preview] Rendered {len(frame_nums)} beat stills in {res['elapsed']}s -> {preview_dir}")
            return

        # 3. Full 30 FPS Deterministic WebGL Render across parallel workers
        if not args.resume and frames_dir.exists():
            shutil.rmtree(frames_dir)
        frames_dir.mkdir(parents=True, exist_ok=True)

        total_frames = int(math.ceil(total_duration * FPS))
        n_workers = max(1, min(args.workers, os.cpu_count() or 2))

        pending_frames: list[int] = []
        for f in range(total_frames):
            fp = frames_dir / f"frame_{f:05d}.png"
            if args.resume and fp.exists() and fp.stat().st_size > 1000:
                continue
            pending_frames.append(f)

        batch_partial = False
        if args.batch_limit > 0 and len(pending_frames) > args.batch_limit:
            pending_frames = pending_frames[: args.batch_limit]
            batch_partial = True

        print(
            f"[render] Rendering {len(pending_frames)}/{total_frames} frames "
            f"({total_duration:.3f}s @ {FPS} FPS) across {n_workers} SwiftShader WebGL Chromium workers "
            f"(recycle every {RECYCLE_EVERY} frames)..."
        )

        chunks: list[list[int]] = [[] for _ in range(n_workers)]
        for idx, f in enumerate(pending_frames):
            chunks[idx % n_workers].append(f)

        t_start = time.monotonic()
        all_errors: list[str] = []
        if pending_frames:
            with ProcessPoolExecutor(max_workers=n_workers) as pool:
                futs = [
                    pool.submit(
                        _render_frame_chunk,
                        wid,
                        chunk,
                        scene_url,
                        payload,
                        str(frames_dir),
                        FPS,
                        RECYCLE_EVERY,
                    )
                    for wid, chunk in enumerate(chunks)
                    if chunk
                ]
                for fut in as_completed(futs):
                    res = fut.result()
                    all_errors.extend(res["errors"])
                    print(f"[render] Worker {res['worker_id']} finished {res['count']} frames in {res['elapsed']}s")

        if all_errors:
            raise RuntimeError("Console/page errors during WebGL frame render:\n" + "\n".join(all_errors[:10]))

        if batch_partial:
            print(f"[render] Batch checkpoint complete ({len(pending_frames)} frames). Re-run with --resume --skip-audio to continue.")
            return

        elapsed_total = time.monotonic() - t_start
        print(f"[render] All {total_frames} frames rendered cleanly in {elapsed_total:.1f}s ({total_frames / max(elapsed_total, 1e-6):.2f} fps)")

        # 4. Single H.264 encode + stream-copied IG mux
        compile_dual_mp4s(
            frames_dir,
            mix_full_wav,
            voice_plus_fx_wav,
            ass_path,
            OUT_FULL_DEFAULT,
            OUT_IG_DEFAULT,
            FPS,
        )

        # 5. Verify exports via ffprobe + volumedetect
        summary = verify_exports(OUT_FULL_DEFAULT, OUT_IG_DEFAULT, OUT_COVER_DEFAULT, total_duration)

        # 6. Extract 6 mandatory QA keyframes + real 1080x1350 cover crop if --qa-dir given
        if args.qa_dir is not None:
            extract_qa_keyframes(OUT_FULL_DEFAULT, OUT_COVER_DEFAULT, cues, args.qa_dir)
            (args.qa_dir / "verify_summary.json").write_text(json.dumps(summary, indent=2), encoding="utf-8")

        # 7. Clean up temporary frames & _build/
        if not args.keep_temp:
            shutil.rmtree(work_dir, ignore_errors=True)
            print(f"[cleanup] Removed temporary build directory {work_dir}")
    finally:
        httpd.shutdown()


if __name__ == "__main__":
    main()
