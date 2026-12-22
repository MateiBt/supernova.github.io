#!/usr/bin/env python3
"""Reusable 9:16 vertical Instagram Reel renderer for the 'Five Seats' 3-Part Narrative Series.

Pipeline (per episode JSON under `episodes/<episode>.json`):
  1. Runs `build_audio.py` for voice discovery/stitching, faster-whisper canonical word
     alignment, subtle tension pulse synthesis, music mastering, and mandatory volumedetect gate.
  2. Generates calm, crisp phrase-level cinema `.ass` subtitles (4-7 words per line, max 2 lines,
     Inter SemiBold, warm off-white #F5F7FA, soft drop shadow, MarginV=350, 100ms fades) with
     selective color highlights defined in the episode config.
  3. Renders the dedicated 1080x1920 cover PNG (framed cleanly inside the 4:5 profile grid safe zone).
  4. Renders 1080x1920 2D Canvas frames deterministically at 30 FPS across parallel headless
     Playwright Chromium workers (`--disable-dev-shm-usage`, browser recycling every 150 frames).
  5. Compiles BOTH finished MP4 deliverables from a single H.264 encode:
       * full MP4      (1080x1920, 30 FPS, CRF 19 + Voice + Audible Music + Tension Pulse)
       * ig_music MP4  (video stream-copied `-c:v copy` + Voice + Tension Pulse ONLY)
  6. Verifies both MP4s (`ffprobe` + `volumedetect`) and cover PNG, optionally exports
     composited QA frames from the finished MP4, and cleans up temporary PNG frames & `_build/`.
"""

from __future__ import annotations

import argparse
import base64
import functools
import http.server
import json
import math
import os
import re
import shutil
import socketserver
import subprocess
import sys
import threading
import time
from concurrent.futures import ProcessPoolExecutor, as_completed
from pathlib import Path
from typing import Any

SCRIPT_DIR = Path(__file__).resolve().parent
REPO_ROOT = SCRIPT_DIR.parent.parent

FPS = 30
WIDTH = 1080
HEIGHT = 1920
RECYCLE_EVERY = 150

# ASS BGR color tags (&HBBGGRR&):
#   #F5F7FA off-white -> &HFAF7F5&
#   #35E6FF cyan      -> &HFFE635&
#   #FFE29A gold      -> &H9AE2FF&
#   #FF5C77 crimson   -> &H775CFF&
ASS_BASE = r"{\c&HFAF7F5&}"
ASS_COLORS: dict[str, str] = {
    "cyan": r"{\c&HFFE635&}",
    "gold": r"{\c&H9AE2FF&}",
    "crimson": r"{\c&H775CFF&}",
}


def _norm(s: str, align_equiv: dict[str, str]) -> str:
    cleaned = re.sub(r"[^a-z0-9]+", "", s.lower())
    return align_equiv.get(cleaned, cleaned)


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


def _apply_selective_highlights(line: str, highlights: list[dict[str, Any]]) -> str:
    """Apply single-pass selective ASS color highlights without double-wrapping."""
    escaped = _escape_ass(line)
    if not highlights:
        return escaped

    # Collect non-overlapping spans sorted by start index
    spans: list[tuple[int, int, str]] = []
    for spec in highlights:
        flags = re.IGNORECASE if spec.get("ignore_case", False) else 0
        color_tag = ASS_COLORS.get(spec["color"], ASS_COLORS["cyan"])
        for m in re.finditer(spec["pattern"], escaped, flags=flags):
            spans.append((m.start(), m.end(), color_tag))

    if not spans:
        return escaped

    spans.sort(key=lambda x: (x[0], -(x[1] - x[0])))
    filtered: list[tuple[int, int, str]] = []
    last_end = -1
    for st, en, tag in spans:
        if st >= last_end:
            filtered.append((st, en, tag))
            last_end = en

    parts: list[str] = []
    pos = 0
    for st, en, tag in filtered:
        parts.append(escaped[pos:st])
        parts.append(f"{tag}{escaped[st:en]}{ASS_BASE}")
        pos = en
    parts.append(escaped[pos:])
    return "".join(parts)


def _find_span(
    words: list[dict[str, Any]],
    start_tokens: list[str],
    end_tokens: list[str],
    cursor: int,
    align_equiv: dict[str, str],
) -> tuple[int, int]:
    """Find [s_idx, e_idx] inclusive in canonical words list starting at cursor."""
    n = len(words)
    s_norm = [_norm(t, align_equiv) for t in start_tokens]
    e_norm = [_norm(t, align_equiv) for t in end_tokens]

    s_idx = -1
    for i in range(cursor, n - len(s_norm) + 1):
        if all(_norm(words[i + k]["text"], align_equiv) == s_norm[k] for k in range(len(s_norm))):
            s_idx = i
            break
    if s_idx < 0:
        raise ValueError(f"Could not locate subtitle start tokens {start_tokens!r} from index {cursor}")

    e_idx = -1
    for j in range(s_idx, n - len(e_norm) + 1):
        if all(_norm(words[j + k]["text"], align_equiv) == e_norm[k] for k in range(len(e_norm))):
            e_idx = j + len(e_norm) - 1
            break
    if e_idx < 0:
        raise ValueError(f"Could not locate subtitle end tokens {end_tokens!r} after index {s_idx}")
    return s_idx, e_idx


def build_ass_subtitles(
    cfg: dict[str, Any],
    words: list[dict[str, Any]],
    cues: dict[str, Any],
    ass_path: Path,
) -> None:
    """Build calm cinema-style phrase-level .ass subtitles (Inter SemiBold, MarginV=350, 100ms fade)."""
    sub_cfg = cfg["subtitles"]
    align_equiv = cfg["transcript"].get("align_equiv", {})
    font_name = sub_cfg.get("font_name", "Inter SemiBold")
    font_size = int(sub_cfg.get("font_size", 43))
    margin_l = int(sub_cfg.get("margin_l", 84))
    margin_r = int(sub_cfg.get("margin_r", 164))
    margin_v = int(sub_cfg.get("margin_v", 350))
    fade_ms = int(sub_cfg.get("fade_ms", 100))
    highlights = sub_cfg.get("highlights", [])

    # Soft subtle drop shadow, ultra-delicate dark edge (Outline=0.7, Shadow=2.4) — NO thick cartoon stroke
    header = f"""[Script Info]
Title: {cfg['series_title']} — {cfg['episode_title']}
ScriptType: v4.00+
WrapStyle: 2
ScaledBorderAndShadow: yes
PlayResX: {WIDTH}
PlayResY: {HEIGHT}

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Cinema,{font_name},{font_size},&H00FAF7F5,&H00FFE635,&HB8040610,&H7203050C,0,0,0,0,100,100,0.3,0,1,0.7,2.4,2,{margin_l},{margin_r},{margin_v},1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
    resolved: list[tuple[float, float, list[str]]] = []
    cursor = 0
    for phrase in sub_cfg["phrases"]:
        s_idx, e_idx = _find_span(words, phrase["start"], phrase["end"], cursor, align_equiv)
        st = float(words[s_idx]["start"])
        en = float(words[e_idx]["end"])
        resolved.append((st, en, phrase["lines"]))
        cursor = e_idx + 1

    final_hold_start = float(cues.get("cue_final_hold", float(cues["total_duration"]) - 2.2))
    events: list[str] = []
    for idx, (st, en, lines) in enumerate(resolved):
        is_last = idx == len(resolved) - 1
        next_st = resolved[idx + 1][0] if not is_last else final_hold_start + 0.30
        cue_st = max(0.0, st - 0.04)
        tail_pad = 0.35 if is_last else 0.18
        cue_en = min(en + tail_pad, next_st - 0.05)
        cue_en = max(cue_en, cue_st + 0.35)

        styled_lines = [_apply_selective_highlights(ln, highlights) for ln in lines]
        body = r"\N".join(styled_lines)
        fx = rf"{{\fad({fade_ms},{fade_ms})\blur0.7}}"
        events.append(
            f"Dialogue: 0,{_fmt_ass_time(cue_st)},{_fmt_ass_time(cue_en)},Cinema,,0,0,0,,{fx}{body}"
        )

    ass_path.write_text(header + "\n".join(events) + "\n", encoding="utf-8")
    print(f"[captions] Generated {len(events)} cinema phrase ASS cues -> {ass_path}")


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


def render_cover_image(scene_url: str, payload: dict[str, Any], out_cover_png: Path) -> None:
    """Render dedicated 1080x1920 cover PNG cleanly framed inside the 4:5 profile grid safe zone."""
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
        b64 = page.evaluate(
            """(tl) => {
                window.renderCover(tl);
                return document.getElementById('stage').toDataURL('image/png').split(',')[1];
            }""",
            payload,
        )
        out_cover_png.write_bytes(base64.b64decode(b64))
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
    img_ext: str = "png",
    recycle_every: int = RECYCLE_EVERY,
) -> dict[str, Any]:
    """Playwright worker: renders 2D Canvas frames deterministically with browser recycle every 150 frames."""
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

            for frame_num in batch:
                t_sec = frame_num / float(fps)
                out_path = out_dir / f"frame_{frame_num:05d}.{img_ext}"
                if img_ext == "jpg":
                    b64 = page.evaluate(
                        """([t, tl]) => {
                            window.renderFrame(t, tl);
                            return document.getElementById('stage').toDataURL('image/jpeg', 0.95).split(',')[1];
                        }""",
                        [t_sec, timeline],
                    )
                else:
                    b64 = page.evaluate(
                        """([t, tl]) => {
                            window.renderFrame(t, tl);
                            return document.getElementById('stage').toDataURL('image/png').split(',')[1];
                        }""",
                        [t_sec, timeline],
                    )
                out_path.write_bytes(base64.b64decode(b64))
                rendered += 1

                if rendered % 120 == 0 or rendered == len(frame_indices):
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
    img_ext: str = "png",
) -> None:
    """Single H.264 encode (CRF 19, yuv420p, +faststart, aac 192k) + video stream-copy mux for IG version."""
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
        str(frames_dir / f"frame_%05d.{img_ext}"),
        "-i",
        str(mix_full_wav),
        "-vf",
        f"ass={ass_escaped}",
        "-c:v",
        "libx264",
        "-pix_fmt",
        "yuv420p",
        "-crf",
        "19",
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
    print(f"[ffmpeg] Compiling {out_full_mp4.name} (1080x1920 H.264 CRF 19 + Voice + Music + Tension Pulse)...")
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
    print(f"[ffmpeg] Muxing {out_ig_mp4.name} (stream-copied video + Voice + Tension Pulse ONLY)...")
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
    """Verify both MP4s with ffprobe + volumedetect and verify cover PNG geometry."""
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
        assert abs(dur - expected_duration) <= 0.15, f"{mp4.name} duration {dur:.3f}s vs expected {expected_duration:.3f}s"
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
    """Extract Frame 0 (0.00s) + 5 composited keyframes (with burnt-in subtitles) across all 5 beats."""
    qa_dir.mkdir(parents=True, exist_ok=True)
    total = float(cues["total_duration"])

    samples = [
        ("00_frame0_hook", 0.00),
        ("01_beat1_cutoff", min(float(cues.get("cue_sixth", 3.5)) + 0.15, total - 0.1)),
        ("02_beat2_pact", min(float(cues.get("cue_send_immediately", 8.0)) - 0.10, total - 0.1)),
        ("03_beat3_3am_chart", min(float(cues.get("cue_ten_points", 14.0)) + 0.10, total - 0.1)),
        ("04_beat4_freeze", min(float(cues.get("cue_is_mine", 20.0)) + 0.05, total - 0.1)),
        ("05_beat5_choice", min(float(cues.get("cue_or_keep_it", total - 3.0)) + 0.40, total - 0.15)),
        ("06_final_hold", max(0.0, total - 0.40)),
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
    parser = argparse.ArgumentParser(description="Render a 'Five Seats' 9:16 narrative Reel + Cover.")
    parser.add_argument("--episode", type=str, default="part1", help="Episode ID or JSON path (default: part1)")
    parser.add_argument("--workers", type=int, default=4, help="Parallel Playwright Chromium workers")
    parser.add_argument("--format", choices=["png", "jpg"], default="png", help="Intermediate frame format")
    parser.add_argument("--skip-audio", action="store_true", help="Reuse existing _build/<ep>/timeline.json & WAVs")
    parser.add_argument("--resume", action="store_true", help="Skip already-rendered non-empty frames")
    parser.add_argument("--keep-temp", action="store_true", help="Keep temporary PNG frames & _build directory")
    parser.add_argument("--cover-only", action="store_true", help="Render ONLY the 1080x1920 cover PNG")
    parser.add_argument(
        "--preview-times",
        type=str,
        default="",
        help="Optional comma-separated timestamps (sec) to render diagnostic Canvas PNG previews only",
    )
    parser.add_argument(
        "--qa-dir",
        type=Path,
        default=None,
        help="Optional external directory to extract composited QA keyframes from final MP4",
    )
    args = parser.parse_args()

    sys.path.insert(0, str(SCRIPT_DIR))
    import build_audio  # type: ignore

    cfg = build_audio.load_episode_config(args.episode)
    ep_id = cfg["episode_id"]
    out_full = REPO_ROOT / cfg["exports"]["full_mp4"]
    out_ig = REPO_ROOT / cfg["exports"]["ig_music_mp4"]
    out_cover = REPO_ROOT / cfg["exports"]["cover_png"]
    scene_rel = cfg["scene_file"]

    work_dir = SCRIPT_DIR / "_build" / ep_id
    frames_dir = work_dir / "frames"
    timeline_json = work_dir / "timeline.json"
    voice_plus_fx_wav = work_dir / "voice_plus_fx.wav"
    mix_full_wav = work_dir / "mix_full.wav"
    ass_path = work_dir / "captions.ass"

    # Step 1: Audio assembly, Whisper alignment, tension pulse & loudness gate
    if args.skip_audio and timeline_json.exists() and mix_full_wav.exists() and voice_plus_fx_wav.exists():
        print(f"[render] Reusing existing audio & timeline from {work_dir}")
        payload = json.loads(timeline_json.read_text(encoding="utf-8"))
    else:
        payload = build_audio.build_audio(args.episode, work_dir)

    words = payload["words"]
    cues = payload["cues"]
    total_duration = float(cues["total_duration"])

    # Step 2: Calm cinema phrase-level ASS subtitles
    build_ass_subtitles(cfg, words, cues, ass_path)

    httpd, port = start_static_server(SCRIPT_DIR)
    scene_url = f"http://127.0.0.1:{port}/{scene_rel}"

    try:
        # Step 3: Render dedicated 1080x1920 Cover PNG (4:5 grid safe zone)
        render_cover_image(scene_url, payload, out_cover)
        if args.cover_only:
            return

        if args.preview_times.strip():
            preview_dir = args.qa_dir or (work_dir / "preview_frames")
            preview_dir.mkdir(parents=True, exist_ok=True)
            times = [float(x.strip()) for x in args.preview_times.split(",") if x.strip()]
            frame_nums = [int(round(t * FPS)) for t in times]
            res = _render_frame_chunk(0, frame_nums, scene_url, payload, str(preview_dir), FPS, "png")
            if res["errors"]:
                raise RuntimeError(f"Console/page errors during preview: {res['errors']}")
            print(f"[preview] Rendered {len(frame_nums)} preview frames in {res['elapsed']}s -> {preview_dir}")
            return

        # Step 4: Render all 30 FPS frames across parallel Playwright workers
        if not args.resume and frames_dir.exists():
            shutil.rmtree(frames_dir)
        frames_dir.mkdir(parents=True, exist_ok=True)

        total_frames = int(math.ceil(total_duration * FPS))
        n_workers = max(1, min(args.workers, os.cpu_count() or 2))
        img_ext = args.format

        pending_frames: list[int] = []
        for f in range(total_frames):
            fp = frames_dir / f"frame_{f:05d}.{img_ext}"
            if args.resume and fp.exists() and fp.stat().st_size > 1000:
                continue
            pending_frames.append(f)

        print(
            f"[render] Rendering {len(pending_frames)}/{total_frames} frames "
            f"({total_duration:.2f}s @ {FPS} FPS, {img_ext}) across {n_workers} Chromium workers "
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
                        img_ext,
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
            raise RuntimeError("Console errors detected during rendering:\n" + "\n".join(all_errors[:10]))

        missing = [f for f in range(total_frames) if not (frames_dir / f"frame_{f:05d}.{img_ext}").exists()]
        if missing:
            raise RuntimeError(f"Missing {len(missing)} frames, first few: {missing[:5]}")

        print(f"[render] All {total_frames} frames ready ({len(pending_frames)} rendered in {render_elapsed:.1f}s)")

        # Step 5: Dual MP4 compile (single H.264 encode + stream-copy IG mux)
        compile_dual_mp4s(
            frames_dir,
            mix_full_wav,
            voice_plus_fx_wav,
            ass_path,
            out_full,
            out_ig,
            FPS,
            img_ext,
        )

        # Step 6: Verify exports & extract composited QA keyframes if requested
        verify_exports(out_full, out_ig, out_cover, total_duration)
        if args.qa_dir is not None:
            extract_qa_keyframes(out_full, cues, args.qa_dir)

    finally:
        httpd.shutdown()
        httpd.server_close()

    # Step 7: Clean up temporary PNG frames and intermediate _build artifacts
    if not args.keep_temp and work_dir.exists():
        shutil.rmtree(work_dir)
        build_root = SCRIPT_DIR / "_build"
        if build_root.exists() and not any(build_root.iterdir()):
            build_root.rmdir()
        print(f"[cleanup] Removed temporary build directory {work_dir}")


if __name__ == "__main__":
    main()
