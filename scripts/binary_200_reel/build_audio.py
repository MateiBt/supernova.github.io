#!/usr/bin/env python3
"""Physics-synced musical audio synthesizer & masterer (15.20s) for:
"Launching 200 Planets Around a Binary Star — Only 1 Survives"

ZERO voiceover. Pure hypnotic physics-synced music & SFX:
  - Pre-launch lock-in (0.00s - 1.70s): 3 crisp low-mid marimba countdown ticks
    at 0.15s ("3"), 0.65s ("2"), 1.15s ("1") + tight warm sub-bass release hit
    at 1.70s as the RK4 simulation launches.
  - All RK4 simulation events shifted by +1.70s (total duration = 15.20s):
      * D-minor pentatonic glassy marimba/harp plucks for boundary ejections,
        rising gently in pitch as fewer planets remain, with smart cooldown.
      * Warm sub-bass thumps (75 Hz -> 38 Hz) + crystalline shimmer for star impacts.
      * Distinct deadpan low pop for PLUTO instant vaporization (~2.82s).
      * Clean mischievous two-note marimba double-tap (A4 -> C5, 110ms) on "67" (~5.82s).
      * Subtle muted low double-thump when each full color team is wiped out
        (GOLD 7.68s, GREEN 10.67s, PINK 12.60s).
      * Silky, buzz-free bandpass-filtered air sweep + crystalline ping on the
        0.001 AU near-miss slingshot (~11.25s).
      * Warm D-minor9 cosmic pad swell + triumphant chime at 12.80s -> 15.20s,
        fading smoothly in the final 0.30s for a seamless replay loop.
  - Full mix adds a subtle, warm 120 BPM cosmic bass pulse (~-24 LUFS) starting
    on the 1.70s launch drop; IG-music mix keeps pure physics chimes/thumps only.
  - Mastered via FFmpeg (`normalize=0`, exact -14.5 LUFS target, -1.0 dB alimiter)
    and verified with `volumedetect` (zero clipping).
"""

from __future__ import annotations

import json
import math
import subprocess
from pathlib import Path
from typing import Any

import numpy as np
from scipy import signal
from scipy.io import wavfile

SCRIPT_DIR = Path(__file__).resolve().parent
SR = 48000

PRELAUNCH_SEC = 1.70
COUNTDOWN_TICKS = [
    (0.15, 293.6648),  # "3" -> D4
    (0.65, 349.2282),  # "2" -> F4
    (1.15, 440.0000),  # "1" -> A4
]
WINNER_REVEAL_VID_SEC = 12.80  # 12.80s .. 15.20s (2.40s triumphant share-bait ending)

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

    atk_n = max(1, int(0.0025 * SR))
    atk = np.ones(n, dtype=np.float64)
    atk[:atk_n] = 0.5 * (1.0 - np.cos(math.pi * np.arange(atk_n) / atk_n))

    f_ref = max(0.6, min(2.4, freq / 440.0))
    tau1 = 0.28 / (f_ref ** 0.35)
    tau2 = 0.11 / (f_ref ** 0.40)
    tau3 = 0.036 / (f_ref ** 0.45)

    y = (
        1.00 * np.sin(2.0 * math.pi * freq * t) * np.exp(-t / tau1)
        + (0.22 * brightness) * np.sin(2.0 * math.pi * (2.0 * freq) * t + 0.15) * np.exp(-t / tau2)
        + (0.14 * woody) * np.sin(2.0 * math.pi * (3.98 * freq) * t + 0.40) * np.exp(-t / tau3)
        + (0.06 * brightness) * np.sin(2.0 * math.pi * (3.0 * freq) * t) * np.exp(-t / (tau2 * 0.65))
    )

    if rng is not None:
        tap_n = min(n, int(0.014 * SR))
        tap_t = t[:tap_n]
        tap_env = np.exp(-tap_t / 0.0028)
        tap = np.sin(2.0 * math.pi * min(freq * 2.75, 4200.0) * tap_t) * tap_env * 0.10
        y[:tap_n] += tap

    y *= atk
    fade_n = min(n, int(0.025 * SR))
    y[-fade_n:] *= np.linspace(1.0, 0.0, fade_n)
    return y


def synth_countdown_tick(freq: float) -> np.ndarray:
    """Crisp, clean low-mid woody marimba tick for 3-2-1 pre-launch lock-in."""
    dur = 0.28
    n = int(round(dur * SR))
    t = np.arange(n, dtype=np.float64) / SR
    atk_n = int(0.002 * SR)
    atk = np.ones(n, dtype=np.float64)
    atk[:atk_n] = 0.5 * (1.0 - np.cos(math.pi * np.arange(atk_n) / atk_n))

    y = (
        1.00 * np.sin(2.0 * math.pi * freq * t) * np.exp(-t / 0.095)
        + 0.28 * np.sin(2.0 * math.pi * (3.98 * freq) * t) * np.exp(-t / 0.018)
        + 0.16 * np.sin(2.0 * math.pi * (0.5 * freq) * t) * np.exp(-t / 0.070)
    ) * atk
    fade_n = int(0.020 * SR)
    y[-fade_n:] *= np.linspace(1.0, 0.0, fade_n)
    return y


def synth_launch_release_hit(rng: np.random.Generator) -> np.ndarray:
    """Tight, warm sub-bass release hit + subtle bright glassy bloom at t = 1.70s."""
    dur = 0.55
    n = int(round(dur * SR))
    t = np.arange(n, dtype=np.float64) / SR

    atk_n = int(0.003 * SR)
    atk = np.ones(n, dtype=np.float64)
    atk[:atk_n] = 0.5 * (1.0 - np.cos(math.pi * np.arange(atk_n) / atk_n))

    # Tight warm sub drop: 96 Hz -> 42 Hz
    f0, f1, tau_f = 96.0, 42.0, 0.045
    ph = 2.0 * math.pi * (f1 * t + (f0 - f1) * tau_f * (1.0 - np.exp(-t / tau_f)))
    sub = (0.95 * np.sin(ph) + 0.30 * np.sin(2.0 * ph) * np.exp(-t / 0.055)) * atk * np.exp(-t / 0.135)

    # Clean luminous D5 marimba release chord spark
    chime = synth_marimba_harp(587.3295, dur=dur, brightness=0.72, woody=0.28, rng=rng) * 0.42
    y = sub + chime
    fade_n = int(0.025 * SR)
    y[-fade_n:] *= np.linspace(1.0, 0.0, fade_n)
    return y


def synth_star_thump(is_star_a: bool = True) -> np.ndarray:
    """Soft, round sub-bass thump (75 Hz -> 38 Hz over 90ms) + tiny crystalline shimmer."""
    dur = 0.26
    n = int(round(dur * SR))
    t = np.arange(n, dtype=np.float64) / SR

    f_start = 74.0 if is_star_a else 82.0
    f_end = 37.5 if is_star_a else 41.0
    tau_f = 0.042
    phase = 2.0 * math.pi * (f_end * t + (f_start - f_end) * tau_f * (1.0 - np.exp(-t / tau_f)))

    atk_n = int(0.004 * SR)
    atk = np.ones(n, dtype=np.float64)
    atk[:atk_n] = 0.5 * (1.0 - np.cos(math.pi * np.arange(atk_n) / atk_n))
    env = atk * np.exp(-t / 0.068)

    sub = np.sin(phase) * env
    punch = 0.28 * np.sin(2.0 * phase) * atk * np.exp(-t / 0.032)

    sh_f = 1760.0 if is_star_a else 2349.32
    shimmer = (
        0.070
        * (np.sin(2.0 * math.pi * sh_f * t) + 0.5 * np.sin(2.0 * math.pi * (sh_f * 1.5) * t))
        * atk
        * np.exp(-t / 0.052)
    )

    y = sub + punch + shimmer
    fade_n = int(0.020 * SR)
    y[-fade_n:] *= np.linspace(1.0, 0.0, fade_n)
    return y


def synth_team_wipeout_double_thump() -> np.ndarray:
    """Subtle muted low double-thump when an entire color team hits 0."""
    gap_n = int(round(0.095 * SR))
    hit_dur = 0.18
    n_hit = int(round(hit_dur * SR))
    t = np.arange(n_hit, dtype=np.float64) / SR
    atk_n = int(0.005 * SR)
    atk = np.ones(n_hit, dtype=np.float64)
    atk[:atk_n] = 0.5 * (1.0 - np.cos(math.pi * np.arange(atk_n) / atk_n))

    def one_thump(f_hi: float, f_lo: float) -> np.ndarray:
        tau_f = 0.030
        ph = 2.0 * math.pi * (f_lo * t + (f_hi - f_lo) * tau_f * (1.0 - np.exp(-t / tau_f)))
        w = (0.88 * np.sin(ph) + 0.22 * np.sin(2.0 * ph)) * atk * np.exp(-t / 0.048)
        return w

    h1 = one_thump(98.0, 50.0)
    h2 = one_thump(76.0, 40.0)
    out = np.zeros(gap_n + n_hit, dtype=np.float64)
    out[:n_hit] += h1 * 0.80
    out[gap_n : gap_n + n_hit] += h2 * 1.00

    # Soft low-pass at 260 Hz for a warm, muted deadpan feel
    sos = signal.butter(2, 260.0 / (0.5 * SR), btype="low", output="sos")
    out = signal.sosfilt(sos, out)
    fade_n = int(0.018 * SR)
    out[-fade_n:] *= np.linspace(1.0, 0.0, fade_n)
    return out


def synth_pluto_pop() -> np.ndarray:
    """Distinct crisp deadpan comedic low pop for PLUTO instant vaporization."""
    dur = 0.24
    n = int(round(dur * SR))
    t = np.arange(n, dtype=np.float64) / SR

    f_start, f_end, tau_f = 235.0, 56.0, 0.022
    phase = 2.0 * math.pi * (f_end * t + (f_start - f_end) * tau_f * (1.0 - np.exp(-t / tau_f)))

    atk_n = int(0.002 * SR)
    atk = np.ones(n, dtype=np.float64)
    atk[:atk_n] = 0.5 * (1.0 - np.cos(math.pi * np.arange(atk_n) / atk_n))

    body = np.sin(phase) * atk * np.exp(-t / 0.052)
    pop_transient = 0.42 * np.sin(2.0 * math.pi * 415.0 * t) * atk * np.exp(-t / 0.011)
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
    """Silky, buzz-free bandpass-filtered air sweep + pristine crystalline ping."""
    dur = 0.78
    n = int(round(dur * SR))
    t = np.arange(n, dtype=np.float64) / SR
    peak_t = 0.25
    peak_idx = int(round(peak_t * SR))

    # Silky pink-weighted noise (pre-smoothed with 2-pole low-pass so ZERO high-freq fizz/buzz!)
    white = rng.standard_normal(n)
    sos_pink = signal.butter(2, 650.0 / (0.5 * SR), btype="low", output="sos")
    soft_air = signal.sosfilt(sos_pink, white)

    # Gentle, smooth 3-band air swell (strictly <= 1500 Hz, low Q, zero metallic resonance!)
    bands = [
        (160.0, 420.0, 0.16, 0.085, 0.16),
        (340.0, 920.0, 0.24, 0.068, 0.18),
        (680.0, 1480.0, 0.265, 0.050, 0.10),
        (200.0, 520.0, 0.36, 0.095, 0.14),
    ]
    whoosh = np.zeros(n, dtype=np.float64)
    for lo, hi, center, width, amp in bands:
        sos = signal.butter(2, [lo / (0.5 * SR), hi / (0.5 * SR)], btype="band", output="sos")
        filt = signal.sosfilt(sos, soft_air)
        rms = float(np.sqrt(np.mean(filt * filt)))
        if rms > 1e-8:
            filt = filt / (rms * 3.2)
        env = np.exp(-0.5 * ((t - center) / width) ** 2)
        whoosh += filt * env * amp

    # Final silk low-pass at 1700 Hz on the air sweep
    sos_silk = signal.butter(2, 1700.0 / (0.5 * SR), btype="low", output="sos")
    whoosh = signal.sosfilt(sos_silk, whoosh)

    # Pure crystalline harmonic ping right at closest approach (D6 + A5 + airy A6 shimmer)
    ping_len = n - peak_idx
    tp = np.arange(ping_len, dtype=np.float64) / SR
    atk_n = int(0.003 * SR)
    atk = np.ones(ping_len, dtype=np.float64)
    atk[:atk_n] = 0.5 * (1.0 - np.cos(math.pi * np.arange(atk_n) / atk_n))
    ping = (
        0.52 * np.sin(2.0 * math.pi * 1174.6591 * tp) * np.exp(-tp / 0.26)
        + 0.28 * np.sin(2.0 * math.pi * 880.0000 * tp) * np.exp(-tp / 0.30)
        + 0.16 * np.sin(2.0 * math.pi * 1760.0000 * tp) * np.exp(-tp / 0.16)
    ) * atk

    out = whoosh
    out[peak_idx:] += ping * 0.72
    fade_n = int(0.035 * SR)
    out[:fade_n] *= np.linspace(0.0, 1.0, fade_n)
    out[-fade_n:] *= np.linspace(1.0, 0.0, fade_n)
    return out, peak_idx


def synth_finale_pad_and_chime(dur_total: float, reveal_sec: float, rng: np.random.Generator) -> np.ndarray:
    """Warm D-minor9 cosmic pad swell + bright triumphant chime at reveal_sec -> dur_total."""
    n_tot = int(round(dur_total * SR))
    stereo = np.zeros((n_tot, 2), dtype=np.float64)

    voices = [
        (146.8324, 0.32, -0.15),  # D3
        (220.0000, 0.26, 0.18),   # A3
        (349.2282, 0.22, -0.35),  # F4
        (523.2511, 0.18, 0.32),   # C5
        (659.2551, 0.15, -0.25),  # E5
        (880.0000, 0.08, 0.25),   # A5
    ]

    pad_start = max(0.0, reveal_sec - 0.30)
    s_idx = int(round(pad_start * SR))
    pad_n = n_tot - s_idx
    tp = np.arange(pad_n, dtype=np.float64) / SR
    pad_dur = pad_n / SR

    swell_in = np.clip(tp / 0.70, 0.0, 1.0)
    swell_in = 0.5 - 0.5 * np.cos(math.pi * swell_in)
    fade_out_t = np.clip((pad_dur - tp) / 0.35, 0.0, 1.0)
    fade_out = 0.5 - 0.5 * np.cos(math.pi * fade_out_t)
    pad_env = swell_in * fade_out

    pad_l = np.zeros(pad_n, dtype=np.float64)
    pad_r = np.zeros(pad_n, dtype=np.float64)
    for freq, amp, pan in voices:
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

    sos_lp = signal.butter(2, 2400.0 / (0.5 * SR), btype="low", output="sos")
    pad_l = signal.sosfilt(sos_lp, pad_l) * pad_env * 0.36
    pad_r = signal.sosfilt(sos_lp, pad_r) * pad_env * 0.36
    stereo[s_idx:, 0] += pad_l
    stereo[s_idx:, 1] += pad_r

    chime_notes = [
        (587.3295, 0.000, -0.22, 0.44),  # D5
        (880.0000, 0.055, 0.18, 0.40),   # A5
        (1174.6591, 0.110, -0.10, 0.42), # D6
        (1318.5102, 0.165, 0.24, 0.34),  # E6
    ]
    for freq, delay, pan, gain in chime_notes:
        note = synth_marimba_harp(freq, dur=1.45, brightness=0.85, woody=0.22, rng=rng)
        n_c = note.shape[0]
        tc = np.arange(n_c, dtype=np.float64) / SR
        atk_n = int(0.003 * SR)
        atk = np.ones(n_c, dtype=np.float64)
        atk[:atk_n] = 0.5 * (1.0 - np.cos(math.pi * np.arange(atk_n) / atk_n))
        bell = 0.45 * np.sin(2.0 * math.pi * freq * tc) * atk * np.exp(-tc / 0.55)
        _add_stereo(stereo, note + bell, int(round((reveal_sec + delay) * SR)), pan=pan, gain=gain)

    return stereo


def synth_cosmic_bass_bed(dur_total: float, launch_sec: float, reveal_sec: float) -> np.ndarray:
    """Warm 120 BPM cosmic bass pulse (~-24 LUFS) starting cleanly on the 1.70s launch."""
    n_tot = int(round(dur_total * SR))
    t = np.arange(n_tot, dtype=np.float64) / SR
    stereo = np.zeros((n_tot, 2), dtype=np.float64)

    beat_sec = 0.500
    f_d2 = 73.4162
    f_a2 = 110.0000

    pulse = np.zeros(n_tot, dtype=np.float64)
    # Kick in 120 BPM pulse right on launch_sec (1.70s)!
    b = 0
    while True:
        tb = launch_sec + b * beat_sec
        if tb >= dur_total - 0.35:
            break
        s_idx = int(round(tb * SR))
        p_len = min(int(0.46 * SR), n_tot - s_idx)
        if p_len <= 0:
            break
        tp = np.arange(p_len, dtype=np.float64) / SR
        atk = 1.0 - np.exp(-tp / 0.014)
        rel = np.exp(-tp / 0.165)
        env = atk * rel
        accent = 1.0 if (b % 2 == 0) else 0.72
        if tb >= reveal_sec - 0.1:
            accent *= 0.55
        wave = (
            0.78 * np.sin(2.0 * math.pi * f_d2 * tp)
            + 0.34 * np.sin(2.0 * math.pi * (2.0 * f_d2) * tp)
            + 0.12 * np.sin(2.0 * math.pi * (3.0 * f_d2) * tp)
        )
        pulse[s_idx : s_idx + p_len] += wave * env * accent
        b += 1

    # Soft atmospheric deep-space drone throughout (gentle anticipation during countdown!)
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

    stereo[:, 0] = pulse * 0.88 + drone_l * 0.52
    stereo[:, 1] = pulse * 0.88 + drone_r * 0.52

    sos = signal.butter(2, 360.0 / (0.5 * SR), btype="low", output="sos")
    stereo[:, 0] = signal.sosfilt(sos, stereo[:, 0])
    stereo[:, 1] = signal.sosfilt(sos, stereo[:, 1])

    fi_n = int(0.06 * SR)
    fo_n = int(0.35 * SR)
    stereo[:fi_n] *= np.linspace(0.0, 1.0, fi_n)[:, None]
    fade_curve = 0.5 * (1.0 + np.cos(math.pi * np.linspace(0.0, 1.0, fo_n)))
    stereo[-fo_n:] *= fade_curve[:, None]
    return stereo


def apply_light_shimmer_reverb(stereo: np.ndarray, wet: float = 0.20) -> np.ndarray:
    """Clean stereo multi-tap cosmic reverb."""
    n = stereo.shape[0]
    rev = np.zeros_like(stereo)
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

    sos = signal.butter(2, 3600.0 / (0.5 * SR), btype="low", output="sos")
    rev[:, 0] = signal.sosfilt(sos, rev[:, 0])
    rev[:, 1] = signal.sosfilt(sos, rev[:, 1])
    return stereo + rev * wet


def write_wav_float32(path: Path, data: np.ndarray) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    peak = float(np.max(np.abs(data)))
    scaled = data / max(peak, 1.0) if peak > 0.99 else data
    wavfile.write(str(path), SR, scaled.astype(np.float32))


def measure_lufs_and_peak(wav_path: Path) -> dict[str, float]:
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
    stderr = p_ln.stderr
    j_start = stderr.rfind("{")
    j_end = stderr.rfind("}") + 1
    ln_info = json.loads(stderr[j_start:j_end])

    p_vd = subprocess.run(
        ["ffmpeg", "-hide_banner", "-i", str(wav_path), "-af", "volumedetect", "-f", "null", "-"],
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
        "max_volume_db": max_vol,
        "mean_volume_db": mean_vol,
    }


def scale_wav_to_lufs(src_wav: Path, dst_wav: Path, target_lufs: float, limit_db: float = -1.0) -> dict[str, float]:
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
    sim_dur = float(meta["duration_sec"])
    dur_total = round(PRELAUNCH_SEC + sim_dur, 4)  # 1.70 + 13.50 = 15.20s
    r_escape = float(meta["r_escape"])
    events = meta["events"]
    eggs = meta["easter_eggs"]
    pluto = eggs["pluto"]
    beat_67 = eggs["beat_67"]
    near_miss = eggs["near_miss"]
    winner = eggs["winner"]

    rng = np.random.default_rng(20260401)
    n_tot = int(round(dur_total * SR))

    plucks_buf = np.zeros((n_tot, 2), dtype=np.float64)
    thumps_buf = np.zeros((n_tot, 2), dtype=np.float64)
    hero_buf = np.zeros((n_tot, 2), dtype=np.float64)

    # 1. Pre-launch 3-2-1 marimba countdown ticks (0.15s, 0.65s, 1.15s) + launch hit (1.70s)
    for t_tick, f_tick in COUNTDOWN_TICKS:
        tick = synth_countdown_tick(f_tick)
        _add_stereo(hero_buf, tick, int(round(t_tick * SR)), pan=0.0, gain=0.68)

    launch_hit = synth_launch_release_hit(rng)
    _add_stereo(thumps_buf, launch_hit * 0.80, int(round(PRELAUNCH_SEC * SR)), pan=0.0, gain=1.0)
    _add_stereo(hero_buf, launch_hit * 0.25, int(round(PRELAUNCH_SEC * SR)), pan=0.0, gain=1.0)

    # 2. Identify exact full team wipeout times (+1.70s shifted!)
    winner_team_id = int(winner["team_id"])
    team_wipeouts: list[tuple[float, int, str]] = []
    for tid in range(4):
        if tid == winner_team_id:
            continue
        t_evs = [e for e in events if int(e["team_id"]) == tid]
        if t_evs:
            last_e = max(t_evs, key=lambda e: float(e["time_sec"]))
            team_wipeouts.append((float(last_e["time_sec"]) + PRELAUNCH_SEC, tid, last_e["team"]))
    team_wipeouts.sort()

    for t_wipe, _tid, _tname in team_wipeouts:
        dbl = synth_team_wipeout_double_thump()
        _add_stereo(thumps_buf, dbl, int(round(t_wipe * SR)), pan=0.0, gain=0.66)

    # 3. Shifted RK4 physics eliminations (+1.70s!)
    t_67 = float(beat_67["time_sec"]) + PRELAUNCH_SEC
    pluto_idx = int(pluto["planet_idx"])

    last_pluck_t = -99.0
    last_thump_t = -99.0
    pluck_count = 0
    thump_count = 0
    scale_len = len(D_MINOR_PENTATONIC)
    team_step_offset = {0: 0, 1: 1, 2: 2, 3: -1}

    for ev in events:
        t_ev = float(ev["time_sec"]) + PRELAUNCH_SEC
        cause = ev["cause"]
        rem = int(ev["remaining_after"])
        p_idx = int(ev["planet_idx"])
        team_id = int(ev["team_id"])
        pan = max(-0.68, min(0.68, float(ev["x"]) / max(r_escape, 1.0) * 0.72))

        if p_idx == pluto_idx:
            pop = synth_pluto_pop()
            _add_stereo(hero_buf, pop, int(round(t_ev * SR)), pan=pan * 0.4, gain=0.95)
            last_thump_t = t_ev
            thump_count += 1
            continue

        if cause in ("star_a", "star_b"):
            if (t_ev - last_thump_t) < 0.055 and rem > 15:
                continue
            thump = synth_star_thump(is_star_a=(cause == "star_a"))
            g = 0.46 if rem > 40 else (0.58 if rem > 10 else 0.72)
            _add_stereo(thumps_buf, thump, int(round(t_ev * SR)), pan=pan * 0.45, gain=g)
            last_thump_t = t_ev
            thump_count += 1
        else:
            if (t_67 - 0.045) <= t_ev <= (t_67 + 0.24):
                continue
            cooldown = 0.046 if rem > 35 else (0.036 if rem > 10 else 0.0)
            if (t_ev - last_pluck_t) < cooldown:
                continue

            progress = (200 - rem) / 199.0
            base_idx = int(round(progress * (scale_len - 2)))
            melodic_step = team_step_offset.get(team_id, 0) if rem > 6 else 1
            note_idx = max(0, min(scale_len - 1, base_idx + melodic_step))
            if rem == 3:
                note_idx = scale_len - 3
            elif rem == 2:
                note_idx = scale_len - 2
            elif rem == 1:
                note_idx = scale_len - 1

            freq = D_MINOR_PENTATONIC[note_idx]
            dur_note = 0.42 if rem > 30 else (0.62 if rem > 8 else 0.88)
            bright = 0.55 + 0.35 * progress
            pluck = synth_marimba_harp(freq, dur=dur_note, brightness=bright, woody=0.35, rng=rng)
            gain = 0.32 if rem > 60 else (0.40 if rem > 15 else 0.54)
            _add_stereo(plucks_buf, pluck, int(round(t_ev * SR)), pan=pan, gain=gain)
            last_pluck_t = t_ev
            pluck_count += 1

    # 4. Easter Egg #2: "67" marimba double-tap (A4 -> C5, 110ms) at ~5.82s
    tap67 = synth_67_double_tap(rng)
    _add_stereo(hero_buf, tap67, int(round(t_67 * SR)), pan=0.0, gain=0.80)

    # 5. Easter Egg #3: Silky buzz-free air sweep + crystalline ping at ~11.25s
    nm_t = float(near_miss["time_sec"]) + PRELAUNCH_SEC
    nm_pan = max(-0.45, min(0.45, float(near_miss["x"]) / max(r_escape, 1.0) * 0.5))
    whoosh_ping, peak_off = synth_nearmiss_whoosh_ping(rng)
    _add_stereo(hero_buf, whoosh_ping, int(round(nm_t * SR)) - peak_off, pan=nm_pan, gain=0.76)

    # 6. Final survivor resolution: warm D-minor9 pad swell + triumphant chime at 12.80s -> 15.20s
    finale_stereo = synth_finale_pad_and_chime(dur_total, WINNER_REVEAL_VID_SEC, rng)

    melodic_wet = apply_light_shimmer_reverb(plucks_buf + hero_buf * 0.72, wet=0.21)
    sfx_mix = melodic_wet + hero_buf * 0.28 + thumps_buf + finale_stereo

    # Smooth replay-loop fade-out over the final 0.30s
    fo_n = int(round(0.30 * SR))
    fade_curve = 0.5 * (1.0 + np.cos(math.pi * np.linspace(0.0, 1.0, fo_n)))
    sfx_mix[-fo_n:] *= fade_curve[:, None]

    # Cosmic 120 BPM bass pulse bed starting on launch (1.70s)
    bass_bed = synth_cosmic_bass_bed(dur_total, PRELAUNCH_SEC, WINNER_REVEAL_VID_SEC)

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

    bass_stats = scale_wav_to_lufs(raw_bass_wav, bass_24_wav, target_lufs=-24.0, limit_db=-1.5)
    scale_wav_to_lufs(raw_sfx_wav, sfx_norm_wav, target_lufs=-15.5, limit_db=-1.0)
    ig_stats = scale_wav_to_lufs(raw_sfx_wav, mix_ig_wav, target_lufs=-16.5, limit_db=-1.0)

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

    full_stats = scale_wav_to_lufs(mix_full_raw_wav, mix_full_wav, target_lufs=-14.5, limit_db=-1.0)

    for tmp in (raw_sfx_wav, raw_bass_wav, bass_24_wav, sfx_norm_wav, mix_full_raw_wav):
        tmp.unlink(missing_ok=True)

    if full_stats["max_volume_db"] > -0.5 or ig_stats["max_volume_db"] > -0.5:
        raise RuntimeError(f"Audio clipping detected! full={full_stats}, ig={ig_stats}")

    report = {
        "duration_sec": dur_total,
        "prelaunch_sec": PRELAUNCH_SEC,
        "countdown_ticks_sec": [t for t, _ in COUNTDOWN_TICKS],
        "team_wipeout_thumps": [{"team": nm, "time_sec": round(tw, 3)} for tw, _, nm in team_wipeouts],
        "near_miss_vid_sec": round(nm_t, 3),
        "winner_reveal_vid_sec": WINNER_REVEAL_VID_SEC,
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
