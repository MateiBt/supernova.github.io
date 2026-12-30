// js/data/usaaao_nao_2015.js
// Complete 2015 USAAAO National Astronomy Olympiad (2014–2015 Second Round / NAO)
// 14 Free-Response Problems: Section A Short Answer (P1–P13, 42 pts) & Section B Long Question (P14, 25 pts) — 67 points total.

export const usaaao_nao_2015 = [
    {
        uniqueId: "p1_usaaao_nao_2015",
        id: "P1",
        competition: "USAAAO",
        year: 2015,
        round: "NAO / Second Round",
        format: "free-response",
        module: "T4",
        moduleName: "Stellar Parameters and Spectral Classification",
        difficultyClass: "easy",
        icon: "star",
        difficultyText: "4.6 / 10.0",
        title: "Radius of a Hot Blue Star from Magnitude, Distance & Temperature (Short Q1)",
        description: `<p><span class="nao-points-tag">[Short Q1 · 2 points]</span> A blue star with effective temperature \\(T_{\\text{eff}} = 10{,}000\\text{ K}\\) and apparent magnitude \\(m = 5\\) is located \\(150\\text{ pc}\\) from Earth. Find the radius of the star.</p>`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 16px;">Concept: Distance modulus, Pogson luminosity ratio relative to the Sun, and the Stefan–Boltzmann law \\(L = 4\\pi R^2\\sigma T_{\\text{eff}}^4\\).</p>
<img src="assets/img/figures/usaaao_nao/p1_usaaao_nao_2015_sol.svg" alt="USAAAO NAO 2015 Q1 — H–R Iso-Radius Determination of R = 4.63 R_sun" class="user-diagram" onclick="window.openImageModal(this)">
<p><strong>Step 1: Absolute Magnitude and Luminosity</strong></p>
<p>Using the distance modulus \\(m - M = 5\\log_{10}(d / 10\\text{ pc})\\) with \\(d = 150\\text{ pc}\\):</p>
<p>$$ M = m - 5\\log_{10}\\!\\left(\\frac{150}{10}\\right) = 5 - 5\\log_{10}(15) = 5 - 5.880 = -0.880 $$</p>
<p>Comparing with the Sun's visual absolute magnitude \\(M_\\odot = 4.83\\) (as used in the official key; using \\(M_{\\text{bol},\\odot} = 4.74\\) gives \\(177\\,L_\\odot\\) and \\(4.44\\,R_\\odot\\)):</p>
<p>$$ \\frac{L}{L_\\odot} = 10^{(M_\\odot - M)/2.5} = 10^{(4.83 - (-0.880))/2.5} = 10^{2.284} = 192.4 $$</p>
<p><strong>Step 2: Stellar Radius from the Stefan–Boltzmann Law</strong></p>
<p>Since \\(\\frac{L}{L_\\odot} = \\left(\\frac{R}{R_\\odot}\\right)^2\\left(\\frac{T_{\\text{eff}}}{T_\\odot}\\right)^4\\) with \\(T_\\odot = 5778\\text{ K}\\):</p>
<p>$$ \\frac{R}{R_\\odot} = \\sqrt{\\frac{L}{L_\\odot}}\\left(\\frac{T_\\odot}{T_{\\text{eff}}}\\right)^2 = \\sqrt{192.4}\\left(\\frac{5778}{10{,}000}\\right)^2 = (13.87)(0.3339) = \\mathbf{4.63\\,R_\\odot} \\quad (\\approx \\mathbf{3.22 \\times 10^9\\text{ m}}) $$</p>`
    },
    {
        uniqueId: "p2_usaaao_nao_2015",
        id: "P2",
        competition: "USAAAO",
        year: 2015,
        round: "NAO / Second Round",
        format: "free-response",
        module: "T9",
        moduleName: "Planetary Systems and Formation",
        difficultyClass: "medium",
        icon: "fire",
        difficultyText: "5.0 / 10.0",
        title: "Hot-Jupiter Mass from a 3-Day Radial Velocity Curve (Short Q2)",
        description: `<p><span class="nao-points-tag">[Short Q2 · 2 points]</span> The radial velocity curve of a nearby Solar-mass star shows that it has a planet orbiting it with a period of \\(3\\text{ days}\\). This planet causes its host star to have a radial velocity semi-amplitude of \\(50\\text{ m/s}\\). Assuming that this planet's orbit is perfectly inclined (edge-on) to Earth, and has \\(0\\) eccentricity, what is the mass of this planet, in Jupiter masses?</p>`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 16px;">Concept: Kepler's third law and center-of-mass momentum conservation for an edge-on circular exoplanet orbit.</p>
<img src="assets/img/figures/usaaao_nao/p2_usaaao_nao_2015_sol.svg" alt="USAAAO NAO 2015 Q2 — 3-Day Radial Velocity Curve &amp;amp; Barycentric Reflex" class="user-diagram" onclick="window.openImageModal(this)">
<p><strong>Step 1: Planet Semi-Major Axis and Orbital Speed</strong></p>
<p>For \\(M_* = 1\\,M_\\odot \\gg m_p\\) and \\(P = 3\\text{ days} = 2.592 \\times 10^5\\text{ s} = 8.214 \\times 10^{-3}\\text{ yr}\\), Kepler's third law gives:</p>
<p>$$ a_p = P_{\\text{yr}}^{2/3}\\text{ AU} = (8.214 \\times 10^{-3})^{2/3}\\text{ AU} = 0.04071\\text{ AU} = 6.090 \\times 10^9\\text{ m} $$</p>
<p>The planet's circular orbital speed is \\(v_p = \\frac{2\\pi a_p}{P} = \\frac{2\\pi(6.090 \\times 10^9)}{2.592 \\times 10^5} = 1.476 \\times 10^5\\text{ m/s}\\).</p>
<p><strong>Step 2: Planet Mass in Jupiter Masses</strong></p>
<p>By conservation of momentum (\\(m_p v_p = M_* K\\) for \\(i = 90^\\circ, e = 0\\)):</p>
<p>$$ m_p = M_*\\frac{K}{v_p} = (1.9885 \\times 10^{30}\\text{ kg})\\frac{50\\text{ m/s}}{1.476 \\times 10^5\\text{ m/s}} = 6.735 \\times 10^{26}\\text{ kg} = 3.39 \\times 10^{-4}\\,M_\\odot $$</p>
<p>Dividing by Jupiter's mass (\\(M_J = 1.898 \\times 10^{27}\\text{ kg}\\)):</p>
<p>$$ m_p = \\frac{6.735 \\times 10^{26}\\text{ kg}}{1.898 \\times 10^{27}\\text{ kg}} \\approx \\mathbf{0.355\\,M_J} $$</p>`
    },
    {
        uniqueId: "p3_usaaao_nao_2015",
        id: "P3",
        competition: "USAAAO",
        year: 2015,
        round: "NAO / Second Round",
        format: "free-response",
        module: "T9",
        moduleName: "Planetary Systems and Formation",
        difficultyClass: "easy",
        icon: "star",
        difficultyText: "4.8 / 10.0",
        title: "Comparing Angular Momentum of the Sun and Jupiter (Short Q3)",
        description: `<p><span class="nao-points-tag">[Short Q3 · 2 points]</span> The Sun has a rotation period of \\(24.5\\text{ days}\\). Jupiter has a mass of \\(9.54 \\times 10^{-4}\\) solar masses, and a semimajor axis of \\(5.2\\text{ AU}\\). Which object has more total angular momentum?</p>`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 16px;">Concept: Rigid-body rotational angular momentum of the Sun vs. Keplerian orbital angular momentum of Jupiter.</p>
<img src="assets/img/figures/usaaao_nao/p3_usaaao_nao_2015_sol.svg" alt="USAAAO NAO 2015 Q3 — Angular Momentum: Sun Spin vs. Jupiter Orbit" class="user-diagram" onclick="window.openImageModal(this)">
<p><strong>Step 1: Rotational Angular Momentum of the Sun</strong></p>
<p>Even taking the upper-bound uniform-sphere moment of inertia \\(I = \\frac{2}{5}M_\\odot R_\\odot^2\\) (the Sun's actual centrally condensed \\(I\\) is \\(\\sim 5.7\\times\\) smaller), with \\(P_\\odot = 24.5\\text{ d} = 2.117 \\times 10^6\\text{ s}\\):</p>
<p>$$ L_\\odot = \\frac{2}{5}M_\\odot R_\\odot^2\\frac{2\\pi}{P_\\odot} = \\frac{2}{5}(1.9885 \\times 10^{30})(6.957 \\times 10^8)^2\\left(\\frac{2\\pi}{2.117 \\times 10^6}\\right) = 1.14 \\times 10^{42}\\text{ kg m}^2/\\text{s} $$</p>
<p><strong>Step 2: Orbital Angular Momentum of Jupiter</strong></p>
<p>For Jupiter on a nearly circular orbit at \\(a = 5.2\\text{ AU} = 7.779 \\times 10^{11}\\text{ m}\\) with \\(M_J = 9.54 \\times 10^{-4}\\,M_\\odot = 1.897 \\times 10^{27}\\text{ kg}\\):</p>
<p>$$ L_J = M_J\\sqrt{G M_\\odot a} = (1.897 \\times 10^{27})\\sqrt{(6.6743 \\times 10^{-11})(1.9885 \\times 10^{30})(7.779 \\times 10^{11})} = 1.93 \\times 10^{43}\\text{ kg m}^2/\\text{s} $$</p>
<p><em>(Jupiter's own spin angular momentum is negligible at \\(\\sim 4 \\times 10^{38}\\text{ kg m}^2/\\text{s}\\).)</em></p>
<p><strong>Conclusion:</strong> <strong>Jupiter has more total angular momentum</strong> — roughly \\(17\\) times greater than the Sun's uniform-sphere spin angular momentum (and nearly \\(100\\times\\) greater than the Sun's true spin angular momentum).</p>`
    },
    {
        uniqueId: "p4_usaaao_nao_2015",
        id: "P4",
        competition: "USAAAO",
        year: 2015,
        round: "NAO / Second Round",
        format: "free-response",
        module: "T7",
        moduleName: "Stellar Evolution",
        difficultyClass: "medium",
        icon: "fire",
        difficultyText: "5.2 / 10.0",
        title: "Star Cluster Distance & Age from the Main-Sequence Turnoff (Short Q4)",
        description: `<p><span class="nao-points-tag">[Short Q4 · 3 points]</span> What is the distance to a star cluster whose stars at the main sequence turn-off point have an apparent magnitude of \\(m = 10\\) and an effective temperature of \\(T_{\\text{eff}} \\approx 6000\\text{ K}\\)? How old is this cluster?</p>`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 16px;">Concept: Main-sequence turnoff stars with \\(T_{\\text{eff}} \\approx 6000\\text{ K}\\) are Sun-like (spectral type G0–G2V), calibrating both absolute magnitude (\\(M \\approx M_\\odot\\)) and cluster age (\\(\\tau \\approx \\tau_\\odot\\)).</p>
<img src="assets/img/figures/usaaao_nao/p4_usaaao_nao_2015_sol.svg" alt="USAAAO NAO 2015 Q4 — Cluster CMD &amp;amp; 6000 K Main-Sequence Turnoff" class="user-diagram" onclick="window.openImageModal(this)">
<p><strong>Step 1: Distance to the Star Cluster</strong></p>
<p>Main-sequence stars with \\(T_{\\text{eff}} \\approx 6000\\text{ K}\\) closely resemble the Sun (\\(T_{\\text{eff},\\odot} = 5778\\text{ K}\\), \\(M_{V,\\odot} = 4.83\\)). Adopting \\(M \\approx 4.83\\) (neglecting extinction):</p>
<p>$$ m - M = 5\\log_{10}\\!\\left(\\frac{d}{10\\text{ pc}}\\right) \\implies d = 10\\cdot 10^{(10 - 4.83)/5}\\text{ pc} = 10\\cdot 10^{1.034}\\text{ pc} \\approx \\mathbf{108\\text{ pc}} $$</p>
<p><em>(Using \\(M_{\\text{bol},\\odot} = 4.74\\) gives \\(113\\text{ pc}\\), or a slightly brighter G0V star with \\(M_V \\approx 4.5\\) gives \\(126\\text{ pc}\\).)</em></p>
<p><strong>Step 2: Age of the Cluster</strong></p>
<p>The main-sequence turnoff marks the most massive stars that are just exhausting core hydrogen today, so the cluster's age equals the main-sequence lifetime of stars at the turnoff. Because these turnoff stars are approximately Sun-like (\\(M \\approx 1\\,M_\\odot\\)), their main-sequence lifetime — and hence the age of the cluster — is approximately \\(\\mathbf{10\\text{ Gyr}}\\) (\\(10\\text{ billion years}\\)).</p>`
    },
    {
        uniqueId: "p5_usaaao_nao_2015",
        id: "P5",
        competition: "USAAAO",
        year: 2015,
        round: "NAO / Second Round",
        format: "free-response",
        module: "T12",
        moduleName: "Cosmology and the Structure of the Universe",
        difficultyClass: "medium",
        icon: "fire",
        difficultyText: "6.4 / 10.0",
        title: "Future Cooling Time of an Einstein–de Sitter Universe (Short Q5)",
        description: `<p><span class="nao-points-tag">[Short Q5 · 3 points]</span> Assuming that the universe currently is well described by a density parameter \\(\\Omega_0 = 1\\), there is no dark energy, and the current temperature of the universe is \\(2.73\\text{ K}\\), compute how long from the present it will take for the universe to cool down by \\(0.2\\text{ K}\\). Remember that the temperature of the universe is inversely proportional to its radius (the scale factor).</p>`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 16px;">Concept: Einstein–de Sitter (flat matter-dominated, \\(\\Omega_{m0} = 1, \\Omega_\\Lambda = 0\\)) expansion law \\(a(t) = (t/t_0)^{2/3}\\) and \\(t_0 = \\frac{2}{3H_0}\\). <em>(Note: This question was marked "not graded" on the official 2015 solution sheet because \\(H_0\\) was not specified in the prompt; we derive the complete analytical and numerical solution below.)</em></p>
<img src="assets/img/figures/usaaao_nao/p5_usaaao_nao_2015_sol.svg" alt="USAAAO NAO 2015 Q5 — Einstein–de Sitter CMB Cooling Curve" class="user-diagram" onclick="window.openImageModal(this)">
<p><strong>Step 1: Scale Factor and Age Relation in an Einstein–de Sitter Universe</strong></p>
<p>For a flat, matter-only universe (\\(\\Omega_{m0} = 1, \\Omega_\\Lambda = 0\\)), the Friedmann equation \\(\\left(\\frac{\\dot{a}}{a}\\right)^2 = H_0^2 a^{-3}\\) integrates directly to:</p>
<p>$$ a(t) = \\left(\\frac{t}{t_0}\\right)^{2/3}, \\qquad t_0 = \\frac{2}{3 H_0} $$</p>
<p>Since the CMB temperature scales inversely with the scale factor, \\(T(t) = \\frac{T_0}{a(t)}\\), the future cosmic age \\(t_f\\) when the temperature drops from \\(T_0 = 2.73\\text{ K}\\) to \\(T_f = 2.73 - 0.20 = 2.53\\text{ K}\\) satisfies:</p>
<p>$$ \\frac{a(t_f)}{a(t_0)} = \\frac{T_0}{T_f} = \\left(\\frac{t_f}{t_0}\\right)^{2/3} \\implies t_f = t_0\\left(\\frac{T_0}{T_f}\\right)^{3/2} $$</p>
<p><strong>Step 2: Elapsed Time From Present</strong></p>
<p>The waiting time from the present is:</p>
<p>$$ \\Delta t = t_f - t_0 = \\frac{2}{3 H_0}\\left[\\left(\\frac{2.73}{2.53}\\right)^{3/2} - 1\\right] = \\frac{2}{3 H_0}(1.1209 - 1) = 0.1209\\,t_0 $$</p>
<p>Evaluating with standard Hubble constant values:</p>
<ul>
<li>Using \\(H_0 = 70\\text{ km s}^{-1}\\text{ Mpc}^{-1}\\) (\\(t_0 = 9.31\\text{ Gyr}\\)): \\(\\Delta t = \\mathbf{1.13\\text{ Gyr}}\\).</li>
<li>Using \\(H_0 = 67.8\\text{ km s}^{-1}\\text{ Mpc}^{-1}\\) (\\(t_0 = 9.61\\text{ Gyr}\\)): \\(\\Delta t = \\mathbf{1.16\\text{ Gyr}}\\).</li>
</ul>`
    },
    {
        uniqueId: "p6_usaaao_nao_2015",
        id: "P6",
        competition: "USAAAO",
        year: 2015,
        round: "NAO / Second Round",
        format: "free-response",
        module: "T4",
        moduleName: "Stellar Parameters and Spectral Classification",
        difficultyClass: "medium",
        icon: "fire",
        difficultyText: "5.2 / 10.0",
        title: "Luminosity & MK Spectral Classification from Parallax and Temperature (Short Q6)",
        description: `<p><span class="nao-points-tag">[Short Q6 · 3 points]</span> A star has apparent magnitude \\(m = 8\\), parallax \\(p = 0.003''\\), and effective temperature \\(T_{\\text{eff}} \\approx 6000\\text{ K}\\). What is the luminosity of the star? What is the likely spectral type of this star? Justify your answer.</p>`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 16px;">Concept: Trigonometric parallax distance, absolute magnitude &amp; luminosity calculation, and Morgan–Keenan (MK) spectral + luminosity class assignment on the H–R diagram.</p>
<img src="assets/img/figures/usaaao_nao/p6_usaaao_nao_2015_sol.svg" alt="USAAAO NAO 2015 Q6 — MK Luminosity Class Placement (G0 III)" class="user-diagram" onclick="window.openImageModal(this)">
<p><strong>Step 1: Distance, Absolute Magnitude, and Luminosity</strong></p>
<p>From the parallax \\(p = 0.003''\\), the distance is \\(d = \\frac{1}{p} = 333.3\\text{ pc}\\). Computing the absolute magnitude:</p>
<p>$$ M = m - 5\\log_{10}\\!\\left(\\frac{d}{10\\text{ pc}}\\right) = 8 - 5\\log_{10}(33.33) = 8 - 7.614 = +0.386 $$</p>
<p>Comparing with the Sun (\\(M_{V,\\odot} = 4.83\\)):</p>
<p>$$ \\frac{L}{L_\\odot} = 10^{(4.83 - 0.386)/2.5} = 10^{1.778} = \\mathbf{60.0\\,L_\\odot} \\quad (\\text{or } 55.2\\,L_\\odot\\text{ with } M_{\\text{bol},\\odot} = 4.74) $$</p>
<p><strong>Step 2: Likely MK Spectral Type &amp; Justification</strong></p>
<ul>
<li><strong>Spectral class (temperature):</strong> \\(T_{\\text{eff}} \\approx 6000\\text{ K}\\) sits right at the boundary of late-F / early-G stars (just slightly hotter than the Sun's \\(5778\\text{ K}\\) G2), corresponding to <strong>G0</strong> (or F9/G1).</li>
<li><strong>Luminosity class:</strong> At \\(T_{\\text{eff}} \\approx 6000\\text{ K}\\), a main-sequence (class V) star has \\(L \\approx 1\\text{–}1.5\\,L_\\odot\\). Because this star is \\(\\sim 60\\,L_\\odot\\) (requiring a radius \\(R \\approx \\sqrt{60}\\,(5778/6000)^2\\,R_\\odot \\approx 7.2\\,R_\\odot\\)), it has evolved off the main sequence into a <strong>yellow giant (luminosity class III)</strong>.</li>
</ul>
<p>Therefore, a likely spectral classification is <strong>G0 III</strong> (yellow giant).</p>`
    },
    {
        uniqueId: "p7_usaaao_nao_2015",
        id: "P7",
        competition: "USAAAO",
        year: 2015,
        round: "NAO / Second Round",
        format: "free-response",
        module: "T12",
        moduleName: "Cosmology and the Structure of the Universe",
        difficultyClass: "easy",
        icon: "star",
        difficultyText: "4.6 / 10.0",
        title: "CMB Blackbody Temperature Evolution with Redshift (Short Q7)",
        description: `<p><span class="nao-points-tag">[Short Q7 · 3 points]</span> Assuming that the cosmic microwave background radiation has the spectrum of a blackbody throughout the evolution of the universe, determine how its temperature changes with redshift. In particular, find the temperature of the CMB at the epoch \\(z \\approx 10\\), knowing that the current temperature of the CMB is \\(2.73\\text{ K}\\).</p>`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 16px;">Concept: Cosmological wavelength stretching \\(\\lambda_{\\text{obs}} = (1+z)\\lambda_{\\text{emit}}\\) combined with Wien's displacement law (or Planck spectrum invariance).</p>
<img src="assets/img/figures/usaaao_nao/p7_usaaao_nao_2015_sol.svg" alt="USAAAO NAO 2015 Q7 — CMB Planck Spectrum Evolution T(z) = T₀(1+z)" class="user-diagram" onclick="window.openImageModal(this)">
<p><strong>Step 1: Temperature–Redshift Scaling Law</strong></p>
<p>As the universe expands from redshift \\(z\\) to today, the wavelength of every CMB photon stretches by the factor \\((1 + z)\\):</p>
<p>$$ 1 + z = \\frac{\\lambda_0}{\\lambda(z)} $$</p>
<p>By Wien's displacement law for a blackbody spectrum, the peak wavelength is inversely proportional to temperature: \\(\\lambda_{\\text{peak}} = \\frac{b}{T}\\). Applying this both today (\\(T_0, \\lambda_0\\)) and at redshift \\(z\\) (\\(T(z), \\lambda(z)\\)):</p>
<p>$$ \\frac{T(z)}{T_0} = \\frac{\\lambda_0}{\\lambda(z)} = 1 + z \\implies \\mathbf{T(z) = T_0(1 + z)} $$</p>
<p><strong>Step 2: CMB Temperature at \\(z = 10\\)</strong></p>
<p>$$ T(z = 10) = (2.73\\text{ K})(1 + 10) = 2.73 \\times 11 = \\mathbf{30.03\\text{ K}} \\quad (\\approx \\mathbf{30.0\\text{ K}}) $$</p>`
    },
    {
        uniqueId: "p8_usaaao_nao_2015",
        id: "P8",
        competition: "USAAAO",
        year: 2015,
        round: "NAO / Second Round",
        format: "free-response",
        module: "T9",
        moduleName: "Planetary Systems and Formation",
        difficultyClass: "medium",
        icon: "fire",
        difficultyText: "5.0 / 10.0",
        title: "Derivation of Planetary Blackbody Equilibrium Temperature (Short Q8)",
        description: `<p><span class="nao-points-tag">[Short Q8 · 3 points]</span> Derive an expression for the blackbody temperature of a planet with radius \\(r\\) and albedo \\(a\\), orbiting its sun at a certain distance \\(D\\). The star has a temperature \\(T_*\\) and radius \\(R\\). You must show your derivation for credit, not just the final expression.</p>
<img src="assets/img/figures/usaaao_nao/p8_usaaao_nao_2015_desc.svg" alt="USAAAO NAO 2015 Q8 — Star–Planet Radiative Setup" class="user-diagram" onclick="window.openImageModal(this)">`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 16px;">Concept: Radiative energy balance between absorbed stellar flux across the planet's cross section (\\(\\pi r^2\\)) and isotropic thermal re-radiation across its full surface area (\\(4\\pi r^2\\)).</p>
<img src="assets/img/figures/usaaao_nao/p8_usaaao_nao_2015_sol.svg" alt="USAAAO NAO 2015 Q8 — Radiative Energy Balance Derivation" class="user-diagram" onclick="window.openImageModal(this)">
<p><strong>Step 1: Stellar Power Absorbed by the Planet</strong></p>
<p>Modeling the host star as a blackbody of radius \\(R\\) and effective temperature \\(T_*\\), its total luminosity is \\(L_* = 4\\pi R^2 \\sigma T_*^4\\). At orbital distance \\(D\\), the incident stellar flux is:</p>
<p>$$ F(D) = \\frac{L_*}{4\\pi D^2} = \\sigma T_*^4 \\left(\\frac{R}{D}\\right)^2 $$</p>
<p>The planet intercepts starlight over its circular geometric cross section \\(\\pi r^2\\), reflecting a fraction \\(a\\) (Bond albedo) and absorbing the fraction \\((1 - a)\\):</p>
<p>$$ P_{\\text{in}} = (1 - a)\\,\\pi r^2\\,F(D) = (1 - a)\\,\\pi r^2\\,\\sigma T_*^4\\left(\\frac{R}{D}\\right)^2 $$</p>
<p><strong>Step 2: Thermal Power Radiated by the Planet</strong></p>
<p>Assuming the planet rotates rapidly or redistributes heat efficiently so that its entire spherical surface area \\(4\\pi r^2\\) radiates as a blackbody at uniform equilibrium temperature \\(T_p\\):</p>
<p>$$ P_{\\text{out}} = 4\\pi r^2 \\sigma T_p^4 $$</p>
<p><strong>Step 3: Radiative Equilibrium (\\(P_{\\text{in}} = P_{\\text{out}}\\))</strong></p>
<p>Equating absorbed and emitted power (noting that \\(\\pi r^2\\) and \\(\\sigma\\) cancel identically):</p>
<p>$$ 4\\pi r^2 \\sigma T_p^4 = (1 - a)\\,\\pi r^2 \\sigma T_*^4 \\frac{R^2}{D^2} \\implies T_p^4 = (1 - a)\\,T_*^4 \\frac{R^2}{4 D^2} $$</p>
<p>Taking the fourth root gives the planetary equilibrium temperature:</p>
<p>$$ \\mathbf{T_p = T_*(1 - a)^{1/4}\\sqrt{\\frac{R}{2D}}} $$</p>`
    },
    {
        uniqueId: "p9_usaaao_nao_2015",
        id: "P9",
        competition: "USAAAO",
        year: 2015,
        round: "NAO / Second Round",
        format: "free-response",
        module: "T3",
        moduleName: "Astronomical Instrumentation",
        difficultyClass: "easy",
        icon: "star",
        difficultyText: "4.4 / 10.0",
        title: "CCD Pixel Plate Scale on an f/10 Telescope (Short Q9)",
        description: `<p><span class="nao-points-tag">[Short Q9 · 3 points]</span> A \\(2048 \\times 3072\\) pixel CCD camera with \\(7.2\\text{ micron}\\) pixels is attached to an \\(f/10\\) telescope with a \\(0.256\\text{ m}\\) primary mirror. What is the angular resolution (plate scale) of the CCD, in arcseconds/pixel?</p>`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 16px;">Concept: Focal length from focal ratio (\\(F = N\\,D\\)) and small-angle detector plate scale \\(s = (p/F) \\times 206{,}265''/\\text{rad}\\).</p>
<img src="assets/img/figures/usaaao_nao/p9_usaaao_nao_2015_sol.svg" alt="USAAAO NAO 2015 Q9 — Telescope Focal Plane &amp;amp; CCD Plate Scale" class="user-diagram" onclick="window.openImageModal(this)">
<p><strong>Step 1: Telescope Focal Length</strong></p>
<p>For an \\(f/10\\) telescope with aperture \\(D = 0.256\\text{ m}\\):</p>
<p>$$ F = 10 \\times 0.256\\text{ m} = 2.56\\text{ m} $$</p>
<p><strong>Step 2: Angular Scale per Pixel</strong></p>
<p>Each pixel has physical pitch \\(p = 7.2\\,\\mu\\text{m} = 7.2 \\times 10^{-6}\\text{ m}\\), subtending an angle on the sky of:</p>
<p>$$ s = \\frac{p}{F} \\times 206{,}264.8''/\\text{rad} = \\frac{7.2 \\times 10^{-6}\\text{ m}}{2.56\\text{ m}} \\times 206{,}264.8'' = \\mathbf{0.580''/\\text{pixel}} $$</p>`
    },
    {
        uniqueId: "p10_usaaao_nao_2015",
        id: "P10",
        competition: "USAAAO",
        year: 2015,
        round: "NAO / Second Round",
        format: "free-response",
        module: "T1",
        moduleName: "Positional Astronomy and Celestial Mechanics",
        difficultyClass: "hard",
        icon: "fire",
        difficultyText: "7.4 / 10.0",
        title: "Hohmann Transfer from Low Earth Orbit to Saturn Orbit (Short Q10)",
        description: `<p><span class="nao-points-tag">[Short Q10 · 4 points]</span> An interplanetary spacecraft bound for Saturn (\\(a = 9.6\\text{ AU}\\)) is launched into a \\(300\\text{ km}\\), non-inclined parking orbit around the Earth. If the spacecraft takes a Hohmann transfer to Saturn, what is the \\(\\Delta v\\) required for trans-Saturn injection, and what is the required \\(\\Delta v\\) for insertion into a \\(100{,}000\\text{ km}\\) circular orbit around Saturn? On what side of each planet should the burns occur? (Assume Saturn is in the same orbital plane as the Earth, and neglect the gravitational deflection of the ship's path after injection and before orbital insertion.)</p>
<img src="assets/img/figures/usaaao_nao/p10_usaaao_nao_2015_desc.svg" alt="USAAAO NAO 2015 Q10 — LEO-to-Saturn Transfer Setup" class="user-diagram" onclick="window.openImageModal(this)">`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 16px;">Concept: Heliocentric Hohmann transfer ellipse speeds, hyperbolic excess velocities \\(v_\\infty\\), and patched-conics planetary departure/capture burns (with comparison to the zero-gravity-well model used in the 2015 key).</p>
<img src="assets/img/figures/usaaao_nao/p10_usaaao_nao_2015_sol.svg" alt="USAAAO NAO 2015 Q10 — Patched-Conics Earth-to-Saturn Transfer" class="user-diagram" onclick="window.openImageModal(this)">
<p><strong>Step 1: Heliocentric Hohmann Transfer Velocities</strong></p>
<p>The Hohmann transfer ellipse between Earth (\\(r_1 = 1.0\\text{ AU}\\)) and Saturn (\\(r_2 = 9.6\\text{ AU}\\)) has semimajor axis \\(a_{\\text{tr}} = \\frac{r_1 + r_2}{2} = 5.3\\text{ AU}\\). Using \\(G M_\\odot = 1.3271 \\times 10^{20}\\text{ m}^3/\\text{s}^2\\):</p>
<ul>
<li><strong>At Earth (\\(r_1 = 1\\text{ AU}\\)):</strong> Earth's orbital speed is \\(v_\\oplus = \\sqrt{\\frac{GM_\\odot}{r_1}} = 29.79\\text{ km/s}\\), while the transfer perihelion speed is:
$$ v_{\\text{tr},1} = \\sqrt{GM_\\odot\\left(\\frac{2}{r_1} - \\frac{1}{a_{\\text{tr}}}\\right)} = 40.09\\text{ km/s} \\implies v_{\\infty,1} = v_{\\text{tr},1} - v_\\oplus = 10.30\\text{ km/s} $$</li>
<li><strong>At Saturn (\\(r_2 = 9.6\\text{ AU}\\)):</strong> Saturn's orbital speed is \\(v_S = \\sqrt{\\frac{GM_\\odot}{r_2}} = 9.61\\text{ km/s}\\), while the transfer aphelion speed is:
$$ v_{\\text{tr},2} = \\sqrt{GM_\\odot\\left(\\frac{2}{r_2} - \\frac{1}{a_{\\text{tr}}}\\right)} = 4.18\\text{ km/s} \\implies v_{\\infty,2} = v_S - v_{\\text{tr},2} = 5.44\\text{ km/s} $$</li>
</ul>
<p><strong>Step 2: Required \\(\\Delta v\\) Burns (Rigorous Patched-Conics Method)</strong></p>
<ul>
<li><strong>Trans-Saturn Injection at Earth (\\(r_{p,\\oplus} = R_\\oplus + 300\\text{ km} = 6671\\text{ km}\\)):</strong> Circular parking speed is \\(v_{c,\\oplus} = \\sqrt{\\frac{GM_\\oplus}{r_{p,\\oplus}}} = 7.73\\text{ km/s}\\) and local escape speed is \\(v_{\\text{esc},\\oplus} = \\sqrt{2}\\,v_{c,\\oplus} = 10.93\\text{ km/s}\\). To leave Earth's sphere of influence with hyperbolic excess speed \\(v_{\\infty,1} = 10.30\\text{ km/s}\\), energy conservation in Earth's gravity well requires periapsis speed \\(v_{\\text{dep}} = \\sqrt{v_{\\infty,1}^2 + v_{\\text{esc},\\oplus}^2} = 15.02\\text{ km/s}\\), so:
$$ \\mathbf{\\Delta v_1 = v_{\\text{dep}} - v_{c,\\oplus} = 15.02 - 7.73 = 7.29\\text{ km/s}} $$</li>
<li><strong>Saturn Orbit Insertion (orbital radius \\(r_{p,S} = 100{,}000\\text{ km}\\), \\(M_S = 5.683 \\times 10^{26}\\text{ kg}\\)):</strong> Circular speed is \\(v_{c,S} = \\sqrt{\\frac{GM_S}{r_{p,S}}} = 19.48\\text{ km/s}\\) and local escape speed is \\(v_{\\text{esc},S} = 27.54\\text{ km/s}\\). Entering Saturn's gravity well with \\(v_{\\infty,2} = 5.44\\text{ km/s}\\) gives periapsis approach speed \\(v_{\\text{arr}} = \\sqrt{v_{\\infty,2}^2 + v_{\\text{esc},S}^2} = 28.08\\text{ km/s}\\), so the retrograde capture burn is:
$$ \\mathbf{\\Delta v_2 = v_{\\text{arr}} - v_{c,S} = 28.08 - 19.48 = 8.60\\text{ km/s}} $$
<em>(If \\(100{,}000\\text{ km}\\) is taken as altitude above Saturn's \\(R_S = 58{,}232\\text{ km}\\) cloud tops, \\(r_{p,S} = 158{,}232\\text{ km} \\implies v_{c,S} = 15.48\\text{ km/s}\\) and \\(\\Delta v_2 = 7.08\\text{ km/s}\\).)</em></li>
</ul>
<p><strong>Step 3: Which Side of Each Planet Should the Burns Occur?</strong></p>
<ul>
<li><strong>At Earth (prograde parking orbit):</strong> The spacecraft moves fastest in the direction of Earth's heliocentric motion (prograde) on the <strong>night side</strong> of Earth, so the trans-Saturn injection burn occurs on the <strong>night side</strong>. <em>(In real patched conics, the burn starts slightly past local midnight toward the dawn/night side to account for hyperbolic exit deflection.)</em></li>
<li><strong>At Saturn:</strong> Because the transfer spacecraft arrives slower than Saturn (\\(v_{\\text{tr},2} < v_S\\)), Saturn overtakes the spacecraft from behind (the spacecraft approaches from ahead of Saturn's orbital velocity vector, heading retrograde relative to Saturn's motion). Passing on the <strong>day side</strong> (sunward side) of Saturn yields a prograde capture orbit; passing on the <strong>night side</strong> requires braking on the night side (the official 2015 solution specifies the <strong>night side</strong> of both planets).</li>
</ul>
<p><em>Note on the official 2015 solution key:</em> Interpreting "neglect gravitational deflection" literally as neglecting the planets' escape gravity wells altogether, the official key simply took linear velocity differences: \\(\\Delta v_1 = v_{\\text{tr},1} - (v_\\oplus + v_{c,\\oplus}) = 40.09 - 37.54 = \\mathbf{2.55\\text{ km/s}}\\) and \\(\\Delta v_2 = v_{c,S} + v_{\\infty,2} = 19.48 + 5.44 = \\mathbf{24.9\\text{ km/s}}\\). Physically, however, the patched-conics values above (\\(7.29\\text{ km/s}\\) and \\(8.60\\text{ km/s}\\)) are required to escape Earth's potential well and capture inside Saturn's potential well.</p>`
    },
    {
        uniqueId: "p11_usaaao_nao_2015",
        id: "P11",
        competition: "USAAAO",
        year: 2015,
        round: "NAO / Second Round",
        format: "free-response",
        module: "T1",
        moduleName: "Positional Astronomy and Celestial Mechanics",
        difficultyClass: "hard",
        icon: "fire",
        difficultyText: "7.0 / 10.0",
        title: "Parallax Distance Using an Eccentric Exoplanet's Latus Rectum (Short Q11)",
        description: `<p><span class="nao-points-tag">[Short Q11 · 4 points]</span> Planet A orbits around Star A of mass \\(M = 0.54\\,M_\\odot\\) with a period of \\(P = 6\\text{ Earth years}\\). Astronomers on this planet want to measure the distance of a distant Star B which happens to lie along the semimajor axis of Planet A's orbit, on the side of perihelion. They choose to do so using parallax, by noting the position of Star B with respect to the background stars at two different points in the orbit. These two points, X and Y, are located such that XY is perpendicular to the semimajor axis, and intersects it at the focus, i.e., where Star A is located. Astronomers measure the angle that Star B appears to change from X to Y as \\(\\theta = 0.05''\\). If Planet A is \\(0.537\\text{ AU}\\) from Star A at perihelion, what is the distance to Star B in parsecs?</p>
<img src="assets/img/figures/usaaao_nao/p11_usaaao_nao_2015_desc.svg" alt="USAAAO NAO 2015 Q11 — Eccentric Orbit Latus-Rectum Parallax Setup" class="user-diagram" onclick="window.openImageModal(this)">`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 16px;">Concept: Kepler's third law for non-solar stellar mass, ellipse eccentricity and latus rectum chord length \\(XY = 2a(1-e^2)\\), and baseline parallax geometry.</p>
<img src="assets/img/figures/usaaao_nao/p11_usaaao_nao_2015_sol.svg" alt="USAAAO NAO 2015 Q11 — Exact Latus Rectum Baseline (XY = 1.934 AU)" class="user-diagram" onclick="window.openImageModal(this)">
<p><strong>Step 1: Semi-Major Axis and Eccentricity of Planet A's Orbit</strong></p>
<p>By Kepler's third law in astronomical units, years, and solar masses, \\(a^3 = M P^2\\):</p>
<p>$$ a = (0.54 \\times 6^2)^{1/3}\\text{ AU} = (19.44)^{1/3}\\text{ AU} = 2.6888\\text{ AU} $$</p>
<p>Given the perihelion distance \\(r_p = a(1 - e) = 0.537\\text{ AU}\\), the eccentricity is:</p>
<p>$$ e = 1 - \\frac{r_p}{a} = 1 - \\frac{0.537}{2.6888} = 0.8003 $$</p>
<p><em>(Check: aphelion is \\(r_a = 2a - r_p = 4.841\\text{ AU}\\), confirming \\(e = \\frac{4.841 - 0.537}{4.841 + 0.537} = 0.8003\\).)</em></p>
<p><strong>Step 2: Length of the Perpendicular Baseline \\(XY\\) (Full Latus Rectum)</strong></p>
<p>In polar coordinates centered at the focus (Star A), the ellipse equation is \\(r(\\nu) = \\frac{a(1 - e^2)}{1 + e\\cos\\nu}\\). The points \\(X\\) and \\(Y\\) lie at true anomalies \\(\\nu = \\pm 90^\\circ\\), so each is at distance equal to the semi-latus rectum \\(p = a(1 - e^2)\\) from Star A:</p>
<p>$$ p = a(1 - e^2) = (2.6888)(1 - 0.8003^2) = (2.6888)(0.3595) = 0.9668\\text{ AU} $$</p>
<p>Therefore, the total perpendicular baseline between \\(X\\) and \\(Y\\) is the full <strong>latus rectum</strong>:</p>
<p>$$ XY = 2p = 2(0.9668\\text{ AU}) = 1.9335\\text{ AU} $$</p>
<p><strong>Step 3: Distance to Star B</strong></p>
<p>Because the chord \\(XY\\) is perpendicular to the line of sight to Star B (which lies along the major axis), the total angular shift \\(\\theta = 0.05''\\) measured from \\(X\\) to \\(Y\\) satisfies \\(d(\\text{pc}) = \\frac{\\text{baseline (AU)}}{\\theta('')}\\):</p>
<p>$$ d = \\frac{XY}{\\theta} = \\frac{1.9335\\text{ AU}}{0.05''} = \\mathbf{38.7\\text{ pc}} $$</p>
<p><em>(Historical note on the official 2015 solution sheet: the original key accidentally computed \\(r_a = a - r_p = 2.15\\text{ AU}\\) instead of \\(2a - r_p\\) to get \\(e = 0.3\\), and then used the semi-latus rectum \\(p = a(1-e^2) = 2.45\\text{ AU}\\) instead of \\(2p\\), obtaining \\(49.0\\text{ pc}\\). The rigorous value is \\(\\mathbf{38.7\\text{ pc}}\\).)</em></p>`
    },
    {
        uniqueId: "p12_usaaao_nao_2015",
        id: "P12",
        competition: "USAAAO",
        year: 2015,
        round: "NAO / Second Round",
        format: "free-response",
        module: "T1",
        moduleName: "Positional Astronomy and Celestial Mechanics",
        difficultyClass: "medium",
        icon: "fire",
        difficultyText: "6.6 / 10.0",
        title: "Time from Vernal Equinox to Solar Right Ascension 4 Hours (Short Q12)",
        description: `<p><span class="nao-points-tag">[Short Q12 · 4 points]</span> On the vernal equinox, the Sun has a right ascension of \\(0\\text{ hours}\\) and a declination of \\(0^\\circ\\). Starting from the equinox, calculate the number of days, to the nearest tenth, that it takes for the Sun to have a right ascension of \\(4\\text{ hours}\\). Assume a perfectly circular orbit and that the Earth is inclined \\(23.5^\\circ\\) to the ecliptic plane.</p>
<img src="assets/img/figures/usaaao_nao/p12_usaaao_nao_2015_desc.svg" alt="USAAAO NAO 2015 Q12 — Celestial Equator &amp;amp; Ecliptic Setup" class="user-diagram" onclick="window.openImageModal(this)">`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 16px;">Concept: Right-spherical-triangle conversion between solar right ascension \\(\\alpha\\) and ecliptic longitude \\(\\lambda\\) (\\(\\tan\\alpha = \\cos\\varepsilon\\tan\\lambda\\)), paired with uniform angular motion along a circular orbit.</p>
<img src="assets/img/figures/usaaao_nao/p12_usaaao_nao_2015_sol.svg" alt="USAAAO NAO 2015 Q12 — Right Spherical Triangle (α = 60° → λ = 62.1°)" class="user-diagram" onclick="window.openImageModal(this)">
<p><strong>Step 1: Relate Ecliptic Longitude \\(\\lambda\\) to Right Ascension \\(\\alpha\\)</strong></p>
<p>Because Earth's orbit is circular, the Sun moves along the <em>ecliptic</em> at a strictly constant angular rate \\(360^\\circ / 365.24\\text{ days}\\) — not at constant right ascension along the celestial equator! Consider the right spherical triangle formed by the vernal equinox \\(\\Upsilon\\), the Sun's position on the ecliptic (arc \\(\\lambda\\) from \\(\\Upsilon\\)), and the foot of the Sun's hour circle on the celestial equator (arc \\(\\alpha\\) from \\(\\Upsilon\\)), with angle \\(\\varepsilon = 23.5^\\circ\\) at \\(\\Upsilon\\) and a \\(90^\\circ\\) angle on the equator.</p>
<p>By Napier's rules for right spherical triangles:</p>
<p>$$ \\cos\\varepsilon = \\frac{\\tan\\alpha}{\\tan\\lambda} \\implies \\tan\\lambda = \\frac{\\tan\\alpha}{\\cos\\varepsilon} $$</p>
<p><strong>Step 2: Solve for \\(\\lambda\\) and Elapsed Days</strong></p>
<p>Converting \\(\\alpha = 4^{\\text{h}} = 4 \\times 15^\\circ = 60^\\circ\\):</p>
<p>$$ \\tan\\lambda = \\frac{\\tan(60^\\circ)}{\\cos(23.5^\\circ)} = \\frac{1.73205}{0.91706} = 1.88870 \\implies \\lambda = \\arctan(1.88870) = 62.100^\\circ $$</p>
<p>Since the Sun sweeps \\(360^\\circ\\) of ecliptic longitude in one tropical year (\\(365.2422\\text{ days}\\); \\(365\\text{ days}\\) gives \\(62.96\\text{ days}\\)):</p>
<p>$$ t = \\frac{62.100^\\circ}{360^\\circ} \\times 365.2422\\text{ days} = \\mathbf{63.0\\text{ days}} $$</p>`
    },
    {
        uniqueId: "p13_usaaao_nao_2015",
        id: "P13",
        competition: "USAAAO",
        year: 2015,
        round: "NAO / Second Round",
        format: "free-response",
        module: "T1",
        moduleName: "Positional Astronomy and Celestial Mechanics",
        difficultyClass: "hard",
        icon: "fire",
        difficultyText: "7.2 / 10.0",
        title: "Rigel & Betelgeuse: Separation, Position Angle & Camera Focal Length (Short Q13)",
        description: `<p><span class="nao-points-tag">[Short Q13 · 6 points]</span> Rigel has equatorial coordinates \\(\\text{RA} = 05^{\\text{h}}\\,14^{\\text{m}}\\,32.3^{\\text{s}}\\), \\(\\text{Dec} = -08^\\circ\\,12'\\,06''\\), and Betelgeuse has coordinates \\(\\text{RA} = 05^{\\text{h}}\\,55^{\\text{m}}\\,10.3^{\\text{s}}\\), \\(\\text{Dec} = +07^\\circ\\,24'\\,25''\\). What is the angular separation between the two stars, and the position angle of Rigel relative to Betelgeuse? If a photographer wants to take a photo containing both stars, what is the maximum focal length they can use?</p>
<img src="assets/img/figures/usaaao_nao/p13_usaaao_nao_2015_desc.svg" alt="USAAAO NAO 2015 Q13 — Rigel &amp;amp; Betelgeuse Equatorial Coordinates" class="user-diagram" onclick="window.openImageModal(this)">`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 16px;">Concept: Spherical law of cosines and spherical law of sines/cotangent formula for position angle, plus camera field-of-view focal length calculation.</p>
<img src="assets/img/figures/usaaao_nao/p13_usaaao_nao_2015_sol.svg" alt="USAAAO NAO 2015 Q13 — Spherical Triangle △PBR, PA = 213.2° &amp;amp; Camera FOV" class="user-diagram" onclick="window.openImageModal(this)">
<p><strong>Step 1: Convert Coordinates to Decimal Degrees</strong></p>
<ul>
<li><strong>Rigel (\\(R\\)):</strong> \\(\\alpha_R = (5 + 14/60 + 32.3/3600) \\times 15^\\circ = 78.6346^\\circ\\), \\(\\delta_R = -(8 + 12/60 + 6/3600) = -8.2017^\\circ\\).</li>
<li><strong>Betelgeuse (\\(B\\)):</strong> \\(\\alpha_B = (5 + 55/60 + 10.3/3600) \\times 15^\\circ = 88.7929^\\circ\\), \\(\\delta_B = +(7 + 24/60 + 25/3600) = +7.4069^\\circ\\).</li>
</ul>
<p>Their right ascension difference is \\(\\Delta\\alpha = \\alpha_R - \\alpha_B = -10.1583^\\circ\\) (Rigel is west and south of Betelgeuse).</p>
<p><strong>Step 2: Angular Separation \\(\\theta\\)</strong></p>
<p>Applying the spherical law of cosines to triangle \\(\\triangle PBR\\) (with North Celestial Pole \\(P\\)):</p>
<p>$$ \\cos\\theta = \\sin\\delta_R\\sin\\delta_B + \\cos\\delta_R\\cos\\delta_B\\cos\\Delta\\alpha $$</p>
<p>$$ \\cos\\theta = (-0.14266)(0.12891) + (0.98977)(0.99166)(0.98432) = -0.01839 + 0.96613 = 0.94774 $$</p>
<p>$$ \\theta = \\arccos(0.94774) = \\mathbf{18.61^\\circ} \\quad (18^\\circ\\,36') $$</p>
<p><strong>Step 3: Position Angle of Rigel Relative to Betelgeuse</strong></p>
<p>Position angle (PA) is measured at Betelgeuse from North (\\(0^\\circ\\)) through East (\\(90^\\circ\\)), South (\\(180^\\circ\\)), and West (\\(270^\\circ\\)). Using the exact two-argument spherical formula:</p>
<p>$$ \\tan(\\text{PA}) = \\frac{\\sin(\\alpha_R - \\alpha_B)\\cos\\delta_R}{\\cos\\delta_B\\sin\\delta_R - \\sin\\delta_B\\cos\\delta_R\\cos(\\alpha_R - \\alpha_B)} = \\frac{(-0.17637)(0.98977)}{(0.99166)(-0.14266) - (0.12891)(0.98977)(0.98432)} = \\frac{-0.17457}{-0.26706} = +0.65366 $$</p>
<p>Because both numerator (East component) and denominator (North component) are <strong>negative</strong>, Rigel lies in the <strong>southwest quadrant</strong> relative to Betelgeuse (\\(33.17^\\circ\\) West of South):</p>
<p>$$ \\mathbf{\\text{PA} = 180^\\circ + \\arctan(0.65366) = 213.17^\\circ} $$</p>
<p><em>(Note: The official 2015 solution gave the acute angle \\(33.12^\\circ\\) from South without adding \\(180^\\circ\\); in standard astronomical PA measured East of North, \\(213.2^\\circ\\) is exact.)</em></p>
<p><strong>Step 4: Maximum Camera Focal Length</strong></p>
<p>To fit an angular span \\(\\theta = 18.606^\\circ = 0.3247\\text{ rad}\\) onto a film/sensor dimension \\(L\\), exact rectilinear projection gives \\(L = 2f\\tan(\\theta/2)\\) (or small-angle plate scale \\(f \\approx L / \\theta\\)):</p>
<p>$$ f_{\\max} = \\frac{L}{2\\tan(\\theta/2)} = \\frac{L}{2\\tan(9.303^\\circ)} = \\mathbf{3.05\\,L} \\quad (\\text{small-angle: } 3.08\\,L) $$</p>
<ul>
<li>For standard \\(35\\text{ mm}\\) film width (\\(L = 35\\text{–}36\\text{ mm}\\)): \\(f_{\\max} \\approx \\mathbf{107\\text{–}110\\text{ mm}}\\) (along the \\(43.3\\text{ mm}\\) diagonal of a \\(36 \\times 24\\text{ mm}\\) full-frame sensor: \\(f_{\\max} \\approx \\mathbf{132\\text{ mm}}\\)).</li>
<li>For \\(70\\text{ mm}\\) film: \\(f_{\\max} \\approx \\mathbf{214\\text{–}216\\text{ mm}}\\).</li>
</ul>`
    },
    {
        uniqueId: "p14_usaaao_nao_2015",
        id: "P14",
        competition: "USAAAO",
        year: 2015,
        round: "NAO / Second Round",
        format: "free-response",
        module: "T4",
        moduleName: "Stellar Parameters and Spectral Classification",
        difficultyClass: "hard",
        icon: "fire",
        difficultyText: "8.8 / 10.0",
        title: "Eclipsing Spectroscopic Binary Orbiting an Unseen Black Hole (Section B Long Question)",
        description: `<p><span class="nao-points-tag">[Long Question · 25 points]</span> Astronomers use an \\(8\\text{-meter}\\) telescope to observe a star with an apparent flux of \\(3.068 \\times 10^{-9}\\text{ W/m}^2\\). A spectral analysis reveals a blackbody spectrum with two apparent peaks, one at \\(690.5\\text{ nm}\\) and the other at \\(461.8\\text{ nm}\\). Sustained spectroscopic observations of the hydrogen alpha line (rest wavelength \\(656.3\\text{ nm}\\)) result in the following plot, in which two periodic variations have been identified and marked. Note: the x-axis is in days, and the y-axis is in nanometers.</p>
<div style="text-align: center; margin: 16px 0;"><img src="assets/img/USAAAO_NAO_2015/P14_fig1_USAAAO_NAO_2015.jpeg" class="problem-diagram" onclick="window.openImageModal(this)" alt="H-alpha Doppler shift spectroscopic data over 220 days showing fast 11.4-day binary oscillations of two stars (yellow and blue curves) superimposed on a slow 214-day sinusoidal drift"></div>
<p>Precision photometry of the system shows what appears to be an eclipsing binary light curve. The primary transit lasts \\(4\\text{ hours } 46\\text{ minutes}\\) total. Maximum transit depth lasts for \\(4\\text{ hours } 7\\text{ minutes}\\).</p>
<p class="nao-subpart"><strong>(a) [4 pt]</strong> Calculate the ratio of the radii and the ratio of the luminosities of the two stars in the system.</p>
<p class="nao-subpart"><strong>(b) [5 pt]</strong> Calculate the semimajor axis and mass of each star.</p>
<p class="nao-subpart"><strong>(c) [3 pt]</strong> Calculate the actual luminosity and radius of each star.</p>
<p class="nao-subpart"><strong>(d) [4 pt]</strong> How far away is the system? The Solar flux at Earth is \\(1366\\text{ W/m}^2\\).</p>
<p class="nao-subpart"><strong>(e) [3 pt]</strong> What is the angular size of the stars' orbit? Can the telescope distinguish the two stars? What is the minimum separation the telescope can distinguish at the distance of this system? Assume the telescope observes at a wavelength of \\(550\\text{ nm}\\).</p>
<p class="nao-subpart"><strong>(f) [6 pt]</strong> Does the available data indicate any other objects in the system? If so, provide mass, semimajor axis, and a likely type. Justify your identification.</p>`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 16px;">Concept: Double-lined eclipsing spectroscopic binary analysis (contact timings, Wien temperatures, Doppler RV curves, Kepler's laws) plus hierarchical triple-system detection of an unseen \\(\\sim 16\\,M_\\odot\\) black hole from long-period systemic RV modulation.</p>
<img src="assets/img/figures/usaaao_nao/p14_usaaao_nao_2015_sol.svg" alt="USAAAO NAO 2015 Long Q — Hierarchical Triple (Binary + 16 M_sun BH)" class="user-diagram" onclick="window.openImageModal(this)">
<p><strong>Part (a): Ratio of Radii and Luminosities</strong></p>
<p>For a central edge-on eclipse (\\(i \\approx 90^\\circ\\)), the total transit duration is \\(T_{\\text{tot}} = 4\\text{ h } 46\\text{ min} = 286\\text{ min} = \\frac{2(R_1 + R_2)}{v_{\\text{rel}}}\\), and the flat maximum-depth duration is \\(T_{\\text{flat}} = 4\\text{ h } 7\\text{ min} = 247\\text{ min} = \\frac{2(R_1 - R_2)}{v_{\\text{rel}}}\\). Therefore:</p>
<p>$$ \\frac{R_1}{R_2} = \\frac{T_{\\text{tot}} + T_{\\text{flat}}}{T_{\\text{tot}} - T_{\\text{flat}}} = \\frac{286 + 247}{286 - 247} = \\frac{533}{39} = \\mathbf{13.67} $$</p>
<p>From Wien's displacement law (\\(T = b / \\lambda_{\\text{peak}}\\), \\(b = 2.898 \\times 10^{-3}\\text{ m K}\\)), the hotter (larger, primary) star 1 and cooler (smaller, secondary) star 2 have effective temperatures:</p>
<p>$$ T_1 = \\frac{2.898 \\times 10^{-3}}{4.618 \\times 10^{-7}} = 6275\\text{ K}, \\qquad T_2 = \\frac{2.898 \\times 10^{-3}}{6.905 \\times 10^{-7}} = 4197\\text{ K} $$</p>
<p>By the Stefan–Boltzmann law:</p>
<p>$$ \\frac{L_1}{L_2} = \\left(\\frac{R_1}{R_2}\\right)^2\\left(\\frac{T_1}{T_2}\\right)^4 = (13.667)^2\\left(\\frac{6275}{4197}\\right)^4 = (186.78)(4.998) \\approx \\mathbf{934} $$</p>
<p><strong>Part (b): Semimajor Axes and Masses of Each Star</strong></p>
<p>Counting the fast oscillations in the spectroscopic plot (e.g., 10 full cycles of the blue curve from \\(t \\approx 10\\text{ d}\\) to \\(t \\approx 124\\text{ d}\\)), the binary orbital period is \\(P = \\mathbf{11.4\\text{ days}} = 9.850 \\times 10^5\\text{ s}\\). <em>(Note: The official 2015 solution text misprints the half-period "5.7 days", while all its numerical values below are computed using the true \\(11.4\\text{ day}\\) period!)</em></p>
<p>Reading the fast wavelength semi-amplitudes around the slowly varying centerline (e.g., near \\(t = 40\\text{ d}\\) where the centerline sits at \\(656.50\\text{ nm}\\)):</p>
<ul>
<li><strong>Star 1 (yellow, more massive, smaller excursion):</strong> \\(\\Delta\\lambda_1 \\approx 0.094\\text{ nm} \\implies v_1 = c\\frac{\\Delta\\lambda_1}{\\lambda_0} = 43.0\\text{ km/s}\\).</li>
<li><strong>Star 2 (blue, less massive, larger excursion):</strong> \\(\\Delta\\lambda_2 \\approx 0.161\\text{ nm} \\implies v_2 = c\\frac{\\Delta\\lambda_2}{\\lambda_0} = 73.7\\text{ km/s}\\).</li>
</ul>
<p>For circular orbits (\\(a_i = \\frac{v_i P}{2\\pi}\\)):</p>
<p>$$ a_1 = \\frac{(4.30 \\times 10^4)(9.850 \\times 10^5)}{2\\pi} = 6.75 \\times 10^9\\text{ m} = \\mathbf{0.0451\\text{ AU}} \\quad (\\text{official: } 0.0450\\text{ AU}) $$
$$ a_2 = \\frac{(7.37 \\times 10^4)(9.850 \\times 10^5)}{2\\pi} = 1.155 \\times 10^{10}\\text{ m} = \\mathbf{0.0772\\text{ AU}} \\quad (\\text{official: } 0.0771\\text{ AU}) $$</p>
<p>The total separation is \\(a = a_1 + a_2 = 0.1223\\text{ AU}\\). By Kepler's third law (\\(M_{\\text{tot}} = \\frac{a_{\\text{AU}}^3}{P_{\\text{yr}}^2}\\,M_\\odot\\) with \\(P_{\\text{yr}} = 11.4/365.25 = 0.03121\\text{ yr}\\)):</p>
<p>$$ M_1 + M_2 = \\frac{(0.1223)^3}{(0.03121)^2}\\,M_\\odot = 1.88\\,M_\\odot \\quad (\\text{official: } 1.90\\,M_\\odot) $$</p>
<p>Splitting via \\(M_1 a_1 = M_2 a_2\\):</p>
<p>$$ M_1 = (M_1 + M_2)\\frac{a_2}{a_1 + a_2} \\approx \\mathbf{1.19\\,M_\\odot} \\; (\\text{official: } 1.20\\,M_\\odot), \\qquad M_2 = (M_1 + M_2)\\frac{a_1}{a_1 + a_2} \\approx \\mathbf{0.69\\,M_\\odot} \\; (\\text{official: } 0.70\\,M_\\odot) $$</p>
<p><strong>Part (c): Actual Radii and Luminosities of Both Stars</strong></p>
<p>The relative orbital speed during transit is \\(v_{\\text{rel}} = v_1 + v_2 = 116.7\\text{ km/s}\\). Solving \\(2(R_1 + R_2) = v_{\\text{rel}} T_{\\text{tot}}\\) and \\(2(R_1 - R_2) = v_{\\text{rel}} T_{\\text{flat}}\\):</p>
<p>$$ R_1 = \\frac{v_{\\text{rel}}(T_{\\text{tot}} + T_{\\text{flat}})}{4} = \\frac{(1.167 \\times 10^5)(533 \\times 60)}{4} = 9.33 \\times 10^8\\text{ m} = \\mathbf{1.34\\,R_\\odot} \\; (\\text{official: } 1.35\\,R_\\odot) $$
$$ R_2 = \\frac{v_{\\text{rel}}(T_{\\text{tot}} - T_{\\text{flat}})}{4} = \\frac{(1.167 \\times 10^5)(39 \\times 60)}{4} = 6.83 \\times 10^7\\text{ m} = \\mathbf{0.098\\,R_\\odot} \\; (\\text{official: } 0.099\\,R_\\odot) $$</p>
<p>Applying the Stefan–Boltzmann law relative to the Sun (\\(T_\\odot = 5778\\text{ K}\\)):</p>
<p>$$ L_1 = \\left(\\frac{R_1}{R_\\odot}\\right)^2\\left(\\frac{T_1}{T_\\odot}\\right)^4 L_\\odot = (1.341)^2\\left(\\frac{6275}{5778}\\right)^4 L_\\odot = \\mathbf{2.51\\,L_\\odot} \\; (\\text{official: } 2.54\\,L_\\odot) $$
$$ L_2 = \\frac{L_1}{933.6} = \\mathbf{0.0027\\,L_\\odot} $$</p>
<p><strong>Part (d): Distance to the System</strong></p>
<p>The total luminosity is \\(L_{\\text{tot}} = L_1 + L_2 = 2.52\\,L_\\odot\\). Comparing the observed total flux \\(F_{\\text{obs}} = 3.068 \\times 10^{-9}\\text{ W/m}^2\\) directly against the Solar constant \\(F_\\odot = 1366\\text{ W/m}^2\\) at \\(1\\text{ AU}\\):</p>
<p>$$ \\frac{F_{\\text{obs}}}{F_\\odot} = \\frac{L_{\\text{tot}}}{L_\\odot}\\left(\\frac{1\\text{ AU}}{d}\\right)^2 \\implies d = 1\\text{ AU}\\sqrt{\\frac{2.52 \\times 1366}{3.068 \\times 10^{-9}}} = 1.059 \\times 10^6\\text{ AU} = \\mathbf{5.13\\text{ pc}} $$</p>
<p><em>(Note: The official 2015 solution reports \\(\\mathbf{5.94\\text{ pc}}\\) due to using \\(2.512\\) instead of \\(2.5\\) in Pogson's formula and mixing solar visual/bolometric magnitudes.)</em></p>
<p><strong>Part (e): Angular Size of the Orbit &amp; Telescope Resolvability</strong></p>
<p>At distance \\(d = 5.13\\text{ pc}\\) (or \\(5.94\\text{ pc}\\)), the binary orbit's maximum linear separation \\(a = 0.1223\\text{ AU}\\) subtends:</p>
<p>$$ \\theta_{\\text{orb}} = \\frac{a(\\text{AU})}{d(\\text{pc})} = \\frac{0.1223}{5.13} = \\mathbf{0.0238''} \\quad (\\text{at } 5.94\\text{ pc: } \\mathbf{0.0206''}) $$</p>
<p>The Rayleigh diffraction limit of the \\(D = 8\\text{ m}\\) telescope at \\(\\lambda = 550\\text{ nm}\\) is:</p>
<p>$$ \\theta_{\\text{tel}} = 1.22\\frac{\\lambda}{D} = 1.22\\frac{5.50 \\times 10^{-7}\\text{ m}}{8.0\\text{ m}} \\times 206{,}265'' = \\mathbf{0.0173''} $$</p>
<p>Because \\(\\theta_{\\text{orb}} > \\theta_{\\text{tel}}\\) (\\(0.024'' > 0.017''\\)), <strong>yes, the 8-meter telescope can marginally resolve (distinguish) the two stars</strong> at maximum elongation (assuming diffraction-limited adaptive optics). The minimum physical separation resolvable at this distance is:</p>
<p>$$ s_{\\min} = \\theta_{\\text{tel}}('') \\times d(\\text{pc}) = (0.0173'')(5.13\\text{ pc}) = \\mathbf{0.089\\text{ AU}} \\quad (\\text{at } 5.94\\text{ pc: } \\mathbf{0.103\\text{ AU}}) $$</p>
<p><strong>Part (f): Third Unseen Companion — Stellar-Mass Black Hole</strong></p>
<p><strong>Yes!</strong> The entire binary system's center-of-mass H\\(\\alpha\\) wavelength undergoes a large, smooth long-period sinusoidal oscillation superimposed on the 11.4-day binary wobble. Measuring from the plot (peak near \\(t \\approx 40\\text{ d}\\) at \\(656.50\\text{ nm}\\), trough near \\(t \\approx 147\\text{ d}\\) at \\(656.14\\text{ nm}\\)):</p>
<ul>
<li><strong>Outer orbital period:</strong> \\(P_3 \\approx 2(147 - 40) = \\mathbf{214\\text{ days}} = 1.849 \\times 10^7\\text{ s} = 0.5859\\text{ yr}\\).</li>
<li><strong>Systemic velocity semi-amplitude:</strong> \\(\\Delta\\lambda_3 \\approx \\frac{656.50 - 656.14}{2} = 0.182\\text{ nm} \\implies v_{\\text{bin}} = c\\frac{\\Delta\\lambda_3}{\\lambda_0} = \\mathbf{83.2\\text{ km/s}}\\).</li>
<li><strong>Semimajor axis of the binary's orbit around the triple barycenter:</strong>
$$ a_{\\text{bin}} = \\frac{v_{\\text{bin}} P_3}{2\\pi} = 2.449 \\times 10^{11}\\text{ m} = 1.637\\text{ AU} \\quad (\\text{official: } 1.62\\text{ AU}) $$</li>
</ul>
<p>Treating the inner binary as a single body of mass \\(M_{\\text{bin}} = M_1 + M_2 = 1.90\\,M_\\odot\\) orbiting an unseen third object of mass \\(M_3\\) (assuming coplanar edge-on orbit), Kepler's third law combined with \\(M_{\\text{bin}} a_{\\text{bin}} = M_3 a_3\\) yields the mass function:</p>
<p>$$ \\frac{M_3^3}{(M_{\\text{bin}} + M_3)^2} = \\frac{a_{\\text{bin}}^3}{P_{3,\\text{yr}}^2}\\,M_\\odot = \\frac{(1.637)^3}{(0.5859)^2}\\,M_\\odot = 12.77\\,M_\\odot $$</p>
<p>Solving this cubic for \\(M_3\\) (with \\(M_{\\text{bin}} = 1.90\\,M_\\odot\\)) gives:</p>
<p>$$ \\mathbf{M_3 \\approx 16.0\\,M_\\odot} \\; (\\text{official: } \\mathbf{16.2\\,M_\\odot}), \\qquad \\mathbf{a_3 = a_{\\text{bin}}\\frac{M_{\\text{bin}}}{M_3} \\approx 0.19\\text{ AU}} $$</p>
<p><strong>Identification &amp; Justification:</strong> A main-sequence star of \\(\\sim 16\\,M_\\odot\\) (an O/B star) would have a luminosity of \\(\\sim 10^4\\,L_\\odot\\) and completely overwhelm the \\(2.5\\,L_\\odot\\) binary in the spectrum. Yet the observed spectrum shows only the two blackbody peaks of the \\(6275\\text{ K}\\) and \\(4197\\text{ K}\\) stars, with <em>no</em> luminous third counterpart. Because \\(16\\,M_\\odot\\) far exceeds both the Chandrasekhar limit (\\(1.4\\,M_\\odot\\)) and the Tolman–Oppenheimer–Volkoff neutron star limit (\\(\\sim 2\\text{–}3\\,M_\\odot\\)), the unseen companion must be a <strong>stellar-mass black hole</strong>!</p>`
    }
];
