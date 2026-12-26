#!/usr/bin/env python3
"""Real 4th-order Runge-Kutta (RK4) restricted 3-body binary-star simulation
and deterministic seed search for:
"Launching 200 Planets Around a Binary Star — Only 1 Survives"

Physics model:
  - Planar slightly-eccentric restricted 3-body problem (G = 1.0, separation a = 1.0).
  - Primary Star A (m1 = 1.15 M_sun, R1 = 0.135a = 1.16 R_sun at a = 0.04 AU,
    warm blazing gold-amber #FFB84D) and Secondary Star B (m2 = 0.85 M_sun,
    R2 = 0.115a = 0.99 R_sun, blazing electric blue-white #7CEBFF) orbit their
    common barycenter at (0, 0) on an exact Keplerian orbit (e = 0.21).
  - 200 massless test planets in 4 symmetric 90-degree color arcs of 50 each
    (CYAN, GOLD, PINK, GREEN) inside the circumbinary instability annulus
    r in [1.35a, 2.38a].
  - Curated chaos search:
      1) Uses Hamiltonian time-reversal shooting from grazing periapsis to find
         exact initial conditions inside the symmetric annulus whose PURE FORWARD
         RK4 integration (max_dtau = 0.0045) executes a razor-close flyby
         (0.002 - 0.005 AU!) past a binary star in [8.3s, 9.8s] and survives
         clearly orbiting through t = 13.5s.
      2) Searches deterministic seeds for the remaining 199 planets across 4 CPU
         cores until ONE unified forward RK4 integration of all 200 planets
         simultaneously satisfies all 5 pacing and Easter-egg constraints.

Outputs:
  - sim_data.npz     : float32/bool per-frame trajectories (811 frames, 0..13.5s)
  - events.json      : metadata, elimination events, team counts, Easter-egg beats
  - sim_payload.json : quantized compact payload for scene.html
"""

from __future__ import annotations

import argparse
import json
import math
import os
import time
from concurrent.futures import ProcessPoolExecutor, as_completed
from dataclasses import dataclass
from pathlib import Path
from typing import Any

import numpy as np

SCRIPT_DIR = Path(__file__).resolve().parent

# Video timing
DURATION_SEC = 13.5
FPS = 60
N_FRAMES = int(round(DURATION_SEC * FPS)) + 1  # 811 frames: t = 0.000 .. 13.500

# Binary star constants (dimensionless G = 1, a = 1)
G = 1.0
M1 = 1.15
M2 = 0.85
M_TOT = M1 + M2
A_SEP = 1.0
OMEGA_MEAN = math.sqrt(G * M_TOT / (A_SEP ** 3))

# Tight main-sequence binary scale: a = 0.040 AU (~8.60 R_sun)
# -> R_STAR1 = 0.135a = 1.16 R_sun (for 1.15 M_sun), R_STAR2 = 0.115a = 0.99 R_sun (for 0.85 M_sun)
AU_PER_A = 0.040

R_STAR1 = 0.135
R_STAR2 = 0.115
SOFTENING_SQ = 0.010 ** 2  # tiny numerical guard, << R_star

TEAMS = [
    {"id": 0, "name": "CYAN", "hex": "#35E6FF"},
    {"id": 1, "name": "GOLD", "hex": "#FFCF5C"},
    {"id": 2, "name": "PINK", "hex": "#FF6B9D"},
    {"id": 3, "name": "GREEN", "hex": "#2BE38A"},
]
N_PLANETS = 200
PLANETS_PER_TEAM = 50
BASE_ANGLE = 0.25 * math.pi  # Quadrant boundaries at 45, 135, 225, 315 deg


def build_time_map(
    t_sim: float,
    ramp_amp: float = 3.15,
    ramp_center: float = 8.88,
    ramp_width: float = 2.85,
) -> np.ndarray:
    """Smooth C^2 monotonic mapping tau[frame] from video time t in [0, 13.5s] to physical time tau."""
    n_dense = 20001
    t_dense = np.linspace(0.0, DURATION_SEC, n_dense)
    speed = 0.62 + ramp_amp * np.exp(-0.5 * ((t_dense - ramp_center) / ramp_width) ** 2)
    finale_ease = 1.0 / (1.0 + np.exp((t_dense - 11.15) / 0.42))
    speed = 0.48 + (speed - 0.48) * (0.12 + 0.88 * finale_ease)
    dt = DURATION_SEC / (n_dense - 1)
    cum = np.concatenate([[0.0], np.cumsum(0.5 * (speed[:-1] + speed[1:]) * dt)])
    cum *= t_sim / cum[-1]
    t_frames = np.linspace(0.0, DURATION_SEC, N_FRAMES)
    return np.interp(t_frames, t_dense, cum)


def binary_positions(tau: float, ecc: float, phi0: float) -> tuple[float, float, float, float]:
    """Exact Keplerian positions (x1, y1, x2, y2) of the two binary stars at physical time tau."""
    mean_anom = OMEGA_MEAN * tau
    if ecc == 0.0:
        E = mean_anom
    else:
        E = mean_anom + ecc * math.sin(mean_anom)
        for _ in range(5):
            f = E - ecc * math.sin(E) - mean_anom
            fp = 1.0 - ecc * math.cos(E)
            E -= f / fp
    cos_e = math.cos(E)
    sin_e = math.sin(E)
    sqrt_1me2 = math.sqrt(1.0 - ecc * ecc)
    rx_orb = A_SEP * (cos_e - ecc)
    ry_orb = A_SEP * sqrt_1me2 * sin_e
    c0 = math.cos(phi0)
    s0 = math.sin(phi0)
    rx = rx_orb * c0 - ry_orb * s0
    ry = rx_orb * s0 + ry_orb * c0
    f1 = -M2 / M_TOT
    f2 = M1 / M_TOT
    return f1 * rx, f1 * ry, f2 * rx, f2 * ry


def accel(
    x: np.ndarray,
    y: np.ndarray,
    x1: float,
    y1: float,
    x2: float,
    y2: float,
) -> tuple[np.ndarray, np.ndarray]:
    dx1 = x - x1
    dy1 = y - y1
    r1_sq = dx1 * dx1 + dy1 * dy1 + SOFTENING_SQ
    inv_r1_3 = -G * M1 / (r1_sq * np.sqrt(r1_sq))

    dx2 = x - x2
    dy2 = y - y2
    r2_sq = dx2 * dx2 + dy2 * dy2 + SOFTENING_SQ
    inv_r2_3 = -G * M2 / (r2_sq * np.sqrt(r2_sq))

    return dx1 * inv_r1_3 + dx2 * inv_r2_3, dy1 * inv_r1_3 + dy2 * inv_r2_3


def _build_substep_plan(tau_frames: np.ndarray, max_dtau: float) -> tuple[list[int], np.ndarray]:
    sub_counts: list[int] = []
    tau_points: list[float] = [float(tau_frames[0])]
    for fi in range(1, N_FRAMES):
        d_f = float(tau_frames[fi] - tau_frames[fi - 1])
        ns = max(4, int(math.ceil(d_f / max_dtau)))
        sub_counts.append(ns)
        dt = d_f / ns
        t0 = float(tau_frames[fi - 1])
        for s in range(ns):
            tau_points.append(t0 + (s + 0.5) * dt)
            tau_points.append(t0 + (s + 1.0) * dt)
    return sub_counts, np.array(tau_points, dtype=np.float64)


def _integrate_segment(
    x_in: np.ndarray,
    y_in: np.ndarray,
    vx_in: np.ndarray,
    vy_in: np.ndarray,
    tau_arr: np.ndarray,
    ecc: float,
    phi0: float,
    r_esc: float,
    max_dtau: float = 0.0045,
) -> tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray, np.ndarray, np.ndarray, np.ndarray]:
    """Integrate a batch of massless test particles across tau_arr (forward or backward)."""
    x = x_in.copy()
    y = y_in.copy()
    vx = vx_in.copy()
    vy = vy_in.copy()
    alive = np.ones(x.size, dtype=bool)
    max_r = np.zeros(x.size, dtype=np.float64)
    min_r = np.full(x.size, 999.0, dtype=np.float64)

    r_esc_sq = r_esc * r_esc
    r1_sq_lim = R_STAR1 * R_STAR1
    r2_sq_lim = R_STAR2 * R_STAR2

    for k in range(len(tau_arr) - 1):
        t0, t1 = float(tau_arr[k]), float(tau_arr[k + 1])
        df = t1 - t0
        ns = max(4, int(math.ceil(abs(df) / max_dtau)))
        dt = df / ns
        h = 0.5 * dt
        s6 = dt / 6.0
        for s in range(ns):
            idx = np.nonzero(alive)[0]
            if idx.size == 0:
                break
            ta = t0 + s * dt
            tm = ta + h
            tb = ta + dt
            x1_0, y1_0, x2_0, y2_0 = binary_positions(ta, ecc, phi0)
            x1_m, y1_m, x2_m, y2_m = binary_positions(tm, ecc, phi0)
            x1_1, y1_1, x2_1, y2_1 = binary_positions(tb, ecc, phi0)

            xa, ya, vxa, vya = x[idx], y[idx], vx[idx], vy[idx]
            k1x, k1y = accel(xa, ya, x1_0, y1_0, x2_0, y2_0)
            xm2, ym2, vxm2, vym2 = xa + h * vxa, ya + h * vya, vxa + h * k1x, vya + h * k1y
            k2x, k2y = accel(xm2, ym2, x1_m, y1_m, x2_m, y2_m)
            xm3, ym3, vxm3, vym3 = xa + h * vxm2, ya + h * vym2, vxa + h * k2x, vya + h * k2y
            k3x, k3y = accel(xm3, ym3, x1_m, y1_m, x2_m, y2_m)
            xm4, ym4, vxm4, vym4 = xa + dt * vxm3, ya + dt * vym3, vxa + dt * k3x, vya + dt * k3y
            k4x, k4y = accel(xm4, ym4, x1_1, y1_1, x2_1, y2_1)

            xn = xa + s6 * (vxa + 2.0 * vxm2 + 2.0 * vxm3 + vxm4)
            yn = ya + s6 * (vya + 2.0 * vym2 + 2.0 * vym3 + vym4)
            vxn = vxa + s6 * (k1x + 2.0 * k2x + 2.0 * k3x + k4x)
            vyn = vya + s6 * (k1y + 2.0 * k2y + 2.0 * k3y + k4y)

            x[idx], y[idx], vx[idx], vy[idx] = xn, yn, vxn, vyn
            d1 = (xn - x1_1) ** 2 + (yn - y1_1) ** 2
            d2 = (xn - x2_1) ** 2 + (yn - y2_1) ** 2
            rr = xn * xn + yn * yn
            died = (d1 <= r1_sq_lim) | (d2 <= r2_sq_lim) | (rr >= r_esc_sq)
            if np.any(died):
                alive[idx[died]] = False
            st = ~died
            if np.any(st):
                r_now = np.sqrt(rr[st])
                max_r[idx[st]] = np.maximum(max_r[idx[st]], r_now)
                min_r[idx[st]] = np.minimum(min_r[idx[st]], r_now)

    return x, y, vx, vy, alive, max_r, min_r


def find_hero_orbit(
    t_sim: float,
    ecc: float,
    phi0: float,
    r_esc: float,
    ramp_amp: float,
    r_min: float,
    r_max: float,
    max_dtau: float = 0.0045,
) -> dict[str, Any]:
    """Find a real forward-verified chaotic grazing-slingshot survivor starting cleanly in [r_min, r_max]."""
    tau_frames = build_time_map(t_sim, ramp_amp=ramp_amp)
    rng = np.random.default_rng(20260419)
    candidates: list[dict[str, Any]] = []

    for t_nm in (8.65, 8.95, 9.25, 9.55):
        f_nm = int(round(t_nm * FPS))
        tau_nm = float(tau_frames[f_nm])
        x1, y1, x2, y2 = binary_positions(tau_nm, ecc, phi0)
        dt_v = 1e-4
        x1p, y1p, x2p, y2p = binary_positions(tau_nm + dt_v, ecc, phi0)
        x1m, y1m, x2m, y2m = binary_positions(tau_nm - dt_v, ecc, phi0)

        n_try = 22000
        star_pick = rng.integers(0, 2, n_try)
        clr = rng.uniform(0.030, 0.135, n_try)  # 0.0012 .. 0.0054 AU!
        r_rel = np.where(star_pick == 0, R_STAR1 + clr, R_STAR2 + clr)
        ang = rng.uniform(0.0, 2.0 * math.pi, n_try)
        sx = np.where(star_pick == 0, x1, x2)
        sy = np.where(star_pick == 0, y1, y2)
        svx = np.where(star_pick == 0, (x1p - x1m) / (2.0 * dt_v), (x2p - x2m) / (2.0 * dt_v))
        svy = np.where(star_pick == 0, (y1p - y1m) / (2.0 * dt_v), (y2p - y2m) / (2.0 * dt_v))
        m_s = np.where(star_pick == 0, M1, M2)
        v_esc = np.sqrt(2.0 * m_s / r_rel)
        v_mag = v_esc * rng.uniform(0.80, 1.12, n_try)
        sign = rng.choice([-1.0, 1.0], n_try)

        x0 = sx + r_rel * np.cos(ang)
        y0 = sy + r_rel * np.sin(ang)
        vx0 = svx + sign * v_mag * (-np.sin(ang))
        vy0 = svy + sign * v_mag * np.cos(ang)

        _, _, _, _, al_f, maxr_f, _ = _integrate_segment(
            x0, y0, vx0, vy0, tau_frames[f_nm:], ecc, phi0, r_esc, max_dtau=max_dtau
        )
        gf = np.nonzero(al_f & (maxr_f >= 1.55) & (maxr_f <= 3.15))[0]
        if gf.size == 0:
            continue

        xb, yb, vxb, vyb, al_b, _, _ = _integrate_segment(
            x0[gf], y0[gf], vx0[gf], vy0[gf], tau_frames[f_nm::-1], ecc, phi0, r_esc, max_dtau=max_dtau
        )
        ri = np.hypot(xb, yb)
        in_r = np.nonzero(al_b & (ri >= r_min) & (ri <= r_max))[0]
        for c in in_r:
            gi = gf[c]
            # Forward-verify exact single-planet trajectory 0 -> 13.5s at exact max_dtau!
            xf, yf, vxf, vyf, al_v, maxr_v, _ = _integrate_segment(
                np.array([xb[c]]),
                np.array([yb[c]]),
                np.array([vxb[c]]),
                np.array([vyb[c]]),
                tau_frames,
                ecc,
                phi0,
                r_esc,
                max_dtau=max_dtau,
            )
            if not bool(al_v[0]):
                continue
            r0 = float(ri[c])
            th0 = math.atan2(float(yb[c]), float(xb[c]))
            rel_th = (th0 - BASE_ANGLE) % (2.0 * math.pi)
            team_id = int(rel_th // (0.5 * math.pi)) % 4
            # Check scenic quality (mid-arena finale, super crisp close clearance ~0.002-0.005 AU)
            sc = 100.0 - abs(float(clr[gi]) - 0.065) * 250.0 - abs(float(maxr_f[gi]) - 2.35) * 18.0
            candidates.append(
                {
                    "x0": float(xb[c]),
                    "y0": float(yb[c]),
                    "vx0": float(vxb[c]),
                    "vy0": float(vyb[c]),
                    "r0": r0,
                    "th0": th0,
                    "team_id": team_id,
                    "expected_t_nm": t_nm,
                    "expected_clr_a": float(clr[gi]),
                    "end_max_r": float(maxr_f[gi]),
                    "score": sc,
                }
            )
            print(
                f"[hero] VERIFIED forward survivor: team={TEAMS[team_id]['name']} r0={r0:.3f} "
                f"clr={clr[gi]:.4f}a ({clr[gi]*AU_PER_A:.4f} AU) @ t={t_nm:.2f}s end_max_r={maxr_f[gi]:.2f} score={sc:.1f}",
                flush=True,
            )

    if not candidates:
        raise RuntimeError("No forward-verified grazing-slingshot hero orbit found!")
    candidates.sort(key=lambda d: -d["score"])
    return candidates[0]


def build_initial_conditions(
    seed: int,
    r_min: float,
    r_max: float,
    v_scale: float,
    v_grad: float,
    radial_kick: float,
    hero: dict[str, Any] | None = None,
    angle_jitter: float = 0.011,
    r_jitter: float = 0.022,
) -> tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray, np.ndarray, int]:
    """Create 200 planets in 4 symmetric 90-degree color arcs; optionally place verified hero in its nearest quadrant slot."""
    rng = np.random.default_rng(seed)

    n_rings = 5
    n_arc = 10
    ring_radii = np.linspace(r_min, r_max, n_rings)

    xs = np.empty(N_PLANETS, dtype=np.float64)
    ys = np.empty(N_PLANETS, dtype=np.float64)
    vxs = np.empty(N_PLANETS, dtype=np.float64)
    vys = np.empty(N_PLANETS, dtype=np.float64)
    team_ids = np.empty(N_PLANETS, dtype=np.int16)

    idx = 0
    for team in range(4):
        arc_start = BASE_ANGLE + team * (0.5 * math.pi)
        for ri, r0 in enumerate(ring_radii):
            stagger = (0.5 if ri % 2 == 1 else 0.0) * (0.5 * math.pi / n_arc)
            for ai in range(n_arc):
                frac = (ai + 0.5) / n_arc
                theta = arc_start + frac * (0.5 * math.pi) + stagger * 0.45
                theta += rng.uniform(-angle_jitter, angle_jitter)
                r = r0 + rng.uniform(-r_jitter, r_jitter)
                r = max(1.25, min(2.70, r))

                x = r * math.cos(theta)
                y = r * math.sin(theta)

                u_r = (r - r_min) / max(r_max - r_min, 1e-6)
                v_circ = math.sqrt(G * M_TOT / r)
                v_tan = v_circ * (v_scale + v_grad * (u_r - 0.5) + rng.normal(0.0, 0.032))
                v_rad = v_circ * rng.normal(0.0, radial_kick)

                tx, ty = -math.sin(theta), math.cos(theta)
                rx_u, ry_u = math.cos(theta), math.sin(theta)

                xs[idx] = x
                ys[idx] = y
                vxs[idx] = v_tan * tx + v_rad * rx_u
                vys[idx] = v_tan * ty + v_rad * ry_u
                team_ids[idx] = team
                idx += 1

    hero_slot = -1
    if hero is not None:
        ht = int(hero["team_id"])
        # Replace the spatially closest slot inside the hero's exact color quadrant!
        quad_indices = np.nonzero(team_ids == ht)[0]
        dists = (xs[quad_indices] - hero["x0"]) ** 2 + (ys[quad_indices] - hero["y0"]) ** 2
        hero_slot = int(quad_indices[int(np.argmin(dists))])
        xs[hero_slot] = hero["x0"]
        ys[hero_slot] = hero["y0"]
        vxs[hero_slot] = hero["vx0"]
        vys[hero_slot] = hero["vy0"]

    return xs, ys, vxs, vys, team_ids, hero_slot


@dataclass
class SimConfig:
    seed: int
    t_sim: float
    ecc: float
    phi0: float
    r_escape: float
    r_min: float
    r_max: float
    v_scale: float
    v_grad: float
    radial_kick: float
    ramp_amp: float
    max_dtau: float
    hero: dict[str, Any]


def run_simulation(cfg: SimConfig, record_full: bool = False) -> dict[str, Any]:
    """ONE unified pure-forward RK4 integration of all 200 planets together."""
    x, y, vx, vy, team_ids, hero_slot = build_initial_conditions(
        seed=cfg.seed,
        r_min=cfg.r_min,
        r_max=cfg.r_max,
        v_scale=cfg.v_scale,
        v_grad=cfg.v_grad,
        radial_kick=cfg.radial_kick,
        hero=cfg.hero,
    )

    tau_frames = build_time_map(cfg.t_sim, ramp_amp=cfg.ramp_amp)
    sub_counts, tau_pts = _build_substep_plan(tau_frames, cfg.max_dtau)

    s_pos = np.empty((tau_pts.size, 4), dtype=np.float64)
    for k in range(tau_pts.size):
        s_pos[k] = binary_positions(float(tau_pts[k]), cfg.ecc, cfg.phi0)

    alive = np.ones(N_PLANETS, dtype=bool)
    elim_time_sec = np.full(N_PLANETS, -1.0, dtype=np.float64)
    elim_frame = np.full(N_PLANETS, -1, dtype=np.int32)
    elim_cause = np.zeros(N_PLANETS, dtype=np.int8)
    elim_pos = np.zeros((N_PLANETS, 2), dtype=np.float64)

    best_nm_dist = np.full(N_PLANETS, 999.0, dtype=np.float64)
    best_nm_time = np.full(N_PLANETS, -1.0, dtype=np.float64)
    best_nm_star = np.zeros(N_PLANETS, dtype=np.int8)
    best_nm_pos = np.zeros((N_PLANETS, 2), dtype=np.float64)

    if record_full:
        pos_hist = np.full((N_FRAMES, N_PLANETS, 2), np.nan, dtype=np.float32)
        alive_hist = np.zeros((N_FRAMES, N_PLANETS), dtype=np.bool_)
        stars_hist = np.zeros((N_FRAMES, 4), dtype=np.float32)
        pos_hist[0, :, 0] = x
        pos_hist[0, :, 1] = y
        alive_hist[0] = True
        stars_hist[0] = s_pos[0]

    surv_by_frame = np.empty(N_FRAMES, dtype=np.int16)
    surv_by_frame[0] = N_PLANETS
    team_counts_by_frame = np.empty((N_FRAMES, 4), dtype=np.int16)
    team_counts_by_frame[0] = PLANETS_PER_TEAM
    endgame_max_r = np.zeros(N_PLANETS, dtype=np.float64)

    r_esc_sq = cfg.r_escape * cfg.r_escape
    r1_sq_lim = R_STAR1 * R_STAR1
    r2_sq_lim = R_STAR2 * R_STAR2

    pt_idx = 0
    for fi in range(1, N_FRAMES):
        ns = sub_counts[fi - 1]
        dt_sub = float(tau_frames[fi] - tau_frames[fi - 1]) / ns
        half_dt = 0.5 * dt_sub
        sixth_dt = dt_sub / 6.0
        t_frame0 = (fi - 1) / float(FPS)

        for s in range(ns):
            idx_a = np.nonzero(alive)[0]
            if idx_a.size == 0:
                pt_idx += 2
                continue

            x1_0, y1_0, x2_0, y2_0 = s_pos[pt_idx]
            x1_m, y1_m, x2_m, y2_m = s_pos[pt_idx + 1]
            x1_1, y1_1, x2_1, y2_1 = s_pos[pt_idx + 2]

            xa, ya, vxa, vya = x[idx_a], y[idx_a], vx[idx_a], vy[idx_a]
            k1_ax, k1_ay = accel(xa, ya, x1_0, y1_0, x2_0, y2_0)
            xm2, ym2 = xa + half_dt * vxa, ya + half_dt * vya
            vxm2, vym2 = vxa + half_dt * k1_ax, vya + half_dt * k1_ay
            k2_ax, k2_ay = accel(xm2, ym2, x1_m, y1_m, x2_m, y2_m)

            xm3, ym3 = xa + half_dt * vxm2, ya + half_dt * vym2
            vxm3, vym3 = vxa + half_dt * k2_ax, vya + half_dt * k2_ay
            k3_ax, k3_ay = accel(xm3, ym3, x1_m, y1_m, x2_m, y2_m)

            xm4, ym4 = xa + dt_sub * vxm3, ya + dt_sub * vym3
            vxm4, vym4 = vxa + dt_sub * k3_ax, vya + dt_sub * k3_ay
            k4_ax, k4_ay = accel(xm4, ym4, x1_1, y1_1, x2_1, y2_1)

            xn = xa + sixth_dt * (vxa + 2.0 * vxm2 + 2.0 * vxm3 + vxm4)
            yn = ya + sixth_dt * (vya + 2.0 * vym2 + 2.0 * vym3 + vym4)
            vxn = vxa + sixth_dt * (k1_ax + 2.0 * k2_ax + 2.0 * k3_ax + k4_ax)
            vyn = vya + sixth_dt * (k1_ay + 2.0 * k2_ay + 2.0 * k3_ay + k4_ay)

            x[idx_a], y[idx_a], vx[idx_a], vy[idx_a] = xn, yn, vxn, vyn

            t_now_sec = t_frame0 + ((s + 1) / float(ns)) / float(FPS)
            d1_sq = (xn - x1_1) ** 2 + (yn - y1_1) ** 2
            d2_sq = (xn - x2_1) ** 2 + (yn - y2_1) ** 2
            r_sq = xn * xn + yn * yn

            hit1 = d1_sq <= r1_sq_lim
            hit2 = (~hit1) & (d2_sq <= r2_sq_lim)
            esc = (~hit1) & (~hit2) & (r_sq >= r_esc_sq)
            died = hit1 | hit2 | esc

            if np.any(died):
                dead_loc = np.nonzero(died)[0]
                dead_ids = idx_a[dead_loc]
                alive[dead_ids] = False
                elim_time_sec[dead_ids] = t_now_sec
                elim_frame[dead_ids] = fi
                elim_pos[dead_ids, 0] = xn[dead_loc]
                elim_pos[dead_ids, 1] = yn[dead_loc]
                elim_cause[dead_ids] = np.where(hit1[dead_loc], 1, np.where(hit2[dead_loc], 2, 3))

            if 7.5 <= t_now_sec <= 10.5:
                still = ~died
                if np.any(still):
                    s_loc = np.nonzero(still)[0]
                    s_ids = idx_a[s_loc]
                    clr1 = np.sqrt(d1_sq[s_loc]) - R_STAR1
                    clr2 = np.sqrt(d2_sq[s_loc]) - R_STAR2
                    use1 = clr1 <= clr2
                    clr = np.where(use1, clr1, clr2)
                    better = clr < best_nm_dist[s_ids]
                    if np.any(better):
                        b_loc = s_loc[better]
                        b_ids = s_ids[better]
                        best_nm_dist[b_ids] = clr[better]
                        best_nm_time[b_ids] = t_now_sec
                        best_nm_star[b_ids] = np.where(use1[better], 1, 2)
                        best_nm_pos[b_ids, 0] = xn[b_loc]
                        best_nm_pos[b_ids, 1] = yn[b_loc]

            if t_now_sec >= 11.2:
                still = ~died
                if np.any(still):
                    s_loc = np.nonzero(still)[0]
                    s_ids = idx_a[s_loc]
                    endgame_max_r[s_ids] = np.maximum(endgame_max_r[s_ids], np.sqrt(r_sq[s_loc]))

            pt_idx += 2

        surv_by_frame[fi] = int(np.sum(alive))
        for t_id in range(4):
            team_counts_by_frame[fi, t_id] = int(np.sum(alive & (team_ids == t_id)))

        if record_full:
            pos_hist[fi, alive, 0] = x[alive]
            pos_hist[fi, alive, 1] = y[alive]
            alive_hist[fi] = alive
            stars_hist[fi] = s_pos[pt_idx]

    result: dict[str, Any] = {
        "cfg": cfg,
        "hero_slot": hero_slot,
        "alive_final": alive,
        "team_ids": team_ids,
        "surv_by_frame": surv_by_frame,
        "team_counts_by_frame": team_counts_by_frame,
        "elim_time_sec": elim_time_sec,
        "elim_frame": elim_frame,
        "elim_cause": elim_cause,
        "elim_pos": elim_pos,
        "best_nm_dist": best_nm_dist,
        "best_nm_time": best_nm_time,
        "best_nm_star": best_nm_star,
        "best_nm_pos": best_nm_pos,
        "endgame_max_r": endgame_max_r,
    }
    if record_full:
        result["pos_hist"] = pos_hist
        result["alive_hist"] = alive_hist
        result["stars_hist"] = stars_hist
    return result


def evaluate_candidate(res: dict[str, Any]) -> tuple[bool, float, dict[str, Any]]:
    """Verify all 5 strict constraints from pure-forward RK4 output."""
    surv = res["surv_by_frame"]
    elim_t = res["elim_time_sec"]
    elim_c = res["elim_cause"]
    alive_final = res["alive_final"]
    team_ids = res["team_ids"]
    cfg: SimConfig = res["cfg"]

    f_112 = int(round(11.2 * FPS))
    if int(np.sum(alive_final)) != 1:
        return False, -1e9, {"reason": f"final_survivors={int(np.sum(alive_final))}"}
    if int(surv[f_112]) != 1:
        return False, -1e9, {"reason": f"surv_at_11.2={int(surv[f_112])}"}

    winner_idx = int(np.nonzero(alive_final)[0][0])
    dead_times = elim_t[~alive_final]
    last_elim_t = float(np.max(dead_times))
    if not (10.3 <= last_elim_t <= 11.2):
        return False, -1e9, {"reason": f"last_elim_t={last_elim_t:.2f}"}

    star_hits = np.nonzero((elim_c == 1) | (elim_c == 2))[0]
    pluto_cands = [i for i in star_hits if 0.90 <= elim_t[i] <= 1.40]
    if not pluto_cands:
        return False, -1e9, {"reason": "no_pluto_in_0.9_1.4"}
    pluto_idx = int(min(pluto_cands, key=lambda i: abs(elim_t[i] - 1.12)))
    t_pluto = float(elim_t[pluto_idx])

    frames_67 = np.nonzero(surv == 67)[0]
    if frames_67.size == 0:
        return False, -1e9, {"reason": "skipped_67"}
    f_67 = int(frames_67[0])
    t_67 = f_67 / float(FPS)
    if not (3.80 <= t_67 <= 4.80):
        return False, -1e9, {"reason": f"t_67={t_67:.2f}"}

    s_30 = int(surv[int(round(3.0 * FPS))])
    s_68 = int(surv[int(round(6.8 * FPS))])
    s_82 = int(surv[int(round(8.2 * FPS))])
    s_98 = int(surv[int(round(9.8 * FPS))])

    if not (80 <= s_30 <= 125):
        return False, -1e9, {"reason": f"s_3.0={s_30}"}
    if not (13 <= s_68 <= 28):
        return False, -1e9, {"reason": f"s_6.8={s_68}"}
    if not (3 <= s_82 <= 7):
        return False, -1e9, {"reason": f"s_8.2={s_82}"}
    if not (2 <= s_98 <= 4):
        return False, -1e9, {"reason": f"s_9.8={s_98}"}

    nm_clr = float(res["best_nm_dist"][winner_idx])
    nm_time = float(res["best_nm_time"][winner_idx])
    nm_star = int(res["best_nm_star"][winner_idx])
    if nm_time < 7.5 or nm_clr > 0.20:
        return False, -1e9, {"reason": f"nm_clr={nm_clr:.3f}@{nm_time:.2f}"}

    end_max_r = float(res["endgame_max_r"][winner_idx])
    if end_max_r > cfg.r_escape * 0.85:
        return False, -1e9, {"reason": f"winner_near_edge={end_max_r:.2f}"}

    score = 100.0
    score -= abs(s_30 - 100) * 0.7
    score -= abs(t_67 - 4.30) * 20.0
    score -= abs(s_68 - 20) * 1.6
    score -= abs(s_82 - 5) * 5.0
    score -= abs(s_98 - 2) * 10.0
    score -= abs(last_elim_t - 10.95) * 15.0
    score -= abs(t_pluto - 1.12) * 20.0
    score += max(0.0, 0.20 - nm_clr) * 220.0
    score += min(int(frames_67.size), 5) * 3.0

    tc_45 = res["team_counts_by_frame"][int(round(4.5 * FPS))]
    score += int(np.sum(tc_45 > 0)) * 4.0
    tc_82 = res["team_counts_by_frame"][int(round(8.2 * FPS))]
    score += int(np.sum(tc_82 > 0)) * 5.0

    earliest_hit = float(np.min(elim_t[star_hits]))
    if abs(t_pluto - earliest_hit) < 0.08:
        score += 10.0

    n_hits = int(star_hits.size)
    summary = {
        "winner_idx": winner_idx,
        "winner_planet_num": winner_idx + 1,
        "winner_team": TEAMS[int(team_ids[winner_idx])]["name"],
        "winner_hex": TEAMS[int(team_ids[winner_idx])]["hex"],
        "pluto_idx": pluto_idx,
        "pluto_planet_num": pluto_idx + 1,
        "pluto_team": TEAMS[int(team_ids[pluto_idx])]["name"],
        "pluto_time_sec": round(t_pluto, 4),
        "pluto_cause": "star_a" if int(elim_c[pluto_idx]) == 1 else "star_b",
        "t_67_sec": round(t_67, 4),
        "frame_67": f_67,
        "native_67_frames": int(frames_67.size),
        "near_miss_time_sec": round(nm_time, 4),
        "near_miss_clearance_a": round(nm_clr, 5),
        "near_miss_au": round(max(0.001, nm_clr * AU_PER_A), 4),
        "near_miss_star": "star_a" if nm_star == 1 else "star_b",
        "last_elim_sec": round(last_elim_t, 4),
        "n_star_hits": n_hits,
        "n_escapes": int(np.sum(elim_c == 3)),
        "curve": {
            "t_0.0": int(surv[0]),
            "t_1.5": int(surv[int(round(1.5 * FPS))]),
            "t_3.0": s_30,
            "t_4.3": int(surv[int(round(4.3 * FPS))]),
            "t_6.8": s_68,
            "t_8.2": s_82,
            "t_9.8": s_98,
            "t_11.2": int(surv[f_112]),
            "t_13.5": int(surv[-1]),
        },
        "endgame_max_r": round(end_max_r, 3),
        "score": round(score, 2),
    }
    return True, score, summary


def _screen_swarm_batch(
    base_params: dict[str, Any],
    hero: dict[str, Any],
    seeds: list[int],
) -> dict[str, Any]:
    """Screen seeds for the 199 background planets so total survivors = 1 (the verified hero!) with ideal curve."""
    t_sim = base_params["t_sim"]
    ecc = base_params["ecc"]
    phi0 = base_params["phi0"]
    r_esc = base_params["r_escape"]
    r_min = base_params["r_min"]
    r_max = base_params["r_max"]
    v_scale = base_params["v_scale"]
    v_grad = base_params["v_grad"]
    radial_kick = base_params["radial_kick"]
    ramp_amp = base_params["ramp_amp"]

    k_seeds = len(seeds)
    total_n = k_seeds * N_PLANETS
    x = np.empty(total_n, dtype=np.float64)
    y = np.empty(total_n, dtype=np.float64)
    vx = np.empty(total_n, dtype=np.float64)
    vy = np.empty(total_n, dtype=np.float64)
    hero_slots: list[int] = []

    for si, seed in enumerate(seeds):
        xs, ys, vxs, vys, _, hslot = build_initial_conditions(
            seed=seed,
            r_min=r_min,
            r_max=r_max,
            v_scale=v_scale,
            v_grad=v_grad,
            radial_kick=radial_kick,
            hero=hero,
        )
        s0 = si * N_PLANETS
        x[s0 : s0 + N_PLANETS] = xs
        y[s0 : s0 + N_PLANETS] = ys
        vx[s0 : s0 + N_PLANETS] = vxs
        vy[s0 : s0 + N_PLANETS] = vys
        hero_slots.append(hslot)

    # Fast batch screening of the 199 non-hero planets (skip hero during coarse 0.022 screening since hero needs 0.0045!)
    alive = np.ones(total_n, dtype=bool)
    for si, hslot in enumerate(hero_slots):
        alive[si * N_PLANETS + hslot] = False  # we'll add +1 for the already-verified hero!

    tau_frames = build_time_map(t_sim, ramp_amp=ramp_amp)
    sub_counts, tau_pts = _build_substep_plan(tau_frames, 0.022)
    s_pos = np.array([binary_positions(float(t), ecc, phi0) for t in tau_pts])

    surv_bg = np.empty((N_FRAMES, k_seeds), dtype=np.int16)
    surv_bg[0] = N_PLANETS - 1

    r_esc_sq = r_esc * r_esc
    r1_sq_lim = R_STAR1 * R_STAR1
    r2_sq_lim = R_STAR2 * R_STAR2

    pt_idx = 0
    for fi in range(1, N_FRAMES):
        ns = sub_counts[fi - 1]
        dt_sub = float(tau_frames[fi] - tau_frames[fi - 1]) / ns
        half_dt = 0.5 * dt_sub
        sixth_dt = dt_sub / 6.0
        for _ in range(ns):
            idx_a = np.nonzero(alive)[0]
            if idx_a.size == 0:
                pt_idx += 2
                continue
            x1_0, y1_0, x2_0, y2_0 = s_pos[pt_idx]
            x1_m, y1_m, x2_m, y2_m = s_pos[pt_idx + 1]
            x1_1, y1_1, x2_1, y2_1 = s_pos[pt_idx + 2]
            xa, ya, vxa, vya = x[idx_a], y[idx_a], vx[idx_a], vy[idx_a]
            k1_ax, k1_ay = accel(xa, ya, x1_0, y1_0, x2_0, y2_0)
            xm2, ym2 = xa + half_dt * vxa, ya + half_dt * vya
            vxm2, vym2 = vxa + half_dt * k1_ax, vya + half_dt * k1_ay
            k2_ax, k2_ay = accel(xm2, ym2, x1_m, y1_m, x2_m, y2_m)
            xm3, ym3 = xa + half_dt * vxm2, ya + half_dt * vym2
            vxm3, vym3 = vxa + half_dt * k2_ax, vya + half_dt * k2_ay
            k3_ax, k3_ay = accel(xm3, ym3, x1_m, y1_m, x2_m, y2_m)
            xm4, ym4 = xa + dt_sub * vxm3, ya + dt_sub * vym3
            vxm4, vym4 = vxa + dt_sub * k3_ax, vya + dt_sub * k3_ay
            k4_ax, k4_ay = accel(xm4, ym4, x1_1, y1_1, x2_1, y2_1)
            xn = xa + sixth_dt * (vxa + 2.0 * vxm2 + 2.0 * vxm3 + vxm4)
            yn = ya + sixth_dt * (vya + 2.0 * vym2 + 2.0 * vym3 + vym4)
            vxn = vxa + sixth_dt * (k1_ax + 2.0 * k2_ax + 2.0 * k3_ax + k4_ax)
            vyn = vya + sixth_dt * (k1_ay + 2.0 * k2_ay + 2.0 * k3_ay + k4_ay)
            x[idx_a], y[idx_a], vx[idx_a], vy[idx_a] = xn, yn, vxn, vyn
            d1 = (xn - x1_1) ** 2 + (yn - y1_1) ** 2
            d2 = (xn - x2_1) ** 2 + (yn - y2_1) ** 2
            rr = xn * xn + yn * yn
            died = (d1 <= r1_sq_lim) | (d2 <= r2_sq_lim) | (rr >= r_esc_sq)
            if np.any(died):
                alive[idx_a[died]] = False
            pt_idx += 2
        surv_bg[fi] = np.sum(alive.reshape(k_seeds, N_PLANETS), axis=1)

    # Add +1 for the verified hero -> check if total survivors hits [100, 67, 20, 5, 2, 1, 1]!
    surv_tot = surv_bg + 1
    f_112 = int(round(11.2 * FPS))
    f_103 = int(round(10.3 * FPS))
    f_30 = int(round(3.0 * FPS))
    f_68 = int(round(6.8 * FPS))
    f_82 = int(round(8.2 * FPS))
    f_98 = int(round(9.8 * FPS))

    hits: list[tuple[float, SimConfig, dict[str, Any]]] = []
    promising = 0
    for si, seed in enumerate(seeds):
        sv = surv_tot[:, si]
        if sv[-1] != 1 or sv[f_112] != 1 or sv[f_103] < 2:
            continue
        if not (80 <= sv[f_30] <= 125 and 13 <= sv[f_68] <= 28 and 3 <= sv[f_82] <= 7 and 2 <= sv[f_98] <= 4):
            continue
        # Must hit 67 cleanly inside 3.8..4.8s
        f67 = np.nonzero(sv == 67)[0]
        if f67.size == 0 or not (3.80 <= f67[0] / float(FPS) <= 4.80):
            continue
        promising += 1
        cfg_hi = SimConfig(
            seed=seed,
            t_sim=t_sim,
            ecc=ecc,
            phi0=phi0,
            r_escape=r_esc,
            r_min=r_min,
            r_max=r_max,
            v_scale=v_scale,
            v_grad=v_grad,
            radial_kick=radial_kick,
            ramp_amp=ramp_amp,
            max_dtau=0.0045,
            hero=hero,
        )
        res_hi = run_simulation(cfg_hi, record_full=False)
        ok, score, summary = evaluate_candidate(res_hi)
        if ok:
            hits.append((score, cfg_hi, summary))

    mean_curve = [round(float(np.mean(surv_tot[int(round(t * FPS))])), 1) for t in (3.0, 4.3, 6.8, 8.2, 9.8, 11.2, 13.5)]
    return {"tested": k_seeds, "promising": promising, "hits": hits, "mean_curve": mean_curve}


def search_seed(n_seeds: int = 320, verbose: bool = True) -> tuple[SimConfig, dict[str, Any]]:
    t0 = time.monotonic()
    base_params = {
        "t_sim": 89.0,
        "ecc": 0.21,
        "phi0": 0.95,
        "r_escape": 4.05,
        "r_min": 1.36,
        "r_max": 2.30,
        "v_scale": 0.992,
        "v_grad": -0.005,
        "radial_kick": 0.038,
        "ramp_amp": 3.15,
    }

    print("[stage 1] Searching for exact forward-verified razor-close slingshot hero orbit...", flush=True)
    hero = find_hero_orbit(
        t_sim=base_params["t_sim"],
        ecc=base_params["ecc"],
        phi0=base_params["phi0"],
        r_esc=base_params["r_escape"],
        ramp_amp=base_params["ramp_amp"],
        r_min=base_params["r_min"],
        r_max=base_params["r_max"],
        max_dtau=0.0045,
    )
    print(f"[stage 1] Locked hero orbit: team={TEAMS[hero['team_id']]['name']} clr={hero['expected_clr_a']*AU_PER_A:.4f} AU @ t~{hero['expected_t_nm']}s", flush=True)

    print(f"[stage 2] Screening {n_seeds} swarm seeds across 4 CPU workers & verifying at max_dtau=0.0045...", flush=True)
    workers = min(4, os.cpu_count() or 2)
    batch_size = 40
    batches = [list(range(8000 + b0, 8000 + min(b0 + batch_size, n_seeds))) for b0 in range(0, n_seeds, batch_size)]

    best_score = -1e18
    best_cfg: SimConfig | None = None
    best_summary: dict[str, Any] = {}
    total_tested = 0
    total_hits = 0

    with ProcessPoolExecutor(max_workers=workers) as pool:
        futs = [pool.submit(_screen_swarm_batch, base_params, hero, batch) for batch in batches]
        for fut in as_completed(futs):
            out = fut.result()
            total_tested += out["tested"]
            for score, cfg_hi, summary in out["hits"]:
                total_hits += 1
                if score > best_score:
                    best_score = score
                    best_cfg = cfg_hi
                    best_summary = summary
                    if verbose:
                        print(
                            f"[HIT #{total_hits}] NEW BEST score={score:.1f} seed={cfg_hi.seed} "
                            f"winner={summary['winner_team']} #{summary['winner_planet_num']:03d} "
                            f"pluto={summary['pluto_time_sec']:.2f}s "
                            f"t67={summary['t_67_sec']:.2f}s(n={summary['native_67_frames']}) "
                            f"nm={summary['near_miss_au']:.4f}AU@{summary['near_miss_time_sec']:.2f}s "
                            f"last={summary['last_elim_sec']:.2f}s curve={summary['curve']}",
                            flush=True,
                        )
            if verbose:
                elapsed = time.monotonic() - t0
                print(
                    f"[batch] tested={total_tested} ({elapsed:.1f}s) prom={out['promising']} hits={total_hits} mean={out['mean_curve']}",
                    flush=True,
                )

    if best_cfg is None:
        raise RuntimeError(f"No valid seed found across {total_tested} swarm seeds!")
    print(f"[search] Done in {time.monotonic() - t0:.1f}s -> {total_hits} verified hits, best score={best_score:.1f}")
    return best_cfg, best_summary


def export_simulation(cfg: SimConfig, out_dir: Path) -> dict[str, Any]:
    """Run final unified high-precision RK4 simulation (max_dtau=0.0045) and export artifacts."""
    res = run_simulation(cfg, record_full=True)
    ok, score, summary = evaluate_candidate(res)
    if not ok:
        raise RuntimeError(f"Locked config failed final verification: {summary}")

    out_dir.mkdir(parents=True, exist_ok=True)
    pos_hist: np.ndarray = res["pos_hist"]
    alive_hist: np.ndarray = res["alive_hist"]
    stars_hist: np.ndarray = res["stars_hist"]
    team_ids: np.ndarray = res["team_ids"]
    surv_by_frame: np.ndarray = res["surv_by_frame"]
    team_counts_by_frame: np.ndarray = res["team_counts_by_frame"]
    elim_time_sec: np.ndarray = res["elim_time_sec"]
    elim_frame: np.ndarray = res["elim_frame"]
    elim_cause: np.ndarray = res["elim_cause"]
    elim_pos: np.ndarray = res["elim_pos"]

    cause_names = {1: "star_a", 2: "star_b", 3: "escape"}
    events: list[dict[str, Any]] = []
    dead_indices = [i for i in range(N_PLANETS) if int(elim_cause[i]) != 0]
    dead_indices.sort(key=lambda i: (float(elim_time_sec[i]), i))

    remaining = N_PLANETS
    for idx in dead_indices:
        remaining -= 1
        events.append(
            {
                "planet_idx": int(idx),
                "planet_num": int(idx + 1),
                "team_id": int(team_ids[idx]),
                "team": TEAMS[int(team_ids[idx])]["name"],
                "hex": TEAMS[int(team_ids[idx])]["hex"],
                "time_sec": round(float(elim_time_sec[idx]), 5),
                "frame": int(elim_frame[idx]),
                "cause": cause_names[int(elim_cause[idx])],
                "x": round(float(elim_pos[idx, 0]), 4),
                "y": round(float(elim_pos[idx, 1]), 4),
                "remaining_after": int(remaining),
            }
        )

    winner_idx = summary["winner_idx"]
    pluto_idx = summary["pluto_idx"]

    nm_time = float(res["best_nm_time"][winner_idx])
    nm_pos = res["best_nm_pos"][winner_idx]
    nm_clr = float(res["best_nm_dist"][winner_idx])
    nm_au = max(0.001, nm_clr * AU_PER_A)
    nm_label = f"{nm_au:.3f} AU · HOW?!"

    meta = {
        "duration_sec": DURATION_SEC,
        "fps": FPS,
        "n_frames": N_FRAMES,
        "n_planets": N_PLANETS,
        "r_escape": cfg.r_escape,
        "r_star1": R_STAR1,
        "r_star2": R_STAR2,
        "m1": M1,
        "m2": M2,
        "au_per_a": AU_PER_A,
        "config": {
            "seed": cfg.seed,
            "t_sim": cfg.t_sim,
            "ecc": cfg.ecc,
            "phi0": cfg.phi0,
            "r_escape": cfg.r_escape,
            "r_min": cfg.r_min,
            "r_max": cfg.r_max,
            "v_scale": cfg.v_scale,
            "v_grad": cfg.v_grad,
            "radial_kick": cfg.radial_kick,
            "ramp_amp": cfg.ramp_amp,
            "max_dtau": cfg.max_dtau,
            "hero": cfg.hero,
        },
        "teams": TEAMS,
        "summary": summary,
        "easter_eggs": {
            "pluto": {
                "planet_idx": pluto_idx,
                "planet_num": pluto_idx + 1,
                "team_id": int(team_ids[pluto_idx]),
                "team": TEAMS[int(team_ids[pluto_idx])]["name"],
                "hex": TEAMS[int(team_ids[pluto_idx])]["hex"],
                "impact_sec": round(float(elim_time_sec[pluto_idx]), 4),
                "impact_frame": int(elim_frame[pluto_idx]),
                "track_start_sec": round(max(0.15, float(elim_time_sec[pluto_idx]) - 0.62), 4),
                "flash_end_sec": round(float(elim_time_sec[pluto_idx]) + 0.58, 4),
                "impact_x": round(float(elim_pos[pluto_idx, 0]), 4),
                "impact_y": round(float(elim_pos[pluto_idx, 1]), 4),
                "cause": cause_names[int(elim_cause[pluto_idx])],
                "flash_label": f"PLUTO: {float(elim_time_sec[pluto_idx]):.1f}s",
            },
            "beat_67": {
                "time_sec": round(float(summary["t_67_sec"]), 4),
                "frame": int(summary["frame_67"]),
                "hold_sec": 0.32,
                "native_frames": int(summary["native_67_frames"]),
            },
            "near_miss": {
                "planet_idx": winner_idx,
                "planet_num": winner_idx + 1,
                "time_sec": round(nm_time, 4),
                "frame": int(round(nm_time * FPS)),
                "clearance_a": round(nm_clr, 5),
                "clearance_au": round(nm_au, 4),
                "star": summary["near_miss_star"],
                "x": round(float(nm_pos[0]), 4),
                "y": round(float(nm_pos[1]), 4),
                "label": nm_label,
                "duration_sec": 0.58,
            },
            "winner": {
                "planet_idx": winner_idx,
                "planet_num": winner_idx + 1,
                "team_id": int(team_ids[winner_idx]),
                "team": TEAMS[int(team_ids[winner_idx])]["name"],
                "hex": TEAMS[int(team_ids[winner_idx])]["hex"],
                "reveal_sec": 11.2,
                "last_elim_sec": summary["last_elim_sec"],
            },
        },
        "events": events,
    }

    np.savez_compressed(
        out_dir / "sim_data.npz",
        pos_hist=pos_hist,
        alive_hist=alive_hist,
        stars_hist=stars_hist,
        team_ids=team_ids,
        surv_by_frame=surv_by_frame,
        team_counts_by_frame=team_counts_by_frame,
    )
    (out_dir / "events.json").write_text(json.dumps(meta, indent=2), encoding="utf-8")

    scale_q = 1000.0
    pos_q = np.where(np.isfinite(pos_hist), np.round(pos_hist * scale_q), -32768).astype(np.int32)
    stars_q = np.round(stars_hist * scale_q).astype(np.int32)

    planet_tracks: list[dict[str, Any]] = []
    for i in range(N_PLANETS):
        end_f = int(elim_frame[i]) if int(elim_cause[i]) != 0 else (N_FRAMES - 1)
        xs_i = pos_q[:end_f, i, 0].tolist()
        ys_i = pos_q[:end_f, i, 1].tolist()
        if int(elim_cause[i]) != 0:
            xs_i.append(int(round(float(elim_pos[i, 0]) * scale_q)))
            ys_i.append(int(round(float(elim_pos[i, 1]) * scale_q)))
        else:
            xs_i.append(int(pos_q[end_f, i, 0]))
            ys_i.append(int(pos_q[end_f, i, 1]))
        planet_tracks.append(
            {
                "t": int(team_ids[i]),
                "ef": int(elim_frame[i]),
                "et": round(float(elim_time_sec[i]), 4) if int(elim_cause[i]) != 0 else -1,
                "ec": int(elim_cause[i]),
                "x": xs_i,
                "y": ys_i,
            }
        )

    js_payload = {
        "scaleQ": scale_q,
        "durationSec": DURATION_SEC,
        "fps": FPS,
        "nFrames": N_FRAMES,
        "rEscape": cfg.r_escape,
        "rStar1": R_STAR1,
        "rStar2": R_STAR2,
        "teams": TEAMS,
        "easterEggs": meta["easter_eggs"],
        "stars": stars_q.tolist(),
        "survByFrame": surv_by_frame.tolist(),
        "teamCountsByFrame": team_counts_by_frame.tolist(),
        "planets": planet_tracks,
        "events": events,
    }
    js_path = out_dir / "sim_payload.json"
    js_path.write_text(json.dumps(js_payload, separators=(",", ":")), encoding="utf-8")

    print(
        f"[export] Wrote sim_data.npz ({(out_dir / 'sim_data.npz').stat().st_size / 1024:.1f} KB), "
        f"events.json ({(out_dir / 'events.json').stat().st_size / 1024:.1f} KB), "
        f"sim_payload.json ({js_path.stat().st_size / 1024:.1f} KB)"
    )
    return meta


def main() -> None:
    parser = argparse.ArgumentParser(description="RK4 200-planet binary-star simulation & seed search")
    parser.add_argument("--search", action="store_true", help="Run two-stage curated chaos search")
    parser.add_argument("--seeds", type=int, default=320, help="Number of swarm seeds to screen")
    parser.add_argument("--lock-seed", type=int, default=None, help="Directly export a specific verified seed")
    args = parser.parse_args()

    events_path = SCRIPT_DIR / "events.json"
    if args.lock_seed is not None:
        base_params = {
            "t_sim": 89.0,
            "ecc": 0.21,
            "phi0": 0.95,
            "r_escape": 4.05,
            "r_min": 1.36,
            "r_max": 2.30,
            "v_scale": 0.992,
            "v_grad": -0.005,
            "radial_kick": 0.038,
            "ramp_amp": 3.15,
        }
        hero = find_hero_orbit(
            t_sim=base_params["t_sim"],
            ecc=base_params["ecc"],
            phi0=base_params["phi0"],
            r_esc=base_params["r_escape"],
            ramp_amp=base_params["ramp_amp"],
            r_min=base_params["r_min"],
            r_max=base_params["r_max"],
            max_dtau=0.0045,
        )
        cfg = SimConfig(seed=args.lock_seed, max_dtau=0.0045, hero=hero, **base_params)
        meta = export_simulation(cfg, SCRIPT_DIR)
        print("\n=== LOCKED BEST SEED ===")
        print(json.dumps(meta["summary"], indent=2))
        return

    if not args.search and events_path.exists():
        existing = json.loads(events_path.read_text(encoding="utf-8"))
        cfg = SimConfig(**existing["config"])
        print(f"[sim] Re-running locked seed={cfg.seed} from events.json...")
        meta = export_simulation(cfg, SCRIPT_DIR)
        print(json.dumps(meta["summary"], indent=2))
        return

    cfg, summary = search_seed(n_seeds=args.seeds, verbose=True)
    print("\n=== LOCKED BEST SEED ===")
    print(json.dumps(summary, indent=2))
    export_simulation(cfg, SCRIPT_DIR)


if __name__ == "__main__":
    main()
