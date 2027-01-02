// js/data/usaaao_2016.js
export const usaaao_2016 = [
    {
        uniqueId: "q1_usaaao_2016",
        id: "Q1",
        competition: "USAAAO",
        year: 2016,
        round: "First Round",
        module: "T4",
        moduleName: "Stellar Parameters and Spectral Classification",
        difficultyClass: "easy",
        icon: "bolt",
        difficultyText: "1.2 / 10.0",
        title: "RR Lyrae Standard Candle Distance",
        description: `All RR Lyrae variables have an absolute magnitude \\(M\\) of approximately 0.75. If an RR Lyrae star is observed with an apparent magnitude of 16.0, what is the distance to the star in kpc?<br><br>
(a) 11.2 kpc <br>
(b) 17.6 kpc <br>
(c) 27.3 kpc <br>
(d) 36.5 kpc <br>
(e) 47.7 kpc`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 20px;">Concept: Standard candle distance determination using the distance modulus (neglecting extinction).</p>
<p><strong>Solution:</strong></p>
<p>From the distance modulus equation \\(m - M = 5\\log_{10}(d / 10\\text{ pc})\\):</p>
<p>$$ d = 10 \\times 10^{(m - M)/5}\\text{ pc} = 10 \\times 10^{(16.0 - 0.75)/5}\\text{ pc} = 10 \\times 10^{3.05}\\text{ pc} = 11{,}220\\text{ pc} \\approx 11.2\\text{ kpc} $$</p>
<p><strong>Answer: (a)</strong></p>`
    },
    {
        uniqueId: "q2_usaaao_2016",
        id: "Q2",
        competition: "USAAAO",
        year: 2016,
        round: "First Round",
        module: "T1",
        moduleName: "Positional Astronomy and Celestial Mechanics",
        difficultyClass: "easy",
        icon: "bolt",
        difficultyText: "1.7 / 10.0",
        title: "Area Swept by an Elliptical Planetary Orbit",
        description: `If the closest distance from a planet to its host star is 1.50 AU and its farthest distance from its host star is 4.50 AU, what is the area that this planet sweeps out over the course of a full orbit (in \\(\\text{AU}^2\\))?<br><br>
(a) \\(6.00\\pi\\) <br>
(b) \\(3.50\\pi\\) <br>
(c) \\(1.50\\pi\\) <br>
(d) \\(6.75\\pi\\) <br>
(e) \\(4.50\\pi\\)
<img src="assets/img/figures/usaaao_fr/q2_usaaao_2016_desc.svg" alt="USAAAO 2016 Q2 Setup — Area Swept by an Elliptical Planetary Orbit" class="user-diagram" onclick="window.openImageModal(this)">`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 20px;">Concept: Geometry of an elliptical orbit; semi-major axis \\(a = (r_p + r_a)/2\\), semi-minor axis \\(b = \\sqrt{r_p r_a}\\), and area \\(A = \\pi a b\\).</p>
<img src="assets/img/figures/usaaao_fr/q2_usaaao_2016_sol.svg" alt="USAAAO 2016 Q2 Solution — Area Swept by an Elliptical Planetary Orbit" class="user-diagram" onclick="window.openImageModal(this)">
<p><strong>Solution:</strong></p>
<p>Given perihelion \\(r_p = a(1-e) = 1.50\\text{ AU}\\) and aphelion \\(r_a = a(1+e) = 4.50\\text{ AU}\\):</p>
<p>$$ a = \\frac{r_p + r_a}{2} = \\frac{1.50 + 4.50}{2} = 3.00\\text{ AU} $$</p>
<p>$$ b = a\\sqrt{1 - e^2} = \\sqrt{r_p r_a} = \\sqrt{(1.50)(4.50)} = \\sqrt{6.75} = \\frac{3\\sqrt{3}}{2} \\approx 2.598\\text{ AU} $$</p>
<p>The exact area enclosed by the elliptical orbit is therefore:</p>
<p>$$ A = \\pi a b = \\pi (3.00)\\left(\\frac{3\\sqrt{3}}{2}\\right) = 4.5\\sqrt{3}\\,\\pi \\approx 7.794\\pi\\text{ AU}^2 $$</p>
<p><em>Official Answer Key Note:</em> The exact value \\(7.79\\pi\\text{ AU}^2\\) is absent from the five printed choices. The official 2016 USAAAO key lists <strong>(a) \\(6.00\\pi\\)</strong> (which results if one mistakenly sets \\(b \\approx 2\\text{ AU}\\) or computes \\(\\pi(r_p + r_a)\\); choice (d) \\(6.75\\pi\\) equals \\(\\pi r_p r_a = \\pi b^2\\)).</p>
<p><strong>Answer: (a) (Official Key) — <em>[Exact analytical ellipse area: \\(4.5\\sqrt{3}\\,\\pi \\approx 7.79\\pi\\text{ AU}^2\\)]</em></strong></p>`
    },
    {
        uniqueId: "q3_usaaao_2016",
        id: "Q3",
        competition: "USAAAO",
        year: 2016,
        round: "First Round",
        module: "T9",
        moduleName: "Planetary Systems and Formation",
        difficultyClass: "easy",
        icon: "bolt",
        difficultyText: "1.2 / 10.0",
        title: "Companion Radius from Transit Depth",
        description: `A star exhibits periodic variations in brightness suggestive of a transiting companion. If the minimum stellar flux is 98.2% of the uneclipsed flux, what is the radius of the companion, in stellar radii, assuming the companion is not emitting?<br><br>
(a) 0.018 stellar radii <br>
(b) 0.134 stellar radii <br>
(c) 0.268 stellar radii <br>
(d) 0.974 stellar radii <br>
(e) 0.982 stellar radii`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 20px;">Concept: Fractional photometric transit depth \\(\\Delta F / F = (R_p / R_*)^2\\) for a dark transiting body across a uniformly bright stellar disk.</p>
<img src="assets/img/figures/usaaao_fr/q3_usaaao_2016_sol.svg" alt="USAAAO 2016 Q3 Solution — Companion Radius from Transit Depth" class="user-diagram" onclick="window.openImageModal(this)">
<p><strong>Solution:</strong></p>
<p>The fractional drop in flux during full transit is:</p>
<p>$$ \\frac{\\Delta F}{F} = 1 - 0.982 = 0.018 = \\left(\\frac{R_p}{R_*}\\right)^2 $$</p>
<p>Taking the square root:</p>
<p>$$ \\frac{R_p}{R_*} = \\sqrt{0.018} \\approx 0.1342 \\approx 0.134\\text{ stellar radii} $$</p>
<p><strong>Answer: (b)</strong></p>`
    },
    {
        uniqueId: "q4_usaaao_2016",
        id: "Q4",
        competition: "USAAAO",
        year: 2016,
        round: "First Round",
        module: "T1",
        moduleName: "Positional Astronomy and Celestial Mechanics",
        difficultyClass: "easy",
        icon: "bolt",
        difficultyText: "1.8 / 10.0",
        title: "Lunar Launch Velocity into an Elliptical Orbit",
        description: `Suppose you are on the surface of the Moon, and you want to launch an object into an elliptic orbit with a perilune of 1 lunar radius and apolune of 7 lunar radii. Given that the moon has a mass of \\(7.44 \\times 10^{22}\\text{ kg}\\) and a radius of \\(1.74 \\times 10^3\\text{ km}\\), with what speed will you have to launch the object?<br><br>
(a) 1.69 km/s <br>
(b) 2.06 km/s <br>
(c) 2.23 km/s <br>
(d) 3.38 km/s <br>
(e) 4.67 km/s
<img src="assets/img/figures/usaaao_fr/q4_usaaao_2016_desc.svg" alt="USAAAO 2016 Q4 Setup — Lunar Launch Velocity into an Elliptical Orbit" class="user-diagram" onclick="window.openImageModal(this)">`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 20px;">Concept: Applying the vis-viva equation at perilune for a surface-launched elliptical transfer orbit.</p>
<img src="assets/img/figures/usaaao_fr/q4_usaaao_2016_sol.svg" alt="USAAAO 2016 Q4 Solution — Lunar Launch Velocity into an Elliptical Orbit" class="user-diagram" onclick="window.openImageModal(this)">
<p><strong>Solution:</strong></p>
<p>The semi-major axis of an ellipse with perilune \\(r_p = R_M\\) and apolune \\(r_a = 7 R_M\\) is:</p>
<p>$$ a = \\frac{r_p + r_a}{2} = \\frac{R_M + 7 R_M}{2} = 4 R_M $$</p>
<p>By the vis-viva equation at launch (\\(r = r_p = R_M\\)):</p>
<p>$$ v_p = \\sqrt{G M_M \\left(\\frac{2}{R_M} - \\frac{1}{4 R_M}\\right)} = \\sqrt{\\frac{7 G M_M}{4 R_M}} $$</p>
<p>Substituting \\(G = 6.6743 \\times 10^{-11}\\text{ m}^3\\text{kg}^{-1}\\text{s}^{-2}\\), \\(M_M = 7.44 \\times 10^{22}\\text{ kg}\\), and \\(R_M = 1.74 \\times 10^6\\text{ m}\\):</p>
<p>$$ v_p = \\sqrt{\\frac{7(6.6743 \\times 10^{-11})(7.44 \\times 10^{22})}{4(1.74 \\times 10^6)}} = \\sqrt{4.994 \\times 10^6}\\text{ m/s} \\approx 2235\\text{ m/s} \\approx 2.23\\text{ km/s} $$</p>
<p><strong>Answer: (c)</strong></p>`
    },
    {
        uniqueId: "q5_usaaao_2016",
        id: "Q5",
        competition: "USAAAO",
        year: 2016,
        round: "First Round",
        module: "T10",
        moduleName: "Galactic Structure",
        difficultyClass: "easy",
        icon: "bolt",
        difficultyText: "1.9 / 10.0",
        title: "Minimum Bound Mass of a Galaxy",
        description: `Estimate the minimum mass of a galaxy with a radius of 40,000 ly if stars at the edge of the galaxy orbit with a velocity of 50 km/s. Assume there is no dark matter in the galaxy. Answers are given in solar masses, with \\(1\\text{ solar mass} = 1.99 \\times 10^{30}\\text{ kg}\\).<br><br>
(a) \\(6.87 \\times 10^8\\) <br>
(b) \\(3.57 \\times 10^9\\) <br>
(c) \\(4.21 \\times 10^{11}\\) <br>
(d) \\(9.69 \\times 10^{12}\\) <br>
(e) \\(4.37 \\times 10^{13}\\)`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 20px;">Concept: Gravitational binding criterion—the minimum enclosed mass required to keep stars moving at speed \\(v\\) at radius \\(R\\) gravitationally bound (\\(v \\le v_{\\text{esc}}\\)).</p>
<img src="assets/img/figures/usaaao_fr/q5_usaaao_2016_sol.svg" alt="USAAAO 2016 Q5 Solution — Minimum Bound Mass of a Galaxy" class="user-diagram" onclick="window.openImageModal(this)">
<p><strong>Solution:</strong></p>
<p>For stars at radius \\(R = 40{,}000\\text{ ly} = 40{,}000 \\times 9.4607 \\times 10^{15}\\text{ m} = 3.7843 \\times 10^{20}\\text{ m}\\) moving at speed \\(v = 50\\text{ km/s} = 5.0 \\times 10^4\\text{ m/s}\\) to remain gravitationally bound to the galaxy, their speed cannot exceed the local escape velocity:</p>
<p>$$ v \\le v_{\\text{esc}} = \\sqrt{\\frac{2 G M}{R}} \\implies M_{\\min} = \\frac{v^2 R}{2 G} $$</p>
<p>Substituting the numerical values:</p>
<p>$$ M_{\\min} = \\frac{(5.0 \\times 10^4\\text{ m/s})^2 (3.7843 \\times 10^{20}\\text{ m})}{2(6.6743 \\times 10^{-11}\\text{ m}^3\\text{kg}^{-1}\\text{s}^{-2})} = 7.087 \\times 10^{39}\\text{ kg} $$</p>
<p>Converting to solar masses (\\(1\\,M_\\odot = 1.99 \\times 10^{30}\\text{ kg}\\)):</p>
<p>$$ \\frac{M_{\\min}}{M_\\odot} = \\frac{7.087 \\times 10^{39}}{1.99 \\times 10^{30}} = 3.56 \\times 10^9 \\approx 3.57 \\times 10^9\\,M_\\odot $$</p>
<p><em>(Note: A circular orbit would require twice as much mass, \\(v^2 R / G = 7.12 \\times 10^9\\,M_\\odot\\); the minimum bound mass comes from the parabolic escape threshold.)</em></p>
<p><strong>Answer: (b)</strong></p>`
    },
    {
        uniqueId: "q6_usaaao_2016",
        id: "Q6",
        competition: "USAAAO",
        year: 2016,
        round: "First Round",
        module: "T10",
        moduleName: "Galactic Structure",
        difficultyClass: "easy",
        icon: "bolt",
        difficultyText: "1.5 / 10.0",
        title: "Globular Cluster Mass from Escape Velocity",
        description: `Estimate the mass of an old globular cluster if the escape velocity at the edge of the cluster is 8.5 km/s. The cluster is made up of red stars that are all around \\(\\frac{1}{2}\\) of the mass of the sun. The cluster has a radius of 100 pc. Answers are given in solar masses.<br><br>
(a) \\(1.2 \\times 10^4\\) <br>
(b) \\(6.8 \\times 10^4\\) <br>
(c) \\(3.1 \\times 10^5\\) <br>
(d) \\(5.6 \\times 10^5\\) <br>
(e) \\(8.4 \\times 10^5\\)`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 20px;">Concept: Determining total cluster mass directly from escape velocity at the outer boundary (independent of individual stellar mass).</p>
<p><strong>Solution:</strong></p>
<p>By Newton's shell theorem, the escape velocity at the outer radius \\(R = 100\\text{ pc} = 3.0857 \\times 10^{18}\\text{ m}\\) of a spherically symmetric cluster of total mass \\(M\\) is \\(v_{\\text{esc}} = \\sqrt{2GM/R}\\). Solving for \\(M\\):</p>
<p>$$ M = \\frac{v_{\\text{esc}}^2 R}{2G} = \\frac{(8500\\text{ m/s})^2 (3.0857 \\times 10^{18}\\text{ m})}{2(6.6743 \\times 10^{-11}\\text{ m}^3\\text{kg}^{-1}\\text{s}^{-2})} = 1.670 \\times 10^{36}\\text{ kg} $$</p>
<p>Dividing by \\(M_\\odot = 1.9885 \\times 10^{30}\\text{ kg}\\):</p>
<p>$$ \\frac{M}{M_\\odot} = \\frac{1.670 \\times 10^{36}}{1.9885 \\times 10^{30}} \\approx 8.40 \\times 10^5\\,M_\\odot $$</p>
<p>(The individual stellar mass of \\(0.5\\,M_\\odot\\) is extra information that would only be needed to compute the number of stars \\(N \\approx 1.7 \\times 10^6\\).)</p>
<p><strong>Answer: (e)</strong></p>`
    },
    {
        uniqueId: "q7_usaaao_2016",
        id: "Q7",
        competition: "USAAAO",
        year: 2016,
        round: "First Round",
        module: "T1",
        moduleName: "Positional Astronomy and Celestial Mechanics",
        difficultyClass: "easy",
        icon: "bolt",
        difficultyText: "2.1 / 10.0",
        title: "Geostationary Transfer Orbit Injection Delta-V",
        description: `What delta \\(V\\) must an earth orbiting spacecraft apply to transfer from a 200 km parking orbit to a transfer orbit with an apogee 35,786 km above the earth's surface? (The earth has a mass of \\(5.972 \\times 10^{24}\\text{ kg}\\) and a radius of 6371 km.)<br><br>
(a) 2331 m/s <br>
(b) 2441 m/s <br>
(c) 2543 m/s <br>
(d) 2778 m/s <br>
(e) 2846 m/s
<img src="assets/img/figures/usaaao_fr/q7_usaaao_2016_desc.svg" alt="USAAAO 2016 Q7 Setup — Geostationary Transfer Orbit Injection Delta-V" class="user-diagram" onclick="window.openImageModal(this)">`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 20px;">Concept: First impulsive burn \\(\\Delta v_1\\) of a Hohmann transfer from a circular low-Earth parking orbit to a geostationary transfer orbit (GTO).</p>
<img src="assets/img/figures/usaaao_fr/q7_usaaao_2016_sol.svg" alt="USAAAO 2016 Q7 Solution — Geostationary Transfer Orbit Injection Delta-V" class="user-diagram" onclick="window.openImageModal(this)">
<p><strong>Solution:</strong></p>
<p><strong>Step 1: Compute orbital radii and transfer semi-major axis</strong></p>
<ul>
    <li>Perigee radius: \\(r_1 = R_E + h_1 = 6371 + 200 = 6571\\text{ km} = 6.571 \\times 10^6\\text{ m}\\)</li>
    <li>Apogee radius: \\(r_2 = R_E + h_2 = 6371 + 35786 = 42157\\text{ km} = 4.2157 \\times 10^7\\text{ m}\\)</li>
    <li>Transfer semi-major axis: \\(a_t = \\frac{r_1 + r_2}{2} = 24364\\text{ km} = 2.4364 \\times 10^7\\text{ m}\\)</li>
    <li>Gravitational parameter: \\(\\mu = G M_E = (6.6743 \\times 10^{-11})(5.972 \\times 10^{24}) = 3.9859 \\times 10^{14}\\text{ m}^3/\\text{s}^2\\)</li>
</ul>
<p><strong>Step 2: Compute circular velocity and transfer perigee velocity</strong></p>
<p>$$ v_{c1} = \\sqrt{\\frac{\\mu}{r_1}} = \\sqrt{\\frac{3.9859 \\times 10^{14}}{6.571 \\times 10^6}} = 7788.4\\text{ m/s} $$</p>
<p>$$ v_{p} = \\sqrt{\\mu\\left(\\frac{2}{r_1} - \\frac{1}{a_t}\\right)} = \\sqrt{3.9859 \\times 10^{14}\\left(\\frac{2}{6.571 \\times 10^6} - \\frac{1}{2.4364 \\times 10^7}\\right)} = 10244.8\\text{ m/s} $$</p>
<p>$$ \\Delta v = v_p - v_{c1} = 10244.8 - 7788.4 = 2456.4\\text{ m/s} $$</p>
<p><em>Official Answer Key Note:</em> The exact Hohmann injection burn is \\(2456\\text{ m/s}\\) (closest numerically to <strong>(b) 2441 m/s</strong>), whereas the official 2016 USAAAO key lists <strong>(c) 2543 m/s</strong> (likely due to digit transposition / rounding during key creation).</p>
<p><strong>Answer: (c) (Official Key) — <em>[Exact vis-viva calculation gives \\(\\Delta v = 2456\\text{ m/s}\\), closest to (b) 2441 m/s]</em></strong></p>`
    },
    {
        uniqueId: "q8_usaaao_2016",
        id: "Q8",
        competition: "USAAAO",
        year: 2016,
        round: "First Round",
        module: "T1",
        moduleName: "Positional Astronomy and Celestial Mechanics",
        difficultyClass: "easy",
        icon: "bolt",
        difficultyText: "1.4 / 10.0",
        title: "Conic Section Orbit Classification at 100 AU",
        description: `Suppose a probe has a velocity of 20 km/s when it's 100 AU away from the Sun. What type of orbit is the probe on? The Sun has a mass of \\(1.99 \\times 10^{30}\\text{ kg}\\).<br><br>
(a) Hyperbolic <br>
(b) Parabolic <br>
(c) Elliptic <br>
(d) All of the above <br>
(e) None of the above`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 20px;">Concept: Comparing local orbital speed against local solar escape velocity to classify a conic-section trajectory.</p>
<img src="assets/img/figures/usaaao_fr/q8_usaaao_2016_sol.svg" alt="USAAAO 2016 Q8 Solution — Conic Section Orbit Classification at 100 AU" class="user-diagram" onclick="window.openImageModal(this)">
<p><strong>Solution:</strong></p>
<p>At heliocentric distance \\(r = 100\\text{ AU} = 1.496 \\times 10^{13}\\text{ m}\\), the solar escape velocity is:</p>
<p>$$ v_{\\text{esc}} = \\sqrt{\\frac{2 G M_\\odot}{r}} = \\sqrt{\\frac{2(6.6743 \\times 10^{-11})(1.99 \\times 10^{30})}{1.496 \\times 10^{13}}} = 4214\\text{ m/s} \\approx 4.21\\text{ km/s} $$</p>
<p>(Equivalently, since \\(v_{\\text{esc}}(1\\text{ AU}) = 42.1\\text{ km/s}\\) and \\(v_{\\text{esc}} \\propto r^{-1/2}\\), at \\(100\\text{ AU}\\) it drops by a factor of \\(10\\) to \\(4.21\\text{ km/s}\\).)</p>
<p>Since the probe's speed \\(v = 20\\text{ km/s} > v_{\\text{esc}} = 4.21\\text{ km/s}\\), its specific orbital energy \\(\\mathcal{E} = \\frac{1}{2}v^2 - \\frac{GM_\\odot}{r} > 0\\), placing it on an unbound <strong>hyperbolic</strong> escape trajectory.</p>
<p><strong>Answer: (a)</strong></p>`
    },
    {
        uniqueId: "q9_usaaao_2016",
        id: "Q9",
        competition: "USAAAO",
        year: 2016,
        round: "First Round",
        module: "T1",
        moduleName: "Positional Astronomy and Celestial Mechanics",
        difficultyClass: "easy",
        icon: "bolt",
        difficultyText: "1.2 / 10.0",
        title: "Centripetal Acceleration of Phobos Around Mars",
        description: `Phobos orbits around 9,376 km away from the center of its host planet, Mars, and has an orbital period of 8 hours. What is the centripetal acceleration of Phobos due to Mars' gravitational pull? The mass of Mars is \\(6.39 \\times 10^{23}\\text{ kg}\\).<br><br>
(a) \\(0.011\\text{ m/s}^2\\) <br>
(b) \\(0.256\\text{ m/s}^2\\) <br>
(c) \\(0.446\\text{ m/s}^2\\) <br>
(d) \\(0.657\\text{ m/s}^2\\) <br>
(e) \\(0.781\\text{ m/s}^2\\)`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 20px;">Concept: Circular centripetal acceleration \\(a_c = \\omega^2 r = 4\\pi^2 r / P^2\\).</p>
<p><strong>Solution:</strong></p>
<p>Using the orbital radius \\(r = 9376\\text{ km} = 9.376 \\times 10^6\\text{ m}\\) and stated period \\(P = 8\\text{ hr} = 28{,}800\\text{ s}\\):</p>
<p>$$ a_c = \\frac{4\\pi^2 r}{P^2} = \\frac{4\\pi^2 (9.376 \\times 10^6\\text{ m})}{(28{,}800\\text{ s})^2} = \\frac{3.7015 \\times 10^8}{8.2944 \\times 10^8} \\approx 0.4463\\text{ m/s}^2 $$</p>
<p><em>(Note: Computing directly via \\(GM_{\\text{Mars}}/r^2\\) yields \\(0.485\\text{ m/s}^2\\), which differs slightly because Phobos's true period is \\(7.65\\text{ hr}\\) rather than the rounded \\(8\\text{ hr}\\); both values point directly to choice (c), with \\(4\\pi^2 r / P^2\\) matching \\(0.446\\text{ m/s}^2\\) to three significant figures.)</em></p>
<p><strong>Answer: (c)</strong></p>`
    },
    {
        uniqueId: "q10_usaaao_2016",
        id: "Q10",
        competition: "USAAAO",
        year: 2016,
        round: "First Round",
        module: "T1",
        moduleName: "Positional Astronomy and Celestial Mechanics",
        difficultyClass: "easy",
        icon: "bolt",
        difficultyText: "1.5 / 10.0",
        title: "Mercury's Orbital Speed via Vis-Viva Equation",
        description: `Mercury's orbit around the Sun has a semimajor axis of 0.387 AU. Knowing that the mass of the Sun is \\(1.99 \\times 10^{30}\\text{ kg}\\) and assuming the mass of Mercury is negligible, what is Mercury's orbital speed when it's 0.34 AU away from the Sun in its orbit?<br><br>
(a) 18 km/s <br>
(b) 37 km/s <br>
(c) 54 km/s <br>
(d) 63 km/s <br>
(e) 71 km/s`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 20px;">Concept: Instantaneous orbital velocity on an ellipse using the vis-viva equation.</p>
<img src="assets/img/figures/usaaao_fr/q10_usaaao_2016_sol.svg" alt="USAAAO 2016 Q10 Solution — Mercury&#x27;s Orbital Speed via Vis-Viva Equation" class="user-diagram" onclick="window.openImageModal(this)">
<p><strong>Solution:</strong></p>
<p>Applying the vis-viva equation with \\(a = 0.387\\text{ AU}\\), \\(r = 0.34\\text{ AU}\\), and \\(1\\text{ AU} = 1.496 \\times 10^{11}\\text{ m}\\):</p>
<p>$$ v = \\sqrt{G M_\\odot \\left(\\frac{2}{r} - \\frac{1}{a}\\right)} = \\sqrt{\\frac{(6.6743 \\times 10^{-11})(1.99 \\times 10^{30})}{1.496 \\times 10^{11}}\\left(\\frac{2}{0.34} - \\frac{1}{0.387}\\right)} $$</p>
<p>$$ v = \\sqrt{(8.878 \\times 10^8)(5.8824 - 2.5840)} = \\sqrt{2.928 \\times 10^9}\\text{ m/s} \\approx 54.1\\text{ km/s} \\approx 54\\text{ km/s} $$</p>
<p><strong>Answer: (c)</strong></p>`
    },
    {
        uniqueId: "q11_usaaao_2016",
        id: "Q11",
        competition: "USAAAO",
        year: 2016,
        round: "First Round",
        module: "T1",
        moduleName: "Positional Astronomy and Celestial Mechanics",
        difficultyClass: "easy",
        icon: "bolt",
        difficultyText: "1.4 / 10.0",
        title: "Greatest Elongation of Mercury Viewed from Venus",
        description: `Mercury's orbit has a semimajor axis of 0.387 AU. What would be the maximum angular separation between Mercury and the Sun as seen from Venus? Venus's orbit has a semimajor axis of 0.719 AU. Assume both Mercury and Venus have perfectly circular orbits.<br><br>
(a) \\(15.5^\\circ\\) <br>
(b) \\(28.2^\\circ\\) <br>
(c) \\(32.6^\\circ\\) <br>
(d) \\(42.9^\\circ\\) <br>
(e) \\(57.4^\\circ\\)
<img src="assets/img/figures/usaaao_fr/q11_usaaao_2016_desc.svg" alt="USAAAO 2016 Q11 Setup — Greatest Elongation of Mercury Viewed from Venus" class="user-diagram" onclick="window.openImageModal(this)">`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 20px;">Concept: Right-triangle tangent geometry at greatest elongation of an inferior planet.</p>
<img src="assets/img/figures/usaaao_fr/q11_usaaao_2016_sol.svg" alt="USAAAO 2016 Q11 Solution — Greatest Elongation of Mercury Viewed from Venus" class="user-diagram" onclick="window.openImageModal(this)">
<p><strong>Solution:</strong></p>
<p>At greatest elongation, the line of sight from Venus to Mercury is tangent to Mercury's circular orbit, forming a right triangle with the Sun–Mercury–Venus angle equal to \\(90^\\circ\\). Therefore:</p>
<p>$$ \\sin\\theta_{\\max} = \\frac{a_{\\text{Mercury}}}{a_{\\text{Venus}}} = \\frac{0.387\\text{ AU}}{0.719\\text{ AU}} = 0.53825 $$</p>
<p>$$ \\theta_{\\max} = \\arcsin(0.53825) \\approx 32.56^\\circ \\approx 32.6^\\circ $$</p>
<p><strong>Answer: (c)</strong></p>`
    },
    {
        uniqueId: "q12_usaaao_2016",
        id: "Q12",
        competition: "USAAAO",
        year: 2016,
        round: "First Round",
        module: "T1",
        moduleName: "Positional Astronomy and Celestial Mechanics",
        difficultyClass: "theory",
        icon: "brain",
        difficultyText: "THEORY",
        title: "Apparent Motion of a Geostationary Satellite on the Celestial Sphere",
        description: `A geostationary satellite orbits Earth so that it appears at all times to be at the Zenith as viewed from a fixed point somewhere on Earth's equator. Which of the following correctly describes the satellite's position on the celestial sphere?<br><br>
(a) The satellite moves to the East along the celestial equator, traversing it once every sidereal day. <br>
(b) The satellite remains stationary at a point on the celestial equator. <br>
(c) The satellite moves to the West along the celestial equator, traversing it once every sidereal day. <br>
(d) The satellite remains stationary at one of the celestial poles.`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 20px;">Concept: Equatorial coordinates of the zenith and Earth's eastward sidereal rotation.</p>
<img src="assets/img/figures/usaaao_fr/q12_usaaao_2016_sol.svg" alt="USAAAO 2016 Q12 Solution — Apparent Motion of a Geostationary Satellite on the Celestial Sphere" class="user-diagram" onclick="window.openImageModal(this)">
<p><strong>Solution:</strong></p>
<p>Because the satellite remains fixed over a point on Earth's equator (\\(\\phi = 0^\\circ\\)), its declination is always \\(\\delta = \\phi = 0^\\circ\\), so it stays on the <strong>celestial equator</strong>. Meanwhile, as Earth rotates eastward once every <strong>sidereal day</strong> (\\(23^{\\text{h}}56^{\\text{m}}\\)), the local zenith—and therefore the satellite—advances in Right Ascension from \\(0^{\\text{h}}\\) to \\(24^{\\text{h}}\\), moving <strong>to the East</strong> against the fixed background stars once every sidereal day.</p>
<p><strong>Answer: (a)</strong></p>`
    },
    {
        uniqueId: "q13_usaaao_2016",
        id: "Q13",
        competition: "USAAAO",
        year: 2016,
        round: "First Round",
        module: "T1",
        moduleName: "Positional Astronomy and Celestial Mechanics",
        difficultyClass: "easy",
        icon: "bolt",
        difficultyText: "1.1 / 10.0",
        title: "Angular Diameter of the Sun from Mars",
        description: `What would be the angular size of the sun as seen from Mars in arcminutes? Assume Mars orbits at a distance of 1.5 AU. (\\(1\\text{ AU} = 1.496 \\times 10^8\\text{ km}\\), and the radius of the sun is 695,700 km.)<br><br>
(a) \\(0.178'\\) <br>
(b) \\(10.7'\\) <br>
(c) \\(16.0'\\) <br>
(d) \\(21.3'\\) <br>
(e) \\(32.0'\\)`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 20px;">Concept: Small-angle angular diameter formula \\(\\theta = 2R_\\odot / d\\).</p>
<p><strong>Solution:</strong></p>
<p>The diameter of the Sun is \\(D_\\odot = 2 R_\\odot = 1.3914 \\times 10^6\\text{ km}\\), and the distance to Mars is \\(d = 1.5 \\times 1.496 \\times 10^8\\text{ km} = 2.244 \\times 10^8\\text{ km}\\):</p>
<p>$$ \\theta = \\frac{D_\\odot}{d} = \\frac{1.3914 \\times 10^6}{2.244 \\times 10^8} = 6.2005 \\times 10^{-3}\\text{ rad} $$</p>
<p>Converting radians to arcminutes (\\(1\\text{ rad} = \\frac{180 \\times 60}{\\pi}' = 3437.75'\\)):</p>
<p>$$ \\theta = (6.2005 \\times 10^{-3})(3437.75') = 21.32' \\approx 21.3' $$</p>
<p>(Quick check: the Sun spans \\(32.0'\\) from Earth at \\(1\\text{ AU}\\), so at \\(1.5\\text{ AU}\\) it spans \\(32.0'/1.5 = 21.3'\\).)</p>
<p><strong>Answer: (d)</strong></p>`
    },
    {
        uniqueId: "q14_usaaao_2016",
        id: "Q14",
        competition: "USAAAO",
        year: 2016,
        round: "First Round",
        module: "T1",
        moduleName: "Positional Astronomy and Celestial Mechanics",
        difficultyClass: "theory",
        icon: "brain",
        difficultyText: "THEORY",
        title: "Declination of Stars Rising Due East",
        description: `Only some stars rise (cross the horizon from below) due East (at Azimuth \\(90^\\circ\\)). For an observer at Latitude \\(37^\\circ\\), Longitude \\(23^\\circ\\), these stars would be:<br><br>
(a) Stars at Declination \\(37^\\circ\\) <br>
(b) Stars at Declination \\(23^\\circ\\) <br>
(c) The answer will change throughout the year <br>
(d) Stars at Declination \\(0^\\circ\\)`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 20px;">Concept: Intersection of the celestial equator with the observer's horizon at the cardinal East and West points.</p>
<img src="assets/img/figures/usaaao_fr/q14_usaaao_2016_sol.svg" alt="USAAAO 2016 Q14 Solution — Declination of Stars Rising Due East" class="user-diagram" onclick="window.openImageModal(this)">
<p><strong>Solution:</strong></p>
<p>From the spherical law of cosines at rising (altitude \\(h = 0^\\circ\\)) and due East (azimuth \\(A = 90^\\circ\\)):</p>
<p>$$ \\sin\\delta = \\sin\\phi \\sin h + \\cos\\phi \\cos h \\cos A = \\cos\\phi \\cos(90^\\circ) = 0 \\implies \\delta = 0^\\circ $$</p>
<p>For any non-polar latitude, the celestial equator (\\(\\delta = 0^\\circ\\)) always intersects the horizon at the exact cardinal East and West points throughout the entire year.</p>
<p><strong>Answer: (d)</strong></p>`
    },
    {
        uniqueId: "q15_usaaao_2016",
        id: "Q15",
        competition: "USAAAO",
        year: 2016,
        round: "First Round",
        module: "T1",
        moduleName: "Positional Astronomy and Celestial Mechanics",
        difficultyClass: "easy",
        icon: "bolt",
        difficultyText: "1.6 / 10.0",
        title: "Predicting Mars Retrograde Opposition via Synodic Period",
        description: `On March 3, 2012, Mars experienced retrograde motion. The configuration of the Sun, Mars, and Earth that led to retrograde motion repeats periodically. Given that Mars orbits the Sun once every 1.88 years, on which of these dates would you expect Mars to exhibit retrograde motion again?<br><br>
(a) November 27, 2013 <br>
(b) August 20, 2012 <br>
(c) April 22, 2014 <br>
(d) June 13, 2015`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 20px;">Concept: Synodic period between Earth and a superior planet (Mars) governing oppositions and apparent retrograde loops.</p>
<img src="assets/img/figures/usaaao_fr/q15_usaaao_2016_sol.svg" alt="USAAAO 2016 Q15 Solution — Predicting Mars Retrograde Opposition via Synodic Period" class="user-diagram" onclick="window.openImageModal(this)">
<p><strong>Solution:</strong></p>
<p>Apparent retrograde motion of Mars occurs around opposition, which repeats every synodic period \\(S\\):</p>
<p>$$ \\frac{1}{S} = \\frac{1}{P_\\oplus} - \\frac{1}{P_{\\text{Mars}}} = 1 - \\frac{1}{1.88} = \\frac{0.88}{1.88}\\text{ yr}^{-1} $$</p>
<p>$$ S = \\frac{1.88}{0.88} = 2.136\\text{ yr} \\approx 2\\text{ years and } 50\\text{ days} \\; (780\\text{ days}) $$</p>
<p>Adding \\(2\\text{ years and } 50\\text{ days}\\) to March 3, 2012 yields <strong>April 22, 2014</strong>.</p>
<p><strong>Answer: (c)</strong></p>`
    },
    {
        uniqueId: "q16_usaaao_2016",
        id: "Q16",
        competition: "USAAAO",
        year: 2016,
        round: "First Round",
        module: "T4",
        moduleName: "Stellar Parameters and Spectral Classification",
        difficultyClass: "easy",
        icon: "bolt",
        difficultyText: "1.6 / 10.0",
        title: "Absolute Magnitude Difference of Two Main-Sequence Stars",
        description: `Suppose there are two main-sequence stars, A and B. Star A has a temperature of 10,000 K, while Star B has a temperature of 5,700 K. The ratio of the radii of Star A to Star B is 3 to 2. What is the difference in absolute magnitudes between the two stars (absolute magnitude of Star B minus the absolute magnitude of Star A)?<br><br>
(a) 2.89 <br>
(b) 3.32 <br>
(c) 3.67 <br>
(d) 4.32 <br>
(e) 4.75`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 20px;">Concept: Combining the Stefan–Boltzmann Law with Pogson's logarithmic magnitude scale.</p>
<p><strong>Solution:</strong></p>
<p>The luminosity ratio between Star A and Star B is:</p>
<p>$$ \\frac{L_A}{L_B} = \\left(\\frac{R_A}{R_B}\\right)^2 \\left(\\frac{T_A}{T_B}\\right)^4 = \\left(\\frac{3}{2}\\right)^2 \\left(\\frac{10{,}000}{5{,}700}\\right)^4 = (2.25)(9.468) = 21.304 $$</p>
<p>Applying Pogson's magnitude relation:</p>
<p>$$ M_B - M_A = 2.5\\log_{10}\\left(\\frac{L_A}{L_B}\\right) = 2.5\\log_{10}(21.304) = 2.5(1.3285) \\approx 3.32 $$</p>
<p><strong>Answer: (b)</strong></p>`
    },
    {
        uniqueId: "q17_usaaao_2016",
        id: "Q17",
        competition: "USAAAO",
        year: 2016,
        round: "First Round",
        module: "T2",
        moduleName: "Radiation Physics and Relativity Fundamentals",
        difficultyClass: "easy",
        icon: "bolt",
        difficultyText: "1.9 / 10.0",
        title: "Relativistic Doppler Velocity of a High-Redshift AGN",
        description: `An active galactic nucleus is observed to produce a hydrogen emission line at 687.2 nm. The rest wavelength of this hydrogen emission line is 121.6 nm. What is its recessional velocity relative to us, in km/s?<br><br>
(a) \\(1.40 \\times 10^5\\text{ km/s}\\) <br>
(b) \\(2.14 \\times 10^5\\text{ km/s}\\) <br>
(c) \\(2.57 \\times 10^5\\text{ km/s}\\) <br>
(d) \\(2.82 \\times 10^5\\text{ km/s}\\) <br>
(e) \\(3.00 \\times 10^5\\text{ km/s}\\)`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 20px;">Concept: Special-relativistic longitudinal Doppler shift formula for large redshifts (\\(z > 1\\)).</p>
<img src="assets/img/figures/usaaao_fr/q17_usaaao_2016_sol.svg" alt="USAAAO 2016 Q17 Solution — Relativistic Doppler Velocity of a High-Redshift AGN" class="user-diagram" onclick="window.openImageModal(this)">
<p><strong>Solution:</strong></p>
<p>First compute \\(1 + z\\) from the Lyman-alpha line (\\(\\lambda_0 = 121.6\\text{ nm}\\), \\(\\lambda_{\\text{obs}} = 687.2\\text{ nm}\\)):</p>
<p>$$ 1 + z = \\frac{\\lambda_{\\text{obs}}}{\\lambda_0} = \\frac{687.2}{121.6} = 5.6513 $$</p>
<p>Because \\(z = 4.65 \\gg 1\\), we must use the special-relativistic Doppler equation \\(1 + z = \\sqrt{\\frac{1 + \\beta}{1 - \\beta}}\\) (where \\(\\beta = v/c\\)):</p>
<p>$$ \\beta = \\frac{(1 + z)^2 - 1}{(1 + z)^2 + 1} = \\frac{(5.6513)^2 - 1}{(5.6513)^2 + 1} = \\frac{31.937 - 1}{31.937 + 1} = \\frac{30.937}{32.937} = 0.9393 $$</p>
<p>Multiplying by \\(c = 2.9979 \\times 10^5\\text{ km/s}\\):</p>
<p>$$ v = 0.9393 \\times 2.9979 \\times 10^5\\text{ km/s} \\approx 2.816 \\times 10^5\\text{ km/s} \\approx 2.82 \\times 10^5\\text{ km/s} $$</p>
<p><strong>Answer: (d)</strong></p>`
    },
    {
        uniqueId: "q18_usaaao_2016",
        id: "Q18",
        competition: "USAAAO",
        year: 2016,
        round: "First Round",
        module: "T2",
        moduleName: "Radiation Physics and Relativity Fundamentals",
        difficultyClass: "easy",
        icon: "bolt",
        difficultyText: "1.2 / 10.0",
        title: "Radiant Flux Incident on an Exoplanet (Voided)",
        description: `<em>[VOIDED ON OFFICIAL EXAM]</em> A planet is 1.3 AU from its host star. The host star has a luminosity of \\(2.41 \\times 10^{26}\\text{ W}\\). What is the radiant flux that the planet receives right above its atmosphere? \\(1\\text{ AU} = 1.496 \\times 10^8\\text{ km}\\).<br><br>
(a) \\(3.2 \\times 10^3\\text{ W/m}^2\\) <br>
(b) \\(4.0 \\times 10^3\\text{ W/m}^2\\) <br>
(c) \\(4.7 \\times 10^3\\text{ W/m}^2\\) <br>
(d) \\(5.1 \\times 10^3\\text{ W/m}^2\\) <br>
(e) \\(5.5 \\times 10^3\\text{ W/m}^2\\)`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 20px;">Concept: Inverse-square law for bolometric radiant flux \\(F = L / (4\\pi d^2)\\).</p>
<p><strong>Solution:</strong></p>
<p>Converting the orbital distance to meters: \\(d = 1.3 \\times 1.496 \\times 10^{11}\\text{ m} = 1.9448 \\times 10^{11}\\text{ m}\\). By the inverse-square law:</p>
<p>$$ F = \\frac{L}{4\\pi d^2} = \\frac{2.41 \\times 10^{26}\\text{ W}}{4\\pi (1.9448 \\times 10^{11}\\text{ m})^2} = \\frac{2.41 \\times 10^{26}}{4.7529 \\times 10^{23}} \\approx 507.1\\text{ W/m}^2 $$</p>
<p><strong>Why this question was officially voided:</strong> The true radiant flux is \\(507\\text{ W/m}^2\\), whereas all five answer choices lie in the \\(3.2 \\times 10^3\\) to \\(5.5 \\times 10^3\\text{ W/m}^2\\) range (an order-of-magnitude/constant-factor drafting error). Consequently, USAAAO officially marked Question 18 as <strong>VOID</strong>.</p>
<p><strong>Answer: VOIDED — Exact physical flux is \\(507\\text{ W/m}^2\\)</strong></p>`
    },
    {
        uniqueId: "q19_usaaao_2016",
        id: "Q19",
        competition: "USAAAO",
        year: 2016,
        round: "First Round",
        module: "T4",
        moduleName: "Stellar Parameters and Spectral Classification",
        difficultyClass: "easy",
        icon: "bolt",
        difficultyText: "1.7 / 10.0",
        title: "Host Star Apparent Magnitude from 0.670 AU",
        description: `Suppose the absolute magnitude of a star is 3.25. What would its apparent magnitude be as seen from a planet orbiting the star at a distance of 0.670 AU? \\(1\\text{ AU} = 1.496 \\times 10^{11}\\text{ m}\\), and \\(1\\text{ pc} = 3.0856 \\times 10^{16}\\text{ m}\\).<br><br>
(a) \\(-29.2\\) <br>
(b) \\(-28.6\\) <br>
(c) \\(-28.3\\) <br>
(d) \\(-27.5\\) <br>
(e) \\(-26.9\\)`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 20px;">Concept: Applying the distance modulus at sub-parsec (AU) distances.</p>
<p><strong>Solution:</strong></p>
<p>Convert the planet's orbital distance \\(d = 0.670\\text{ AU}\\) to parsecs:</p>
<p>$$ d = \\frac{0.670 \\times 1.496 \\times 10^{11}\\text{ m}}{3.0856 \\times 10^{16}\\text{ m/pc}} = 3.2484 \\times 10^{-6}\\text{ pc} $$</p>
<p>Apply the distance modulus \\(m = M + 5\\log_{10}(d / 10\\text{ pc})\\):</p>
<p>$$ m = 3.25 + 5\\log_{10}(3.2484 \\times 10^{-7}) = 3.25 + 5(-6.4883) = 3.25 - 32.44 = -29.19 \\approx -29.2 $$</p>
<p><strong>Answer: (a)</strong></p>`
    },
    {
        uniqueId: "q20_usaaao_2016",
        id: "Q20",
        competition: "USAAAO",
        year: 2016,
        round: "First Round",
        module: "T12",
        moduleName: "Cosmology and the Structure of the Universe",
        difficultyClass: "theory",
        icon: "brain",
        difficultyText: "THEORY",
        title: "Chronological Timeline of Cosmic History",
        description: `Which of these is the correct sequence of events in the Universe, from earliest to latest?<br><br>
(a) Dark energy dominated era, Inflation, Nucleosynthesis, Recombination <br>
(b) Nucleosynthesis, Recombination, Dark energy dominated era, Inflation <br>
(c) Inflation, Dark energy dominated era, Recombination, Nucleosynthesis <br>
(d) Inflation, Nucleosynthesis, Recombination, Dark energy dominated era <br>
(e) Recombination, Dark energy dominated era, Inflation, Nucleosynthesis`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 20px;">Concept: Standard \\(\\Lambda\\)CDM Big Bang cosmological chronology.</p>
<p><strong>Solution:</strong></p>
<p>Ordering the four major cosmological epochs from earliest to latest:</p>
<ol>
    <li><strong>Cosmic Inflation:</strong> \\(t \\sim 10^{-36}\\text{ to } 10^{-32}\\text{ s}\\) after the Big Bang.</li>
    <li><strong>Big Bang Nucleosynthesis (BBN):</strong> \\(t \\sim 10\\text{ s to } 20\\text{ min}\\) (light elements D, \\(^4\\text{He}\\), \\(^7\\text{Li}\\) form).</li>
    <li><strong>Recombination (CMB release):</strong> \\(t \\approx 380{,}000\\text{ yr}\\) (\\(z \\approx 1100\\), neutral hydrogen forms and the universe becomes transparent).</li>
    <li><strong>Dark-Energy-Dominated Era:</strong> \\(t \\gtrsim 9.8\\text{ Gyr}\\) (\\(z \\lesssim 0.4\\)) through the present day (\\(13.8\\text{ Gyr}\\)).</li>
</ol>
<p><strong>Answer: (d)</strong></p>`
    },
    {
        uniqueId: "q21_usaaao_2016",
        id: "Q21",
        competition: "USAAAO",
        year: 2016,
        round: "First Round",
        module: "T4",
        moduleName: "Stellar Parameters and Spectral Classification",
        difficultyClass: "easy",
        icon: "bolt",
        difficultyText: "1.6 / 10.0",
        title: "Distance Using Bolometric Magnitude & Bolometric Correction",
        description: `Suppose a star has an absolute bolometric magnitude of \\(-0.77\\) and a bolometric correction of \\(-1.02\\). If it has an apparent visual magnitude of 4.32, then what is its distance from Earth in parsecs?<br><br>
(a) 65.2 pc <br>
(b) 82.0 pc <br>
(c) 131 pc <br>
(d) 159 pc <br>
(e) 167 pc`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 20px;">Concept: Sign convention of the bolometric correction \\(\\text{BC} = M_{\\text{bol}} - M_V\\) and the visual distance modulus.</p>
<p><strong>Solution:</strong></p>
<p><strong>Step 1: Find the absolute visual magnitude \\(M_V\\)</strong></p>
<p>By definition, the bolometric correction is \\(\\text{BC} = M_{\\text{bol}} - M_V \\le 0\\) (since total bolometric flux always exceeds visual-band flux, \\(M_{\\text{bol}} \\le M_V\\)):</p>
<p>$$ M_V = M_{\\text{bol}} - \\text{BC} = -0.77 - (-1.02) = +0.25 $$</p>
<p><strong>Step 2: Apply the distance modulus in the visual band</strong></p>
<p>$$ m_V - M_V = 4.32 - 0.25 = 4.07 = 5\\log_{10}\\left(\\frac{d}{10\\text{ pc}}\\right) $$</p>
<p>$$ d = 10 \\times 10^{4.07 / 5} = 10 \\times 10^{0.814} \\approx 65.16\\text{ pc} \\approx 65.2\\text{ pc} $$</p>
<p><strong>Answer: (a)</strong></p>`
    },
    {
        uniqueId: "q22_usaaao_2016",
        id: "Q22",
        competition: "USAAAO",
        year: 2016,
        round: "First Round",
        module: "T9",
        moduleName: "Planetary Systems and Formation",
        difficultyClass: "easy",
        icon: "bolt",
        difficultyText: "1.7 / 10.0",
        title: "Exoplanet Blackbody Equilibrium Temperature",
        description: `A planet orbits a star with a temperature of 6500 K and a radius of 1.2 solar radii at a distance of 1.5 A.U. The planet has an albedo of 0.10. What is the planet's temperature, assuming it's a perfect blackbody?<br><br>
(a) 250 K <br>
(b) 273 K <br>
(c) 308 K <br>
(d) 329 K <br>
(e) 346 K`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 20px;">Concept: Radiative equilibrium temperature of an isothermal spherical planet with Bond albedo \\(A\\).</p>
<p><strong>Solution:</strong></p>
<p>Balancing absorbed stellar radiation \\((1-A)\\pi R_p^2 \\sigma T_*^4 (R_*/a)^2\\) against isotropic thermal emission \\(4\\pi R_p^2 \\sigma T_{\\text{eq}}^4\\):</p>
<p>$$ T_{\\text{eq}} = T_* \\sqrt{\\frac{R_*}{2a}} (1 - A)^{1/4} $$</p>
<p>Substituting \\(T_* = 6500\\text{ K}\\), \\(R_* = 1.2 R_\\odot = 8.348 \\times 10^8\\text{ m}\\), \\(a = 1.5\\text{ AU} = 2.244 \\times 10^{11}\\text{ m}\\), and \\(A = 0.10\\):</p>
<p>$$ T_{\\text{eq}} = 6500 \\sqrt{\\frac{8.348 \\times 10^8}{4.488 \\times 10^{11}}} (0.90)^{1/4} = 6500 (0.04313)(0.9740) \\approx 273.1\\text{ K} \\approx 273\\text{ K} $$</p>
<p><strong>Answer: (b)</strong></p>`
    },
    {
        uniqueId: "q23_usaaao_2016",
        id: "Q23",
        competition: "USAAAO",
        year: 2016,
        round: "First Round",
        module: "O1",
        moduleName: "Blind Map Practice",
        difficultyClass: "theory",
        icon: "brain",
        difficultyText: "THEORY",
        title: "Identifying a Non-Zodiac Constellation",
        description: `Which constellation is not on the Zodiac?<br><br>
(a) Cancer <br>
(b) Taurus <br>
(c) Cygnus <br>
(d) Aries <br>
(e) Gemini`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 20px;">Concept: Constellations intersecting the ecliptic plane (the Zodiac).</p>
<p><strong>Solution:</strong></p>
<p>Aries, Taurus, Gemini, and Cancer are all classic ecliptic (Zodiac) constellations through which the Sun passes annually. <strong>Cygnus</strong> (the Swan) lies far north of the ecliptic along the northern Milky Way (\\(\\delta \\approx +30^\\circ\\text{ to }+60^\\circ\\)) and is not on the Zodiac.</p>
<p><strong>Answer: (c)</strong></p>`
    },
    {
        uniqueId: "q24_usaaao_2016",
        id: "Q24",
        competition: "USAAAO",
        year: 2016,
        round: "First Round",
        module: "O1",
        moduleName: "Blind Map Practice",
        difficultyClass: "theory",
        icon: "brain",
        difficultyText: "THEORY",
        title: "Brightest Star in Piscis Australis",
        description: `One of the constellations that will be visible in Bhubaneshwar, India (\\(20^\\circ\\,16'\\,20.67''\\text{ N},\\ 85^\\circ\\,50'\\,1.85''\\text{ E}\\)) in December 2016 will be Piscis Australis. What is the brightest star in that constellation?<br><br>
(a) Fomalhaut <br>
(b) Rasalhague <br>
(c) Alphekka <br>
(d) Scheat <br>
(e) Mirphak`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 20px;">Concept: Bright navigational star names and Bayer alpha designations (referenced to the IOAA 2016 host city Bhubaneshwar).</p>
<p><strong>Solution:</strong></p>
<ul>
    <li><strong>Fomalhaut (\\(\\alpha\\) Piscis Austrini):</strong> Magnitude \\(+1.16\\), the brightest star in Piscis Australis.</li>
    <li><strong>Rasalhague:</strong> \\(\\alpha\\) Ophiuchi.</li>
    <li><strong>Alphekka (Alphecca):</strong> \\(\\alpha\\) Coronae Borealis.</li>
    <li><strong>Scheat:</strong> \\(\\beta\\) Pegasi.</li>
    <li><strong>Mirphak (Mirfak):</strong> \\(\\alpha\\) Persei.</li>
</ul>
<p><strong>Answer: (a)</strong></p>`
    },
    {
        uniqueId: "q25_usaaao_2016",
        id: "Q25",
        competition: "USAAAO",
        year: 2016,
        round: "First Round",
        module: "O1",
        moduleName: "Blind Map Practice",
        difficultyClass: "theory",
        icon: "brain",
        difficultyText: "THEORY",
        title: "Famous Messier Object in Hercules",
        description: `Which of the following famous Messier objects is in the constellation Hercules?<br><br>
(a) M13 <br>
(b) M31 <br>
(c) M42 <br>
(d) M57 <br>
(e) M83`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 20px;">Concept: Deep-sky Messier catalog constellations.</p>
<p><strong>Solution:</strong></p>
<ul>
    <li><strong>M13:</strong> The Great Globular Cluster in <strong>Hercules</strong> (along the western side of the Keystone asterism).</li>
    <li><strong>M31:</strong> Andromeda Galaxy (Andromeda).</li>
    <li><strong>M42:</strong> Great Orion Nebula (Orion).</li>
    <li><strong>M57:</strong> Ring Nebula (Lyra).</li>
    <li><strong>M83:</strong> Southern Pinwheel Galaxy (Hydra).</li>
</ul>
<p><strong>Answer: (a)</strong></p>`
    },
    {
        uniqueId: "q26_usaaao_2016",
        id: "Q26",
        competition: "USAAAO",
        year: 2016,
        round: "First Round",
        module: "O1",
        moduleName: "Blind Map Practice",
        difficultyClass: "theory",
        icon: "brain",
        difficultyText: "THEORY",
        title: "Morphological Classification of M57",
        description: `What is M57?<br><br>
(a) a globular star cluster <br>
(b) a spiral galaxy <br>
(c) a planetary nebula <br>
(d) an open star cluster <br>
(e) a stellar nursery`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 20px;">Concept: Identification of famous Messier deep-sky objects.</p>
<p><strong>Solution:</strong></p>
<p><strong>M57</strong> (NGC 6720) is the <strong>Ring Nebula</strong> in the constellation Lyra—one of the brightest and most recognizable <strong>planetary nebulae</strong> in the northern sky, formed by the glowing ionized shell expelled by an aging Sun-like star around its central white dwarf.</p>
<p><strong>Answer: (c)</strong></p>`
    },
    {
        uniqueId: "q27_usaaao_2016",
        id: "Q27",
        competition: "USAAAO",
        year: 2016,
        round: "First Round",
        module: "O1",
        moduleName: "Blind Map Practice",
        difficultyClass: "theory",
        icon: "brain",
        difficultyText: "THEORY",
        title: "Famous Messier Object in Orion",
        description: `Which of the following famous Messier objects is in the constellation Orion?<br><br>
(a) M1 <br>
(b) M8 <br>
(c) M13 <br>
(d) M27 <br>
(e) M42`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 20px;">Concept: Deep-sky Messier catalog constellations.</p>
<p><strong>Solution:</strong></p>
<ul>
    <li><strong>M1:</strong> Crab Nebula (Taurus).</li>
    <li><strong>M8:</strong> Lagoon Nebula (Sagittarius).</li>
    <li><strong>M13:</strong> Great Globular Cluster (Hercules).</li>
    <li><strong>M27:</strong> Dumbbell Nebula (Vulpecula).</li>
    <li><strong>M42:</strong> Great Orion Nebula, located in Orion's sword in <strong>Orion</strong>.</li>
</ul>
<p><strong>Answer: (e)</strong></p>`
    },
    {
        uniqueId: "q28_usaaao_2016",
        id: "Q28",
        competition: "USAAAO",
        year: 2016,
        round: "First Round",
        module: "O1",
        moduleName: "Blind Map Practice",
        difficultyClass: "theory",
        icon: "brain",
        difficultyText: "THEORY",
        title: "Brightest Star in Taurus",
        description: `What is the brightest star in the constellation Taurus?<br><br>
(a) Aldebaran <br>
(b) Algol <br>
(c) Altair <br>
(d) Hamal <br>
(e) Mirach`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 20px;">Concept: Bright stars and their host constellations.</p>
<p><strong>Solution:</strong></p>
<ul>
    <li><strong>Aldebaran (\\(\\alpha\\) Tauri):</strong> Magnitude \\(+0.86\\), K5 III orange giant, brightest star in <strong>Taurus</strong> (the eye of the Bull).</li>
    <li><strong>Algol:</strong> \\(\\beta\\) Persei.</li>
    <li><strong>Altair:</strong> \\(\\alpha\\) Aquilae.</li>
    <li><strong>Hamal:</strong> \\(\\alpha\\) Arietis.</li>
    <li><strong>Mirach:</strong> \\(\\beta\\) Andromedae.</li>
</ul>
<p><strong>Answer: (a)</strong></p>`
    },
    {
        uniqueId: "q29_usaaao_2016",
        id: "Q29",
        competition: "USAAAO",
        year: 2016,
        round: "First Round",
        module: "O1",
        moduleName: "Blind Map Practice",
        difficultyClass: "theory",
        icon: "brain",
        difficultyText: "THEORY",
        title: "Brightest Star in Perseus",
        description: `What is the brightest star in the constellation Perseus?<br><br>
(a) Algol <br>
(b) Capella <br>
(c) Hamal <br>
(d) Mirphak <br>
(e) Scheat`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 20px;">Concept: Distinguishing \\(\\alpha\\) Persei (Mirfak/Mirphak) from the famous eclipsing binary \\(\\beta\\) Persei (Algol).</p>
<p><strong>Solution:</strong></p>
<p>Although Algol (\\(\\beta\\) Persei, \\(V \\approx 2.12\\) at maximum) is the most famous variable star in Perseus, the brightest star in the constellation is <strong>Mirphak</strong> (also spelled Mirfak, \\(\\alpha\\) Persei, an F5 Ib supergiant at \\(V = +1.79\\)). (Capella is \\(\\alpha\\) Aurigae, Hamal is \\(\\alpha\\) Arietis, and Scheat is \\(\\beta\\) Pegasi.)</p>
<p><strong>Answer: (d)</strong></p>`
    },
    {
        uniqueId: "q30_31_usaaao_2016",
        id: "Q30-31",
        competition: "USAAAO",
        year: 2016,
        round: "First Round",
        module: "O1",
        moduleName: "Blind Map Practice",
        difficultyClass: "theory",
        icon: "brain",
        difficultyText: "THEORY",
        title: "Open Clusters in Auriga & Gemini (M35–M38)",
        description: `<strong>30.</strong> Which of these Messier objects is NOT in the constellation Auriga?<br>
(a) M35 &nbsp; (b) M36 &nbsp; (c) M37 &nbsp; (d) M38<br><br>
<strong>31.</strong> To which constellation does your previous response belong?<br>
(a) Taurus &nbsp; (b) Gemini &nbsp; (c) Cancer &nbsp; (d) Orion &nbsp; (e) Monoceros`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 20px;">Concept: Winter Milky Way Messier open clusters along the Auriga–Gemini border.</p>
<p><strong>Solution:</strong></p>
<ul>
    <li><strong>Part 30:</strong> M36, M37, and M38 are the famous trio of bright open clusters strung through the southern Milky Way portion of <strong>Auriga</strong>. <strong>M35</strong> (NGC 2168) is NOT in Auriga.</li>
    <li><strong>Part 31:</strong> M35 is a rich open cluster located near the foot of Castor (\\(\\eta\\) Geminorum) in the constellation <strong>Gemini</strong>.</li>
</ul>
<p><strong>Answers:</strong><br>30. <strong>(a)</strong><br>31. <strong>(b)</strong></p>`
    },
    {
        uniqueId: "q32_usaaao_2016",
        id: "Q32",
        competition: "USAAAO",
        year: 2016,
        round: "First Round",
        module: "O1",
        moduleName: "Blind Map Practice",
        difficultyClass: "theory",
        icon: "brain",
        difficultyText: "THEORY",
        title: "Object Classification of M44 (Beehive Cluster)",
        description: `What type of object is M44?<br><br>
(a) Open cluster <br>
(b) Globular cluster <br>
(c) Planetary nebula <br>
(d) Elliptical galaxy <br>
(e) Stellar nursery`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 20px;">Concept: Deep-sky Messier catalog identification.</p>
<p><strong>Solution:</strong></p>
<p><strong>M44</strong> (Praesepe, also called the <em>Beehive Cluster</em>) is one of the nearest and brightest <strong>open star clusters</strong> to Earth (distance \\(\\approx 187\\text{ pc}\\), easily visible to the naked eye under dark skies).</p>
<p><strong>Answer: (a)</strong></p>`
    },
    {
        uniqueId: "q33_usaaao_2016",
        id: "Q33",
        competition: "USAAAO",
        year: 2016,
        round: "First Round",
        module: "O1",
        moduleName: "Blind Map Practice",
        difficultyClass: "theory",
        icon: "brain",
        difficultyText: "THEORY",
        title: "Host Constellation of M44",
        description: `To which constellation does M44 belong?<br><br>
(a) Gemini <br>
(b) Cancer <br>
(c) Leo <br>
(d) Monoceros <br>
(e) Lynx`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 20px;">Concept: Zodiac constellation landmarks and deep-sky objects.</p>
<p><strong>Solution:</strong></p>
<p>M44 (the Beehive Cluster / Praesepe) lies directly at the heart of the zodiac constellation <strong>Cancer</strong>, flanked by the stars Asellus Borealis (\\(\\gamma\\) Cnc) and Asellus Australis (\\(\\delta\\) Cnc).</p>
<p><strong>Answer: (b)</strong></p>`
    },
    {
        uniqueId: "q34_usaaao_2016",
        id: "Q34",
        competition: "USAAAO",
        year: 2016,
        round: "First Round",
        module: "O1",
        moduleName: "Blind Map Practice",
        difficultyClass: "theory",
        icon: "brain",
        difficultyText: "THEORY",
        title: "Stars Forming the Summer Triangle Asterism",
        description: `Which three stars make up the Summer Triangle?<br><br>
(a) Vega, Deneb, Altair <br>
(b) Regulus, Sirius, Rigel <br>
(c) Vega, Aldebaran, Antares <br>
(d) Arcturus, Antares, Aldebaran <br>
(e) Deneb, Rigel, Altair`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 20px;">Concept: Major seasonal northern-hemisphere naked-eye asterisms.</p>
<p><strong>Solution:</strong></p>
<p>The <strong>Summer Triangle</strong> is formed by the brightest stars of three prominent northern summer constellations:</p>
<ul>
    <li><strong>Vega</strong> (\\(\\alpha\\) Lyrae)</li>
    <li><strong>Deneb</strong> (\\(\\alpha\\) Cygni)</li>
    <li><strong>Altair</strong> (\\(\\alpha\\) Aquilae)</li>
</ul>
<p><strong>Answer: (a)</strong></p>`
    }
];
