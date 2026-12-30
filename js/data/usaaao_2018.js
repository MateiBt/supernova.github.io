// js/data/usaaao_2018.js
export const usaaao_2018 = [
    {
        uniqueId: "q1_usaaao_2018",
        id: "Q1",
        competition: "USAAAO",
        year: 2018,
        round: "First Round",
        module: "T1",
        moduleName: "Positional Astronomy and Celestial Mechanics",
        difficultyClass: "easy",
        icon: "bolt",
        difficultyText: "1.0 / 10.0",
        title: "Kepler's Third Law",
        description: `A planet's orbit around a star has a semimajor axis of 16 AU. What is the period of the planet's orbit?<br><br>
(a) 6 years <br>
(b) 32 years <br>
(c) 64 years <br>
(d) 256 years <br>
(e) 4096 years`,
        solutionHtml: `<img src="../assets/img/USAAAO_2018/Q01_USAAAO_2018.jpeg" alt="Elliptical Orbit Diagram" class="user-diagram" onclick="window.openImageModal(this)">
<div style="text-align: center; font-size: 0.8rem; color: #888; margin-top: -20px; margin-bottom: 20px;">(Click image to enlarge)</div>

<p style="color: var(--text-muted); font-style: italic; margin-bottom: 20px;">Concept: Use the simplified form of Kepler's Third Law for a system where distances are in Astronomical Units (AU), time is in years, and the central mass is implicitly assumed to be 1 Solar Mass.</p>

<p><strong>Step 1: Recall Kepler's Third Law</strong></p>
<p>The general form is:</p>
<p>$$ T^2 = \\frac{4\\pi^2}{GM} a^3 $$</p>

<p><strong>Step 2: Simplify the equation</strong></p>
<p>When using Solar System units (\\(T\\) in Earth years, \\(a\\) in AU, and \\(M = 1 \\ M_\\odot\\)), the constant \\(\\frac{4\\pi^2}{GM}\\) simplifies to exactly 1. The equation becomes:</p>
<p>$$ T^2 = a^3 \\implies T = a^{3/2} $$</p>

<p><strong>Step 3: Calculate the Period</strong></p>
<p>Plug in the given semi-major axis, \\(a = 16\\) AU:</p>
<p>$$ T = 16^{3/2} = (\\sqrt{16})^3 = 4^3 = 64 \\text{ years} $$</p>

<p><strong>Answer: (c)</strong></p>`
    },
    {
        uniqueId: "q2_usaaao_2018",
        id: "Q2",
        competition: "USAAAO",
        year: 2018,
        round: "First Round",
        module: "T2",
        moduleName: "Radiation Physics and Relativity Fundamentals",
        difficultyClass: "theory",
        icon: "brain",
        difficultyText: "THEORY",
        title: "Longest Wavelength Band of the Electromagnetic Spectrum",
        description: `Which of the following has the longest wavelength?<br><br>
(a) UV <br>
(b) Optical <br>
(c) Radio <br>
(d) X-rays <br>
(e) Microwave`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 20px;">Concept: Ordering of the electromagnetic spectrum by wavelength \\(\\lambda = c/\\nu\\).</p>
<p><strong>Solution:</strong></p>
<p>Ordering the listed bands from shortest to longest wavelength (highest to lowest photon energy):</p>
<p>$$ \\text{X-rays } (\\sim 0.01\\text{--}10\\text{ nm}) < \\text{UV } (10\\text{--}400\\text{ nm}) < \\text{Optical } (400\\text{--}700\\text{ nm}) < \\text{Microwave } (\\sim 1\\text{ mm--}1\\text{ m}) < \\mathbf{\\text{Radio }} (\\gtrsim 1\\text{ m}) $$</p>
<p>Thus <strong>Radio</strong> waves have the longest wavelength.</p>
<p><strong>Answer: (c)</strong></p>`
    },
    {
        uniqueId: "q3_usaaao_2018",
        id: "Q3",
        competition: "USAAAO",
        year: 2018,
        round: "First Round",
        module: "T2",
        moduleName: "Radiation Physics and Relativity Fundamentals",
        difficultyClass: "easy",
        icon: "bolt",
        difficultyText: "1.0 / 10.0",
        title: "Wien's Displacement Law Peak Wavelength at 10,000 K",
        description: `What is the peak wavelength in Angstroms (\\(\\text{\\AA}\\)) of electromagnetic radiation emitted by a star at a temperature of 10,000 K, assuming a blackbody spectrum? (Wien's constant \\(\\sigma_w \\approx 2.9 \\times 10^7\\text{ \\AA}\\cdot\\text{K}\\))<br><br>
(a) 290 \\(\\text{\\AA}\\) <br>
(b) 2,900 \\(\\text{\\AA}\\) <br>
(c) 5,800 \\(\\text{\\AA}\\) <br>
(d) 29,000 \\(\\text{\\AA}\\) <br>
(e) 58,000 \\(\\text{\\AA}\\)`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 20px;">Concept: Wien's Displacement Law \\(\\lambda_{\\max} = b / T\\).</p>
<img src="assets/img/figures/usaaao_fr/q3_usaaao_2018_sol.svg" alt="USAAAO 2018 Q3 Solution — Wien's Law Peak Wavelength at 10,000 K" class="user-diagram" onclick="window.openImageModal(this)">
<p><strong>Solution:</strong></p>
<p>Using Wien's constant \\(b \\approx 2.8978 \\times 10^7\\text{ \\AA}\\cdot\\text{K} \\approx 2.9 \\times 10^7\\text{ \\AA}\\cdot\\text{K}\\):</p>
<p>$$ \\lambda_{\\max} = \\frac{2.9 \\times 10^7\\text{ \\AA}\\cdot\\text{K}}{10{,}000\\text{ K}} = 2{,}900\\text{ \\AA} $$</p>
<p><strong>Answer: (b)</strong></p>`
    },
    {
        uniqueId: "q4_usaaao_2018",
        id: "Q4",
        competition: "USAAAO",
        year: 2018,
        round: "First Round",
        module: "T1",
        moduleName: "Positional Astronomy and Celestial Mechanics",
        difficultyClass: "easy",
        icon: "bolt",
        difficultyText: "1.6 / 10.0",
        title: "Upper Culmination Azimuth of Capella at the Zenith",
        description: `Determine the azimuth of Capella (\\(\\alpha\\) Aurigae) in its upper culmination as seen from geographic latitude of \\(\\phi = +45^\\circ 58'\\).<br><br>
(a) \\(0^\\circ\\) <br>
(b) \\(90^\\circ\\) <br>
(c) Undefined <br>
(d) \\(180^\\circ\\) <br>
(e) \\(360^\\circ\\)`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 20px;">Concept: Zenith transit condition (\\(\\delta = \\phi\\)) and coordinate singularity of horizon azimuth at altitude \\(h = 90^\\circ\\).</p>
<img src="assets/img/figures/usaaao_fr/q4_usaaao_2018_sol.svg" alt="USAAAO 2018 Q4 Solution — Azimuth Singularity of Capella at the Zenith" class="user-diagram" onclick="window.openImageModal(this)">
<p><strong>Solution:</strong></p>
<p>Capella (\\(\\alpha\\) Aurigae) has declination \\(\\delta \\approx +45^\\circ 59'\\) (\\(+45^\\circ 58'\\) at B1950/standard catalog precision). For an observer at latitude \\(\\phi = +45^\\circ 58'\\), at upper culmination Capella reaches altitude:</p>
<p>$$ h_{\\max} = 90^\\circ - |\\phi - \\delta| = 90^\\circ $$</p>
<p>Because Capella passes directly through the local <strong>zenith</strong> (where all vertical circles intersect), its horizon azimuth is <strong>undefined</strong>.</p>
<p><strong>Answer: (c)</strong></p>`
    },
    {
        uniqueId: "q5_usaaao_2018",
        id: "Q5",
        competition: "USAAAO",
        year: 2018,
        round: "First Round",
        module: "T1",
        moduleName: "Positional Astronomy and Celestial Mechanics",
        difficultyClass: "easy",
        icon: "bolt",
        difficultyText: "1.2 / 10.0",
        title: "Latitude Threshold Where Antares Never Rises",
        description: `From which geographic latitude does the star Antares (\\(\\alpha\\) Scorpii, \\(\\delta = -26^\\circ 19'\\)) never rise?<br><br>
(a) \\(26^\\circ 19'\\) <br>
(b) \\(63^\\circ 41'\\) <br>
(c) \\(56^\\circ 19'\\) <br>
(d) Never happens <br>
(e) \\(53^\\circ 41'\\)`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 20px;">Concept: Never-rising condition for a southern star observed from northern latitudes (\\(\\phi \\ge 90^\\circ + \\delta\\)).</p>
<img src="assets/img/figures/usaaao_fr/q5_usaaao_2018_sol.svg" alt="USAAAO 2018 Q5 Solution — Latitude Where Antares Never Rises" class="user-diagram" onclick="window.openImageModal(this)">
<p><strong>Solution:</strong></p>
<p>At northern latitude \\(\\phi\\), a star with negative declination \\(\\delta < 0\\) reaches maximum altitude \\(h_{\\max} = 90^\\circ - \\phi + \\delta\\). It fails to rise above the geometric horizon when \\(h_{\\max} \\le 0^\\circ\\):</p>
<p>$$ \\phi \\ge 90^\\circ + \\delta = 90^\\circ - 26^\\circ 19' = 89^\\circ 60' - 26^\\circ 19' = 63^\\circ 41'\\text{ N} $$</p>
<p><strong>Answer: (b)</strong></p>`
    },
    {
        uniqueId: "q6_usaaao_2018",
        id: "Q6",
        competition: "USAAAO",
        year: 2018,
        round: "First Round",
        module: "T1",
        moduleName: "Positional Astronomy and Celestial Mechanics",
        difficultyClass: "easy",
        icon: "bolt",
        difficultyText: "1.7 / 10.0",
        title: "Observer Latitude from Summer Solstice Solar Culmination",
        description: `For the following problem find the range in which the answer lies: on the day of summer solstice, on which geographic latitude is the sun culminating at the angle of \\(+72^\\circ 50'\\) north of the equator (i.e., altitude \\(72^\\circ 50'\\) above the northern horizon)?<br><br>
(a) \\(0^\\circ - 15^\\circ\\) <br>
(b) \\(15^\\circ - 30^\\circ\\) <br>
(c) \\(30^\\circ - 45^\\circ\\) <br>
(d) \\(45^\\circ - 60^\\circ\\) <br>
(e) \\(60^\\circ - 75^\\circ\\)
<img src="assets/img/figures/usaaao_fr/q6_usaaao_2018_desc.svg" alt="USAAAO 2018 Q6 Setup — Summer Solstice Northern Culmination" class="user-diagram" onclick="window.openImageModal(this)">`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 20px;">Concept: Relating meridian culmination altitude, zenith distance, observer latitude, and solstice solar declination (\\(\\delta_\\odot = +23^\\circ 27'\\)).</p>
<img src="assets/img/figures/usaaao_fr/q6_usaaao_2018_sol.svg" alt="USAAAO 2018 Q6 Solution — Observer Latitude from Solstice Culmination" class="user-diagram" onclick="window.openImageModal(this)">
<p><strong>Solution:</strong></p>
<p>On the northern summer solstice, the Sun's declination is \\(\\delta_\\odot = +23^\\circ 27'\\). Culminating at altitude \\(h = 72^\\circ 50'\\) to the <strong>north</strong> of the zenith gives a zenith distance of:</p>
<p>$$ z = 90^\\circ - h = 90^\\circ - 72^\\circ 50' = 17^\\circ 10' $$</p>
<p>Since the Sun lies \\(17^\\circ 10'\\) north of the observer's zenith (\\(\\delta_\\odot > \\phi\\)):</p>
<p>$$ \\phi = \\delta_\\odot - z = 23^\\circ 27' - 17^\\circ 10' = +6^\\circ 17'\\text{ N} $$</p>
<p>This latitude falls cleanly inside the range <strong>\\(0^\\circ - 15^\\circ\\)</strong>.</p>
<p><strong>Answer: (a)</strong></p>`
    },
    {
        uniqueId: "q7_usaaao_2018",
        id: "Q7",
        competition: "USAAAO",
        year: 2018,
        round: "First Round",
        module: "T1",
        moduleName: "Positional Astronomy and Celestial Mechanics",
        difficultyClass: "easy",
        icon: "bolt",
        difficultyText: "2.0 / 10.0",
        title: "Upper Culmination Time of Pollux at Greenwich",
        description: `For the following problem, find the range in which the answer lies: looking from Greenwich on February 10th (\\(s_0 = 9^{\\text{h}}17^{\\text{m}}48^{\\text{s}}\\)) at what time is Pollux (\\(\\alpha = 7^{\\text{h}}42^{\\text{m}}16^{\\text{s}}\\)) at its upper culmination?<br><br>
(a) 12 am - 6 am <br>
(b) 6 am - 12 pm <br>
(c) 12 pm - 6 pm <br>
(d) 6 pm - 10 pm <br>
(e) 10 pm - 12 am`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 20px;">Concept: Converting a sidereal time interval after \\(0^{\\text{h}}\\) UT into Universal Time (mean solar time).</p>
<img src="assets/img/figures/usaaao_fr/q7_usaaao_2018_sol.svg" alt="USAAAO 2018 Q7 Solution — Upper Culmination Time of Pollux at Greenwich" class="user-diagram" onclick="window.openImageModal(this)">
<p><strong>Solution:</strong></p>
<p>At upper culmination, the Local Sidereal Time at Greenwich (GMST) equals Pollux's Right Ascension: \\(s = \\alpha = 7^{\\text{h}}42^{\\text{m}}16^{\\text{s}}\\). Since the Greenwich Mean Sidereal Time at \\(0^{\\text{h}}\\) UT is \\(s_0 = 9^{\\text{h}}17^{\\text{m}}48^{\\text{s}}\\), the sidereal time elapsed after \\(0^{\\text{h}}\\) UT is:</p>
<p>$$ \\Delta s = (\\alpha - s_0) \\bmod 24^{\\text{h}} = (7^{\\text{h}}42^{\\text{m}}16^{\\text{s}} + 24^{\\text{h}}) - 9^{\\text{h}}17^{\\text{m}}48^{\\text{s}} = 22^{\\text{h}}24^{\\text{m}}28^{\\text{s}} $$</p>
<p>Converting this sidereal interval to mean solar time by multiplying by \\(0.9972696\\) (subtracting \\(3^{\\text{m}}40^{\\text{s}}\\)):</p>
<p>$$ \\text{UT} = 22^{\\text{h}}24^{\\text{m}}28^{\\text{s}} \\times 0.9972696 = 22^{\\text{h}}20^{\\text{m}}48^{\\text{s}} \\; (10:20:48\\text{ pm}) $$</p>
<p>This lies within <strong>10 pm – 12 am</strong>.</p>
<p><strong>Answer: (e)</strong></p>`
    },
    {
        uniqueId: "q8_usaaao_2018",
        id: "Q8",
        competition: "USAAAO",
        year: 2018,
        round: "First Round",
        module: "T5",
        moduleName: "Stellar Structure and Atmospheres",
        difficultyClass: "theory",
        icon: "brain",
        difficultyText: "THEORY",
        title: "Dominant Energy Transport in the Solar Core",
        description: `What is the main energy transport process in the core of the Sun?<br><br>
(a) Radiation <br>
(b) Convection <br>
(c) Conduction <br>
(d) Diffusion <br>
(e) Advection`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 20px;">Concept: Energy transport regimes in solar-mass (\\(1\\,M_\\odot\\)) stars vs. upper-main-sequence stars.</p>
<p><strong>Solution:</strong></p>
<p>Because the proton–proton chain dominating energy generation in the \\(1\\,M_\\odot\\) Sun has a relatively gentle temperature sensitivity (\\(\\epsilon_{pp} \\propto T^4\\)), the core luminosity gradient stays sub-adiabatic. Thus, both the solar core and inner envelope (\\(r \\lesssim 0.71\\,R_\\odot\\)) transport energy primarily by <strong>radiation</strong>, while the outer \\(29\\%\\) by radius is convective. (Only stars above \\(\\sim 1.3\\,M_\\odot\\), dominated by the steep \\(T^{16}\\) CNO cycle, develop convective cores.)</p>
<p><strong>Answer: (a)</strong></p>`
    },
    {
        uniqueId: "q9_usaaao_2018",
        id: "Q9",
        competition: "USAAAO",
        year: 2018,
        round: "First Round",
        module: "T5",
        moduleName: "Stellar Structure and Atmospheres",
        difficultyClass: "theory",
        icon: "brain",
        difficultyText: "THEORY",
        title: "Bright Magnetic Regions on the Solar Photosphere",
        description: `What are the bright regions on the solar photosphere called?<br><br>
(a) Sunspots <br>
(b) Limbs <br>
(c) Faculae <br>
(d) Prominences <br>
(e) Flares`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 20px;">Concept: Solar photospheric and chromospheric activity features.</p>
<p><strong>Solution:</strong></p>
<ul>
    <li><strong>Faculae (c):</strong> Bright magnetic patches on the solar photosphere (especially prominent near the darker solar limb) where small concentrated magnetic flux tubes reduce gas opacity and expose hotter, deeper granule walls.</li>
    <li><strong>Sunspots (a):</strong> Dark, cooler magnetic regions on the photosphere.</li>
    <li><strong>Prominences (d) &amp; Flares (e):</strong> Magnetic plasma structures/eruptions in the chromosphere and corona rather than bright photospheric patches.</li>
</ul>
<p><strong>Answer: (c)</strong></p>`
    },
    {
        uniqueId: "q10_usaaao_2018",
        id: "Q10",
        competition: "USAAAO",
        year: 2018,
        round: "First Round",
        module: "T1",
        moduleName: "Positional Astronomy and Celestial Mechanics",
        difficultyClass: "theory",
        icon: "brain",
        difficultyText: "THEORY",
        title: "Phase of Venus at Greatest Elongation",
        description: `When seen from Earth, what is Venus' phase when it is at greatest elongation?<br><br>
(a) New <br>
(b) Crescent <br>
(c) Quarter <br>
(d) Gibbous <br>
(e) Full
<img src="assets/img/figures/usaaao_fr/q10_usaaao_2018_desc.svg" alt="USAAAO 2018 Q10 Setup — Venus at Greatest Elongation" class="user-diagram" onclick="window.openImageModal(this)">`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 20px;">Concept: Phase angle geometry of an inferior planet at greatest elongation (dichotomy).</p>
<img src="assets/img/figures/usaaao_fr/q10_usaaao_2018_sol.svg" alt="USAAAO 2018 Q10 Solution — Venus Quarter Phase at Greatest Elongation" class="user-diagram" onclick="window.openImageModal(this)">
<p><strong>Solution:</strong></p>
<p>Assuming circular coplanar orbits, at greatest elongation the Earth–Venus line of sight is tangent to Venus's orbit, so \\(\\angle\\text{Sun–Venus–Earth} = 90^\\circ\\) (phase angle \\(\\alpha = 90^\\circ\\)). The illuminated fraction of Venus's disk is:</p>
<p>$$ k = \\frac{1 + \\cos\\alpha}{2} = \\frac{1 + \\cos 90^\\circ}{2} = \\frac{1}{2} $$</p>
<p>A half-illuminated disk corresponds to a <strong>Quarter</strong> phase (dichotomy).</p>
<p><strong>Answer: (c)</strong></p>`
    },
    {
        uniqueId: "q11_usaaao_2018",
        id: "Q11",
        competition: "USAAAO",
        year: 2018,
        round: "First Round",
        module: "T9",
        moduleName: "Planetary Systems and Formation",
        difficultyClass: "theory",
        icon: "brain",
        difficultyText: "THEORY",
        title: "Solar System Planets Retaining Primary Atmospheres",
        description: `Which planets have primary atmospheres?<br><br>
(a) Jupiter, Saturn, Uranus, and Neptune <br>
(b) Mercury, Venus, Earth, and Mars <br>
(c) Mars, Jupiter, and Saturn <br>
(d) Venus and Earth <br>
(e) Mercury and Mars`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 20px;">Concept: Primary accreted H/He atmospheres of giant planets vs. secondary outgassed terrestrial atmospheres.</p>
<p><strong>Solution:</strong></p>
<p>A <strong>primary atmosphere</strong> is captured directly from the hydrogen- and helium-rich protoplanetary nebula during planet formation. Only the massive, cold outer planets—<strong>Jupiter, Saturn, Uranus, and Neptune</strong>—had high enough escape velocities and low enough temperatures to retain their primordial H/He envelopes. The terrestrial planets lost any primordial H/He via thermal escape and solar wind stripping, later building <em>secondary atmospheres</em> from volcanic outgassing and volatile delivery.</p>
<p><strong>Answer: (a)</strong></p>`
    },
    {
        uniqueId: "q12_usaaao_2018",
        id: "Q12",
        competition: "USAAAO",
        year: 2018,
        round: "First Round",
        module: "T9",
        moduleName: "Planetary Systems and Formation",
        difficultyClass: "theory",
        icon: "brain",
        difficultyText: "THEORY",
        title: "Spacecraft Exploration of Planets & Dwarf Planets",
        description: `Which of the following planets or dwarf planets has not been visited by a spacecraft?<br><br>
(a) Pluto <br>
(b) Haumea <br>
(c) Ceres <br>
(d) Mercury <br>
(e) Neptune`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 20px;">Concept: History of planetary and dwarf-planet space exploration missions.</p>
<p><strong>Solution:</strong></p>
<ul>
    <li><strong>Pluto:</strong> Flyby by <em>New Horizons</em> (July 2015).</li>
    <li><strong>Ceres:</strong> Orbited by <em>Dawn</em> (March 2015–2018).</li>
    <li><strong>Mercury:</strong> Visited by <em>Mariner 10</em>, <em>MESSENGER</em>, and <em>BepiColombo</em>.</li>
    <li><strong>Neptune:</strong> Flyby by <em>Voyager 2</em> (August 1989).</li>
    <li><strong>Haumea:</strong> A fast-rotating Kuiper Belt dwarf planet that has <strong>never</strong> been visited by any spacecraft.</li>
</ul>
<p><strong>Answer: (b)</strong></p>`
    },
    {
        uniqueId: "q13_usaaao_2018",
        id: "Q13",
        competition: "USAAAO",
        year: 2018,
        round: "First Round",
        module: "T4",
        moduleName: "Stellar Parameters and Spectral Classification",
        difficultyClass: "easy",
        icon: "bolt",
        difficultyText: "1.7 / 10.0",
        title: "Apparent Magnitude Difference from Temperature, Radius & Distance Ratios",
        description: `Star A has a surface temperature of 10,000 K while Star B has a surface temperature of 4,000 K. Star B is 10 times larger than Star A and its distance from Earth is half that of Star A. What is the magnitude difference between Stars A and B (\\(m_A - m_B\\))?<br><br>
(a) \\(-10.48\\) <br>
(b) \\(-7.47\\) <br>
(c) \\(-0.48\\) <br>
(d) \\(2.53\\) <br>
(e) \\(7.47\\)`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 20px;">Concept: Scaling observed bolometric flux \\(F \\propto R^2 T^4 / d^2\\) and converting flux ratio to apparent magnitude difference.</p>
<p><strong>Solution:</strong></p>
<p>With \\(T_A / T_B = 10000 / 4000 = 2.5\\), \\(R_A / R_B = 1/10 = 0.1\\), and \\(d_B / d_A = 1/2 = 0.5\\), the observed flux ratio is:</p>
<p>$$ \\frac{F_A}{F_B} = \\left(\\frac{R_A}{R_B}\\right)^2 \\left(\\frac{T_A}{T_B}\\right)^4 \\left(\\frac{d_B}{d_A}\\right)^2 = (0.1)^2 (2.5)^4 (0.5)^2 = (0.01)(39.0625)(0.25) = 0.097656 $$</p>
<p>Converting to the apparent magnitude difference \\(m_A - m_B\\):</p>
<p>$$ m_A - m_B = -2.5\\log_{10}\\left(\\frac{F_A}{F_B}\\right) = -2.5\\log_{10}(0.097656) = -2.5(-1.0103) \\approx +2.53 $$</p>
<p><strong>Answer: (d)</strong></p>`
    },
    {
        uniqueId: "q14_usaaao_2018",
        id: "Q14",
        competition: "USAAAO",
        year: 2018,
        round: "First Round",
        module: "T5",
        moduleName: "Stellar Structure and Atmospheres",
        difficultyClass: "theory",
        icon: "brain",
        difficultyText: "THEORY",
        title: "Stellar Structure Transition at the Kraft Break",
        description: `What property of the interiors of stars changes at the Kraft break, around 1.6 Solar masses?<br><br>
(a) The dominant spin state flips <br>
(b) The dominant energy transport mechanism in the interior changes <br>
(c) The flaring activity increases <br>
(d) The core becomes iron-rich <br>
(e) Hydrogen burning ends in the core`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 20px;">Concept: The Kraft break (~\\(1.3\\text{--}1.6\\,M_\\odot\\), spectral type ~F5) separating slow-rotating stars with convective envelopes from fast-rotating stars with radiative envelopes.</p>
<img src="assets/img/figures/usaaao_fr/q14_usaaao_2018_sol.svg" alt="USAAAO 2018 Q14 Solution — Internal Structure Transition at the Kraft Break" class="user-diagram" onclick="window.openImageModal(this)">
<p><strong>Solution:</strong></p>
<p>At the <strong>Kraft break</strong> (\\(M \\approx 1.3\\text{--}1.6\\,M_\\odot\\)), the <strong>dominant internal energy transport structure flips</strong>:</p>
<ul>
    <li>Below the break, stars have radiative cores and deep outer <em>convective envelopes</em>, which sustain strong magnetic dynamos and magnetized stellar winds that efficiently spin the stars down (magnetic braking).</li>
    <li>Above the break (where CNO-cycle burning dominates), stars switch to <em>convective cores</em> and <em>radiative outer envelopes</em>, eliminating efficient magnetic braking so hot stars remain rapid rotators.</li>
</ul>
<p><strong>Answer: (b)</strong></p>`
    },
    {
        uniqueId: "q15_usaaao_2018",
        id: "Q15",
        competition: "USAAAO",
        year: 2018,
        round: "First Round",
        module: "T7",
        moduleName: "Stellar Evolution",
        difficultyClass: "theory",
        icon: "brain",
        difficultyText: "THEORY",
        title: "Evolutionary Stages of a Solar-Mass Star",
        description: `Which of the following stages will our Sun not evolve through?<br><br>
(a) Red giant <br>
(b) White dwarf <br>
(c) Cepheid variable <br>
(d) Planetary nebula <br>
(e) Main sequence`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 20px;">Concept: Evolutionary track of a \\(1\\,M_\\odot\\) star vs. classical Cepheid supergiant instability strip.</p>
<p><strong>Solution:</strong></p>
<p>The Sun is currently on the main sequence and will evolve through the red giant branch, asymptotic giant branch, planetary nebula, and finally white dwarf stages. Classical <strong>Cepheid variables</strong> are luminous intermediate-mass supergiants (\\(M \\approx 4\\text{--}20\\,M_\\odot\\)) crossing the upper instability strip on blue loops during core helium burning—a region the \\(1\\,M_\\odot\\) Sun is far too low in mass and luminosity to enter.</p>
<p><strong>Answer: (c)</strong></p>`
    },
    {
        uniqueId: "q16_usaaao_2018",
        id: "Q16",
        competition: "USAAAO",
        year: 2018,
        round: "First Round",
        module: "T7",
        moduleName: "Stellar Evolution",
        difficultyClass: "theory",
        icon: "brain",
        difficultyText: "THEORY",
        title: "Distinguishing Low-Mass from High-Mass Stellar Classes",
        description: `Which of the following are not high mass stars (relative to the others)?<br><br>
(a) Wolf–Rayet stars <br>
(b) Type-II supernova progenitors <br>
(c) Cepheid variable <br>
(d) Red dwarfs <br>
(e) Red supergiants`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 20px;">Concept: Stellar mass ranges of major evolutionary classes.</p>
<p><strong>Solution:</strong></p>
<p>Wolf–Rayet stars (\\(M_{\\text{init}} \\gtrsim 20\\text{--}25\\,M_\\odot\\)), Type-II supernova progenitors (\\(M \\gtrsim 8\\,M_\\odot\\)), red supergiants (\\(M \\gtrsim 8\\text{--}10\\,M_\\odot\\)), and classical Cepheid variables (\\(M \\approx 4\\text{--}20\\,M_\\odot\\)) are all massive or intermediate-to-high-mass stars. By contrast, <strong>Red dwarfs</strong> (M-type main-sequence stars) are the lowest-mass hydrogen-burning stars in the universe (\\(0.08\\,M_\\odot \\le M \\lesssim 0.6\\,M_\\odot\\)).</p>
<p><strong>Answer: (d)</strong></p>`
    },
    {
        uniqueId: "q17_usaaao_2018",
        id: "Q17",
        competition: "USAAAO",
        year: 2018,
        round: "First Round",
        module: "T4",
        moduleName: "Stellar Parameters and Spectral Classification",
        difficultyClass: "theory",
        icon: "brain",
        difficultyText: "THEORY",
        title: "Locating Cool, Dim Stars on the Hertzsprung–Russell Diagram",
        description: `On a Hertzsprung–Russell diagram, where would we find stars that are cool and dim?<br><br>
(a) Upper right <br>
(b) Lower right <br>
(c) Upper left <br>
(d) Lower left <br>
(e) Middle`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 20px;">Concept: Axes orientation on a standard H–R diagram.</p>
<img src="assets/img/figures/usaaao_fr/q17_usaaao_2018_sol.svg" alt="USAAAO 2018 Q17 Solution — Hertzsprung–Russell Diagram Axes & Red Dwarfs" class="user-diagram" onclick="window.openImageModal(this)">
<p><strong>Solution:</strong></p>
<p>On a standard H–R diagram, surface temperature increases to the <em>left</em> (hot O/B stars on left, cool K/M stars on right) and luminosity increases <em>upward</em> (bright stars at top, dim stars at bottom). Therefore, cool and dim stars (such as M-type red dwarfs) occupy the <strong>lower right</strong> corner.</p>
<p><strong>Answer: (b)</strong></p>`
    },
    {
        uniqueId: "q18_usaaao_2018",
        id: "Q18",
        competition: "USAAAO",
        year: 2018,
        round: "First Round",
        module: "T5",
        moduleName: "Stellar Structure and Atmospheres",
        difficultyClass: "theory",
        icon: "brain",
        difficultyText: "THEORY",
        title: "Shared Core Property of All Main-Sequence Stars",
        description: `What do the cores of low-mass and high-mass main-sequence stars have in common?<br><br>
(a) Both have a uniform composition <br>
(b) Both are burning hydrogen <br>
(c) Both are convective <br>
(d) Both are radiative <br>
(e) Both are contracting`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 20px;">Concept: Defining physical criterion of the stellar main sequence across all masses.</p>
<p><strong>Solution:</strong></p>
<p>Low-mass (\\(M \\sim 0.4\\text{--}1.3\\,M_\\odot\\)) main-sequence stars have radiative cores (and develop radial composition gradients), whereas high-mass (\\(M \\gtrsim 1.3\\,M_\\odot\\)) main-sequence stars have convective cores. What unites every star on the main sequence—regardless of mass—is that their cores are stably <strong>burning hydrogen</strong> into helium in hydrostatic equilibrium.</p>
<p><strong>Answer: (b)</strong></p>`
    },
    {
        uniqueId: "q19_usaaao_2018",
        id: "Q19",
        competition: "USAAAO",
        year: 2018,
        round: "First Round",
        module: "T5",
        moduleName: "Stellar Structure and Atmospheres",
        difficultyClass: "theory",
        icon: "brain",
        difficultyText: "THEORY",
        title: "Equation of State for Thermal Gas Pressure",
        description: `The thermal pressure of a gas depends on<br><br>
(a) Density only <br>
(b) Temperature only <br>
(c) Both density and temperature <br>
(d) Composition <br>
(e) Gravity`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 20px;">Concept: Ideal gas law in astrophysics \\(P_{\\text{gas}} = n k_B T = \\frac{\\rho k_B T}{\\mu m_H}\\).</p>
<p><strong>Solution:</strong></p>
<p>For a non-degenerate ideal gas, thermal pressure is given by:</p>
<p>$$ P_{\\text{gas}} = \\frac{\\rho k_B T}{\\mu m_H} $$</p>
<p>Unlike degenerate matter (where pressure depends only on density \\(\\rho\\)) or pure photon gas (where radiation pressure depends only on temperature \\(T^4\\)), thermal gas pressure depends directly on <strong>both density and temperature</strong>.</p>
<p><strong>Answer: (c)</strong></p>`
    },
    {
        uniqueId: "q20_usaaao_2018",
        id: "Q20",
        competition: "USAAAO",
        year: 2018,
        round: "First Round",
        module: "T8",
        moduleName: "Stellar Remnants and General Relativity",
        difficultyClass: "theory",
        icon: "brain",
        difficultyText: "THEORY",
        title: "Post-Planetary-Nebula Stellar Core Remnant",
        description: `What happens to the core of a star after a planetary nebula occurs?<br><br>
(a) It contracts from a protostar to a main-sequence star <br>
(b) It breaks apart in a violent explosion <br>
(c) It becomes a white dwarf <br>
(d) It becomes a neutron star <br>
(e) none of the above`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 20px;">Concept: Formation of white dwarfs from low- and intermediate-mass AGB cores.</p>
<p><strong>Solution:</strong></p>
<p>When an asymptotic giant branch star gently sheds its outer envelope to form a glowing planetary nebula, its exposed, inert carbon–oxygen core cools and contracts slightly until supported by electron degeneracy pressure—becoming a <strong>white dwarf</strong>.</p>
<p><strong>Answer: (c)</strong></p>`
    },
    {
        uniqueId: "q21_usaaao_2018",
        id: "Q21",
        competition: "USAAAO",
        year: 2018,
        round: "First Round",
        module: "T4",
        moduleName: "Stellar Parameters and Spectral Classification",
        difficultyClass: "easy",
        icon: "bolt",
        difficultyText: "1.6 / 10.0",
        title: "Combined Visual Magnitude of Binary Star α Piscium",
        description: `Find the visual magnitude of the binary star \\(\\alpha\\) Piscium, given that the visual magnitudes of each component in the binary system are 4.3 and 5.2. Pick the choice whose range encompasses the right answer.<br><br>
(a) 0–1 <br>
(b) 1–2 <br>
(c) 2–3 <br>
(d) 3–4 <br>
(e) 4–5`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 20px;">Concept: Adding unresolved fluxes of binary star components on the logarithmic Pogson magnitude scale.</p>
<img src="assets/img/figures/usaaao_fr/q21_usaaao_2018_sol.svg" alt="USAAAO 2018 Q21 Solution — Combined Magnitude of Binary α Piscium" class="user-diagram" onclick="window.openImageModal(this)">
<p><strong>Solution:</strong></p>
<p>Total flux is the linear sum \\(F_{\\text{tot}} = F_1 + F_2\\), where \\(F_i / F_0 = 10^{-0.4 m_i}\\). Thus the combined apparent magnitude is:</p>
<p>$$ m_{\\text{tot}} = -2.5\\log_{10}\\left(10^{-0.4(4.3)} + 10^{-0.4(5.2)}\\right) = 4.3 - 2.5\\log_{10}\\left(1 + 10^{-0.4(0.9)}\\right) $$</p>
<p>$$ m_{\\text{tot}} = 4.3 - 2.5\\log_{10}(1 + 0.4365) = 4.3 - 2.5(0.1573) = 4.3 - 0.393 = 3.91 $$</p>
<p>Since \\(3.91\\) lies between 3 and 4, the correct range is <strong>3–4</strong>.</p>
<p><strong>Answer: (d)</strong></p>`
    },
    {
        uniqueId: "q22_usaaao_2018",
        id: "Q22",
        competition: "USAAAO",
        year: 2018,
        round: "First Round",
        module: "T9",
        moduleName: "Planetary Systems and Formation",
        difficultyClass: "theory",
        icon: "brain",
        difficultyText: "THEORY",
        title: "Identifying Methods Used for Exoplanet Detection",
        description: `Which of the following is not a method used to detect exoplanets?<br><br>
(a) Radial Velocity <br>
(b) Transits <br>
(c) Microlensing <br>
(d) Gravitational Waves <br>
(e) Direct Imaging`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 20px;">Concept: Observational exoplanet discovery techniques vs. compact-object gravitational-wave astronomy.</p>
<p><strong>Solution:</strong></p>
<p>Radial velocity, transits, gravitational microlensing, and direct imaging are the four core observational methods responsible for nearly all known exoplanets. <strong>Gravitational waves</strong> emitted by star–planet systems are far too weak (strain \\(h \\sim 10^{-28}\\) at nano- to micro-Hertz frequencies) to be detected by current interferometers like LIGO/Virgo (which detect compact-object mergers such as binary black holes and neutron stars).</p>
<p><strong>Answer: (d)</strong></p>`
    },
    {
        uniqueId: "q23_usaaao_2018",
        id: "Q23",
        competition: "USAAAO",
        year: 2018,
        round: "First Round",
        module: "T9",
        moduleName: "Planetary Systems and Formation",
        difficultyClass: "theory",
        icon: "brain",
        difficultyText: "THEORY",
        title: "First Exoplanet Type Discovered Around a Sun-Like Star",
        description: `Which of the following type of planet was the first to be discovered around a Solar-type star?<br><br>
(a) Earth-like <br>
(b) Super-Earth <br>
(c) Mini-Neptune <br>
(d) Super-Neptune <br>
(e) Hot Jupiter`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 20px;">Concept: Discovery of 51 Pegasi b (Mayor &amp; Queloz, 1995) and observational selection bias in early Doppler surveys.</p>
<p><strong>Solution:</strong></p>
<p>In 1995, Michel Mayor and Didier Queloz discovered <strong>51 Pegasi b</strong>, the first exoplanet found orbiting a main-sequence Solar-type star. With a minimum mass of \\(\\approx 0.47\\,M_J\\) and a 4.23-day orbital period at \\(a \\approx 0.052\\text{ AU}\\), it became the prototype of a <strong>Hot Jupiter</strong>—the easiest planet class to detect via radial velocity due to its large stellar reflex amplitude and short orbital period.</p>
<p><strong>Answer: (e)</strong></p>`
    },
    {
        uniqueId: "q24_usaaao_2018",
        id: "Q24",
        competition: "USAAAO",
        year: 2018,
        round: "First Round",
        module: "T9",
        moduleName: "Planetary Systems and Formation",
        difficultyClass: "easy",
        icon: "bolt",
        difficultyText: "1.3 / 10.0",
        title: "Exoplanet Radius from a 2% Transit Depth",
        description: `A star of radius 0.72 solar radii experiences a periodic dip in brightness once every 13.8 days, thought to be a result of an orbiting exoplanet. The normalized flux during one of these dips in brightness is 0.98. What is the radius of the exoplanet?<br><br>
(a) 0.014 solar radii <br>
(b) 0.102 solar radii <br>
(c) 0.144 solar radii <br>
(d) 0.706 solar radii <br>
(e) 0.713 solar radii`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 20px;">Concept: Transit photometry depth relation \\(\\Delta F / F = (R_p / R_*)^2\\).</p>
<img src="assets/img/figures/usaaao_fr/q24_usaaao_2018_sol.svg" alt="USAAAO 2018 Q24 Solution — Exoplanet Radius from 2% Transit Depth" class="user-diagram" onclick="window.openImageModal(this)">
<p><strong>Solution:</strong></p>
<p>The fractional transit depth is \\(\\Delta F = 1 - 0.98 = 0.02\\). Ignoring limb darkening:</p>
<p>$$ \\left(\\frac{R_p}{R_*}\\right)^2 = 0.02 \\implies R_p = R_*\\sqrt{0.02} = (0.72\\,R_\\odot)(0.14142) \\approx 0.1018\\,R_\\odot \\approx 0.102\\,R_\\odot $$</p>
<p><strong>Answer: (b)</strong></p>`
    },
    {
        uniqueId: "q25_usaaao_2018",
        id: "Q25",
        competition: "USAAAO",
        year: 2018,
        round: "First Round",
        module: "O1",
        moduleName: "Blind Map Practice",
        difficultyClass: "theory",
        icon: "brain",
        difficultyText: "THEORY",
        title: "Constellation Hosting the Galactic Center",
        description: `The center of the Milky Way is a part of which zodiac constellation?<br><br>
(a) Gemini <br>
(b) Sagittarius <br>
(c) Scorpio <br>
(d) Cancer <br>
(e) Virgo`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 20px;">Concept: Location of Sagittarius A* (the Milky Way Galactic Center) on the celestial sphere.</p>
<p><strong>Solution:</strong></p>
<p>The center of the Milky Way (marked by the supermassive black hole radio source <strong>Sagittarius A*</strong> at \\(\\text{RA} = 17^{\\text{h}}45.7^{\\text{m}},\\ \\delta = -29^\\circ 00'\\)) lies in the zodiac constellation <strong>Sagittarius</strong>.</p>
<p><strong>Answer: (b)</strong></p>`
    },
    {
        uniqueId: "q26_usaaao_2018",
        id: "Q26",
        competition: "USAAAO",
        year: 2018,
        round: "First Round",
        module: "T10",
        moduleName: "Galactic Structure",
        difficultyClass: "theory",
        icon: "brain",
        difficultyText: "THEORY",
        title: "Spatial Distribution of Young Stars in the Milky Way",
        description: `The youngest stars in the Milky Way are found predominantly in which part of the galaxy?<br><br>
(a) In the halo <br>
(b) In globular clusters <br>
(c) In the thinner part of the disc closer to the galactic plane <br>
(d) In the thicker part of the disc farther from the galactic plane <br>
(e) In the central bulge`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 20px;">Concept: Galactic structural components and stellar age/metallicity populations.</p>
<p><strong>Solution:</strong></p>
<p>Cold, dense molecular gas settles dissipatively into a very thin layer along the galactic midplane (scale height \\(z \\sim 50\\text{--}100\\text{ pc}\\)). Consequently, active star formation and the youngest Population I stars (O/B associations, open clusters) reside predominantly in the <strong>thin disk close to the galactic plane</strong>, whereas the halo, globular clusters, thick disk, and bulge are dominated by much older stars.</p>
<p><strong>Answer: (c)</strong></p>`
    },
    {
        uniqueId: "q27_usaaao_2018",
        id: "Q27",
        competition: "USAAAO",
        year: 2018,
        round: "First Round",
        module: "T10",
        moduleName: "Galactic Structure",
        difficultyClass: "theory",
        icon: "brain",
        difficultyText: "THEORY",
        title: "Harlow Shapley's Measurement of the Milky Way",
        description: `In the 1920s Harlow Shapley estimated the size of the Milky Way galaxy using which of the following?<br><br>
(a) RR Lyrae stars <br>
(b) Pulsating asymptotic giant branch stars <br>
(c) Type Ia supernovae <br>
(d) Type II supernovae <br>
(e) white dwarf stars`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 20px;">Concept: Historical determination of the Sun's off-center galactocentric position via globular cluster standard candles.</p>
<p><strong>Solution:</strong></p>
<p>Harlow Shapley measured distances to nearly 100 globular clusters distributed around the Milky Way halo using pulsating <strong>RR Lyrae</strong> (and W Virginis / cluster Cepheid) variable stars as standard candles. Mapping their 3D distribution revealed that the globular cluster system—and thus the Milky Way—is centered thousands of parsecs away in the direction of Sagittarius, not at the Sun.</p>
<p><strong>Answer: (a)</strong></p>`
    },
    {
        uniqueId: "q28_usaaao_2018",
        id: "Q28",
        competition: "USAAAO",
        year: 2018,
        round: "First Round",
        module: "T3",
        moduleName: "Astronomical Instrumentation",
        difficultyClass: "easy",
        icon: "bolt",
        difficultyText: "1.2 / 10.0",
        title: "Diffraction-Limited Resolution of a 20 cm Amateur Telescope",
        description: `What is the theoretical diffraction limited angular resolution in visible light (5,500 \\(\\text{\\AA}\\)) of a typical 20-cm (8 in) amateur telescope?<br><br>
(a) 0.35 arcsec <br>
(b) 0.69 arcsec <br>
(c) 0.017 arcsec <br>
(d) 1.7 arcsec <br>
(e) 6.9 arcsec`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 20px;">Concept: Rayleigh diffraction criterion \\(\\theta = 1.22\\lambda / D\\).</p>
<img src="assets/img/figures/usaaao_fr/q28_usaaao_2018_sol.svg" alt="USAAAO 2018 Q28 Solution — Airy Diffraction Limit of a 20 cm Telescope" class="user-diagram" onclick="window.openImageModal(this)">
<p><strong>Solution:</strong></p>
<p>With \\(\\lambda = 5500\\text{ \\AA} = 5.5 \\times 10^{-7}\\text{ m}\\) and aperture \\(D = 0.20\\text{ m}\\):</p>
<p>$$ \\theta = 1.22\\frac{\\lambda}{D} = 1.22\\frac{5.5 \\times 10^{-7}\\text{ m}}{0.20\\text{ m}} = 3.355 \\times 10^{-6}\\text{ rad} $$</p>
<p>Converting radians to arcseconds (\\(1\\text{ rad} = 206{,}264.8''\\)):</p>
<p>$$ \\theta = (3.355 \\times 10^{-6})(206{,}264.8'') \\approx 0.692'' \\approx 0.69\\text{ arcsec} $$</p>
<p><strong>Answer: (b)</strong></p>`
    },
    {
        uniqueId: "q29_usaaao_2018",
        id: "Q29",
        competition: "USAAAO",
        year: 2018,
        round: "First Round",
        module: "T3",
        moduleName: "Astronomical Instrumentation",
        difficultyClass: "theory",
        icon: "brain",
        difficultyText: "THEORY",
        title: "Improving Optical Telescope Angular Resolution",
        description: `To improve the angular resolution of a telescope one must<br><br>
(a) Increase the diameter of the mirror or lens <br>
(b) Increase the telescope magnification <br>
(c) Increase the focal length of the eyepiece <br>
(d) Increase the focal length of the telescope <br>
(e) All of the above`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 20px;">Concept: Diffraction limit dependence on primary aperture diameter \\(D\\) vs. empty magnification.</p>
<p><strong>Solution:</strong></p>
<p>The diffraction-limited minimum resolvable angle is \\(\\theta = 1.22\\lambda/D\\). Changing focal lengths or eyepiece magnification merely enlarges the blurred Airy diffraction disk without resolving finer detail; at a given wavelength \\(\\lambda\\), fundamentally improving angular resolution requires <strong>increasing the diameter \\(D\\) of the primary mirror or lens</strong>.</p>
<p><strong>Answer: (a)</strong></p>`
    },
    {
        uniqueId: "q30_usaaao_2018",
        id: "Q30",
        competition: "USAAAO",
        year: 2018,
        round: "First Round",
        module: "T4",
        moduleName: "Stellar Parameters and Spectral Classification",
        difficultyClass: "easy",
        icon: "bolt",
        difficultyText: "1.2 / 10.0",
        title: "Combined Mass of the Capella Binary System",
        description: `Find the total mass of the binary system of the star Capella, if the semi-major axis between them is 0.85 AU, and the period is 0.285 years.<br><br>
(a) 5.5 solar masses <br>
(b) 6.5 solar masses <br>
(c) 7.5 solar masses <br>
(d) 8.5 solar masses <br>
(e) 9.5 solar masses`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 20px;">Concept: Newton's generalized form of Kepler's Third Law in solar-mass, AU, and year units.</p>
<p><strong>Solution:</strong></p>
<p>In astronomical units (\\(a\\) in AU, \\(P\\) in years, \\(M\\) in \\(M_\\odot\\)), Kepler's Third Law gives the total binary mass directly:</p>
<p>$$ M_1 + M_2 = \\frac{a^3}{P^2} = \\frac{(0.85)^3}{(0.285)^2} = \\frac{0.614125}{0.081225} \\approx 7.56\\,M_\\odot \\approx 7.5\\,M_\\odot $$</p>
<p><strong>Answer: (c)</strong></p>`
    }
];