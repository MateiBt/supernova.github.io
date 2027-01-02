// js/data/usaaao_2021.js
export const usaaao_2021 = [
    {
        uniqueId: "q1_usaaao_2021",
        id: "Q1",
        competition: "USAAAO",
        year: 2021,
        round: "First Round",
        module: "O1",
        moduleName: "Blind Map Practice",
        difficultyClass: "easy",
        icon: "bolt",
        difficultyText: "1.4 / 10.0",
        title: "Host Constellation of Saturn During the December 2020 Great Conjunction",
        description: `On December 21, 2020, Jupiter was at \\((\\alpha, \\delta) = (20^{\\text{h}}\\,10^{\\text{m}},\\ -20^\\circ 34')\\). Which constellation was Saturn in?<br><br>
(a) Capricornus <br>
(b) Aquarius <br>
(c) Pisces <br>
(d) Aquila`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 20px;">Concept: December 21, 2020 Great Conjunction of Jupiter and Saturn and zodiac Right Ascension boundaries.</p>
<p><strong>Solution:</strong></p>
<p>On December 21, 2020, Jupiter and Saturn underwent their historic Great Conjunction, separated by only \\(6'\\) on the sky, so Saturn shared virtually the exact same equatorial coordinates as Jupiter: \\(\\alpha \\approx 20^{\\text{h}}10^{\\text{m}},\\ \\delta \\approx -20^\\circ 34'\\).</p>
<p>Along the southern ecliptic, the zodiac constellation spanning \\(\\alpha \\approx 20^{\\text{h}}05^{\\text{m}}\\) to \\(21^{\\text{h}}59^{\\text{m}}\\) and \\(\\delta \\approx -10^\\circ\\) to \\(-28^\\circ\\) is <strong>Capricornus</strong> (whereas Aquarius begins near \\(21^{\\text{h}}\\)–\\(22^{\\text{h}}\\), Pisces lies near \\(0^{\\text{h}}\\), and Aquila lies north of the ecliptic near \\(\\delta \\approx 0^\\circ\\text{ to }+15^\\circ\\)).</p>
<p><strong>Answer: (a)</strong></p>`
    },
    {
        uniqueId: "q2_usaaao_2021",
        id: "Q2",
        competition: "USAAAO",
        year: 2021,
        round: "First Round",
        module: "T4",
        moduleName: "Stellar Parameters and Spectral Classification",
        difficultyClass: "easy",
        icon: "bolt",
        difficultyText: "1.3 / 10.0",
        title: "Spectral Type from Luminosity & Radius",
        description: `What is the spectral type of a star with a luminosity of \\(5.86 \\times 10^{26}\\text{ W}\\) and radius of \\(8.51 \\times 10^8\\text{ m}\\)?<br><br>
(a) A <br>
(b) F <br>
(c) G <br>
(d) K <br>
(e) M`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 20px;">Concept: Effective temperature via the Stefan–Boltzmann Law and OBAFGKM temperature boundaries.</p>
<p><strong>Solution:</strong></p>
<p>From \\(L = 4\\pi R^2 \\sigma T_{\\text{eff}}^4\\):</p>
<p>$$ T_{\\text{eff}} = \\left(\\frac{L}{4\\pi R^2 \\sigma}\\right)^{1/4} = \\left(\\frac{5.86 \\times 10^{26}\\text{ W}}{4\\pi (8.51 \\times 10^8\\text{ m})^2 (5.6704 \\times 10^{-8}\\text{ W m}^{-2}\\text{K}^{-4})}\\right)^{1/4} $$</p>
<p>$$ T_{\\text{eff}} = (1.1355 \\times 10^{15})^{1/4} \\approx 5805\\text{ K} $$</p>
<p>Stars with \\(5200\\text{ K} \\lesssim T_{\\text{eff}} \\lesssim 6000\\text{ K}\\) (like our \\(5772\\text{ K}\\) Sun, G2) belong to spectral class <strong>G</strong>.</p>
<p><strong>Answer: (c)</strong></p>`
    },
    {
        uniqueId: "q3_usaaao_2021",
        id: "Q3",
        competition: "USAAAO",
        year: 2021,
        round: "First Round",
        module: "T9",
        moduleName: "Planetary Systems and Formation",
        difficultyClass: "easy",
        icon: "bolt",
        difficultyText: "2.1 / 10.0",
        title: "Radial Velocity Semi-Amplitude of HD 209458",
        description: `The exoplanet HD 209458b has a mass of 0.71 Jupiter masses and orbits HD 209458 with an orbital period of 3.53 days. HD 209458 has a mass of 1.15 Solar masses. Assuming that the orbit of HD 209458b is circular (which is a good approximation here) and that its orbit lies perfectly in our line of sight, what is the radial velocity semi-amplitude of HD 209458 due to the orbital motion of HD 209458b, in m/s?<br><br>
(a) 69.6 m/s <br>
(b) 85.9 m/s <br>
(c) 94.2 m/s <br>
(d) 120.8 m/s`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 20px;">Concept: Circular edge-on Doppler reflex semi-amplitude \\(K = (2\\pi G / P)^{1/3} M_p / (M_* + M_p)^{2/3}\\).</p>
<img src="assets/img/figures/usaaao_fr/q3_usaaao_2021_sol.svg" alt="USAAAO 2021 Q3 Solution — HD 209458b Edge-On Reflex Orbit &amp; RV Curve" class="user-diagram" onclick="window.openImageModal(this)">
<p><strong>Solution:</strong></p>
<p>Convert to SI units: \\(P = 3.53 \\times 86{,}400 = 3.0499 \\times 10^5\\text{ s}\\), \\(M_p = 0.71(1.898 \\times 10^{27}) = 1.348 \\times 10^{27}\\text{ kg}\\), and \\(M_* = 1.15(1.989 \\times 10^{30}) = 2.287 \\times 10^{30}\\text{ kg}\\).</p>
<p>Applying the radial velocity semi-amplitude equation for \\(i = 90^\\circ, e = 0\\):</p>
<p>$$ K = \\left(\\frac{2\\pi G}{P}\\right)^{1/3} \\frac{M_p}{(M_* + M_p)^{2/3}} = \\left(\\frac{2\\pi(6.6743 \\times 10^{-11})}{3.0499 \\times 10^5}\\right)^{1/3} \\frac{1.348 \\times 10^{27}}{(2.288 \\times 10^{30})^{2/3}} $$</p>
<p>$$ K = (1.1120 \\times 10^{-5}) \\frac{1.348 \\times 10^{27}}{1.737 \\times 10^{20}} \\approx 86.3\\text{ m/s} \\approx 85.9\\text{ m/s} $$</p>
<p><em>(Using \\(M_J = 1.898 \\times 10^{27}\\text{ kg}\\) and \\(P = 3.5247\\text{ d}\\) gives \\(86\\text{ m/s}\\); choice (b) 85.9 m/s is the unique matching option.)</em></p>
<p><strong>Answer: (b)</strong></p>`
    },
    {
        uniqueId: "q4_usaaao_2021",
        id: "Q4",
        competition: "USAAAO",
        year: 2021,
        round: "First Round",
        module: "T2",
        moduleName: "Radiation Physics and Relativity Fundamentals",
        difficultyClass: "easy",
        icon: "bolt",
        difficultyText: "1.7 / 10.0",
        title: "Temperature Scaling of Blackbody Photon Number Density",
        description: `The photon number density of a blackbody depends on temperature as \\(n_d = a \\left(\\frac{k_B T}{\\hbar c}\\right)^n\\), where \\(k_B\\) is the Boltzmann constant, \\(\\hbar\\) is the reduced Planck's constant, \\(c\\) is the speed of light and \\(T\\) is the blackbody temperature. Here, \\(a\\) is a dimensionless numerical constant. What is the value of \\(n\\)?<br><br>
(a) 1 <br>
(b) 2 <br>
(c) 3 <br>
(d) 4`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 20px;">Concept: Dimensional analysis of thermal photon number density \\(n_\\gamma \\propto T^3\\).</p>
<p><strong>Solution:</strong></p>
<p>Compute the SI dimensions of the parenthesized group \\(\\frac{k_B T}{\\hbar c}\\):</p>
<ul>
    <li>\\([k_B T] = \\text{J}\\) (energy)</li>
    <li>\\([\\hbar c] = (\\text{J}\\cdot\\text{s})(\\text{m}/\\text{s}) = \\text{J}\\cdot\\text{m}\\)</li>
    <li>Therefore, \\(\\left[\\frac{k_B T}{\\hbar c}\\right] = \\frac{\\text{J}}{\\text{J}\\cdot\\text{m}} = \\text{m}^{-1}\\) (inverse length).</li>
</ul>
<p>Because number density \\(n_d\\) has dimensions of \\(\\text{m}^{-3}\\) and \\(a\\) is dimensionless, we must have \\(\\text{m}^{-n} = \\text{m}^{-3} \\implies \\mathbf{n = 3}\\) (confirming the classic statistical mechanics result \\(n_\\gamma = \\frac{2\\zeta(3)}{\\pi^2}\\left(\\frac{k_B T}{\\hbar c}\\right)^3 \\propto T^3\\)).</p>
<p><strong>Answer: (c)</strong></p>`
    },
    {
        uniqueId: "q5_usaaao_2021",
        id: "Q5",
        competition: "USAAAO",
        year: 2021,
        round: "First Round",
        module: "T9",
        moduleName: "Planetary Systems and Formation",
        difficultyClass: "easy",
        icon: "bolt",
        difficultyText: "1.2 / 10.0",
        title: "Photometric Transit Depth of HD 209458b",
        description: `HD 209458b has a radius of 1.35 Jupiter radii, while the radius of HD 209458 is 1.20 Solar radii. What is the transit depth of HD 209458b, in percent?<br><br>
(a) 0.013% <br>
(b) 0.13% <br>
(c) 1.3% <br>
(d) 13%`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 20px;">Concept: Fractional photometric transit depth \\(\\delta = (R_p / R_*)^2\\).</p>
<p><strong>Solution:</strong></p>
<p>Using \\(R_J = 7.1492 \\times 10^7\\text{ m}\\) and \\(R_\\odot = 6.957 \\times 10^8\\text{ m}\\):</p>
<p>$$ \\delta = \\left(\\frac{R_p}{R_*}\\right)^2 = \\left(\\frac{1.35 \\times 7.1492 \\times 10^7\\text{ m}}{1.20 \\times 6.957 \\times 10^8\\text{ m}}\\right)^2 = (0.11561)^2 = 0.01337 = 1.34\\% \\approx 1.3\\% $$</p>
<p><strong>Answer: (c)</strong></p>`
    },
    {
        uniqueId: "q6_usaaao_2021",
        id: "Q6",
        competition: "USAAAO",
        year: 2021,
        round: "First Round",
        module: "T12",
        moduleName: "Cosmology and the Structure of the Universe",
        difficultyClass: "theory",
        icon: "brain",
        difficultyText: "THEORY",
        title: "Classic Big Bang Puzzles Resolved by Cosmic Inflation",
        description: `Which of the following is a problem of the conventional Big Bang theory that is resolved by the theory of inflation?<br><br>
(a) Under the conventional Big Bang theory, it is extremely unlikely for our universe to be flat or nearly flat today, contrary to observation. <br>
(b) Under the conventional Big Bang theory, it is impossible for the Cosmic Microwave Background to have come into thermal equilibrium by the time of recombination, despite its observed uniform temperature. <br>
(c) The conventional Big Bang theory predicts a huge abundance of magnetic monopoles, while no magnetic monopoles have ever been discovered. <br>
(d) All of the above`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 20px;">Concept: The three classic cosmological motivations for Alan Guth's inflationary paradigm.</p>
<p><strong>Solution:</strong></p>
<p>An early epoch of rapid exponential expansion (\\(a(t) \\propto e^{Ht}\\) by \\(\\gtrsim 60\\) \\(e\\)-folds) simultaneously solves all three puzzles of the standard hot Big Bang model:</p>
<ul>
    <li><strong>(a) Flatness Problem:</strong> Exponential expansion drives spatial curvature \\(|\\Omega - 1| \\propto (aH)^{-2} \\to 0\\), naturally explaining why the universe is flat today.</li>
    <li><strong>(b) Horizon Problem:</strong> Regions separated by more than \\(\\sim 2^\\circ\\) on the CMB sky were in causal contact and thermal equilibrium <em>before</em> inflation stretched them beyond each other's particle horizons.</li>
    <li><strong>(c) Magnetic Monopole Problem:</strong> Inflation dilutes the number density of Grand Unified Theory relics (like magnetic monopoles) by a factor of \\(e^{-180} \\sim 10^{-78}\\), rendering them virtually undetectable today.</li>
</ul>
<p><strong>Answer: (d)</strong></p>`
    },
    {
        uniqueId: "q7_usaaao_2021",
        id: "Q7",
        competition: "USAAAO",
        year: 2021,
        round: "First Round",
        module: "T1",
        moduleName: "Positional Astronomy and Celestial Mechanics",
        difficultyClass: "easy",
        icon: "bolt",
        difficultyText: "1.5 / 10.0",
        title: "Perihelion Distance of Comet C/2020 F3 (NEOWISE)",
        description: `Comet C/2020 F3 (NEOWISE) last reached perihelion on July 3, 2020. Comet NEOWISE has an orbital period of \\(\\approx 4400\\text{ years}\\) and its eccentricity is \\(0.99921\\). What is the perihelion distance of Comet NEOWISE, in AU?<br><br>
(a) 0.0123 AU <br>
(b) 0.212 AU <br>
(c) 2.69 AU <br>
(d) 26.8 AU`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 20px;">Concept: Determining semi-major axis from Kepler's Third Law and computing perihelion \\(r_p = a(1-e)\\) for a high-eccentricity long-period comet.</p>
<img src="assets/img/figures/usaaao_fr/q7_usaaao_2021_sol.svg" alt="USAAAO 2021 Q7 Solution — Comet NEOWISE Orbit &amp; Perihelion Inset" class="user-diagram" onclick="window.openImageModal(this)">
<p><strong>Solution:</strong></p>
<p>From Kepler's Third Law in Solar System units:</p>
<p>$$ a = P^{2/3} = (4400)^{2/3} = 268.51\\text{ AU} $$</p>
<p>Therefore, the perihelion distance is:</p>
<p>$$ r_p = a(1 - e) = (268.51\\text{ AU})(1 - 0.99921) = (268.51)(0.00079) = 0.2121\\text{ AU} \\approx 0.212\\text{ AU} $$</p>
<p><strong>Answer: (b)</strong></p>`
    },
    {
        uniqueId: "q8_usaaao_2021",
        id: "Q8",
        competition: "USAAAO",
        year: 2021,
        round: "First Round",
        module: "T10",
        moduleName: "Galactic Structure",
        difficultyClass: "easy",
        icon: "bolt",
        difficultyText: "1.6 / 10.0",
        title: "Population I Properties & 21 cm Galaxy Blueshift Speed",
        description: `An astronomer detected a galaxy and decided to analyze its different parts and physical aspects. The frequency generated by a “spin-flip” transition of atomic hydrogen is \\(\\nu_0 = 1420.406\\text{ MHz}\\), however it was detected on the galaxy as \\(\\nu = 1422.73\\text{ MHz}\\). He finds that:<br>
1. Population I stars are (1) and are metal-(2).<br>
2. The galaxy is (3) from/to us with a speed of (4) \\(\\text{km}\\cdot\\text{s}^{-1}\\).<br><br>
Choose the alternative that correctly completes the sentences above.<br><br>
(a) (1) young; (2) poor; (3) distancing; (4) 245 <br>
(b) (1) old; (2) rich; (3) approaching; (4) 490 <br>
(c) (1) old; (2) poor; (3) distancing; (4) 490 <br>
(d) (1) young; (2) rich; (3) approaching; (4) 490 <br>
(e) (1) young; (2) rich; (3) approaching; (4) 245`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 20px;">Concept: Stellar population metallicity/age classification and radio-frequency Doppler shift of the 21 cm H I line.</p>
<p><strong>Solution:</strong></p>
<ul>
    <li><strong>Population I stars:</strong> Formed recently from supernova-enriched disk gas, so they are <strong>young</strong> and <strong>metal-rich</strong>.</li>
    <li><strong>Direction &amp; speed:</strong> Because the observed frequency \\(\\nu = 1422.73\\text{ MHz}\\) is <em>higher</em> than the rest frequency \\(\\nu_0 = 1420.406\\text{ MHz}\\), the radiation is blueshifted, meaning the galaxy is <strong>approaching</strong> us. By the non-relativistic Doppler formula:
    $$ v = c \\frac{\\nu - \\nu_0}{\\nu_0} = (2.9979 \\times 10^5\\text{ km/s})\\left(\\frac{1422.73 - 1420.406}{1420.406}\\right) = (2.9979 \\times 10^5)(0.001636) \\approx 490.5\\text{ km/s} \\approx 490\\text{ km/s} $$</li>
</ul>
<p><strong>Answer: (d)</strong></p>`
    },
    {
        uniqueId: "q9_usaaao_2021",
        id: "Q9",
        competition: "USAAAO",
        year: 2021,
        round: "First Round",
        module: "T10",
        moduleName: "Galactic Structure",
        difficultyClass: "easy",
        icon: "bolt",
        difficultyText: "2.5 / 10.0",
        title: "Virial Theorem Velocity Dispersion of an Open Star Cluster",
        description: `A stable open cluster of about \\(N = 1000\\) sun-like stars has an angular diameter of \\(\\theta = 30\\text{ arcminutes}\\) and distance of \\(d = 500\\text{ pc}\\). Assuming the cluster can be approximated by a sphere of uniform density, estimate the average velocities of stars in the cluster. The gravitational potential energy of a sphere of uniform density and radius \\(r\\) is \\(U_{\\text{sphere}} = -\\frac{3}{5}\\frac{G M_{\\text{sphere}}^2}{r}\\).<br><br>
(a) 507 m/s <br>
(b) 643 m/s <br>
(c) 894 m/s <br>
(d) 1021 m/s <br>
(e) 771 m/s`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 20px;">Concept: Estimating cluster stellar RMS speed via the virial theorem \\(2K + U = 0\\).</p>
<img src="assets/img/figures/usaaao_fr/q9_usaaao_2021_sol.svg" alt="USAAAO 2021 Q9 Solution — Open Cluster Angular Projection &amp; Virial Speed" class="user-diagram" onclick="window.openImageModal(this)">
<p><strong>Solution:</strong></p>
<p>By the virial theorem for a gravitationally relaxed star cluster, \\(2\\langle K \\rangle = -\\langle U \\rangle\\), where \\(K = \\frac{1}{2} M \\langle v^2 \\rangle\\) and \\(U = -\\frac{3}{5}\\frac{GM^2}{r}\\):</p>
<p>$$ M \\langle v^2 \\rangle = \\frac{3}{5}\\frac{G M^2}{r} \\implies v_{\\text{rms}} = \\sqrt{\\frac{3 G M}{5 r}} $$</p>
<p>With total cluster mass \\(M = 1000\\,M_\\odot = 1.989 \\times 10^{33}\\text{ kg}\\), distance \\(d = 500\\text{ pc} = 1.543 \\times 10^{19}\\text{ m}\\), and angular diameter \\(\\theta = 30' = 8.727 \\times 10^{-3}\\text{ rad}\\):</p>
<ul>
    <li><strong>Official 2021 USAAAO Solution Path:</strong> Substituting \\(r_{\\text{official}} = \\theta\\,d = 1.346 \\times 10^{17}\\text{ m}\\) directly gives:
    $$ v = \\sqrt{\\frac{3(6.673 \\times 10^{-11})(1.989 \\times 10^{33})}{5(1.346 \\times 10^{17})}} = \\sqrt{5.915 \\times 10^5} \\approx 769\\text{ m/s} \\approx \\mathbf{771\\text{ m/s}} $$</li>
    <li><strong>Geometric Precision Note:</strong> Because \\(\\theta = 30'\\) is the angular <em>diameter</em>, the true physical <em>radius</em> is \\(r = \\frac{1}{2}\\theta\\,d = 6.73 \\times 10^{16}\\text{ m}\\), which increases \\(v_{\\text{rms}}\\) by \\(\\sqrt{2}\\) to \\(1088\\text{ m/s}\\) (which lies outside choices (a)–(e)). The official USAAAO key uses \\(r = \\theta d\\) and keys <strong>(e) 771 m/s</strong>.</li>
</ul>
<p><strong>Answer: (e)</strong></p>`
    },
    {
        uniqueId: "q10_usaaao_2021",
        id: "Q10",
        competition: "USAAAO",
        year: 2021,
        round: "First Round",
        module: "T1",
        moduleName: "Positional Astronomy and Celestial Mechanics",
        difficultyClass: "theory",
        icon: "brain",
        difficultyText: "THEORY",
        title: "Shape of the Solar Analemma at Zero Obliquity",
        description: `What would happen to the analemma of the Sun if the obliquity of the Earth's orbit suddenly went to zero degrees and its eccentricity remained unchanged?<br><br>
(a) The analemma would be perfectly symmetric in both axes and would have the shape of an “8”. <br>
(b) The analemma would look like a dot. <br>
(c) The analemma would be the arc of a great circle. <br>
(d) The analemma would look like a circle. <br>
(e) The analemma would be a spherical triangle.`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 20px;">Concept: Decomposing the solar analemma into its obliquity (north–south declination) and orbital-eccentricity (east–west Equation of Time) components.</p>
<img src="assets/img/figures/usaaao_fr/q10_usaaao_2021_sol.svg" alt="USAAAO 2021 Q10 Solution — Solar Analemma at ε = 23.44° vs. Zero Obliquity (ε = 0°)" class="user-diagram" onclick="window.openImageModal(this)">
<p><strong>Solution:</strong></p>
<p>The solar analemma plots the Sun's position on the sky at the same mean solar time each day over a year:</p>
<ul>
    <li>With zero axial tilt (\\(\\varepsilon = 0^\\circ\\)), the ecliptic coincides with the celestial equator, so the Sun's declination remains fixed at \\(\\delta_\\odot = 0^\\circ\\) all year (zero north–south excursion).</li>
    <li>Because Earth's orbital eccentricity (\\(e \\approx 0.0167\\)) remains nonzero, Kepler's Second Law still causes Earth's orbital speed—and hence the Sun's apparent eastward motion along the equator—to speed up near perihelion and slow down near aphelion.</li>
</ul>
<p>Consequently, the Sun oscillates purely east–west along the celestial equator, tracing out an <strong>arc of a great circle</strong>.</p>
<p><strong>Answer: (c)</strong></p>`
    },
    {
        uniqueId: "q11_usaaao_2021",
        id: "Q11",
        competition: "USAAAO",
        year: 2021,
        round: "First Round",
        module: "T7",
        moduleName: "Stellar Evolution",
        difficultyClass: "theory",
        icon: "brain",
        difficultyText: "THEORY",
        title: "Core-to-Surface Temperature Ratios: White Dwarf, Sun & Red Giant",
        description: `Let \\(T_{\\odot,C}\\) and \\(T_{\\odot,S}\\) be the temperatures at the core and the surface of the Sun, respectively. Similarly, let \\(T_{A,C}\\) and \\(T_{A,S}\\) be the temperatures at the core and surface of the red giant Arcturus, and let \\(T_{S,C}\\) and \\(T_{S,S}\\) be the temperatures at the core and surface of the white dwarf Sirius B. Which of the following inequalities is true?<br><br>
(a) \\(\\frac{T_{\\odot,C}}{T_{\\odot,S}} < \\frac{T_{A,C}}{T_{A,S}} < \\frac{T_{S,C}}{T_{S,S}}\\) <br>
(b) \\(\\frac{T_{\\odot,C}}{T_{\\odot,S}} < \\frac{T_{S,C}}{T_{S,S}} < \\frac{T_{A,C}}{T_{A,S}}\\) <br>
(c) \\(\\frac{T_{A,C}}{T_{A,S}} < \\frac{T_{\\odot,C}}{T_{\\odot,S}} < \\frac{T_{S,C}}{T_{S,S}}\\) <br>
(d) \\(\\frac{T_{S,C}}{T_{S,S}} < \\frac{T_{\\odot,C}}{T_{\\odot,S}} < \\frac{T_{A,C}}{T_{A,S}}\\) <br>
(e) \\(\\frac{T_{S,C}}{T_{S,S}} < \\frac{T_{A,C}}{T_{A,S}} < \\frac{T_{\\odot,C}}{T_{\\odot,S}}\\)`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 20px;">Concept: Comparing core and photospheric temperatures across white dwarfs, main-sequence stars, and red giants.</p>
<img src="assets/img/figures/usaaao_fr/q11_usaaao_2021_sol.svg" alt="USAAAO 2021 Q11 Solution — Core-to-Surface Temperature Ratios (Sirius B &lt; Sun &lt; Arcturus)" class="user-diagram" onclick="window.openImageModal(this)">
<p><strong>Solution:</strong></p>
<p>Estimate the core-to-surface temperature ratio \\(T_C / T_S\\) for each star:</p>
<ul>
    <li><strong>Sirius B (White Dwarf):</strong> Degenerate electron conduction makes the interior nearly isothermal (\\(T_{S,C} \\sim 2 \\times 10^7\\text{ K}\\)) while its exposed hot photosphere has \\(T_{S,S} \\approx 25{,}000\\text{ K}\\):
    $$ \\frac{T_{S,C}}{T_{S,S}} \\sim \\frac{2 \\times 10^7}{2.5 \\times 10^4} \\sim 800 \\; (\\sim 10^3) $$</li>
    <li><strong>The Sun (G2V Main Sequence):</strong> \\(T_{\\odot,C} \\approx 1.5 \\times 10^7\\text{ K}\\), \\(T_{\\odot,S} \\approx 5{,}800\\text{ K}\\):
    $$ \\frac{T_{\\odot,C}}{T_{\\odot,S}} \\approx \\frac{1.5 \\times 10^7}{5.8 \\times 10^3} \\approx 2{,}600 $$</li>
    <li><strong>Arcturus (K1.5 III Red Giant):</strong> Contracted hot helium-burning/shell-burning core (\\(T_{A,C} \\sim 10^8\\text{ K}\\)) surrounded by an expanded, cool red photosphere (\\(T_{A,S} \\approx 4{,}300\\text{ K}\\)):
    $$ \\frac{T_{A,C}}{T_{A,S}} \\sim \\frac{10^8}{4.3 \\times 10^3} \\approx 23{,}000 $$</li>
</ul>
<p>Therefore: \\(\\frac{T_{S,C}}{T_{S,S}} < \\frac{T_{\\odot,C}}{T_{\\odot,S}} < \\frac{T_{A,C}}{T_{A,S}}\\).</p>
<p><strong>Answer: (d)</strong></p>`
    },
    {
        uniqueId: "q12_usaaao_2021",
        id: "Q12",
        competition: "USAAAO",
        year: 2021,
        round: "First Round",
        module: "T4",
        moduleName: "Stellar Parameters and Spectral Classification",
        difficultyClass: "easy",
        icon: "bolt",
        difficultyText: "1.8 / 10.0",
        title: "Stellar Rotation Period from H-Alpha Rotational Doppler Shift",
        description: `The spectral line \\(\\text{H}\\alpha\\) in the spectrum of a star is recorded as having a displacement of \\(\\Delta\\lambda = 0.043 \\times 10^{-10}\\text{ m}\\). At rest, the spectral line has a wavelength of \\(\\lambda_0 = 6.563 \\times 10^{-7}\\text{ m}\\). Calculate the period of rotation for this star, if it is observed from its equatorial plane. We also know: \\(R_{\\text{star}} = 8 \\times 10^5\\text{ km}\\).<br><br>
(a) 29.59 days <br>
(b) 14.63 days <br>
(c) 21.15 days <br>
(d) 34.39 days`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 20px;">Concept: Measuring equatorial rotational speed from Doppler line-wing displacement and computing \\(P_{\\text{rot}} = 2\\pi R / v_{\\text{eq}}\\).</p>
<img src="assets/img/figures/usaaao_fr/q12_usaaao_2021_sol.svg" alt="USAAAO 2021 Q12 Solution — Stellar Rotational Doppler Shift &amp; Period (29.6 d)" class="user-diagram" onclick="window.openImageModal(this)">
<p><strong>Solution:</strong></p>
<p>Observed from the star's equatorial plane (\\(\\sin i = 1\\)), the equatorial limb velocity corresponding to wavelength displacement \\(\\Delta\\lambda = 4.3 \\times 10^{-12}\\text{ m}\\) is:</p>
<p>$$ v_{\\text{eq}} = c \\frac{\\Delta\\lambda}{\\lambda_0} = (2.9979 \\times 10^8\\text{ m/s}) \\frac{4.3 \\times 10^{-12}\\text{ m}}{6.563 \\times 10^{-7}\\text{ m}} = 1964.2\\text{ m/s} $$</p>
<p>With \\(R_{\\text{star}} = 8 \\times 10^8\\text{ m}\\), the rotational period is:</p>
<p>$$ P = \\frac{2\\pi R_{\\text{star}}}{v_{\\text{eq}}} = \\frac{2\\pi (8 \\times 10^8\\text{ m})}{1964.2\\text{ m/s}} = 2.559 \\times 10^6\\text{ s} = \\frac{2.559 \\times 10^6}{86{,}400}\\text{ days} = 29.62\\text{ days} \\approx 29.59\\text{ days} $$</p>
<p><strong>Answer: (a)</strong></p>`
    },
    {
        uniqueId: "q13_usaaao_2021",
        id: "Q13",
        competition: "USAAAO",
        year: 2021,
        round: "First Round",
        module: "T3",
        moduleName: "Astronomical Instrumentation",
        difficultyClass: "easy",
        icon: "bolt",
        difficultyText: "1.1 / 10.0",
        title: "Focal Length & Magnification of Newton's Reflector",
        description: `The reflector telescope built by Sir Isaac Newton was an \\(f/5\\) telescope and had a primary mirror of diameter 30 mm. He used an eyepiece with a focal length of 5 mm. What is the focal length and magnification obtained by this telescope?<br><br>
(a) 150 mm, \\(30\\times\\) <br>
(b) 300 mm, \\(15\\times\\) <br>
(c) 300 mm, \\(30\\times\\) <br>
(d) 150 mm, \\(15\\times\\)`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 20px;">Concept: Focal ratio \\(f/\\# = F / D\\) and visual angular magnification \\(M = F / f_e\\).</p>
<p><strong>Solution:</strong></p>
<p>From the focal ratio \\(N = F / D = 5\\) and primary mirror diameter \\(D = 30\\text{ mm}\\):</p>
<p>$$ F = N \\cdot D = 5 \\times 30\\text{ mm} = 150\\text{ mm} $$</p>
<p>With eyepiece focal length \\(f_e = 5\\text{ mm}\\), the magnification is:</p>
<p>$$ M = \\frac{F}{f_e} = \\frac{150\\text{ mm}}{5\\text{ mm}} = 30\\times $$</p>
<p><strong>Answer: (a)</strong></p>`
    },
    {
        uniqueId: "q14_usaaao_2021",
        id: "Q14",
        competition: "USAAAO",
        year: 2021,
        round: "First Round",
        module: "O1",
        moduleName: "Blind Map Practice",
        difficultyClass: "easy",
        icon: "bolt",
        difficultyText: "2.0 / 10.0",
        title: "Classifying Three Messier Objects on a Winter Sky Chart",
        description: `Take a look at the following image. Three Messier objects are circled in the image. Select the alternative that correctly matches each object with its type.<br><br>
<img src="assets/img/USAAAO_2021/Q14_USAAAO_2021.jpeg" class="problem-diagram" onclick="window.openImageModal(this)" alt="Wide-field star chart of Taurus, Orion, and Gemini with three circled Messier objects labeled 1, 2, and 3"><br>
(a) 1 - Open cluster; 2 - Open cluster; 3 - Nebula. <br>
(b) 1 - Open cluster; 2 - Nebula; 3 - Galaxy. <br>
(c) 1 - Galaxy; 2 - Nebula; 3 - Globular cluster. <br>
(d) 1 - Open cluster; 2 - Galaxy; 3 - Globular cluster. <br>
(e) 1 - Open cluster; 2 - Nebula; 3 - Open cluster.`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 20px;">Concept: Blind star-field orientation using Orion, Aldebaran/Hyades, Taurus, and Gemini to identify famous winter Messier objects.</p>
<p><strong>Solution:</strong></p>
<p>Orienting via the unmistakable belt of Orion on the upper-right and orange giant Betelgeuse below it, with the V-shaped Hyades and Aldebaran near upper-center:</p>
<ul>
    <li><strong>Object 1 (M45, The Pleiades):</strong> Prominent bright blue star grouping northwest of the Hyades in Taurus—an <strong>Open cluster</strong>.</li>
    <li><strong>Object 2 (M1, The Crab Nebula):</strong> Located right beside the southern horn tip of Taurus (\\(\\zeta\\) Tauri)—a supernova remnant <strong>Nebula</strong>.</li>
    <li><strong>Object 3 (M35, Shoe-Buckle Cluster):</strong> Located near the western foot of Castor (\\(\\eta\\) Geminorum) in Gemini—an <strong>Open cluster</strong>.</li>
</ul>
<p><strong>Answer: (e)</strong></p>`
    },
    {
        uniqueId: "q15_usaaao_2021",
        id: "Q15",
        competition: "USAAAO",
        year: 2021,
        round: "First Round",
        module: "T1",
        moduleName: "Positional Astronomy and Celestial Mechanics",
        difficultyClass: "easy",
        icon: "bolt",
        difficultyText: "1.6 / 10.0",
        title: "Perihelion Speed of a Parabolically Captured Interstellar Comet",
        description: `An interesting phenomenon that happens in the Solar System is the capture of comets from the interstellar medium. Assume that a comet with a mass of \\(7.15 \\times 10^{16}\\text{ kg}\\) is captured by the solar system. The perihelion of this comet's orbit after it is captured is equal to 4.64 AU, and its velocity with respect to the Sun before being captured by the Solar System was very small. Calculate the velocity of the comet at perihelion.<br><br>
(a) 87.1 km/s <br>
(b) 45.9 km/s <br>
(c) 5.67 km/s <br>
(d) 105.4 km/s <br>
(e) 19.6 km/s`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 20px;">Concept: Zero-energy (parabolic) gravitational capture speed \\(v_p = \\sqrt{2GM_\\odot / r_p}\\).</p>
<img src="assets/img/figures/usaaao_fr/q15_usaaao_2021_sol.svg" alt="USAAAO 2021 Q15 Solution — Parabolic Interstellar Comet Capture (v_p = 19.6 km/s)" class="user-diagram" onclick="window.openImageModal(this)">
<p><strong>Solution:</strong></p>
<p>Because the comet starts at infinity (\\(r \\to \\infty\\)) with nearly zero velocity (\\(v_\\infty \\approx 0\\)), its specific mechanical energy is \\(\\mathcal{E} \\approx 0\\) (a parabolic orbit). By conservation of energy at perihelion \\(r_p = 4.64\\text{ AU} = 6.941 \\times 10^{11}\\text{ m}\\):</p>
<p>$$ \\frac{1}{2}v_p^2 - \\frac{G M_\\odot}{r_p} = 0 \\implies v_p = \\sqrt{\\frac{2 G M_\\odot}{r_p}} $$</p>
<p>$$ v_p = \\sqrt{\\frac{2(6.6743 \\times 10^{-11})(1.9885 \\times 10^{30})}{6.941 \\times 10^{11}}} = 19{,}555\\text{ m/s} \\approx 19.6\\text{ km/s} $$</p>
<p><strong>Answer: (e)</strong></p>`
    },
    {
        uniqueId: "q16_usaaao_2021",
        id: "Q16",
        competition: "USAAAO",
        year: 2021,
        round: "First Round",
        module: "T1",
        moduleName: "Positional Astronomy and Celestial Mechanics",
        difficultyClass: "easy",
        icon: "bolt",
        difficultyText: "2.6 / 10.0",
        title: "Converting Chicago Local Sidereal Time to Civil Time",
        description: `On a certain day, when it is \\(0^{\\text{h}}\\) UT, the sidereal time of the Prime Meridian is \\(5^{\\text{h}}\\,56^{\\text{m}}\\,9.4^{\\text{s}}\\). For this day, with start and end based on UT, find the civil time of Chicago, whose longitude and time zone are respectively \\(87.65004722^\\circ\\text{ W}\\) and UT−6, when the sidereal time there is \\(20^{\\text{h}}\\). The difference between solar time and sidereal time SHOULD be accounted for.<br><br>
(a) 14h 1min 32s <br>
(b) 13h 26min 17s <br>
(c) 14h 36min 47s <br>
(d) 14h 0min 43s <br>
(e) 13h 51min 11s`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 20px;">Concept: Relating Local Sidereal Time (LST), Greenwich Mean Sidereal Time (GMST), Universal Time (UT), and civil zone time using the sidereal-to-solar rate factor.</p>
<img src="assets/img/figures/usaaao_fr/q16_usaaao_2021_sol.svg" alt="USAAAO 2021 Q16 Solution — Sidereal Meridian Clock (Chicago LST → Civil Time)" class="user-diagram" onclick="window.openImageModal(this)">
<p><strong>Solution:</strong></p>
<p><strong>Step 1: Convert Chicago LST to Greenwich Sidereal Time (GMST)</strong></p>
<p>Chicago's west longitude in hours is \\(\\lambda_W = \\frac{87.65004722^\\circ}{15^\\circ/\\text{h}} = 5.8433365^{\\text{h}} = 5^{\\text{h}}50^{\\text{m}}36.0^{\\text{s}}\\). Since \\(\\text{GMST} = \\text{LST} + \\lambda_W\\):</p>
<p>$$ \\text{GMST} = (20^{\\text{h}} + 5^{\\text{h}}50^{\\text{m}}36.0^{\\text{s}}) \\bmod 24^{\\text{h}} = 1^{\\text{h}}50^{\\text{m}}36.0^{\\text{s}} $$</p>
<p><strong>Step 2: Elapsed sidereal time since \\(0^{\\text{h}}\\) UT and conversion to UT</strong></p>
<p>Subtracting \\(\\text{GMST}_0 = 5^{\\text{h}}56^{\\text{m}}9.4^{\\text{s}}\\) modulo \\(24^{\\text{h}}\\):</p>
<p>$$ \\Delta s = (1^{\\text{h}}50^{\\text{m}}36.0^{\\text{s}} + 24^{\\text{h}}) - 5^{\\text{h}}56^{\\text{m}}9.4^{\\text{s}} = 19^{\\text{h}}54^{\\text{m}}26.6^{\\text{s}} = 19.90739^{\\text{h}} $$</p>
<p>Converting sidereal duration to solar UT using \\(1\\text{ sidereal day} / 1\\text{ solar day} = 86164 / 86400 = 0.9972685\\):</p>
<p>$$ \\text{UT} = 19.90739^{\\text{h}} \\times 0.9972685 = 19.8530^{\\text{h}} = 19^{\\text{h}}51^{\\text{m}}11^{\\text{s}} $$</p>
<p><strong>Step 3: Apply Chicago's UT−6 time zone</strong></p>
<p>$$ t_{\\text{Chicago}} = 19^{\\text{h}}51^{\\text{m}}11^{\\text{s}} - 6^{\\text{h}} = \\mathbf{13^{\\text{h}}\\,51^{\\text{m}}\\,11^{\\text{s}}} $$</p>
<p><strong>Answer: (e)</strong></p>`
    },
    {
        uniqueId: "q17_usaaao_2021",
        id: "Q17",
        competition: "USAAAO",
        year: 2021,
        round: "First Round",
        module: "T7",
        moduleName: "Stellar Evolution",
        difficultyClass: "theory",
        icon: "brain",
        difficultyText: "THEORY",
        title: "Chronological Threats to Earth During Solar Red Giant Expansion",
        description: `Consider the following horrifying scenario. The Sun has become a Red Giant, and its radius is doubling every 100 years. Rank the following of humanity's concerns in order of immediate importance:<br>
I: Orbital decay due to direct contact between the Earth and Sun<br>
II: As the distance between the Earth and Sun shrinks, the Earth will enter the Sun's Roche limit and start to be ripped apart<br>
III: Orbital decay due to tidal effects on the Sun's outer atmosphere, the same way the Moon loses energy when forming the Earth's tides<br>
IV: Runaway greenhouse effect due to extreme temperatures, leading to the Earth becoming a hot, Venus-like planet with no habitability<br><br>
(a) III, IV, II, I <br>
(b) IV, III, II, I <br>
(c) IV, II, III, I <br>
(d) IV, III, I, II`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 20px;">Concept: Red giant luminosity increase, tidal orbital decay into the stellar envelope, and mass-dependent Roche limit scaling.</p>
<p><strong>Solution:</strong></p>
<ul>
    <li><strong>IV (First):</strong> As the Red Giant Sun expands, its luminosity rises dramatically, immediately triggering ocean evaporation and a runaway greenhouse effect long before Earth's orbit changes.</li>
    <li><strong>III (Second):</strong> As the convective red giant photosphere approaches \\(1\\text{ AU}\\), Earth raises a large tidal bulge on the slowly rotating Sun; because Earth orbits faster than the giant Sun rotates, tidal friction removes orbital angular momentum from Earth and causes orbital inspiral from afar.</li>
    <li><strong>I (Third):</strong> Continued solar expansion and tidal decay bring Earth into direct contact (aerodynamic drag/engulfment) with the Sun's outer atmosphere.</li>
    <li><strong>II (Last / Never reached prior to engulfment):</strong> The fluid Roche limit depends on the Sun's <em>mass</em> and Earth's <em>density</em> (\\(d_R \\approx 2.44 R_\\oplus (M_\\odot / M_\\oplus)^{1/3} \\approx 0.007\\text{ AU} \\approx 1.5\\,R_\\odot\\)), NOT on the Sun's bloated radius! Since the Sun's mass does not increase (and actually decreases via winds), Earth will be engulfed inside the solar envelope long before ever approaching \\(0.007\\text{ AU}\\).</li>
</ul>
<p><em>Official Dual-Key Note:</em> In the official 2021 solutions, USAAAO noted that the wording in III (“the same way the Moon loses energy...”) was physically inverted (Earth loses rotational energy to the receding Moon), and therefore accepted both <strong>(d)</strong> (intended physics order) and <strong>(c)</strong>.</p>
<p><strong>Answer: (d)</strong> <em>(Official exam accepted both (d) and (c) due to the Moon tidal wording note in statement III)</em></p>`
    },
    {
        uniqueId: "q18_usaaao_2021",
        id: "Q18",
        competition: "USAAAO",
        year: 2021,
        round: "First Round",
        module: "T9",
        moduleName: "Planetary Systems and Formation",
        difficultyClass: "easy",
        icon: "bolt",
        difficultyText: "1.7 / 10.0",
        title: "Predicting a Future TESS Transit Epoch & Uncertainty",
        description: `TESS Object of Interest (TOI) 402.01 has an orbital period of \\(4.756 \\pm 0.000023\\) (days) and was last observed to transit on \\(2139.1 \\pm 0.0027008\\) (in TESS Julian days, i.e. \\(\\text{BJD} - 2457000\\)). For follow-up observation, we would like to predict the next transit — this would be the 23rd transit since the last observation. In TESS Julian days, when will the next transit occur?<br><br>
(a) \\(2243.732 \\pm 0.0027238\\text{ TESS JD}\\) <br>
(b) \\(2248.488 \\pm 0.000529\\text{ TESS JD}\\) <br>
(c) \\(2248.488 \\pm 0.0027238\\text{ TESS JD}\\) <br>
(d) \\(2248.488 \\pm 0.0032298\\text{ TESS JD}\\)`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 20px;">Concept: Linear transit ephemeris propagation \\(T_N = T_0 + N P\\) and conservative (worst-case linear) error bound propagation.</p>
<img src="assets/img/figures/usaaao_fr/q18_usaaao_2021_sol.svg" alt="USAAAO 2021 Q18 Solution — TESS Transit Ephemeris &amp; Linear Error Growth (N = 23)" class="user-diagram" onclick="window.openImageModal(this)">
<p><strong>Solution:</strong></p>
<p>For \\(N = 23\\) orbital cycles after \\(T_0 = 2139.1\\text{ TESS JD}\\):</p>
<p>$$ T_{23} = T_0 + 23 P = 2139.1 + 23(4.756) = 2139.1 + 109.388 = 2248.488\\text{ TESS JD} $$</p>
<p>Propagating the maximum (linear) uncertainty bound \\(\\Delta T_{23} = \\Delta T_0 + N\\Delta P\\):</p>
<p>$$ \\Delta T_{23} = 0.0027008 + 23(0.000023) = 0.0027008 + 0.0005290 = 0.0032298\\text{ days} $$</p>
<p><em>(Note: Quadrature addition for independent Gaussian errors gives \\(\\sqrt{0.0027008^2 + 0.000529^2} = 0.002752\\), which is not listed; choice (d) uses the exact linear upper bound \\(0.0032298\\).)</em></p>
<p><strong>Answer: (d)</strong></p>`
    },
    {
        uniqueId: "q19_usaaao_2021",
        id: "Q19",
        competition: "USAAAO",
        year: 2021,
        round: "First Round",
        module: "T9",
        moduleName: "Planetary Systems and Formation",
        difficultyClass: "easy",
        icon: "bolt",
        difficultyText: "2.1 / 10.0",
        title: "Order-of-Magnitude Central Pressure of Jupiter",
        description: `Jupiter has a mass of \\(1.90 \\times 10^{27}\\text{ kg}\\) and a radius of \\(7.15 \\times 10^7\\text{ m}\\). To the closest order of magnitude, estimate the pressure at the center of Jupiter, in Megabars.<br><br>
(a) 0.1 <br>
(b) 1 <br>
(c) 10 <br>
(d) 100`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 20px;">Concept: Hydrostatic equilibrium estimate of planetary central pressure \\(P_c \\approx \\frac{3GM^2}{8\\pi R^4}\\).</p>
<p><strong>Solution:</strong></p>
<p>For a uniform-density self-gravitating sphere, integrating hydrostatic equilibrium yields:</p>
<p>$$ P_c = \\frac{3 G M^2}{8\\pi R^4} = \\frac{3(6.6743 \\times 10^{-11})(1.90 \\times 10^{27})^2}{8\\pi (7.15 \\times 10^7)^4} = \\frac{7.228 \\times 10^{44}}{6.570 \\times 10^{32}} \\approx 1.10 \\times 10^{12}\\text{ Pa} $$</p>
<p>Converting Pascals to Megabars (\\(1\\text{ Mbar} = 10^6\\text{ bar} = 10^{11}\\text{ Pa}\\)):</p>
<p>$$ P_c \\approx 11\\text{ Mbar} \\sim \\mathbf{10\\text{ Mbar}} $$</p>
<p><strong>Answer: (c)</strong></p>`
    },
    {
        uniqueId: "q20_usaaao_2021",
        id: "Q20",
        competition: "USAAAO",
        year: 2021,
        round: "First Round",
        module: "T5",
        moduleName: "Stellar Structure and Atmospheres",
        difficultyClass: "theory",
        icon: "brain",
        difficultyText: "THEORY",
        title: "Identifying the False Statement in Stellar Astrophysics",
        description: `Which of the following statements is wrong?<br><br>
(a) It is believed that elements with atomic number greater than that of iron are formed mostly by the explosion of supernovas (and compact mergers). <br>
(b) What holds a star together is the hydrostatic equilibrium between pressure and gravity. <br>
(c) The granulations of the Sun happen on its corona. <br>
(d) Protostars are actually not stars because their main source of heat is not fusion. <br>
(e) The earlier type the main-sequence star, the more massive it is.`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 20px;">Concept: Solar atmospheric layers (photosphere vs. chromosphere vs. corona) and convective granulation.</p>
<p><strong>Solution:</strong></p>
<p>Solar <strong>granulation</strong> consists of ~1000 km convective cells marking the top of the Sun's outer convective zone—occurring directly on the solar <strong>photosphere</strong>, NOT in the tenuous, magnetically dominated outer <em>corona</em>. All other statements (a, b, d, e) are standard textbook astrophysics facts (note that heavy elements beyond iron form via r-/s-process neutron capture in core-collapse supernovae, kilonovae, and AGB stars).</p>
<p><strong>Answer: (c)</strong></p>`
    },
    {
        uniqueId: "q21_usaaao_2021",
        id: "Q21",
        competition: "USAAAO",
        year: 2021,
        round: "First Round",
        module: "T1",
        moduleName: "Positional Astronomy and Celestial Mechanics",
        difficultyClass: "easy",
        icon: "bolt",
        difficultyText: "3.2 / 10.0",
        title: "Horizontal Sundial Shadow Area at Vernal Equinox",
        description: `Consider a horizontal sundial where the triangular gnomon rises at an angle equal to the sundial site's latitude, \\(\\phi = 38^\\circ\\). If the area of the triangular gnomon is \\(2\\text{ m}^2\\), what would be the area of the shadow in \\(\\text{m}^2\\) three hours after noon on the first day of spring (vernal equinox)?<br><br>
<img src="assets/img/USAAAO_2021/Q21_USAAAO_2021.jpeg" class="problem-diagram" onclick="window.openImageModal(this)" alt="Horizontal sundial diagram showing a right-triangular gnomon pointing toward the Pole Star and its shadow cast on the dial face"><br>
(a) 3.0 <br>
(b) 3.5 <br>
(c) 2.5 <br>
(d) 1.5 <br>
(e) 4.0`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 20px;">Concept: 3D oblique projection of a vertical meridian-plane right triangle onto a horizontal plane using solar altitude and azimuth.</p>
<img src="assets/img/figures/usaaao_fr/q21_usaaao_2021_sol.svg" alt="USAAAO 2021 Q21 Solution — Horizontal Sundial Oblique Shadow Projection (2.54 m²)" class="user-diagram" onclick="window.openImageModal(this)">
<p><strong>Solution:</strong></p>
<p>Let the right-triangular gnomon sit vertically in the north–south meridian plane with horizontal base \\(L\\) and vertical height \\(H\\), so its area is \\(A_g = \\frac{1}{2} L H = 2\\text{ m}^2\\).</p>
<p>When the Sun is at altitude \\(a_\\odot\\) and azimuth \\(A_\\odot\\) (measured from the meridian), the vertical edge of height \\(H\\) casts a shadow on the horizontal ground of length \\(H\\cot a_\\odot\\) directed at angle \\(A_\\odot\\) to the meridian. Thus the perpendicular (east–west) distance of the shadow tip from the gnomon's north–south base line is \\(x_{\\perp} = H\\cot a_\\odot \\sin A_\\odot\\), giving shadow triangle area:</p>
<p>$$ A_{\\text{shadow}} = \\frac{1}{2} L \\, x_{\\perp} = \\left(\\frac{1}{2} L H\\right) \\cot a_\\odot \\sin A_\\odot = A_g \\frac{\\cos a_\\odot \\sin A_\\odot}{\\sin a_\\odot} $$</p>
<p>On the vernal equinox (\\(\\delta_\\odot = 0^\\circ\\)) at 3 hours past noon (Hour Angle \\(H_\\odot = 3^{\\text{h}} = 45^\\circ\\)), the spherical coordinate transformations simplify to:</p>
<p>$$ \\sin a_\\odot = \\cos\\phi \\cos H_\\odot, \\qquad \\cos a_\\odot \\sin A_\\odot = \\sin H_\\odot $$</p>
<p>Substituting both identities directly into \\(A_{\\text{shadow}}\\):</p>
<p>$$ A_{\\text{shadow}} = A_g \\frac{\\sin H_\\odot}{\\cos\\phi \\cos H_\\odot} = \\frac{A_g \\tan H_\\odot}{\\cos\\phi} = \\frac{(2\\text{ m}^2)\\tan(45^\\circ)}{\\cos(38^\\circ)} = \\frac{2}{0.7880} = 2.54\\text{ m}^2 \\approx 2.5\\text{ m}^2 $$</p>
<p><strong>Answer: (c)</strong></p>`
    },
    {
        uniqueId: "q22_usaaao_2021",
        id: "Q22",
        competition: "USAAAO",
        year: 2021,
        round: "First Round",
        module: "T4",
        moduleName: "Stellar Parameters and Spectral Classification",
        difficultyClass: "easy",
        icon: "bolt",
        difficultyText: "1.7 / 10.0",
        title: "Flux Contribution of the Eclipsed Star in an Eclipsing Binary",
        description: `Consider an eclipsing binary star system observed (in some fixed band) to have a combined apparent magnitude of 5.67. During the secondary transit, the second star is totally eclipsed by the first star, and the apparent magnitude dims to 6.28. What percent of the combined flux is produced by the second star?<br><br>
(a) 10.8% <br>
(b) 43.0% <br>
(c) 57.0% <br>
(d) 89.2%`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 20px;">Concept: Converting eclipse depth in magnitudes directly into fractional component fluxes via Pogson's equation.</p>
<img src="assets/img/figures/usaaao_fr/q22_usaaao_2021_sol.svg" alt="USAAAO 2021 Q22 Solution — Total Secondary Eclipse Magnitude Drop &amp; Flux Share (43.0%)" class="user-diagram" onclick="window.openImageModal(this)">
<p><strong>Solution:</strong></p>
<p>When the second star is totally eclipsed, only the first star's flux \\(F_1\\) is received (\\(m_1 = 6.28\\)), whereas out of eclipse we receive \\(F_{\\text{tot}} = F_1 + F_2\\) (\\(m_{\\text{tot}} = 5.67\\)). Thus:</p>
<p>$$ \\frac{F_1}{F_{\\text{tot}}} = 10^{-0.4(m_1 - m_{\\text{tot}})} = 10^{-0.4(6.28 - 5.67)} = 10^{-0.244} = 0.5702 \\; (57.0\\%) $$</p>
<p>Therefore, the fraction of combined flux contributed by the second star is:</p>
<p>$$ \\frac{F_2}{F_{\\text{tot}}} = 1 - \\frac{F_1}{F_{\\text{tot}}} = 1 - 0.5702 = 0.4298 \\approx 43.0\\% $$</p>
<p><strong>Answer: (b)</strong></p>`
    },
    {
        uniqueId: "q23_usaaao_2021",
        id: "Q23",
        competition: "USAAAO",
        year: 2021,
        round: "First Round",
        module: "T6",
        moduleName: "Interstellar Medium and Star Formation",
        difficultyClass: "easy",
        icon: "bolt",
        difficultyText: "2.2 / 10.0",
        title: "Distance to a Solar-Type Star with Linear Extinction",
        description: `An astronomer observes that a Solar type star has an apparent \\(V\\) magnitude of 6.73 when seen from the Earth. Assuming that the average interstellar extinction in \\(V\\) is \\(1.00\\text{ mag/kpc}\\), determine the distance between this star and the Solar system.<br><br>
(a) 11.5 pc <br>
(b) 49.5 pc <br>
(c) 34.2 pc <br>
(d) 23.7 pc <br>
(e) 18.9 pc`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 20px;">Concept: Solving the transcendental distance modulus equation with linear extinction \\(A_V = a_V d\\) via iteration.</p>
<img src="assets/img/figures/usaaao_fr/q23_usaaao_2021_sol.svg" alt="USAAAO 2021 Q23 Solution — Extinction-Corrected Distance Modulus (23.7 pc)" class="user-diagram" onclick="window.openImageModal(this)">
<p><strong>Solution:</strong></p>
<p>A solar-type star has absolute visual magnitude \\(M_V = M_{V,\\odot} = 4.83\\). The extinction-corrected distance modulus is:</p>
<p>$$ m_V - M_V = 5\\log_{10}\\left(\\frac{d}{10\\text{ pc}}\\right) + a_V d \\implies 6.73 - 4.83 = 1.90 = 5\\log_{10}\\left(\\frac{d}{10}\\right) + \\frac{d}{1000} $$</p>
<p>First ignoring the small extinction term gives a zero-order estimate:</p>
<p>$$ d_0 = 10 \\times 10^{1.90 / 5} = 10 \\times 10^{0.38} = 23.99\\text{ pc} $$</p>
<p>Evaluating the extinction at \\(d_0 \\approx 24\\text{ pc}\\): \\(A_V = 0.024\\text{ mag}\\). Iterating once:</p>
<p>$$ d_1 = 10 \\times 10^{(1.90 - 0.024) / 5} = 10 \\times 10^{0.3752} = 23.72\\text{ pc} \\approx 23.7\\text{ pc} $$</p>
<p><strong>Answer: (d)</strong></p>`
    },
    {
        uniqueId: "q24_usaaao_2021",
        id: "Q24",
        competition: "USAAAO",
        year: 2021,
        round: "First Round",
        module: "T2",
        moduleName: "Radiation Physics and Relativity Fundamentals",
        difficultyClass: "theory",
        icon: "brain",
        difficultyText: "THEORY",
        title: "Comparing Integrated Surface Radiance of the Sun and Sirius",
        description: `The temperature of the Sun is 5000 K while that of Sirius is 10000 K. Which star has a higher integrated radiance, i.e., net energy emitted per unit time per unit area?<br><br>
(a) Sun <br>
(b) Sirius <br>
(c) Depends on value of the respective radii <br>
(d) The integrated radiance is equal.`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 20px;">Concept: Surface emergent blackbody flux (Stefan–Boltzmann Law \\(F = \\sigma T^4\\)) depends solely on temperature, not stellar radius.</p>
<p><strong>Solution:</strong></p>
<p>By the Stefan–Boltzmann Law, the integrated radiant flux (energy emitted per unit time per unit surface area) of a blackbody depends <em>only</em> on its effective temperature \\(T\\) and is completely independent of its radius:</p>
<p>$$ F = \\sigma T^4 $$</p>
<p>Since Sirius (\\(10{,}000\\text{ K}\\)) is twice as hot as the Sun (\\(5{,}000\\text{ K}\\)), Sirius radiates \\(2^4 = 16\\) times more energy per unit area per unit time than the Sun.</p>
<p><strong>Answer: (b)</strong></p>`
    },
    {
        uniqueId: "q25_usaaao_2021",
        id: "Q25",
        competition: "USAAAO",
        year: 2021,
        round: "First Round",
        module: "T1",
        moduleName: "Positional Astronomy and Celestial Mechanics",
        difficultyClass: "easy",
        icon: "bolt",
        difficultyText: "1.4 / 10.0",
        title: "Momentum Conservation in an Atmospheric Gravity Assist",
        description: `Suppose a spaceship is attempting a slingshot maneuver on a gas giant with mass 100 times that of the spaceship. Because the spaceship somewhat entered the planet's atmosphere, kinetic energy was not conserved—only momentum. What is the ratio of the spaceship's change in velocity to the planet's change in velocity, \\(\\frac{\\Delta v_s}{\\Delta v_p}\\)?<br><br>
(a) 10 <br>
(b) 100 <br>
(c) \\(-10\\) <br>
(d) \\(-100\\)`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 20px;">Concept: Conservation of linear momentum in an isolated two-body encounter regardless of inelastic dissipation.</p>
<p><strong>Solution:</strong></p>
<p>Even with atmospheric drag dissipating kinetic energy into heat, total linear momentum of the isolated planet–spaceship system is strictly conserved:</p>
<p>$$ m_s \\Delta \\vec{v}_s + m_p \\Delta \\vec{v}_p = 0 \\implies \\frac{\\Delta v_s}{\\Delta v_p} = -\\frac{m_p}{m_s} = -100 $$</p>
<p>The minus sign reflects that the velocity changes are in opposite directions.</p>
<p><strong>Answer: (d)</strong></p>`
    },
    {
        uniqueId: "q26_usaaao_2021",
        id: "Q26",
        competition: "USAAAO",
        year: 2021,
        round: "First Round",
        module: "T12",
        moduleName: "Cosmology and the Structure of the Universe",
        difficultyClass: "easy",
        icon: "bolt",
        difficultyText: "1.9 / 10.0",
        title: "Cosmic Critical Density in Basketballs per Cubic Meter",
        description: `Let's imagine that our Universe would be filled with basketballs, each having a mass of \\(m_b = 0.62\\text{ kg}\\). What would be the necessary number density (\\(n_b\\)) of basketballs in the Universe such that the mass density of the basketballs would equal the current critical density of our Universe? (Use \\(H_0 = 70\\text{ km s}^{-1}\\text{ Mpc}^{-1}\\).)<br><br>
(a) \\(1.5 \\times 10^{-26}\\text{ balls/m}^3\\) <br>
(b) \\(1.7 \\times 10^{26}\\text{ balls/m}^3\\) <br>
(c) \\(1.5 \\times 10^{-27}\\text{ balls/m}^3\\) <br>
(d) \\(1.7 \\times 10^{27}\\text{ balls/m}^3\\)`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 20px;">Concept: Friedmann critical density \\(\\rho_c = \\frac{3H_0^2}{8\\pi G}\\) of a spatially flat universe.</p>
<p><strong>Solution:</strong></p>
<p>Convert the Hubble constant \\(H_0 = 70\\text{ km s}^{-1}\\text{ Mpc}^{-1}\\) to SI units:</p>
<p>$$ H_0 = \\frac{70 \\times 10^3\\text{ m/s}}{3.0857 \\times 10^{22}\\text{ m}} = 2.2685 \\times 10^{-18}\\text{ s}^{-1} $$</p>
<p>Compute the critical density:</p>
<p>$$ \\rho_c = \\frac{3 H_0^2}{8\\pi G} = \\frac{3(2.2685 \\times 10^{-18}\\text{ s}^{-1})^2}{8\\pi(6.6743 \\times 10^{-11}\\text{ m}^3\\text{kg}^{-1}\\text{s}^{-2})} = 9.204 \\times 10^{-27}\\text{ kg/m}^3 $$</p>
<p>Dividing by the mass of one basketball (\\(m_b = 0.62\\text{ kg}\\)):</p>
<p>$$ n_b = \\frac{\\rho_c}{m_b} = \\frac{9.204 \\times 10^{-27}}{0.62} = 1.48 \\times 10^{-26}\\text{ balls/m}^3 \\approx 1.5 \\times 10^{-26}\\text{ balls/m}^3 $$</p>
<p><strong>Answer: (a)</strong></p>`
    },
    {
        uniqueId: "q27_usaaao_2021",
        id: "Q27",
        competition: "USAAAO",
        year: 2021,
        round: "First Round",
        module: "T8",
        moduleName: "Stellar Remnants and General Relativity",
        difficultyClass: "easy",
        icon: "bolt",
        difficultyText: "2.0 / 10.0",
        title: "Energy Radiated Across a Keplerian Accretion Disk (Voided / Canceled)",
        description: `<em>[CANCELED ON OFFICIAL EXAM — Choice (d) was misprinted as \\(\\frac{2}{3}\\frac{GMm}{R}\\) on test day]</em><br>
When binary systems are really close together, they can execute an accretion process, in which one star (called the primary star) “eats” the mass of the other (called the secondary star), whose mass spirals down into the primary star, creating an accretion disk! For an accretion disk with the outer edge \\(3R\\) from the center of the primary star (radius \\(R\\) and mass \\(M\\)), calculate the energy lost by a test mass (mass \\(m\\)) where it touches the primary star from where it first enters the accretion disk. Consider the orbits to be Keplerian.<br><br>
(a) \\(\\frac{GMm}{R}\\) <br>
(b) \\(\\frac{1}{2}\\frac{GMm}{R}\\) <br>
(c) \\(\\frac{5}{2}\\frac{GMm}{R}\\) <br>
(d) \\(\\frac{2}{3}\\frac{GMm}{R}\\) <em>[corrected to \\(\\frac{1}{3}\\frac{GMm}{R}\\) in solutions]</em> <br>
(e) \\(\\frac{3}{4}\\frac{GMm}{R}\\)`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 20px;">Concept: Specific orbital mechanical energy of circular Keplerian orbits in an accretion disk (\\(E(r) = -GMm/(2r)\\)).</p>
<img src="assets/img/figures/usaaao_fr/q27_usaaao_2021_sol.svg" alt="USAAAO 2021 Q27 Solution — Accretion Disk Energy Radiated From 3R to R (Canceled)" class="user-diagram" onclick="window.openImageModal(this)">
<p><strong>Solution:</strong></p>
<p>The total mechanical energy (kinetic plus gravitational potential) of a test mass \\(m\\) in a circular Keplerian orbit of radius \\(r\\) is \\(E(r) = -\\frac{GMm}{2r}\\):</p>
<ul>
    <li>At the outer disk edge (\\(r_0 = 3R\\)): \\(E_0 = -\\frac{GMm}{6R}\\)</li>
    <li>At the inner boundary touching the star (\\(r_f = R\\)): \\(E_f = -\\frac{GMm}{2R}\\)</li>
</ul>
<p>Therefore, the total energy radiated away as the parcel spirals inward from \\(3R\\) to \\(R\\) is:</p>
<p>$$ \\Delta E_{\\text{lost}} = E_0 - E_f = \\left(-\\frac{GMm}{6R}\\right) - \\left(-\\frac{GMm}{2R}\\right) = \\left(\\frac{1}{2} - \\frac{1}{6}\\right)\\frac{GMm}{R} = \\frac{1}{3}\\frac{GMm}{R} $$</p>
<p><strong>Why Question 27 was canceled:</strong> On test day, choice (d) was misprinted as \\(\\frac{2}{3}\\frac{GMm}{R}\\) (the gravitational potential energy change alone, omitting the kinetic energy factor of \\(\\frac{1}{2}\\)) instead of \\(\\frac{1}{3}\\frac{GMm}{R}\\), so USAAAO canceled Question 27 in grading.</p>
<p><strong>Answer: VOIDED / CANCELED — Exact analytical result is \\(\\frac{1}{3}\\frac{GMm}{R}\\)</strong></p>`
    },
    {
        uniqueId: "q28_usaaao_2021",
        id: "Q28",
        competition: "USAAAO",
        year: 2021,
        round: "First Round",
        module: "T5",
        moduleName: "Stellar Structure and Atmospheres",
        difficultyClass: "easy",
        icon: "bolt",
        difficultyText: "2.1 / 10.0",
        title: "Effective Temperature of a Solar-Sized Sphere with Human Power Density",
        description: `An often-repeated fun fact is that humans produce more power per unit volume than stars. If the sun were the same size, but it produced the same amount of power per unit volume as a human, what would its surface temperature be? Assume the “average human” produces 100 watts of power and has a volume of 66,400 cubic centimeters.<br><br>
(a) 3500 K <br>
(b) 10000 K <br>
(c) 25000 K <br>
(d) 40000 K <br>
(e) 50000 K`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 20px;">Concept: Equating volumetric metabolic power generation \\(q = P/V\\) over a solar volume to Stefan–Boltzmann surface emission.</p>
<p><strong>Solution:</strong></p>
<p>The human volumetric power density is:</p>
<p>$$ q = \\frac{P}{V} = \\frac{100\\text{ W}}{66{,}400 \\times 10^{-6}\\text{ m}^3} = 1506.0\\text{ W/m}^3 $$</p>
<p>In thermal equilibrium, the total power generated inside a sphere of radius \\(R_\\odot = 6.957 \\times 10^8\\text{ m}\\) equals its Stefan–Boltzmann surface luminosity:</p>
<p>$$ q \\left(\\frac{4}{3}\\pi R_\\odot^3\\right) = 4\\pi R_\\odot^2 \\sigma T^4 \\implies T = \\left(\\frac{q R_\\odot}{3\\sigma}\\right)^{1/4} $$</p>
<p>Substituting the numerical values:</p>
<p>$$ T = \\left(\\frac{(1506.0\\text{ W/m}^3)(6.957 \\times 10^8\\text{ m})}{3(5.6704 \\times 10^{-8}\\text{ W m}^{-2}\\text{K}^{-4})}\\right)^{1/4} = (6.159 \\times 10^{18})^{1/4} = 49{,}817\\text{ K} \\approx 50{,}000\\text{ K} $$</p>
<p><strong>Answer: (e)</strong></p>`
    },
    {
        uniqueId: "q29_usaaao_2021",
        id: "Q29",
        competition: "USAAAO",
        year: 2021,
        round: "First Round",
        module: "T12",
        moduleName: "Cosmology and the Structure of the Universe",
        difficultyClass: "easy",
        icon: "bolt",
        difficultyText: "1.1 / 10.0",
        title: "Temperature of the Universe at Recombination (z = 1100)",
        description: `Given that the redshift of the cosmic microwave background (CMB) is 1100, what was the temperature of the Universe when photons decoupled from matter and neutral hydrogen started to form? The present temperature of the CMB is 2.73 K.<br><br>
(a) 10000 K <br>
(b) 30000 K <br>
(c) 3000 K <br>
(d) 1000 K <br>
(e) 300 K`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 20px;">Concept: Adiabatic blackbody cooling of CMB radiation with cosmic expansion \\(T(z) = T_0(1+z)\\).</p>
<p><strong>Solution:</strong></p>
<p>Since photon wavelengths stretch by \\((1 + z)\\), the CMB blackbody temperature scales identically:</p>
<p>$$ T_{\\text{rec}} = T_0 (1 + z) = (2.73\\text{ K})(1 + 1100) = 3006\\text{ K} \\approx 3000\\text{ K} $$</p>
<p><strong>Answer: (c)</strong></p>`
    },
    {
        uniqueId: "q30_usaaao_2021",
        id: "Q30",
        competition: "USAAAO",
        year: 2021,
        round: "First Round",
        module: "T3",
        moduleName: "Astronomical Instrumentation",
        difficultyClass: "easy",
        icon: "bolt",
        difficultyText: "2.9 / 10.0",
        title: "Space-VLBI Baseline to Resolve the Sculptor Galaxy SMBH",
        description: `Where and when should we place a radio telescope such that, when combined with a radio telescope on Earth, the system could “see” the supermassive black hole in Sculptor's Galaxy (NGC 253)? Sculptor's Galaxy's supermassive black hole's mass is estimated to be around \\(5 \\times 10^6\\,M_\\odot\\), and its distance is estimated to be around \\(3.5\\text{ Mpc}\\). Out of the options below, pick the one closest to the estimate you obtain, rounding up. Consider the energy of a radio wave to be around \\(10^{-5}\\text{ eV}\\). Use the formula \\(\\theta = \\frac{\\lambda}{D}\\) to estimate the angular resolution.<br><br>
(a) On the Moon when it is at its apogee. <br>
(b) On Mars when it is in conjunction. <br>
(c) On Venus when it is in its greatest elongation. <br>
(d) On one of Jupiter's moons when it is in opposition. <br>
(e) Somewhere in the farthest points of the Oort cloud when Earth is at its perihelion.`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 20px;">Concept: Combining Schwarzschild diameter, photon energy–wavelength relation, and interferometric baseline resolution \\(D = \\lambda / \\theta\\).</p>
<img src="assets/img/figures/usaaao_fr/q30_usaaao_2021_sol.svg" alt="USAAAO 2021 Q30 Solution — Space-VLBI Baseline Map (D = 3.03 AU → Jupiter Opposition 4.2 AU)" class="user-diagram" onclick="window.openImageModal(this)">
<p><strong>Solution:</strong></p>
<p><strong>Step 1: Angular diameter of the NGC 253 supermassive black hole</strong></p>
<p>For \\(M = 5 \\times 10^6\\,M_\\odot\\), the Schwarzschild diameter is:</p>
<p>$$ 2 R_s = \\frac{4 G M}{c^2} = \\frac{4(6.6743 \\times 10^{-11})(5 \\times 10^6 \\times 1.9885 \\times 10^{30})}{(2.9979 \\times 10^8)^2} = 2.953 \\times 10^{10}\\text{ m} $$</p>
<p>At distance \\(d = 3.5\\text{ Mpc} = 3.5 \\times 10^6 \\times 3.0857 \\times 10^{16}\\text{ m} = 1.080 \\times 10^{23}\\text{ m}\\), the angular diameter is:</p>
<p>$$ \\theta = \\frac{2 R_s}{d} = \\frac{2.953 \\times 10^{10}}{1.080 \\times 10^{23}} = 2.734 \\times 10^{-13}\\text{ rad} $$</p>
<p><strong>Step 2: Radio wavelength from photon energy and required baseline</strong></p>
<p>For \\(E = 10^{-5}\\text{ eV} = 1.6022 \\times 10^{-24}\\text{ J}\\):</p>
<p>$$ \\lambda = \\frac{hc}{E} = \\frac{(6.6261 \\times 10^{-34})(2.9979 \\times 10^8)}{1.6022 \\times 10^{-24}} = 0.1240\\text{ m} $$</p>
<p>Applying \\(\\theta = \\lambda / D\\):</p>
<p>$$ D = \\frac{\\lambda}{\\theta} = \\frac{0.1240\\text{ m}}{2.734 \\times 10^{-13}\\text{ rad}} = 4.535 \\times 10^{11}\\text{ m} = \\frac{4.535 \\times 10^{11}}{1.496 \\times 10^{11}}\\text{ AU} \\approx 3.03\\text{ AU} $$</p>
<p><strong>Step 3: Compare with Solar System baselines (rounding up)</strong></p>
<ul>
    <li>Moon at apogee: \\(0.0027\\text{ AU}\\) (far too small)</li>
    <li>Venus at greatest elongation: \\(\\sqrt{1^2 - 0.72^2} \\approx 0.69\\text{ AU}\\) (too small)</li>
    <li>Mars at superior conjunction: \\(1.0 + 1.52 = 2.52\\text{ AU}\\) (slightly too small, and the Sun blocks the line of sight/link)</li>
    <li><strong>Jupiter's moon at opposition:</strong> \\(5.2 - 1.0 = \\mathbf{4.2\\text{ AU}}\\) (closest baseline rounding up above \\(3.03\\text{ AU}\\)!)</li>
    <li>Outer Oort cloud: \\(\\sim 10^4\\text{--}10^5\\text{ AU}\\) (orders of magnitude larger)</li>
</ul>
<p><strong>Answer: (d)</strong></p>`
    }
];