// js/solar_lab/station_provider.js
// Isolated Virtual Station telemetry provider for POTM #2 (Parts 4–5).
//
// SECURITY ARCHITECTURE NOTE:
// Supernova Guide is currently hosted as a 100% static GitHub Pages site (supernovaguide.com)
// with Firebase Auth + Realtime Database only (no Firebase Cloud Functions or Cloudflare Workers).
// Therefore, client-side JavaScript cannot cryptographically conceal parameters from an adversary
// inspecting source bundles in DevTools. We explicitly do NOT rely on fragile obfuscation:
//  1. All Real Station parameters are isolated in this single module behind an async query API
//     (queryDiurnalTelemetry / queryAnnualMeter) that can be pointed at a rate-limited serverless
//     endpoint (Cloudflare Worker or Firebase HTTPS Function) via configureStationEndpoint(url)
//     without touching any UI or physics code.
//  2. The UI never displays, labels, or attaches hidden station parameters to DOM attributes.
//  3. POTM #2 grading (Parts 4–5) requires competitors to submit full diagnostic derivations
//     (cardinal-date Langley plots, azimuth/elevation jump mapping, and 2D sweep justification)
//     rather than a single unverified numeric answer.

import {
    DEG,
    RAD,
    I0_NOMINAL,
    DAYS_PER_YEAR,
    dayToLambda,
    solarDeclination,
    evaluateInstantaneous,
    computeDailyYield,
    computeAnnualYield,
    sunriseHourAngle
} from './engine.js';

/**
 * Public nominal station specifications disclosed in the POTM #2 problem statement.
 */
export const STATION_BASELINE = Object.freeze({
    stationCode: 'SNV-SOL-02',
    phiDeg: 42.0,
    eps0Deg: 23.44,
    tauIdeal: 0.22,
    etaIdeal: 1.0,
    i0Nominal: I0_NOMINAL,
    daysPerYear: DAYS_PER_YEAR
});

/**
 * Cardinal dates producing exact solar longitudes lambda = 0, 90, 180, 270 deg
 * under the circular 365-day calendar (Vernal Equinox at d = 80.00).
 */
export const CARDINAL_DAYS = Object.freeze([
    { label: 'Vernal Equinox', shortLabel: 'VE (λ=0°)', day: 80.0, lambdaDeg: 0 },
    { label: 'Summer Solstice', shortLabel: 'SS (λ=90°)', day: 171.25, lambdaDeg: 90 },
    { label: 'Autumnal Equinox', shortLabel: 'AE (λ=180°)', day: 262.5, lambdaDeg: 180 },
    { label: 'Winter Solstice', shortLabel: 'WS (λ=270°)', day: 353.75, lambdaDeg: 270 }
]);

// ============================================================================
// ISOLATED REAL-STATION PHYSICAL MODEL (BACKEND-MIGRATABLE)
// ============================================================================
const REAL_STATION_INTERNAL = Object.freeze({
    // Anomaly 1: Seasonally modulated zenith optical depth tau_0(lambda) = tauBase + deltaTau * cos(lambda - lambda0)
    tauBase: 0.24,
    deltaTau: 0.14,
    lambda0Deg: 135.0,
    // Anomaly 2: Asymmetric eastern horizon ridge spanning [azMin, azMax] clockwise from North up to elevation hObs
    ridge: Object.freeze({
        hObsDeg: 22.0,
        azMinDeg: 72.0,
        azMaxDeg: 152.0
    })
});

let remoteEndpointUrl = null;

/**
 * Optional hook to route Real Station telemetry queries to a serverless API endpoint
 * (e.g., Cloudflare Worker or Firebase Cloud Function) once backend hosting is enabled.
 * @param {string|null} url
 */
export function configureStationEndpoint(url) {
    remoteEndpointUrl = url || null;
}

function realStationTau(lambdaRad) {
    const lam0 = REAL_STATION_INTERNAL.lambda0Deg * DEG;
    return REAL_STATION_INTERNAL.tauBase + REAL_STATION_INTERNAL.deltaTau * Math.cos(lambdaRad - lam0);
}

function getRealStationRidgeRad() {
    return {
        hObs: REAL_STATION_INTERNAL.ridge.hObsDeg * DEG,
        azMin: REAL_STATION_INTERNAL.ridge.azMinDeg * DEG,
        azMax: REAL_STATION_INTERNAL.ridge.azMaxDeg * DEG
    };
}

/**
 * Deterministic Mulberry32 PRNG + Box-Muller transform for reproducible realistic pyranometer noise.
 */
function createSeededGaussian(seedInt) {
    let a = seedInt >>> 0;
    const rand = () => {
        a |= 0;
        a = (a + 0x6d2b79f5) | 0;
        let t = Math.imul(a ^ (a >>> 15), 1 | a);
        t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t;
        return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
    };
    return () => {
        const u1 = Math.max(1e-12, rand());
        const u2 = rand();
        return Math.sqrt(-2.0 * Math.log(u1)) * Math.cos(2.0 * Math.PI * u2);
    };
}

/**
 * Query diurnal telemetry P(t) for a specified day, panel tilt betaDeg, and panel azimuth gammaDeg.
 * Compares Real Station output against the Ideal Baseline Model without leaking internal parameters.
 */
export async function queryDiurnalTelemetry({
    day = 80.0,
    betaDeg = 42.0,
    gammaDeg = 0.0,
    noisy = false,
    noiseSigmaRel = 0.012,
    sampleCount = 289
}) {
    if (remoteEndpointUrl) {
        const res = await fetch(`${remoteEndpointUrl}/diurnal`, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ day, betaDeg, gammaDeg, noisy, sampleCount })
        });
        if (!res.ok) throw new Error(`Station endpoint error: ${res.status}`);
        return res.json();
    }

    const phi = STATION_BASELINE.phiDeg * DEG;
    const eps0 = STATION_BASELINE.eps0Deg * DEG;
    const beta = betaDeg * DEG;
    const gammaP = gammaDeg * DEG;
    const lambda = dayToLambda(day);
    const delta = solarDeclination(lambda, eps0);
    const tauReal = realStationTau(lambda);
    const ridge = getRealStationRidgeRad();
    const omega0 = sunriseHourAngle(phi, delta);

    const seed = Math.round(day * 100) * 73856093 ^ Math.round(betaDeg * 100) * 19349663 ^ Math.round((gammaDeg + 180) * 100) * 83492791;
    const nextGauss = createSeededGaussian(seed);

    const points = [];
    for (let i = 0; i < sampleCount; i++) {
        const solarHour = (24.0 * i) / (sampleCount - 1);
        const omega = ((solarHour - 12.0) * Math.PI) / 12.0;

        const idealEval = evaluateInstantaneous({
            phi,
            delta,
            beta,
            gammaP,
            tau0: STATION_BASELINE.tauIdeal,
            eta: STATION_BASELINE.etaIdeal,
            invR2: 1.0,
            ridge: null,
            omega
        });

        const stationEval = evaluateInstantaneous({
            phi,
            delta,
            beta,
            gammaP,
            tau0: tauReal,
            eta: STATION_BASELINE.etaIdeal,
            invR2: 1.0,
            ridge,
            omega
        });

        const idealW = idealEval.power * I0_NOMINAL;
        let stationW = stationEval.power * I0_NOMINAL;
        if (noisy && stationW > 0) {
            const z = nextGauss();
            stationW = Math.max(0, stationW * (1.0 + noiseSigmaRel * z));
        }

        points.push({
            solarHour,
            omega,
            hDeg: idealEval.h * RAD,
            azDeg: idealEval.azimuth * RAD,
            sinH: idealEval.sinH,
            airmass: idealEval.airmass,
            cosTheta: idealEval.cosTheta,
            idealPowerW: idealW,
            stationPowerW: stationW,
            residualW: stationW - idealW
        });
    }

    const idealDay = computeDailyYield({
        phi,
        delta,
        beta,
        gammaP,
        tau0: STATION_BASELINE.tauIdeal,
        eta: STATION_BASELINE.etaIdeal,
        invR2: 1.0,
        ridge: null
    });

    const stationDay = computeDailyYield({
        phi,
        delta,
        beta,
        gammaP,
        tau0: tauReal,
        eta: STATION_BASELINE.etaIdeal,
        invR2: 1.0,
        ridge
    });

    // Peak noon/max metrics
    let peakIdealW = 0;
    let peakStationW = 0;
    let peakStationHour = 12.0;
    for (const pt of points) {
        if (pt.idealPowerW > peakIdealW) peakIdealW = pt.idealPowerW;
        if (pt.stationPowerW > peakStationW) {
            peakStationW = pt.stationPowerW;
            peakStationHour = pt.solarHour;
        }
    }

    return {
        day,
        lambdaDeg: lambda * RAD,
        deltaDeg: delta * RAD,
        sunriseHour: 12.0 - (omega0 * 12.0) / Math.PI,
        sunsetHour: 12.0 + (omega0 * 12.0) / Math.PI,
        betaDeg,
        gammaDeg,
        noisy,
        idealDailyKwh: idealDay.yieldKwh,
        stationDailyKwh: stationDay.yieldKwh,
        dailyResidualKwh: stationDay.yieldKwh - idealDay.yieldKwh,
        peakIdealW,
        peakStationW,
        peakStationHour,
        points
    };
}

/**
 * Query annual energy meter at a single candidate panel orientation (betaDeg, gammaDeg).
 * Allows competitors to perform manual 2D orientation sweeps without exposing an auto-solver.
 */
export async function queryAnnualMeter({ betaDeg = 42.0, gammaDeg = 0.0, nLam = 72 }) {
    if (remoteEndpointUrl) {
        const res = await fetch(`${remoteEndpointUrl}/annual`, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ betaDeg, gammaDeg })
        });
        if (!res.ok) throw new Error(`Station endpoint error: ${res.status}`);
        return res.json();
    }

    const phi = STATION_BASELINE.phiDeg * DEG;
    const eps0 = STATION_BASELINE.eps0Deg * DEG;
    const beta = betaDeg * DEG;
    const gammaP = gammaDeg * DEG;
    const ridge = getRealStationRidgeRad();

    const idealRes = computeAnnualYield({
        phi,
        eps0,
        beta,
        gammaP,
        tau0: STATION_BASELINE.tauIdeal,
        eta: STATION_BASELINE.etaIdeal,
        e: 0.0,
        varpi: 0.0,
        ridge: null,
        nLam
    });

    const stationRes = computeAnnualYield({
        phi,
        eps0,
        beta,
        gammaP,
        tauFn: realStationTau,
        eta: STATION_BASELINE.etaIdeal,
        e: 0.0,
        varpi: 0.0,
        ridge,
        nLam
    });

    return {
        betaDeg,
        gammaDeg,
        idealAnnualKwh: idealRes.annualKwh,
        stationAnnualKwh: stationRes.annualKwh,
        deltaKwh: stationRes.annualKwh - idealRes.annualKwh,
        deltaPct: idealRes.annualKwh > 0 ? ((stationRes.annualKwh - idealRes.annualKwh) / idealRes.annualKwh) * 100 : 0
    };
}

/**
 * Audit-only accessor for automated mathematical verification scripts (scripts/verify_solar_potm.mjs).
 * Never imported by UI components or public HTML pages.
 */
export function __auditOnlyStationInternals() {
    return {
        baseline: STATION_BASELINE,
        hidden: REAL_STATION_INTERNAL,
        tauFn: realStationTau,
        ridgeRad: getRealStationRidgeRad()
    };
}
