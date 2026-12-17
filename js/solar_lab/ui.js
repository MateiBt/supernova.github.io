// js/solar_lab/ui.js
// Reusable mountable Solar Tilt Virtual Lab UI for Supernova Guide.
// Two-tab minimalist scientific interface:
//   Tab 1: Ideal Theoretical Model (Parts 1–3)
//   Tab 2: Virtual Station Lab SNV-SOL-02 (Parts 4–5, zero hidden-parameter leakage)

import {
    DEG,
    RAD,
    I0_NOMINAL,
    computeAnnualYield,
    optimizeTilt1D,
    analyticalSmallEpsOptTilt,
    findClippingCrossovers,
    keplerFactors
} from './engine.js';
import {
    STATION_BASELINE,
    CARDINAL_DAYS,
    queryDiurnalTelemetry,
    queryAnnualMeter
} from './station_provider.js';

const PRESETS = [
    {
        id: 'part2',
        label: 'Part 2: Eccentric Clipping',
        phiDeg: 42.0,
        eps0Deg: 25.0,
        tau0: 0.25,
        eta: 0.55,
        e: 0.25,
        varpiDeg: 60.0
    },
    {
        id: 'equinox',
        label: 'Part 1: Equinox Check',
        phiDeg: 42.0,
        eps0Deg: 0.0,
        tau0: 0.35,
        eta: 0.50,
        e: 0.0,
        varpiDeg: 0.0
    },
    {
        id: 'small-eps',
        label: 'Part 1: Small-ε₀ Bessel',
        phiDeg: 45.0,
        eps0Deg: 5.0,
        tau0: 0.25,
        eta: 1.50,
        e: 0.0,
        varpiDeg: 0.0
    },
    {
        id: 'part3',
        label: 'Part 3: High-Obliquity',
        phiDeg: 45.0,
        eps0Deg: 55.0,
        tau0: 0.25,
        eta: 1.50,
        e: 0.0,
        varpiDeg: 0.0
    },
    {
        id: 'earth',
        label: 'Earth Nominal',
        phiDeg: 42.0,
        eps0Deg: 23.44,
        tau0: 0.22,
        eta: 1.00,
        e: 0.0,
        varpiDeg: 0.0
    }
];

function setupHiDpiCanvas(canvas) {
    const rect = canvas.getBoundingClientRect();
    const cssW = Math.max(260, Math.round(rect.width || canvas.clientWidth || 640));
    const cssH = Math.max(180, Math.round(rect.height || canvas.clientHeight || 280));
    const dpr = Math.min(window.devicePixelRatio || 1, 2);
    if (canvas.width !== Math.round(cssW * dpr) || canvas.height !== Math.round(cssH * dpr)) {
        canvas.width = Math.round(cssW * dpr);
        canvas.height = Math.round(cssH * dpr);
    }
    const ctx = canvas.getContext('2d');
    ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
    return { ctx, w: cssW, h: cssH };
}

function drawGridAndAxes(ctx, w, h, pad, xRange, yRange, xTicks, yTicks, xLabel, yLabel) {
    const [xMin, xMax] = xRange;
    const [yMin, yMax] = yRange;
    const plotW = w - pad.left - pad.right;
    const plotH = h - pad.top - pad.bottom;

    const toX = (x) => pad.left + ((x - xMin) / (xMax - xMin)) * plotW;
    const toY = (y) => pad.top + plotH - ((y - yMin) / (yMax - yMin)) * plotH;

    ctx.clearRect(0, 0, w, h);
    ctx.fillStyle = '#0C0D11';
    ctx.fillRect(0, 0, w, h);

    // Subtle gridlines
    ctx.strokeStyle = 'rgba(255, 255, 255, 0.06)';
    ctx.lineWidth = 1;
    ctx.beginPath();
    for (const xt of xTicks) {
        const px = toX(xt);
        ctx.moveTo(px, pad.top);
        ctx.lineTo(px, pad.top + plotH);
    }
    for (const yt of yTicks) {
        const py = toY(yt);
        ctx.moveTo(pad.left, py);
        ctx.lineTo(pad.left + plotW, py);
    }
    ctx.stroke();

    // Axes box
    ctx.strokeStyle = 'rgba(255, 255, 255, 0.16)';
    ctx.strokeRect(pad.left, pad.top, plotW, plotH);

    // Tick labels
    ctx.fillStyle = '#8A94A6';
    ctx.font = '10px "Space Mono", monospace';
    ctx.textAlign = 'center';
    ctx.textBaseline = 'top';
    for (const xt of xTicks) {
        const px = toX(xt);
        const lbl = Number.isInteger(xt) ? String(xt) : xt.toFixed(2);
        ctx.fillText(lbl, px, pad.top + plotH + 6);
    }

    ctx.textAlign = 'right';
    ctx.textBaseline = 'middle';
    for (const yt of yTicks) {
        const py = toY(yt);
        const lbl = Math.abs(yt) >= 100 ? Math.round(yt).toString() : Number.isInteger(yt) ? String(yt) : yt.toFixed(2);
        ctx.fillText(lbl, pad.left - 7, py);
    }

    // Axis titles
    ctx.fillStyle = '#EDEDED';
    ctx.font = '10.5px "Space Mono", monospace';
    ctx.textAlign = 'center';
    ctx.textBaseline = 'bottom';
    ctx.fillText(xLabel, pad.left + 0.5 * plotW, h - 4);

    ctx.save();
    ctx.translate(13, pad.top + 0.5 * plotH);
    ctx.rotate(-Math.PI / 2);
    ctx.textAlign = 'center';
    ctx.textBaseline = 'top';
    ctx.fillText(yLabel, 0, 0);
    ctx.restore();

    return { toX, toY, plotW, plotH };
}

function niceTicks(minVal, maxVal, targetCount = 5) {
    const span = maxVal - minVal;
    if (span <= 0) return [minVal];
    const rough = span / targetCount;
    const pow10 = Math.pow(10, Math.floor(Math.log10(rough)));
    const frac = rough / pow10;
    const step = (frac <= 1.2 ? 1 : frac <= 2.5 ? 2 : frac <= 6 ? 5 : 10) * pow10;
    const start = Math.ceil(minVal / step - 1e-9) * step;
    const ticks = [];
    for (let v = start; v <= maxVal + 1e-9 * step; v += step) {
        ticks.push(Math.abs(v) < 1e-12 ? 0 : Number(v.toPrecision(10)));
    }
    return ticks;
}

function formatSolarTime(hr) {
    const clamped = Math.max(0, Math.min(24, hr));
    const h = Math.floor(clamped);
    const m = Math.round((clamped - h) * 60);
    const hh = m === 60 ? h + 1 : h;
    const mm = m === 60 ? 0 : m;
    return `${String(hh).padStart(2, '0')}:${String(mm).padStart(2, '0')}`;
}

/**
 * Mount the interactive Solar Tilt Virtual Lab inside the provided container element.
 * @param {HTMLElement} container
 * @param {{ initialTab?: 'ideal' | 'station', showStandaloneLink?: boolean }} [options]
 * @returns {{ destroy: () => void }}
 */
export function mountSolarLab(container, options = {}) {
    if (!container) return { destroy: () => {} };

    const initialTab = options.initialTab === 'station' ? 'station' : 'ideal';
    const uid = `slab-${Math.random().toString(36).slice(2, 8)}`;

    container.innerHTML = `
        <section class="slab-root" id="${uid}-root" aria-label="Solar Tilt Analytical Simulator and Virtual Station Lab">
            <div class="slab-header">
                <div class="slab-title-group">
                    <span class="slab-eyebrow">POTM #2 · Interactive Physics Engine &amp; Telemetry Bench</span>
                    <h3 class="slab-title">Solar Collector Optimal Tilt &amp; Virtual Test Station</h3>
                    <p class="slab-subtitle">
                        32-point Gauss–Legendre quadrature with exact kink bisection (10⁻¹⁰ rad) and Brent optimization. Switch between the Ideal Theoretical Model (Parts 1–3) and Virtual Station ${STATION_BASELINE.stationCode} (Parts 4–5).
                    </p>
                </div>
                <div class="slab-tabs" role="tablist" aria-label="Simulator Modes">
                    <button type="button" class="slab-tab-btn${initialTab === 'ideal' ? ' active' : ''}" id="${uid}-tab-ideal" role="tab" aria-selected="${initialTab === 'ideal'}">
                        <i class="fa-solid fa-sliders" aria-hidden="true"></i> Ideal Model
                    </button>
                    <button type="button" class="slab-tab-btn station-tab${initialTab === 'station' ? ' active' : ''}" id="${uid}-tab-station" role="tab" aria-selected="${initialTab === 'station'}">
                        <i class="fa-solid fa-tower-broadcast" aria-hidden="true"></i> Virtual Station Lab
                    </button>
                </div>
            </div>

            <!-- ==================== TAB 1: IDEAL THEORETICAL MODEL ==================== -->
            <div class="slab-panel" id="${uid}-panel-ideal" role="tabpanel"${initialTab === 'ideal' ? '' : ' hidden'}>
                <div class="slab-preset-bar">
                    <div class="slab-preset-group" id="${uid}-preset-btns">
                        <span class="slab-preset-label">Presets</span>
                        ${PRESETS.map((p) => `<button type="button" class="slab-btn" data-preset="${p.id}">${p.label}</button>`).join('')}
                    </div>
                    ${options.showStandaloneLink ? `<a href="solar-lab.html" class="slab-btn" target="_blank" rel="noopener"><i class="fa-solid fa-up-right-from-square" aria-hidden="true"></i> Fullscreen Lab</a>` : ''}
                </div>

                <div class="slab-kpi-grid">
                    <div class="slab-kpi accent-green">
                        <span class="slab-kpi-label">Exact Optimal Tilt β_opt</span>
                        <span class="slab-kpi-val" id="${uid}-kpi-bopt">--</span>
                        <span class="slab-kpi-sub" id="${uid}-kpi-bdiff">Δ = β_opt − φ</span>
                    </div>
                    <div class="slab-kpi">
                        <span class="slab-kpi-label">Peak Annual Yield E_yr</span>
                        <span class="slab-kpi-val" id="${uid}-kpi-eyr">--</span>
                        <span class="slab-kpi-sub" id="${uid}-kpi-e0">kWh m⁻² yr⁻¹ (I₀ = 1000 W/m²)</span>
                    </div>
                    <div class="slab-kpi accent-gold">
                        <span class="slab-kpi-label">Small-ε₀ Analytical β</span>
                        <span class="slab-kpi-val" id="${uid}-kpi-bana">--</span>
                        <span class="slab-kpi-sub" id="${uid}-kpi-bessel">u = τ₀ sec φ, ξ = τ₀/(ε₀ sin φ)</span>
                    </div>
                    <div class="slab-kpi accent-rose">
                        <span class="slab-kpi-label">β_opt = φ Crossovers (η)</span>
                        <span class="slab-kpi-val" id="${uid}-kpi-cross">--</span>
                        <span class="slab-kpi-sub" id="${uid}-kpi-perf">Eval latency</span>
                    </div>
                </div>

                <div class="slab-controls-and-plots">
                    <div class="slab-controls-card">
                        <div class="slab-card-title">
                            <span>Model Parameters</span>
                            <span id="${uid}-clip-tag" style="color: var(--accent-blue); text-transform: none;">Linear</span>
                        </div>

                        <div class="slab-slider-row">
                            <div class="slab-slider-head">
                                <label for="${uid}-phi">Latitude φ (deg)</label>
                                <input type="number" class="slab-num-input" id="${uid}-phi-num" min="0" max="75" step="0.5" value="42.0">
                            </div>
                            <input type="range" class="slab-range" id="${uid}-phi" min="0" max="75" step="0.5" value="42.0">
                        </div>

                        <div class="slab-slider-row">
                            <div class="slab-slider-head">
                                <label for="${uid}-eps">Obliquity ε₀ (deg)</label>
                                <input type="number" class="slab-num-input" id="${uid}-eps-num" min="0" max="65" step="0.5" value="25.0">
                            </div>
                            <input type="range" class="slab-range" id="${uid}-eps" min="0" max="65" step="0.5" value="25.0">
                        </div>

                        <div class="slab-slider-row">
                            <div class="slab-slider-head">
                                <label for="${uid}-tau">Optical Depth τ₀</label>
                                <input type="number" class="slab-num-input" id="${uid}-tau-num" min="0" max="1.0" step="0.01" value="0.25">
                            </div>
                            <input type="range" class="slab-range" id="${uid}-tau" min="0" max="1.0" step="0.01" value="0.25">
                        </div>

                        <div class="slab-slider-row">
                            <div class="slab-slider-head">
                                <label for="${uid}-eta">Inverter Clipping η</label>
                                <input type="number" class="slab-num-input" id="${uid}-eta-num" min="0.08" max="2.0" step="0.01" value="0.55">
                            </div>
                            <input type="range" class="slab-range" id="${uid}-eta" min="0.08" max="2.0" step="0.01" value="0.55">
                        </div>

                        <div class="slab-slider-row">
                            <div class="slab-slider-head">
                                <label for="${uid}-ecc">Eccentricity e</label>
                                <input type="number" class="slab-num-input" id="${uid}-ecc-num" min="0" max="0.35" step="0.01" value="0.25">
                            </div>
                            <input type="range" class="slab-range" id="${uid}-ecc" min="0" max="0.35" step="0.01" value="0.25">
                        </div>

                        <div class="slab-slider-row">
                            <div class="slab-slider-head">
                                <label for="${uid}-varpi">Perihelion Longitude ϖ (deg)</label>
                                <input type="number" class="slab-num-input" id="${uid}-varpi-num" min="0" max="360" step="5" value="60">
                            </div>
                            <input type="range" class="slab-range" id="${uid}-varpi" min="0" max="360" step="5" value="60">
                        </div>

                        <p class="slab-inline-hint" id="${uid}-regime-note">
                            Hover over either plot to probe exact values. South-facing fixed collector (γ_p = 0°).
                        </p>
                    </div>

                    <div class="slab-plots-stack">
                        <div class="slab-plot-card">
                            <div class="slab-plot-head">
                                <span class="slab-plot-title">Annual Yield Curve E_yr(β)</span>
                                <div class="slab-plot-legend">
                                    <span class="slab-leg-item"><span class="slab-leg-swatch" style="background:#35E6FF;"></span>Numerical E_yr(β)</span>
                                    <span class="slab-leg-item"><span class="slab-leg-swatch" style="background:#2BE38A;"></span>β_opt</span>
                                    <span class="slab-leg-item"><span class="slab-leg-swatch" style="background:#FFCF5C;"></span>Small-ε₀ Approx</span>
                                    <span class="slab-leg-item"><span class="slab-leg-swatch" style="background:#8A94A6;"></span>β = φ</span>
                                </div>
                            </div>
                            <div class="slab-canvas-wrap">
                                <canvas class="slab-canvas" id="${uid}-canvas-yield" aria-label="Annual yield versus tilt angle plot"></canvas>
                            </div>
                            <div class="slab-probe-strip" id="${uid}-probe-yield">
                                Move cursor across E_yr(β) curve to inspect yield and offset from latitude φ.
                            </div>
                        </div>

                        <div class="slab-plot-card">
                            <div class="slab-plot-head">
                                <span class="slab-plot-title">Two-Mechanism Curve β_opt(η) vs. Clipping Threshold η</span>
                                <div class="slab-plot-legend">
                                    <span class="slab-leg-item"><span class="slab-leg-swatch" style="background:#35E6FF;"></span>β_opt(η)</span>
                                    <span class="slab-leg-item"><span class="slab-leg-swatch" style="background:#FFCF5C;"></span>Current η</span>
                                    <span class="slab-leg-item"><span class="slab-leg-swatch" style="background:#FFC1CC;"></span>β_opt = φ Crossovers</span>
                                </div>
                            </div>
                            <div class="slab-canvas-wrap">
                                <canvas class="slab-canvas compact" id="${uid}-canvas-clip" aria-label="Optimal tilt versus clipping threshold plot"></canvas>
                            </div>
                            <div class="slab-probe-strip" id="${uid}-probe-clip">
                                Shows steep-tilt regime (β_opt &gt; φ) and deep-clipping collapse (β_opt → 0°).
                            </div>
                        </div>
                    </div>
                </div>
            </div>

            <!-- ==================== TAB 2: VIRTUAL STATION LAB (PARTS 4–5) ==================== -->
            <div class="slab-panel" id="${uid}-panel-station" role="tabpanel"${initialTab === 'station' ? '' : ' hidden'}>
                <div class="slab-spec-strip">
                    <span>Station <strong>${STATION_BASELINE.stationCode}</strong> · Nominal Reference Baseline: <strong>φ = ${STATION_BASELINE.phiDeg.toFixed(1)}° N</strong>, <strong>ε₀ = ${STATION_BASELINE.eps0Deg.toFixed(2)}°</strong>, <strong>τ_ideal = ${STATION_BASELINE.tauIdeal.toFixed(2)}</strong>, <strong>η_ideal = ${STATION_BASELINE.etaIdeal.toFixed(2)}</strong>, <strong>I₀ = ${STATION_BASELINE.i0Nominal} W m⁻²</strong></span>
                    <span id="${uid}-st-ephem" style="color:var(--accent-gold);">λ = 0.0° · δ = +0.00°</span>
                </div>

                <div class="slab-preset-bar">
                    <div class="slab-preset-group" id="${uid}-cardinal-btns">
                        <span class="slab-preset-label">Cardinal Days</span>
                        ${CARDINAL_DAYS.map((c) => `<button type="button" class="slab-btn" data-day="${c.day}">${c.shortLabel}</button>`).join('')}
                    </div>
                    <div class="slab-preset-group">
                        <span class="slab-preset-label">Quick Tilt</span>
                        <button type="button" class="slab-btn" id="${uid}-btn-tilt-0">β = 0° (Horizontal)</button>
                        <button type="button" class="slab-btn" id="${uid}-btn-tilt-lat">β = 42° (Latitude)</button>
                        <button type="button" class="slab-btn" id="${uid}-btn-az-0">γ_p = 0° (South)</button>
                    </div>
                </div>

                <div class="slab-controls-and-plots">
                    <div class="slab-controls-card">
                        <div class="slab-card-title">
                            <span>Station Probe Controls</span>
                            <span style="color:var(--accent-gold);">Live Bench</span>
                        </div>

                        <div class="slab-slider-row">
                            <div class="slab-slider-head">
                                <label for="${uid}-day">Day of Year d (VE = 80.00)</label>
                                <input type="number" class="slab-num-input" id="${uid}-day-num" min="1" max="365" step="0.25" value="80.00">
                            </div>
                            <input type="range" class="slab-range gold-range" id="${uid}-day" min="1" max="365" step="0.25" value="80.00">
                        </div>

                        <div class="slab-slider-row">
                            <div class="slab-slider-head">
                                <label for="${uid}-st-beta">Panel Tilt β (deg)</label>
                                <input type="number" class="slab-num-input" id="${uid}-st-beta-num" min="0" max="90" step="0.1" value="42.0">
                            </div>
                            <input type="range" class="slab-range gold-range" id="${uid}-st-beta" min="0" max="90" step="0.1" value="42.0">
                        </div>

                        <div class="slab-slider-row">
                            <div class="slab-slider-head">
                                <label for="${uid}-st-gamma">Panel Azimuth γ_p (deg, +W / −E)</label>
                                <input type="number" class="slab-num-input" id="${uid}-st-gamma-num" min="-90" max="90" step="0.1" value="0.0">
                            </div>
                            <input type="range" class="slab-range gold-range" id="${uid}-st-gamma" min="-90" max="90" step="0.1" value="0.0">
                        </div>

                        <label class="slab-toggle-row" for="${uid}-st-noise">
                            <span>Realistic Pyranometer Noise (±1.2%)</span>
                            <input type="checkbox" id="${uid}-st-noise">
                        </label>

                        <div class="slab-meter-box">
                            <div style="display:flex; justify-content:space-between; align-items:center; gap:8px;">
                                <span class="slab-preset-label" style="margin:0; color:var(--accent-gold);">Annual Energy Meter</span>
                                <button type="button" class="slab-btn gold-btn" id="${uid}-btn-measure-yr">
                                    <i class="fa-solid fa-gauge-high" aria-hidden="true"></i> Measure E_yr
                                </button>
                            </div>
                            <div class="slab-meter-vals">
                                <div>
                                    <span>Station Annual E_yr</span>
                                    <strong id="${uid}-meter-st">--</strong>
                                </div>
                                <div>
                                    <span>Ideal Reference E_yr</span>
                                    <strong id="${uid}-meter-id">--</strong>
                                </div>
                            </div>
                            <div class="slab-inline-hint" id="${uid}-meter-note">
                                Measures full-year yield at the currently dialed (β, γ_p) orientation.
                            </div>
                        </div>

                        <div style="display:flex; gap:6px; flex-wrap:wrap;">
                            <button type="button" class="slab-btn" id="${uid}-btn-log-point">
                                <i class="fa-solid fa-plus" aria-hidden="true"></i> Log Probe
                            </button>
                            <button type="button" class="slab-btn" id="${uid}-btn-copy-csv">
                                <i class="fa-regular fa-copy" aria-hidden="true"></i> Copy Log CSV
                            </button>
                            <button type="button" class="slab-btn" id="${uid}-btn-clear-log">
                                Clear Log
                            </button>
                        </div>
                    </div>

                    <div class="slab-plots-stack">
                        <div class="slab-plot-card">
                            <div class="slab-plot-head">
                                <span class="slab-plot-title">Diurnal Power Telemetry P(t)</span>
                                <div class="slab-plot-legend">
                                    <span class="slab-leg-item"><span class="slab-leg-swatch" style="background:#FFCF5C;"></span>Station P_meas(t)</span>
                                    <span class="slab-leg-item"><span class="slab-leg-swatch" style="background:#35E6FF;"></span>Ideal P_ideal(t)</span>
                                    <span class="slab-leg-item" id="${uid}-daily-kwh-badge" style="color:var(--text-pure);">--</span>
                                </div>
                            </div>
                            <div class="slab-canvas-wrap">
                                <canvas class="slab-canvas" id="${uid}-canvas-diurnal" aria-label="Diurnal power telemetry plot"></canvas>
                            </div>
                            <div class="slab-probe-strip" id="${uid}-probe-diurnal">
                                Move cursor across P(t) to read solar time t, altitude h_☉, compass azimuth A_☉, airmass m, and ΔP.
                            </div>
                        </div>

                        <div class="slab-plot-card">
                            <div class="slab-plot-head">
                                <span class="slab-plot-title" id="${uid}-diag-title">Residual Profile ΔP(t) = P_meas(t) − P_ideal(t)</span>
                                <div class="slab-preset-group">
                                    <button type="button" class="slab-btn active" id="${uid}-diag-residual">Residual ΔP(t)</button>
                                    <button type="button" class="slab-btn" id="${uid}-diag-langley">Airmass Diagnostic</button>
                                    <select id="${uid}-langley-window" class="slab-num-input" style="width:auto; text-align:left; display:none;" aria-label="Airmass regression time window">
                                        <option value="afternoon">Afternoon (t ≥ 12h)</option>
                                        <option value="morning">Morning (t &lt; 12h)</option>
                                        <option value="all">All Unblocked</option>
                                    </select>
                                </div>
                            </div>
                            <div class="slab-canvas-wrap">
                                <canvas class="slab-canvas compact" id="${uid}-canvas-diag" aria-label="Station residual and airmass diagnostic plot"></canvas>
                            </div>
                            <div class="slab-probe-strip" id="${uid}-probe-diag">
                                Inspect systematic residuals or switch to the Airmass Diagnostic to regress ln(P / (I₀ cos θ_i)) against m = csc h_☉.
                            </div>
                        </div>
                    </div>
                </div>

                <div class="slab-plot-card">
                    <div class="slab-plot-head">
                        <span class="slab-plot-title">Experimental Measurement Log</span>
                        <span class="slab-inline-hint" id="${uid}-log-count">0 recorded measurements</span>
                    </div>
                    <div class="slab-log-table-wrap">
                        <table class="slab-log-table">
                            <thead>
                                <tr>
                                    <th>Type</th>
                                    <th>Day d (λ)</th>
                                    <th>β (deg)</th>
                                    <th>γ_p (deg)</th>
                                    <th>Station Output</th>
                                    <th>Ideal Ref</th>
                                    <th>Notes / Fit</th>
                                </tr>
                            </thead>
                            <tbody id="${uid}-log-tbody">
                                <tr><td colspan="7" style="text-align:center; color:var(--text-muted); padding:14px;">Click "Log Probe" or "Measure E_yr" to record station diagnostics.</td></tr>
                            </tbody>
                        </table>
                    </div>
                </div>
            </div>
        </section>
    `;

    // Element lookup helper
    const el = (suffix) => document.getElementById(`${uid}-${suffix}`);

    // State
    const idealState = {
        phiDeg: 42.0,
        eps0Deg: 25.0,
        tau0: 0.25,
        eta: 0.55,
        e: 0.25,
        varpiDeg: 60.0
    };

    const stationState = {
        day: 80.0,
        betaDeg: 42.0,
        gammaDeg: 0.0,
        noisy: false,
        diagMode: 'residual', // 'residual' | 'langley'
        langleyWindow: 'afternoon'
    };

    let activeTab = initialTab;
    let idealCache = null;
    let clipCurveCache = null;
    let clipCurveKey = '';
    let stationTelemetry = null;
    let latestLangleyFit = null;
    let latestAnnualMeter = null;
    const probeLog = [];

    // Hover states
    let hoverYieldBetaDeg = null;
    let hoverClipIdx = null;
    let hoverDiurnalIdx = null;
    let hoverDiagIdx = null;

    // ------------------------------------------------------------------------
    // TAB SWITCHING
    // ------------------------------------------------------------------------
    function setTab(tabName) {
        activeTab = tabName;
        const isIdeal = tabName === 'ideal';
        el('panel-ideal').hidden = !isIdeal;
        el('panel-station').hidden = isIdeal;
        el('tab-ideal').classList.toggle('active', isIdeal);
        el('tab-ideal').setAttribute('aria-selected', String(isIdeal));
        el('tab-station').classList.toggle('active', !isIdeal);
        el('tab-station').setAttribute('aria-selected', String(!isIdeal));

        requestAnimationFrame(() => {
            if (isIdeal) {
                renderIdealPlots();
            } else {
                refreshStationTelemetry();
            }
        });
    }

    el('tab-ideal').addEventListener('click', () => setTab('ideal'));
    el('tab-station').addEventListener('click', () => setTab('station'));

    // ------------------------------------------------------------------------
    // TAB 1: IDEAL THEORETICAL MODEL COMPUTATION & PLOTTING
    // ------------------------------------------------------------------------
    function recomputeIdeal() {
        const phi = idealState.phiDeg * DEG;
        const eps0 = idealState.eps0Deg * DEG;
        const tau0 = idealState.tau0;
        const eta = idealState.eta;
        const e = idealState.e;
        const varpi = idealState.varpiDeg * DEG;

        const tSingle0 = performance.now();
        const opt = optimizeTilt1D({ phi, eps0, tau0, eta, e, varpi, nLam: 96 }, 1e-5);
        const optMs = performance.now() - tSingle0;

        // Curve E_yr(beta) over 0..90 deg (46 pts)
        const curve = [];
        const tEval0 = performance.now();
        for (let bDeg = 0; bDeg <= 90; bDeg += 2) {
            const res = computeAnnualYield({ phi, eps0, beta: bDeg * DEG, tau0, eta, e, varpi, nLam: 64 });
            curve.push({ betaDeg: bDeg, kwh: res.annualKwh });
        }
        const singleEvalMs = (performance.now() - tEval0) / curve.length;

        const ana = analyticalSmallEpsOptTilt(phi, eps0, tau0);
        const { invR2: maxInvR2 } = keplerFactors(varpi, e, varpi);

        // Cache beta_opt(eta) sweep + crossovers only when (phi, eps0, tau0, e, varpi) change
        const cKey = `${idealState.phiDeg}|${idealState.eps0Deg}|${idealState.tau0}|${idealState.e}|${idealState.varpiDeg}`;
        if (cKey !== clipCurveKey) {
            clipCurveKey = cKey;
            const etaHi = Math.min(2.0, Math.max(1.15, maxInvR2 * 1.05));
            const etaSamples = [];
            const nPts = 28;
            for (let i = 0; i <= nPts; i++) {
                const etaVal = 0.08 + ((etaHi - 0.08) * i) / nPts;
                const o = optimizeTilt1D({ phi, eps0, tau0, eta: etaVal, e, varpi, nLam: 48 }, 5e-5);
                etaSamples.push({ eta: etaVal, betaOptDeg: o.betaOptDeg });
            }
            const crossovers = eps0 > 1e-4 ? findClippingCrossovers({ phi, eps0, tau0, e, varpi, nLam: 96 }) : [];
            clipCurveCache = { etaHi, samples: etaSamples, crossovers };
        }

        idealCache = { opt, optMs, singleEvalMs, curve, ana, maxInvR2 };

        // Update KPI strip
        const diff = opt.betaOptDeg - idealState.phiDeg;
        el('kpi-bopt').textContent = `${opt.betaOptDeg.toFixed(2)}°`;
        el('kpi-bdiff').textContent = `β_opt − φ = ${diff >= 0 ? '+' : ''}${diff.toFixed(2)}°`;
        el('kpi-eyr').textContent = `${opt.annualKwh.toFixed(1)}`;
        el('kpi-e0').textContent = `kWh m⁻² yr⁻¹ (${(opt.annualKwh / 8760 * 100).toFixed(1)}% cap)`;

        const anaDeg = ana.betaApprox * RAD;
        el('kpi-bana').textContent = eps0 < 1e-6 ? `${idealState.phiDeg.toFixed(2)}° (Exact)` : `${anaDeg.toFixed(2)}°`;
        el('kpi-bessel').textContent = tau0 === 0
            ? 'Vacuum: φ − ¼ε₀² tan φ'
            : `u=${ana.u.toFixed(2)}, uK₁/Ki₂=${ana.besselFactor.toFixed(3)}, ξ=${Number.isFinite(ana.xi) ? ana.xi.toFixed(1) : '∞'}`;

        const crs = clipCurveCache.crossovers;
        el('kpi-cross').textContent = crs.length === 2
            ? `${crs[0].toFixed(3)} / ${crs[1].toFixed(3)}`
            : crs.length === 1
                ? `${crs[0].toFixed(3)}`
                : 'None (β_opt ≤ φ)';
        el('kpi-perf').textContent = `E_yr: ${singleEvalMs.toFixed(2)} ms · Brent: ${optMs.toFixed(1)} ms`;

        const isClipping = eta < maxInvR2 * (tau0 > 0 ? Math.exp(-tau0) : 1.0);
        const clipTag = el('clip-tag');
        clipTag.textContent = isClipping ? `Clipped (η=${eta.toFixed(2)})` : 'Unclipped Linear';
        clipTag.style.color = isClipping ? 'var(--accent-rose)' : 'var(--accent-green)';

        renderIdealPlots();
    }

    function renderYieldPlot() {
        const canvas = el('canvas-yield');
        if (!canvas || !idealCache) return;
        const { ctx, w, h } = setupHiDpiCanvas(canvas);
        const pad = { top: 18, right: 18, bottom: 38, left: 56 };
        const { curve, opt, ana } = idealCache;

        let yMax = 0;
        for (const pt of curve) if (pt.kwh > yMax) yMax = pt.kwh;
        yMax = Math.max(100, Math.ceil((yMax * 1.08) / 100) * 100);

        const xTicks = [0, 15, 30, 45, 60, 75, 90];
        const yTicks = niceTicks(0, yMax, 5);
        const { toX, toY, plotH } = drawGridAndAxes(
            ctx, w, h, pad, [0, 90], [0, yMax], xTicks, yTicks,
            'Panel Tilt Angle β (deg)', 'Annual Yield E_yr (kWh m⁻² yr⁻¹)'
        );

        // Vertical reference: beta = phi
        ctx.save();
        ctx.strokeStyle = 'rgba(138, 148, 166, 0.55)';
        ctx.setLineDash([4, 4]);
        ctx.lineWidth = 1.2;
        ctx.beginPath();
        ctx.moveTo(toX(idealState.phiDeg), pad.top);
        ctx.lineTo(toX(idealState.phiDeg), pad.top + plotH);
        ctx.stroke();
        ctx.restore();

        // Analytical small-eps0 marker (when inside [0, 90] and unclipped)
        const anaDeg = ana.betaApprox * RAD;
        if (anaDeg >= 0 && anaDeg <= 90) {
            ctx.save();
            ctx.strokeStyle = 'rgba(255, 207, 92, 0.72)';
            ctx.setLineDash([3, 3]);
            ctx.lineWidth = 1.3;
            ctx.beginPath();
            ctx.moveTo(toX(anaDeg), pad.top);
            ctx.lineTo(toX(anaDeg), pad.top + plotH);
            ctx.stroke();
            ctx.restore();
        }

        // Main yield curve
        ctx.strokeStyle = '#35E6FF';
        ctx.lineWidth = 2.2;
        ctx.beginPath();
        curve.forEach((pt, idx) => {
            const px = toX(pt.betaDeg);
            const py = toY(pt.kwh);
            if (idx === 0) ctx.moveTo(px, py);
            else ctx.lineTo(px, py);
        });
        ctx.stroke();

        // Subtle area fill
        ctx.fillStyle = 'rgba(53, 230, 255, 0.06)';
        ctx.lineTo(toX(90), toY(0));
        ctx.lineTo(toX(0), toY(0));
        ctx.closePath();
        ctx.fill();

        // Optimal point marker
        const optX = toX(opt.betaOptDeg);
        const optY = toY(opt.annualKwh);
        ctx.strokeStyle = 'rgba(43, 227, 138, 0.65)';
        ctx.lineWidth = 1.3;
        ctx.beginPath();
        ctx.moveTo(optX, optY);
        ctx.lineTo(optX, pad.top + plotH);
        ctx.stroke();

        ctx.fillStyle = '#2BE38A';
        ctx.beginPath();
        ctx.arc(optX, optY, 4.5, 0, Math.PI * 2);
        ctx.fill();

        // Hover crosshair
        if (hoverYieldBetaDeg !== null) {
            const idx = Math.max(0, Math.min(curve.length - 1, Math.round(hoverYieldBetaDeg / 2)));
            const pt = curve[idx];
            const hx = toX(pt.betaDeg);
            const hy = toY(pt.kwh);
            ctx.strokeStyle = 'rgba(255, 255, 255, 0.35)';
            ctx.lineWidth = 1;
            ctx.beginPath();
            ctx.moveTo(hx, pad.top);
            ctx.lineTo(hx, pad.top + plotH);
            ctx.stroke();
            ctx.fillStyle = '#FFFFFF';
            ctx.beginPath();
            ctx.arc(hx, hy, 3.5, 0, Math.PI * 2);
            ctx.fill();

            const relOpt = ((pt.kwh - opt.annualKwh) / Math.max(1e-6, opt.annualKwh)) * 100;
            el('probe-yield').innerHTML = `<span>β = <strong>${pt.betaDeg.toFixed(1)}°</strong></span><span>β − φ = <strong>${(pt.betaDeg - idealState.phiDeg >= 0 ? '+' : '')}${(pt.betaDeg - idealState.phiDeg).toFixed(1)}°</strong></span><span>E_yr = <strong>${pt.kwh.toFixed(1)} kWh m⁻²</strong></span><span>vs. Peak: <strong>${relOpt.toFixed(2)}%</strong></span>`;
        }
    }

    function renderClipPlot() {
        const canvas = el('canvas-clip');
        if (!canvas || !clipCurveCache) return;
        const { ctx, w, h } = setupHiDpiCanvas(canvas);
        const pad = { top: 18, right: 18, bottom: 38, left: 56 };
        const { etaHi, samples, crossovers } = clipCurveCache;

        let yMax = Math.max(idealState.phiDeg + 10, 50);
        for (const s of samples) if (s.betaOptDeg + 6 > yMax) yMax = s.betaOptDeg + 6;
        yMax = Math.min(90, Math.ceil(yMax / 10) * 10);

        const xTicks = niceTicks(0, etaHi, 6);
        const yTicks = niceTicks(0, yMax, 5);
        const { toX, toY, plotW, plotH } = drawGridAndAxes(
            ctx, w, h, pad, [0, etaHi], [0, yMax], xTicks, yTicks,
            'Inverter Clipping Threshold η = P_max / I₀', 'Optimal Tilt β_opt (deg)'
        );

        // Shade steep-tilt region beta > phi
        if (idealState.phiDeg < yMax) {
            ctx.fillStyle = 'rgba(255, 193, 204, 0.05)';
            ctx.fillRect(pad.left, pad.top, plotW, toY(idealState.phiDeg) - pad.top);

            ctx.save();
            ctx.strokeStyle = 'rgba(138, 148, 166, 0.65)';
            ctx.setLineDash([4, 4]);
            ctx.lineWidth = 1.2;
            ctx.beginPath();
            ctx.moveTo(pad.left, toY(idealState.phiDeg));
            ctx.lineTo(pad.left + plotW, toY(idealState.phiDeg));
            ctx.stroke();
            ctx.restore();
        }

        // Main beta_opt(eta) curve
        ctx.strokeStyle = '#35E6FF';
        ctx.lineWidth = 2.2;
        ctx.beginPath();
        samples.forEach((s, idx) => {
            const px = toX(s.eta);
            const py = toY(s.betaOptDeg);
            if (idx === 0) ctx.moveTo(px, py);
            else ctx.lineTo(px, py);
        });
        ctx.stroke();

        // Exact crossover markers
        for (const etaC of crossovers) {
            const cx = toX(etaC);
            const cy = toY(idealState.phiDeg);
            ctx.fillStyle = '#FFC1CC';
            ctx.beginPath();
            ctx.arc(cx, cy, 4.5, 0, Math.PI * 2);
            ctx.fill();
        }

        // Current slider eta marker
        if (idealState.eta <= etaHi && idealCache) {
            const curX = toX(idealState.eta);
            const curY = toY(idealCache.opt.betaOptDeg);
            ctx.strokeStyle = 'rgba(255, 207, 92, 0.75)';
            ctx.lineWidth = 1.3;
            ctx.beginPath();
            ctx.moveTo(curX, pad.top);
            ctx.lineTo(curX, pad.top + plotH);
            ctx.stroke();
            ctx.fillStyle = '#FFCF5C';
            ctx.beginPath();
            ctx.arc(curX, curY, 4.5, 0, Math.PI * 2);
            ctx.fill();
        }

        if (hoverClipIdx !== null && samples[hoverClipIdx]) {
            const s = samples[hoverClipIdx];
            const hx = toX(s.eta);
            const hy = toY(s.betaOptDeg);
            ctx.strokeStyle = 'rgba(255, 255, 255, 0.32)';
            ctx.lineWidth = 1;
            ctx.beginPath();
            ctx.moveTo(hx, pad.top);
            ctx.lineTo(hx, pad.top + plotH);
            ctx.stroke();
            ctx.fillStyle = '#FFFFFF';
            ctx.beginPath();
            ctx.arc(hx, hy, 3.2, 0, Math.PI * 2);
            ctx.fill();

            const d = s.betaOptDeg - idealState.phiDeg;
            el('probe-clip').innerHTML = `<span>η = <strong>${s.eta.toFixed(3)}</strong></span><span>β_opt = <strong>${s.betaOptDeg.toFixed(2)}°</strong></span><span>β_opt − φ = <strong>${d >= 0 ? '+' : ''}${d.toFixed(2)}°</strong></span><span>${d > 0.05 ? 'Steep-Tilt Regime (β_opt &gt; φ)' : 'Sub-Latitude Regime (β_opt ≤ φ)'}</span>`;
        }
    }

    function renderIdealPlots() {
        renderYieldPlot();
        renderClipPlot();
    }

    // Bind Ideal Sliders & Inputs
    function bindDualControl(rangeId, numId, stateObj, key, onChange) {
        const rangeEl = el(rangeId);
        const numEl = el(numId);
        const min = parseFloat(rangeEl.min);
        const max = parseFloat(rangeEl.max);
        const apply = (val) => {
            const clamped = Math.max(min, Math.min(max, Number.isFinite(val) ? val : stateObj[key]));
            stateObj[key] = clamped;
            rangeEl.value = String(clamped);
            numEl.value = String(clamped);
            onChange();
        };
        rangeEl.addEventListener('input', () => apply(parseFloat(rangeEl.value)));
        numEl.addEventListener('change', () => apply(parseFloat(numEl.value)));
        return apply;
    }

    const setPhi = bindDualControl('phi', 'phi-num', idealState, 'phiDeg', recomputeIdeal);
    const setEps = bindDualControl('eps', 'eps-num', idealState, 'eps0Deg', recomputeIdeal);
    const setTau = bindDualControl('tau', 'tau-num', idealState, 'tau0', recomputeIdeal);
    const setEta = bindDualControl('eta', 'eta-num', idealState, 'eta', recomputeIdeal);
    const setEcc = bindDualControl('ecc', 'ecc-num', idealState, 'e', recomputeIdeal);
    const setVarpi = bindDualControl('varpi', 'varpi-num', idealState, 'varpiDeg', recomputeIdeal);

    el('preset-btns').addEventListener('click', (ev) => {
        const btn = ev.target.closest('[data-preset]');
        if (!btn) return;
        const preset = PRESETS.find((p) => p.id === btn.dataset.preset);
        if (!preset) return;
        idealState.phiDeg = preset.phiDeg;
        idealState.eps0Deg = preset.eps0Deg;
        idealState.tau0 = preset.tau0;
        idealState.eta = preset.eta;
        idealState.e = preset.e;
        idealState.varpiDeg = preset.varpiDeg;

        el('phi').value = el('phi-num').value = String(preset.phiDeg);
        el('eps').value = el('eps-num').value = String(preset.eps0Deg);
        el('tau').value = el('tau-num').value = String(preset.tau0);
        el('eta').value = el('eta-num').value = String(preset.eta);
        el('ecc').value = el('ecc-num').value = String(preset.e);
        el('varpi').value = el('varpi-num').value = String(preset.varpiDeg);
        recomputeIdeal();
    });

    // Hover events on Tab 1 Canvases
    el('canvas-yield').addEventListener('pointermove', (ev) => {
        const canvas = el('canvas-yield');
        const rect = canvas.getBoundingClientRect();
        const padLeft = 56;
        const padRight = 18;
        const xFrac = (ev.clientX - rect.left - padLeft) / Math.max(1, rect.width - padLeft - padRight);
        hoverYieldBetaDeg = Math.max(0, Math.min(90, xFrac * 90));
        renderYieldPlot();
    });
    el('canvas-yield').addEventListener('pointerleave', () => {
        hoverYieldBetaDeg = null;
        renderYieldPlot();
    });

    el('canvas-clip').addEventListener('pointermove', (ev) => {
        if (!clipCurveCache) return;
        const canvas = el('canvas-clip');
        const rect = canvas.getBoundingClientRect();
        const padLeft = 56;
        const padRight = 18;
        const xFrac = (ev.clientX - rect.left - padLeft) / Math.max(1, rect.width - padLeft - padRight);
        const etaHover = Math.max(0, Math.min(clipCurveCache.etaHi, xFrac * clipCurveCache.etaHi));
        let bestI = 0;
        let bestDist = Infinity;
        clipCurveCache.samples.forEach((s, i) => {
            const d = Math.abs(s.eta - etaHover);
            if (d < bestDist) {
                bestDist = d;
                bestI = i;
            }
        });
        hoverClipIdx = bestI;
        renderClipPlot();
    });
    el('canvas-clip').addEventListener('pointerleave', () => {
        hoverClipIdx = null;
        renderClipPlot();
    });

    // ------------------------------------------------------------------------
    // TAB 2: VIRTUAL STATION LAB (PARTS 4–5)
    // ------------------------------------------------------------------------
    let telemetryReqId = 0;
    async function refreshStationTelemetry() {
        const reqId = ++telemetryReqId;
        const data = await queryDiurnalTelemetry({
            day: stationState.day,
            betaDeg: stationState.betaDeg,
            gammaDeg: stationState.gammaDeg,
            noisy: stationState.noisy,
            sampleCount: 289
        });
        if (reqId !== telemetryReqId) return;
        stationTelemetry = data;

        el('st-ephem').textContent = `d = ${data.day.toFixed(2)} · λ = ${data.lambdaDeg.toFixed(1)}° · δ = ${data.deltaDeg >= 0 ? '+' : ''}${data.deltaDeg.toFixed(2)}°`;
        const dRes = data.dailyResidualKwh;
        el('daily-kwh-badge').textContent = `Day E: ${data.stationDailyKwh.toFixed(2)} vs ${data.idealDailyKwh.toFixed(2)} kWh/m² (${dRes >= 0 ? '+' : ''}${dRes.toFixed(2)})`;

        renderStationPlots();
    }

    function renderDiurnalPlot() {
        const canvas = el('canvas-diurnal');
        if (!canvas || !stationTelemetry) return;
        const { ctx, w, h } = setupHiDpiCanvas(canvas);
        const pad = { top: 18, right: 18, bottom: 38, left: 56 };
        const pts = stationTelemetry.points;

        const yMax = 1000;
        const xTicks = [0, 3, 6, 9, 12, 15, 18, 21, 24];
        const yTicks = [0, 200, 400, 600, 800, 1000];
        const { toX, toY, plotH } = drawGridAndAxes(
            ctx, w, h, pad, [0, 24], [0, yMax], xTicks, yTicks,
            'Local Solar Time t (hours)', 'Irradiance / Power P (W m⁻²)'
        );

        // Ideal Reference curve (cyan dashed)
        ctx.save();
        ctx.strokeStyle = '#35E6FF';
        ctx.lineWidth = 1.8;
        ctx.setLineDash([5, 4]);
        ctx.beginPath();
        pts.forEach((p, i) => {
            const px = toX(p.solarHour);
            const py = toY(Math.min(yMax, p.idealPowerW));
            if (i === 0) ctx.moveTo(px, py);
            else ctx.lineTo(px, py);
        });
        ctx.stroke();
        ctx.restore();

        // Station Telemetry curve (gold solid)
        ctx.strokeStyle = '#FFCF5C';
        ctx.lineWidth = 2.2;
        ctx.beginPath();
        pts.forEach((p, i) => {
            const px = toX(p.solarHour);
            const py = toY(Math.min(yMax, p.stationPowerW));
            if (i === 0) ctx.moveTo(px, py);
            else ctx.lineTo(px, py);
        });
        ctx.stroke();

        // Hover crosshair
        if (hoverDiurnalIdx !== null && pts[hoverDiurnalIdx]) {
            const p = pts[hoverDiurnalIdx];
            const hx = toX(p.solarHour);
            ctx.strokeStyle = 'rgba(255, 255, 255, 0.35)';
            ctx.lineWidth = 1;
            ctx.beginPath();
            ctx.moveTo(hx, pad.top);
            ctx.lineTo(hx, pad.top + plotH);
            ctx.stroke();

            ctx.fillStyle = '#FFCF5C';
            ctx.beginPath();
            ctx.arc(hx, toY(Math.min(yMax, p.stationPowerW)), 4, 0, Math.PI * 2);
            ctx.fill();

            ctx.fillStyle = '#35E6FF';
            ctx.beginPath();
            ctx.arc(hx, toY(Math.min(yMax, p.idealPowerW)), 3.2, 0, Math.PI * 2);
            ctx.fill();

            const mStr = Number.isFinite(p.airmass) && p.airmass < 50 ? p.airmass.toFixed(3) : '—';
            el('probe-diurnal').innerHTML = [
                `<span>t = <strong>${formatSolarTime(p.solarHour)}</strong> (${p.solarHour.toFixed(2)}h)</span>`,
                `<span>h_☉ = <strong>${p.hDeg.toFixed(2)}°</strong></span>`,
                `<span>A_☉ = <strong>${p.azDeg.toFixed(1)}°</strong></span>`,
                `<span>m = <strong>${mStr}</strong></span>`,
                `<span>cos θ_i = <strong>${p.cosTheta.toFixed(3)}</strong></span>`,
                `<span>P_meas = <strong style="color:var(--accent-gold);">${p.stationPowerW.toFixed(1)} W/m²</strong></span>`,
                `<span>P_ideal = <strong style="color:var(--accent-blue);">${p.idealPowerW.toFixed(1)} W/m²</strong></span>`,
                `<span>ΔP = <strong>${p.residualW >= 0 ? '+' : ''}${p.residualW.toFixed(1)}</strong></span>`
            ].join('');
        }
    }

    function renderDiagnosticPlot() {
        const canvas = el('canvas-diag');
        if (!canvas || !stationTelemetry) return;
        const { ctx, w, h } = setupHiDpiCanvas(canvas);
        const pad = { top: 18, right: 18, bottom: 38, left: 56 };
        const pts = stationTelemetry.points;

        if (stationState.diagMode === 'residual') {
            el('diag-title').textContent = 'Residual Profile ΔP(t) = P_meas(t) − P_ideal(t)';
            el('langley-window').style.display = 'none';

            let maxAbs = 120;
            for (const p of pts) {
                const a = Math.abs(p.residualW);
                if (a > maxAbs) maxAbs = a;
            }
            const yLim = Math.ceil((maxAbs * 1.12) / 50) * 50;
            const xTicks = [0, 3, 6, 9, 12, 15, 18, 21, 24];
            const yTicks = niceTicks(-yLim, yLim, 4);
            const { toX, toY, plotW, plotH } = drawGridAndAxes(
                ctx, w, h, pad, [0, 24], [-yLim, yLim], xTicks, yTicks,
                'Local Solar Time t (hours)', 'Residual ΔP (W m⁻²)'
            );

            // Zero baseline
            const y0 = toY(0);
            ctx.strokeStyle = 'rgba(255, 255, 255, 0.25)';
            ctx.lineWidth = 1.1;
            ctx.beginPath();
            ctx.moveTo(pad.left, y0);
            ctx.lineTo(pad.left + plotW, y0);
            ctx.stroke();

            // Residual trace
            ctx.strokeStyle = '#FFC1CC';
            ctx.lineWidth = 1.9;
            ctx.beginPath();
            pts.forEach((p, i) => {
                const px = toX(p.solarHour);
                const py = toY(Math.max(-yLim, Math.min(yLim, p.residualW)));
                if (i === 0) ctx.moveTo(px, py);
                else ctx.lineTo(px, py);
            });
            ctx.stroke();

            if (hoverDiagIdx !== null && pts[hoverDiagIdx]) {
                const p = pts[hoverDiagIdx];
                const hx = toX(p.solarHour);
                ctx.strokeStyle = 'rgba(255, 255, 255, 0.35)';
                ctx.lineWidth = 1;
                ctx.beginPath();
                ctx.moveTo(hx, pad.top);
                ctx.lineTo(hx, pad.top + plotH);
                ctx.stroke();
                ctx.fillStyle = '#FFC1CC';
                ctx.beginPath();
                ctx.arc(hx, toY(Math.max(-yLim, Math.min(yLim, p.residualW))), 3.5, 0, Math.PI * 2);
                ctx.fill();

                const ratioStr = p.idealPowerW > 1 ? `${((p.stationPowerW / p.idealPowerW) * 100).toFixed(1)}%` : '—';
                el('probe-diag').innerHTML = `<span>t = <strong>${formatSolarTime(p.solarHour)}</strong></span><span>h_☉ = <strong>${p.hDeg.toFixed(2)}°</strong></span><span>A_☉ = <strong>${p.azDeg.toFixed(1)}°</strong></span><span>ΔP = <strong>${p.residualW >= 0 ? '+' : ''}${p.residualW.toFixed(1)} W/m²</strong></span><span>P_meas / P_ideal = <strong>${ratioStr}</strong></span>`;
            }
            return;
        }

        // Langley / Airmass Diagnostic Mode: y = ln(P_meas / (I0 * cosTheta)) vs airmass m = 1/sin(h)
        el('diag-title').textContent = 'Airmass Diagnostic: ln[P_meas / (I₀ cos θ_i)] vs. Airmass m = csc h_☉';
        el('langley-window').style.display = 'inline-block';

        const win = stationState.langleyWindow;
        const langleyPts = pts
            .filter((p) => {
                if (p.stationPowerW <= 1.0 || p.cosTheta <= 0.08 || p.hDeg <= 6.0 || p.airmass > 8.0) return false;
                if (win === 'afternoon') return p.solarHour >= 12.0;
                if (win === 'morning') return p.solarHour < 12.0;
                return true;
            })
            .map((p) => ({
                m: p.airmass,
                y: Math.log(p.stationPowerW / (I0_NOMINAL * p.cosTheta)),
                solarHour: p.solarHour,
                hDeg: p.hDeg
            }));

        const mMax = Math.max(4.5, ...langleyPts.map((p) => p.m));
        const xMax = Math.min(8.5, Math.ceil(mMax * 1.08));
        const yMin = -Math.max(1.8, Math.ceil(Math.max(1.2, ...langleyPts.map((p) => -p.y)) * 1.15 * 2) / 2);
        const yMax = 0.2;

        const xTicks = niceTicks(0, xMax, 5);
        const yTicks = niceTicks(yMin, yMax, 5);
        const { toX, toY } = drawGridAndAxes(
            ctx, w, h, pad, [0, xMax], [yMin, yMax], xTicks, yTicks,
            'Relative Airmass m = 1 / sin h_☉', 'ln[ P_meas / (I₀ cos θ_i) ]'
        );

        // Ideal Reference Line: y = -tau_ideal * m
        ctx.save();
        ctx.strokeStyle = '#35E6FF';
        ctx.setLineDash([5, 4]);
        ctx.lineWidth = 1.6;
        ctx.beginPath();
        ctx.moveTo(toX(0), toY(0));
        ctx.lineTo(toX(xMax), toY(-STATION_BASELINE.tauIdeal * xMax));
        ctx.stroke();
        ctx.restore();

        // Ordinary least squares regression on active window
        latestLangleyFit = null;
        if (langleyPts.length >= 3) {
            let sx = 0, sy = 0, sxx = 0, sxy = 0;
            for (const p of langleyPts) {
                sx += p.m;
                sy += p.y;
                sxx += p.m * p.m;
                sxy += p.m * p.y;
            }
            const n = langleyPts.length;
            const denom = n * sxx - sx * sx;
            if (Math.abs(denom) > 1e-12) {
                const slope = (n * sxy - sx * sy) / denom;
                const intercept = (sy - slope * sx) / n;
                latestLangleyFit = { slope, intercept, tauInferred: -slope, n };

                ctx.strokeStyle = '#2BE38A';
                ctx.lineWidth = 1.8;
                ctx.beginPath();
                ctx.moveTo(toX(0), toY(Math.max(yMin, Math.min(yMax, intercept))));
                ctx.lineTo(toX(xMax), toY(Math.max(yMin, Math.min(yMax, intercept + slope * xMax))));
                ctx.stroke();
            }
        }

        // Scatter points
        ctx.fillStyle = '#FFCF5C';
        for (const p of langleyPts) {
            const px = toX(p.m);
            const py = toY(Math.max(yMin, Math.min(yMax, p.y)));
            ctx.beginPath();
            ctx.arc(px, py, 2.3, 0, Math.PI * 2);
            ctx.fill();
        }

        if (latestLangleyFit) {
            el('probe-diag').innerHTML = [
                `<span>OLS Fit (N=${latestLangleyFit.n}):</span>`,
                `<span>Slope = <strong style="color:var(--accent-green);">${latestLangleyFit.slope.toFixed(4)}</strong> (inferred τ_eff = <strong>${latestLangleyFit.tauInferred.toFixed(4)}</strong>)</span>`,
                `<span>Zero-airmass intercept = <strong>${latestLangleyFit.intercept >= 0 ? '+' : ''}${latestLangleyFit.intercept.toFixed(4)}</strong></span>`,
                `<span>Ideal Ref slope = <strong>−${STATION_BASELINE.tauIdeal.toFixed(2)}</strong></span>`
            ].join('');
        } else {
            el('probe-diag').textContent = 'Insufficient unblocked points in the selected window for linear regression.';
        }
    }

    function renderStationPlots() {
        renderDiurnalPlot();
        renderDiagnosticPlot();
    }

    function renderProbeLog() {
        const tbody = el('log-tbody');
        el('log-count').textContent = `${probeLog.length} recorded measurement${probeLog.length === 1 ? '' : 's'}`;
        if (!probeLog.length) {
            tbody.innerHTML = '<tr><td colspan="7" style="text-align:center; color:var(--text-muted); padding:14px;">Click "Log Probe" or "Measure E_yr" to record station diagnostics.</td></tr>';
            return;
        }
        tbody.innerHTML = probeLog.map((row) => `
            <tr>
                <td>${row.kind}</td>
                <td>${row.dayLabel}</td>
                <td>${row.betaDeg.toFixed(1)}°</td>
                <td>${row.gammaDeg >= 0 ? '+' : ''}${row.gammaDeg.toFixed(1)}°</td>
                <td style="color:var(--accent-gold); font-weight:700;">${row.stationOut}</td>
                <td style="color:var(--accent-blue);">${row.idealOut}</td>
                <td>${row.notes}</td>
            </tr>
        `).join('');
    }

    // Bind Station Controls
    bindDualControl('day', 'day-num', stationState, 'day', refreshStationTelemetry);
    bindDualControl('st-beta', 'st-beta-num', stationState, 'betaDeg', refreshStationTelemetry);
    bindDualControl('st-gamma', 'st-gamma-num', stationState, 'gammaDeg', refreshStationTelemetry);

    el('st-noise').addEventListener('change', (ev) => {
        stationState.noisy = Boolean(ev.target.checked);
        refreshStationTelemetry();
    });

    el('cardinal-btns').addEventListener('click', (ev) => {
        const btn = ev.target.closest('[data-day]');
        if (!btn) return;
        const d = parseFloat(btn.dataset.day);
        stationState.day = d;
        el('day').value = el('day-num').value = d.toFixed(2);
        refreshStationTelemetry();
    });

    el('btn-tilt-0').addEventListener('click', () => {
        stationState.betaDeg = 0.0;
        el('st-beta').value = el('st-beta-num').value = '0.0';
        refreshStationTelemetry();
    });
    el('btn-tilt-lat').addEventListener('click', () => {
        stationState.betaDeg = STATION_BASELINE.phiDeg;
        el('st-beta').value = el('st-beta-num').value = STATION_BASELINE.phiDeg.toFixed(1);
        refreshStationTelemetry();
    });
    el('btn-az-0').addEventListener('click', () => {
        stationState.gammaDeg = 0.0;
        el('st-gamma').value = el('st-gamma-num').value = '0.0';
        refreshStationTelemetry();
    });

    el('diag-residual').addEventListener('click', () => {
        stationState.diagMode = 'residual';
        el('diag-residual').classList.add('active');
        el('diag-langley').classList.remove('active');
        renderDiagnosticPlot();
    });
    el('diag-langley').addEventListener('click', () => {
        stationState.diagMode = 'langley';
        el('diag-langley').classList.add('active');
        el('diag-residual').classList.remove('active');
        renderDiagnosticPlot();
    });
    el('langley-window').addEventListener('change', (ev) => {
        stationState.langleyWindow = ev.target.value;
        renderDiagnosticPlot();
    });

    el('btn-measure-yr').addEventListener('click', async () => {
        const btn = el('btn-measure-yr');
        btn.disabled = true;
        const res = await queryAnnualMeter({
            betaDeg: stationState.betaDeg,
            gammaDeg: stationState.gammaDeg
        });
        btn.disabled = false;
        latestAnnualMeter = res;
        el('meter-st').textContent = `${res.stationAnnualKwh.toFixed(2)} kWh/m²`;
        el('meter-id').textContent = `${res.idealAnnualKwh.toFixed(2)} kWh/m²`;
        el('meter-note').textContent = `At (β=${res.betaDeg.toFixed(1)}°, γ_p=${res.gammaDeg >= 0 ? '+' : ''}${res.gammaDeg.toFixed(1)}°): Δ = ${res.deltaKwh >= 0 ? '+' : ''}${res.deltaKwh.toFixed(2)} kWh/m² (${res.deltaPct >= 0 ? '+' : ''}${res.deltaPct.toFixed(2)}%)`;

        probeLog.unshift({
            kind: 'Annual Meter',
            dayLabel: 'Full Year',
            betaDeg: res.betaDeg,
            gammaDeg: res.gammaDeg,
            stationOut: `${res.stationAnnualKwh.toFixed(2)} kWh/m²`,
            idealOut: `${res.idealAnnualKwh.toFixed(2)} kWh/m²`,
            notes: `Δ=${res.deltaKwh >= 0 ? '+' : ''}${res.deltaKwh.toFixed(2)} kWh`
        });
        renderProbeLog();
    });

    el('btn-log-point').addEventListener('click', () => {
        if (!stationTelemetry) return;
        const noonPt = stationTelemetry.points[Math.floor(stationTelemetry.points.length / 2)];
        const noteStr = latestLangleyFit && stationState.diagMode === 'langley'
            ? `τ_fit=${latestLangleyFit.tauInferred.toFixed(4)}, int=${latestLangleyFit.intercept.toFixed(3)}`
            : `Noon P=${noonPt.stationPowerW.toFixed(1)} W/m² (h=${noonPt.hDeg.toFixed(1)}°)`;
        probeLog.unshift({
            kind: 'Diurnal Probe',
            dayLabel: `d=${stationTelemetry.day.toFixed(2)} (${stationTelemetry.lambdaDeg.toFixed(0)}°)`,
            betaDeg: stationState.betaDeg,
            gammaDeg: stationState.gammaDeg,
            stationOut: `${stationTelemetry.stationDailyKwh.toFixed(3)} kWh/m²`,
            idealOut: `${stationTelemetry.idealDailyKwh.toFixed(3)} kWh/m²`,
            notes: noteStr
        });
        renderProbeLog();
    });

    el('btn-copy-csv').addEventListener('click', () => {
        if (!probeLog.length) return;
        const header = 'Type,Day,Beta_deg,Gamma_deg,Station_Output,Ideal_Ref,Notes';
        const rows = probeLog.map((r) => `"${r.kind}","${r.dayLabel}",${r.betaDeg.toFixed(2)},${r.gammaDeg.toFixed(2)},"${r.stationOut}","${r.idealOut}","${r.notes}"`);
        navigator.clipboard?.writeText([header, ...rows].join('\n')).catch(() => {});
        const btn = el('btn-copy-csv');
        const orig = btn.innerHTML;
        btn.innerHTML = '<i class="fa-solid fa-check" aria-hidden="true"></i> Copied';
        setTimeout(() => { btn.innerHTML = orig; }, 1200);
    });

    el('btn-clear-log').addEventListener('click', () => {
        probeLog.length = 0;
        renderProbeLog();
    });

    // Hover events on Tab 2 Canvases
    el('canvas-diurnal').addEventListener('pointermove', (ev) => {
        if (!stationTelemetry) return;
        const canvas = el('canvas-diurnal');
        const rect = canvas.getBoundingClientRect();
        const padLeft = 56;
        const padRight = 18;
        const xFrac = Math.max(0, Math.min(1, (ev.clientX - rect.left - padLeft) / Math.max(1, rect.width - padLeft - padRight)));
        hoverDiurnalIdx = Math.round(xFrac * (stationTelemetry.points.length - 1));
        renderDiurnalPlot();
    });
    el('canvas-diurnal').addEventListener('pointerleave', () => {
        hoverDiurnalIdx = null;
        renderDiurnalPlot();
    });

    el('canvas-diag').addEventListener('pointermove', (ev) => {
        if (!stationTelemetry || stationState.diagMode !== 'residual') return;
        const canvas = el('canvas-diag');
        const rect = canvas.getBoundingClientRect();
        const padLeft = 56;
        const padRight = 18;
        const xFrac = Math.max(0, Math.min(1, (ev.clientX - rect.left - padLeft) / Math.max(1, rect.width - padLeft - padRight)));
        hoverDiagIdx = Math.round(xFrac * (stationTelemetry.points.length - 1));
        renderDiagnosticPlot();
    });
    el('canvas-diag').addEventListener('pointerleave', () => {
        hoverDiagIdx = null;
        renderDiagnosticPlot();
    });

    // Resize handling
    const onResize = () => {
        if (activeTab === 'ideal') renderIdealPlots();
        else renderStationPlots();
    };
    window.addEventListener('resize', onResize);

    // Initial render
    recomputeIdeal();
    if (initialTab === 'station') {
        refreshStationTelemetry();
    }

    return {
        destroy() {
            window.removeEventListener('resize', onResize);
        }
    };
}
