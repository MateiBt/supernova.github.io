// js/data/usaaao_nao_2017.js
// Complete 2017 USAAAO National Astronomy Olympiad (NAO / Second Round)
// 9 Free-Response Problems: Short (P1–P3, 5 pts each), Medium (P4–P6, 10 pts each), Long (P7–P9, 15 pts each) — 90 points total.

export const usaaao_nao_2017 = [
    {
        uniqueId: "p1_usaaao_nao_2017",
        id: "P1",
        competition: "USAAAO",
        year: 2017,
        round: "NAO / Second Round",
        format: "free-response",
        module: "T8",
        moduleName: "Stellar Remnants and General Relativity",
        difficultyClass: "medium",
        icon: "fire",
        difficultyText: "5.6 / 10.0",
        title: "Central Pressure of a Constant-Density Neutron Star (Short Q1)",
        description: `<p><span class="nao-points-tag">[Short Q1 · 5 points]</span> Estimate to order of magnitude the pressure, in \\(\\text{Pa}\\), at the center of a neutron star with a mass of \\(2\\,M_\\odot\\) and a density of \\(5.00 \\times 10^{17}\\text{ kg/m}^3\\). Assume that the neutron star is in hydrostatic equilibrium and that its density is constant with radius.</p>`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 16px;">Concept: Integrating the stellar hydrostatic equilibrium equation for an incompressible (uniform-density) sphere.</p>
<img src="assets/img/figures/usaaao_nao/p1_usaaao_nao_2017_sol.svg" alt="USAAAO NAO 2017 Q1 — Constant-Density Neutron Star Pressure Profile" class="user-diagram" onclick="window.openImageModal(this)">
<p><strong>Step 1: Radius of the Uniform-Density Neutron Star</strong></p>
<p>With \\(M = 2\\,M_\\odot = 3.977 \\times 10^{30}\\text{ kg}\\) and constant density \\(\\rho = 5.00 \\times 10^{17}\\text{ kg/m}^3\\):</p>
<p>$$ R = \\left(\\frac{3M}{4\\pi\\rho}\\right)^{1/3} = \\left(\\frac{3(3.977 \\times 10^{30})}{4\\pi(5.00 \\times 10^{17})}\\right)^{1/3} = 1.238 \\times 10^4\\text{ m} = 12.38\\text{ km} $$</p>
<p><strong>Step 2: Exact Integration of Hydrostatic Equilibrium</strong></p>
<p>At radius \\(r\\), the enclosed mass is \\(m(r) = \\frac{4}{3}\\pi r^3 \\rho\\). Substituting into the hydrostatic equilibrium equation:</p>
<p>$$ \\frac{dP}{dr} = -\\frac{G m(r)\\rho}{r^2} = -\\frac{4\\pi}{3}G\\rho^2 r $$</p>
<p>Integrating from the center (\\(r = 0, P = P_c\\)) to the surface (\\(r = R, P = 0\\)):</p>
<p>$$ \\int_{P_c}^{0} dP = -\\frac{4\\pi}{3}G\\rho^2 \\int_0^R r\\,dr \\implies P_c = \\frac{2\\pi}{3}G\\rho^2 R^2 = \\frac{3 G M^2}{8\\pi R^4} $$</p>
<p>Substituting the numerical values:</p>
<p>$$ P_c = \\frac{2\\pi}{3}(6.6743 \\times 10^{-11})(5.00 \\times 10^{17})^2(1.238 \\times 10^4)^2 = \\mathbf{5.36 \\times 10^{33}\\text{ Pa}} \\quad (\\text{official key: } \\mathbf{5.38 \\times 10^{33}\\text{ Pa}}) $$</p>
<p><em>(Order-of-magnitude check: dimensional analysis gives \\(P_c \\sim G\\rho^2 R^2 \\approx 2.56 \\times 10^{33}\\text{ Pa}\\) or \\(\\rho GM/R \\approx 1.07 \\times 10^{34}\\text{ Pa}\\), all on the order of \\(\\sim 10^{33}\\text{–}10^{34}\\text{ Pa}\\).)</em></p>`
    },
    {
        uniqueId: "p2_usaaao_nao_2017",
        id: "P2",
        competition: "USAAAO",
        year: 2017,
        round: "NAO / Second Round",
        format: "free-response",
        module: "T9",
        moduleName: "Planetary Systems and Formation",
        difficultyClass: "medium",
        icon: "fire",
        difficultyText: "5.2 / 10.0",
        title: "Solar Spin vs. Jupiter's Orbital Angular Momentum (Short Q2)",
        description: `<p><span class="nao-points-tag">[Short Q2 · 5 points]</span> The current angular momentum of objects in our Solar System tells us about its formation. Given that the rotation rate of the Sun is \\(\\Omega = 2.9 \\times 10^{-6}\\text{ s}^{-1}\\), calculate its rotational angular momentum in \\(\\text{kg m}^2\\text{ s}^{-1}\\). Similarly, given that the mass of Jupiter is \\(1.90 \\times 10^{27}\\text{ kg}\\) and its semi-major axis is \\(5.2\\text{ AU}\\), calculate its orbital angular momentum in \\(\\text{kg m}^2\\text{ s}^{-1}\\). Which is larger? What does that tell us about the formation process of the Sun and our Solar System?</p>`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 16px;">Concept: Comparing rigid-body rotational angular momentum of the Sun to Keplerian orbital angular momentum of Jupiter — the classic Solar System angular momentum problem.</p>
<img src="assets/img/figures/usaaao_nao/p2_usaaao_nao_2017_sol.svg" alt="USAAAO NAO 2017 Q2 — Solar System Mass vs. Angular Momentum Paradox" class="user-diagram" onclick="window.openImageModal(this)">
<p><strong>Step 1: Rotational Angular Momentum of the Sun</strong></p>
<p>Modeling the Sun as a uniform-density sphere (\\(I = \\frac{2}{5}M_\\odot R_\\odot^2\\)) with \\(M_\\odot = 1.9885 \\times 10^{30}\\text{ kg}\\), \\(R_\\odot = 6.957 \\times 10^8\\text{ m}\\), and \\(\\Omega = 2.9 \\times 10^{-6}\\text{ s}^{-1}\\):</p>
<p>$$ L_\\odot = \\frac{2}{5}M_\\odot R_\\odot^2 \\Omega = \\frac{2}{5}(1.9885 \\times 10^{30})(6.957 \\times 10^8)^2(2.9 \\times 10^{-6}) = \\mathbf{1.12 \\times 10^{42}\\text{ kg m}^2\\text{ s}^{-1}} $$</p>
<p><em>(Note: Accounting for the Sun's strong central density concentration, \\(I \\approx 0.07\\,M_\\odot R_\\odot^2\\), reduces \\(L_\\odot\\) even further to \\(\\approx 1.9 \\times 10^{41}\\text{ kg m}^2\\text{ s}^{-1}\\).)</em></p>
<p><strong>Step 2: Orbital Angular Momentum of Jupiter</strong></p>
<p>Approximating Jupiter's orbit as circular (\\(e = 0.049 \\implies \\sqrt{1 - e^2} = 0.9988\\)) at \\(a = 5.2\\text{ AU} = 7.779 \\times 10^{11}\\text{ m}\\):</p>
<p>$$ L_{\\text{Jup}} = M_{\\text{Jup}} a v = M_{\\text{Jup}}\\sqrt{G M_\\odot a} = (1.90 \\times 10^{27})\\sqrt{(6.6743 \\times 10^{-11})(1.9885 \\times 10^{30})(7.779 \\times 10^{11})} = \\mathbf{1.93 \\times 10^{43}\\text{ kg m}^2\\text{ s}^{-1}} $$</p>
<p><strong>Step 3: Comparison &amp; Implication for Solar System Formation</strong></p>
<p><strong>Jupiter's orbital angular momentum is larger</strong> by a factor of \\(\\sim 17\\) (and by nearly \\(100\\times\\) when using the Sun's true centrally condensed moment of inertia), even though the Sun contains \\(99.86\\%\\) of the Solar System's mass! This demonstrates that during the collapse of the protosolar nebula, <strong>angular momentum was transported efficiently outward</strong> from the central protostar into the surrounding protoplanetary disk (via magnetic braking, disk viscosity, and magnetized stellar winds), leaving most of the system's angular momentum locked in planetary orbits rather than solar spin.</p>`
    },
    {
        uniqueId: "p3_usaaao_nao_2017",
        id: "P3",
        competition: "USAAAO",
        year: 2017,
        round: "NAO / Second Round",
        format: "free-response",
        module: "T11",
        moduleName: "Galactic Evolution and Active Galactic Nuclei",
        difficultyClass: "medium",
        icon: "fire",
        difficultyText: "5.6 / 10.0",
        title: "Relativistic Quasar Jet Arrival Time Delay (Short Q3)",
        description: `<p><span class="nao-points-tag">[Short Q3 · 5 points]</span> A jet was emitted from quasar A towards the Earth, with velocity \\(v\\) (see Figure 1). After \\(\\tau\\) hours, the jet arrived at point B. Let us set time \\(t_A\\) as the time when the light emitted from A arrived at the Earth, and set time \\(t_B\\) as the time when the light emitted from B arrived at the Earth. What is the time difference \\(\\Delta t = t_B - t_A\\)?</p>
<div style="text-align: center; margin: 16px 0;"><img src="assets/img/USAAAO_NAO_2017/P3_fig1_USAAAO_NAO_2017.jpeg" class="problem-diagram" onclick="window.openImageModal(this)" alt="Quasar jet traveling from point A to point B at angle theta relative to the line of sight to Earth"></div>`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 16px;">Concept: Light-travel-time foreshortening along the line of sight — the kinematic origin of apparent superluminal motion in AGN jets.</p>
<img src="assets/img/figures/usaaao_nao/p3_usaaao_nao_2017_sol.svg" alt="USAAAO NAO 2017 Q3 — Quasar Jet Light-Travel Delay &amp;amp; Superluminal Motion" class="user-diagram" onclick="window.openImageModal(this)">
<p><strong>Step 1: Light-Path Difference Between Emission at A and B</strong></p>
<p>Let \\(D\\) be the distance from point \\(A\\) to Earth. Because the quasar is at cosmological distance (\\(D \\gg v\\tau\\)), the lines of sight from \\(A\\) and \\(B\\) to Earth are parallel. During time \\(\\tau\\), the jet knot moves a distance \\(AB = v\\tau\\) at angle \\(\\theta\\) to the line of sight, bringing point \\(B\\) closer to Earth by a distance:</p>
<p>$$ \\Delta d = v\\tau\\cos\\theta $$</p>
<p>Drop a perpendicular from \\(B\\) to the line of sight from \\(A\\) at point \\(C\\); photons from \\(B\\) and \\(C\\) travel equal distances (\\(D - v\\tau\\cos\\theta\\)) to Earth.</p>
<p><strong>Step 2: Arrival Times \\(t_A\\) and \\(t_B\\)</strong></p>
<p>Let the jet launch from \\(A\\) at \\(t = 0\\). Then:</p>
<ul>
<li>Light emitted from \\(A\\) at \\(t = 0\\) reaches Earth at \\(t_A = \\frac{D}{c}\\).</li>
<li>Light emitted from \\(B\\) at \\(t = \\tau\\) travels distance \\(D - v\\tau\\cos\\theta\\), reaching Earth at:
$$ t_B = \\tau + \\frac{D - v\\tau\\cos\\theta}{c} $$</li>
</ul>
<p><strong>Step 3: Observed Time Interval \\(\\Delta t\\)</strong></p>
<p>Subtracting \\(t_A\\) from \\(t_B\\):</p>
<p>$$ \\Delta t = t_B - t_A = \\tau - \\frac{v\\tau\\cos\\theta}{c} = \\mathbf{\\tau\\left(1 - \\frac{v}{c}\\cos\\theta\\right)} = \\mathbf{\\frac{c - v\\cos\\theta}{c}\\,\\tau} $$</p>
<p><em>(When \\(v \\to c\\) and \\(\\theta\\) is small, \\(\\Delta t \\ll \\tau\\), causing the projected transverse speed \\(v_{\\text{app}} = \\frac{v\\tau\\sin\\theta}{\\Delta t} = \\frac{v\\sin\\theta}{1 - (v/c)\\cos\\theta}\\) to exceed \\(c\\) — apparent superluminal motion!)</em></p>`
    },
    {
        uniqueId: "p4_usaaao_nao_2017",
        id: "P4",
        competition: "USAAAO",
        year: 2017,
        round: "NAO / Second Round",
        format: "free-response",
        module: "T12",
        moduleName: "Cosmology and the Structure of the Universe",
        difficultyClass: "medium",
        icon: "fire",
        difficultyText: "6.4 / 10.0",
        title: "Cosmological Redshift in a Piecewise-Expanding Universe (Medium Q4)",
        description: `<p><span class="nao-points-tag">[Medium Q4 · 10 points]</span> Let us think about a hypothetical universe where matter is uniformly distributed and the universe looks the same regardless of the direction one is looking at. \\(15\\) billion years ago, the expansion of the universe started. After \\(3\\) billion years from the initial point of the expansion, the expansion suddenly stopped. After \\(7\\) billion years from the sudden halt of the expansion, suddenly the size of the universe doubles and afterwards the size of the universe remained constant until now. We observe from Earth two stellar objects: A and B. A is \\(3\\) billion light years away and B is \\(10\\) billion light years away. Determine the redshift \\(z\\) of each object.</p>
<img src="assets/img/figures/usaaao_nao/p4_usaaao_nao_2017_desc.svg" alt="USAAAO NAO 2017 Q4 — Piecewise Cosmic Expansion Timeline" class="user-diagram" onclick="window.openImageModal(this)">`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 16px;">Concept: Cosmological redshift depends solely on the ratio of the cosmic scale factor at observation to its value at photon emission, \\(1 + z = a(t_{\\text{obs}}) / a(t_{\\text{emit}})\\).</p>
<img src="assets/img/figures/usaaao_nao/p4_usaaao_nao_2017_sol.svg" alt="USAAAO NAO 2017 Q4 — Photon Flight Across Doubling Step (z_A=0, z_B=1)" class="user-diagram" onclick="window.openImageModal(this)">
<p><strong>Step 1: Reconstruct the Scale Factor History \\(a(t)\\)</strong></p>
<p>Measuring cosmic time \\(t\\) from the beginning of expansion (\\(t = 0\\)), the present epoch is \\(t_0 = 15\\text{ Gyr}\\):</p>
<ul>
<li>\\(0 \\le t \\le 3\\text{ Gyr}\\): Universe expands until reaching scale factor \\(a_1\\) at \\(t = 3\\text{ Gyr}\\).</li>
<li>\\(3\\text{ Gyr} \\le t < 10\\text{ Gyr}\\) (for \\(7\\text{ Gyr}\\)): Expansion is halted; scale factor stays constant at \\(a(t) = a_1\\).</li>
<li>\\(t = 10\\text{ Gyr}\\) (i.e., \\(5\\text{ Gyr}\\) ago): The size of the universe instantaneously doubles from \\(a_1\\) to \\(a_0 = 2a_1\\).</li>
<li>\\(10\\text{ Gyr} < t \\le 15\\text{ Gyr}\\) (the last \\(5\\text{ Gyr}\\)): Scale factor remains constant at \\(a(t) = a_0 = 2a_1\\).</li>
</ul>
<p><strong>Step 2: Redshift of Object A (\\(3\\text{ Gly}\\) away)</strong></p>
<p>Since the universe has been completely static over the past \\(5\\text{ Gyr}\\), light from object A at \\(3\\text{ billion light years}\\) was emitted \\(3\\text{ Gyr}\\) ago (at \\(t_{\\text{emit},A} = 12\\text{ Gyr}\\)), well <em>after</em> the sudden doubling at \\(t = 10\\text{ Gyr}\\). During the photon's entire flight, \\(a(t) = a_0\\) remained constant, so its wavelength experienced zero stretching:</p>
<p>$$ 1 + z_A = \\frac{a(t_0)}{a(t_{\\text{emit},A})} = \\frac{a_0}{a_0} = 1 \\implies \\mathbf{z_A = 0} $$</p>
<p><strong>Step 3: Redshift of Object B (\\(10\\text{ Gly}\\) away)</strong></p>
<p>Whether "10 billion light years away" is interpreted as lookback time (\\(t_{\\text{emit},B} = 15 - 10 = 5\\text{ Gyr}\\), as in the official key) or present proper distance (in the last \\(5\\text{ Gyr}\\) the photon covered \\(5\\text{ Gly}\\), and the remaining \\(5\\text{ Gly}\\) had pre-doubling proper length \\(2.5\\text{ Gly}\\), giving emission at \\(t_{\\text{emit},B} = 10 - 2.5 = 7.5\\text{ Gyr}\\)), in <em>both</em> cases the photon from B was emitted strictly within the static plateau \\(3\\text{ Gyr} < t < 10\\text{ Gyr}\\), where \\(a(t_{\\text{emit},B}) = a_1\\).</p>
<p>While in flight at \\(t = 10\\text{ Gyr}\\), the sudden doubling of the universe doubles the photon's wavelength (halving its energy \\(E = hc/\\lambda\\)). Therefore:</p>
<p>$$ 1 + z_B = \\frac{\\lambda_{\\text{obs}}}{\\lambda_{\\text{emit}}} = \\frac{a(t_0)}{a(t_{\\text{emit},B})} = \\frac{2a_1}{a_1} = 2 \\implies \\mathbf{z_B = 1} $$</p>`
    },
    {
        uniqueId: "p5_usaaao_nao_2017",
        id: "P5",
        competition: "USAAAO",
        year: 2017,
        round: "NAO / Second Round",
        format: "free-response",
        module: "T5",
        moduleName: "Stellar Structure and Atmospheres",
        difficultyClass: "medium",
        icon: "fire",
        difficultyText: "6.0 / 10.0",
        title: "Eddington Luminosity & Astrophysical Source Matching (Medium Q5)",
        description: `<p><span class="nao-points-tag">[Medium Q5 · 10 points]</span> The Eddington luminosity (or Eddington limit) is the maximum luminosity that an astrophysical object can achieve when there is a balance between the force of radiation acting outward and the gravitational force acting inward.</p>
<p class="nao-subpart"><strong>(a)</strong> Consider a spherical cloud of ionized hydrogen with mass \\(m\\) and opacity \\(\\kappa\\). Taking the opacity to be \\(\\kappa = \\sigma_T / m_p\\), where \\(\\sigma_T\\) is the Thomson cross-section for electrons, and considering that the cloud is at a distance \\(R\\) from a source with luminosity \\(L\\) and mass \\(M\\), what is the correct expression for the Eddington luminosity? Express your answer in terms of the mass \\(M\\), opacity \\(\\kappa\\), and any universal constants you might need.</p>
<p class="nao-subpart"><strong>(b)</strong> Consider (A) an AGB star (e.g. Mira), (B) the Sun, and (C) a Gamma-ray burst (GRB). The three objects have rough luminosities (in units of Eddington luminosity): (i) \\(L \\sim 3 \\times 10^{-5}\\,L_{\\text{Edd}}\\), (ii) \\(L \\sim 0.2\\,L_{\\text{Edd}}\\), (iii) \\(L \\sim 10^{12}\\,L_{\\text{Edd}}\\) (not necessarily in order). Match each luminosity (i through iii) to the corresponding astrophysical object (A through C) and justify your answer.</p>`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 16px;">Concept: Balancing outward Thomson electron-scattering radiation pressure against inward Newtonian gravity (\\(L_{\\text{Edd}} = 4\\pi G M c / \\kappa\\)) and comparing sub-Eddington hydrostatic stars against super-Eddington relativistic explosions.</p>
<img src="assets/img/figures/usaaao_nao/p5_usaaao_nao_2017_sol.svg" alt="USAAAO NAO 2017 Q5 — Eddington Limit Force Balance &amp;amp; Source Matching" class="user-diagram" onclick="window.openImageModal(this)">
<p><strong>Part (a): Derivation of the Eddington Luminosity</strong></p>
<p>Consider a cloud of ionized hydrogen of mass \\(m\\) at distance \\(R\\) from the central mass \\(M\\). The cloud contains \\(N = m / m_p\\) proton–electron pairs (tightly coupled electrostatically). The inward gravitational force on the cloud is:</p>
<p>$$ F_{\\text{grav}} = \\frac{G M m}{R^2} $$</p>
<p>At distance \\(R\\), the radiative energy flux is \\(F(R) = \\frac{L}{4\\pi R^2}\\), carrying momentum flux \\(\\frac{F(R)}{c} = \\frac{L}{4\\pi R^2 c}\\). Each free electron intercepts photons with effective Thomson cross-section \\(\\sigma_T\\), so the total outward radiation force on the \\(N = m/m_p\\) electrons is:</p>
<p>$$ F_{\\text{rad}} = N\\,\\sigma_T\\,\\frac{L}{4\\pi R^2 c} = \\frac{m\\sigma_T}{m_p}\\,\\frac{L}{4\\pi R^2 c} = \\frac{m\\kappa L}{4\\pi R^2 c} $$</p>
<p>Setting \\(F_{\\text{rad}} = F_{\\text{grav}}\\) (notice both \\(m\\) and \\(R^2\\) cancel identically!):</p>
<p>$$ \\frac{m\\kappa L_{\\text{Edd}}}{4\\pi R^2 c} = \\frac{G M m}{R^2} \\implies \\mathbf{L_{\\text{Edd}} = \\frac{4\\pi G M c}{\\kappa}} = \\frac{4\\pi G M m_p c}{\\sigma_T} $$</p>
<p><em>(Numerically, for pure ionized hydrogen, \\(L_{\\text{Edd}} \\approx 3.2 \\times 10^4\\,(M/M_\\odot)\\,L_\\odot\\).)</em></p>
<p><strong>Part (b): Matching Luminosities to Astrophysical Objects</strong></p>
<ul>
<li><strong>(i) \\(L \\sim 3 \\times 10^{-5}\\,L_{\\text{Edd}}\\) &rarr; (B) The Sun:</strong> With \\(M = 1\\,M_\\odot\\), \\(L_{\\text{Edd},\\odot} \\approx 3.2 \\times 10^4\\,L_\\odot\\), so \\(L_\\odot / L_{\\text{Edd},\\odot} \\approx 3.1 \\times 10^{-5}\\). Gravity overwhelmingly dominates radiation pressure, allowing the Sun to remain hydrostatically stable for \\(10\\text{ Gyr}\\).</li>
<li><strong>(ii) \\(L \\sim 0.2\\,L_{\\text{Edd}}\\) &rarr; (A) An AGB star (e.g., Mira):</strong> Evolved asymptotic giant branch stars have \\(M \\sim 1\\text{–}3\\,M_\\odot\\) and huge luminosities \\(L \\sim 5000\\text{–}10{,}000\\,L_\\odot\\), placing them at a significant fraction (\\(\\sim 0.1\\text{–}0.3\\)) of the Eddington limit — still sub-Eddington overall, yet close enough that radiation pressure on dust drives strong stellar winds.</li>
<li><strong>(iii) \\(L \\sim 10^{12}\\,L_{\\text{Edd}}\\) &rarr; (C) A Gamma-Ray Burst (GRB):</strong> GRBs are the most luminous electromagnetic transients in the universe (isotropic-equivalent luminosities \\(L \\sim 10^{51}\\text{–}10^{53}\\text{ erg/s}\\) from stellar-mass progenitors with \\(L_{\\text{Edd}} \\sim 10^{39}\\text{ erg/s}\\)). They are not in hydrostatic equilibrium — radiation pressure overwhelms gravity by \\(\\sim 12\\) orders of magnitude, driving ultra-relativistic beamed jets.</li>
</ul>`
    },
    {
        uniqueId: "p6_usaaao_nao_2017",
        id: "P6",
        competition: "USAAAO",
        year: 2017,
        round: "NAO / Second Round",
        format: "free-response",
        module: "T1",
        moduleName: "Positional Astronomy and Celestial Mechanics",
        difficultyClass: "medium",
        icon: "fire",
        difficultyText: "6.2 / 10.0",
        title: "Equatorial-to-Horizontal Coordinate Transformation (Medium Q6)",
        description: `<p><span class="nao-points-tag">[Medium Q6 · 10 points]</span> You are observing a star with declination \\(\\delta = 42^\\circ\\,21'\\text{ N}\\) and hour angle \\(H = 8^{\\text{h}}\\,16^{\\text{m}}\\,42^{\\text{s}}\\). If you are in a place with latitude \\(\\phi = 60^\\circ\\text{ N}\\), compute the star's azimuth angle (\\(A\\)) and its height (altitude) above the horizon (\\(h\\)) at the moment of observation.</p>
<img src="assets/img/figures/usaaao_nao/p6_usaaao_nao_2017_desc.svg" alt="USAAAO NAO 2017 Q6 — Equatorial-to-Horizontal Transform Setup (φ = 60° N)" class="user-diagram" onclick="window.openImageModal(this)">`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 16px;">Concept: Solving the astronomical navigational spherical triangle (Pole \\(P\\), Zenith \\(Z\\), Star \\(X\\)) via the spherical law of cosines.</p>
<img src="assets/img/figures/usaaao_nao/p6_usaaao_nao_2017_sol.svg" alt="USAAAO NAO 2017 Q6 — Exact Navigational Triangle △PZX" class="user-diagram" onclick="window.openImageModal(this)">
<p><strong>Step 1: Convert Given Angles to Decimal Degrees</strong></p>
<ul>
<li>Latitude: \\(\\phi = 60.000^\\circ \\implies PZ = 90^\\circ - \\phi = 30.000^\\circ\\).</li>
<li>Declination: \\(\\delta = 42^\\circ + \\frac{21}{60}^\\circ = 42.350^\\circ \\implies PX = 90^\\circ - \\delta = 47.650^\\circ\\).</li>
<li>Hour angle: \\(H = \\left(8 + \\frac{16}{60} + \\frac{42}{3600}\\right) \\times 15^\\circ = 124.175^\\circ = 124^\\circ\\,10.5'\\).</li>
</ul>
<p><strong>Step 2: Compute Altitude \\(h\\)</strong></p>
<p>Applying the spherical law of cosines to side \\(ZX = 90^\\circ - h\\) in triangle \\(\\triangle PZX\\):</p>
<p>$$ \\sin h = \\cos(ZX) = \\sin\\phi\\sin\\delta + \\cos\\phi\\cos\\delta\\cos H $$</p>
<p>$$ \\sin h = \\sin(60^\\circ)\\sin(42.350^\\circ) + \\cos(60^\\circ)\\cos(42.350^\\circ)\\cos(124.175^\\circ) $$</p>
<p>$$ \\sin h = (0.866025)(0.673658) + (0.500000)(0.739043)(-0.561722) = 0.583405 - 0.207568 = 0.375837 $$</p>
<p>Therefore the zenith distance is \\(ZX = 67.924^\\circ\\), and the altitude above the horizon is:</p>
<p>$$ h = \\arcsin(0.375837) = \\mathbf{22.08^\\circ} \\quad (\\mathbf{22^\\circ\\,4.6'}) $$</p>
<p><strong>Step 3: Compute Azimuth \\(A\\)</strong></p>
<p>Because \\(0^\\circ < H = 124.175^\\circ < 180^\\circ\\), the star lies <strong>west of the meridian</strong>. Applying the spherical law of cosines to side \\(PX = 90^\\circ - \\delta\\) using the standard North-clockwise azimuth \\(A_N\\) (where \\(\\angle PZX = 360^\\circ - A_N\\)):</p>
<p>$$ \\cos(360^\\circ - A_N) = \\cos A_N = \\frac{\\sin\\delta - \\sin\\phi\\sin h}{\\cos\\phi\\cos h} = \\frac{0.673658 - (0.866025)(0.375837)}{(0.500000)(0.926686)} = \\frac{0.348173}{0.463343} = +0.751437 $$</p>
<p>Taking the western quadrant (\\(180^\\circ < A_N < 360^\\circ\\)):</p>
<ul>
<li><strong>Standard IAU convention (clockwise from North, \\(N = 0^\\circ, E = 90^\\circ, S = 180^\\circ, W = 270^\\circ\\)):</strong>
$$ \\angle PZX = \\arccos(0.751437) = 41.285^\\circ \\implies \\mathbf{A_N = 360^\\circ - 41.285^\\circ = 318.72^\\circ} \\quad (\\mathbf{318^\\circ\\,43'}) $$</li>
<li><strong>Karttunen convention (clockwise from South, used in the official 2017 solution key):</strong>
$$ A_S = 180^\\circ - 41.285^\\circ = \\mathbf{138.72^\\circ} \\quad (\\mathbf{138^\\circ\\,43'}) $$
<em>(Note: The official solution obtains \\(\\cos A_S = -0.75134\\) from intermediate rounding and writes \\(138.37^\\circ\\) due to a minor transcription typo for \\(\\arccos(-0.75134) = 138.71^\\circ\\).)</em></li>
</ul>`
    },
    {
        uniqueId: "p7_usaaao_nao_2017",
        id: "P7",
        competition: "USAAAO",
        year: 2017,
        round: "NAO / Second Round",
        format: "free-response",
        module: "T9",
        moduleName: "Planetary Systems and Formation",
        difficultyClass: "hard",
        icon: "fire",
        difficultyText: "7.4 / 10.0",
        title: "Protoplanetary Disk Alpha-Viscosity & Viscous Dispersal Timescale (Long Q7)",
        description: `<p><span class="nao-points-tag">[Long Q7 · 15 points]</span> The exact source of viscosity for accretion disks is unknown, so astrophysicists often use a parameterization for the viscosity such that the viscosity (\\(\\nu\\)) is \\(\\nu = \\alpha c_s^2 \\Omega^{-1}\\), where \\(\\alpha\\) is a free parameter, \\(c_s\\) the disk sound speed, and \\(\\Omega\\) the disk rotation rate.</p>
<p class="nao-subpart"><strong>(a)</strong> For protoplanetary disks around Sun-like stars, it is thought that the temperature profile follows the power-law \\(T \\sim 100\\text{ K}\\,(R / 1\\text{ AU})^{-1/2}\\). Using this, derive an expression for how the disk viscosity depends on \\(\\alpha\\), disk temperature, disk radius, and stellar mass. Note that the sound speed is \\(\\sqrt{P/\\rho}\\), and one can write the ideal gas law \\(P = \\frac{k_B}{\\mu m_p}\\rho T\\), where \\(k_B\\) is Boltzmann's constant, \\(\\mu\\) is the mean molecular weight, and \\(m_p\\) is the mass of the proton. What interesting property does this solution have?</p>
<p class="nao-subpart"><strong>(b)</strong> The evolution timescale of a disk can be approximated by the viscous diffusion timescale, \\(\\tau_{\\text{diff}} \\sim R^2 / \\nu\\). Assuming that \\(\\alpha = 10^{-3}\\) and \\(\\mu = 2\\), what is the diffusion timescale (in years) at both \\(1\\text{ AU}\\) and \\(100\\text{ AU}\\) for a disk around a Sun-like star?</p>
<p class="nao-subpart"><strong>(c)</strong> How does your answer from part (b) compare with typical protoplanetary disk lifetimes? What does this imply about protoplanetary disk dispersal?</p>
<img src="assets/img/figures/usaaao_nao/p7_usaaao_nao_2017_desc.svg" alt="USAAAO NAO 2017 Q7 — Flared Protoplanetary Disk α-Viscosity Setup" class="user-diagram" onclick="window.openImageModal(this)">`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 16px;">Concept: Shakura–Sunyaev \\(\\alpha\\)-disk viscosity prescription, Keplerian orbital frequency \\(\\Omega = \\sqrt{GM/R^3}\\), linear scaling \\(\\nu \\propto R\\) for passively irradiated disks (\\(T \\propto R^{-1/2}\\)), and photoevaporation/disk-wind dispersal of outer disks.</p>
<img src="assets/img/figures/usaaao_nao/p7_usaaao_nao_2017_sol.svg" alt="USAAAO NAO 2017 Q7 — Viscous Dispersal Timescale τ_{diff}(R) ∝ R" class="user-diagram" onclick="window.openImageModal(this)">
<p><strong>Part (a): Disk Viscosity Profile \\(\\nu(R)\\)</strong></p>
<p>From the isothermal sound speed \\(c_s^2 = \\frac{P}{\\rho} = \\frac{k_B T}{\\mu m_p}\\) and the Keplerian angular frequency \\(\\Omega = \\sqrt{\\frac{GM}{R^3}}\\):</p>
<p>$$ \\nu = \\alpha c_s^2 \\Omega^{-1} = \\alpha \\left(\\frac{k_B T}{\\mu m_p}\\right) \\sqrt{\\frac{R^3}{GM}} $$</p>
<p>Now substitute the temperature power law \\(T(R) = T_0\\left(\\frac{R}{R_0}\\right)^{-1/2}\\) with \\(T_0 = 100\\text{ K}\\) and \\(R_0 = 1\\text{ AU} = 1.496 \\times 10^{11}\\text{ m}\\):</p>
<p>$$ \\nu(R) = \\frac{\\alpha k_B T_0 \\sqrt{R_0}}{\\mu m_p \\sqrt{GM}}\\,R^{3/2}\\,R^{-1/2} = \\mathbf{\\left(\\frac{\\alpha k_B T_0 \\sqrt{1\\text{ AU}}}{\\mu m_p \\sqrt{GM}}\\right) R} $$</p>
<p><strong>Interesting property:</strong> The radial powers \\(R^{3/2}\\) (from \\(\\Omega^{-1}\\)) and \\(R^{-1/2}\\) (from \\(T(R)\\)) combine so that the kinematic viscosity is <strong>strictly linear in radius</strong> (\\(\\nu \\propto R\\)) — which also makes the viscous timescale \\(\\tau_{\\text{diff}} = R^2/\\nu \\propto R\\) linear in radius!</p>
<p><strong>Part (b): Viscous Diffusion Timescales at \\(1\\text{ AU}\\) and \\(100\\text{ AU}\\)</strong></p>
<p>Substituting \\(\\nu(R)\\) into \\(\\tau_{\\text{diff}} = R^2/\\nu\\):</p>
<p>$$ \\tau_{\\text{diff}}(R) = \\frac{R^2}{\\nu(R)} = \\frac{\\mu m_p \\sqrt{GM}}{\\alpha k_B T_0 \\sqrt{1\\text{ AU}}}\\,R $$</p>
<p>Evaluating at \\(R = 1\\text{ AU} = 1.496 \\times 10^{11}\\text{ m}\\) with \\(\\alpha = 10^{-3}\\), \\(\\mu = 2\\), \\(m_p = 1.6726 \\times 10^{-27}\\text{ kg}\\), \\(k_B = 1.3806 \\times 10^{-23}\\text{ J/K}\\), \\(G = 6.6743 \\times 10^{-11}\\text{ m}^3\\text{ kg}^{-1}\\text{ s}^{-2}\\), and \\(M = M_\\odot = 1.9885 \\times 10^{30}\\text{ kg}\\):</p>
<p>$$ \\nu(1\\text{ AU}) = \\frac{(10^{-3})(1.3806 \\times 10^{-23})(100)}{(2)(1.6726 \\times 10^{-27})} \\sqrt{\\frac{(1.496 \\times 10^{11})^3}{(6.6743 \\times 10^{-11})(1.9885 \\times 10^{30})}} = 2.073 \\times 10^9\\text{ m}^2/\\text{s} $$</p>
<p>$$ \\tau_{\\text{diff}}(1\\text{ AU}) = \\frac{(1.496 \\times 10^{11}\\text{ m})^2}{2.073 \\times 10^9\\text{ m}^2/\\text{s}} = 1.080 \\times 10^{13}\\text{ s} \\approx \\mathbf{3.42 \\times 10^5\\text{ yr}} \\quad (\\text{official key: } \\mathbf{344{,}000\\text{ yr}}) $$</p>
<p>Since \\(\\tau_{\\text{diff}} \\propto R\\), at \\(R = 100\\text{ AU}\\) the diffusion timescale is exactly \\(100\\times\\) longer:</p>
<p>$$ \\tau_{\\text{diff}}(100\\text{ AU}) = 100 \\times 3.42 \\times 10^5\\text{ yr} \\approx \\mathbf{3.42 \\times 10^7\\text{ yr}} \\quad (\\mathbf{34\\text{ Myr}}) $$</p>
<p><strong>Part (c): Comparison to Observed Disk Lifetimes &amp; Dispersal Mechanism</strong></p>
<p>Observed protoplanetary disk lifetimes are typically only \\(\\mathbf{1\\text{–}10\\text{ Myr}}\\). Comparing this with part (b):</p>
<ul>
<li>In the <strong>inner disk</strong> (\\(\\sim 1\\text{ AU}\\)), \\(\\tau_{\\text{diff}} \\approx 0.34\\text{ Myr} \\ll 1\\text{–}10\\text{ Myr}\\), so viscous accretion efficiently drains the inner disk onto the central star.</li>
<li>In the <strong>outer disk</strong> (\\(\\sim 100\\text{ AU}\\)), \\(\\tau_{\\text{diff}} \\approx 34\\text{ Myr} \\gg 1\\text{–}10\\text{ Myr}\\), so viscous evolution alone is far too slow to clear the outer disk within observed lifetimes.</li>
</ul>
<p>This implies that an <strong>additional rapid dispersal mechanism</strong> — such as <strong>photoevaporation</strong> (by UV/X-ray radiation from the central star or nearby massive stars) and/or <strong>magnetized disk winds</strong> — must actively remove gas from the outer regions of protoplanetary disks.</p>`
    },
    {
        uniqueId: "p8_usaaao_nao_2017",
        id: "P8",
        competition: "USAAAO",
        year: 2017,
        round: "NAO / Second Round",
        format: "free-response",
        module: "T1",
        moduleName: "Positional Astronomy and Celestial Mechanics",
        difficultyClass: "hard",
        icon: "fire",
        difficultyText: "7.8 / 10.0",
        title: "Mass-Transfer Gas Stream Apsides in a Neutron Star Binary (Long Q8)",
        description: `<p><span class="nao-points-tag">[Long Q8 · 15 points]</span> Many of the stars in our Universe are in binary systems. A particular type of binary star consists of a regular star with mass \\(m_0\\) and radius \\(R\\) and a neutron star with a much higher mass \\(M\\) (but far more compact, therefore the scale difference in Figure 2). The two stars move around their common center of mass.</p>
<p>Assume that the neutron star is much more massive than the regular star (\\(M \\gg m_0\\)) such that the regular star is rotating around the neutron star on a circular orbit with radius \\(r_0\\) and speed \\(v\\). The regular star starts to lose gas (with mass \\(\\Delta m\\)) towards the neutron star with a relative velocity \\(v_0\\) directed radially toward the neutron star with respect to the regular star (see Figure 2).</p>
<div style="text-align: center; margin: 16px 0;"><img src="assets/img/USAAAO_NAO_2017/P8_fig1_USAAAO_NAO_2017.jpeg" class="problem-diagram" onclick="window.openImageModal(this)" alt="Regular star m0 in circular orbit of radius r0 and tangential velocity v around neutron star M, ejecting gas blob Delta m radially inward at speed v0"></div>
<p class="nao-subpart"><strong>(a)</strong> Approximating that the neutron star dominates the gravitational potential of the binary system and neglecting any changes in the orbit of the regular star, determine the minimum distance \\(r_{\\min}\\) that the gas will reach with respect to the neutron star.</p>
<p class="nao-subpart"><strong>(b)</strong> Find the maximum distance \\(r_{\\max}\\) of the gas with respect to the neutron star.</p>`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 16px;">Concept: Keplerian orbital mechanics under a radial velocity impulse — conservation of angular momentum and energy (equivalently, semi-latus rectum \\(p = r_0\\) and eccentricity \\(e = v_0/v\\)).</p>
<img src="assets/img/figures/usaaao_nao/p8_usaaao_nao_2017_sol.svg" alt="USAAAO NAO 2017 Q8 — Gas Stream Orbit Under Radial Ejection Impulse" class="user-diagram" onclick="window.openImageModal(this)">
<p><strong>Step 1: Initial Velocity, Angular Momentum &amp; Energy of the Gas Blob</strong></p>
<p>Since the regular star is on a circular orbit of radius \\(r_0\\) around the much more massive neutron star \\(M\\), its tangential orbital speed is \\(v = \\sqrt{\\frac{GM}{r_0}}\\). The gas blob is ejected radially inward with speed \\(v_0\\) perpendicular to \\(\\vec{v}\\), so in the neutron star's inertial frame its initial speed \\(u\\) satisfies:</p>
<p>$$ u^2 = v^2 + v_0^2 = \\frac{GM}{r_0} + v_0^2 $$</p>
<p>Because the radial kick \\(\\vec{v}_0\\) passes directly through the neutron star, it contributes zero torque and zero change to the specific angular momentum \\(h\\):</p>
<p>$$ h = r_0 v = \\sqrt{G M r_0} $$</p>
<p>Meanwhile, the specific orbital energy of the gas blob is:</p>
<p>$$ \\varepsilon = \\frac{1}{2}u^2 - \\frac{GM}{r_0} = \\frac{1}{2}\\left(\\frac{GM}{r_0} + v_0^2\\right) - \\frac{GM}{r_0} = -\\frac{GM}{2 r_0} + \\frac{1}{2}v_0^2 $$</p>
<p><strong>Step 2: Solving for the Apsidal Distances \\(r_{\\min}\\) and \\(r_{\\max}\\)</strong></p>
<p>At both pericenter (\\(r_{\\min}\\)) and apocenter (\\(r_{\\max}\\)), the velocity is purely tangential, so \\(v_{\\text{ap}} = h/r\\). Substituting into energy conservation \\(\\frac{h^2}{2r^2} - \\frac{GM}{r} = \\varepsilon\\) yields a quadratic equation in \\(1/r\\):</p>
<p>$$ \\frac{GM r_0}{2 r^2} - \\frac{GM}{r} = -\\frac{GM}{2 r_0} + \\frac{1}{2}v_0^2 $$</p>
<p>Multiply by \\(\\frac{2 r_0}{GM}\\) and complete the square in \\(\\left(\\frac{r_0}{r} - 1\\right)\\):</p>
<p>$$ \\left(\\frac{r_0}{r}\\right)^2 - 2\\left(\\frac{r_0}{r}\\right) + 1 = \\frac{v_0^2 r_0}{GM} \\implies \\left(\\frac{r_0}{r} - 1\\right)^2 = \\frac{v_0^2 r_0}{GM} $$</p>
<p>Taking the square root gives the two apsidal roots immediately:</p>
<p>$$ \\frac{r_0}{r} = 1 \\pm v_0\\sqrt{\\frac{r_0}{GM}} $$</p>
<p><em>(Orbital-elements verification: The semi-latus rectum is \\(p = \\frac{h^2}{GM} = r_0\\) and the eccentricity is \\(e = \\sqrt{1 + \\frac{2\\varepsilon h^2}{(GM)^2}} = v_0\\sqrt{\\frac{r_0}{GM}} = \\frac{v_0}{v}\\), so the conic equation \\(r = \\frac{p}{1 + e\\cos\\theta}\\) directly yields \\(r_{\\min} = \\frac{r_0}{1 + e}\\) and \\(r_{\\max} = \\frac{r_0}{1 - e}\\)!)</em></p>
<p><strong>Part (a): Minimum Distance \\(r_{\\min}\\)</strong></p>
<p>Taking the positive sign (pericenter, valid for any \\(v_0 > 0\\)):</p>
<p>$$ \\mathbf{r_{\\min} = \\frac{r_0}{1 + v_0\\sqrt{\\dfrac{r_0}{GM}}}} = r_0\\,\\frac{GM - v_0\\sqrt{GM r_0}}{GM - v_0^2 r_0} $$</p>
<p><strong>Part (b): Maximum Distance \\(r_{\\max}\\)</strong></p>
<p>Taking the negative sign (apocenter), provided the gas remains gravitationally bound (\\(\\varepsilon < 0 \\iff v_0 < \\sqrt{GM/r_0}\\)):</p>
<p>$$ \\mathbf{r_{\\max} = \\frac{r_0}{1 - v_0\\sqrt{\\dfrac{r_0}{GM}}}} = r_0\\,\\frac{GM + v_0\\sqrt{GM r_0}}{GM - v_0^2 r_0} $$</p>
<p><em>(Note: If \\(v_0 \\ge \\sqrt{GM/r_0}\\), then \\(\\varepsilon \\ge 0\\) and the orbit becomes parabolic/hyperbolic, so the gas escapes to infinity and \\(r_{\\max} \\to \\infty\\).)</em></p>`
    },
    {
        uniqueId: "p9_usaaao_nao_2017",
        id: "P9",
        competition: "USAAAO",
        year: 2017,
        round: "NAO / Second Round",
        format: "free-response",
        module: "T10",
        moduleName: "Galactic Structure",
        difficultyClass: "hard",
        icon: "fire",
        difficultyText: "8.0 / 10.0",
        title: "21-cm Hydrogen Line, Milky Way Rotation Curve & Kinematic Distance Ambiguity (Long Q9)",
        description: `<p><span class="nao-points-tag">[Long Q9 · 15 points]</span> The Milky Way is virtually optically thin to \\(21\\text{ cm}\\) radiation, which makes this wavelength band a good tool to study Galactic structure. Spectroscopy is used to measure the velocity distribution of clouds along a line of sight in the Galaxy. In this problem, you can assume all motions are circular about the center of the Galaxy. Assume the galactic longitude, \\(l\\), takes values between \\(0^\\circ\\) and \\(90^\\circ\\).</p>
<p class="nao-subpart"><strong>(i)</strong> In a couple of sentences (2–3), explain what is the physical mechanism that causes the emission of the \\(21.11\\text{ cm}\\) photons.</p>
<p class="nao-subpart"><strong>(ii)</strong> Explain how spectroscopy can be used to determine the radial velocity along the line of sight (1–2 sentences).</p>
<p class="nao-subpart"><strong>(iii)</strong> Match the clouds A, B, C from Figure 3 to the X, Y, Z peaks in Figure 4.</p>
<div style="text-align: center; margin: 16px 0;"><img src="assets/img/USAAAO_NAO_2017/P9_fig1_USAAAO_NAO_2017.jpeg" class="problem-diagram" onclick="window.openImageModal(this)" alt="Line of sight across the Milky Way disk passing through neutral hydrogen clouds C, B, and A toward the Solar System"></div>
<div style="text-align: center; margin: 16px 0;"><img src="assets/img/USAAAO_NAO_2017/P9_fig2_USAAAO_NAO_2017.jpeg" class="problem-diagram" onclick="window.openImageModal(this)" alt="21-cm spectrum showing three emission peaks X (at 21.11 cm), Y (stronger, redshifted), and Z (weaker, more redshifted)"></div>
<p class="nao-subpart"><strong>(iv)</strong> Describe the procedure and show the calculations by which you can determine the galactic rotation curve. By "galactic rotation curve" we mean the rotational speed of the Galaxy \\(V(R)\\) as a function of the distance from its center, \\(R\\). You can consider your known variables to be \\(V_{r,\\max}\\) (the maximum radial velocity along the line of sight), \\(R_0\\) (distance from the Sun to the center of the Galaxy), \\(V_0\\) (the orbital velocity of the Sun around the Galactic center), and \\(l\\) (the galactic longitude).</p>
<p class="nao-subpart"><strong>(v)</strong> From here on, you can consider that we know the galactic rotation curve \\(V(R)\\) from previous studies of \\(21\\text{ cm}\\) radiation. A new study now looks at a dense molecular cloud and studies its \\({}^{13}\\text{CO}\\) emission. Stars are expected to form in molecular clouds of spiral galaxies, and as a result, molecular clouds can be used to trace the spiral structure of the Milky Way. Measuring the rotation curve was key to understanding the gas distribution in the Galaxy, since it was then possible to relate the spectroscopically observed radial velocity of a cloud to its galactocentric radius and distance. For a given cloud with galactic longitude \\(l\\) and radial velocity \\(V_r\\), there is a unique solution for its galactocentric radius \\(R\\). Find \\(R\\) as a function of \\(R_0\\) (the galactocentric radius of the Sun), \\(V_0\\) (the orbital velocity of the Sun around the Galactic center), \\(V(R)\\) (the rotation curve), and \\(V_r\\) (the radial velocity of the cloud). You can consider \\(V(R)\\) is known in this case even though \\(R\\) is not known, coming from studies of the galactic rotation curve that have determined the speed of the cloud at other points. Use Figure 5 for reference.</p>
<p class="nao-subpart"><strong>(vi)</strong> Find the solution of the distance to the cloud \\(d\\) as a function of the galactocentric radius of the cloud \\(R\\), galactic longitude \\(l\\), and galactocentric radius of the Sun \\(R_0\\).</p>
<div style="text-align: center; margin: 16px 0;"><img src="assets/img/USAAAO_NAO_2017/P9_fig3_USAAAO_NAO_2017.jpeg" class="problem-diagram" onclick="window.openImageModal(this)" alt="Galactic kinematics diagram showing Sun at R0, line of sight at longitude l, Near and Far kinematic distances at galactocentric radius R, and the Tangent point"></div>`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 16px;">Concept: Hyperfine spin-flip emission of neutral H I, Doppler line profiling, tangent-point method for inner-Galaxy rotation curves, and the near/far kinematic distance ambiguity.</p>
<p><strong>Part (i): Physical Origin of the \\(21.11\\text{ cm}\\) Hydrogen Line</strong></p>
<p>The \\(21.11\\text{ cm}\\) line (\\(\\nu = 1420.4\\text{ MHz}\\)) arises from the <strong>hyperfine spin-flip transition</strong> in the ground electronic state (\\(1s\\)) of neutral atomic hydrogen (\\(\\text{H I}\\)). Due to the magnetic dipole–dipole interaction between the proton spin and electron spin, the configuration with <em>parallel</em> spins has a slightly higher energy (\\(\\Delta E = 5.87 \\times 10^{-6}\\text{ eV}\\)) than the state with <em>antiparallel</em> spins. When the electron spontaneously flips from parallel to antiparallel (a forbidden magnetic-dipole transition with a \\(\\sim 11\\text{ Myr}\\) mean lifetime, constantly repopulated by collisions in interstellar gas), it emits a photon at \\(\\lambda = hc/\\Delta E = 21.106\\text{ cm}\\).</p>
<p><strong>Part (ii): Determining Radial Velocity via Spectroscopy</strong></p>
<p>Because differential Galactic rotation moves each cloud at a different line-of-sight velocity \\(V_r\\) relative to the Solar System, the observed wavelength \\(\\lambda_{\\text{obs}}\\) of its \\(21.11\\text{ cm}\\) (or \\({}^{13}\\text{CO}\\)) spectral line is Doppler shifted from its known rest wavelength \\(\\lambda_0\\). Measuring \\(\\Delta\\lambda = \\lambda_{\\text{obs}} - \\lambda_0\\) yields the line-of-sight radial velocity via the non-relativistic Doppler formula \\(V_r = c\\frac{\\lambda_{\\text{obs}} - \\lambda_0}{\\lambda_0}\\).</p>
<p><strong>Part (iii): Matching Clouds A, B, C to Spectral Peaks X, Y, Z</strong></p>
<ul>
<li><strong>\\(X = \\text{Cloud A}\\):</strong> Cloud A lies on the same circular orbit (\\(R = R_0\\)) as the Solar System, so its angular velocity equals \\(\\Omega_0\\) and its radial velocity relative to us is \\(V_r = 0\\). Thus it emits right at the unshifted rest wavelength \\(21.11\\text{ cm}\\) (peak X).</li>
<li><strong>\\(Y = \\text{Cloud C}\\):</strong> Cloud C lies at a smaller galactocentric radius (\\(R_C < R_0\\)) so its angular speed \\(\\Omega(R_C) > \\Omega_0\\) produces a positive (receding) radial velocity — redshifting the line to \\(\\lambda > 21.11\\text{ cm}\\). Moreover, Cloud C is by far the largest and closest of the three clouds, producing the strongest emission peak (Y).</li>
<li><strong>\\(Z = \\text{Cloud B}\\):</strong> Cloud B lies closer to the tangent point (smaller galactocentric radius \\(R_B < R_C\\)) so it has an even larger positive radial velocity (largest redshift, farthest right), and its smaller angular/mass extent produces the weaker peak (Z).</li>
</ul>
<p><strong>Part (iv): Deriving the Galactic Rotation Curve \\(V(R)\\) (Tangent-Point Method)</strong></p>
<div style="text-align: center; margin: 16px 0;"><img src="assets/img/USAAAO_NAO_2017/P9_fig4_USAAAO_NAO_2017.jpeg" class="problem-diagram" onclick="window.openImageModal(this)" alt="Geometric triangle between Galactic center C, Sun O, cloud S, and tangent point T showing angles l, alpha, and distances R0, R, d"></div>
<p>From the geometry in Figure 6 (Sun at \\(O\\), Galactic center at \\(C\\), cloud at \\(S\\), tangent point at \\(T\\)), let \\(\\alpha\\) be the angle between the cloud's circular orbital velocity vector \\(\\vec{V}(R)\\) and the line of sight \\(OS\\). Projecting both the cloud's velocity and the Sun's velocity onto the line of sight gives the relative radial velocity:</p>
<p>$$ V_r = V(R)\\cos\\alpha - V_0\\sin l $$</p>
<p>From right triangle \\(\\triangle CTO\\) and \\(\\triangle CTS\\), the perpendicular distance from \\(C\\) to the line of sight is \\(CT = R_0\\sin l = R\\cos\\alpha\\), while along the line of sight \\(OT = R_0\\cos l\\) and \\(ST = R\\sin\\alpha = R_0\\cos l - d\\). Substituting \\(\\cos\\alpha = \\frac{R_0\\sin l}{R}\\):</p>
<p>$$ V_r = \\left(\\frac{V(R)}{R} - \\frac{V_0}{R_0}\\right) R_0\\sin l = \\big(\\Omega(R) - \\Omega_0\\big)\\,R_0\\sin l $$</p>
<p>Assuming angular velocity \\(\\Omega(R) = V(R)/R\\) decreases monotonically with \\(R\\), \\(V_r\\) along a fixed longitude \\(0^\\circ < l < 90^\\circ\\) reaches its <strong>maximum value \\(V_{r,\\max}\\) at the tangent point \\(T\\)</strong>, where \\(R\\) is minimized (\\(\\alpha = 0\\), \\(\\cos\\alpha = 1\\), \\(d = R_0\\cos l\\)) and:</p>
<p>$$ R = R_{\\min} = R_0\\sin l $$</p>
<p>Setting \\(\\alpha = 0\\) in \\(V_r = V(R)\\cos\\alpha - V_0\\sin l\\) yields the rotation speed at \\(R = R_0\\sin l\\):</p>
<p>$$ \\mathbf{V(R) = V_{r,\\max} + V_0\\sin l = V_{r,\\max} + V_0\\frac{R}{R_0}} \\qquad \\text{at } R = R_0\\sin l $$</p>
<p>By sweeping observations across all galactic longitudes \\(0^\\circ < l < 90^\\circ\\) and measuring the maximum Doppler-shifted edge \\(V_{r,\\max}(l)\\) of each \\(21\\text{ cm}\\) profile, one directly maps out the inner Milky Way rotation curve \\(V(R)\\).</p>
<p><strong>Part (v): Galactocentric Radius \\(R\\) of a Cloud</strong></p>
<p>Rearranging the general radial velocity equation \\(V_r = V(R)\\frac{R_0\\sin l}{R} - V_0\\sin l\\) from part (iv):</p>
<p>$$ V_r + V_0\\sin l = V(R)\\frac{R_0\\sin l}{R} \\implies \\mathbf{R = R_0\\sin l\\,\\frac{V(R)}{V_r + V_0\\sin l}} $$</p>
<p><strong>Part (vi): Kinematic Distance \\(d\\) to the Cloud</strong></p>
<p>From the law of cosines on \\(\\triangle COS\\) (equivalently squaring and adding \\(R\\cos\\alpha = R_0\\sin l\\) and \\(R\\sin\\alpha = R_0\\cos l - d\\)):</p>
<p>$$ R^2 = R_0^2 + d^2 - 2 R_0 d\\cos l \\implies d^2 - (2 R_0\\cos l)\\,d + (R_0^2 - R^2) = 0 $$</p>
<p>Solving this quadratic for \\(d\\) using \\(R_0^2\\cos^2 l - (R_0^2 - R^2) = R^2 - R_0^2\\sin^2 l\\):</p>
<p>$$ \\mathbf{d = R_0\\cos l \\pm \\sqrt{R^2 - R_0^2\\sin^2 l}} $$</p>
<p>For any cloud inside the solar circle (\\(R < R_0\\), \\(0^\\circ < l < 90^\\circ\\)), both roots are positive — creating the famous <strong>near/far kinematic distance ambiguity</strong> (two distinct clouds at distances \\(d_{\\text{near}}\\) and \\(d_{\\text{far}}\\) share the exact same \\(R\\) and radial velocity \\(V_r\\)). At the tangent point (\\(R = R_0\\sin l\\)), the square root vanishes and the two solutions merge uniquely at \\(d = R_0\\cos l\\).</p>`
    }
];
