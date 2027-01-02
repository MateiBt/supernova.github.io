// js/data/usaaao_2019.js
export const usaaao_2019 = [
    {
        uniqueId: "q1_usaaao_2019",
        id: "Q1",
        competition: "USAAAO",
        year: 2019,
        round: "First Round",
        module: "T10",
        moduleName: "Galactic Structure",
        difficultyClass: "theory",
        icon: "brain",
        difficultyText: "THEORY",
        title: "Spiral Galaxy Luminosity–Rotation Velocity Relation",
        description: `Which of the following relates the intrinsic luminosity of a spiral galaxy with its asymptotic rotation velocity?<br><br>
(a) The Fundamental Plane <br>
(b) The Tully–Fisher Relation <br>
(c) The Press–Schechter Formalism <br>
(d) The Faber–Jackson Relation`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 20px;">Concept: Extragalactic scaling relations for spiral vs. elliptical galaxies and halo mass functions.</p>
<p><strong>Solution:</strong></p>
<ul>
    <li><strong>Fundamental Plane (a):</strong> Relates effective radius \\(R_e\\), mean surface brightness \\(I_e\\), and central velocity dispersion \\(\\sigma_0\\) of <em>elliptical</em> galaxies.</li>
    <li><strong>Tully–Fisher Relation (b):</strong> Empirically relates the intrinsic luminosity \\(L\\) of a <em>spiral</em> galaxy to its flat asymptotic rotation velocity (\\(L \\propto v_{\\max}^{3.5\\text{--}4}\\)).</li>
    <li><strong>Press–Schechter Formalism (c):</strong> Predicts the comoving number density of dark matter halos as a function of mass and redshift.</li>
    <li><strong>Faber–Jackson Relation (d):</strong> Relates luminosity to central velocity dispersion (\\(L \\propto \\sigma^4\\)) for <em>elliptical</em> galaxies.</li>
</ul>
<p><strong>Answer: (b)</strong></p>`
    },
    {
        uniqueId: "q2_usaaao_2019",
        id: "Q2",
        competition: "USAAAO",
        year: 2019,
        round: "First Round",
        module: "T10",
        moduleName: "Galactic Structure",
        difficultyClass: "theory",
        icon: "brain",
        difficultyText: "THEORY",
        title: "Milky Way Stellar Populations (Pop I vs. Pop II)",
        description: `Which of the following correctly gives the location of Population I vs. Population II stars in the Milky Way?<br><br>
(a) Population I – Thin Disk, Spiral Arms; Population II – Halo, Bulge <br>
(b) Population I – Thin Disk, Bulge; Population II – Spiral Arms, Halo <br>
(c) Population I – Halo, Bulge; Population II – Thin Disk, Spiral Arms <br>
(d) Population I – Halo, Thin Disk; Population II – Bulge, Spiral Arms`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 20px;">Concept: Spatial distribution, kinematics, and metallicity of Population I and Population II stars.</p>
<p><strong>Solution:</strong></p>
<p><strong>Population I</strong> stars are younger, metal-rich stars on nearly circular orbits formed from chemically enriched molecular gas—found primarily in the <strong>thin disk and spiral arms</strong>. <strong>Population II</strong> stars are older, metal-poor stars on randomly inclined, eccentric orbits—found predominantly in the <strong>galactic halo</strong> (including globular clusters) and the old <strong>central bulge</strong>.</p>
<p><strong>Answer: (a)</strong></p>`
    },
    {
        uniqueId: "q3_4_usaaao_2019",
        id: "Q3-4",
        competition: "USAAAO",
        year: 2019,
        round: "First Round",
        module: "T12",
        moduleName: "Cosmology and the Structure of the Universe",
        difficultyClass: "easy",
        icon: "bolt",
        difficultyText: "2.5 / 10.0",
        title: "High-Redshift Quasar Luminosity Distance & Angular Diameter Separation",
        description: `<strong>3.</strong> A quasar with a bolometric flux of approximately \\(10^{-12}\\text{ erg s}^{-1}\\text{ cm}^{-2}\\) is observed at a redshift of 1.5, i.e., its comoving radial distance is about \\(4.4\\text{ Gpc}\\). What is the bolometric luminosity of the quasar?<br>
(a) \\(6.0 \\times 10^{11}\\,L_\\odot\\) &nbsp; (b) \\(3.8 \\times 10^{12}\\,L_\\odot\\) &nbsp; (c) \\(2.4 \\times 10^{13}\\,L_\\odot\\) &nbsp; (d) \\(6.3 \\times 10^{14}\\,L_\\odot\\)<br><br>
<strong>4.</strong> Now, let's assume that the quasar in the previous question is observed to have a companion galaxy which is 5 arcseconds apart. What is the projected linear separation of the companion galaxy from the quasar?<br>
(a) 107 kpc &nbsp; (b) 29 kpc &nbsp; (c) 74 kpc &nbsp; (d) 43 kpc`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 20px;">Concept: Cosmological distance measures in a flat FLRW universe: luminosity distance \\(d_L = (1+z)\\chi\\) and angular diameter distance \\(d_A = \\chi / (1+z)\\).</p>
<img src="assets/img/figures/usaaao_fr/q3_4_usaaao_2019_sol.svg" alt="USAAAO 2019 Q3–4 Solution — Flat-FLRW Cosmological Distances at z = 1.5" class="user-diagram" onclick="window.openImageModal(this)">
<p><strong>Solution:</strong></p>
<p><strong>Part 3 (Bolometric Luminosity via Luminosity Distance):</strong></p>
<p>In a spatially flat universe, the luminosity distance \\(d_L\\) relates to the comoving radial distance \\(\\chi = 4.4\\text{ Gpc}\\) at \\(z = 1.5\\) by:</p>
<p>$$ d_L = (1 + z)\\chi = (2.5)(4.4\\text{ Gpc}) = 11.0\\text{ Gpc} = 11.0 \\times 10^9 \\times 3.0857 \\times 10^{16}\\text{ m} = 3.394 \\times 10^{26}\\text{ m} $$</p>
<p>Converting the bolometric flux to SI: \\(F = 10^{-12}\\text{ erg s}^{-1}\\text{ cm}^{-2} = 10^{-15}\\text{ W m}^{-2}\\). Thus:</p>
<p>$$ L = 4\\pi d_L^2 F = 4\\pi (3.394 \\times 10^{26}\\text{ m})^2 (10^{-15}\\text{ W m}^{-2}) = 1.448 \\times 10^{39}\\text{ W} $$</p>
<p>Dividing by \\(L_\\odot = 3.828 \\times 10^{26}\\text{ W}\\):</p>
<p>$$ \\frac{L}{L_\\odot} = \\frac{1.448 \\times 10^{39}}{3.828 \\times 10^{26}} = 3.78 \\times 10^{12}\\,L_\\odot \\approx 3.8 \\times 10^{12}\\,L_\\odot $$</p>
<p><strong>Part 4 (Projected Physical Separation via Angular Diameter Distance):</strong></p>
<p>The angular diameter distance in a flat universe is:</p>
<p>$$ d_A = \\frac{\\chi}{1 + z} = \\frac{4.4\\text{ Gpc}}{2.5} = 1.76\\text{ Gpc} = 1.76 \\times 10^6\\text{ kpc} $$</p>
<p>For an angular separation \\(\\theta = 5'' = \\frac{5}{206{,}264.8}\\text{ rad} = 2.424 \\times 10^{-5}\\text{ rad}\\):</p>
<p>$$ s = d_A \\theta = (1.76 \\times 10^6\\text{ kpc})(2.424 \\times 10^{-5}) = 42.66\\text{ kpc} \\approx 43\\text{ kpc} $$</p>
<p><strong>Answers:</strong><br>3. <strong>(b)</strong><br>4. <strong>(d)</strong></p>`
    },
    {
        uniqueId: "q5_usaaao_2019",
        id: "Q5",
        competition: "USAAAO",
        year: 2019,
        round: "First Round",
        module: "T1",
        moduleName: "Positional Astronomy and Celestial Mechanics",
        difficultyClass: "easy",
        icon: "bolt",
        difficultyText: "1.6 / 10.0",
        title: "Annual Shortest & Longest Noon Shadows of the Burj Khalifa",
        description: `An observer is standing atop the Burj Khalifa, the tallest building on Earth (height \\(= 830\\text{ m}\\), latitude \\(= 25.2^\\circ\\text{ N}\\), longitude \\(= 55.3^\\circ\\text{ E}\\)). Which of the following options is the closest to the shortest and longest shadow on the ground at local noon time due to the building in a given year?<br><br>
(a) 10 m, 1050 m <br>
(b) 25 m, 950 m <br>
(c) 35 m, 850 m <br>
(d) 45 m, 750 m
<img src="assets/img/figures/usaaao_fr/q5_usaaao_2019_desc.svg" alt="USAAAO 2019 Q5 Setup — Burj Khalifa Annual Noon Shadows" class="user-diagram" onclick="window.openImageModal(this)">`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 20px;">Concept: Solstice solar meridian zenith distances at a subtropical latitude just north of the Tropic of Cancer.</p>
<img src="assets/img/figures/usaaao_fr/q5_usaaao_2019_sol.svg" alt="USAAAO 2019 Q5 Solution — Solstice Noon Shadows of the Burj Khalifa" class="user-diagram" onclick="window.openImageModal(this)">
<p><strong>Solution:</strong></p>
<p>At latitude \\(\\phi = 25.2^\\circ\\text{ N}\\) (just north of the Tropic of Cancer, \\(\\varepsilon = 23.44^\\circ\\)), the Sun always culminates south of the zenith, with local noon zenith distance \\(z = \\phi - \\delta_\\odot\\) and ground shadow length \\(L = h\\tan z\\):</p>
<ul>
    <li><strong>Shortest shadow (Summer Solstice, \\(\\delta_\\odot = +23.44^\\circ\\)):</strong>
    $$ z_{\\min} = 25.2^\\circ - 23.44^\\circ = 1.76^\\circ \\implies L_{\\min} = (830\\text{ m})\\tan(1.76^\\circ) \\approx 25.5\\text{ m} \\approx 25\\text{ m} $$</li>
    <li><strong>Longest shadow (Winter Solstice, \\(\\delta_\\odot = -23.44^\\circ\\)):</strong>
    $$ z_{\\max} = 25.2^\\circ - (-23.44^\\circ) = 48.64^\\circ \\implies L_{\\max} = (830\\text{ m})\\tan(48.64^\\circ) \\approx 943\\text{ m} \\approx 950\\text{ m} $$</li>
</ul>
<p><strong>Answer: (b)</strong></p>`
    },
    {
        uniqueId: "q6_usaaao_2019",
        id: "Q6",
        competition: "USAAAO",
        year: 2019,
        round: "First Round",
        module: "T1",
        moduleName: "Positional Astronomy and Celestial Mechanics",
        difficultyClass: "easy",
        icon: "bolt",
        difficultyText: "1.4 / 10.0",
        title: "Horizon Distance Ratio: Mount Everest vs. Olympus Mons",
        description: `Which of the following is closest to the ratio of the farthest distance to the horizon that can be seen by an observer standing on top of Mount Everest on Earth (height \\(= 8.8\\text{ km}\\)) and Olympus Mons on Mars (height \\(= 25\\text{ km}\\))?<br><br>
(a) 0.1 <br>
(b) 1 <br>
(c) 5 <br>
(d) 10
<img src="assets/img/figures/usaaao_fr/q6_usaaao_2019_desc.svg" alt="USAAAO 2019 Q6 Setup — Geometric Distance to the Horizon" class="user-diagram" onclick="window.openImageModal(this)">`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 20px;">Concept: Geometric horizon distance \\(d = \\sqrt{2Rh + h^2}\\) on Earth (\\(R_\\oplus = 6371\\text{ km}\\)) and Mars (\\(R_{\\text{Mars}} = 3390\\text{ km}\\)).</p>
<img src="assets/img/figures/usaaao_fr/q6_usaaao_2019_sol.svg" alt="USAAAO 2019 Q6 Solution — Horizon Distance Ratio: Everest vs. Olympus Mons" class="user-diagram" onclick="window.openImageModal(this)">
<p><strong>Solution:</strong></p>
<p>Using the exact spherical tangent horizon formula \\(d = \\sqrt{2Rh + h^2}\\):</p>
<p>$$ d_{\\text{Everest}} = \\sqrt{2(6371)(8.8) + 8.8^2} = \\sqrt{112{,}207} \\approx 335\\text{ km} $$</p>
<p>$$ d_{\\text{Olympus}} = \\sqrt{2(3390)(25) + 25^2} = \\sqrt{170{,}125} \\approx 412\\text{ km} $$</p>
<p>Taking the ratio:</p>
<p>$$ \\frac{d_{\\text{Everest}}}{d_{\\text{Olympus}}} = \\frac{335}{412} \\approx 0.81 \\approx 1 $$</p>
<p><strong>Answer: (b)</strong></p>`
    },
    {
        uniqueId: "q7_usaaao_2019",
        id: "Q7",
        competition: "USAAAO",
        year: 2019,
        round: "First Round",
        module: "T2",
        moduleName: "Radiation Physics and Relativity Fundamentals",
        difficultyClass: "easy",
        icon: "bolt",
        difficultyText: "1.6 / 10.0",
        title: "Rayleigh–Jeans Power-Law Exponents in Wavelength Space",
        description: `An observer measures the black-body spectrum for a variety of bodies as a function of temperature and wavelength in the long wavelength limit (\\(\\frac{hc}{\\lambda} \\ll k_B T\\)) and finds that his data approximately fits the relationship \\(\\log(I) = a + b\\log(T) + c\\log(\\lambda)\\). Here, \\(I\\) is the spectral intensity in terms of wavelength, \\(T\\) is the temperature of the body and \\(\\lambda\\) is the wavelength. Which of the following are the expected values of \\(b\\) and \\(c\\)?<br><br>
(a) \\(1, -4\\) <br>
(b) \\(1, 4\\) <br>
(c) \\(4, 1\\) <br>
(d) \\(-4, 1\\)`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 20px;">Concept: Long-wavelength (Rayleigh–Jeans) Taylor expansion of Planck's blackbody law \\(B_\\lambda(T)\\).</p>
<img src="assets/img/figures/usaaao_fr/q7_usaaao_2019_sol.svg" alt="USAAAO 2019 Q7 Solution — Rayleigh–Jeans Power-Law Exponents" class="user-diagram" onclick="window.openImageModal(this)">
<p><strong>Solution:</strong></p>
<p>Planck's spectral radiance per unit wavelength is:</p>
<p>$$ B_\\lambda(T) = \\frac{2hc^2}{\\lambda^5} \\frac{1}{e^{hc / (\\lambda k_B T)} - 1} $$</p>
<p>In the Rayleigh–Jeans limit \\(x = \\frac{hc}{\\lambda k_B T} \\ll 1\\), we expand \\(e^x - 1 \\approx x\\):</p>
<p>$$ B_\\lambda(T) \\approx \\frac{2hc^2}{\\lambda^5} \\cdot \\frac{\\lambda k_B T}{hc} = 2 c k_B \\, T^1 \\lambda^{-4} $$</p>
<p>Taking logarithms:</p>
<p>$$ \\log(I) = \\log(2 c k_B) + 1 \\cdot \\log(T) - 4 \\cdot \\log(\\lambda) $$</p>
<p>Reading off the exponents directly gives \\(b = 1\\) and \\(c = -4\\).</p>
<p><strong>Answer: (a)</strong></p>`
    },
    {
        uniqueId: "q8_9_usaaao_2019",
        id: "Q8-9",
        competition: "USAAAO",
        year: 2019,
        round: "First Round",
        module: "T1",
        moduleName: "Positional Astronomy and Celestial Mechanics",
        difficultyClass: "easy",
        icon: "bolt",
        difficultyText: "3.5 / 10.0",
        title: "Trans-Mars Injection Delta-V & Martian-Baseline Stellar Parallax",
        description: `<strong>8.</strong> Suppose a spacecraft were orbiting in a low Earth orbit at an altitude of 400 km. The spacecraft makes a single orbital maneuver to place it into a Mars transfer orbit. Delta-v (\\(\\Delta v\\)) refers to the change in velocity during an orbital maneuver. What is the \\(\\Delta v\\) required for this trans-Mars injection? The semimajor axes of the orbits of Earth and Mars are \\(1.496 \\times 10^8\\text{ km}\\) and \\(2.279 \\times 10^8\\text{ km}\\), respectively.<br>
(a) 2.94 km/s &nbsp; (b) 3.57 km/s &nbsp; (c) 6.12 km/s &nbsp; (d) 10.85 km/s &nbsp; (e) 11.24 km/s<br><br>
<strong>9.</strong> After entering Mars orbit, the spacecraft finds that over the course of the martian year, the position of Star A varies by 613.7 milliarcseconds (mas) due to the movement of the spacecraft around the sun. Determine the distance to Star A.<br>
(a) 1.629 pc &nbsp; (b) 2.482 pc &nbsp; (c) 3.259 pc &nbsp; (d) 4.965 pc &nbsp; (e) 6.518 pc
<img src="assets/img/figures/usaaao_fr/q8_9_usaaao_2019_desc.svg" alt="USAAAO 2019 Q8–9 Setup — Trans-Mars Injection & Martian Parallax" class="user-diagram" onclick="window.openImageModal(this)">`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 20px;">Concept: Patched-conics interplanetary Hohmann transfer (Oberth effect / hyperbolic excess speed \\(v_\\infty\\)) and trigonometric parallax from a Martian orbital baseline.</p>
<img src="assets/img/figures/usaaao_fr/q8_9_usaaao_2019_sol.svg" alt="USAAAO 2019 Q8–9 Solution — Patched-Conics TMI & Martian Parallax" class="user-diagram" onclick="window.openImageModal(this)">
<p><strong>Solution:</strong></p>
<p><strong>Part 8 (Patched-Conics Trans-Mars Injection \\(\\Delta v\\)):</strong></p>
<p>First find the heliocentric Hohmann transfer semi-major axis \\(a_t = \\frac{1.496 + 2.279}{2} \\times 10^{11}\\text{ m} = 1.8875 \\times 10^{11}\\text{ m}\\). Earth's circular orbital speed and the heliocentric perihelion speed of the transfer ellipse are:</p>
<p>$$ v_\\oplus = \\sqrt{\\frac{G M_\\odot}{a_\\oplus}} = \\sqrt{\\frac{(6.6743 \\times 10^{-11})(1.9885 \\times 10^{30})}{1.496 \\times 10^{11}}} = 29.785\\text{ km/s} $$</p>
<p>$$ v_t = \\sqrt{G M_\\odot\\left(\\frac{2}{a_\\oplus} - \\frac{1}{a_t}\\right)} = 32.729\\text{ km/s} $$</p>
<p>Thus the required hyperbolic excess velocity escaping Earth's Hill sphere is \\(v_\\infty = v_t - v_\\oplus = 2.944\\text{ km/s}\\). At LEO radius \\(r_{\\text{LEO}} = 6371 + 400 = 6771\\text{ km}\\), circular speed is \\(v_{\\text{LEO}} = \\sqrt{GM_\\oplus / r_{\\text{LEO}}} = 7.673\\text{ km/s}\\), and escape energy conservation gives the required perigee injection speed:</p>
<p>$$ v_{\\text{inj}} = \\sqrt{v_\\infty^2 + \\frac{2 G M_\\oplus}{r_{\\text{LEO}}}} = \\sqrt{(2.944)^2 + 2(7.673)^2} = \\sqrt{8.667 + 117.75} = 11.243\\text{ km/s} $$</p>
<p>The single impulsive burn from LEO is therefore:</p>
<p>$$ \\Delta v = v_{\\text{inj}} - v_{\\text{LEO}} = 11.243 - 7.673 = 3.570\\text{ km/s} \\approx 3.57\\text{ km/s} $$</p>
<p><strong>Part 9 (Stellar Distance from Martian Annual Parallax):</strong></p>
<p>Over a full Martian year, the star oscillates back and forth across a total peak-to-peak angle of \\(2p_{\\text{Mars}} = 613.7\\text{ mas}\\), giving a Martian parallax semi-amplitude of \\(p_{\\text{Mars}} = 306.85\\text{ mas} = 0.30685''\\). Using Mars's orbital baseline \\(a_{\\text{Mars}} = \\frac{2.279}{1.496} = 1.5234\\text{ AU}\\):</p>
<p>$$ d = \\frac{a_{\\text{Mars}}\\text{ (AU)}}{p_{\\text{Mars}}\\text{ (arcsec)}} = \\frac{1.5234}{0.30685} = 4.965\\text{ pc} $$</p>
<p><strong>Answers:</strong><br>8. <strong>(b)</strong><br>9. <strong>(d)</strong></p>`
    },
    {
        uniqueId: "q10_usaaao_2019",
        id: "Q10",
        competition: "USAAAO",
        year: 2019,
        round: "First Round",
        module: "T9",
        moduleName: "Planetary Systems and Formation",
        difficultyClass: "easy",
        icon: "bolt",
        difficultyText: "2.3 / 10.0",
        title: "Exoplanet Mass from Stellar Radial Velocity Variations",
        description: `Star A, of mass \\(3.5\\,M_\\odot\\), shows radial velocity variations \\(24.2\\text{ m/s}\\) in amplitude and \\(23.22\\text{ years}\\) in period, suggesting the presence of an orbiting exoplanet. Which of the following is closest to the mass of the exoplanet in terms of Jupiter's masses (\\(M_J\\))? Assume the exoplanet's orbit is circular and has inclination \\(90^\\circ\\). The mass of Jupiter is \\(1.898 \\times 10^{27}\\text{ kg}\\). Assume the mass of the planet is much smaller than that of Star A.<br><br>
(a) \\(0.7\\,M_J\\) <br>
(b) \\(2.1\\,M_J\\) <br>
(c) \\(5.6\\,M_J\\) <br>
(d) \\(9.9\\,M_J\\) <br>
(e) \\(13.2\\,M_J\\)`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 20px;">Concept: Radial velocity semi-amplitude formula for an edge-on circular orbit (\\(M_p \\ll M_*\\)).</p>
<img src="assets/img/figures/usaaao_fr/q10_usaaao_2019_sol.svg" alt="USAAAO 2019 Q10 Solution — Exoplanet Mass from Stellar Radial Velocity" class="user-diagram" onclick="window.openImageModal(this)">
<p><strong>Solution:</strong></p>
<p>For a circular, edge-on (\\(\\sin i = 1\\)) orbit with \\(M_p \\ll M_*\\), combining Kepler's Third Law with barycentric momentum conservation yields:</p>
<p>$$ M_p = K \\left(\\frac{P}{2\\pi G}\\right)^{1/3} M_*^{2/3} $$</p>
<p>Converting \\(P = 23.22\\text{ yr} \\times 3.156 \\times 10^7\\text{ s/yr} = 7.328 \\times 10^8\\text{ s}\\) and \\(M_* = 3.5(1.9885 \\times 10^{30}\\text{ kg}) = 6.960 \\times 10^{30}\\text{ kg}\\):</p>
<p>$$ M_p = (24.2) \\left(\\frac{7.328 \\times 10^8}{2\\pi(6.6743 \\times 10^{-11})}\\right)^{1/3} (6.960 \\times 10^{30})^{2/3} $$</p>
<p>$$ M_p = (24.2)(1.2045 \\times 10^6)(3.645 \\times 10^{20}) = 1.063 \\times 10^{28}\\text{ kg} $$</p>
<p>Dividing by \\(M_J = 1.898 \\times 10^{27}\\text{ kg}\\):</p>
<p>$$ \\frac{M_p}{M_J} = \\frac{1.063 \\times 10^{28}}{1.898 \\times 10^{27}} \\approx 5.60\\,M_J $$</p>
<p><strong>Answer: (c)</strong></p>`
    },
    {
        uniqueId: "q11_usaaao_2019",
        id: "Q11",
        competition: "USAAAO",
        year: 2019,
        round: "First Round",
        module: "T3",
        moduleName: "Astronomical Instrumentation",
        difficultyClass: "easy",
        icon: "bolt",
        difficultyText: "1.6 / 10.0",
        title: "Minimum Aperture to Directly Image β Pictoris b",
        description: `Whether or not a diffraction-limited optical system is able to resolve two points as distinct can be determined by the Rayleigh criterion. \\(\\beta\\) Pictoris b is one of the first exoplanets discovered using direct imaging. The star system is located 19.44 pc away, and \\(\\beta\\) Pictoris b is located 9.2 AU from the host star. When viewing in infrared (\\(\\lambda = 1650\\text{ nm}\\)), what is the minimum telescope diameter that is able to resolve \\(\\beta\\) Pictoris and its exoplanet under the Rayleigh criterion?<br><br>
(a) 0.719 m <br>
(b) 0.877 m <br>
(c) 1.142 m <br>
(d) 1.438 m <br>
(e) 1.755 m`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 20px;">Concept: Angular separation in AU/pc units and Rayleigh criterion \\(D = 1.22\\lambda / \\theta\\).</p>
<img src="assets/img/figures/usaaao_fr/q11_usaaao_2019_sol.svg" alt="USAAAO 2019 Q11 Solution — Minimum Aperture to Resolve β Pictoris b" class="user-diagram" onclick="window.openImageModal(this)">
<p><strong>Solution:</strong></p>
<p>The maximum projected angular separation between \\(\\beta\\) Pictoris and \\(\\beta\\) Pictoris b is:</p>
<p>$$ \\theta = \\frac{9.2\\text{ AU}}{19.44\\text{ pc}} = 0.47325'' = \\frac{0.47325}{206{,}264.8}\\text{ rad} = 2.2944 \\times 10^{-6}\\text{ rad} $$</p>
<p>Applying the Rayleigh criterion at \\(\\lambda = 1650\\text{ nm} = 1.65 \\times 10^{-6}\\text{ m}\\):</p>
<p>$$ D = \\frac{1.22\\lambda}{\\theta} = \\frac{1.22(1.65 \\times 10^{-6}\\text{ m})}{2.2944 \\times 10^{-6}\\text{ rad}} \\approx 0.877\\text{ m} $$</p>
<p><strong>Answer: (b)</strong></p>`
    },
    {
        uniqueId: "q12_usaaao_2019",
        id: "Q12",
        competition: "USAAAO",
        year: 2019,
        round: "First Round",
        module: "T1",
        moduleName: "Positional Astronomy and Celestial Mechanics",
        difficultyClass: "easy",
        icon: "bolt",
        difficultyText: "1.9 / 10.0",
        title: "Meridian Transit Time of the Orion Nebula on February 1",
        description: `The celestial coordinates of the Orion Nebula are RA \\(05^{\\text{h}}35^{\\text{m}}\\), Dec \\(-05^\\circ 23'\\). Which of the following is closest to the time (local solar time) when the Orion Nebula would cross the meridian on the night of February 1st 2019? The date of the vernal equinox of 2019 is March 20th.<br><br>
(a) 08:40 PM <br>
(b) 10:22 PM <br>
(c) 12:00 AM <br>
(d) 01:38 AM <br>
(e) 03:20 AM`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 20px;">Concept: Computing Local Solar Time of upper culmination from Right Ascension difference relative to the Sun.</p>
<img src="assets/img/figures/usaaao_fr/q12_usaaao_2019_sol.svg" alt="USAAAO 2019 Q12 Solution — Orion Nebula Meridian Transit on February 1" class="user-diagram" onclick="window.openImageModal(this)">
<p><strong>Solution:</strong></p>
<p>February 1 is 47 days before the vernal equinox (March 20, when \\(\\text{RA}_\\odot = 0^{\\text{h}} = 24^{\\text{h}}\\)). Since the Sun advances eastward by \\(24^{\\text{h}} / 365.25\\text{ d} = 3.9425\\text{ min/day}\\):</p>
<p>$$ \\text{RA}_\\odot(\\text{Feb 1}) \\approx 24^{\\text{h}} - 47(3.9425^{\\text{m}}) = 24^{\\text{h}} - 3^{\\text{h}}05^{\\text{m}} = 20^{\\text{h}}55^{\\text{m}} $$</p>
<p>The Sun crosses the meridian at local solar noon (12:00 PM). The Orion Nebula (\\(\\text{RA} = 5^{\\text{h}}35^{\\text{m}}\\)) crosses the meridian after solar noon by an interval equal to \\(\\Delta\\text{RA} = (5^{\\text{h}}35^{\\text{m}} - 20^{\\text{h}}55^{\\text{m}}) \\bmod 24^{\\text{h}} = 8^{\\text{h}}40^{\\text{m}}\\), giving a transit time of:</p>
<p>$$ 12:00\\text{ PM} + 8^{\\text{h}}40^{\\text{m}} = \\mathbf{08:40\\text{ PM}} $$</p>
<p><strong>Answer: (a)</strong></p>`
    },
    {
        uniqueId: "q13_usaaao_2019",
        id: "Q13",
        competition: "USAAAO",
        year: 2019,
        round: "First Round",
        module: "T6",
        moduleName: "Interstellar Medium and Star Formation",
        difficultyClass: "easy",
        icon: "bolt",
        difficultyText: "1.6 / 10.0",
        title: "Absolute Magnitude of a Reddened Yellow Hypergiant",
        description: `A yellow hypergiant located 1.04 kpc away has an apparent visual magnitude of 1.49 and a \\(B - V\\) color excess of 0.29. Assuming \\(R_V\\), the ratio of \\(V\\)-band extinction to \\(B - V\\) color excess, is 3.1, determine the absolute visual magnitude of the star.<br><br>
(a) \\(-9.5\\) <br>
(b) \\(-8.9\\) <br>
(c) \\(-8.6\\) <br>
(d) \\(-8.3\\) <br>
(e) \\(-7.7\\)`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 20px;">Concept: Interstellar dust reddening \\(A_V = R_V E(B-V)\\) and the extinction-corrected distance modulus.</p>
<img src="assets/img/figures/usaaao_fr/q13_usaaao_2019_sol.svg" alt="USAAAO 2019 Q13 Solution — Interstellar Extinction & Absolute Magnitude" class="user-diagram" onclick="window.openImageModal(this)">
<p><strong>Solution:</strong></p>
<p>First compute the visual-band interstellar extinction \\(A_V\\):</p>
<p>$$ A_V = R_V E(B - V) = (3.1)(0.29) = 0.899\\text{ mag} $$</p>
<p>Using the distance modulus with \\(d = 1.04\\text{ kpc} = 1040\\text{ pc}\\):</p>
<p>$$ M_V = m_V - 5\\log_{10}\\left(\\frac{d}{10\\text{ pc}}\\right) - A_V = 1.49 - 5\\log_{10}(104) - 0.899 $$</p>
<p>$$ M_V = 1.49 - 5(2.0170) - 0.899 = 1.49 - 10.085 - 0.899 = -9.494 \\approx -9.5 $$</p>
<p><strong>Answer: (a)</strong></p>`
    },
    {
        uniqueId: "q14_usaaao_2019",
        id: "Q14",
        competition: "USAAAO",
        year: 2019,
        round: "First Round",
        module: "T5",
        moduleName: "Stellar Structure and Atmospheres",
        difficultyClass: "easy",
        icon: "bolt",
        difficultyText: "1.8 / 10.0",
        title: "Solar pp-Chain Neutrino Flux at Mars",
        description: `The pp chain is a primary energy generation mechanism in the Sun. Each run of the process \\(2\\text{H} + e \\to \\text{D} + \\nu\\) releases 26.73 MeV of energy. Calculate the neutrino flux on the surface of Mars (in neutrinos per \\(\\text{m}^2\\cdot\\text{s}\\)), assuming that the pp chain is responsible for 100% of the Sun's energy generation. (Mars is at a distance of 1.52 AU.)<br><br>
(a) \\(2.54 \\times 10^{13}\\) <br>
(b) \\(3.17 \\times 10^{16}\\) <br>
(c) \\(1.37 \\times 10^{14}\\) <br>
(d) \\(5.94 \\times 10^{12}\\) <br>
(e) \\(4.45 \\times 10^{15}\\)`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 20px;">Concept: Estimating solar neutrino flux from the solar luminosity and nuclear reaction energy release per emitted neutrino.</p>
<p><strong>Solution:</strong></p>
<p>Taking the prompt's stated energy per neutrino reaction \\(E = 26.73\\text{ MeV} = 26.73 \\times 10^6 \\times 1.6022 \\times 10^{-19}\\text{ J} = 4.283 \\times 10^{-12}\\text{ J}\\), the total solar emission rate of these reactions is:</p>
<p>$$ \\dot{N} = \\frac{L_\\odot}{E} = \\frac{3.828 \\times 10^{26}\\text{ W}}{4.283 \\times 10^{-12}\\text{ J}} = 8.938 \\times 10^{37}\\text{ s}^{-1} $$</p>
<p>Distributing isotropically over a sphere of radius \\(d_{\\text{Mars}} = 1.52\\text{ AU} = 2.274 \\times 10^{11}\\text{ m}\\):</p>
<p>$$ \\Phi_\\nu = \\frac{\\dot{N}}{4\\pi d_{\\text{Mars}}^2} = \\frac{8.938 \\times 10^{37}}{4\\pi(2.274 \\times 10^{11}\\text{ m})^2} \\approx 1.375 \\times 10^{14}\\text{ m}^{-2}\\text{s}^{-1} \\approx 1.37 \\times 10^{14}\\text{ m}^{-2}\\text{s}^{-1} $$</p>
<p><em>(Nuclear physics note: In the true solar pp-I chain, \\(4p \\to {}^4\\text{He} + 2e^+ + 2\\nu_e + 26.73\\text{ MeV}\\) actually produces <strong>2 neutrinos</strong> per \\(26.73\\text{ MeV}\\), which doubles the real solar neutrino flux at Mars to \\(2.75 \\times 10^{14}\\text{ m}^{-2}\\text{s}^{-1}\\); the exam statement simplified this to 1 neutrino per \\(26.73\\text{ MeV}\\) to yield choice (c).)</em></p>
<p><strong>Answer: (c)</strong></p>`
    },
    {
        uniqueId: "q15_usaaao_2019",
        id: "Q15",
        competition: "USAAAO",
        year: 2019,
        round: "First Round",
        module: "T7",
        moduleName: "Stellar Evolution",
        difficultyClass: "theory",
        icon: "brain",
        difficultyText: "THEORY",
        title: "Leavitt Law for Cepheid Variable Standard Candles",
        description: `A relation between which of the following pairs of properties of Cepheid variables makes Cepheid variables, specifically, useful objects for determining stellar distances?<br><br>
(a) Mass and Temperature <br>
(b) Period and Luminosity <br>
(c) Temperature and Period <br>
(d) Mass and Luminosity <br>
(e) Period and Radius`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 20px;">Concept: Henrietta Swan Leavitt's Period–Luminosity relation for pulsating Cepheid supergiants.</p>
<p><strong>Solution:</strong></p>
<p>Classical Cepheids obey a tight empirical <strong>Period–Luminosity relation</strong> (the Leavitt Law): measuring a Cepheid's pulsation period \\(P\\) directly from its light curve yields its mean intrinsic luminosity (absolute magnitude \\(M\\)), which combined with its apparent magnitude \\(m\\) yields the distance via the distance modulus.</p>
<p><strong>Answer: (b)</strong></p>`
    },
    {
        uniqueId: "q16_usaaao_2019",
        id: "Q16",
        competition: "USAAAO",
        year: 2019,
        round: "First Round",
        module: "T8",
        moduleName: "Stellar Remnants and General Relativity",
        difficultyClass: "easy",
        icon: "bolt",
        difficultyText: "1.9 / 10.0",
        title: "Average Density of a Chandrasekhar-Mass Black Hole",
        description: `Assuming that the Chandrasekhar Limit is 1.4 Solar masses, estimate the maximum average density (in \\(\\text{kg/m}^3\\)) of a Chandrasekhar mass black hole.<br><br>
(a) \\(1.5 \\times 10^{22}\\) <br>
(b) \\(4.7 \\times 10^{14}\\) <br>
(c) \\(8.2 \\times 10^{10}\\) <br>
(d) \\(9.4 \\times 10^{18}\\) <br>
(e) \\(7.1 \\times 10^{26}\\)`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 20px;">Concept: Mean enclosed density within a Schwarzschild event horizon \\(\\bar{\\rho} = \\frac{3 c^6}{32\\pi G^3 M^2}\\).</p>
<p><strong>Solution:</strong></p>
<p>For a black hole of mass \\(M = 1.4\\,M_\\odot = 2.784 \\times 10^{30}\\text{ kg}\\), its Schwarzschild radius is:</p>
<p>$$ R_s = \\frac{2GM}{c^2} = \\frac{2(6.6743 \\times 10^{-11})(2.784 \\times 10^{30})}{(2.9979 \\times 10^8)^2} = 4135\\text{ m} $$</p>
<p>Computing the mean density within the spherical volume \\(V = \\frac{4}{3}\\pi R_s^3\\):</p>
<p>$$ \\bar{\\rho} = \\frac{M}{\\frac{4}{3}\\pi R_s^3} = \\frac{2.784 \\times 10^{30}\\text{ kg}}{\\frac{4}{3}\\pi (4135\\text{ m})^3} = \\frac{2.784 \\times 10^{30}}{2.961 \\times 10^{11}} \\approx 9.40 \\times 10^{18}\\text{ kg/m}^3 $$</p>
<p><strong>Answer: (d)</strong></p>`
    },
    {
        uniqueId: "q17_usaaao_2019",
        id: "Q17",
        competition: "USAAAO",
        year: 2019,
        round: "First Round",
        module: "T5",
        moduleName: "Stellar Structure and Atmospheres",
        difficultyClass: "easy",
        icon: "bolt",
        difficultyText: "2.1 / 10.0",
        title: "Sunspot Realignment Period Under Solar Differential Rotation",
        description: `The Sun's differential rotation can be estimated with the equation \\(\\omega = X + Y\\sin^2(\\phi) + Z\\sin^4(\\phi)\\), where \\(\\omega\\) is the angular velocity in degrees per day, \\(\\phi\\) is solar latitude, and \\(X, Y,\\) and \\(Z\\) are constants (equal to \\(15\\), \\(-2.5\\), and \\(-2\\) degrees per day respectively). Two sunspots are spotted along the same solar meridian, one at \\(0^\\circ\\) and the other at \\(40^\\circ\\). Assuming that the sunspots do not disappear or change latitude and move with the same velocity as the surface of the sun, after how many days will the sunspots be aligned once again? Round your answer to the nearest day.<br><br>
(a) 142 <br>
(b) 202 <br>
(c) 262 <br>
(d) 312 <br>
(e) 372
<img src="assets/img/figures/usaaao_fr/q17_usaaao_2019_desc.svg" alt="USAAAO 2019 Q17 Setup — Sunspots Under Solar Differential Rotation" class="user-diagram" onclick="window.openImageModal(this)">`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 20px;">Concept: Synodic lapping period between two latitudes rotating differentially on the solar photosphere.</p>
<img src="assets/img/figures/usaaao_fr/q17_usaaao_2019_sol.svg" alt="USAAAO 2019 Q17 Solution — Solar Differential Rotation & Realignment Period" class="user-diagram" onclick="window.openImageModal(this)">
<p><strong>Solution:</strong></p>
<p>At the equator (\\(\\phi = 0^\\circ\\)), \\(\\omega(0^\\circ) = 15^\\circ/\\text{day}\\). At latitude \\(\\phi = 40^\\circ\\) (where \\(\\sin 40^\\circ = 0.64279\\), \\(\\sin^2 40^\\circ = 0.41318\\), \\(\\sin^4 40^\\circ = 0.17071\\)):</p>
<p>$$ \\omega(40^\\circ) = 15 - 2.5(0.41318) - 2(0.17071) = 15 - 1.0329 - 0.3414 = 13.6256^\\circ/\\text{day} $$</p>
<p>The relative angular drift rate between the two sunspots is:</p>
<p>$$ \\Delta\\omega = \\omega(0^\\circ) - \\omega(40^\\circ) = 1.3744^\\circ/\\text{day} $$</p>
<p>They realign on the same solar meridian once the equatorial spot laps the \\(40^\\circ\\) spot by \\(360^\\circ\\):</p>
<p>$$ T = \\frac{360^\\circ}{\\Delta\\omega} = \\frac{360}{1.3744} = 261.94\\text{ days} \\approx 262\\text{ days} $$</p>
<p><strong>Answer: (c)</strong></p>`
    },
    {
        uniqueId: "q18_usaaao_2019",
        id: "Q18",
        competition: "USAAAO",
        year: 2019,
        round: "First Round",
        module: "T4",
        moduleName: "Stellar Parameters and Spectral Classification",
        difficultyClass: "easy",
        icon: "bolt",
        difficultyText: "1.9 / 10.0",
        title: "Total Mass of an Eclipsing Binary from Eclipse Spacing",
        description: `An observer generates a light curve of a binary system, and notices two different minima that repeat periodically (in an alternating fashion). The time between when the light curve reaches the first minimum and the second minimum is 285.7 days. In solar masses, estimate the total mass of the binary system if the two stellar bodies are separated by a mean distance of 4.1 AU.<br><br>
(a) 0.0002 <br>
(b) 0.0008 <br>
(c) 28 <br>
(d) 56 <br>
(e) 112`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 20px;">Concept: Relating the primary-to-secondary eclipse interval (\\(P/2\\) for a circular eclipsing binary) to total system mass via Kepler's Third Law.</p>
<img src="assets/img/figures/usaaao_fr/q18_usaaao_2019_sol.svg" alt="USAAAO 2019 Q18 Solution — Eclipsing Binary Period & Total Mass" class="user-diagram" onclick="window.openImageModal(this)">
<p><strong>Solution:</strong></p>
<p>In a circular eclipsing binary, primary and secondary eclipses occur half an orbital period apart. Thus the full orbital period is:</p>
<p>$$ P = 2 \\times 285.7\\text{ days} = 571.4\\text{ days} = \\frac{571.4}{365.25}\\text{ yr} = 1.5644\\text{ yr} $$</p>
<p>Applying Kepler's Third Law with \\(a = 4.1\\text{ AU}\\):</p>
<p>$$ M_1 + M_2 = \\frac{a^3}{P^2} = \\frac{(4.1)^3}{(1.5644)^2} = \\frac{68.921}{2.4474} \\approx 28.16\\,M_\\odot \\approx 28\\,M_\\odot $$</p>
<p><strong>Answer: (c)</strong></p>`
    },
    {
        uniqueId: "q19_usaaao_2019",
        id: "Q19",
        competition: "USAAAO",
        year: 2019,
        round: "First Round",
        module: "T1",
        moduleName: "Positional Astronomy and Celestial Mechanics",
        difficultyClass: "easy",
        icon: "bolt",
        difficultyText: "2.1 / 10.0",
        title: "Altitude of Eltanin from Equatorial Coordinates & LST",
        description: `Eltanin, the brightest star in Draco, has the approximate coordinates RA: \\(17^{\\text{h}}56^{\\text{m}}\\), Dec: \\(+51.5^\\circ\\). Given that at the observer's location, the latitude is \\(+50^\\circ\\) and the local sidereal time is 14:00, how far above the horizon will Eltanin appear? Round your answer to the nearest degree.<br><br>
(a) 26 <br>
(b) 54 <br>
(c) 59 <br>
(d) 89 <br>
(e) The star is below the horizon`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 20px;">Concept: Equatorial-to-horizontal coordinate transformation using the spherical law of cosines.</p>
<img src="assets/img/figures/usaaao_fr/q19_usaaao_2019_sol.svg" alt="USAAAO 2019 Q19 Solution — Altitude of Eltanin via Spherical Trigonometry" class="user-diagram" onclick="window.openImageModal(this)">
<p><strong>Solution:</strong></p>
<p>First calculate Eltanin's Hour Angle \\(H = \\text{LST} - \\alpha\\):</p>
<p>$$ H = 14^{\\text{h}}00^{\\text{m}} - 17^{\\text{h}}56^{\\text{m}} = -3^{\\text{h}}56^{\\text{m}} = -3.9333^{\\text{h}} \\times 15^\\circ/\\text{h} = -59.0^\\circ $$</p>
<p>Apply the spherical altitude formula with \\(\\phi = 50^\\circ\\) and \\(\\delta = 51.5^\\circ\\):</p>
<p>$$ \\sin h = \\sin\\phi\\sin\\delta + \\cos\\phi\\cos\\delta\\cos H $$</p>
<p>$$ \\sin h = \\sin(50^\\circ)\\sin(51.5^\\circ) + \\cos(50^\\circ)\\cos(51.5^\\circ)\\cos(-59^\\circ) $$</p>
<p>$$ \\sin h = (0.76604)(0.78261) + (0.64279)(0.62251)(0.51504) = 0.59951 + 0.20609 = 0.80560 $$</p>
<p>$$ h = \\arcsin(0.80560) \\approx 53.67^\\circ \\approx 54^\\circ $$</p>
<p><strong>Answer: (b)</strong></p>`
    },
    {
        uniqueId: "q20_usaaao_2019",
        id: "Q20",
        competition: "USAAAO",
        year: 2019,
        round: "First Round",
        module: "T4",
        moduleName: "Stellar Parameters and Spectral Classification",
        difficultyClass: "theory",
        icon: "brain",
        difficultyText: "THEORY",
        title: "Upper-Left Region of the Hertzsprung–Russell Diagram",
        description: `Stellar bodies located in the top left of a Hertzsprung–Russell diagram necessarily have which properties?<br><br>
(a) Low absolute magnitude, Low effective temperature <br>
(b) Low absolute magnitude, High effective temperature <br>
(c) High absolute magnitude, High effective temperature <br>
(d) High absolute magnitude, Low effective temperature <br>
(e) Intermediate absolute magnitude, Intermediate effective temperature`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 20px;">Concept: Inverted magnitude scale and reversed temperature axis on the H–R diagram.</p>
<p><strong>Solution:</strong></p>
<p>On a standard H–R diagram, moving <em>left</em> corresponds to <strong>high effective temperature</strong> (hot O/B stars), and moving <em>up</em> corresponds to high luminosity—which on the inverted astronomical magnitude scale means a <strong>low (small or strongly negative) absolute magnitude</strong>.</p>
<p><strong>Answer: (b)</strong></p>`
    },
    {
        uniqueId: "q21_usaaao_2019",
        id: "Q21",
        competition: "USAAAO",
        year: 2019,
        round: "First Round",
        module: "T12",
        moduleName: "Cosmology and the Structure of the Universe",
        difficultyClass: "theory",
        icon: "brain",
        difficultyText: "THEORY",
        title: "Ordering Rungs of the Cosmic Distance Ladder",
        description: `Which of the following correctly orders the following distance indicators from the smallest to largest scale?<br><br>
(a) Stellar parallax, spectroscopic parallax, RR Lyrae variables, Hubble constant <br>
(b) Spectroscopic parallax, stellar parallax, RR Lyrae variables, Hubble constant <br>
(c) Stellar parallax, RR Lyrae variables, spectroscopic parallax, Hubble constant <br>
(d) Stellar parallax, spectroscopic parallax, Hubble constant, RR Lyrae variables <br>
(e) Spectroscopic parallax, stellar parallax, Hubble constant, RR Lyrae variables`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 20px;">Concept: Distance reach of consecutive rungs along the extragalactic distance ladder.</p>
<p><strong>Solution:</strong></p>
<ol>
    <li><strong>Stellar (trigonometric) parallax:</strong> Direct geometric rung, reaching nearby stars up to \\(\\sim 1\\text{--}10\\text{ kpc}\\) (with Gaia).</li>
    <li><strong>Spectroscopic parallax (main-sequence fitting):</strong> Uses spectral classification and H–R luminosity calibration across the Milky Way (\\(\\sim 10\\text{ kpc}\\)).</li>
    <li><strong>RR Lyrae variables:</strong> Luminous horizontal-branch standard candles visible throughout the Galactic halo, globular clusters, and Local Group galaxies (up to \\(\\sim 1\\text{ Mpc}\\)).</li>
    <li><strong>Hubble constant (Hubble–Lemaître Law):</strong> Cosmological redshift–distance relation reaching Gpc scales across the observable universe.</li>
</ol>
<p><strong>Answer: (a)</strong></p>`
    },
    {
        uniqueId: "q22_usaaao_2019",
        id: "Q22",
        competition: "USAAAO",
        year: 2019,
        round: "First Round",
        module: "T1",
        moduleName: "Positional Astronomy and Celestial Mechanics",
        difficultyClass: "theory",
        icon: "brain",
        difficultyText: "THEORY",
        title: "Phase of Earth Viewed from Mars at Quadrature",
        description: `As seen from Mars, what phase will Earth appear to be in when Mars is at quadrature from Earth?<br><br>
(a) New <br>
(b) Crescent <br>
(c) Quarter <br>
(d) Gibbous <br>
(e) Full`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 20px;">Concept: Reciprocal Sun–Earth–Mars right-triangle geometry at quadrature (equivalent to Earth's greatest elongation from Mars).</p>
<img src="assets/img/figures/usaaao_fr/q22_usaaao_2019_sol.svg" alt="USAAAO 2019 Q22 Solution — Earth Phase Viewed from Mars at Quadrature" class="user-diagram" onclick="window.openImageModal(this)">
<p><strong>Solution:</strong></p>
<p>When Mars is at quadrature as viewed from Earth, the angle \\(\\angle\\text{Sun–Earth–Mars} = 90^\\circ\\). Notice that \\(\\angle\\text{Sun–Earth–Mars}\\) is simultaneously the <strong>phase angle \\(\\alpha\\) of Earth as seen from Mars</strong> (i.e., Earth is at its greatest elongation as an inferior planet in the Martian sky!). With phase angle \\(\\alpha = 90^\\circ\\), the illuminated fraction of Earth's disk is \\(k = (1 + \\cos 90^\\circ)/2 = 1/2\\), which is a <strong>Quarter</strong> phase.</p>
<p><strong>Answer: (c)</strong></p>`
    },
    {
        uniqueId: "q23_usaaao_2019",
        id: "Q23",
        competition: "USAAAO",
        year: 2019,
        round: "First Round",
        module: "O1",
        moduleName: "Blind Map Practice",
        difficultyClass: "theory",
        icon: "brain",
        difficultyText: "THEORY",
        title: "The South Pole Star Invisible from the Northern Hemisphere",
        description: `Which of the following stars is almost always never visible to observers in the Northern hemisphere?<br><br>
(a) Alpha Aurigae <br>
(b) Gamma Cygni <br>
(c) Alpha Lyrae <br>
(d) Sigma Octantis <br>
(e) Beta Orionis`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 20px;">Concept: Declinations of bright stars and the South Celestial Pole marker \\(\\sigma\\) Octantis.</p>
<p><strong>Solution:</strong></p>
<ul>
    <li><strong>\\(\\alpha\\) Aurigae (Capella):</strong> \\(\\delta \\approx +46^\\circ\\) (northern sky).</li>
    <li><strong>\\(\\gamma\\) Cygni (Sadr):</strong> \\(\\delta \\approx +40^\\circ\\) (northern sky).</li>
    <li><strong>\\(\\alpha\\) Lyrae (Vega):</strong> \\(\\delta \\approx +39^\\circ\\) (northern sky).</li>
    <li><strong>\\(\\beta\\) Orionis (Rigel):</strong> \\(\\delta \\approx -8^\\circ\\) (easily visible across most of the Northern Hemisphere).</li>
    <li><strong>\\(\\sigma\\) Octantis (Polaris Australis):</strong> \\(\\delta \\approx -88^\\circ 57'\\), sitting within \\(1^\\circ\\) of the South Celestial Pole; it never rises for any observer north of \\(\\phi \\approx +1^\\circ\\text{ N}\\).</li>
</ul>
<p><strong>Answer: (d)</strong></p>`
    },
    {
        uniqueId: "q24_usaaao_2019",
        id: "Q24",
        competition: "USAAAO",
        year: 2019,
        round: "First Round",
        module: "T1",
        moduleName: "Positional Astronomy and Celestial Mechanics",
        difficultyClass: "easy",
        icon: "bolt",
        difficultyText: "2.8 / 10.0",
        title: "Equinox Solar Altitude & Horizon Dip Between Galapagos and Volcán Cayambe",
        description: `Two amateur astronomers A and B living in Ecuador are standing on the Equator at the Galapagos Islands (height 0 m, longitude \\(91^\\circ\\text{ W}\\)) and Volcán Cayambe (height 5790 m, longitude \\(78^\\circ\\text{ W}\\)) respectively. What are the differences (in degrees) of the altitudes from the horizon and zenith distances of the Sun measured by these two astronomers on March 20, 2019 when it is local noon for observer B? Neglect refraction and give your answer to the nearest degree.<br><br>
(a) Difference in altitudes: 15, Difference in zenith distances: 13. <br>
(b) Difference in altitudes: 13, Difference in zenith distances: 13. <br>
(c) Difference in altitudes: 13, Difference in zenith distances: 15. <br>
(d) Difference in altitudes: 11, Difference in zenith distances: 13.
<img src="assets/img/figures/usaaao_fr/q24_usaaao_2019_desc.svg" alt="USAAAO 2019 Q24 Setup — Galapagos vs. Volcán Cayambe at Equinox Noon" class="user-diagram" onclick="window.openImageModal(this)">`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 20px;">Concept: Longitude hour-angle separation along the Equator at the Vernal Equinox and geometric dip of the visible horizon at high elevation.</p>
<img src="assets/img/figures/usaaao_fr/q24_usaaao_2019_sol.svg" alt="USAAAO 2019 Q24 Solution — Zenith Distance & Horizon Dip Geometry" class="user-diagram" onclick="window.openImageModal(this)">
<p><strong>Solution:</strong></p>
<p><strong>Step 1: Difference in Zenith Distances</strong></p>
<p>On the Vernal Equinox (March 20, \\(\\delta_\\odot = 0^\\circ\\)), the Sun moves along the celestial equator directly over Earth's Equator. At local noon for Observer B (\\(78^\\circ\\text{ W}\\)), the Sun is at B's zenith (\\(z_B = 0^\\circ\\)). Observer A sits \\(\\Delta\\lambda = 91^\\circ - 78^\\circ = 13^\\circ\\) west of B along the Equator, so the Sun is \\(13^\\circ\\) east of A's zenith (\\(z_A = 13^\\circ\\)). Thus:</p>
<p>$$ |z_A - z_B| = 13^\\circ $$</p>
<p><strong>Step 2: Horizon Dip Correction &amp; Official Answer Key Analysis</strong></p>
<p>Observer A at sea level (\\(h = 0\\)) has zero horizon dip, so \\(a_A = 90^\\circ - 13^\\circ = 77^\\circ\\). Observer B at elevation \\(h = 5790\\text{ m}\\) sees a geometric horizon depressed below the astronomical horizontal plane by the horizon dip angle:</p>
<p>$$ \\theta_{\\text{dip}} = \\arccos\\left(\\frac{R_\\oplus}{R_\\oplus + h}\\right) \\approx \\sqrt{\\frac{2h}{R_\\oplus}} = \\sqrt{\\frac{2(5790)}{6.371 \\times 10^6}} = 0.04263\\text{ rad} = 2.44^\\circ $$</p>
<ul>
    <li><strong>Exact Geometric Sign:</strong> Because B's visible horizon dips <em>below</em> horizontal by \\(2.44^\\circ\\), the zenith sits \\(90^\\circ + 2.44^\\circ = 92.44^\\circ\\) above B's visible horizon, making \\(a_B - a_A = 92.44^\\circ - 77^\\circ = 15.44^\\circ \\approx 15^\\circ\\) (choice (a)).</li>
    <li><strong>Official 2019 USAAAO Key:</strong> The official solution subtracted the dip from \\(13^\\circ\\) (and used \\(\\sqrt{h/R_\\oplus} \\approx 1.7^\\circ\\) instead of \\(\\sqrt{2h/R_\\oplus} = 2.44^\\circ\\), giving \\(13^\\circ - 1.7^\\circ = 11.3^\\circ \\approx 11^\\circ\\)), keying <strong>(d) Difference in altitudes: 11, Difference in zenith distances: 13</strong>.</li>
</ul>
<p><strong>Answer: (d) (Official Key) — <em>[Rigorous geometry note: visible horizon dip increases \\(a_B\\) to \\(92.4^\\circ\\), yielding \\(\\Delta a = 15.4^\\circ\\) (choice (a))]</em></strong></p>`
    },
    {
        uniqueId: "q25_usaaao_2019",
        id: "Q25",
        competition: "USAAAO",
        year: 2019,
        round: "First Round",
        module: "T4",
        moduleName: "Stellar Parameters and Spectral Classification",
        difficultyClass: "easy",
        icon: "bolt",
        difficultyText: "2.2 / 10.0",
        title: "Stellar Luminosity Ratio from Wien Peaks & Schwarzschild Radii",
        description: `The spectra of two stars A and B peak at wavelengths 500 nm and 250 nm respectively. What is the ratio of their luminosities if they form black holes with Schwarzschild radii in the ratio 8:1? Assume that their densities were uniform and identical before they collapsed to form black holes and that they did not lose any mass while forming the black holes.<br><br>
(a) 2:1 <br>
(b) 4:1 <br>
(c) 1:4 <br>
(d) 1:2`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 20px;">Concept: Combining Schwarzschild radius scaling (\\(R_s \\propto M\\)), constant-density radius scaling (\\(R \\propto M^{1/3}\\)), Wien's Law (\\(T \\propto \\lambda_{\\max}^{-1}\\)), and Stefan–Boltzmann luminosity.</p>
<p><strong>Solution:</strong></p>
<p><strong>Step 1: Mass and pre-collapse radius ratio</strong></p>
<p>Because \\(R_s = 2GM/c^2 \\propto M\\) and no mass is lost during collapse, \\(M_A / M_B = R_{s,A} / R_{s,B} = 8\\). With equal uniform pre-collapse densities (\\(M \\propto R^3\\)):</p>
<p>$$ \\frac{R_A}{R_B} = \\left(\\frac{M_A}{M_B}\\right)^{1/3} = 8^{1/3} = 2 $$</p>
<p><strong>Step 2: Temperature ratio from Wien's Law</strong></p>
<p>$$ \\frac{T_A}{T_B} = \\frac{\\lambda_{\\max,B}}{\\lambda_{\\max,A}} = \\frac{250\\text{ nm}}{500\\text{ nm}} = \\frac{1}{2} $$</p>
<p><strong>Step 3: Luminosity ratio via Stefan–Boltzmann Law</strong></p>
<p>$$ \\frac{L_A}{L_B} = \\left(\\frac{R_A}{R_B}\\right)^2 \\left(\\frac{T_A}{T_B}\\right)^4 = (2)^2 \\left(\\frac{1}{2}\\right)^4 = \\frac{4}{16} = \\frac{1}{4} $$</p>
<p><strong>Answer: (c)</strong></p>`
    },
    {
        uniqueId: "q26_usaaao_2019",
        id: "Q26",
        competition: "USAAAO",
        year: 2019,
        round: "First Round",
        module: "T1",
        moduleName: "Positional Astronomy and Celestial Mechanics",
        difficultyClass: "easy",
        icon: "bolt",
        difficultyText: "2.3 / 10.0",
        title: "Mercury Aphelion vs. Perihelion Transit Duration Ratio",
        description: `Two stationary observers at a distance 100 AU from the sun observe transits of Mercury across the diameter of the Sun's disk when Mercury is at perihelion and aphelion respectively. Which of the following is closest to the ratio of the aphelion transit time to the perihelion transit time? You are given that the semi-major axis and eccentricity of Mercury's orbit are 0.387 AU and 0.21 respectively.<br><br>
(a) 1:1 <br>
(b) 2:1 <br>
(c) 4:1 <br>
(d) 8:1
<img src="assets/img/figures/usaaao_fr/q26_usaaao_2019_desc.svg" alt="USAAAO 2019 Q26 Setup — Mercury Perihelion vs. Aphelion Transits" class="user-diagram" onclick="window.openImageModal(this)">`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 20px;">Concept: Kepler's Second Law (angular momentum conservation at apsides) applied to central solar transits viewed from a distant observer.</p>
<img src="assets/img/figures/usaaao_fr/q26_usaaao_2019_sol.svg" alt="USAAAO 2019 Q26 Solution — Mercury Aphelion vs. Perihelion Transit Duration" class="user-diagram" onclick="window.openImageModal(this)">
<p><strong>Solution:</strong></p>
<p>Because the observers are at \\(D = 100\\text{ AU} \\gg a_{\\text{Mercury}} = 0.387\\text{ AU}\\), rays from the solar disk are nearly parallel and Mercury traverses a chord of length \\(2 R_\\odot\\) at both apsides. The transit duration is therefore inversely proportional to Mercury's instantaneous transverse orbital speed \\(t \\approx 2 R_\\odot / v\\).</p>
<p>By conservation of specific angular momentum \\(h = r_p v_p = r_a v_a\\) at perihelion and aphelion:</p>
<p>$$ \\frac{t_a}{t_p} = \\frac{v_p}{v_a} = \\frac{r_a}{r_p} = \\frac{a(1 + e)}{a(1 - e)} = \\frac{1 + 0.21}{1 - 0.21} = \\frac{1.21}{0.79} \\approx 1.53 $$</p>
<p>Among the given options (1:1, 2:1, 4:1, 8:1), \\(1.53:1\\) is closest to <strong>2:1</strong>.</p>
<p><strong>Answer: (b)</strong></p>`
    },
    {
        uniqueId: "q27_usaaao_2019",
        id: "Q27",
        competition: "USAAAO",
        year: 2019,
        round: "First Round",
        module: "T4",
        moduleName: "Stellar Parameters and Spectral Classification",
        difficultyClass: "easy",
        icon: "bolt",
        difficultyText: "1.2 / 10.0",
        title: "Total Mass of the Capella Binary System",
        description: `Find the total mass of the binary system of the star Capella, if the semi-major axis between them is 0.85 AU, and the period is 0.285 years.<br><br>
(a) 5.5 solar masses <br>
(b) 6.5 solar masses <br>
(c) 7.6 solar masses <br>
(d) 8.5 solar masses <br>
(e) 9.5 solar masses`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 20px;">Concept: Kepler's Third Law in solar-mass, AU, and year units.</p>
<p><strong>Solution:</strong></p>
<p>Applying Newton's form of Kepler's Third Law:</p>
<p>$$ M_1 + M_2 = \\frac{a^3}{P^2} = \\frac{(0.85)^3}{(0.285)^2} = \\frac{0.614125}{0.081225} \\approx 7.56\\,M_\\odot \\approx 7.6\\,M_\\odot $$</p>
<p><strong>Answer: (c)</strong></p>`
    },
    {
        uniqueId: "q28_usaaao_2019",
        id: "Q28",
        competition: "USAAAO",
        year: 2019,
        round: "First Round",
        module: "T9",
        moduleName: "Planetary Systems and Formation",
        difficultyClass: "easy",
        icon: "bolt",
        difficultyText: "2.0 / 10.0",
        title: "Maximum Subsolar Surface Temperature of 2014 MU69 (Arrokoth)",
        description: `The New Horizons spacecraft completed a flyby of 2014 MU69 on New Year's day of this year. 2014 MU69 is a Kuiper Belt Object with a semi-major axis of 44.58 AU. Estimate the maximum temperature at the surface of 2014 MU69, in Kelvin, assuming the object has zero albedo.<br><br>
(a) 41.7 Kelvin <br>
(b) 58.9 Kelvin <br>
(c) 83.3 Kelvin <br>
(d) 117.9 Kelvin`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 20px;">Concept: Subsolar blackbody equilibrium temperature (no lateral heat redistribution) vs. global isothermal equilibrium temperature.</p>
<img src="assets/img/figures/usaaao_fr/q28_usaaao_2019_sol.svg" alt="USAAAO 2019 Q28 Solution — Maximum Subsolar Temperature of 2014 MU69 (Arrokoth)" class="user-diagram" onclick="window.openImageModal(this)">
<p><strong>Solution:</strong></p>
<p>The maximum surface temperature occurs at the subsolar point where sunlight strikes perpendicularly and is re-emitted locally with zero heat redistribution to the night side (for albedo \\(A = 0\\)):</p>
<p>$$ \\sigma T_{\\max}^4 = F_\\odot(a) = \\sigma T_\\odot^4 \\left(\\frac{R_\\odot}{a}\\right)^2 \\implies T_{\\max} = T_\\odot \\sqrt{\\frac{R_\\odot}{a}} $$</p>
<p>(Notice this exceeds the globally averaged isothermal equilibrium temperature \\(T_{\\text{eq}} = T_\\odot\\sqrt{R_\\odot/(2a)} = 41.7\\text{ K}\\) by a factor of \\(4^{1/4} = \\sqrt{2}\\).)</p>
<p>Substituting \\(T_\\odot = 5772\\text{ K}\\), \\(R_\\odot = 6.957 \\times 10^8\\text{ m}\\), and \\(a = 44.58 \\times 1.496 \\times 10^{11}\\text{ m} = 6.669 \\times 10^{12}\\text{ m}\\):</p>
<p>$$ T_{\\max} = 5772 \\sqrt{\\frac{6.957 \\times 10^8}{6.669 \\times 10^{12}}} = 5772 (0.010214) \\approx 58.95\\text{ K} \\approx 58.9\\text{ K} $$</p>
<p><strong>Answer: (b)</strong></p>`
    },
    {
        uniqueId: "q29_usaaao_2019",
        id: "Q29",
        competition: "USAAAO",
        year: 2019,
        round: "First Round",
        module: "T9",
        moduleName: "Planetary Systems and Formation",
        difficultyClass: "easy",
        icon: "bolt",
        difficultyText: "2.4 / 10.0",
        title: "Central Hydrostatic Pressure of Hot Jupiter HD 209458b",
        description: `HD 209458b is an extrasolar gas giant planet with a radius of 1.38 Jupiter radii and a mass of 0.69 Jupiter masses (\\(1\\text{ Jupiter radius} = 6.99 \\times 10^7\\text{ m}\\), \\(1\\text{ Jupiter mass} = 1.90 \\times 10^{27}\\text{ kg}\\)). Which of the following is closest to the pressure at the very center of HD 209458b, in bars?<br><br>
(a) \\(10^9\\text{ bars}\\) <br>
(b) \\(10^6\\text{ bars}\\) <br>
(c) \\(10^5\\text{ bars}\\) <br>
(d) \\(10^3\\text{ bars}\\)`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 20px;">Concept: Integrating the equation of hydrostatic equilibrium for a self-gravitating sphere of uniform density.</p>
<img src="assets/img/figures/usaaao_fr/q29_usaaao_2019_sol.svg" alt="USAAAO 2019 Q29 Solution — Central Hydrostatic Pressure of HD 209458b" class="user-diagram" onclick="window.openImageModal(this)">
<p><strong>Solution:</strong></p>
<p>For a uniform-density sphere of mass \\(M\\) and radius \\(R\\), integrating \\(\\frac{dP}{dr} = -\\frac{GM(r)\\rho}{r^2} = -\\frac{4\\pi}{3}G\\rho^2 r\\) from \\(r = 0\\) to \\(R\\) yields the exact central pressure:</p>
<p>$$ P_c = \\frac{3 G M^2}{8\\pi R^4} $$</p>
<p>Substituting \\(M = 0.69(1.90 \\times 10^{27}\\text{ kg}) = 1.311 \\times 10^{27}\\text{ kg}\\) and \\(R = 1.38(6.99 \\times 10^7\\text{ m}) = 9.646 \\times 10^7\\text{ m}\\):</p>
<p>$$ P_c = \\frac{3(6.6743 \\times 10^{-11})(1.311 \\times 10^{27})^2}{8\\pi (9.646 \\times 10^7)^4} = \\frac{3.442 \\times 10^{44}}{2.176 \\times 10^{33}} = 1.58 \\times 10^{11}\\text{ Pa} $$</p>
<p>Converting Pascals to bars (\\(1\\text{ bar} = 10^5\\text{ Pa}\\)):</p>
<p>$$ P_c \\approx 1.58 \\times 10^6\\text{ bars} \\sim 10^6\\text{ bars} $$</p>
<p><strong>Answer: (b)</strong></p>`
    },
    {
        uniqueId: "q30_usaaao_2019",
        id: "Q30",
        competition: "USAAAO",
        year: 2019,
        round: "First Round",
        module: "T1",
        moduleName: "Positional Astronomy and Celestial Mechanics",
        difficultyClass: "easy",
        icon: "bolt",
        difficultyText: "1.1 / 10.0",
        title: "Earth's Orbital Period Around a Half-Solar-Mass M-Dwarf",
        description: `Imagine that our Sun was suddenly replaced by an M-dwarf with a mass half that of the Sun. If our Earth kept the same semi-major axis during this change, what would Earth's new orbital period be around the M-dwarf?<br><br>
(a) 0.707 years <br>
(b) 1 year <br>
(c) 1.414 years <br>
(d) 2 years`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 20px;">Concept: Mass scaling of orbital period in Kepler's Third Law (\\(P \\propto M^{-1/2}\\) at fixed \\(a\\)).</p>
<p><strong>Solution:</strong></p>
<p>By Kepler's Third Law in Solar System units, \\(P^2 = a^3 / M\\). Holding \\(a = 1\\text{ AU}\\) constant and setting \\(M = 0.5\\,M_\\odot\\):</p>
<p>$$ P = \\sqrt{\\frac{a^3}{M}} = \\sqrt{\\frac{1^3}{0.5}} = \\sqrt{2} \\approx 1.414\\text{ years} $$</p>
<p><strong>Answer: (c)</strong></p>`
    }
];