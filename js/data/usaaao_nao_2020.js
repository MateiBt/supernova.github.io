// js/data/usaaao_nao_2020.js
// Complete 2020 USAAAO National Astronomy Competition (NAO / Second Round)
// 12 Free-Response Problems: Short (P1–P5), Medium (P6–P10), Long (P11–P12).
// Based on official April 3, 2020 (Version 1) exam & solutions; April 4 (Version 2) parameter variant noted in P4.

export const usaaao_nao_2020 = [
    {
        uniqueId: "p1_usaaao_nao_2020",
        id: "P1",
        competition: "USAAAO",
        year: 2020,
        round: "NAO / Second Round",
        format: "free-response",
        module: "T1",
        moduleName: "Positional Astronomy and Celestial Mechanics",
        difficultyClass: "medium",
        icon: "fire",
        difficultyText: "5.5 / 10.0",
        title: "Mars Quadrature Dates in 2020 (Short Q1)",
        description: `<p><span class="nao-points-tag">[Short Q1 · 5 points]</span> The sidereal period of Mars is \\(687\\text{ days}\\), while the sidereal period of Earth is \\(365.26\\text{ days}\\). The most recent opposition of Mars occurred on July 27, 2018. Predict all dates in the year 2020 when Mars will be in quadrature. You may use the fact that the orbital radius of Mars is \\(1.52\\text{ AU}\\) and that Earth and Mars have circular orbits. Why might your answer be inaccurate?</p>
<img src="assets/img/figures/usaaao_nao/p1_usaaao_nao_2020_desc.svg" alt="USAAAO NAO 2020 P1 — Circular Coplanar Earth–Mars Orbital Setup" class="user-diagram" onclick="window.openImageModal(this)">`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 16px;">Concept: Synodic period of a superior planet, right-triangle quadrature geometry, and orbital perturbation sources.</p>
<img src="assets/img/figures/usaaao_nao/p1_usaaao_nao_2020_sol.svg" alt="USAAAO NAO 2020 P1 Solution — Exact Mars Quadrature Right-Triangle Geometry" class="user-diagram" onclick="window.openImageModal(this)">
<p><strong>Step 1: Synodic Period &amp; 2020 Opposition Date</strong></p>
<p>For superior planet Mars (\\(P_{\\text{Mars}} = 687\\text{ d}\\)) and Earth (\\(P_{\\text{Earth}} = 365.26\\text{ d}\\)), the synodic period is:</p>
<p>$$ \\frac{1}{P_{\\text{syn}}} = \\frac{1}{P_{\\text{Earth}}} - \\frac{1}{P_{\\text{Mars}}} = \\frac{1}{365.26} - \\frac{1}{687} \\implies P_{\\text{syn}} = 779.93\\text{ days} \\approx 780\\text{ days} $$</p>
<p>Advancing \\(779.9\\text{ days}\\) from July 27, 2018 (counting 157 remaining days in 2018, 365 days in 2019, and 258 days into leap year 2020) places the next opposition on <strong>September 14–15, 2020</strong>.</p>
<p><strong>Step 2: Heliocentric Angle &amp; Time Offset to Quadrature</strong></p>
<p>At quadrature, the Earth–Mars line is perpendicular to the Earth–Sun line (\\(\\angle\\text{Sun–Earth–Mars} = 90^\\circ\\)), so the heliocentric elongation angle \\(\\theta\\) between Earth and Mars satisfies:</p>
<p>$$ \\cos\\theta = \\frac{r_{\\text{Earth}}}{r_{\\text{Mars}}} = \\frac{1.00\\text{ AU}}{1.52\\text{ AU}} = 0.6579 \\implies \\theta = \\arccos(0.6579) = 48.86^\\circ \\approx 48.9^\\circ $$</p>
<p>Assuming uniform circular orbits, the time interval between opposition and quadrature is:</p>
<p>$$ \\Delta t = P_{\\text{syn}} \\frac{\\theta}{360^\\circ} = 779.93 \\times \\frac{48.86^\\circ}{360^\\circ} \\approx 105.9\\text{ days} \\approx 106\\text{ days} $$</p>
<ul>
    <li><strong>Western Quadrature (before opposition):</strong> Subtracting \\(106\\text{ days}\\) from September 14–15, 2020 gives <strong>May 31 – June 2, 2020</strong> (the official key quotes <strong>June 2, 2020</strong>, accepting answers within \\(\\pm 2\\text{ days}\\)).</li>
    <li><strong>Eastern Quadrature (after opposition):</strong> Adding \\(106\\text{ days}\\) to September 14–15, 2020 gives <strong>December 29–30, 2020</strong> (right at the end of 2020; note that the official solution printed only the June 2 date, whereas exact circular-orbit arithmetic places eastern quadrature just inside late December 2020, while the actual eccentric-orbit eastern quadrature occurred in early 2021).</li>
</ul>
<p><strong>Step 3: Sources of Inaccuracy</strong></p>
<p>The prediction differs from true ephemeris dates (actual western quadrature occurred on <strong>June 6–7, 2020</strong>) primarily because Mars has a significant orbital eccentricity (\\(e_{\\text{Mars}} \\approx 0.093\\))—making both its heliocentric distance and angular speed vary considerably along its orbit—together with Earth's smaller eccentricity (\\(e_\\oplus \\approx 0.017\\)) and the non-zero mutual orbital inclination (\\(i \\approx 1.85^\\circ\\)).</p>`
    },
    {
        uniqueId: "p2_usaaao_nao_2020",
        id: "P2",
        competition: "USAAAO",
        year: 2020,
        round: "NAO / Second Round",
        format: "free-response",
        module: "T7",
        moduleName: "Stellar Evolution",
        difficultyClass: "medium",
        icon: "fire",
        difficultyText: "6.0 / 10.0",
        title: "Betelgeuse Isothermal Radial Pulsation & Spin-Up (Short Q2)",
        description: `<p><span class="nao-points-tag">[Short Q2 · 10 points]</span> The star Betelgeuse has recently made news for its abnormal dimming. Although the dimming has now been attributed to dust, we consider in this problem that it was due to radial pulsations. Suppose that Betelgeuse's mass is \\(11\\ M_\\odot\\) and its radius is \\(887\\ R_\\odot\\). Furthermore, Betelgeuse is currently rotating such that the tangential velocity of a point on its equator is \\(5000\\text{ m/s}\\) (assume Betelgeuse is perfectly spherical). The dimming has increased Betelgeuse's apparent magnitude by \\(1.05\\). You may neglect the contribution of pulsation to the surface velocity.</p>
<div class="nao-subpart"><strong>(a)</strong> Assuming contraction and expansion are isothermal, find the (new) radius of the star (in solar radii) needed to account for the dimming.</div>
<div class="nao-subpart"><strong>(b)</strong> Assuming no mass loss, find the new angular rotation velocity of the star.</div>`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 16px;">Concept: Pogson's magnitude-flux relation, isothermal Stefan–Boltzmann scaling (\\(L \\propto R^2\\)), and conservation of rotational angular momentum (\\(I\\omega = \\text{const}\\)).</p>
<img src="assets/img/figures/usaaao_nao/p2_usaaao_nao_2020_sol.svg" alt="USAAAO NAO 2020 P2 Solution — Betelgeuse Isothermal Contraction &amp; Angular-Momentum Spin-Up" class="user-diagram" onclick="window.openImageModal(this)">
<p><strong>Part (a): New Stellar Radius</strong></p>
<p>An increase in apparent magnitude of \\(\\Delta m = m_f - m_i = +1.05\\) corresponds to a luminosity ratio (at constant distance):</p>
<p>$$ \\frac{L_f}{L_i} = 10^{-0.4\\,\\Delta m} = 10^{-0.4(1.05)} = 10^{-0.42} \\approx 0.3802 $$</p>
<p>Because the contraction is isothermal (\\(T_f = T_i\\)), the Stefan–Boltzmann law \\(L = 4\\pi R^2 \\sigma T^4\\) yields \\(L_f / L_i = (R_f / R_i)^2\\):</p>
<p>$$ R_f = R_i \\sqrt{\\frac{L_f}{L_i}} = 887\\ R_\\odot \\times \\sqrt{0.3802} \\approx \\mathbf{547\\ R_\\odot} $$</p>
<p><strong>Part (b): New Angular Rotation Velocity</strong></p>
<p>The initial angular velocity from the equatorial tangential speed \\(v_T = 5000\\text{ m/s}\\) and \\(R_i = 887 \\times 6.957 \\times 10^8\\text{ m} = 6.171 \\times 10^{11}\\text{ m}\\) is:</p>
<p>$$ \\omega_i = \\frac{v_T}{R_i} = \\frac{5000\\text{ m/s}}{6.171 \\times 10^{11}\\text{ m}} = 8.10 \\times 10^{-9}\\text{ rad/s} $$</p>
<p>Modeling the star as a uniform sphere with constant mass \\(M = 11\\ M_\\odot\\) (moment of inertia \\(I = \\frac{2}{5}MR^2\\), giving \\(I_i = 3.34 \\times 10^{54}\\text{ kg}\\cdot\\text{m}^2\\) and \\(I_f = 1.27 \\times 10^{54}\\text{ kg}\\cdot\\text{m}^2\\)), conservation of angular momentum \\(I_i\\omega_i = I_f\\omega_f\\) gives (independently of the homologous structure factor \\(k\\) in \\(I = kMR^2\\)):</p>
<p>$$ \\omega_f = \\omega_i \\left(\\frac{R_i}{R_f}\\right)^2 = \\omega_i \\left(\\frac{L_i}{L_f}\\right) = \\frac{8.10 \\times 10^{-9}\\text{ rad/s}}{0.3802} \\approx \\mathbf{2.13 \\times 10^{-8}\\text{ rad/s}} $$</p>`
    },
    {
        uniqueId: "p3_usaaao_nao_2020",
        id: "P3",
        competition: "USAAAO",
        year: 2020,
        round: "NAO / Second Round",
        format: "free-response",
        module: "T12",
        moduleName: "Cosmology and the Structure of the Universe",
        difficultyClass: "medium",
        icon: "fire",
        difficultyText: "6.2 / 10.0",
        title: "Lyman-Break Galaxy Selection in the V Band (Short Q3)",
        description: `<p><span class="nao-points-tag">[Short Q3 · 10 points]</span> The Lyman-break galaxy selection technique makes use of the fact that any light from galaxies with wavelength shorter than the Lyman limit (the shortest wavelength in the Lyman series) is essentially totally absorbed by neutral gas surrounding the galaxies. The ionization energy of hydrogen is \\(13.6\\text{ eV}\\). Suppose that we are observing galaxies in the \\(V\\) band, whose effective midpoint is \\(551\\text{ nm}\\) and bandwidth is \\(99\\text{ nm}\\).</p>
<div class="nao-subpart"><strong>(a)</strong> At what range of redshifts would we begin to see galaxies "disappear" (break) from images in the \\(V\\) band?</div>
<div class="nao-subpart"><strong>(b)</strong> What range of recessional velocities (\\(\\text{km/s}\\)) and distances (\\(\\text{Mpc}\\)) does this correspond to? Assume only Hubble expansion contributes to the radial velocity and redshift.</div>`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 16px;">Concept: Lyman-limit photoionization cutoff (\\(91.2\\text{ nm}\\)), photometric filter passband redshifting, relativistic Doppler velocity, and Hubble's law.</p>
<img src="assets/img/figures/usaaao_nao/p3_usaaao_nao_2020_sol.svg" alt="USAAAO NAO 2020 P3 Solution — Lyman-Limit Dropout Sliding Across Johnson V Band" class="user-diagram" onclick="window.openImageModal(this)">
<p><strong>Part (a): Lyman-Break Redshift Range in the V Band</strong></p>
<p>The rest-frame Lyman limit corresponds to ionization from \\(n = 1\\) to \\(n = \\infty\\) (\\(E = 13.6\\text{ eV} = 2.179 \\times 10^{-18}\\text{ J}\\)):</p>
<p>$$ \\lambda_L = \\frac{hc}{E} = \\frac{(6.626 \\times 10^{-34}\\text{ J}\\cdot\\text{s})(2.998 \\times 10^8\\text{ m/s})}{2.179 \\times 10^{-18}\\text{ J}} = 91.16\\text{ nm} \\approx 91.2\\text{ nm} $$</p>
<p>The \\(V\\) filter spans wavelengths from \\(\\lambda_{\\min} = 551 - \\frac{99}{2} = 501.5\\text{ nm}\\) to \\(\\lambda_{\\max} = 551 + \\frac{99}{2} = 600.5\\text{ nm}\\). As the Lyman limit sweeps across the \\(V\\) passband, the observed redshift \\(z = \\frac{\\lambda_{\\text{obs}} - \\lambda_L}{\\lambda_L} = \\frac{\\lambda_{\\text{obs}}}{\\lambda_L} - 1\\) ranges from:</p>
<p>$$ z_{\\min} = \\frac{501.5}{91.16} - 1 \\approx \\mathbf{4.50}, \\qquad z_{\\max} = \\frac{600.5}{91.16} - 1 \\approx \\mathbf{5.58\\text{--}5.59} $$</p>
<p>Thus, galaxies begin dropping out of the \\(V\\) band over the redshift range \\(\\mathbf{z \\in [4.50,\\ 5.58]}\\).</p>
<p><strong>Part (b): Recessional Velocities &amp; Hubble Distances</strong></p>
<p>Following the official NAO solution's use of the relativistic Doppler formula \\(\\frac{v_{\\text{rel}}}{c} = \\frac{(1+z)^2 - 1}{(1+z)^2 + 1}\\):</p>
<ul>
    <li>At \\(z = 4.50\\): \\(v_{\\min} = c\\,\\frac{5.50^2 - 1}{5.50^2 + 1} = c\\,\\frac{29.25}{31.25} = 0.9360c \\approx \\mathbf{281{,}000\\text{ km/s}}\\).</li>
    <li>At \\(z = 5.58\\): \\(v_{\\max} = c\\,\\frac{6.58^2 - 1}{6.58^2 + 1} = c\\,\\frac{42.30}{44.30} = 0.9548c \\approx \\mathbf{286{,}000\\text{ km/s}}\\).</li>
</ul>
<p>Applying Hubble's law \\(d = v_{\\text{rel}} / H_0\\) with \\(H_0 = 70\\text{ km s}^{-1}\\text{ Mpc}^{-1}\\):</p>
<p>$$ d_{\\min} = \\frac{281{,}000}{70} \\approx \\mathbf{4010\\text{ Mpc}}, \\qquad d_{\\max} = \\frac{286{,}000}{70} \\approx \\mathbf{4090\\text{ Mpc}} $$</p>
<p><em>(Note: In full \\(\\Lambda\\text{CDM}\\) cosmology, the proper comoving distance at \\(z \\approx 4.5\\text{--}5.6\\) is larger than the naive special-relativistic \\(v_{\\text{rel}}/H_0\\) estimate, which is the specific formula used in the official USAAAO grading rubric.)</em></p>`
    },
    {
        uniqueId: "p4_usaaao_nao_2020",
        id: "P4",
        competition: "USAAAO",
        year: 2020,
        round: "NAO / Second Round",
        format: "free-response",
        module: "T9",
        moduleName: "Planetary Systems and Formation",
        difficultyClass: "medium",
        icon: "fire",
        difficultyText: "5.5 / 10.0",
        title: "TRAPPIST-1d Radial Velocity Semi-Amplitude (Short Q4)",
        description: `<p><span class="nao-points-tag">[Short Q4 · 5 points]</span> TRAPPIST-1d is a temperate exoplanet that orbits the ultra-cool M dwarf star TRAPPIST-1 with a semi-major axis of \\(0.022\\text{ AU}\\). TRAPPIST-1 has a mass of \\(0.089\\ M_\\odot\\) and an effective temperature of \\(2511\\text{ K}\\). Through transit timing variations induced by other planets in the TRAPPIST-1 system, TRAPPIST-1d is estimated to have a mass of \\(0.297\\ M_\\oplus\\). Assuming that TRAPPIST-1d has a circular orbit (which is a good approximation because the measured eccentricity is only \\(0.008\\)), what is the radial velocity semi-amplitude of TRAPPIST-1 due to the orbital motion of TRAPPIST-1d, in \\(\\text{m/s}\\)?</p>
<p><em>(Note: On the April 4, 2020 Version 2 sitting of this exam, the identical problem used \\(M_p = 0.420\\ M_\\oplus\\); both results are evaluated below.)</em></p>`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 16px;">Concept: Circular-orbit Kepler's Third Law and barycentric momentum conservation for exoplanet radial velocity reflex motion.</p>
<img src="assets/img/figures/usaaao_nao/p4_usaaao_nao_2020_sol.svg" alt="USAAAO NAO 2020 P4 Solution — TRAPPIST-1d Barycentric Reflex Orbit &amp; RV Curve" class="user-diagram" onclick="window.openImageModal(this)">
<p><strong>Step 1: Orbital Period &amp; Orbital Speed of TRAPPIST-1d</strong></p>
<p>Since \\(M_p \\ll M_* = 0.089\\ M_\\odot\\) and \\(a = 0.022\\text{ AU}\\), Kepler's Third Law gives the orbital period:</p>
<p>$$ T = \\sqrt{\\frac{a^3}{M_*/M_\\odot}}\\text{ yr} = \\sqrt{\\frac{(0.022)^3}{0.089}} \\times 365.25\\text{ days} = 3.995\\text{ days} \\approx 4.00\\text{ days} $$</p>
<p>For a circular orbit, the planet's orbital speed is:</p>
<p>$$ v_p = \\frac{2\\pi a}{T} = \\frac{2\\pi(0.022 \\times 1.496 \\times 10^{11}\\text{ m})}{4.00 \\times 86400\\text{ s}} \\approx 59.8\\text{ km/s} \\quad (\\text{or } 59.9\\text{ km/s unrounded}) $$</p>
<p><em>(Equivalently, directly from \\(v_p = \\sqrt{GM_*/a} = 59.91\\text{ km/s}\\).)</em></p>
<p><strong>Step 2: Stellar Reflex Speed (Assuming Edge-On Transiting Geometry, \\(\\sin i \\approx 1\\))</strong></p>
<p>Because TRAPPIST-1d is a transiting planet (\\(i \\approx 90^\\circ\\)), conservation of center-of-mass momentum gives \\(M_* K = M_p v_p\\):</p>
<p>$$ K = \\frac{M_p}{M_*} v_p = \\frac{0.297 \\times 5.972 \\times 10^{24}\\text{ kg}}{0.089 \\times 1.9885 \\times 10^{30}\\text{ kg}} \\times 5.98 \\times 10^4\\text{ m/s} \\approx \\mathbf{0.597\\text{--}0.600\\text{ m/s}} $$</p>
<p><em>(For the April 4 Version 2 parameter \\(M_p = 0.420\\ M_\\oplus\\): \\(K = \\frac{0.420}{0.297}(0.597\\text{ m/s}) \\approx \\mathbf{0.844\\text{--}0.849\\text{ m/s}}\\)).</em></p>`
    },
    {
        uniqueId: "p5_usaaao_nao_2020",
        id: "P5",
        competition: "USAAAO",
        year: 2020,
        round: "NAO / Second Round",
        format: "free-response",
        module: "T9",
        moduleName: "Planetary Systems and Formation",
        difficultyClass: "medium",
        icon: "fire",
        difficultyText: "5.8 / 10.0",
        title: "Central Pressure & Metallic Hydrogen in HD 209458b (Short Q5)",
        description: `<p><span class="nao-points-tag">[Short Q5 · 5 points]</span> HD 209458b is a hot Jupiter exoplanet with a mass of \\(0.69\\ M_J\\). However, HD 209458b has an anomalous radius of \\(1.38\\ R_J\\) that is inflated relative to Jupiter. Jupiter has an interior that is comprised of metallic hydrogen at pressures greater than \\(1\\text{ Mbar}\\). Estimate the pressure, in \\(\\text{Mbar}\\), at the center of HD 209458b, and determine whether or not the interior of HD 209458b will also be comprised of metallic hydrogen.</p>`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 16px;">Concept: Hydrostatic equilibrium inside a self-gravitating constant-density sphere (lower bound on central pressure).</p>
<img src="assets/img/figures/usaaao_nao/p5_usaaao_nao_2020_sol.svg" alt="USAAAO NAO 2020 P5 Solution — Uniform-Density Hydrostatic Pressure Profile of HD 209458b" class="user-diagram" onclick="window.openImageModal(this)">
<p><strong>Step 1: Hydrostatic Equilibrium Equation</strong></p>
<p>Assuming uniform mean density \\(\\rho = \\frac{3M}{4\\pi R^3}\\), the enclosed mass is \\(m(r) = \\frac{4}{3}\\pi r^3 \\rho = M(r/R)^3\\). Integrating hydrostatic equilibrium from the center (\\(r = 0, P = P_c\\)) to the surface (\\(r = R, P \\approx 0\\)):</p>
<p>$$ \\frac{dP}{dr} = -\\frac{G m(r) \\rho}{r^2} = -\\frac{4}{3}\\pi G \\rho^2 r \\implies P_c = \\int_0^R \\frac{4}{3}\\pi G \\rho^2 r\\,dr = \\frac{2}{3}\\pi G \\rho^2 R^2 = \\frac{3 G M^2}{8\\pi R^4} $$</p>
<p><em>(An order-of-magnitude non-calculus estimate \\(P_c \\sim \\rho g R = \\frac{3GM^2}{4\\pi R^4}\\) gives twice this value and was also accepted for full credit.)</em></p>
<p><strong>Step 2: Numerical Evaluation</strong></p>
<p>Substituting \\(M = 0.69\\ M_J = 0.69(1.898 \\times 10^{27}\\text{ kg}) = 1.310 \\times 10^{27}\\text{ kg}\\) and \\(R = 1.38\\ R_J = 1.38(6.991 \\times 10^7\\text{ m}) = 9.648 \\times 10^7\\text{ m}\\) (with \\(1\\text{ Mbar} = 10^{11}\\text{ Pa}\\)):</p>
<p>$$ P_c = \\frac{3(6.674 \\times 10^{-11})(1.310 \\times 10^{27})^2}{8\\pi (9.648 \\times 10^7)^4} = 1.58 \\times 10^{11}\\text{ Pa} = \\mathbf{1.58\\text{ Mbar}} \\quad (\\text{or } 3.15\\text{ Mbar via } \\rho g R) $$</p>
<p>Because central concentration increases the true central pressure well above the constant-density lower bound (\\(P_c \\ge 1.58\\text{ Mbar} > 1\\text{ Mbar}\\)), <strong>yes, the interior of HD 209458b will contain metallic hydrogen</strong>. <em>(Official rubric accepts \\(1\\text{--}5\\text{ Mbar}\\).)</em></p>`
    },
    {
        uniqueId: "p6_usaaao_nao_2020",
        id: "P6",
        competition: "USAAAO",
        year: 2020,
        round: "NAO / Second Round",
        format: "free-response",
        module: "T3",
        moduleName: "Astronomical Instrumentation",
        difficultyClass: "medium",
        icon: "fire",
        difficultyText: "6.4 / 10.0",
        title: "Telescope Optics & Binary Star Resolvability (Medium Q1)",
        description: `<p><span class="nao-points-tag">[Medium Q1 · 15 points]</span> An astronomer used his \\(f/5\\) telescope with a diameter of \\(130\\text{ mm}\\) to observe a binary system. He is using an eyepiece with a field of view of \\(45^\\circ\\) and a focal length of \\(25\\text{ mm}\\). In this system, star A has a mass of \\(18.9\\ M_\\odot\\), and an apparent magnitude in the \\(V\\) filter of \\(9.14\\). Star B has a mass of \\(16.2\\ M_\\odot\\), and an apparent magnitude in the \\(V\\) filter of \\(9.60\\). The period of the system is \\(108\\text{ days}\\), and the distance between the binary stars and the Solar System is \\(2.29\\text{ kpc}\\). The binary system has an edge-on orbit relative to the Solar System.</p>
<p>The limiting magnitude for the human eye is \\(6.0\\), and the diameter of the pupil is equal to \\(7.0\\text{ mm}\\). Also consider that visible light has a wavelength of \\(550\\text{ nm}\\).</p>
<img src="assets/img/figures/usaaao_nao/p6_usaaao_nao_2020_desc.svg" alt="USAAAO NAO 2020 P6 — f/5 Telescope Optical Setup Observing Edge-On Binary" class="user-diagram" onclick="window.openImageModal(this)">
<div class="nao-subpart"><strong>(a)</strong> What is the field of view of the telescope?</div>
<div class="nao-subpart"><strong>(b)</strong> What is the limiting magnitude of the telescope?</div>
<div class="nao-subpart"><strong>(c)</strong> What is the angular resolution of the telescope?</div>
<div class="nao-subpart"><strong>(d)</strong> What is the angular separation between the stars?</div>
<div class="nao-subpart"><strong>(e)</strong> Is the astronomer able to observe both stars as distinct points in the telescope? Answer as YES or NO.</div>`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 16px;">Concept: Visual telescope magnification, true FOV, light-gathering limiting magnitude, Rayleigh diffraction limit, and Kepler's Third Law for visual binary separation.</p>
<img src="assets/img/figures/usaaao_nao/p6_usaaao_nao_2020_sol.svg" alt="USAAAO NAO 2020 P6 Solution — Diffraction Resolution vs. Unresolved Binary Scale" class="user-diagram" onclick="window.openImageModal(this)">
<p><strong>Part (a): True Field of View</strong></p>
<p>With aperture \\(D = 130\\text{ mm}\\) and focal ratio \\(f/5\\), the objective focal length is \\(f_{\\text{obj}} = 5 \\times 130\\text{ mm} = 650\\text{ mm}\\). The magnification is \\(M = f_{\\text{obj}} / f_{\\text{eye}} = 650 / 25 = 26\\times\\). Dividing the eyepiece apparent FOV by magnification:</p>
<p>$$ \\text{FOV}_{\\text{tel}} = \\frac{\\text{AFOV}}{M} = \\frac{45^\\circ}{26} \\approx \\mathbf{1.73^\\circ} \\quad (\\approx 1.7^\\circ) $$</p>
<p><strong>Part (b): Limiting Magnitude</strong></p>
<p>Flux collected scales with aperture area (\\(D^2\\)), so by Pogson's equation:</p>
<p>$$ m_{\\text{tel}} - m_{\\text{eye}} = 2.5\\log_{10}\\left(\\frac{D_{\\text{tel}}^2}{D_{\\text{eye}}^2}\\right) = 5\\log_{10}\\left(\\frac{130\\text{ mm}}{7.0\\text{ mm}}\\right) = 5\\log_{10}(18.57) \\approx 6.34 $$</p>
<p>$$ m_{\\text{tel}} = 6.0 + 6.34 = \\mathbf{12.34} \\quad (\\approx 12.3) $$</p>
<p>Both stars (\\(V_A = 9.14\\), \\(V_B = 9.60\\)) are brighter than \\(12.3\\), so both are easily detectable in flux.</p>
<p><strong>Part (c): Angular Resolution (Rayleigh Criterion)</strong></p>
<p>$$ \\theta = 1.22\\frac{\\lambda}{D} = 1.22\\,\\frac{550 \\times 10^{-9}\\text{ m}}{0.130\\text{ m}} = \\mathbf{5.16 \\times 10^{-6}\\text{ rad}} \\approx 1.06'' $$</p>
<p><strong>Part (d): Maximum Angular Separation of the Binary</strong></p>
<p>Using Kepler's Third Law in solar units with \\(T = 108/365.25 = 0.2957\\text{ yr}\\) and \\(M_{\\text{tot}} = 18.9 + 16.2 = 35.1\\ M_\\odot\\):</p>
<p>$$ a = \\left(M_{\\text{tot}} T^2\\right)^{1/3} = \\left(35.1 \\times 0.2957^2\\right)^{1/3} = (3.069)^{1/3} \\approx 1.453\\text{ AU} $$</p>
<p>At distance \\(d = 2.29\\text{ kpc} = 2290 \\times 206265\\text{ AU} = 4.723 \\times 10^8\\text{ AU}\\), the maximum angular separation is:</p>
<p>$$ \\alpha = \\frac{a}{d} = \\frac{1.453\\text{ AU}}{4.723 \\times 10^8\\text{ AU}} = \\mathbf{3.08 \\times 10^{-9}\\text{ rad}} \\approx 0.635\\text{ mas} $$</p>
<p><strong>Part (e): Resolvability</strong></p>
<p>Since \\(\\alpha = 3.08 \\times 10^{-9}\\text{ rad} \\ll \\theta = 5.16 \\times 10^{-6}\\text{ rad}\\) (by over three orders of magnitude), the two stars blur into a single unresolved point source. <strong>Answer: NO.</strong></p>`
    },
    {
        uniqueId: "p7_usaaao_nao_2020",
        id: "P7",
        competition: "USAAAO",
        year: 2020,
        round: "NAO / Second Round",
        format: "free-response",
        module: "T10",
        moduleName: "Galactic Structure",
        difficultyClass: "hard",
        icon: "fire",
        difficultyText: "7.6 / 10.0",
        title: "Exponential Galaxy Rotation Curve & Dark Matter Fraction (Medium Q2)",
        description: `<p><span class="nao-points-tag">[Medium Q2 · 20 points]</span> The rotation curve of a particular spiral galaxy is modeled by an exponential function of the form \\(V(r) = V_0\\left(1 - e^{-r/R}\\right)\\), where \\(V_0 = 250\\text{ km/s}\\), \\(R = 7.5\\text{ kpc}\\), and \\(r\\) is measured radially from the center of the galaxy. Throughout parts (a)–(d), you may assume the galaxy is disk-shaped. Further, we'll assume that the distribution of mass in the galaxy depends only on the radial coordinate \\(r\\) (and is thus radially symmetric).</p>
<div class="nao-subpart"><strong>(a)</strong> Find the period of rotation (in years) of a particle \\(10\\text{ kpc}\\) from the center of the galaxy. Also, find the mass enclosed within the (circular) orbit in solar masses, i.e. the mass within \\(r = 10\\text{ kpc}\\) from the center of the galaxy.</div>
<div class="nao-subpart"><strong>(b)</strong> Find the angular velocity of the galaxy very close to the center (\\(r \\ll R\\)). <em>Hint: \\(e^x \\approx 1 + x\\) for \\(|x| \\ll 1\\).</em></div>
<div class="nao-subpart"><strong>(c)</strong> Determine how the (gravitational) mass per unit area must vary with distance from the center of the galaxy in order to yield the given rotation curve. Find the expressions only for regions very far from the galactic center.</div>
<div class="nao-subpart"><strong>(d)</strong> An astronomer measures the absolute bolometric magnitude of the galaxy to be \\(-21.2\\). For comparison, the bolometric magnitude of the Sun is \\(4.75\\). Assume that the luminous mass per unit area follows a profile given by \\(\\sigma_L = \\frac{k}{r}\\) for \\(k = 2.55 \\times 10^8\\ M_\\odot/\\text{kpc}\\) and that all of the luminous mass is in the form of Sun-like stars. Approximate the percentage of the galaxy's mass that is dark matter, out to the maximum distance (radius) that is still visibly defined.</div>`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 16px;">Concept: Galactic kinematics, enclosed dynamical mass, solid-body inner rotation, asymptotic disk surface density, and luminous-to-total mass comparison.</p>
<img src="assets/img/figures/usaaao_nao/p7_usaaao_nao_2020_sol.svg" alt="USAAAO NAO 2020 P7 Solution — Exponential Rotation Curve &amp; Dark Matter Fraction" class="user-diagram" onclick="window.openImageModal(this)">
<p><strong>Part (a): Orbital Period &amp; Enclosed Mass at \\(r = 10\\text{ kpc}\\)</strong></p>
<p>At \\(r = 10\\text{ kpc} = 3.086 \\times 10^{20}\\text{ m}\\), the circular orbital speed is:</p>
<p>$$ V(10\\text{ kpc}) = 250\\left(1 - e^{-10/7.5}\\right) = 250(1 - e^{-4/3}) = 250(0.7364) = 184.1\\text{ km/s} $$</p>
<p>The rotational period is:</p>
<p>$$ T = \\frac{2\\pi r}{V} = \\frac{2\\pi(3.086 \\times 10^{20}\\text{ m})}{1.841 \\times 10^5\\text{ m/s}} = 1.053 \\times 10^{16}\\text{ s} \\approx \\mathbf{3.34 \\times 10^8\\text{ years}} \\quad (334\\text{ Myr}) $$</p>
<p>Using the standard circular-orbit approximation \\(M(r) = \\frac{V^2 r}{G}\\):</p>
<p>$$ M(10\\text{ kpc}) = \\frac{(1.841 \\times 10^5\\text{ m/s})^2 (3.086 \\times 10^{20}\\text{ m})}{6.674 \\times 10^{-11}\\text{ m}^3\\text{kg}^{-1}\\text{s}^{-2}} = 1.567 \\times 10^{41}\\text{ kg} \\approx \\mathbf{7.88 \\times 10^{10}\\ M_\\odot} $$</p>
<p><strong>Part (b): Inner Solid-Body Angular Velocity (\\(r \\ll R\\))</strong></p>
<p>For \\(r \\ll R\\), \\(e^{-r/R} \\approx 1 - r/R\\), so \\(V(r) \\approx V_0(r/R)\\). The angular velocity is constant (solid-body rotation):</p>
<p>$$ \\omega = \\frac{V(r)}{r} \\approx \\frac{V_0}{R} = \\frac{2.50 \\times 10^5\\text{ m/s}}{7.5 \\times 3.086 \\times 10^{19}\\text{ m}} \\approx \\mathbf{1.08 \\times 10^{-15}\\text{ rad/s}} $$</p>
<p><strong>Part (c): Far-Field Gravitational Surface Mass Density (\\(r \\gg R\\))</strong></p>
<p>For \\(r \\gg R\\), \\(e^{-r/R} \\to 0\\) so \\(V(r) \\approx V_0 = \\text{const}\\) and \\(M(r) \\approx \\frac{V_0^2 r}{G}\\). Differentiating over a thin annulus of area \\(dA = 2\\pi r\\,dr\\) and mass \\(dM = \\sigma(r)\\,2\\pi r\\,dr\\):</p>
<p>$$ \\sigma(r) = \\frac{1}{2\\pi r}\\frac{dM}{dr} \\approx \\frac{1}{2\\pi r}\\frac{V_0^2}{G} = \\mathbf{\\frac{V_0^2}{2\\pi G r}} $$</p>
<p><strong>Part (d): Luminous Radius &amp; Dark Matter Percentage</strong></p>
<p>From the absolute bolometric magnitude \\(M_{\\text{bol}} = -21.2\\) relative to \\(M_{\\text{bol},\\odot} = 4.75\\):</p>
<p>$$ \\frac{L_{\\text{gal}}}{L_\\odot} = 10^{0.4(4.75 - (-21.2))} = 10^{0.4(25.95)} = 10^{10.38} \\approx 2.40 \\times 10^{10} $$</p>
<p>Since all luminous matter consists of Sun-like stars (\\(M/L = 1\\ M_\\odot/L_\\odot\\)), the total luminous mass is \\(M_L = 2.40 \\times 10^{10}\\ M_\\odot\\). Integrating \\(\\sigma_L(r) = k/r\\) out to the visible edge \\(r_{\\max}\\):</p>
<p>$$ M_L = \\int_0^{r_{\\max}} \\sigma_L(r)\\,2\\pi r\\,dr = \\int_0^{r_{\\max}} 2\\pi k\\,dr = 2\\pi k r_{\\max} \\implies r_{\\max} = \\frac{2.40 \\times 10^{10}}{2\\pi(2.55 \\times 10^8)} \\approx \\mathbf{14.97\\text{ kpc}} $$</p>
<p>At \\(r_{\\max} = 14.97\\text{ kpc}\\), \\(V(r_{\\max}) = 250(1 - e^{-14.97/7.5}) = 216.0\\text{ km/s}\\), yielding total dynamical mass:</p>
<p>$$ M_{\\text{tot}}(r_{\\max}) = \\frac{V(r_{\\max})^2 r_{\\max}}{G} = \\mathbf{1.63 \\times 10^{11}\\ M_\\odot} $$</p>
<p>Therefore, the dark matter percentage within the visible disk is:</p>
<p>$$ f_{\\text{DM}} = 1 - \\frac{M_L}{M_{\\text{tot}}} = 1 - \\frac{2.40 \\times 10^{10}}{1.63 \\times 10^{11}} \\approx 0.852 \\approx \\mathbf{85\\%} $$</p>`
    },
    {
        uniqueId: "p8_usaaao_nao_2020",
        id: "P8",
        competition: "USAAAO",
        year: 2020,
        round: "NAO / Second Round",
        format: "free-response",
        module: "T1",
        moduleName: "Positional Astronomy and Celestial Mechanics",
        difficultyClass: "hard",
        icon: "fire",
        difficultyText: "7.4 / 10.0",
        title: "Winter Solstice Crescent Moon Latitude & Sidereal Time (Medium Q3)",
        description: `<p><span class="nao-points-tag">[Medium Q3 · 15 points]</span> An astro-photographer has taken the photo of the Moon close to a new moon day shown below right before sunset on December 21 (Winter Solstice) in a wide open area.</p>
<img src="assets/img/USAAAO_NAO_2020/P8_fig1_USAAAO_NAO_2020.jpeg" class="problem-diagram" onclick="window.openImageModal(this)" alt="USAAAO NAO 2020 P8 Crescent Moon near Setting Sun with Equiangular Lines">
<div class="nao-subpart"><strong>(a)</strong> In which hemisphere (Northern or Southern) is the photographer located?</div>
<div class="nao-subpart"><strong>(b)</strong> Find the latitude of the photographer. Ignore the orbital inclination of the Moon and the ellipticity of the Earth's orbit. <em>Hint: The green equiangular lines are added to the image to help you out in measuring any relevant angle.</em></div>
<div class="nao-subpart"><strong>(c)</strong> Calculate the sidereal time when the photo was taken.</div>`,
        solutionHtml: `<img src="assets/img/USAAAO_NAO_2020/P8_fig2_USAAAO_NAO_2020.jpeg" class="problem-diagram" onclick="window.openImageModal(this)" alt="USAAAO NAO 2020 P8 Protractor Overlay Measuring Ecliptic-Horizon Angle">
<p style="color: var(--text-muted); font-style: italic; margin-bottom: 16px;">Concept: Orientation of the ecliptic relative to the western horizon at sunset, spherical trigonometry of the solstice ecliptic-horizon angle, and Local Sidereal Time from sunset hour angle.</p>
<p><strong>Part (a): Observer Hemisphere</strong></p>
<p>Looking west at sunset, North is to the right and South is to the left. Because the young waxing crescent Moon lies to the <strong>right (northward)</strong> of the setting Sun—tilting the ecliptic upward toward the north—the celestial equator and ecliptic lean northward from the western horizon, placing the photographer in the <strong>Southern Hemisphere</strong>.</p>
<p><strong>Part (b): Latitude of the Photographer</strong></p>
<p>Counting the green equiangular sectors (18 equal sectors across \\(180^\\circ\\), so \\(10^\\circ\\) per sector), the line connecting the Sun and the Moon (the ecliptic) makes an angle of \\(\\gamma \\approx 40^\\circ\\) with the western horizon (confirmed by the protractor overlay above).</p>
<p>Let \\(S\\) be the South Celestial Pole, \\(Z\\) the zenith, \\(K'\\) the South Ecliptic Pole, and \\(\\odot\\) the setting Sun on December 21 (\\(\\delta_\\odot = -23.5^\\circ\\), \\(\\text{RA}_\\odot = 18^{\\text{h}}\\)). Because the Sun is on both the horizon and the ecliptic, \\(\\widehat{Z\\odot} = 90^\\circ\\) and \\(\\widehat{K'\\odot} = 90^\\circ\\), so the Sun is the pole of the great circle passing through \\(Z\\) and \\(K'\\). Furthermore, at the December solstice, \\(K'\\), \\(S\\), and \\(\\odot\\) lie on the solstitial colure (\\(\\angle K'S\\odot = 180^\\circ\\)), with \\(\\widehat{SK'} = 23.5^\\circ\\) and \\(\\widehat{S\\odot} = 90^\\circ - 23.5^\\circ = 66.5^\\circ\\). The angle between the horizon and ecliptic equals the angular distance between their poles, \\(\\widehat{ZK'} = \\gamma = 40^\\circ\\), so \\(\\angle S\\odot Z = 40^\\circ\\).</p>
<p>Applying the spherical law of cosines to right/pole triangle \\(\\triangle S\\odot Z\\) (where \\(\\widehat{SZ} = 90^\\circ - |\\phi|\\), \\(\\widehat{S\\odot} = 66.5^\\circ\\), \\(\\widehat{Z\\odot} = 90^\\circ\\), and \\(\\angle S\\odot Z = 40^\\circ\\)):</p>
<p>$$ \\cos(90^\\circ - |\\phi|) = \\cos(66.5^\\circ)\\cos(90^\\circ) + \\sin(66.5^\\circ)\\sin(90^\\circ)\\cos(40^\\circ) $$</p>
<p>$$ \\sin|\\phi| = \\cos(23.5^\\circ)\\cos(40^\\circ) = (0.9171)(0.7660) = 0.7025 \\implies |\\phi| = 44.63^\\circ $$</p>
<p>Since the photographer is in the Southern Hemisphere, \\(\\mathbf{\\phi \\approx 44.6^\\circ\\text{ S}}\\).</p>
<p><strong>Part (c): Local Sidereal Time at Sunset</strong></p>
<p>At sunset (\\(h_\\odot = 0^\\circ\\)) with \\(\\phi = -44.63^\\circ\\) and \\(\\delta_\\odot = -23.5^\\circ\\), the Sun's hour angle \\(H_\\odot > 0\\) satisfies:</p>
<p>$$ \\cos H_\\odot = -\\tan\\phi\\tan\\delta_\\odot = -\\tan(-44.63^\\circ)\\tan(-23.5^\\circ) = -(0.9872)(0.4348) = -0.4292 $$</p>
<p>$$ H_\\odot = \\arccos(-0.4292) = 115.42^\\circ = 7^{\\text{h}}42^{\\text{m}} $$</p>
<p>On the December 21 solstice, \\(\\text{RA}_\\odot = 18^{\\text{h}}00^{\\text{m}}\\). Therefore, the Local Sidereal Time is:</p>
<p>$$ \\text{LST} = \\text{RA}_\\odot + H_\\odot = 18^{\\text{h}}00^{\\text{m}} + 7^{\\text{h}}42^{\\text{m}} = 25^{\\text{h}}42^{\\text{m}} \\equiv \\mathbf{1^{\\text{h}}42^{\\text{m}}} $$</p>`
    },
    {
        uniqueId: "p9_usaaao_nao_2020",
        id: "P9",
        competition: "USAAAO",
        year: 2020,
        round: "NAO / Second Round",
        format: "free-response",
        module: "T8",
        moduleName: "Stellar Remnants and General Relativity",
        difficultyClass: "hard",
        icon: "fire",
        difficultyText: "8.2 / 10.0",
        title: "Black Hole Effective Potential, ISCO & Star S99 Orbit (Medium Q4)",
        description: `<p><span class="nao-points-tag">[Medium Q4 · 20 points]</span> In general relativity, the orbits of satellites around a massive object (like a black hole) are known as geodesics and do not obey all of Kepler's laws for orbits. However, for objects that are moving at non-relativistic speeds, we can analyze the orbit using classical mechanics, with a corrective term added to Newton's Law of gravity. In this case, the potential energy of an object in orbit around a black hole is:</p>
<p>$$ V_s(r) = -\\frac{GMm}{r} - \\frac{GML^2}{c^2 m r^3} $$</p>
<p>where \\(M\\) and \\(m\\) are the masses of the black hole and the object respectively, \\(c\\) is the speed of light, \\(L\\) is the angular momentum of the object in orbit, and \\(r\\) is the distance of that object from the black hole. Likewise, the gravitational force from a black hole has magnitude:</p>
<p>$$ F_s(r) = \\frac{GMm}{r^2} + \\frac{3GML^2}{c^2 m r^4} $$</p>
<p>You may assume that both conservation of energy and conservation of angular momentum hold in this regime.</p>
<div class="nao-subpart"><strong>(a)</strong> Argue which of Kepler's laws are still true.</div>
<div class="nao-subpart"><strong>(b)</strong> Calculate the radius of a stable circular orbit with an angular momentum \\(L\\) (you will get two solutions; the stable orbit generates the classical result under the proper limits).</div>
<div class="nao-subpart"><strong>(c)</strong> What is the radius, \\(R_{\\text{ISCO}}\\), of the innermost stable circular orbit (the smallest stable circular orbit) for a black hole of mass \\(M\\)? What is the numerical value of \\(R_{\\text{ISCO}}\\) for Sagittarius A*, which has mass \\(3.6 \\times 10^6\\ M_\\odot\\)?</div>
<div class="nao-subpart"><strong>(d)</strong> Suppose we discovered a new star orbiting Sagittarius A*, S99, that has a periapsis of \\(10\\,R_{\\text{ISCO}}\\) and an apoapsis of \\(16\\text{ AU}\\). Find the magnitude of velocity of S99 at both periapsis and apoapsis.</div>`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 16px;">Concept: Schwarzschild effective potential, stability of circular orbits, Innermost Stable Circular Orbit (\\(R_{\\text{ISCO}} = 6GM/c^2\\)), and apsidal energy conservation.</p>
<img src="assets/img/figures/usaaao_nao/p9_usaaao_nao_2020_sol.svg" alt="USAAAO NAO 2020 P9 Solution — Schwarzschild Effective Potential, ISCO &amp; Star S99" class="user-diagram" onclick="window.openImageModal(this)">
<p><strong>Part (a): Validity of Kepler's Laws</strong></p>
<ul>
    <li><strong>Kepler's Second Law (Equal Areas) STILL HOLDS:</strong> Because the force \\(\\vec{F}_s(r)\\) is purely radial (central force, zero torque \\(\\vec{\\tau} = \\vec{r}\\times\\vec{F}_s = 0\\)), angular momentum \\(L = mr^2\\dot{\\theta}\\) is strictly conserved, so the areal velocity \\(\\frac{dA}{dt} = \\frac{L}{2m}\\) remains constant.</li>
    <li><strong>Kepler's First &amp; Third Laws FAIL:</strong> The extra \\(-1/r^3\\) potential term breaks the inverse-square symmetry, causing bound orbits to precess (non-closed rosettes rather than closed ellipses) and altering the period–semi-major-axis relation.</li>
</ul>
<p><strong>Part (b): Stable Circular Orbit Radius</strong></p>
<p>Equating centripetal force \\(\\frac{L^2}{mr^3}\\) to the inward radial force \\(F_s(r)\\):</p>
<p>$$ \\frac{L^2}{mr^3} = \\frac{GMm}{r^2} + \\frac{3GML^2}{c^2 m r^4} \\implies r^2 - \\frac{L^2}{GMm^2} r + \\frac{3L^2}{m^2 c^2} = 0 $$</p>
<p>Solving via the quadratic formula yields two circular-orbit roots:</p>
<p>$$ r_\\pm = \\frac{L^2}{2GMm^2}\\left(1 \\pm \\sqrt{1 - \\frac{12 G^2 M^2 m^2}{L^2 c^2}}\\right) $$</p>
<p>In the Newtonian limit \\(c \\to \\infty\\), \\(r_+ \\to \\frac{L^2}{GMm^2}\\) (the classical circular orbit, local minimum of \\(V_{\\text{eff}}\\)), while \\(r_- \\to 0\\) (local maximum, unstable). Thus, the stable circular orbit is:</p>
<p>$$ \\mathbf{r_{\\text{stable}} = \\frac{L^2}{2GMm^2}\\left(1 + \\sqrt{1 - \\frac{12 G^2 M^2 m^2}{L^2 c^2}}\\right)} $$</p>
<p><strong>Part (c): Innermost Stable Circular Orbit (\\(R_{\\text{ISCO}}\\))</strong></p>
<p>Real circular orbits exist only when the discriminant is non-negative, with the minimum radius occurring where the discriminant vanishes (\\(L_{\\min}^2 = \\frac{12 G^2 M^2 m^2}{c^2}\\)):</p>
<p>$$ R_{\\text{ISCO}} = \\frac{L_{\\min}^2}{2GMm^2} = \\mathbf{\\frac{6GM}{c^2}} = 3 R_s $$</p>
<p>For Sagittarius A* (\\(M = 3.6 \\times 10^6\\ M_\\odot = 7.159 \\times 10^{36}\\text{ kg}\\)):</p>
<p>$$ R_{\\text{ISCO}} = \\frac{6(6.674 \\times 10^{-11})(7.159 \\times 10^{36})}{(2.998 \\times 10^8)^2} = \\mathbf{3.19 \\times 10^{10}\\text{ m} \\approx 0.213\\text{ AU}} \\quad (\\text{official key: } 3.20 \\times 10^{10}\\text{ m} \\approx 0.21\\text{ AU}) $$</p>
<p><strong>Part (d): Velocities of Star S99 at Periapsis &amp; Apoapsis</strong></p>
<p>At both periapsis (\\(r_1 = 10\\,R_{\\text{ISCO}} = 2.132\\text{ AU}\\)) and apoapsis (\\(r_2 = 16\\text{ AU}\\)), the radial velocity vanishes (\\(\\dot{r} = 0\\)), so \\(v_1 = l/r_1\\) and \\(v_2 = l/r_2\\) where \\(l = L/m\\) is the specific angular momentum. Equating total specific energy \\(\\varepsilon = \\frac{l^2}{2r^2} - \\frac{GM}{r} - \\frac{GMl^2}{c^2 r^3}\\) at \\(r_1\\) and \\(r_2\\) (with \\(R_s = 2GM/c^2 = R_{\\text{ISCO}}/3 = 0.0711\\text{ AU}\\)):</p>
<p>$$ \\frac{l^2}{2}\\left(\\frac{1}{r_1^2} - \\frac{1}{r_2^2}\\right) - \\frac{GM l^2}{c^2}\\left(\\frac{1}{r_1^3} - \\frac{1}{r_2^3}\\right) = GM\\left(\\frac{1}{r_1} - \\frac{1}{r_2}\\right) $$</p>
<p>$$ l^2 = \\frac{R_s c^2\\left(\\frac{1}{r_1} - \\frac{1}{r_2}\\right)}{\\left(\\frac{1}{r_1^2} - \\frac{1}{r_2^2}\\right) - R_s\\left(\\frac{1}{r_1^3} - \\frac{1}{r_2^3}\\right)} $$</p>
<p>Evaluating with \\(R_s = 0.0711\\text{ AU}\\), \\(r_1 = 2.132\\text{ AU}\\), and \\(r_2 = 16\\text{ AU}\\) gives \\(l = 0.372\\,c\\cdot\\text{AU}\\) (using rounded \\(R_s = 0.07\\text{ AU}, r_1 = 2.1\\text{ AU}\\): \\(l \\approx 0.36\\,c\\cdot\\text{AU}\\)):</p>
<ul>
    <li><strong>Periapsis speed:</strong> \\(v_1 = l/r_1 = \\mathbf{0.174c = 5.23 \\times 10^7\\text{ m/s}}\\) <em>(official key with rounded \\(r_1 = 2.1\\text{ AU}\\): \\(0.171c = 5.19 \\times 10^7\\text{ m/s}\\))</em>.</li>
    <li><strong>Apoapsis speed:</strong> \\(v_2 = l/r_2 = \\mathbf{0.0233c = 6.97 \\times 10^6\\text{ m/s}}\\) <em>(official key: \\(0.022c = 6.82 \\times 10^6\\text{ m/s}\\))</em>.</li>
</ul>`
    },
    {
        uniqueId: "p10_usaaao_nao_2020",
        id: "P10",
        competition: "USAAAO",
        year: 2020,
        round: "NAO / Second Round",
        format: "free-response",
        module: "T4",
        moduleName: "Stellar Parameters and Spectral Classification",
        difficultyClass: "medium",
        icon: "fire",
        difficultyText: "6.8 / 10.0",
        title: "Interstellar Extinction, Ballesteros Temperature & Photometry Table (Medium Q5)",
        description: `<p><span class="nao-points-tag">[Medium Q5 · 15 points]</span> The following table gives the numerical values for some physical properties of four stars. The quantities that are affected by, i.e. include the effects of, interstellar extinction are marked with a star (\\(*\\)). You may consider that all stars are black bodies. The temperature of a star can be calculated directly from its \\(B - V\\) index, by using Ballesteros' formula:</p>
<p>$$ T_{\\text{eff}} = f(B - V) = 4600\\left(\\frac{1}{0.92(B - V) + 1.7} + \\frac{1}{0.92(B - V) + 0.62}\\right)\\text{ K} $$</p>
<p>Determine the numerical values of all the other physical characteristics presented in the given table. For full credit, show your full work by writing all the mathematical expressions used in the calculation. <em>Hint: You might use the empirical relation \\(\\frac{A_V}{E_{B-V}} = 3.2\\).</em></p>
<div class="nao-table-wrap">
<table class="nao-table">
<thead><tr><th>Physical Quantity</th><th>\\(\\kappa\\) Velorum</th><th>\\(\\beta\\) Tauri</th><th>Sirius A</th><th>Sun</th></tr></thead>
<tbody>
<tr><td>Annual Parallax \\(p^*\\ (10^{-3}\\text{ arcsec})\\)</td><td>6.05</td><td>24.89</td><td>379.2</td><td>—</td></tr>
<tr><td>Distance to Sun \\(\\Delta^*\\ (\\text{pc})\\)</td><td></td><td></td><td></td><td>—</td></tr>
<tr><td>Interstellar Extinction \\(A_V\\ (\\text{mag})\\)</td><td>0.20</td><td>0.08</td><td>Negligible</td><td>—</td></tr>
<tr><td>\\(10^{0.2\\,A_V}\\)</td><td></td><td></td><td></td><td>—</td></tr>
<tr><td>Distance to Sun \\(\\Delta\\ (\\text{pc})\\)</td><td></td><td></td><td></td><td>\\(4.85 \\times 10^{-6}\\)</td></tr>
<tr><td>Annual Parallax \\(p\\ (10^{-3}\\text{ arcsec})\\)</td><td></td><td></td><td></td><td></td></tr>
<tr><td>Distance Modulus \\(\\mu = m - M\\)</td><td></td><td></td><td></td><td></td></tr>
<tr><td>Visual apparent magnitude \\(m^*\\ (\\text{mag})\\)</td><td>2.86</td><td>1.68</td><td>-1.47</td><td>-26.73</td></tr>
<tr><td>Visual apparent magnitude \\(m\\ (\\text{mag})\\)</td><td></td><td></td><td></td><td></td></tr>
<tr><td>Visual absolute magnitude \\(M_V\\ (\\text{mag})\\)</td><td></td><td></td><td></td><td></td></tr>
<tr><td>Color Index \\((B-V)^*\\ (\\text{mag})\\)</td><td>-0.14</td><td>-0.06</td><td>+0.01</td><td>+0.65</td></tr>
<tr><td>Extinction \\(E_{B-V}\\ (\\text{mag})\\)</td><td></td><td></td><td></td><td></td></tr>
<tr><td>Color Index \\((B-V)\\ (\\text{mag})\\)</td><td></td><td></td><td></td><td></td></tr>
<tr><td>Effective Temperature \\(T_{\\text{eff}}\\ (\\text{K})\\)</td><td></td><td></td><td></td><td></td></tr>
<tr><td>Peak Wavelength \\(\\lambda_m\\ (\\text{nm})\\)</td><td></td><td></td><td></td><td></td></tr>
<tr><td>Radius \\((R_\\odot)\\)</td><td>9.10</td><td>4.60</td><td>1.71</td><td>1.00</td></tr>
<tr><td>Total Luminosity \\((L_\\odot)\\)</td><td></td><td></td><td></td><td>1.00</td></tr>
<tr><td>Absolute Bolometric Magnitude \\(M_{\\text{bol}}\\ (\\text{mag})\\)</td><td></td><td></td><td></td><td>4.64</td></tr>
<tr><td>Bolometric Correction \\(\\text{BC}_V\\ (\\text{mag})\\)</td><td></td><td></td><td></td><td>-0.20</td></tr>
</tbody>
</table>
</div>`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 16px;">Concept: Interstellar extinction correction to photometric distance/magnitude/color, Ballesteros' \\(T_{\\text{eff}}(B-V)\\) formula, Wien's law, Stefan–Boltzmann luminosity, and bolometric correction.</p>
<img src="assets/img/figures/usaaao_nao/p10_usaaao_nao_2020_sol.svg" alt="USAAAO NAO 2020 P10 Solution — Ballesteros Temperature Curve &amp; Four-Star H–R Placement" class="user-diagram" onclick="window.openImageModal(this)">
<p><strong>Governing Equations:</strong></p>
<ul>
    <li>Extinction-affected photometric distance &amp; de-reddened distance (following the problem's convention): \\(\\Delta^* = 1/p^*\\), \\(m^* = m + A_V \\implies m = m^* - A_V\\), \\(\\Delta = \\Delta^* \\cdot 10^{-0.2 A_V}\\), and \\(p = 1/\\Delta\\).</li>
    <li>Distance modulus &amp; absolute visual magnitude: \\(\\mu = 5\\log_{10}\\Delta - 5\\), \\(M_V = m - \\mu\\).</li>
    <li>Color excess &amp; intrinsic color: \\(E_{B-V} = A_V / 3.2\\), \\((B-V) = (B-V)^* - E_{B-V}\\).</li>
    <li>Temperature &amp; Wien peak: \\(T_{\\text{eff}} = 4600\\left(\\frac{1}{0.92(B-V)+1.7} + \\frac{1}{0.92(B-V)+0.62}\\right)\\text{ K}\\), \\(\\lambda_m = b/T_{\\text{eff}}\\) (\\(b = 2.898 \\times 10^6\\text{ nm}\\cdot\\text{K}\\)).</li>
    <li>Luminosity, bolometric magnitude &amp; bolometric correction: \\(L/L_\\odot = (R/R_\\odot)^2(T_{\\text{eff}}/T_\\odot)^4\\), \\(M_{\\text{bol}} = 4.64 - 2.5\\log_{10}(L/L_\\odot)\\), \\(\\text{BC}_V = M_{\\text{bol}} - M_V\\).</li>
</ul>
<p><strong>Completed Photometry Table (Exact Verified Values):</strong></p>
<div class="nao-table-wrap">
<table class="nao-table">
<thead><tr><th>Physical Quantity</th><th>\\(\\kappa\\) Velorum</th><th>\\(\\beta\\) Tauri</th><th>Sirius A</th><th>Sun</th></tr></thead>
<tbody>
<tr><td>\\(p^*\\ (\\text{mas})\\)</td><td>6.05</td><td>24.89</td><td>379.2</td><td>—</td></tr>
<tr><td>\\(\\Delta^*\\ (\\text{pc})\\)</td><td>165.29</td><td>40.18</td><td>2.64</td><td>—</td></tr>
<tr><td>\\(A_V\\ (\\text{mag})\\)</td><td>0.20</td><td>0.08</td><td>Negligible (0)</td><td>—</td></tr>
<tr><td>\\(10^{0.2\\,A_V}\\)</td><td>1.096 (1.10)</td><td>1.038 (1.04)</td><td>1.00</td><td>—</td></tr>
<tr><td>\\(\\Delta\\ (\\text{pc})\\)</td><td>150.7 (150.3)</td><td>38.72 (38.63)</td><td>2.64</td><td>\\(4.85 \\times 10^{-6}\\)</td></tr>
<tr><td>\\(p\\ (\\text{mas})\\)</td><td>6.63 (6.66)</td><td>25.82 (25.88)</td><td>379.2</td><td>\\(2.06 \\times 10^8\\)</td></tr>
<tr><td>\\(\\mu = m - M\\)</td><td>5.89</td><td>2.94 (2.93)</td><td>-2.89</td><td>-31.57</td></tr>
<tr><td>\\(m^*\\ (\\text{mag})\\)</td><td>2.86</td><td>1.68</td><td>-1.47</td><td>-26.73</td></tr>
<tr><td>\\(m\\ (\\text{mag})\\)</td><td><strong>2.66</strong>*</td><td>1.60</td><td>-1.47</td><td><strong>-26.73</strong>*</td></tr>
<tr><td>\\(M_V\\ (\\text{mag})\\)</td><td><strong>-3.23</strong>*</td><td>-1.34 (-1.33)</td><td>1.42</td><td>4.84</td></tr>
<tr><td>\\((B-V)^*\\ (\\text{mag})\\)</td><td>-0.14</td><td>-0.06</td><td>+0.01</td><td>+0.65</td></tr>
<tr><td>\\(E_{B-V}\\ (\\text{mag})\\)</td><td>0.0625</td><td>0.025</td><td>Negligible (0)</td><td>—</td></tr>
<tr><td>\\((B-V)\\ (\\text{mag})\\)</td><td>-0.2025</td><td>-0.085</td><td>+0.01</td><td>+0.65</td></tr>
<tr><td>\\(T_{\\text{eff}}\\ (\\text{K})\\)</td><td>13645 (13616)</td><td>11327 (11270)</td><td>10002 (9936)</td><td>5778 (5750)</td></tr>
<tr><td>\\(\\lambda_m\\ (\\text{nm})\\)</td><td>212.4 (220.0)</td><td>255.8 (266.2)</td><td>289.7 (301.9)</td><td>501.5 (521.7)</td></tr>
<tr><td>Radius \\((R_\\odot)\\)</td><td>9.10</td><td>4.60</td><td>1.71</td><td>1.00</td></tr>
<tr><td>Luminosity \\((L_\\odot)\\)</td><td>2575 (2350)</td><td>312 (277)</td><td>26.3 (23)</td><td>1.00</td></tr>
<tr><td>\\(M_{\\text{bol}}\\ (\\text{mag})\\)</td><td>-3.89 (-3.79)</td><td>-1.60 (-1.48)</td><td>+1.09 (+1.21)</td><td>4.64</td></tr>
<tr><td>\\(\\text{BC}_V\\ (\\text{mag})\\)</td><td><strong>-0.66</strong>*</td><td>-0.26 (-0.15)</td><td>-0.33 (-0.20)</td><td>-0.20</td></tr>
</tbody>
</table>
</div>
<p><em>*Official Key Audit Note: Values in parentheses reflect intermediate rounding in the published USAAAO 2020 table (which also used \\(b \\approx 3.0 \\times 10^6\\text{ nm}\\cdot\\text{K}\\) for \\(\\lambda_m\\)). Note three minor print typos in the official PDF table: \\(\\kappa\\) Vel's \\(m = 2.86 - 0.20 = 2.66\\) was misprinted as \\(2.26\\) (propagating to \\(M_V = -3.63\\), \\(\\text{BC} = -0.16\\)), the Sun's \\(m = -26.73\\) was misprinted as \\(-27.73\\), and the Sun's parallax \\(1/(4.85\\times 10^{-6}\\text{ pc}) = 2.06\\times 10^8\\text{ mas}\\) was misprinted as \\(286.05\\). Note also that real trigonometric parallax is unaffected by dust; the problem treats \\(p^*\\) as an effective photometric parallax for the exercise.</em></p>`
    },
    {
        uniqueId: "p11_usaaao_nao_2020",
        id: "P11",
        competition: "USAAAO",
        year: 2020,
        round: "NAO / Second Round",
        format: "free-response",
        module: "T7",
        moduleName: "Stellar Evolution",
        difficultyClass: "hard",
        icon: "fire",
        difficultyText: "8.6 / 10.0",
        title: "Globular Cluster M15 Color-Magnitude Diagram, Turnoff Age & Salpeter IMF (Long Q1)",
        description: `<p><span class="nao-points-tag">[Long Q1 · 30 points]</span> M15 is a globular cluster in the constellation Pegasus. The Hertzsprung–Russell diagram (apparent visual magnitude versus color index) of the cluster is shown in Figure 1. Considering that the mass (\\(M\\))–luminosity (\\(L\\)) relation for main sequence stars is given by \\(\\frac{L}{M^3} = \\text{constant}\\), answer the following questions. In this problem, ignore the interstellar reddening and dust extinction effects.</p>
<img src="assets/img/USAAAO_NAO_2020/P11_fig1_USAAAO_NAO_2020.jpeg" class="problem-diagram" onclick="window.openImageModal(this)" alt="USAAAO NAO 2020 P11 Figure 1 HR Diagram for Globular Cluster M15">
<div class="nao-subpart"><strong>(a)</strong> Given that all the stars are formed at the same time, estimate the age of the globular cluster. The color index of the Sun (\\((B - V)_\\odot\\)) is \\(0.65\\) and its lifetime on the main sequence is \\(10\\text{ billion years}\\).</div>
<div class="nao-subpart"><strong>(b)</strong> Estimate the distance of this globular cluster from the Earth. Give the answer in parsec. The absolute visual magnitude of the Sun is \\(4.83\\).</div>
<div class="nao-subpart"><strong>(c)</strong> Given that stars spend about \\(10\\%\\) of their main-sequence lifetime in the post main sequence phase, find the mass of the most massive star in the post main sequence stage.</div>
<div class="nao-subpart"><strong>(d)</strong> The number of stars in the mass range of \\((M_1, M_2)\\) can be written as:
$$ N(M_1 \\le M \\le M_2) = A\\left(M_1^{-1.35} - M_2^{-1.35}\\right) $$
where \\(A\\) is a constant and \\(M_1, M_2\\) are in units of solar masses. Assuming that the number of stars in the post main sequence phase is \\(515\\), calculate the value of constant \\(A\\).</div>
<div class="nao-subpart"><strong>(e)</strong> M15 is one of the most densely packed globular clusters such that in a visual band (\\(\\lambda \\approx 5500\\text{ \\AA}\\)) image of M15 taken by a telescope with diameter of \\(10\\text{ cm}\\), the stars at the center of the cluster cannot be resolved. Estimate the minimum number of stars in this cluster. The angular diameter of M15 is \\(12.3\\text{ arcminutes}\\). Assume that the number density of stars is constant within the cluster.</div>
<div class="nao-subpart"><strong>(f)</strong> Use your answers from parts (d) and (e) to estimate the mass of the lowest possible mass star in this cluster. For this part, assume that the mass of the most massive star in the cluster is \\(20\\ M_\\odot\\).</div>`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 16px;">Concept: Main-sequence turnoff age dating, photometric distance modulus, post-MS evolutionary timescale, Salpeter IMF normalization, and line-of-sight confusion-limit crowding.</p>
<img src="assets/img/figures/usaaao_nao/p11_usaaao_nao_2020_sol.svg" alt="USAAAO NAO 2020 P11 Solution — M15 Cumulative Salpeter IMF &amp; Confusion Limit" class="user-diagram" onclick="window.openImageModal(this)">
<p><strong>Part (a): Turnoff Age of M15</strong></p>
<p>Reading from Figure 1:</p>
<ul>
    <li>A Sun-like main-sequence star at \\((B-V)_\\odot = 0.65\\) has apparent visual magnitude \\(V_\\odot \\approx 21.4\\).</li>
    <li>The main-sequence turnoff (MSTO) occurs at \\(V_t \\approx 19.3\\) (around \\(B-V \\approx 0.45\\)).</li>
</ul>
<p>Assuming identical distances and bolometric corrections, the luminosity ratio between a turnoff star and a Sun-like star is:</p>
<p>$$ \\frac{L_t}{L_\\odot} = 10^{0.4(V_\\odot - V_t)} = 10^{0.4(21.4 - 19.3)} = 10^{0.84} \\approx 6.92 \\approx 7 $$</p>
<p>With \\(L \\propto M^3 \\implies M \\propto L^{1/3}\\), the main-sequence lifetime scales as \\(\\tau_{\\text{MS}} \\propto M/L \\propto L^{-2/3}\\). Therefore, the estimated cluster age is:</p>
<p>$$ t_{\\text{cluster}} = \\tau_\\odot \\left(\\frac{L_t}{L_\\odot}\\right)^{-2/3} = (10\\text{ Gyr}) \\times 7^{-2/3} \\approx \\mathbf{2.7\\text{ billion years}} $$</p>
<p><em>(Note: M15 is actually an ancient, very metal-poor globular cluster of age \\(\\sim 12\\text{--}13\\text{ Gyr}\\); neglecting metal-poor blueward color shifts and reddening causes the naive solar-color comparison to underestimate the age.)</em></p>
<p><strong>Part (b): Distance to M15</strong></p>
<p>From the Sun-like main-sequence stars (\\(V_\\odot = 21.4\\), \\(M_{V,\\odot} = 4.83\\)), the distance modulus is \\(\\mu = 21.4 - 4.83 = 16.57\\):</p>
<p>$$ d = 10 \\times 10^{16.57/5}\\text{ pc} = 10^{4.314}\\text{ pc} \\approx \\mathbf{2.06 \\times 10^4\\text{ pc} \\approx 20\\text{ kpc}} $$</p>
<p><em>(Ignoring interstellar extinction and metal-poor subdwarf faintness overestimates M15's true \\(\\approx 10\\text{ kpc}\\) distance.)</em></p>
<p><strong>Part (c): Most Massive Star Still in the Post-Main-Sequence Phase</strong></p>
<p>A star just ending its post-MS phase at \\(t_{\\text{cluster}} = 2.7\\text{ Gyr}\\) has total lifetime \\(1.10\\,\\tau_{\\text{MS}} = 2.7\\text{ Gyr}\\), so its main-sequence lifetime was \\(\\tau_{\\text{MS}} = \\frac{2.7}{1.10} = 2.45\\text{ Gyr}\\). Since \\(\\tau_{\\text{MS}} \\propto M/L \\propto M^{-2}\\):</p>
<p>$$ M_{\\max,\\text{post-MS}} = \\left(\\frac{2.45\\text{ Gyr}}{10\\text{ Gyr}}\\right)^{-1/2} M_\\odot \\approx \\mathbf{2.02\\ M_\\odot} $$</p>
<p><strong>Part (d): IMF Normalization Constant \\(A\\)</strong></p>
<p>The turnoff star mass is \\(M_t = (L_t/L_\\odot)^{1/3} = 7^{1/3} \\approx 1.913\\ M_\\odot\\). Setting \\(N(M_t \\le M \\le M_{\\max,\\text{post-MS}}) = 515\\):</p>
<p>$$ A = \\frac{515}{1.91^{-1.35} - 2.02^{-1.35}} = \\frac{515}{0.4175 - 0.3871} \\approx \\mathbf{1.69 \\times 10^4} \\quad (16{,}945) $$</p>
<p><strong>Part (e): Minimum Number of Stars from Central Confusion Limit</strong></p>
<p>The Rayleigh angular resolution of the \\(D = 0.10\\text{ m}\\) telescope at \\(\\lambda = 550\\text{ nm}\\) is:</p>
<p>$$ \\theta = 1.22\\frac{\\lambda}{D} = 1.22\\,\\frac{5.5 \\times 10^{-7}}{0.10} = 6.71 \\times 10^{-6}\\text{ rad} = 1.38'' $$</p>
<p>For stars at the center of the uniform spherical cluster (angular radius \\(R = 12.3'/2 = 369''\\)) to be unresolved, a sightline cylinder of length \\(2R\\) and diameter \\(\\theta\\) passing through the center must contain at least \\(2\\) stars. Equating the cylinder's number density to the cluster's uniform number density:</p>
<p>$$ \\frac{2}{2R \\cdot \\frac{\\pi \\theta^2}{4}} = \\frac{N_{\\min}}{\\frac{4}{3}\\pi R^3} \\implies N_{\\min} = \\frac{16}{3}\\left(\\frac{R}{\\theta}\\right)^2 = \\frac{16}{3}\\left(\\frac{369''}{1.38''}\\right)^2 \\approx \\mathbf{3.8 \\times 10^5\\text{ stars}} $$</p>
<p><strong>Part (f): Minimum Stellar Mass in the Cluster</strong></p>
<p>Setting \\(N(M_{\\min} \\le M \\le 20\\ M_\\odot) = N_{\\min} = 3.8 \\times 10^5\\) with \\(A \\approx 1.695 \\times 10^4\\):</p>
<p>$$ M_{\\min}^{-1.35} = \\frac{N_{\\min}}{A} + 20^{-1.35} = \\frac{3.8 \\times 10^5}{1.695 \\times 10^4} + 0.0175 \\approx 22.44 $$</p>
<p>$$ M_{\\min} = (22.44)^{-1/1.35} M_\\odot \\approx \\mathbf{0.10\\ M_\\odot} $$</p>`
    },
    {
        uniqueId: "p12_usaaao_nao_2020",
        id: "P12",
        competition: "USAAAO",
        year: 2020,
        round: "NAO / Second Round",
        format: "free-response",
        module: "T5",
        moduleName: "Stellar Structure and Atmospheres",
        difficultyClass: "hard",
        icon: "fire",
        difficultyText: "8.4 / 10.0",
        title: "Solar HMI Magnetograms, Hale Polarity Cycle & Sunspot Geometry (Long Q2)",
        description: `<p><span class="nao-points-tag">[Long Q2 · 25 points]</span> Figure 2 shows two magnetograms of the Sun taken with the Helioseismic and Magnetic Imager (HMI) at the Solar Dynamics Observatory (SDO) towards the end of January 2020. The picture on the left was taken three days after the image on the right.</p>
<img src="assets/img/USAAAO_NAO_2020/P12_fig1_USAAAO_NAO_2020.jpeg" class="problem-diagram" onclick="window.openImageModal(this)" alt="USAAAO NAO 2020 P12 Figure 2 Solar Magnetograms Taken End of Jan 2020">
<div class="nao-subpart"><strong>(a)</strong> Select the pair of images (numbered from I to V below) in which the lines are drawn at the Sun's Equator and the Xs correspond to the position of each sunspot 4 days before the pictures were taken.</div>
<p><strong>Option I:</strong></p>
<img src="assets/img/USAAAO_NAO_2020/P12_fig2_USAAAO_NAO_2020.jpeg" class="problem-diagram" onclick="window.openImageModal(this)" alt="USAAAO NAO 2020 P12 Option I">
<p><strong>Option II:</strong></p>
<img src="assets/img/USAAAO_NAO_2020/P12_fig3_USAAAO_NAO_2020.jpeg" class="problem-diagram" onclick="window.openImageModal(this)" alt="USAAAO NAO 2020 P12 Option II">
<p><strong>Option III:</strong></p>
<img src="assets/img/USAAAO_NAO_2020/P12_fig4_USAAAO_NAO_2020.jpeg" class="problem-diagram" onclick="window.openImageModal(this)" alt="USAAAO NAO 2020 P12 Option III">
<p><strong>Option IV:</strong></p>
<img src="assets/img/USAAAO_NAO_2020/P12_fig5_USAAAO_NAO_2020.jpeg" class="problem-diagram" onclick="window.openImageModal(this)" alt="USAAAO NAO 2020 P12 Option IV">
<p><strong>Option V:</strong></p>
<img src="assets/img/USAAAO_NAO_2020/P12_fig6_USAAAO_NAO_2020.jpeg" class="problem-diagram" onclick="window.openImageModal(this)" alt="USAAAO NAO 2020 P12 Option V">
<div class="nao-subpart"><strong>(b)</strong> Estimate the absolute value of the latitude of both sunspots in Figure 2.</div>
<div class="nao-subpart"><strong>(c)</strong> Figure 3 is a magnetogram of the Sun in normal activity. It is possible to notice that the sunspots have different orientations in different hemispheres. In one of the hemispheres, each spot has the white part on the left and the black one on the right, and vice-versa. However, this is not the case for the images presented in Figure 2. Suggest an explanation for the anomaly on the images in Figure 2.</div>
<img src="assets/img/USAAAO_NAO_2020/P12_fig7_USAAAO_NAO_2020.jpeg" class="problem-diagram" onclick="window.openImageModal(this)" alt="USAAAO NAO 2020 P12 Figure 3 Sun in Normal Activity">
<div class="nao-subpart"><strong>(d)</strong> Assume for the sake of simplicity that a specific sunspot has a shape very similar to that of a spherical triangle. The sides of the triangle are equal to \\(0.176^\\circ\\), \\(0.0981^\\circ\\), and \\(0.201^\\circ\\). Calculate the value of the three internal angles in degrees.</div>
<p>For the following parts, assume that this sunspot is centered at \\(7.89^\\circ\\) South and \\(51.74^\\circ\\) East of the center of the Solar disk for an observer on Earth.</p>
<div class="nao-subpart"><strong>(e)</strong> For an observer on Earth, what is the ratio between the area of the Solar disk and the observed area of the sunspot? Note that the required ratio is between the areas observed by someone on Earth, not the ratio between the actual areas. The area of a spherical triangle is equal to \\(\\pi R^2 E / 180^\\circ\\), in which the spherical excess \\(E\\) (in degrees) is equal to the sum of the internal angles minus \\(180^\\circ\\) and \\(R\\) is the radius of the sphere on which the spherical triangle lies.</div>
<div class="nao-subpart"><strong>(f)</strong> If an observer on Earth uses a huge \\(f/5\\) telescope with a focal length of \\(13\\text{ m}\\) to look at this sunspot, will it be possible to resolve it? Visible light is centered at \\(550\\text{ nm}\\).</div>
<div class="nao-subpart"><strong>(g)</strong> The Sun generates its luminosity by converting Hydrogen into Helium in the proton–proton chain. In the most energetic branch of the chain, 4 protons fuse into a helium nucleus. Considering that only \\(10\\%\\) of the solar mass can be converted into energy <em>(i.e. \\(10\\%\\) of the Sun's hydrogen mass participates in core fusion)</em>, calculate the time that the Sun spends in the Main Sequence.</div>`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 16px;">Concept: Solar rotation direction &amp; heliographic latitude from HMI magnetograms, Hale's magnetic polarity cycle transition (Cycle 24→25), spherical trigonometry, foreshortening, diffraction limit, and solar nuclear timescale.</p>
<img src="assets/img/figures/usaaao_nao/p12_usaaao_nao_2020_sol.svg" alt="USAAAO NAO 2020 P12 Solution — Solar Disk Foreshortening &amp; Heliographic Sunspot Geometry" class="user-diagram" onclick="window.openImageModal(this)">
<p><strong>Part (a): Solar Equator &amp; Sunspot Motion</strong></p>
<p>Comparing the earlier (right) image to the later (left, +3 days) image, both sunspot groups drift diagonally upward-left across the tilted solar disk—defining the direction of solar rotation (parallel to the solar equator). Tracing 4 days earlier moves each sunspot backward along the parallel of latitude (downward-right), which matches <strong>Option III</strong>.</p>
<p><strong>Part (b): Sunspot Latitude</strong></p>
<p>Measuring each active region's perpendicular distance \\(y\\) from the drawn equator line relative to the solar disk radius \\(R_\\odot\\) gives \\(\\sin|\\phi| \\approx y / R_\\odot \\approx 0.44\\text{--}0.48\\), yielding a heliographic latitude of approximately \\(\\mathbf{26^\\circ\\text{--}29^\\circ}\\) (consistent with newly emerging high-latitude Cycle 25 sunspots; official rubric accepts \\(26^\\circ\\text{--}29^\\circ\\) for full credit, \\(25^\\circ\\) or \\(30^\\circ\\) for half credit).</p>
<p><strong>Part (c): Polarity Anomaly Explanation</strong></p>
<p>Every \\(\\sim 11\\text{ years}\\) (the Schwabe sunspot cycle, half of the 22-year Hale magnetic cycle), the Sun's global dipole magnetic field reverses polarity, flipping the leading/trailing magnetic polarity of bipolar sunspot groups in each hemisphere. January 2020 coincided with the solar minimum transition between Solar Cycle 24 and Solar Cycle 25, when old-cycle and new-cycle active regions (with opposite polarities, or newly reversed groups emerging across the transition) coexist temporarily.</p>
<p><strong>Part (d): Internal Angles of the Spherical Triangle</strong></p>
<p>Let \\(a = 0.176^\\circ\\), \\(b = 0.0981^\\circ\\), and \\(c = 0.201^\\circ\\). Applying the spherical law of cosines:</p>
<p>$$ \\cos A = \\frac{\\cos a - \\cos b\\cos c}{\\sin b\\sin c} = \\frac{\\cos(0.176^\\circ) - \\cos(0.0981^\\circ)\\cos(0.201^\\circ)}{\\sin(0.0981^\\circ)\\sin(0.201^\\circ)} \\implies \\mathbf{A = 61.11699^\\circ} $$</p>
<p>Similarly (or via the spherical law of sines \\(\\frac{\\sin A}{\\sin a} = \\frac{\\sin C}{\\sin c} = \\frac{\\sin B}{\\sin b}\\)):</p>
<p>$$ \\mathbf{C = 89.67051^\\circ} \\quad (\\text{opposite } 0.201^\\circ), \\qquad \\mathbf{B = 29.21265^\\circ} \\quad (\\text{opposite } 0.0981^\\circ) $$</p>
<p><strong>Part (e): Observed Area Ratio (With Foreshortening)</strong></p>
<p>The spherical excess is:</p>
<p>$$ E = A + B + C - 180^\\circ = 61.11699^\\circ + 89.67051^\\circ + 29.21265^\\circ - 180^\\circ = 1.507 \\times 10^{-4\\,\\circ} $$</p>
<p>Thus the true surface area of the sunspot is \\(A_{\\text{surf}} = \\pi R_\\odot^2 \\frac{E}{180^\\circ} = 8.37 \\times 10^{-7}\\,\\pi R_\\odot^2\\) (note: a flat Euclidean triangle approximation \\(\\frac{1}{2} b c \\sin A\\) gives the exact same \\(8.37 \\times 10^{-7}\\,\\pi R_\\odot^2\\) without cancellation sensitivity).</p>
<p>For a sunspot located at latitude \\(\\phi = -7.89^\\circ\\) and central meridian distance \\(\\Delta\\lambda = 51.74^\\circ\\), the heliocentric angle \\(i\\) between the local surface normal and the Earth line of sight satisfies:</p>
<p>$$ \\cos i = \\cos(7.89^\\circ)\\cos(51.74^\\circ) = (0.9905)(0.6192) = 0.6134 \\quad (i = 52.16^\\circ) $$</p>
<p>The foreshortened projected area observed from Earth is \\(A_{\\text{obs}} = A_{\\text{surf}}\\cos i = 5.13 \\times 10^{-7}\\,\\pi R_\\odot^2\\). Therefore, the observed area ratio (sunspot-to-disk, as computed in the official solution) is:</p>
<p>$$ \\frac{A_{\\text{obs}}}{\\pi R_\\odot^2} = \\mathbf{5.13 \\times 10^{-7}} \\quad (\\text{or } 5.16 \\times 10^{-7}\\text{ with rounded } E;\\text{ inverse disk-to-spot ratio } \\approx 1.95 \\times 10^6) $$</p>
<p><strong>Part (f): Telescope Resolvability</strong></p>
<p>An \\(f/5\\) telescope with \\(f = 13\\text{ m}\\) has aperture diameter \\(D = 13/5 = 2.6\\text{ m}\\), giving Rayleigh angular resolution:</p>
<p>$$ \\theta = 1.22\\frac{\\lambda}{D} = 1.22\\,\\frac{5.5 \\times 10^{-7}\\text{ m}}{2.6\\text{ m}} = 2.58 \\times 10^{-7}\\text{ rad} $$</p>
<p>The linear length of the shortest side of the sunspot is \\(\\ell = R_\\odot \\cdot (0.0981^\\circ \\times \\frac{\\pi}{180^\\circ}) = 1.191 \\times 10^6\\text{ m}\\). Accounting for worst-case foreshortening (\\(\\cos i = 0.6134\\)), its projected size is \\(\\ell_c = 7.31 \\times 10^5\\text{ m}\\), subtending an angle from Earth of:</p>
<p>$$ \\alpha = \\frac{\\ell_c}{1\\text{ AU}} = \\frac{7.31 \\times 10^5\\text{ m}}{1.496 \\times 10^{11}\\text{ m}} = 4.89 \\times 10^{-6}\\text{ rad} $$</p>
<p>Since \\(\\alpha = 4.89 \\times 10^{-6}\\text{ rad} > \\theta = 2.58 \\times 10^{-7}\\text{ rad}\\), <strong>yes, it is easily possible to resolve the sunspot</strong>.</p>
<p><strong>Part (g): Solar Main-Sequence Lifetime</strong></p>
<p>In the proton–proton chain (\\(4\\,{}^1\\text{H} \\to {}^4\\text{He}\\)), the mass defect per reaction is \\(\\Delta m = 4(1.6725 \\times 10^{-27}) - 6.644 \\times 10^{-27} = 4.60 \\times 10^{-29}\\text{ kg}\\), giving nuclear conversion efficiency:</p>
<p>$$ f = \\frac{\\Delta m}{4m_p} = \\frac{4.60 \\times 10^{-29}}{6.690 \\times 10^{-27}} = 6.876 \\times 10^{-3} \\approx 0.7\\% $$</p>
<p>With \\(10\\%\\) of the Sun's mass participating in core hydrogen burning, the total mass converted to radiation is \\(\\Delta M = 0.10\\,f\\,M_\\odot = 1.368 \\times 10^{27}\\text{ kg}\\), releasing \\(E = \\Delta M c^2 = 1.229 \\times 10^{44}\\text{ J}\\). Dividing by \\(L_\\odot = 3.828 \\times 10^{26}\\text{ W}\\):</p>
<p>$$ \\tau_{\\text{MS}} = \\frac{E}{L_\\odot} = \\frac{1.229 \\times 10^{44}\\text{ J}}{3.828 \\times 10^{26}\\text{ W}} = 3.21 \\times 10^{17}\\text{ s} \\approx \\mathbf{1.02 \\times 10^{10}\\text{ years}} \\quad (\\approx 10\\text{ billion years}) $$</p>`
    }
];
