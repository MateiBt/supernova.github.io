// js/solar_lab/engine.js
// First-principles solar irradiance & optimal-tilt numerical physics engine.
// Supports:
//  - Direct-beam Beer-Lambert atmospheric extinction (constant or seasonal tau(lambda))
//  - Panel-plane backside cutoffs (omega_c) for arbitrary (beta, gamma_p)
//  - Exact rectangular horizon-obstruction ridge cutoffs (elevation + azimuth edges)
//  - Piecewise-smooth inverter clipping min(I_inc, eta * I_0) with 1e-10 rad bisection
//  - Keplerian eccentric orbits (e, varpi) with exact r^2 d(lambda)/dt = const weighting
//  - Analytical limiting formulas (Equinox Invariance, vacuum & Bessel small-eps0 shifts,
//    exact Leibniz slope at beta = phi, double clipping crossovers, polar-day closed form)

import { getGaussLegendre, integrateGL, bisectRoot, maximizeBrent1D, maximize2D } from './quadrature.js';

export const DEG = Math.PI / 180;
export const RAD = 180 / Math.PI;
export const I0_NOMINAL = 1000.0; // W m^-2 reference direct-normal irradiance scale
export const DAYS_PER_YEAR = 365.0;
export const VERNAL_EQUINOX_DAY = 80.0;
export const RAD_TO_KWH_DAY = 12.0 / Math.PI; // (24 h / 2*pi) * (1000 W/m^2 / 1000 W/kW)

/**
 * Convert continuous day-of-year d (Vernal Equinox at d = 80.0) to circular solar longitude lambda in [0, 2*pi).
 * @param {number} day
 * @returns {number}
 */
export function dayToLambda(day) {
    const raw = (2.0 * Math.PI * (day - VERNAL_EQUINOX_DAY)) / DAYS_PER_YEAR;
    return ((raw % (2.0 * Math.PI)) + 2.0 * Math.PI) % (2.0 * Math.PI);
}

/**
 * Solar declination delta(lambda, eps0) = arcsin(sin(eps0) * sin(lambda)).
 * @param {number} lambda Radians
 * @param {number} eps0 Obliquity in radians
 * @returns {number}
 */
export function solarDeclination(lambda, eps0) {
    const s = Math.sin(eps0) * Math.sin(lambda);
    return Math.asin(Math.max(-1, Math.min(1, s)));
}

/**
 * Keplerian orbital factors at true solar longitude lambda for eccentricity e and perihelion longitude varpi.
 * Returns invR2 = (a / r)^2 and timeWeight = (dt / T) / (dlambda / 2pi) = (1-e^2)^(3/2) / (1 + e cos(lam - varpi))^2.
 * Notice invR2 * timeWeight = (1 - e^2)^(-1/2) = const (Kepler's Second Law).
 */
export function keplerFactors(lambda, e = 0, varpi = 0) {
    if (!e || Math.abs(e) < 1e-15) {
        return { invR2: 1.0, timeWeight: 1.0, rOverA: 1.0 };
    }
    const oneMinusE2 = 1.0 - e * e;
    const fac = 1.0 + e * Math.cos(lambda - varpi);
    const rOverA = oneMinusE2 / fac;
    const invR2 = (fac * fac) / (oneMinusE2 * oneMinusE2);
    const timeWeight = Math.pow(oneMinusE2, 1.5) / (fac * fac);
    return { invR2, timeWeight, rOverA };
}

/**
 * Local ENU solar position at latitude phi, declination delta, hour angle omega.
 * Compass azimuth is measured clockwise from North (0 = N, pi/2 = E, pi = S, 3pi/2 = W).
 */
export function solarPosition(phi, delta, omega) {
    const sinPhi = Math.sin(phi);
    const cosPhi = Math.cos(phi);
    const sinDec = Math.sin(delta);
    const cosDec = Math.cos(delta);
    const sinW = Math.sin(omega);
    const cosW = Math.cos(omega);

    const sE = -cosDec * sinW;
    const sN = cosPhi * sinDec - sinPhi * cosDec * cosW;
    const sU = sinPhi * sinDec + cosPhi * cosDec * cosW;

    const clampedU = Math.max(-1.0, Math.min(1.0, sU));
    const h = Math.asin(clampedU);
    let azimuth = Math.atan2(sE, sN);
    if (azimuth < 0) azimuth += 2.0 * Math.PI;

    return { sinH: sU, h, azimuth, sE, sN, sU };
}

/**
 * Trigonometric coefficients for cos(theta_i) = C0 + C1 * cos(omega) + C2 * sin(omega).
 * Panel tilt beta from horizontal, panel azimuth gammaP from due South toward West (0 = S, +pi/2 = W).
 */
export function incidenceCoeffs(phi, delta, beta, gammaP = 0) {
    const sinPhi = Math.sin(phi);
    const cosPhi = Math.cos(phi);
    const sinDec = Math.sin(delta);
    const cosDec = Math.cos(delta);
    const sinB = Math.sin(beta);
    const cosB = Math.cos(beta);
    const sinG = Math.sin(gammaP);
    const cosG = Math.cos(gammaP);

    const C0 = sinDec * (sinPhi * cosB - cosPhi * sinB * cosG);
    const C1 = cosDec * (cosPhi * cosB + sinPhi * sinB * cosG);
    const C2 = cosDec * (sinB * sinG);
    return { C0, C1, C2 };
}

/**
 * Check whether solar azimuth A (in [0, 2pi)) falls inside sector [azMin, azMax].
 */
function inAzimuthSector(az, azMin, azMax) {
    if (azMin <= azMax) {
        return az >= azMin && az <= azMax;
    }
    return az >= azMin || az <= azMax;
}

/**
 * Check if Sun at (sinH, azimuth) is blocked by an optional horizon obstruction ridge.
 * ridge = { hObs, azMin, azMax } in radians.
 */
export function isObstructedByRidge(sinH, azimuth, ridge) {
    if (!ridge) return false;
    const sinObs = Math.sin(ridge.hObs);
    if (sinH >= sinObs) return false;
    return inAzimuthSector(azimuth, ridge.azMin, ridge.azMax);
}

/**
 * Solve C0 + C1*cos(w) + C2*sin(w) = 0 for all roots w in (wMin, wMax).
 */
function solveTrigLinearRoots(C0, C1, C2, wMin, wMax) {
    const R = Math.hypot(C1, C2);
    if (R < 1e-14) return [];
    const ratio = -C0 / R;
    if (ratio <= -1.0 || ratio >= 1.0) return [];
    const psi = Math.atan2(C2, C1);
    const d = Math.acos(ratio);
    const candidates = [psi - d, psi + d];
    const roots = [];
    for (let raw of candidates) {
        while (raw < -Math.PI) raw += 2.0 * Math.PI;
        while (raw > Math.PI) raw -= 2.0 * Math.PI;
        if (raw > wMin + 1e-11 && raw < wMax - 1e-11) {
            roots.push(raw);
        }
    }
    return roots;
}

/**
 * Find all exact hour-angle transitions in (wMin, wMax) where the Sun crosses
 * either the top elevation hObs or the azimuth side walls azMin/azMax of a ridge.
 */
function findRidgeTransitions(phi, delta, wMin, wMax, ridge) {
    if (!ridge) return [];
    const sinPhi = Math.sin(phi);
    const cosPhi = Math.cos(phi);
    const sinDec = Math.sin(delta);
    const cosDec = Math.cos(delta);
    const transitions = [];

    // 1. Elevation boundary: sin(h) = sin(hObs)
    const sinObs = Math.sin(ridge.hObs);
    if (Math.abs(cosPhi * cosDec) > 1e-14) {
        const cosW = (sinObs - sinPhi * sinDec) / (cosPhi * cosDec);
        if (cosW > -1.0 && cosW < 1.0) {
            const wh = Math.acos(cosW);
            if (-wh > wMin + 1e-11 && -wh < wMax - 1e-11) transitions.push(-wh);
            if (wh > wMin + 1e-11 && wh < wMax - 1e-11) transitions.push(wh);
        }
    }

    // 2. Azimuth boundaries: sE * cos(A) - sN * sin(A) = 0 with forward half-plane sE*sin(A) + sN*cos(A) > 0
    for (const A of [ridge.azMin, ridge.azMax]) {
        const sinA = Math.sin(A);
        const cosA = Math.cos(A);
        const K0 = -cosPhi * sinDec * sinA;
        const K1 = sinPhi * cosDec * sinA;
        const K2 = -cosDec * cosA;
        const azRoots = solveTrigLinearRoots(K0, K1, K2, wMin, wMax);
        for (const wRoot of azRoots) {
            const pos = solarPosition(phi, delta, wRoot);
            if (pos.sE * sinA + pos.sN * cosA > 0) {
                transitions.push(wRoot);
            }
        }
    }

    return transitions;
}

/**
 * Evaluate instantaneous dimensionless direct-beam irradiance I_inc / I_0 and clipped output P / I_0
 * at a single hour angle omega.
 */
export function evaluateInstantaneous({
    phi,
    delta,
    beta,
    gammaP = 0,
    tau0 = 0.25,
    eta = 10.0,
    invR2 = 1.0,
    ridge = null,
    omega
}) {
    const pos = solarPosition(phi, delta, omega);
    if (pos.sinH <= 1e-12) {
        return { ...pos, cosTheta: 0, airmass: Infinity, unclipped: 0, power: 0, obstructed: false, clipped: false };
    }
    const { C0, C1, C2 } = incidenceCoeffs(phi, delta, beta, gammaP);
    const cosTheta = C0 + C1 * Math.cos(omega) + C2 * Math.sin(omega);
    const obstructed = isObstructedByRidge(pos.sinH, pos.azimuth, ridge);
    const airmass = 1.0 / pos.sinH;

    if (obstructed || cosTheta <= 0) {
        return { ...pos, cosTheta: Math.max(0, cosTheta), airmass, unclipped: 0, power: 0, obstructed, clipped: false };
    }

    const atten = tau0 > 0 ? Math.exp(-tau0 * airmass) : 1.0;
    const unclipped = invR2 * atten * cosTheta;
    const clipped = unclipped > eta;
    const power = clipped ? eta : unclipped;
    return { ...pos, cosTheta, airmass, unclipped, power, obstructed: false, clipped };
}

/**
 * Compute sunrise/sunset half-daylight hour angle omega0 in [0, pi].
 */
export function sunriseHourAngle(phi, delta) {
    const cosPhi = Math.cos(phi);
    const cosDec = Math.cos(delta);
    if (Math.abs(cosPhi * cosDec) < 1e-15) {
        return Math.sin(phi) * Math.sin(delta) > 0 ? Math.PI : 0.0;
    }
    const arg = -Math.tan(phi) * Math.tan(delta);
    if (arg <= -1.0) return Math.PI; // Polar day
    if (arg >= 1.0) return 0.0;      // Polar night
    return Math.acos(arg);
}

/**
 * Compute daily energy yield (in dimensionless radian integral & kWh/m^2/day at I0 = 1000 W/m^2)
 * using dynamic 32-point open Gauss-Legendre quadrature with exact kink splitting to 1e-10 rad.
 */
export function computeDailyYield({
    phi,
    delta,
    beta,
    gammaP = 0,
    tau0 = 0.25,
    eta = 10.0,
    invR2 = 1.0,
    ridge = null,
    glOrder = 32
}) {
    const omega0 = sunriseHourAngle(phi, delta);
    if (omega0 <= 1e-14) {
        return { yieldRad: 0.0, yieldKwh: 0.0, omega0: 0.0 };
    }

    const sinPhi = Math.sin(phi);
    const cosPhi = Math.cos(phi);
    const sinDec = Math.sin(delta);
    const cosDec = Math.cos(delta);
    const { C0, C1, C2 } = incidenceCoeffs(phi, delta, beta, gammaP);
    const { nodes, weights } = getGaussLegendre(glOrder);

    // Fast symmetric path: gammaP == 0, no ridge, phi >= 0 (so sinH and cosTheta both strictly decrease on [0, omega0])
    if (Math.abs(gammaP) < 1e-13 && !ridge && phi >= 0 && C1 >= 0) {
        let omegaC = Math.PI;
        if (C1 < 1e-15) {
            if (C0 <= 0) return { yieldRad: 0.0, yieldKwh: 0.0, omega0 };
        } else {
            const c = -C0 / C1;
            if (c >= 1.0) return { yieldRad: 0.0, yieldKwh: 0.0, omega0 };
            if (c > -1.0) omegaC = Math.acos(c);
        }

        const wMax = Math.min(omega0, omegaC);
        if (wMax <= 1e-14) return { yieldRad: 0.0, yieldKwh: 0.0, omega0 };

        const evalI = (w) => {
            const cosW = Math.cos(w);
            const sh = sinPhi * sinDec + cosPhi * cosDec * cosW;
            if (sh <= 1e-12) return 0.0;
            const ci = C0 + C1 * cosW;
            if (ci <= 0.0) return 0.0;
            return tau0 > 0 ? invR2 * Math.exp(-tau0 / sh) * ci : invR2 * ci;
        };

        const integrateOver = (a, b) => {
            if (b - a <= 1e-14) return 0.0;
            // For ultra-thin atmospheres (0 < tau0 < 0.05), resolve the grazing-horizon boundary layer
            // of width ~ u = tau0 / cos(phi) near wMax with geometric panel refinement.
            if (tau0 > 0 && tau0 < 0.05 && cosPhi > 1e-6) {
                const uScale = tau0 / cosPhi;
                const splits = [a];
                for (const mult of [500, 50, 5]) {
                    const pt = b - mult * uScale;
                    if (pt > a + 1e-12 && pt < b - 1e-12) splits.push(pt);
                }
                splits.push(b);
                let acc = 0.0;
                for (let s = 0; s < splits.length - 1; s++) {
                    const sa = splits[s];
                    const sb = splits[s + 1];
                    const mid = 0.5 * (sa + sb);
                    const half = 0.5 * (sb - sa);
                    let sum = 0.0;
                    for (let i = 0; i < glOrder; i++) {
                        sum += weights[i] * evalI(mid + half * nodes[i]);
                    }
                    acc += half * sum;
                }
                return acc;
            }
            const mid = 0.5 * (a + b);
            const half = 0.5 * (b - a);
            let sum = 0.0;
            for (let i = 0; i < glOrder; i++) {
                sum += weights[i] * evalI(mid + half * nodes[i]);
            }
            return half * sum;
        };

        let integralHalf = 0.0;
        const canClip = eta < invR2 + 1e-12;
        if (canClip) {
            const iNoon = evalI(0.0);
            if (iNoon > eta) {
                const iEdge = evalI(wMax - 1e-12);
                if (iEdge >= eta) {
                    // Entire front-lit interval is clipped
                    integralHalf = eta * wMax;
                } else {
                    // Unique clipping kink omega_s in (0, wMax) via bisection to 1e-10 rad
                    const ws = bisectRoot((w) => evalI(w) - eta, 0.0, wMax, 1e-10);
                    // Clipped portion [0, ws] integrates analytically to eta * ws!
                    integralHalf = eta * ws + integrateOver(ws, wMax);
                }
            } else {
                integralHalf = integrateOver(0.0, wMax);
            }
        } else {
            integralHalf = integrateOver(0.0, wMax);
        }

        const yieldRad = 2.0 * integralHalf;
        return { yieldRad, yieldKwh: yieldRad * RAD_TO_KWH_DAY, omega0 };
    }

    // General asymmetric path (arbitrary gammaP, ridge obstructions, or southern hemisphere)
    const breakpoints = [-omega0, omega0];

    // Add exact panel-backside cutoff roots
    const panelRoots = solveTrigLinearRoots(C0, C1, C2, -omega0, omega0);
    for (const r of panelRoots) breakpoints.push(r);

    // Add exact horizon ridge transitions
    if (ridge) {
        const ridgeRoots = findRidgeTransitions(phi, delta, -omega0, omega0, ridge);
        for (const r of ridgeRoots) breakpoints.push(r);
    }

    breakpoints.sort((a, b) => a - b);
    const uniqueBreaks = [breakpoints[0]];
    for (let i = 1; i < breakpoints.length; i++) {
        if (breakpoints[i] - uniqueBreaks[uniqueBreaks.length - 1] > 1e-11) {
            uniqueBreaks.push(breakpoints[i]);
        }
    }

    const evalSmoothI = (w) => {
        const cosW = Math.cos(w);
        const sinW = Math.sin(w);
        const sh = sinPhi * sinDec + cosPhi * cosDec * cosW;
        if (sh <= 1e-12) return 0.0;
        const ci = C0 + C1 * cosW + C2 * sinW;
        if (ci <= 0.0) return 0.0;
        return tau0 > 0 ? invR2 * Math.exp(-tau0 / sh) * ci : invR2 * ci;
    };

    const canClip = eta < invR2 + 1e-12;
    let totalRad = 0.0;

    for (let k = 0; k < uniqueBreaks.length - 1; k++) {
        const a = uniqueBreaks[k];
        const b = uniqueBreaks[k + 1];
        if (b - a <= 1e-12) continue;

        // Visibility and front-side sign are constant across (a, b); test midpoint
        const mid = 0.5 * (a + b);
        const ciMid = C0 + C1 * Math.cos(mid) + C2 * Math.sin(mid);
        if (ciMid <= 0.0) continue;

        if (ridge) {
            const posMid = solarPosition(phi, delta, mid);
            if (isObstructedByRidge(posMid.sinH, posMid.azimuth, ridge)) continue;
        }

        // Split further at any inverter-clipping crossings inside (a, b)
        const subSplits = [a];
        if (canClip) {
            const nScan = 16;
            let prevW = a + 1e-11 * (b - a);
            let prevF = evalSmoothI(prevW) - eta;
            for (let s = 1; s <= nScan; s++) {
                const curW = s === nScan ? b - 1e-11 * (b - a) : a + ((b - a) * s) / nScan;
                const curF = evalSmoothI(curW) - eta;
                if ((prevF > 0 && curF < 0) || (prevF < 0 && curF > 0)) {
                    const root = bisectRoot((w) => evalSmoothI(w) - eta, prevW, curW, 1e-10);
                    subSplits.push(root);
                }
                prevW = curW;
                prevF = curF;
            }
        }
        subSplits.push(b);

        for (let m = 0; m < subSplits.length - 1; m++) {
            const sa = subSplits[m];
            const sb = subSplits[m + 1];
            const span = sb - sa;
            if (span <= 1e-12) continue;

            if (canClip) {
                const smid = 0.5 * (sa + sb);
                if (evalSmoothI(smid) >= eta) {
                    totalRad += eta * span;
                    continue;
                }
            }

            const smid = 0.5 * (sa + sb);
            const shalf = 0.5 * span;
            let sum = 0.0;
            for (let i = 0; i < glOrder; i++) {
                const val = evalSmoothI(smid + shalf * nodes[i]);
                sum += weights[i] * (canClip && val > eta ? eta : val);
            }
            totalRad += shalf * sum;
        }
    }

    return { yieldRad: totalRad, yieldKwh: totalRad * RAD_TO_KWH_DAY, omega0 };
}

/**
 * Compute full annual energy yield over solar longitude lambda in [0, 2*pi).
 * Uses periodic midpoint quadrature (Nlam = 64 default; < 1 ms runtime in modern JS engines).
 */
export function computeAnnualYield({
    phi,
    eps0 = 23.44 * DEG,
    beta,
    gammaP = 0,
    tau0 = 0.25,
    tauFn = null,
    eta = 10.0,
    e = 0.0,
    varpi = 0.0,
    ridge = null,
    nLam = 64,
    glOrder = 32
}) {
    let meanDailyRad = 0.0;
    const dLam = (2.0 * Math.PI) / nLam;

    for (let k = 0; k < nLam; k++) {
        const lam = (k + 0.5) * dLam;
        const delta = solarDeclination(lam, eps0);
        const { invR2, timeWeight } = keplerFactors(lam, e, varpi);
        const tauHere = tauFn ? tauFn(lam) : tau0;
        const { yieldRad } = computeDailyYield({
            phi,
            delta,
            beta,
            gammaP,
            tau0: tauHere,
            eta,
            invR2,
            ridge,
            glOrder
        });
        meanDailyRad += timeWeight * yieldRad;
    }

    meanDailyRad /= nLam;
    const meanDailyKwh = meanDailyRad * RAD_TO_KWH_DAY;
    const annualKwh = meanDailyKwh * DAYS_PER_YEAR;
    const meanPowerFraction = meanDailyRad / (2.0 * Math.PI); // Dimensionless <P> / I0
    return { annualKwh, meanDailyKwh, meanDailyRad, meanPowerFraction };
}

/**
 * 1D Optimization of beta in [0, pi/2] using Brent's method (< 0.0005 deg accuracy).
 */
export function optimizeTilt1D(params, tolRad = 1e-5) {
    const res = maximizeBrent1D(
        (beta) => computeAnnualYield({ ...params, beta }).annualKwh,
        0.0,
        0.5 * Math.PI,
        tolRad,
        14
    );
    return { betaOpt: res.x, betaOptDeg: res.x * RAD, annualKwh: res.value };
}

/**
 * 2D Optimization of (beta, gammaP) over [0, pi/2] x [-pi/2, pi/2] via Nelder-Mead + Brent polish.
 */
export function optimizeOrientation2D(params, tolRad = 2e-5) {
    const res = maximize2D(
        (beta, gammaP) => computeAnnualYield({ ...params, beta, gammaP }).annualKwh,
        [0.0, 0.5 * Math.PI],
        [-0.5 * Math.PI, 0.5 * Math.PI],
        tolRad
    );
    return {
        betaOpt: res.x,
        betaOptDeg: res.x * RAD,
        gammaOpt: res.y,
        gammaOptDeg: res.y * RAD,
        annualKwh: res.value
    };
}

// ============================================================================
// ANALYTICAL SPECIAL FUNCTIONS & LIMITING THEOREMS (POTM PARTS 1–3)
// ============================================================================

/**
 * Modified Bessel function of the second kind K_1(u) = int_0^infty cosh(s) exp(-u cosh(s)) ds
 * and Bickley-Naylor integral Ki_2(u) = int_0^(pi/2) cos(w) exp(-u sec(w)) dw = int_0^infty exp(-u cosh(s)) / cosh^2(s) ds.
 * Doubly-exponential decay in s gives ~1e-15 accuracy via 32-pt Gauss-Legendre for all u > 0.
 */
export function computeBesselIntegrals(u) {
    if (u <= 0) {
        return { K0: Infinity, K1: Infinity, Ki2: 1.0, uK1OverKi2: 1.0 };
    }
    const sMax = Math.acosh(1.0 + 42.0 / u);
    // Split [0, sMax] into two sub-intervals for extra precision at tiny u
    const sMid = Math.min(2.0, 0.25 * sMax);
    const evalPair = (fn) => integrateGL(fn, 0.0, sMid, 32) + integrateGL(fn, sMid, sMax, 32);

    const K0 = evalPair((s) => Math.exp(-u * Math.cosh(s)));
    const K1 = evalPair((s) => {
        const cs = Math.cosh(s);
        return cs * Math.exp(-u * cs);
    });
    const Ki2 = evalPair((s) => {
        const cs = Math.cosh(s);
        return Math.exp(-u * cs) / (cs * cs);
    });
    return { K0, K1, Ki2, uK1OverKi2: (u * K1) / Ki2 };
}

/**
 * Analytical small-obliquity prediction for optimal tilt (Parts 1b & 1c):
 *  - Vacuum (tau0 == 0): beta_opt = phi - (1/4) eps0^2 tan(phi) + O(eps0^4)
 *  - Fixed atmosphere (tau0 > 0, xi = tau0 / (eps0 sin(phi)) >> 1):
 *      beta_opt = phi - (1/2) eps0^2 tan(phi) * (u K_1(u) / Ki_2(u)) + O(eps0^4), u = tau0 / cos(phi)
 */
export function analyticalSmallEpsOptTilt(phi, eps0, tau0) {
    const tanPhi = Math.tan(phi);
    const vacuumBeta = phi - 0.25 * eps0 * eps0 * tanPhi;
    if (tau0 <= 0) {
        return {
            betaApprox: Math.max(0, vacuumBeta),
            vacuumBeta: Math.max(0, vacuumBeta),
            u: 0,
            besselFactor: 1.0,
            xi: 0
        };
    }
    const u = tau0 / Math.cos(phi);
    const { uK1OverKi2 } = computeBesselIntegrals(u);
    const besselBeta = phi - 0.5 * eps0 * eps0 * tanPhi * uK1OverKi2;
    const xi = eps0 > 0 && Math.sin(phi) > 0 ? tau0 / (eps0 * Math.sin(phi)) : Infinity;
    return {
        betaApprox: Math.max(0, besselBeta),
        vacuumBeta: Math.max(0, vacuumBeta),
        u,
        besselFactor: uK1OverKi2,
        xi
    };
}

/**
 * Exact analytical Leibniz derivative d(E_yr)/d(beta) evaluated at beta = phi (gammaP = 0, unobstructed).
 * Demonstrates that orbital eccentricity (e, varpi) enters ONLY through the moving clipping limit omega_s(lambda, phi)!
 * Returns derivative in kWh m^-2 yr^-1 rad^-1.
 */
export function analyticalSlopeAtLatitude({
    phi,
    eps0,
    tau0 = 0.25,
    eta = 10.0,
    e = 0.0,
    varpi = 0.0,
    nLam = 64,
    glOrder = 32
}) {
    const sinPhi = Math.sin(phi);
    const cosPhi = Math.cos(phi);
    const dLam = (2.0 * Math.PI) / nLam;
    const invSqrt1mE2 = 1.0 / Math.sqrt(1.0 - e * e);
    const { nodes, weights } = getGaussLegendre(glOrder);

    let sumLam = 0.0;
    for (let k = 0; k < nLam; k++) {
        const lam = (k + 0.5) * dLam;
        const delta = solarDeclination(lam, eps0);
        const sinDec = Math.sin(delta);
        const cosDec = Math.cos(delta);
        const omega0 = sunriseHourAngle(phi, delta);
        if (omega0 <= 1e-14) continue;

        // At beta = phi, panel backside cutoff is strictly omega_c = pi/2
        const wEff = Math.min(omega0, 0.5 * Math.PI);
        const { invR2 } = keplerFactors(lam, e, varpi);

        const evalI = (w) => {
            const sh = sinPhi * sinDec + cosPhi * cosDec * Math.cos(w);
            if (sh <= 1e-12) return 0.0;
            const ci = cosDec * Math.cos(w);
            return tau0 > 0 ? invR2 * Math.exp(-tau0 / sh) * ci : invR2 * ci;
        };

        let wLow = 0.0;
        if (eta < invR2 + 1e-12 && evalI(0.0) > eta) {
            if (evalI(wEff - 1e-12) >= eta) {
                wLow = wEff;
            } else {
                wLow = bisectRoot((w) => evalI(w) - eta, 0.0, wEff, 1e-10);
            }
        }

        if (wEff - wLow > 1e-13) {
            const splits = [wLow];
            if (tau0 > 0 && tau0 < 0.05 && cosPhi > 1e-6) {
                const uScale = tau0 / cosPhi;
                for (const mult of [500, 50, 5]) {
                    const pt = wEff - mult * uScale;
                    if (pt > wLow + 1e-12 && pt < wEff - 1e-12) splits.push(pt);
                }
            }
            splits.push(wEff);

            let intVal = 0.0;
            for (let sp = 0; sp < splits.length - 1; sp++) {
                const sa = splits[sp];
                const sb = splits[sp + 1];
                const mid = 0.5 * (sa + sb);
                const half = 0.5 * (sb - sa);
                let s = 0.0;
                for (let i = 0; i < glOrder; i++) {
                    const w = mid + half * nodes[i];
                    const sh = sinPhi * sinDec + cosPhi * cosDec * Math.cos(w);
                    if (sh > 1e-12) {
                        s += weights[i] * (tau0 > 0 ? Math.exp(-tau0 / sh) : 1.0);
                    }
                }
                intVal += half * s;
            }
            // d(cos theta_i)/d(beta) at beta = phi is -sin(delta), and invR2 * timeWeight = (1-e^2)^(-1/2)
            sumLam += -2.0 * sinDec * intVal;
        }
    }

    const dMeanDailyRad = (invSqrt1mE2 * sumLam) / nLam;
    return dMeanDailyRad * RAD_TO_KWH_DAY * DAYS_PER_YEAR;
}

/**
 * Locate exact clipping crossover thresholds eta where dE_yr/dbeta|_{beta=phi} = 0 (i.e. beta_opt = phi).
 * Returns sorted array of crossover thresholds [eta_minus, eta_plus] (empty if beta_opt never crosses phi).
 */
export function findClippingCrossovers({ phi, eps0, tau0, e = 0.0, varpi = 0.0, nLam = 64 }) {
    const { invR2: maxInvR2 } = keplerFactors(varpi, e, varpi);
    const etaMax = Math.min(2.5, maxInvR2 * 1.05);
    const nScan = 45;
    const roots = [];
    let prevEta = 0.02;
    let prevVal = analyticalSlopeAtLatitude({ phi, eps0, tau0, eta: prevEta, e, varpi, nLam });

    for (let i = 1; i <= nScan; i++) {
        const curEta = 0.02 + ((etaMax - 0.02) * i) / nScan;
        const curVal = analyticalSlopeAtLatitude({ phi, eps0, tau0, eta: curEta, e, varpi, nLam });
        if ((prevVal > 0 && curVal < 0) || (prevVal < 0 && curVal > 0)) {
            const root = bisectRoot(
                (eta) => analyticalSlopeAtLatitude({ phi, eps0, tau0, eta, e, varpi, nLam }),
                prevEta,
                curEta,
                1e-8
            );
            roots.push(root);
        }
        prevEta = curEta;
        prevVal = curVal;
    }
    return roots;
}

/**
 * Exact closed-form vacuum daily yield (radian-units) during polar day (delta > pi/2 - phi, gammaP = 0).
 *  - If phi - beta >= pi/2 - delta (sun stays in front of panel all 24h):
 *      E_day = 2 * pi * sin(delta) * sin(phi - beta)
 *  - Otherwise (panel-backside cutoff omega_c = arccos(-tan(delta) * tan(phi - beta)) < pi):
 *      E_day = 2 * [ omega_c * sin(delta) * sin(phi - beta) + sin(omega_c) * cos(delta) * cos(phi - beta) ]
 */
export function analyticalPolarDayVacuumYield(phi, delta, beta) {
    const sinDec = Math.sin(delta);
    const cosDec = Math.cos(delta);
    const sinPB = Math.sin(phi - beta);
    const cosPB = Math.cos(phi - beta);

    const c = -Math.tan(delta) * Math.tan(phi - beta);
    if (c <= -1.0) {
        return {
            yieldRad: 2.0 * Math.PI * sinDec * sinPB,
            omegaC: Math.PI,
            regime: '24h_front_lit'
        };
    }
    if (c >= 1.0) {
        return { yieldRad: 0.0, omegaC: 0.0, regime: 'back_lit' };
    }
    const omegaC = Math.acos(c);
    const yieldRad = 2.0 * (omegaC * sinDec * sinPB + Math.sin(omegaC) * cosDec * cosPB);
    return { yieldRad, omegaC, regime: 'backside_cutoff' };
}
