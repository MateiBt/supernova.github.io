// js/data/usaaao_nao_2016.js
// Complete 2016 USAAAO Round 2 Qualification Exam (NAO / Second Round)
// 14 Free-Response Problems: Short (P1–P12, 6 pts each) & Long (P13: 30 pts, P14: 37 pts) — 139 points total.
// Note: usaaao.org hosts the official 2016 exam PDF but does not publish an official 2016 solutions PDF;
// every problem statement and table is transcribed verbatim from the official exam PDF, and every
// step-by-step solution below has been derived from first principles and independently verified in Python.

export const usaaao_nao_2016 = [
    {
        uniqueId: "p1_usaaao_nao_2016",
        id: "P1",
        competition: "USAAAO",
        year: 2016,
        round: "NAO / Second Round",
        format: "free-response",
        module: "T1",
        moduleName: "Positional Astronomy and Celestial Mechanics",
        difficultyClass: "medium",
        icon: "fire",
        difficultyText: "5.2 / 10.0",
        title: "Long-Period Comet Aphelion Distance & Perihelion Speed (Short P1)",
        description: `<p><span class="nao-points-tag">[Short P1 · 6 points]</span> A comet has an orbital period of \\(300\\text{ years}\\). If at perihelion, the comet is \\(0.05\\text{ AU}\\) from the Sun, what is the aphelion distance? Determine the orbital velocity of the comet at its closest approach to the Sun.</p>`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 16px;">Concept: Kepler's third law for heliocentric orbits and the vis-viva equation at perihelion. <em>(First-principles Python-verified solution; no official 2016 solutions PDF is published on usaaao.org.)</em></p>
<p><strong>Step 1: Semi-Major Axis and Aphelion Distance</strong></p>
<p>In astronomical units and years for a body orbiting the Sun, Kepler's third law is \\(P^2 = a^3\\):</p>
<p>$$ a = P^{2/3} = (300)^{2/3} = 44.814\\text{ AU} $$</p>
<p>Since \\(r_p + r_a = 2a\\) and \\(r_p = 0.05\\text{ AU}\\), the aphelion distance is:</p>
<p>$$ r_a = 2a - r_p = 2(44.814) - 0.05 = \\mathbf{89.58\\text{ AU}} $$</p>
<p><strong>Step 2: Orbital Velocity at Perihelion</strong></p>
<p>Applying the vis-viva equation with \\(G M_\\odot = 1.32712 \\times 10^{20}\\text{ m}^3/\\text{s}^2\\), \\(r_p = 0.05\\text{ AU} = 7.4799 \\times 10^9\\text{ m}\\), and \\(a = 44.814\\text{ AU} = 6.7041 \\times 10^{12}\\text{ m}\\):</p>
<p>$$ v_p = \\sqrt{G M_\\odot \\left(\\frac{2}{r_p} - \\frac{1}{a}\\right)} = \\sqrt{(1.32712 \\times 10^{20})\\left(\\frac{2}{7.4799 \\times 10^9} - \\frac{1}{6.7041 \\times 10^{12}}\\right)} = \\mathbf{188.3\\text{ km/s}} $$</p>`
    },
    {
        uniqueId: "p2_usaaao_nao_2016",
        id: "P2",
        competition: "USAAAO",
        year: 2016,
        round: "NAO / Second Round",
        format: "free-response",
        module: "T3",
        moduleName: "Astronomical Instrumentation",
        difficultyClass: "medium",
        icon: "fire",
        difficultyText: "5.5 / 10.0",
        title: "E-ELT Direct-Imaging Distance Limit for an Earth-Twin in the L-Band (Short P2)",
        description: `<p><span class="nao-points-tag">[Short P2 · 6 points]</span> What is the maximum distance at which the E-ELT (with a \\(39.3\\text{ m}\\) diameter primary mirror) could detect an Earth-like planet around a Sun-like star in the L-band (\\(3.0\\text{–}4.0\\text{ microns}\\))?</p>`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 16px;">Concept: Diffraction-limited Rayleigh angular resolution \\(\\theta_{\\min} = 1.22\\lambda/D\\) applied to a \\(1\\text{ AU}\\) star–planet separation. <em>(First-principles Python-verified solution.)</em></p>
<p><strong>Step 1: Diffraction-Limited Angular Resolution of the E-ELT</strong></p>
<p>To spatially resolve an Earth-like planet at maximum orbital elongation (\\(a = 1\\text{ AU}\\)) from its Sun-like host star, the angular separation \\(\\theta = a/d\\) must exceed the telescope's Rayleigh diffraction limit \\(\\theta_{\\min} = 1.22\\frac{\\lambda}{D}\\).</p>
<p>The maximum possible detection distance across the L-band (\\(3.0\\text{–}4.0\\,\\mu\\text{m}\\)) occurs at the shortest wavelength \\(\\lambda = 3.0\\,\\mu\\text{m}\\) (the band center is \\(\\lambda = 3.5\\,\\mu\\text{m}\\)):</p>
<ul>
<li><strong>At band center (\\(\\lambda = 3.5\\,\\mu\\text{m}\\)):</strong>
$$ \\theta_{\\min} = 1.22\\frac{3.5 \\times 10^{-6}\\text{ m}}{39.3\\text{ m}} = 1.0865 \\times 10^{-7}\\text{ rad} = 0.02241'' $$
Since \\(1\\text{ AU}\\) subtends \\(1''\\) at \\(1\\text{ pc}\\), the maximum distance is:
$$ d_{\\max}(3.5\\,\\mu\\text{m}) = \\frac{1\\text{ AU}}{\\theta_{\\min}(\\text{arcsec})} = \\frac{1}{0.02241}\\text{ pc} = \\mathbf{44.6\\text{ pc}} \\quad (\\mathbf{146\\text{ ly}}) $$</li>
<li><strong>At the blue edge of the L-band (\\(\\lambda = 3.0\\,\\mu\\text{m}\\), absolute maximum distance):</strong>
$$ \\theta_{\\min} = 1.22\\frac{3.0 \\times 10^{-6}\\text{ m}}{39.3\\text{ m}} = 0.01921'' \\implies d_{\\max}(3.0\\,\\mu\\text{m}) = \\mathbf{52.1\\text{ pc}} \\quad (\\mathbf{170\\text{ ly}}) $$</li>
<li><strong>At the red edge (\\(\\lambda = 4.0\\,\\mu\\text{m}\\)):</strong> \\(\\theta_{\\min} = 0.02561'' \\implies d_{\\max} = 39.0\\text{ pc}\\) (\\(127\\text{ ly}\\)).</li>
</ul>
<p><em>(Thus the E-ELT can resolve an Earth-twin in the L-band out to \\(\\mathbf{44.6\\text{ pc}}\\) at band center, and up to \\(\\mathbf{52.1\\text{ pc}}\\) at \\(3.0\\,\\mu\\text{m}\\).)</em></p>`
    },
    {
        uniqueId: "p3_usaaao_nao_2016",
        id: "P3",
        competition: "USAAAO",
        year: 2016,
        round: "NAO / Second Round",
        format: "free-response",
        module: "T9",
        moduleName: "Planetary Systems and Formation",
        difficultyClass: "medium",
        icon: "fire",
        difficultyText: "6.2 / 10.0",
        title: "Exoplanet Eccentricity from an Asymmetric Radial Velocity Curve (Short P3)",
        description: `<p><span class="nao-points-tag">[Short P3 · 6 points]</span> A star displays a variation in radial velocity with a period of \\(297\\text{ days}\\). The radial velocity curve has a maximum of \\(1289\\text{ m/s}\\) above baseline and a minimum of \\(373\\text{ m/s}\\) below baseline. If the variation is due to the presence of a planet, determine the eccentricity of the planet.</p>`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 16px;">Concept: Radial velocity extrema of an eccentric Keplerian orbit, \\(v_r(\\theta) - v_0 = K[e\\cos\\omega + \\cos(\\theta + \\omega)]\\). <em>(First-principles Python-verified solution.)</em></p>
<p><strong>Step 1: Exact Eccentric Radial Velocity Extrema</strong></p>
<p>Relative to the systemic (baseline) velocity \\(v_0\\), the reflex radial velocity of a host star induced by a planet on an elliptical orbit with eccentricity \\(e\\) and argument of periastron \\(\\omega\\) is:</p>
<p>$$ \\Delta v_r(\\theta) = K\\big[e\\cos\\omega + \\cos(\\theta + \\omega)\\big] $$</p>
<p>As \\(\\cos(\\theta + \\omega)\\) varies between \\(+1\\) and \\(-1\\), the maximum and minimum excursions relative to baseline are:</p>
<p>$$ \\Delta v_{\\max} = K(1 + e\\cos\\omega) = +1289\\text{ m/s}, \\qquad \\Delta v_{\\min} = K(-1 + e\\cos\\omega) = -373\\text{ m/s} $$</p>
<p><strong>Step 2: Solve for \\(e\\cos\\omega\\) and Eccentricity \\(e\\)</strong></p>
<p>Adding and subtracting the two extrema eliminates the unknown semi-amplitude \\(K\\) (and inclination \\(\\sin i\\)):</p>
<p>$$ e\\cos\\omega = \\frac{\\Delta v_{\\max} + \\Delta v_{\\min}}{\\Delta v_{\\max} - \\Delta v_{\\min}} = \\frac{1289 + (-373)}{1289 - (-373)} = \\frac{916}{1662} = 0.5511 $$</p>
<ul>
<li><strong>Standard Olympiad assumption (apsidal velocities aligned with the line of sight, \\(\\omega = 0^\\circ \\implies \\cos\\omega = 1\\)):</strong> Here \\(|\\Delta v_{\\max}| = v_p\\) and \\(|\\Delta v_{\\min}| = v_a\\), giving directly:
$$ e = \\frac{v_p - v_a}{v_p + v_a} = \\frac{1289 - 373}{1289 + 373} = \\mathbf{0.551} $$</li>
<li><strong>General unknown orientation \\(\\omega\\):</strong> Because \\(|\\cos\\omega| \\le 1\\), \\(e\\cos\\omega = 0.5511\\) establishes the exact lower bound \\(\\mathbf{e \\ge 0.551}\\) (the true eccentricity could exceed \\(0.551\\) if \\(\\omega \\ne 0^\\circ\\), and would be uniquely fixed by measuring the duration asymmetry between rising and falling branches of the RV curve).</li>
</ul>`
    },
    {
        uniqueId: "p4_usaaao_nao_2016",
        id: "P4",
        competition: "USAAAO",
        year: 2016,
        round: "NAO / Second Round",
        format: "free-response",
        module: "T6",
        moduleName: "Interstellar Medium and Star Formation",
        difficultyClass: "medium",
        icon: "fire",
        difficultyText: "5.4 / 10.0",
        title: "Kirchhoff's Laws: Emission-Line vs. Absorption-Line Nebulae (Short P4)",
        description: `<p><span class="nao-points-tag">[Short P4 · 6 points]</span> What physical factors cause some nebulae to display dark spectra with bright emission lines while others display bright spectra with dark absorption lines? Explain your reasoning with a diagram of each case for full credit.</p>`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 16px;">Concept: Kirchhoff's laws of spectroscopy and radiative transfer (\\(I_\\nu = I_{\\nu,0}e^{-\\tau_\\nu} + S_\\nu(1 - e^{-\\tau_\\nu})\\)) comparing line-of-sight geometry, excitation temperature, and optical depth. <em>(First-principles solution.)</em></p>
<p><strong>Physical Factors Governing Emission vs. Absorption Nebulae</strong></p>
<p>By Kirchhoff's laws and the equation of radiative transfer along a line of sight through a gas cloud of source function \\(S_\\nu \\approx B_\\nu(T_{\\text{gas}})\\) and optical depth \\(\\tau_\\nu\\) in front of a background continuum \\(I_{\\nu,0}\\), the emergent intensity is \\(I_\\nu = I_{\\nu,0}e^{-\\tau_\\nu} + B_\\nu(T_{\\text{gas}})(1 - e^{-\\tau_\\nu})\\). Two key physical factors determine whether bright emission lines or dark absorption lines appear:</p>
<ol>
<li><strong>Line-of-sight geometry (presence or absence of a bright background continuum source):</strong> Whether the observer looks directly through the cloud toward a bright continuum source (e.g., a star or quasar), or views the excited cloud against the dark sky.</li>
<li><strong>Gas temperature &amp; excitation state relative to the background (and optical depth):</strong> Whether the cloud is optically thin, low-density gas photoionized/excited by nearby hot (O/B) stars so that spontaneous radiative de-excitation dominates (\\(B_\\nu(T_{\\text{gas}}) > I_{\\nu,0}\\)), or cooler foreground gas absorbing discrete resonant wavelengths out of a hotter background continuum (\\(B_\\nu(T_{\\text{gas}}) < I_{\\nu,0}\\)) and re-emitting isotropically out of the line of sight.</li>
</ol>
<div style="text-align: center; margin: 16px 0;">
<svg viewBox="0 0 680 270" width="100%" style="max-width: 660px; background: #101115; border: 1px solid rgba(255,255,255,0.12); border-radius: 10px;" xmlns="http://www.w3.org/2000/svg">
  <text x="20" y="26" fill="#FFCF5C" font-family="sans-serif" font-size="14" font-weight="bold">Case 1: Emission-Line Nebula (Dark Continuum + Bright Lines)</text>
  <circle cx="85" cy="80" r="14" fill="#FFCF5C"/>
  <text x="52" y="112" fill="#e2e8f0" font-family="sans-serif" font-size="11">Hot O/B Star</text>
  <line x1="104" y1="80" x2="185" y2="80" stroke="#B39CD0" stroke-width="2" stroke-dasharray="5,4"/>
  <text x="115" y="70" fill="#B39CD0" font-family="sans-serif" font-size="10">UV photons</text>
  <ellipse cx="260" cy="80" rx="68" ry="30" fill="rgba(255,193,204,0.18)" stroke="#FFC1CC" stroke-width="2"/>
  <text x="214" y="76" fill="#FFC1CC" font-family="sans-serif" font-size="11">Hot, Thin, Excited</text>
  <text x="228" y="92" fill="#FFC1CC" font-family="sans-serif" font-size="11">Gas Nebula</text>
  <line x1="330" y1="80" x2="430" y2="80" stroke="#FFC1CC" stroke-width="2.2"/>
  <polygon points="430,75 442,80 430,85" fill="#FFC1CC"/>
  <text x="342" y="70" fill="#e2e8f0" font-family="sans-serif" font-size="10">Discrete lines</text>
  <text x="336" y="96" fill="#94a3b8" font-family="sans-serif" font-size="10">(no star behind)</text>
  <rect x="465" y="64" width="190" height="32" rx="4" fill="#050507" stroke="#64748b"/>
  <line x1="495" y1="65" x2="495" y2="95" stroke="#60a5fa" stroke-width="2.5"/>
  <line x1="535" y1="65" x2="535" y2="95" stroke="#34d399" stroke-width="2.5"/>
  <line x1="612" y1="65" x2="612" y2="95" stroke="#f87171" stroke-width="2.5"/>
  <text x="488" y="112" fill="#cbd5e1" font-family="sans-serif" font-size="11">Observer sees bright lines</text>

  <line x1="20" y1="135" x2="660" y2="135" stroke="rgba(255,255,255,0.1)" stroke-width="1"/>

  <text x="20" y="162" fill="#35E6FF" font-family="sans-serif" font-size="14" font-weight="bold">Case 2: Absorption-Line Nebula (Bright Continuum + Dark Lines)</text>
  <circle cx="85" cy="212" r="14" fill="#FFCF5C"/>
  <text x="42" y="244" fill="#e2e8f0" font-family="sans-serif" font-size="11">Background Star</text>
  <line x1="104" y1="212" x2="188" y2="212" stroke="#FFCF5C" stroke-width="2.5"/>
  <text x="112" y="202" fill="#FFCF5C" font-family="sans-serif" font-size="10">Continuum</text>
  <ellipse cx="260" cy="212" rx="68" ry="30" fill="rgba(53,230,255,0.14)" stroke="#35E6FF" stroke-width="2"/>
  <text x="218" y="208" fill="#35E6FF" font-family="sans-serif" font-size="11">Cooler Gas Cloud</text>
  <text x="216" y="224" fill="#35E6FF" font-family="sans-serif" font-size="11">(scatters lines out)</text>
  <line x1="330" y1="212" x2="430" y2="212" stroke="#35E6FF" stroke-width="2.2"/>
  <polygon points="430,207 442,212 430,217" fill="#35E6FF"/>
  <text x="336" y="202" fill="#e2e8f0" font-family="sans-serif" font-size="10">Transmitted light</text>
  <defs>
    <linearGradient id="contSpec2016" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#6366f1"/>
      <stop offset="35%" stop-color="#22d3ee"/>
      <stop offset="65%" stop-color="#fde047"/>
      <stop offset="100%" stop-color="#ef4444"/>
    </linearGradient>
  </defs>
  <rect x="465" y="196" width="190" height="32" rx="4" fill="url(#contSpec2016)" stroke="#64748b"/>
  <line x1="495" y1="196" x2="495" y2="228" stroke="#050507" stroke-width="3"/>
  <line x1="535" y1="196" x2="535" y2="228" stroke="#050507" stroke-width="3"/>
  <line x1="612" y1="196" x2="612" y2="228" stroke="#050507" stroke-width="3"/>
  <text x="480" y="244" fill="#cbd5e1" font-family="sans-serif" font-size="11">Observer sees dark absorption</text>
</svg>
</div>
<ul>
<li><strong>Case 1 — Emission-Line Nebula (e.g., H II regions like the Orion Nebula, planetary nebulae):</strong> A hot, optically thin, low-density gas cloud is energized by ultraviolet radiation (or shocks) from nearby hot stars. When viewed <em>off-axis</em> against the dark sky (\\(I_{\\nu,0} \\approx 0\\)), atoms recombine and cascade downward through quantized energy levels, emitting discrete photons (such as \\(\\text{H}\\alpha\\) and \\([\\text{O III}]\\)) against an otherwise dark spectrum.</li>
<li><strong>Case 2 — Absorption-Line Nebula (foreground interstellar clouds):</strong> A relatively cool, diffuse gas cloud lies <em>directly along the line of sight</em> in front of a hotter, bright continuum source (star or AGN, \\(I_{\\nu,0} > B_\\nu(T_{\\text{gas}})\\)). Atoms in the cloud selectively absorb photons whose energies match upward bound–bound transitions and subsequently re-emit them in random directions (\\(4\\pi\\text{ sr}\\)), removing light from the observer's narrow beam and carving dark absorption lines into the bright continuum.</li>
</ul>`
    },
    {
        uniqueId: "p5_usaaao_nao_2016",
        id: "P5",
        competition: "USAAAO",
        year: 2016,
        round: "NAO / Second Round",
        format: "free-response",
        module: "T1",
        moduleName: "Positional Astronomy and Celestial Mechanics",
        difficultyClass: "hard",
        icon: "fire",
        difficultyText: "7.2 / 10.0",
        title: "Vector Proof of the Equilateral Lagrange Points L4 and L5 (Short P5)",
        description: `<p><span class="nao-points-tag">[Short P5 · 6 points]</span> Prove that a Lagrange point exists at the vertex of the equilateral triangle whose base is the line between the primary and secondary body.</p>`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 16px;">Concept: Restricted three-body circular co-rotation condition — proving that at the equilateral vertex the net gravitational acceleration points exactly toward the system barycenter with magnitude \\(\\Omega^2 r\\). <em>(First-principles proof.)</em></p>
<p><strong>Step 1: Setup in the Barycentric Frame</strong></p>
<p>Let the primary and secondary bodies have masses \\(M_1\\) and \\(M_2\\), separated by a constant distance \\(d\\), orbiting their common center of mass \\(O\\) in circular orbits at angular frequency \\(\\Omega\\). Place the origin at the center of mass \\(O\\), so their position vectors \\(\\vec{r}_1\\) and \\(\\vec{r}_2\\) satisfy:</p>
<p>$$ M_1\\vec{r}_1 + M_2\\vec{r}_2 = \\vec{0}, \\qquad |\\vec{r}_1 - \\vec{r}_2| = d $$</p>
<p>From Kepler's third law for the two-body circular orbit, the squared orbital angular velocity is:</p>
<p>$$ \\Omega^2 = \\frac{G(M_1 + M_2)}{d^3} $$</p>
<p><strong>Step 2: Net Gravitational Acceleration at the Equilateral Vertex</strong></p>
<p>Consider a test particle of negligible mass \\(m\\) located at position \\(\\vec{r}\\) at either vertex of the equilateral triangle of side \\(d\\) sharing base \\(M_1 M_2\\) (i.e., \\(L_4\\) or \\(L_5\\)). By definition of an equilateral triangle, its distance from <em>both</em> massive bodies is identical:</p>
<p>$$ |\\vec{r} - \\vec{r}_1| = |\\vec{r} - \\vec{r}_2| = d $$</p>
<p>The net gravitational acceleration exerted on the test particle by \\(M_1\\) and \\(M_2\\) is therefore:</p>
<p>$$ \\vec{a}_g = -\\frac{G M_1}{|\\vec{r} - \\vec{r}_1|^3}(\\vec{r} - \\vec{r}_1) - \\frac{G M_2}{|\\vec{r} - \\vec{r}_2|^3}(\\vec{r} - \\vec{r}_2) = -\\frac{G}{d^3}\\Big[M_1(\\vec{r} - \\vec{r}_1) + M_2(\\vec{r} - \\vec{r}_2)\\Big] $$</p>
<p>Expanding and applying the center-of-mass identity \\(M_1\\vec{r}_1 + M_2\\vec{r}_2 = \\vec{0}\\):</p>
<p>$$ \\vec{a}_g = -\\frac{G}{d^3}\\Big[(M_1 + M_2)\\vec{r} - \\underbrace{(M_1\\vec{r}_1 + M_2\\vec{r}_2)}_{=\\,\\vec{0}}\\Big] = -\\frac{G(M_1 + M_2)}{d^3}\\,\\vec{r} = -\\Omega^2\\vec{r} $$</p>
<p><strong>Step 3: Conclusion</strong></p>
<p>At the equilateral vertex, the net gravitational acceleration \\(\\vec{a}_g = -\\Omega^2\\vec{r}\\) points <strong>directly toward the center of mass \\(O\\)</strong> and has the exact magnitude \\(\\Omega^2 |\\vec{r}|\\) required to keep the test particle moving in a circular orbit about \\(O\\) at the exact same angular velocity \\(\\Omega\\) as \\(M_1\\) and \\(M_2\\) (equivalently, in the co-rotating frame, \\(\\vec{a}_g + \\Omega^2\\vec{r} = \\vec{0}\\)). Therefore, both equilateral vertices \\(L_4\\) and \\(L_5\\) are exact equilibrium (Lagrange) points for <em>any</em> mass ratio \\(M_1 / M_2\\). \\(\\blacksquare\\)</p>`
    },
    {
        uniqueId: "p6_usaaao_nao_2016",
        id: "P6",
        competition: "USAAAO",
        year: 2016,
        round: "NAO / Second Round",
        format: "free-response",
        module: "T2",
        moduleName: "Radiation Physics and Relativity Fundamentals",
        difficultyClass: "hard",
        icon: "fire",
        difficultyText: "7.0 / 10.0",
        title: "Apparent L-Band Magnitude of the Sun via Planck's Law (Short P6)",
        description: `<p><span class="nao-points-tag">[Short P6 · 6 points]</span> The Sun has an effective temperature of \\(5778\\text{ K}\\). If the spectral radiance is given by Planck's Law, \\(B_\\lambda(\\lambda, T) = \\frac{2hc^2}{\\lambda^5}\\frac{1}{e^{hc/(\\lambda k_B T)} - 1}\\), and the Sun's V-band magnitude is \\(-26.7\\), determine the Sun's apparent magnitude in the L-band (centered on \\(3.5\\text{ microns}\\)).</p>`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 16px;">Concept: Evaluating Planck's blackbody function at \\(\\lambda_V = 0.55\\,\\mu\\text{m}\\) and \\(\\lambda_L = 3.5\\,\\mu\\text{m}\\) and calibrating Johnson photometric color indices against Vega (\\(T_{\\text{Vega}} \\approx 9600\\text{ K}\\)). <em>(First-principles Python-verified solution.)</em></p>
<p><strong>Step 1: Evaluate Planck's Spectral Radiance for the Sun at V and L</strong></p>
<p>Using \\(\\lambda_V = 0.55\\,\\mu\\text{m} = 5.50 \\times 10^{-7}\\text{ m}\\), \\(\\lambda_L = 3.50\\,\\mu\\text{m} = 3.50 \\times 10^{-6}\\text{ m}\\), \\(T_\\odot = 5778\\text{ K}\\), and \\(\\frac{hc}{k_B} = 1.4388 \\times 10^{-2}\\text{ m K}\\):</p>
<ul>
<li>At \\(\\lambda_V\\): \\(x_V = \\frac{hc}{\\lambda_V k_B T_\\odot} = 4.5275 \\implies B_\\lambda(V, T_\\odot) = 2.586 \\times 10^{13}\\text{ W m}^{-2}\\text{ sr}^{-1}\\text{ m}^{-1}\\).</li>
<li>At \\(\\lambda_L\\): \\(x_L = \\frac{hc}{\\lambda_L k_B T_\\odot} = 0.7115 \\implies B_\\lambda(L, T_\\odot) = 2.187 \\times 10^{11}\\text{ W m}^{-2}\\text{ sr}^{-1}\\text{ m}^{-1}\\).</li>
</ul>
<p><strong>Step 2: Vega-Calibrated Johnson L-Band Magnitude (Standard Astronomical System)</strong></p>
<p>In the standard Johnson UBVRIJHKL photometric system, every band's zero point is calibrated to Vega (A0V star, \\(T_{\\text{Vega}} \\approx 9600\\text{ K}\\)) so that \\(m_V(\\text{Vega}) = m_L(\\text{Vega}) = 0\\). Because the stellar angular radius factor \\((R/d)^2\\) cancels between bands, the Sun's \\(V - L\\) color index is:</p>
<p>$$ m_L - m_V = -2.5\\log_{10}\\!\\left(\\frac{B_\\lambda(\\lambda_L, T_\\odot) / B_\\lambda(\\lambda_L, T_{\\text{Vega}})}{B_\\lambda(\\lambda_V, T_\\odot) / B_\\lambda(\\lambda_V, T_{\\text{Vega}})}\\right) = -2.5\\log_{10}\\!\\left(\\frac{e^{hc/(\\lambda_L k_B T_{\\text{Vega}})} - 1}{e^{hc/(\\lambda_L k_B T_\\odot)} - 1} \\cdot \\frac{e^{hc/(\\lambda_V k_B T_\\odot)} - 1}{e^{hc/(\\lambda_V k_B T_{\\text{Vega}})} - 1}\\right) $$</p>
<p>Evaluating the exponentials at \\(T_{\\text{Vega}} = 9600\\text{ K}\\) (\\(x_{V,\\text{Vega}} = 2.7250\\), \\(x_{L,\\text{Vega}} = 0.4282\\)):</p>
<p>$$ \\frac{e^{0.4282} - 1}{e^{0.7115} - 1} \\cdot \\frac{e^{4.5275} - 1}{e^{2.7250} - 1} = \\frac{0.5345}{1.0370} \\times \\frac{91.53}{14.26} = (0.5154)(6.420) = 3.309 $$</p>
<p>$$ m_L - m_V = -2.5\\log_{10}(3.309) = -1.30\\text{ mag} \\implies \\mathbf{m_L(\\odot) = -26.7 - 1.30 = -28.0} $$</p>
<p><em>(This matches the observed solar L-band magnitude \\(m_L \\approx -28.2\\) very closely! Note on alternative zero-point conventions if a student skips Vega calibration: comparing raw \\(B_\\lambda\\) directly with an identical \\(F_\\lambda\\) zero point yields \\(m_L = -26.7 - 2.5\\log_{10}(2.187 \\times 10^{11} / 2.586 \\times 10^{13}) = -21.52\\), while the AB system \\(F_\\nu \\propto \\lambda^2 B_\\lambda\\) yields \\(m_{L,\\text{AB}} = -25.54\\).)</em></p>`
    },
    {
        uniqueId: "p7_usaaao_nao_2016",
        id: "P7",
        competition: "USAAAO",
        year: 2016,
        round: "NAO / Second Round",
        format: "free-response",
        module: "T4",
        moduleName: "Stellar Parameters and Spectral Classification",
        difficultyClass: "medium",
        icon: "fire",
        difficultyText: "6.0 / 10.0",
        title: "Individual Apparent Magnitudes of Alpha Centauri A and B (Short P7)",
        description: `<p><span class="nao-points-tag">[Short P7 · 6 points]</span> Alpha Centauri is a binary system located \\(4.37\\text{ ly}\\) from Earth with a total apparent magnitude of \\(-0.27\\). If Alpha Centauri A and B have temperatures of \\(5790\\text{ K}\\) and \\(5260\\text{ K}\\), respectively, and radii of \\(1.227\\) and \\(0.865\\) solar radii, respectively, find the apparent magnitude of Alpha Centauri A and B individually.</p>`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 16px;">Concept: Stefan–Boltzmann luminosity ratio and combining binary fluxes via Pogson's magnitude scale. <em>(First-principles Python-verified solution.)</em></p>
<p><strong>Step 1: Luminosity (and Flux) Ratio of Component A to Component B</strong></p>
<p>Because both stars lie at the same distance (\\(4.37\\text{ ly}\\)) from Earth, their observed bolometric flux ratio equals their luminosity ratio from the Stefan–Boltzmann law \\(L = 4\\pi R^2 \\sigma T^4\\):</p>
<p>$$ \\frac{F_A}{F_B} = \\frac{L_A}{L_B} = \\left(\\frac{R_A}{R_B}\\right)^2 \\left(\\frac{T_A}{T_B}\\right)^4 = \\left(\\frac{1.227}{0.865}\\right)^2 \\left(\\frac{5790}{5260}\\right)^4 = (2.0121)(1.4682) = 2.9541 $$</p>
<p><strong>Step 2: Individual Apparent Magnitudes \\(m_A\\) and \\(m_B\\)</strong></p>
<p>The total flux of the unresolved binary is \\(F_{\\text{tot}} = F_A + F_B = F_A\\left(1 + \\frac{F_B}{F_A}\\right) = F_A\\left(1 + \\frac{1}{2.9541}\\right) = 1.3385\\,F_A\\). Applying Pogson's relation with \\(m_{\\text{tot}} = -0.27\\):</p>
<p>$$ m_A - m_{\\text{tot}} = -2.5\\log_{10}\\!\\left(\\frac{F_A}{F_{\\text{tot}}}\\right) = +2.5\\log_{10}(1.3385) = +0.317\\text{ mag} $$</p>
<p>$$ m_A = -0.27 + 0.317 = \\mathbf{+0.05} \\quad (\\mathbf{0.047}) $$</p>
<p>Finally, the magnitude difference between B and A is \\(m_B - m_A = 2.5\\log_{10}(2.9541) = +1.176\\text{ mag}\\), giving:</p>
<p>$$ m_B = 0.047 + 1.176 = \\mathbf{+1.22} $$</p>
<p><em>(Check: \\(-2.5\\log_{10}(10^{-0.4(0.047)} + 10^{-0.4(1.223)}) = -0.270\\), exact! Note how closely this matches the true observed visual magnitudes \\(V_A = -0.01\\) and \\(V_B = +1.33\\).)</em></p>`
    },
    {
        uniqueId: "p8_usaaao_nao_2016",
        id: "P8",
        competition: "USAAAO",
        year: 2016,
        round: "NAO / Second Round",
        format: "free-response",
        module: "T2",
        moduleName: "Radiation Physics and Relativity Fundamentals",
        difficultyClass: "medium",
        icon: "fire",
        difficultyText: "6.0 / 10.0",
        title: "Relativistic Time Dilation of Cosmic-Ray Muons (Short P8)",
        description: `<p><span class="nao-points-tag">[Short P8 · 6 points]</span> Muons are subatomic particles similar to electrons with a mass of \\(105.7\\text{ MeV}/c^2\\) and lifetime of \\(2.2\\text{ microseconds}\\) produced by cosmic ray collisions in the upper atmosphere (approximately \\(20\\text{ km}\\) above the Earth's surface). If the muons are produced with a velocity of \\(0.998c\\), and \\(10{,}000\\text{ muons/m}^2\\text{/minute}\\) are observed at sea level, what is the muon flux when the muons are created?</p>`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 16px;">Concept: Special-relativistic time dilation (\\(\\tau_{\\text{lab}} = \\gamma\\tau_0\\)) and exponential radioactive decay survival fraction. <em>(First-principles Python-verified solution.)</em></p>
<p><strong>Step 1: Lorentz Factor \\(\\gamma\\)</strong></p>
<p>For \\(\\beta = v/c = 0.998\\):</p>
<p>$$ \\gamma = \\frac{1}{\\sqrt{1 - \\beta^2}} = \\frac{1}{\\sqrt{1 - 0.998^2}} = \\frac{1}{\\sqrt{0.003996}} = 15.819 $$</p>
<p><strong>Step 2: Travel Time in Earth Frame vs. Proper Frame</strong></p>
<p>Assuming vertical descent through \\(H = 20\\text{ km} = 2.0 \\times 10^4\\text{ m}\\), the travel time in Earth's frame is:</p>
<p>$$ t_{\\text{lab}} = \\frac{H}{v} = \\frac{2.0 \\times 10^4\\text{ m}}{0.998 \\times 2.9979 \\times 10^8\\text{ m/s}} = 66.85\\,\\mu\\text{s} $$</p>
<p>Due to time dilation, the elapsed proper time in the muon's rest frame is shortened by \\(\\gamma\\) (equivalently, the lab-frame mean lifetime is dilated to \\(\\tau_{\\text{lab}} = \\gamma\\tau_0 = 34.80\\,\\mu\\text{s}\\)):</p>
<p>$$ t_{\\text{proper}} = \\frac{t_{\\text{lab}}}{\\gamma} = \\frac{66.85\\,\\mu\\text{s}}{15.819} = 4.226\\,\\mu\\text{s} $$</p>
<p><strong>Step 3: Initial Muon Flux at Creation</strong></p>
<p>The surviving flux at sea level follows \\(\\Phi = \\Phi_0\\,e^{-t_{\\text{proper}}/\\tau_0}\\), so the survival fraction is \\(e^{-4.226/2.2} = e^{-1.9208} = 0.1465\\). Inverting for the initial flux \\(\\Phi_0\\):</p>
<p>$$ \\Phi_0 = \\Phi\\,e^{+t_{\\text{proper}}/\\tau_0} = (10{,}000\\text{ muons m}^{-2}\\text{ min}^{-1})\\,e^{1.9208} \\approx \\mathbf{6.83 \\times 10^4\\text{ muons m}^{-2}\\text{ min}^{-1}} $$</p>
<p><em>(Without special relativity, \\(e^{-66.85/2.2} = 6.3 \\times 10^{-14}\\), so virtually no muons would ever reach sea level!)</em></p>`
    },
    {
        uniqueId: "p9_usaaao_nao_2016",
        id: "P9",
        competition: "USAAAO",
        year: 2016,
        round: "NAO / Second Round",
        format: "free-response",
        module: "T4",
        moduleName: "Stellar Parameters and Spectral Classification",
        difficultyClass: "hard",
        icon: "fire",
        difficultyText: "7.0 / 10.0",
        title: "UBV Photometry, Interstellar Extinction & Stellar Distance (Short P9)",
        description: `<p><span class="nao-points-tag">[Short P9 · 6 points]</span> A star is observed with UBV magnitudes \\(m_U = 16.31\\), \\(m_B = 14.52\\), \\(m_V = 13.76\\). Spectral analysis gives \\(M_{\\text{bol}} = 7.31\\), \\(\\text{BC} = -1.02\\), \\((U - B)_0 = 1.222\\). Determine the distance to the star.</p>`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 16px;">Concept: Bolometric correction (\\(\\text{BC} = M_{\\text{bol}} - M_V\\)), UBV interstellar reddening law (\\(E(U - B)/E(B - V) \\approx 0.72\\), \\(A_V = 3.1\\,E(B - V)\\)), and the extinction-corrected distance modulus. <em>(First-principles Python-verified solution.)</em></p>
<p><strong>Step 1: Absolute Visual Magnitude \\(M_V\\)</strong></p>
<p>By standard IAU convention, the bolometric correction is \\(\\text{BC} = M_{\\text{bol}} - M_V\\) (negative for stars since bolometric luminosity exceeds V-band luminosity):</p>
<p>$$ M_V = M_{\\text{bol}} - \\text{BC} = 7.31 - (-1.02) = 8.33 $$</p>
<p><strong>Step 2: Color Excess and Visual Extinction \\(A_V\\)</strong></p>
<p>The observed \\(U - B\\) color index is \\((U - B) = m_U - m_B = 16.31 - 14.52 = 1.79\\). Comparing with the intrinsic color \\((U - B)_0 = 1.222\\) gives the \\(U - B\\) color excess:</p>
<p>$$ E(U - B) = (U - B) - (U - B)_0 = 1.79 - 1.222 = 0.568\\text{ mag} $$</p>
<p>Using the standard Galactic interstellar reddening slope \\(\\frac{E(U - B)}{E(B - V)} \\approx 0.72\\) and total-to-selective extinction ratio \\(R_V = \\frac{A_V}{E(B - V)} \\approx 3.1\\):</p>
<p>$$ E(B - V) = \\frac{0.568}{0.72} = 0.7889\\text{ mag} \\implies A_V = 3.1\\,E(B - V) = 2.446\\text{ mag} $$</p>
<p><strong>Step 3: Extinction-Corrected Distance Modulus</strong></p>
<p>Substituting into \\(m_V - M_V = 5\\log_{10}(d / 10\\text{ pc}) + A_V\\):</p>
<p>$$ 5\\log_{10}\\!\\left(\\frac{d}{10\\text{ pc}}\\right) = m_V - M_V - A_V = 13.76 - 8.33 - 2.446 = 2.984 $$</p>
<p>$$ d = 10\\cdot 10^{2.984/5}\\text{ pc} = 10\\cdot 10^{0.5969}\\text{ pc} \\approx \\mathbf{39.5\\text{ pc}} $$</p>
<p><em>(Using the second-order reddening relation \\(E(U - B) = 0.72\\,E(B - V) + 0.05\\,E(B - V)^2\\) yields \\(E(B - V) = 0.750\\), \\(A_V = 2.325\\), and \\(d \\approx 41.8\\text{ pc}\\).)</em></p>`
    },
    {
        uniqueId: "p10_usaaao_nao_2016",
        id: "P10",
        competition: "USAAAO",
        year: 2016,
        round: "NAO / Second Round",
        format: "free-response",
        module: "T4",
        moduleName: "Stellar Parameters and Spectral Classification",
        difficultyClass: "medium",
        icon: "fire",
        difficultyText: "5.8 / 10.0",
        title: "Eclipsing Binary Stellar Radius Ratio from Contact Durations (Short P10)",
        description: `<p><span class="nao-points-tag">[Short P10 · 6 points]</span> A binary star system has a primary eclipse lasting \\(1\\text{ hour } 19.2\\text{ minutes}\\) in total, with minimum brightness lasting \\(44.16\\text{ minutes}\\). Determine the ratio of the radius of the larger star to the smaller star.</p>`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 16px;">Concept: Contact-time geometry of a central (\\(i = 90^\\circ\\)), circular eclipsing binary light curve. <em>(First-principles Python-verified solution.)</em></p>
<p><strong>Step 1: Relate Eclipse Contact Times to Stellar Radii</strong></p>
<p>Assume an edge-on (\\(i = 90^\\circ\\)), circular orbit with constant relative orbital speed \\(v\\) during eclipse, and let \\(R_L\\) and \\(R_S\\) denote the radii of the larger and smaller stars:</p>
<ul>
<li><strong>Total eclipse duration (first contact \\(t_1\\) to fourth contact \\(t_4\\)):</strong> The smaller star travels a relative distance \\(2(R_L + R_S)\\) across the larger star's disk:
$$ T_{\\text{tot}} = t_4 - t_1 = \\frac{2(R_L + R_S)}{v} = 60 + 19.2 = 79.2\\text{ min} $$</li>
<li><strong>Duration of flat minimum brightness (second contact \\(t_2\\) to third contact \\(t_3\\)):</strong> While the smaller star lies completely inside the larger star's disk, it travels a relative distance \\(2(R_L - R_S)\\):
$$ T_{\\min} = t_3 - t_2 = \\frac{2(R_L - R_S)}{v} = 44.16\\text{ min} $$</li>
</ul>
<p><strong>Step 2: Solve for \\(R_L / R_S\\)</strong></p>
<p>Taking the sum and difference of \\(T_{\\text{tot}}\\) and \\(T_{\\min}\\) cancels \\(v\\):</p>
<p>$$ \\frac{R_L}{R_S} = \\frac{T_{\\text{tot}} + T_{\\min}}{T_{\\text{tot}} - T_{\\min}} = \\frac{79.2 + 44.16}{79.2 - 44.16} = \\frac{123.36}{35.04} \\approx \\mathbf{3.52} $$</p>`
    },
    {
        uniqueId: "p11_usaaao_nao_2016",
        id: "P11",
        competition: "USAAAO",
        year: 2016,
        round: "NAO / Second Round",
        format: "free-response",
        module: "T4",
        moduleName: "Stellar Parameters and Spectral Classification",
        difficultyClass: "medium",
        icon: "fire",
        difficultyText: "5.6 / 10.0",
        title: "Non-Eclipsed Apparent Magnitude of a Totally Eclipsing Binary (Short P11)",
        description: `<p><span class="nao-points-tag">[Short P11 · 6 points]</span> An eclipsing binary system has a magnitude \\(m_p = 14.2\\) during the primary transit and \\(m_s = 13.7\\) during the secondary transit. Find the normal (non-eclipsed) apparent magnitude of the system.</p>`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 16px;">Concept: Combining individual stellar fluxes from total primary and secondary occultations via Pogson's magnitude equation. <em>(First-principles Python-verified solution.)</em></p>
<p><strong>Step 1: Relate Eclipse Magnitudes to Component Fluxes</strong></p>
<p>For the non-eclipsed magnitude to be uniquely determined solely from \\(m_p\\) and \\(m_s\\) (without stellar radii or surface-brightness ratios), both transits must be complete mutual eclipses (two stars of equal radius \\(R_1 = R_2\\) viewed edge-on):</p>
<ul>
<li>During the <strong>primary eclipse</strong> (deeper minimum, \\(m_p = 14.2\\)), the hotter/brighter star (1) is completely occulted, so only the flux \\(F_2\\) of the fainter star is observed: \\(F_2 = F_0\\,10^{-0.4 m_p}\\).</li>
<li>During the <strong>secondary eclipse</strong> (shallower minimum, \\(m_s = 13.7\\)), the fainter star (2) is completely occulted, so only the flux \\(F_1\\) of the brighter star is observed: \\(F_1 = F_0\\,10^{-0.4 m_s}\\).</li>
</ul>
<p><strong>Step 2: Combine Fluxes Outside Eclipse</strong></p>
<p>Outside eclipse, both stars are fully visible, so \\(F_{\\text{tot}} = F_1 + F_2\\):</p>
<p>$$ m_{\\text{tot}} = -2.5\\log_{10}\\!\\left(10^{-0.4 m_p} + 10^{-0.4 m_s}\\right) = -2.5\\log_{10}\\!\\left(10^{-5.68} + 10^{-5.48}\\right) $$</p>
<p>Factoring out \\(10^{-0.4 m_s}\\):</p>
<p>$$ m_{\\text{tot}} = m_s - 2.5\\log_{10}\\!\\left(1 + 10^{-0.4(m_p - m_s)}\\right) = 13.7 - 2.5\\log_{10}\\!\\left(1 + 10^{-0.2}\\right) = 13.7 - 2.5\\log_{10}(1.6310) = \\mathbf{13.17} $$</p>`
    },
    {
        uniqueId: "p12_usaaao_nao_2016",
        id: "P12",
        competition: "USAAAO",
        year: 2016,
        round: "NAO / Second Round",
        format: "free-response",
        module: "T9",
        moduleName: "Planetary Systems and Formation",
        difficultyClass: "medium",
        icon: "fire",
        difficultyText: "5.0 / 10.0",
        title: "Exoplanet Radius & Error Propagation from Transit Depth (Short P12)",
        description: `<p><span class="nao-points-tag">[Short P12 · 6 points]</span> A star has a radius \\(R_* = 0.897 \\pm 0.091\\,R_\\odot\\). An orbiting exoplanet causes a \\(0.37\\) percent dip in brightness. Calculate the size of the planet in solar radii, including error bounds.</p>`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 16px;">Concept: Transit depth relation \\(\\delta = (R_p / R_*)^2\\) and linear uncertainty propagation. <em>(First-principles Python-verified solution.)</em></p>
<p><strong>Step 1: Planet Radius from Transit Depth</strong></p>
<p>A \\(0.37\\%\\) drop in stellar flux corresponds to fractional transit depth \\(\\delta = 0.0037 = \\left(\\frac{R_p}{R_*}\\right)^2\\), so:</p>
<p>$$ R_p = R_*\\sqrt{\\delta} = (0.897\\,R_\\odot)\\sqrt{0.0037} = (0.897\\,R_\\odot)(0.060828) = 0.05456\\,R_\\odot $$</p>
<p><strong>Step 2: Error Propagation</strong></p>
<p>Since \\(R_p\\) is directly proportional to \\(R_*\\) (with exact/noiseless given \\(\\delta = 0.0037\\)), the fractional uncertainty is identical (\\(\\frac{\\sigma_{R_p}}{R_p} = \\frac{\\sigma_{R_*}}{R_*}\\)):</p>
<p>$$ \\sigma_{R_p} = \\sigma_{R_*}\\sqrt{\\delta} = (0.091\\,R_\\odot)\\sqrt{0.0037} = 0.00554\\,R_\\odot $$</p>
<p>Rounding to consistent significant figures:</p>
<p>$$ \\mathbf{R_p = 0.0546 \\pm 0.0055\\,R_\\odot} \\quad (\\approx \\mathbf{0.055 \\pm 0.006\\,R_\\odot},\\text{ or } \\sim 0.53\\,R_J) $$</p>`
    },
    {
        uniqueId: "p13_usaaao_nao_2016",
        id: "P13",
        competition: "USAAAO",
        year: 2016,
        round: "NAO / Second Round",
        format: "free-response",
        module: "T1",
        moduleName: "Positional Astronomy and Celestial Mechanics",
        difficultyClass: "hard",
        icon: "fire",
        difficultyText: "8.0 / 10.0",
        title: "Positional Astronomy from Jakarta: Culminations, Diurnal Arcs & Spherical Triangles (Long P1)",
        description: `<p><span class="nao-points-tag">[Long P1 · 30 points]</span> Use the given table to answer the following questions.</p>
<div class="nao-table-wrap"><table class="nao-table">
<thead><tr><th>Star</th><th>Right Ascension</th><th>Declination</th></tr></thead>
<tbody>
<tr><td>Aldebaran</td><td>\\(4^{\\text{h}}\\,36^{\\text{m}}\\)</td><td>\\(16^\\circ\\,31'\\)</td></tr>
<tr><td>Miaplacidus</td><td>\\(9^{\\text{h}}\\,13^{\\text{m}}\\)</td><td>\\(-69^\\circ\\,42'\\)</td></tr>
<tr><td>Deneb</td><td>\\(20^{\\text{h}}\\,41^{\\text{m}}\\)</td><td>\\(45^\\circ\\,20'\\)</td></tr>
<tr><td>Regulus</td><td>\\(10^{\\text{h}}\\,08^{\\text{m}}\\)</td><td>\\(12^\\circ\\,18'\\)</td></tr>
<tr><td>Hadar</td><td>\\(14^{\\text{h}}\\,04^{\\text{m}}\\)</td><td>\\(-60^\\circ\\,24'\\)</td></tr>
</tbody>
</table></div>
<p class="nao-subpart"><strong>(a) [3 pt]</strong> If the star Deneb crosses your local meridian, how long must you wait until Miaplacidus crosses your local meridian?</p>
<p class="nao-subpart"><strong>(b) [4 pt]</strong> The coordinates of Jakarta, Indonesia are \\(6.17^\\circ\\text{ S}\\) and \\(106.82^\\circ\\text{ E}\\). Which of these stars would never be visible to an observer in Jakarta?</p>
<p class="nao-subpart"><strong>(c) [3 pt]</strong> At the instant Miaplacidus crosses the local meridian of an observer in Jakarta, what is its altitude and azimuth?</p>
<p class="nao-subpart"><strong>(d) [3 pt]</strong> At the instant Miaplacidus crosses the local meridian of an observer in Jakarta, what is the latitude and longitude of an observer who will see Aldebaran at the zenith?</p>
<p class="nao-subpart"><strong>(e) [6 pt]</strong> For an observer at Jakarta, how long will Aldebaran be above the horizon, from rising to setting? <em>(Printed as "from sunset to sunrise" on the original exam sheet.)</em></p>
<p class="nao-subpart"><strong>(f) [6 pt]</strong> What is the angular separation between Regulus and Hadar?</p>
<p class="nao-subpart"><strong>(g) [5 pt]</strong> When Aldebaran is rising, what is the altitude of Miaplacidus as seen by an observer in Jakarta?</p>`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 16px;">Concept: Sidereal vs. solar time intervals, horizon visibility bounds, meridian culmination, sub-stellar geographic coordinates, semi-diurnal hour angles, and spherical law of cosines. <em>(First-principles Python-verified solution.)</em></p>
<p><strong>Part (a): Wait Time Between Meridian Transits of Deneb and Miaplacidus</strong></p>
<p>A star transits the upper local meridian when \\(\\text{LST} = \\alpha\\). Moving from Deneb (\\(\\alpha = 20^{\\text{h}}\\,41^{\\text{m}}\\)) to Miaplacidus (\\(\\alpha = 9^{\\text{h}}\\,13^{\\text{m}}\\)) wraps past \\(24^{\\text{h}}\\):</p>
<p>$$ \\Delta t_{\\text{sid}} = (24^{\\text{h}} - 20^{\\text{h}}\\,41^{\\text{m}}) + 9^{\\text{h}}\\,13^{\\text{m}} = 3^{\\text{h}}\\,19^{\\text{m}} + 9^{\\text{h}}\\,13^{\\text{m}} = \\mathbf{12^{\\text{h}}\\,32^{\\text{m}}\\text{ sidereal time}} $$</p>
<p>Converting to mean solar (clock) time using \\(1\\text{ sidereal hour} = \\frac{23.93447}{24}\\text{ solar hours} = 0.997270\\text{ solar hours}\\):</p>
<p>$$ \\Delta t_{\\text{solar}} = (12.5333\\text{ h})(0.997270) = 12.499\\text{ h} = \\mathbf{12^{\\text{h}}\\,30^{\\text{m}}\\text{ solar time}} $$</p>
<p><strong>Part (b): Stars Never Visible from Jakarta (\\(\\phi = -6.17^\\circ\\))</strong></p>
<p>From latitude \\(\\phi = -6.17^\\circ\\) (Southern Hemisphere), a star is permanently below the horizon (never rises) if and only if its declination exceeds \\(90^\\circ + \\phi = 90^\\circ - 6.17^\\circ = +83.83^\\circ\\). Checking all five stars in the table, the northernmost declination is Deneb at \\(\\delta = +45^\\circ\\,20' < +83.83^\\circ\\). Therefore, <strong>none of these stars</strong> are never visible — all five rise and are visible from Jakarta!</p>
<p><strong>Part (c): Meridian Altitude and Azimuth of Miaplacidus at Jakarta</strong></p>
<p>At upper meridian transit, Miaplacidus (\\(\\delta = -69^\\circ\\,42' = -69.70^\\circ\\)) is south of Jakarta's zenith (\\(\\phi = -6.17^\\circ\\)) by zenith distance \\(z = |\\phi - \\delta| = |-6.17^\\circ - (-69.70^\\circ)| = 63.53^\\circ\\). Thus:</p>
<p>$$ \\mathbf{h = 90^\\circ - 63.53^\\circ = 26.47^\\circ} \\quad (26^\\circ\\,28'), \\qquad \\mathbf{A = 180^\\circ\\text{ (due South)}} $$</p>
<p><strong>Part (d): Geographic Coordinates Where Aldebaran Is at the Zenith</strong></p>
<p>For an observer to see Aldebaran (\\(\\alpha_A = 4^{\\text{h}}\\,36^{\\text{m}}\\), \\(\\delta_A = +16^\\circ\\,31'\\)) directly at the zenith, their latitude must equal its declination and their local sidereal time must equal its right ascension:</p>
<ul>
<li><strong>Latitude:</strong> \\(\\phi_{\\text{obs}} = \\delta_A = \\mathbf{16^\\circ\\,31'\\text{ N}} \\; (\\mathbf{16.52^\\circ\\text{ N}})\\).</li>
<li><strong>Longitude:</strong> At the same instant, \\(\\text{LST}_{\\text{Jakarta}} = \\alpha_{\\text{Miaplacidus}} = 9^{\\text{h}}\\,13^{\\text{m}}\\), while \\(\\text{LST}_{\\text{obs}} = \\alpha_A = 4^{\\text{h}}\\,36^{\\text{m}}\\). Since \\(\\text{LST}_{\\text{obs}} - \\text{LST}_{\\text{Jakarta}} = \\lambda_{\\text{obs}} - \\lambda_{\\text{Jakarta}}\\) (east longitude positive):
$$ \\Delta\\lambda = (4^{\\text{h}}\\,36^{\\text{m}} - 9^{\\text{h}}\\,13^{\\text{m}}) \\times 15^\\circ/\\text{h} = (-4^{\\text{h}}\\,37^{\\text{m}}) \\times 15^\\circ/\\text{h} = -69.25^\\circ $$
$$ \\lambda_{\\text{obs}} = 106.82^\\circ\\text{ E} - 69.25^\\circ = \\mathbf{37.57^\\circ\\text{ E}} \\quad (37^\\circ\\,34'\\text{ E},\\text{ in the Red Sea}) $$</li>
</ul>
<p><strong>Part (e): Duration Aldebaran Remains Above Jakarta's Horizon</strong></p>
<p>The semi-diurnal hour angle \\(H_0\\) of Aldebaran (\\(\\delta_A = +16.5167^\\circ\\)) at Jakarta (\\(\\phi = -6.17^\\circ\\)) satisfies \\(\\cos H_0 = -\\tan\\phi\\tan\\delta_A\\):</p>
<p>$$ \\cos H_0 = -\\tan(-6.17^\\circ)\\tan(16.5167^\\circ) = -(-0.10811)(0.29653) = +0.03206 $$</p>
<p>$$ H_0 = \\arccos(0.03206) = 88.163^\\circ = 5.8775\\text{ sidereal hours} $$</p>
<p>Doubling \\(H_0\\) gives the full time above the horizon:</p>
<p>$$ T_{\\text{up, sid}} = 2 H_0 = 11.755\\text{ sidereal hours} = \\mathbf{11^{\\text{h}}\\,45.3^{\\text{m}}\\text{ sidereal time}} $$</p>
<p>Converting to solar clock time (\\(\\times 0.997270\\)):</p>
<p>$$ T_{\\text{up, solar}} = 11.723\\text{ h} = \\mathbf{11^{\\text{h}}\\,43.4^{\\text{m}}\\text{ solar time}} $$</p>
<p><strong>Part (f): Angular Separation Between Regulus and Hadar</strong></p>
<p>Convert equatorial coordinates to decimal degrees: Regulus (\\(\\alpha_1 = 10^{\\text{h}}\\,08^{\\text{m}} = 152.00^\\circ\\), \\(\\delta_1 = +12.30^\\circ\\)) and Hadar (\\(\\alpha_2 = 14^{\\text{h}}\\,04^{\\text{m}} = 211.00^\\circ\\), \\(\\delta_2 = -60.40^\\circ\\)), so \\(\\Delta\\alpha = 59.00^\\circ\\). By the spherical law of cosines:</p>
<p>$$ \\cos\\theta = \\sin\\delta_1\\sin\\delta_2 + \\cos\\delta_1\\cos\\delta_2\\cos\\Delta\\alpha $$</p>
<p>$$ \\cos\\theta = (0.21303)(-0.86949) + (0.97705)(0.49394)(0.51504) = -0.18523 + 0.24856 = +0.06333 $$</p>
<p>$$ \\theta = \\arccos(0.06333) = \\mathbf{86.37^\\circ} \\quad (\\mathbf{86^\\circ\\,22'}) $$</p>
<p><strong>Part (g): Altitude of Miaplacidus When Aldebaran Is Rising in Jakarta</strong></p>
<p>When Aldebaran rises in the East, its hour angle is \\(H_A = -H_0 = -88.163^\\circ\\), giving the Local Sidereal Time:</p>
<p>$$ \\text{LST} = \\alpha_A + H_A = 69.000^\\circ - 88.163^\\circ = -19.163^\\circ \\equiv 340.837^\\circ \\; (22^{\\text{h}}\\,43.3^{\\text{m}}) $$</p>
<p>At this instant, the hour angle of Miaplacidus (\\(\\alpha_M = 9^{\\text{h}}\\,13^{\\text{m}} = 138.250^\\circ\\), \\(\\delta_M = -69.700^\\circ\\)) is:</p>
<p>$$ H_M = \\text{LST} - \\alpha_M = 340.837^\\circ - 138.250^\\circ = 202.587^\\circ $$</p>
<p>Applying the altitude formula at Jakarta (\\(\\phi = -6.17^\\circ\\)):</p>
<p>$$ \\sin h_M = \\sin\\phi\\sin\\delta_M + \\cos\\phi\\cos\\delta_M\\cos H_M $$</p>
<p>$$ \\sin h_M = (-0.10748)(-0.93789) + (0.99421)(0.34694)(-0.92330) = +0.10080 - 0.31847 = -0.21767 $$</p>
<p>$$ \\mathbf{h_M = \\arcsin(-0.21767) = -12.57^\\circ} \\quad (12.57^\\circ\\text{ below the horizon}) $$</p>`
    },
    {
        uniqueId: "p14_usaaao_nao_2016",
        id: "P14",
        competition: "USAAAO",
        year: 2016,
        round: "NAO / Second Round",
        format: "free-response",
        module: "T12",
        moduleName: "Cosmology and the Structure of the Universe",
        difficultyClass: "hard",
        icon: "fire",
        difficultyText: "8.2 / 10.0",
        title: "Cosmic Microwave Background, Matter–Radiation Equality & Early Thermal History (Long P2)",
        description: `<p><span class="nao-points-tag">[Long P2 · 37 points]</span> The energy density of blackbody radiation is given by \\(u = 4\\sigma T^4 / c\\), where \\(\\sigma\\) is the Stefan–Boltzmann constant. Assuming the temperature of the CMB today is \\(T_{\\text{CMB}} = 2.73\\text{ K}\\) and the critical density today is \\(\\rho_{\\text{crit}} = 0.921 \\times 10^{-29}\\,h_{70}^2\\text{ g cm}^{-3}\\):</p>
<p class="nao-subpart"><strong>(a) [6 pt]</strong> What is the energy density of the CMB? What is the corresponding \\(\\Omega_{\\text{CMB}}\\)?</p>
<p class="nao-subpart"><strong>(b) [6 pt]</strong> What are the typical photon energies of the CMB, and the corresponding number density of photons per \\(\\text{cm}^3\\)?</p>
<p class="nao-subpart"><strong>(c) [7 pt]</strong> Assuming \\(\\Omega_m = 0.3\\) <em>(printed as \\(\\Omega_{\\text{CMB}} = 0.3\\) on the original exam sheet)</em>, what was the redshift \\(z_{\\text{eq}}\\) of the transition from the radiation-dominated to the matter-dominated universe?</p>
<p class="nao-subpart"><strong>(d) [8 pt]</strong> Assuming the age of the universe at the epoch of decoupling to be \\(380{,}000\\text{ years}\\), and knowing its redshift, estimate the age <em>(printed as "ate")</em> at \\(z_{\\text{eq}}\\). You can assume the expansion laws appropriate for an \\(\\Omega = 1\\) universe.</p>
<p class="nao-subpart"><strong>(e) [5 pt]</strong> How old was the universe at the time when the temperature was comparable to the temperature in the Solar core, \\(T_c = 1.5 \\times 10^7\\text{ K}\\)?</p>
<p class="nao-subpart"><strong>(f) [5 pt]</strong> What were typical photon energies then?</p>`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 16px;">Concept: Blackbody radiation energy &amp; photon number density, cosmological density parameter scaling (\\(\\rho_r \\propto (1+z)^4\\), \\(\\rho_m \\propto (1+z)^3\\)), and flat-universe expansion laws (\\(a \\propto t^{2/3}\\) matter-dominated, \\(a \\propto t^{1/2}\\) radiation-dominated). <em>(First-principles Python-verified solution.)</em></p>
<p><strong>Part (a): CMB Energy Density and \\(\\Omega_{\\text{CMB}}\\)</strong></p>
<p>Using \\(a = \\frac{4\\sigma}{c} = 7.5657 \\times 10^{-16}\\text{ J m}^{-3}\\text{ K}^{-4}\\) and \\(T_{\\text{CMB}} = 2.73\\text{ K}\\):</p>
<p>$$ u_{\\text{CMB}} = a T_{\\text{CMB}}^4 = (7.5657 \\times 10^{-16})(2.73)^4 = \\mathbf{4.20 \\times 10^{-14}\\text{ J m}^{-3}} = \\mathbf{4.20 \\times 10^{-13}\\text{ erg cm}^{-3}} \\; (0.262\\text{ eV cm}^{-3}) $$</p>
<p>Its equivalent mass density is \\(\\rho_{\\text{CMB}} = \\frac{u_{\\text{CMB}}}{c^2} = \\frac{4.202 \\times 10^{-14}}{(2.9979 \\times 10^8)^2} = 4.676 \\times 10^{-31}\\text{ kg m}^{-3} = 4.676 \\times 10^{-34}\\text{ g cm}^{-3}\\). Dividing by \\(\\rho_{\\text{crit}} = 0.921 \\times 10^{-29}\\,h_{70}^2\\text{ g cm}^{-3}\\) (taking \\(h_{70} = 1\\)):</p>
<p>$$ \\Omega_{\\text{CMB}} = \\frac{\\rho_{\\text{CMB}}}{\\rho_{\\text{crit}}} = \\frac{4.676 \\times 10^{-34}}{9.21 \\times 10^{-30}\\,h_{70}^2} = \\mathbf{5.08 \\times 10^{-5}\\,h_{70}^{-2}} $$</p>
<p><strong>Part (b): Typical CMB Photon Energy and Photon Number Density</strong></p>
<p>For a Planck blackbody spectrum, the exact mean energy per photon is \\(\\langle E \\rangle = \\frac{\\pi^4}{30\\,\\zeta(3)}\\,k_B T \\approx 2.701\\,k_B T\\) (closely matching the peak of \\(B_\\nu\\) at \\(2.821\\,k_B T\\)):</p>
<p>$$ \\langle E_{\\text{CMB}} \\rangle = 2.701\\,k_B T_{\\text{CMB}} = 2.701(8.6173 \\times 10^{-5}\\text{ eV/K})(2.73\\text{ K}) = \\mathbf{6.35 \\times 10^{-4}\\text{ eV}} \\quad (\\mathbf{1.02 \\times 10^{-22}\\text{ J}}) $$</p>
<p>Dividing the energy density by the mean photon energy gives the exact Bose–Einstein photon number density:</p>
<p>$$ n_\\gamma = \\frac{u_{\\text{CMB}}}{\\langle E_{\\text{CMB}} \\rangle} = \\frac{4.202 \\times 10^{-14}\\text{ J m}^{-3}}{1.018 \\times 10^{-22}\\text{ J}} = 4.13 \\times 10^8\\text{ m}^{-3} = \\mathbf{413\\text{ photons cm}^{-3}} $$</p>
<p><strong>Part (c): Redshift of Matter–Radiation Equality \\(z_{\\text{eq}}\\)</strong></p>
<p>As the universe expands, matter scales as \\(\\rho_m(z) = \\rho_{m0}(1 + z)^3\\) while radiation scales as \\(\\rho_r(z) = \\rho_{r0}(1 + z)^4\\). At matter–radiation equality, \\(\\rho_m(z_{\\text{eq}}) = \\rho_r(z_{\\text{eq}})\\):</p>
<p>$$ 1 + z_{\\text{eq}} = \\frac{\\Omega_m}{\\Omega_r} $$</p>
<ul>
<li><strong>Photons only (\\(\\Omega_r = \\Omega_{\\text{CMB}} = 5.08 \\times 10^{-5}\\), with \\(\\Omega_m = 0.3\\) and \\(h_{70} = 1\\)):</strong>
$$ z_{\\text{eq}} = \\frac{0.3}{5.077 \\times 10^{-5}} - 1 \\approx \\mathbf{5910} \\quad (\\text{scales as } h_{70}^2) $$</li>
<li><em>(Including the cosmic background of 3 relativistic neutrino species, \\(\\Omega_r = 1.681\\,\\Omega_{\\text{CMB}} = 8.54 \\times 10^{-5}\\), gives the standard cosmological value \\(z_{\\text{eq}} \\approx \\mathbf{3510}\\).)</em></li>
</ul>
<p><strong>Part (d): Age of the Universe at \\(z_{\\text{eq}}\\)</strong></p>
<p>Between matter–radiation equality (\\(z_{\\text{eq}}\\)) and recombination/decoupling (\\(z_{\\text{dec}} \\approx 1100\\), \\(t_{\\text{dec}} = 380{,}000\\text{ yr}\\)), the universe is matter-dominated and spatially flat (\\(\\Omega \\approx 1\\)), so the scale factor grows as \\(a \\propto t^{2/3}\\), meaning \\(t \\propto a^{3/2} = (1 + z)^{-3/2}\\):</p>
<p>$$ t_{\\text{eq}} = t_{\\text{dec}}\\left(\\frac{1 + z_{\\text{dec}}}{1 + z_{\\text{eq}}}\\right)^{3/2} $$</p>
<ul>
<li>Using the photons-only \\(z_{\\text{eq}} = 5908\\) from part (c):
$$ t_{\\text{eq}} = (380{,}000\\text{ yr})\\left(\\frac{1101}{5909}\\right)^{3/2} \\approx \\mathbf{3.06 \\times 10^4\\text{ yr}} \\quad (\\approx \\mathbf{31{,}000\\text{ yr}}) $$</li>
<li><em>(With the 3-neutrino value \\(z_{\\text{eq}} = 3514\\): \\(t_{\\text{eq}} = 380{,}000\\,(1101/3515)^{3/2} \\approx \\mathbf{6.66 \\times 10^4\\text{ yr}}\\).)</em></li>
</ul>
<p><strong>Part (e): Cosmic Age When \\(T = T_c = 1.5 \\times 10^7\\text{ K}\\)</strong></p>
<p>The temperature scales as \\(T(z) = T_{\\text{CMB}}(1 + z)\\), so at \\(z_{\\text{eq}} = 5908\\), \\(T_{\\text{eq}} = 2.73 \\times 5909 = 1.613 \\times 10^4\\text{ K}\\). Because \\(T_c = 1.5 \\times 10^7\\text{ K} \\gg T_{\\text{eq}}\\), this epoch lies deep in the <strong>radiation-dominated era</strong> where \\(a \\propto t^{1/2} \\implies T \\propto a^{-1} \\propto t^{-1/2} \\implies t \\propto T^{-2}\\):</p>
<p>$$ t(T_c) = t_{\\text{eq}}\\left(\\frac{T_{\\text{eq}}}{T_c}\\right)^2 = (3.056 \\times 10^4 \\times 3.1558 \\times 10^7\\text{ s})\\left(\\frac{1.613 \\times 10^4\\text{ K}}{1.5 \\times 10^7\\text{ K}}\\right)^2 = \\mathbf{1.12 \\times 10^6\\text{ s}} \\approx \\mathbf{12.9\\text{ days}} $$</p>
<p><em>(Cross-check via the direct radiation-dominated Friedmann equation \\(t = \\frac{1}{2H} = \\sqrt{\\frac{3c^2}{32\\pi G a}}\\,T^{-2}\\): for photons alone this gives \\(1.02 \\times 10^6\\text{ s} \\approx 11.9\\text{ days}\\); including neutrinos gives \\(8.6 \\times 10^5\\text{ s} \\approx 10.0\\text{ days}\\) — all consistent at \\(\\sim 10\\text{–}13\\text{ days}\\)!)</em></p>
<p><strong>Part (f): Typical Photon Energy at \\(T_c = 1.5 \\times 10^7\\text{ K}\\)</strong></p>
<p>Since mean blackbody photon energy scales linearly with temperature (\\(\\langle E \\rangle = 2.701\\,k_B T\\)):</p>
<p>$$ \\langle E(T_c) \\rangle = 2.701\\,k_B T_c = 2.701(8.6173 \\times 10^{-5}\\text{ eV/K})(1.5 \\times 10^7\\text{ K}) = \\mathbf{3.49\\text{ keV}} \\quad (\\text{or } k_B T_c = 1.29\\text{ keV},\\text{ soft X-rays}) $$</p>`
    }
];
