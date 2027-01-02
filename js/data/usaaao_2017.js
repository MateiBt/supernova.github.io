// js/data/usaaao_2017.js
export const usaaao_2017 = [
    {
        uniqueId: "q1_usaaao_2017",
        id: "Q1",
        competition: "USAAAO",
        year: 2017,
        round: "First Round",
        module: "T8",
        moduleName: "Stellar Remnants and General Relativity",
        difficultyClass: "easy",
        icon: "bolt",
        difficultyText: "1.0 / 10.0",
        title: "Schwarzschild Radius of the Sun",
        description: `What would be the radius of the Sun when it becomes a black hole (although the probability is almost zero)?<br><br>
(a) 1 km <br>
(b) 2 km <br>
(c) 3 km <br>
(d) 4 km <br>
(e) 5 km`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 20px;">Concept: Schwarzschild radius \\(R_s = 2GM/c^2\\) of a non-rotating black hole.</p>
<p><strong>Solution:</strong></p>
<p>The Schwarzschild radius for a body of mass \\(M_\\odot = 1.9885 \\times 10^{30}\\text{ kg}\\) is:</p>
<p>$$ R_s = \\frac{2 G M_\\odot}{c^2} = \\frac{2(6.6743 \\times 10^{-11})(1.9885 \\times 10^{30})}{(2.9979 \\times 10^8)^2} \\approx 2953\\text{ m} \\approx 3\\text{ km} $$</p>
<p><strong>Answer: (c)</strong></p>`
    },
    {
        uniqueId: "q2_3_usaaao_2017",
        id: "Q2-3",
        competition: "USAAAO",
        year: 2017,
        round: "First Round",
        module: "T1",
        moduleName: "Positional Astronomy and Celestial Mechanics",
        difficultyClass: "easy",
        icon: "bolt",
        difficultyText: "1.2 / 10.0",
        title: "Return Year & Perihelion of Comet SMukherjee2017",
        description: `A comet called “SMukherjee2017” which has physical values of \\(e = 0.12\\), \\(a = 4\\text{ AU}\\) was visible from the Earth in 2017.<br><br>
<strong>2.</strong> In which year is this comet visible again?<br>
(a) 2021 &nbsp; (b) 2022 &nbsp; (c) 2023 &nbsp; (d) 2024 &nbsp; (e) 2025<br><br>
<strong>3.</strong> What is the perihelion of comet “SMukherjee2017”?<br>
(a) 3.0 AU &nbsp; (b) 3.5 AU &nbsp; (c) 4.0 AU &nbsp; (d) 4.5 AU &nbsp; (e) 5.0 AU`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 20px;">Concept: Kepler's Third Law in Solar System units and elliptical perihelion distance \\(r_p = a(1-e)\\).</p>
<img src="assets/img/figures/usaaao_fr/q2_3_usaaao_2017_sol.svg" alt="USAAAO 2017 Q2-3 Solution — Return Year &amp; Perihelion of Comet SMukherjee2017" class="user-diagram" onclick="window.openImageModal(this)">
<p><strong>Solution:</strong></p>
<p><strong>Part 2 (Orbital Period &amp; Return Year):</strong></p>
<p>By Kepler's Third Law around the Sun (\\(P_{\\text{yr}}^2 = a_{\\text{AU}}^3\\)):</p>
<p>$$ P = a^{3/2} = 4^{3/2} = \\sqrt{64} = 8\\text{ years} $$</p>
<p>Visible in 2017, the comet returns in \\(2017 + 8 = \\mathbf{2025}\\).</p>
<p><strong>Part 3 (Perihelion Distance):</strong></p>
<p>$$ r_p = a(1 - e) = 4(1 - 0.12) = 4(0.88) = 3.52\\text{ AU} \\approx 3.5\\text{ AU} $$</p>
<p><strong>Answers:</strong><br>2. <strong>(e)</strong><br>3. <strong>(b)</strong></p>`
    },
    {
        uniqueId: "q4_usaaao_2017",
        id: "Q4",
        competition: "USAAAO",
        year: 2017,
        round: "First Round",
        module: "T1",
        moduleName: "Positional Astronomy and Celestial Mechanics",
        difficultyClass: "theory",
        icon: "brain",
        difficultyText: "THEORY",
        title: "Unbound Hyperbolic Comet Trajectory",
        description: `A comet called “LQi2017” which has physical values of \\(e = 1.2\\), \\(a = 19\\text{ AU}\\) was visible from the Earth in 2017. In which year is this comet visible again?<br><br>
(a) 2080 <br>
(b) 2100 <br>
(c) 2109 <br>
(d) 2130 <br>
(e) The comet is not visible again.`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 20px;">Concept: Classification of gravitational conic sections by eccentricity \\(e\\).</p>
<img src="assets/img/figures/usaaao_fr/q4_usaaao_2017_sol.svg" alt="USAAAO 2017 Q4 Solution — Unbound Hyperbolic Comet Trajectory" class="user-diagram" onclick="window.openImageModal(this)">
<p><strong>Solution:</strong></p>
<p>Conic sections are classified by eccentricity \\(e\\): circle (\\(e = 0\\)), bound ellipse (\\(0 < e < 1\\)), escape parabola (\\(e = 1\\)), and unbound hyperbola (\\(e > 1\\)). Because \\(e = 1.2 > 1\\), comet LQi2017 is on an unbound <strong>hyperbolic</strong> escape trajectory and will leave the Solar System permanently without returning.</p>
<p><strong>Answer: (e)</strong></p>`
    },
    {
        uniqueId: "q5_usaaao_2017",
        id: "Q5",
        competition: "USAAAO",
        year: 2017,
        round: "First Round",
        module: "T1",
        moduleName: "Positional Astronomy and Celestial Mechanics",
        difficultyClass: "easy",
        icon: "bolt",
        difficultyText: "1.4 / 10.0",
        title: "Geometric Distance to the Horizon",
        description: `How far away is the horizon from you, when your height is about 5 ft 11 in (1.8 m)? You are standing on a plain that has no mountains near you and the elevation is 0 ft. Ignore the effect of atmospheric refraction and the oblateness of the Earth.<br><br>
(a) 2.4 km <br>
(b) 4.8 km <br>
(c) 24 km <br>
(d) 48 km <br>
(e) 240 km`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 20px;">Concept: Tangent-line right triangle geometry on a spherical Earth.</p>
<img src="assets/img/figures/usaaao_fr/q5_usaaao_2017_sol.svg" alt="USAAAO 2017 Q5 Solution — Geometric Distance to the Horizon" class="user-diagram" onclick="window.openImageModal(this)">
<p><strong>Solution:</strong></p>
<p>The line of sight of length \\(d\\) from eye height \\(h = 1.8\\text{ m}\\) to the geometric horizon is tangent to Earth's sphere of radius \\(R_\\oplus = 6.371 \\times 10^6\\text{ m}\\), forming a right triangle with hypotenuse \\(R_\\oplus + h\\):</p>
<p>$$ d^2 + R_\\oplus^2 = (R_\\oplus + h)^2 \\implies d = \\sqrt{h(2R_\\oplus + h)} \\approx \\sqrt{2 R_\\oplus h} $$</p>
<p>Substituting \\(R_\\oplus = 6.371 \\times 10^6\\text{ m}\\) and \\(h = 1.8\\text{ m}\\):</p>
<p>$$ d = \\sqrt{2(6.371 \\times 10^6)(1.8)} = \\sqrt{2.2936 \\times 10^7}\\text{ m} \\approx 4789\\text{ m} \\approx 4.8\\text{ km} $$</p>
<p><strong>Answer: (b)</strong></p>`
    },
    {
        uniqueId: "q6_usaaao_2017",
        id: "Q6",
        competition: "USAAAO",
        year: 2017,
        round: "First Round",
        module: "T4",
        moduleName: "Stellar Parameters and Spectral Classification",
        difficultyClass: "easy",
        icon: "bolt",
        difficultyText: "2.1 / 10.0",
        title: "Combined Magnitude of a Star Split into N Identical Stars",
        description: `Consider that the absolute magnitude of a star is \\(m_0\\). Imagine that the first star gets split into \\(N\\) smaller identical stars with the same temperature and average densities as the initial star, and that the sum of the masses of all \\(N\\) smaller stars is equal to the initial star's mass (i.e., total mass is conserved). What is the total combined absolute magnitude (\\(m\\)) of all the \\(N\\) stars assuming that none of the stars obstruct each other's light (i.e., their luminosities add linearly)?<br><br>
(a) \\(m = m_0 - \\log(N)\\) <br>
(b) \\(m = m_0 - 2.5\\log(N)\\) <br>
(c) \\(m = m_0 - \\frac{2.5}{3}\\log(N)\\) <br>
(d) \\(m = m_0 - \\frac{2.5}{N}\\) <br>
(e) \\(m = m_0 - 2.5N\\)`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 20px;">Concept: Surface-area-to-volume scaling under constant density and Pogson's magnitude relation.</p>
<img src="assets/img/figures/usaaao_fr/q6_usaaao_2017_sol.svg" alt="USAAAO 2017 Q6 Solution — Combined Magnitude of a Star Split into N Identical Stars" class="user-diagram" onclick="window.openImageModal(this)">
<p><strong>Solution:</strong></p>
<p>Let \\(R\\) be the initial star's radius and \\(r\\) be the radius of each of the \\(N\\) smaller stars. Because both total mass and average density \\(\\rho\\) are conserved, total volume is conserved:</p>
<p>$$ \\frac{4}{3}\\pi R^3 = N \\left(\\frac{4}{3}\\pi r^3\\right) \\implies r = R N^{-1/3} $$</p>
<p>Each smaller star has the same effective temperature \\(T\\), so the total combined luminosity \\(L\\) compared to the original luminosity \\(L_0 = 4\\pi R^2 \\sigma T^4\\) is:</p>
<p>$$ L = N (4\\pi r^2 \\sigma T^4) = N (4\\pi R^2 N^{-2/3} \\sigma T^4) = N^{1/3} L_0 $$</p>
<p>Applying Pogson's magnitude equation:</p>
<p>$$ m = m_0 - 2.5\\log_{10}\\left(\\frac{L}{L_0}\\right) = m_0 - 2.5\\log_{10}(N^{1/3}) = m_0 - \\frac{2.5}{3}\\log_{10}(N) $$</p>
<p><strong>Answer: (c)</strong></p>`
    },
    {
        uniqueId: "q7_8_usaaao_2017",
        id: "Q7-8",
        competition: "USAAAO",
        year: 2017,
        round: "First Round",
        module: "T8",
        moduleName: "Stellar Remnants and General Relativity",
        difficultyClass: "easy",
        icon: "bolt",
        difficultyText: "2.4 / 10.0",
        title: "Black Hole Event Horizon Area & Split Hawking Luminosity",
        description: `<strong>7.</strong> Taking the radius of the black hole to be the Schwarzschild radius (the radius at which the escape velocity of an object would be equal to the speed of light), what is the surface area of a black hole of mass \\(M\\)?<br>
(a) \\(A = \\frac{16\\pi}{c^4} G^2 M^2\\) &nbsp; (b) \\(A = \\frac{4\\pi}{c^4} G^2 M^2\\) &nbsp; (c) \\(A = \\frac{4\\pi}{3c^4} G^2 M^2\\) &nbsp; (d) \\(A = 16\\pi G^2 M^2\\) &nbsp; (e) \\(A = \\frac{16\\pi}{c^2} G^2 M^2\\)<br><br>
<strong>8.</strong> In 1974, Stephen Hawking proved that black holes emit blackbody radiation according to the Stefan–Boltzmann law (due to quantum effects near the event horizon). This radiation is called Hawking radiation and through this process, black holes slowly evaporate their mass away in the absence of new material to accrete. Assume that the Hawking temperature of a black hole is inversely proportional to its mass (i.e., \\(T_H = \\text{const.} / M\\)) and that our initial black hole of mass \\(M\\) gets split into \\(N\\) smaller black holes, each with a mass \\(M/N\\). Using the results above, what is the relation between the final combined luminosity of the smaller black holes (\\(L\\)) and the luminosity of the initial black hole (\\(L_0\\))?<br>
(a) \\(L = L_0\\) &nbsp; (b) \\(L = L_0 / N\\) &nbsp; (c) \\(L = N L_0\\) &nbsp; (d) \\(L = N^2 L_0\\) &nbsp; (e) \\(L = N^3 L_0\\)`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 20px;">Concept: Schwarzschild horizon area scaling \\(A \\propto M^2\\) and Hawking blackbody luminosity scaling \\(L_H = A\\sigma T_H^4 \\propto M^{-2}\\).</p>
<img src="assets/img/figures/usaaao_fr/q7_8_usaaao_2017_sol.svg" alt="USAAAO 2017 Q7-8 Solution — Black Hole Event Horizon Area &amp; Split Hawking Luminosity" class="user-diagram" onclick="window.openImageModal(this)">
<p><strong>Solution:</strong></p>
<p><strong>Part 7 (Event Horizon Surface Area):</strong></p>
<p>With Schwarzschild radius \\(R_s = \\frac{2GM}{c^2}\\), the horizon surface area is:</p>
<p>$$ A = 4\\pi R_s^2 = 4\\pi \\left(\\frac{2GM}{c^2}\\right)^2 = \\frac{16\\pi}{c^4} G^2 M^2 $$</p>
<p><strong>Part 8 (Combined Hawking Luminosity of \\(N\\) Split Black Holes):</strong></p>
<p>Each smaller black hole has mass \\(m = M/N\\). Its horizon area and Hawking temperature scale as:</p>
<p>$$ A_{\\text{small}} = \\frac{A_0}{N^2}, \\qquad T_{\\text{small}} = N T_{H,0} $$</p>
<p>Summing the Stefan–Boltzmann Hawking luminosities of all \\(N\\) black holes:</p>
<p>$$ L = N \\left(A_{\\text{small}} \\sigma T_{\\text{small}}^4\\right) = N \\left(\\frac{A_0}{N^2}\\right) \\sigma (N T_{H,0})^4 = N \\cdot N^{-2} \\cdot N^4 (A_0 \\sigma T_{H,0}^4) = N^3 L_0 $$</p>
<p><strong>Answers:</strong><br>7. <strong>(a)</strong><br>8. <strong>(e)</strong></p>`
    },
    {
        uniqueId: "q9_usaaao_2017",
        id: "Q9",
        competition: "USAAAO",
        year: 2017,
        round: "First Round",
        module: "T11",
        moduleName: "Galactic Evolution and Active Galaxies",
        difficultyClass: "easy",
        icon: "bolt",
        difficultyText: "1.3 / 10.0",
        title: "Causality Size Upper Bound of a Variable Quasar",
        description: `We observe that a quasar's brightness varies within less than a day. What is the best upper bound on the quasar's size that you can derive from this information?<br><br>
(a) 8 kpc <br>
(b) 170 AU <br>
(c) 3 AU <br>
(d) 3 Sun Radii <br>
(e) 1 pc`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 20px;">Concept: Relativistic light-travel-time causality constraint on coherent AGN variability (\\(D \\lesssim c\\,\\Delta t\\)).</p>
<img src="assets/img/figures/usaaao_fr/q9_usaaao_2017_sol.svg" alt="USAAAO 2017 Q9 Solution — Causality Size Upper Bound of a Variable Quasar" class="user-diagram" onclick="window.openImageModal(this)">
<p><strong>Solution:</strong></p>
<p>For a non-relativistically-beamed emitting region to vary coherently on a timescale \\(\\Delta t = 1\\text{ day} = 86{,}400\\text{ s}\\), light must be able to cross the region within \\(\\Delta t\\) (otherwise light-travel delays smear out the pulse):</p>
<p>$$ D \\le c\\,\\Delta t = (2.9979 \\times 10^8\\text{ m/s})(86{,}400\\text{ s}) = 2.590 \\times 10^{13}\\text{ m} $$</p>
<p>Converting to Astronomical Units (\\(1\\text{ AU} = 1.496 \\times 10^{11}\\text{ m}\\)):</p>
<p>$$ D \\le \\frac{2.590 \\times 10^{13}}{1.496 \\times 10^{11}} \\approx 173\\text{ AU} \\approx 170\\text{ AU} $$</p>
<p><strong>Answer: (b)</strong></p>`
    },
    {
        uniqueId: "q10_usaaao_2017",
        id: "Q10",
        competition: "USAAAO",
        year: 2017,
        round: "First Round",
        module: "T1",
        moduleName: "Positional Astronomy and Celestial Mechanics",
        difficultyClass: "easy",
        icon: "bolt",
        difficultyText: "2.1 / 10.0",
        title: "Great-Circle Distance from Caltech to MIT",
        description: `A student group from California Institute of Technology is planning a massive prank for this year. This year, they are planning on launching a rocket to Massachusetts Institute of Technology and making it explode above the so-called “Great Dome” of MIT. The rocket will contain a giant parachute printed with a logo of Caltech, so that the Great Dome will be covered with Caltech logo. How much distance does this rocket need to fly? The longitude and latitude information of two locations are given below. (Assume that the Earth is a perfect sphere with radius of 6371 km.)<br><br>
• <strong>The Great Dome of MIT:</strong> Latitude \\(42.3601^\\circ\\text{ N}\\), Longitude \\(71.0942^\\circ\\text{ W}\\)<br>
• <strong>Caltech:</strong> Latitude \\(34.1377^\\circ\\text{ N}\\), Longitude \\(118.1253^\\circ\\text{ W}\\)<br><br>
(a) 3890 km <br>
(b) 4160 km <br>
(c) 4780 km <br>
(d) 4910 km <br>
(e) 5290 km
<img src="assets/img/figures/usaaao_fr/q10_usaaao_2017_desc.svg" alt="USAAAO 2017 Q10 Setup — Great-Circle Distance from Caltech to MIT" class="user-diagram" onclick="window.openImageModal(this)">`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 20px;">Concept: Spherical law of cosines for great-circle geodesic distance on a sphere.</p>
<img src="assets/img/figures/usaaao_fr/q10_usaaao_2017_sol.svg" alt="USAAAO 2017 Q10 Solution — Great-Circle Distance from Caltech to MIT" class="user-diagram" onclick="window.openImageModal(this)">
<p><strong>Solution:</strong></p>
<p>Let \\(\\phi_1 = 42.3601^\\circ\\), \\(\\phi_2 = 34.1377^\\circ\\), and longitude difference \\(\\Delta\\lambda = 118.1253^\\circ - 71.0942^\\circ = 47.0311^\\circ\\). By the spherical law of cosines on the triangle formed by the North Pole and the two campuses:</p>
<p>$$ \\cos\\theta = \\sin\\phi_1\\sin\\phi_2 + \\cos\\phi_1\\cos\\phi_2\\cos(\\Delta\\lambda) $$</p>
<p>$$ \\cos\\theta = \\sin(42.3601^\\circ)\\sin(34.1377^\\circ) + \\cos(42.3601^\\circ)\\cos(34.1377^\\circ)\\cos(47.0311^\\circ) $$</p>
<p>$$ \\cos\\theta = (0.67379)(0.56119) + (0.73892)(0.82769)(0.68160) = 0.37812 + 0.41687 = 0.79499 $$</p>
<p>$$ \\theta = \\arccos(0.79499) = 0.65181\\text{ rad} \\; (37.346^\\circ) $$</p>
<p>Multiplying by Earth's radius \\(R_\\oplus = 6371\\text{ km}\\):</p>
<p>$$ d = R_\\oplus \\theta = 6371\\text{ km} \\times 0.65181 \\approx 4153\\text{ km} \\approx 4160\\text{ km} $$</p>
<p><strong>Answer: (b)</strong></p>`
    },
    {
        uniqueId: "q11_usaaao_2017",
        id: "Q11",
        competition: "USAAAO",
        year: 2017,
        round: "First Round",
        module: "T1",
        moduleName: "Positional Astronomy and Celestial Mechanics",
        difficultyClass: "easy",
        icon: "bolt",
        difficultyText: "1.7 / 10.0",
        title: "Minimum Energy to Deflect an Elliptical Rocket to Escape",
        description: `The MIT students have found out about the plans of the Caltech students of sending a rocket to fly a parachute above the “Great Dome” of MIT. They know the rocket will follow an elliptical orbit of semi-major axis \\(a\\) with the center of the Earth at one of its foci. To counter this prank, they will aim another rocket at the original rocket, which upon collision will transfer enough energy to the Caltech rocket to make it reach the escape velocity of the Earth at an early point in its trajectory and make it unable to reach back to the Earth's surface again. What is the energy that needs to be transferred to the Caltech rocket in order for the MIT students to reach their goal? Assume that the Earth has mass \\(M\\), and the Caltech rocket has mass \\(m\\).<br><br>
(a) \\(\\frac{GMm}{3a}\\) <br>
(b) \\(\\frac{GMm}{3a^2}\\) <br>
(c) \\(\\frac{GMm}{2a}\\) <br>
(d) \\(\\frac{GMm}{a}\\) <br>
(e) \\(\\frac{GMm}{a^2}\\)
<img src="assets/img/figures/usaaao_fr/q11_usaaao_2017_desc.svg" alt="USAAAO 2017 Q11 Setup — Minimum Energy to Deflect an Elliptical Rocket to Escape" class="user-diagram" onclick="window.openImageModal(this)">`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 20px;">Concept: Total mechanical energy of a Keplerian elliptical orbit (\\(E = -GMm/(2a)\\)) vs. minimum escape (parabolic) trajectory (\\(E = 0\\)).</p>
<img src="assets/img/figures/usaaao_fr/q11_usaaao_2017_sol.svg" alt="USAAAO 2017 Q11 Solution — Minimum Energy to Deflect an Elliptical Rocket to Escape" class="user-diagram" onclick="window.openImageModal(this)">
<p><strong>Solution:</strong></p>
<p>Any bound Keplerian ellipse with semi-major axis \\(a\\) has total mechanical energy:</p>
<p>$$ E_i = -\\frac{GMm}{2a} $$</p>
<p>To escape Earth's gravitational potential completely with minimum energy transfer, the rocket must reach a parabolic escape trajectory with zero total energy (\\(E_f = 0\\), arriving at infinity with zero speed). By conservation of energy, the required energy transfer is:</p>
<p>$$ \\Delta E = E_f - E_i = 0 - \\left(-\\frac{GMm}{2a}\\right) = \\frac{GMm}{2a} $$</p>
<p><strong>Answer: (c)</strong></p>`
    },
    {
        uniqueId: "q12_usaaao_2017",
        id: "Q12",
        competition: "USAAAO",
        year: 2017,
        round: "First Round",
        module: "T1",
        moduleName: "Positional Astronomy and Celestial Mechanics",
        difficultyClass: "theory",
        icon: "brain",
        difficultyText: "THEORY",
        title: "Disappearing Noon Shadow Near the Vernal Equinox",
        description: `The following series of photos were taken on March 17 around noon time (each photo taken about 3 minutes apart from the previous one). In each photo you can see a white vertical pole (about 1 foot high), and a piece of paper at the base of the pole. Notice how the shadow cast by the pole on the piece of paper is slowly disappearing. Based on the date and time, and the length of the pole's shadow, where were the photos taken?<br><br>
<img src="assets/img/USAAAO_2017/Q12_USAAAO_2017.jpeg" class="problem-diagram" onclick="window.openImageModal(this)" alt="Series of three photos showing a disappearing noon shadow at the base of a vertical pole on March 17 (Photo: Ana-Roxana Pop)"><br>
(a) Seattle, USA (\\(47.61^\\circ\\text{ N},\\ 122.33^\\circ\\text{ W}\\)) <br>
(b) Los Angeles, USA (\\(34.05^\\circ\\text{ N},\\ 118.24^\\circ\\text{ W}\\)) <br>
(c) Cancun, Mexico (\\(21.16^\\circ\\text{ N},\\ 86.85^\\circ\\text{ W}\\)) <br>
(d) Galapagos Islands, Ecuador (\\(0.74^\\circ\\text{ S},\\ 90.32^\\circ\\text{ W}\\)) <br>
(e) Sydney, Australia (\\(33.87^\\circ\\text{ S},\\ 151.21^\\circ\\text{ E}\\))`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 20px;">Concept: Subsolar latitude (zenith passage of the Sun, Lahaina Noon) when \\(\\phi = \\delta_\\odot\\).</p>
<p><strong>Solution:</strong></p>
<p>A vertical gnomon casts zero shadow at local solar noon only when the Sun passes directly through the observer's zenith, which requires the observer's latitude \\(\\phi\\) to equal the Sun's declination \\(\\delta_\\odot\\).</p>
<p>March 17 lies just 3–4 days before the vernal equinox (March 20–21, when \\(\\delta_\\odot = 0^\\circ\\)). Since the Sun's declination changes at \\(\\approx +0.4^\\circ/\\text{day}\\) near the equinox, on March 17 the solar declination is:</p>
<p>$$ \\delta_\\odot \\approx -3.5 \\times 0.4^\\circ \\approx -1.4^\\circ \\; (\\text{just south of the Equator}) $$</p>
<p>Among the five locations, only the <strong>Galapagos Islands, Ecuador (\\(0.74^\\circ\\text{ S}\\))</strong> lies near the Equator (and just south of it), where the Sun reaches the zenith around March 17–19.</p>
<p><strong>Answer: (d)</strong></p>`
    },
    {
        uniqueId: "q13_usaaao_2017",
        id: "Q13",
        competition: "USAAAO",
        year: 2017,
        round: "First Round",
        module: "T1",
        moduleName: "Positional Astronomy and Celestial Mechanics",
        difficultyClass: "theory",
        icon: "brain",
        difficultyText: "THEORY",
        title: "Diurnal Shadow Motion at the South Pole on December 21",
        description: `Imagine you are at the South Pole on December 21st. Which of these statements best describes your shadow on this day?<br><br>
(a) on December 21st at the South Pole it is night all day so you have no shadow at all <br>
(b) you have no shadow at noon when the Sun is over your head, but you can see your shadow the rest of the day <br>
(c) the Sun will be up all day but it will be straight over your head, so you will have no shadow all day <br>
(d) the Sun will be up all day and your shadow will trace out a \\(360^\\circ\\) circle during one day <br>
(e) your shadow will point towards the North Pole
<img src="assets/img/figures/usaaao_fr/q13_usaaao_2017_desc.svg" alt="USAAAO 2017 Q13 Setup — Diurnal Shadow Motion at the South Pole on December 21" class="user-diagram" onclick="window.openImageModal(this)">`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 20px;">Concept: Diurnal path of the Sun at the geographic South Pole (\\(\\phi = -90^\\circ\\)) on the December solstice (\\(\\delta_\\odot = -23.44^\\circ\\)).</p>
<img src="assets/img/figures/usaaao_fr/q13_usaaao_2017_sol.svg" alt="USAAAO 2017 Q13 Solution — Diurnal Shadow Motion at the South Pole on December 21" class="user-diagram" onclick="window.openImageModal(this)">
<p><strong>Solution:</strong></p>
<p>At the South Pole (\\(\\phi = -90^\\circ\\)), the celestial equator coincides with the horizon and the South Celestial Pole is directly at the zenith. The Sun's altitude equals \\(h = -\\delta_\\odot\\). On December 21 (the southern summer solstice), \\(\\delta_\\odot = -23.44^\\circ\\), so the Sun circles parallel to the horizon at a nearly constant altitude of \\(h \\approx 23.44^\\circ\\) for all 24 hours—never setting and never reaching the zenith.</p>
<p>Consequently, your shadow remains a constant length all day while rotating steadily through a full <strong>\\(360^\\circ\\) circle</strong> around your feet over 24 hours. <em>(Note on choice (e): from the South Pole, every horizontal direction points north—toward the North Pole—so technically your shadow always points north, but (d) uniquely and completely describes the solstice polar-day phenomenon.)</em></p>
<p><strong>Answer: (d)</strong></p>`
    },
    {
        uniqueId: "q14_usaaao_2017",
        id: "Q14",
        competition: "USAAAO",
        year: 2017,
        round: "First Round",
        module: "T1",
        moduleName: "Positional Astronomy and Celestial Mechanics",
        difficultyClass: "easy",
        icon: "bolt",
        difficultyText: "1.9 / 10.0",
        title: "Satellite-to-Moon Distance from a Lunar Solar Transit Image",
        description: `The USAAAO team successfully launched a satellite to be in orbit within the boundary of the Solar System. The satellite took a picture of the Moon passing in front of the Sun on April 24, 2017. Estimate the distance between the Moon and the satellite. (Angular diameter of the Sun is \\(32'\\).)<br><br>
<img src="assets/img/USAAAO_2017/Q14_USAAAO_2017.jpeg" class="problem-diagram" onclick="window.openImageModal(this)" alt="NASA STEREO image of the dark lunar disk transiting across the solar disk"><br>
(a) \\(5.56 \\times 10^5\\text{ km}\\) <br>
(b) \\(1.12 \\times 10^6\\text{ km}\\) <br>
(c) \\(2.24 \\times 10^6\\text{ km}\\) <br>
(d) \\(1.12 \\times 10^7\\text{ km}\\) <br>
(e) \\(2.24 \\times 10^7\\text{ km}\\)`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 20px;">Concept: Measuring angular diameter ratios directly from an image and converting to physical distance using the Moon's radius \\(R_{\\text{Moon}} = 1737.4\\text{ km}\\).</p>
<img src="assets/img/figures/usaaao_fr/q14_usaaao_2017_sol.svg" alt="USAAAO 2017 Q14 Solution — Satellite-to-Moon Distance from a Lunar Solar Transit Image" class="user-diagram" onclick="window.openImageModal(this)">
<p><strong>Solution:</strong></p>
<p><strong>Step 1: Measure the apparent diameter ratio from the image</strong></p>
<p>Measuring the diameters of the bright solar disk and dark lunar silhouette in the image gives an apparent ratio of:</p>
<p>$$ \\frac{\\theta_\\odot}{\\theta_{\\text{Moon}}} \\approx 3.0 $$</p>
<p>Given \\(\\theta_\\odot = 32'\\), the Moon's apparent angular diameter as seen from the satellite is:</p>
<p>$$ \\theta_{\\text{Moon}} = \\frac{32'}{3} = 10.67' = 10.67' \\times \\frac{\\pi}{180 \\times 60}\\text{ rad/arcmin} = 3.103 \\times 10^{-3}\\text{ rad} $$</p>
<p><strong>Step 2: Calculate the satellite-to-Moon distance</strong></p>
<p>Using the Moon's physical diameter \\(D_{\\text{Moon}} = 2 R_{\\text{Moon}} = 2(1737.4\\text{ km}) = 3474.8\\text{ km}\\):</p>
<p>$$ d = \\frac{D_{\\text{Moon}}}{\\theta_{\\text{Moon}}} = \\frac{3474.8\\text{ km}}{3.103 \\times 10^{-3}\\text{ rad}} \\approx 1.12 \\times 10^6\\text{ km} $$</p>
<p><strong>Answer: (b)</strong></p>`
    },
    {
        uniqueId: "q15_usaaao_2017",
        id: "Q15",
        competition: "USAAAO",
        year: 2017,
        round: "First Round",
        module: "T9",
        moduleName: "Planetary Systems and Formation",
        difficultyClass: "theory",
        icon: "brain",
        difficultyText: "THEORY",
        title: "Lunar Phase Producing Maximum Spring Tides",
        description: `At which of the following phases of the Moon's orbit is the tidal bulge of Earth largest?<br><br>
(a) Full <br>
(b) First Quarter <br>
(c) Waxing Gibbous <br>
(d) Waning Gibbous <br>
(e) Waxing Crescent`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 20px;">Concept: Constructive superposition of lunar and solar tidal potentials at syzygy (spring tides).</p>
<img src="assets/img/figures/usaaao_fr/q15_usaaao_2017_sol.svg" alt="USAAAO 2017 Q15 Solution — Lunar Phase Producing Maximum Spring Tides" class="user-diagram" onclick="window.openImageModal(this)">
<p><strong>Solution:</strong></p>
<p>Earth's total tidal bulge is the vector/quadrupole sum of the lunar tidal bulge and the solar tidal bulge (which has \\(\\approx 46\\%\\) of the Moon's amplitude). Because the tidal force is symmetric along the Earth–body axis (quadrupolar, varying as \\(\\cos 2\\theta\\)), the solar and lunar tidal bulges add constructively to produce maximum <strong>spring tides</strong> at syzygy—both <strong>New Moon</strong> and <strong>Full Moon</strong>. Among the given choices, <strong>Full</strong> produces the largest tidal bulge.</p>
<p><strong>Answer: (a)</strong></p>`
    },
    {
        uniqueId: "q16_usaaao_2017",
        id: "Q16",
        competition: "USAAAO",
        year: 2017,
        round: "First Round",
        module: "T10",
        moduleName: "Galactic Structure",
        difficultyClass: "theory",
        icon: "brain",
        difficultyText: "THEORY",
        title: "Spiral Galaxy Flat Rotation Curve & Dark Matter Halo",
        description: `A predicted (A) and observed (B) rotation curve of a typical spiral galaxy is shown below. What component of the galaxy causes this discrepancy?<br><br>
<img src="assets/img/USAAAO_2017/Q16_USAAAO_2017.jpeg" class="problem-diagram" onclick="window.openImageModal(this)" alt="Predicted Keplerian (A) vs observed flat (B) spiral galaxy rotation curve"><br>
(a) Baryons <br>
(b) Neutrinos <br>
(c) Gamma Rays <br>
(d) Dark Matter <br>
(e) Globular Clusters`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 20px;">Concept: Observational evidence for extended dark matter halos from galactic rotation curves (Vera Rubin &amp; Kent Ford).</p>
<p><strong>Solution:</strong></p>
<p>If mass traced only luminous stars and gas (baryons concentrated in the inner disk/bulge), circular orbital speeds at large galactocentric radius \\(r\\) would exhibit Keplerian falloff \\(v(r) = \\sqrt{GM/r} \\propto r^{-1/2}\\) (Curve A). Instead, observed 21 cm H I and optical rotation curves stay nearly flat (\\(v(r) \\approx \\text{const}\\), Curve B), implying \\(M(r) = v^2 r / G \\propto r\\) far beyond the visible disk. This unseen gravitating halo is composed of non-baryonic <strong>Dark Matter</strong>.</p>
<p><strong>Answer: (d)</strong></p>`
    },
    {
        uniqueId: "q17_usaaao_2017",
        id: "Q17",
        competition: "USAAAO",
        year: 2017,
        round: "First Round",
        module: "T7",
        moduleName: "Stellar Evolution",
        difficultyClass: "theory",
        icon: "brain",
        difficultyText: "THEORY",
        title: "Core Nuclear Burning on the Horizontal Branch",
        description: `What is a star burning in its core when it is on the horizontal branch?<br><br>
(a) Atomic Hydrogen <br>
(b) Molecular Hydrogen <br>
(c) Helium <br>
(d) Carbon <br>
(e) Oxygen`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 20px;">Concept: Post-helium-flash core nucleosynthesis in low-mass evolved stars.</p>
<p><strong>Solution:</strong></p>
<p>After ascending the red giant branch and undergoing the helium flash (at \\(T_c \\sim 10^8\\text{ K}\\)), a low-mass star settles onto the <strong>horizontal branch</strong> (or red clump), where it stably fuses <strong>helium</strong> into carbon (and oxygen) in its core via the triple-alpha process while maintaining a hydrogen-burning shell around the core.</p>
<p><strong>Answer: (c)</strong></p>`
    },
    {
        uniqueId: "q18_usaaao_2017",
        id: "Q18",
        competition: "USAAAO",
        year: 2017,
        round: "First Round",
        module: "T7",
        moduleName: "Stellar Evolution",
        difficultyClass: "theory",
        icon: "brain",
        difficultyText: "THEORY",
        title: "End State of a 1.1 Solar-Mass G1 Star",
        description: `What is the final stage in the evolution of a G1 star with mass of \\(1.1\\,M_\\odot\\)?<br><br>
(a) Red Giant <br>
(b) White Dwarf <br>
(c) Black Hole <br>
(d) Neutron Star <br>
(e) Brown Dwarf`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 20px;">Concept: Initial–final mass relation for low- and intermediate-mass stars (\\(M_{\\text{ZAMS}} \\lesssim 8\\,M_\\odot\\)).</p>
<p><strong>Solution:</strong></p>
<p>Stars with initial masses between \\(\\sim 0.5\\,M_\\odot\\) and \\(\\sim 8\\,M_\\odot\\) never reach core temperatures high enough to fuse carbon. After the asymptotic giant branch (AGB) and planetary nebula phases, a \\(1.1\\,M_\\odot\\) G1 star leaves behind a degenerate carbon–oxygen <strong>White Dwarf</strong> (mass \\(\\approx 0.55\\text{--}0.60\\,M_\\odot\\)).</p>
<p><strong>Answer: (b)</strong></p>`
    },
    {
        uniqueId: "q19_22_usaaao_2017",
        id: "Q19-22",
        competition: "USAAAO",
        year: 2017,
        round: "First Round",
        module: "T4",
        moduleName: "Stellar Parameters and Spectral Classification",
        difficultyClass: "medium",
        icon: "fire",
        difficultyText: "4.2 / 10.0",
        title: "Binary Star Blackbody Spectra: Temperatures, Radii, Magnitudes & Distance",
        description: `The following graph shows spectral flux density as a function of wavelength for the 2 stars in a binary system. Assume that the stars are young and are comprised only of Hydrogen and a small amount of Helium. Moreover, assume that the stars can be treated as black bodies. Answer the following questions based on the graph. Take Wien's Displacement Constant to be \\(2.8978\\text{ mm}\\cdot\\text{K}\\). (The origin of the graph corresponds to zeroes for both wavelength and spectral flux density.)<br><br>
<img src="assets/img/USAAAO_2017/Q19-22_USAAAO_2017.jpeg" class="problem-diagram" onclick="window.openImageModal(this)" alt="Spectral flux density vs wavelength for two binary stars showing blackbody continua and hydrogen Balmer absorption lines"><br>
<strong>19.</strong> What are the surface temperatures of the 2 stars?<br>
(a) 4000 K, 8000 K &nbsp; (b) 6000 K, 8000 K &nbsp; (c) 3000 K, 4000 K &nbsp; (d) 9000 K, 12000 K &nbsp; (e) 5000 K, 12000 K<br><br>
<strong>20.</strong> What is the ratio of the radius of the hotter star to that of the colder star?<br>
(a) 1.7 &nbsp; (b) 1.3 &nbsp; (c) 0.8 &nbsp; (d) 0.7 &nbsp; (e) 0.6<br><br>
<strong>21.</strong> Given that the apparent magnitude of the system is 8.2, what is the apparent magnitude of the brighter star?<br>
(a) 8.4 &nbsp; (b) 8.7 &nbsp; (c) 8.9 &nbsp; (d) 9.0 &nbsp; (e) 9.2<br><br>
<strong>22.</strong> Assuming that the radius of the smaller star is 2 solar radii, what is the distance to the system?<br>
(a) 75 parsecs &nbsp; (b) 85 parsecs &nbsp; (c) 100 parsecs &nbsp; (d) 115 parsecs &nbsp; (e) 150 parsecs`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 20px;">Concept: Wavelength calibration using the hydrogen Balmer series, Wien's Law, peak spectral flux scaling (\\(F_{\\lambda,\\max} \\propto R^2 T^5\\)), composite binary magnitudes, and bolometric distance modulus.</p>
<img src="assets/img/figures/usaaao_fr/q19_22_usaaao_2017_sol.svg" alt="USAAAO 2017 Q19-22 Solution — Binary Star Blackbody Spectra: Temperatures, Radii, Magnitudes &amp; Distance" class="user-diagram" onclick="window.openImageModal(this)">
<p><strong>Solution:</strong></p>
<p><strong>Part 19 (Surface Temperatures via Balmer Calibration &amp; Wien's Law):</strong></p>
<p>The sharp absorption series converging toward the left is the hydrogen Balmer series (Balmer limit at \\(364.6\\text{ nm}\\)), with the strong isolated rightmost Balmer line being \\(\\text{H}\\alpha\\) at \\(\\lambda = 656.3\\text{ nm}\\), \\(\\text{H}\\beta\\) at \\(486.1\\text{ nm}\\), \\(\\text{H}\\gamma\\) at \\(434.0\\text{ nm}\\), and \\(\\text{H}\\delta\\) at \\(410.2\\text{ nm}\\). Measuring from the left origin along the horizontal grid:</p>
<ul>
    <li>\\(\\text{H}\\alpha\\) (\\(656.3\\text{ nm}\\)) sits at \\(x \\approx 13.1\\) grid units \\(\\implies 1\\text{ grid unit} \\approx 50\\text{ nm}\\).</li>
    <li>The hotter star peaks near \\(x \\approx 7.25\\text{ units} \\approx 362\\text{ nm}\\) (right beside the Balmer limit): \\(T_{\\text{hot}} = \\frac{2.8978 \\times 10^6\\text{ nm}\\cdot\\text{K}}{362\\text{ nm}} \\approx 8000\\text{ K}\\).</li>
    <li>The cooler star peaks near \\(x \\approx 9.65\\text{ units} \\approx 483\\text{ nm}\\) (just left of \\(\\text{H}\\beta\\)): \\(T_{\\text{cold}} = \\frac{2.8978 \\times 10^6\\text{ nm}\\cdot\\text{K}}{483\\text{ nm}} \\approx 6000\\text{ K}\\).</li>
</ul>
<p>Thus the two surface temperatures are <strong>6000 K and 8000 K</strong>.</p>
<p><strong>Part 20 (Radius Ratio from Peak Flux Heights):</strong></p>
<p>At the peak wavelength \\(\\lambda_{\\max} \\propto T^{-1}\\), Planck's law per unit wavelength scales as \\(B_\\lambda(\\lambda_{\\max}, T) \\propto \\lambda_{\\max}^{-5} \\propto T^5\\). Because both stars are at the same distance \\(d\\), their observed peak spectral flux densities satisfy \\(F_{\\lambda,\\max} \\propto R^2 T^5\\). Reading peak heights from the grid (\\(H_{\\text{hot}} \\approx 15.3\\) units, \\(H_{\\text{cold}} \\approx 9.7\\) units, so \\(H_{\\text{hot}} / H_{\\text{cold}} \\approx 1.58\\)):</p>
<p>$$ \\frac{R_{\\text{hot}}}{R_{\\text{cold}}} = \\sqrt{\\frac{H_{\\text{hot}}}{H_{\\text{cold}}} \\left(\\frac{T_{\\text{cold}}}{T_{\\text{hot}}}\\right)^5} = \\sqrt{1.58 \\left(\\frac{6000}{8000}\\right)^5} = \\sqrt{1.58 \\times 0.2373} \\approx 0.61 \\approx 0.6 $$</p>
<p><strong>Part 21 (Apparent Magnitude of the Brighter Star):</strong></p>
<p>The bolometric luminosity ratio of the two stars is:</p>
<p>$$ \\frac{L_{\\text{hot}}}{L_{\\text{cold}}} = \\left(\\frac{R_{\\text{hot}}}{R_{\\text{cold}}}\\right)^2 \\left(\\frac{T_{\\text{hot}}}{T_{\\text{cold}}}\\right)^4 = (0.6)^2 \\left(\\frac{8000}{6000}\\right)^4 = (0.36)(3.1605) \\approx 1.138 $$</p>
<p>So the hotter star is slightly brighter, contributing a fraction \\(f = \\frac{1.138}{1 + 1.138} = 0.532\\) of the total system flux. Its apparent magnitude is:</p>
<p>$$ m_{\\text{brighter}} = m_{\\text{sys}} - 2.5\\log_{10}(f) = 8.2 - 2.5\\log_{10}(0.532) = 8.2 + 0.68 = 8.88 \\approx 8.9 $$</p>
<p><strong>Part 22 (Distance to the System &amp; Official Key Erratum Note):</strong></p>
<p>Since \\(R_{\\text{hot}}/R_{\\text{cold}} = 0.6\\), the smaller star is the hotter star with \\(R_{\\text{hot}} = 2\\,R_\\odot\\) and \\(R_{\\text{cold}} = 2/0.6 = 3.333\\,R_\\odot\\). Using \\(T_\\odot = 5772\\text{ K}\\) and \\(M_{\\text{bol},\\odot} = 4.74\\):</p>
<p>$$ \\frac{L_{\\text{hot}}}{L_\\odot} = 2^2 \\left(\\frac{8000}{5772}\\right)^4 = 14.76, \\qquad \\frac{L_{\\text{cold}}}{L_\\odot} = (3.333)^2 \\left(\\frac{6000}{5772}\\right)^4 = 12.97 $$</p>
<p>$$ L_{\\text{tot}} = 27.73\\,L_\\odot \\implies M_{\\text{tot}} = 4.74 - 2.5\\log_{10}(27.73) = 1.13 $$</p>
<p>$$ d = 10 \\times 10^{(8.2 - 1.13)/5} \\approx 259\\text{ pc} $$</p>
<p><em>Official Solution Note:</em> The official 2017 USAAAO solution PDF explicitly keys <strong>(b) 85 parsecs</strong> while appending an author's note acknowledging the numbers in Q22 needed re-checking (a distance of \\(85\\text{ pc}\\) corresponds to \\(M_{\\text{tot}} \\approx 3.55\\), i.e., \\(L_{\\text{tot}} \\approx 3.0\\,L_\\odot\\), roughly \\(9\\times\\) smaller than the exact Stefan–Boltzmann luminosity for \\(R_{\\text{hot}} = 2\\,R_\\odot\\)).</p>
<p><strong>Answers:</strong><br>19. <strong>(b)</strong><br>20. <strong>(e)</strong><br>21. <strong>(c)</strong><br>22. <strong>(b) (Official Key) — <em>[Exact Stefan–Boltzmann calculation yields \\(d \\approx 259\\text{ pc}\\)]</em></strong></p>`
    },
    {
        uniqueId: "q23_usaaao_2017",
        id: "Q23",
        competition: "USAAAO",
        year: 2017,
        round: "First Round",
        module: "T12",
        moduleName: "Cosmology and the Structure of the Universe",
        difficultyClass: "theory",
        icon: "brain",
        difficultyText: "THEORY",
        title: "Observational Nature of the Cosmic Microwave Background",
        description: `Astronomers have observed the Cosmic Microwave Background (CMB) radiation. Which of these is a correct description of the CMB radiation we observe today?<br><br>
(a) Bright, uniform x-ray glow <br>
(b) Faint, uniform radio signal <br>
(c) Faint, uniform x-ray glow <br>
(d) Weak and patchy radio signal <br>
(e) Weak background of cosmic neutrinos`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 20px;">Concept: Thermal blackbody spectrum (\\(T_0 = 2.725\\text{ K}\\)) and extreme isotropy (\\(\\Delta T/T \\sim 10^{-5}\\)) of the CMB.</p>
<p><strong>Solution:</strong></p>
<p>Released at recombination (\\(z \\approx 1100\\)) and redshifted to \\(T_0 = 2.725\\text{ K}\\), the CMB peaks at microwave/millimeter-wave radio frequencies (\\(\\nu_{\\max} \\approx 160\\text{ GHz}\\), \\(\\lambda \\approx 1.1\\text{--}1.9\\text{ mm}\\)) and is isotropic to better than 1 part in \\(10^5\\) across the entire sky. It was originally discovered by Penzias and Wilson as a <strong>faint, uniform radio/microwave signal</strong>.</p>
<p><strong>Answer: (b)</strong></p>`
    },
    {
        uniqueId: "q24_usaaao_2017",
        id: "Q24",
        competition: "USAAAO",
        year: 2017,
        round: "First Round",
        module: "T12",
        moduleName: "Cosmology and the Structure of the Universe",
        difficultyClass: "theory",
        icon: "brain",
        difficultyText: "THEORY",
        title: "Chronological Sequence: Inflation, Recombination & Reionization",
        description: `Which is the correct chronological order of events?<br><br>
(a) Inflation, Recombination, Reionization <br>
(b) Recombination, Reionization, Inflation <br>
(c) Inflation, Reionization, Recombination <br>
(d) Reionization, Recombination, Inflation <br>
(e) Recombination, Inflation, Reionization`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 20px;">Concept: Early-universe and cosmic-dawn chronology.</p>
<p><strong>Solution:</strong></p>
<ol>
    <li><strong>Inflation:</strong> Exponential expansion at \\(t \\sim 10^{-36}\\text{--}10^{-32}\\text{ s}\\).</li>
    <li><strong>Recombination:</strong> Free electrons and protons combine into neutral hydrogen at \\(t \\approx 380{,}000\\text{ yr}\\) (\\(z \\approx 1100\\)), releasing the CMB.</li>
    <li><strong>Reionization:</strong> Ultraviolet radiation from the first stars, galaxies, and quasars reionizes the intergalactic neutral hydrogen at \\(t \\sim 150\\text{ Myr to } 1\\text{ Gyr}\\) (\\(z \\approx 15 \\to 6\\)).</li>
</ol>
<p><strong>Answer: (a)</strong></p>`
    },
    {
        uniqueId: "q25_usaaao_2017",
        id: "Q25",
        competition: "USAAAO",
        year: 2017,
        round: "First Round",
        module: "T12",
        moduleName: "Cosmology and the Structure of the Universe",
        difficultyClass: "easy",
        icon: "bolt",
        difficultyText: "1.4 / 10.0",
        title: "Hubble Constant from Edwin Hubble's 1929 Paper",
        description: `Edwin Hubble published in 1929 the paper “A Relation Between Distance and Extragalactic Nebulae” explaining his find that there exists a linear relationship between the radial velocities and distances for extragalactic objects. In the following graph you can see his data used in the paper. The units for the velocity are in km/s (notice the “/s” is missing from his original graph). What is the value for the Hubble constant that he derived from this data? Use the linear fit to the data marked with the continuous line to derive your estimation.<br><br>
<img src="assets/img/USAAAO_2017/Q25_USAAAO_2017.jpeg" class="problem-diagram" onclick="window.openImageModal(this)" alt="Edwin Hubble 1929 Velocity-Distance Relation among Extra-Galactic Nebulae"><br>
(a) 500 km/s/pc <br>
(b) 72 km/s/Mpc <br>
(c) 500 km/s/Mpc <br>
(d) 50 km/s/Mpc <br>
(e) 67 km/s/Mpc`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 20px;">Concept: Reading the slope \\(H_0 = \\Delta v / \\Delta d\\) of Hubble's original 1929 velocity–distance linear fit.</p>
<p><strong>Solution:</strong></p>
<p>Reading two points directly along the solid linear fit in Figure 1:</p>
<ul>
    <li>At \\(d = 0\\), \\(v = 0\\text{ km/s}\\).</li>
    <li>At \\(d = 10^6\\text{ pc} = 1\\text{ Mpc}\\), \\(v \\approx 500\\text{ km/s}\\) (and at \\(d = 2 \\times 10^6\\text{ pc} = 2\\text{ Mpc}\\), \\(v \\approx 1000\\text{ km/s}\\)).</li>
</ul>
<p>Taking the slope:</p>
<p>$$ H_0 = \\frac{1000\\text{ km/s} - 0}{2\\text{ Mpc} - 0} = 500\\text{ km/s/Mpc} $$</p>
<p><em>(Historical note: Hubble's value was \\(\\sim 7\\times\\) larger than today's \\(\\approx 67\\text{--}73\\text{ km/s/Mpc}\\) primarily because Population I and II Cepheids had not yet been distinguished, systematically underestimating extragalactic distances.)</em></p>
<p><strong>Answer: (c)</strong></p>`
    },
    {
        uniqueId: "q26_usaaao_2017",
        id: "Q26",
        competition: "USAAAO",
        year: 2017,
        round: "First Round",
        module: "T3",
        moduleName: "Astronomical Instrumentation",
        difficultyClass: "theory",
        icon: "brain",
        difficultyText: "THEORY",
        title: "Improving the Angular Resolution of a Radio Interferometer",
        description: `An astronomical interferometer is an array of separate radio telescope antennas that work together as a single telescope. Which of the following upgrades to your telescope setup will improve its resolving power <strong>the most</strong>?<br><br>
(a) Increasing the baseline (or distance between the telescopes) <br>
(b) Increasing the number of telescopes per unit area <br>
(c) Increasing the diameter of each telescope <br>
(d) Increasing the electrical power supplied to each telescope <br>
(e) Decreasing the baseline (or distance between the telescopes)`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 20px;">Concept: Synthesized beam angular resolution \\(\\theta \\approx \\lambda / B\\) of an astronomical interferometer.</p>
<p><strong>Solution:</strong></p>
<p>The angular resolution of a two-element or multi-element interferometer is governed by the maximum separation (baseline \\(B\\)) between antennas:</p>
<p>$$ \\theta \\approx \\frac{\\lambda}{B} $$</p>
<p>Increasing individual dish diameters or adding dishes per unit area increases collecting area (sensitivity) and \\(uv\\)-plane coverage, but <strong>increasing the baseline \\(B\\)</strong> directly shrinks \\(\\theta\\) and improves resolving power the most.</p>
<p><strong>Answer: (a)</strong></p>`
    },
    {
        uniqueId: "q27_usaaao_2017",
        id: "Q27",
        competition: "USAAAO",
        year: 2017,
        round: "First Round",
        module: "T3",
        moduleName: "Astronomical Instrumentation",
        difficultyClass: "easy",
        icon: "bolt",
        difficultyText: "1.3 / 10.0",
        title: "Diffraction Limit of a 4.5 m Telescope at 1.2 μm (Voided)",
        description: `<em>[VOIDED ON OFFICIAL EXAM]</em> What is the diffraction limit of a 4.5-meter telescope if we are measuring at a wavelength of \\(1.2\\,\\mu\\text{m}\\)?<br><br>
(a) \\(1.5 \\times 10^{-5}\\text{ arcsec}\\) <br>
(b) \\(1.9 \\times 10^{-5}\\text{ arcsec}\\) <br>
(c) \\(2.2 \\times 10^{-5}\\text{ arcsec}\\) <br>
(d) \\(1.5 \\times 10^{-4}\\text{ arcsec}\\) <br>
(e) \\(1.9 \\times 10^{-6}\\text{ arcsec}\\)`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 20px;">Concept: Rayleigh diffraction criterion \\(\\theta = 1.22\\lambda/D\\) and radian-to-degree-to-arcsecond unit conversion.</p>
<p><strong>Solution:</strong></p>
<p>For \\(D = 4.5\\text{ m}\\) and \\(\\lambda = 1.2 \\times 10^{-6}\\text{ m}\\):</p>
<p>$$ \\theta = 1.22 \\frac{\\lambda}{D} = 1.22 \\frac{1.2 \\times 10^{-6}\\text{ m}}{4.5\\text{ m}} = 3.253 \\times 10^{-7}\\text{ rad} $$</p>
<p>Converting to degrees and arcseconds:</p>
<p>$$ \\theta = 3.253 \\times 10^{-7} \\times \\frac{180^\\circ}{\\pi} = 1.864 \\times 10^{-5}\\text{ degrees} \\approx 1.9 \\times 10^{-5}\\text{ degrees} $$</p>
<p>$$ \\theta = 1.864 \\times 10^{-5}\\text{ deg} \\times 3600''/\\text{deg} = 0.0671'' \\approx 0.07\\text{ arcsec} $$</p>
<p><strong>Why this question was officially voided:</strong> Option (b) printed \\(1.9 \\times 10^{-5}\\text{ arcsec}\\) instead of \\(1.9 \\times 10^{-5}\\text{ degrees}\\) (off by a factor of 3600 from the true value \\(0.067\\text{ arcsec}\\)). USAAAO therefore excluded Question 27 from grading.</p>
<p><strong>Answer: VOIDED — Intended (b) in degrees (\\(1.86 \\times 10^{-5}\\text{ deg} = 0.067\\text{ arcsec}\\))</strong></p>`
    },
    {
        uniqueId: "q28_usaaao_2017",
        id: "Q28",
        competition: "USAAAO",
        year: 2017,
        round: "First Round",
        module: "T1",
        moduleName: "Positional Astronomy and Celestial Mechanics",
        difficultyClass: "theory",
        icon: "brain",
        difficultyText: "THEORY",
        title: "Solar Depression Angles for Civil, Nautical & Astronomical Twilight",
        description: `Choose the values \\((x, y, z)\\) that would best complete the descriptions below for the 3 different types of twilights:<br>
i) civil twilight, when the Sun is \\(x^\\circ\\) below the horizon. We can start to see the brightest stars and the sea horizon can be clearly seen. At this point it becomes hard to read outdoors without artificial light.<br>
ii) nautical twilight, when the Sun is \\(y^\\circ\\) below the horizon. It is too dark to see the sea horizon and you can no longer make altitude measurements for navigation using the horizon as a reference.<br>
iii) astronomical twilight, when the Sun is \\(z^\\circ\\) below the horizon. Scattered sunlight becomes less than the average starlight and it is about the same brightness as the aurora or zodiacal light.<br><br>
(a) Civil twilight - \\(5^\\circ\\), nautical twilight - \\(10^\\circ\\), astronomical twilight - \\(15^\\circ\\) <br>
(b) Civil twilight - \\(6^\\circ\\), nautical twilight - \\(12^\\circ\\), astronomical twilight - \\(18^\\circ\\) <br>
(c) Civil twilight - \\(3^\\circ\\), nautical twilight - \\(6^\\circ\\), astronomical twilight - \\(9^\\circ\\) <br>
(d) Civil twilight - \\(12^\\circ\\), nautical twilight - \\(6^\\circ\\), astronomical twilight - \\(18^\\circ\\) <br>
(e) Civil twilight - \\(10^\\circ\\), nautical twilight - \\(20^\\circ\\), astronomical twilight - \\(30^\\circ\\)`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 20px;">Concept: Standard astronomical definitions of twilight thresholds by solar altitude below the geometric horizon.</p>
<img src="assets/img/figures/usaaao_fr/q28_usaaao_2017_sol.svg" alt="USAAAO 2017 Q28 Solution — Solar Depression Angles for Civil, Nautical &amp; Astronomical Twilight" class="user-diagram" onclick="window.openImageModal(this)">
<p><strong>Solution:</strong></p>
<p>By universal astronomical convention, the three twilight regimes correspond to increments of \\(6^\\circ\\) of solar depression below the horizon:</p>
<ul>
    <li><strong>Civil twilight:</strong> \\(0^\\circ\\) to \\(-6^\\circ\\)</li>
    <li><strong>Nautical twilight:</strong> \\(-6^\\circ\\) to \\(-12^\\circ\\)</li>
    <li><strong>Astronomical twilight:</strong> \\(-12^\\circ\\) to \\(-18^\\circ\\) (full astronomical darkness begins when \\(h_\\odot < -18^\\circ\\))</li>
</ul>
<p><strong>Answer: (b)</strong></p>`
    },
    {
        uniqueId: "q29_usaaao_2017",
        id: "Q29",
        competition: "USAAAO",
        year: 2017,
        round: "First Round",
        module: "O1",
        moduleName: "Blind Map Practice",
        difficultyClass: "theory",
        icon: "brain",
        difficultyText: "THEORY",
        title: "Host Constellation of the Small Magellanic Cloud",
        description: `The Small Magellanic Cloud is located in the southeast corner of which of the following constellations?<br><br>
(a) Orion <br>
(b) Ophiuchus <br>
(c) Crux <br>
(d) Draco <br>
(e) Tucana`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 20px;">Concept: Southern circumpolar constellations and Milky Way satellite galaxies.</p>
<p><strong>Solution:</strong></p>
<p>The <strong>Small Magellanic Cloud (SMC)</strong> lies at \\(\\text{RA} \\approx 0^{\\text{h}}53^{\\text{m}},\\ \\delta \\approx -72.8^\\circ\\), in the southeastern portion of the southern constellation <strong>Tucana</strong> (right beside the bright globular cluster 47 Tucanae). (By contrast, the Large Magellanic Cloud straddles Dorado and Mensa.)</p>
<p><strong>Answer: (e)</strong></p>`
    },
    {
        uniqueId: "q30_usaaao_2017",
        id: "Q30",
        competition: "USAAAO",
        year: 2017,
        round: "First Round",
        module: "O1",
        moduleName: "Blind Map Practice",
        difficultyClass: "easy",
        icon: "bolt",
        difficultyText: "1.4 / 10.0",
        title: "North Celestial Pole Precession in 10,000 CE",
        description: `Due to the precession of the equinoxes, the north and south celestial poles trace out circles on the celestial sphere with a period of about 25,700 years. The circle traced by the North Celestial Pole is shown in the picture below. At the moment, Polaris is within one degree of the North Celestial Pole and this is why it is also called the North Star. Based on the picture below, which star of magnitude \\(\\sim 1\\) will be closest to the North Celestial Pole in the year 10000 CE?<br><br>
<img src="assets/img/USAAAO_2017/Q30_USAAAO_2017.jpeg" class="problem-diagram" onclick="window.openImageModal(this)" alt="Precession circle of the North Celestial Pole from -10000 to +14000 CE (Credit: Tauʻolunga)"><br>
(a) Vega <br>
(b) Deneb <br>
(c) Thuban <br>
(d) Eltanin <br>
(e) Alderamin`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 20px;">Concept: Axial precession of the North Celestial Pole around the North Ecliptic Pole (\\(23.4^\\circ\\) radius, \\(25{,}772\\text{ yr}\\) period) and bright northern-sky star identification.</p>
<p><strong>Solution:</strong></p>
<p>Following the precession circle counterclockwise from \\(+2000\\) (Polaris, \\(\\alpha\\) UMi) through Cepheus (\\(+6000\\) to \\(+8000\\), near Alderamin, \\(V = 2.45\\)), the North Celestial Pole arrives at <strong>\\(+10000\\)</strong> directly alongside the bright first-magnitude star of Cygnus (\\(\\alpha\\) Cygni, <strong>Deneb</strong>, \\(V = +1.25\\)), before continuing to \\(+14000\\) near Vega (\\(\\alpha\\) Lyrae, \\(V = +0.03\\)).</p>
<p><em>(Check magnitudes &amp; epochs: Thuban was pole star around 2800 BCE; Alderamin is magnitude 2.45 around 7500 CE; Deneb is magnitude 1.25 closest at 10,000 CE; Vega is closest around 13,700–14,000 CE.)</em></p>
<p><strong>Answer: (b)</strong></p>`
    },
    {
        uniqueId: "q31_usaaao_2017",
        id: "Q31",
        competition: "USAAAO",
        year: 2017,
        round: "First Round",
        module: "O1",
        moduleName: "Blind Map Practice",
        difficultyClass: "theory",
        icon: "brain",
        difficultyText: "THEORY",
        title: "The 13th Ecliptic Constellation",
        description: `What is the 13th constellation that crosses the ecliptic, which is not included in the 12 zodiacal constellations?<br><br>
(a) Corona Borealis <br>
(b) Ophiuchus <br>
(c) Pegasus <br>
(d) Aquila <br>
(e) Caelum`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 20px;">Concept: Modern IAU constellation boundaries along the ecliptic.</p>
<p><strong>Solution:</strong></p>
<p>Under the 1930 IAU constellation boundaries, the ecliptic passes through 13 constellations. Between Scorpius and Sagittarius (roughly November 29 to December 18 each year), the Sun traverses the southern foot of <strong>Ophiuchus</strong> (the Serpent Bearer), the 13th ecliptic constellation omitted from the traditional 12-sign Zodiac.</p>
<p><strong>Answer: (b)</strong></p>`
    }
];
