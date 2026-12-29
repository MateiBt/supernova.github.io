// js/data/usaaao_nao_2018.js
// Complete 2018 USAAAO National Astronomy Olympiad (NAO / Second Round)
// 14 Free-Response Problems: Short (P1–P11, 5 pts each) & Long (P12–P14, 15 pts each) — 100 points total.

export const usaaao_nao_2018 = [
    {
        uniqueId: "p1_usaaao_nao_2018",
        id: "P1",
        competition: "USAAAO",
        year: 2018,
        round: "NAO / Second Round",
        format: "free-response",
        module: "T9",
        moduleName: "Planetary Systems and Formation",
        difficultyClass: "medium",
        icon: "fire",
        difficultyText: "5.0 / 10.0",
        title: "Radial Velocity Semi-Amplitude of an Earth-Twin (Short Q1)",
        description: `<p><span class="nao-points-tag">[Short Q1 · 5 points]</span> In order to detect an Earth-twin, we need significant advances in the precision of spectrographs to detect the periodic Doppler shift of nearby stars. Estimate the radial velocity semi-amplitude, in \\(\\text{m/s}\\), that a planet with the mass, radius, and semi-major axis of Earth would cause in the motion of a star with the mass of the Sun. Assume that the Earth-twin has zero eccentricity. Note that the mass of Earth is \\(5.97 \\times 10^{24}\\text{ kg}\\), and the distance from the Earth to the Sun is \\(1.5 \\times 10^8\\text{ km}\\). <em>(Printed as \\(1.5 \\times 10^8\\text{ m}\\) on the original exam sheet; corrected to \\(1.5 \\times 10^8\\text{ km}\\) in the official solution.)</em></p>`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 16px;">Concept: Center-of-mass momentum conservation for a circular star–planet binary viewed edge-on (\\(\\sin i = 1\\)).</p>
<img src="assets/img/figures/usaaao_nao/p1_usaaao_nao_2018_sol.svg" alt="USAAAO NAO 2018 Q1 — Earth-Twin Stellar Radial Velocity Reflex (8.9 cm/s)" class="user-diagram" onclick="window.openImageModal(this)">
<p><strong>Step 1: Orbital Speed of the Earth-Twin</strong></p>
<p>For a circular orbit of radius \\(a = 1.5 \\times 10^{11}\\text{ m}\\) around a Sun-like star (\\(M_* = M_\\odot = 1.9885 \\times 10^{30}\\text{ kg} \\gg M_p\\)):</p>
<p>$$ v_p = \\sqrt{\\frac{G M_*}{a}} = \\sqrt{\\frac{(6.6743 \\times 10^{-11})(1.9885 \\times 10^{30})}{1.5 \\times 10^{11}}} = 2.975 \\times 10^4\\text{ m/s} \\approx 29.8\\text{ km/s} $$</p>
<p><em>(Equivalently, \\(v_p = 2\\pi a / T \\approx 29.9\\text{ km/s}\\) using \\(T = 1\\text{ yr} = 3.156 \\times 10^7\\text{ s}\\).)</em></p>
<p><strong>Step 2: Reflex Velocity Semi-Amplitude of the Host Star</strong></p>
<p>By conservation of momentum in the center-of-mass frame, \\(M_* v_* = M_p v_p\\). For maximum radial velocity semi-amplitude (edge-on inclination, \\(\\sin i = 1\\)):</p>
<p>$$ K = v_* = v_p\\frac{M_p}{M_*} = (2.975 \\times 10^4\\text{ m/s})\\left(\\frac{5.97 \\times 10^{24}\\text{ kg}}{1.9885 \\times 10^{30}\\text{ kg}}\\right) = \\mathbf{0.0893\\text{ m/s}} \\quad (\\approx \\mathbf{0.09\\text{ m/s}} \\text{ or } \\mathbf{9\\text{ cm/s}}) $$</p>`
    },
    {
        uniqueId: "p2_usaaao_nao_2018",
        id: "P2",
        competition: "USAAAO",
        year: 2018,
        round: "NAO / Second Round",
        format: "free-response",
        module: "T1",
        moduleName: "Positional Astronomy and Celestial Mechanics",
        difficultyClass: "easy",
        icon: "star",
        difficultyText: "4.2 / 10.0",
        title: "Orbital Eccentricity of Hypothesized Planet Nine (Short Q2)",
        description: `<p><span class="nao-points-tag">[Short Q2 · 5 points]</span> Planet Nine is a hypothesized planet in the outer Solar System that may explain the clustering of orbital elements of distant trans-Neptunian objects. The hypothesized periapse of Planet Nine is \\(200\\text{ AU}\\), and the apoapse is expected to be at approximately \\(1200\\text{ AU}\\). What would the eccentricity of Planet Nine be? How does this eccentricity compare to that of the 8 major planets in the Solar System?</p>`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 16px;">Concept: Relating apsidal distances \\(r_p = a(1-e)\\) and \\(r_a = a(1+e)\\) to orbital eccentricity \\(e\\).</p>
<img src="assets/img/figures/usaaao_nao/p2_usaaao_nao_2018_sol.svg" alt="USAAAO NAO 2018 Q2 — Planet Nine Exact Ellipse (e = 0.714) vs. Major Planets" class="user-diagram" onclick="window.openImageModal(this)">
<p><strong>Step 1: Compute the Eccentricity</strong></p>
<p>From \\(r_p = a(1 - e) = 200\\text{ AU}\\) and \\(r_a = a(1 + e) = 1200\\text{ AU}\\):</p>
<p>$$ e = \\frac{r_a - r_p}{r_a + r_p} = \\frac{1200 - 200}{1200 + 200} = \\frac{1000}{1400} = \\frac{5}{7} \\approx \\mathbf{0.714} $$</p>
<p><strong>Step 2: Comparison to the 8 Major Planets</strong></p>
<p>This eccentricity (\\(0.714\\)) is <strong>far larger than that of any of the 8 major planets</strong> in the Solar System. Among the 8 major planets, Mercury has the highest eccentricity at only \\(e \\approx 0.206\\), while all other major planets have nearly circular orbits with \\(e < 0.1\\).</p>`
    },
    {
        uniqueId: "p3_usaaao_nao_2018",
        id: "P3",
        competition: "USAAAO",
        year: 2018,
        round: "NAO / Second Round",
        format: "free-response",
        module: "T7",
        moduleName: "Stellar Evolution",
        difficultyClass: "easy",
        icon: "star",
        difficultyText: "4.4 / 10.0",
        title: "Main-Sequence Lifetimes Across Stellar Masses (Short Q3)",
        description: `<p><span class="nao-points-tag">[Short Q3 · 5 points]</span> What is the main-sequence lifetime of a star with a mass of \\(0.1\\) solar masses, and a star with a mass of \\(10\\) solar masses? Assume that stellar luminosity \\(L \\propto M^{3.5}\\), where \\(M\\) is stellar mass, and that the main-sequence lifetime of the Sun is \\(10\\) billion years.</p>`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 16px;">Concept: Nuclear fuel reserve scales proportionally to stellar mass (\\(E_{\\text{nuc}} \\propto M\\)) while burn rate equals luminosity (\\(L \\propto M^{3.5}\\)).</p>
<img src="assets/img/figures/usaaao_nao/p3_usaaao_nao_2018_sol.svg" alt="USAAAO NAO 2018 Q3 — Main-Sequence Lifetime Scaling t_{MS} ∝ M^{-2.5}" class="user-diagram" onclick="window.openImageModal(this)">
<p><strong>Step 1: Mass–Lifetime Scaling Relation</strong></p>
<p>Since the available hydrogen fuel scales with mass \\(M\\) and is consumed at rate \\(L \\propto M^{3.5}\\):</p>
<p>$$ t_{\\text{MS}} \\propto \\frac{M}{L} \\propto \\frac{M}{M^{3.5}} = M^{-2.5} \\implies t_{\\text{MS}} = t_\\odot \\left(\\frac{M}{M_\\odot}\\right)^{-2.5} $$</p>
<p><strong>Step 2: Evaluate for \\(0.1\\,M_\\odot\\) and \\(10\\,M_\\odot\\)</strong></p>
<ul>
<li><strong>For \\(M = 0.1\\,M_\\odot\\):</strong>
$$ t_{\\text{MS}} = (10\\text{ Gyr})(0.1)^{-2.5} = 10 \\times 10^{2.5}\\text{ Gyr} = 10 \\times 316.23\\text{ Gyr} \\approx \\mathbf{3.16 \\times 10^3\\text{ Gyr}} \\quad (\\mathbf{3160\\text{ billion years}}) $$</li>
<li><strong>For \\(M = 10\\,M_\\odot\\):</strong>
$$ t_{\\text{MS}} = (10\\text{ Gyr})(10)^{-2.5} = 10^{-1.5}\\text{ Gyr} = 0.03162\\text{ Gyr} \\approx \\mathbf{31.6\\text{ million years}} $$</li>
</ul>`
    },
    {
        uniqueId: "p4_usaaao_nao_2018",
        id: "P4",
        competition: "USAAAO",
        year: 2018,
        round: "NAO / Second Round",
        format: "free-response",
        module: "T3",
        moduleName: "Astronomical Instrumentation",
        difficultyClass: "easy",
        icon: "star",
        difficultyText: "4.4 / 10.0",
        title: "VLA Radio Baseline vs. Optical Telescope Aperture (Short Q4)",
        description: `<p><span class="nao-points-tag">[Short Q4 · 5 points]</span> The Very Large Array radio interferometer (\\(\\lambda = 1\\text{ m}\\)) has a maximum baseline of \\(D = 36.4\\text{ km}\\). How large will an optical telescope have to be to achieve a similar angular resolution in visible light (\\(\\lambda = 5500\\text{ \\AA}\\))?</p>`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 16px;">Concept: Diffraction-limited angular resolution \\(\\theta \\propto \\lambda / D\\).</p>
<img src="assets/img/figures/usaaao_nao/p4_usaaao_nao_2018_sol.svg" alt="USAAAO NAO 2018 Q4 — Iso-Resolution Line: 36.4 km VLA vs. 2.0 cm Optical Lens" class="user-diagram" onclick="window.openImageModal(this)">
<p><strong>Step 1: Equate Angular Resolutions</strong></p>
<p>Matching the diffraction-limited angular resolution \\(\\theta = 1.22\\frac{\\lambda}{D}\\) (the factor \\(1.22\\) cancels when comparing equal resolutions; using \\(\\theta = \\lambda/D\\) for the interferometer gives a comparable \\(24.4\\text{ mm}\\)):</p>
<p>$$ \\frac{\\lambda_{\\text{opt}}}{D_{\\text{opt}}} = \\frac{\\lambda_{\\text{radio}}}{D_{\\text{radio}}} \\implies D_{\\text{opt}} = D_{\\text{radio}}\\frac{\\lambda_{\\text{opt}}}{\\lambda_{\\text{radio}}} $$</p>
<p><strong>Step 2: Numerical Evaluation</strong></p>
<p>Converting \\(\\lambda_{\\text{opt}} = 5500\\text{ \\AA} = 5.50 \\times 10^{-7}\\text{ m}\\) and \\(D_{\\text{radio}} = 3.64 \\times 10^4\\text{ m}\\):</p>
<p>$$ D_{\\text{opt}} = (3.64 \\times 10^4\\text{ m})\\frac{5.50 \\times 10^{-7}\\text{ m}}{1\\text{ m}} = 0.02002\\text{ m} = \\mathbf{20.0\\text{ mm}} \\quad (\\mathbf{2.0\\text{ cm}}) $$</p>
<p><em>(Remarkably, a tiny 2 cm optical lens has the same theoretical diffraction limit in visible light as the 36.4 km VLA baseline operating at \\(1\\text{ m}\\) radio wavelengths!)</em></p>`
    },
    {
        uniqueId: "p5_usaaao_nao_2018",
        id: "P5",
        competition: "USAAAO",
        year: 2018,
        round: "NAO / Second Round",
        format: "free-response",
        module: "T3",
        moduleName: "Astronomical Instrumentation",
        difficultyClass: "easy",
        icon: "star",
        difficultyText: "4.2 / 10.0",
        title: "Telescope Focal Ratio from Magnification & Eyepiece (Short Q5)",
        description: `<p><span class="nao-points-tag">[Short Q5 · 5 points]</span> An amateur astronomer observes the Moon with a \\(20\\text{-cm}\\) telescope, and accomplishes \\(160\\times\\) magnification with an eyepiece with focal length \\(10\\text{ mm}\\). What is the f-number of the telescope?</p>`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 16px;">Concept: Angular magnification \\(M = F/f_e\\) and focal ratio (f-number) \\(N = F/D\\).</p>
<img src="assets/img/figures/usaaao_nao/p5_usaaao_nao_2018_sol.svg" alt="USAAAO NAO 2018 Q5 — 20 cm Telescope f/8 Ray Diagram (160×)" class="user-diagram" onclick="window.openImageModal(this)">
<p><strong>Step 1: Telescope Objective Focal Length \\(F\\)</strong></p>
<p>Magnification is the ratio of the objective focal length \\(F\\) to the eyepiece focal length \\(f_e\\):</p>
<p>$$ M = \\frac{F}{f_e} \\implies F = M\\,f_e = 160 \\times 10\\text{ mm} = 1600\\text{ mm} $$</p>
<p><strong>Step 2: Focal Ratio (f-number)</strong></p>
<p>With aperture diameter \\(D = 20\\text{ cm} = 200\\text{ mm}\\):</p>
<p>$$ f\\text{-number} = \\frac{F}{D} = \\frac{1600\\text{ mm}}{200\\text{ mm}} = \\mathbf{8} \\quad (\\mathbf{f/8}) $$</p>`
    },
    {
        uniqueId: "p6_usaaao_nao_2018",
        id: "P6",
        competition: "USAAAO",
        year: 2018,
        round: "NAO / Second Round",
        format: "free-response",
        module: "T2",
        moduleName: "Radiation Physics and Relativity Fundamentals",
        difficultyClass: "easy",
        icon: "star",
        difficultyText: "4.6 / 10.0",
        title: "Human Body Blackbody Power & Peak Wavelength (Short Q6)",
        description: `<p><span class="nao-points-tag">[Short Q6 · 5 points]</span> The average person has \\(1.4\\text{ m}^2\\) of skin. What is the energy per second radiated by the average person in the form of blackbody radiation? What is the peak wavelength of emitted radiation? Why can't we see it with our eyes?</p>`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 16px;">Concept: Stefan–Boltzmann law \\(L = A\\sigma T^4\\) and Wien's displacement law \\(\\lambda_{\\text{peak}} = b/T\\) applied at human body temperature.</p>
<img src="assets/img/figures/usaaao_nao/p6_usaaao_nao_2018_sol.svg" alt="USAAAO NAO 2018 Q6 — Human Body 310 K Planck Curve (λ_{peak} = 9.35 μm)" class="user-diagram" onclick="window.openImageModal(this)">
<p><strong>Step 1: Radiated Power (Stefan–Boltzmann Law)</strong></p>
<p>Using human body temperature \\(T \\approx 37^\\circ\\text{C} \\approx 310\\text{ K}\\) (surface skin temperature is typically \\(\\sim 33\\text{–}37^\\circ\\text{C}\\); the official solution takes \\(37^\\circ\\text{C} = 310\\text{ K}\\)) and \\(\\sigma = 5.670 \\times 10^{-8}\\text{ W m}^{-2}\\text{ K}^{-4}\\):</p>
<p>$$ L = A\\sigma T^4 = (1.4\\text{ m}^2)(5.670 \\times 10^{-8}\\text{ W m}^{-2}\\text{ K}^{-4})(310\\text{ K})^4 \\approx \\mathbf{733\\text{ W}} $$</p>
<p><em>(Note: using \\(310.15\\text{ K}\\) gives \\(735\\text{ W}\\), while a skin surface temperature of \\(33^\\circ\\text{C} = 306\\text{ K}\\) gives \\(696\\text{ W}\\); note also that this is total gross emission, most of which is offset by room-temperature radiation absorbed from the surroundings.)</em></p>
<p><strong>Step 2: Peak Emission Wavelength (Wien's Law)</strong></p>
<p>$$ \\lambda_{\\text{peak}} = \\frac{b}{T} = \\frac{2.898 \\times 10^{-3}\\text{ m K}}{310\\text{ K}} = 9.35 \\times 10^{-6}\\text{ m} = \\mathbf{9.35\\,\\mu\\text{m}} \\quad (\\approx \\mathbf{9.4\\,\\mu\\text{m}}) $$</p>
<p><strong>Step 3: Why We Cannot See It</strong></p>
<p>A wavelength of \\(9.4\\,\\mu\\text{m}\\) lies deep in the <strong>thermal (mid-)infrared</strong> region of the electromagnetic spectrum, far longer than the human eye's visible sensitivity range (\\(\\approx 0.38\\text{–}0.75\\,\\mu\\text{m}\\)).</p>`
    },
    {
        uniqueId: "p7_usaaao_nao_2018",
        id: "P7",
        competition: "USAAAO",
        year: 2018,
        round: "NAO / Second Round",
        format: "free-response",
        module: "T1",
        moduleName: "Positional Astronomy and Celestial Mechanics",
        difficultyClass: "easy",
        icon: "star",
        difficultyText: "4.4 / 10.0",
        title: "Vernal Equinox Noon Shadow Latitude (Short Q7)",
        description: `<p><span class="nao-points-tag">[Short Q7 · 5 points]</span> On March 21st at true noon, the length of the shadow of a vertical rod was equal to its height. On which geographic latitude did this happen?</p>
<img src="assets/img/figures/usaaao_nao/p7_usaaao_nao_2018_desc.svg" alt="USAAAO NAO 2018 Q7 — Vertical Rod &amp;amp; Equal-Length Noon Shadow Setup" class="user-diagram" onclick="window.openImageModal(this)">`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 16px;">Concept: Solar culmination altitude on the vernal equinox (\\(\\delta_\\odot = 0^\\circ\\)) and gnomon shadow trigonometry.</p>
<img src="assets/img/figures/usaaao_nao/p7_usaaao_nao_2018_sol.svg" alt="USAAAO NAO 2018 Q7 — Equinox Meridian Geometry (φ = 45° N or 45° S)" class="user-diagram" onclick="window.openImageModal(this)">
<p><strong>Step 1: Solar Altitude from the Shadow Length</strong></p>
<p>For a vertical rod of height \\(H\\) casting a shadow of length \\(S\\), the Sun's altitude \\(h\\) satisfies \\(\\tan h = H/S\\). Since \\(S = H\\):</p>
<p>$$ \\tan h = 1 \\implies h = 45^\\circ $$</p>
<p><strong>Step 2: Latitude on the Vernal Equinox</strong></p>
<p>On March 21st (the vernal equinox), the Sun lies on the celestial equator (\\(\\delta_\\odot = 0^\\circ\\)). At true local noon, the Sun's zenith distance equals the absolute value of the observer's latitude: \\(z = 90^\\circ - h = |\\phi - \\delta_\\odot| = |\\phi|\\). Therefore:</p>
<p>$$ |\\phi| = 90^\\circ - 45^\\circ = 45^\\circ \\implies \\mathbf{\\phi = \\pm 45^\\circ} \\quad (\\mathbf{45^\\circ\\text{ N} \\text{ or } 45^\\circ\\text{ S}}) $$</p>`
    },
    {
        uniqueId: "p8_usaaao_nao_2018",
        id: "P8",
        competition: "USAAAO",
        year: 2018,
        round: "NAO / Second Round",
        format: "free-response",
        module: "T5",
        moduleName: "Stellar Structure and Atmospheres",
        difficultyClass: "medium",
        icon: "fire",
        difficultyText: "5.0 / 10.0",
        title: "Proton–Deuterium Fusion Energy in the pp Chain (Short Q8)",
        description: `<p><span class="nao-points-tag">[Short Q8 · 5 points]</span> In stars like the Sun, helium nuclei are formed by fusing hydrogen nuclei together in a process known as the proton-proton chain. One step of the proton-proton chain consists of a deuterium nucleus (\\(m_d = 2.01410\\text{ u}\\)) fusing together with a hydrogen nucleus (\\(m_{\\text{H}} = 1.00783\\text{ u}\\)) to form a helium-3 nucleus (\\(m_{\\text{He}} = 3.01603\\text{ u}\\)), where \\(\\text{u} = 1.6605 \\times 10^{-27}\\text{ kg}\\). How much energy is released during this fusion reaction?</p>`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 16px;">Concept: Nuclear mass defect \\(\\Delta m\\) and Einstein's mass–energy equivalence \\(Q = \\Delta m\\,c^2\\) for \\({}^2_1\\text{H} + {}^1_1\\text{H} \\to {}^3_2\\text{He} + \\gamma\\).</p>
<img src="assets/img/figures/usaaao_nao/p8_usaaao_nao_2018_sol.svg" alt="USAAAO NAO 2018 Q8 — pp-I Chain Reaction: d + p → ³He + γ (5.50 MeV)" class="user-diagram" onclick="window.openImageModal(this)">
<p><strong>Step 1: Calculate the Mass Defect</strong></p>
<p><em>(Notice that atomic masses are given, and the two orbital electrons on the left balance the two orbital electrons of neutral \\({}^3\\text{He}\\) on the right, so the electron masses cancel identically.)</em></p>
<p>$$ \\Delta m = m_d + m_{\\text{H}} - m_{\\text{He}} = (2.01410 + 1.00783 - 3.01603)\\text{ u} = 0.00590\\text{ u} $$</p>
<p>Converting to kilograms:</p>
<p>$$ \\Delta m = (0.00590)(1.6605 \\times 10^{-27}\\text{ kg}) = 9.797 \\times 10^{-30}\\text{ kg} $$</p>
<p><strong>Step 2: Energy Released</strong></p>
<p>$$ E = \\Delta m\\,c^2 = (9.797 \\times 10^{-30}\\text{ kg})(2.9979 \\times 10^8\\text{ m/s})^2 = \\mathbf{8.805 \\times 10^{-13}\\text{ J}} \\approx \\mathbf{5.50\\text{ MeV}} $$</p>
<p><em>(Using \\(c = 3.00 \\times 10^8\\text{ m/s}\\) gives \\(8.817 \\times 10^{-13}\\text{ J}\\), matching the official solution.)</em></p>`
    },
    {
        uniqueId: "p9_usaaao_nao_2018",
        id: "P9",
        competition: "USAAAO",
        year: 2018,
        round: "NAO / Second Round",
        format: "free-response",
        module: "T9",
        moduleName: "Planetary Systems and Formation",
        difficultyClass: "medium",
        icon: "fire",
        difficultyText: "5.5 / 10.0",
        title: "Solar Wind Ram-Pressure Force on the Moon (Short Q9)",
        description: `<p><span class="nao-points-tag">[Short Q9 · 5 points]</span> Solar wind consists of protons that fly with a speed of \\(300\\text{ km/s}\\) and fill the space of interplanetary matter around Earth with \\(10\\text{ particles/cm}^3\\). With what force is this "wind" hitting the Moon? Recall that the mass of a proton is \\(m_p = 1.6 \\times 10^{-24}\\text{ g}\\) and the radius of the Moon is \\(R_m = 1737\\text{ km}\\).</p>`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 16px;">Concept: Momentum flux (ram pressure \\(P_{\\text{ram}} = n m_p v^2\\)) absorbed across the projected cross-sectional disk \\(\\pi R_m^2\\) of an airless, unmagnetized body.</p>
<img src="assets/img/figures/usaaao_nao/p9_usaaao_nao_2018_sol.svg" alt="USAAAO NAO 2018 Q9 — Solar Wind Ram-Pressure Force on the Moon" class="user-diagram" onclick="window.openImageModal(this)">
<p><strong>Step 1: Momentum Flux (Ram Pressure) of the Solar Wind</strong></p>
<p>Because the Moon has neither a global magnetic field nor a substantial atmosphere, incoming solar-wind protons strike the lunar surface and are absorbed (inelastic impact, transferring momentum \\(\\Delta p = m_p v\\) per proton). In time \\(\\Delta t\\), the number of protons hitting a cross-sectional area \\(A\\) perpendicular to the flow is \\(N = n A v\\,\\Delta t\\), where \\(n = 10\\text{ cm}^{-3} = 10^7\\text{ m}^{-3}\\). By Newton's second law, the force is the rate of momentum transfer:</p>
<p>$$ F = \\frac{\\Delta P}{\\Delta t} = (n A v)(m_p v) = A\\,n m_p v^2 $$</p>
<p><strong>Step 2: Evaluate Over the Moon's Projected Cross Section</strong></p>
<p>The Moon intercepts the parallel solar-wind beam with projected disk area \\(A = \\pi R_m^2\\). Substituting \\(R_m = 1.737 \\times 10^6\\text{ m}\\), \\(n = 10^7\\text{ m}^{-3}\\), \\(v = 3.0 \\times 10^5\\text{ m/s}\\), and the given \\(m_p = 1.6 \\times 10^{-27}\\text{ kg}\\) (or exact \\(1.673 \\times 10^{-27}\\text{ kg}\\)):</p>
<p>$$ F = \\pi (1.737 \\times 10^6\\text{ m})^2 (10^7\\text{ m}^{-3})(1.6 \\times 10^{-27}\\text{ kg})(3.0 \\times 10^5\\text{ m/s})^2 = \\mathbf{1.36 \\times 10^4\\text{ N}} $$</p>
<p><em>(Using the exact proton mass \\(m_p = 1.673 \\times 10^{-27}\\text{ kg}\\) gives \\(\\mathbf{1.43 \\times 10^4\\text{ N}}\\). Expressed in metric tons-force via \\(1\\text{ tf} = 9.81 \\times 10^3\\text{ N}\\), this equals \\(\\mathbf{1.4\\text{ metric tons-force}}\\), matching the official key!)</em></p>`
    },
    {
        uniqueId: "p10_usaaao_nao_2018",
        id: "P10",
        competition: "USAAAO",
        year: 2018,
        round: "NAO / Second Round",
        format: "free-response",
        module: "T9",
        moduleName: "Planetary Systems and Formation",
        difficultyClass: "easy",
        icon: "star",
        difficultyText: "4.5 / 10.0",
        title: "Total Solar Power Intercepted by Mars (Short Q10)",
        description: `<p><span class="nao-points-tag">[Short Q10 · 5 points]</span> Mars orbits the Sun at an average distance of \\(2.28 \\times 10^{11}\\text{ m}\\) and has a radius of \\(3.39 \\times 10^6\\text{ m}\\). The Sun has a luminosity of \\(3.828 \\times 10^{26}\\text{ W}\\). How much solar energy falls on the surface of Mars each second? Ignore any effects of Mars' thin atmosphere.</p>`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 16px;">Concept: Inverse-square solar irradiance multiplied by the planet's cross-sectional disk area \\(\\pi R_{\\text{Mars}}^2\\).</p>
<img src="assets/img/figures/usaaao_nao/p10_usaaao_nao_2018_sol.svg" alt="USAAAO NAO 2018 Q10 — Solar Flux Shell &amp;amp; Power Intercepted by Mars" class="user-diagram" onclick="window.openImageModal(this)">
<p><strong>Step 1: Solar Flux at Mars' Orbital Distance</strong></p>
<p>At \\(d = 2.28 \\times 10^{11}\\text{ m}\\), the Sun's luminosity spreads uniformly over a sphere of area \\(4\\pi d^2\\):</p>
<p>$$ F_{\\text{Mars}} = \\frac{L_\\odot}{4\\pi d^2} = \\frac{3.828 \\times 10^{26}\\text{ W}}{4\\pi(2.28 \\times 10^{11}\\text{ m})^2} = 586.0\\text{ W/m}^2 $$</p>
<p><strong>Step 2: Total Power Falling on Mars</strong></p>
<p>Mars intercepts sunlight across a circular cross-section of area \\(A_{\\text{Mars}} = \\pi R_{\\text{Mars}}^2 = \\pi(3.39 \\times 10^6\\text{ m})^2 = 3.610 \\times 10^{13}\\text{ m}^2\\):</p>
<p>$$ P_{\\text{Mars}} = F_{\\text{Mars}}\\,A_{\\text{Mars}} = (586.0\\text{ W/m}^2)(3.610 \\times 10^{13}\\text{ m}^2) = \\mathbf{2.12 \\times 10^{16}\\text{ W}} \\quad (\\mathbf{2.12 \\times 10^{16}\\text{ J/s}}) $$</p>`
    },
    {
        uniqueId: "p11_usaaao_nao_2018",
        id: "P11",
        competition: "USAAAO",
        year: 2018,
        round: "NAO / Second Round",
        format: "free-response",
        module: "T10",
        moduleName: "Galactic Structure",
        difficultyClass: "medium",
        icon: "fire",
        difficultyText: "6.2 / 10.0",
        title: "Virialization Luminosity of a Collapsing Disk Galaxy (Short Q11)",
        description: `<p><span class="nao-points-tag">[Short Q11 · 5 points]</span> When a gravitationally bound system (such as a galaxy) forms, it transitions from a just-bound state (\\(E_{\\text{kin}} = |E_{\\text{pot}}|\\)) to a virialized state (\\(E_{\\text{kin}} = 0.5|E_{\\text{pot}}|\\)) and the excess binding energy has to be radiated away. Consider an idealized disk galaxy with an exactly flat rotation curve with a rotation speed of \\(v_{\\text{circ}} = 220\\text{ km/s}\\) (you can neglect the kinetic energy in random motions). Its density profile cuts off abruptly at a radius of \\(R_{\\max} = 50\\text{ kpc}\\). Assume that it took \\(500\\text{ million years}\\) for this galaxy to collapse to its present state. What was its mean luminosity (in units of solar luminosity) due to the release of the binding energy during that period?</p>`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 16px;">Concept: Virial theorem energy dissipation during galaxy formation (\\(E_{\\text{rad}} = |E_{\\text{final}}| = E_{\\text{kin,final}}\\)) and flat-rotation-curve enclosed mass \\(M = v_{\\text{circ}}^2 R_{\\max}/G\\).</p>
<img src="assets/img/figures/usaaao_nao/p11_usaaao_nao_2018_sol.svg" alt="USAAAO NAO 2018 Q11 — Virialization Energy Dissipation &amp;amp; Flat Rotation Curve" class="user-diagram" onclick="window.openImageModal(this)">
<p><strong>Step 1: Energy Radiated During Virialization</strong></p>
<p>In the initial just-bound state (\\(E_{\\text{kin}} = |E_{\\text{pot}}|\\)), the total mechanical energy is \\(E_i = E_{\\text{kin},i} + E_{\\text{pot},i} = 0\\). In the final virialized state (\\(E_{\\text{kin},f} = \\frac{1}{2}|E_{\\text{pot},f}|\\)), the total energy is:</p>
<p>$$ E_f = E_{\\text{kin},f} - 2E_{\\text{kin},f} = -E_{\\text{kin},f} $$</p>
<p>Thus the total binding energy radiated away equals the present-day kinetic energy of the galaxy: \\(E_{\\text{rad}} = E_i - E_f = E_{\\text{kin},f}\\).</p>
<p><strong>Step 2: Total Galaxy Mass and Kinetic Energy</strong></p>
<p>Approximating the gravitational potential at the outer cutoff \\(R_{\\max} = 50\\text{ kpc} = 1.5428 \\times 10^{21}\\text{ m}\\) spherically, circular orbital balance gives:</p>
<p>$$ \\frac{v_{\\text{circ}}^2}{R_{\\max}} = \\frac{G M}{R_{\\max}^2} \\implies M = \\frac{v_{\\text{circ}}^2 R_{\\max}}{G} $$</p>
<p>Substituting \\(v_{\\text{circ}} = 2.20 \\times 10^5\\text{ m/s}\\):</p>
<p>$$ M = \\frac{(2.20 \\times 10^5\\text{ m/s})^2 (1.5428 \\times 10^{21}\\text{ m})}{6.6743 \\times 10^{-11}\\text{ m}^3\\text{ kg}^{-1}\\text{ s}^{-2}} = 1.119 \\times 10^{42}\\text{ kg} = 5.63 \\times 10^{11}\\,M_\\odot $$</p>
<p>Since the rotation curve is flat everywhere (\\(v(r) = v_{\\text{circ}}\\) for all mass elements), the total rotational kinetic energy is simply:</p>
<p>$$ E_{\\text{kin},f} = \\frac{1}{2} M v_{\\text{circ}}^2 = \\frac{1}{2}(1.119 \\times 10^{42}\\text{ kg})(2.20 \\times 10^5\\text{ m/s})^2 = 2.708 \\times 10^{52}\\text{ J} \\quad (2.71 \\times 10^{59}\\text{ erg}) $$</p>
<p><strong>Step 3: Mean Radiated Luminosity</strong></p>
<p>Dividing by the collapse duration \\(t = 500\\text{ Myr} = 5.0 \\times 10^8 \\times 3.15576 \\times 10^7\\text{ s} = 1.5779 \\times 10^{16}\\text{ s}\\):</p>
<p>$$ \\bar{L} = \\frac{E_{\\text{rad}}}{t} = \\frac{2.708 \\times 10^{52}\\text{ J}}{1.5779 \\times 10^{16}\\text{ s}} = 1.716 \\times 10^{36}\\text{ W} = \\frac{1.716 \\times 10^{36}\\text{ W}}{3.828 \\times 10^{26}\\text{ W}/L_\\odot} \\approx \\mathbf{4.48 \\times 10^9\\,L_\\odot} $$</p>`
    },
    {
        uniqueId: "p12_usaaao_nao_2018",
        id: "P12",
        competition: "USAAAO",
        year: 2018,
        round: "NAO / Second Round",
        format: "free-response",
        module: "T9",
        moduleName: "Planetary Systems and Formation",
        difficultyClass: "hard",
        icon: "fire",
        difficultyText: "7.8 / 10.0",
        title: "WASP-14b: Transit Photometry, Mean Density & Eccentric Radial Velocity Curve (Long Q1)",
        description: `<p><span class="nao-points-tag">[Long Q1 · 15 points]</span> In 2008, while observing WASP-14, a main sequence star of mass \\(1.211\\,M_\\odot\\) and radius \\(1.306\\,R_\\odot\\), an exoplanet called WASP-14b was discovered via the transit method. Photometry as well as radial velocity data are shown in the figures below. Transits occur once every \\(2.243753\\text{ days}\\). The radial velocity of the center of mass of WASP-14 and its planet is \\(-4.99\\text{ km/s}\\). Fitting of the radial velocity curve indicates that the argument of periastron of the orbit of WASP-14b is \\(254.9^\\circ\\).</p>
<div style="text-align: center; margin: 16px 0;"><img src="assets/img/USAAAO_NAO_2018/P12_fig1_USAAAO_NAO_2018.jpeg" class="problem-diagram" onclick="window.openImageModal(this)" alt="Liverpool V+R band transit photometry light curve of WASP-14b showing a differential magnitude dip of 0.0102 mag"></div>
<div style="text-align: center; margin: 16px 0;"><img src="assets/img/USAAAO_NAO_2018/P12_fig2_USAAAO_NAO_2018.jpeg" class="problem-diagram" onclick="window.openImageModal(this)" alt="Radial velocity curve of WASP-14 showing maximum -4.02 km/s, center-of-mass velocity -4.99 km/s, and minimum -6.01 km/s"></div>
<p class="nao-subpart"><strong>(a) [5 pt]</strong> Determine the length of the semi-major axis of the orbit of WASP-14b.</p>
<p class="nao-subpart"><strong>(b) [5 pt]</strong> Determine the density of WASP-14b.</p>
<p class="nao-subpart"><strong>(c) [5 pt]</strong> Determine the eccentricity of the orbit of WASP-14b.</p>`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 16px;">Concept: Kepler's third law, Pogson magnitude-to-flux conversion for transit depth, Doppler reflex velocity mass determination, and exact analytical derivation of eccentric radial velocity asymmetry \\(v_r(\\theta) = K[e\\cos\\omega + \\cos(\\theta + \\omega)]\\).</p>
<img src="assets/img/figures/usaaao_nao/p12_usaaao_nao_2018_sol.svg" alt="USAAAO NAO 2018 Long Q1 — WASP-14b Orbit Orientation &amp;amp; Eccentric RV Fit" class="user-diagram" onclick="window.openImageModal(this)">
<p><strong>Part (a): Semi-Major Axis of WASP-14b</strong></p>
<p>Because \\(M_p \\ll M_*\\) and \\(a_* \\ll a_p\\), Kepler's third law reduces to \\(a_p^3 = \\frac{G M_*}{4\\pi^2} P^2\\). With \\(M_* = 1.211 \\times 1.9885 \\times 10^{30}\\text{ kg} = 2.4080 \\times 10^{30}\\text{ kg}\\) and \\(P = 2.243753 \\times 86{,}400\\text{ s} = 1.93860 \\times 10^5\\text{ s}\\):</p>
<p>$$ a_p = \\left(\\frac{(6.6743 \\times 10^{-11})(2.4080 \\times 10^{30})(1.93860 \\times 10^5)^2}{4\\pi^2}\\right)^{1/3} = \\mathbf{5.348 \\times 10^9\\text{ m}} = \\mathbf{0.03575\\text{ AU}} $$</p>
<p><strong>Part (b): Mean Density of WASP-14b</strong></p>
<p><em>1. Planet Mass from Radial Velocity:</em> Because WASP-14b transits, \\(i \\approx 90^\\circ\\) (\\(\\sin i \\approx 1\\)). From the radial velocity figure, the stellar radial velocity ranges from \\(v_{\\max} = -4.02\\text{ km/s}\\) to \\(v_{\\min} = -6.01\\text{ km/s}\\), giving semi-amplitude:</p>
<p>$$ K = \\frac{v_{\\max} - v_{\\min}}{2} = \\frac{-4.02 - (-6.01)}{2} = 0.995\\text{ km/s} = 995\\text{ m/s} $$</p>
<p>In the circular approximation (valid to \\(< 0.5\\%\\) since \\(\\sqrt{1 - e^2} = 0.9953\\)), the planet's orbital speed is \\(v_p = \\frac{2\\pi a_p}{P} = 1.7335 \\times 10^5\\text{ m/s}\\). By momentum conservation \\(M_p v_p = M_* K\\):</p>
<p>$$ M_p = \\frac{M_* K}{v_p} = \\frac{(2.4080 \\times 10^{30}\\text{ kg})(995\\text{ m/s})}{1.7335 \\times 10^5\\text{ m/s}} = 1.382 \\times 10^{28}\\text{ kg} \\quad (\\approx 7.28\\,M_J) $$</p>
<p><em>(Including the eccentricity factor \\(\\sqrt{1 - e^2}\\) from part (c) gives \\(M_p = 1.376 \\times 10^{28}\\text{ kg}\\).)</em></p>
<p><em>2. Planet Radius from Transit Photometry:</em> From the light curve, the differential magnitude increase at mid-transit is \\(\\Delta m = 0.0102\\text{ mag}\\). Converting via Pogson's equation \\(\\Delta m = -2.5\\log_{10}(F_{\\text{tr}}/F_0)\\):</p>
<p>$$ \\frac{\\Delta F}{F_0} = 1 - \\frac{F_{\\text{tr}}}{F_0} = 1 - 10^{-0.0102/2.5} = 0.00935 $$</p>
<p>Equating this fractional flux drop to \\((R_p / R_*)^2\\) with \\(R_* = 1.306 \\times 6.957 \\times 10^8\\text{ m} = 9.086 \\times 10^8\\text{ m}\\):</p>
<p>$$ R_p = R_*\\sqrt{0.00935} = 8.786 \\times 10^7\\text{ m} \\quad (\\approx 1.23\\,R_J) $$</p>
<p><em>3. Mean Density:</em></p>
<p>$$ \\rho_p = \\frac{3 M_p}{4\\pi R_p^3} = \\frac{3(1.382 \\times 10^{28}\\text{ kg})}{4\\pi(8.786 \\times 10^7\\text{ m})^3} \\approx \\mathbf{4.87 \\times 10^3\\text{ kg/m}^3} \\quad (\\text{with } \\sqrt{1-e^2}:\\; \\mathbf{4.84 \\times 10^3\\text{ kg/m}^3}) $$</p>
<p><em>(WASP-14b is an unusually massive, dense hot Jupiter — nearly as dense as rocky Earth!)</em></p>
<p><strong>Part (c): Eccentricity of the Orbit</strong></p>
<p>For an edge-on orbit (\\(i = 90^\\circ\\)), let \\(\\theta\\) be the true anomaly and \\(\\omega\\) the argument of periastron measured from the ascending node in the plane of the sky. The line-of-sight coordinate of the star relative to the barycenter is \\(z = r\\sin(\\theta + \\omega)\\), so its radial velocity relative to the systemic velocity \\(v_{\\text{cm}}\\) is:</p>
<p>$$ \\dot{z} = \\dot{r}\\sin(\\theta + \\omega) + r\\dot{\\theta}\\cos(\\theta + \\omega) $$</p>
<p>Differentiating the conic orbit equation \\(r = \\frac{a(1 - e^2)}{1 + e\\cos\\theta}\\) gives \\(\\dot{r} = \\frac{a(1 - e^2)}{(1 + e\\cos\\theta)^2}(e\\sin\\theta)\\dot{\\theta} = r\\dot{\\theta}\\frac{e\\sin\\theta}{1 + e\\cos\\theta}\\). Using Kepler's second law \\(\\frac{1}{2}r^2\\dot{\\theta} = \\frac{\\pi a^2\\sqrt{1 - e^2}}{P}\\), we substitute \\(r\\dot{\\theta} = \\frac{2\\pi a(1 + e\\cos\\theta)}{P\\sqrt{1 - e^2}}\\):</p>
<p>$$ \\dot{z} = \\frac{2\\pi a}{P\\sqrt{1 - e^2}}\\Big[e\\sin\\theta\\sin(\\theta + \\omega) + (1 + e\\cos\\theta)\\cos(\\theta + \\omega)\\Big] $$</p>
<p>Applying the cosine angle-difference identity \\(\\cos\\theta\\cos(\\theta + \\omega) + \\sin\\theta\\sin(\\theta + \\omega) = \\cos\\omega\\), this collapses cleanly to:</p>
<p>$$ \\dot{z}(\\theta) = K\\big[e\\cos\\omega + \\cos(\\theta + \\omega)\\big], \\qquad K = \\frac{2\\pi a}{P\\sqrt{1 - e^2}} $$</p>
<p>Because \\(\\cos(\\theta + \\omega)\\) varies between \\(+1\\) and \\(-1\\), the extrema relative to the center-of-mass velocity \\(v_{\\text{cm}} = -4.99\\text{ km/s}\\) are:</p>
<p>$$ \\dot{z}_{\\max} = K(e\\cos\\omega + 1) = (-4.02) - (-4.99) = +0.97\\text{ km/s} $$
$$ \\dot{z}_{\\min} = K(e\\cos\\omega - 1) = (-6.01) - (-4.99) = -1.02\\text{ km/s} $$</p>
<p>Adding and subtracting these two equations yields \\(\\dot{z}_{\\max} + \\dot{z}_{\\min} = 2Ke\\cos\\omega\\) and \\(\\dot{z}_{\\max} - \\dot{z}_{\\min} = 2K\\), so:</p>
<p>$$ e = \\frac{\\dot{z}_{\\max} + \\dot{z}_{\\min}}{\\cos\\omega\\,(\\dot{z}_{\\max} - \\dot{z}_{\\min})} = \\frac{0.97 + (-1.02)}{\\cos(254.9^\\circ)\\,[0.97 - (-1.02)]} = \\frac{-0.05}{(-0.26050)(1.99)} = \\mathbf{0.0964} $$</p>`
    },
    {
        uniqueId: "p13_usaaao_nao_2018",
        id: "P13",
        competition: "USAAAO",
        year: 2018,
        round: "NAO / Second Round",
        format: "free-response",
        module: "T1",
        moduleName: "Positional Astronomy and Celestial Mechanics",
        difficultyClass: "medium",
        icon: "fire",
        difficultyText: "6.6 / 10.0",
        title: "Sualocin & Rotanev: 3D Interstellar Geometry & Flux Comparison (Long Q2)",
        description: `<p><span class="nao-points-tag">[Long Q2 · 15 points]</span> The star Sualocin (\\(\\text{RA}: 20^{\\text{h}}\\,39.6^{\\text{m}}\\), \\(\\text{Dec}: +15^\\circ\\,54.7'\\), absolute magnitude: \\(-0.4\\)) is about \\(78\\text{ pc}\\) away from our Solar System, and the star Rotanev (\\(\\text{RA}: 20^{\\text{h}}\\,37.5^{\\text{m}}\\), \\(\\text{Dec}: +14^\\circ\\,35.7'\\), absolute magnitude: \\(1.6\\)) is about \\(31\\text{ pc}\\) away. An alien astronomer is on a planet with Earth's mass and radius orbiting Rotanev. The planet has a uniform albedo of \\(0.3\\).</p>
<p class="nao-subpart"><strong>(a) [4 pt]</strong> What is the angular distance between Sualocin and Rotanev?</p>
<p class="nao-subpart"><strong>(b) [3 pt]</strong> What is the distance between these stars in parsecs?</p>
<p class="nao-subpart"><strong>(c) [3 pt]</strong> On the alien's planet, what is the angular separation in the sky between Sualocin and our Sun?</p>
<p class="nao-subpart"><strong>(d) [5 pt]</strong> How much greater is the flux received by the planet from Sualocin than that received from our Sun?</p>
<img src="assets/img/figures/usaaao_nao/p13_usaaao_nao_2018_desc.svg" alt="USAAAO NAO 2018 Long Q2 — Sun, Rotanev &amp;amp; Sualocin 3D Setup" class="user-diagram" onclick="window.openImageModal(this)">`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 16px;">Concept: Spherical law of cosines for angular separation on the sky, planar law of cosines for 3D interstellar triangles, and inverse-square flux ratios from absolute magnitudes. (Note: The official 2018 NAO solution PDF omitted the written solution for Long Q2; derived here from first principles and independently verified.)</p>
<img src="assets/img/figures/usaaao_nao/p13_usaaao_nao_2018_sol.svg" alt="USAAAO NAO 2018 Long Q2 — Sualocin &amp;amp; Rotanev 3D Triangle &amp;amp; Sky Chart" class="user-diagram" onclick="window.openImageModal(this)">
<p><strong>Part (a): Angular Distance Between Sualocin and Rotanev (as Seen from Earth)</strong></p>
<p>Convert both equatorial positions to decimal degrees:</p>
<ul>
<li><strong>Sualocin (1):</strong> \\(\\alpha_1 = (20 + 39.6/60) \\times 15^\\circ = 309.900^\\circ\\), \\(\\delta_1 = 15 + 54.7/60 = 15.9117^\\circ\\).</li>
<li><strong>Rotanev (2):</strong> \\(\\alpha_2 = (20 + 37.5/60) \\times 15^\\circ = 309.375^\\circ\\), \\(\\delta_2 = 14 + 35.7/60 = 14.5950^\\circ\\).</li>
</ul>
<p>Thus \\(\\Delta\\alpha = \\alpha_1 - \\alpha_2 = 0.5250^\\circ\\). By the spherical law of cosines:</p>
<p>$$ \\cos\\theta = \\sin\\delta_1\\sin\\delta_2 + \\cos\\delta_1\\cos\\delta_2\\cos\\Delta\\alpha $$</p>
<p>$$ \\cos\\theta = (0.274154)(0.251984) + (0.961686)(0.967731)(0.999958) = 0.069082 + 0.930614 = 0.9996966 $$</p>
<p>$$ \\theta = \\arccos(0.9996966) = \\mathbf{1.411^\\circ} \\quad (\\mathbf{1^\\circ\\,24.6'} \\text{ or } \\mathbf{84.6'}) $$</p>
<p><em>(Small-angle check: \\(\\theta \\approx \\sqrt{(\\Delta\\delta)^2 + (\\Delta\\alpha\\cos\\bar{\\delta})^2} = \\sqrt{(1.3167^\\circ)^2 + (0.5250^\\circ \\cos 15.25^\\circ)^2} = 1.411^\\circ\\), exact to 4 digits.)</em></p>
<p><strong>Part (b): 3D Physical Distance Between Sualocin and Rotanev</strong></p>
<p>Consider the triangle formed by the Sun (\\(O\\)), Sualocin (\\(S\\), at \\(d_1 = 78\\text{ pc}\\)), and Rotanev (\\(R\\), at \\(d_2 = 31\\text{ pc}\\)) with included angle \\(\\theta = 1.4107^\\circ\\). Applying the planar law of cosines:</p>
<p>$$ d_{12} = \\sqrt{d_1^2 + d_2^2 - 2 d_1 d_2 \\cos\\theta} = \\sqrt{78^2 + 31^2 - 2(78)(31)(0.9996966)} = \\sqrt{2210.47} = \\mathbf{47.02\\text{ pc}} \\quad (\\approx \\mathbf{47.0\\text{ pc}}) $$</p>
<p><strong>Part (c): Angular Separation Between Sualocin and the Sun as Seen from Rotanev</strong></p>
<p>Since the alien's planet orbits Rotanev at a negligible distance compared to tens of parsecs, the angle \\(\\gamma\\) between the Sun and Sualocin on the alien's sky is the interior angle \\(\\angle O R S\\) of triangle \\(ORS\\). By the law of cosines:</p>
<p>$$ \\cos\\gamma = \\frac{d_2^2 + d_{12}^2 - d_1^2}{2\\,d_2\\,d_{12}} = \\frac{31^2 + 47.016^2 - 78^2}{2(31)(47.016)} = \\frac{961 + 2210.47 - 6084}{2914.97} = -0.999163 $$</p>
<p>$$ \\gamma = \\arccos(-0.999163) = \\mathbf{177.66^\\circ} \\quad (\\mathbf{177^\\circ\\,40'}) $$</p>
<p><em>(Physically, because Rotanev lies almost directly along the line of sight between the Sun and Sualocin, the Sun and Sualocin appear nearly diametrically opposite in Rotanev's sky!)</em></p>
<p><strong>Part (d): Flux Ratio at Rotanev (Sualocin vs. the Sun)</strong></p>
<p>The flux received from any star of luminosity \\(L\\) at distance \\(d\\) is \\(F = \\frac{L}{4\\pi d^2}\\), and luminosities are related to absolute magnitudes by \\(\\frac{L_1}{L_\\odot} = 10^{(M_\\odot - M_1)/2.5}\\). Therefore, on the planet orbiting Rotanev (at distance \\(d_{12} = 47.02\\text{ pc}\\) from Sualocin and \\(d_2 = 31\\text{ pc}\\) from the Sun):</p>
<p>$$ \\frac{F_{\\text{Sualocin}}}{F_\\odot} = \\frac{L_1}{L_\\odot}\\left(\\frac{d_2}{d_{12}}\\right)^2 = 10^{(M_\\odot - M_1)/2.5} \\left(\\frac{31\\text{ pc}}{47.02\\text{ pc}}\\right)^2 $$</p>
<p>Using the Sun's standard visual absolute magnitude \\(M_{V,\\odot} = 4.83\\) (giving \\(L_1 / L_\\odot = 10^{(4.83 - (-0.4))/2.5} = 10^{2.092} = 123.6\\)):</p>
<p>$$ \\frac{F_{\\text{Sualocin}}}{F_\\odot} = (123.6)(0.6593)^2 = (123.6)(0.4347) \\approx \\mathbf{53.7} $$</p>
<p><em>(Using the bolometric absolute magnitude \\(M_{\\text{bol},\\odot} = 4.74\\) gives \\(L_1 / L_\\odot = 113.8\\) and \\(F_{\\text{Sualocin}} / F_\\odot \\approx \\mathbf{49.5}\\); note that the planet's mass, radius, and albedo cancel identically in the incident flux ratio.)</em></p>`
    },
    {
        uniqueId: "p14_usaaao_nao_2018",
        id: "P14",
        competition: "USAAAO",
        year: 2018,
        round: "NAO / Second Round",
        format: "free-response",
        module: "T12",
        moduleName: "Cosmology and the Structure of the Universe",
        difficultyClass: "hard",
        icon: "fire",
        difficultyText: "7.2 / 10.0",
        title: "Cosmic Nucleosynthesis Energy Budget: Fusing All H & He into Iron (Long Q3)",
        description: `<p><span class="nao-points-tag">[Long Q3 · 15 points]</span> Suppose that at some time in the very recent past all the hydrogen and helium (baryon density \\(\\rho_b = 4.2 \\times 10^{-31}\\text{ g/cm}^3\\), about \\(75\\%\\) hydrogen (\\(=1\\) baryon) by mass and \\(25\\%\\) helium (\\(=4\\) baryons) by mass) in the universe had been instantly fused into iron in stars, and the released energy thermalized into blackbody radiation. (Note that the binding energy per nucleon of \\({}^{56}_{26}\\text{Fe}\\) is \\(8.8\\text{ MeV}\\) and that of \\({}^4_2\\text{He}\\) is \\(7.1\\text{ MeV}\\).)</p>
<p class="nao-subpart"><strong>(a) [5 pt]</strong> Calculate the current temperature of this blackbody radiation.</p>
<p class="nao-subpart"><strong>(b) [5 pt]</strong> At what wavelength would the blackbody spectrum peak, and what region of the electromagnetic spectrum would this be?</p>
<p class="nao-subpart"><strong>(c) [5 pt]</strong> The mean bolometric luminosity per unit volume emitted by stars in the universe today is about \\(3 \\times 10^8\\,L_\\odot/\\text{Mpc}^3\\). How long would it take stars at this rate to fuse all the hydrogen and helium in the universe? Compare to the present age of the universe.</p>`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 16px;">Concept: Nuclear binding energy density of cosmic baryons (\\(75\\%\\) H + \\(25\\%\\) He fused to \\({}^{56}\\text{Fe}\\)), blackbody radiation energy density \\(u = aT^4\\), Wien's displacement law, and cosmic stellar fuel depletion timescale.</p>
<img src="assets/img/figures/usaaao_nao/p14_usaaao_nao_2018_sol.svg" alt="USAAAO NAO 2018 Long Q3 — Nuclear Binding Energy Curve &amp;amp; Cosmic Fuel Budget" class="user-diagram" onclick="window.openImageModal(this)">
<p><strong>Part (a): Thermalized Blackbody Temperature</strong></p>
<p>Convert the baryon mass density to SI: \\(\\rho_b = 4.2 \\times 10^{-31}\\text{ g/cm}^3 = 4.2 \\times 10^{-28}\\text{ kg/m}^3\\). Consider the net energy released per nucleon fused into \\({}^{56}_{26}\\text{Fe}\\) (\\(B/A = 8.8\\text{ MeV}\\)):</p>
<ul>
<li><strong>From Hydrogen (\\(56\\,{}^1\\text{H} \\to {}^{56}\\text{Fe}\\)):</strong> \\({}^1\\text{H}\\) has zero nuclear binding energy, so each proton releases \\(8.8\\text{ MeV}\\) (\\(56 \\times 8.8 = 492.8\\text{ MeV}\\) per Fe nucleus).</li>
<li><strong>From Helium (\\(14\\,{}^4\\text{He} \\to {}^{56}\\text{Fe}\\)):</strong> Each nucleon already has \\(7.1\\text{ MeV}\\) of binding energy, so each nucleon releases \\(8.8 - 7.1 = 1.7\\text{ MeV}\\) (\\(56 \\times 1.7 = 95.2\\text{ MeV}\\) per Fe nucleus).</li>
</ul>
<p>With \\(n_{\\text{H}} = \\frac{0.75\\rho_b}{m_p}\\) and \\(n_{\\text{He}} = \\frac{0.25\\rho_b}{4 m_p}\\) (so the number density of nucleons in helium is \\(4 n_{\\text{He}} = \\frac{0.25\\rho_b}{m_p}\\)), the total energy density released is:</p>
<p>$$ u = \\frac{\\rho_b}{m_p}\\big[0.75(8.8\\text{ MeV}) + 0.25(1.7\\text{ MeV})\\big] = \\frac{4.2 \\times 10^{-28}\\text{ kg/m}^3}{1.6726 \\times 10^{-27}\\text{ kg}}(7.025\\text{ MeV}) $$</p>
<p>$$ u = (0.2511\\text{ m}^{-3})(7.025 \\times 10^6 \\times 1.6022 \\times 10^{-19}\\text{ J}) = 2.826 \\times 10^{-13}\\text{ J/m}^3 $$</p>
<p>Equating this to the blackbody radiation energy density \\(u = a T^4\\), where \\(a = \\frac{4\\sigma}{c} = 7.5657 \\times 10^{-16}\\text{ J m}^{-3}\\text{ K}^{-4}\\):</p>
<p>$$ T = \\left(\\frac{u}{a}\\right)^{1/4} = \\left(\\frac{2.826 \\times 10^{-13}}{7.5657 \\times 10^{-16}}\\right)^{1/4} = (373.55)^{1/4} = \\mathbf{4.40\\text{ K}} $$</p>
<p><strong>Part (b): Peak Wavelength and Spectral Region</strong></p>
<p>By Wien's displacement law (\\(b = 2.898 \\times 10^{-3}\\text{ m K}\\)):</p>
<p>$$ \\lambda_{\\text{peak}} = \\frac{b}{T} = \\frac{2.898 \\times 10^{-3}\\text{ m K}}{4.396\\text{ K}} = 6.59 \\times 10^{-4}\\text{ m} = \\mathbf{0.0659\\text{ cm}} \\quad (\\mathbf{0.659\\text{ mm}}) $$</p>
<p>This falls in the <strong>microwave</strong> (submillimeter / far-infrared boundary) region of the electromagnetic spectrum.</p>
<p><strong>Part (c): Cosmic Stellar Fusion Timescale</strong></p>
<p>Convert the stellar luminosity density \\(\\mathcal{L}\\) to SI units (\\(1\\text{ Mpc} = 3.0857 \\times 10^{22}\\text{ m}\\), \\(L_\\odot = 3.828 \\times 10^{26}\\text{ W}\\)):</p>
<p>$$ \\mathcal{L} = \\frac{3 \\times 10^8 \\times 3.828 \\times 10^{26}\\text{ W}}{(3.0857 \\times 10^{22}\\text{ m})^3} = 3.909 \\times 10^{-33}\\text{ W/m}^3 $$</p>
<p>The time needed for stars at their current luminosity rate to fuse all cosmic H and He into iron is:</p>
<p>$$ t = \\frac{u}{\\mathcal{L}} = \\frac{2.826 \\times 10^{-13}\\text{ J/m}^3}{3.909 \\times 10^{-33}\\text{ W/m}^3} = \\mathbf{7.23 \\times 10^{19}\\text{ s}} \\approx \\mathbf{2290\\text{ Gyr}} \\quad (\\text{official key: } \\mathbf{7.11 \\times 10^{19}\\text{ s} \\approx 2250\\text{ Gyr}}) $$</p>
<p>This is roughly <strong>\\(165\\) times longer</strong> than the present age of the universe (\\(t_0 \\approx 13.8\\text{ Gyr}\\)), confirming that stars have so far fused only a tiny fraction of the universe's primordial hydrogen and helium!</p>`
    }
];
