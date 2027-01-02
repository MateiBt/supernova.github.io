// js/data/usaaao_2015.js
export const usaaao_2015 = [
    {
        uniqueId: "q1_usaaao_2015",
        id: "Q1",
        competition: "USAAAO",
        year: 2015,
        round: "First Round",
        module: "O1",
        moduleName: "Blind Map Practice",
        difficultyClass: "theory",
        icon: "brain",
        difficultyText: "THEORY",
        title: "Angular Scale of a Fist at Arm's Length",
        description: `At arm's length, the width of a fist typically subtends how many degrees of arc?<br><br>
(a) \\(1^\\circ\\) <br>
(b) \\(5^\\circ\\) <br>
(c) \\(10^\\circ\\) <br>
(d) \\(15^\\circ\\) <br>
(e) \\(20^\\circ\\)`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 20px;">Concept: Standard naked-eye angular estimation benchmarks used in observational astronomy.</p>
<p><strong>Solution:</strong></p>
<p>For an average human arm length \\(L \\approx 60\\text{ cm}\\) and closed-fist width \\(w \\approx 10\\text{ cm}\\), the subtended angle is:</p>
<p>$$ \\theta \\approx \\frac{w}{L} \\approx \\frac{10\\text{ cm}}{60\\text{ cm}} \\approx 0.17\\text{ rad} \\approx 10^\\circ $$</p>
<p>Standard observational hand benchmarks at arm's length are: pinky fingertip \\(\\approx 1^\\circ\\), three middle fingers \\(\\approx 5^\\circ\\), clenched fist \\(\\approx 10^\\circ\\), index-to-pinky span \\(\\approx 15^\\circ\\), and thumb-to-pinky outstretched span \\(\\approx 20^\\circ\\text{--}25^\\circ\\).</p>
<p><strong>Answer: (c)</strong></p>`
    },
    {
        uniqueId: "q2_usaaao_2015",
        id: "Q2",
        competition: "USAAAO",
        year: 2015,
        round: "First Round",
        module: "T1",
        moduleName: "Positional Astronomy and Celestial Mechanics",
        difficultyClass: "theory",
        icon: "brain",
        difficultyText: "THEORY",
        title: "Lunar Phase Required for a Lunar Eclipse",
        description: `To have a lunar eclipse, the line of nodes must be pointing at the sun. The moon must also be in what phase?<br><br>
(a) New <br>
(b) First Quarter <br>
(c) Waxing Gibbous <br>
(d) Full <br>
(e) Waning Crescent`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 20px;">Concept: Sun–Earth–Moon syzygy geometry for lunar and solar eclipses.</p>
<p><strong>Solution:</strong></p>
<p>A lunar eclipse occurs when the Moon passes through Earth's shadow (umbra/penumbra). This requires Earth to lie directly between the Sun and the Moon (opposition), so that the Sun illuminates the entire Earth-facing lunar hemisphere—corresponding to the <strong>Full Moon</strong> phase.</p>
<p><strong>Answer: (d)</strong></p>`
    },
    {
        uniqueId: "q3_usaaao_2015",
        id: "Q3",
        competition: "USAAAO",
        year: 2015,
        round: "First Round",
        module: "T1",
        moduleName: "Positional Astronomy and Celestial Mechanics",
        difficultyClass: "easy",
        icon: "bolt",
        difficultyText: "1.6 / 10.0",
        title: "Mars Zodiac Constellation After One Earth Year",
        description: `Mars orbits the sun once every 687 days. Suppose Mars is currently in the constellation Virgo. What constellation will it most likely be in a year from now?<br><br>
(a) Virgo <br>
(b) Scorpius <br>
(c) Aquarius <br>
(d) Taurus <br>
(e) Cancer`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 20px;">Concept: Prograde heliocentric ecliptic motion across the zodiac constellations.</p>
<img src="assets/img/figures/usaaao_fr/q3_usaaao_2015_sol.svg" alt="USAAAO 2015 Q3 Solution — Mars Zodiac Constellation After One Earth Year" class="user-diagram" onclick="window.openImageModal(this)">
<p><strong>Solution:</strong></p>
<p>In one Earth year (\\(\\Delta t = 365.25\\text{ days}\\)), Mars advances eastward along its orbit by a fraction of a revolution:</p>
<p>$$ \\Delta\\lambda_{\\text{Mars}} = 360^\\circ \\times \\frac{365.25\\text{ d}}{687\\text{ d}} \\approx 191.4^\\circ $$</p>
<p>Earth returns to the exact same position in its own orbit after one year, so Mars moves roughly halfway across the sky (\\(\\sim 5\\text{--}6\\) zodiac constellations eastward) from Virgo (\\(\\lambda \\approx 150^\\circ\\text{--}195^\\circ\\)). Advancing eastward through the zodiac:</p>
<p>$$ \\text{Virgo} \\to \\text{Libra} \\to \\text{Scorpius} \\to \\text{Sagittarius} \\to \\text{Capricornus} \\to \\text{Aquarius} \\to \\text{Pisces} $$</p>
<p>At \\(\\lambda \\approx 150^\\circ + 191^\\circ \\approx 341^\\circ\\) (or from the western part of Virgo into the \\(315^\\circ\\text{--}345^\\circ\\) sector), <strong>Aquarius</strong> is the only candidate nearly opposite Virgo on the ecliptic (whereas Scorpius is \\(\\sim 60^\\circ\\) east, Taurus is \\(\\sim 120^\\circ\\) west, and Cancer is \\(\\sim 60^\\circ\\) west).</p>
<p><strong>Answer: (c)</strong></p>`
    },
    {
        uniqueId: "q4_usaaao_2015",
        id: "Q4",
        competition: "USAAAO",
        year: 2015,
        round: "First Round",
        module: "O2",
        moduleName: "Telescope Practice",
        difficultyClass: "easy",
        icon: "bolt",
        difficultyText: "1.6 / 10.0",
        title: "Telescope Field of View via Star-Drift Timing",
        description: `To calculate the field of view of a telescope, you measure the time it takes Capella (RA: \\(5.27^{\\text{h}}\\), dec: \\(45.98^\\circ\\)) to pass across the eyepiece. If the measured time is 2 minutes and 30 seconds, what is the field of view in arcseconds?<br><br>
(a) \\(11.6'\\) <br>
(b) \\(26.5'\\) <br>
(c) \\(37.5'\\) <br>
(d) \\(52.5'\\) <br>
(e) \\(66.8\\)
<img src="assets/img/figures/usaaao_fr/q4_usaaao_2015_desc.svg" alt="USAAAO 2015 Q4 Setup — Telescope Field of View via Star-Drift Timing" class="user-diagram" onclick="window.openImageModal(this)">`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 20px;">Concept: Diurnal drift method for determining a telescope's true field of view, including the \\(\\cos\\delta\\) declination projection factor.</p>
<img src="assets/img/figures/usaaao_fr/q4_usaaao_2015_sol.svg" alt="USAAAO 2015 Q4 Solution — Telescope Field of View via Star-Drift Timing" class="user-diagram" onclick="window.openImageModal(this)">
<p><strong>Solution:</strong></p>
<p>With the telescope tracking turned off, a star at declination \\(\\delta\\) drifts across the sky along a small circle of radius \\(\\cos\\delta\\) at Earth's sidereal rotation rate \\(\\omega_\\oplus = 15.041''/\\text{s} \\approx 15''/\\text{s}\\). Over a transit duration \\(\\Delta t = 2\\text{ min } 30\\text{ s} = 150\\text{ s}\\), the angular diameter of the field of view is:</p>
<p>$$ \\text{TFOV} = \\omega_\\oplus \\,\\Delta t \\cos\\delta = (15.041''/\\text{s})(150\\text{ s})\\cos(45.98^\\circ) $$</p>
<p>$$ \\text{TFOV} \\approx (2256.2'')(0.6949) \\approx 1568'' = 26.13' $$</p>
<p><em>(Note: Although the prompt text says “arcseconds”, the answer choices are expressed in arcminutes \\('\\). The closest choice is \\(26.5'\\), corresponding to rounding \\(\\cos(45.98^\\circ) \\approx 0.707\\) for \\(45^\\circ\\), which gives \\(37.5' \\times 0.707 = 26.5'\\).)</em></p>
<p><strong>Answer: (b)</strong></p>`
    },
    {
        uniqueId: "q5_6_usaaao_2015",
        id: "Q5-6",
        competition: "USAAAO",
        year: 2015,
        round: "First Round",
        module: "T3",
        moduleName: "Astronomical Instrumentation",
        difficultyClass: "easy",
        icon: "bolt",
        difficultyText: "1.4 / 10.0",
        title: "Smartphone CCD Field of View & Pixel Plate Scale",
        description: `A telescope with focal length of 20 mm and aperture of 10 mm is connected to your smartphone, which has a CCD that measures 4.0 mm by 4.0 mm. The CCD is 1024 by 1024 pixels.<br><br>
<strong>5.</strong> Which is closest to the field of view of the telescope?<br>
(a) \\(1^\\circ\\) &nbsp; (b) \\(5^\\circ\\) &nbsp; (c) \\(10^\\circ\\) &nbsp; (d) \\(15^\\circ\\) &nbsp; (e) \\(20^\\circ\\)<br><br>
<strong>6.</strong> What is its resolution in arcseconds per pixel?<br>
(a) \\(10''/\\text{pixel}\\) &nbsp; (b) \\(40''/\\text{pixel}\\) &nbsp; (c) \\(120''/\\text{pixel}\\) &nbsp; (d) \\(1200''/\\text{pixel}\\) &nbsp; (e) \\(3600'/\\text{pixel}\\)
<img src="assets/img/figures/usaaao_fr/q5_6_usaaao_2015_desc.svg" alt="USAAAO 2015 Q5-6 Setup — Smartphone CCD Field of View &amp; Pixel Plate Scale" class="user-diagram" onclick="window.openImageModal(this)">`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 20px;">Concept: Focal-plane geometry, angular field of view \\(\\text{FOV} = 2\\arctan(L / 2f) \\approx L/f\\), and CCD angular plate scale.</p>
<img src="assets/img/figures/usaaao_fr/q5_6_usaaao_2015_sol.svg" alt="USAAAO 2015 Q5-6 Solution — Smartphone CCD Field of View &amp; Pixel Plate Scale" class="user-diagram" onclick="window.openImageModal(this)">
<p><strong>Solution:</strong></p>
<p><strong>Part 5 (Field of View):</strong></p>
<p>For a detector of linear width \\(L = 4.0\\text{ mm}\\) at the focal plane of a lens with focal length \\(f = 20\\text{ mm}\\):</p>
<p>$$ \\text{FOV} = 2\\arctan\\left(\\frac{L}{2f}\\right) = 2\\arctan\\left(\\frac{4.0}{40.0}\\right) = 2\\arctan(0.1) \\approx 11.42^\\circ $$</p>
<p>(In the small-angle approximation, \\(\\text{FOV} \\approx \\frac{4.0}{20}\\text{ rad} = 0.20\\text{ rad} = 11.46^\\circ\\).) The closest option is <strong>\\(10^\\circ\\)</strong>.</p>
<p><strong>Part 6 (Angular Scale per Pixel):</strong></p>
<p>Dividing the angular field of view in arcseconds by the \\(1024\\) pixels across the sensor:</p>
<p>$$ \\text{Plate scale} = \\frac{11.42^\\circ \\times 3600''/^\\circ}{1024\\text{ px}} = \\frac{41112''}{1024\\text{ px}} \\approx 40.15''/\\text{pixel} \\approx 40''/\\text{pixel} $$</p>
<p><strong>Answers:</strong><br>5. <strong>(c)</strong><br>6. <strong>(b)</strong></p>`
    },
    {
        uniqueId: "q7_usaaao_2015",
        id: "Q7",
        competition: "USAAAO",
        year: 2015,
        round: "First Round",
        module: "T1",
        moduleName: "Positional Astronomy and Celestial Mechanics",
        difficultyClass: "easy",
        icon: "bolt",
        difficultyText: "1.0 / 10.0",
        title: "Semi-Major Axis of Comet 67P/Churyumov–Gerasimenko",
        description: `Comet 67P/Churyumov–Gerasimenko has an orbital period around the Sun of 6.44 years. What is its semimajor axis, in AU?<br><br>
(a) 41.47 <br>
(b) 16.34 <br>
(c) 6.44 <br>
(d) 3.46 <br>
(e) 1.86`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 20px;">Concept: Kepler's Third Law in Solar System units (\\(a_{\\text{AU}} = P_{\\text{yr}}^{2/3}\\)).</p>
<p><strong>Solution:</strong></p>
<p>For a comet orbiting the Sun:</p>
<p>$$ a = P^{2/3} = (6.44)^{2/3} = (41.4736)^{1/3} \\approx 3.461\\text{ AU} \\approx 3.46\\text{ AU} $$</p>
<p><strong>Answer: (d)</strong></p>`
    },
    {
        uniqueId: "q8_usaaao_2015",
        id: "Q8",
        competition: "USAAAO",
        year: 2015,
        round: "First Round",
        module: "T9",
        moduleName: "Planetary Systems and Formation",
        difficultyClass: "theory",
        icon: "brain",
        difficultyText: "THEORY",
        title: "Exoplanet Detection Technique Constraining Planetary Mass",
        description: `Which of the following techniques most directly constrains the mass of an exoplanet?<br><br>
(a) Radial Velocity <br>
(b) Transit Timing <br>
(c) Microlensing <br>
(d) Direct Imaging <br>
(e) Proper Motion`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 20px;">Concept: Physical observables of primary exoplanet detection methods.</p>
<p><strong>Solution:</strong></p>
<p>The <strong>Radial Velocity</strong> (Doppler spectroscopy) method measures the periodic line-of-sight reflex velocity amplitude \\(K\\) of the host star caused by the planet's gravitational tug:</p>
<p>$$ K = \\left(\\frac{2\\pi G}{P}\\right)^{1/3} \\frac{M_p \\sin i}{(M_* + M_p)^{2/3}\\sqrt{1-e^2}} $$</p>
<p>This directly yields the minimum planetary mass \\(M_p \\sin i\\) (and the true mass when inclination \\(i\\) is known). By contrast, direct imaging primarily yields flux/temperature, proper motion measures secular transverse drift across the sky rather than orbital mass, and transit timing/microlensing require complex multi-body or lens-distance modeling.</p>
<p><strong>Answer: (a)</strong></p>`
    },
    {
        uniqueId: "q9_usaaao_2015",
        id: "Q9",
        competition: "USAAAO",
        year: 2015,
        round: "First Round",
        module: "T10",
        moduleName: "Galactic Structure",
        difficultyClass: "theory",
        icon: "brain",
        difficultyText: "THEORY",
        title: "The Tully–Fisher Relation for Spiral Galaxies",
        description: `Which two properties of galaxies does the Tully–Fisher relation utilize a correlation between?<br><br>
(a) Luminosity and velocity dispersion <br>
(b) Luminosity and rotational velocity <br>
(c) Radius and metallicity <br>
(d) Luminosity and metallicity <br>
(e) Mass and surface brightness`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 20px;">Concept: Extragalactic distance-ladder scaling relations for spiral vs. elliptical galaxies.</p>
<p><strong>Solution:</strong></p>
<p>The <strong>Tully–Fisher relation</strong> is an empirical power-law correlation for spiral galaxies linking intrinsic <strong>luminosity</strong> \\(L\\) to maximum <strong>rotational velocity</strong> \\(v_{\\max}\\) (measured via the width of the 21 cm H I line or optical rotation curves):</p>
<p>$$ L \\propto v_{\\max}^{\\alpha} \\quad (\\alpha \\approx 3.5\\text{--}4) $$</p>
<p>(By comparison, the <em>Faber–Jackson relation</em> links luminosity and central velocity dispersion \\(\\sigma\\) for elliptical galaxies, which is choice (a).)</p>
<p><strong>Answer: (b)</strong></p>`
    },
    {
        uniqueId: "q10_usaaao_2015",
        id: "Q10",
        competition: "USAAAO",
        year: 2015,
        round: "First Round",
        module: "T4",
        moduleName: "Stellar Parameters and Spectral Classification",
        difficultyClass: "easy",
        icon: "bolt",
        difficultyText: "1.0 / 10.0",
        title: "Binary Star Barycenter Distance Ratio",
        description: `A binary star system has two components: Star A and Star B. Star A has a mass of 5 solar masses, and Star B has the same mass as our Sun. Assuming circular orbits, how many times closer to the center of mass of the system is Star A than Star B?<br><br>
(a) 1 <br>
(b) 3 <br>
(c) 5 <br>
(d) 10 <br>
(e) 25`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 20px;">Concept: Definition of the barycenter (center of mass) of a binary star system.</p>
<img src="assets/img/figures/usaaao_fr/q10_usaaao_2015_sol.svg" alt="USAAAO 2015 Q10 Solution — Binary Star Barycenter Distance Ratio" class="user-diagram" onclick="window.openImageModal(this)">
<p><strong>Solution:</strong></p>
<p>By definition of the center of mass of a two-body system:</p>
<p>$$ M_A r_A = M_B r_B \\implies \\frac{r_B}{r_A} = \\frac{M_A}{M_B} = \\frac{5\\,M_\\odot}{1\\,M_\\odot} = 5 $$</p>
<p>Therefore, the more massive Star A orbits <strong>5 times closer</strong> to the center of mass than Star B.</p>
<p><strong>Answer: (c)</strong></p>`
    },
    {
        uniqueId: "q11_usaaao_2015",
        id: "Q11",
        competition: "USAAAO",
        year: 2015,
        round: "First Round",
        module: "T2",
        moduleName: "Radiation Physics and Relativity Fundamentals",
        difficultyClass: "easy",
        icon: "bolt",
        difficultyText: "1.0 / 10.0",
        title: "Peak Blackbody Wavelength of a 5000 K Star",
        description: `What is, approximately, the peak wavelength of electromagnetic radiation emitted by a star at a temperature of 5,000 K?<br><br>
(a) 580 Angstroms <br>
(b) 5,800 Angstroms <br>
(c) 4,600 Angstroms <br>
(d) 2,900 Angstroms <br>
(e) 58,000 Angstroms`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 20px;">Concept: Wien's Displacement Law and meter-to-Angstrom unit conversion (\\(1\\text{ \\AA} = 10^{-10}\\text{ m}\\)).</p>
<p><strong>Solution:</strong></p>
<p>Applying Wien's Displacement Law with \\(b = 2.8978 \\times 10^{-3}\\text{ m}\\cdot\\text{K}\\):</p>
<p>$$ \\lambda_{\\max} = \\frac{b}{T} = \\frac{2.8978 \\times 10^{-3}\\text{ m}\\cdot\\text{K}}{5000\\text{ K}} = 5.796 \\times 10^{-7}\\text{ m} = 5796\\text{ \\AA} \\approx 5{,}800\\text{ \\AA} $$</p>
<p><strong>Answer: (b)</strong></p>`
    },
    {
        uniqueId: "q12_usaaao_2015",
        id: "Q12",
        competition: "USAAAO",
        year: 2015,
        round: "First Round",
        module: "T1",
        moduleName: "Positional Astronomy and Celestial Mechanics",
        difficultyClass: "theory",
        icon: "brain",
        difficultyText: "THEORY",
        title: "Comparing Stellar Distances via Annual Parallax Shifts",
        description: `Stars A and B are observed over a period of 1 year. Both stars appear to move with respect to the background stars from the position indicated on the left in the diagram below, to the position indicated on the right, and then back to the position on the left over the full year. Which star is further from the Earth?<br><br>
<img src="assets/img/USAAAO_2015/Q12_USAAAO_2015.jpeg" class="problem-diagram" onclick="window.openImageModal(this)" alt="Annual parallax shift of Star A and Star B against background stars"><br>
(a) Star A <br>
(b) Star B <br>
(c) Both stars are the same distance from the Earth <br>
(d) Not enough information given`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 20px;">Concept: Inverse relationship between trigonometric parallax amplitude and heliocentric distance (\\(d = 1/p\\)).</p>
<p><strong>Solution:</strong></p>
<p>The back-and-forth apparent oscillation with a 1-year period is annual trigonometric parallax caused by Earth's orbit around the Sun. Because the parallax angle \\(p\\) is inversely proportional to distance:</p>
<p>$$ d\\text{ (pc)} = \\frac{1}{p\\text{ (arcsec)}} \\propto \\frac{1}{\\Delta\\theta_{\\text{annual}}} $$</p>
<p>From the diagram, <strong>Star B</strong> exhibits a noticeably smaller peak-to-peak angular shift across the background field than Star A. Therefore, Star B has the smaller parallax angle and is <strong>further from Earth</strong>.</p>
<p><strong>Answer: (b)</strong></p>`
    },
    {
        uniqueId: "q13_usaaao_2015",
        id: "Q13",
        competition: "USAAAO",
        year: 2015,
        round: "First Round",
        module: "T1",
        moduleName: "Positional Astronomy and Celestial Mechanics",
        difficultyClass: "easy",
        icon: "bolt",
        difficultyText: "1.0 / 10.0",
        title: "Distance from Trigonometric Parallax",
        description: `Suppose that you measure the parallax angle for a particular star to be 0.25 arcsecond. The distance to this star is<br><br>
(a) 2 pc <br>
(b) 0.5 ly <br>
(c) 2 ly <br>
(d) 4 pc <br>
(e) 0.5 pc`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 20px;">Concept: Definition of the parsec via annual parallax \\(d = 1/p\\).</p>
<p><strong>Solution:</strong></p>
<p>Given parallax \\(p = 0.25''\\):</p>
<p>$$ d = \\frac{1}{p} = \\frac{1}{0.25} = 4\\text{ pc} $$</p>
<p><strong>Answer: (d)</strong></p>`
    },
    {
        uniqueId: "q14_usaaao_2015",
        id: "Q14",
        competition: "USAAAO",
        year: 2015,
        round: "First Round",
        module: "T5",
        moduleName: "Stellar Structure and Atmospheres",
        difficultyClass: "theory",
        icon: "brain",
        difficultyText: "THEORY",
        title: "Energy Generation on the Main Sequence",
        description: `On the main sequence, stars obtain their energy<br><br>
(a) from chemical reactions. <br>
(b) from gravitational contraction. <br>
(c) by converting hydrogen to helium. <br>
(d) by converting helium to carbon, nitrogen, and oxygen. <br>
(e) from nuclear fission.`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 20px;">Concept: Core thermonuclear fusion defining the stellar main sequence.</p>
<p><strong>Solution:</strong></p>
<p>By definition, a main-sequence star is in hydrostatic and thermal equilibrium sustained by core thermonuclear fusion of <strong>hydrogen into helium</strong> (via the proton–proton chain in low-mass stars and the CNO cycle in stars with \\(M \\gtrsim 1.3\\,M_\\odot\\)), releasing \\(\\approx 26.7\\text{ MeV}\\) per \\(^4\\text{He}\\) nucleus formed.</p>
<p><strong>Answer: (c)</strong></p>`
    },
    {
        uniqueId: "q15_usaaao_2015",
        id: "Q15",
        competition: "USAAAO",
        year: 2015,
        round: "First Round",
        module: "T4",
        moduleName: "Stellar Parameters and Spectral Classification",
        difficultyClass: "easy",
        icon: "bolt",
        difficultyText: "1.1 / 10.0",
        title: "Stefan–Boltzmann Luminosity Ratio",
        description: `Star A has a radius that is 2 times larger than the radius of star B, and a surface temperature that is 2 times smaller than the surface temperature of star B. Therefore, star A is<br><br>
(a) 4 times more luminous than star B. <br>
(b) 16 times less luminous than star B. <br>
(c) 16 times more luminous than star B. <br>
(d) as luminous as star B. <br>
(e) 4 times less luminous than star B.`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 20px;">Concept: Scaling stellar luminosity with radius and effective temperature via the Stefan–Boltzmann Law.</p>
<p><strong>Solution:</strong></p>
<p>From \\(L = 4\\pi R^2 \\sigma T^4\\), taking the ratio of Star A to Star B with \\(R_A = 2 R_B\\) and \\(T_A = \\frac{1}{2} T_B\\):</p>
<p>$$ \\frac{L_A}{L_B} = \\left(\\frac{R_A}{R_B}\\right)^2 \\left(\\frac{T_A}{T_B}\\right)^4 = (2)^2 \\left(\\frac{1}{2}\\right)^4 = \\frac{4}{16} = \\frac{1}{4} $$</p>
<p>Thus Star A is <strong>4 times less luminous</strong> than Star B.</p>
<p><strong>Answer: (e)</strong></p>`
    },
    {
        uniqueId: "q16_usaaao_2015",
        id: "Q16",
        competition: "USAAAO",
        year: 2015,
        round: "First Round",
        module: "T4",
        moduleName: "Stellar Parameters and Spectral Classification",
        difficultyClass: "easy",
        icon: "bolt",
        difficultyText: "1.2 / 10.0",
        title: "Spectroscopic Parallax Distance Ratio",
        description: `A and B, two main sequence stars of the same spectral class, have apparent magnitudes of 17 and 12, respectively. If star A is 1 kpc away, what is the distance to star B?<br><br>
(a) 10 pc. <br>
(b) 100 pc. <br>
(c) 10 kpc. <br>
(d) 50 pc. <br>
(e) 100 kpc.`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 20px;">Concept: Spectroscopic parallax and the inverse-square magnitude–distance relation for identical stars (neglecting extinction).</p>
<p><strong>Solution:</strong></p>
<p>Since A and B are both main-sequence stars of the same spectral class, they have identical absolute magnitudes (\\(M_A = M_B\\)). Subtracting their distance moduli:</p>
<p>$$ m_A - m_B = 5\\log_{10}\\left(\\frac{d_A}{d_B}\\right) $$</p>
<p>Substituting \\(m_A = 17\\), \\(m_B = 12\\), and \\(d_A = 1\\text{ kpc} = 1000\\text{ pc}\\):</p>
<p>$$ 17 - 12 = 5 = 5\\log_{10}\\left(\\frac{d_A}{d_B}\\right) \\implies \\log_{10}\\left(\\frac{d_A}{d_B}\\right) = 1 \\implies \\frac{d_A}{d_B} = 10 $$</p>
<p>$$ d_B = \\frac{1000\\text{ pc}}{10} = 100\\text{ pc} $$</p>
<p><strong>Answer: (b)</strong></p>`
    },
    {
        uniqueId: "q17_usaaao_2015",
        id: "Q17",
        competition: "USAAAO",
        year: 2015,
        round: "First Round",
        module: "T12",
        moduleName: "Cosmology and the Structure of the Universe",
        difficultyClass: "theory",
        icon: "brain",
        difficultyText: "THEORY",
        title: "Cosmological Evolution of Vacuum Dark Energy Density",
        description: `Given that dark energy is vacuum energy, and that the densities of dark energy, dark matter and normal matter in the universe are currently \\(\\rho_\\Lambda = 6.7 \\times 10^{-30}\\text{ g/cm}^3\\), \\(\\rho_{DM} = 2.4 \\times 10^{-30}\\text{ g/cm}^3\\) and \\(\\rho_b = 0.5 \\times 10^{-30}\\text{ g/cm}^3\\) (printed as \\(\\rho_\\Lambda\\) in the exam), what is the ratio of the density of dark energy at the time of the cosmic microwave background emission, to the current density of dark energy?<br><br>
(a) 0.432 <br>
(b) 2.31 <br>
(c) 1 <br>
(d) 2.5 <br>
(e) 0.5`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 20px;">Concept: Equation of state of a cosmological constant / vacuum energy (\\(w = -1 \\implies \\rho_\\Lambda = \\text{const}\\)).</p>
<img src="assets/img/figures/usaaao_fr/q17_usaaao_2015_sol.svg" alt="USAAAO 2015 Q17 Solution — Cosmological Evolution of Vacuum Dark Energy Density" class="user-diagram" onclick="window.openImageModal(this)">
<p><strong>Solution:</strong></p>
<p>From the fluid equation in FLRW cosmology with equation-of-state parameter \\(w = P / (\\rho c^2)\\), energy density evolves with the scale factor \\(a\\) as:</p>
<p>$$ \\rho(a) \\propto a^{-3(1+w)} $$</p>
<p>For vacuum energy (a cosmological constant \\(\\Lambda\\)), \\(w = -1\\), so \\(\\rho_\\Lambda(a) \\propto a^0 = \\text{constant}\\) across all cosmic epochs—from recombination (CMB emission at \\(z \\approx 1100\\)) to the present day. Therefore:</p>
<p>$$ \\frac{\\rho_\\Lambda(t_{\\text{CMB}})}{\\rho_\\Lambda(t_0)} = 1 $$</p>
<p><strong>Answer: (c)</strong></p>`
    },
    {
        uniqueId: "q18_usaaao_2015",
        id: "Q18",
        competition: "USAAAO",
        year: 2015,
        round: "First Round",
        module: "T12",
        moduleName: "Cosmology and the Structure of the Universe",
        difficultyClass: "easy",
        icon: "bolt",
        difficultyText: "1.5 / 10.0",
        title: "Hubble Time from a Type Ia Supernova",
        description: `A type Ia supernova was observed in a galaxy with a redshift of 0.03. The supernova was determined to be \\(1.3 \\times 10^8\\text{ pc}\\) away from Earth. Determine the Hubble time using this observation.<br><br>
(a) \\(1.41 \\times 10^{10}\\text{ years}\\) <br>
(b) \\(1.41 \\times 10^{10}\\text{ seconds}\\) <br>
(c) \\(1.33 \\times 10^9\\text{ years}\\) <br>
(d) \\(47.1\\text{ years}\\) <br>
(e) \\(1.33 \\times 10^9\\text{ seconds}\\)`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 20px;">Concept: Low-redshift Hubble–Lemaître Law (\\(v = cz = H_0 d\\)) and Hubble time \\(t_H = 1/H_0\\).</p>
<p><strong>Solution:</strong></p>
<p>For \\(z = 0.03 \\ll 1\\), the recession velocity is \\(v \\approx cz\\), so Hubble's Law gives \\(H_0 = \\frac{cz}{d}\\) and the Hubble time is:</p>
<p>$$ t_H = \\frac{1}{H_0} = \\frac{d}{cz} $$</p>
<p>Converting \\(d = 1.3 \\times 10^8\\text{ pc}\\) to meters using \\(1\\text{ pc} = 3.0857 \\times 10^{16}\\text{ m}\\):</p>
<p>$$ t_H = \\frac{(1.3 \\times 10^8)(3.0857 \\times 10^{16}\\text{ m})}{(2.9979 \\times 10^8\\text{ m/s})(0.03)} = \\frac{4.0114 \\times 10^{24}}{8.9938 \\times 10^6}\\text{ s} \\approx 4.460 \\times 10^{17}\\text{ s} $$</p>
<p>Converting seconds to Julian years (\\(1\\text{ yr} = 3.15576 \\times 10^7\\text{ s}\\)):</p>
<p>$$ t_H = \\frac{4.460 \\times 10^{17}\\text{ s}}{3.15576 \\times 10^7\\text{ s/yr}} \\approx 1.413 \\times 10^{10}\\text{ years} $$</p>
<p><strong>Answer: (a)</strong></p>`
    },
    {
        uniqueId: "q19_usaaao_2015",
        id: "Q19",
        competition: "USAAAO",
        year: 2015,
        round: "First Round",
        module: "T5",
        moduleName: "Stellar Structure and Atmospheres",
        difficultyClass: "theory",
        icon: "brain",
        difficultyText: "THEORY",
        title: "Hydrostatic Equilibrium Pressure in a Main-Sequence Star",
        description: `In a main sequence star, gravitational collapse is counteracted by:<br><br>
(a) Radiation pressure <br>
(b) Heat <br>
(c) Neutrinos <br>
(d) Electron degeneracy pressure <br>
(e) Neutron degeneracy pressure`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 20px;">Concept: Hydrostatic equilibrium in main-sequence stars vs. degenerate remnants.</p>
<p><strong>Solution:</strong></p>
<p>In a main-sequence star, inward self-gravity is balanced by an outward pressure gradient \\(\\frac{dP}{dr} = -\\frac{GM(r)\\rho(r)}{r^2}\\), where total pressure \\(P = P_{\\text{gas}} + P_{\\text{rad}}\\) consists of ideal thermal gas pressure and <strong>radiation pressure</strong> (whereas electron degeneracy pressure supports white dwarfs and neutron degeneracy pressure supports neutron stars; neutrinos escape nearly freely, and “heat” is thermal energy transfer rather than a pressure).</p>
<p><em>(Astrophysics note: Thermal gas pressure dominates over radiation pressure in solar-mass and low-mass main-sequence stars, while radiation pressure dominates in very massive O-type stars; among the five provided options, <strong>(a) Radiation pressure</strong> is the only valid non-degenerate pressure mechanism.)</em></p>
<p><strong>Answer: (a)</strong></p>`
    },
    {
        uniqueId: "q20_usaaao_2015",
        id: "Q20",
        competition: "USAAAO",
        year: 2015,
        round: "First Round",
        module: "T2",
        moduleName: "Radiation Physics and Relativity Fundamentals",
        difficultyClass: "easy",
        icon: "bolt",
        difficultyText: "1.4 / 10.0",
        title: "Radial Velocity from H-Alpha Doppler Shift",
        description: `If the hydrogen alpha line of a star, normally 656.3 nm, is observed to be 662.5 nm, what is the star's radial velocity relative to the Earth?<br><br>
(a) \\(2.83 \\times 10^6\\text{ m/s}\\) <br>
(b) \\(-2.83 \\times 10^6\\text{ m/s}\\) <br>
(c) \\(0.00945\\text{ m/s}\\) <br>
(d) \\(-0.00945\\text{ m/s}\\) <br>
(e) \\(-2.83 \\times 10^3\\text{ m/s}\\)`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 20px;">Concept: Non-relativistic optical Doppler shift \\(|v_r|/c = |\\Delta\\lambda|/\\lambda_0\\) and radial-velocity sign conventions.</p>
<img src="assets/img/figures/usaaao_fr/q20_usaaao_2015_sol.svg" alt="USAAAO 2015 Q20 Solution — Radial Velocity from H-Alpha Doppler Shift" class="user-diagram" onclick="window.openImageModal(this)">
<p><strong>Solution:</strong></p>
<p>The wavelength shift is:</p>
<p>$$ \\Delta\\lambda = \\lambda_{\\text{obs}} - \\lambda_0 = 662.5\\text{ nm} - 656.3\\text{ nm} = +6.2\\text{ nm} $$</p>
<p>Since \\(\\Delta\\lambda / \\lambda_0 = 6.2 / 656.3 = 9.447 \\times 10^{-3} \\ll 1\\), the non-relativistic Doppler formula gives the radial speed:</p>
<p>$$ |v_r| = c \\frac{\\Delta\\lambda}{\\lambda_0} = (2.9979 \\times 10^8\\text{ m/s})\\left(\\frac{6.2}{656.3}\\right) \\approx 2.832 \\times 10^6\\text{ m/s} $$</p>
<p>Because \\(\\lambda_{\\text{obs}} > \\lambda_0\\), the star is <strong>receding</strong> from Earth.</p>
<p><em>Sign-Convention Note:</em> In standard astronomical spectroscopy, recession is defined as <em>positive</em> (\\(+2.83 \\times 10^6\\text{ m/s}\\)). However, the official 2015 USAAAO answer key uses the opposite sign convention (recession negative, approaching positive) and keys <strong>(b) \\(-2.83 \\times 10^6\\text{ m/s}\\)</strong>.</p>
<p><strong>Answer: (b)</strong> <em>(Official Key; under IAU astronomical sign convention, recession is \\(+2.83 \\times 10^6\\text{ m/s}\\), choice (a).)</em></p>`
    },
    {
        uniqueId: "q21_usaaao_2015",
        id: "Q21",
        competition: "USAAAO",
        year: 2015,
        round: "First Round",
        module: "T5",
        moduleName: "Stellar Structure and Atmospheres",
        difficultyClass: "theory",
        icon: "brain",
        difficultyText: "THEORY",
        title: "Energy Transport Inside M-Type Red Dwarfs",
        description: `Within M-type stars, heat transfer occurs primarily through:<br><br>
(a) radiation <br>
(b) conduction <br>
(c) convection <br>
(d) contraction <br>
(e) collapse`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 20px;">Concept: Stellar internal energy transport across the main sequence; fully convective low-mass stars.</p>
<p><strong>Solution:</strong></p>
<p>M-type main-sequence stars (red dwarfs, \\(M \\lesssim 0.35\\,M_\\odot\\)) have cool, dense interiors with very high bound-free/molecular opacity (\\(\\kappa\\)). High opacity drives the radiative temperature gradient well above the adiabatic gradient throughout the star, making M dwarfs <strong>fully convective</strong> from core to photosphere.</p>
<p><strong>Answer: (c)</strong></p>`
    },
    {
        uniqueId: "q22_usaaao_2015",
        id: "Q22",
        competition: "USAAAO",
        year: 2015,
        round: "First Round",
        module: "T9",
        moduleName: "Planetary Systems and Formation",
        difficultyClass: "easy",
        icon: "bolt",
        difficultyText: "2.2 / 10.0",
        title: "Minimum Exoplanet Mass from Radial Velocity Amplitude",
        description: `If a 1.2 solar mass star shows a radial velocity variation with a period of 9.2 days and amplitude of 32 m/s, estimate the minimum mass of the companion:<br><br>
(a) \\(7.5 \\times 10^{26}\\text{ kg}\\) <br>
(b) \\(1.2 \\times 10^{26}\\text{ kg}\\) <br>
(c) \\(6.9 \\times 10^{27}\\text{ kg}\\) <br>
(d) \\(5.1 \\times 10^{15}\\text{ kg}\\) <br>
(e) \\(3.3 \\times 10^{27}\\text{ kg}\\)`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 20px;">Concept: Deriving the minimum planetary mass \\(m_p \\sin i\\) from Kepler's Third Law and barycentric momentum conservation for a circular orbit.</p>
<img src="assets/img/figures/usaaao_fr/q22_usaaao_2015_sol.svg" alt="USAAAO 2015 Q22 Solution — Minimum Exoplanet Mass from Radial Velocity Amplitude" class="user-diagram" onclick="window.openImageModal(this)">
<p><strong>Solution:</strong></p>
<p><strong>Step 1: Find the companion's orbital semi-major axis \\(a\\) and orbital speed \\(v_p\\)</strong></p>
<p>Assuming \\(m_p \\ll M_* = 1.2\\,M_\\odot = 2.386 \\times 10^{30}\\text{ kg}\\) and period \\(P = 9.2\\text{ d} = 7.9488 \\times 10^5\\text{ s}\\):</p>
<p>$$ a = \\left(\\frac{G M_* P^2}{4\\pi^2}\\right)^{1/3} = \\left(\\frac{(6.6743 \\times 10^{-11})(2.386 \\times 10^{30})(7.9488 \\times 10^5)^2}{4\\pi^2}\\right)^{1/3} = 1.366 \\times 10^{10}\\text{ m} $$</p>
<p>The companion's circular orbital speed is:</p>
<p>$$ v_p = \\frac{2\\pi a}{P} = \\frac{2\\pi(1.366 \\times 10^{10}\\text{ m})}{7.9488 \\times 10^5\\text{ s}} = 1.080 \\times 10^5\\text{ m/s} $$</p>
<p><strong>Step 2: Apply center-of-mass momentum conservation</strong></p>
<p>Since \\(m_p v_p = M_* v_*\\) and the observed radial velocity amplitude is \\(K = v_* \\sin i = 32\\text{ m/s}\\), the minimum companion mass (achieved at \\(\\sin i = 1\\)) is:</p>
<p>$$ m_p \\sin i = M_* \\frac{K}{v_p} = (2.386 \\times 10^{30}\\text{ kg})\\frac{32\\text{ m/s}}{1.080 \\times 10^5\\text{ m/s}} \\approx 7.07 \\times 10^{26}\\text{ kg} $$</p>
<p>Among the provided choices (which span orders of magnitude around \\(10^{26}\\text{--}10^{27}\\text{ kg}\\)), the closest value is <strong>\\(7.5 \\times 10^{26}\\text{ kg}\\)</strong> (\\(\\approx 0.37\\,M_J\\)).</p>
<p><strong>Answer: (a)</strong></p>`
    },
    {
        uniqueId: "q23_usaaao_2015",
        id: "Q23",
        competition: "USAAAO",
        year: 2015,
        round: "First Round",
        module: "T1",
        moduleName: "Positional Astronomy and Celestial Mechanics",
        difficultyClass: "easy",
        icon: "bolt",
        difficultyText: "2.6 / 10.0",
        title: "Hohmann Transfer Phase Angle from Earth to Venus",
        description: `Calculate the planetary phase angle (counterclockwise from Earth, \\(a = 1.0\\text{ AU}\\)) that a probe may correctly complete a Hohmann transfer orbit to Venus (\\(a = 0.7\\text{ AU}\\)).<br><br>
(a) 141 degrees <br>
(b) 17.5 degrees <br>
(c) 121 degrees <br>
(d) 241 degrees <br>
(e) 343 degrees
<img src="assets/img/figures/usaaao_fr/q23_usaaao_2015_desc.svg" alt="USAAAO 2015 Q23 Setup — Hohmann Transfer Phase Angle from Earth to Venus" class="user-diagram" onclick="window.openImageModal(this)">`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 20px;">Concept: Hohmann transfer orbit transit time and target-planet angular sweep via Kepler's Third Law.</p>
<img src="assets/img/figures/usaaao_fr/q23_usaaao_2015_sol.svg" alt="USAAAO 2015 Q23 Solution — Hohmann Transfer Phase Angle from Earth to Venus" class="user-diagram" onclick="window.openImageModal(this)">
<p><strong>Solution:</strong></p>
<p><strong>Step 1: Compute the Hohmann transfer half-period</strong></p>
<p>The transfer ellipse has aphelion \\(r_a = 1.0\\text{ AU}\\) (Earth) and perihelion \\(r_p = 0.7\\text{ AU}\\) (Venus), giving semi-major axis:</p>
<p>$$ a_t = \\frac{1.0 + 0.7}{2} = 0.85\\text{ AU} $$</p>
<p>The one-way transfer time is half the transfer period:</p>
<p>$$ t_t = \\frac{1}{2} a_t^{3/2} = \\frac{1}{2}(0.85)^{3/2} = 0.39184\\text{ yr} $$</p>
<p><strong>Step 2: Angle swept by Venus during transit</strong></p>
<p>Venus's orbital period (using \\(a_V = 0.7\\text{ AU}\\)) is \\(P_V = 0.7^{3/2} = 0.58566\\text{ yr}\\). During the transfer, Venus orbits counterclockwise through:</p>
<p>$$ \\Delta\\theta_V = 360^\\circ \\frac{t_t}{P_V} = 360^\\circ \\left(\\frac{0.39184}{0.58566}\\right) = 240.85^\\circ \\approx 241^\\circ $$</p>
<p><strong>Step 3: Launch Phase Angle &amp; Official Key Note</strong></p>
<p>Because the probe arrives at perihelion \\(180^\\circ\\) counterclockwise ahead of Earth's launch longitude, Venus's exact required launch phase angle counterclockwise from Earth is \\(\\phi = (180^\\circ - \\Delta\\theta_V) \\bmod 360^\\circ = -60.85^\\circ \\equiv 299.15^\\circ\\) (i.e., \\(61^\\circ\\) trailing Earth). Note that \\(299^\\circ\\) does not appear among the five choices; the official 2015 answer key selects <strong>(d) 241 degrees</strong>, which equals Venus's angular travel \\(\\Delta\\theta_V = 240.85^\\circ\\) during the transfer (or equivalently \\(180^\\circ - (-60.85^\\circ)\\)).</p>
<p><strong>Answer: (d)</strong> <em>(Official Key = \\(\\Delta\\theta_V = 241^\\circ\\); exact CCW launch phase angle is \\(299.2^\\circ\\), or \\(60.8^\\circ\\) behind Earth.)</em></p>`
    },
    {
        uniqueId: "q24_usaaao_2015",
        id: "Q24",
        competition: "USAAAO",
        year: 2015,
        round: "First Round",
        module: "T9",
        moduleName: "Planetary Systems and Formation",
        difficultyClass: "easy",
        icon: "bolt",
        difficultyText: "1.7 / 10.0",
        title: "Blackbody Equilibrium Temperature of Mars",
        description: `Calculate the blackbody equilibrium temperature of Mars. Take Mars's albedo to be 0.25 and semimajor axis to be 1.5 AU.<br><br>
(a) 300 K <br>
(b) 212 K <br>
(c) 161 K <br>
(d) 228 K <br>
(e) 260 K`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 20px;">Concept: Planetary radiative equilibrium for a rapidly rotating spherical blackbody with Bond albedo \\(A\\).</p>
<img src="assets/img/figures/usaaao_fr/q24_usaaao_2015_sol.svg" alt="USAAAO 2015 Q24 Solution — Blackbody Equilibrium Temperature of Mars" class="user-diagram" onclick="window.openImageModal(this)">
<p><strong>Solution:</strong></p>
<p>Equating absorbed solar power \\((1-A)\\pi R_M^2 \\frac{L_\\odot}{4\\pi a^2}\\) to isotropically re-emitted thermal power \\(4\\pi R_M^2 \\sigma T_{\\text{eq}}^4\\):</p>
<p>$$ T_{\\text{eq}} = \\left(\\frac{(1 - A) L_\\odot}{16\\pi \\sigma a^2}\\right)^{1/4} = T_\\odot \\sqrt{\\frac{R_\\odot}{2a}} (1 - A)^{1/4} $$</p>
<p>Substituting \\(T_\\odot = 5772\\text{ K}\\), \\(R_\\odot = 6.957 \\times 10^8\\text{ m}\\), \\(a = 1.5\\text{ AU} = 2.244 \\times 10^{11}\\text{ m}\\), and \\(A = 0.25\\):</p>
<p>$$ T_{\\text{eq}} = 5772 \\sqrt{\\frac{6.957 \\times 10^8}{4.488 \\times 10^{11}}} (0.75)^{1/4} = 5772 (0.03937)(0.9306) \\approx 211.5\\text{ K} \\approx 212\\text{ K} $$</p>
<p><strong>Answer: (b)</strong></p>`
    },
    {
        uniqueId: "q25_usaaao_2015",
        id: "Q25",
        competition: "USAAAO",
        year: 2015,
        round: "First Round",
        module: "T1",
        moduleName: "Positional Astronomy and Celestial Mechanics",
        difficultyClass: "easy",
        icon: "bolt",
        difficultyText: "1.7 / 10.0",
        title: "Earth Satellite Semi-Major Axis via Vis-Viva Equation",
        description: `Calculate the semimajor axis of a satellite orbiting the Earth with a velocity of 8.3 km/s at a distance of 300 km from the Earth's surface.<br><br>
(a) 154 km <br>
(b) 308 km <br>
(c) 15800 km <br>
(d) 7900 km <br>
(e) 3950 km`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 20px;">Concept: Determining the orbital semi-major axis from instantaneous radius and speed using the vis-viva equation.</p>
<img src="assets/img/figures/usaaao_fr/q25_usaaao_2015_sol.svg" alt="USAAAO 2015 Q25 Solution — Earth Satellite Semi-Major Axis via Vis-Viva Equation" class="user-diagram" onclick="window.openImageModal(this)">
<p><strong>Solution:</strong></p>
<p>The geocentric orbital radius is \\(r = R_\\oplus + h = 6371\\text{ km} + 300\\text{ km} = 6.671 \\times 10^6\\text{ m}\\), and Earth's standard gravitational parameter is \\(GM_\\oplus = (6.6743 \\times 10^{-11})(5.9722 \\times 10^{24}) = 3.986 \\times 10^{14}\\text{ m}^3/\\text{s}^2\\).</p>
<p>Rearranging the vis-viva equation \\(v^2 = GM_\\oplus\\left(\\frac{2}{r} - \\frac{1}{a}\\right)\\) for \\(a\\):</p>
<p>$$ \\frac{1}{a} = \\frac{2}{r} - \\frac{v^2}{GM_\\oplus} = \\frac{2}{6.671 \\times 10^6} - \\frac{(8300)^2}{3.986 \\times 10^{14}} $$</p>
<p>$$ \\frac{1}{a} = 2.9981 \\times 10^{-7} - 1.7283 \\times 10^{-7} = 1.2698 \\times 10^{-7}\\text{ m}^{-1} $$</p>
<p>$$ a = 7.876 \\times 10^6\\text{ m} \\approx 7900\\text{ km} $$</p>
<p><strong>Answer: (d)</strong></p>`
    },
    {
        uniqueId: "q26_usaaao_2015",
        id: "Q26",
        competition: "USAAAO",
        year: 2015,
        round: "First Round",
        module: "T1",
        moduleName: "Positional Astronomy and Celestial Mechanics",
        difficultyClass: "easy",
        icon: "bolt",
        difficultyText: "2.1 / 10.0",
        title: "Lunar Occultation of a Bright Star Near December Full Moon",
        description: `On the night of December 23rd–24th 2015, an occultation of a bright star by the moon will be visible from Britain to Japan. Given that the moon is in full phase on December 25th, which star does the moon occult?<br><br>
(a) Aldebaran (RA \\(4^{\\text{h}}\\,37^{\\text{m}}\\), Dec \\(16^\\circ\\,31'\\)) <br>
(b) Pollux (RA \\(7^{\\text{h}}\\,45^{\\text{m}}\\), Dec \\(28^\\circ\\,2'\\)) <br>
(c) Regulus (RA \\(10^{\\text{h}}\\,8^{\\text{m}}\\), Dec \\(11^\\circ\\,58'\\)) <br>
(d) Spica (RA \\(13^{\\text{h}}\\,25^{\\text{m}}\\), Dec \\(-11^\\circ\\,14'\\)) <br>
(e) Antares (RA \\(16^{\\text{h}}\\,29^{\\text{m}}\\), Dec \\(-26^\\circ\\,26'\\))`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 20px;">Concept: Estimating the Moon's equatorial coordinates from its phase relative to the winter solstice Sun and its sidereal eastward motion.</p>
<img src="assets/img/figures/usaaao_fr/q26_usaaao_2015_sol.svg" alt="USAAAO 2015 Q26 Solution — Lunar Occultation of a Bright Star Near December Full Moon" class="user-diagram" onclick="window.openImageModal(this)">
<p><strong>Solution:</strong></p>
<p><strong>Step 1: Find the Sun's and Full Moon's coordinates on December 25</strong></p>
<p>At the winter solstice (December 21), the Sun is at \\(\\text{RA}_\\odot = 18^{\\text{h}}00^{\\text{m}},\\ \\delta_\\odot = -23.4^\\circ\\). By December 25 (4 days later), the Sun has moved slightly eastward to \\(\\text{RA}_\\odot \\approx 18^{\\text{h}}16^{\\text{m}}\\). Because the Moon is Full (opposite the Sun) on December 25, its coordinates at Full Moon are:</p>
<p>$$ \\text{RA}_{\\text{Full}} \\approx \\text{RA}_\\odot - 12^{\\text{h}} \\approx 6^{\\text{h}}16^{\\text{m}}, \\qquad \\delta_{\\text{Full}} \\approx +23^\\circ $$</p>
<p><strong>Step 2: Backtrack 1.5 days to the night of December 23–24</strong></p>
<p>The Moon orbits eastward at \\(\\frac{24^{\\text{h}}}{27.32\\text{ d}} \\approx 0.88^{\\text{h}}/\\text{day}\\). Roughly \\(1.5\\text{ days}\\) before Full Moon:</p>
<p>$$ \\text{RA}_{\\text{Moon}} \\approx 6.27^{\\text{h}} - 1.5(0.88^{\\text{h}}) \\approx 4.95^{\\text{h}} \\quad (\\text{in Taurus, } \\delta \\approx +18^\\circ) $$</p>
<p>Comparing with the five ecliptic-band stars, <strong>Aldebaran</strong> (\\(\\text{RA} = 4^{\\text{h}}37^{\\text{m}},\\ \\delta = +16^\\circ 31'\\)) is the exact match (and indeed the Moon famously occulted Aldebaran on December 23, 2015).</p>
<p><strong>Answer: (a)</strong></p>`
    },
    {
        uniqueId: "q27_usaaao_2015",
        id: "Q27",
        competition: "USAAAO",
        year: 2015,
        round: "First Round",
        module: "T1",
        moduleName: "Positional Astronomy and Celestial Mechanics",
        difficultyClass: "easy",
        icon: "bolt",
        difficultyText: "1.5 / 10.0",
        title: "Martian Sidereal Day from Synodic Day & Year",
        description: `A synodic day on Mars is 24 hours and 40 minutes. If one Martian year is 687 earth-days, which of the following is closest to a sidereal day on Mars?<br><br>
(a) 23h 56m <br>
(b) 24h 15m <br>
(c) 24h 37m <br>
(d) 24h 40m <br>
(e) 24h 42m`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 20px;">Concept: Synodic-to-sidereal rotation period relation for a prograde-rotating planet.</p>
<p><strong>Solution:</strong></p>
<p>Because Mars rotates prograde (in the same direction it orbits the Sun), it completes one extra sidereal rotation per Martian year compared to solar (synodic) days:</p>
<p>$$ \\frac{1}{T_{\\text{sid}}} = \\frac{1}{T_{\\text{syn}}} + \\frac{1}{P_{\\text{orb}}} $$</p>
<p>Converting to minutes: \\(T_{\\text{syn}} = 24\\times 60 + 40 = 1480\\text{ min}\\) and \\(P_{\\text{orb}} = 687 \\times 1440 = 989{,}280\\text{ min}\\):</p>
<p>$$ \\frac{1}{T_{\\text{sid}}} = \\frac{1}{1480} + \\frac{1}{989280} \\implies T_{\\text{sid}} = \\frac{1480 \\times 989280}{1480 + 989280} = 1477.79\\text{ min} = 24^{\\text{h}}\\,37.8^{\\text{m}} $$</p>
<p>The closest choice is <strong>24h 37m</strong>.</p>
<p><strong>Answer: (c)</strong></p>`
    },
    {
        uniqueId: "q28_usaaao_2015",
        id: "Q28",
        competition: "USAAAO",
        year: 2015,
        round: "First Round",
        module: "T1",
        moduleName: "Positional Astronomy and Celestial Mechanics",
        difficultyClass: "easy",
        icon: "bolt",
        difficultyText: "1.3 / 10.0",
        title: "Zenith Star Coordinates at the Equator on Summer Solstice Noon",
        description: `Suppose at the equator, a star passes through the zenith at local noon on the summer solstice. What is the right ascension and declination of the star?<br><br>
(a) \\(0^{\\text{h}}\\;0^\\circ\\) <br>
(b) \\(0^{\\text{h}}\\;90^\\circ\\) <br>
(c) \\(6^{\\text{h}}\\;0^\\circ\\) <br>
(d) \\(12^{\\text{h}}\\;0^\\circ\\) <br>
(e) \\(12^{\\text{h}}\\;90^\\circ\\)`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 20px;">Concept: Declination of the zenith (\\(\\delta_Z = \\phi\\)) and Local Sidereal Time at local solar noon on the summer solstice.</p>
<p><strong>Solution:</strong></p>
<ul>
    <li><strong>Declination:</strong> The declination of the zenith always equals the observer's geographic latitude. At Earth's equator (\\(\\phi = 0^\\circ\\)), any star passing through the zenith has \\(\\delta = 0^\\circ\\).</li>
    <li><strong>Right Ascension:</strong> On the northern summer solstice (June 21), the Sun sits at \\(\\text{RA}_\\odot = 6^{\\text{h}}\\). At local solar noon, the Sun lies on the local meridian, so \\(\\text{LST} = \\text{RA}_\\odot = 6^{\\text{h}}\\). Any star simultaneously at the zenith (on the meridian) therefore has \\(\\text{RA} = 6^{\\text{h}}\\).</li>
</ul>
<p><strong>Answer: (c)</strong></p>`
    },
    {
        uniqueId: "q29_usaaao_2015",
        id: "Q29",
        competition: "USAAAO",
        year: 2015,
        round: "First Round",
        module: "T9",
        moduleName: "Planetary Systems and Formation",
        difficultyClass: "easy",
        icon: "bolt",
        difficultyText: "1.8 / 10.0",
        title: "Projected Angular Diameter of an Exoplanet Orbit",
        description: `40 light years away, an exoplanet orbits a star of 5 solar masses every 14 years. Assuming this system has an inclination of \\(90^\\circ\\) as viewed from Earth, what is the projected diameter of the exoplanet's orbit as viewed from Earth?<br><br>
(a) \\(0.3''\\) <br>
(b) \\(0.8''\\) <br>
(c) \\(1.6''\\) <br>
(d) \\(2.5''\\) <br>
(e) \\(1.2''\\)
<img src="assets/img/figures/usaaao_fr/q29_usaaao_2015_desc.svg" alt="USAAAO 2015 Q29 Setup — Projected Angular Diameter of an Exoplanet Orbit" class="user-diagram" onclick="window.openImageModal(this)">`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 20px;">Concept: Combining Kepler's Third Law with the parsec–AU–arcsecond angular size relation.</p>
<img src="assets/img/figures/usaaao_fr/q29_usaaao_2015_sol.svg" alt="USAAAO 2015 Q29 Solution — Projected Angular Diameter of an Exoplanet Orbit" class="user-diagram" onclick="window.openImageModal(this)">
<p><strong>Solution:</strong></p>
<p><strong>Step 1: Compute the orbital semi-major axis via Kepler's Third Law</strong></p>
<p>With \\(M = 5\\,M_\\odot\\) and \\(P = 14\\text{ yr}\\):</p>
<p>$$ a = (M P^2)^{1/3} = (5 \\times 14^2)^{1/3} = (980)^{1/3} \\approx 9.933\\text{ AU} $$</p>
<p>The physical diameter of the (circular) orbit is \\(D_{\\text{orb}} = 2a = 19.866\\text{ AU}\\). Regardless of whether the orbit is viewed edge-on (\\(i = 90^\\circ\\), projecting to a line of length \\(2a\\)) or face-on, its maximum projected diameter is \\(2a\\).</p>
<p><strong>Step 2: Convert distance to parsecs and compute angular diameter</strong></p>
<p>$$ d = \\frac{40\\text{ ly}}{3.26156\\text{ ly/pc}} = 12.264\\text{ pc} $$</p>
<p>$$ \\theta_{\\text{diam}} = \\frac{2a\\text{ (AU)}}{d\\text{ (pc)}} = \\frac{19.866}{12.264} = 1.62'' \\approx 1.6'' $$</p>
<p><strong>Answer: (c)</strong></p>`
    },
    {
        uniqueId: "q30_usaaao_2015",
        id: "Q30",
        competition: "USAAAO",
        year: 2015,
        round: "First Round",
        module: "T3",
        moduleName: "Astronomical Instrumentation",
        difficultyClass: "easy",
        icon: "bolt",
        difficultyText: "1.6 / 10.0",
        title: "Telescope Aperture to Resolve an Exoplanet Orbit",
        description: `A planet orbits a star with a projected semimajor axis of \\(0.24''\\). What is the necessary aperture size of a telescope that can resolve this orbit using 1000 nm light?<br><br>
(a) 0.13 m <br>
(b) 0.52 m <br>
(c) 1.05 m <br>
(d) 3.10 m <br>
(e) 2.04 m`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 20px;">Concept: Rayleigh diffraction limit \\(\\theta = 1.22\\lambda/D\\) applied to the projected angular diameter of an orbit.</p>
<img src="assets/img/figures/usaaao_fr/q30_usaaao_2015_sol.svg" alt="USAAAO 2015 Q30 Solution — Telescope Aperture to Resolve an Exoplanet Orbit" class="user-diagram" onclick="window.openImageModal(this)">
<p><strong>Solution:</strong></p>
<p>An orbit with projected semi-major axis \\(a_{\\text{ang}} = 0.24''\\) has a full projected angular diameter across opposite elongations of:</p>
<p>$$ \\theta = 2 a_{\\text{ang}} = 0.48'' = \\frac{0.48}{206264.8}\\text{ rad} = 2.327 \\times 10^{-6}\\text{ rad} $$</p>
<p>Applying the Rayleigh criterion for \\(\\lambda = 1000\\text{ nm} = 1.0 \\times 10^{-6}\\text{ m}\\):</p>
<p>$$ D = \\frac{1.22\\lambda}{\\theta} = \\frac{1.22(1.0 \\times 10^{-6}\\text{ m})}{2.327 \\times 10^{-6}\\text{ rad}} \\approx 0.524\\text{ m} \\approx 0.52\\text{ m} $$</p>
<p><strong>Answer: (b)</strong></p>`
    }
];
