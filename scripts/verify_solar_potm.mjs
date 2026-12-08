#!/usr/bin/env node
// scripts/verify_solar_potm.mjs
// Automated mathematical & numerical audit for POTM #2 (Solar Panel Optimal Tilt).
// Imports the EXACT browser ES modules (quadrature.js, engine.js, station_provider.js)
// to guarantee 100% agreement between the LaTeX solution key and the interactive site engine.

import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import { performance } from 'node:perf_hooks';
import { getGaussLegendre, integrateGL } from '../js/solar_lab/quadrature.js';
import {
    DEG,
    RAD,
    I0_NOMINAL,
    DAYS_PER_YEAR,
    RAD_TO_KWH_DAY,
    dayToLambda,
    solarDeclination,
    solarPosition,
    computeDailyYield,
    computeAnnualYield,
    optimizeTilt1D,
    optimizeOrientation2D,
    computeBesselIntegrals,
    analyticalSmallEpsOptTilt,
    analyticalSlopeAtLatitude,
    findClippingCrossovers,
    analyticalPolarDayVacuumYield
} from '../js/solar_lab/engine.js';
import {
    STATION_BASELINE,
    CARDINAL_DAYS,
    queryDiurnalTelemetry,
    queryAnnualMeter,
    __auditOnlyStationInternals
} from '../js/solar_lab/station_provider.js';

let passCount = 0;
const resultsSummary = {};

function check(name, condition, detail = '') {
    if (!condition) {
        console.error(`FAIL: ${name} ${detail ? '— ' + detail : ''}`);
        process.exitCode = 1;
        throw new Error(`Verification failed: ${name} (${detail})`);
    }
    passCount++;
    console.log(`PASS [${String(passCount).padStart(2, '0')}] ${name}${detail ? ' | ' + detail : ''}`);
}

console.log('========================================================================');
console.log(' SUPERNOVA POTM #2 — AUTOMATED MATHEMATICAL & ENGINE VERIFICATION SUITE ');
console.log('========================================================================\n');

// ----------------------------------------------------------------------------
// 1. Dynamic 32-Point Gauss-Legendre Verification
// ----------------------------------------------------------------------------
console.log('--- 1. Dynamic 32-Point Gauss-Legendre Quadrature ---');
{
    const { nodes, weights } = getGaussLegendre(32);
    let wSum = 0;
    let maxNodeAbs = 0;
    for (let i = 0; i < 32; i++) {
        wSum += weights[i];
        maxNodeAbs = Math.max(maxNodeAbs, Math.abs(nodes[i]));
    }
    check('GL-32 weights sum to 2.0', Math.abs(wSum - 2.0) < 1e-14, `sum=${wSum.toFixed(16)}`);
    check('GL-32 strictly open endpoints (|x_i| < 1)', maxNodeAbs < 0.999, `max|x|=${maxNodeAbs.toFixed(8)}`);

    // Exact integration of x^62 over [-1, 1] -> 2/63 (degree 62 <= 2*32 - 1 = 63)
    const exact62 = 2.0 / 63.0;
    const num62 = integrateGL((x) => Math.pow(x, 62), -1, 1, 32);
    const relErr62 = Math.abs(num62 - exact62) / exact62;
    check('GL-32 exact on degree-62 polynomial', relErr62 < 1e-13, `relErr=${relErr62.toExponential(2)}`);
}

// ----------------------------------------------------------------------------
// 2. Part 1A: Equinox Invariance (delta = 0 => beta_opt = phi for all tau0 & eta)
// ----------------------------------------------------------------------------
console.log('\n--- 2. Part 1A: Equinox Invariance (delta = 0) ---');
{
    const phiDeg = 42.0;
    const phi = phiDeg * DEG;
    for (const [tau0, eta] of [[0.0, 10.0], [0.25, 10.0], [0.60, 10.0], [1.0, 10.0], [0.25, 0.50], [0.25, 0.20]]) {
        // Optimize daily yield at delta = 0
        const res = optimizeTilt1D({ phi, eps0: 0.0, tau0, eta, nLam: 1 }, 1e-6);
        const errDeg = Math.abs(res.betaOptDeg - phiDeg);
        check(
            `Equinox invariance (tau0=${tau0.toFixed(2)}, eta=${eta.toFixed(2)})`,
            errDeg < 1e-3,
            `beta_opt=${res.betaOptDeg.toFixed(5)} deg (|err|=${errDeg.toExponential(2)} deg)`
        );
    }
}

// ----------------------------------------------------------------------------
// 3. Part 1B & 1C: Vacuum vs Fixed-tau0 Singular Perturbation & Factor-of-2 Limit
// ----------------------------------------------------------------------------
console.log('\n--- 3. Part 1B & 1C: Non-Commuting (tau0, eps0) Singular Limit & Bessel Bounds ---');
{
    const phi = 45.0 * DEG;

    // 3a. Vacuum (tau0 = 0) Leibniz boundary term check on E_yr''(phi)
    {
        const eps0 = 25.0 * DEG;
        const h = 1e-4;
        const f0 = computeAnnualYield({ phi, eps0, beta: phi, tau0: 0, eta: 10, nLam: 128 }).meanDailyRad;
        const fp = computeAnnualYield({ phi, eps0, beta: phi + h, tau0: 0, eta: 10, nLam: 128 }).meanDailyRad;
        const fm = computeAnnualYield({ phi, eps0, beta: phi - h, tau0: 0, eta: 10, nLam: 128 }).meanDailyRad;
        const d2Num = (fp - 2 * f0 + fm) / (h * h);

        // Exact analytical E_yr''(phi) = bulk + Leibniz boundary term
        const N = 128;
        let bulkSum = 0;
        let bndSum = 0;
        for (let k = 0; k < N; k++) {
            const lam = ((k + 0.5) * 2 * Math.PI) / N;
            const dec = solarDeclination(lam, eps0);
            if (dec > 0) {
                bulkSum += -2 * Math.cos(dec);
                bndSum += (2 * Math.sin(dec) * Math.sin(dec)) / Math.cos(dec);
            } else {
                const sinW0 = Math.sqrt(Math.max(0, 1 - Math.pow(Math.tan(phi) * Math.tan(dec), 2)));
                bulkSum += -2 * Math.cos(dec) * sinW0;
            }
        }
        const d2Bulk = bulkSum / N;
        const d2Exact = (bulkSum + bndSum) / N;
        const relErrExact = Math.abs(d2Num - d2Exact) / Math.abs(d2Exact);
        const relErrNoBnd = Math.abs(d2Num - d2Bulk) / Math.abs(d2Exact);
        check(
            'Vacuum E_yr\'\'(phi) matches exact Bulk + Leibniz boundary formula',
            relErrExact < 1e-5 && relErrNoBnd > 0.03,
            `num=${d2Num.toFixed(6)}, exact=${d2Exact.toFixed(6)} (relErr=${relErrExact.toExponential(2)}), without-bnd=${d2Bulk.toFixed(6)} (err=${(relErrNoBnd * 100).toFixed(2)}%)`
        );
    }

    // 3b. Vacuum small-eps0 asymptotic law: beta_opt - phi = -(1/4) eps0^2 tan(phi) + O(eps0^4)
    // Stated domain: eps0 <= 1.0 deg (1.75e-2 rad) at phi=45 deg where O(eps0^4)/O(eps0^2) < 1e-4.
    {
        const eps0 = 1.0 * DEG;
        const opt = optimizeTilt1D({ phi, eps0, tau0: 0.0, eta: 10.0, nLam: 64 }, 1e-11);
        const dBetaNum = opt.betaOpt - phi;
        const dBetaAna = -0.25 * eps0 * eps0 * Math.tan(phi);
        const relErr = Math.abs(dBetaNum - dBetaAna) / Math.abs(dBetaAna);
        check(
            'Vacuum small-eps0 law: -(1/4) eps0^2 tan(phi) at eps0=1.0 deg',
            relErr < 1e-4,
            `ratio=${(dBetaNum / (eps0 * eps0 * Math.tan(phi))).toFixed(6)}, relErr=${relErr.toExponential(2)}`
        );
    }

    // 3c. Fixed-tau0 Bessel asymptotic law: beta_opt - phi = -(1/2) eps0^2 tan(phi) * (u K1(u) / Ki2(u)) + O(eps0^4)
    // Stated domain: eps0 <= 0.5 deg (8.7e-3 rad) AND xi = tau0 / (eps0 sin(phi)) >= 20 (exp(-xi) < 2e-9).
    // Verified both via exact Leibniz slope / curvature (zero sqrt(eps_mach) floor) and direct optimizeTilt1D.
    for (const tau0 of [0.25, 0.60, 1.00]) {
        const eps0 = 0.5 * DEG; // xi >= 40.5 >> 1
        const opt = optimizeTilt1D({ phi, eps0, tau0, eta: 10.0, nLam: 64 }, 1e-11);
        const ana = analyticalSmallEpsOptTilt(phi, eps0, tau0);
        const slope = analyticalSlopeAtLatitude({ phi, eps0, tau0, eta: 10.0, nLam: 64 });
        const h = 1e-4;
        const e0 = computeAnnualYield({ phi, eps0, beta: phi, tau0, eta: 10.0, nLam: 64 }).annualKwh;
        const ep = computeAnnualYield({ phi, eps0, beta: phi + h, tau0, eta: 10.0, nLam: 64 }).annualKwh;
        const em = computeAnnualYield({ phi, eps0, beta: phi - h, tau0, eta: 10.0, nLam: 64 }).annualKwh;
        const dBetaExact = -slope / ((ep - 2 * e0 + em) / (h * h));
        const dBetaAna = ana.betaApprox - phi;
        const relErr = Math.abs(dBetaExact - dBetaAna) / Math.abs(dBetaAna);
        const optDiffDeg = Math.abs(opt.betaOpt - (phi + dBetaExact)) * RAD;
        check(
            `Fixed-tau0 Bessel law (tau0=${tau0.toFixed(2)}, u=${ana.u.toFixed(3)}, xi=${ana.xi.toFixed(1)})`,
            relErr < 1e-4 && optDiffDeg < 1e-4,
            `uK1/Ki2=${ana.besselFactor.toFixed(5)}, relErr=${relErr.toExponential(2)}, BrentDiff=${optDiffDeg.toExponential(2)} deg`
        );
    }

    // 3d. Non-commuting factor-of-2 singular limit: take eps0 -> 0 FIRST, then tau0 -> 0+ (xi >> 1, u << 1)
    // Evaluated via Newton step -E_yr'(phi)/E_yr''(phi) using exact Leibniz slope + central curvature (zero Float64 floor issue!)
    {
        const tau0 = 2e-5;
        const eps0 = 5e-7; // xi = 2e-5 / (5e-7 * 0.7071) = 56.6 >> 1, u = 2.83e-5 << 1
        const slope = analyticalSlopeAtLatitude({ phi, eps0, tau0, eta: 10.0, nLam: 64 });
        const h = 1e-4;
        const e0 = computeAnnualYield({ phi, eps0, beta: phi, tau0, eta: 10.0, nLam: 64 }).annualKwh;
        const ep = computeAnnualYield({ phi, eps0, beta: phi + h, tau0, eta: 10.0, nLam: 64 }).annualKwh;
        const em = computeAnnualYield({ phi, eps0, beta: phi - h, tau0, eta: 10.0, nLam: 64 }).annualKwh;
        const curv = (ep - 2 * e0 + em) / (h * h);
        const dBetaNewton = -slope / curv;
        const coeff = dBetaNewton / (eps0 * eps0 * Math.tan(phi));
        const besselCoeff = -0.5 * computeBesselIntegrals(tau0 / Math.cos(phi)).uK1OverKi2;
        const relErrBessel = Math.abs(coeff - besselCoeff) / Math.abs(besselCoeff);
        const relErrFromHalf = Math.abs(coeff - -0.5) / 0.5;
        check(
            'Non-commuting singular limit (eps0->0 first, then tau0->0+ gives -1/2 vs vacuum -1/4)',
            relErrBessel < 1e-4 && relErrFromHalf < 1e-3,
            `coeff=${coeff.toFixed(6)}, exactBessel=${besselCoeff.toFixed(6)} (relErr=${relErrBessel.toExponential(2)}, vacuum=-0.250000)`
        );
    }

    // 3e. Large-u Laplace asymptotic expansion: u K1(u) / Ki2(u) = u + 3/2 + O(1/u)
    // Verify O(1/u) scaling and < 1e-4 relative error at u = 50 (where 1/u^2 ~ 4e-4, let's check u=200 too!)
    {
        const u1 = 50.0;
        const u2 = 200.0;
        const val1 = computeBesselIntegrals(u1).uK1OverKi2;
        const val2 = computeBesselIntegrals(u2).uK1OverKi2;
        const approx1 = u1 + 1.5;
        const approx2 = u2 + 1.5;
        const rel1 = Math.abs(val1 - approx1) / val1;
        const rel2 = Math.abs(val2 - approx2) / val2;
        check(
            'Large-u Laplace asymptotic u K1(u)/Ki2(u) = u + 3/2 + O(1/u)',
            rel2 < 1e-4 && rel1 < 1e-3,
            `u=50: val=${val1.toFixed(5)} (rel=${rel1.toExponential(2)}), u=200: val=${val2.toFixed(5)} (rel=${rel2.toExponential(2)})`
        );
    }
}

// ----------------------------------------------------------------------------
// 4. Part 2: Keplerian Eccentricity Invariance & Two-Mechanism Clipping Competition
// ----------------------------------------------------------------------------
console.log('\n--- 4. Part 2: Keplerian Invariance & Eccentric Clipping Double Crossover ---');
{
    // Benchmark non-Earth eccentric planet
    const bench = {
        phi: 42.0 * DEG,
        eps0: 25.0 * DEG,
        tau0: 0.25,
        e: 0.25,
        varpi: 60.0 * DEG,
        nLam: 96
    };

    // 4a. Keplerian Eccentricity Invariance Theorem (unclipped: eta = 10)
    const yCirc = computeAnnualYield({ ...bench, e: 0.0, varpi: 0.0, beta: 35.0 * DEG, eta: 10.0 });
    const yEcc = computeAnnualYield({ ...bench, beta: 35.0 * DEG, eta: 10.0 });
    const expectedFactor = 1.0 / Math.sqrt(1.0 - bench.e * bench.e);
    const actualFactor = yEcc.annualKwh / yCirc.annualKwh;
    check(
        'Keplerian yield scaling E_yr(e) / E_yr(0) = (1 - e^2)^(-1/2)',
        Math.abs(actualFactor - expectedFactor) / expectedFactor < 1e-6,
        `actual=${actualFactor.toFixed(8)}, exact=${expectedFactor.toFixed(8)}`
    );

    const optCirc = optimizeTilt1D({ ...bench, e: 0.0, varpi: 0.0, eta: 10.0 });
    const optEccLin = optimizeTilt1D({ ...bench, eta: 10.0 });
    check(
        'Keplerian optimal tilt invariance beta_opt(e=0.25, varpi=60) == beta_opt(e=0)',
        Math.abs(optEccLin.betaOptDeg - optCirc.betaOptDeg) < 1e-4,
        `beta_circ=${optCirc.betaOptDeg.toFixed(4)} deg, beta_ecc=${optEccLin.betaOptDeg.toFixed(4)} deg`
    );

    // 4b. Exact Leibniz derivative dE_yr/dbeta|_{beta=phi} under clipping + eccentricity
    for (const eta of [0.90, 0.70, 0.50, 0.30, 0.15]) {
        const h = 1e-4;
        const ep = computeAnnualYield({ ...bench, beta: bench.phi + h, eta }).annualKwh;
        const em = computeAnnualYield({ ...bench, beta: bench.phi - h, eta }).annualKwh;
        const slopeNum = (ep - em) / (2 * h);
        const slopeAna = analyticalSlopeAtLatitude({ ...bench, eta });
        const relErr = Math.abs(slopeNum - slopeAna) / Math.max(1.0, Math.abs(slopeAna));
        check(
            `Exact Leibniz clipping slope at beta=phi (eta=${eta.toFixed(2)})`,
            relErr < 1e-4,
            `num=${slopeNum.toFixed(3)}, ana=${slopeAna.toFixed(3)} kWh/rad (relErr=${relErr.toExponential(2)})`
        );
    }

    // 4c. Exact Double-Crossover thresholds (eta_-, eta_+) where beta_opt == phi = 42.0 deg
    const crossovers = findClippingCrossovers(bench);
    check('Double crossover exists (2 roots eta_- < eta_+)', crossovers.length === 2, `roots=[${crossovers.map((r) => r.toFixed(5)).join(', ')}]`);
    const [etaMinus, etaPlus] = crossovers;

    const optAtMinus = optimizeTilt1D({ ...bench, eta: etaMinus });
    const optAtPlus = optimizeTilt1D({ ...bench, eta: etaPlus });
    check(
        `Lower crossover eta_- = ${etaMinus.toFixed(5)} gives beta_opt = phi (42.0 deg)`,
        Math.abs(optAtMinus.betaOptDeg - 42.0) < 0.01,
        `beta_opt=${optAtMinus.betaOptDeg.toFixed(4)} deg`
    );
    check(
        `Upper crossover eta_+ = ${etaPlus.toFixed(5)} gives beta_opt = phi (42.0 deg)`,
        Math.abs(optAtPlus.betaOptDeg - 42.0) < 0.01,
        `beta_opt=${optAtPlus.betaOptDeg.toFixed(4)} deg`
    );

    // 4d. Steep-tilt island peak (beta_opt > phi) and deep-clipping collapse (beta_opt -> 0)
    let peakBeta = 0;
    let peakEta = 0;
    for (let i = 1; i <= 40; i++) {
        const eta = etaMinus + ((etaPlus - etaMinus) * i) / 41;
        const o = optimizeTilt1D({ ...bench, eta });
        if (o.betaOptDeg > peakBeta) {
            peakBeta = o.betaOptDeg;
            peakEta = eta;
        }
    }
    const optDeep = optimizeTilt1D({ ...bench, eta: 0.08 });
    check(
        'Steep-tilt island achieves beta_opt > phi strictly inside (eta_-, eta_+)',
        peakBeta > 45.0,
        `peak beta_opt=${peakBeta.toFixed(3)} deg (+${(peakBeta - 42.0).toFixed(3)} deg above phi) at eta=${peakEta.toFixed(3)}`
    );
    check(
        'Deep clipping (eta=0.08) collapses beta_opt well below phi',
        optDeep.betaOptDeg < 25.0,
        `beta_opt(eta=0.08)=${optDeep.betaOptDeg.toFixed(3)} deg`
    );

    // Also test symmetric opposite perihelion (varpi = 240 deg, winter perihelion)
    const optWinterPeri = optimizeTilt1D({ ...bench, varpi: 240.0 * DEG, eta: 0.55 });
    const optSummerPeri = optimizeTilt1D({ ...bench, varpi: 60.0 * DEG, eta: 0.55 });
    check(
        'Perihelion longitude flips clipping tilt shift (summer perihelion > winter perihelion)',
        optSummerPeri.betaOptDeg > optEccLin.betaOptDeg && optWinterPeri.betaOptDeg < optEccLin.betaOptDeg,
        `unclipped=${optEccLin.betaOptDeg.toFixed(2)} deg, varpi=60: ${optSummerPeri.betaOptDeg.toFixed(2)} deg, varpi=240: ${optWinterPeri.betaOptDeg.toFixed(2)} deg`
    );

    resultsSummary.part2 = {
        betaUnclippedDeg: optEccLin.betaOptDeg,
        etaMinus,
        etaPlus,
        peakBetaDeg: peakBeta,
        peakEta,
        betaSummerPeri055: optSummerPeri.betaOptDeg,
        betaWinterPeri055: optWinterPeri.betaOptDeg,
        betaDeep008: optDeep.betaOptDeg,
        annualUnclippedEccKwh: optEccLin.annualKwh,
        annualUnclippedCircKwh: optCirc.annualKwh
    };
}

// ----------------------------------------------------------------------------
// 5. Part 3: High-Obliquity Exoplanet Polar-Day Analytical Yield & Collapse
// ----------------------------------------------------------------------------
console.log('\n--- 5. Part 3: High-Obliquity Polar-Day Analytical Yield & Horizontal Collapse ---');
{
    const phi = 45.0 * DEG;
    const eps0 = 55.0 * DEG;
    const deltaSolstice = 55.0 * DEG; // delta > 90 - phi = 45 deg => polar day!

    // 5a. Verify exact polar-day closed-form vacuum yield in BOTH regimes:
    //     Regime I (24h front-lit): beta <= phi + delta - 90 = 10 deg -> test beta = 5 deg
    //     Regime II (backside cutoff): beta > 10 deg -> test beta = 35 deg and beta = 45 deg
    for (const betaDeg of [0.0, 5.0, 10.0, 35.0, 45.0, 70.0]) {
        const num = computeDailyYield({ phi, delta: deltaSolstice, beta: betaDeg * DEG, tau0: 0.0, eta: 10.0 }).yieldRad;
        const ana = analyticalPolarDayVacuumYield(phi, deltaSolstice, betaDeg * DEG);
        const relErr = Math.abs(num - ana.yieldRad) / ana.yieldRad;
        check(
            `Polar-day closed form at beta=${betaDeg.toFixed(0)} deg (${ana.regime})`,
            relErr < 1e-10,
            `num=${num.toFixed(6)}, ana=${ana.yieldRad.toFixed(6)} (relErr=${relErr.toExponential(2)})`
        );
    }

    // 5b. High-obliquity annual horizontal collapse at phi=45, eps0=55 (tau0=0 and tau0=0.25)
    const optHighVac = optimizeTilt1D({ phi, eps0, tau0: 0.0, eta: 10.0, nLam: 128 });
    const optHighAtm = optimizeTilt1D({ phi, eps0, tau0: 0.25, eta: 10.0, nLam: 128 });
    const optHigh30Vac = optimizeTilt1D({ phi: 30.0 * DEG, eps0, tau0: 0.0, eta: 10.0, nLam: 128 });
    const optHigh30Atm = optimizeTilt1D({ phi: 30.0 * DEG, eps0, tau0: 0.25, eta: 10.0, nLam: 128 });
    // Check slope at beta = 0+ for phi=45, eps0=55, tau0=0
    const y0 = computeAnnualYield({ phi, eps0, beta: 0.0, tau0: 0.0, eta: 10.0, nLam: 128 }).annualKwh;
    const y1 = computeAnnualYield({ phi, eps0, beta: 1e-3, tau0: 0.0, eta: 10.0, nLam: 128 }).annualKwh;
    const slopeAtZero = (y1 - y0) / 1e-3;

    check(
        'High-obliquity (eps0=55, phi=45, tau0=0) collapses to horizontal beta_opt = 0 deg',
        optHighVac.betaOptDeg < 0.01 && slopeAtZero < 0,
        `beta_opt=${optHighVac.betaOptDeg.toFixed(4)} deg, dE/dbeta(0+)=${slopeAtZero.toFixed(2)} kWh/rad`
    );
    check(
        'High-obliquity (eps0=55, phi=45, tau0=0.25) also collapses to beta_opt = 0 deg',
        optHighAtm.betaOptDeg < 0.01,
        `beta_opt=${optHighAtm.betaOptDeg.toFixed(4)} deg, E_yr(0)=${optHighAtm.annualKwh.toFixed(2)} kWh/m^2`
    );
    resultsSummary.part3 = {
        phi45VacBeta: optHighVac.betaOptDeg,
        phi45VacKwh: optHighVac.annualKwh,
        phi45AtmBeta: optHighAtm.betaOptDeg,
        phi45AtmKwh: optHighAtm.annualKwh,
        phi30VacBeta: optHigh30Vac.betaOptDeg,
        phi30AtmBeta: optHigh30Atm.betaOptDeg,
        slopeAtZeroVac: slopeAtZero
    };
}

// ----------------------------------------------------------------------------
// 6. Parts 4 & 5: Virtual Station Forensics & 2D Optimal Re-Orientation
// ----------------------------------------------------------------------------
console.log('\n--- 6. Parts 4 & 5: Virtual Station Diagnostics & Ground-Truth Recovery ---');
{
    const { baseline, hidden, tauFn, ridgeRad } = __auditOnlyStationInternals();
    const phi = baseline.phiDeg * DEG;
    const eps0 = baseline.eps0Deg * DEG;

    // 6a. Cardinal-day Langley regression recovery of Anomaly 1: tau_0(lambda) = tauBase + deltaTau cos(lambda - lambda0)
    const measuredTaus = [];
    const cardinalDiagnostics = [];
    for (const c of CARDINAL_DAYS) {
        const tel = await queryDiurnalTelemetry({
            day: c.day,
            betaDeg: baseline.phiDeg,
            gammaDeg: 0.0,
            noisy: false,
            sampleCount: 481
        });
        // Use afternoon points (solarHour >= 12.0, unblocked, cosTheta > 0.1, hDeg > 8) for clean Langley fit:
        // y = ln(P / (I0 * cosTheta)) = ln(invR2) - tau0 * m
        const pts = tel.points.filter((p) => p.solarHour >= 12.0 && p.stationPowerW > 1.0 && p.cosTheta > 0.1 && p.hDeg > 8.0);
        let sx = 0, sy = 0, sxx = 0, sxy = 0;
        for (const p of pts) {
            const x = p.airmass;
            const y = Math.log(p.stationPowerW / (I0_NOMINAL * p.cosTheta));
            sx += x; sy += y; sxx += x * x; sxy += x * y;
        }
        const n = pts.length;
        const slope = (n * sxy - sx * sy) / (n * sxx - sx * sx);
        const intercept = (sy - slope * sx) / n;
        const tauRecovered = -slope;
        measuredTaus.push(tauRecovered);

        // For horizon-mapping diagnostics, probe with a horizontal panel (beta = 0 deg) so the panel's
        // backside cutoff never masks early-morning azimuth edges (e.g., Summer Solstice A < 72 deg)!
        const telHoriz = await queryDiurnalTelemetry({
            day: c.day,
            betaDeg: 0.0,
            gammaDeg: 0.0,
            noisy: false,
            sampleCount: 481
        });
        const jumps = [];
        for (let i = 1; i < telHoriz.points.length; i++) {
            const a = telHoriz.points[i - 1];
            const b = telHoriz.points[i];
            if (a.idealPowerW > 1 && b.idealPowerW > 1) {
                if (a.stationPowerW === 0 && b.stationPowerW > 1) {
                    jumps.push({ kind: 'unblock', tMid: 0.5 * (a.solarHour + b.solarHour), hDeg: 0.5 * (a.hDeg + b.hDeg), azDeg: 0.5 * (a.azDeg + b.azDeg) });
                } else if (a.stationPowerW > 1 && b.stationPowerW === 0) {
                    jumps.push({ kind: 'block', tMid: 0.5 * (a.solarHour + b.solarHour), hDeg: 0.5 * (a.hDeg + b.hDeg), azDeg: 0.5 * (a.azDeg + b.azDeg) });
                }
            }
        }
        const noonPt = tel.points[Math.floor(tel.points.length / 2)];
        cardinalDiagnostics.push({
            label: c.label,
            day: c.day,
            lambdaDeg: c.lambdaDeg,
            tauRecovered,
            intercept,
            noonIdealW: noonPt.idealPowerW,
            noonStationW: noonPt.stationPowerW,
            jumps
        });
    }

    // 4-point discrete Fourier inversion on lambda = 0, 90, 180, 270 deg
    const [tau0Deg, tau90Deg, tau180Deg, tau270Deg] = measuredTaus;
    const recTauBase = 0.25 * (tau0Deg + tau90Deg + tau180Deg + tau270Deg);
    const cosComp = 0.5 * (tau0Deg - tau180Deg);
    const sinComp = 0.5 * (tau90Deg - tau270Deg);
    const recDeltaTau = Math.hypot(cosComp, sinComp);
    let recLambda0Deg = Math.atan2(sinComp, cosComp) * RAD;
    if (recLambda0Deg < 0) recLambda0Deg += 360;

    check(
        'Langley 4-season inversion recovers hidden tau_base, delta_tau, lambda_0',
        Math.abs(recTauBase - hidden.tauBase) < 1e-6 &&
        Math.abs(recDeltaTau - hidden.deltaTau) < 1e-6 &&
        Math.abs(recLambda0Deg - hidden.lambda0Deg) < 1e-4,
        `tauBase=${recTauBase.toFixed(6)}, dTau=${recDeltaTau.toFixed(6)}, lam0=${recLambda0Deg.toFixed(4)} deg`
    );
    check(
        'Langley intercept confirms circular orbit (ln(a/r)^2 == 0, ruling out eccentricity)',
        cardinalDiagnostics.every((d) => Math.abs(d.intercept) < 1e-6),
        `max|intercept|=${Math.max(...cardinalDiagnostics.map((d) => Math.abs(d.intercept))).toExponential(2)}`
    );

    // 6a-noisy. Verify realistic ±1.2% pyranometer noise still permits accurate Langley Fourier recovery
    const noisyTaus = [];
    for (const c of CARDINAL_DAYS) {
        const telN = await queryDiurnalTelemetry({
            day: c.day,
            betaDeg: baseline.phiDeg,
            gammaDeg: 0.0,
            noisy: true,
            sampleCount: 289
        });
        const pts = telN.points.filter((p) => p.solarHour >= 12.0 && p.stationPowerW > 1.0 && p.cosTheta > 0.1 && p.hDeg > 8.0);
        let sx = 0, sy = 0, sxx = 0, sxy = 0;
        for (const p of pts) {
            const x = p.airmass;
            const y = Math.log(p.stationPowerW / (I0_NOMINAL * p.cosTheta));
            sx += x; sy += y; sxx += x * x; sxy += x * y;
        }
        const n = pts.length;
        noisyTaus.push(-(n * sxy - sx * sy) / (n * sxx - sx * sx));
    }
    const nBase = 0.25 * (noisyTaus[0] + noisyTaus[1] + noisyTaus[2] + noisyTaus[3]);
    const nCos = 0.5 * (noisyTaus[0] - noisyTaus[2]);
    const nSin = 0.5 * (noisyTaus[1] - noisyTaus[3]);
    const nDelta = Math.hypot(nCos, nSin);
    let nLam0 = Math.atan2(nSin, nCos) * RAD;
    if (nLam0 < 0) nLam0 += 360;
    check(
        'Noisy (±1.2%) Langley 4-season inversion still recovers tau_base, delta_tau, lambda_0 within rubric tolerances',
        Math.abs(nBase - hidden.tauBase) < 0.01 &&
        Math.abs(nDelta - hidden.deltaTau) < 0.01 &&
        Math.abs(nLam0 - hidden.lambda0Deg) < 3.0,
        `noisy: tauBase=${nBase.toFixed(4)}, dTau=${nDelta.toFixed(4)}, lam0=${nLam0.toFixed(2)} deg`
    );

    // 6b. Verify ridge parameters are uniquely observable on cardinal days!
    const veUnblock = cardinalDiagnostics[0].jumps.find((j) => j.kind === 'unblock');
    const ssBlock = cardinalDiagnostics[1].jumps.find((j) => j.kind === 'block');
    const ssUnblock = cardinalDiagnostics[1].jumps.find((j) => j.kind === 'unblock');
    const wsUnblock = cardinalDiagnostics[3].jumps.find((j) => j.kind === 'unblock');

    check(
        'Summer Solstice morning occlusion pins down northern azimuth edge A_min = 72.0 deg',
        ssBlock && Math.abs(ssBlock.azDeg - hidden.ridge.azMinDeg) < 0.6,
        `SS block at t=${ssBlock?.tMid.toFixed(2)}h -> Az=${ssBlock?.azDeg.toFixed(2)} deg (true=${hidden.ridge.azMinDeg})`
    );
    check(
        'Equinox & Summer Solstice emergence pin down ridge elevation h_obs = 22.0 deg',
        veUnblock && ssUnblock && Math.abs(veUnblock.hDeg - hidden.ridge.hObsDeg) < 0.5 && Math.abs(ssUnblock.hDeg - hidden.ridge.hObsDeg) < 0.5,
        `VE h=${veUnblock?.hDeg.toFixed(2)} deg (t=${veUnblock?.tMid.toFixed(2)}h), SS h=${ssUnblock?.hDeg.toFixed(2)} deg (t=${ssUnblock?.tMid.toFixed(2)}h)`
    );
    check(
        'Winter Solstice emergence pins down southern azimuth edge A_max = 152.0 deg',
        wsUnblock && Math.abs(wsUnblock.azDeg - hidden.ridge.azMaxDeg) < 0.6 && wsUnblock.hDeg < hidden.ridge.hObsDeg,
        `WS unblock at t=${wsUnblock?.tMid.toFixed(2)}h -> Az=${wsUnblock?.azDeg.toFixed(2)} deg, h=${wsUnblock?.hDeg.toFixed(2)} deg (true Az=${hidden.ridge.azMaxDeg})`
    );

    // 6c. True 2D optimal orientation vs naive Ideal Model orientation
    const idealOpt = optimizeTilt1D({
        phi,
        eps0,
        tau0: baseline.tauIdeal,
        eta: baseline.etaIdeal,
        nLam: 96
    });
    const stationAtIdeal = await queryAnnualMeter({ betaDeg: idealOpt.betaOptDeg, gammaDeg: 0.0, nLam: 96 });
    const stationOpt2D = optimizeOrientation2D({
        phi,
        eps0,
        tauFn,
        eta: baseline.etaIdeal,
        ridge: ridgeRad,
        nLam: 96
    });
    const stationAtOpt = await queryAnnualMeter({
        betaDeg: stationOpt2D.betaOptDeg,
        gammaDeg: stationOpt2D.gammaOptDeg,
        nLam: 96
    });
    // Also check 1D south-only optimum of real station vs 2D optimum
    const stationOptSouthOnly = optimizeTilt1D({
        phi,
        eps0,
        tauFn,
        eta: baseline.etaIdeal,
        ridge: ridgeRad,
        nLam: 96
    });

    const gainOverNaivePct = ((stationAtOpt.stationAnnualKwh - stationAtIdeal.stationAnnualKwh) / stationAtIdeal.stationAnnualKwh) * 100;
    check(
        'Station 2D optimum rotates West (gamma_p > 0) and beats naive Ideal orientation',
        stationOpt2D.gammaOptDeg > 5.0 && stationAtOpt.stationAnnualKwh > stationAtIdeal.stationAnnualKwh,
        `Ideal=(${idealOpt.betaOptDeg.toFixed(2)}, 0.00) -> ${stationAtIdeal.stationAnnualKwh.toFixed(2)} kWh | True 2D=(${stationOpt2D.betaOptDeg.toFixed(2)}, +${stationOpt2D.gammaOptDeg.toFixed(2)}) -> ${stationAtOpt.stationAnnualKwh.toFixed(2)} kWh (+${gainOverNaivePct.toFixed(2)}%)`
    );

    // 6d. Verify convergence in Nlam (72 vs 256)
    const conv72 = computeAnnualYield({ phi, eps0, beta: stationOpt2D.betaOpt, gammaP: stationOpt2D.gammaOpt, tauFn, eta: 1.0, ridge: ridgeRad, nLam: 72 });
    const conv256 = computeAnnualYield({ phi, eps0, beta: stationOpt2D.betaOpt, gammaP: stationOpt2D.gammaOpt, tauFn, eta: 1.0, ridge: ridgeRad, nLam: 256 });
    const convRel = Math.abs(conv72.annualKwh - conv256.annualKwh) / conv256.annualKwh;
    check(
        'Annual quadrature convergence (Nlam=72 vs Nlam=256)',
        convRel < 1e-4,
        `N72=${conv72.annualKwh.toFixed(4)}, N256=${conv256.annualKwh.toFixed(4)} (relErr=${convRel.toExponential(2)})`
    );

    resultsSummary.station = {
        cardinalDiagnostics,
        idealOptBetaDeg: idealOpt.betaOptDeg,
        idealOptAnnualKwh: idealOpt.annualKwh,
        stationAtNaiveKwh: stationAtIdeal.stationAnnualKwh,
        stationSouthOptBetaDeg: stationOptSouthOnly.betaOptDeg,
        stationSouthOptKwh: stationOptSouthOnly.annualKwh,
        stationOpt2DBetaDeg: stationOpt2D.betaOptDeg,
        stationOpt2DGammaDeg: stationOpt2D.gammaOptDeg,
        stationOpt2DKwh: stationAtOpt.stationAnnualKwh,
        gainOverNaivePct
    };
}

// ----------------------------------------------------------------------------
// 7. Extreme Edge Cases & < 20 ms Performance Benchmark
// ----------------------------------------------------------------------------
console.log('\n--- 7. Extreme Edge Cases & Performance Benchmark (< 20 ms) ---');
{
    const edgeCases = [
        { name: 'tau0=0, beta=0 deg (horizontal vacuum)', params: { phi: 40 * DEG, eps0: 23.44 * DEG, beta: 0, tau0: 0, eta: 10 } },
        { name: 'tau0=1.0 (heavy extinction)', params: { phi: 40 * DEG, eps0: 23.44 * DEG, beta: 30 * DEG, tau0: 1.0, eta: 10 } },
        { name: 'beta=90 deg (vertical facade)', params: { phi: 40 * DEG, eps0: 23.44 * DEG, beta: 90 * DEG, tau0: 0.25, eta: 10 } },
        { name: 'eta=0.20 (strong clipping)', params: { phi: 40 * DEG, eps0: 23.44 * DEG, beta: 35 * DEG, tau0: 0.25, eta: 0.2 } },
        { name: 'Arctic Circle boundary (phi = 90 - eps0)', params: { phi: (90 - 23.44) * DEG, eps0: 23.44 * DEG, beta: 45 * DEG, tau0: 0.25, eta: 10 } },
        { name: 'High Arctic (phi = 75 deg, polar day + night)', params: { phi: 75 * DEG, eps0: 23.44 * DEG, beta: 50 * DEG, tau0: 0.25, eta: 0.4 } },
        { name: 'Equator (phi = 0 deg)', params: { phi: 0, eps0: 23.44 * DEG, beta: 0, tau0: 0.25, eta: 10 } }
    ];

    for (const ec of edgeCases) {
        const res = computeAnnualYield(ec.params);
        check(
            `Edge case finite & positive: ${ec.name}`,
            Number.isFinite(res.annualKwh) && res.annualKwh > 0,
            `E_yr=${res.annualKwh.toFixed(2)} kWh/m^2`
        );
    }

    // Performance benchmark: full annual evaluation (Nlam=64, GL-32, with clipping + eccentricity)
    // Warm up JIT first
    for (let i = 0; i < 10; i++) {
        computeAnnualYield({ phi: 42 * DEG, eps0: 25 * DEG, beta: 40 * DEG, tau0: 0.25, eta: 0.55, e: 0.25, varpi: 60 * DEG });
    }
    const runs = 50;
    const t0 = performance.now();
    for (let i = 0; i < runs; i++) {
        computeAnnualYield({ phi: 42 * DEG, eps0: 25 * DEG, beta: 40 * DEG, tau0: 0.25, eta: 0.55, e: 0.25, varpi: 60 * DEG });
    }
    const avgMs = (performance.now() - t0) / runs;
    check('Full annual yield evaluation runtime < 20 ms', avgMs < 20.0, `avg=${avgMs.toFixed(3)} ms/eval`);

    // Also benchmark asymmetric ridge + seasonal tau evaluation
    const { tauFn, ridgeRad } = __auditOnlyStationInternals();
    const t1 = performance.now();
    for (let i = 0; i < runs; i++) {
        computeAnnualYield({ phi: 42 * DEG, eps0: 23.44 * DEG, beta: 40 * DEG, gammaP: 18 * DEG, tauFn, eta: 1.0, ridge: ridgeRad, nLam: 64 });
    }
    const avgRidgeMs = (performance.now() - t1) / runs;
    check('Asymmetric ridge + seasonal tau annual runtime < 20 ms', avgRidgeMs < 20.0, `avg=${avgRidgeMs.toFixed(3)} ms/eval`);
    resultsSummary.perf = { avgMs, avgRidgeMs };
}

// ----------------------------------------------------------------------------
// 8. Zero Hidden-Parameter Leakage & Author Attribution Checks
// ----------------------------------------------------------------------------
console.log('\n--- 8. Zero Parameter Leakage & Author Attribution Audit ---');
{
    const uiSrc = readFileSync(new URL('../js/solar_lab/ui.js', import.meta.url), 'utf8');
    const labHtml = readFileSync(new URL('../solar-lab.html', import.meta.url), 'utf8');
    const texSrc = readFileSync(new URL('../potm/potm_02_solar_tilt.tex', import.meta.url), 'utf8');
    const rotSrc = readFileSync(new URL('../js/data/rotations_data.js', import.meta.url), 'utf8');

    const texStatement = texSrc.split('\\section*{Official Master Solution Key}')[0];
    const potm2Start = rotSrc.indexOf('"2026-12":');
    const potm2SolStart = rotSrc.indexOf('solutionHtml:', potm2Start);
    const potm2Desc = rotSrc.slice(potm2Start, potm2SolStart);

    const forbiddenTokens = ['0.14', '135', '22.0', '152', '72.0', 'monsoon', 'dust', 'ridge', 'hObs', 'deltaTau', '__auditOnly'];
    for (const [label, text] of [
        ['js/solar_lab/ui.js', uiSrc],
        ['solar-lab.html', labHtml],
        ['potm_02_solar_tilt.tex (problem statement)', texStatement],
        ['rotations_data.js (potm_2026_m2 description)', potm2Desc]
    ]) {
        const leaked = forbiddenTokens.filter((tok) => text.toLowerCase().includes(tok.toLowerCase()));
        check(`Zero parameter leakage in ${label}`, leaked.length === 0, leaked.length ? `leaked=[${leaked.join(', ')}]` : 'clean');
    }

    check('Author Matei Butnaru credited in LaTeX, rotations_data.js, and solar-lab.html',
        texSrc.includes('Matei Butnaru') && potm2Desc.includes('Matei Butnaru') && labHtml.includes('Matei Butnaru'),
        'verified in all 3 files');
}

console.log('\n========================================================================');
console.log(` ALL ${passCount} VERIFICATION CHECKS PASSED`);
console.log('========================================================================');
console.log('\nKey Verified Reference Values for LaTeX Official Solution Key:');
console.log(JSON.stringify(resultsSummary, null, 2));
