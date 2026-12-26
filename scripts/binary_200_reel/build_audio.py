#!/usr/bin/env python3
"""Physics-synced musical audio synthesizer & masterer for:
"Launching 200 Planets Around a Binary Star — Only 1 Survives"

ZERO voiceover. Pure hypnotic physics-synced music & SFX:
  - D-minor pentatonic glassy marimba/harp plucks for boundary ejections,
    rising gently in pitch as fewer planets remain, with smart polyphony cooldown.
  - Warm sub-bass thumps (75 Hz -> 38 Hz) + crystalline shimmer for star impacts.
  - Distinct deadpan low pop for PLUTO instant vaporization (~1.1s).
  - Clean mischievous two-note marimba double-tap (A4 -> C5, 110ms) right on "67".
  - Airy Doppler slingshot whoosh + bright harmonic ping on the winner's near-miss.
  - Lush D-minor9 cosmic pad swell + triumphant chime at 11.2s -> 13.5s, fading
    smoothly in the final 0.3s for a seamless replay loop.
  - Full mix adds a subtle, warm 120 BPM cosmic bass pulse (~-24 LUFS) beneath
    the physics SFX; IG-music mix keeps pure physics chimes/thumps only.
  - Mastered via FFmpeg (`normalize=0`, exact -14.5 LUFS target, -1.0 dB alimiter)
    and verified with `volumedetect` (zero clipping).
"""

from __future__ import annotations

import json
import math
import subprocess
import sys
from pathlib import Path
from typing import Any

import numpy as np
from scipy import signal
from scipy.io import wavfile

SCRIPT_DIR = Path(__file__).resolve().parent
SR = 48000

# D-minor pentatonic scale: D4, F4, G4, A4, C5, D5, F5, G5, A5, C6, D6
D_MINOR_PENTATONIC = [
    293.6648,  # D4
    349.2282,  # F4
    391.9954,  # G4
    440.0000,  # A4
    523.2511,  # C5
    587.3295,  # D5
    698.4565,  # F5
    783.9909,  # G5
    880.0000,  # A5
    1046.5023, # C6
    1174.6591, # D6
]


def _add_stereo(buf: np.ndarray, mono: np.ndarray, start_idx: int, pan: float = 0.0, gain: float = 1.0) -> None:
    """Mix a mono sample snippet into stereo buffer `buf` with constant-power pan in [-1, 1]."""
    n = mono.shape[0]
    total = buf.shape[0]
    if start_idx >= total or start_idx + n <= 0:
        return
    src_start = max(0, -start_idx)
    dst_start = max(0, start_idx)
    length = min(n - src_start, total - dst_start)
    if length <= 0:
        return
    pan_c = max(-1.0, min(1.0, pan))
    angle = (pan_c + 1.0) * (0.25 * math.pi)
    g_l = gain * math.cos(angle)
    g_r = gain * math.sin(angle)
    seg = mono[src_start : src_start + length]
    buf[dst_start : dst_start + length, 0] += seg * g_l
    buf[dst_start : dst_start + length, 1] += seg * g_r


def synth_marimba_harp(
    freq: float,
    dur: float = 0.55,
    brightness: float = 0.65,
    woody: float = 0.35,
    rng: np.random.Generator | None = None,
) -> np.ndarray:
    """Warm, glassy marimba/harp hybrid pluck with zero click and lush decay."""
    n = int(round(dur * SR))
    t = np.arange(n, dtype=np.float64) / SR

    # Smooth 2.5ms raised-cosine attack (zero click)
    atk_n = max(1, int(0.0025 * SR))
    atk = np.ones(n, dtype=np.float64)
    atk[:atk_n] = 0.5 * (1.0 - np.cos(math.pi * np.arange(atk_n) / atk_n))

    # Decay scales slightly faster for higher notes (acoustic realism)
    f_ref = max(0.6, min(2.4, freq / 440.0))
    tau1 = 0.28 / (f_ref ** 0.35)
    tau2 = 0.11 / (f_ref ** 0.40)
    tau3 = 0.036 / (f_ref ** 0.45)

    # Fundamental + soft octave harp harmonic + authentic 3.98x marimba bar overtone
    y = (
        1.00 * np.sin(2.0 * math.pi * freq * t) * np.exp(-t / tau1)
        + (0.22 * brightness) * np.sin(2.0 * math.pi * (2.0 * freq) * t + 0.15) * np.exp(-t / tau2)
        + (0.14 * woody) * np.sin(2.0 * math.pi * (3.98 * freq) * t + 0.40) * np.exp(-t / tau3)
        + (0.06 * brightness) * np.sin(2.0 * math.pi * (3.0 * freq) * t) * np.exp(-t / (tau2 * 0.65))
    )

    # Delicate mallet tap transient (very subtle, clean)
    if rng is not None:
        tap_n = min(n, int(0.014 * SR))
        tap_t = t[:tap_n]
        tap_env = np.exp(-tap_t / 0.0028)
        tap = np.sin(2.0 * math.pi * min(freq * 2.75, 4200.0) * tap_t) * tap_env * 0.10
        y[:tap_n] += tap

    y *= atk
    # Tail fade-out to exact zero
    fade_n = min(n, int(0.025 * SR))
    y[-fade_n:] *= np.linspace(1.0, 0.0, fade_n)
    return y


def synth_star_thump(is_star_a: bool = True) -> np.ndarray:
    """Soft, round sub-bass thump (75 Hz -> 38 Hz over 90ms) + tiny crystalline shimmer."""
    dur = 0.26
    n = int(round(dur * SR))
    t = np.arange(n, dtype=np.float64) / SR

    # Exponential frequency glide 75 Hz -> 38 Hz (slightly higher for smaller star B)
    f_start = 74.0 if is_star_a else 82.0
    f_end = 37.5 if is_star_a else 41.0
    tau_f = 0.042  # settles near f_end by ~90ms
    # Instantaneous frequency: f(t) = f_end + (f_start - f_end) * exp(-t / tau_f)
    phase = 2.0 * math.pi * (f_end * t + (f_start - f_end) * tau_f * (1.0 - np.exp(-t / tau_f)))

    atk_n = int(0.004 * SR)
    atk = np.ones(n, dtype=np.float64)
    atk[:atk_n] = 0.5 * (1.0 - np.cos(math.pi * np.arange(atk_n) / atk_n))
    env = atk * np.exp(-t / 0.068)

    sub = np.sin(phase) * env
    # Gentle warm 2nd harmonic punch so it translates on phone speakers!
    punch = 0.28 * np.sin(2.0 * phase) * atk * np.exp(-t / 0.032)

    # Tiny crystalline plasma shimmer (D6/A6)
    sh_f = 1760.0 if is_star_a else 2349.32
    shimmer = (
        0.075
        * (np.sin(2.0 * math.pi * sh_f * t) + 0.5 * np.sin(2.0 * math.pi * (sh_f * 1.5) * t))
        * atk
        * np.exp(-t / 0.055)
    )

    y = sub + punch + shimmer
    fade_n = int(0.020 * SR)
    y[-fade_n:] *= np.linspace(1.0, 0.0, fade_n)
    return y


def synth_pluto_pop() -> np.ndarray:
    """Distinct crisp deadpan comedic low pop for PLUTO instant vaporization."""
    dur = 0.24
    n = int(round(dur * SR))
    t = np.arange(n, dtype=np.float64) / SR

    # Crisp downward pitch-drop bubble/pop: 230 Hz -> 58 Hz
    f_start, f_end, tau_f = 235.0, 56.0, 0.022
    phase = 2.0 * math.pi * (f_end * t + (f_start - f_end) * tau_f * (1.0 - np.exp(-t / tau_f)))

    atk_n = int(0.002 * SR)
    atk = np.ones(n, dtype=np.float64)
    atk[:atk_n] = 0.5 * (1.0 - np.cos(math.pi * np.arange(atk_n) / atk_n))

    body = np.sin(phase) * atk * np.exp(-t / 0.052)
    # Brief hollow woodblock/lip-pop overtone (adds unmistakable comedic crispness)
    pop_transient = 0.42 * np.sin(2.0 * math.pi * 415.0 * t) * atk * np.exp(-t / 0.011)
    # Layer deep thump foundation
    sub = 0.65 * synth_star_thump(is_star_a=True)[:n]

    y = 0.85 * body + pop_transient + sub
    fade_n = int(0.015 * SR)
    y[-fade_n:] *= np.linspace(1.0, 0.0, fade_n)
    return y


def synth_67_double_tap(rng: np.random.Generator) -> np.ndarray:
    """Clean, subtly mischievous two-note marimba double-tap (A4 -> C5, 110ms apart)."""
    gap_s = 0.110
    n_gap = int(round(gap_s * SR))
    note1 = synth_marimba_harp(440.0000, dur=0.38, brightness=0.55, woody=0.85, rng=rng)  # A4
    note2 = synth_marimba_harp(523.2511, dur=0.46, brightness=0.68, woody=0.85, rng=rng)  # C5
    total = n_gap + note2.shape[0]
    out = np.zeros(total, dtype=np.float64)
    out[: note1.shape[0]] += note1 * 0.92
    out[n_gap : n_gap + note2.shape[0]] += note2 * 1.05
    return out


def synth_nearmiss_whoosh_ping(rng: np.random.Generator) -> tuple[np.ndarray, int]:
    """Airy Doppler slingshot whoosh + bright harmonic ping centered at peak_offset."""
    dur = 0.72
    n = int(round(dur * SR))
    t = np.arange(n, dtype=np.float64) / SR
    peak_t = 0.24
    peak_idx = int(round(peak_t * SR))

    # Generate smooth pink-ish noise (1/f spectrum) for silky airy whoosh
    white = rng.standard_normal(n)
    # One-pole low-shelf to pink-ify
    b_p, a_p = signal.butter(1, 900.0 / (0.5 * SR), btype="low")
    airy = signal.lfilter(b_p, a_p, white)

    # Multi-band time-varying Doppler sweep (smooth crossfade of 3 clean bandpass bands)
    bands = [
        (260.0, 620.0, 0.14, 0.075),
        (600.0, 1700.0, 0.23, 0.060),
        (1400.0, 3200.0, 0.255, 0.042),
        (320.0, 820.0, 0.34, 0.085),
    ]
    whoosh = np.zeros(n, dtype=np.float64)
    for lo, hi, center, width in bands:
        sos = signal.butter(2, [lo / (0.5 * SR), hi / (0.5 * SR)], btype="band", output="sos")
        filt = signal.sosfilt(sos, airy)
        filt /= max(np.std(filt), 1e-6)
        env = np.exp(-0.5 * ((t - center) / width) ** 2)
        whoosh += filt * env * 0.18

    # Subtle rising-falling resonant Doppler sine whistle
    f_dop = 340.0 + 540.0 * np.exp(-0.5 * ((t - peak_t) / 0.065) ** 2)
    ph_dop = 2.0 * math.pi * np.cumsum(f_dop) / SR
    whoosh += 0.11 * np.sin(ph_dop) * np.exp(-0.5 * ((t - peak_t) / 0.070) ** 2)

    # Crisp glassy harmonic ping right at peak_t (D6 + A6 + subtle D5 octave)
    ping_len = n - peak_idx
    tp = np.arange(ping_len, dtype=np.float64) / SR
    atk_n = int(0.002 * SR)
    atk = np.ones(ping_len, dtype=np.float64)
    atk[:atk_n] = 0.5 * (1.0 - np.cos(math.pi * np.arange(atk_n) / atk_n))
    ping = (
        0.55 * np.sin(2.0 * math.pi * 1174.6591 * tp) * np.exp(-tp / 0.24)
        + 0.32 * np.sin(2.0 * math.pi * 1760.0000 * tp) * np.exp(-tp / 0.17)
        + 0.20 * np.sin(2.0 * math.pi * 587.3295 * tp) * np.exp(-tp / 0.28)
    ) * atk

    out = whoosh
    out[peak_idx:] += ping * 0.78
    fade_n = int(0.03 * SR)
    out[:fade_n] *= np.linspace(0.0, 1.0, fade_n)
    out[-fade_n:] *= np.linspace(1.0, 0.0, fade_n)
    return out, peak_idx


def synth_finale_pad_and_chime(dur_total: float, reveal_sec: float, rng: np.random.Generator) -> np.ndarray:
    """Warm D-minor9 cosmic pad swell + bright triumphant chime at reveal_sec (11.2s -> 13.5s)."""
    n_tot = int(round(dur_total * SR))
    stereo = np.zeros((n_tot, 2), dtype=np.float64)

    # D-minor9 chord voices: D3, A3, F4, C5, E5, A5 (lush warm detuned pairs)
    voices = [
        (146.8324, 0.32, -0.15),  # D3
        (220.0000, 0.26, 0.18),   # A3
        (349.2282, 0.22, -0.35),  # F4
        (523.2511, 0.18, 0.32),   # C5
        (659.2551, 0.15, -0.25),  # E5 (the lush 9th!)
        (880.0000, 0.08, 0.25),   # A5 shimmer
    ]

    pad_start = max(0.0, reveal_sec - 0.35)
    s_idx = int(round(pad_start * SR))
    pad_n = n_tot - s_idx
    tp = np.arange(pad_n, dtype=np.float64) / SR
    pad_dur = pad_n / SR

    # Smooth swell-in (0.75s) -> warm hold -> clean smooth fade-out in final 0.35s
    swell_in = np.clip(tp / 0.75, 0.0, 1.0)
    swell_in = 0.5 - 0.5 * np.cos(math.pi * swell_in)
    fade_out_t = np.clip((pad_dur - tp) / 0.35, 0.0, 1.0)
    fade_out = 0.5 - 0.5 * np.cos(math.pi * fade_out_t)
    pad_env = swell_in * fade_out

    pad_l = np.zeros(pad_n, dtype=np.float64)
    pad_r = np.zeros(pad_n, dtype=np.float64)
    for freq, amp, pan in voices:
        # Gentle stereo chorus detune (+0.28% / -0.28%)
        v_l = (
            np.sin(2.0 * math.pi * (freq * 0.9986) * tp)
            + 0.25 * np.sin(2.0 * math.pi * (2.0 * freq * 0.9986) * tp)
        )
        v_r = (
            np.sin(2.0 * math.pi * (freq * 1.0014) * tp + 0.5)
            + 0.25 * np.sin(2.0 * math.pi * (2.0 * freq * 1.0014) * tp + 0.5)
        )
        ang = (pan + 1.0) * (0.25 * math.pi)
        pad_l += v_l * amp * math.cos(ang)
        pad_r += v_r * amp * math.sin(ang)

    # Warm gentle low-pass at 2.4 kHz
    sos_lp = signal.butter(2, 2400.0 / (0.5 * SR), btype="low", output="sos")
    pad_l = signal.sosfilt(sos_lp, pad_l) * pad_env * 0.36
    pad_r = signal.sosfilt(sos_lp, pad_r) * pad_env * 0.36
    stereo[s_idx:, 0] += pad_l
    stereo[s_idx:, 1] += pad_r

    # Clean bright triumphant D-minor9 chime roll right at reveal_sec (11.20s)
    chime_notes = [
        (587.3295, 0.000, -0.22, 0.44),  # D5
        (880.0000, 0.055, 0.18, 0.40),   # A5
        (1174.6591, 0.110, -0.10, 0.42), # D6
        (1318.5102, 0.165, 0.24, 0.34),  # E6 (shimmering 9th!)
    ]
    for freq, delay, pan, gain in chime_notes:
        note = synth_marimba_harp(freq, dur=1.45, brightness=0.85, woody=0.22, rng=rng)
        # Add extra glassy bell sustain
        n_c = note.shape[0]
        tc = np.arange(n_c, dtype=np.float64) / SR
        atk_n = int(0.003 * SR)
        atk = np.ones(n_c, dtype=np.float64)
        atk[:atk_n] = 0.5 * (1.0 - np.cos(math.pi * np.arange(atk_n) / atk_n))
        bell = 0.45 * np.sin(2.0 * math.pi * freq * tc) * atk * np.exp(-tc / 0.55)
        _add_stereo(stereo, note + bell, int(round((reveal_sec + delay) * SR)), pan=pan, gain=gain)

    return stereo


def synth_cosmic_bass_bed(dur_total: float, reveal_sec: float) -> np.ndarray:
    """Subtle, deep, warm 120 BPM cosmic bass pulse (~-24 LUFS) for full mix."""
    n_tot = int(round(dur_total * SR))
    t = np.arange(n_tot, dtype=np.float64) / SR
    stereo = np.zeros((n_tot, 2), dtype=np.float64)

    # 120 BPM = 0.500s per beat (side-softened warm D2=73.42 Hz pulse + subtle A2=110 Hz fifth)
    beat_sec = 0.500
    n_beats = int(math.ceil(dur_total / beat_sec))
    f_d2 = 73.4162
    f_a2 = 110.0000

    pulse = np.zeros(n_tot, dtype=np.float64)
    for b in range(n_beats):
        tb = b * beat_sec
        if tb >= dur_total - 0.35:
            break
        s_idx = int(round(tb * SR))
        p_len = min(int(0.46 * SR), n_tot - s_idx)
        if p_len <= 0:
            continue
        tp = np.arange(p_len, dtype=np.float64) / SR
        # Side-softened envelope: smooth 28ms rise, lush 170ms release
        atk = 1.0 - np.exp(-tp / 0.014)
        rel = np.exp(-tp / 0.165)
        env = atk * rel
        # Alternate slightly softer off-beats; ease down slightly after winner reveal
        accent = 1.0 if (b % 2 == 0) else 0.72
        if tb >= reveal_sec - 0.1:
            accent *= 0.55
        # Fundamental D2 + subtle warm 2nd harmonic (146.8 Hz) so phone speakers feel it!
        wave = (
            0.78 * np.sin(2.0 * math.pi * f_d2 * tp)
            + 0.34 * np.sin(2.0 * math.pi * (2.0 * f_d2) * tp)
            + 0.12 * np.sin(2.0 * math.pi * (3.0 * f_d2) * tp)
        )
        pulse[s_idx : s_idx + p_len] += wave * env * accent

    # Gentle deep space atmospheric D2/A2/D3 velvet drone
    drone_l = (
        0.18 * np.sin(2.0 * math.pi * f_d2 * t)
        + 0.14 * np.sin(2.0 * math.pi * (f_a2 * 0.999) * t + 0.3)
        + 0.09 * np.sin(2.0 * math.pi * (2.0 * f_d2 * 1.001) * t + 1.1)
    )
    drone_r = (
        0.18 * np.sin(2.0 * math.pi * f_d2 * t + 0.1)
        + 0.14 * np.sin(2.0 * math.pi * (f_a2 * 1.001) * t + 0.9)
        + 0.09 * np.sin(2.0 * math.pi * (2.0 * f_d2 * 0.999) * t + 1.7)
    )

    stereo[:, 0] = pulse * 0.85 + drone_l * 0.55
    stereo[:, 1] = pulse * 0.85 + drone_r * 0.55

    # Low-pass at 360 Hz to keep bass bed warm, clean, and out of the marimba's way
    sos = signal.butter(2, 360.0 / (0.5 * SR), btype="low", output="sos")
    stereo[:, 0] = signal.sosfilt(sos, stereo[:, 0])
    stereo[:, 1] = signal.sosfilt(sos, stereo[:, 1])

    # Smooth fade-in (0.06s) and smooth replay-loop fade-out (final 0.35s)
    fi_n = int(0.06 * SR)
    fo_n = int(0.35 * SR)
    stereo[:fi_n] *= np.linspace(0.0, 1.0, fi_n)[:, None]
    fade_curve = 0.5 * (1.0 + np.cos(math.pi * np.linspace(0.0, 1.0, fo_n)))
    stereo[-fo_n:] *= fade_curve[:, None]
    return stereo


def apply_light_shimmer_reverb(stereo: np.ndarray, wet: float = 0.20) -> np.ndarray:
    """Clean stereo multi-tap cosmic reverb (no metallic ringing, zero phase wash)."""
    n = stereo.shape[0]
    rev = np.zeros_like(stereo)
    # Prime-like delay taps in ms with gentle high-frequency damping
    taps_l = [(29, 0.42), (61, 0.30), (107, 0.21), (163, 0.14), (229, 0.09), (313, 0.05)]
    taps_r = [(37, 0.42), (71, 0.30), (113, 0.21), (173, 0.14), (241, 0.09), (331, 0.05)]
    for ms, g in taps_l:
        d = int(round(ms * 0.001 * SR))
        if d < n:
            rev[d:, 0] += stereo[: n - d, 0] * g + stereo[: n - d, 1] * (g * 0.25)
    for ms, g in taps_r:
        d = int(round(ms * 0.001 * SR))
        if d < n:
            rev[d:, 1] += stereo[: n - d, 1] * g + stereo[: n - d, 0] * (g * 0.25)

    # Warm reverb damping at 3.8 kHz
    sos = signal.butter(2, 3800.0 / (0.5 * SR), btype="low", output="sos")
    rev[:, 0] = signal.sosfilt(sos, rev[:, 0])
    rev[:, 1] = signal.sosfilt(sos, rev[:, 1])
    return stereo + rev * wet


def write_wav_float32(path: Path, data: np.ndarray) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    peak = float(np.max(np.abs(data)))
    scaled = data / max(peak, 1.0) if peak > 0.99 else data
    wavfile.write(str(path), SR, scaled.astype(np.float32))


def measure_lufs_and_peak(wav_path: Path) -> dict[str, float]:
    """Measure integrated LUFS (loudnorm print_format=json) and peak dB (volumedetect)."""
    p_ln = subprocess.run(
        [
            "ffmpeg",
            "-hide_banner",
            "-i",
            str(wav_path),
            "-af",
            "loudnorm=I=-14.5:TP=-1.0:LRA=11:print_format=json",
            "-f",
            "null",
            "-",
        ],
        capture_output=True,
        text=True,
        check=True,
    )
    # Extract JSON block from stderr
    stderr = p_ln.stderr
    j_start = stderr.rfind("{")
    j_end = stderr.rfind("}") + 1
    ln_info = json.loads(stderr[j_start:j_end])

    p_vd = subprocess.run(
        [
            "ffmpeg",
            "-hide_banner",
            "-i",
            str(wav_path),
            "-af",
            "volumedetect",
            "-f",
            "null",
            "-",
        ],
        capture_output=True,
        text=True,
        check=True,
    )
    max_vol = -99.0
    mean_vol = -99.0
    for line in p_vd.stderr.splitlines():
        if "max_volume:" in line:
            max_vol = float(line.split("max_volume:")[1].split("dB")[0].strip())
        elif "mean_volume:" in line:
            mean_vol = float(line.split("mean_volume:")[1].split("dB")[0].strip())

    return {
        "input_i": float(ln_info["input_i"]),
        "input_tp": float(ln_info["input_tp"]),
        "input_lra": float(ln_info["input_lra"]),
        "input_thresh": float(ln_info["input_thresh"]),
        "target_offset": float(ln_info["target_offset"]),
        "max_volume_db": max_vol,
        "mean_volume_db": mean_vol,
    }


def scale_wav_to_lufs(src_wav: Path, dst_wav: Path, target_lufs: float, limit_db: float = -1.0) -> dict[str, float]:
    """Linear gain match to exact target LUFS + clean -1.0 dB alimiter (preserves musical dynamics!)."""
    m = measure_lufs_and_peak(src_wav)
    gain_db = target_lufs - m["input_i"]
    limit_lin = 10.0 ** (limit_db / 20.0)
    cmd = [
        "ffmpeg",
        "-y",
        "-hide_banner",
        "-i",
        str(src_wav),
        "-af",
        f"volume={gain_db:.2f}dB,alimiter=limit={limit_lin:.4f}:attack=3:release=45:level=disabled",
        "-c:a",
        "pcm_s24le",
        "-ar",
        str(SR),
        str(dst_wav),
    ]
    subprocess.run(cmd, capture_output=True, text=True, check=True)
    return measure_lufs_and_peak(dst_wav)


def build_audio(events_path: Path, out_dir: Path) -> dict[str, Any]:
    meta = json.loads(events_path.read_text(encoding="utf-8"))
    dur_total = float(meta["duration_sec"])
    r_escape = float(meta["r_escape"])
    events = meta["events"]
    eggs = meta["easter_eggs"]
    pluto = eggs["pluto"]
    beat_67 = eggs["beat_67"]
    near_miss = eggs["near_miss"]
    winner = eggs["winner"]

    rng = np.random.default_rng(20260401)
    n_tot = int(round(dur_total * SR))

    # Separate clean stems before light reverb
    plucks_buf = np.zeros((n_tot, 2), dtype=np.float64)
    thumps_buf = np.zeros((n_tot, 2), dtype=np.float64)
    hero_buf = np.zeros((n_tot, 2), dtype=np.float64)

    t_67 = float(beat_67["time_sec"])
    pluto_idx = int(pluto["planet_idx"])

    last_pluck_t = -99.0
    last_thump_t = -99.0
    pluck_count = 0
    thump_count = 0
    scale_len = len(D_MINOR_PENTATONIC)

    # Team melodic offset gives rapid cascades natural musical motion instead of flat repeats
    team_step_offset = {0: 0, 1: 1, 2: 2, 3: -1}

    for ev in events:
        t_ev = float(ev["time_sec"])
        cause = ev["cause"]
        rem = int(ev["remaining_after"])
        p_idx = int(ev["planet_idx"])
        team_id = int(ev["team_id"])
        pan = max(-0.68, min(0.68, float(ev["x"]) / max(r_escape, 1.0) * 0.72))

        if p_idx == pluto_idx:
            # Easter Egg #1: PLUTO crisp comedic low pop!
            pop = synth_pluto_pop()
            _add_stereo(hero_buf, pop, int(round(t_ev * SR)), pan=pan * 0.4, gain=0.95)
            last_thump_t = t_ev
            thump_count += 1
            continue

        if cause in ("star_a", "star_b"):
            # Cooldown for busy star hits
            if (t_ev - last_thump_t) < 0.055 and rem > 15:
                continue
            thump = synth_star_thump(is_star_a=(cause == "star_a"))
            # Slightly stronger presence as field thins out
            g = 0.46 if rem > 40 else (0.58 if rem > 10 else 0.72)
            _add_stereo(thumps_buf, thump, int(round(t_ev * SR)), pan=pan * 0.45, gain=g)
            last_thump_t = t_ev
            thump_count += 1
        else:
            # Escape -> glassy D-minor pentatonic marimba/harp pluck
            # Keep 67 double-tap window crisp & uncluttered
            if (t_67 - 0.045) <= t_ev <= (t_67 + 0.24):
                continue
            # Smart polyphony/cooldown throttling (45ms during busy swarm)
            cooldown = 0.046 if rem > 35 else (0.036 if rem > 10 else 0.0)
            if (t_ev - last_pluck_t) < cooldown:
                continue

            # Gently rise along D-minor pentatonic as fewer planets remain
            progress = (200 - rem) / 199.0  # 0.0 -> 1.0
            base_idx = int(round(progress * (scale_len - 2)))
            melodic_step = team_step_offset.get(team_id, 0) if rem > 6 else 1
            note_idx = max(0, min(scale_len - 1, base_idx + melodic_step))
            # Final 3 eliminations climb explicitly near the top of the scale
            if rem == 3:
                note_idx = scale_len - 3  # A5
            elif rem == 2:
                note_idx = scale_len - 2  # C6
            elif rem == 1:
                note_idx = scale_len - 1  # D6

            freq = D_MINOR_PENTATONIC[note_idx]
            dur_note = 0.42 if rem > 30 else (0.62 if rem > 8 else 0.88)
            bright = 0.55 + 0.35 * progress
            pluck = synth_marimba_harp(freq, dur=dur_note, brightness=bright, woody=0.35, rng=rng)
            # Gentle dynamic curve: lush cascade early, crystalline clarity late
            gain = 0.32 if rem > 60 else (0.40 if rem > 15 else 0.54)
            _add_stereo(plucks_buf, pluck, int(round(t_ev * SR)), pan=pan, gain=gain)
            last_pluck_t = t_ev
            pluck_count += 1

    # Easter Egg #2: "67" two-note marimba double-tap (A4 -> C5, 110ms apart)
    tap67 = synth_67_double_tap(rng)
    _add_stereo(hero_buf, tap67, int(round(t_67 * SR)), pan=0.0, gain=0.78)

    # Easter Egg #3: Plot-armor near-miss whoosh + bright harmonic ping
    nm_t = float(near_miss["time_sec"])
    nm_pan = max(-0.45, min(0.45, float(near_miss["x"]) / max(r_escape, 1.0) * 0.5))
    whoosh_ping, peak_off = synth_nearmiss_whoosh_ping(rng)
    _add_stereo(hero_buf, whoosh_ping, int(round(nm_t * SR)) - peak_off, pan=nm_pan, gain=0.82)

    # Subtle opening shimmer chime at t = 0.02s so Frame 0 feels instantly alive!
    open_chime = synth_marimba_harp(293.6648, dur=0.75, brightness=0.50, woody=0.20, rng=rng)
    _add_stereo(hero_buf, open_chime, int(round(0.015 * SR)), pan=0.0, gain=0.36)

    # Final survivor resolution: warm D-minor9 pad swell + triumphant chime
    finale_stereo = synth_finale_pad_and_chime(dur_total, float(winner["reveal_sec"]), rng)

    # Apply light cosmic shimmer reverb to melodic plucks + hero cues (NOT sub-bass thumps!)
    melodic_wet = apply_light_shimmer_reverb(plucks_buf + hero_buf * 0.72, wet=0.22)
    sfx_mix = melodic_wet + hero_buf * 0.28 + thumps_buf + finale_stereo

    # Smooth replay-loop fade-out over the final 0.30s
    fo_n = int(round(0.30 * SR))
    fade_curve = 0.5 * (1.0 + np.cos(math.pi * np.linspace(0.0, 1.0, fo_n)))
    sfx_mix[-fo_n:] *= fade_curve[:, None]

    # Build cosmic 120 BPM bass pulse bed for full mix
    bass_bed = synth_cosmic_bass_bed(dur_total, float(winner["reveal_sec"]))

    audio_dir = out_dir / "audio"
    audio_dir.mkdir(parents=True, exist_ok=True)
    raw_sfx_wav = audio_dir / "_raw_sfx.wav"
    raw_bass_wav = audio_dir / "_raw_bass.wav"
    bass_24_wav = audio_dir / "_bass_minus24lufs.wav"
    sfx_norm_wav = audio_dir / "_sfx_norm.wav"
    mix_full_raw_wav = audio_dir / "_mix_full_raw.wav"

    mix_full_wav = audio_dir / "mix_full.wav"
    mix_ig_wav = audio_dir / "mix_ig_music.wav"

    write_wav_float32(raw_sfx_wav, sfx_mix)
    write_wav_float32(raw_bass_wav, bass_bed)

    # Calibrate cosmic bass bed to exactly -24.0 LUFS
    bass_stats = scale_wav_to_lufs(raw_bass_wav, bass_24_wav, target_lufs=-24.0, limit_db=-1.5)

    # Calibrate pure physics SFX mix to -15.5 LUFS (for clean IG music layering & full mix balance)
    sfx_stats = scale_wav_to_lufs(raw_sfx_wav, sfx_norm_wav, target_lufs=-15.5, limit_db=-1.0)
    # IG music version: softer ambient physics SFX-only mix (-16.5 LUFS, -1.0 dB limiter)
    ig_stats = scale_wav_to_lufs(raw_sfx_wav, mix_ig_wav, target_lufs=-16.5, limit_db=-1.0)

    # Combine SFX + -24 LUFS cosmic bass bed using FFmpeg amix with normalize=0
    subprocess.run(
        [
            "ffmpeg",
            "-y",
            "-hide_banner",
            "-i",
            str(sfx_norm_wav),
            "-i",
            str(bass_24_wav),
            "-filter_complex",
            "[0:a][1:a]amix=inputs=2:duration=longest:dropout_transition=0:normalize=0[m]",
            "-map",
            "[m]",
            "-c:a",
            "pcm_s24le",
            "-ar",
            str(SR),
            str(mix_full_raw_wav),
        ],
        capture_output=True,
        text=True,
        check=True,
    )

    # Final master of mix_full.wav to exact -14.5 LUFS with -1.0 dB alimiter
    full_stats = scale_wav_to_lufs(mix_full_raw_wav, mix_full_wav, target_lufs=-14.5, limit_db=-1.0)

    # Clean up intermediate scratch WAVs
    for tmp in (raw_sfx_wav, raw_bass_wav, bass_24_wav, sfx_norm_wav, mix_full_raw_wav):
        tmp.unlink(missing_ok=True)

    # Hard zero-clipping assertions
    if full_stats["max_volume_db"] > -0.5 or ig_stats["max_volume_db"] > -0.5:
        raise RuntimeError(f"Audio clipping detected! full={full_stats}, ig={ig_stats}")

    report = {
        "duration_sec": dur_total,
        "plucks_triggered": pluck_count,
        "thumps_triggered": thump_count,
        "bass_bed_lufs": round(bass_stats["input_i"], 2),
        "mix_full": {
            "path": str(mix_full_wav),
            "lufs": round(full_stats["input_i"], 2),
            "true_peak_db": round(full_stats["input_tp"], 2),
            "max_volume_db": round(full_stats["max_volume_db"], 2),
            "mean_volume_db": round(full_stats["mean_volume_db"], 2),
        },
        "mix_ig_music": {
            "path": str(mix_ig_wav),
            "lufs": round(ig_stats["input_i"], 2),
            "true_peak_db": round(ig_stats["input_tp"], 2),
            "max_volume_db": round(ig_stats["max_volume_db"], 2),
            "mean_volume_db": round(ig_stats["mean_volume_db"], 2),
        },
    }
    print(json.dumps(report, indent=2))
    return report


def main() -> None:
    events_path = SCRIPT_DIR / "events.json"
    if not events_path.exists():
        raise FileNotFoundError(f"Missing {events_path}; run simulate.py first.")
    build_audio(events_path, SCRIPT_DIR)


if __name__ == "__main__":
    main()
