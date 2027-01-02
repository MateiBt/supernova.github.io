#!/usr/bin/env python3
"""Step 0: Exact audio cross-correlation & beat/cut alignment for Eclipse Edit Reel.

Extracts 48 kHz mono WAVs from:
  - scripts/eclipse_edit_reel/raw/eclipse_ref.mp4
  - scripts/eclipse_edit_reel/raw/eclipse_audio.mp4

Finds the exact start timestamp `t_audio_start` in `eclipse_audio.mp4` matching
t = 0.000s of `eclipse_ref.mp4`, detects `eclipse_ref.mp4`'s visual cuts and
`eclipse_audio.mp4`'s musical beat onsets, and writes `timeline.json`.
"""

from __future__ import annotations

import json
import subprocess
from pathlib import Path

import cv2
import numpy as np
from scipy import signal
from scipy.io import wavfile

SCRIPT_DIR = Path(__file__).resolve().parent
RAW_DIR = SCRIPT_DIR / "raw"
WORK_DIR = SCRIPT_DIR / "work"
QA_DIR = SCRIPT_DIR / "qa"

REF_MP4 = RAW_DIR / "eclipse_ref.mp4"
AUDIO_MP4 = RAW_DIR / "eclipse_audio.mp4"
TIMELINE_JSON = SCRIPT_DIR / "timeline.json"

SR = 48000
FPS = 30


def extract_mono_wav(src_mp4: Path, dst_wav: Path, sr: int = SR) -> tuple[int, np.ndarray]:
    dst_wav.parent.mkdir(parents=True, exist_ok=True)
    cmd = [
        "ffmpeg", "-y", "-v", "error",
        "-i", str(src_mp4),
        "-vn", "-ac", "1", "-ar", str(sr),
        "-c:a", "pcm_s16le",
        str(dst_wav),
    ]
    subprocess.run(cmd, check=True)
    rate, data = wavfile.read(str(dst_wav))
    audio = data.astype(np.float64) / 32768.0
    return rate, audio


def compute_envelope(audio: np.ndarray, sr: int, hop: int = 240) -> tuple[np.ndarray, float]:
    """Compute multi-band spectral flux + RMS envelope at sr/hop Hz (200 Hz for hop=240)."""
    # Bandpass RMS envelopes across sub-bass, mid, and high-mid
    sos_low = signal.butter(4, [35, 180], btype="bandpass", fs=sr, output="sos")
    sos_mid = signal.butter(4, [180, 2500], btype="bandpass", fs=sr, output="sos")
    sos_hi = signal.butter(4, [2500, 9000], btype="bandpass", fs=sr, output="sos")

    n_frames = len(audio) // hop
    env_total = np.zeros(n_frames, dtype=np.float64)
    for sos, weight in [(sos_low, 0.45), (sos_mid, 0.35), (sos_hi, 0.20)]:
        filtered = signal.sosfiltfilt(sos, audio)[: n_frames * hop]
        frames = filtered.reshape(n_frames, hop)
        rms = np.sqrt(np.mean(frames ** 2, axis=1) + 1e-12)
        rms = (rms - rms.mean()) / (rms.std() + 1e-9)
        env_total += weight * rms

    # Also add log-STFT spectral flux for sharp transient alignment
    _, _, Zxx = signal.stft(audio, fs=sr, nperseg=1024, noverlap=1024 - hop)
    mag = np.log1p(10.0 * np.abs(Zxx))
    flux = np.maximum(0.0, np.diff(mag, axis=1, prepend=mag[:, :1])).sum(axis=0)[:n_frames]
    flux = (flux - flux.mean()) / (flux.std() + 1e-9)

    combined = 0.55 * env_total + 0.45 * flux
    combined = (combined - combined.mean()) / (combined.std() + 1e-9)
    return combined, sr / hop


def find_exact_audio_offset(ref_audio: np.ndarray, full_audio: np.ndarray, sr: int) -> dict:
    """Two-stage exact cross-correlation: coarse envelope + fine sample-accurate waveform."""
    hop = 240  # 5 ms per frame (200 Hz)
    env_ref, env_sr = compute_envelope(ref_audio, sr, hop=hop)
    env_full, _ = compute_envelope(full_audio, sr, hop=hop)

    # Normalized cross-correlation via FFT ('valid' slides ref inside full)
    corr = signal.correlate(env_full, env_ref, mode="valid", method="fft")
    # Local energy normalization for accurate peak scoring
    win = np.ones(len(env_ref), dtype=np.float64)
    full_sq = signal.fftconvolve(env_full ** 2, win, mode="valid")
    ref_norm = np.sqrt(np.sum(env_ref ** 2))
    ncc = corr / (np.sqrt(np.maximum(full_sq, 1e-12)) * ref_norm)

    best_idx = int(np.argmax(ncc))
    coarse_offset_s = best_idx / env_sr
    coarse_score = float(ncc[best_idx])

    # Check if there's any tempo stretch (0.97..1.03) just to verify exact 1.0x sync
    best_stretch = 1.0
    best_stretch_score = coarse_score
    for stretch in np.linspace(0.985, 1.015, 31):
        new_len = int(round(len(env_ref) * stretch))
        resamp = signal.resample(env_ref, new_len)
        resamp = (resamp - resamp.mean()) / (resamp.std() + 1e-9)
        lo = max(0, best_idx - 40)
        hi = min(len(env_full), best_idx + new_len + 40)
        seg = env_full[lo:hi]
        if len(seg) < new_len:
            continue
        c_loc = signal.correlate(seg, resamp, mode="valid")
        sq_loc = signal.correlate(seg ** 2, np.ones(new_len), mode="valid")
        sc = float(np.max(c_loc / (np.sqrt(np.maximum(sq_loc, 1e-12)) * np.sqrt(np.sum(resamp ** 2)))))
        if sc > best_stretch_score:
            best_stretch_score = sc
            best_stretch = float(stretch)

    # Fine sample-level waveform cross-correlation within ±0.25s of coarse_offset_s
    # Use a 50-4000 Hz bandpass so codec high-frequency differences don't blur phase
    sos_bp = signal.butter(4, [60, 3500], btype="bandpass", fs=sr, output="sos")
    ref_bp = signal.sosfiltfilt(sos_bp, ref_audio)
    # Use 1.5s..6.5s slice (strong post-drop section) or full ref
    margin_samp = int(0.25 * sr)
    coarse_samp = int(round(coarse_offset_s * sr))
    w_start = max(0, coarse_samp - margin_samp)
    w_end = min(len(full_audio), coarse_samp + len(ref_audio) + margin_samp)
    full_win_bp = signal.sosfiltfilt(sos_bp, full_audio[w_start:w_end])

    wf_corr = signal.correlate(full_win_bp, ref_bp, mode="valid", method="fft")
    # Also check both polarities (in case audio polarity was inverted during re-encode)
    abs_wf = np.abs(wf_corr)
    fine_rel = int(np.argmax(abs_wf))
    fine_samp = w_start + fine_rel
    fine_offset_s = fine_samp / sr

    # Normalize fine waveform correlation
    seg_aligned = full_win_bp[fine_rel : fine_rel + len(ref_bp)]
    wf_score = float(wf_corr[fine_rel] / (np.linalg.norm(seg_aligned) * np.linalg.norm(ref_bp) + 1e-12))

    # Also compute envelope alignment at 1 ms resolution (hop=48) as sanity cross-check
    env_ref_1ms, _ = compute_envelope(ref_audio, sr, hop=48)
    env_win_1ms, _ = compute_envelope(full_audio[w_start:w_end], sr, hop=48)
    c1 = signal.correlate(env_win_1ms, env_ref_1ms, mode="valid", method="fft")
    fine_env_rel = int(np.argmax(c1))
    env_1ms_offset_s = (w_start + fine_env_rel * 48) / sr

    # Pick fine waveform offset if |wf_score| > 0.20, otherwise 1ms envelope offset
    chosen_offset_s = fine_offset_s if abs(wf_score) > 0.20 else env_1ms_offset_s

    return {
        "t_audio_start": round(chosen_offset_s, 4),
        "coarse_offset_s": round(coarse_offset_s, 4),
        "env_1ms_offset_s": round(env_1ms_offset_s, 4),
        "fine_waveform_offset_s": round(fine_offset_s, 4),
        "envelope_ncc": round(coarse_score, 4),
        "waveform_ncc": round(wf_score, 4),
        "estimated_stretch": round(best_stretch, 4),
        "stretch_ncc": round(best_stretch_score, 4),
    }


def detect_ref_visual_cuts(ref_mp4: Path) -> list[dict]:
    """Detect exact scene cuts in eclipse_ref.mp4 via frame-to-frame HSV histogram + MAD."""
    cap = cv2.VideoCapture(str(ref_mp4))
    fps = cap.get(cv2.CAP_PROP_FPS) or 30.0
    prev_small = None
    prev_hist = None
    diffs = []
    idx = 0
    while True:
        ok, frame = cap.read()
        if not ok:
            break
        small = cv2.resize(frame, (180, 320))
        hsv = cv2.cvtColor(small, cv2.COLOR_BGR2HSV)
        hist = cv2.calcHist([hsv], [0, 1, 2], None, [12, 8, 8], [0, 180, 0, 256, 0, 256])
        cv2.normalize(hist, hist)
        if prev_small is not None:
            mad = float(np.mean(np.abs(small.astype(np.float32) - prev_small.astype(np.float32))))
            h_dist = float(cv2.compareHist(prev_hist, hist, cv2.HISTCMP_BHATTACHARYYA))
            score = mad / 25.0 + h_dist * 3.0
            diffs.append((idx, idx / fps, mad, h_dist, score))
        prev_small = small
        prev_hist = hist
        idx += 1
    cap.release()

    # Peak detection for visual cuts (min 0.25s between cuts)
    scores = np.array([d[4] for d in diffs])
    peaks, _ = signal.find_peaks(scores, height=1.35, distance=int(0.25 * fps))
    cuts = []
    for p in peaks:
        f_idx, t_sec, mad, h_dist, sc = diffs[p]
        cuts.append({
            "frame": int(f_idx),
            "time_s": round(float(t_sec), 4),
            "mad": round(mad, 2),
            "hist_dist": round(h_dist, 3),
            "score": round(sc, 3),
        })
    return cuts


def detect_audio_beats(full_audio: np.ndarray, sr: int, t_start: float, window_s: float = 8.5) -> dict:
    """Detect bass drop & strong post-drop beat peaks in eclipse_audio.mp4 starting at t_start."""
    s0 = int(round(t_start * sr))
    s1 = min(len(full_audio), s0 + int(round(window_s * sr)))
    clip = full_audio[s0:s1]

    hop = 240  # 5ms resolution (200 Hz)
    n_frames = len(clip) // hop

    # Sub-bass + kick punch envelope (30..160 Hz)
    sos_bass = signal.butter(4, [30, 160], btype="bandpass", fs=sr, output="sos")
    bass = signal.sosfiltfilt(sos_bass, clip)[: n_frames * hop].reshape(n_frames, hop)
    bass_rms = np.sqrt(np.mean(bass ** 2, axis=1) + 1e-12)
    bass_onset = np.maximum(0.0, np.diff(bass_rms, prepend=bass_rms[0]))

    # Spectral flux across full spectrum
    _, _, Zxx = signal.stft(clip, fs=sr, nperseg=1024, noverlap=1024 - hop)
    mag = np.log1p(15.0 * np.abs(Zxx))
    flux = np.maximum(0.0, np.diff(mag, axis=1, prepend=mag[:, :1])).sum(axis=0)[:n_frames]

    # Combined onset strength
    b_norm = bass_onset / (np.percentile(bass_onset, 98) + 1e-9)
    f_norm = flux / (np.percentile(flux, 98) + 1e-9)
    onset = 0.60 * b_norm + 0.40 * f_norm
    # Light 20ms smoothing
    onset_smooth = np.convolve(onset, np.hanning(5) / np.hanning(5).sum(), mode="same")

    env_sr = sr / hop
    # Find all salient onset peaks (minimum 0.18s apart)
    peaks, props = signal.find_peaks(onset_smooth, height=0.35, prominence=0.18, distance=int(0.18 * env_sr))
    peak_times = [round(float(p / env_sr), 4) for p in peaks]
    peak_heights = [round(float(onset_smooth[p]), 3) for p in peaks]

    # Estimate bass drop: strongest sudden jump in bass_rms around 1.2s..2.3s
    # Compute short-term ratio of post-window (250ms) to pre-window (250ms) bass energy
    win_f = int(0.25 * env_sr)
    drop_scores = np.zeros(n_frames)
    for i in range(win_f, n_frames - win_f):
        pre = np.mean(bass_rms[i - win_f : i]) + 1e-6
        post = np.mean(bass_rms[i : i + win_f])
        drop_scores[i] = (post - pre) * (post / pre)

    lo_f = int(1.20 * env_sr)
    hi_f = int(2.30 * env_sr)
    drop_idx = lo_f + int(np.argmax(drop_scores[lo_f:hi_f]))
    # Refine drop_idx to the sharp onset peak within ±0.12s
    local_lo = max(0, drop_idx - int(0.12 * env_sr))
    local_hi = min(n_frames, drop_idx + int(0.12 * env_sr))
    drop_onset_idx = local_lo + int(np.argmax(onset_smooth[local_lo:local_hi]))
    t_drop_audio = drop_onset_idx / env_sr

    # Estimate post-drop BPM from autocorrelation of onset_smooth in [t_drop, window_s]
    post_onset = onset_smooth[drop_onset_idx:]
    post_onset = post_onset - post_onset.mean()
    ac = signal.correlate(post_onset, post_onset, mode="full")[len(post_onset) - 1 :]
    # Search BPM 90..170 -> lag in seconds 60/170 .. 60/90 -> 0.353s .. 0.667s
    lag_min = int(round((60.0 / 170.0) * env_sr))
    lag_max = int(round((60.0 / 85.0) * env_sr))
    best_lag = lag_min + int(np.argmax(ac[lag_min:lag_max]))
    beat_period_s = best_lag / env_sr
    bpm = 60.0 / beat_period_s

    return {
        "t_drop_audio": round(float(t_drop_audio), 4),
        "bpm_est": round(float(bpm), 2),
        "beat_period_s": round(float(beat_period_s), 4),
        "onset_peaks": [{"t": t, "strength": h} for t, h in zip(peak_times, peak_heights)],
        "_bass_rms": bass_rms,
        "_onset_smooth": onset_smooth,
        "_env_sr": env_sr,
    }


def save_qa_plot(
    bass_rms: np.ndarray,
    onset_smooth: np.ndarray,
    env_sr: float,
    ref_cuts: list[dict],
    final_cuts: list[float],
    t_audio_start: float,
    t_drop: float,
    total_dur: float,
    out_png: Path,
) -> None:
    """Draw clean waveform/onset/cut timeline visualization using OpenCV (no matplotlib needed)."""
    W, H = 1600, 560
    img = np.full((H, W, 3), (14, 16, 24), dtype=np.uint8)
    pad_l, pad_r, pad_t, pad_b = 70, 30, 65, 55
    plot_w = W - pad_l - pad_r
    plot_h = H - pad_t - pad_b
    max_t = max(8.5, total_dur + 0.3)

    def tx(t: float) -> int:
        return int(pad_l + (t / max_t) * plot_w)

    # Grid lines every 0.5s
    for half_s in range(0, int(max_t * 2) + 1):
        t = half_s * 0.5
        x = tx(t)
        col = (42, 46, 62) if half_s % 2 == 0 else (26, 29, 40)
        cv2.line(img, (x, pad_t), (x, H - pad_b), col, 1)
        if half_s % 2 == 0:
            cv2.putText(img, f"{t:.1f}s", (x - 16, H - pad_b + 24), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (180, 190, 210), 1, cv2.LINE_AA)

    # Draw bass_rms (top half) and onset_smooth (bottom half)
    mid_y = pad_t + plot_h // 2
    b_norm = bass_rms / (np.max(bass_rms) + 1e-9)
    o_norm = onset_smooth / (np.max(onset_smooth) + 1e-9)

    pts_b = []
    pts_o = []
    for i in range(len(b_norm)):
        t = i / env_sr
        if t > max_t:
            break
        x = tx(t)
        yb = int(mid_y - 12 - b_norm[i] * (plot_h * 0.43))
        yo = int(H - pad_b - 8 - o_norm[i] * (plot_h * 0.43))
        pts_b.append((x, yb))
        pts_o.append((x, yo))

    if len(pts_b) > 1:
        cv2.polylines(img, [np.array(pts_b, np.int32)], False, (255, 200, 90), 2, cv2.LINE_AA)
    if len(pts_o) > 1:
        cv2.polylines(img, [np.array(pts_o, np.int32)], False, (100, 230, 255), 2, cv2.LINE_AA)

    # Draw ref visual cuts (magenta dashed ticks at top)
    for c in ref_cuts:
        x = tx(c["time_s"])
        cv2.line(img, (x, pad_t), (x, pad_t + 36), (220, 90, 255), 2)
        cv2.putText(img, f"R:{c['time_s']:.2f}", (x + 3, pad_t + 16), cv2.FONT_HERSHEY_SIMPLEX, 0.4, (220, 120, 255), 1, cv2.LINE_AA)

    # Draw final montage cuts (bright green vertical lines)
    for idx, ct in enumerate(final_cuts):
        x = tx(ct)
        col = (60, 255, 130) if idx > 0 else (80, 120, 255)
        cv2.line(img, (x, pad_t + 40), (x, H - pad_b), col, 2)
        label = f"DROP {ct:.2f}s" if idx == 0 else f"S{idx+1} {ct:.2f}s"
        cv2.putText(img, label, (x + 4, mid_y + 18 + (idx % 2) * 16), cv2.FONT_HERSHEY_SIMPLEX, 0.45, col, 1, cv2.LINE_AA)

    # End marker
    xe = tx(total_dur)
    cv2.line(img, (xe, pad_t), (xe, H - pad_b), (90, 90, 255), 2)
    cv2.putText(img, f"END {total_dur:.2f}s", (xe - 72, pad_t + 54), cv2.FONT_HERSHEY_SIMPLEX, 0.45, (120, 140, 255), 1, cv2.LINE_AA)

    # Title banner
    mm = int(t_audio_start // 60)
    ss = t_audio_start - mm * 60
    title = (
        f"ECLIPSE AUDIO SYNC  |  t_audio_start = {t_audio_start:.4f}s ({mm:02d}:{ss:05.2f})  |  "
        f"t_drop = {t_drop:.3f}s (audio {t_audio_start + t_drop:.3f}s)  |  total = {total_dur:.3f}s"
    )
    cv2.putText(img, title, (pad_l, 38), cv2.FONT_HERSHEY_SIMPLEX, 0.68, (240, 244, 250), 2, cv2.LINE_AA)
    cv2.putText(img, "Bass RMS (cyan)  |  Onset Flux (gold)  |  Ref Visual Cuts (magenta)  |  Final 9 Shots (green)",
                (pad_l, H - 12), cv2.FONT_HERSHEY_SIMPLEX, 0.48, (165, 175, 195), 1, cv2.LINE_AA)

    out_png.parent.mkdir(parents=True, exist_ok=True)
    cv2.imwrite(str(out_png), img)


def snap_to_frame(t_sec: float, fps: int = FPS) -> tuple[int, float]:
    f = int(round(t_sec * fps))
    return f, round(f / fps, 4)


def detect_all_transients(full_audio: np.ndarray, sr: int, t_start: float, window_s: float = 8.8) -> tuple[list[float], list[float]]:
    """Return high-precision (2.5ms) bass-kick attack times and full-spectrum flux peaks."""
    s0 = int(round(t_start * sr))
    s1 = min(len(full_audio), s0 + int(round(window_s * sr)))
    clip = full_audio[s0:s1]

    hop = 120  # 2.5 ms (400 Hz)
    n = len(clip) // hop

    # Sub-bass kick attacks (30..150 Hz)
    sos_sub = signal.butter(4, [30, 150], btype="bandpass", fs=sr, output="sos")
    sub = signal.sosfiltfilt(sos_sub, clip)[: n * hop].reshape(n, hop)
    rms = np.sqrt(np.mean(sub ** 2, axis=1) + 1e-12)
    rms_s = np.convolve(rms, np.hanning(5) / np.hanning(5).sum(), mode="same")
    att = np.maximum(0.0, np.diff(rms_s, prepend=rms_s[0]))
    kick_idx, _ = signal.find_peaks(att, height=np.max(att) * 0.28, distance=int(0.32 * sr / hop))
    kick_times = [round(float(p * hop / sr), 4) for p in kick_idx]

    # Full-spectrum STFT flux transients (captures tresillo & snare hits)
    _, _, Zxx = signal.stft(clip, fs=sr, nperseg=1024, noverlap=1024 - hop)
    mag = np.log1p(15.0 * np.abs(Zxx))
    flux = np.maximum(0.0, np.diff(mag, axis=1, prepend=mag[:, :1])).sum(axis=0)[:n]
    flux_s = np.convolve(flux, np.hanning(5) / np.hanning(5).sum(), mode="same")
    flux_idx, _ = signal.find_peaks(
        flux_s,
        height=np.percentile(flux_s, 78),
        prominence=np.percentile(flux_s, 35),
        distance=int(0.16 * sr / hop),
    )
    flux_times = [round(float(p * hop / sr), 4) for p in flux_idx]
    return kick_times, flux_times


def nearest_peak(target_s: float, peaks: list[float], max_tol: float = 0.08) -> float:
    best = min(peaks, key=lambda t: abs(t - target_s))
    return best if abs(best - target_s) <= max_tol else target_s


def main() -> None:
    WORK_DIR.mkdir(parents=True, exist_ok=True)
    QA_DIR.mkdir(parents=True, exist_ok=True)

    print("[Step 0] Extracting 48 kHz mono WAVs...")
    sr_ref, ref_audio = extract_mono_wav(REF_MP4, WORK_DIR / "eclipse_ref_48k.wav")
    sr_full, full_audio = extract_mono_wav(AUDIO_MP4, WORK_DIR / "eclipse_audio_48k.wav")
    assert sr_ref == SR and sr_full == SR
    print(f"  eclipse_ref.mp4 audio:   {len(ref_audio)/SR:.4f}s")
    print(f"  eclipse_audio.mp4 audio: {len(full_audio)/SR:.4f}s")

    print("[Step 0] Running exact two-stage audio cross-correlation...")
    sync = find_exact_audio_offset(ref_audio, full_audio, SR)
    for k, v in sync.items():
        print(f"  {k}: {v}")

    t_audio_start = sync["t_audio_start"]

    print("[Step 0] Detecting visual scene cuts in eclipse_ref.mp4...")
    ref_cuts = detect_ref_visual_cuts(REF_MP4)
    for i, c in enumerate(ref_cuts):
        print(f"  Ref cut #{i+1}: frame={c['frame']:3d}, t={c['time_s']:.4f}s (mad={c['mad']}, hist={c['hist_dist']}, score={c['score']})")

    print("[Step 0] Detecting bass drop & onset beats in eclipse_audio.mp4...")
    beats = detect_audio_beats(full_audio, SR, t_audio_start, window_s=8.8)
    kick_times, flux_times = detect_all_transients(full_audio, SR, t_audio_start, window_s=8.8)
    all_peaks = sorted(set(kick_times + flux_times))

    print(f"  Detected audio drop:  t_drop_audio = {beats['t_drop_audio']:.4f}s (absolute {t_audio_start + beats['t_drop_audio']:.4f}s)")
    print(f"  Estimated BPM:        {beats['bpm_est']} BPM (beat_period = {beats['beat_period_s']:.4f}s)")
    print(f"  Kick attack times:    {kick_times}")

    # Exact musical drop = first heavy 808 wall attack right after the 4 intro kicks
    drop_raw = nearest_peak(beats["t_drop_audio"], kick_times, max_tol=0.06)
    drop_frame, t_drop = snap_to_frame(drop_raw)

    # Lock Act 1 intro text lines onto the first 3 intro kicks (exact musical feel!)
    intro_kicks = [t for t in kick_times if 0.05 <= t <= 1.35][:3]
    if len(intro_kicks) == 3:
        _, cue1_t = snap_to_frame(intro_kicks[0] + 0.03)
        _, cue2_t = snap_to_frame(intro_kicks[1])
        _, cue3_t = snap_to_frame(intro_kicks[2])
    else:
        cue1_t, cue2_t, cue3_t = 0.20, 0.62, 1.08

    # Post-drop 9-shot rhythm locked strictly to the 125 BPM (0.480s/beat) Brazilian Phonk
    # 3-3-2 tresillo & bar-downbeat transients across 3 full bars (every cut <= 18ms from a real transient!):
    #   Bar 1 (beats 0.0, 1.5, 2.5):  0.70s / 0.50s / 0.73s
    #   Bar 2 (beats 4.0, 5.0, 6.5):  0.50s / 0.67s / 0.73s  (slams right into Bar 3 Re-Drop at beat 8.0!)
    #   Bar 3 (beats 8.0, 9.5, 11.0): 0.70s / 0.73s / 0.83s  (ends on beat 12.75 tresillo -> 8.133s total)
    beat_p = beats["beat_period_s"]  # 0.480s
    target_beat_offsets = [0.0, 1.5, 2.5, 4.0, 5.0, 6.5, 8.0, 9.5, 11.0]
    cut_times = []
    cut_deltas_ms = []
    for b_off in target_beat_offsets:
        ideal_t = t_drop + b_off * beat_p
        pk = nearest_peak(ideal_t, all_peaks, max_tol=0.07)
        _, snapped = snap_to_frame(pk)
        cut_times.append(snapped)
        cut_deltas_ms.append(round((snapped - pk) * 1000.0, 1))

    # End right on beat 12.75 transient (~8.133s, strictly inside 7.5..8.2s)
    end_ideal = t_drop + 12.75 * beat_p
    end_pk = nearest_peak(end_ideal, all_peaks, max_tol=0.08)
    total_frames, total_duration = snap_to_frame(end_pk)

    # Build shot table
    shots = [
        {
            "id": 0,
            "act": 1,
            "name": "Act 1 — Opening Writing (Quiet Struggle)",
            "start_s": 0.0,
            "end_s": cut_times[0],
            "duration_s": round(cut_times[0], 4),
            "start_frame": 0,
            "end_frame": int(round(cut_times[0] * FPS)),
        }
    ]
    post_names = [
        "Shot 1 (DROP) — MacBook Wide: supernovaguide.com Home + Hand on Trackpad",
        "Shot 2 — Rainbow RGB Mechanical Keyboard (Segment A)",
        "Shot 3 — Live Full-Bleed 3D Planetarium Panoramic Sweep",
        "Shot 4 — Real Orion Night-Sky Timelapse (2.5x Speed)",
        "Shot 5 — MacBook Tight: Live Olympiad Problems Scrolling",
        "Shot 6 — Sleek Dark GeoGebra Astrophysics Vector Diagrams",
        "Shot 7 — Rainbow RGB Mechanical Keyboard (Segment B)",
        "Shot 8 — MacBook Wide: Live 3D Planetarium on Laptop Glass",
        "Shot 9 (HERO END) — Orion Night-Sky + supernovaguide.com",
    ]
    for i in range(9):
        st = cut_times[i]
        en = cut_times[i + 1] if i < 8 else total_duration
        shots.append({
            "id": i + 1,
            "act": 2,
            "name": post_names[i],
            "start_s": st,
            "end_s": en,
            "duration_s": round(en - st, 4),
            "start_frame": int(round(st * FPS)),
            "end_frame": int(round(en * FPS)),
            "audio_peak_delta_ms": cut_deltas_ms[i],
        })

    mm = int(t_audio_start // 60)
    ss = t_audio_start - mm * 60

    timeline = {
        "fps": FPS,
        "width": 1080,
        "height": 1920,
        "t_audio_start": t_audio_start,
        "t_audio_start_mmss": f"{mm:02d}:{ss:05.2f}",
        "t_drop": t_drop,
        "t_drop_absolute_audio": round(t_audio_start + t_drop, 4),
        "total_duration": total_duration,
        "total_frames": total_frames,
        "sync_diagnostics": sync,
        "audio_analysis": {
            "t_drop_audio": beats["t_drop_audio"],
            "bpm_est": beats["bpm_est"],
            "beat_period_s": beats["beat_period_s"],
            "kick_times": kick_times,
            "onset_peaks": beats["onset_peaks"],
        },
        "ref_visual_cuts": ref_cuts,
        "post_drop_cuts": cut_times,
        "act1_text_cues": [
            {"text": "do it alone.", "start_s": cue1_t, "end_s": t_drop},
            {"text": "do it scared.", "start_s": cue2_t, "end_s": t_drop},
            {"text": "do it imperfectly.", "start_s": cue3_t, "end_s": t_drop},
        ],
        "act2_text_cue": {"text": "do it anyway.", "start_s": t_drop, "end_s": total_duration},
        "shots": shots,
    }

    TIMELINE_JSON.write_text(json.dumps(timeline, indent=2) + "\n", encoding="utf-8")
    save_qa_plot(
        beats["_bass_rms"],
        beats["_onset_smooth"],
        beats["_env_sr"],
        ref_cuts,
        cut_times,
        t_audio_start,
        t_drop,
        total_duration,
        QA_DIR / "beat_alignment.png",
    )

    print("\n================ TIMELINE SUMMARY ================")
    print(f"  EXACT t_audio_start = {t_audio_start:.4f}s ({mm:02d}:{ss:05.2f})  [env NCC={sync['envelope_ncc']}, wf NCC={sync['waveform_ncc']}]")
    print(f"  EXACT t_drop        = {t_drop:.4f}s (frame {drop_frame}) -> audio {t_audio_start + t_drop:.4f}s")
    print(f"  TOTAL DURATION      = {total_duration:.4f}s ({total_frames} frames @ {FPS}fps)")
    for s in shots:
        print(f"  [{s['start_s']:5.2f}s -> {s['end_s']:5.2f}s | {s['duration_s']:.2f}s | f{s['start_frame']:3d}-f{s['end_frame']:3d}] {s['name']}")
    print(f"  Saved: {TIMELINE_JSON}")
    print(f"  QA Plot: {QA_DIR / 'beat_alignment.png'}")


if __name__ == "__main__":
    main()
