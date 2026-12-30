// js/data/usaaao_nao_2022.js
// Complete 2022 USAAAO National Astronomy Competition (NAO / Second Round)
// 9 Free-Response Problems: Short (P1–P5), Medium (P6–P7), Long (P8–P9) — 200 points total.

export const usaaao_nao_2022 = [
    {
        uniqueId: "p1_usaaao_nao_2022",
        id: "P1",
        competition: "USAAAO",
        year: 2022,
        round: "NAO / Second Round",
        format: "free-response",
        module: "T12",
        moduleName: "Cosmology and the Structure of the Universe",
        difficultyClass: "medium",
        icon: "fire",
        difficultyText: "5.5 / 10.0",
        title: "Lyman-Alpha Redshift and Hubble Distance (Short Q1)",
        description: `<p><span class="nao-points-tag">[Short Q1 · 10 points]</span> The energies of an electron in a hydrogen atom are given by</p>
<p>$$ E_n = -\\frac{13.606\\text{ eV}}{n^2} $$</p>
<p>where \\(n = 1, 2, 3, \\dots\\) represents the principal quantum number of the shell in which the electron is located.</p>
<p>The \\(\\text{Ly-}\\alpha\\) spectral line is produced when an electron transitions from the \\(n = 2\\) to the \\(n = 1\\) energy level. Astronomers observe that the wavelength of the \\(\\text{Ly-}\\alpha\\) line in a distant receding galaxy's emission spectrum is \\(\\Delta\\lambda = 7.13\\text{ nm}\\) greater than the value measured in a lab.</p>
<p>Calculate the object's approximate distance from us in \\(\\text{Mpc}\\) (assuming Hubble's constant \\(H_0 = 70\\text{ km/s/Mpc}\\)).</p>`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 16px;">Concept: Bohr hydrogen transition wavelength (\\(\\text{Ly-}\\alpha\\)), cosmological/Doppler redshift \\(z = \\Delta\\lambda / \\lambda_0\\), and Hubble's Law \\(v_r = H_0 d\\).</p>
<img src="assets/img/figures/usaaao_nao/p1_usaaao_nao_2022_sol.svg" alt="USAAAO NAO 2022 P1 Solution — Hydrogen Ly-α Transition &amp; Hubble Redshift Distance" class="user-diagram" onclick="window.openImageModal(this)">
<p><strong>Step 1: Laboratory Wavelength of the \\(\\text{Ly-}\\alpha\\) Line</strong></p>
<p>The photon energy emitted in the \\(n = 2 \\to n = 1\\) transition is:</p>
<p>$$ \\Delta E = E_2 - E_1 = (-13.606\\text{ eV})\\left(\\frac{1}{2^2} - \\frac{1}{1^2}\\right) = \\frac{3}{4}(13.606\\text{ eV}) = 10.2045\\text{ eV} = 1.6349 \\times 10^{-18}\\text{ J} $$</p>
<p>Using \\(\\lambda_0 = \\frac{hc}{\\Delta E}\\) with \\(h = 6.626 \\times 10^{-34}\\text{ J}\\cdot\\text{s}\\) and \\(c = 2.998 \\times 10^8\\text{ m/s}\\):</p>
<p>$$ \\lambda_0 = \\frac{(6.626 \\times 10^{-34})(2.998 \\times 10^8)}{1.6349 \\times 10^{-18}} \\approx 121.50\\text{ nm} \\quad (\\text{official key: } 121.52\\text{ nm}, \\pm 0.5\\text{ nm accepted}) $$</p>
<p><strong>Step 2: Redshift and Recessional Velocity</strong></p>
<p>Since \\(\\Delta\\lambda = 7.13\\text{ nm} \\ll \\lambda_0\\), the redshift \\(z\\) is small (\\(z \\approx 0.0587\\)), so the linear Hubble relation applies:</p>
<p>$$ z = \\frac{\\Delta\\lambda}{\\lambda_0} = \\frac{7.13\\text{ nm}}{121.50\\text{ nm}} = 0.05868 $$</p>
<p>$$ v_r = cz = (2.998 \\times 10^5\\text{ km/s})(0.05868) \\approx 17{,}593\\text{ km/s} \\approx 17{,}600\\text{ km/s} $$</p>
<p><strong>Step 3: Distance via Hubble's Law</strong></p>
<p>$$ d = \\frac{v_r}{H_0} = \\frac{17{,}593\\text{ km/s}}{70\\text{ km/s/Mpc}} \\approx \\mathbf{251\\text{ Mpc}} $$</p>`
    },
    {
        uniqueId: "p2_usaaao_nao_2022",
        id: "P2",
        competition: "USAAAO",
        year: 2022,
        round: "NAO / Second Round",
        format: "free-response",
        module: "T4",
        moduleName: "Stellar Parameters and Spectral Classification",
        difficultyClass: "medium",
        icon: "fire",
        difficultyText: "5.5 / 10.0",
        title: "Eclipsing Binary Mass Function (Short Q2)",
        description: `<p><span class="nao-points-tag">[Short Q2 · 10 points]</span> The following expression describes the mass function of a binary system:</p>
<p>$$ f(M_1, M_2) = \\frac{M_2^3 \\sin^3(i)}{(M_1 + M_2)^2} $$</p>
<ul>
<li>\\(M_1\\): Mass of star 1.</li>
<li>\\(M_2\\): Mass of star 2.</li>
<li>\\(i\\): Inclination of the orbit.</li>
</ul>
<p>Consider an eclipsing binary system with a period of \\(70\\text{ years}\\) and a total semi-major axis of \\(36\\text{ AU}\\). In this system, the semi-major axis of star 1 is two times larger than the semi-major axis of star 2. Estimate the mass function of the binary system in terms of solar masses.</p>`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 16px;">Concept: Kepler's Third Law in solar units, center-of-mass semi-major axis ratios, and edge-on inclination (\\(i \\approx 90^\\circ\\)) for eclipsing binaries.</p>
<img src="assets/img/figures/usaaao_nao/p2_usaaao_nao_2022_sol.svg" alt="USAAAO NAO 2022 P2 Solution — Edge-On Barycentric Binary Orbits &amp; Mass Function" class="user-diagram" onclick="window.openImageModal(this)">
<p><strong>Step 1: Total System Mass from Kepler's Third Law</strong></p>
<p>Working in solar masses, astronomical units, and years:</p>
<p>$$ \\frac{T^2}{a^3} = \\frac{1}{M_{\\text{total}}} \\implies M_{\\text{total}} = M_1 + M_2 = \\frac{a^3}{T^2} = \\frac{36^3}{70^2} = \\frac{46{,}656}{4900} \\approx 9.52\\,M_\\odot \\quad (\\text{official key: } 9.5\\,M_\\odot) $$</p>
<p><strong>Step 2: Individual Stellar Masses</strong></p>
<p>By definition of the barycenter, \\(M_1 a_1 = M_2 a_2\\). Given \\(a_1 = 2a_2\\), star 2 is twice as massive as star 1 (\\(M_2 = 2M_1\\), or \\(M_1 = \\frac{1}{2}M_2\\)):</p>
<p>$$ \\frac{1}{2}M_2 + M_2 = \\frac{3}{2}M_2 = M_{\\text{total}} \\implies M_2 = \\frac{2}{3}(9.52\\,M_\\odot) \\approx 6.35\\,M_\\odot \\quad (\\text{official key: } 6.3\\,M_\\odot) $$</p>
<p><strong>Step 3: Mass Function Evaluation</strong></p>
<p>Because the binary is <em>eclipsing</em>, the orbital plane is nearly along our line of sight, so \\(i \\approx 90^\\circ\\) and \\(\\sin^3(i) \\approx 1\\). Notice also that \\(\\frac{M_2}{M_1 + M_2} = \\frac{2}{3}\\), so:</p>
<p>$$ f(M_1, M_2) = \\frac{M_2^3 \\sin^3(90^\\circ)}{(M_1 + M_2)^2} = \\left(\\frac{M_2}{M_1+M_2}\\right)^3 M_{\\text{total}} = \\left(\\frac{2}{3}\\right)^3 (9.52\\,M_\\odot) \\approx \\mathbf{2.82\\,M_\\odot} \\approx \\mathbf{2.8\\,M_\\odot} $$</p>`
    },
    {
        uniqueId: "p3_usaaao_nao_2022",
        id: "P3",
        competition: "USAAAO",
        year: 2022,
        round: "NAO / Second Round",
        format: "free-response",
        module: "T9",
        moduleName: "Planetary Systems and Formation",
        difficultyClass: "medium",
        icon: "fire",
        difficultyText: "5.2 / 10.0",
        title: "Exoplanet Radius from Transit Photometry (Short Q3)",
        description: `<p><span class="nao-points-tag">[Short Q3 · 10 points]</span> Consider a star A (apparent magnitude \\(m_A = 10.9\\), radius \\(R_A = 0.42\\,R_\\odot\\)). A periodic transiting event is observed to decrease the collected flux by \\(0.07\\%\\). If this event was caused by a transiting exoplanet around star A, what would be the radius of that exoplanet in Earth radii?</p>`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 16px;">Concept: Fractional flux drop (transit depth) equals the projected planet-to-star area ratio \\((R_p / R_\\star)^2\\); the apparent magnitude \\(m_A\\) is extraneous information.</p>
<img src="assets/img/figures/usaaao_nao/p3_usaaao_nao_2022_sol.svg" alt="USAAAO NAO 2022 P3 Solution — Transit Area Ratio &amp; 0.07% Photometric Light Curve" class="user-diagram" onclick="window.openImageModal(this)">
<p><strong>Step 1: Transit Depth Relation</strong></p>
<p>Assuming uniform stellar surface brightness across the disk, the fractional flux decrease \\(\\delta\\) during a full transit is:</p>
<p>$$ \\delta = \\frac{\\Delta F}{F} = \\frac{\\pi R_p^2}{\\pi R_A^2} = \\left(\\frac{R_p}{R_A}\\right)^2 \\implies R_p = \\sqrt{\\delta}\\,R_A $$</p>
<p><strong>Step 2: Numerical Evaluation in Earth Radii</strong></p>
<p>Converting \\(0.07\\% = 0.0007\\) and using \\(R_\\odot = 6.957 \\times 10^8\\text{ m}\\) and Earth's equatorial radius \\(R_\\oplus = 6.378 \\times 10^6\\text{ m}\\) (so \\(R_\\odot / R_\\oplus \\approx 109.08\\); using mean radius \\(6.371 \\times 10^6\\text{ m}\\) gives \\(109.20\\)):</p>
<p>$$ R_p = \\sqrt{0.0007} \\times 0.42 \\times 109.08\\,R_\\oplus = (0.026458)(45.813\\,R_\\oplus) \\approx \\mathbf{1.212\\,R_\\oplus} $$</p>
<p><em>(Using mean Earth radius \\(6.371 \\times 10^6\\text{ m}\\) gives \\(1.213\\,R_\\oplus\\), agreeing to three significant figures.)</em></p>`
    },
    {
        uniqueId: "p4_usaaao_nao_2022",
        id: "P4",
        competition: "USAAAO",
        year: 2022,
        round: "NAO / Second Round",
        format: "free-response",
        module: "T1",
        moduleName: "Positional Astronomy and Celestial Mechanics",
        difficultyClass: "medium",
        icon: "fire",
        difficultyText: "5.2 / 10.0",
        title: "Posidonius's Measurement of Earth's Radius via Canopus (Short Q4)",
        description: `<p><span class="nao-points-tag">[Short Q4 · 10 points]</span> Posidonius from the first century BC estimated the circumference of the Earth by observing the rising and setting of the star Canopus. We will retrace his calculations in this problem. He observed Canopus on but never above the horizon at Rhodes. On the other hand, Canopus rose to a maximum of about \\(7.5^\\circ\\) above the horizon at Alexandria. Assume Rhodes and Alexandria have the same longitude and the distance between the two cities is \\(800\\text{ km}\\). Given only this information, estimate the radius of the Earth. How far off is it from the actual value of \\(6400\\text{ km}\\)? Justify your answer.</p>
<img src="assets/img/figures/usaaao_nao/p4_usaaao_nao_2022_desc.svg" alt="USAAAO NAO 2022 P4 — Posidonius&#x27;s Meridian Observation of Canopus" class="user-diagram" onclick="window.openImageModal(this)">`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 16px;">Concept: Meridian culmination altitude depends linearly on observer latitude (\\(h_{\\max} = 90^\\circ - |\\phi - \\delta|\\)), enabling arc-length determination of Earth's radius.</p>
<img src="assets/img/figures/usaaao_nao/p4_usaaao_nao_2022_sol.svg" alt="USAAAO NAO 2022 P4 Solution — Exact Central-Angle Proof &amp; Earth Radius" class="user-diagram" onclick="window.openImageModal(this)">
<p><strong>Step 1: Latitude Difference from Maximum Altitude</strong></p>
<p>For a southern star of declination \\(\\delta\\) observed from northern latitudes \\(\\phi > \\delta\\), its upper culmination altitude above the southern horizon is \\(h_{\\max} = 90^\\circ - \\phi + \\delta\\). Therefore, the difference in maximum culmination altitude between two locations on the same meridian equals their latitude separation:</p>
<p>$$ \\Delta\\phi = \\phi_{\\text{Rhodes}} - \\phi_{\\text{Alexandria}} = h_{\\max,\\text{Alexandria}} - h_{\\max,\\text{Rhodes}} = 7.5^\\circ - 0^\\circ = 7.5^\\circ $$</p>
<p><strong>Step 2: Radius of the Earth</strong></p>
<p>Since both cities lie on the same meridian (a great circle of circumference \\(2\\pi R_E\\)), the North–South surface arc length \\(d = 800\\text{ km}\\) satisfies:</p>
<p>$$ d = \\frac{\\Delta\\phi}{360^\\circ} \\cdot 2\\pi R_E \\implies R_E = \\frac{360^\\circ}{7.5^\\circ} \\cdot \\frac{800\\text{ km}}{2\\pi} = \\frac{48 \\times 800\\text{ km}}{2\\pi} \\approx \\mathbf{6112\\text{ km}} \\quad (\\text{official key: } \\mathbf{6111\\text{ km}}) $$</p>
<p><strong>Step 3: Percentage Error vs. Actual Value</strong></p>
<p>Comparing with \\(R_{\\text{actual}} = 6400\\text{ km}\\):</p>
<p>$$ \\text{Error} = \\frac{|6111.5 - 6400|}{6400} \\times 100\\% \\approx \\mathbf{4.5\\%} \\quad (\\text{about } \\mathbf{5\\%} \\text{ lower, or } \\approx 288\\text{ km off}) $$</p>
<p><em>Physical justification:</em> Atmospheric refraction near the horizon elevates Canopus's apparent altitude (especially at Rhodes, making it visible slightly further north than geometrically expected), while historical distance estimates in stadia and the small longitude offset between Rhodes and Alexandria also introduce modest errors.</p>`
    },
    {
        uniqueId: "p5_usaaao_nao_2022",
        id: "P5",
        competition: "USAAAO",
        year: 2022,
        round: "NAO / Second Round",
        format: "free-response",
        module: "T2",
        moduleName: "Radiation Physics and Relativity Fundamentals",
        difficultyClass: "medium",
        icon: "fire",
        difficultyText: "5.5 / 10.0",
        title: "Classical Electron–Proton Coulomb Orbit Energy and Angular Momentum (Short Q5)",
        description: `<p><span class="nao-points-tag">[Short Q5 · 10 points]</span> There is an electron with mass \\(m_e\\) that orbits a proton with mass \\(m_p\\) at a radius \\(r\\). If we only assume the Coulombic attraction:</p>
<p class="nao-subpart"><strong>(a)</strong> Write an expression for the total energy and the orbital angular momentum of the electron.</p>
<p class="nao-subpart"><strong>(b)</strong> Rewrite the expression for the total energy \\(E\\) in terms of the orbital angular momentum \\(L\\), both from part (a).</p>
<p>Use \\(e\\) for the elementary electric charge magnitude and assume that \\(m_p\\) is incomparably greater than \\(m_e\\) (\\(m_p \\gg m_e\\)).</p>`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 16px;">Concept: Circular inverse-square (Coulomb) central-force dynamics, Virial theorem for circular orbits, and elimination of orbital radius in favor of angular momentum (foundation of the Bohr model).</p>
<img src="assets/img/figures/usaaao_nao/p5_usaaao_nao_2022_sol.svg" alt="USAAAO NAO 2022 P5 Solution — Circular Coulomb Orbit, Virial Energy &amp; E(L) Scaling" class="user-diagram" onclick="window.openImageModal(this)">
<p><strong>Part (a): Total Energy \\(E\\) and Orbital Angular Momentum \\(L\\)</strong></p>
<p>Since \\(m_p \\gg m_e\\), the proton remains stationary at the center of mass and the electron moves in a circle of radius \\(r\\) with speed \\(v\\). The electrostatic potential energy is:</p>
<p>$$ V = -\\frac{e^2}{4\\pi\\varepsilon_0 r} $$</p>
<p>Equating the Coulomb force to the centripetal force yields the kinetic energy \\(K\\):</p>
<p>$$ \\frac{m_e v^2}{r} = \\frac{e^2}{4\\pi\\varepsilon_0 r^2} \\implies K = \\frac{1}{2}m_e v^2 = \\frac{e^2}{8\\pi\\varepsilon_0 r} $$</p>
<p>Therefore, the total mechanical energy is:</p>
<p>$$ E = V + K = -\\frac{e^2}{4\\pi\\varepsilon_0 r} + \\frac{e^2}{8\\pi\\varepsilon_0 r} = \\mathbf{-\\frac{e^2}{8\\pi\\varepsilon_0 r}} $$</p>
<p>The magnitude of the orbital angular momentum is \\(L = m_e v r\\). Substituting \\(v = \\sqrt{\\frac{e^2}{4\\pi\\varepsilon_0 m_e r}}\\) also expresses \\(L\\) purely in terms of \\(r\\):</p>
<p>$$ \\mathbf{L = m_e v r = \\sqrt{\\frac{m_e e^2 r}{4\\pi\\varepsilon_0}}} $$</p>
<p><strong>Part (b): Total Energy \\(E\\) in Terms of Angular Momentum \\(L\\)</strong></p>
<p>From \\(m_e v^2 = \\frac{e^2}{4\\pi\\varepsilon_0 r}\\) and \\(L = m_e v r \\implies v = \\frac{L}{m_e r}\\), we eliminate \\(v\\) to solve for \\(r\\):</p>
<p>$$ m_e \\left(\\frac{L}{m_e r}\\right)^2 = \\frac{e^2}{4\\pi\\varepsilon_0 r} \\implies \\frac{L^2}{m_e r} = \\frac{e^2}{4\\pi\\varepsilon_0} \\implies r = \\frac{4\\pi\\varepsilon_0 L^2}{m_e e^2} $$</p>
<p>Substituting this expression for \\(r\\) into \\(E = -\\frac{e^2}{8\\pi\\varepsilon_0 r}\\):</p>
<p>$$ E = -\\frac{e^2}{8\\pi\\varepsilon_0} \\cdot \\frac{m_e e^2}{4\\pi\\varepsilon_0 L^2} = \\mathbf{-\\frac{m_e e^4}{32\\pi^2 \\varepsilon_0^2 L^2}} $$</p>
<p><em>(Setting \\(L = n\\hbar\\) immediately reproduces the quantized Bohr hydrogen energy levels \\(E_n = -13.606\\text{ eV}/n^2\\) from Short Q1!)</em></p>`
    },
    {
        uniqueId: "p6_usaaao_nao_2022",
        id: "P6",
        competition: "USAAAO",
        year: 2022,
        round: "NAO / Second Round",
        format: "free-response",
        module: "T2",
        moduleName: "Radiation Physics and Relativity Fundamentals",
        difficultyClass: "medium",
        icon: "fire",
        difficultyText: "6.5 / 10.0",
        title: "The Speed of Light: Ole Rømer and Io's Eclipses (Medium Q1)",
        description: `<p><span class="nao-points-tag">[Medium Q1 · 30 points]</span> The year is 1671 and you are astronomer Ole Rømer, measuring the period of Io's orbit around Jupiter by timing the passages of Io into or out of Jupiter's shadow.</p>
<p>In December of 1671, Jupiter is at its <strong>first quadrature</strong> and you observe eclipses at the following times:</p>
<ul>
<li>December 18 at 06:17:48</li>
<li>December 20 at 00:46:09</li>
<li>December 21 at 19:14:30</li>
</ul>
<p>In June of 1672, Jupiter is at its <strong>second quadrature</strong> and you observe eclipses at the following times:</p>
<ul>
<li>June 19 at 08:42:50</li>
<li>June 21 at 03:11:30</li>
<li>June 22 at 21:40:10</li>
</ul>
<p class="nao-subpart"><strong>(a) (2 points)</strong> What is the interval between eclipses of Io as measured in December 1671, and what is it in June 1672?</p>
<p class="nao-subpart"><strong>(b) (7 points)</strong> These orbital periods are slightly different. Rømer hypothesized that this is evidence that light has a finite speed. Explain why he thought this.</p>
<p class="nao-subpart"><strong>(c) (15 points)</strong> Calculate the speed of light from these observations, and what you know about the orbits of Earth and Jupiter. Explain any simplifying assumptions that you make. How close is this speed of light to the correct value? <em>(Hint: at second quadrature Earth is moving directly away from Jupiter, and at first quadrature Earth is moving directly towards Jupiter.)</em></p>
<p class="nao-subpart"><strong>(d) (6 points)</strong> In 1672, Rømer did not have an accurate measurement of the distance from the Earth to the Sun. Write the speed of light as he would have had to write it, in terms of the unknown Earth–Sun distance \\(a\\). <em>(Be careful: Rømer also did not know the gravitational constant or the mass of the Sun!)</em></p>
<img src="assets/img/figures/usaaao_nao/p6_usaaao_nao_2022_desc.svg" alt="USAAAO NAO 2022 P6 — Rømer&#x27;s 1671–1672 Quadrature Timing of Io&#x27;s Eclipses" class="user-diagram" onclick="window.openImageModal(this)">`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 16px;">Concept: Rømer light-travel-time delay (classical Doppler shift of periodic eclipses at planetary quadratures) and astronomical-unit scaling without \\(G\\) or \\(M_\\odot\\).</p>
<img src="assets/img/figures/usaaao_nao/p6_usaaao_nao_2022_sol.svg" alt="USAAAO NAO 2022 P6 Solution — Rømer Observed Io Eclipse Period &amp; Light-Time Delay" class="user-diagram" onclick="window.openImageModal(this)">
<p><strong>Part (a): Observed Intervals Between Consecutive Eclipses</strong></p>
<p>Subtracting successive timestamps in December 1671:</p>
<ul>
<li>Dec 20 00:46:09 \\(-\\) Dec 18 06:17:48 \\(= 42\\text{ h } 28\\text{ m } 21\\text{ s} = 152{,}901\\text{ s}\\)</li>
<li>Dec 21 19:14:30 \\(-\\) Dec 20 00:46:09 \\(= 42\\text{ h } 28\\text{ m } 21\\text{ s} = 152{,}901\\text{ s}\\)</li>
</ul>
<p>Subtracting successive timestamps in June 1672:</p>
<ul>
<li>Jun 21 03:11:30 \\(-\\) Jun 19 08:42:50 \\(= 42\\text{ h } 28\\text{ m } 40\\text{ s} = 152{,}920\\text{ s}\\)</li>
<li>Jun 22 21:40:10 \\(-\\) Jun 21 03:11:30 \\(= 42\\text{ h } 28\\text{ m } 40\\text{ s} = 152{,}920\\text{ s}\\)</li>
</ul>
<p>Thus, the observed period is <strong>42 h 28 m 21 s</strong> in December 1671 and <strong>42 h 28 m 40 s</strong> in June 1672 — differing by \\(19\\text{ s}\\).</p>
<p><strong>Part (b): Physical Explanation (Finite Speed of Light)</strong></p>
<p>If light travels at a finite speed \\(c\\), we observe each eclipse of Io after a light-travel delay \\(t_{\\text{delay}} = D/c\\), where \\(D\\) is the Earth–Jupiter distance. When Earth approaches Jupiter (near first quadrature), \\(D\\) decreases between consecutive eclipses, so the light from the later eclipse travels a shorter distance and arrives earlier than expected — making the observed interval <em>shorter</em> than Io's true orbital period \\(p\\). Conversely, when Earth recedes from Jupiter (near second quadrature), \\(D\\) increases between eclipses, adding extra light-travel delay and making the observed interval <em>longer</em> than \\(p\\). (This is physically equivalent to the classical Doppler shift of a periodic clock.)</p>
<p><strong>Part (c): Calculation of the Speed of Light</strong></p>
<p>Let \\(p\\) be Io's true orbital period and \\(v\\) be the relative radial speed between Earth and Jupiter at quadrature. During one orbit \\(p\\), the Earth–Jupiter separation changes by \\(\\Delta D = \\pm v p\\), shifting the observed period by \\(\\Delta p = \\frac{p v}{c}\\):</p>
<p>$$ p_{\\text{Dec}} = p - \\Delta p, \\qquad p_{\\text{Jun}} = p + \\Delta p $$</p>
<p>Taking the average and half-difference of the two observations:</p>
<p>$$ p = \\frac{p_{\\text{Dec}} + p_{\\text{Jun}}}{2} = 42\\text{ h } 28\\text{ m } 30.5\\text{ s} = 152{,}910.5\\text{ s}, \\qquad \\Delta p = \\frac{p_{\\text{Jun}} - p_{\\text{Dec}}}{2} = 9.5\\text{ s} $$</p>
<p><strong>Simplifying assumptions:</strong></p>
<ul>
<li>Earth and Jupiter move in circular, coplanar orbits (neglecting orbital eccentricities and inclinations).</li>
<li>At quadrature, the Sun–Earth–Jupiter angle is \\(90^\\circ\\), so Earth's orbital velocity \\(v_\\oplus\\) is directed strictly along the Earth–Jupiter line (toward Jupiter at first quadrature, away at second quadrature).</li>
<li>Because \\(a_J \\approx 5.2\\text{ AU} \\gg 1\\text{ AU}\\), Jupiter's orbital velocity (\\(\\approx 13.1\\text{ km/s}\\)) is smaller than Earth's and nearly perpendicular to the Earth–Jupiter line (\\(\\sin\\alpha = a_\\oplus/a_J \\approx 0.19\\), giving a small radial projection \\(\\sim 2.5\\text{ km/s}\\) that we neglect to first order).</li>
</ul>
<p>Thus \\(v \\approx v_\\oplus = \\sqrt{\\frac{GM_\\odot}{a}} \\approx 29.78\\text{ km/s} \\approx 30\\text{ km/s}\\), yielding:</p>
<p>$$ c = \\frac{p v}{\\Delta p} = \\frac{(152{,}910.5\\text{ s})(2.9785 \\times 10^4\\text{ m/s})}{9.5\\text{ s}} \\approx \\mathbf{4.79 \\times 10^8\\text{ m/s}} \\approx \\mathbf{4.8 \\times 10^8\\text{ m/s}} $$</p>
<p>Compared to the true value \\(c = 2.998 \\times 10^8\\text{ m/s}\\), this estimate is about <strong>\\(60\\%\\) too large</strong> (\\(4.8/3.0 = 1.60\\)) — remarkable order-of-magnitude accuracy given the timing uncertainty of 17th-century observations and orbital approximations.</p>
<p><strong>Part (d): Speed of Light in Terms of the Unknown Earth–Sun Distance \\(a\\)</strong></p>
<p>Although Rømer did not know \\(a\\), \\(G\\), or \\(M_\\odot\\), he knew that Earth completes one circular orbit of circumference \\(2\\pi a\\) in \\(T_\\oplus = 1\\text{ yr} = 365.25 \\times 86{,}400\\text{ s} = 3.15576 \\times 10^7\\text{ s}\\), so:</p>
<p>$$ v = \\frac{2\\pi a}{1\\text{ yr}} $$</p>
<p>Substituting into \\(c = \\frac{pv}{\\Delta p}\\):</p>
<p>$$ c = \\frac{2\\pi p}{(1\\text{ yr})\\,\\Delta p}\\,a = \\frac{2\\pi(152{,}910.5\\text{ s})}{(3.15576 \\times 10^7\\text{ s})(9.5\\text{ s})}\\,a = (3.205 \\times 10^{-3}\\text{ s}^{-1})\\,a = \\mathbf{\\frac{a}{312\\text{ s}}} = \\mathbf{\\frac{a}{5\\text{ m } 12\\text{ s}}} $$</p>
<p>That is, Rømer effectively measured the light-travel time across \\(1\\text{ AU}\\) to be \\(5\\text{ minutes } 12\\text{ seconds}\\) (compared to the true value of \\(8\\text{ m } 19\\text{ s}\\)).</p>`
    },
    {
        uniqueId: "p7_usaaao_nao_2022",
        id: "P7",
        competition: "USAAAO",
        year: 2022,
        round: "NAO / Second Round",
        format: "free-response",
        module: "T1",
        moduleName: "Positional Astronomy and Celestial Mechanics",
        difficultyClass: "hard",
        icon: "fire",
        difficultyText: "7.8 / 10.0",
        title: "Meteorite–Space Station Inelastic Collision and Post-Impact Orbits (Medium Q2)",
        description: `<p><span class="nao-points-tag">[Medium Q2 · 30 points]</span> A meteorite that is radially approaching the Earth collides with a space station that revolves around the Earth in a circular orbit with radius \\(R\\). For all parts of the question, express your results in terms of the mass \\(M\\) of the Earth, the gravitational constant \\(G\\), the mass \\(m_1\\) of the meteorite, and the mass \\(m_2\\) of the space station.</p>
<p class="nao-subpart"><strong>(a)</strong> Assume that, after the impact, the meteorite and the space station form a conglomerate that moves in a closed orbit which approaches the center of the Earth at a minimum distance \\(R/2\\). State what the shape of the orbit of the conglomerate is and determine:</p>
<ol style="list-style-type: lower-roman; margin-left: 1.5rem;">
<li>the speed of the meteorite just before the collision,</li>
<li>the minimum and maximum speeds of the conglomerate,</li>
<li>the maximum distance of the conglomerate from the center of the Earth.</li>
</ol>
<p>Determine the condition that \\(m_1\\) and \\(m_2\\) must obey so that the aforementioned scenario is possible.</p>
<p class="nao-subpart"><strong>(b)</strong> Determine the minimum speed that the meteorite should have just before the collision so that the conglomerate moves in an open orbit after the impact. For this minimum value of the speed of the meteorite, state what the shape of the orbit of the conglomerate would be and determine:</p>
<ol style="list-style-type: lower-roman; margin-left: 1.5rem;">
<li>the maximum speed of the conglomerate,</li>
<li>its minimum distance from the center of the Earth,</li>
<li>the angle traversed by the orbital radius from the moment of the collision until the moment when the conglomerate approaches the center of the Earth to minimum distance.</li>
</ol>
<img src="assets/img/figures/usaaao_nao/p7_usaaao_nao_2022_desc.svg" alt="USAAAO NAO 2022 P7 — Radial Meteorite Inelastic Impact with Circular Space Station" class="user-diagram" onclick="window.openImageModal(this)">`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 16px;">Concept: Completely inelastic orbital collision (linear momentum conservation during impact), followed by Keplerian conservation of specific angular momentum \\(L\\) and specific mechanical energy \\(E\\) for elliptic and parabolic trajectories.</p>
<img src="assets/img/figures/usaaao_nao/p7_usaaao_nao_2022_sol.svg" alt="USAAAO NAO 2022 P7 Solution — Post-Impact Elliptical (r_min=R/2) &amp; Parabolic Trajectories" class="user-diagram" onclick="window.openImageModal(this)">
<p><strong>Part (a): Closed Orbit with Perigee \\(r_{\\min} = R/2\\)</strong></p>
<p>Because the post-impact orbit is closed and has nonzero angular momentum (inherited from the orbiting station) while reaching \\(r_{\\min} = R/2 < R\\), the shape of the orbit is an <strong>ellipse</strong>.</p>
<p>Before the collision, the space station moves tangentially with circular speed \\(v_0 = \\sqrt{\\frac{GM}{R}}\\), while the meteorite moves purely radially inward with speed \\(v\\). By conservation of linear momentum during the instantaneous collision, the radial and tangential velocity components of the conglomerate of mass \\(m_1 + m_2\\) immediately after impact are:</p>
<p>$$ v_r = \\frac{m_1}{m_1 + m_2} v, \\qquad v_t = \\frac{m_2}{m_1 + m_2}\\sqrt{\\frac{GM}{R}} $$</p>
<p><strong>Maximum speed \\(v_{\\max}\\) (at perigee \\(r_{\\min} = R/2\\)):</strong> By conservation of specific angular momentum between the collision point (radius \\(R\\)) and perigee (radius \\(R/2\\), where velocity is purely tangential):</p>
<p>$$ v_t R = v_{\\max} \\frac{R}{2} \\implies \\mathbf{v_{\\max} = \\frac{2m_2}{m_1 + m_2}\\sqrt{\\frac{GM}{R}}} $$</p>
<p><strong>(i) Meteorite speed \\(v\\) just before collision &amp; mass condition:</strong> Applying conservation of specific mechanical energy between the collision point and perigee:</p>
<p>$$ \\frac{1}{2}v_{\\max}^2 - \\frac{GM}{R/2} = \\frac{1}{2}(v_r^2 + v_t^2) - \\frac{GM}{R} $$</p>
<p>Multiplying by 2 and substituting \\(v_{\\max}\\), \\(v_r\\), and \\(v_t\\):</p>
<p>$$ \\left(\\frac{2m_2}{m_1 + m_2}\\right)^2 \\frac{GM}{R} - \\frac{4GM}{R} = \\left(\\frac{m_1}{m_1 + m_2}\\right)^2 v^2 + \\left(\\frac{m_2}{m_1 + m_2}\\right)^2 \\frac{GM}{R} - \\frac{2GM}{R} $$</p>
<p>Grouping terms onto the left-hand side:</p>
<p>$$ \\left(\\frac{m_1}{m_1 + m_2}\\right)^2 v^2 = \\left[\\frac{3m_2^2}{(m_1 + m_2)^2} - 2\\right]\\frac{GM}{R} = \\frac{3m_2^2 - 2(m_1 + m_2)^2}{(m_1 + m_2)^2}\\frac{GM}{R} $$</p>
<p>Taking the positive square root:</p>
<p>$$ \\mathbf{v = \\frac{\\sqrt{3m_2^2 - 2(m_1 + m_2)^2}}{m_1}\\sqrt{\\frac{GM}{R}}} $$</p>
<p>For a real positive meteorite speed \\(v > 0\\), the radicand must be strictly positive:</p>
<p>$$ 3m_2^2 > 2(m_1 + m_2)^2 \\iff \\sqrt{3}\\,m_2 > \\sqrt{2}(m_1 + m_2) \\iff \\mathbf{m_1 < \\left(\\sqrt{\\frac{3}{2}} - 1\\right)m_2} \\quad (\\approx 0.2247\\,m_2) $$</p>
<p><em>(Notice also that automatically guarantees \\(E < 0\\), since \\(v_{\\max}^2 < \\frac{4GM}{R} \\iff m_2 < m_1 + m_2\\), which holds for all \\(m_1 > 0\\)!)</em></p>
<p><strong>(iii) Maximum distance \\(r_{\\max}\\) (apogee):</strong> Using the vis-viva equation at perigee \\(r_{\\min} = R/2\\):</p>
<p>$$ \\frac{1}{a} = \\frac{2}{r_{\\min}} - \\frac{v_{\\max}^2}{GM} = \\frac{4}{R} - \\frac{4m_2^2}{(m_1 + m_2)^2 R} = \\frac{4}{R}\\left(1 - \\frac{m_2^2}{(m_1 + m_2)^2}\\right) $$</p>
<p>$$ a = \\frac{R}{4}\\cdot\\frac{(m_1 + m_2)^2}{(m_1 + m_2)^2 - m_2^2} $$</p>
<p>Since \\(r_{\\min} + r_{\\max} = 2a\\):</p>
<p>$$ r_{\\max} = 2a - r_{\\min} = \\frac{R}{2}\\cdot\\frac{(m_1 + m_2)^2}{(m_1 + m_2)^2 - m_2^2} - \\frac{R}{2} = \\mathbf{\\frac{R}{2}\\cdot\\frac{m_2^2}{(m_1 + m_2)^2 - m_2^2}} = \\frac{R}{2}\\cdot\\frac{m_2^2}{m_1(m_1 + 2m_2)} $$</p>
<p><strong>(ii) Minimum speed \\(v_{\\min}\\) (at apogee):</strong> By conservation of angular momentum \\(v_{\\min} r_{\\max} = v_{\\max} r_{\\min}\\):</p>
<p>$$ v_{\\min} = v_{\\max}\\frac{r_{\\min}}{r_{\\max}} = \\left(\\frac{2m_2}{m_1 + m_2}\\sqrt{\\frac{GM}{R}}\\right)\\frac{(m_1 + m_2)^2 - m_2^2}{m_2^2} = \\mathbf{\\frac{2m_1(m_1 + 2m_2)}{m_2(m_1 + m_2)}\\sqrt{\\frac{GM}{R}}} $$</p>
<p><strong>Part (b): Minimum Speed for an Open Orbit (Parabolic Escape)</strong></p>
<p>The threshold between closed (\\(E < 0\\)) and open (\\(E \\ge 0\\)) orbits is \\(E = 0\\), so the shape of the orbit for the minimum meteorite speed is a <strong>parabola</strong> (eccentricity \\(e = 1\\)). Setting \\(E = \\frac{1}{2}(v_r^2 + v_t^2) - \\frac{GM}{R} = 0\\):</p>
<p>$$ \\left(\\frac{m_1}{m_1 + m_2}\\right)^2 v^2 + \\left(\\frac{m_2}{m_1 + m_2}\\right)^2 \\frac{GM}{R} = \\frac{2GM}{R} $$</p>
<p>$$ \\implies \\mathbf{v_{\\text{min, open}} = \\frac{\\sqrt{2(m_1 + m_2)^2 - m_2^2}}{m_1}\\sqrt{\\frac{GM}{R}}} $$</p>
<p><strong>(i) Maximum speed \\(v_{\\max}\\) &amp; (ii) Minimum distance \\(r_{\\min}\\) on the parabola:</strong> At perigee of the zero-energy parabola, energy conservation gives \\(v_{\\max}^2 = \\frac{2GM}{r_{\\min}}\\), while angular momentum conservation gives \\(v_{\\max} r_{\\min} = v_t R = \\frac{m_2}{m_1 + m_2}\\sqrt{GMR}\\). Dividing the first relation by the second yields \\(v_{\\max}\\), and substituting back gives \\(r_{\\min}\\):</p>
<p>$$ \\mathbf{v_{\\max} = \\frac{2(m_1 + m_2)}{m_2}\\sqrt{\\frac{GM}{R}}}, \\qquad \\mathbf{r_{\\min} = \\frac{m_2^2}{2(m_1 + m_2)^2} R} $$</p>
<p><strong>(iii) Angle \\(\\theta\\) Traversed from Collision to Perigee:</strong> Because the meteorite approaches Earth radially inward, the conglomerate has \\(v_r < 0\\) immediately after collision and heads inward toward perigee. Using the polar equation of a parabola with true anomaly \\(\\theta\\) measured from perigee:</p>
<p>$$ r(\\theta) = \\frac{2r_{\\min}}{1 + \\cos\\theta} = \\frac{r_{\\min}}{\\cos^2(\\theta/2)} $$</p>
<p>Evaluating at the collision radius \\(r = R\\):</p>
<p>$$ \\cos^2\\left(\\frac{\\theta}{2}\\right) = \\frac{r_{\\min}}{R} = \\frac{m_2^2}{2(m_1 + m_2)^2} \\implies \\mathbf{\\theta = 2\\arccos\\!\\left(\\frac{m_2}{\\sqrt{2}(m_1 + m_2)}\\right)} $$</p>`
    },
    {
        uniqueId: "p8_usaaao_nao_2022",
        id: "P8",
        competition: "USAAAO",
        year: 2022,
        round: "NAO / Second Round",
        format: "free-response",
        module: "T1",
        moduleName: "Positional Astronomy and Celestial Mechanics",
        difficultyClass: "hard",
        icon: "fire",
        difficultyText: "8.8 / 10.0",
        title: "The Curious Orbit of James Webb (JWST at L2) (Long Q1)",
        description: `<p><span class="nao-points-tag">[Long Q1 · 45 points]</span> For his upcoming Astrophysics Club presentation, Will researches the recently launched James Webb Space Telescope (JWST), the next-generation telescope designed as the successor of the Hubble Space Telescope. The largest space telescope ever built, the JWST uses its large collecting area to observe in the infrared spectrum. It orbits around the \\(L_2\\) Lagrange point of the Earth–Sun system. Lagrange points are equilibrium points for a small body in the Earth–Sun system; \\(L_2\\) is the point on the Earth–Sun line located beyond Earth's orbit.</p>
<p>In this problem, let \\(M\\) and \\(m\\) be the mass of the Sun and Earth, respectively, with \\(M \\gg m\\). Additionally, consider the Sun's and Earth's radius to be \\(R_\\odot\\) and \\(R_\\oplus\\) respectively, and the Earth to orbit the Sun in a perfectly circular orbit of radius \\(R\\).</p>
<p class="nao-subpart"><strong>(a) (2 points)</strong> The orbit of JWST was designed to circle around \\(L_2\\) in a big enough orbit to avoid Earth's shadow. What is the benefit of (i) being at a Lagrangian point and (ii) avoiding Earth's shadow?</p>
<p class="nao-subpart"><strong>(b) (5 points)</strong> Taking first order approximations, about how far is \\(L_2\\) from Earth? Express your answer both in terms of the variables defined and numerically, in \\(\\text{km}\\).</p>
<p class="nao-subpart"><strong>(c) (5 points)</strong> In the rotating reference frame in which the Earth and the Sun are stationary, JWST orbits \\(L_2\\) in the plane perpendicular to the Earth–Sun line that passes through \\(L_2\\). If JWST orbits in a circle of radius \\(r\\) around \\(L_2\\) in this frame, what is the minimum \\(r\\) that avoids the Earth's shadow at all times? Express your answer both in terms of the variables defined and numerically, in \\(\\text{km}\\).</p>
<p class="nao-subpart"><strong>(d) (20 points)</strong> Consider a scenario where JWST is stationary in the aforementioned rotating reference frame and has a small displacement \\(\\delta\\mathbf{r} = \\delta x\\,\\hat{\\mathbf{i}} + \\delta y\\,\\hat{\\mathbf{j}}\\) relative to \\(L_2\\), where \\(\\hat{\\mathbf{i}}\\) is the unit vector along the Earth–Sun line away from the Sun and \\(\\hat{\\mathbf{j}}\\) is a unit vector perpendicular to \\(\\hat{\\mathbf{i}}\\). Both \\(\\hat{\\mathbf{i}}\\) and \\(\\hat{\\mathbf{j}}\\) are stationary in the rotating frame. To first order (i.e., assuming \\(|\\delta\\mathbf{r}| \\ll x\\)), what is the acceleration of JWST in the rotating frame?</p>
<p class="nao-subpart"><strong>(e) (5 points)</strong> The presence of the Coriolis force in the rotating reference frame destabilizes orbits around \\(L_1\\), \\(L_2\\), and \\(L_3\\) while stabilizing orbits around \\(L_4\\) and \\(L_5\\). Disregarding the Coriolis force for this part only, are orbits stable around \\(L_2\\) when there is no Coriolis force? Is this result generalizable? In other words, what can be said about the stability of orbits around an arbitrary, stationary point where there are no masses within the orbit and no fictitious forces involved?</p>
<p class="nao-subpart"><strong>(f) (8 points)</strong> Suppose JWST orbits in the circle described in part (c) with a constant speed and an orbital radius of \\(500{,}000\\text{ km}\\). Suppose further that the jet propulsion of the JWST is programmed to counteract only the Coriolis force; the rest of JWST's motion is due to the natural gravitational dynamics at \\(L_2\\). Using the assumption that the first order expression derived in (d) still applies, if JWST has a mass of \\(6500\\text{ kg}\\), what is the average magnitude of the force over a long period of time? The following averages (calculated from \\(0\\) to \\(2\\pi\\)) might be helpful:</p>
<p>$$ \\overline{|\\sin x|} = \\frac{2}{\\pi}, \\qquad \\overline{\\sin^2 x} = \\frac{1}{2}, \\qquad \\overline{|\\sin^3 x|} = \\frac{4}{3\\pi} $$</p>
<p>For reference, the magnitude of the Coriolis force is given as \\(|\\mathbf{F}| = 2m|\\boldsymbol{\\omega} \\times \\mathbf{v}|\\).</p>
<img src="assets/img/figures/usaaao_nao/p8_usaaao_nao_2022_desc.svg" alt="USAAAO NAO 2022 P8 — Sun–Earth–L2 Collinear Geometry &amp; Earth Shadow Cone" class="user-diagram" onclick="window.openImageModal(this)">`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 16px;">Concept: Restricted three-body equilibrium at the collinear Lagrange point \\(L_2\\), penumbral shadow-cone geometry, first-order tidal + centrifugal linearization (Hill's equations), gravitational Earnshaw theorem via Gauss's Law, and time-averaged Coriolis station-keeping thrust.</p>
<img src="assets/img/figures/usaaao_nao/p8_usaaao_nao_2022_sol.svg" alt="USAAAO NAO 2022 P8 Solution — Effective Potential Saddle Along Sun–Earth Line &amp; L2 Stability" class="user-diagram" onclick="window.openImageModal(this)">
<p><strong>Part (a): Operational Advantages of JWST's \\(L_2\\) Halo Orbit</strong></p>
<ul>
<li><strong>(i) Being at a Lagrangian point:</strong> \\(L_2\\) co-rotates with Earth around the Sun, keeping JWST at a nearly fixed position relative to both the Earth and the Sun so it requires very little station-keeping fuel (and keeps the Sun, Earth, and Moon on the same side behind its sunshield for stable thermal cooling and continuous communications).</li>
<li><strong>(ii) Avoiding Earth's shadow:</strong> Staying continuously outside Earth's shadow ensures uninterrupted solar power for JWST's solar arrays and prevents severe thermal cycling from eclipses that would disrupt sensitive infrared optics.</li>
</ul>
<p><strong>Part (b): Distance \\(x\\) of \\(L_2\\) from Earth</strong></p>
<p>Let \\(x \\ll R\\) be the Earth–\\(L_2\\) distance along the anti-solar line. In the frame rotating at Earth's orbital angular speed \\(\\omega = \\sqrt{\\frac{GM}{R^3}}\\) (since \\(M \\gg m\\)), the combined gravitational pulls of the Sun and Earth balance the outward centrifugal acceleration:</p>
<p>$$ \\frac{GM}{(R + x)^2} + \\frac{Gm}{x^2} = \\omega^2(R + x) = \\frac{GM}{R^3}(R + x) $$</p>
<p>Using the first-order binomial expansion \\((R + x)^{-2} = R^{-2}(1 + x/R)^{-2} \\approx R^{-2}(1 - 2x/R)\\):</p>
<p>$$ \\frac{GM}{R^2}\\left(1 - \\frac{2x}{R}\\right) + \\frac{Gm}{x^2} \\approx \\frac{GM}{R^2}\\left(1 + \\frac{x}{R}\\right) \\implies \\frac{Gm}{x^2} \\approx \\frac{3GMx}{R^3} $$</p>
<p>Solving for \\(x\\) with \\(R = 1.496 \\times 10^8\\text{ km}\\), \\(m = 5.972 \\times 10^{24}\\text{ kg}\\), and \\(M = 1.9885 \\times 10^{30}\\text{ kg}\\):</p>
<p>$$ \\mathbf{x = R\\sqrt[3]{\\frac{m}{3M}}} = (1.496 \\times 10^8\\text{ km})\\left(\\frac{5.972 \\times 10^{24}}{3 \\times 1.9885 \\times 10^{30}}\\right)^{1/3} \\approx \\mathbf{1.50 \\times 10^6\\text{ km}} $$</p>
<p><strong>Part (c): Minimum Orbital Radius \\(r_{\\min}\\) to Avoid Earth's Shadow (Penumbra)</strong></p>
<p>To avoid <em>any</em> partial or total eclipse by Earth at all times, JWST must stay outside Earth's <strong>penumbral cone</strong>, bounded by the common <em>internal</em> tangents of the Sun and Earth. Let \\(\\theta\\) be the half-opening angle of this cone (the angle each internal tangent makes with the Earth–Sun axis). From the right triangles formed by the radii \\(R_\\odot\\) and \\(R_\\oplus\\) perpendicular to the tangent line:</p>
<p>$$ \\sin\\theta = \\frac{R_\\odot + R_\\oplus}{R}, \\qquad \\cos\\theta = \\frac{\\sqrt{R^2 - (R_\\odot + R_\\oplus)^2}}{R}, \\qquad \\tan\\theta = \\frac{R_\\odot + R_\\oplus}{\\sqrt{R^2 - (R_\\odot + R_\\oplus)^2}} $$</p>
<p>Along the Earth–Sun axis, the tangent crosses the axis at distance \\(d_\\odot = \\frac{R_\\odot}{\\sin\\theta}\\) from the Sun's center, so the distance from that vertex to \\(L_2\\) is \\((R + x) - d_\\odot\\). Equivalently, projecting the right triangle from the Sun's center to the plane at \\(L_2\\):</p>
<p>$$ \\tan\\theta = \\frac{R_\\odot/\\cos\\theta + r_{\\min}}{R + x} \\implies r_{\\min} = (R + x)\\tan\\theta - \\frac{R_\\odot}{\\cos\\theta} = \\frac{(R + x)(R_\\odot + R_\\oplus) - R R_\\odot}{\\sqrt{R^2 - (R_\\odot + R_\\oplus)^2}} $$</p>
<p>Simplifying the numerator gives the exact expression:</p>
<p>$$ \\mathbf{r_{\\min} = \\frac{(R + x)R_\\oplus + x R_\\odot}{\\sqrt{R^2 - (R_\\odot + R_\\oplus)^2}}} \\approx R_\\oplus + \\frac{x}{R}R_\\odot $$</p>
<p>Plugging in \\(R = 1.496 \\times 10^8\\text{ km}\\), \\(x = 1.4965 \\times 10^6\\text{ km}\\), \\(R_\\oplus = 6371\\text{ km}\\), and \\(R_\\odot = 6.957 \\times 10^5\\text{ km}\\):</p>
<p>$$ r_{\\min} = \\frac{(1.511 \\times 10^8)(6371) + (1.4965 \\times 10^6)(6.957 \\times 10^5)}{1.496 \\times 10^8} \\approx \\mathbf{1.34 \\times 10^4\\text{ km}} \\quad (13{,}400\\text{ km}) $$</p>
<p><strong>Part (d): First-Order Acceleration Near \\(L_2\\) in the Rotating Frame</strong></p>
<p>At \\(L_2\\), all gravitational and centrifugal forces cancel exactly. Consider a point mass \\(M_k\\) located at distance \\(D\\) in the \\(-\\hat{\\mathbf{i}}\\) direction from \\(L_2\\). Displacing the spacecraft by \\(\\delta\\mathbf{r} = \\delta x\\,\\hat{\\mathbf{i}} + \\delta y\\,\\hat{\\mathbf{j}}\\) (with \\(|\\delta\\mathbf{r}| \\ll D\\)) changes the gravitational field by:</p>
<p>$$ \\delta\\mathbf{g}_k = -\\frac{GM_k}{\\left[(D + \\delta x)^2 + \\delta y^2\\right]^{3/2}}\\big((D + \\delta x)\\hat{\\mathbf{i}} + \\delta y\\,\\hat{\\mathbf{j}}\\big) + \\frac{GM_k}{D^2}\\hat{\\mathbf{i}} $$</p>
<p>Dropping second-order terms (\\(\\delta y^2\\)) and expanding \\((D + \\delta x)^{-2} \\approx D^{-2}(1 - 2\\delta x / D)\\):</p>
<p>$$ \\delta\\mathbf{g}_k \\approx \\left[-\\frac{GM_k}{D^2}\\left(1 - \\frac{2\\delta x}{D}\\right) + \\frac{GM_k}{D^2}\\right]\\hat{\\mathbf{i}} - \\frac{GM_k}{D^3}\\delta y\\,\\hat{\\mathbf{j}} = \\frac{GM_k}{D^3}\\big(2\\delta x\\,\\hat{\\mathbf{i}} - \\delta y\\,\\hat{\\mathbf{j}}\\big) $$</p>
<p>This is precisely the tidal acceleration tensor. Summing the contributions of the Sun (\\(M_1 = M\\), \\(D_1 = R + x \\approx R\\)) and Earth (\\(M_2 = m\\), \\(D_2 = x\\)), and adding the first-order change in centrifugal acceleration \\(\\delta\\mathbf{a}_{\\text{cf}} = \\omega^2 \\delta\\mathbf{r} = \\frac{GM}{R^3}(\\delta x\\,\\hat{\\mathbf{i}} + \\delta y\\,\\hat{\\mathbf{j}})\\) (with zero Coriolis force since JWST is stationary here):</p>
<p>$$ \\mathbf{a} = \\left(\\frac{GM}{(R + x)^3} + \\frac{Gm}{x^3}\\right)(2\\delta x\\,\\hat{\\mathbf{i}} - \\delta y\\,\\hat{\\mathbf{j}}) + \\frac{GM}{R^3}(\\delta x\\,\\hat{\\mathbf{i}} + \\delta y\\,\\hat{\\mathbf{j}}) $$</p>
<p>From part (b), \\(x^3 = \\frac{m}{3M}R^3 \\implies \\frac{Gm}{x^3} = \\frac{3GM}{R^3}\\), and to leading order \\((R+x)^{-3} \\approx R^{-3}\\). Therefore:</p>
<p>$$ \\mathbf{a} \\approx \\left[2\\left(\\frac{GM}{R^3} + \\frac{3GM}{R^3}\\right) + \\frac{GM}{R^3}\\right]\\delta x\\,\\hat{\\mathbf{i}} + \\left[-\\left(\\frac{GM}{R^3} + \\frac{3GM}{R^3}\\right) + \\frac{GM}{R^3}\\right]\\delta y\\,\\hat{\\mathbf{j}} = \\mathbf{\\frac{GM}{R^3}\\big(9\\delta x\\,\\hat{\\mathbf{i}} - 3\\delta y\\,\\hat{\\mathbf{j}}\\big)} $$</p>
<p><em>Note: Strictly in 3D, \\(\\hat{\\mathbf{j}}\\) in the ecliptic plane receives the \\(+\\omega^2\\delta y\\) centrifugal term giving \\(-3\\omega^2\\delta y\\), whereas the out-of-ecliptic axis \\(\\hat{\\mathbf{k}} \\parallel \\boldsymbol{\\omega}\\) has zero centrifugal component and gives \\(-4\\omega^2\\delta z\\). The problem and official key apply the in-plane expression \\(\\frac{GM}{R^3}(9\\delta x\\,\\hat{\\mathbf{i}} - 3\\delta y\\,\\hat{\\mathbf{j}})\\) for any transverse displacement \\(\\delta y\\).</em></p>
<p><strong>Part (e): Stability Without Coriolis Force &amp; Generalization (Gauss's Law)</strong></p>
<p>From part (d), a small displacement \\(\\delta x\\) along \\(\\hat{\\mathbf{i}}\\) produces an acceleration \\(+9\\frac{GM}{R^3}\\delta x\\,\\hat{\\mathbf{i}}\\) in the <em>same</em> direction as the displacement, pushing the spacecraft away exponentially. Therefore, orbits around \\(L_2\\) are <strong>unstable</strong> even without the Coriolis force.</p>
<p><strong>Generalization:</strong> This instability is completely general for any mass-free equilibrium point in a pure gravitational field (with no fictitious forces). By <strong>Gauss's Law for Gravitation</strong> (equivalent to Laplace's equation \\(\\nabla \\cdot \\mathbf{g} = -4\\pi G\\rho = 0\\) in empty space), the net gravitational flux through any closed surface enclosing the equilibrium point must vanish:</p>
<p>$$ \\oint \\mathbf{g} \\cdot d\\mathbf{A} = 0 $$</p>
<p>For a point to be stable in all directions, \\(\\mathbf{g}\\) would have to point inward everywhere on a small sphere around it, giving strictly negative flux — a contradiction. Hence <strong>no purely gravitational equilibrium point in empty space can be stable</strong> (the gravitational analogue of Earnshaw's theorem).</p>
<p><strong>Part (f): Time-Averaged Coriolis Counteracting Thrust</strong></p>
<p>In the plane perpendicular to \\(\\hat{\\mathbf{i}}\\), the natural inward restoring acceleration from part (d) is \\(a_{\\perp} = \\frac{3GM}{R^3}r\\). With the thrusters canceling only the Coriolis force, this restoring acceleration provides the centripetal acceleration of JWST's circular orbit of radius \\(r = 500{,}000\\text{ km} = 5.0 \\times 10^8\\text{ m}\\):</p>
<p>$$ \\frac{v^2}{r} = \\frac{3GM}{R^3}r \\implies v = r\\sqrt{\\frac{3GM}{R^3}} $$</p>
<p>As JWST revolves uniformly around the circle perpendicular to \\(\\hat{\\mathbf{i}}\\), its velocity vector \\(\\mathbf{v}\\) lies in the plane containing \\(\\boldsymbol{\\omega}\\) (the out-of-ecliptic axis) and the azimuthal axis, so the angle \\(\\theta\\) between \\(\\boldsymbol{\\omega}\\) and \\(\\mathbf{v}\\) sweeps uniformly from \\(0\\) to \\(2\\pi\\). The instantaneous magnitude of the Coriolis force (and hence the required thrust) is:</p>
<p>$$ |\\mathbf{F}| = 2m_{\\text{JWST}}|\\boldsymbol{\\omega} \\times \\mathbf{v}| = 2m_{\\text{JWST}}\\left(\\sqrt{\\frac{GM}{R^3}}\\right)\\left(r\\sqrt{\\frac{3GM}{R^3}}\\right)|\\sin\\theta| = \\frac{2\\sqrt{3}\\,GM m_{\\text{JWST}} r}{R^3}|\\sin\\theta| $$</p>
<p>Taking the long-term time average using \\(\\overline{|\\sin\\theta|} = \\frac{2}{\\pi}\\):</p>
<p>$$ \\overline{|\\mathbf{F}|} = \\frac{4\\sqrt{3}\\,GM m_{\\text{JWST}} r}{\\pi R^3} $$</p>
<p>Substituting \\(GM = 1.3271 \\times 10^{20}\\text{ m}^3\\text{s}^{-2}\\), \\(m_{\\text{JWST}} = 6500\\text{ kg}\\), \\(r = 5.0 \\times 10^8\\text{ m}\\), and \\(R = 1.496 \\times 10^{11}\\text{ m}\\):</p>
<p>$$ \\overline{|\\mathbf{F}|} = \\frac{4\\sqrt{3}(1.3271 \\times 10^{20})(6500)(5.0 \\times 10^8)}{\\pi(1.496 \\times 10^{11})^3} \\approx \\mathbf{0.284\\text{ N}} \\approx \\mathbf{0.28\\text{ N}} $$</p>`
    },
    {
        uniqueId: "p9_usaaao_nao_2022",
        id: "P9",
        competition: "USAAAO",
        year: 2022,
        round: "NAO / Second Round",
        format: "free-response",
        module: "T1",
        moduleName: "Positional Astronomy and Celestial Mechanics",
        difficultyClass: "hard",
        icon: "fire",
        difficultyText: "8.5 / 10.0",
        title: "The Sundial I: Equinox Shadow Line Proof & Wall Orientation (Long Q2)",
        description: `<p><span class="nao-points-tag">[Long Q2 · 45 points]</span> While on a walk at Princeton University, Leo stumbled upon the following sundial, mounted on the southern wall of a building:</p>
<div style="text-align: center; margin: 16px 0;"><img src="assets/img/USAAAO_NAO_2022/P9_fig1_USAAAO_NAO_2022.jpeg" class="problem-diagram" onclick="window.openImageModal(this)" alt="Fisher Hall vertical wall sundial at Princeton University taken in December 2020"><p style="font-size: 0.85em; color: var(--text-muted); margin-top: 6px;">Figure 1: Picture taken by Leo Yao, December 2020.</p></div>
<p>He was familiar with the lines pointing outwards from the center, marking off time of day. However, he also noticed the three curves crossing the other lines. After a bit of thought, he realized these curves marked off the path of the shadow on the equinoxes and solstices.</p>
<p class="nao-subpart"><strong>(a) (3 points)</strong> For each of the two equinoxes and solstices, match the day to the curve (top, middle, bottom) denoting the path of the shadow on that day. (No explanation needed)</p>
<p class="nao-subpart"><strong>(b) (1 point)</strong> For the days corresponding to the middle curve, what is the declination of the Sun on those days? Assume the length of the day is small compared to the length of the year. (No explanation needed)</p>
<p>He then noticed that the middle curve seemed to be a straight line, and started thinking about if this is the case. He first considered a simpler system: a stick mounted vertically on a flat surface, casting a shadow on flat ground.</p>
<p class="nao-subpart"><strong>(c) (9 points)</strong> Consider the shadow of the tip of the stick, which might possibly trace a straight line over the course of the day. Explain why, if this happens, it can only happen on a day when the Sun's declination is that determined above.</p>
<p><em>(This part can be solved independently, or as part of your solution for the next part.)</em></p>
<p class="nao-subpart"><strong>(d) (24 points)</strong> Prove that, for the Sun's declination determined above, the shadow of the tip of the stick traces a straight line over the course of the day. Any method is acceptable, as long as it is presented clearly and rigorously. For example, one possible method might involve the following steps:</p>
<ol style="list-style-type: lower-roman; margin-left: 1.5rem;">
<li>Determining the orientation of the line and explaining why it must be in this orientation;</li>
<li>Determining the length of the shadow for a given position of the Sun in alt-az coordinates;</li>
<li>Deriving a relation between altitude and azimuth given that the tip of the shadow is on the line;</li>
<li>Determining a constant quantity and showing that it is constant over all positions of the Sun that day.</li>
</ol>
<p>After figuring out the simpler case, Leo realized that he could easily generalize it to the sundial mounted on the wall. He then started thinking about other ways the model and the sundial on the wall differed, and thought about the orientation of the center line, noticing that it was not perfectly horizontal, but instead slanted.</p>
<p class="nao-subpart"><strong>(e) (8 points)</strong> Based on the picture and the orientation of the center line, does the wall run perfectly East–West, or does it run Northeast–Southwest or Southeast–Northwest? Explanation needed for credit. Assume the wall is perfectly vertical. This part can be solved independently of the previous two parts.</p>`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 16px;">Concept: Vertical-wall sundial geometry, spherical astronomy (alt-az to equatorial transformation), projective great-circle/plane-intersection proof of equinox shadow lines, and deducing wall azimuth from equinox line tilt.</p>
<p><strong>Part (a): Matching Solstices and Equinoxes to Curves</strong></p>
<p>On a horizontal ground sundial, higher summer Sun produces shorter shadows. On a <strong>vertical wall sundial</strong>, however, a higher Sun projects the gnomon's shadow steeply <em>downward</em> along the wall (longer shadows), whereas a low winter Sun projects the shadow higher up on the wall (shorter shadows). Confirming this, the photograph was taken in <strong>December 2020</strong> (near the winter solstice), and the visible gnomon shadow tip lies right near the top curve:</p>
<ul>
<li><strong>Top curve:</strong> Winter Solstice (December)</li>
<li><strong>Middle curve:</strong> Vernal &amp; Autumnal Equinoxes</li>
<li><strong>Bottom curve:</strong> Summer Solstice (June)</li>
</ul>
<p><strong>Part (b): Solar Declination on the Equinoxes</strong></p>
<p>On both equinoxes, the declination of the Sun is \\(\\mathbf{\\delta = 0^\\circ}\\).</p>
<p><strong>Part (c): Necessity of \\(\\delta = 0^\\circ\\) for a Straight-Line Shadow</strong></p>
<p>Because the Sun's diurnal path across the sky is symmetric about the local North–South meridian, any straight line traced by the shadow tip over the whole day must also be symmetric about the meridian — hence the line must run strictly <strong>East–West</strong>. At solar noon (assuming the Sun rises), the Sun's altitude is nonzero, so for a stick of finite height \\(h_0\\) the shadow length is finite; thus the East–West line lies at a <em>finite</em> North–South distance \\(x_0\\) from the stick.</p>
<p>Now examine sunset (or sunrise), where the Sun's altitude \\(h \\to 0^+\\) and the shadow length \\(l = h_0/\\tan h \\to \\infty\\). If the sunset azimuth \\(A \\neq 270^\\circ\\) (not due West), then the infinitely long shadow has a non-zero North–South component \\(l|\\cos A| \\to \\infty\\), meaning its tip cannot stay on an East–West line at finite distance \\(x_0\\) — a contradiction. Therefore, the Sun must set at \\(A = 270^\\circ\\) (and rise at \\(A = 90^\\circ\\)), which holds exclusively when \\(\\mathbf{\\delta = 0^\\circ}\\).</p>
<p><strong>Part (d): Rigorous Proof That \\(\\delta = 0^\\circ\\) Traces a Straight Line</strong></p>
<p><em>Method 1 — Spherical Trigonometry (following steps i–iv):</em></p>
<div style="text-align: center; margin: 16px 0;"><img src="assets/img/USAAAO_NAO_2022/P9_fig2_USAAAO_NAO_2022.jpeg" class="problem-diagram" onclick="window.openImageModal(this)" alt="Celestial sphere diagram showing the right spherical triangle formed by the horizon, celestial equator (equinox path), and vertical circle through the Sun"></div>
<ol style="list-style-type: lower-roman; margin-left: 1.5rem;">
<li><strong>Orientation:</strong> By meridian symmetry (part c), the line runs strictly East–West at some finite North–South distance \\(x_0\\) from the base of the stick.</li>
<li><strong>Shadow length:</strong> For a vertical stick of height \\(h_0\\) and solar altitude \\(h\\), the shadow length on flat ground is \\(l = \\frac{h_0}{\\tan h}\\).</li>
<li><strong>Line condition:</strong> Define \\(a = A - 90^\\circ\\) (azimuth measured clockwise from due East, so \\(a = 0^\\circ\\) at equinox sunrise and \\(a = 180^\\circ\\) at sunset). The perpendicular (North–South) distance from the stick to the shadow tip is \\(l\\sin a\\). Requiring this to equal a constant \\(x_0\\) gives:
$$ \\frac{h_0 \\sin a}{\\tan h} = x_0 \\iff \\frac{\\sin a}{\\tan h} = \\text{constant} $$</li>
<li><strong>Proof of constancy (and converse):</strong> From the spherical cosine law applied to the pole–zenith–Sun triangle (with azimuth \\(A = a + 90^\\circ\\), so \\(\\cos A = -\\sin a\\)):
$$ \\sin\\delta = \\sin\\phi\\sin h + \\cos\\phi\\cos h\\cos(a + 90^\\circ) = \\sin\\phi\\sin h - \\cos\\phi\\cos h\\sin a $$
Solving for \\(\\sin a\\) and dividing by \\(\\tan h = \\frac{\\sin h}{\\cos h}\\):
$$ \\frac{\\sin a}{\\tan h} = \\frac{\\cos h}{\\sin h} \\cdot \\frac{\\sin\\phi\\sin h - \\sin\\delta}{\\cos\\phi\\cos h} = \\tan\\phi - \\frac{\\sin\\delta}{\\cos\\phi}\\cdot\\frac{1}{\\sin h} $$
(Equivalently, on the right spherical triangle in the diagram above with legs \\(a, h\\), hypotenuse \\(d\\) along the celestial equator, and angle \\(90^\\circ - \\phi\\) at East, \\(\\cos d = \\cos h\\cos a\\) and \\(\\sin h = \\sin d\\sin(90^\\circ - \\phi)\\) directly yield \\(\\frac{\\sin a}{\\tan h} = \\tan\\phi\\) when \\(\\delta = 0\\).)
<br>Because \\(\\phi\\) is constant while \\(\\frac{1}{\\sin h}\\) varies throughout the day, \\(\\frac{\\sin a}{\\tan h}\\) is constant over the entire day <strong>if and only if \\(\\sin\\delta = 0\\) (i.e., \\(\\delta = 0^\\circ\\))</strong>, in which case \\(x_0 = h_0\\tan\\phi\\) (constant North of the stick in the Northern Hemisphere). This simultaneously proves both parts (c) and (d)!</li>
</ol>
<p><em>Method 2 — Pure 3D Projective Geometry (generalizes immediately to any plane):</em></p>
<p>Place the tip of the stick (or gnomon nodus) at the center of the celestial sphere. On the equinoxes (\\(\\delta = 0^\\circ\\)), the Sun moves along the celestial equator — a <strong>great circle</strong> — so every ray from the Sun through the tip of the stick lies in a single fixed plane (the equatorial plane passing through the tip). The shadow of the tip is simply the intersection of this fixed plane with the receiving surface (flat ground, a vertical wall, or any arbitrarily tilted plane). Because the intersection of two non-parallel planes in 3D space is always a <strong>straight line</strong>, the equinox shadow tip traces a straight line on <em>any</em> flat sundial surface! (When \\(\\delta \\neq 0^\\circ\\), the rays form a right circular cone rather than a plane, whose intersection with a flat plane is a hyperbola or ellipse — matching the curved solstice arcs on the Fisher Hall sundial.)</p>
<p><strong>Part (e): Orientation of the Fisher Hall Wall</strong></p>
<p>Facing the southern wall in Figure 1 (looking roughly North), left is roughly <strong>West</strong> (morning shadows from the eastern Sun fall to the left, labeled VI–XI) and right is roughly <strong>East</strong> (afternoon shadows from the western Sun fall to the right, labeled I–IV).</p>
<p>Consider two symmetric times equidistant from local solar noon on the equinox: the Sun has identical altitudes \\(h\\) and symmetric azimuths East and West of due South. Rays from the southern Sun passing through the protruding gnomon tip slope <em>downward</em> as they travel northward toward the wall — therefore, a section of the wall that sits <em>farther away</em> (more recessed northward) from the gnomon tip catches the shadow <strong>lower</strong> on the wall, whereas a section that juts out closer (more southward) catches the shadow <strong>higher</strong>.</p>
<p>In Figure 1, the straight equinox line is <strong>higher on the left (West)</strong> and slopes <strong>downward toward the right (East)</strong>. Thus the western (left) side of the wall juts out closer to the Sun/observer (further South), while the eastern (right) side recedes northward — meaning the wall runs <strong>Southwest–Northeast (Northeast–Southwest)</strong>. <em>(Indeed, Princeton's Fisher Hall faces roughly SSE, with its southern facade angled SW–NE!)</em></p>`
    }
];
