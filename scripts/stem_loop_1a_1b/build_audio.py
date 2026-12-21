#!/usr/bin/env python3
"""Sound design & mastering pipeline for 'Problem 1a vs. Problem 1b' (7.50s seamless loop).

Synthesizes a studio-clean 7.50s stereo 44.1 kHz WAV (`mix_full.wav`) using
NumPy + SciPy DSP and masters it via two-pass FFmpeg EBU R128 loudnorm + true-peak
limiter to -14.0 LUFS / <= -1.0 dB peak:

  * 0.00s - 2.65s : Warm felt-piano arpeggio (Cmaj9) + lush airy maj7 stereo pad
                    with diffuse convolution reverb (gentle textbook serenity).
  * 2.65s - 2.80s : Crisp 150ms reverse breath / filtered noise & harmonic swell.
  * 2.80s - 7.35s : Hard cinematic sub-bass impact drop (65 Hz -> 32.7 Hz C1 +
                    crisp transient click) into a driving 136 BPM eighth-note
                    distorted Reese-bass & filtered hi-hat pulse (C Phrygian dark).
  * 7.35s - 7.50s : Clean cutoff with a 150ms dark decay tail fading smoothly to
                    zero at 7.50s for click-free Instagram auto-looping.

Verifies output via `ffmpeg -af volumedetect` and asserts:
  - -17.0 dB <= mean_volume <= -12.0 dB
  - max_volume <= -1.0 dB
"""

from __future__ import annotations

import argparse
import json
import math
import re
import subprocess
import sys
import wave
from pathlib import Path

import numpy as np
from scipy import signal

SCRIPT_DIR = Path(__file__).resolve().parent

SAMPLE_RATE = 44100
DURATION_SEC = 7.50
N_SAMPLES = int(round(DURATION_SEC * SAMPLE_RATE))

# Choreography boundaries (seconds)
T_CALM_END = 2.65
T_DROP = 2.80
T_CHAOS_CUT = 7.35
BPM = 136.0


def midi_to_hz(midi: float) -> float:
    return 440.0 * (2.0 ** ((midi - 69.0) / 12.0))


def _butter_lowpass(audio: np.ndarray, cutoff_hz: float, order: int = 4) -> np.ndarray:
    nyq = SAMPLE_RATE * 0.5
    wn = min(max(cutoff_hz / nyq, 1e-4), 0.99)
    sos = signal.butter(order, wn, btype="low", output="sos")
    return signal.sosfilt(sos, audio, axis=-1)


def _butter_highpass(audio: np.ndarray, cutoff_hz: float, order: int = 3) -> np.ndarray:
    nyq = SAMPLE_RATE * 0.5
    wn = min(max(cutoff_hz / nyq, 1e-4), 0.99)
    sos = signal.butter(order, wn, btype="high", output="sos")
    return signal.sosfilt(sos, audio, axis=-1)


def _butter_bandpass(audio: np.ndarray, lo_hz: float, hi_hz: float, order: int = 3) -> np.ndarray:
    nyq = SAMPLE_RATE * 0.5
    w_lo = min(max(lo_hz / nyq, 1e-4), 0.98)
    w_hi = min(max(hi_hz / nyq, w_lo + 1e-4), 0.99)
    sos = signal.butter(order, [w_lo, w_hi], btype="band", output="sos")
    return signal.sosfilt(sos, audio, axis=-1)


def _synth_felt_piano_note(
    freq: float,
    dur: float,
    velocity: float,
    rng: np.random.Generator,
    pan: float = 0.0,
) -> np.ndarray:
    """Warm physical/modal felt-piano voice with string inharmonicity & soft hammer thump."""
    n = int(round(dur * SAMPLE_RATE))
    if n <= 0:
        return np.zeros((2, 0), dtype=np.float64)

    t = np.arange(n, dtype=np.float64) / SAMPLE_RATE

    # Soft felt hammer attack (14ms rounded rise)
    atk_s = 0.014
    atk = np.clip(t / atk_s, 0.0, 1.0)
    atk = 0.5 - 0.5 * np.cos(math.pi * atk)

    # Felt piano harmonic profile: warm fundamental, gently rolled-off upper partials
    # Slight string inharmonicity B ~ 2.2e-4
    inharm_b = 0.00022
    harm_amps = [1.0, 0.52, 0.24, 0.11, 0.048, 0.020, 0.008]
    # Natural two-stage piano decay (faster upper partials, longer warm fundamental)
    base_decay = 1.85 if freq < 350 else (1.35 if freq < 600 else 1.05)

    left = np.zeros(n, dtype=np.float64)
    right = np.zeros(n, dtype=np.float64)

    for k, amp in enumerate(harm_amps, start=1):
        fk = freq * k * math.sqrt(1.0 + inharm_b * (k * k))
        if fk >= SAMPLE_RATE * 0.42:
            break
        # Unison string detune between L/R for lush acoustic shimmer
        detune = 0.14 * (1.0 + 0.25 * k)
        tau = base_decay / (k ** 1.38)
        env = atk * (0.72 * np.exp(-t / tau) + 0.28 * np.exp(-t / (tau * 2.4)))
        phase0 = rng.uniform(0.0, 2.0 * math.pi)
        w_l = 2.0 * math.pi * (fk - detune * 0.5) * t + phase0
        w_r = 2.0 * math.pi * (fk + detune * 0.5) * t + phase0 + 0.12
        left += amp * env * np.sin(w_l)
        right += amp * env * np.sin(w_r)

    # Soft intimate felt-hammer key thump (band-limited 140-480 Hz, 22ms decay)
    noise = rng.standard_normal(n)
    thump = _butter_bandpass(noise, 140.0, 480.0, order=2)
    thump *= np.exp(-t / 0.018) * np.clip(t / 0.003, 0.0, 1.0) * 0.065
    left += thump
    right += thump * 0.92

    # Gentle release fade at buffer tail
    rel_n = min(int(0.06 * SAMPLE_RATE), n)
    if rel_n > 0:
        fade = np.linspace(1.0, 0.0, rel_n)
        left[-rel_n:] *= fade
        right[-rel_n:] *= fade

    # Equal-power stereo pan (-1..+1)
    angle = (np.clip(pan, -1.0, 1.0) + 1.0) * (math.pi * 0.25)
    g_l = math.cos(angle) * velocity
    g_r = math.sin(angle) * velocity
    return np.vstack([left * g_l, right * g_r])


def _make_stereo_reverb_ir(decay_sec: float, predelay_sec: float, seed: int, lp_hz: float = 3400.0) -> np.ndarray:
    """Create a smooth, lush stereo diffuse impulse response."""
    rng = np.random.default_rng(seed)
    n_ir = int(round((decay_sec + predelay_sec + 0.15) * SAMPLE_RATE))
    n_pre = int(round(predelay_sec * SAMPLE_RATE))
    t = np.arange(n_ir, dtype=np.float64) / SAMPLE_RATE

    ir = np.zeros((2, n_ir), dtype=np.float64)
    for ch in range(2):
        raw = rng.standard_normal(n_ir - n_pre)
        t_tail = np.arange(n_ir - n_pre, dtype=np.float64) / SAMPLE_RATE
        # Smooth attack into dense diffuse tail (avoids metallic comb resonances)
        onset = np.clip(t_tail / 0.028, 0.0, 1.0)
        env = onset * np.exp(-t_tail / (decay_sec * 0.34))
        tail = raw * env
        # Warm low-pass damping + subtle gentle air
        tail_lp = _butter_lowpass(tail, lp_hz, order=2)
        tail_warm = _butter_lowpass(tail, lp_hz * 0.42, order=2)
        ir[ch, n_pre:] = 0.55 * tail_lp + 0.45 * tail_warm

    # Normalize IR energy cleanly
    norm = np.sqrt(np.mean(np.sum(ir ** 2, axis=1))) + 1e-12
    ir /= norm
    return ir


def _convolve_stereo(audio: np.ndarray, ir: np.ndarray) -> np.ndarray:
    n = audio.shape[1]
    out = np.zeros_like(audio)
    for ch in range(2):
        conv = signal.fftconvolve(audio[ch], ir[ch], mode="full")
        out[ch] = conv[:n]
    return out


def build_serene_section(rng: np.random.Generator) -> np.ndarray:
    """Phase A (0.00s - 2.65s): Warm felt-piano arpeggio + airy Cmaj9 ambient pad."""
    piano = np.zeros((2, N_SAMPLES), dtype=np.float64)

    # Expressive Cmaj9 felt-piano arpeggio (luminous, textbook serenity)
    # (start_sec, midi_note, duration_sec, velocity, pan)
    notes = [
        (0.015, 48, 2.55, 0.44, -0.22),  # C3 warm root
        (0.030, 64, 2.15, 0.36, -0.05),  # E4 tender third
        (0.320, 67, 1.95, 0.34,  0.08),  # G4 fifth
        (0.620, 71, 1.85, 0.38,  0.18),  # B4 major 7th shimmer
        (0.950, 74, 1.65, 0.35,  0.26),  # D5 airy 9th
        (1.280, 55, 1.45, 0.32, -0.18),  # G3 soft bass answer
        (1.310, 76, 1.40, 0.33,  0.22),  # E5 upper peak
        (1.660, 71, 1.15, 0.30,  0.10),  # B4 gentle descent
        (1.990, 74, 0.90, 0.31,  0.16),  # D5 calm hover
        (2.310, 79, 0.65, 0.25,  0.24),  # G5 delicate suspension
    ]

    for st_s, midi, dur_s, vel, pan in notes:
        i0 = int(round(st_s * SAMPLE_RATE))
        note_buf = _synth_felt_piano_note(midi_to_hz(midi), dur_s, vel, rng, pan=pan)
        i1 = min(N_SAMPLES, i0 + note_buf.shape[1])
        piano[:, i0:i1] += note_buf[:, : i1 - i0]

    # Warm felt-piano low-pass polish
    piano = _butter_lowpass(piano, 2600.0, order=3)

    # Airy Major-7th Sine/Triangle Pad (C3, G3, B3, E4, D5)
    pad = np.zeros((2, N_SAMPLES), dtype=np.float64)
    t = np.arange(N_SAMPLES, dtype=np.float64) / SAMPLE_RATE
    pad_notes = [
        (48, 0.24, -0.20),  # C3
        (55, 0.20,  0.18),  # G3
        (59, 0.17, -0.14),  # B3
        (64, 0.15,  0.22),  # E4
        (74, 0.08, -0.10),  # D5 shimmer
    ]

    # Smooth pad envelope: gentle 45ms onset (click-free loop), breathing swell, cut at 2.65s
    pad_env = np.clip(t / 0.045, 0.0, 1.0)
    pad_env = 0.5 - 0.5 * np.cos(math.pi * pad_env)
    # Gentle musical breathing motion
    pad_env *= 0.88 + 0.12 * np.sin(2.0 * math.pi * 0.42 * t - 0.5)

    for midi, amp, pan in pad_notes:
        f0 = midi_to_hz(midi)
        angle = (pan + 1.0) * (math.pi * 0.25)
        # 3-voice lush detuned sine + soft filtered triangle blend
        sig_l = np.zeros(N_SAMPLES, dtype=np.float64)
        sig_r = np.zeros(N_SAMPLES, dtype=np.float64)
        for det, w_l, w_r in [(-0.24, 0.8, 0.4), (0.0, 0.7, 0.7), (0.27, 0.4, 0.8)]:
            ph0 = rng.uniform(0.0, 2.0 * math.pi)
            ph = 2.0 * math.pi * (f0 + det) * t + ph0
            sine = np.sin(ph)
            # Soft band-limited triangle (first 3 odd harmonics)
            tri = (8.0 / (math.pi ** 2)) * (
                np.sin(ph) - (1.0 / 9.0) * np.sin(3.0 * ph) + (1.0 / 25.0) * np.sin(5.0 * ph)
            )
            voice = 0.72 * sine + 0.28 * tri
            sig_l += voice * w_l
            sig_r += voice * w_r
        pad[0] += amp * math.cos(angle) * sig_l * 0.48
        pad[1] += amp * math.sin(angle) * sig_r * 0.48

    pad *= pad_env
    pad = _butter_lowpass(pad, 1550.0, order=3)

    # Lush stereo reverb tail on calm section
    dry = piano * 0.92 + pad * 0.72
    ir_calm = _make_stereo_reverb_ir(decay_sec=1.55, predelay_sec=0.018, seed=101, lp_hz=2800.0)
    wet = _convolve_stereo(dry, ir_calm)
    calm = dry * 0.72 + wet * 0.42

    # Clean theatrical gate right at T_CALM_END (2.65s) with 22ms smooth cosine taper
    gate = np.ones(N_SAMPLES, dtype=np.float64)
    g0 = int(round((T_CALM_END - 0.022) * SAMPLE_RATE))
    g1 = int(round(T_CALM_END * SAMPLE_RATE))
    gate[g0:g1] = 0.5 + 0.5 * np.cos(math.pi * np.linspace(0.0, 1.0, g1 - g0))
    gate[g1:] = 0.0
    calm *= gate

    # Gentle high-pass to keep sub clean
    calm = _butter_highpass(calm, 42.0, order=2)
    return calm


def build_reverse_swell(rng: np.random.Generator) -> np.ndarray:
    """2.65s - 2.80s: Crisp 150ms reverse breath / suck-in right before the drop."""
    out = np.zeros((2, N_SAMPLES), dtype=np.float64)
    i0 = int(round(T_CALM_END * SAMPLE_RATE))
    i1 = int(round(T_DROP * SAMPLE_RATE))
    n = i1 - i0
    if n <= 0:
        return out

    u = np.linspace(0.0, 1.0, n)  # 0 at 2.65s -> 1 at 2.80s

    # 1. Reverse airy breath (stereo pink-ish filtered noise with rising brightness)
    noise_l = rng.standard_normal(n)
    noise_r = rng.standard_normal(n)
    low_band = np.vstack([_butter_bandpass(noise_l, 320, 1400, 2), _butter_bandpass(noise_r, 320, 1400, 2)])
    hi_band = np.vstack([_butter_bandpass(noise_l, 1600, 7200, 2), _butter_bandpass(noise_r, 1600, 7200, 2)])

    breath_env = (u ** 2.6)
    hi_mix = (u ** 3.8)
    breath = low_band * (breath_env * 0.55) + hi_band * (hi_mix * 0.85)

    # 2. Reverse resonant pitch suck-in (95 Hz -> 261.6 Hz C4 + octave 523.2 Hz)
    t_local = np.arange(n, dtype=np.float64) / SAMPLE_RATE
    f_sweep = 95.0 * ((261.63 / 95.0) ** (u ** 1.4))
    phase = 2.0 * math.pi * np.cumsum(f_sweep) / SAMPLE_RATE
    tone_l = np.sin(phase) + 0.45 * np.sin(2.0 * phase + 0.2)
    tone_r = np.sin(phase * 1.003 + 0.15) + 0.45 * np.sin(2.0 * phase * 1.003 + 0.35)
    tone = np.vstack([tone_l, tone_r]) * (u ** 3.0) * 0.24

    swell = breath * 0.48 + tone
    # Tiny 6ms entrance fade + razor-crisp 4ms micro-cut into 2.800s so transient slams clean
    n_in = min(int(0.006 * SAMPLE_RATE), n)
    n_out = min(int(0.004 * SAMPLE_RATE), n)
    swell[:, :n_in] *= np.linspace(0.0, 1.0, n_in)
    swell[:, -n_out:] *= np.linspace(1.0, 0.0, n_out)

    out[:, i0:i1] = swell
    return out


def _bandlimited_saw(phase: np.ndarray, freq_inst: np.ndarray, max_harm: int = 22) -> np.ndarray:
    """Clean band-limited additive sawtooth (zero harsh digital aliasing)."""
    acc = np.zeros_like(phase)
    nyq_limit = SAMPLE_RATE * 0.42
    f_max = float(np.max(freq_inst))
    top_k = min(max_harm, max(1, int(nyq_limit / max(f_max, 1.0))))
    for k in range(1, top_k + 1):
        # Lanczos sigma smoothing factor for clean analog rolloff
        sigma = math.sin(math.pi * k / (top_k + 1)) / (math.pi * k / (top_k + 1))
        acc += (sigma / k) * np.sin(k * phase)
    return acc * (2.0 / math.pi)


def _time_varying_onepole_lp(x: np.ndarray, cutoff_hz: np.ndarray) -> np.ndarray:
    """Smooth two-stage cascaded time-varying low-pass filter (12 dB/oct) for dynamic Reese pumping."""
    # Vectorized block-wise approximation (64-sample blocks ~ 1.45ms, completely zipper-free)
    n = x.shape[-1]
    blk = 64
    out = np.empty_like(x)
    if x.ndim == 1:
        y1 = 0.0
        y2 = 0.0
        for s in range(0, n, blk):
            e = min(n, s + blk)
            fc = float(np.mean(cutoff_hz[s:e]))
            alpha = 1.0 - math.exp(-2.0 * math.pi * fc / SAMPLE_RATE)
            b = [alpha]
            a = [1.0, -(1.0 - alpha)]
            seg1, zf1 = signal.lfilter(b, a, x[s:e], zi=[y1 * (1.0 - alpha)])
            y1 = float(seg1[-1])
            seg2, zf2 = signal.lfilter(b, a, seg1, zi=[y2 * (1.0 - alpha)])
            y2 = float(seg2[-1])
            out[s:e] = seg2
        return out
    else:
        for ch in range(x.shape[0]):
            out[ch] = _time_varying_onepole_lp(x[ch], cutoff_hz)
        return out


def build_chaos_drop_section(rng: np.random.Generator) -> np.ndarray:
    """Phase B (2.80s - 7.35s) + 150ms tail (7.35s - 7.50s):
    Hard sub-bass impact drop + 136 BPM distorted Reese-bass pulse + punchy drums.
    """
    out = np.zeros((2, N_SAMPLES), dtype=np.float64)
    i_drop = int(round(T_DROP * SAMPLE_RATE))
    i_cut = int(round(T_CHAOS_CUT * SAMPLE_RATE))
    n_chaos = N_SAMPLES - i_drop
    t_c = np.arange(n_chaos, dtype=np.float64) / SAMPLE_RATE  # 0.00s at T_DROP (2.80s)
    cut_rel = T_CHAOS_CUT - T_DROP  # 4.55s

    # ------------------------------------------------------------------
    # 1. HARD SUB-BASS IMPACT DROP AT t_c = 0.00s (exactly 2.80s)
    #    65 Hz -> 32.7 Hz (C1) punch + crisp transient click + dark braam
    # ------------------------------------------------------------------
    # Fast initial attack punch (110 -> 65 Hz in 18ms) then deep sub dive (65 -> 32.7 Hz in 240ms)
    f_sub_drop = 32.703 + 32.703 * np.exp(-t_c / 0.115) + 52.0 * np.exp(-t_c / 0.011)
    ph_sub_drop = 2.0 * math.pi * np.cumsum(f_sub_drop) / SAMPLE_RATE
    sub_env = np.clip(t_c / 0.0025, 0.0, 1.0) * np.exp(-t_c / 0.72)
    # Warm harmonic saturation so impact hits hard on both headphones AND mobile speakers
    sub_drop_mono = np.tanh(1.65 * np.sin(ph_sub_drop) * sub_env) * 0.78

    # Razor-crisp transient click + mid-chest slam right at 2.800s
    raw_click = rng.standard_normal(n_chaos)
    click_hi = _butter_bandpass(raw_click, 1400.0, 6200.0, order=2) * np.exp(-t_c / 0.007) * 0.65
    click_mid = _butter_bandpass(raw_click, 160.0, 620.0, order=2) * np.exp(-t_c / 0.035) * 0.42
    # Stereo cinematic impact splash (dark filtered noise burst decaying over 0.65s)
    splash_l = _butter_bandpass(rng.standard_normal(n_chaos), 240.0, 3800.0, 2) * np.exp(-t_c / 0.26)
    splash_r = _butter_bandpass(rng.standard_normal(n_chaos), 240.0, 3800.0, 2) * np.exp(-t_c / 0.28)
    splash = np.vstack([splash_l, splash_r]) * 0.24

    # Dark cinematic braam chord at 2.80s (C2 + G2 + Db3 unison saws sweeping dark)
    braam = np.zeros((2, n_chaos), dtype=np.float64)
    braam_env = np.clip(t_c / 0.008, 0.0, 1.0) * np.exp(-t_c / 0.58)
    for midi, gain in [(36, 0.32), (43, 0.22), (49, 0.14), (48, 0.20)]:
        f0 = midi_to_hz(midi)
        for det, pan in [(-11.0, -0.6), (0.0, 0.0), (11.5, 0.6)]:
            fd = f0 * (2.0 ** (det / 1200.0))
            ph = 2.0 * math.pi * fd * t_c + rng.uniform(0, 2 * math.pi)
            s = _bandlimited_saw(ph, np.full(1, fd), max_harm=16)
            ang = (pan + 1.0) * (math.pi * 0.25)
            braam[0] += s * gain * math.cos(ang) * 0.36
            braam[1] += s * gain * math.sin(ang) * 0.36
    braam = np.tanh(braam * 1.9) * braam_env
    braam_fc = 340.0 + 2800.0 * np.exp(-t_c / 0.22)
    braam = _time_varying_onepole_lp(braam, braam_fc)

    # ------------------------------------------------------------------
    # 2. DRIVING 136 BPM EIGHTH-NOTE REESE-BASS PULSE (C Phrygian dark)
    # ------------------------------------------------------------------
    beat_sec = 60.0 / BPM          # 0.441176s (quarter note)
    eighth_sec = beat_sec * 0.5    # 0.220588s (eighth note)

    # Dark cinematic bass progression (in MIDI, played at octave 1+2):
    #   beats 0..4   (0.00..1.76s): C  (36)
    #   beats 4..6   (1.76..2.65s): Db (37) — menacing Phrygian tension
    #   beats 6..8   (2.65..3.53s): G  (31 -> 43) / Ab (32) -> G (31)
    #   beats 8..end (3.53..4.55s): C  (36) — driving return
    beats = t_c / beat_sec
    note_midi = np.full(n_chaos, 36.0, dtype=np.float64)
    note_midi[(beats >= 4.0) & (beats < 6.0)] = 37.0
    note_midi[(beats >= 6.0) & (beats < 7.0)] = 32.0
    note_midi[(beats >= 7.0) & (beats < 8.0)] = 31.0
    note_midi[beats >= 8.0] = 36.0

    # Smooth 18ms portamento glide between notes
    glide_alpha = 1.0 - math.exp(-1.0 / (0.018 * SAMPLE_RATE))
    midi_smooth = signal.lfilter([glide_alpha], [1.0, -(1.0 - glide_alpha)], note_midi, zi=[note_midi[0] * (1.0 - glide_alpha)])[0]
    f_bass = 440.0 * (2.0 ** ((midi_smooth - 69.0) / 12.0))  # ~49-69 Hz (octave 2)
    f_sub = f_bass * 0.5  # ~24.5-34.6 Hz? Keep sub in 32-55 Hz sweet spot!
    # Lift G1 (49Hz) & Ab1 (51.9Hz) sub properly: MIDI 36 -> 32.7Hz, 37 -> 34.6Hz, 32 -> 51.9Hz (keep octave), 31 -> 49.0Hz
    f_sub = np.where(midi_smooth >= 35.0, f_bass * 0.5, f_bass)

    # 5-voice wide detuned Reese bass (band-limited saws)
    reese = np.zeros((2, n_chaos), dtype=np.float64)
    voices = [
        (-16.0, -0.78, 0.24),
        (-7.0,  -0.36, 0.26),
        ( 0.0,   0.00, 0.30),
        ( 7.5,   0.38, 0.26),
        (16.5,   0.80, 0.24),
    ]
    for cents, pan, amp in voices:
        ratio = 2.0 ** (cents / 1200.0)
        f_v = f_bass * ratio
        ph_v = 2.0 * math.pi * np.cumsum(f_v) / SAMPLE_RATE + rng.uniform(0.0, 2.0 * math.pi)
        saw_v = _bandlimited_saw(ph_v, f_v, max_harm=20)
        ang = (pan + 1.0) * (math.pi * 0.25)
        reese[0] += saw_v * amp * math.cos(ang)
        reese[1] += saw_v * amp * math.sin(ang)

    # Add gritty distorted upper-harmonic octave layer (one octave up, softly saturated)
    ph_oct = 2.0 * math.pi * np.cumsum(f_bass * 2.004) / SAMPLE_RATE
    grit_saw = _bandlimited_saw(ph_oct, f_bass * 2.0, max_harm=14)
    reese[0] += grit_saw * 0.16
    reese[1] += grit_saw * 0.14

    # Warm asymmetric tube/overdrive saturation
    reese = np.tanh(reese * 2.35 + 0.12) - np.tanh(0.12)
    reese = _butter_highpass(reese, 72.0, order=2)  # Leave pure sub to clean mono sub layer

    # 136 BPM Eighth-note rhythmic pulse envelope + filter modulation
    eighth_pos = (t_c % eighth_sec) / eighth_sec  # 0..1 per eighth note
    beat_pos = (t_c % beat_sec) / beat_sec        # 0..1 per quarter note
    # Punchy eighth-note groove: quick 6ms attack, curved pumping decay
    pulse_amp = np.clip(eighth_pos / 0.04, 0.0, 1.0) * (0.42 + 0.58 * np.exp(-eighth_pos * 2.6))
    # Subtle sidechain ducking on quarter-note kicks (makes mix breathe & hit harder!)
    sidechain = 0.52 + 0.48 * np.clip((beat_pos - 0.02) / 0.22, 0.0, 1.0)
    # Slow dramatic opening across Phase B as equations cascade
    progression_lift = 0.85 + 0.25 * np.clip(t_c / 3.2, 0.0, 1.0)

    # Dynamic low-pass cutoff pumping on eighth notes (300 Hz -> 2100 Hz)
    reese_fc = (310.0 + 1650.0 * (np.exp(-eighth_pos * 3.4) * progression_lift))
    reese = _time_varying_onepole_lp(reese, reese_fc)
    reese *= (pulse_amp * sidechain * 0.62)

    # Tight mono sub-sine locked under Reese (32.7 Hz - 52 Hz)
    ph_sub = 2.0 * math.pi * np.cumsum(f_sub) / SAMPLE_RATE
    sub_pulse = np.tanh(1.35 * np.sin(ph_sub)) * (0.58 + 0.42 * pulse_amp) * sidechain * 0.46

    # ------------------------------------------------------------------
    # 3. PUNCHY KICK + FILTERED 16TH/8TH HI-HAT GROOVE (136 BPM)
    # ------------------------------------------------------------------
    drums = np.zeros((2, n_chaos), dtype=np.float64)

    # Kick on every quarter note (starting at beat 0 = 2.80s, up to T_CHAOS_CUT)
    n_beats = int(math.floor(cut_rel / beat_sec)) + 1
    for b in range(n_beats):
        tb = b * beat_sec
        if tb >= cut_rel - 0.04:
            break
        ks = int(round(tb * SAMPLE_RATE))
        kdur = int(round(0.24 * SAMPLE_RATE))
        ke = min(n_chaos, ks + kdur)
        kn = ke - ks
        tk = np.arange(kn, dtype=np.float64) / SAMPLE_RATE
        # Punchy modern cinema-electronic kick (145 Hz -> 42 Hz)
        fk = 42.0 + 108.0 * np.exp(-tk / 0.024)
        phk = 2.0 * math.pi * np.cumsum(fk) / SAMPLE_RATE
        # Slightly softer on beat 0 since the giant sub impact is already there
        k_vel = 0.55 if b == 0 else (0.76 if b % 2 == 0 else 0.68)
        k_body = np.tanh(1.5 * np.sin(phk) * np.clip(tk / 0.002, 0.0, 1.0) * np.exp(-tk / 0.095))
        k_click = _butter_bandpass(rng.standard_normal(kn), 1800.0, 5200.0, 2) * np.exp(-tk / 0.005) * 0.30
        kick_sig = (k_body + k_click) * k_vel
        drums[0, ks:ke] += kick_sig
        drums[1, ks:ke] += kick_sig

    # Crisp snare/clap industrial hit on backbeats (beats 1, 3, 5, 7, 9)
    for b in range(1, n_beats, 2):
        tb = b * beat_sec
        if tb >= cut_rel - 0.05:
            break
        ss = int(round(tb * SAMPLE_RATE))
        sdur = int(round(0.18 * SAMPLE_RATE))
        se = min(n_chaos, ss + sdur)
        sn = se - ss
        ts = np.arange(sn, dtype=np.float64) / SAMPLE_RATE
        # Tight body + stereo crispy clap noise
        sn_body = np.sin(2.0 * math.pi * (185.0 * np.exp(-ts / 0.045) + 120.0) * ts) * np.exp(-ts / 0.045) * 0.25
        sn_l = _butter_bandpass(rng.standard_normal(sn), 900.0, 6800.0, 2) * np.exp(-ts / 0.068) * 0.34
        sn_r = _butter_bandpass(rng.standard_normal(sn), 950.0, 7000.0, 2) * np.exp(-ts / 0.072) * 0.34
        drums[0, ss:se] += sn_body + sn_l
        drums[1, ss:se] += sn_body + sn_r

    # Filtered crisp hi-hat energy (16th-note pulse with groove velocity)
    sixteenth_sec = beat_sec * 0.25
    n_sixteenths = int(math.floor(cut_rel / sixteenth_sec))
    for s_idx in range(n_sixteenths):
        ts0 = s_idx * sixteenth_sec
        if ts0 < 0.10 or ts0 >= cut_rel - 0.02:
            continue
        hs = int(round(ts0 * SAMPLE_RATE))
        # Accent offbeat 8th notes slightly longer/brighter
        is_off8 = (s_idx % 4 == 2)
        is_on8 = (s_idx % 2 == 0)
        hdur_s = 0.065 if is_off8 else (0.038 if is_on8 else 0.024)
        h_vel = 0.22 if is_off8 else (0.14 if is_on8 else 0.085)
        hdur = int(round(hdur_s * SAMPLE_RATE))
        he = min(n_chaos, hs + hdur)
        hn = he - hs
        th = np.arange(hn, dtype=np.float64) / SAMPLE_RATE
        hat_noise_l = _butter_bandpass(rng.standard_normal(hn), 6200.0, 12800.0, 2)
        hat_noise_r = _butter_bandpass(rng.standard_normal(hn), 6400.0, 13200.0, 2)
        h_env = np.clip(th / 0.0015, 0.0, 1.0) * np.exp(-th / (hdur_s * 0.36))
        pan = -0.18 if (s_idx % 2 == 0) else 0.18
        ang = (pan + 1.0) * (math.pi * 0.25)
        drums[0, hs:he] += hat_noise_l * h_env * h_vel * math.cos(ang)
        drums[1, hs:he] += hat_noise_r * h_env * h_vel * math.sin(ang)

    # ------------------------------------------------------------------
    # 4. DARK ATMOSPHERIC HIGH-TENSION SYNTH LAYER (C minor / Phrygian)
    # ------------------------------------------------------------------
    dark_pad = np.zeros((2, n_chaos), dtype=np.float64)
    # Subtle dissonant cluster: C4 (60), Db4 (61, soft tension), G4 (67), Eb5 (75)
    for midi, amp, pan in [(60, 0.10, -0.45), (61, 0.055, 0.50), (67, 0.09, 0.35), (75, 0.05, -0.35)]:
        f0 = midi_to_hz(midi)
        ph = 2.0 * math.pi * f0 * t_c + rng.uniform(0, 2 * math.pi)
        wobble = 1.0 + 0.0025 * np.sin(2.0 * math.pi * 2.2 * t_c + pan)
        s = _bandlimited_saw(ph * wobble, np.full(1, f0), max_harm=8)
        ang = (pan + 1.0) * (math.pi * 0.25)
        dark_pad[0] += s * amp * math.cos(ang)
        dark_pad[1] += s * amp * math.sin(ang)
    dark_pad = _butter_lowpass(dark_pad, 1650.0, order=3)
    dark_pad *= np.clip(t_c / 0.25, 0.0, 1.0) * (0.75 + 0.25 * sidechain)

    # Combine active chaos instruments
    active = np.zeros((2, n_chaos), dtype=np.float64)
    active[0] = sub_drop_mono + click_hi + click_mid + sub_pulse
    active[1] = sub_drop_mono + click_hi + click_mid + sub_pulse
    active += splash + braam + reese + drums + dark_pad

    # Clean cutoff at T_CHAOS_CUT (7.35s -> rel 4.55s) with crisp 18ms taper
    n_cut = int(round(cut_rel * SAMPLE_RATE))
    n_taper = int(round(0.018 * SAMPLE_RATE))
    dry_gate = np.ones(n_chaos, dtype=np.float64)
    dry_gate[n_cut - n_taper : n_cut] = 0.5 + 0.5 * np.cos(math.pi * np.linspace(0.0, 1.0, n_taper))
    dry_gate[n_cut:] = 0.0
    active_gated = active * dry_gate

    # Short dark stadium reverb send (provides the natural 150ms decay tail 7.35s -> 7.50s!)
    send = (braam * 0.65 + splash * 0.8 + dark_pad * 0.85 + drums * 0.28 + reese * 0.22) * dry_gate
    ir_dark = _make_stereo_reverb_ir(decay_sec=0.85, predelay_sec=0.012, seed=202, lp_hz=2100.0)
    wet_dark = _convolve_stereo(send, ir_dark) * 0.34

    chaos_mix = active_gated + wet_dark

    # Smooth final tail fade over 7.35s - 7.50s ending cleanly at 0.000 for seamless loop reset!
    tail_len = n_chaos - n_cut
    if tail_len > 0:
        u_tail = np.linspace(0.0, 1.0, tail_len)
        # Natural decay down to 0 over the final 150ms
        tail_env = (1.0 - u_tail) ** 1.65
        chaos_mix[:, n_cut:] *= tail_env

    out[:, i_drop:] = chaos_mix
    return out


def _write_wav_24bit(path: Path, stereo: np.ndarray) -> None:
    """Write stereo float64 [-1, 1] array as clean 24-bit PCM WAV."""
    path.parent.mkdir(parents=True, exist_ok=True)
    clipped = np.clip(stereo, -0.999, 0.999)
    # Interleave L, R and pack 24-bit little-endian
    interleaved = np.empty(clipped.shape[1] * 2, dtype=np.float64)
    interleaved[0::2] = clipped[0]
    interleaved[1::2] = clipped[1]
    scaled = np.round(interleaved * 8388607.0).astype(np.int32)
    # Pack 3 LSB bytes of each int32
    raw_bytes = scaled.view(np.uint8).reshape(-1, 4)[:, :3].tobytes()
    with wave.open(str(path), "wb") as wf:
        wf.setnchannels(2)
        wf.setsampwidth(3)
        wf.setframerate(SAMPLE_RATE)
        wf.writeframes(raw_bytes)


def _volumedetect(wav_path: Path) -> tuple[float, float]:
    """Return (mean_volume_db, max_volume_db) from `ffmpeg -af volumedetect`."""
    p = subprocess.run(
        ["ffmpeg", "-hide_banner", "-i", str(wav_path), "-af", "volumedetect", "-f", "null", "-"],
        capture_output=True,
        text=True,
        check=True,
    )
    m_mean = re.search(r"mean_volume:\s*([-0-9.]+)\s*dB", p.stderr)
    m_max = re.search(r"max_volume:\s*([-0-9.]+)\s*dB", p.stderr)
    if not m_mean or not m_max:
        raise RuntimeError(f"Could not parse volumedetect output:\n{p.stderr}")
    return float(m_mean.group(1)), float(m_max.group(1))


def master_audio_ffmpeg(raw_wav: Path, out_wav: Path) -> tuple[float, float, dict[str, str]]:
    """Two-pass EBU R128 loudnorm (-14.0 LUFS, -1.0 dB TP) + safety true-peak limiter."""
    # Pass 1: measure integrated loudness & true peak
    p1 = subprocess.run(
        [
            "ffmpeg",
            "-hide_banner",
            "-i",
            str(raw_wav),
            "-af",
            "loudnorm=I=-14.0:TP=-1.2:LRA=9:print_format=json",
            "-f",
            "null",
            "-",
        ],
        capture_output=True,
        text=True,
        check=True,
    )
    m_json = re.search(r"\{\s*\"input_i\"[\s\S]*?\}", p1.stderr)
    if not m_json:
        raise RuntimeError(f"Failed to parse loudnorm pass-1 stats:\n{p1.stderr}")
    stats = json.loads(m_json.group(0))

    # Pass 2: linear loudness normalization preserving calm-vs-drop contrast + true-peak limiter
    # Trim strictly to 7.500s and ensure 15ms micro fade-in/out for click-free loop wrap
    af = (
        f"loudnorm=I=-14.0:TP=-1.2:LRA=9:"
        f"measured_I={stats['input_i']}:"
        f"measured_TP={stats['input_tp']}:"
        f"measured_LRA={stats['input_lra']}:"
        f"measured_thresh={stats['input_thresh']}:"
        f"offset={stats['target_offset']}:"
        f"linear=true:print_format=summary,"
        f"alimiter=limit=0.88:attack=2:release=45:level=disabled,"
        f"atrim=start=0:end={DURATION_SEC:.3f},"
        f"afade=t=in:st=0:d=0.012,"
        f"afade=t=out:st={DURATION_SEC - 0.025:.3f}:d=0.025"
    )
    subprocess.run(
        [
            "ffmpeg",
            "-y",
            "-hide_banner",
            "-i",
            str(raw_wav),
            "-af",
            af,
            "-ar",
            str(SAMPLE_RATE),
            "-ac",
            "2",
            "-c:a",
            "pcm_s16le",
            str(out_wav),
        ],
        capture_output=True,
        text=True,
        check=True,
    )
    mean_db, max_db = _volumedetect(out_wav)
    return mean_db, max_db, stats


def build_audio(out_dir: Path) -> Path:
    """Synthesize, master, and loudness-verify mix_full.wav (7.50s stereo 44.1 kHz)."""
    out_dir.mkdir(parents=True, exist_ok=True)
    raw_wav = out_dir / "mix_raw.wav"
    out_wav = out_dir / "mix_full.wav"

    rng = np.random.default_rng(20260401)
    print("[audio] Synthesizing Phase A serene felt-piano + Cmaj9 pad (0.00s - 2.65s)...")
    calm = build_serene_section(rng)
    print("[audio] Synthesizing 150ms reverse breath swell (2.65s - 2.80s)...")
    swell = build_reverse_swell(rng)
    print("[audio] Synthesizing Phase B sub-bass impact + 136 BPM Reese-bass drop (2.80s - 7.50s)...")
    chaos = build_chaos_drop_section(rng)

    # Balance calm serenity vs explosive drop (~7.5 dB dynamic lift on the drop!)
    mix = calm * 0.34 + swell * 0.90 + chaos * 0.96

    # Soft mastering bus glue before loudnorm (prevents raw clipping while keeping punch)
    peak_raw = float(np.max(np.abs(mix))) + 1e-12
    if peak_raw > 0.92:
        mix = mix * (0.92 / peak_raw)

    # Report pre-master section RMS contrast
    def _rms_db(buf: np.ndarray, t0: float, t1: float) -> float:
        a = int(round(t0 * SAMPLE_RATE))
        b = int(round(t1 * SAMPLE_RATE))
        rms = math.sqrt(float(np.mean(buf[:, a:b] ** 2)) + 1e-18)
        return 20.0 * math.log10(rms)

    calm_rms = _rms_db(mix, 0.05, 2.60)
    chaos_rms = _rms_db(mix, 2.80, 7.30)
    print(f"[audio] Dynamic contrast (pre-master RMS): Calm={calm_rms:.1f} dB, Drop={chaos_rms:.1f} dB (lift = +{chaos_rms - calm_rms:.1f} dB)")

    _write_wav_24bit(raw_wav, mix)
    mean_db, max_db, stats = master_audio_ffmpeg(raw_wav, out_wav)
    print(f"[audio] Mastered {out_wav} -> mean_volume={mean_db:.2f} dB, max_volume={max_db:.2f} dB (raw_I={stats['input_i']} LUFS)")

    # Mandatory loudness & peak gate
    if not (-17.0 <= mean_db <= -12.0):
        raise AssertionError(
            f"mix_full.wav mean_volume {mean_db:.2f} dB is outside required [-17.0, -12.0] dB range!"
        )
    if max_db > -1.0:
        raise AssertionError(
            f"mix_full.wav max_volume {max_db:.2f} dB exceeds required <= -1.0 dB ceiling!"
        )

    print("[audio] Loudness & peak gate PASSED.")
    return out_wav


def main() -> None:
    parser = argparse.ArgumentParser(description="Build 7.50s calm-piano-to-bass-drop audio track.")
    parser.add_argument("--out-dir", type=Path, default=SCRIPT_DIR / "_build", help="Output working directory")
    args = parser.parse_args()
    build_audio(args.out_dir)


if __name__ == "__main__":
    main()
