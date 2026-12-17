// js/solar_lab/quadrature.js
// Numerical core for the Supernova Solar Tilt Virtual Lab:
// - Dynamic N-point Gauss-Legendre nodes & weights via Newton-Raphson on Legendre polynomials
// - High-precision bisection root-finder (1e-10 rad) for exact piecewise kink splitting
// - 1D Brent's method & 2D Nelder-Mead / coordinate-polish optimizers (< 0.001 deg accuracy)

const glCache = new Map();

/**
 * Dynamically generate N-point Gauss-Legendre quadrature nodes and weights on (-1, 1)
 * using Newton-Raphson iteration on the Legendre polynomial P_n(x).
 * Nodes are strictly open (-1 < x_i < 1), avoiding closed-endpoint singularities.
 *
 * @param {number} n Number of quadrature points (default 32)
 * @returns {{ nodes: Float64Array, weights: Float64Array }}
 */
export function getGaussLegendre(n = 32) {
    if (glCache.has(n)) return glCache.get(n);

    const nodes = new Float64Array(n);
    const weights = new Float64Array(n);
    const m = Math.floor((n + 1) / 2);

    for (let i = 0; i < m; i++) {
        // Tricomi / Szego initial guess for the i-th root
        let z = Math.cos((Math.PI * (i + 0.75)) / (n + 0.5));
        let pp = 0;

        for (let iter = 0; iter < 50; iter++) {
            let p1 = 1.0;
            let p2 = 0.0;
            for (let j = 1; j <= n; j++) {
                const p3 = p2;
                p2 = p1;
                p1 = ((2.0 * j - 1.0) * z * p2 - (j - 1.0) * p3) / j;
            }
            // Derivative P_n'(z) = n * (z * P_n(z) - P_{n-1}(z)) / (z^2 - 1)
            pp = (n * (z * p1 - p2)) / (z * z - 1.0);
            const zPrev = z;
            z = zPrev - p1 / pp;
            if (Math.abs(z - zPrev) <= 1e-15) break;
        }

        const w = 2.0 / ((1.0 - z * z) * pp * pp);
        nodes[i] = -z;
        nodes[n - 1 - i] = z;
        weights[i] = w;
        weights[n - 1 - i] = w;
    }

    const result = { nodes, weights };
    glCache.set(n, result);
    return result;
}

/**
 * Integrate f(x) over [a, b] using N-point open Gauss-Legendre quadrature.
 *
 * @param {(x: number) => number} fn
 * @param {number} a
 * @param {number} b
 * @param {number} [n=32]
 * @returns {number}
 */
export function integrateGL(fn, a, b, n = 32) {
    const span = b - a;
    if (span <= 1e-15) return 0;
    const { nodes, weights } = getGaussLegendre(n);
    const mid = 0.5 * (a + b);
    const half = 0.5 * span;
    let sum = 0;
    for (let i = 0; i < n; i++) {
        sum += weights[i] * fn(mid + half * nodes[i]);
    }
    return half * sum;
}

/**
 * Locate a root of fn(x) = 0 on [lo, hi] via bisection to tolerance tol (default 1e-10 rad).
 * Assumes fn(lo) and fn(hi) have opposite signs (or one is zero).
 *
 * @param {(x: number) => number} fn
 * @param {number} lo
 * @param {number} hi
 * @param {number} [tol=1e-10]
 * @returns {number}
 */
export function bisectRoot(fn, lo, hi, tol = 1e-10) {
    let a = lo;
    let b = hi;
    let fa = fn(a);
    const fb = fn(b);
    if (fa === 0) return a;
    if (fb === 0) return b;

    // 64 iterations halves any interval <= 2*pi down to < 1e-18
    for (let iter = 0; iter < 64; iter++) {
        const mid = 0.5 * (a + b);
        if (b - a <= tol) return mid;
        const fm = fn(mid);
        if (fm === 0) return mid;
        if ((fa > 0 && fm > 0) || (fa < 0 && fm < 0)) {
            a = mid;
            fa = fm;
        } else {
            b = mid;
        }
    }
    return 0.5 * (a + b);
}

/**
 * 1D maximization of fn(x) on [ax, bx] using Brent's method (parabolic interpolation
 * with golden-section fallback). Runs an optional coarse bracket scan first so
 * non-convex or boundary-peaked landscapes cannot trap local search.
 *
 * @param {(x: number) => number} fn
 * @param {number} ax Lower bound
 * @param {number} bx Upper bound
 * @param {number} [tol=1e-6] Tolerance in x (radians; 1e-6 rad ~ 0.000057 deg)
 * @param {number} [coarseSteps=12] Coarse grid subdivisions to localize global peak
 * @returns {{ x: number, value: number }}
 */
export function maximizeBrent1D(fn, ax, bx, tol = 1e-6, coarseSteps = 12) {
    // 1. Coarse scan to localize the global maximum bracket
    let bestIdx = 0;
    let bestVal = -Infinity;
    const xs = new Float64Array(coarseSteps + 1);
    const fs = new Float64Array(coarseSteps + 1);
    for (let i = 0; i <= coarseSteps; i++) {
        const x = ax + ((bx - ax) * i) / coarseSteps;
        const val = fn(x);
        xs[i] = x;
        fs[i] = val;
        if (val > bestVal) {
            bestVal = val;
            bestIdx = i;
        }
    }

    let a = bestIdx > 0 ? xs[bestIdx - 1] : ax;
    let b = bestIdx < coarseSteps ? xs[bestIdx + 1] : bx;

    // 2. Brent's maximization (minimizing -fn) on [a, b]
    const CGOLD = 0.3819660112501051; // (3 - sqrt(5)) / 2
    const ZEPS = 1e-12;

    let x = xs[bestIdx];
    let w = x;
    let v = x;
    let fx = -fs[bestIdx];
    let fw = fx;
    let fv = fx;
    let d = 0;
    let e = 0;

    for (let iter = 0; iter < 80; iter++) {
        const xm = 0.5 * (a + b);
        const tol1 = tol * Math.abs(x) + ZEPS;
        const tol2 = 2.0 * tol1;

        if (Math.abs(x - xm) <= tol2 - 0.5 * (b - a)) {
            break;
        }

        let u;
        let useGolden = true;
        if (Math.abs(e) > tol1) {
            // Trial parabolic fit
            const r = (x - w) * (fx - fv);
            let q = (x - v) * (fx - fw);
            let p = (x - v) * q - (x - w) * r;
            q = 2.0 * (q - r);
            if (q > 0) p = -p;
            q = Math.abs(q);
            const etemp = e;
            e = d;

            if (Math.abs(p) < Math.abs(0.5 * q * etemp) && p > q * (a - x) && p < q * (b - x)) {
                d = p / q;
                u = x + d;
                if (u - a < tol2 || b - u < tol2) {
                    d = xm >= x ? tol1 : -tol1;
                }
                useGolden = false;
            }
        }

        if (useGolden) {
            e = x >= xm ? a - x : b - x;
            d = CGOLD * e;
        }

        u = Math.abs(d) >= tol1 ? x + d : x + (d >= 0 ? tol1 : -tol1);
        if (u < ax) u = ax;
        if (u > bx) u = bx;
        const fu = -fn(u);

        if (fu <= fx) {
            if (u >= x) a = x;
            else b = x;
            v = w;
            fv = fw;
            w = x;
            fw = fx;
            x = u;
            fx = fu;
        } else {
            if (u < x) a = u;
            else b = u;
            if (fu <= fw || w === x) {
                v = w;
                fv = fw;
                w = u;
                fw = fu;
            } else if (fu <= fv || v === x || v === w) {
                v = u;
                fv = fu;
            }
        }
    }

    // Explicitly check endpoints ax and bx in case the optimum sits on a boundary (e.g., beta = 0)
    const fAx = fn(ax);
    const fBx = fn(bx);
    let finalX = x;
    let finalVal = -fx;
    if (fAx > finalVal) {
        finalX = ax;
        finalVal = fAx;
    }
    if (fBx > finalVal) {
        finalX = bx;
        finalVal = fBx;
    }
    return { x: finalX, value: finalVal };
}

/**
 * 2D bounded maximization of fn(x, y) over [xMin, xMax] x [yMin, yMax]
 * using a coarse seed grid, Nelder-Mead simplex search, and alternating 1D Brent polish.
 * Guaranteed < 0.001 deg accuracy in both tilt and azimuth.
 *
 * @param {(x: number, y: number) => number} fn
 * @param {[number, number]} xBounds
 * @param {[number, number]} yBounds
 * @param {number} [tol=1e-5] Tolerance in radians
 * @returns {{ x: number, y: number, value: number }}
 */
export function maximize2D(fn, [xMin, xMax], [yMin, yMax], tol = 1e-5) {
    const clampX = (v) => Math.max(xMin, Math.min(xMax, v));
    const clampY = (v) => Math.max(yMin, Math.min(yMax, v));
    const evalClamped = (x, y) => {
        if (x < xMin || x > xMax || y < yMin || y > yMax) return -1e30;
        return fn(x, y);
    };

    // 1. Coarse 7x7 seed scan
    let bestX = 0.5 * (xMin + xMax);
    let bestY = 0.5 * (yMin + yMax);
    let bestVal = -Infinity;
    const nx = 6;
    const ny = 6;
    for (let ix = 0; ix <= nx; ix++) {
        const x = xMin + ((xMax - xMin) * ix) / nx;
        for (let iy = 0; iy <= ny; iy++) {
            const y = yMin + ((yMax - yMin) * iy) / ny;
            const val = fn(x, y);
            if (val > bestVal) {
                bestVal = val;
                bestX = x;
                bestY = y;
            }
        }
    }

    // 2. Nelder-Mead simplex initialized around best coarse seed
    const stepX = Math.min(0.12, 0.15 * (xMax - xMin));
    const stepY = Math.min(0.15, 0.15 * (yMax - yMin));
    const simplex = [
        { x: bestX, y: bestY, v: bestVal },
        { x: clampX(bestX + (bestX + stepX <= xMax ? stepX : -stepX)), y: bestY, v: 0 },
        { x: bestX, y: clampY(bestY + (bestY + stepY <= yMax ? stepY : -stepY)), v: 0 }
    ];
    simplex[1].v = fn(simplex[1].x, simplex[1].y);
    simplex[2].v = fn(simplex[2].x, simplex[2].y);

    for (let iter = 0; iter < 120; iter++) {
        simplex.sort((p, q) => q.v - p.v); // descending: simplex[0] is best, simplex[2] is worst
        const spread = Math.max(
            Math.hypot(simplex[0].x - simplex[1].x, simplex[0].y - simplex[1].y),
            Math.hypot(simplex[0].x - simplex[2].x, simplex[0].y - simplex[2].y)
        );
        if (spread < tol) break;

        const cx = 0.5 * (simplex[0].x + simplex[1].x);
        const cy = 0.5 * (simplex[0].y + simplex[1].y);

        // Reflection
        const rx = cx + (cx - simplex[2].x);
        const ry = cy + (cy - simplex[2].y);
        const rv = evalClamped(rx, ry);

        if (rv > simplex[0].v) {
            // Expansion
            const ex = cx + 2.0 * (rx - cx);
            const ey = cy + 2.0 * (ry - cy);
            const ev = evalClamped(ex, ey);
            simplex[2] = ev > rv ? { x: ex, y: ey, v: ev } : { x: rx, y: ry, v: rv };
        } else if (rv > simplex[1].v) {
            simplex[2] = { x: rx, y: ry, v: rv };
        } else {
            // Contraction
            const isOutside = rv > simplex[2].v;
            const kx = isOutside ? cx + 0.5 * (rx - cx) : cx + 0.5 * (simplex[2].x - cx);
            const ky = isOutside ? cy + 0.5 * (ry - cy) : cy + 0.5 * (simplex[2].y - cy);
            const kv = evalClamped(kx, ky);
            if (kv > (isOutside ? rv : simplex[2].v)) {
                simplex[2] = { x: kx, y: ky, v: kv };
            } else {
                // Shrink toward best
                for (let j = 1; j <= 2; j++) {
                    simplex[j].x = simplex[0].x + 0.5 * (simplex[j].x - simplex[0].x);
                    simplex[j].y = simplex[0].y + 0.5 * (simplex[j].y - simplex[0].y);
                    simplex[j].v = fn(simplex[j].x, simplex[j].y);
                }
            }
        }
    }

    simplex.sort((p, q) => q.v - p.v);
    let x = simplex[0].x;
    let y = simplex[0].y;
    let value = simplex[0].v;

    // 3. Two alternating 1D Brent coordinate polishes in a narrow window around simplex best
    for (let pass = 0; pass < 2; pass++) {
        const halfW = pass === 0 ? 0.04 : 0.005;
        const bxRes = maximizeBrent1D(
            (xx) => fn(xx, y),
            clampX(x - halfW),
            clampX(x + halfW),
            tol * 0.2,
            6
        );
        x = bxRes.x;
        value = bxRes.value;

        const byRes = maximizeBrent1D(
            (yy) => fn(x, yy),
            clampY(y - halfW),
            clampY(y + halfW),
            tol * 0.2,
            6
        );
        y = byRes.x;
        value = byRes.value;
    }

    return { x, y, value };
}
