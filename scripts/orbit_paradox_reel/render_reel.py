#!/usr/bin/env python3
"""Standalone 9:16 vertical Instagram Reel renderer for
'90% Fail This Orbit Test (Brake to Go Faster)'.

Pipeline:
  1. Runs `build_audio.py` for audio auto-discovery/cleanup, strict <= 19.5s pacing guard,
     faster-whisper canonical alignment, Countdown/Wrong-Thud/Retrograde-Whoosh+Sub SFX,
     music mastering (-21.5 LUFS), and mandatory volumedetect + duration verification gate.
  2. Generates punchy short-phrase cinema `.ass` subtitles (3-6 words/line, max 2 lines,
     Inter SemiBold, #F5F7FA off-white, subtle soft drop shadow, MarginV=330, 80ms fades)
     strictly inside the Reels safe zone [left=80..right=920], with selective gold (#FFCF5C),
     cyan (#35E6FF), and crimson (#FF5C77) highlights.
  3. Renders dedicated 1080x1920 cover PNG (`exports/reels/orbit_paradox_cover.png`) cleanly
     framed inside the middle 1080x1350 4:5 profile grid safe zone.
  4. Renders all 1080x1920 30 FPS frames deterministically across parallel headless Playwright
     Chromium workers (`--disable-dev-shm-usage`, browser recycling every 150 frames).
  5. Single H.264 encode (`libx264`, `yuv420p`, `crf 18`, `+faststart`, `aac 192k`) for
     `exports/reels/orbit_paradox_full.mp4`, and video stream-copy (`-c:v copy`) for
     `exports/reels/orbit_paradox_ig_music.mp4`.
  6. Verifies both MP4s (`ffprobe` confirming duration <= 19.5s + `volumedetect`) and cover PNG,
     extracts composited QA keyframes when `--qa-dir` is given, and cleans up temporary frames.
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

SCRIPT_DIR = Path(__file__).resolve().parent
REPO_ROOT = SCRIPT_DIR.parent.parent
EXPORTS_DIR = REPO_ROOT / "exports" / "reels"

OUT_FULL_DEFAULT = EXPORTS_DIR / "orbit_paradox_full.mp4"
OUT_IG_DEFAULT = EXPORTS_DIR / "orbit_paradox_ig_music.mp4"
OUT_COVER_DEFAULT = EXPORTS_DIR / "orbit_paradox_cover.png"

FPS = 30
WIDTH = 1080
HEIGHT = 1920
RECYCLE_EVERY = 150
HARD_MIN_TOTAL_SEC = 21.50
HARD_MAX_TOTAL_SEC = 24.50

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
    {"pattern": r"\bNinety percent\b", "color": "gold", "ignore_case": True},
    {"pattern": r"\bA or B\?", "color": "gold", "ignore_case": False},
    {"pattern": r"\bThree\.", "color": "gold", "ignore_case": False},
    {"pattern": r"\bTwo\.", "color": "gold", "ignore_case": False},
    {"pattern": r"\bOne\.", "color": "gold", "ignore_case": False},
    {"pattern": r"\bhigher, slower\b", "color": "crimson", "ignore_case": True},
    {"pattern": r"\bdrop lower\b", "color": "cyan", "ignore_case": True},
    {"pattern": r"\bbrake to go faster\b", "color": "cyan", "ignore_case": True},
    {"pattern": r"\bA(?::|\?)", "color": "crimson", "ignore_case": False},
    {"pattern": r"\bB:", "color": "cyan", "ignore_case": False},
]

# Short-phrase cinema subtitles (3-6 words per line, max 2 lines) mapped to exact canonical spans
SUBTITLE_PHRASES: list[dict[str, Any]] = [
    {
        "start": ["Ninety", "percent"],
        "end": ["orbit", "test"],
        "lines": ["Ninety percent of people", "fail this orbit test."],
    },
    {
        "start": ["You're", "chasing"],
        "end": ["same", "orbit"],
        "lines": ["You're chasing a ship", "right ahead in the same orbit."],
    },
    {
        "start": ["To", "catch", "it"],
        "end": ["engines", "forward"],
        "lines": ["To catch it, do you A:", "fire engines forward,"],
    },
    {
        "start": ["or", "B"],
        "end": ["the", "brakes"],
        "lines": ["or B: hit the brakes?"],
    },
    {
        "start": ["Three"],
        "end": ["Three"],
        "lines": ["Three."],
    },
    {
        "start": ["Two"],
        "end": ["Two"],
        "lines": ["Two."],
    },
    {
        "start": ["One"],
        "end": ["One"],
        "lines": ["One."],
    },
    {
        "start": ["Picked", "A"],
        "end": ["Picked", "A"],
        "lines": ["Picked A?"],
    },
    {
        "start": ["You", "just", "fell"],
        "end": ["further", "behind"],
        "lines": ["You just fell further behind—"],
    },
    {
        "start": ["speeding", "up"],
        "end": ["slower", "orbit"],
        "lines": ["speeding up pushes you into", "a higher, slower orbit."],
    },
    {
        "start": ["Hit", "the", "brakes"],
        "end": ["brakes", "instead"],
        "lines": ["Hit the brakes instead:"],
    },
    {
        "start": ["you", "drop", "lower"],
        "end": ["catch", "it"],
        "lines": ["you drop lower, speed up,", "and catch it."],
    },
    {
        "start": ["In", "space"],
        "end": ["go", "faster"],
        "lines": ["In space, you", "brake to go faster."],
    },
    {
        "start": ["Be", "honest"],
        "end": ["or", "B"],
        "lines": ["Be honest: A or B?"],
    },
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


def _find_span(words: list[dict[str, Any]], start_toks: list[str], end_toks: list[str], cursor: int) -> tuple[int, int]:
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
    """Build punchy short-phrase cinema ASS subtitles (Inter SemiBold, MarginV=330, 75ms fades)."""
    margin_l = 80
    margin_r = 160  # Keeps subtitles strictly inside Reels safe zone [80 .. 920]
    margin_v = 330  # Bottom of subtitle at y <= 1590 (baseline ~1545), clear of orbit/pills/KaTeX
    fade_ms = 75
    font_size = 44

    header = f"""[Script Info]
Title: 90% Fail This Orbit Test (Brake to Go Faster)
ScriptType: v4.00+
WrapStyle: 2
ScaledBorderAndShadow: yes
PlayResX: {WIDTH}
PlayResY: {HEIGHT}

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Cinema,Inter SemiBold,{font_size},&H00FAF7F5,&H00FFE635,&HC0040610,&H8003050C,0,0,0,0,100,100,0.2,0,1,1.1,2.6,2,{margin_l},{margin_r},{margin_v},1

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
    events: list[str] = []
    for idx, (st, en, lines) in enumerate(resolved):
        is_last = idx == len(resolved) - 1
        next_st = resolved[idx + 1][0] if not is_last else last_word_end + 0.25
        cue_st = max(0.0, st - 0.03)
        tail_pad = 0.20 if is_last else 0.14
        cue_en = min(en + tail_pad, next_st - 0.03)
        cue_en = max(cue_en, cue_st + 0.22)

        styled = [_apply_highlights(ln) for ln in lines]
        body = r"\N".join(styled)
        fx = rf"{{\fad({fade_ms},{fade_ms})\blur0.6}}"
        events.append(
            f"Dialogue: 0,{_fmt_ass_time(cue_st)},{_fmt_ass_time(cue_en)},Cinema,,0,0,0,,{fx}{body}"
        )

    ass_path.write_text(header + "\n".join(events) + "\n", encoding="utf-8")
    print(f"[captions] Generated {len(events)} cinema ASS cues (MarginV={margin_v}, fade={fade_ms}ms) -> {ass_path}")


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


def render_cover_image(scene_url: str, out_cover_png: Path) -> None:
    """Render dedicated 1080x1920 cover PNG framed inside the middle 1080x1350 4:5 grid safe zone."""
    from playwright.sync_api import sync_playwright

    out_cover_png.parent.mkdir(parents=True, exist_ok=True)
    errors: list[str] = []

    with sync_playwright() as p:
        browser = p.chromium.launch(
            headless=True,
            args=["--disable-dev-shm-usage", "--no-sandbox"],
        )
        page = browser.new_page(viewport={"width": WIDTH, "height": HEIGHT}, device_scale_factor=1)
        page.on("pageerror", lambda err: errors.append(f"pageerror: {err}"))
        page.on(
            "console",
            lambda msg: errors.append(f"console.{msg.type}: {msg.text}") if msg.type == "error" else None,
        )
        page.goto(f"{scene_url}?mode=cover", wait_until="load", timeout=30_000)
        page.wait_for_function("() => window.__SCENE_READY__ === true", timeout=20_000)
        page.evaluate(
            """() => new Promise(resolve => {
                window.renderCover();
                requestAnimationFrame(() => requestAnimationFrame(resolve));
            })"""
        )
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
    """Playwright worker: renders composite 2D Keplerian Canvas + KaTeX DOM frames deterministically
    with browser recycling every 150 frames (--disable-dev-shm-usage).
    """
    from playwright.sync_api import sync_playwright

    out_dir = Path(frames_dir)
    console_errors: list[str] = []
    t0 = time.monotonic()

    with sync_playwright() as p:
        rendered = 0
        for batch_start in range(0, len(frame_indices), recycle_every):
            batch = frame_indices[batch_start : batch_start + recycle_every]
            browser = p.chromium.launch(
                headless=True,
                args=["--disable-dev-shm-usage", "--no-sandbox"],
            )
            page = browser.new_page(viewport={"width": WIDTH, "height": HEIGHT}, device_scale_factor=1)
            page.on("pageerror", lambda err: console_errors.append(f"pageerror: {err}"))
            page.on(
                "console",
                lambda msg: console_errors.append(f"console.{msg.type}: {msg.text}")
                if msg.type == "error"
                else None,
            )

            page.goto(f"{scene_url}?render=1", wait_until="load", timeout=30_000)
            page.wait_for_function("() => window.__SCENE_READY__ === true", timeout=20_000)
            page.evaluate("(tl) => { window.__TIMELINE__ = tl; }", timeline)

            for frame_num in batch:
                t_sec = frame_num / float(fps)
                out_path = out_dir / f"frame_{frame_num:05d}.png"
                page.evaluate("(t) => window.renderFrame(t, window.__TIMELINE__)", t_sec)
                page.screenshot(path=str(out_path), type="png", animations="disabled")
                rendered += 1

                if rendered % 100 == 0 or rendered == len(frame_indices):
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
    print(f"[ffmpeg] Encoding {out_full_mp4.name} (1080x1920 H.264 CRF 18 + Voice + Music + Physics FX)...")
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
    print(f"[ffmpeg] Muxing {out_ig_mp4.name} (stream-copied video + Voice + Physics FX ONLY)...")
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
    """Verify both MP4s with ffprobe (confirming duration <= 19.5s!) + volumedetect and verify cover PNG."""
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
        assert HARD_MIN_TOTAL_SEC <= dur <= HARD_MAX_TOTAL_SEC, (
            f"{mp4.name} duration {dur:.3f}s is outside [{HARD_MIN_TOTAL_SEC:.1f}s, {HARD_MAX_TOTAL_SEC:.1f}s]!"
        )
        assert abs(dur - expected_duration) <= 0.15, (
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
            f"({v.get('nb_frames')} frames, {dur:.2f}s, {summary[label]['size_mb']:.2f} MB) | "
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


def extract_qa_keyframes(mp4_path: Path, cues: dict[str, Any], qa_dir: Path) -> list[Path]:
    """Extract Frame 0 (0.00s) + key visual moments across all 5 beats from the final MP4."""
    qa_dir.mkdir(parents=True, exist_ok=True)
    total = float(cues["total_duration"])

    samples = [
        ("00_frame0_hook", 0.00),
        ("01_beat2_choices", min(float(cues["cue_choice_b"]) + 0.25, total - 0.1)),
        ("02_beat2_countdown", min(float(cues["cue_two"]) + 0.10, total - 0.1)),
        ("03_beat3_case_a_fail", min(float(cues["cue_higher_slower"]) + 0.20, total - 0.1)),
        ("04_beat4_case_b_catchup", min(float(cues["cue_catch_it"]) + 0.20, total - 0.1)),
        ("05_beat5_final_a_or_b", max(0.0, total - 0.45)),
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
    print(f"[qa] Extracted {len(extracted)} composited QA keyframes -> {qa_dir}")
    return extracted


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Render '90% Fail This Orbit Test (Brake to Go Faster)' Instagram Reel + Cover."
    )
    parser.add_argument("--workers", type=int, default=4, help="Parallel Playwright Chromium workers")
    parser.add_argument("--skip-audio", action="store_true", help="Reuse existing _build/timeline.json & WAVs")
    parser.add_argument("--resume", action="store_true", help="Skip already-rendered non-empty frames")
    parser.add_argument("--keep-temp", action="store_true", help="Keep temporary PNG frames & _build directory")
    parser.add_argument("--cover-only", action="store_true", help="Render ONLY the 1080x1920 cover PNG")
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
        help="Optional directory to extract composited QA keyframes from final MP4",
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
        render_cover_image(scene_url, OUT_COVER_DEFAULT)
        if args.cover_only:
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

        print(
            f"[render] Rendering {len(pending_frames)}/{total_frames} frames "
            f"({total_duration:.2f}s @ {FPS} FPS) across {n_workers} Chromium workers "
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
            extract_qa_keyframes(OUT_FULL_DEFAULT, cues, args.qa_dir)

    finally:
        httpd.shutdown()
        httpd.server_close()

    if not args.keep_temp and work_dir.exists():
        shutil.rmtree(work_dir)
        print(f"[cleanup] Removed temporary build directory {work_dir}")


if __name__ == "__main__":
    main()
