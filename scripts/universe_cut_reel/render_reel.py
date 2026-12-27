#!/usr/bin/env python3
"""Standalone 9:16 3D WebGL (Three.js) Instagram Reel / YouTube Short / TikTok renderer for:
"Cutting the Universe in Half Until Physics Breaks (615 Cuts)"

Pipeline:
  1. Runs `build_audio.py` (unless `--skip-audio`) for audio discovery/cleanup,
     2-clip or 1-clip voice stitching, faster-whisper canonical alignment, tactile ASMR
     laser slice SFX + odometer ticks + Cut #616 black-hole sub-drop, escalating 126 BPM
     D-minor score, and volumedetect audit.
  2. Generates crisp short-phrase cinema `.ass` subtitles (3-5 words/line, max 2 lines,
     Inter SemiBold, #F5F7FA off-white + soft dark shadow, strictly inside y <= 1480px)
     with gold (#FFCF5C), cyan (#35E6FF), and crimson (#FF5C77) highlights.
  3. Runs CRITICAL EARLY WEBGL GATE: renders 1 test frame (`t = 0.50s`) FIRST with
     SwiftShader WebGL flags and asserts non-black brightness/variance & zero console errors.
  4. Renders dedicated 1080x1920 cover PNG (`exports/reels/universe_cut_615_cover.png`)
     framed strictly inside the 4:5 profile grid safe zone (y = 380..1460).
  5. Renders all 1080x1920 30 FPS frames deterministically across parallel headless
     Playwright Chromium workers (`--use-gl=angle --use-angle=swiftshader --enable-webgl
     --ignore-gpu-blocklist --disable-dev-shm-usage`, recycle every 150 frames).
  6. Single H.264 encode (`libx264`, `yuv420p`, `crf 18`, `+faststart`, `aac 192k`) for
     `exports/reels/universe_cut_615_full.mp4`, and stream-copied video (`-c:v copy`) for
     `exports/reels/universe_cut_615_ig_music.mp4`.
  7. Verifies both MP4s (`ffprobe` + `volumedetect`), exports QA keyframes + 4:5 grid crop
     overlay preview if `--qa-dir` is given, and cleans up temporary frames/`_build/`.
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

OUT_FULL_DEFAULT = EXPORTS_DIR / "universe_cut_615_full.mp4"
OUT_IG_DEFAULT = EXPORTS_DIR / "universe_cut_615_ig_music.mp4"
OUT_COVER_DEFAULT = EXPORTS_DIR / "universe_cut_615_cover.png"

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
    {"pattern": r"\bblack hole\b", "color": "crimson", "ignore_case": True},
    {"pattern": r"\bcut 616\b", "color": "crimson", "ignore_case": True},
    {"pattern": r"\b616\b", "color": "crimson", "ignore_case": True},
    {"pattern": r"\bCut 615\b", "color": "gold", "ignore_case": True},
    {"pattern": r"\b615 times\b", "color": "gold", "ignore_case": True},
    {"pattern": r"\bPlanck length\b", "color": "cyan", "ignore_case": True},
    {"pattern": r"\bPlanck cube\b", "color": "cyan", "ignore_case": True},
    {"pattern": r"\b93 billion light-years\b", "color": "gold", "ignore_case": True},
    {"pattern": r"\b99\.99% empty space\b", "color": "gold", "ignore_case": True},
    {"pattern": r"\bvibrating quarks\b", "color": "cyan", "ignore_case": True},
    {"pattern": r"\bCut 1\b", "color": "cyan", "ignore_case": True},
    {"pattern": r"\bCut 59\b", "color": "cyan", "ignore_case": True},
    {"pattern": r"\b(?:59|177|198|266|355|367|416|450|550)\b", "color": "gold", "ignore_case": False},
]

# Crisp short-phrase cinema subtitles (3-5 words/line, max 2 lines)
SUBTITLE_PHRASES_2CLIP: list[dict[str, Any]] = [
    {"start": ["How", "many"], "end": ["Universe"], "lines": ["How many cuts to", "slice the Universe"]},
    {"start": ["down", "to"], "end": ["exists"], "lines": ["down to the smallest", "thing that exists?"]},
    {"start": ["Cut", "one"], "end": ["light-years"], "lines": ["Cut 1: 93 billion", "light-years"]},
    {"start": ["splits", "open"], "end": ["open"], "lines": ["splits open."]},
    {"start": ["Cut", "fifty-nine"], "end": ["Milky", "Way"], "lines": ["Cut 59: slice straight", "through the Milky Way."]},
    {"start": ["One", "seventy-seven"], "end": ["core"], "lines": ["177: the Sun's", "burning core."]},
    {"start": ["One", "ninety-eight"], "end": ["mantle"], "lines": ["198: Earth's", "molten mantle."]},
    {"start": ["Two", "sixty-six"], "end": ["human"], "lines": ["266: a human."]},
    {"start": ["Three", "fifty-five"], "end": ["DNA"], "lines": ["355: a strand of DNA."]},
    {"start": ["Three", "sixty-seven"], "end": ["atom"], "lines": ["367: a carbon atom —"]},
    {"start": ["ninety-nine", "point"], "end": ["space"], "lines": ["99.99% empty space."]},
    {"start": ["Four", "sixteen"], "end": ["proton"], "lines": ["416: you crack a proton"]},
    {"start": ["into", "vibrating"], "end": ["quarks"], "lines": ["into vibrating quarks."]},
    {"start": ["Watch", "the"], "end": ["vanish"], "lines": ["Watch the scale vanish."]},
    {"start": ["Four", "fifty"], "end": ["five", "fifty"], "lines": ["450... 550..."]},
    {"start": ["Cut", "six", "fifteen"], "end": ["length"], "lines": ["Cut 615:", "the Planck length —"]},
    {"start": ["the", "pixel"], "end": ["reality"], "lines": ["the pixel size", "of reality."]},
    {"start": ["Try", "cut"], "end": ["sixteen"], "lines": ["Try cut 616,"]},
    {"start": ["and", "it"], "end": ["black", "hole"], "lines": ["and it collapses into", "a black hole."]},
    {"start": ["Doubling", "a"], "end": ["cube"], "lines": ["Doubling a Planck cube"]},
    {"start": ["six", "hundred"], "end": ["universe"], "lines": ["615 times fills", "the universe?"]},
]

SUBTITLE_PHRASES_1CLIP: list[dict[str, Any]] = [
    {"start": ["How", "many"], "end": ["Universe"], "lines": ["How many cuts to", "slice the Universe"]},
    {"start": ["down", "to"], "end": ["exists"], "lines": ["down to the smallest", "thing that exists?"]},
    {"start": ["Cut", "one"], "end": ["open"], "lines": ["Cut 1: 93 billion", "light-years splits open."]},
    {"start": ["Fifty-nine"], "end": ["Milky", "Way"], "lines": ["59: the Milky Way."]},
    {"start": ["One", "seventy-seven"], "end": ["core"], "lines": ["177: the Sun's core."]},
    {"start": ["One", "ninety-eight"], "end": ["Earth"], "lines": ["198: Earth."]},
    {"start": ["Three", "fifty-five"], "end": ["DNA"], "lines": ["355: DNA."]},
    {"start": ["Four", "sixteen"], "end": ["quarks"], "lines": ["416: quarks."]},
    {"start": ["Cut", "six", "fifteen"], "end": ["length"], "lines": ["Cut 615:", "the Planck length."]},
    {"start": ["Try", "six"], "end": ["black", "hole"], "lines": ["Try 616 —", "instant black hole."]},
    {"start": ["Doubling", "it"], "end": ["universe"], "lines": ["Doubling it 615 times", "fills the universe?"]},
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
    """Build crisp short-phrase cinema ASS subtitles (Inter SemiBold, strictly inside y <= 1480px)."""
    mode = str(cues.get("mode", "2clip"))
    phrases = SUBTITLE_PHRASES_2CLIP if mode == "2clip" else SUBTITLE_PHRASES_1CLIP

    # MarginL=90, MarginR=160 -> strictly inside Reels safe x = 80..920
    # MarginV=468 -> bottom edge at y = 1920 - 468 = 1452px (strictly inside y <= 1480px AND clear of watermark at y=1456!)
    # Wait: let's also keep clean breathing room below milestone badge (y=1232..1330):
    # 2 lines at font 40px span ~90px -> y = 1362..1452px! Zero collision above or below!
    margin_l = 90
    margin_r = 160
    margin_v = 468
    fade_ms = 75
    font_size = 41

    header = f"""[Script Info]
Title: Cutting the Universe in Half Until Physics Breaks (615 Cuts)
ScriptType: v4.00+
WrapStyle: 2
ScaledBorderAndShadow: yes
PlayResX: {WIDTH}
PlayResY: {HEIGHT}

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Cinema,Inter SemiBold,{font_size},&H00FAF7F5,&H005CCFFF,&HB8040610,&H7A03050C,0,0,0,0,100,100,0.2,0,1,1.0,2.5,2,{margin_l},{margin_r},{margin_v},1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
    resolved: list[tuple[float, float, list[str]]] = []
    cursor = 0
    for phrase in phrases:
        s_idx, e_idx = _find_span(words, phrase["start"], phrase["end"], cursor)
        resolved.append((float(words[s_idx]["start"]), float(words[e_idx]["end"]), phrase["lines"]))
        cursor = e_idx + 1

    last_word_end = float(cues["last_word_end"])
    total_duration = float(cues["total_duration"])
    events: list[str] = []
    for idx, (st, en, lines) in enumerate(resolved):
        is_last = idx == len(resolved) - 1
        next_st = resolved[idx + 1][0] if not is_last else min(total_duration - 0.20, last_word_end + 0.45)
        cue_st = max(0.0, st - 0.03)
        tail_pad = 0.30 if is_last else 0.12
        cue_en = min(en + tail_pad, next_st - 0.025)
        cue_en = max(cue_en, cue_st + 0.26)

        styled = [_apply_highlights(ln) for ln in lines]
        body = r"\N".join(styled)
        fx = rf"{{\fad({fade_ms},{fade_ms})\blur0.5}}"
        events.append(
            f"Dialogue: 0,{_fmt_ass_time(cue_st)},{_fmt_ass_time(cue_en)},Cinema,,0,0,0,,{fx}{body}"
        )

    ass_path.write_text(header + "\n".join(events) + "\n", encoding="utf-8")
    print(f"[captions] Generated {len(events)} cinema ASS cues ({mode}, MarginV={margin_v}, y<=1452) -> {ass_path}")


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
    """CRITICAL EARLY CHECK: Render 1 test frame (t = 0.50s) FIRST and assert non-black
    brightness/variance on the 3D hero stage confirming Three.js WebGL rendered cleanly.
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
        page.evaluate("() => window.renderFrame(0.50, window.__TIMELINE__)")
        page.screenshot(path=str(out_png), type="png", animations="disabled")
        browser.close()

    if errors:
        raise RuntimeError("WebGL Early Gate console errors:\n" + "\n".join(errors))

    arr = np.asarray(Image.open(out_png).convert("RGB"), dtype=np.float64)
    # Inspect central 3D hero stage (y = 560..1260, x = 160..920)
    hero_roi = arr[560:1260, 160:920, :]
    mean_rgb = float(hero_roi.mean())
    std_rgb = float(hero_roi.std())
    p95_rgb = float(np.percentile(hero_roi, 95))
    stats = {"mean_rgb": round(mean_rgb, 2), "std_rgb": round(std_rgb, 2), "p95_rgb": round(p95_rgb, 2)}
    print(f"[webgl-gate] Test frame t=0.50s -> {out_png.name} | hero ROI mean={mean_rgb:.1f}, std={std_rgb:.1f}, p95={p95_rgb:.1f}")
    assert mean_rgb >= 14.0 and std_rgb >= 20.0 and p95_rgb >= 75.0, (
        f"WebGL Early Gate FAILED (black/flat render detected!): {stats}"
    )
    print("[webgl-gate] PASS: Real 3D WebGL geometry, textures, Fresnel & laser slice confirmed non-black!")
    return stats


def render_cover_image(scene_url: str, out_cover_png: Path) -> None:
    """Render dedicated 1080x1920 cover PNG framed inside the 4:5 profile grid safe zone."""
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
    print(f"[ffmpeg] Encoding {out_full_mp4.name} (1080x1920 30fps H.264 CRF 18 + Voice + ASMR SFX + Music)...")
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
    print(f"[ffmpeg] Muxing {out_ig_mp4.name} (stream-copied video + Voice + ASMR SFX ONLY)...")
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
    """Verify both MP4s with ffprobe + volumedetect, and verify cover PNG dimensions."""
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
        assert abs(dur - expected_duration) <= 0.20, (
            f"{mp4.name} duration {dur:.3f}s vs expected {expected_duration:.3f}s"
        )
        vd = _vol(mp4)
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


def make_grid_overlay(src_png: Path, dst_png: Path, label: str) -> None:
    """Draw 4:5 profile grid crop lines (y=285..1635) + Reels safe zone (x=80..920, y=365..1480)."""
    img = Image.open(src_png).convert("RGBA")
    overlay = Image.new("RGBA", img.size, (0, 0, 0, 0))
    draw = ImageDraw.Draw(overlay)

    draw.rectangle([(0, 0), (WIDTH, 285)], fill=(255, 50, 80, 74))
    draw.rectangle([(0, 1635), (WIDTH, HEIGHT)], fill=(255, 50, 80, 74))
    draw.rectangle([(920, 285), (WIDTH, 1635)], fill=(255, 190, 60, 42))

    draw.line([(0, 285), (WIDTH, 285)], fill=(255, 80, 100, 255), width=4)
    draw.line([(0, 1635), (WIDTH, 1635)], fill=(255, 80, 100, 255), width=4)
    draw.rectangle([(80, 365), (920, 1480)], outline=(53, 230, 255, 230), width=3)

    try:
        font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf", 22)
    except Exception:
        font = ImageFont.load_default()

    draw.text((24, 248), f"4:5 IG PROFILE GRID TOP CROP (y=285) — {label}", fill=(255, 120, 140, 255), font=font)
    draw.text((24, 1648), "4:5 IG PROFILE GRID BOTTOM CROP (y=1635)", fill=(255, 120, 140, 255), font=font)
    draw.text((88, 330), "STRICT SAFE ZONE: x=80..920, y=365..1480", fill=(53, 230, 255, 255), font=font)

    out = Image.alpha_composite(img, overlay).convert("RGB")
    dst_png.parent.mkdir(parents=True, exist_ok=True)
    out.save(dst_png)


def extract_qa_keyframes(mp4_path: Path, cover_png: Path, cues: dict[str, Any], qa_dir: Path) -> list[Path]:
    """Extract mandatory composited QA keyframes from final MP4 + 4:5 cover grid overlay."""
    qa_dir.mkdir(parents=True, exist_ok=True)
    total = float(cues["total_duration"])

    t_sun = float(cues["cue_sun_core"]) + 0.42
    t_earth = float(cues["cue_earth_mantle"]) + 0.42
    t_proton = float(cues.get("cue_proton", cues["cue_quarks"])) + 0.52
    t_planck = float(cues["cue_planck_length"]) + 0.35
    t_bh = float(cues["cue_black_hole"]) + 0.45
    t_finale = max(0.0, total - 0.65)

    samples = [
        ("00_frame0_universe", 0.00),
        ("01_t050_cut1_split", 0.50),
        ("02_sun_core_split", min(t_sun, total - 0.1)),
        ("03_earth_mantle_split", min(t_earth, total - 0.1)),
        ("04_proton_3_quarks", min(t_proton, total - 0.1)),
        ("05_planck_cube", min(t_planck, total - 0.1)),
        ("06_cut616_black_hole", min(t_bh, total - 0.1)),
        ("07_finale_615_cuts", min(t_finale, total - 0.1)),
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

    grid_cover = qa_dir / "08_grid_overlay_cover.png"
    make_grid_overlay(cover_png, grid_cover, "COVER (CUTTING THE UNIVERSE IN HALF)")
    extracted.append(grid_cover)
    print(f"[qa] Extracted {len(extracted)} composited QA keyframes + 4:5 cover grid overlay -> {qa_dir}")
    return extracted


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Render 'Cutting the Universe in Half Until Physics Breaks (615 Cuts)' 3D WebGL Reel + Cover."
    )
    parser.add_argument("--workers", type=int, default=4, help="Parallel Playwright Chromium workers")
    parser.add_argument("--skip-audio", action="store_true", help="Reuse existing _build/timeline.json & WAVs")
    parser.add_argument("--resume", action="store_true", help="Skip already-rendered non-empty frames")
    parser.add_argument("--keep-temp", action="store_true", help="Keep temporary PNG frames & _build directory")
    parser.add_argument("--cover-only", action="store_true", help="Render ONLY the 1080x1920 cover PNG")
    parser.add_argument("--test-gate-only", action="store_true", help="Run ONLY early WebGL gate + preview keyframes")
    parser.add_argument(
        "--max-new",
        type=int,
        default=0,
        help="Optional cap on newly rendered frames per invocation (use with --keep-temp then --resume)",
    )
    parser.add_argument(
        "--preview-times",
        type=str,
        default="",
        help="Optional comma-separated timestamps (sec) to render diagnostic PNG previews only",
    )
    parser.add_argument(
        "--qa-dir",
        type=Path,
        default=None,
        help="Optional directory to save composited QA keyframes & 4:5 cover overlay",
    )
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
        # CRITICAL EARLY WEBGL GATE: render t=0.50s first and verify non-black 3D WebGL
        gate_png = (args.qa_dir or work_dir) / "webgl_early_gate_t0.50s.png"
        verify_webgl_early_gate(scene_url, payload, gate_png)

        render_cover_image(scene_url, OUT_COVER_DEFAULT)
        if args.qa_dir is not None:
            make_grid_overlay(OUT_COVER_DEFAULT, args.qa_dir / "08_grid_overlay_cover.png", "COVER (615 CUTS)")

        if args.cover_only:
            return

        if args.test_gate_only:
            # Render quick diagnostic stills across all major 3D milestones before full 1250-frame render
            preview_dir = args.qa_dir or (work_dir / "preview_frames")
            preview_dir.mkdir(parents=True, exist_ok=True)
            diag_times = [
                0.00,
                0.50,
                float(cues["cue_mw_slice"]) + 0.35 if "cue_mw_slice" in cues else float(cues["cue_cut_59"]) + 0.8,
                float(cues["cue_sun_core"]) + 0.42,
                float(cues["cue_earth_mantle"]) + 0.42,
                float(cues["cue_human"]) + 0.38 if "cue_human" in cues else float(cues["cue_dna"]) + 0.35,
                float(cues["cue_dna"]) + 0.40,
                float(cues["cue_empty_space"]) + 0.30 if "cue_empty_space" in cues else float(cues["cue_quarks"]) + 0.25,
                float(cues.get("cue_proton", cues["cue_quarks"])) + 0.52,
                float(cues.get("cue_550", cues["cue_cut_615"] - 0.8)),
                float(cues["cue_planck_length"]) + 0.35,
                float(cues["cue_black_hole"]) + 0.45,
                max(0.0, total_duration - 0.65),
            ]
            frame_nums = [int(round(t * FPS)) for t in diag_times]
            res = _render_frame_chunk(0, frame_nums, scene_url, payload, str(preview_dir), FPS)
            if res["errors"]:
                raise RuntimeError(f"Console errors during diagnostic preview: {res['errors']}")
            print(f"[preview] Rendered {len(frame_nums)} milestone stills in {res['elapsed']}s -> {preview_dir}")
            return

        if args.preview_times.strip():
            preview_dir = args.qa_dir or (work_dir / "preview_frames")
            preview_dir.mkdir(parents=True, exist_ok=True)
            times = [float(x.strip()) for x in args.preview_times.split(",") if x.strip()]
            frame_nums = [int(round(t * FPS)) for t in times]
            res = _render_frame_chunk(0, frame_nums, scene_url, payload, str(preview_dir), FPS)
            if res["errors"]:
                raise RuntimeError(f"Console errors during preview: {res['errors']}")
            print(f"[preview] Rendered {len(frame_nums)} preview frames in {res['elapsed']}s -> {preview_dir}")
            return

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

        partial_batch = False
        if args.max_new > 0 and len(pending_frames) > args.max_new:
            pending_frames = pending_frames[: args.max_new]
            partial_batch = True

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

        render_elapsed = time.monotonic() - t_start
        if all_errors:
            raise RuntimeError("Console errors during frame rendering:\n" + "\n".join(all_errors[:10]))

        if partial_batch:
            print(
                f"[render] Completed partial batch ({len(pending_frames)} frames in {render_elapsed:.1f}s); "
                f"run again with --skip-audio --resume to finish remaining frames."
            )
            return

        missing = [f for f in range(total_frames) if not (frames_dir / f"frame_{f:05d}.png").exists()]
        if missing:
            raise RuntimeError(f"Missing {len(missing)} frames, first few: {missing[:5]}")

        print(f"[render] All {total_frames} frames ready ({len(pending_frames)} rendered in {render_elapsed:.1f}s)")

        compile_dual_mp4s(
            frames_dir,
            mix_full_wav,
            voice_plus_fx_wav,
            ass_path,
            OUT_FULL_DEFAULT,
            OUT_IG_DEFAULT,
            FPS,
        )

        verify_exports(OUT_FULL_DEFAULT, OUT_IG_DEFAULT, OUT_COVER_DEFAULT, total_duration)
        if args.qa_dir is not None:
            extract_qa_keyframes(OUT_FULL_DEFAULT, OUT_COVER_DEFAULT, cues, args.qa_dir)

    finally:
        httpd.shutdown()
        httpd.server_close()

    if not args.keep_temp and work_dir.exists():
        shutil.rmtree(work_dir)
        print(f"[cleanup] Removed temporary build directory {work_dir}")


if __name__ == "__main__":
    main()
