#!/usr/bin/env python3
"""Step 3: 48 kHz Stereo Audio Mastering, Subtle Python DSP Foley, and Auto-Ducked Music Pipeline
for the Voyager 1 / Carl Sagan & Ann Druyan short film.

Produces:
  - scripts/voyager_love_reel/_build/voice_master.wav     (-15.5 LUFS unified voice chain)
  - scripts/voyager_love_reel/_build/foley_bus.wav        (subtle DSP foley, strictly < -24 dB rel voice)
  - scripts/voyager_love_reel/_build/music_ducked.wav     (-14 dB under speech, +4 dB breath/hold swells)
  - scripts/voyager_love_reel/_build/mix_full.wav         (Voice + Foley + Ducked Music, ceiling -1.8 dBFS)
  - scripts/voyager_love_reel/_build/mix_ig_native.wav    (Voice + Foley ONLY, NO music, ceiling -1.8 dBFS)
  - scripts/voyager_love_reel/_build/audio_audit.json     (exact volumedetect & loudness audit)
"""

from __future__ import annotations

import json
import math
import re
import subprocess
from pathlib import Path
from typing import Any

import numpy as np
from scipy import signal as sp_sig
from scipy.io import wavfile

SCRIPT_DIR = Path(__file__).resolve().parent
REPO_ROOT = SCRIPT_DIR.parent.parent
RAW_DIR = SCRIPT_DIR / "raw"
BUILD_DIR = SCRIPT_DIR / "_build"
ALIGNMENT_JSON = SCRIPT_DIR / "alignment.json"

SAMPLE_RATE = 48000
VOICE_TARGET_LUFS = -15.5
MASTER_PEAK_CEILING_DB = -1.8  # Leaves safety margin for AAC-192k inter-sample peaks -> final MP4 <= -1.0 dB


def _run_ffmpeg(cmd: list[str]) -> subprocess.CompletedProcess[str]:
    joined = " ".join(cmd).lower()
    if "atempo" in joined or "asetrate" in joined:
        raise RuntimeError(f"FORBIDDEN speed/pitch filter in ffmpeg command: {joined}")
    proc = subprocess.run(cmd, capture_output=True, text=True)
    if proc.returncode != 0:
        raise RuntimeError(f"FFmpeg failed ({proc.returncode}): {' '.join(cmd)}\n{proc.stderr}")
    return proc


def _read_wav_f64(path: Path) -> tuple[np.ndarray, int]:
    sr, data = wavfile.read(str(path))
    if data.dtype in (np.float32, np.float64):
        arr = data.astype(np.float64)
    elif data.dtype == np.int16:
        arr = data.astype(np.float64) / 32768.0
    elif data.dtype == np.int32:
        arr = data.astype(np.float64) / 2147483648.0
    else:
        raise ValueError(f"Unsupported WAV dtype {data.dtype} in {path}")
    if arr.ndim == 1:
        arr = np.stack([arr, arr], axis=1)
    elif arr.shape[1] > 2:
        arr = arr[:, :2]
    return arr.copy(), int(sr)


def _write_wav_f32(path: Path, stereo: np.ndarray, sr: int = SAMPLE_RATE) -> None:
    arr = np.asarray(stereo, dtype=np.float32)
    if arr.ndim == 1:
        arr = np.stack([arr, arr], axis=1)
    wavfile.write(str(path), sr, arr)


def measure_volumedetect(path: Path) -> dict[str, float]:
    proc = _run_ffmpeg([
        "ffmpeg", "-hide_banner", "-vn", "-i", str(path),
        "-af", "volumedetect", "-f", "null", "-",
    ])
    mean_m = re.search(r"mean_volume:\s*(-?\d+(?:\.\d+)?)\s*dB", proc.stderr)
    max_m = re.search(r"max_volume:\s*(-?\d+(?:\.\d+)?)\s*dB", proc.stderr)
    if not mean_m or not max_m:
        raise RuntimeError(f"Could not parse volumedetect for {path}:\n{proc.stderr}")
    return {
        "mean_volume_db": float(mean_m.group(1)),
        "max_volume_db": float(max_m.group(1)),
    }


def _two_pass_loudnorm(
    in_wav: Path,
    out_wav: Path,
    target_i: float,
    target_tp: float = -2.0,
    target_lra: float = 11.0,
    pre_filter: str = "",
) -> dict[str, Any]:
    base = [f for f in [pre_filter] if f]
    p1_af = ",".join(base + [f"loudnorm=I={target_i}:TP={target_tp}:LRA={target_lra}:print_format=json"])
    p1 = _run_ffmpeg([
        "ffmpeg", "-hide_banner", "-vn", "-i", str(in_wav),
        "-af", p1_af, "-f", "null", "-",
    ])
    matches = re.findall(r"\{[^{}]*\"input_i\"[^{}]*\}", p1.stderr, flags=re.S)
    if not matches:
        raise RuntimeError(f"loudnorm pass-1 JSON missing for {in_wav}:\n{p1.stderr}")
    stats = json.loads(matches[-1])

    ln2 = (
        f"loudnorm=I={target_i}:TP={target_tp}:LRA={target_lra}:"
        f"measured_I={stats['input_i']}:measured_TP={stats['input_tp']}:"
        f"measured_LRA={stats['input_lra']}:measured_thresh={stats['input_thresh']}:"
        f"offset={stats['target_offset']}:linear=true"
    )
    p2_af = ",".join(base + [ln2])
    _run_ffmpeg([
        "ffmpeg", "-y", "-hide_banner", "-vn", "-i", str(in_wav),
        "-af", p2_af,
        "-ar", str(SAMPLE_RATE), "-ac", "2", "-c:a", "pcm_f32le",
        str(out_wav),
    ])
    return stats


def _peak_normalize_db(stereo: np.ndarray, target_db: float) -> np.ndarray:
    peak = float(np.max(np.abs(stereo)))
    if peak <= 1e-12:
        return stereo
    return stereo * ((10.0 ** (target_db / 20.0)) / peak)


def _place_stereo(bus: np.ndarray, clip: np.ndarray, start_sec: float) -> None:
    i0 = int(round(start_sec * SAMPLE_RATE))
    if i0 >= len(bus) or i0 + len(clip) <= 0:
        return
    c0 = max(0, -i0)
    b0 = max(0, i0)
    n = min(len(clip) - c0, len(bus) - b0)
    if n > 0:
        bus[b0 : b0 + n] += clip[c0 : c0 + n]


def _soft_limit_stereo(stereo: np.ndarray, ceiling_db: float = MASTER_PEAK_CEILING_DB) -> np.ndarray:
    """Transparent lookahead peak limiter + smooth soft-knee ceiling."""
    ceil_lin = 10.0 ** (ceiling_db / 20.0)
    peak_env = np.max(np.abs(stereo), axis=1)
    # 5ms peak-hold smoothing
    win = max(1, int(round(0.005 * SAMPLE_RATE)))
    # Fast vectorized local max via strided or rolling max using scipy maximum_filter1d-free approach:
    # Smooth slightly with short moving average after hard ratio calc
    gain = np.ones_like(peak_env)
    over = peak_env > ceil_lin * 0.92
    if np.any(over):
        # Smooth soft knee above 92% of ceiling
        excess = peak_env[over] / (ceil_lin * 0.92)
        target_ratio = (0.92 + 0.08 * np.tanh((excess - 1.0) * 2.5)) / excess
        gain[over] = target_ratio
        # Smooth gain envelope to prevent harmonic distortion
        b, a = sp_sig.butter(2, 180.0 / (SAMPLE_RATE / 2.0), btype="low")
        gain = np.minimum(gain, sp_sig.filtfilt(b, a, gain))
        gain = np.clip(gain, 0.1, 1.0)
    out = stereo * gain[:, None]
    # Absolute safety ceiling
    mx = float(np.max(np.abs(out)))
    if mx > ceil_lin:
        out *= ceil_lin / mx
    return out


# =============================================================================
# 1. UNIFIED VOICE MASTERING CHAIN (48 kHz Stereo, -15.5 LUFS)
# =============================================================================

def master_voice(raw_stitched_wav: Path, out_voice_wav: Path) -> tuple[np.ndarray, dict[str, Any]]:
    """Apply HPF 80Hz, warm presence EQ, smooth 2.2:1 compression, split-band 6.5kHz de-esser,
    <= 3.5% warm room tail, and 2-pass linear loudnorm to -15.5 LUFS (exact sample length preserved).
    """
    arr, sr = _read_wav_f64(raw_stitched_wav)
    assert sr == SAMPLE_RATE
    n_orig = len(arr)
    mono = 0.5 * (arr[:, 0] + arr[:, 1])

    # A. Split-band dynamic de-esser centered around 6.5 kHz (5.2..8.2 kHz)
    b_sib, a_sib = sp_sig.butter(3, [5200.0 / (sr / 2.0), 8200.0 / (sr / 2.0)], btype="band")
    sib = sp_sig.filtfilt(b_sib, a_sib, mono)
    # 8ms RMS envelope of sibilance band
    sib_sq = sib * sib
    b_env, a_env = sp_sig.butter(1, 35.0 / (sr / 2.0), btype="low")
    sib_rms = np.sqrt(np.maximum(0.0, sp_sig.filtfilt(b_env, a_env, sib_sq)) + 1e-12)
    sib_db = 20.0 * np.log10(sib_rms + 1e-12)
    # Attenuate sharp sibilance spikes > -30 dBFS by up to 4.5 dB gently
    sib_over = np.maximum(0.0, sib_db - (-30.0))
    sib_atten_db = np.minimum(4.5, sib_over * 0.45)
    sib_gain = 10.0 ** (-sib_atten_db / 20.0)
    mono_deessed = mono - sib * (1.0 - sib_gain)

    # B. Tiny warm stereo early-reflection room tail (3.2% wet, low-passed < 2.6 kHz, never hollow/tinny!)
    rng = np.random.default_rng(19770603)
    ir_len = int(round(0.22 * sr))
    t_ir = np.arange(ir_len, dtype=np.float64) / sr
    decay = np.exp(-t_ir / 0.055)
    ir_l = rng.standard_normal(ir_len) * decay
    ir_r = rng.standard_normal(ir_len) * decay
    # Pre-delay 14ms so dry voice stays crystal clear
    pd = int(round(0.014 * sr))
    ir_l[:pd] = 0.0
    ir_r[:pd] = 0.0
    b_ir, a_ir = sp_sig.butter(2, 2500.0 / (sr / 2.0), btype="low")
    ir_l = sp_sig.lfilter(b_ir, a_ir, ir_l)
    ir_r = sp_sig.lfilter(b_ir, a_ir, ir_r)
    # Normalize IR energy to 1.0
    ir_l /= math.sqrt(float(np.sum(ir_l * ir_l)) + 1e-12)
    ir_r /= math.sqrt(float(np.sum(ir_r * ir_r)) + 1e-12)

    wet_l = sp_sig.fftconvolve(mono_deessed, ir_l, mode="full")[:n_orig]
    wet_r = sp_sig.fftconvolve(mono_deessed, ir_r, mode="full")[:n_orig]
    wet_mix = 0.032  # 3.2% wet (strictly <= 4%)
    pre_stereo = np.stack([
        mono_deessed + wet_mix * wet_l,
        mono_deessed + wet_mix * wet_r,
    ], axis=1)

    pre_wav = BUILD_DIR / "_voice_deessed_room.wav"
    _write_wav_f32(pre_wav, pre_stereo, SAMPLE_RATE)

    # C. FFmpeg HPF 80Hz + Warm Presence EQ + Light 2.2:1 Compression + Two-Pass Linear Loudnorm (-15.5 LUFS)
    pre_chain = (
        "highpass=f=80:poles=2,"
        "equalizer=f=220:t=q:w=1.1:g=1.3,"
        "equalizer=f=3100:t=q:w=1.2:g=1.5,"
        "equalizer=f=6500:t=q:w=2.2:g=-1.2,"
        "acompressor=threshold=-20dB:ratio=2.2:attack=15:release=120:knee=4:makeup=1.2"
    )
    ln_stats = _two_pass_loudnorm(
        pre_wav,
        out_voice_wav,
        target_i=VOICE_TARGET_LUFS,
        target_tp=-2.0,
        target_lra=11.0,
        pre_filter=pre_chain,
    )

    # Enforce exact sample count matching raw stitched voice (0.000 ms sync drift!)
    v_arr, v_sr = _read_wav_f64(out_voice_wav)
    assert v_sr == SAMPLE_RATE
    if len(v_arr) > n_orig:
        v_arr = v_arr[:n_orig]
    elif len(v_arr) < n_orig:
        pad = np.zeros((n_orig - len(v_arr), 2), dtype=np.float64)
        v_arr = np.vstack([v_arr, pad])
    _write_wav_f32(out_voice_wav, v_arr, SAMPLE_RATE)
    vd = measure_volumedetect(out_voice_wav)
    print(f"[voice] Mastered 48kHz stereo voice (-15.5 LUFS target) | mean={vd['mean_volume_db']:.1f} dB, max={vd['max_volume_db']:.1f} dB")
    return v_arr, {"loudnorm": ln_stats, "volumedetect": vd}


# =============================================================================
# 2. SUBTLE CUSTOM PYTHON DSP FOLEY (Strictly < -24 dB Relative to Voice!)
# =============================================================================

def _make_phone_click(sr: int = SAMPLE_RATE) -> np.ndarray:
    """Tiny soft vintage 1977 telephone relay click on Scene 2 entry."""
    dur = 0.045
    n = int(round(dur * sr))
    t = np.arange(n, dtype=np.float64) / sr
    rng = np.random.default_rng(19770601)
    imp = (
        np.sin(2.0 * math.pi * 1180.0 * t) * np.exp(-t / 0.0045)
        + 0.45 * np.sin(2.0 * math.pi * 2350.0 * t) * np.exp(-t / 0.0030)
        + 0.35 * rng.standard_normal(n) * np.exp(-t / 0.006)
    )
    b, a = sp_sig.butter(2, [450.0 / (sr / 2.0), 2600.0 / (sr / 2.0)], btype="band")
    y = sp_sig.lfilter(b, a, imp)
    env = (1.0 - np.exp(-t / 0.0015)) * np.exp(-t / 0.012)
    y *= env
    stereo = np.stack([y * 0.92, y * 1.0], axis=1)
    return _peak_normalize_db(stereo, -31.0)


def _make_analog_room_tone(dur: float, sr: int = SAMPLE_RATE) -> np.ndarray:
    """Whisper-faint warm analog night room tone during Scene 2 phone call."""
    n = max(100, int(round(dur * sr)))
    rng = np.random.default_rng(19770602)
    wn = rng.standard_normal(n)
    b, a = sp_sig.butter(2, [180.0 / (sr / 2.0), 1100.0 / (sr / 2.0)], btype="band")
    tone = sp_sig.filtfilt(b, a, wn)
    # Soft 0.4s fade in/out
    fn = min(int(round(0.40 * sr)), n // 3)
    env = np.ones(n, dtype=np.float64)
    env[:fn] = np.linspace(0.0, 1.0, fn)
    env[-fn:] = np.linspace(1.0, 0.0, fn)
    stereo = np.stack([tone * env, np.roll(tone, 37) * env], axis=1)
    return _peak_normalize_db(stereo, -44.0)


def _make_heartbeat_sequence(n_beats: int = 5, bpm: float = 60.0, sr: int = SAMPLE_RATE) -> np.ndarray:
    """Gentle low-passed warm lub-dub heartbeat (55-75 Hz, 60 BPM) for Scene 3."""
    period = 60.0 / bpm
    total_dur = n_beats * period + 0.5
    n = int(round(total_dur * sr))
    mono = np.zeros(n, dtype=np.float64)

    def _thump(f0: float, f1: float, d: float, amp: float) -> np.ndarray:
        nt = int(round(d * sr))
        tt = np.arange(nt, dtype=np.float64) / sr
        ft = f1 + (f0 - f1) * np.exp(-tt / 0.035)
        ph = 2.0 * math.pi * np.cumsum(ft / sr)
        env = (1.0 - np.exp(-tt / 0.012)) * np.exp(-tt / 0.055)
        return amp * np.sin(ph) * env

    lub = _thump(74.0, 54.0, 0.22, 1.0)
    dub = _thump(66.0, 50.0, 0.18, 0.68)

    # Smooth overall fade-in/out across the sequence
    weights = np.sin(np.pi * np.linspace(0.15, 0.85, n_beats)) ** 1.1
    for b_idx in range(n_beats):
        w = float(weights[b_idx])
        i_lub = int(round((b_idx * period) * sr))
        i_dub = int(round((b_idx * period + 0.25) * sr))
        if i_lub + len(lub) <= n:
            mono[i_lub : i_lub + len(lub)] += w * lub
        if i_dub + len(dub) <= n:
            mono[i_dub : i_dub + len(dub)] += w * dub

    b_lp, a_lp = sp_sig.butter(3, 120.0 / (sr / 2.0), btype="low")
    mono = sp_sig.filtfilt(b_lp, a_lp, mono)
    stereo = np.stack([mono, mono], axis=1)
    return _peak_normalize_db(stereo, -28.0)


def _make_compression_shimmer(dur: float, sr: int = SAMPLE_RATE) -> np.ndarray:
    """Ultra-subtle analog tape/data compression shimmer sweeping across 60:00 -> 01:00."""
    n = max(100, int(round(dur * sr)))
    t = np.arange(n, dtype=np.float64) / sr
    u = t / max(dur, 1e-6)
    # Gentle harmonic sweep 280 Hz -> 1240 Hz with warm octave overtone
    f_t = 280.0 * (4.4 ** (u ** 1.35))
    ph = 2.0 * math.pi * np.cumsum(f_t / sr)
    # Soft filtered tape breath
    rng = np.random.default_rng(19770905)
    air = rng.standard_normal(n)
    b_a, a_a = sp_sig.butter(2, [450.0 / (sr / 2.0), 1900.0 / (sr / 2.0)], btype="band")
    air = sp_sig.filtfilt(b_a, a_a, air) * 0.28

    env = (np.sin(math.pi * u) ** 1.35) * (0.45 + 0.55 * u)
    l_sig = (0.65 * np.sin(ph) + 0.22 * np.sin(2.0 * ph + 0.3) + air) * env
    r_sig = (0.65 * np.sin(ph + 0.35) + 0.22 * np.sin(2.0 * ph - 0.2) + np.roll(air, 60)) * env
    stereo = np.stack([l_sig, r_sig], axis=1)
    b_lp, a_lp = sp_sig.butter(2, 2600.0 / (sr / 2.0), btype="low")
    stereo[:, 0] = sp_sig.filtfilt(b_lp, a_lp, stereo[:, 0])
    stereo[:, 1] = sp_sig.filtfilt(b_lp, a_lp, stereo[:, 1])
    return _peak_normalize_db(stereo, -31.0)


def _make_lightday_radio_ping(sr: int = SAMPLE_RATE) -> np.ndarray:
    """Delicate deep-space radio harmonic ping on crossing 1.00 LIGHT-DAY."""
    dur = 1.85
    n = int(round(dur * sr))
    t = np.arange(n, dtype=np.float64) / sr
    attack = 1.0 - np.exp(-t / 0.025)
    body = (
        0.72 * np.sin(2.0 * math.pi * 528.0 * t) * np.exp(-t / 0.52)
        + 0.30 * np.sin(2.0 * math.pi * 792.0 * t) * np.exp(-t / 0.36)
        + 0.16 * np.sin(2.0 * math.pi * 1056.0 * t) * np.exp(-t / 0.24)
    ) * attack
    l_sig = body * (0.94 + 0.06 * np.sin(2.0 * math.pi * 1.4 * t))
    r_sig = body * (0.94 - 0.06 * np.sin(2.0 * math.pi * 1.4 * t))
    stereo = np.stack([l_sig, r_sig], axis=1)
    fn = int(round(0.05 * sr))
    stereo[-fn:] *= np.linspace(1.0, 0.0, fn)[:, None]
    return _peak_normalize_db(stereo, -29.5)


def _make_morse_whisper(max_dur: float, sr: int = SAMPLE_RATE) -> np.ndarray:
    """Quiet, delicate warm sine-filtered Morse whisper (680 Hz bandpass, soft attack/decay, -26 dB)
    tapping out 'PER ASPERA' (.--. . .-. / .- ... .--. . .-. .-) cleanly inside the 2.40s closing hold.
    """
    morse_seq = ".--. . .-. / .- ... .--. . .-. .-"
    # Calculate total dit units to fit cleanly inside (max_dur - 0.28s)
    units: list[tuple[bool, int]] = []
    tokens = morse_seq.split(" ")
    for ti, tok in enumerate(tokens):
        if tok == "/":
            units.append((False, 4))  # extra pause on top of letter gap -> word gap
            continue
        for ci, ch in enumerate(tok):
            units.append((True, 1 if ch == "." else 3))
            if ci + 1 < len(tok):
                units.append((False, 1))
        if ti + 1 < len(tokens) and tokens[ti + 1] != "/":
            units.append((False, 3))

    total_dits = sum(u for _, u in units)
    dit_sec = min(0.036, max(0.024, (max_dur - 0.30) / float(total_dits)))

    dur = total_dits * dit_sec + 0.16
    n = int(round(dur * sr))
    t = np.arange(n, dtype=np.float64) / sr
    env = np.zeros(n, dtype=np.float64)

    cur_sec = 0.04
    ramp = 0.007  # 7ms soft raised-cosine attack/decay -> zero clicks!
    for is_on, u_cnt in units:
        seg_dur = u_cnt * dit_sec
        if is_on:
            i0 = int(round(cur_sec * sr))
            i1 = min(n, int(round((cur_sec + seg_dur) * sr)))
            seg_n = i1 - i0
            if seg_n > 4:
                rn = min(int(round(ramp * sr)), seg_n // 3)
                e = np.ones(seg_n, dtype=np.float64)
                if rn > 1:
                    u_r = np.linspace(0.0, 1.0, rn)
                    rc = 0.5 * (1.0 - np.cos(math.pi * u_r))
                    e[:rn] = rc
                    e[-rn:] = rc[::-1]
                env[i0:i1] = np.maximum(env[i0:i1], e)
        cur_sec += seg_dur

    # Warm 680 Hz sine carrier with tiny organic drift and gentle bandpass filtering
    carrier = np.sin(2.0 * math.pi * 680.0 * t) + 0.08 * np.sin(2.0 * math.pi * 1360.0 * t)
    mono = carrier * env
    b_bp, a_bp = sp_sig.butter(2, [420.0 / (sr / 2.0), 1150.0 / (sr / 2.0)], btype="band")
    mono = sp_sig.filtfilt(b_bp, a_bp, mono)

    # Gentle stereo space
    stereo = np.stack([mono * 0.96, np.roll(mono, 18) * 0.96], axis=1)
    # Soft fade-out over the last 0.35s so it dissolves like a deep-space echo
    fo = min(int(round(0.35 * sr)), n // 3)
    stereo[-fo:] *= np.linspace(1.0, 0.0, fo)[:, None]
    return _peak_normalize_db(stereo, -26.5)


def build_foley_bus(cues: dict[str, float], n_total: int, out_wav: Path) -> tuple[np.ndarray, dict[str, Any]]:
    bus = np.zeros((n_total, 2), dtype=np.float64)
    events: list[dict[str, Any]] = []

    # 1. Scene 2: Vintage telephone click + faint analog room tone
    t_s2 = float(cues["scene2_start"])
    s2_dur = max(1.0, float(cues["scene3_start"]) - t_s2)
    _place_stereo(bus, _make_phone_click(SAMPLE_RATE), t_s2 + 0.08)
    _place_stereo(bus, _make_analog_room_tone(s2_dur, SAMPLE_RATE), t_s2)
    events.append({"name": "scene2_phone_click_and_room", "start_sec": round(t_s2, 3), "peak_db": -31.0})

    # 2. Scene 3: Warm low-passed heartbeat (60 BPM) beneath "thinking about what love feels like"
    t_hb = max(float(cues["scene3_start"]), float(cues["cue_love_bloom"]) - 0.35)
    hb_window = max(2.0, float(cues["scene4_start"]) - t_hb)
    n_beats = max(3, min(6, int(round(hb_window))))
    _place_stereo(bus, _make_heartbeat_sequence(n_beats=n_beats, bpm=60.0, sr=SAMPLE_RATE), t_hb)
    events.append({"name": "scene3_heartbeat_60bpm", "start_sec": round(t_hb, 3), "beats": n_beats, "peak_db": -28.0})

    # 3. Scene 4: Analog tape/data compression shimmer across 60:00 -> 01:00
    t_comp = float(cues["cue_compress_start"])
    comp_dur = max(1.6, float(cues["cue_gold_disk"]) - t_comp + 0.35)
    _place_stereo(bus, _make_compression_shimmer(comp_dur, SAMPLE_RATE), t_comp)
    events.append({"name": "scene4_compression_shimmer", "start_sec": round(t_comp, 3), "dur_sec": round(comp_dur, 3), "peak_db": -31.0})

    # 4. Scene 5b: Deep-space radio harmonic ping at 1.00 LIGHT-DAY
    t_ping = float(cues["cue_one_light_day"])
    _place_stereo(bus, _make_lightday_radio_ping(SAMPLE_RATE), t_ping)
    events.append({"name": "scene5b_lightday_radio_ping", "start_sec": round(t_ping, 3), "peak_db": -29.5})

    # 5. Scene 6: Delicate 680 Hz Morse whisper inside the 2.40s closing hold
    t_morse = float(cues["closing_card_start"]) + 0.08
    hold_rem = max(1.2, float(cues["total_duration"]) - t_morse - 0.12)
    _place_stereo(bus, _make_morse_whisper(hold_rem, SAMPLE_RATE), t_morse)
    events.append({"name": "scene6_morse_whisper_per_aspera", "start_sec": round(t_morse, 3), "peak_db": -26.5})

    # Safety clamp strictly <= -25.5 dBFS (guaranteeing > 24 dB below 0 dBFS / well under voice!)
    max_allowed = 10.0 ** (-25.5 / 20.0)
    pk = float(np.max(np.abs(bus)))
    if pk > max_allowed:
        bus *= max_allowed / pk

    _write_wav_f32(out_wav, bus, SAMPLE_RATE)
    vd = measure_volumedetect(out_wav)
    print(f"[foley] Synthesized {len(events)} subtle DSP foley cues | mean={vd['mean_volume_db']:.1f} dB, max={vd['max_volume_db']:.1f} dB")
    return bus, {"events": events, "volumedetect": vd}


# =============================================================================
# 3. MUSIC BED & SMOOTH AUTO-DUCKING (-14 dB UNDER SPEECH, +4 dB ON BREATHS/HOLD)
# =============================================================================

def _synthesize_fallback_music(n_total: int, sr: int = SAMPLE_RATE) -> np.ndarray:
    """Warm nocturnal solo piano + soft ambient pad in A-minor / Fmaj7 / Cmaj7 / Em7."""
    t = np.arange(n_total, dtype=np.float64) / sr
    total_dur = n_total / float(sr)
    left = np.zeros(n_total, dtype=np.float64)
    right = np.zeros(n_total, dtype=np.float64)
    bar_dur = 4.0
    chords = [
        (110.00, [220.00, 261.63, 329.63, 440.00, 523.25]),  # Am
        (87.31,  [174.61, 220.00, 261.63, 329.63, 440.00]),  # Fmaj7
        (130.81, [261.63, 329.63, 392.00, 493.88, 523.25]),  # Cmaj7
        (82.41,  [164.81, 196.00, 246.94, 293.66, 392.00]),  # Em7
    ]
    n_bars = int(math.ceil(total_dur / bar_dur))
    for b in range(n_bars):
        b0 = b * bar_dur
        bass, notes = chords[b % len(chords)]
        i0 = int(round(b0 * sr))
        i1 = min(n_total, int(round((b0 + bar_dur + 0.5) * sr)))
        if i1 > i0:
            tb = np.arange(i1 - i0, dtype=np.float64) / sr
            env = np.sin(math.pi * np.clip(tb / (bar_dur + 0.5), 0.0, 1.0)) ** 1.4
            pad = (0.52 * np.sin(2 * math.pi * bass * tb) + 0.24 * np.sin(2 * math.pi * notes[1] * tb)) * env * 0.28
            left[i0:i1] += pad
            right[i0:i1] += pad
        for s in range(4):
            nt0 = b0 + s * (bar_dur / 4.0)
            ni0 = int(round(nt0 * sr))
            ni1 = min(n_total, ni0 + int(round(2.4 * sr)))
            if ni1 <= ni0:
                continue
            tn = np.arange(ni1 - ni0, dtype=np.float64) / sr
            pf = notes[[0, 2, 3, 4][s]]
            env = (1.0 - np.exp(-tn / 0.010)) * np.exp(-tn / 0.95) * 0.22
            tone = (np.sin(2 * math.pi * pf * tn) + 0.25 * np.sin(4 * math.pi * pf * tn) * np.exp(-tn / 0.3)) * env
            left[ni0:ni1] += tone * (0.95 - 0.1 * s / 3.0)
            right[ni0:ni1] += tone * (0.85 + 0.1 * s / 3.0)
    stereo = np.stack([left, right], axis=1)
    b_lp, a_lp = sp_sig.butter(2, 2800.0 / (sr / 2.0), btype="low")
    stereo[:, 0] = sp_sig.filtfilt(b_lp, a_lp, stereo[:, 0])
    stereo[:, 1] = sp_sig.filtfilt(b_lp, a_lp, stereo[:, 1])
    return stereo


def build_ducked_music(
    alignment: dict[str, Any],
    n_total: int,
    out_wav: Path,
) -> tuple[np.ndarray, dict[str, Any]]:
    """Prepare 48 kHz stereo music bed from voyager_music.mp3 (or piano fallback),
    normalized to -15.5 LUFS reference, then dynamically ducked -14 dB beneath active speech
    and gently swelled +4 dB during the 0.65s / 0.75s breaths and 2.40s closing hold.
    """
    total_dur = n_total / float(SAMPLE_RATE)
    music_mp3 = RAW_DIR / "voyager_music.mp3"
    raw_cut = BUILD_DIR / "_music_cut_48k.wav"
    norm_wav = BUILD_DIR / "_music_ref_norm.wav"

    if music_mp3.exists():
        # Slice cleanly at 20.5s past the near-silent (-66..-21 dB) intro so Frame 0 has immediate warm bed!
        offset_sec = 20.50
        _run_ffmpeg([
            "ffmpeg", "-y", "-hide_banner", "-vn",
            "-ss", f"{offset_sec:.3f}",
            "-i", str(music_mp3),
            "-t", f"{total_dur + 0.25:.4f}",
            "-ar", str(SAMPLE_RATE), "-ac", "2", "-c:a", "pcm_f32le",
            str(raw_cut),
        ])
        source_desc = f"uploaded:{music_mp3.name} (offset={offset_sec:.2f}s past quiet intro)"
    else:
        synth = _synthesize_fallback_music(n_total, SAMPLE_RATE)
        _write_wav_f32(raw_cut, synth, SAMPLE_RATE)
        source_desc = "synthesized:am_fmaj7_cmaj7_em7_piano_pad"

    # Normalize music reference cleanly to match voice integrated loudness (-15.5 LUFS)
    # so applying -14.0 dB under speech and -10.0 dB (+4 dB swell) during breaths/hold is exact!
    _two_pass_loudnorm(raw_cut, norm_wav, target_i=VOICE_TARGET_LUFS, target_tp=-2.0, target_lra=11.0)
    m_arr, m_sr = _read_wav_f64(norm_wav)
    assert m_sr == SAMPLE_RATE
    if len(m_arr) >= n_total:
        m_arr = m_arr[:n_total]
    else:
        pad = np.zeros((n_total - len(m_arr), 2), dtype=np.float64)
        m_arr = np.vstack([m_arr, pad])

    # Build smooth speech-activity mask from exact word windows in alignment.json
    speech_active = np.zeros(n_total, dtype=np.float64)
    for w in alignment["words"]:
        # Include 90ms pre/post cushion around spoken words so intra-word breaths stay calm
        i0 = max(0, int(round((float(w["start"]) - 0.08) * SAMPLE_RATE)))
        i1 = min(n_total, int(round((float(w["end"]) + 0.12) * SAMPLE_RATE)))
        speech_active[i0:i1] = 1.0

    # Specifically ensure the 0.65s pause, 0.75s pause, and 2.40s closing hold trigger the +4 dB swell!
    cues = alignment["cues"]
    swell_windows = [
        (float(cues["pause1_start"]) + 0.08, float(cues["cue_bellevue_voice"]) - 0.10),
        (float(cues["pause2_start"]) + 0.08, float(cues["cue_carl_1996"]) - 0.10),
        (float(cues["voice_end"]) + 0.10, total_dur),
    ]
    for sw0, sw1 in swell_windows:
        if sw1 > sw0:
            i0 = max(0, int(round(sw0 * SAMPLE_RATE)))
            i1 = min(n_total, int(round(sw1 * SAMPLE_RATE)))
            speech_active[i0:i1] = 0.0

    # Smooth speech_active via zero-phase low-pass (~1.8 Hz -> ~250ms organic breathing transitions, zero pumping!)
    b_sm, a_sm = sp_sig.butter(2, 1.8 / (SAMPLE_RATE / 2.0), btype="low")
    speech_smooth = np.clip(sp_sig.filtfilt(b_sm, a_sm, speech_active), 0.0, 1.0)

    # Gain curve in dB:
    #   speech_smooth = 1.0 -> -14.0 dB below voice (-29.5 LUFS)
    #   speech_smooth = 0.0 -> -10.0 dB below voice (+4.0 dB swell during pauses & 2.4s closing hold!)
    gain_db = -10.0 - 4.0 * speech_smooth
    gain_lin = 10.0 ** (gain_db / 20.0)

    # Gentle intro fade-in (0.35s) and warm closing fade-out (1.25s)
    fi_n = int(round(0.35 * SAMPLE_RATE))
    fo_n = int(round(1.25 * SAMPLE_RATE))
    fade = np.ones(n_total, dtype=np.float64)
    u_in = np.linspace(0.0, 1.0, fi_n)
    fade[:fi_n] = 0.5 * (1.0 - np.cos(math.pi * u_in))
    u_out = np.linspace(0.0, 1.0, fo_n)
    fade[-fo_n:] = 0.5 * (1.0 + np.cos(math.pi * u_out))

    music_ducked = m_arr * (gain_lin * fade)[:, None]
    _write_wav_f32(out_wav, music_ducked, SAMPLE_RATE)
    vd = measure_volumedetect(out_wav)
    print(f"[music] Built auto-ducked bed ({source_desc}) | mean={vd['mean_volume_db']:.1f} dB, max={vd['max_volume_db']:.1f} dB")
    return music_ducked, {
        "source": source_desc,
        "duck_under_speech_db": -14.0,
        "swell_in_pauses_db": +4.0,
        "volumedetect": vd,
    }


def build_audio() -> dict[str, Any]:
    if not ALIGNMENT_JSON.exists() or not (BUILD_DIR / "voice_stitched_raw.wav").exists():
        import align_audio
        alignment = align_audio.build_alignment()
    else:
        alignment = json.loads(ALIGNMENT_JSON.read_text(encoding="utf-8"))

    BUILD_DIR.mkdir(parents=True, exist_ok=True)
    raw_stitched = BUILD_DIR / "voice_stitched_raw.wav"
    voice_wav = BUILD_DIR / "voice_master.wav"
    foley_wav = BUILD_DIR / "foley_bus.wav"
    music_wav = BUILD_DIR / "music_ducked.wav"
    mix_full_wav = BUILD_DIR / "mix_full.wav"
    mix_ig_wav = BUILD_DIR / "mix_ig_native.wav"

    voice_arr, voice_meta = master_voice(raw_stitched, voice_wav)
    n_total = len(voice_arr)

    foley_arr, foley_meta = build_foley_bus(alignment["cues"], n_total, foley_wav)
    music_arr, music_meta = build_ducked_music(alignment, n_total, music_wav)

    # Combine stems cleanly + soft limit at -1.8 dBFS so post-AAC-192k max_volume <= -1.0 dB!
    mix_ig = _soft_limit_stereo(voice_arr + foley_arr, MASTER_PEAK_CEILING_DB)
    mix_full = _soft_limit_stereo(voice_arr + foley_arr + music_arr, MASTER_PEAK_CEILING_DB)

    _write_wav_f32(mix_ig_wav, mix_ig, SAMPLE_RATE)
    _write_wav_f32(mix_full_wav, mix_full, SAMPLE_RATE)

    vd_ig = measure_volumedetect(mix_ig_wav)
    vd_full = measure_volumedetect(mix_full_wav)

    # Hard loudness & headroom gates
    for name, vd in [("mix_full.wav", vd_full), ("mix_ig_native.wav", vd_ig)]:
        print(f"[mix] {name:18s} | mean={vd['mean_volume_db']:.1f} dB, max={vd['max_volume_db']:.1f} dB")
        assert vd["max_volume_db"] <= -1.4, f"Headroom gate failed on {name}: max={vd['max_volume_db']}"
        assert -19.0 <= vd["mean_volume_db"] <= -12.0, (
            f"Mean loudness gate [-19, -12] dB failed on {name}: mean={vd['mean_volume_db']}"
        )

    # Verify foley strictly under -24 dB relative to voice peak
    foley_max = foley_meta["volumedetect"]["max_volume_db"]
    voice_max = voice_meta["volumedetect"]["max_volume_db"]
    rel_db = foley_max - voice_max
    print(f"[gate] Foley peak {foley_max:.1f} dB vs voice peak {voice_max:.1f} dB (relative = {rel_db:.1f} dB, limit <= -24.0 dB)")
    assert rel_db <= -24.0, f"Foley too loud relative to voice: {rel_db:.1f} dB > -24.0 dB"

    audit = {
        "sample_rate": SAMPLE_RATE,
        "duration_sec": round(n_total / float(SAMPLE_RATE), 4),
        "voice": voice_meta,
        "foley": foley_meta,
        "music": music_meta,
        "mix_full": vd_full,
        "mix_ig_native": vd_ig,
        "foley_relative_to_voice_db": round(rel_db, 2),
    }
    (BUILD_DIR / "audio_audit.json").write_text(json.dumps(audit, indent=2), encoding="utf-8")
    return audit


if __name__ == "__main__":
    build_audio()
