# Red-Team & Security Audit Report — POTM #2: Optimal Tilt of a Fixed Solar Collector

- **Problem:** POTM #2 (`potm_2026_m2`, 16.11.2026 – 13.12.2026)
- **Author:** Matei Butnaru
- **Verification Script:** `node scripts/verify_solar_potm.mjs` (53 automated checks against the live browser ES modules)
- **Scope:** AI-resistance assessment, mathematical failure-mode analysis, grading rubric hardening, and static-hosting security architecture review.

---

## 1. What a Frontier LLM Can Still Solve Easily

Even with hardened non-Earth physics, a frontier LLM with code-execution access (Python) or strong symbolic algebra will reliably solve the following components on the first attempt:

1. **Part 1(a) — Equinox Invariance ($\delta = 0 \implies \beta_{\mathrm{opt}} = \phi$):** Standard factorization $\cos\theta_i = \cos(\beta-\phi)\cos\omega$ and monotonicity under $\min(\cdot, \eta I_0)$ are clean single-step arguments well within frontier symbolic capabilities. (Intentional: serves as the fast warm-up sanity check required by the design.)
2. **Part 2(a) — Keplerian Eccentricity Invariance Theorem:** Once prompted explicitly to invoke Kepler's Second Law ($r^2 \dot{\lambda} = h$), frontier LLMs readily verify that $(a/r)^2\, dt \propto (1-e^2)^{-1/2}\, d\lambda$ cancels $r(\lambda)$ in the linear unclipped integral.
3. **Part 3(a) — Polar-Day Closed-Form Vacuum Yield:** Integrating $A + B\cos\omega$ over $[-\pi, \pi]$ and $[-\omega_c, \omega_c]$ is elementary trigonometry once the boundary condition $\beta = \phi + \delta - \pi/2$ is written down.
4. **Numerical Benchmarking in Parts 2(c) & 3(b) (if code interpreter is available):** Because the Ideal Theoretical Model equations are explicitly given in the preamble, an LLM with Python access can numerically replicate $\beta_{\mathrm{opt,lin}} = 34.47^\circ$, $(\eta_-, \eta_+) = (0.2696, 0.7472)$, $\beta_{\mathrm{opt,max}} = 47.53^\circ$, and the $\beta_{\mathrm{opt}} = 0^\circ$ collapse at $\varepsilon_0 = 55^\circ$.

---

## 2. Specific Traps That Stall or Defeat Frontier LLMs

The problem is engineered around **six concrete failure modes** where LLMs systematically produce plausible-looking but mathematically or experimentally wrong answers:

1. **The Non-Vanishing Leibniz Boundary Term in $E_{\mathrm{yr}}''(\phi)$ [Part 1(b)]:**
   - Because the boundary term vanishes in $E_{\mathrm{yr}}'(\phi)$ (since $\cos\theta_i(\omega_c) = 0$), LLMs routinely differentiate under the integral sign a second time while keeping the limits fixed.
   - Dropping the summer boundary term $+2\sin^2\delta/\cos\delta$ from $\partial_\beta \omega_c|_{\beta=\phi} = -\tan\delta$ introduces a **$5.45\%$ curvature error** at $(\phi = 45^\circ, \varepsilon_0 = 25^\circ)$ (`-1.8573` vs exact `-1.7613`), which is caught immediately by the grading rubric and numerical check.
2. **The Non-Commuting Factor-of-2 Singular Limit [Part 1(c)]:**
   - Almost all LLMs assume the $\tau_0 \to 0^+$ limit of the fixed-$\tau_0$ small-$\varepsilon_0$ shift must equal the vacuum small-$\varepsilon_0$ shift ($-\frac{1}{4}\varepsilon_0^2\tan\phi$).
   - In reality, the two limits differ by an **exact factor of 2** ($-\frac{1}{2}$ vs.\ $-\frac{1}{4}$) because of the grazing-horizon boundary layer $\xi = \tau_0/(\varepsilon_0\sin\phi)$. Even a naive 32-point Gauss–Legendre script without geometric horizon refinement falls into this trap at $\tau_0 = 2\times 10^{-5}$ (returning `-0.259` instead of `-0.500`), whereas proper analytical matched asymptotics and boundary-layer quadrature yield `-0.500024` (matching exact Bessel `-0.500022` to $2.68\times 10^{-6}$).
3. **Large-$u$ Laplace $\mathcal{O}(u^0)$ Constant [Part 1(c)]:**
   - Getting the exact $+3/2$ constant in $u K_1(u)/\mathrm{Ki}_2(u) = u + \frac{3}{2} + \mathcal{O}(u^{-1})$ requires retaining *both* the $\frac{s^4}{24}$ term in $\cosh s$ and the $-s^2$ term in $\operatorname{sech}^2 s$ inside $\mathrm{Ki}_2(u)$ ($1 - \frac{9}{8u}$ vs $1 + \frac{3}{8u}$ in $K_1$). LLMs frequently drop the quartic exponent correction and report $u + 1$ instead of $u + \frac{3}{2}$.
4. **Inverter Clipping Non-Monotonicity & Double Crossover [Part 2(b)–2(c)]:**
   - Without working through the moving lower limit $\omega_s(\lambda, \phi)$ and the $\eta \to 0^+$ backside-cutoff daylight-maximization limit, LLMs predict monotonic tilt growth as clipping tightens and miss both the negative curvature jump $-2(\partial_\beta I_{\mathrm{inc}})^2/|\partial_\omega I_{\mathrm{inc}}|$ and the second lower crossover $\eta_- = 0.2696$ where $\beta_{\mathrm{opt}}$ plunges back below $\phi$ toward $0^\circ$.
5. **The Black-Box Virtual Station & Langley Mechanism Discrimination [Part 4(a)]:**
   - Because neither hidden anomaly is named or hinted anywhere in the problem statement or UI, an LLM reading only the LaTeX text cannot hallucinate $(\tau_{\mathrm{base}} = 0.24, \Delta\tau = 0.14, \lambda_0 = 135^\circ)$ or $(h_{\mathrm{obs}} = 22.0^\circ, A \in [72.0^\circ, 152.0^\circ])$.
   - Distinguishing seasonally varying optical depth $\tau_0(\lambda)$ from orbital eccentricity $(a/r)^2$ requires running an active **Airmass (Langley) Diagnostic** and checking *both* the slope ($-\tau_0(\lambda)$) and zero-airmass intercept ($\ln(a/r)^2 = 0$).
6. **The Summer Solstice Panel-Backside Masking Trap [Part 4(b)]:**
   - At the station's default latitude tilt ($\beta = 42^\circ, \gamma_p = 0^\circ$), the panel's own backside ($\cos\theta_i \le 0$) hides the early-morning Summer Solstice sky until $A_\odot \approx 75^\circ$—completely masking the northern cliff edge $A_{\min} = 72.0^\circ$!
   - Only a deliberate experimentalist who re-orients the collector to **horizontal ($\beta = 0^\circ$)** discovers the early-morning Summer Solstice sunlight window ($57.6^\circ \to 72.0^\circ$) and maps all three ridge parameters ($A_{\min} = 72^\circ$, $h_{\mathrm{obs}} = 22^\circ$, $A_{\max} = 152^\circ$) cleanly.

---

## 3. Grading Rubric Anti-Cheat & Reasoning Safeguards

To ensure credit tracks genuine physics reasoning rather than raw numerical copying or DevTools inspection:

1. **80% Derivation / Protocol Weighting:** Every sub-part caps bare final digits without derivation or experimental protocol at **$\le 20\%$ credit**.
2. **Mandatory Diagnostic Artifacts in Parts 4–5:**
   - **Part 4(a)** awards $0.6/1.0$ pts exclusively for the cardinal-day Langley regression protocol and explicit proof ruling out eccentricity (zero intercept) and clipping (smooth peaks below $1000\ \mathrm{W\,m^{-2}}$).
   - **Part 4(b)** awards $0.35/1.0$ pts specifically for diagnosing why $\beta = 42^\circ$ masks the northern cliff edge on Summer Solstice and executing the $\beta = 0^\circ$ omnidirectional survey.
   - **Part 5(b)** awards $0.4/1.0$ pts for submitting a documented 2D probe log table from the Annual Energy Meter showing systematic convergence to $(\beta_{\mathrm{opt}}, \gamma_{p,\mathrm{opt}}) = (38.19^\circ, +11.74^\circ)$.
3. **Analytic Regime Rigor in Part 1:** Full credit on Part 1(c) requires explicitly stating both the dual domain of validity ($\varepsilon_0 \ll \min(1, \frac{\pi}{2}-\phi)$ and $\xi = \tau_0/(\varepsilon_0\sin\phi) \gg 1$) and the truncation order $\mathcal{O}(\varepsilon_0^4) + \mathcal{O}(\varepsilon_0 e^{-\xi})$.

---

## 4. Security Architecture & Static-Hosting Limitation

- **Current Environment:** Supernova Guide is deployed as a **100% static GitHub Pages site** (`supernovaguide.com`) with Firebase Auth and Realtime Database rules only (`firebase.json` configures only `database.rules.json`; no Cloud Functions or Cloudflare Workers exist).
- **Explicit Limitation:** Because all ES modules are served directly to the browser, **client-side JavaScript cannot prevent a determined competitor from opening DevTools and reading `js/solar_lab/station_provider.js`**. We intentionally avoid fragile "security-by-obscurity" string mangling that degrades maintainability without stopping inspection.
- **Mitigation & Drop-In Serverless Migration Path:**
  1. All Real Station ground-truth parameters live strictly inside `REAL_STATION_INTERNAL` in `js/solar_lab/station_provider.js`—never in `ui.js`, `challenges.html`, `solar-lab.html`, DOM attributes, or the problem statement.
  2. The UI consumes exclusively the async query interface `queryDiurnalTelemetry(...)` and `queryAnnualMeter(...)`.
  3. When a Cloudflare Worker or Firebase HTTPS Cloud Function is provisioned for Supernova Guide, move `REAL_STATION_INTERNAL` and the two handler bodies to the worker with per-UID/IP rate limiting (e.g., 60 probes/min), and call `configureStationEndpoint('https://api.supernovaguide.com/solar-station')`—requiring **zero UI changes**.
