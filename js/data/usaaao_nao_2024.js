// js/data/usaaao_nao_2024.js
// Complete 2024 USAAAO National Astronomy Competition (NAO / Second Round)
// 8 Free-Response Problems: Short (P1–P3), Medium (P4–P6), Long (P7–P8) — 225 points total.

export const usaaao_nao_2024 = [
    {
        uniqueId: "p1_usaaao_nao_2024",
        id: "P1",
        competition: "USAAAO",
        year: 2024,
        round: "NAO / Second Round",
        format: "free-response",
        module: "T7",
        moduleName: "Stellar Evolution",
        difficultyClass: "medium",
        icon: "fire",
        difficultyText: "5.5 / 10.0",
        title: "Boomerang Nebula: Adiabatic Cooling of an Expanding Shell (Short Q1)",
        description: `<p><span class="nao-points-tag">[Short Q1 · 15 points]</span> The Boomerang Nebula is the coldest known place in the universe (outside of labs on Earth), with a temperature of just \\(1\\text{ K}\\). The nebula is a rapidly expanding cloud of gas ejected from a red giant star, with a radius of \\(1\\text{ light year}\\) and an unusually high expansion velocity of \\(165\\text{ km/s}\\). Let's make a highly simplified model to understand why it's so cold.</p>
<p class="nao-subpart"><strong>(a) (2 points)</strong> Observations show that the nebula is gradually warming up near the very edge where it's in thermal contact with the surrounding interstellar medium, but it has not yet had time to reach thermal equilibrium with its environment by exchanging heat. (This is due to the rapid expansion — most such nebulae would take much longer to expand to this size.) However, it has done work on its environment, by pushing the interstellar medium out of the way as it expands. Let's approximate that no heat has been exchanged at all. In thermodynamics, what is the name for this kind of process?</p>
<p class="nao-subpart"><strong>(b) (6 points)</strong> Assume that the nebula is an ideal gas, expanding as a spherical shell which maintains a constant thickness. In this kind of process, an ideal gas follows a relation \\(P V^\\gamma = \\text{constant}\\), where \\(\\gamma = \\frac{5}{3}\\). Based on this relation, how does the temperature \\(T\\) of the gas scale with the radius \\(r\\) of the gas as it expands?</p>
<p class="nao-subpart"><strong>(c) (7 points)</strong> At very high temperature (right after ejection from the star) hydrogen is a plasma and so cannot be modeled as an ideal gas. For simplicity, take the initial temperature and radius of the cloud (once it has cooled down enough to no longer be a plasma) to be \\(10{,}000\\text{ K}\\) and \\(50\\text{ AU}\\). What should the temperature be now, after the rapid expansion?</p>`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 16px;">Concept: Adiabatic thermodynamic expansion of a monatomic ideal-gas shell (constant thickness \\(\\implies V \\propto r^2\\)) cooling below the \\(2.73\\text{ K}\\) CMB temperature.</p>
<img src="assets/img/figures/usaaao_nao/p1_usaaao_nao_2024_sol.svg" alt="USAAAO NAO 2024 P1 Solution — Boomerang Nebula Adiabatic Shell Cooling Below the 2.73 K CMB" class="user-diagram" onclick="window.openImageModal(this)">
<p><strong>Part (a): Thermodynamic Process</strong></p>
<p>A process in which a gas expands and performs work on its surroundings without exchanging heat (\\(\\delta Q = 0\\)) is an <strong>adiabatic process</strong>.</p>
<p><strong>Part (b): Temperature–Radius Scaling Law</strong></p>
<p>From the ideal gas law \\(PV = N k_B T \\implies P \\propto T V^{-1}\\). Substituting into \\(P V^\\gamma = \\text{constant}\\):</p>
<p>$$ T V^{\\gamma - 1} = \\text{constant} \\implies T \\propto V^{1 - \\gamma} $$</p>
<p>Because the nebula expands as a thin spherical shell of <em>constant thickness</em> \\(\\Delta r\\), its volume is \\(V = 4\\pi r^2 \\Delta r \\propto r^2\\) (not \\(r^3\\)!). With \\(\\gamma = \\frac{5}{3}\\):</p>
<p>$$ T \\propto (r^2)^{1 - 5/3} = r^{2(-2/3)} = \\mathbf{r^{-4/3}} $$</p>
<p><strong>Part (c): Present-Day Temperature of the Nebula</strong></p>
<p>Using \\(1\\text{ ly} = 9.461 \\times 10^{15}\\text{ m} = 63{,}241\\text{ AU}\\), so \\(r / r_0 = \\frac{63{,}241\\text{ AU}}{50\\text{ AU}} = 1264.8\\):</p>
<p>$$ T = T_0 \\left(\\frac{r}{r_0}\\right)^{-4/3} = (10{,}000\\text{ K})(1264.8)^{-4/3} = (10{,}000\\text{ K})(7.31 \\times 10^{-5}) \\approx \\mathbf{0.73\\text{ K}} \\quad (\\approx \\mathbf{0.7\\text{ K}}) $$</p>
<p><em>(Remarkably close to the observed \\(\\sim 1\\text{ K}\\) temperature, confirming how rapid adiabatic expansion allows the Boomerang Nebula to cool even below the \\(2.73\\text{ K}\\) Cosmic Microwave Background!)</em></p>`
    },
    {
        uniqueId: "p2_usaaao_nao_2024",
        id: "P2",
        competition: "USAAAO",
        year: 2024,
        round: "NAO / Second Round",
        format: "free-response",
        module: "T9",
        moduleName: "Planetary Systems and Formation",
        difficultyClass: "medium",
        icon: "fire",
        difficultyText: "6.0 / 10.0",
        title: "Gegenschein: Zodiacal Dust Surface Density at the Antisolar Point (Short Q2)",
        description: `<p><span class="nao-points-tag">[Short Q2 · 10 points]</span> David the astronomy enthusiast loves looking at stars! Specifically, he particularly enjoys looking at stars on the ecliptic. One day, he is out stargazing at midnight (local solar time) and looks at the antisolar point (the point on the celestial sphere exactly opposite to the Sun). He notices a faint glow of magnitude \\(12\\text{ mag/arcsec}^2\\), and after some research he concludes that this is caused by a phenomenon known as <em>gegenschein</em>, where Solar System dust is lit up by the Sun and reflects some light back towards Earth. These particles are in an orbit of \\(2.06\\text{ AU}\\) around the Sun. Assuming the radii of these particles are around \\(1\\text{ cm}\\) and their albedo is \\(0.14\\), estimate the density of these particles. Express your answer in particles per square arcsecond.</p>
<img src="assets/img/figures/usaaao_nao/p2_usaaao_nao_2024_desc.svg" alt="USAAAO NAO 2024 P2 — Gegenschein Opposition Geometry at the Antisolar Point" class="user-diagram" onclick="window.openImageModal(this)">`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 16px;">Concept: Opposition geometry of interplanetary dust, converting surface brightness (\\(\\text{mag/arcsec}^2\\)) to reflected luminosity per square arcsecond, and single-particle solar reflection power.</p>
<img src="assets/img/figures/usaaao_nao/p2_usaaao_nao_2024_sol.svg" alt="USAAAO NAO 2024 P2 Solution — Opposition Reflected Flux &amp; Particle Angular Density" class="user-diagram" onclick="window.openImageModal(this)">
<p><strong>Step 1: Luminosity Emitted per Square Arcsecond of Sky</strong></p>
<p>Because the dust grains are observed at the antisolar point (opposition) at heliocentric distance \\(R = 2.06\\text{ AU}\\), their distance from Earth is \\(d = R - 1\\text{ AU} = 1.06\\text{ AU} = 5.139 \\times 10^{-6}\\text{ pc}\\). Combining the distance modulus \\(m - M = 5\\log_{10}\\!\\left(\\frac{d}{10\\text{ pc}}\\right)\\) with \\(M - M_\\odot = -2.5\\log_{10}\\!\\left(\\frac{L}{L_\\odot}\\right)\\):</p>
<p>$$ L = L_\\odot \\left(\\frac{d}{10\\text{ pc}}\\right)^2 10^{(M_\\odot - m)/2.5} $$</p>
<p>Using the Sun's visual absolute magnitude \\(M_{V,\\odot} = 4.83\\), \\(L_\\odot = 3.828 \\times 10^{26}\\text{ W}\\), and \\(m = 12\\):</p>
<p>$$ L = (3.828 \\times 10^{26}\\text{ W})\\left(\\frac{5.139 \\times 10^{-6}\\text{ pc}}{10\\text{ pc}}\\right)^2 10^{(4.83 - 12)/2.5} = 1.37 \\times 10^{11}\\text{ W per arcsec}^2 $$</p>
<p><em>(Using \\(M_{\\text{bol},\\odot} = 4.74\\) gives \\(L = 1.26 \\times 10^{11}\\text{ W}\\), yielding \\(8.94 \\times 10^{12}\\text{ particles/arcsec}^2\\).)</em></p>
<p><strong>Step 2: Reflected Power of a Single Dust Particle</strong></p>
<p>At heliocentric distance \\(R = 2.06\\text{ AU} = 3.082 \\times 10^{11}\\text{ m}\\), a grain of radius \\(r_p = 1\\text{ cm} = 0.01\\text{ m}\\) and albedo \\(a = 0.14\\) intercepts and reflects solar power:</p>
<p>$$ L_p = \\frac{L_\\odot}{4\\pi R^2} \\cdot a\\pi r_p^2 = \\frac{3.828 \\times 10^{26}}{4\\pi(3.082 \\times 10^{11})^2} (0.14)\\pi(0.01)^2 = 0.0141\\text{ W} $$</p>
<p><strong>Step 3: Angular Number Density of Particles</strong></p>
<p>Assuming isotropic reflection (note: accounting for backscattering into \\(2\\pi\\text{ sr}\\) divides by 2, which is also acceptable):</p>
<p>$$ N = \\frac{L}{L_p} = \\frac{1.37 \\times 10^{11}\\text{ W/arcsec}^2}{0.0141\\text{ W/particle}} \\approx \\mathbf{9.71 \\times 10^{12}\\text{ particles/arcsec}^2} $$</p>`
    },
    {
        uniqueId: "p3_usaaao_nao_2024",
        id: "P3",
        competition: "USAAAO",
        year: 2024,
        round: "NAO / Second Round",
        format: "free-response",
        module: "T1",
        moduleName: "Positional Astronomy and Celestial Mechanics",
        difficultyClass: "hard",
        icon: "fire",
        difficultyText: "7.2 / 10.0",
        title: "Regular Dodecahedron Star Configuration & Minimum 5th-Nearest Zenith Angle (Short Q3)",
        description: `<p><span class="nao-points-tag">[Short Q3 · 15 points]</span> Astronomer Evan noticed that there is a group of stars \\(\\{X_1, X_2, \\dots, X_{12}\\}\\) which forms a perfect dodecahedron around the Earth.</p>
<div style="text-align: center; margin: 16px 0;"><img src="assets/img/USAAAO_NAO_2024/P3_fig1_USAAAO_NAO_2024.jpeg" class="problem-diagram" onclick="window.openImageModal(this)" alt="Regular dodecahedron with 12 pentagonal faces centered around the Earth"></div>
<p>Evan went outside to observe some of these stars. At a particular moment in time, he computed the angle</p>
<p>$$ \\delta_Z = \\max(Z X_{a_1}, Z X_{a_2}, Z X_{a_3}, Z X_{a_4}, Z X_{a_5}), $$</p>
<p>where \\(Z\\) is his zenith and \\(\\{a_1, a_2, \\dots, a_5\\}\\) are the indices of the five closest stars in angular distance to \\(Z\\). Compute the minimum possible value of \\(\\delta_Z\\) that he could have observed. <em>(Note that \\(\\delta_Z\\) is not a declination; the stars lie at the vertices of the regular dodecahedron shown, which has 12 pentagonal faces and 20 vertices.)</em></p>`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 16px;">Concept: Spherical trigonometry on a regular dodecahedron — symmetry minimization of the maximum distance to 5 nearest vertices and solving the face-center spherical triangle.</p>
<div style="text-align: center; margin: 16px 0;"><img src="assets/img/USAAAO_NAO_2024/P3_fig2_USAAAO_NAO_2024.jpeg" class="problem-diagram" onclick="window.openImageModal(this)" alt="Labeled pentagonal face ABCDE on the regular dodecahedron"></div>
<p><strong>Step 1: Optimal Zenith Position \\(Z\\)</strong></p>
<p>By symmetry, the maximum angular distance \\(\\delta_Z\\) to the 5 closest vertices of a regular dodecahedron is minimized when the zenith \\(Z\\) points straight through the <strong>center of one of the 12 pentagonal faces</strong>, say face \\(ABCDE\\). At this symmetric point, all five vertices of that face are equidistant from \\(Z\\): \\(ZA = ZB = ZC = ZD = ZE = X\\). Moving \\(Z\\) off the face center necessarily pushes at least one of those five vertices further away (increasing the 5th-nearest distance above \\(X\\)).</p>
<p><strong>Step 2: Angles of Spherical Triangle \\(\\triangle ZAE\\)</strong></p>
<p>Project the dodecahedron radially onto the unit celestial sphere centered at Earth:</p>
<ul>
<li>Looking straight down at face center \\(Z\\), the 5-fold rotational symmetry of the pentagon divides \\(360^\\circ\\) equally, giving \\(\\angle AZE = \\frac{360^\\circ}{5} = 72^\\circ\\).</li>
<li>Looking straight down at vertex \\(E\\), three identical pentagonal faces meet symmetrically, so each spherical face angle is \\(\\angle DEA = \\frac{360^\\circ}{3} = 120^\\circ\\). By reflection symmetry across meridian \\(ZE\\), \\(\\angle ZEA = \\angle ZAE = \\frac{120^\\circ}{2} = 60^\\circ\\).</li>
</ul>
<p><strong>Step 3: Solving for \\(X = ZA = ZE\\) via Spherical Trigonometry</strong></p>
<p>Let \\(Y = AE\\) be the spherical edge length of the dodecahedron. Applying the spherical law of cosines and spherical law of sines to isosceles triangle \\(\\triangle ZEA\\):</p>
<p>$$ \\cos Y = \\cos^2 X + \\sin^2 X \\cos 72^\\circ = 1 - \\sin^2 X(1 - \\cos 72^\\circ) = 1 - 2\\sin^2 X\\sin^2 36^\\circ $$
$$ \\frac{\\sin X}{\\sin 60^\\circ} = \\frac{\\sin Y}{\\sin 72^\\circ} \\implies \\sin X = \\frac{\\sin 60^\\circ}{\\sin 72^\\circ}\\sin Y $$</p>
<p>Substituting \\(\\sin X\\) into the first identity and dividing through by \\(1 - \\cos Y > 0\\) (using \\(\\sin^2 Y = (1 - \\cos Y)(1 + \\cos Y)\\)):</p>
<p>$$ 1 - \\cos Y = 2(1 - \\cos Y)(1 + \\cos Y)\\frac{\\sin^2 60^\\circ \\sin^2 36^\\circ}{\\sin^2 72^\\circ} $$
$$ 1 + \\cos Y = \\frac{1}{2}\\left(\\frac{\\sin 72^\\circ}{\\sin 36^\\circ \\sin 60^\\circ}\\right)^2 = \\frac{1}{2}\\left(\\frac{2\\cos 36^\\circ}{\\sqrt{3}/2}\\right)^2 = \\frac{8}{3}\\cos^2 36^\\circ $$</p>
<p>Using \\(\\cos 36^\\circ = \\frac{1 + \\sqrt{5}}{4}\\), we evaluate \\(\\cos Y = \\frac{8}{3}(0.809017)^2 - 1 = 0.745356 = \\frac{\\sqrt{5}}{3}\\), so \\(Y = 41.8103^\\circ\\). Finally:</p>
<p>$$ \\sin X = \\frac{\\sin 60^\\circ}{\\sin 72^\\circ}\\sin(41.8103^\\circ) = (0.91059)(0.66667) = 0.60706 \\implies X = \\mathbf{37.38^\\circ} $$</p>
<p><em>(Quick double-check via the spherical dual cosine law on angles: \\(\\cos X = \\frac{\\cos 60^\\circ + \\cos 60^\\circ\\cos 72^\\circ}{\\sin 60^\\circ\\sin 72^\\circ} = \\frac{0.5(1 + 0.30902)}{(0.86603)(0.95106)} = 0.79465 \\implies X = \\arccos(0.79465) = 37.377^\\circ\\)!)</em></p>`
    },
    {
        uniqueId: "p4_usaaao_nao_2024",
        id: "P4",
        competition: "USAAAO",
        year: 2024,
        round: "NAO / Second Round",
        format: "free-response",
        module: "T1",
        moduleName: "Positional Astronomy and Celestial Mechanics",
        difficultyClass: "medium",
        icon: "fire",
        difficultyText: "6.8 / 10.0",
        title: "Total Solar Eclipse: Umbral Geometry, Tidal Recession & Totality Duration (Medium Q1)",
        description: `<p><span class="nao-points-tag">[Medium Q1 · 30 points]</span> <em>Solar Eclipse</em></p>
<p>Throughout this question, you can use that the eccentricity of the Moon's orbit is \\(e_\\mathbb{C} = 0.055\\). We will use the simplifying assumptions that the Earth's orbit is circular with a radius of \\(1\\text{ AU}\\), the Earth has no axial tilt (i.e., the equator and ecliptic coincide), and the Moon's orbit lies exactly on the ecliptic.</p>
<p class="nao-subpart"><strong>(a) (7 points)</strong> Calculate the maximum distance of the Moon from the center of the Earth for a total solar eclipse to happen. Also calculate the distance of the Moon at perigee and apogee, and compare these three numbers.</p>
<p class="nao-subpart"><strong>(b) (3 points)</strong> The Moon is slowly moving away from the Earth due to tidal effects, with its semimajor axis increasing at \\(38\\text{ mm}\\) per year. Assuming its eccentricity remains the same, how many years in the future will total solar eclipses become impossible?</p>
<p class="nao-subpart"><strong>(c) (5 points)</strong> Assume there is a new moon at perigee. What is the Moon's speed relative to the Earth and the fixed background stars? You may neglect the mass of the Moon in comparison with the Earth.</p>
<p>For the remainder of this problem, consider an observer on the equator for whom the Sun is eclipsed at noon, and the Moon is at perigee.</p>
<p class="nao-subpart"><strong>(d) (3 points)</strong> The answer from (c) is the speed of the Moon in the geocentric frame in which the Earth and the background stars are fixed. However, for an eclipse, we are interested in the Moon's motion relative to the Sun instead of the background stars. What is the Moon's speed in a geocentric frame in which the Earth and the Sun are fixed? <em>(Hint: rotate the previous frame by the apparent angular velocity of the Sun.)</em></p>
<p class="nao-subpart"><strong>(e) (6 points)</strong> What is the diameter of the Moon's shadow on the observer?</p>
<p class="nao-subpart"><strong>(f) (6 points)</strong> What is the duration of totality for the observer?</p>`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 16px;">Concept: Similar triangles for the lunar umbral cone, lunar tidal evolution, Keplerian vis-viva speed at perigee, synodic frame transformation, and equatorial shadow-crossing duration.</p>
<p><strong>Part (a): Maximum Lunar Distance for Totality vs. Perigee &amp; Apogee</strong></p>
<div style="text-align: center; margin: 16px 0;"><img src="assets/img/USAAAO_NAO_2024/P4_fig1_USAAAO_NAO_2024.jpeg" class="problem-diagram" onclick="window.openImageModal(this)" alt="Similar triangles geometry for the Moon's umbral shadow cone reaching Earth's center"></div>
<p>For the Moon's umbral shadow cone to reach Earth's center (at \\(1\\text{ AU} = 1.496 \\times 10^{11}\\text{ m}\\) from the Sun), similar right triangles \\(\\triangle\\oplus\\mathbb{C}A \\sim \\triangle\\oplus\\odot B\\) give the maximum center-to-center distance \\(x\\):</p>
<p>$$ \\frac{x}{R_\\mathbb{C}} = \\frac{1\\text{ AU}}{R_\\odot} \\implies x = (1\\text{ AU})\\frac{R_\\mathbb{C}}{R_\\odot} = (1.496 \\times 10^{11}\\text{ m})\\frac{1.737 \\times 10^6\\text{ m}}{6.96 \\times 10^8\\text{ m}} = 3.734 \\times 10^8\\text{ m} \\approx \\mathbf{3.73 \\times 10^8\\text{ m}} $$</p>
<p><em>(Accounting for the Earth's subsolar surface being closer by \\(R_\\oplus = 6.371 \\times 10^6\\text{ m}\\) gives \\(x_{\\text{surf}} = (1\\text{ AU} - R_\\oplus)\\frac{R_\\mathbb{C}}{R_\\odot} + R_\\oplus = 3.80 \\times 10^8\\text{ m}\\), also accepted!)</em></p>
<p>With \\(a_\\mathbb{C} = 3.844 \\times 10^8\\text{ m}\\) and \\(e_\\mathbb{C} = 0.055\\), the lunar perigee and apogee distances are:</p>
<p>$$ r_p = (1 - e_\\mathbb{C})a_\\mathbb{C} = (0.945)(3.844 \\times 10^8\\text{ m}) = \\mathbf{3.633 \\times 10^8\\text{ m}} \\approx \\mathbf{3.63 \\times 10^8\\text{ m}} $$
$$ r_a = (1 + e_\\mathbb{C})a_\\mathbb{C} = (1.055)(3.844 \\times 10^8\\text{ m}) = \\mathbf{4.055 \\times 10^8\\text{ m}} \\approx \\mathbf{4.06 \\times 10^8\\text{ m}} $$</p>
<p><strong>Comparison:</strong> Since \\(r_p < x < r_a\\), the threshold distance lies strictly between perigee and apogee — explaining why Earth experiences <em>both</em> total solar eclipses (near perigee) and annular solar eclipses (near apogee).</p>
<p><strong>Part (b): Time Until Total Solar Eclipses Cease</strong></p>
<p>Total eclipses become impossible once even perigee exceeds \\(x\\), requiring \\(a_{\\text{final}} = \\frac{x}{1 - e_\\mathbb{C}}\\):</p>
<p>$$ a_{\\text{final}} = \\frac{3.7336 \\times 10^8\\text{ m}}{0.945} = 3.9509 \\times 10^8\\text{ m} \\implies \\Delta a = a_{\\text{final}} - a_\\mathbb{C} = 1.069 \\times 10^7\\text{ m} $$</p>
<p>At \\(\\dot{a} = 38\\text{ mm/yr} = 0.038\\text{ m/yr}\\):</p>
<p>$$ t = \\frac{1.069 \\times 10^7\\text{ m}}{0.038\\text{ m/yr}} \\approx \\mathbf{2.8 \\times 10^8\\text{ years}} $$</p>
<p><em>(Using the surface-corrected threshold \\(x_{\\text{surf}} = 3.80 \\times 10^8\\text{ m}\\) gives \\(\\mathbf{4.6\\text{–}4.7 \\times 10^8\\text{ years}}\\), also fully valid.)</em></p>
<p><strong>Part (c): Sidereal Speed of the Moon at Perigee</strong></p>
<p>From the vis-viva equation \\(v_p = \\sqrt{GM_\\oplus\\left(\\frac{2}{r_p} - \\frac{1}{a_\\mathbb{C}}\\right)}\\):</p>
<p>$$ v_p = \\sqrt{\\frac{(6.674 \\times 10^{-11})(5.972 \\times 10^{24})}{3.844 \\times 10^8}\\left(\\frac{2}{0.945} - 1\\right)} = \\mathbf{1076\\text{ m/s}} \\approx \\mathbf{1.08 \\times 10^3\\text{ m/s}} $$</p>
<p><strong>Part (d): Moon's Speed in the Earth–Sun Co-Rotating Frame</strong></p>
<p>In the geocentric frame, the Sun appears to move eastward (prograde, the same direction as the Moon's orbital motion) at angular rate \\(\\omega_\\odot = \\frac{2\\pi}{1\\text{ sidereal yr}} = \\frac{2\\pi}{365.2564 \\times 86{,}400\\text{ s}} = 1.991 \\times 10^{-7}\\text{ rad/s}\\). Subtracting this co-rotation velocity at distance \\(r_p\\):</p>
<p>$$ v_{p,\\text{syn}} = v_p - \\omega_\\odot r_p = 1076.3\\text{ m/s} - (1.991 \\times 10^{-7})(3.6326 \\times 10^8)\\text{ m/s} = 1076.3 - 72.3 = \\mathbf{1004\\text{ m/s}} \\approx \\mathbf{1.00 \\times 10^3\\text{ m/s}} $$</p>
<p><strong>Part (e): Diameter of the Umbral Shadow at the Equatorial Subsolar Observer</strong></p>
<div style="text-align: center; margin: 16px 0;"><img src="assets/img/USAAAO_NAO_2024/P4_fig2_USAAAO_NAO_2024.jpeg" class="problem-diagram" onclick="window.openImageModal(this)" alt="Geometry of Moon's umbral shadow cone intersecting the Earth's equatorial surface at subsolar point O"></div>
<p>The umbra tapers linearly from diameter \\(2R_\\mathbb{C}\\) at the Moon down to \\(0\\) at the cone apex \\(X\\), a distance \\(x\\) behind the Moon (treating the shadow cone length \\(x \\approx 3.7336 \\times 10^8\\text{ m}\\) as constant for \\(r_p \\ll 1\\text{ AU}\\)). The subsolar observer sits at distance \\(r_p - R_\\oplus\\) from the Moon, so the distance from the observer to the apex \\(X\\) is \\(x - (r_p - R_\\oplus) = x - r_p + R_\\oplus\\). By similar triangles \\(\\triangle X\\mathbb{C}A \\sim \\triangle XOE\\):</p>
<p>$$ D = (x - r_p + R_\\oplus)\\frac{2R_\\mathbb{C}}{x} = (3.7336 \\times 10^8 - 3.6326 \\times 10^8 + 6.371 \\times 10^6)\\frac{2(1.737 \\times 10^6)}{3.7336 \\times 10^8} = \\mathbf{153.2\\text{ km}} \\approx \\mathbf{150\\text{ km}} $$</p>
<p><strong>Part (f): Duration of Totality</strong></p>
<p>At local noon on the equator, Earth's rotation carries the observer eastward (in the <em>same</em> direction as the lunar shadow!) at speed:</p>
<p>$$ v_s = \\frac{2\\pi R_\\oplus}{86{,}400\\text{ s}} = \\frac{2\\pi(6.371 \\times 10^6\\text{ m})}{86{,}400\\text{ s}} = 463.3\\text{ m/s} $$</p>
<p>The shadow therefore sweeps across the observer at relative speed \\(v_{\\text{rel}} = v_{p,\\text{syn}} - v_s = 1004 - 463.3 = 540.7\\text{ m/s}\\), giving totality duration:</p>
<p>$$ t_{\\text{tot}} = \\frac{D}{v_{p,\\text{syn}} - v_s} = \\frac{153.24 \\times 10^3\\text{ m}}{540.7\\text{ m/s}} = \\mathbf{283\\text{ s}} = \\mathbf{4.7\\text{ min}} $$</p>`
    },
    {
        uniqueId: "p5_usaaao_nao_2024",
        id: "P5",
        competition: "USAAAO",
        year: 2024,
        round: "NAO / Second Round",
        format: "free-response",
        module: "T12",
        moduleName: "Cosmology and the Structure of the Universe",
        difficultyClass: "hard",
        icon: "fire",
        difficultyText: "7.5 / 10.0",
        title: "Neutrino Decoupling & Piecewise Radiation–Matter Friedmann Cosmology (Medium Q2)",
        description: `<p><span class="nao-points-tag">[Medium Q2 · 25 points]</span> <em>Neutrino Decoupling</em></p>
<p>At the beginning of the Universe, immediately following inflation, neutrinos were in thermal equilibrium with other radiation and matter, maintained through weak interactions. As the Universe expanded and the temperature of the Universe dropped, the rate of these weak interactions decreased until thermal equilibrium was no longer maintained, and neutrinos began to propagate freely through the Universe. This event is called <em>neutrino decoupling</em>, and occurred at about \\(t_n = 1\\text{ sec}\\) after the Big Bang. Initially, the energy density of radiation was greater than that of matter, but as energy of radiation decreased with cosmological expansion, eventually the energy density of radiation fell below that of matter. This earlier period is called the radiation-dominated era, while the later period is called the matter-dominated era, with a transition time of about \\(t_r = 50{,}000\\text{ yr}\\).</p>
<p class="nao-subpart"><strong>(a) (4 points)</strong> Write proportionalities for the energy density of matter \\(\\rho_m(a)\\) and the energy density of radiation \\(\\rho_r(a)\\) as a function of scale factor. Your answer should look like \\(\\rho_m(a) \\propto f(a)\\) and \\(\\rho_r(a) \\propto g(a)\\). <em>(Hint: radiation is redshifted with cosmological expansion, while matter is not.)</em></p>
<p class="nao-subpart"><strong>(b) (6 points)</strong> Using the Friedmann equation</p>
<p>$$ H^2 = \\left(\\frac{\\dot{a}}{a}\\right)^2 = \\frac{8\\pi G}{3}\\rho - \\frac{kc^2}{a^2}, $$</p>
<p>derive proportionalities for the evolution of a matter-dominated and a radiation-dominated Universe, \\(a_m(t)\\) and \\(a_r(t)\\). Take \\(t\\) to be the time since the start of the Universe in each case, assuming the Universe was always made of only matter or only radiation. Assume no curvature or cosmological constant. Derivation required for credit.</p>
<p>From this point forwards, take the simple (and unrealistic) assumption that in the radiation-dominated era, our Universe was entirely made up of radiation from the start up to some time \\(t_r\\), then was entirely made up by matter afterwards in the matter-dominated era.</p>
<p class="nao-subpart"><strong>(c) (10 points)</strong> Using the conditions that the scale factor \\(a(t)\\) and expansion rate \\(H(t) = \\frac{\\dot{a}(t)}{a(t)}\\) of our Universe must be continuous, write expressions for the scale factor \\(a(t)\\) of our Universe for \\(t < t_r\\) and \\(t > t_r\\), up to a single scaling constant. Do not substitute in the value of \\(t_r\\) yet.</p>
<p class="nao-subpart"><strong>(d) (2 points)</strong> Solve for the scaling constant in the previous part in terms of \\(t_r\\) and \\(t_0\\), the current age of our Universe.</p>
<p class="nao-subpart"><strong>(e) (3 points)</strong> For a boundary between matter and radiation-dominated eras of \\(t_r = 50{,}000\\text{ yr}\\), estimate the temperature \\(T_n\\) of the Universe at the time of neutrino decoupling. The current age of the Universe is \\(t_0 = 13.8\\text{ billion years}\\), and the current temperature of the Universe is \\(T_0 = 2.73\\text{ K}\\).</p>`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 16px;">Concept: Cosmological dilution of matter vs. radiation, flat Friedmann power-law solutions, \\(C^1\\) matching (time-offset boundary condition) across matter–radiation equality, and temperature scaling \\(T \\propto a^{-1}\\).</p>
<img src="assets/img/figures/usaaao_nao/p5_usaaao_nao_2024_sol.svg" alt="USAAAO NAO 2024 P5 Solution — C¹-Matched Piecewise Radiation–Matter Scale Factor a(t)" class="user-diagram" onclick="window.openImageModal(this)">
<p><strong>Part (a): Energy Density Scalings</strong></p>
<ul>
<li><strong>Non-relativistic matter:</strong> Particle number and rest energy per particle remain fixed while comoving volume grows as \\(V \\propto a^3\\), so \\(\\mathbf{\\rho_m(a) \\propto a^{-3}}\\).</li>
<li><strong>Radiation (photons/relativistic species):</strong> Number density dilutes as \\(a^{-3}\\) AND each photon's wavelength stretches as \\(\\lambda \\propto a\\) (so its energy \\(E = hc/\\lambda \\propto a^{-1}\\)), giving \\(\\mathbf{\\rho_r(a) \\propto a^{-4}}\\).</li>
</ul>
<p><strong>Part (b): Pure Matter and Pure Radiation Scale Factors</strong></p>
<p>For a flat universe (\\(k = 0\\)) with power-law ansatz \\(a(t) = b t^c\\), we have \\(\\dot{a}/a = c/t \\implies H^2 \\propto t^{-2}\\):</p>
<ul>
<li><strong>Matter-dominated (\\(\\rho \\propto a^{-3}\\)):</strong> \\(t^{-2} \\propto (t^c)^{-3} = t^{-3c} \\implies 3c = 2 \\implies c = \\frac{2}{3} \\implies \\mathbf{a_m(t) \\propto t^{2/3}}\\).</li>
<li><strong>Radiation-dominated (\\(\\rho \\propto a^{-4}\\)):</strong> \\(t^{-2} \\propto (t^c)^{-4} = t^{-4c} \\implies 4c = 2 \\implies c = \\frac{1}{2} \\implies \\mathbf{a_r(t) \\propto t^{1/2}}\\).</li>
</ul>
<p><strong>Part (c): Matching Both \\(a(t)\\) and \\(H(t)\\) Continuously at \\(t = t_r\\)</strong></p>
<p>Naively writing \\(a_r(t) = b_r t^{1/2}\\) and \\(a_m(t) = b_m t^{2/3}\\) gives \\(H_r(t_r) = \\frac{1}{2t_r} \\neq \\frac{2}{3t_r} = H_m(t_r)\\)! The missing degree of freedom is that the matter-dominated phase did NOT start at \\(t = 0\\): extrapolating \\(a_m(t)\\) backward hits zero at some effective offset time \\(t_* \\neq 0\\). Thus:</p>
<p>$$ a_r(t) = b_r t^{1/2} \\quad (t < t_r), \\qquad a_m(t) = b_m (t - t_*)^{2/3} \\quad (t > t_r) $$</p>
<p>Enforcing continuity of \\(H(t) = \\dot{a}/a\\) at \\(t = t_r\\):</p>
<p>$$ \\frac{1}{2t_r} = \\frac{2}{3(t_r - t_*)} \\implies t_r - t_* = \\frac{4}{3}t_r \\implies t_* = -\\frac{1}{3}t_r $$</p>
<p>Enforcing continuity of \\(a(t)\\) at \\(t = t_r\\):</p>
<p>$$ b_r t_r^{1/2} = b_m \\left(t_r + \\frac{t_r}{3}\\right)^{2/3} = b_m \\left(\\frac{4}{3}\\right)^{2/3} t_r^{2/3} \\implies b_r = b_m \\left(\\frac{4}{3}\\right)^{2/3} t_r^{1/6} $$</p>
<p>Hence, in terms of the single constant \\(b_m\\):</p>
<p>$$ a(t) = \\begin{cases} b_m \\left(\\dfrac{4}{3}\\right)^{2/3} t_r^{1/6} t^{1/2}, & t < t_r \\\\[8pt] b_m \\left(t + \\dfrac{t_r}{3}\\right)^{2/3}, & t > t_r \\end{cases} $$</p>
<p><strong>Part (d): Solving for \\(b_m\\)</strong></p>
<p>By standard cosmological normalization, the scale factor today is \\(a(t_0) = a_0 = 1\\). Since \\(t_0 > t_r\\):</p>
<p>$$ b_m \\left(t_0 + \\frac{t_r}{3}\\right)^{2/3} = 1 \\implies \\mathbf{b_m = \\left(t_0 + \\frac{t_r}{3}\\right)^{-2/3}} $$</p>
<p><strong>Part (e): Temperature at Neutrino Decoupling (\\(t_n = 1\\text{ s}\\))</strong></p>
<p>Substituting \\(t_0 = 1.38 \\times 10^{10}\\text{ yr} = 4.355 \\times 10^{17}\\text{ s}\\), \\(t_r = 5 \\times 10^4\\text{ yr} = 1.578 \\times 10^{12}\\text{ s}\\), and \\(t_n = 1\\text{ s} < t_r\\):</p>
<p>$$ a(1\\text{ s}) = \\left(\\frac{4/3}{t_0 + t_r/3}\\right)^{2/3} t_r^{1/6} (1\\text{ s})^{1/2} = 2.275 \\times 10^{-10} $$</p>
<p>Since blackbody radiation temperature scales as \\(T \\propto a^{-1}\\):</p>
<p>$$ T_n = \\frac{a_0}{a(1\\text{ s})} T_0 = \\frac{2.73\\text{ K}}{2.275 \\times 10^{-10}} \\approx \\mathbf{1.2 \\times 10^{10}\\text{ K}} \\quad (k_B T_n \\approx 1.0\\text{ MeV}) $$</p>`
    },
    {
        uniqueId: "p6_usaaao_nao_2024",
        id: "P6",
        competition: "USAAAO",
        year: 2024,
        round: "NAO / Second Round",
        format: "free-response",
        module: "T9",
        moduleName: "Planetary Systems and Formation",
        difficultyClass: "hard",
        icon: "fire",
        difficultyText: "7.2 / 10.0",
        title: "Spiff's Adventures: Limb Darkening, Tilted-Planet Habitability, Transit & Extinction (Medium Q3)",
        description: `<p><span class="nao-points-tag">[Medium Q3 · 30 points]</span> <em>Spiff's Adventures</em></p>
<p>Spaceman Spiff is exploring the distant reaches of the Milky Way. He ends up crashing on a very cold planet. He calls the corresponding star <em>Burner</em> and the planet <em>Ash</em>. Though there aren't signs of life nearby, Spiff wants to determine if Ash is habitable. <em>(You may assume the apparent magnitude of the Sun is \\(-26.74\\).)</em></p>
<p class="nao-subpart"><strong>(a) (5 points)</strong> The first thing Spiff observes is that Burner (seen through safe equipment!) is not uniformly bright over its disc in the sky. Indeed, the edges seem to be less bright than the center. Spiff opens up an astrophysics book (his computer is not working) and finds the following equation:</p>
<p>$$ I(\\tau, \\mu) = \\frac{3}{4\\pi}\\left(\\tau + \\mu + \\frac{2}{3}\\right) F(0) $$</p>
<p>Here, \\(I(\\tau, \\mu)\\) gives the intensity of light at optical depth \\(\\tau\\) and \\(\\mu = \\cos\\theta\\), where \\(\\theta\\) is the angle between the direction of the ray and the radial direction, and \\(F(0)\\) is the net flux at the surface. Help Spiff find the ratio of intensity of the center of Burner to the edge (as it appears to Spiff). What is this phenomenon called?</p>
<p class="nao-subpart"><strong>(b) (15 points)</strong> Spiff walks for a few days but doesn't find any life nearby. Over the many nights and days, Spiff makes several observations about Burner and Ash:</p>
<ul>
<li>The peak wavelength of Burner appears to be \\(500\\text{ nm}\\).</li>
<li>Before the ship crashed, Spiff had found the planet has a radius twice that of Earth and that it has a circular orbit around Burner.</li>
<li>Precise calculation yields that each solar (Burnar?) day is \\(192\\text{ hours}\\) long and that Burner moved \\(1^\\circ\\) against the background stars over a day.</li>
<li>The mass and radius of Burner are similar to that of the Sun.</li>
<li>Comparing the rotation of Burner (found by tracking a Burnerspot) to the sky, Spiff finds out that Ash has an axial tilt of \\(60^\\circ\\)! Spiff hypothesizes that, because of a thin atmosphere and other effects, the heat received from the star never redistributes to the part of Ash that is not exposed to the star, and is only emitted by the exposed part. Also somewhat peculiarly, the unexposed part always remains unexposed (Ash is always tilted towards Burner). Assume that Ash is at thermal equilibrium.</li>
</ul>
<p>What is the equilibrium temperature of Ash? Is it theoretically possible to have life on this planet?</p>
<p class="nao-subpart"><strong>(c) (4 points)</strong> Spiff, being the genius he is, manages to fix the spaceship on his own, weaves through a dangerous meteor field, and escapes Burner's system. When he is around \\(10\\text{ parsecs}\\) away, he stops and looks back at Burner. He realizes that he is still on Ash's plane of revolution when it starts transiting across Burner's disc. How long will the transit of Ash across Burner take in seconds?</p>
<p class="nao-subpart"><strong>(d) (6 points)</strong> Now Spiff has moved away further to \\(100\\text{ parsecs}\\) and has finally reached home. He looks back at Burner one last time. What is the apparent magnitude of the star (assuming the transit of Ash is not happening) for Spiff? Can he see it with his naked eye (Spiff is indeed human)? Assume that extinction is significant, and is equal to \\(2\\text{ mag/kpc}\\).</p>`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 16px;">Concept: Eddington grey-atmosphere limb darkening, Wien + Stefan–Boltzmann stellar luminosity, solid-angle radiative equilibrium on a tilted planet, central transit duration, and interstellar extinction.</p>
<img src="assets/img/figures/usaaao_nao/p6_usaaao_nao_2024_sol.svg" alt="USAAAO NAO 2024 P6 Solution — Eddington Limb Darkening &amp; Tilted Planet Ash Equilibrium" class="user-diagram" onclick="window.openImageModal(this)">
<p><strong>Part (a): Center-to-Limb Intensity Ratio &amp; Limb Darkening</strong></p>
<p>At the stellar surface (\\(\\tau = 0\\)): at the <strong>center</strong> of the disk the ray emerges radially (\\(\\theta = 0^\\circ \\implies \\mu = 1\\)), whereas at the <strong>edge (limb)</strong> the ray emerges tangentially (\\(\\theta = 90^\\circ \\implies \\mu = 0\\)):</p>
<p>$$ I(0, 1) = \\frac{3}{4\\pi}\\left(1 + \\frac{2}{3}\\right)F(0) = \\frac{5F(0)}{4\\pi}, \\qquad I(0, 0) = \\frac{3}{4\\pi}\\left(\\frac{2}{3}\\right)F(0) = \\frac{F(0)}{2\\pi} $$</p>
<p>Taking the ratio:</p>
<p>$$ \\frac{I_{\\text{center}}}{I_{\\text{edge}}} = \\frac{5/4}{1/2} = \\mathbf{\\frac{5}{2}} = \\mathbf{2.5} $$</p>
<p>This phenomenon is called <strong>limb darkening</strong> (lines of sight near the limb reach optical depth \\(\\tau \\sim 1\\) in higher, cooler atmospheric layers than lines of sight at disk center).</p>
<p><strong>Part (b): Equilibrium Temperature &amp; Habitability of Planet Ash</strong></p>
<p><strong>Step 1 — Burner's Luminosity:</strong> From Wien's Law with \\(\\lambda_{\\max} = 500\\text{ nm}\\), \\(T_B = \\frac{2.898 \\times 10^{-3}}{5.00 \\times 10^{-7}} = 5796\\text{ K}\\). Since \\(R_B = R_\\odot = 6.957 \\times 10^8\\text{ m}\\):</p>
<p>$$ L_B = 4\\pi R_B^2 \\sigma T_B^4 = 4\\pi(6.957 \\times 10^8)^2 (5.670 \\times 10^{-8})(5796)^4 = 3.891 \\times 10^{26}\\text{ W} $$</p>
<p><strong>Step 2 — Ash's Orbital Period &amp; Distance:</strong> Burner shifts \\(1^\\circ\\) per Ash-day against the background stars, so one full \\(360^\\circ\\) orbit takes \\(360\\) Ash-days of \\(192\\text{ hours}\\) each:</p>
<p>$$ P = \\frac{360 \\times 192\\text{ hr}}{24 \\times 365.25\\text{ hr/yr}} = 7.885\\text{ yr} $$</p>
<p>With \\(M_B = M_\\odot\\), Kepler's Third Law gives \\(d = a = P^{2/3} = (7.885)^{2/3} = 3.961\\text{ AU} = 5.926 \\times 10^{11}\\text{ m}\\).</p>
<p><strong>Step 3 — Radiative Equilibrium on the Exposed Fraction:</strong> Assuming a blackbody (albedo \\(0\\)) planet of radius \\(R_A = 2R_\\oplus = 1.274 \\times 10^7\\text{ m}\\), the absorbed power is:</p>
<p>$$ P_{\\text{abs}} = \\frac{\\pi R_A^2}{4\\pi d^2} L_B = 4.50 \\times 10^{16}\\text{ W} $$</p>
<p>With axial tilt \\(\\theta = 60^\\circ\\) permanently tilted toward Burner, the permanently dark polar cap around the away-facing pole spans polar half-angle \\(\\theta = 60^\\circ\\), covering solid angle \\(\\Omega_{\\text{dark}} = 2\\pi(1 - \\cos 60^\\circ) = \\pi\\text{ sr}\\) — exactly \\(\\frac{\\pi}{4\\pi} = \\frac{1}{4}\\) of the sphere! Thus the sunlit emitting area is \\(A_{\\text{emit}} = \\frac{3}{4}(4\\pi R_A^2) = 3\\pi R_A^2\\). Setting \\(P_{\\text{abs}} = 3\\pi R_A^2 \\sigma T_A^4\\):</p>
<p>$$ T_A = \\left(\\frac{L_B}{12\\pi d^2 \\sigma}\\right)^{1/4} = \\left(\\frac{4.50 \\times 10^{16}}{8.696 \\times 10^7}\\right)^{1/4} = \\mathbf{150.9\\text{ K}} $$</p>
<p>Because \\(151\\text{ K}\\) is far below the freezing point of water (\\(273\\text{ K}\\)) — and the unexposed polar cap is even colder — <strong>liquid water cannot exist on the surface, so Ash is too cold for Earth-like life</strong>.</p>
<p><strong>Part (c): Transit Duration of Ash Across Burner</strong></p>
<p>From first contact to fourth contact in the orbital plane, Ash's center travels across a total chord of \\(2(R_B + R_A)\\), subtending orbital angle:</p>
<p>$$ \\Delta\\theta = 2\\arcsin\\!\\left(\\frac{R_B + R_A}{d}\\right) = 2\\arcsin\\!\\left(\\frac{6.957 \\times 10^8 + 1.274 \\times 10^7}{5.926 \\times 10^{11}}\\right) = 0.1370^\\circ $$</p>
<p>Since Ash moves uniformly around its circular orbit of period \\(P = 7.885\\text{ yr} = 2.488 \\times 10^8\\text{ s}\\):</p>
<p>$$ t_{\\text{transit}} = \\frac{0.1370^\\circ}{360^\\circ} \\times 2.488 \\times 10^8\\text{ s} \\approx \\mathbf{9.46 \\times 10^4\\text{ s}} \\quad (\\approx 26.3\\text{ hr}) $$</p>
<p><strong>Part (d): Apparent Magnitude at \\(100\\text{ pc}\\) with Extinction</strong></p>
<p>Over \\(100\\text{ pc} = 0.1\\text{ kpc}\\), interstellar extinction adds \\(A = (2\\text{ mag/kpc})(0.1\\text{ kpc}) = 0.2\\text{ mag}\\). Comparing Burner's flux at \\(100\\text{ pc}\\) against the Sun's flux at \\(1\\text{ AU}\\) (\\(m_\\odot = -26.74\\)):</p>
<p>$$ m_B = -26.74 - 2.5\\log_{10}\\!\\left[\\frac{L_B / (100\\text{ pc})^2}{L_\\odot / (1\\text{ AU})^2}\\right] + A = -26.74 - 2.5\\log_{10}\\!\\left(\\frac{3.891}{3.828}\\right) + 5\\log_{10}(2.06265 \\times 10^7) + 0.2 $$
$$ m_B = -26.74 - 0.018 + 36.572 + 0.2 = \\mathbf{10.01} $$</p>
<p>Because the human naked-eye limiting magnitude is \\(\\approx 6\\) (much brighter than \\(10.01\\)), <strong>Spiff cannot see Burner with his naked eye</strong>.</p>`
    },
    {
        uniqueId: "p7_usaaao_nao_2024",
        id: "P7",
        competition: "USAAAO",
        year: 2024,
        round: "NAO / Second Round",
        format: "free-response",
        module: "T3",
        moduleName: "Astronomical Instrumentation",
        difficultyClass: "hard",
        icon: "fire",
        difficultyText: "8.2 / 10.0",
        title: "TESS (Terrestrial Earth Stalking Satellite): CCD SNR, Plate Scale & Light Curve (Long Q1)",
        description: `<p><span class="nao-points-tag">[Long Q1 · 50 points]</span> <em>TESS</em></p>
<p>David the observation master just launched his new telescope into a geostationary orbit, which he calls the <em>Terrestrial Earth Stalking Satellite (TESS)</em>! To test his telescope, he aims it straight down at his friend Matthew.</p>
<p class="nao-subpart"><strong>(a) (9 points)</strong> Assume Matthew is a perfect gray body radiator with an albedo of \\(a = 0.60\\). Matthew has a surface area of \\(1.95\\text{ m}^2\\) and a temperature of \\(37\\,^\\circ\\text{C}\\). Estimate his apparent bolometric magnitude as seen by TESS. You may make the slightly unrealistic assumption that Matthew is in full sunlight (i.e., his full surface area is reflecting light coming solely from the Sun). Also assume that the Earth's albedo is \\(0.30\\), that Matthew is directly below the telescope, and that he radiates isotropically. <em>(Hint: the Stefan–Boltzmann Law can be modified for gray bodies with albedo \\(a\\) by multiplying the power by a factor of \\((1 - a)\\). The absolute bolometric magnitude of the Sun is \\(4.74\\).)</em></p>
<p>Having captured images of Matthew, he is eager to analyze the data! However, due to various sources of noise, the picture isn't as clear as he expected. Table 1 gives some of the properties of the telescope's CCD camera:</p>
<div class="nao-table-wrap"><table class="nao-table">
<thead><tr><th>Dimensions</th><th>Pixel Size</th><th>Focal Length</th><th>Read Noise</th><th>Dark Current</th><th>Saturation</th><th>\\(m_0\\)</th></tr></thead>
<tbody><tr><td>\\(4096 \\times 4096\\)</td><td>\\(15\\,\\mu\\text{m}\\)</td><td>\\(3.14\\text{ m}\\)</td><td>\\(9\\,e^-\\)</td><td>\\(1.1\\,e^-/\\text{pix/s}\\)</td><td>\\(200{,}000\\,e^-\\)</td><td>\\(20.44\\)</td></tr></tbody>
</table></div>
<p class="nao-subpart"><strong>(b) (6 points)</strong> What is the maximum signal-to-noise ratio (SNR) David can get from a single exposure before his pixels saturate? What exposure time would this correspond to? <em>(Hint: \\(m_0\\) corresponds to the magnitude at which the detector registers \\(1\\text{ count/s}\\). For a single CCD pixel with photon flux \\(P\\), exposure time \\(t\\), dark current \\(D\\), and read noise \\(N_r\\): \\(\\text{SNR} = \\frac{Pt}{\\sqrt{Pt + Dt + N_r^2}}\\)).</em></p>
<p class="nao-subpart"><strong>(c) (10 points)</strong> Looking closer at the data, David realizes that there are photon sources other than Matthew. Specifically, the ground produces a lot of background noise. David realizes he cannot include these counts as signal, but they still contribute to the \\(\\sqrt{n}\\) photon (shot) noise. You can use the albedo of the Earth given in part (a) for your estimate, and assume that the temperature of the ground is \\(20\\,^\\circ\\text{C}\\). Calculate the new maximum signal-to-noise ratio and corresponding exposure time.</p>
<p>While analyzing his data, David notices something interesting. He notices that every \\(45\\text{ seconds}\\), the location of Matthew changes by \\(1\\text{ pixel}\\) (assume the direction of the motion is exactly parallel to the columns of the detector array). He wonders if this variation could be explained by small vibrations in his satellite.</p>
<p class="nao-subpart"><strong>(d) (3 points)</strong> What would the minimum angular velocity of the satellite have to be in order to explain this movement? Express your answer in arcseconds per minute.</p>
<p>Being the observational master that he is, David knows that his control of the satellite is far too precise for camera jitter to be a viable explanation. Furthermore, as more data comes in, he sees that the movement continues to be in a straight line, something unlikely to be observed if random shaking of the satellite was at fault. Knowing Matthew, he comes up with an alternative explanation: Matthew is in the middle of a cross country race!</p>
<p class="nao-subpart"><strong>(e) (4 points)</strong> What would the minimum velocity Matthew would have to run to produce this movement?</p>
<div style="display: flex; flex-wrap: wrap; justify-content: center; gap: 12px; margin: 16px 0;">
<img src="assets/img/USAAAO_NAO_2024/P7_fig1_USAAAO_NAO_2024.jpeg" class="problem-diagram" onclick="window.openImageModal(this)" alt="Figure 1(a): 2-minute light curve of Matthew showing 9 periodic dips down to relative intensity ~0.69" style="max-width: 48%;">
<img src="assets/img/USAAAO_NAO_2024/P7_fig2_USAAAO_NAO_2024.jpeg" class="problem-diagram" onclick="window.openImageModal(this)" alt="Figure 1(b): 18-second zoomed light curve of Matthew showing two dips of width ~1.8 seconds separated by ~13.2 seconds" style="max-width: 48%;">
</div>
<p>Although Matthew is too dim for David to achieve a reasonable SNR, as an observational master, David uses his knowledge of the dark arts to remove enough noise to do basic photometry experiments. Performing photometry on Matthew, David once again notices something interesting. Matthew's light curve has periodic dips! Figure 1 shows plots of the light curve.</p>
<p class="nao-subpart"><strong>(f)</strong> David hypothesizes that these dips are due to trees being planted at regular intervals along the route, blocking some fraction of the sunlight incident on Matthew (you may assume that the trees are not directly over Matthew and so they do not block any of the light reflected off him).</p>
<ol style="list-style-type: lower-roman; margin-left: 1.5rem;">
<li><strong>(5 points)</strong> How far apart are these trees planted?</li>
<li><strong>(5 points)</strong> Estimate the width of each tree.</li>
<li><strong>(8 points)</strong> By what factor (or percentage) does each tree reduce the incoming sunlight?</li>
</ol>`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 16px;">Concept: Combined thermal + reflected bolometric magnitude from geostationary orbit, CCD saturation-limited SNR with sky/ground background shot noise, plate scale &amp; angular resolution, and transit-like light-curve analysis.</p>
<img src="assets/img/figures/usaaao_nao/p7_usaaao_nao_2024_sol.svg" alt="USAAAO NAO 2024 P7 Solution — Geostationary CCD SNR(t) &amp; Ground Background Saturation" class="user-diagram" onclick="window.openImageModal(this)">
<p><strong>Part (a): Apparent Bolometric Magnitude of Matthew from Geostationary Orbit</strong></p>
<p>Matthew's total bolometric luminosity is the sum of his thermal gray-body emission (\\(T = 37 + 273.15 = 310.15\\text{ K}\\)) and the sunlight he reflects after atmospheric transmission \\((1 - a_\\oplus) = 0.70\\):</p>
<p>$$ L_{\\text{gb}} = (1 - a) A \\sigma T^4 = (0.40)(1.95)(5.670 \\times 10^{-8})(310.15)^4 = 409.3\\text{ W} $$
$$ L_{\\text{ref}} = (1 - a_\\oplus)\\,a\\,\\frac{L_\\odot}{4\\pi(1\\text{ AU})^2} A = (0.70)(0.60)(1361\\text{ W/m}^2)(1.95\\text{ m}^2) = 1114.8\\text{ W} $$
$$ L_{\\text{tot}} = L_{\\text{gb}} + L_{\\text{ref}} = 1524\\text{ W} $$</p>
<p>For a geostationary orbit (sidereal period \\(T_{\\text{sid}} = 86{,}164\\text{ s}\\), \\(\\omega = 2\\pi / T_{\\text{sid}}\\)), Kepler's Third Law gives orbital radius:</p>
<p>$$ r = \\left(\\frac{GM_\\oplus}{\\omega^2}\\right)^{1/3} = 4.216 \\times 10^7\\text{ m} \\approx 4.22 \\times 10^7\\text{ m} $$</p>
<p>Directly below TESS, Matthew's distance is \\(d = r - R_\\oplus = 3.579 \\times 10^7\\text{ m} = 1.160 \\times 10^{-9}\\text{ pc}\\). Computing his apparent bolometric magnitude with \\(M_{\\text{bol},\\odot} = 4.74\\):</p>
<p>$$ m = M_{\\text{bol},\\odot} - 2.5\\log_{10}\\!\\left(\\frac{L_{\\text{tot}}}{L_\\odot}\\right) + 5\\log_{10}\\!\\left(\\frac{d}{10\\text{ pc}}\\right) = 4.74 + 58.50 - 49.68 = \\mathbf{13.56} $$</p>
<p><strong>Part (b): Maximum SNR and Saturation Exposure Time (No Ground Background)</strong></p>
<p>From the zero-point magnitude \\(m_0 = 20.44\\), Matthew's detected count rate is:</p>
<p>$$ P = 10^{(m_0 - m)/2.5}\\text{ e}^-/\\text{s} = 10^{(20.44 - 13.56)/2.5} = 563.8\\text{ e}^-/\\text{s} $$</p>
<p>Since SNR increases monotonically with \\(t\\), maximum SNR occurs right at pixel saturation (\\((P + D)t \\approx P t = 200{,}000\\,e^-\\); neglecting the tiny \\(1.1\\,e^-/\\text{s}\\) dark current in saturation time):</p>
<p>$$ t = \\frac{200{,}000\\,e^-}{563.8\\,e^-/\\text{s}} = \\mathbf{354.8\\text{ s}} $$
$$ \\text{SNR} = \\frac{Pt}{\\sqrt{Pt + Dt + N_r^2}} = \\frac{200{,}000}{\\sqrt{200{,}000 + (1.1)(354.8) + 9^2}} = \\mathbf{446.7} $$</p>
<p><strong>Part (c): Maximum SNR &amp; Exposure Time Including Ground Background</strong></p>
<p>The angular plate scale per \\(15\\,\\mu\\text{m}\\) pixel at focal length \\(f = 3.14\\text{ m}\\) is \\(\\theta = \\frac{15 \\times 10^{-6}\\text{ m}}{3.14\\text{ m}} = 4.777 \\times 10^{-6}\\text{ rad}\\). Projected onto the ground at distance \\(d = 3.579 \\times 10^7\\text{ m}\\), one pixel covers a square of side \\(l = \\theta d = 171.0\\text{ m}\\) and area \\(A_{\\text{pix}} = l^2 = 2.924 \\times 10^4\\text{ m}^2\\).</p>
<p>The ground pixel's thermal (\\(T_g = 293.15\\text{ K}\\)) and reflected solar luminosities (using \\(a_\\oplus = 0.30\\)) are:</p>
<p>$$ L_{g,\\text{gb}} = (1 - a_\\oplus)\\sigma A_{\\text{pix}} T_g^4 = 8.57 \\times 10^6\\text{ W}, \\qquad L_{g,\\text{ref}} = a_\\oplus \\frac{L_\\odot}{4\\pi(1\\text{ AU})^2} A_{\\text{pix}} = 1.19 \\times 10^7\\text{ W} $$
$$ L_g = 2.05 \\times 10^7\\text{ W} \\implies m_g = 4.74 - 2.5\\log_{10}\\!\\left(\\frac{2.05 \\times 10^7}{3.828 \\times 10^{26}}\\right) + 5\\log_{10}\\!\\left(\\frac{d}{10\\text{ pc}}\\right) = 3.24 $$</p>
<p>Thus the background count rate is \\(P_b = 10^{(20.44 - 3.24)/2.5} = 7.56 \\times 10^6\\,e^-/\\text{s} \\gg P\\). Saturation now happens almost instantaneously:</p>
<p>$$ t_{\\text{new}} = \\frac{200{,}000}{P + P_b} \\approx \\mathbf{0.0264\\text{ s}} \\quad (\\text{official key: } \\mathbf{0.0263\\text{ s}}) $$
$$ \\text{SNR}_{\\text{new}} = \\frac{P t_{\\text{new}}}{\\sqrt{(P + P_b + D)t_{\\text{new}} + N_r^2}} = \\frac{(563.8)(0.0264)}{\\sqrt{200{,}000 + 81}} = \\mathbf{0.0332} $$</p>
<p><strong>Part (d): Minimum Satellite Angular Velocity</strong></p>
<p>Shifting by \\(1\\text{ pixel} = \\theta = 4.777 \\times 10^{-6}\\text{ rad}\\) every \\(45\\text{ s}\\) requires:</p>
<p>$$ \\omega_{\\text{sat}} = \\frac{\\theta}{45\\text{ s}} = 1.062 \\times 10^{-7}\\text{ rad/s} = 1.062 \\times 10^{-7} \\times 206{,}265\\,''/\\text{rad} \\times 60\\text{ s/min} = \\mathbf{1.31\\text{ arcsec/min}} $$</p>
<p><strong>Part (e): Minimum Running Speed of Matthew</strong></p>
<p>Crossing one pixel footprint \\(l = 171.0\\text{ m}\\) in \\(45\\text{ s}\\):</p>
<p>$$ v_{\\text{Matthew}} = \\frac{l}{45\\text{ s}} = \\frac{171.0\\text{ m}}{45\\text{ s}} = \\mathbf{3.80\\text{ m/s}} $$</p>
<p><strong>Part (f): Tree Spacing, Width, and Sunlight Attenuation from the Light Curve</strong></p>
<ol style="list-style-type: lower-roman; margin-left: 1.5rem;">
<li><strong>Tree spacing:</strong> From Figure 1(a), 9 intervals span \\(\\approx 1.98\\text{ min} \\approx 119\\text{ s}\\) (and Figure 1(b) shows consecutive dip centers at \\(\\approx 1.7\\text{ s}\\) and \\(14.9\\text{ s}\\), giving period \\(\\Delta t = 13.2\\text{ s}\\); reading \\(120/9 = 13.3\\text{ s}\\) is also fine):
$$ l_{\\text{tree}} = (13.2\\text{ s})(3.80\\text{ m/s}) = \\mathbf{50.2\\text{ m}} \\quad (\\approx 50\\text{–}51\\text{ m}) $$</li>
<li><strong>Tree width:</strong> From Figure 1(b), each dip lasts \\(\\approx 1.80\\text{ s}\\) (about \\(3/4\\) of a \\(2.5\\text{ s}\\) tick):
$$ w_{\\text{tree}} = (1.80\\text{ s})(3.80\\text{ m/s}) = \\mathbf{6.84\\text{ m}} \\quad (\\approx 6.8\\text{–}7.1\\text{ m}) $$</li>
<li><strong>Incoming sunlight blocked / reduction factor:</strong> The relative total flux drops by \\(\\Delta F / F \\approx 0.31\\) (from \\(1.00\\) down to \\(0.69\\)), corresponding to a luminosity drop of \\(\\Delta L = 0.31 \\times 1524\\text{ W} = 472.4\\text{ W}\\). Because the tree blocks <em>only</em> incoming sunlight (\\(L_{\\text{ref}} = 1114.8\\text{ W}\\)) and not Matthew's own thermal emission (\\(L_{\\text{gb}} = 409.3\\text{ W}\\)), the fraction of incoming sunlight blocked is:
$$ f_{\\text{blocked}} = \\frac{472.4\\text{ W}}{1114.8\\text{ W}} = \\mathbf{42.4\\%} $$
Equivalently, each tree reduces incoming sunlight to a factor of \\(1 - 0.424 = \\mathbf{0.576}\\) (a reduction factor of \\(\\approx 1.74\\times\\)).</li>
</ol>`
    },
    {
        uniqueId: "p8_usaaao_nao_2024",
        id: "P8",
        competition: "USAAAO",
        year: 2024,
        round: "NAO / Second Round",
        format: "free-response",
        module: "T1",
        moduleName: "Positional Astronomy and Celestial Mechanics",
        difficultyClass: "hard",
        icon: "fire",
        difficultyText: "9.0 / 10.0",
        title: "The Analemma: Perturbative Derivation of the Equation of Time & Figure-8 Curve (Long Q2)",
        description: `<p><span class="nao-points-tag">[Long Q2 · 50 points]</span> <em>The Analemma</em></p>
<div style="text-align: center; margin: 16px 0;"><img src="assets/img/USAAAO_NAO_2024/P8_fig1_USAAAO_NAO_2024.jpeg" class="problem-diagram" onclick="window.openImageModal(this)" alt="Illustration of the solar analemma figure-8 pattern above a mountain ridge over the course of a year"></div>
<p>If you take a picture of the Sun at the same time every day over the course of the year, you will see it traverse a famous figure-8 pattern known as the <em>analemma</em>. You can think of this as happening because the Sun's right ascension and declination vary over the course of the year relative to a "hypothetical sun" that travels at a constant speed along the celestial equator, and would appear to stay in place if observed at the same time each day.</p>
<p>In this problem, we will derive an expression for the shape of the analemma. Assume throughout this problem that \\(e \\ll |\\epsilon| \\ll 1\\), where \\(e\\) is the Earth's eccentricity and \\(\\epsilon\\) is the Earth's axial tilt. Use the small-angle approximation wherever it is justified — you'll need it often (sometimes in conjunction with other trig identities).</p>
<p class="nao-subpart"><strong>(a) (20 points)</strong> We conventionally parameterize the time of year in terms of the "mean anomaly" \\(M\\), which starts at \\(0\\) at Earth's perihelion and increases from \\(0\\) to \\(2\\pi\\) (radians) at a constant rate over the course of a year. Since perihelion does not occur at the same time as the vernal equinox, we define the angle \\(\\phi\\) to be equal to the mean anomaly at the time of the vernal equinox. For convenience define another variable: the "mean longitude" \\(L = M - \\phi\\), which is equal to the longitude of the "hypothetical sun" mentioned above. Write down an expression (valid for \\(e \\ll 1\\)) for the ecliptic longitude \\(l\\) of the Sun, as a function of \\(L\\) and \\(\\phi\\). <em>(Hint: you can apply Kepler's second law to calculate \\(l\\) at a few specific points along Earth's orbit, and then make an educated guess of the general form from there.)</em></p>
<p>We can describe the analemma as a parametric function of \\(L\\), in terms of its right-ascension and declination components \\((\\Delta\\alpha(L),\\, \\delta(L))\\), where \\(\\delta(L)\\) is the declination of the Sun, and \\(\\Delta\\alpha(L) = \\alpha(L) - L\\) is the equation of time, defined as the difference in right ascension between the real Sun and the mean longitude.</p>
<p class="nao-subpart"><strong>(b) (10 points)</strong> Using spherical trigonometry and your expression for \\(l(L)\\), write down an expression for \\(\\delta(L)\\). Remember to use the small-angle approximation!</p>
<p class="nao-subpart"><strong>(c) (15 points)</strong> Making the same assumptions as before, find an expression for \\(\\Delta\\alpha(L)\\). Be careful: there will be a term that depends on \\(e\\), and a term that depends on \\(\\epsilon\\) — they're approximately equal in magnitude (for Earth), so you need to include them both. You'll need a couple of useful approximations, both of which hold for any \\(x \\ll 1\\): \\(\\cos(x) \\approx 1 - \\frac{x^2}{2}\\) and \\(\\frac{1}{1 - x} \\approx 1 + x\\).</p>
<p class="nao-subpart"><strong>(d) (5 points)</strong> Based on the results of parts (b) and (c), explain qualitatively why the analemma looks like a figure-8 curve. <em>(For Earth in 2024, \\(\\phi = 77^\\circ\\), \\(\\epsilon = 23.44^\\circ\\), and \\(e = 0.0167\\).)</em></p>`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 16px;">Concept: Equation of the center (\\(\\nu - M \\approx 2e\\sin M\\)) from Kepler's Second Law, spherical ecliptic-to-equatorial projection, second-order obliquity expansion, and Lissajous figure-8 origin of the solar analemma.</p>
<p><strong>Part (a): Ecliptic Longitude \\(l(L)\\) via Kepler's Second Law</strong></p>
<div style="text-align: center; margin: 16px 0;"><img src="assets/img/USAAAO_NAO_2024/P8_fig2_USAAAO_NAO_2024.jpeg" class="problem-diagram" onclick="window.openImageModal(this)" alt="Elliptical orbit geometry at the semi-minor axis showing area triangle of base ae and height b"></div>
<p>Let \\(\\nu = l + \\phi\\) be the true anomaly measured from perihelion, and define the equation of the center \\(\\Delta\\nu(M) = \\nu - M\\). By symmetry, \\(\\Delta\\nu(0) = 0\\) at perihelion (\\(M = 0\\)) and \\(\\Delta\\nu(\\pi) = 0\\) at aphelion (\\(M = \\pi\\)). Since Earth moves faster than average near perihelion (\\(\\Delta\\nu\\) increasing) and slower near aphelion (\\(\\Delta\\nu\\) decreasing), the lowest-order \\(2\\pi\\)-periodic ansatz is \\(\\Delta\\nu(M) = C\\sin M\\).</p>
<p>To find \\(C\\), evaluate \\(M\\) and \\(\\nu\\) at the upper vertex of the semi-minor axis (as shown above). The right triangle connecting Earth, ellipse center, and Sun has base \\(ae\\) and height \\(b = a\\sqrt{1 - e^2}\\), so its area is \\(\\frac{1}{2}abe\\). The area swept by the radius vector from perihelion is one-quarter of the ellipse minus this triangle: \\(A = \\frac{1}{4}\\pi ab - \\frac{1}{2}abe\\). By Kepler's Second Law:</p>
<p>$$ M = 2\\pi\\frac{A}{\\pi ab} = 2\\pi\\left(\\frac{1}{4} - \\frac{e}{2\\pi}\\right) = \\frac{\\pi}{2} - e $$</p>
<p>Meanwhile, from the same right triangle, the true anomaly is \\(\\nu = \\frac{\\pi}{2} + \\arctan\\!\\left(\\frac{ae}{b}\\right) \\approx \\frac{\\pi}{2} + e\\) (to first order in \\(e\\)). Subtracting gives:</p>
<p>$$ \\Delta\\nu\\!\\left(\\frac{\\pi}{2}\\right) = \\nu - M \\approx \\left(\\frac{\\pi}{2} + e\\right) - \\left(\\frac{\\pi}{2} - e\\right) = 2e \\implies C = 2e $$</p>
<p><em>(Equivalently, from Kepler's equation \\(M = E - e\\sin E\\) and \\(\\nu = E + e\\sin E + O(e^2)\\), we immediately obtain \\(\\nu = M + 2e\\sin M + O(e^2)\\).)</em> Substituting \\(\\nu = l + \\phi\\) and \\(M = L + \\phi\\):</p>
<p>$$ \\mathbf{l(L) \\approx L + 2e\\sin(L + \\phi)} $$</p>
<p><strong>Part (b): Solar Declination \\(\\delta(L)\\)</strong></p>
<p>From the right spherical triangle formed by the vernal equinox, the Sun on the ecliptic, and the Sun's projection on the celestial equator, the spherical law of sines gives \\(\\sin\\delta = \\sin\\epsilon\\sin l\\). Applying small-angle approximations in \\(\\epsilon\\) and \\(e\\):</p>
<p>$$ \\delta \\approx \\epsilon\\sin\\big(L + 2e\\sin(L + \\phi)\\big) \\approx \\epsilon\\big[\\sin L + 2e\\sin(L + \\phi)\\cos L\\big] $$</p>
<p>Dropping the higher-order cross term \\(O(e\\epsilon)\\) relative to \\(O(\\epsilon)\\):</p>
<p>$$ \\mathbf{\\delta(L) \\approx \\epsilon\\sin L} $$</p>
<p><strong>Part (c): Right-Ascension Offset (Equation of Time) \\(\\Delta\\alpha(L)\\)</strong></p>
<p>From the same right spherical triangle, the spherical law of cosines gives \\(\\cos l = \\cos\\alpha\\cos\\delta\\). Expanding \\(\\cos\\delta \\approx 1 - \\frac{\\delta^2}{2} \\approx 1 - \\frac{\\epsilon^2\\sin^2 L}{2}\\) and writing \\(\\alpha = L + \\Delta\\alpha\\) with \\(|\\Delta\\alpha| \\ll 1\\) (so \\(\\cos(L + \\Delta\\alpha) \\approx \\cos L - \\Delta\\alpha\\sin L\\)):</p>
<p>$$ \\cos l \\approx (\\cos L - \\Delta\\alpha\\sin L)\\left(1 - \\frac{\\epsilon^2\\sin^2 L}{2}\\right) $$</p>
<p>Dividing by \\(1 - \\frac{\\epsilon^2\\sin^2 L}{2}\\) using \\(\\frac{1}{1 - x} \\approx 1 + x\\) and solving for \\(\\Delta\\alpha\\):</p>
<p>$$ \\Delta\\alpha \\approx \\cot L - \\frac{\\cos l}{\\sin L}\\left(1 + \\frac{\\epsilon^2\\sin^2 L}{2}\\right) $$</p>
<p>Expanding \\(\\cos l = \\cos\\big(L + 2e\\sin(L + \\phi)\\big) \\approx \\cos L - 2e\\sin(L + \\phi)\\sin L\\) and substituting:</p>
<p>$$ \\Delta\\alpha \\approx \\cot L - \\left[\\cot L - 2e\\sin(L + \\phi)\\right]\\left(1 + \\frac{\\epsilon^2\\sin^2 L}{2}\\right) $$
$$ = -\\frac{\\epsilon^2}{2}\\cos L\\sin L + 2e\\sin(L + \\phi) + e\\epsilon^2\\sin(L + \\phi)\\sin^2 L $$</p>
<p>Neglecting the third-order \\(O(e\\epsilon^2)\\) term while retaining both the \\(O(e)\\) and \\(O(\\epsilon^2)\\) terms (which are comparable for Earth: \\(2e \\approx 0.0334\\), \\(\\epsilon^2/4 \\approx 0.0418\\)) and using \\(\\frac{1}{2}\\sin L\\cos L = \\frac{1}{4}\\sin(2L)\\):</p>
<p>$$ \\mathbf{\\Delta\\alpha(L) \\approx 2e\\sin(L + \\phi) - \\frac{\\epsilon^2}{4}\\sin(2L)} $$</p>
<p><em>(Quick sanity check via \\(\\tan\\alpha = \\cos\\epsilon\\tan l\\): \\(\\alpha - l \\approx -\\frac{\\epsilon^2}{4}\\sin(2l)\\), confirming \\(\\Delta\\alpha = (l - L) + (\\alpha - l) = 2e\\sin(L+\\phi) - \\frac{\\epsilon^2}{4}\\sin(2L)\\)!)</em></p>
<p><strong>Part (d): Why the Analemma Forms a Figure-8</strong></p>
<p>The declination \\(\\delta(L) = \\epsilon\\sin L\\) oscillates once per year (frequency \\(1\\)), whereas the obliquity contribution \\(-\\frac{\\epsilon^2}{4}\\sin(2L)\\) in \\(\\Delta\\alpha(L)\\) oscillates <strong>twice per year</strong> (6-month period, frequency \\(2\\)). Plotting a frequency-\\(2\\) horizontal oscillation against a frequency-\\(1\\) vertical oscillation produces a classic <strong>2:1 Lissajous figure-8</strong>! Without the \\(\\sin(2L)\\) obliquity term, the eccentricity term \\(2e\\sin(L + \\phi)\\) alone has the same annual period as \\(\\delta(L)\\) and would trace a simple tilted ellipse; adding the eccentricity term to the symmetric figure-8 breaks North–South symmetry and makes the two lobes unequal in size (as seen for Earth below with \\(e = 0.0167, \\epsilon = 23.44^\\circ, \\phi = 77^\\circ\\)):</p>
<div style="text-align: center; margin: 16px 0;"><img src="assets/img/USAAAO_NAO_2024/P8_fig3_USAAAO_NAO_2024.jpeg" class="problem-diagram" onclick="window.openImageModal(this)" alt="Parametric plot of Earth's analemma showing Delta alpha vs declination delta forming an asymmetric figure-8"></div>`
    }
];
