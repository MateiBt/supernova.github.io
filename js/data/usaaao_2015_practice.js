// js/data/usaaao_2015_practice.js
export const usaaao_2015_practice = [
    {
        uniqueId: "q1_usaaao_2015_practice",
        id: "Q1",
        competition: "USAAAO Practice",
        year: 2015,
        round: "Practice Round",
        module: "T12",
        moduleName: "Cosmology and the Structure of the Universe",
        difficultyClass: "theory",
        icon: "brain",
        difficultyText: "THEORY",
        title: "Cosmological Redshift of Distant Galaxies",
        description: `Light from distant galaxies appears to be:<br><br>
(a) Shifted to longer wavelengths <br>
(b) Shifted to shorter wavelengths <br>
(c) Increased in energy <br>
(d) Increased in intensity <br>
(e) Completely polarized`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 20px;">Concept: Cosmological expansion of space (Hubble–Lemaître Law) stretches the wavelength of propagating photons.</p>
<p><strong>Solution:</strong></p>
<p>Because the universe is expanding, the cosmic scale factor \\(a(t)\\) grows between the time of emission \\(t_e\\) and observation \\(t_0\\). Photon wavelengths stretch proportionally to the scale factor:</p>
<p>$$ \\frac{\\lambda_{\\text{obs}}}{\\lambda_{\\text{emit}}} = 1 + z = \\frac{a(t_0)}{a(t_e)} > 1 $$</p>
<p>Consequently, light from distant galaxies is redshifted—shifted to <strong>longer wavelengths</strong> (and correspondingly lower photon energies \\(E = hc/\\lambda\\)).</p>
<p><strong>Answer: (a)</strong></p>`
    },
    {
        uniqueId: "q2_usaaao_2015_practice",
        id: "Q2",
        competition: "USAAAO Practice",
        year: 2015,
        round: "Practice Round",
        module: "T4",
        moduleName: "Stellar Parameters and Spectral Classification",
        difficultyClass: "theory",
        icon: "brain",
        difficultyText: "THEORY",
        title: "Classifying a Massive Evolved Star",
        description: `Given a star of 70 solar masses and 20 solar radii, what type of star is this?<br><br>
(a) Main Sequence <br>
(b) Giant <br>
(c) Dwarf <br>
(d) Neutron Star <br>
(e) Supergiant`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 20px;">Concept: Mass–radius regimes across the Hertzsprung–Russell diagram and stellar luminosity classes.</p>
<p><strong>Solution:</strong></p>
<ul>
    <li><strong>Dwarfs / White Dwarfs (c):</strong> White dwarfs are bounded by the Chandrasekhar limit (\\(M \\le 1.44\\,M_\\odot\\), \\(R \\sim 0.01\\,R_\\odot\\)), and red/brown dwarfs have \\(M < 0.6\\,M_\\odot\\).</li>
    <li><strong>Neutron Stars (d):</strong> Bounded by the Tolman–Oppenheimer–Volkoff limit (\\(M \\lesssim 2\\text{--}3\\,M_\\odot\\)) with radii of only \\(\\sim 10\\text{ km}\\).</li>
    <li><strong>Main Sequence (a) vs. Giant (b) vs. Supergiant (e):</strong> A \\(70\\,M_\\odot\\) star sits near the extreme upper mass limit of stellar physics with luminosity \\(L \\sim 10^6\\,L_\\odot\\). Even on the zero-age main sequence an O-type star of \\(70\\,M_\\odot\\) has \\(R \\approx 12\\text{--}14\\,R_\\odot\\), and expanding to \\(20\\,R_\\odot\\) places it squarely in the luminous blue <strong>supergiant</strong> class (luminosity class I), whereas normal giants (class III) have much lower masses (\\(\\sim 1\\text{--}10\\,M_\\odot\\)).</li>
</ul>
<p><strong>Answer: (e)</strong></p>`
    },
    {
        uniqueId: "q3_usaaao_2015_practice",
        id: "Q3",
        competition: "USAAAO Practice",
        year: 2015,
        round: "Practice Round",
        module: "T5",
        moduleName: "Stellar Structure and Atmospheres",
        difficultyClass: "theory",
        icon: "brain",
        difficultyText: "THEORY",
        title: "Internal Structure of the Sun",
        description: `The Sun has three major zones in its interior. What are these three zones, listed from center of the Sun outward?<br><br>
(a) Core, Mantle, Crust <br>
(b) Core, Convective Zone, Radiative Zone <br>
(c) Core, Radiative Zone, Convective Zone <br>
(d) Convective Zone, Radiative Zone, Chromosphere <br>
(e) Radiative Zone, Convective Zone, Core`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 20px;">Concept: Energy generation and transport zones inside a solar-mass (\\(1\\,M_\\odot\\)) star.</p>
<img src="assets/img/figures/usaaao_fr/q3_usaaao_2015_practice_sol.svg" alt="USAAAO 2015 Practice Q3 Solution — Internal Structure of the Sun" class="user-diagram" onclick="window.openImageModal(this)">
<p><strong>Solution:</strong></p>
<p>Moving radially outward from the center of the Sun:</p>
<ol>
    <li><strong>Core (\\(0 \\le r \\lesssim 0.25\\,R_\\odot\\)):</strong> Hydrogen fuses into helium primarily via the proton–proton chain at \\(T \\approx 1.5 \\times 10^7\\text{ K}\\).</li>
    <li><strong>Radiative Zone (\\(0.25\\,R_\\odot \\lesssim r \\lesssim 0.71\\,R_\\odot\\)):</strong> Ionized gas has sufficiently low opacity that energy is transported outward predominantly by radiative photon diffusion.</li>
    <li><strong>Convective Zone (\\(0.71\\,R_\\odot \\lesssim r \\le R_\\odot\\)):</strong> Lower temperatures allow partial recombination of ions, raising the Rosseland mean opacity \\(\\kappa\\) until the temperature gradient exceeds the adiabatic gradient (Schwarzschild criterion) and bulk convection dominates out to the photosphere.</li>
</ol>
<p><strong>Answer: (c)</strong></p>`
    },
    {
        uniqueId: "q4_usaaao_2015_practice",
        id: "Q4",
        competition: "USAAAO Practice",
        year: 2015,
        round: "Practice Round",
        module: "T1",
        moduleName: "Positional Astronomy and Celestial Mechanics",
        difficultyClass: "easy",
        icon: "bolt",
        difficultyText: "1.1 / 10.0",
        title: "Never-Rising Declination Limit from Los Angeles",
        description: `The latitude and longitude of LA are \\(34.05^\\circ\\text{ N}\\) and \\(118.25^\\circ\\text{ W}\\), respectively. A star at which of the following declinations never rises over the horizon in LA?<br><br>
(a) \\(60^\\circ\\) <br>
(b) \\(45^\\circ\\) <br>
(c) \\(0^\\circ\\) <br>
(d) \\(-45^\\circ\\) <br>
(e) \\(-60^\\circ\\)`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 20px;">Concept: Upper culmination altitude and the never-rising (south-circumpolar) declination boundary for a northern hemisphere observer.</p>
<img src="assets/img/figures/usaaao_fr/q4_usaaao_2015_practice_sol.svg" alt="USAAAO 2015 Practice Q4 Solution — Never-Rising Declination Limit from Los Angeles" class="user-diagram" onclick="window.openImageModal(this)">
<p><strong>Solution:</strong></p>
<p>For an observer at northern latitude \\(\\phi = +34.05^\\circ\\), a star of declination \\(\\delta\\) reaches its maximum (upper culmination) altitude at:</p>
<p>$$ h_{\\max} = 90^\\circ - |\\phi - \\delta| $$</p>
<p>For southern stars (\\(\\delta < \\phi\\)), this simplifies to \\(h_{\\max} = 90^\\circ - \\phi + \\delta\\). A star never rises above the horizon if \\(h_{\\max} < 0^\\circ\\):</p>
<p>$$ 90^\\circ - \\phi + \\delta < 0^\\circ \\implies \\delta < -(90^\\circ - \\phi) = -(90^\\circ - 34.05^\\circ) = -55.95^\\circ $$</p>
<p>Among the given declinations, only \\(\\delta = -60^\\circ\\) satisfies \\(\\delta < -55.95^\\circ\\).</p>
<p><strong>Answer: (e)</strong></p>`
    },
    {
        uniqueId: "q5_usaaao_2015_practice",
        id: "Q5",
        competition: "USAAAO Practice",
        year: 2015,
        round: "Practice Round",
        module: "T1",
        moduleName: "Positional Astronomy and Celestial Mechanics",
        difficultyClass: "easy",
        icon: "bolt",
        difficultyText: "1.0 / 10.0",
        title: "Orbital Period of a Main-Belt Asteroid",
        description: `The semi-major axis of an asteroid in the asteroid belt is \\(3\\text{ AU}\\). What is its orbital period, in years?<br><br>
(a) 9 <br>
(b) 5.2 <br>
(c) 27 <br>
(d) 2.1 <br>
(e) 3.0`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 20px;">Concept: Kepler's Third Law in Solar System units (\\(P_{\\text{yr}}^2 = a_{\\text{AU}}^3\\)).</p>
<p><strong>Solution:</strong></p>
<p>For any body of negligible mass orbiting the Sun (\\(M = 1\\,M_\\odot\\)), Kepler's Third Law states:</p>
<p>$$ P^2 = a^3 \\implies P = a^{3/2} $$</p>
<p>Substituting \\(a = 3\\text{ AU}\\):</p>
<p>$$ P = 3^{3/2} = \\sqrt{27} \\approx 5.196\\text{ yr} \\approx 5.2\\text{ yr} $$</p>
<p><strong>Answer: (b)</strong></p>`
    },
    {
        uniqueId: "q6_usaaao_2015_practice",
        id: "Q6",
        competition: "USAAAO Practice",
        year: 2015,
        round: "Practice Round",
        module: "T8",
        moduleName: "Stellar Remnants and General Relativity",
        difficultyClass: "theory",
        icon: "brain",
        difficultyText: "THEORY",
        title: "Planetary Nebula Remnant & Chandrasekhar Limit",
        description: `What object is left at the middle of a planetary nebula, and what is the largest mass at which this object can exist?<br><br>
(a) White dwarf, 1.4 solar masses <br>
(b) White dwarf, 3.0 solar masses <br>
(c) Neutron star, 1.4 solar masses <br>
(d) Neutron star, 3.0 solar masses <br>
(e) Solar system, 3.0 solar masses`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 20px;">Concept: Post-AGB stellar death of low- and intermediate-mass stars and the electron degeneracy mass limit.</p>
<p><strong>Solution:</strong></p>
<p>When a low- to intermediate-mass star (\\(0.8\\,M_\\odot \\lesssim M \\lesssim 8\\,M_\\odot\\)) finishes asymptotic giant branch (AGB) evolution, it expels its outer envelope as an ionized <strong>planetary nebula</strong>, exposing its hot carbon–oxygen core as a <strong>white dwarf</strong> supported by electron degeneracy pressure.</p>
<p>As the white dwarf mass increases, electrons become ultra-relativistic (\\(P \\propto \\rho^{4/3}\\)), leading to a maximum stable mass—the <strong>Chandrasekhar limit</strong>:</p>
<p>$$ M_{\\text{Ch}} \\approx 1.44\\,M_\\odot \\approx 1.4\\,M_\\odot $$</p>
<p><strong>Answer: (a)</strong></p>`
    },
    {
        uniqueId: "q7_usaaao_2015_practice",
        id: "Q7",
        competition: "USAAAO Practice",
        year: 2015,
        round: "Practice Round",
        module: "T1",
        moduleName: "Positional Astronomy and Celestial Mechanics",
        difficultyClass: "easy",
        icon: "bolt",
        difficultyText: "1.2 / 10.0",
        title: "Orbital Angular Momentum of Jupiter",
        description: `The mean orbital velocity of Jupiter is \\(13.1\\text{ km/s}\\), its mass is \\(1.9 \\times 10^{27}\\text{ kg}\\), and its orbit has a semi-major axis of \\(7.9 \\times 10^8\\text{ km}\\). What is its angular momentum, in SI units (Joule-seconds)?<br><br>
(a) \\(9.0 \\times 10^{42}\\) <br>
(b) \\(2.6 \\times 10^{47}\\) <br>
(c) \\(1.6 \\times 10^{55}\\) <br>
(d) \\(2.0 \\times 10^{43}\\) <br>
(e) \\(2.5 \\times 10^{35}\\)`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 20px;">Concept: Orbital angular momentum \\(L = mvr\\) for a nearly circular planetary orbit (Jupiter has low eccentricity \\(e \\approx 0.049\\), so \\(\\sqrt{1-e^2} \\approx 0.999\\)).</p>
<p><strong>Solution:</strong></p>
<p>Convert the given velocity and semi-major axis into SI units (meters and seconds):</p>
<ul>
    <li>\\(m = 1.9 \\times 10^{27}\\text{ kg}\\)</li>
    <li>\\(v = 13.1\\text{ km/s} = 1.31 \\times 10^4\\text{ m/s}\\)</li>
    <li>\\(r = 7.9 \\times 10^8\\text{ km} = 7.9 \\times 10^{11}\\text{ m}\\)</li>
</ul>
<p>Computing the orbital angular momentum \\(L = m v r\\):</p>
<p>$$ L = (1.9 \\times 10^{27}\\text{ kg})(1.31 \\times 10^4\\text{ m/s})(7.9 \\times 10^{11}\\text{ m}) = 1.966 \\times 10^{43}\\text{ kg}\\cdot\\text{m}^2/\\text{s} \\approx 2.0 \\times 10^{43}\\text{ J}\\cdot\\text{s} $$</p>
<p><strong>Answer: (d)</strong></p>`
    },
    {
        uniqueId: "q8_usaaao_2015_practice",
        id: "Q8",
        competition: "USAAAO Practice",
        year: 2015,
        round: "Practice Round",
        module: "T1",
        moduleName: "Positional Astronomy and Celestial Mechanics",
        difficultyClass: "easy",
        icon: "bolt",
        difficultyText: "1.6 / 10.0",
        title: "Synodic Period of Two Exoplanets",
        description: `In a distant solar system, two planets, A and B, orbit a central main sequence star, like our sun. A day on Planet A lasts 20 Earth hours, and there are 240 such days in a year on Planet A. Likewise, a day on Planet B lasts 38 hours, and there are 220 such days in a year on Planet B. What is the synodic period with respect to these two planets, in Earth years?<br><br>
(a) 1.1 <br>
(b) 1.2 <br>
(c) 1.3 <br>
(d) 1.4 <br>
(e) 1.5
<img src="assets/img/figures/usaaao_fr/q8_usaaao_2015_practice_desc.svg" alt="USAAAO 2015 Practice Q8 Setup — Synodic Period of Two Exoplanets" class="user-diagram" onclick="window.openImageModal(this)">`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 20px;">Concept: Converting local planetary orbital periods to Earth years and computing the mutual synodic period via relative angular velocity.</p>
<img src="assets/img/figures/usaaao_fr/q8_usaaao_2015_practice_sol.svg" alt="USAAAO 2015 Practice Q8 Solution — Synodic Period of Two Exoplanets" class="user-diagram" onclick="window.openImageModal(this)">
<p><strong>Solution:</strong></p>
<p><strong>Step 1: Find each planet's sidereal orbital period in Earth hours and Earth years</strong></p>
<p>Using \\(1\\text{ Earth year} = 365.25 \\times 24\\text{ hr} = 8766\\text{ hr}\\):</p>
<p>$$ P_A = 20\\text{ hr} \\times 240 = 4800\\text{ hr} = \\frac{4800}{8766}\\text{ yr} \\approx 0.5476\\text{ yr} $$</p>
<p>$$ P_B = 38\\text{ hr} \\times 220 = 8360\\text{ hr} = \\frac{8360}{8766}\\text{ yr} \\approx 0.9537\\text{ yr} $$</p>
<p><strong>Step 2: Apply the synodic period equation</strong></p>
<p>Assuming both planets orbit prograde in the same sense:</p>
<p>$$ \\frac{1}{S} = \\left|\\frac{1}{P_A} - \\frac{1}{P_B}\\right| \\implies S = \\frac{P_A P_B}{P_B - P_A} $$</p>
<p>Substituting \\(P_A\\) and \\(P_B\\):</p>
<p>$$ S = \\frac{(4800)(8360)}{8360 - 4800}\\text{ hr} = \\frac{4.0128 \\times 10^7}{3560}\\text{ hr} = 11271.9\\text{ hr} $$</p>
<p>Converting to Earth years:</p>
<p>$$ S = \\frac{11271.9\\text{ hr}}{8766\\text{ hr/yr}} \\approx 1.286\\text{ yr} \\approx 1.3\\text{ yr} $$</p>
<p><strong>Answer: (c)</strong></p>`
    },
    {
        uniqueId: "q9_usaaao_2015_practice",
        id: "Q9",
        competition: "USAAAO Practice",
        year: 2015,
        round: "Practice Round",
        module: "T9",
        moduleName: "Planetary Systems and Formation",
        difficultyClass: "theory",
        icon: "brain",
        difficultyText: "THEORY",
        title: "Origin of the Kirkwood Gaps",
        description: `Which of the Solar System planets causes the “Kirkwood Gaps” found in the asteroid belt?<br><br>
(a) Earth <br>
(b) Jupiter <br>
(c) Saturn <br>
(d) Uranus <br>
(e) Neptune`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 20px;">Concept: Mean-motion orbital resonances in the main asteroid belt.</p>
<p><strong>Solution:</strong></p>
<p>The <strong>Kirkwood Gaps</strong> are sharp depletions in the semi-major axis distribution of main-belt asteroids at orbits whose periods form simple integer ratios with the orbital period of <strong>Jupiter</strong> (such as the \\(3:1\\), \\(5:2\\), \\(7:3\\), and \\(2:1\\) mean-motion resonances). Repeated periodic gravitational kicks from Jupiter pump up the eccentricities of resonant asteroids until they cross planetary orbits and are scattered out of the gap.</p>
<p><strong>Answer: (b)</strong></p>`
    },
    {
        uniqueId: "q10_usaaao_2015_practice",
        id: "Q10",
        competition: "USAAAO Practice",
        year: 2015,
        round: "Practice Round",
        module: "T1",
        moduleName: "Positional Astronomy and Celestial Mechanics",
        difficultyClass: "easy",
        icon: "bolt",
        difficultyText: "1.2 / 10.0",
        title: "Escape Velocity Scaling",
        description: `Calculate the escape velocity from a planet with twice the mass and 1/3 the radius of Earth.<br><br>
(a) 9.2 km/s <br>
(b) 11.2 km/s <br>
(c) 13.7 km/s <br>
(d) 21.2 km/s <br>
(e) 27.4 km/s`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 20px;">Concept: Gravitational escape velocity scaling \\(v_{\\text{esc}} = \\sqrt{2GM/R}\\).</p>
<p><strong>Solution:</strong></p>
<p>The escape velocity from the surface of a spherical body of mass \\(M\\) and radius \\(R\\) is:</p>
<p>$$ v_{\\text{esc}} = \\sqrt{\\frac{2GM}{R}} $$</p>
<p>Earth's escape velocity is \\(v_{\\text{esc},\\oplus} = \\sqrt{\\frac{2 G M_\\oplus}{R_\\oplus}} = \\sqrt{\\frac{2(6.6743 \\times 10^{-11})(5.9722 \\times 10^{24})}{6.371 \\times 10^6}} \\approx 11.186\\text{ km/s}\\). Scaling to \\(M = 2M_\\oplus\\) and \\(R = \\frac{1}{3}R_\\oplus\\):</p>
<p>$$ v_{\\text{esc}} = v_{\\text{esc},\\oplus} \\sqrt{\\frac{M/M_\\oplus}{R/R_\\oplus}} = 11.186\\text{ km/s} \\times \\sqrt{\\frac{2}{1/3}} = 11.186\\sqrt{6}\\text{ km/s} \\approx 27.40\\text{ km/s} $$</p>
<p><strong>Answer: (e)</strong></p>`
    },
    {
        uniqueId: "q11_usaaao_2015_practice",
        id: "Q11",
        competition: "USAAAO Practice",
        year: 2015,
        round: "Practice Round",
        module: "T8",
        moduleName: "Stellar Remnants and General Relativity",
        difficultyClass: "easy",
        icon: "bolt",
        difficultyText: "1.3 / 10.0",
        title: "Schwarzschild Radius of Merged Neutron Stars",
        description: `Two neutron stars, each with a mass of 3 solar masses, merge to form a black hole. Assuming no mass is lost, find the radius of the black hole.<br><br>
(a) 2.2 km <br>
(b) 4.4 km <br>
(c) 8.8 km <br>
(d) 17.7 km <br>
(e) \\(6.6 \\times 10^{10}\\) km`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 20px;">Concept: Schwarzschild event-horizon radius \\(R_s = 2GM/c^2\\).</p>
<p><strong>Solution:</strong></p>
<p>The combined mass of the black hole is \\(M = 3\\,M_\\odot + 3\\,M_\\odot = 6\\,M_\\odot\\). Its Schwarzschild radius is:</p>
<p>$$ R_s = \\frac{2GM}{c^2} = \\frac{2(6.6743 \\times 10^{-11}\\text{ m}^3\\text{kg}^{-1}\\text{s}^{-2})(6 \\times 1.98847 \\times 10^{30}\\text{ kg})}{(2.99792458 \\times 10^8\\text{ m/s})^2} $$</p>
<p>$$ R_s \\approx 1.772 \\times 10^4\\text{ m} = 17.7\\text{ km} $$</p>
<p>(Equivalently, using \\(R_{s,\\odot} \\approx 2.953\\text{ km}\\), \\(R_s = 6 \\times 2.953\\text{ km} = 17.72\\text{ km}\\).)</p>
<p><strong>Answer: (d)</strong></p>`
    },
    {
        uniqueId: "q12_usaaao_2015_practice",
        id: "Q12",
        competition: "USAAAO Practice",
        year: 2015,
        round: "Practice Round",
        module: "T3",
        moduleName: "Astronomical Instrumentation",
        difficultyClass: "easy",
        icon: "bolt",
        difficultyText: "1.5 / 10.0",
        title: "Diffraction Limit to Resolve Hellas Planitia on Mars",
        description: `What size telescope is needed to resolve Hellas Planitia (a 2,300 km wide crater) on Mars through a v-band filter (effective wavelength \\(= 550\\text{ nm}\\)) when Mars is 54.6 million km from Earth?<br><br>
(a) 34.8 mm <br>
(b) 26.1 mm <br>
(c) 15.9 mm <br>
(d) 10.6 mm <br>
(e) 7.7 mm`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 20px;">Concept: Rayleigh diffraction criterion \\(\\theta = 1.22\\lambda/D\\) for a circular telescope aperture.</p>
<img src="assets/img/figures/usaaao_fr/q12_usaaao_2015_practice_sol.svg" alt="USAAAO 2015 Practice Q12 Solution — Diffraction Limit to Resolve Hellas Planitia on Mars" class="user-diagram" onclick="window.openImageModal(this)">
<p><strong>Solution:</strong></p>
<p><strong>Step 1: Compute the angular diameter of Hellas Planitia</strong></p>
<p>At Mars's close-approach distance \\(d = 54.6 \\times 10^6\\text{ km}\\), a crater of linear width \\(s = 2300\\text{ km}\\) subtends:</p>
<p>$$ \\theta = \\frac{s}{d} = \\frac{2300\\text{ km}}{54.6 \\times 10^6\\text{ km}} = 4.2125 \\times 10^{-5}\\text{ rad} $$</p>
<p><strong>Step 2: Apply the Rayleigh criterion</strong></p>
<p>$$ \\theta = 1.22\\frac{\\lambda}{D} \\implies D = \\frac{1.22\\lambda}{\\theta} = \\frac{1.22(550 \\times 10^{-9}\\text{ m})}{4.2125 \\times 10^{-5}\\text{ rad}} \\approx 0.01593\\text{ m} = 15.9\\text{ mm} $$</p>
<p><strong>Answer: (c)</strong></p>`
    },
    {
        uniqueId: "q13_usaaao_2015_practice",
        id: "Q13",
        competition: "USAAAO Practice",
        year: 2015,
        round: "Practice Round",
        module: "T1",
        moduleName: "Positional Astronomy and Celestial Mechanics",
        difficultyClass: "theory",
        icon: "brain",
        difficultyText: "THEORY",
        title: "Lunar Phase Rising Shortly After Sunset",
        description: `Fifteen minutes after sunset, you look west and see the moon rising. What phase is the moon in?<br><br>
(a) New <br>
(b) First Quarter <br>
(c) Waxing Gibbous <br>
(d) Full <br>
(e) Waning Crescent
<img src="assets/img/figures/usaaao_fr/q13_usaaao_2015_practice_desc.svg" alt="USAAAO 2015 Practice Q13 Setup — Lunar Phase Rising Shortly After Sunset" class="user-diagram" onclick="window.openImageModal(this)">`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 20px;">Concept: Rise and set times of lunar phases relative to the Sun's elongation (with a known typographical erratum in the original exam statement).</p>
<img src="assets/img/figures/usaaao_fr/q13_usaaao_2015_practice_sol.svg" alt="USAAAO 2015 Practice Q13 Solution — Lunar Phase Rising Shortly After Sunset" class="user-diagram" onclick="window.openImageModal(this)">
<p><strong>Solution:</strong></p>
<p>Because Earth rotates from west to east, all celestial objects—including the Moon—rise in the <strong>East</strong> and set in the <strong>West</strong>. (The word <em>“west”</em> in the original 2015 Practice exam prompt is a typographical slip for <em>“east”</em>.)</p>
<p>A Moon that <strong>rises around sunset</strong> (roughly \\(15\\text{ minutes}\\) after sunset) lies approximately \\(180^\\circ\\) opposite the Sun in ecliptic longitude—at opposition—meaning its Earth-facing hemisphere is completely illuminated: a <strong>Full Moon</strong> (just past exact opposition, since the Moon rises \\(\\sim 50\\text{ min}\\) later each successive evening).</p>
<ul>
    <li><strong>New Moon:</strong> rises near sunrise, sets near sunset.</li>
    <li><strong>First Quarter:</strong> rises near noon, culminates near sunset, sets near midnight.</li>
    <li><strong>Full Moon:</strong> rises near sunset, culminates near midnight, sets near sunrise.</li>
</ul>
<p><strong>Answer: (d)</strong> <em>(Note: original exam prompt misprinted “west” instead of “east” for the rising horizon.)</em></p>`
    },
    {
        uniqueId: "q14_usaaao_2015_practice",
        id: "Q14",
        competition: "USAAAO Practice",
        year: 2015,
        round: "Practice Round",
        module: "T12",
        moduleName: "Cosmology and the Structure of the Universe",
        difficultyClass: "easy",
        icon: "bolt",
        difficultyText: "1.0 / 10.0",
        title: "Redshifted H-Alpha Wavelength at z = 1",
        description: `When taking the spectrum of a galaxy with redshift \\(z = 1\\), the H-alpha line (\\(\\lambda = 656\\text{ nm}\\)) appears at what wavelength?<br><br>
(a) 32.6 nm <br>
(b) 326 nm <br>
(c) 656 nm <br>
(d) 1312 nm <br>
(e) 6563 nm`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 20px;">Concept: Definition of spectroscopic redshift \\(z = (\\lambda_{\\text{obs}} - \\lambda_{\\text{emit}})/\\lambda_{\\text{emit}}\\).</p>
<p><strong>Solution:</strong></p>
<p>From the definition of redshift \\(z\\):</p>
<p>$$ \\lambda_{\\text{obs}} = (1 + z)\\lambda_{\\text{emit}} $$</p>
<p>For \\(z = 1\\) and \\(\\lambda_{\\text{emit}} = 656\\text{ nm}\\):</p>
<p>$$ \\lambda_{\\text{obs}} = (1 + 1)(656\\text{ nm}) = 1312\\text{ nm} $$</p>
<p><strong>Answer: (d)</strong></p>`
    },
    {
        uniqueId: "q15_usaaao_2015_practice",
        id: "Q15",
        competition: "USAAAO Practice",
        year: 2015,
        round: "Practice Round",
        module: "O1",
        moduleName: "Blind Map Practice",
        difficultyClass: "theory",
        icon: "brain",
        difficultyText: "THEORY",
        title: "Messier Catalog Object Types & Constellations",
        description: `Which of the following Messier objects is grouped incorrectly with its type and constellation?<br><br>
(a) M4, globular cluster, Scorpius <br>
(b) M27, spiral galaxy, Sagittarius <br>
(c) M42, emission nebula, Orion <br>
(d) M57, planetary nebula, Lyra <br>
(e) M87, elliptical galaxy, Virgo`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 20px;">Concept: Observational deep-sky catalog knowledge (Messier objects, morphological classes, and host constellations).</p>
<p><strong>Solution:</strong></p>
<ul>
    <li><strong>(a) Correct:</strong> M4 (NGC 6121) is a prominent globular cluster located just west of Antares in <em>Scorpius</em>.</li>
    <li><strong>(b) Incorrect:</strong> <strong>M27</strong> is the famous <em>Dumbbell Nebula</em>—the first <strong>planetary nebula</strong> ever discovered—and it lies in the constellation <strong>Vulpecula</strong>, not a spiral galaxy in Sagittarius.</li>
    <li><strong>(c) Correct:</strong> M42 is the Great Orion Nebula, a bright diffuse emission/H II region in <em>Orion</em>.</li>
    <li><strong>(d) Correct:</strong> M57 is the Ring Nebula, a planetary nebula in <em>Lyra</em>.</li>
    <li><strong>(e) Correct:</strong> M87 (Virgo A) is a supergiant elliptical galaxy at the heart of the Virgo Cluster in <em>Virgo</em>.</li>
</ul>
<p><strong>Answer: (b)</strong></p>`
    },
    {
        uniqueId: "q16_usaaao_2015_practice",
        id: "Q16",
        competition: "USAAAO Practice",
        year: 2015,
        round: "Practice Round",
        module: "T4",
        moduleName: "Stellar Parameters and Spectral Classification",
        difficultyClass: "easy",
        icon: "bolt",
        difficultyText: "1.5 / 10.0",
        title: "Stellar Luminosity with Interstellar Extinction",
        description: `Star X has an apparent magnitude of 5.7 and is located 26.3 pc from the Sun. If there are 2.0 magnitudes of extinction to Star X, what is its luminosity?<br><br>
(a) 1.6 solar luminosities <br>
(b) 8.0 solar luminosities <br>
(c) 9.8 solar luminosities <br>
(d) 19.6 solar luminosities <br>
(e) 25.6 solar luminosities`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 20px;">Concept: Distance modulus corrected for interstellar extinction \\(A\\) and Pogson's luminosity–magnitude relation.</p>
<p><strong>Solution:</strong></p>
<p><strong>Step 1: Determine the absolute magnitude \\(M\\) of Star X</strong></p>
<p>With \\(m = 5.7\\), \\(d = 26.3\\text{ pc}\\), and extinction \\(A = 2.0\\text{ mag}\\):</p>
<p>$$ m - M = 5\\log_{10}\\left(\\frac{d}{10\\text{ pc}}\\right) + A $$</p>
<p>$$ M = 5.7 - 5\\log_{10}(2.63) - 2.0 = 3.7 - 5(0.41996) = 3.7 - 2.100 = 1.600 $$</p>
<p><strong>Step 2: Convert absolute magnitude to solar luminosities</strong></p>
<p>Using the standard solar absolute visual magnitude \\(M_\\odot = 4.83\\):</p>
<p>$$ \\frac{L}{L_\\odot} = 10^{0.4(M_\\odot - M)} = 10^{0.4(4.83 - 1.600)} = 10^{1.292} \\approx 19.59 \\approx 19.6\\,L_\\odot $$</p>
<p><strong>Answer: (d)</strong></p>`
    },
    {
        uniqueId: "q17_usaaao_2015_practice",
        id: "Q17",
        competition: "USAAAO Practice",
        year: 2015,
        round: "Practice Round",
        module: "T4",
        moduleName: "Stellar Parameters and Spectral Classification",
        difficultyClass: "easy",
        icon: "bolt",
        difficultyText: "2.2 / 10.0",
        title: "Visual Binary Total Mass from Parallax (Official Erratum)",
        description: `In a nearby star system, two stars are seen to orbit each other every 8 years. At their closest, the stars are \\(2''\\) apart. At their furthest, they are \\(18''\\) apart. If a parallax of \\(0.5''\\) is observed for the star system, what is its combined mass in solar masses? Assume an inclination of 90 degrees.<br><br>
(a) 0.5 <br>
(b) 1 <br>
(c) 2 <br>
(d) 4 <br>
(e) 8`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 20px;">Concept: Kepler's Third Law for a visual binary star system using trigonometric parallax (contains a known numerical/convention inconsistency in the official 2015 Practice problem).</p>
<img src="assets/img/figures/usaaao_fr/q17_usaaao_2015_practice_sol.svg" alt="USAAAO 2015 Practice Q17 Solution — Visual Binary Total Mass from Parallax (Official Erratum)" class="user-diagram" onclick="window.openImageModal(this)">
<p><strong>Rigorous First-Principles Analysis:</strong></p>
<p><strong>Step 1: Distance from parallax</strong></p>
<p>With parallax \\(p = 0.5''\\), the distance to the binary system is:</p>
<p>$$ d = \\frac{1}{p} = \\frac{1}{0.5''} = 2\\text{ pc} $$</p>
<p><strong>Step 2: Physical semi-major axis and Kepler's Third Law</strong></p>
<p>Assuming the prompt's <em>“inclination of 90 degrees”</em> meant a face-on orbital plane perpendicular to the line of sight (note: in standard IAU convention, face-on is \\(i = 0^\\circ\\) while edge-on is \\(i = 90^\\circ\\), for which the closest projected separation would reach \\(0''\\) rather than \\(2''\\)), the periapsis and apoapsis separations are:</p>
<p>$$ r_p = \\theta_{\\min}\\,d = 2'' \\times 2\\text{ pc} = 4\\text{ AU}, \\qquad r_a = \\theta_{\\max}\\,d = 18'' \\times 2\\text{ pc} = 36\\text{ AU} $$</p>
<p>Thus the relative semi-major axis is \\(a = \\frac{r_p + r_a}{2} = 20\\text{ AU}\\), and Kepler's Third Law gives:</p>
<p>$$ M_1 + M_2 = \\frac{a^3}{P^2} = \\frac{20^3}{8^2} = \\frac{8000}{64} = 125\\,M_\\odot $$</p>
<p><strong>Official Answer Key Erratum Note:</strong> The official 2015 Practice key lists <strong>(d) 4</strong>. However, for \\(P = 8\\text{ yr}\\), a combined mass of \\(4\\,M_\\odot\\) requires \\(a = (4 \\times 8^2)^{1/3} = 256^{1/3} \\approx 6.35\\text{ AU}\\) (angular semi-major axis \\(3.17''\\) at \\(d = 2\\text{ pc}\\)), which is inconsistent with the printed separations \\(2''\\) and \\(18''\\). The keyed answer likely arose from an algebraic/unit slip during problem drafting (e.g., substituting \\((18-2)^2/8^2 = 4\\) or dividing \\(8^3/8^2\\) by 2).</p>
<p><strong>Answer: (d) (Official Key) — <em>[Problem Erratum: exact Kepler's Third Law yields \\(125\\,M_\\odot\\)]</em></strong></p>`
    },
    {
        uniqueId: "q18_usaaao_2015_practice",
        id: "Q18",
        competition: "USAAAO Practice",
        year: 2015,
        round: "Practice Round",
        module: "T1",
        moduleName: "Positional Astronomy and Celestial Mechanics",
        difficultyClass: "easy",
        icon: "bolt",
        difficultyText: "2.0 / 10.0",
        title: "Culmination Time of the Triangulum Galaxy",
        description: `The Triangulum Galaxy has coordinates (RA: \\(1.564^{\\text{h}}\\), Dec: \\(30.660^\\circ\\)). Which answer is closest to the local time at which it reaches its maximum elevation above the horizon on the night of September 18-19? Ignore daylight savings.<br><br>
(a) 11:54 pm <br>
(b) 12:21 am <br>
(c) 12:48 am <br>
(d) 1:15 am <br>
(e) 1:42 am`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 20px;">Concept: Relating Local Sidereal Time (LST) at upper culmination to the Sun's Right Ascension near the autumnal equinox.</p>
<img src="assets/img/figures/usaaao_fr/q18_usaaao_2015_practice_sol.svg" alt="USAAAO 2015 Practice Q18 Solution — Culmination Time of the Triangulum Galaxy" class="user-diagram" onclick="window.openImageModal(this)">
<p><strong>Solution:</strong></p>
<p><strong>Step 1: Determine Local Sidereal Time at local midnight</strong></p>
<p>On the autumnal equinox (September 22–23), the Sun is at \\(\\text{RA}_\\odot = 12^{\\text{h}}00^{\\text{m}}\\), so at local midnight (\\(\\text{HA}_\\odot = 12^{\\text{h}}\\)) we have \\(\\text{LST}_{\\text{midnight}} = \\text{RA}_\\odot + 12^{\\text{h}} = 0^{\\text{h}}00^{\\text{m}}\\). Since the Sun moves eastward in Right Ascension by \\(\\approx 3.94\\text{ min/day}\\) (\\(24^{\\text{h}} / 365.25\\text{ d}\\)), \\(3.5\\text{ days}\\) before the equinox (night of September 18–19):</p>
<p>$$ \\text{RA}_\\odot \\approx 12^{\\text{h}} - 3.5(3.94^{\\text{m}}) \\approx 11^{\\text{h}}46^{\\text{m}} = 11.77^{\\text{h}} $$</p>
<p>Including the September 19 equation of time (\\(\\text{EoT} \\approx +6^{\\text{m}}\\)), local mean midnight corresponds to \\(\\text{LST} \\approx 23^{\\text{h}}52^{\\text{m}} \\approx 23.87^{\\text{h}}\\) (or \\(23.80^{\\text{h}}\\) without EoT).</p>
<p><strong>Step 2: Find the culmination time</strong></p>
<p>The Triangulum Galaxy reaches its maximum altitude when it transits the local meridian, i.e. when \\(\\text{LST} = \\text{RA}_{\\text{M33}} = 1.564^{\\text{h}} = 1^{\\text{h}}34^{\\text{m}}\\):</p>
<p>$$ \\Delta t \\approx (1.564 + 24 - 23.87)\\text{ hr} = 1.69^{\\text{h}} = 1^{\\text{h}}42^{\\text{m}} \\text{ after midnight} $$</p>
<p>(Converting sidereal to solar hours multiplies by \\(0.9973\\), shifting by \\(< 20\\text{ s}\\).) Thus M33 culminates closest to <strong>1:42 am</strong>.</p>
<p><strong>Answer: (e)</strong></p>`
    },
    {
        uniqueId: "q19_usaaao_2015_practice",
        id: "Q19",
        competition: "USAAAO Practice",
        year: 2015,
        round: "Practice Round",
        module: "T4",
        moduleName: "Stellar Parameters and Spectral Classification",
        difficultyClass: "easy",
        icon: "bolt",
        difficultyText: "1.8 / 10.0",
        title: "Stellar Radius from Wien's Law & Absolute Magnitude",
        description: `The peak wavelength of radiation from a certain star is 644 nm. If the absolute magnitude of this star is \\(-0.17\\), what is its radius?<br><br>
(a) 13.4 solar radii <br>
(b) 16.5 solar radii <br>
(c) 17.8 solar radii <br>
(d) 19.8 solar radii <br>
(e) 20.5 solar radii`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 20px;">Concept: Combining Wien's Displacement Law, Pogson's luminosity relation, and the Stefan–Boltzmann Law.</p>
<img src="assets/img/figures/usaaao_fr/q19_usaaao_2015_practice_sol.svg" alt="USAAAO 2015 Practice Q19 Solution — Stellar Radius from Wien&#x27;s Law &amp; Absolute Magnitude" class="user-diagram" onclick="window.openImageModal(this)">
<p><strong>Solution:</strong></p>
<p><strong>Step 1: Effective temperature via Wien's Law</strong></p>
<p>$$ T = \\frac{b}{\\lambda_{\\max}} = \\frac{2.8978 \\times 10^{-3}\\text{ m}\\cdot\\text{K}}{644 \\times 10^{-9}\\text{ m}} \\approx 4500\\text{ K} $$</p>
<p><strong>Step 2: Luminosity from absolute magnitude</strong></p>
<p>Using \\(M_\\odot = 4.83\\), the magnitude difference is \\(M_\\odot - M = 4.83 - (-0.17) = 5.00\\), so:</p>
<p>$$ \\frac{L}{L_\\odot} = 10^{0.4(5.00)} = 10^2 = 100 $$</p>
<p><strong>Step 3: Radius via Stefan–Boltzmann Law</strong></p>
<p>Since \\(L = 4\\pi R^2 \\sigma T^4\\):</p>
<p>$$ \\frac{R}{R_\\odot} = \\sqrt{\\frac{L}{L_\\odot}} \\left(\\frac{T_\\odot}{T}\\right)^2 = \\sqrt{100} \\left(\\frac{5772\\text{ K}}{4500\\text{ K}}\\right)^2 = 10 \\times (1.2827)^2 \\approx 16.45 \\approx 16.5\\,R_\\odot $$</p>
<p><strong>Answer: (b)</strong></p>`
    },
    {
        uniqueId: "q20_usaaao_2015_practice",
        id: "Q20",
        competition: "USAAAO Practice",
        year: 2015,
        round: "Practice Round",
        module: "T9",
        moduleName: "Planetary Systems and Formation",
        difficultyClass: "easy",
        icon: "bolt",
        difficultyText: "1.9 / 10.0",
        title: "Astrometric Detection Distance of Jupiter",
        description: `Jupiter has a mass of \\(1.9 \\times 10^{27}\\text{ kg}\\) and a semimajor axis of 5.2 AU. Assume someone “out there” can resolve star positions to 10 microarcseconds. What is the maximum distance from the Sun at which the planet Jupiter could be discovered by observing the wobble of the Sun?<br><br>
(a) 5 pc <br>
(b) 15 pc <br>
(c) 50 pc <br>
(d) 150 pc <br>
(e) 500 pc`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 20px;">Concept: Center-of-mass astrometric reflex motion (wobble) of a host star induced by an orbiting planet.</p>
<img src="assets/img/figures/usaaao_fr/q20_usaaao_2015_practice_sol.svg" alt="USAAAO 2015 Practice Q20 Solution — Astrometric Detection Distance of Jupiter" class="user-diagram" onclick="window.openImageModal(this)">
<p><strong>Solution:</strong></p>
<p><strong>Step 1: Find the Sun's orbital radius around the Sun–Jupiter barycenter</strong></p>
<p>Balancing moments about the center of mass (with \\(M_\\odot = 1.9885 \\times 10^{30}\\text{ kg} \\gg M_J\\)):</p>
<p>$$ a_\\odot = a_J \\frac{M_J}{M_\\odot + M_J} \\approx (5.2\\text{ AU}) \\frac{1.9 \\times 10^{27}\\text{ kg}}{1.9885 \\times 10^{30}\\text{ kg}} \\approx 4.97 \\times 10^{-3}\\text{ AU} $$</p>
<p><strong>Step 2: Find the maximum detection distance</strong></p>
<p>In parsec–AU–arcsecond units, the angular astrometric semi-amplitude (radius of the solar wobble) at distance \\(d\\) is \\(\\theta = a_\\odot / d\\). Setting \\(\\theta = 10\\,\\mu\\text{as} = 10^{-5}\\text{ arcsec}\\):</p>
<p>$$ d = \\frac{a_\\odot\\text{ (AU)}}{\\theta\\text{ (arcsec)}} = \\frac{4.97 \\times 10^{-3}}{10^{-5}} = 497\\text{ pc} \\approx 500\\text{ pc} $$</p>
<p><strong>Answer: (e)</strong></p>`
    }
];
