// js/data/usaaao_nao_2026.js
// Complete 2026 USAAAO National Astronomy Competition (NAO / Second Round)
// 9 Free-Response Problems (P1–P9) — 300 points total.

export const usaaao_nao_2026 = [
    {
        uniqueId: "p1_usaaao_nao_2026",
        id: "P1",
        competition: "USAAAO",
        year: 2026,
        round: "NAO / Second Round",
        format: "free-response",
        module: "T2",
        moduleName: "Radiation Physics and Relativity Fundamentals",
        difficultyClass: "medium",
        icon: "fire",
        difficultyText: "5.2 / 10.0",
        title: "A 'Gravitational Atom': Bohr Radius of a Neutron–Electron Pair (Problem 1)",
        description: `<p><span class="nao-points-tag">[Problem 1 · 10 points]</span> <em>A "Gravitational Atom"</em></p>
<p>Bohr's semiclassical model of the hydrogen atom assumed that the ground state angular momentum of the electron is \\(\\hbar = h/(2\\pi)\\). While this model is incorrect, the Bohr radius does give the correct lengthscale of the hydrogen atom. By analogy to the Bohr model, consider a bound system consisting of a neutron and an electron interacting purely gravitationally. If the orbital angular momentum is \\(\\hbar\\), what would be the radius of this "atom"?</p>`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 16px;">Concept: Semiclassical Bohr angular-momentum quantization applied to Newtonian gravity, highlighting the extreme weakness of gravity compared to electromagnetism.</p>
<img src="assets/img/figures/usaaao_nao/p1_usaaao_nao_2026_sol.svg" alt="USAAAO NAO 2026 P1 Solution — Gravitational Bohr Radius vs. Cosmic Length Scales (40 Orders of Magnitude)" class="user-diagram" onclick="window.openImageModal(this)">
<p><strong>Step 1: Centripetal Balance with Quantized Angular Momentum</strong></p>
<p>Because \\(m_e \\ll m_n\\) (\\(m_n / m_e \\approx 1839\\)), the neutron remains essentially stationary at the center of mass. Setting the gravitational attraction equal to the electron's centripetal force and substituting \\(v = \\frac{\\hbar}{m_e r}\\) from \\(L = m_e v r = \\hbar\\):</p>
<p>$$ \\frac{G m_n m_e}{r^2} = \\frac{m_e v^2}{r} = \\frac{\\hbar^2}{m_e r^3} $$</p>
<p><strong>Step 2: Solving for the Gravitational Bohr Radius \\(r\\)</strong></p>
<p>$$ r = \\frac{\\hbar^2}{G m_n m_e^2} $$</p>
<p>Substituting \\(\\hbar = 1.0546 \\times 10^{-34}\\text{ J}\\cdot\\text{s}\\), \\(G = 6.674 \\times 10^{-11}\\text{ m}^3\\text{ kg}^{-1}\\text{ s}^{-2}\\), \\(m_n = 1.675 \\times 10^{-27}\\text{ kg}\\), and \\(m_e = 9.109 \\times 10^{-31}\\text{ kg}\\):</p>
<p>$$ r = \\frac{(1.0546 \\times 10^{-34})^2}{(6.674 \\times 10^{-11})(1.675 \\times 10^{-27})(9.109 \\times 10^{-31})^2} = \\mathbf{1.2 \\times 10^{29}\\text{ m}} \\approx \\mathbf{1.3 \\times 10^{13}\\text{ light years}} $$</p>
<p><em>(Over \\(100\\) times larger than the diameter of the observable Universe — a dramatic illustration of how weak gravity is at atomic scales!)</em></p>`
    },
    {
        uniqueId: "p2_usaaao_nao_2026",
        id: "P2",
        competition: "USAAAO",
        year: 2026,
        round: "NAO / Second Round",
        format: "free-response",
        module: "T1",
        moduleName: "Positional Astronomy and Celestial Mechanics",
        difficultyClass: "medium",
        icon: "fire",
        difficultyText: "5.8 / 10.0",
        title: "Celestial Sphere: Night at the Observatory (Problem 2)",
        description: `<p><span class="nao-points-tag">[Problem 2 · 15 points]</span> <em>Celestial Sphere: Night at the Observatory</em></p>
<p>An observer is located at latitude \\(\\phi = +42.0^\\circ\\) (Northern Hemisphere). Assume the Earth is a perfect sphere and ignore atmospheric refraction.</p>
<p>Star A has equatorial coordinates \\(\\alpha = 6^{\\text{h}} 40^{\\text{m}}\\), \\(\\delta = +62.0^\\circ\\). On a particular night, the local sidereal time is \\(\\text{LST} = 5^{\\text{h}} 10^{\\text{m}}\\) at \\(10{:}00\\text{ PM}\\) local clock time. You may assume that one sidereal day equals \\(23^{\\text{h}} 56^{\\text{m}}\\) of clock time.</p>
<p class="nao-subpart"><strong>(a) (2 points)</strong> Compute the hour angle \\(H\\) of star A at \\(10{:}00\\text{ PM}\\). State whether the star is east or west of the meridian at that moment.</p>
<p class="nao-subpart"><strong>(b) (5 points)</strong> Compute the altitude \\(h\\) of star A at \\(10{:}00\\text{ PM}\\). Give your answer in degrees.</p>
<p class="nao-subpart"><strong>(c) (3 points)</strong> How much clock time will pass after \\(10{:}00\\text{ PM}\\) until star A reaches upper culmination? Express your answer in hours, minutes, and seconds.</p>
<p>Suppose star B has declination \\(\\delta = +30.0^\\circ\\).</p>
<p class="nao-subpart"><strong>(d) (5 points)</strong> For star B, compute the total clock-time duration during which the star is above the horizon during one sidereal day. Express your final answer in hours and minutes of clock time.</p>
<img src="assets/img/figures/usaaao_nao/p2_usaaao_nao_2026_desc.svg" alt="USAAAO NAO 2026 P2 — Celestial Sphere Setup at Latitude φ = +42° N" class="user-diagram" onclick="window.openImageModal(this)">`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 16px;">Concept: Hour angle \\(H = \\text{LST} - \\alpha\\), spherical altitude transformation, sidereal-to-mean-solar clock conversion, and semi-diurnal arc formula \\(\\cos H_0 = -\\tan\\phi\\tan\\delta\\).</p>
<img src="assets/img/figures/usaaao_nao/p2_usaaao_nao_2026_sol.svg" alt="USAAAO NAO 2026 P2 Solution — Astronomical Triangle P–Z–A &amp; Star B Diurnal Arc" class="user-diagram" onclick="window.openImageModal(this)">
<p><strong>Part (a): Hour Angle \\(H\\) and Sky Side of Star A</strong></p>
<p>$$ H = \\text{LST} - \\alpha = 5^{\\text{h}} 10^{\\text{m}} - 6^{\\text{h}} 40^{\\text{m}} = \\mathbf{-1^{\\text{h}} 30^{\\text{m}}} = \\mathbf{-22.5^\\circ} $$</p>
<p>Because \\(H < 0\\), star A has not yet crossed the meridian and lies <strong>east of the meridian</strong>.</p>
<p><strong>Part (b): Altitude \\(h\\) of Star A at 10:00 PM</strong></p>
<p>Using the spherical law of cosines \\(\\sin h = \\sin\\phi\\sin\\delta + \\cos\\phi\\cos\\delta\\cos H\\) with \\(\\phi = 42.0^\\circ\\), \\(\\delta = 62.0^\\circ\\), and \\(H = -22.5^\\circ\\):</p>
<p>$$ \\sin h = \\sin 42.0^\\circ \\sin 62.0^\\circ + \\cos 42.0^\\circ \\cos 62.0^\\circ \\cos(-22.5^\\circ) = 0.5908 + 0.3223 = 0.9131 $$
$$ h = \\arcsin(0.9131) = \\mathbf{65.9^\\circ} $$</p>
<p><strong>Part (c): Clock Time Until Upper Culmination of Star A</strong></p>
<p>Upper culmination occurs at \\(H = 0\\), requiring \\(\\Delta H = 1^{\\text{h}} 30^{\\text{m}} = 1.5\\text{ sidereal hours}\\). Since \\(24\\text{ sidereal hours} = 23^{\\text{h}} 56^{\\text{m}} = 86{,}160\\text{ s}\\) of clock time, \\(1\\text{ sidereal hour} = 59^{\\text{m}} 50^{\\text{s}} = 3590\\text{ s}\\):</p>
<p>$$ \\Delta t = 1.5 \\times 59^{\\text{m}} 50^{\\text{s}} = 5385\\text{ s} = \\mathbf{1^{\\text{h}} 29^{\\text{m}} 45^{\\text{s}}} $$</p>
<p><strong>Part (d): Clock-Time Duration Above the Horizon for Star B (\\(\\delta = +30.0^\\circ\\))</strong></p>
<p>Setting \\(h = 0^\\circ\\) in the altitude formula gives the semi-diurnal hour angle \\(H_0\\):</p>
<p>$$ \\cos H_0 = -\\tan\\phi\\tan\\delta = -\\tan(42.0^\\circ)\\tan(30.0^\\circ) = -(0.9004)(0.5774) = -0.5198 $$
$$ H_0 = \\arccos(-0.5198) = 121.32^\\circ = \\frac{121.32^\\circ}{15^\\circ/\\text{h}} = 8.088\\text{ sidereal hours} $$</p>
<p>Star B remains above the horizon for \\(2H_0 = 16.176\\text{ sidereal hours}\\). Converting to clock time:</p>
<p>$$ \\Delta t_{\\text{up}} = 16.176 \\times 59^{\\text{m}} 50^{\\text{s}} = 58{,}072\\text{ s} = 16^{\\text{h}} 07^{\\text{m}} 52^{\\text{s}} \\approx \\mathbf{16^{\\text{h}} 08^{\\text{m}}} $$</p>`
    },
    {
        uniqueId: "p3_usaaao_nao_2026",
        id: "P3",
        competition: "USAAAO",
        year: 2026,
        round: "NAO / Second Round",
        format: "free-response",
        module: "O1",
        moduleName: "Blind Map Practice",
        difficultyClass: "medium",
        icon: "fire",
        difficultyText: "6.5 / 10.0",
        title: "Sky Map Attack! All-Sky Stereographic Chart Identification (Problem 3)",
        description: `<p><span class="nao-points-tag">[Problem 3 · 15 points]</span> <em>Sky Map Attack!</em></p>
<p>Before IOAA 2026, you and your friends decided to go on vacation to a deserted island. One night, you looked up at the sky and it looked like the image below:</p>
<div style="text-align: center; margin: 16px 0;"><img src="assets/img/USAAAO_NAO_2026/P3_fig1_USAAAO_NAO_2026.jpeg" class="problem-diagram" onclick="window.openImageModal(this)" alt="Blind all-sky stereographic star chart showing winter/spring constellations, bright Jupiter in Gemini, Orion, Sirius, Big Dipper, and Polaris"></div>
<p>As the sky was bright, you and your friends gave each other quizzes about the sky.</p>
<p class="nao-subpart"><strong>(a) (3 points)</strong> What is the estimated latitude of the island? <em>(Hint: The all-sky map above is a stereographic projection, which means the zenith distance follows \\(z = 2\\arctan(r/R)\\), where \\(r\\) is the distance of an object to the center of the map and \\(R\\) is the radius of the all-sky map.)</em></p>
<p class="nao-subpart"><strong>(b) (2 points)</strong> Mark and label the cardinal directions: North, East, South, and West.</p>
<p class="nao-subpart"><strong>(c) (2 points)</strong> Draw and label the celestial equator.</p>
<p class="nao-subpart"><strong>(d) (2 points)</strong> Draw and label the ecliptic.</p>
<p class="nao-subpart"><strong>(e) (3 points)</strong> Mark and label (North/South) the available Celestial, Ecliptic, and Galactic Poles.</p>
<p class="nao-subpart"><strong>(f) (1.5 points)</strong> Are there any planets seen in the sky? If yes, mark and label the planets.</p>
<p class="nao-subpart"><strong>(g) (1.5 points)</strong> Circle and label the Pleiades (M45).</p>`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 16px;">Concept: Blind all-sky stereographic chart orientation — recognizing asterisms (Big Dipper, Orion, Winter Hexagon, Canopus), measuring Polaris's stereographic altitude, locating major circles and poles, and spotting interloping planets (Jupiter).</p>
<div style="display: flex; flex-wrap: wrap; justify-content: center; gap: 12px; margin: 16px 0;">
<img src="assets/img/USAAAO_NAO_2026/P3_fig2_USAAAO_NAO_2026.jpeg" class="problem-diagram" onclick="window.openImageModal(this)" alt="Annotated inverted all-sky solution map marking N/E/S/W, Celestial Equator, Ecliptic, Galactic Equator, NCP, NEP, NGP, Jupiter, and Pleiades" style="max-width: 48%;">
<img src="assets/img/USAAAO_NAO_2026/P3_fig3_USAAAO_NAO_2026.jpeg" class="problem-diagram" onclick="window.openImageModal(this)" alt="Stellarium sky view from Hanoi Vietnam (21 N, March 22 2026 22:00 UTC+7) confirming all markings" style="max-width: 48%;">
</div>
<p><strong>Part (a): Latitude Estimation via Polaris</strong></p>
<p>Recognizing the Big Dipper (Ursa Major) on the upper-right / right side and tracing the pointer stars (Merak &rarr; Dubhe) locates <strong>Polaris</strong> in the lower-right quadrant (confirming the Northern Hemisphere!). Measuring on the stereographic projection of radius \\(R \\approx 8.0\\text{ cm}\\), Polaris lies at distance \\(r \\approx 5.5\\text{ cm}\\) from the zenith center (i.e., \\(2.5\\text{ cm}\\) from the horizon edge). Applying the stereographic zenith-distance formula:</p>
<p>$$ z_{\\text{Polaris}} = 2\\arctan\\!\\left(\\frac{5.5}{8.0}\\right) \\approx 69^\\circ \\implies \\phi \\approx h_{\\text{Polaris}} = 90^\\circ - z_{\\text{Polaris}} \\approx \\mathbf{21^\\circ\\text{ N}} $$</p>
<p><em>(The chart was generated in Stellarium for Hanoi, Vietnam at \\(\\phi \\approx 21^\\circ\\text{ N}\\) on March 22, 2026 at 22:00 local time; estimates in \\(18^\\circ\\text{–}24^\\circ\\text{ N}\\) receive full credit.)</em></p>
<p><strong>Part (b): Cardinal Directions (N, E, S, W)</strong></p>
<p>Extending from the center (zenith) through Polaris to the outer horizon circle sets <strong>North (N)</strong> at the lower-right (~5 o'clock). Looking upward at the sky, compass directions run <em>counterclockwise</em> N &rarr; E &rarr; S &rarr; W: thus <strong>East (E)</strong> is at upper-right (~2 o'clock), <strong>South (S)</strong> is at upper-left (~11 o'clock, near Canopus/Crux), and <strong>West (W)</strong> is at lower-left (~8 o'clock, near Orion's belt setting).</p>
<p><strong>Part (c): Celestial Equator</strong></p>
<p>Passes cleanly through exact <strong>East</strong> and <strong>West</strong>, arching through <strong>Orion's Belt</strong> (Mintaka lies at \\(\\delta \\approx 0^\\circ\\)) and Procyon/Hydra, reaching culmination \\(21^\\circ\\) south of zenith toward S (blue curve in the solution chart).</p>
<p><strong>Part (d): Ecliptic</strong></p>
<p>Runs from the upper-right horizon near Virgo/Leo across Leo (Regulus), Cancer, <strong>Gemini</strong> (just south of Pollux &amp; Castor, passing right through the bright interloper <strong>Jupiter</strong>), and Taurus (between Aldebaran/Hyades and the Pleiades) down to the lower-left horizon (green curve).</p>
<p><strong>Part (e): Visible Poles (NCP, NEP, NGP)</strong></p>
<ul>
<li><strong>North Celestial Pole (NCP):</strong> Directly at Polaris (lower-right, \\(\\sim 21^\\circ\\) above N horizon).</li>
<li><strong>North Ecliptic Pole (NEP):</strong> In Draco (cat's-eye loop of Draco, to the right/east of Polaris near the NE–N quadrant).</li>
<li><strong>North Galactic Pole (NGP):</strong> In Coma Berenices (upper-right interior, between Leo's tail Denebola, Boötes/Arcturus, and the Big Dipper's handle).</li>
</ul>
<p><strong>Part (f): Visible Planet</strong></p>
<p><strong>Yes — one bright naked-eye planet: Jupiter</strong>, clearly visible as an extra bright dot (magnitude \\(\\approx -2.3\\)) right on the ecliptic in <strong>Gemini</strong> (just south of Castor and Pollux, near the center-left of the chart).</p>
<p><strong>Part (g): Pleiades (M45)</strong></p>
<p>Visible as the compact sparkling cluster of tiny dots in <strong>Taurus</strong>, near the bottom-left (WNW) horizon right along the ecliptic above Aldebaran and Orion (circled in the annotated solution chart).</p>`
    },
    {
        uniqueId: "p4_usaaao_nao_2026",
        id: "P4",
        competition: "USAAAO",
        year: 2026,
        round: "NAO / Second Round",
        format: "free-response",
        module: "T1",
        moduleName: "Positional Astronomy and Celestial Mechanics",
        difficultyClass: "medium",
        icon: "fire",
        difficultyText: "6.8 / 10.0",
        title: "Solar Observations: Calendar Dates from Daily Declination Change (Problem 4)",
        description: `<p><span class="nao-points-tag">[Problem 4 · 20 points]</span> <em>Solar Observations</em></p>
<p>An astronomer who enjoys solar observations has the habit of recording the Sun's right ascension and declination every day. These coordinates are always recorded at the same civil time (the time on the clock). Between two consecutive observations, which happened when the Sun was in the Northern Celestial Hemisphere, the declination of the Sun increased by \\(0.3650^\\circ\\). Estimate the days in which these two observations occurred. Neglect the eccentricity of Earth's orbit.</p>`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 16px;">Concept: Rate of change of solar declination \\(d\\delta/dt\\) from spherical trigonometry (\\(\\sin\\delta = \\sin\\varepsilon\\sin\\lambda\\)) and constant circular-orbit ecliptic motion.</p>
<div style="text-align: center; margin: 16px 0;"><img src="assets/img/USAAAO_NAO_2026/P4_fig1_USAAAO_NAO_2026.jpeg" class="problem-diagram" onclick="window.openImageModal(this)" alt="Spherical triangle connecting the North Celestial Pole, North Ecliptic Pole/solstice meridian, and Sun showing declination delta, ecliptic longitude lambda, obliquity epsilon, and heading angle x"></div>
<p><strong>Method 1 — Direct Differentiation of \\(\\sin\\delta = \\sin\\varepsilon\\sin\\lambda\\)</strong></p>
<p>For a circular Earth orbit, the Sun advances uniformly along the ecliptic at angular rate:</p>
<p>$$ \\omega = \\frac{d\\lambda}{dt} = \\frac{360^\\circ}{365.2564\\text{ days}} = 0.98561^\\circ/\\text{day} $$</p>
<p>From the spherical law of sines on the vernal-equinox right triangle, \\(\\sin\\delta = \\sin\\varepsilon\\sin\\lambda\\) (with obliquity \\(\\varepsilon = 23.44^\\circ\\)). Differentiating with respect to time:</p>
<p>$$ \\cos\\delta\\,\\frac{d\\delta}{dt} = \\sin\\varepsilon\\cos\\lambda\\,\\frac{d\\lambda}{dt} $$</p>
<p>Squaring both sides and using \\(\\cos^2\\delta = 1 - \\sin^2\\varepsilon\\sin^2\\lambda\\) and \\(\\cos^2\\lambda = 1 - \\sin^2\\lambda\\), define \\(k = \\left(\\frac{d\\lambda/dt}{d\\delta/dt}\\right)^2 = \\left(\\frac{0.98561}{0.3650}\\right)^2 = 7.2916\\):</p>
<p>$$ 1 - \\sin^2\\varepsilon\\sin^2\\lambda = k\\sin^2\\varepsilon(1 - \\sin^2\\lambda) \\implies \\frac{1}{\\sin^2\\varepsilon} = (1 - k)\\sin^2\\lambda + k $$</p>
<p>Solving for \\(\\sin^2\\lambda\\):</p>
<p>$$ \\sin^2\\lambda = \\frac{\\frac{1}{\\sin^2 23.44^\\circ} - 7.2916}{1 - 7.2916} = \\frac{6.3198 - 7.2916}{-6.2916} = 0.15446 \\implies \\sin\\lambda = 0.3930 $$</p>
<p><em>(Method 2 — Velocity-Projection Check:</em> From the spherical triangle above, \\(\\sin x = \\frac{\\cos\\varepsilon}{\\cos\\delta}\\) and \\(\\omega_\\delta = \\omega\\cos x\\), yielding \\(\\cos\\delta = \\frac{\\cos\\varepsilon}{\\sqrt{1 - (\\omega_\\delta/\\omega)^2}} = 0.9877 \\implies \\delta = 8.995^\\circ\\), and \\(\\sin\\lambda = \\frac{\\sin\\delta}{\\sin\\varepsilon} = 0.3930\\).)</p>
<p><strong>Finding the Calendar Dates</strong></p>
<p>Because the Sun is in the Northern Celestial Hemisphere (\\(\\delta > 0\\)) and its declination is <em>increasing</em> (\\(d\\delta/dt > 0\\)), the Sun lies in the first quadrant (\\(0^\\circ < \\lambda < 90^\\circ\\)), giving:</p>
<p>$$ \\lambda = \\arcsin(0.3930) = 23.14^\\circ $$</p>
<p>The elapsed time since the vernal equinox (\\(\\lambda = 0^\\circ\\), March 20) at the midpoint of the two consecutive observations is:</p>
<p>$$ d = \\frac{\\lambda}{\\omega} = \\frac{23.14^\\circ}{0.98561^\\circ/\\text{day}} = 23.48\\text{ days} $$</p>
<p>Thus the two consecutive observations occurred on days 23 and 24 after the March 20 vernal equinox — namely <strong>April 12th and April 13th</strong> (dates within April 10–15 are accepted due to equinox calendar variation).</p>`
    },
    {
        uniqueId: "p5_usaaao_nao_2026",
        id: "P5",
        competition: "USAAAO",
        year: 2026,
        round: "NAO / Second Round",
        format: "free-response",
        module: "T9",
        moduleName: "Planetary Systems and Formation",
        difficultyClass: "medium",
        icon: "fire",
        difficultyText: "6.0 / 10.0",
        title: "Enceladus Geysers: Escape Velocity, Bernoulli Plume & Ice-Shell Pressure (Problem 5)",
        description: `<p><span class="nao-points-tag">[Problem 5 · 20 points]</span> <em>Enceladus Geysers</em></p>
<div style="text-align: center; margin: 16px 0;"><img src="assets/img/USAAAO_NAO_2026/P5_fig1_USAAAO_NAO_2026.jpeg" class="problem-diagram" onclick="window.openImageModal(this)" alt="NASA Cassini spacecraft image of water-ice cryovolcanic geyser plumes erupting from Enceladus's south polar region"><p style="font-size: 0.85em; color: var(--text-muted); margin-top: 6px;">Figure 1: Cassini image of geysers from Enceladus. From NASA.</p></div>
<p>Enceladus is a moon of Saturn which has an outer crust of ice and is believed to have a subsurface liquid water ocean. Here are some useful physical properties:</p>
<ul>
<li>Radius of Enceladus (including the ice shell): \\(R = 250\\text{ km}\\)</li>
<li>Ice shell thickness: \\(H = 25\\text{ km}\\)</li>
<li>Density of ice: \\(\\rho_i = 920\\text{ kg/m}^3\\)</li>
<li>Surface gravity: \\(g = 0.11\\text{ m/s}^2\\) (assume constant throughout the icy shell to the top of the subsurface ocean)</li>
<li>Semi-major axis of Enceladus's orbit around Saturn: \\(a = 2.4 \\times 10^8\\text{ m}\\)</li>
<li>Mass of Saturn: \\(M = 5.7 \\times 10^{26}\\text{ kg}\\)</li>
</ul>
<p class="nao-subpart"><strong>(a) (10 points)</strong> The Cassini spacecraft observed that geysers of water erupt from the surface at a speed of \\(v = 400\\text{ m/s}\\) relative to Enceladus. Calculate whether this water has sufficient speed to escape the gravitational field of Enceladus. If so, will it remain gravitationally bound to Saturn or escape into solar orbit?</p>
<p class="nao-subpart"><strong>(b) (6 points)</strong> Assuming that the water in the geysers starts from rest at the top of the subsurface ocean, calculate the pressure necessary to accelerate the water to \\(v = 400\\text{ m/s}\\) at the surface of Enceladus, where there is no ambient pressure. Assume that viscous losses are negligible and the geyser material has a constant density of \\(1000\\text{ kg/m}^3\\), ignoring any phase changes.</p>
<p class="nao-subpart"><strong>(c) (4 points)</strong> Estimate the hydrostatic pressure due to the weight of the icy shell at the top of the subsurface ocean. Is that pressure sufficient to explain the speed of the geysers?</p>`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 16px;">Concept: Surface escape velocity \\(\\sqrt{2gR}\\) vs. Saturnian orbital/escape speed (origin of Saturn's E ring), Bernoulli's equation for cryovolcanic plumes, and overburden hydrostatic pressure.</p>
<img src="assets/img/figures/usaaao_nao/p5_usaaao_nao_2026_sol.svg" alt="USAAAO NAO 2026 P5 Solution — Enceladus Subsurface Ocean Plume, Escape Hierarchy &amp; Pressure Gap" class="user-diagram" onclick="window.openImageModal(this)">
<p><strong>Part (a): Escape from Enceladus vs. Escape from Saturn</strong></p>
<p>Since \\(g = GM_E/R^2\\), the escape velocity from Enceladus's surface is:</p>
<p>$$ v_{\\text{esc},E} = \\sqrt{\\frac{2GM_E}{R}} = \\sqrt{2gR} = \\sqrt{2(0.11\\text{ m/s}^2)(2.50 \\times 10^5\\text{ m})} = \\mathbf{235\\text{ m/s}} \\quad (\\approx 230\\text{ m/s}) $$</p>
<p>Because \\(v = 400\\text{ m/s} > 235\\text{ m/s}\\), <strong>yes — the water escapes Enceladus's gravity</strong> (leaving with excess speed \\(\\approx \\sqrt{400^2 - 235^2} \\approx 324\\text{ m/s}\\)).</p>
<p>Next, compute Saturn's escape velocity at Enceladus's orbital radius \\(a = 2.4 \\times 10^8\\text{ m}\\):</p>
<p>$$ v_{\\text{esc},S} = \\sqrt{\\frac{2GM}{a}} = \\sqrt{\\frac{2(6.674 \\times 10^{-11})(5.7 \\times 10^{26})}{2.4 \\times 10^8}} = \\mathbf{1.78 \\times 10^4\\text{ m/s}} \\approx \\mathbf{18{,}000\\text{ m/s}} $$</p>
<p>Enceladus's circular orbital speed around Saturn is \\(v_{\\text{orb}} = v_{\\text{esc},S}/\\sqrt{2} = 12{,}600\\text{ m/s}\\), so escaping Saturn would require an additional \\(\\Delta v \\ge (\\sqrt{2} - 1)v_{\\text{orb}} \\approx 5{,}200\\text{ m/s}\\). Even in the most favorable forward launch direction, \\(v_{\\text{orb}} + 0.32\\text{ km/s} \\approx 12.9\\text{ km/s} \\ll 17.8\\text{ km/s}\\). Hence the plume water <strong>remains gravitationally bound in orbit around Saturn</strong> (feeding Saturn's diffuse E ring!).</p>
<p><strong>Part (b): Required Ocean-Top Pressure via Bernoulli's Principle</strong></p>
<p>Applying Bernoulli's equation (\\(P + \\frac{1}{2}\\rho v^2 + \\rho g z = \\text{const}\\)) between the top of the subsurface ocean (\\(z = -H\\), \\(v = 0\\), pressure \\(P\\)) and the vacuum surface (\\(z = 0\\), \\(v = 400\\text{ m/s}\\), \\(P_{\\text{surf}} = 0\\)) with \\(\\rho = 1000\\text{ kg/m}^3\\):</p>
<p>$$ P - \\rho g H = \\frac{1}{2}\\rho v^2 \\implies P = \\frac{1}{2}\\rho v^2 + \\rho g H $$
$$ P = (1000\\text{ kg/m}^3)\\left[\\frac{1}{2}(400\\text{ m/s})^2 + (0.11\\text{ m/s}^2)(2.5 \\times 10^4\\text{ m})\\right] = (1000)(80{,}000 + 2750) = \\mathbf{8.28 \\times 10^7\\text{ Pa}} \\approx \\mathbf{8.3 \\times 10^7\\text{ Pa}} $$</p>
<p><strong>Part (c): Hydrostatic Pressure of the Icy Shell</strong></p>
<p>In the planar constant-\\(g\\) approximation, the weight of the \\(25\\text{ km}\\) ice shell produces hydrostatic pressure:</p>
<p>$$ P_{\\text{ice}} = \\rho_i g H = (920\\text{ kg/m}^3)(0.11\\text{ m/s}^2)(2.5 \\times 10^4\\text{ m}) = \\mathbf{2.53 \\times 10^6\\text{ Pa}} \\approx \\mathbf{2.5 \\times 10^6\\text{ Pa}} $$</p>
<p><em>(Accounting for spherical shell geometry \\(\\frac{\\frac{4}{3}\\pi[R^3 - (R-H)^3]\\rho_i g}{4\\pi(R-H)^2}\\) gives \\(2.8 \\times 10^6\\text{ Pa}\\).)</em></p>
<p>Because \\(P_{\\text{ice}} \\approx 2.5\\text{ MPa}\\) is more than <strong>30 times smaller</strong> than the required \\(83\\text{ MPa}\\), <strong>no — the weight of the icy shell alone is NOT sufficient</strong> to explain the geyser velocities (vaporization/boiling expansion into vacuum and Saturnian tidal flexing of tiger-stripe fissures play critical roles).</p>`
    },
    {
        uniqueId: "p6_usaaao_nao_2026",
        id: "P6",
        competition: "USAAAO",
        year: 2026,
        round: "NAO / Second Round",
        format: "free-response",
        module: "T7",
        moduleName: "Stellar Evolution",
        difficultyClass: "hard",
        icon: "fire",
        difficultyText: "7.5 / 10.0",
        title: "Build Your Own H–R Diagram: 40-Star Cluster Isochrone Fitting (Problem 6)",
        description: `<p><span class="nao-points-tag">[Problem 6 · 40 points]</span> <em>Build Your Own H–R Diagram</em></p>
<p>The following table contains the apparent visual magnitudes \\(m_v\\) and color indices \\((B-V)\\) for a sample of 40 stars in a cluster (already corrected for interstellar extinction and reddening):</p>
<div class="nao-table-wrap"><table class="nao-table">
<thead><tr><th>#</th><th>\\(B-V\\)</th><th>\\(m_v\\)</th><th>#</th><th>\\(B-V\\)</th><th>\\(m_v\\)</th><th>#</th><th>\\(B-V\\)</th><th>\\(m_v\\)</th><th>#</th><th>\\(B-V\\)</th><th>\\(m_v\\)</th></tr></thead>
<tbody>
<tr><td>1</td><td>0.66</td><td>20.0</td><td>11</td><td>0.80</td><td>20.5</td><td>21</td><td>0.93</td><td>21.0</td><td>31</td><td>0.53</td><td>16.5</td></tr>
<tr><td>2</td><td>0.45</td><td>18.3</td><td>12</td><td>0.46</td><td>16.8</td><td>22</td><td>0.39</td><td>17.0</td><td>32</td><td>0.43</td><td>18.1</td></tr>
<tr><td>3</td><td>0.73</td><td>19.9</td><td>13</td><td>0.12</td><td>21.1</td><td>23</td><td>1.01</td><td>11.9</td><td>33</td><td>0.62</td><td>19.4</td></tr>
<tr><td>4</td><td>0.72</td><td>14.2</td><td>14</td><td>0.20</td><td>13.7</td><td>24</td><td>0.60</td><td>19.5</td><td>34</td><td>0.70</td><td>12.3</td></tr>
<tr><td>5</td><td>0.38</td><td>17.5</td><td>15</td><td>0.77</td><td>20.0</td><td>25</td><td>-0.03</td><td>14.3</td><td>35</td><td>0.85</td><td>13.0</td></tr>
<tr><td>6</td><td>0.03</td><td>13.9</td><td>16</td><td>0.51</td><td>19.3</td><td>26</td><td>0.65</td><td>15.5</td><td>36</td><td>0.06</td><td>20.9</td></tr>
<tr><td>7</td><td>0.55</td><td>18.9</td><td>17</td><td>0.74</td><td>13.9</td><td>27</td><td>0.49</td><td>18.9</td><td>37</td><td>0.61</td><td>16.2</td></tr>
<tr><td>8</td><td>0.70</td><td>14.3</td><td>18</td><td>0.99</td><td>12.0</td><td>28</td><td>0.61</td><td>13.2</td><td>38</td><td>0.72</td><td>20.0</td></tr>
<tr><td>9</td><td>0.57</td><td>16.3</td><td>19</td><td>0.53</td><td>13.1</td><td>29</td><td>0.62</td><td>15.0</td><td>39</td><td>0.68</td><td>19.7</td></tr>
<tr><td>10</td><td>0.91</td><td>12.3</td><td>20</td><td>0.50</td><td>16.4</td><td>30</td><td>0.53</td><td>19.0</td><td>40</td><td>0.11</td><td>13.9</td></tr>
</tbody>
</table></div>
<p class="nao-subpart"><strong>(a) (18 points)</strong> Plot the data on an H–R diagram (color–magnitude diagram) and label at least three of the main evolutionary features.</p>
<p>Any population of stars that formed together (such as the stars in a cluster) should all be of about the same age and metallicity and should lie along a given curve on the H–R diagram called an <em>isochrone</em>. The figure below shows modeled isochrones for metallicities \\([\\text{Fe/H}] = -2, -1, 0\\), ranging in age from \\(2\\text{ Gyr}\\) (lightest) to \\(14\\text{ Gyr}\\) (darkest) in \\(2\\text{ Gyr}\\) steps (plotted in absolute magnitude \\(M_v\\); not every post-RGB evolutionary phase is included):</p>
<div style="text-align: center; margin: 16px 0;"><img src="assets/img/USAAAO_NAO_2026/P6_fig1_USAAAO_NAO_2026.jpeg" class="problem-diagram" onclick="window.openImageModal(this)" alt="Three-panel theoretical isochrone grid for [Fe/H] = -2, -1, and 0 showing Absolute Magnitude Mv vs Color Index (B-V) for ages 2 to 14 Gyr"></div>
<p class="nao-subpart"><strong>(b) (17 points)</strong> By comparing your H–R diagram to the isochrones, estimate:</p>
<ol style="list-style-type: lower-roman; margin-left: 1.5rem;">
<li><strong>(5 points)</strong> the metallicity of the cluster (to the nearest integer).</li>
<li><strong>(5 points)</strong> the age of the cluster (to the nearest \\(\\text{Gyr}\\)).</li>
<li><strong>(7 points)</strong> the distance to the cluster (to the nearest \\(\\text{kpc}\\)).</li>
</ol>
<p class="nao-subpart"><strong>(c) (5 points)</strong> Is this cluster more likely to be an open cluster or a globular cluster? Explain your reasoning.</p>`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 16px;">Concept: Constructing a color–magnitude diagram (CMD) with inverted magnitude axis, identifying stellar evolutionary branches, matching turnoff color &amp; RGB slope to theoretical isochrones, and deriving distance via distance modulus.</p>
<p><strong>Part (a): Plotted Color–Magnitude Diagram &amp; Main Evolutionary Features</strong></p>
<p>Plotting \\(m_v\\) on the vertical axis (<em>brighter magnitudes at the top</em>, from \\(m_v = 21.5\\) up to \\(11.5\\)) against \\(B - V\\) horizontally (blue at left \\(-0.05\\) to red at right \\(1.05\\)) cleanly reveals six classic evolutionary populations (shown below overlaid with the best-fit isochrones):</p>
<div style="text-align: center; margin: 16px 0;"><img src="assets/img/USAAAO_NAO_2026/P6_fig2_USAAAO_NAO_2026.jpeg" class="problem-diagram" onclick="window.openImageModal(this)" alt="Cluster H-R diagram plotting all 40 stars with labeled Main Sequence, Main Sequence Turnoff, Red Giant Branch, Horizontal Branch, Asymptotic Giant Branch, White Dwarfs, and overlaid 12 and 14 Gyr [Fe/H]=-2 isochrones"></div>
<ul>
<li><strong>Main Sequence (MS):</strong> Diagonal band running from \\((B-V, m_v) \\approx (0.43, 18.1)\\) down to \\((0.93, 21.0)\\) (stars #1, 2, 3, 7, 11, 15, 16, 21, 24, 27, 30, 32, 33, 38, 39).</li>
<li><strong>Main Sequence Turnoff (MSTO) &amp; Subgiant Branch:</strong> Sharp blueward bend near \\(B - V \\approx 0.38\\text{–}0.39\\), \\(m_v \\approx 17.0\\text{–}17.5\\) (#5, 22), leading across the subgiant bridge (#12, 20, 31, 9, 37).</li>
<li><strong>Red Giant Branch (RGB):</strong> Steeply rising redward branch from \\((0.62, 15.0)\\) up to \\((1.01, 11.9)\\) (#26, 29, 8, 4, 17, 35, 10, 18, 23).</li>
<li><strong>Horizontal Branch (HB):</strong> Nearly flat blue sequence at \\(m_v \\approx 13.7\\text{–}14.3\\), \\(B - V \\in [-0.03, 0.20]\\) (#25, 6, 40, 14).</li>
<li><strong>Asymptotic Giant Branch (AGB):</strong> Luminous stars sitting slightly above/blueward of the RGB at \\(m_v \\approx 12.3\\text{–}13.2\\) (#19, 28, 34).</li>
<li><strong>White Dwarfs (WD):</strong> Faint, very blue stars in the bottom-left corner at \\((0.06, 20.9)\\) and \\((0.12, 21.1)\\) (#36, 13).</li>
</ul>
<p><strong>Part (b): Isochrone Matching — Metallicity, Age, and Distance</strong></p>
<p>Because distance shifts all stars vertically by a constant distance modulus \\(\\mu = m_v - M_v\\) without changing \\(B - V\\) colors or vertical magnitude differences \\(\\Delta m_v\\), we match the <strong>turnoff color</strong>, <strong>subgiant–RGB shape</strong>, and <strong>MS–RGB separation</strong>:</p>
<ol style="list-style-type: lower-roman; margin-left: 1.5rem;">
<li><strong>Metallicity:</strong> The turnoff sits very blue at \\((B-V)_{\\text{TO}} \\approx 0.38\\) AND the RGB climbs steeply from \\(B-V \\approx 0.62\\) to \\(1.01\\) over \\(\\Delta m_v \\approx 4.3\\text{ mag}\\). At \\([\\text{Fe/H}] = 0\\) old isochrones turn off much redder (\\(B-V \\approx 0.70\\text{–}0.75\\)), and at \\([\\text{Fe/H}] = -1\\) the RGB base/tip sits noticeably redder (\\(B-V \\approx 0.72\\text{–}1.25\\)). The data match \\(\\mathbf{[\\text{Fe/H}] = -2}\\) cleanly!</li>
<li><strong>Age:</strong> On the \\([\\text{Fe/H}] = -2\\) panel, a turnoff color of \\(B - V \\approx 0.37\\text{–}0.39\\) and the gentle subgiant hook match the darkest two isochrones: \\(\\mathbf{12\\text{–}14\\text{ Gyr}}\\) (best visual match \\(\\approx 13\\text{ Gyr}\\)).</li>
<li><strong>Distance:</strong> Aligning the \\(12\\text{–}14\\text{ Gyr}\\), \\([\\text{Fe/H}] = -2\\) isochrone vertically onto the data shows the turnoff sits at \\(M_v \\approx 3.8\\text{–}4.0\\) vs. observed \\(m_v \\approx 17.3\\text{–}17.5\\) (and the MS at \\(B-V = 0.60\\) sits at \\(M_v \\approx 6.0\\) vs. \\(m_v \\approx 19.5\\)), giving a distance modulus \\(m_v - M_v \\approx 13.5\\) (range \\(13\\text{–}14\\)):
$$ m_v - M_v = 5\\log_{10}\\!\\left(\\frac{d}{10\\text{ pc}}\\right) \\implies d = 10 \\times 10^{13.5/5}\\text{ pc} \\approx \\mathbf{5000\\text{ pc}} = \\mathbf{5\\text{ kpc}} \\quad (\\text{range: } 4\\text{–}6\\text{ kpc}) $$</li>
</ol>
<p><strong>Part (c): Open Cluster vs. Globular Cluster</strong></p>
<p>This is a <strong>globular cluster</strong>: its extreme metal poverty (\\([\\text{Fe/H}] = -2\\), only \\(1\\%\\) of solar metallicity), ancient age (\\(12\\text{–}14\\text{ Gyr}\\), formed in the early Universe), and well-populated blue Horizontal Branch and Red Giant Branch are hallmark signatures of halo globular clusters (open clusters reside in the disk, are typically young and metal-rich, and dissolve long before \\(12\\text{ Gyr}\\)).</p>`
    },
    {
        uniqueId: "p7_usaaao_nao_2026",
        id: "P7",
        competition: "USAAAO",
        year: 2026,
        round: "NAO / Second Round",
        format: "free-response",
        module: "T1",
        moduleName: "Positional Astronomy and Celestial Mechanics",
        difficultyClass: "hard",
        icon: "fire",
        difficultyText: "7.5 / 10.0",
        title: "Interstellar Flight Across Crux: Rocketry, Two-Body Escape, Free-Fall & 3D Astrometry (Problem 7)",
        description: `<p><span class="nao-points-tag">[Problem 7 · 40 points]</span> <em>Interstellar Flight</em></p>
<p>Kirara is traveling to some stars in the constellation Crux, starting from Earth, and then visiting Gacrux (\\(\\gamma\\) Crucis), Ginan (\\(\\varepsilon\\) Crucis), Acrux (\\(\\alpha\\) Crucis), and Mimosa (\\(\\beta\\) Crucis) in that order. To pass the time, she does some astronomy on each leg of the trip.</p>
<p class="nao-subpart"><strong>(a) (5 points)</strong> Suppose Kirara starts at rest in the reference frame of the barycenter of the Solar System, and that Gacrux, in the same reference frame, has a radial velocity of \\(20.6\\text{ km/s}\\) away from Kirara. She has a magic warp drive that can teleport her rocket straight to Gacrux (and preserves her velocity). However, if she directly teleports, she'll have a large velocity relative to Gacrux once she arrives! She plans to use a normal rocket to first accelerate to a point where she has no velocity relative to Gacrux. If her unfueled rocket weighs \\(1.20 \\times 10^5\\text{ kg}\\), how much fuel would she need? The exhaust velocity of her rocket is \\(10.0\\text{ km/s}\\). <em>(Tsiolkovsky rocket equation: \\(\\Delta v = v_e \\ln(m_0/m_f)\\). Ignore the proper motion of Gacrux.)</em></p>
<p class="nao-subpart"><strong>(b) (10 points)</strong> When Kirara gets to Ginan, she takes a break on a (fictional) exoplanet orbiting the star. Ginan has a mass of \\(1.5\\,M_\\odot\\), and suppose the exoplanet has a mass of \\(2\\,M_\\oplus\\), a radius of \\(1.2\\,R_\\oplus\\), and a circular orbit with radius \\(10\\text{ AU}\\). She rigs a catapult to give her rocket a one-time boost of \\(\\Delta v\\) in any direction. What is the minimum \\(\\Delta v\\) required for her to escape the combined gravitational field of both Ginan and the exoplanet?</p>
<p class="nao-subpart"><strong>(c) (5 points)</strong> Kirara arrives at Acrux, which is actually a system of 6 stars. She gets distracted taking measurements of them, and doesn't realize that she's drifting too close to one of the stars! Specifically, she is close to \\(\\alpha\\) Crucis Aa, which has a mass of \\(15.17\\,M_\\odot\\). She currently is at rest, at a distance \\(R\\) from \\(\\alpha\\) Crucis Aa. The free-fall time for an object at distance \\(R\\) to fall into a star with mass \\(15.17\\,M_\\odot\\) is \\(24.0\\text{ hours}\\). She repositions to a distance of \\(2R\\) from \\(\\alpha\\) Crucis Aa, again with no velocity relative to the star. What is the free-fall time from distance \\(2R\\)? Assume \\(\\alpha\\) Crucis Aa is at rest, and ignore the other stars.</p>
<p class="nao-subpart"><strong>(d) (20 points)</strong> When Kirara is halfway from Acrux to Mimosa (in linear Euclidean distance), she looks at Mimosa through a telescope. What is the apparent magnitude she observes for Mimosa? Assume Acrux and Mimosa are stationary.</p>
<div class="nao-table-wrap"><table class="nao-table">
<thead><tr><th>Designation</th><th>Name</th><th>RA</th><th>Dec</th><th>Apparent magnitude</th><th>Distance to Earth</th></tr></thead>
<tbody>
<tr><td>\\(\\alpha\\) Crucis</td><td>Acrux</td><td>\\(12^{\\text{h}}\\,26^{\\text{m}}\\,36^{\\text{s}}\\)</td><td>\\(-63^\\circ\\,06'\\)</td><td>0.76</td><td>321 ly</td></tr>
<tr><td>\\(\\beta\\) Crucis</td><td>Mimosa</td><td>\\(12^{\\text{h}}\\,47^{\\text{m}}\\,43^{\\text{s}}\\)</td><td>\\(-59^\\circ\\,41'\\)</td><td>1.25</td><td>352 ly</td></tr>
</tbody>
</table></div>
<img src="assets/img/figures/usaaao_nao/p7_usaaao_nao_2026_desc.svg" alt="USAAAO NAO 2026 P7 — Kirara&#x27;s Interstellar Crux Itinerary &amp; Acrux–Mimosa Triangle" class="user-diagram" onclick="window.openImageModal(this)">`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 16px;">Concept: Tsiolkovsky rocket equation, Oberth/prograde patched-conic escape from a star+planet system, Keplerian free-fall time scaling (\\(t_{\\text{ff}} \\propto R^{3/2}\\)), and 3D stellar distance via spherical + planar laws of cosines.</p>
<img src="assets/img/figures/usaaao_nao/p7_usaaao_nao_2026_sol.svg" alt="USAAAO NAO 2026 P7 Solution — Patched-Conic Ginan Escape &amp; Exact Acrux–Mimosa 3D Geometry" class="user-diagram" onclick="window.openImageModal(this)">
<p><strong>Part (a): Required Propellant Mass via Tsiolkovsky Rocket Equation</strong></p>
<p>With \\(\\Delta v = 20.6\\text{ km/s}\\), \\(v_e = 10.0\\text{ km/s}\\), and dry mass \\(m_f = 1.20 \\times 10^5\\text{ kg}\\):</p>
<p>$$ m_0 = m_f \\exp\\!\\left(\\frac{\\Delta v}{v_e}\\right) = (1.20 \\times 10^5\\text{ kg})\\,e^{2.06} = 9.415 \\times 10^5\\text{ kg} $$</p>
<p>Subtracting the dry rocket mass gives the fuel mass:</p>
<p>$$ m_{\\text{fuel}} = m_0 - m_f = 9.415 \\times 10^5 - 1.20 \\times 10^5 = \\mathbf{8.22 \\times 10^5\\text{ kg}} $$</p>
<p><strong>Part (b): Minimum Launch \\(\\Delta v\\) to Escape Both Exoplanet and Ginan</strong></p>
<p>Using the patched-conic approximation: first find the escape speed from Ginan (\\(M_\\star = 1.5\\,M_\\odot\\)) at orbital radius \\(a = 10\\text{ AU} = 1.496 \\times 10^{12}\\text{ m}\\):</p>
<p>$$ v_{\\text{esc},\\star} = \\sqrt{\\frac{2 G (1.5 M_\\odot)}{10\\text{ AU}}} = 16.31\\text{ km/s} $$</p>
<p>The exoplanet already travels prograde at circular speed \\(v_{\\text{orb}} = v_{\\text{esc},\\star}/\\sqrt{2} = 11.54\\text{ km/s}\\). Launching along the planet's orbital velocity minimizes the excess hyperbolic speed \\(v_\\infty\\) needed after escaping the planet:</p>
<p>$$ v_\\infty = v_{\\text{esc},\\star} - v_{\\text{orb}} = 16.31 - 11.54 = 4.78\\text{ km/s} $$</p>
<p>Now, in the planet's rest frame (\\(M_p = 2\\,M_\\oplus\\), \\(R_p = 1.2\\,R_\\oplus\\)), energy conservation from launch speed \\(\\Delta v\\) at the surface to asymptotic speed \\(v_\\infty\\) gives:</p>
<p>$$ \\frac{1}{2}(\\Delta v)^2 - \\frac{G M_p}{R_p} = \\frac{1}{2}v_\\infty^2 \\implies \\Delta v = \\sqrt{v_\\infty^2 + \\frac{2 G (2 M_\\oplus)}{1.2 R_\\oplus}} $$
$$ \\Delta v = \\sqrt{(4.78\\text{ km/s})^2 + (14.44\\text{ km/s})^2} = \\mathbf{15.2\\text{ km/s}} $$</p>
<p><strong>Part (c): Free-Fall Time from Distance \\(2R\\)</strong></p>
<p>Radial free fall from rest at distance \\(R\\) is a degenerate (\\(e = 1\\)) Keplerian ellipse with semi-major axis \\(a = R/2\\), so by Kepler's Third Law the free-fall time scales as \\(t_{\\text{ff}} = \\frac{1}{2}P \\propto R^{3/2}\\). Doubling the initial distance multiplies the free-fall time by \\(2^{3/2} = 2\\sqrt{2} \\approx 2.828\\):</p>
<p>$$ t_{\\text{ff}}(2R) = (24.0\\text{ hr}) \\times 2^{3/2} = \\mathbf{67.9\\text{ hours}} \\approx \\mathbf{68\\text{ hours}} $$</p>
<p><strong>Part (d): Apparent Magnitude of Mimosa Halfway from Acrux</strong></p>
<p><strong>Step 1 — Angular separation \\(\\theta\\) between Acrux and Mimosa:</strong> Converting coordinates to degrees:</p>
<ul>
<li>Acrux (A): \\(\\alpha_A = 12^{\\text{h}} 26^{\\text{m}} 36^{\\text{s}} = 186.650^\\circ\\), \\(\\delta_A = -63^\\circ 06' = -63.100^\\circ\\) (colatitude \\(153.10^\\circ\\))</li>
<li>Mimosa (M): \\(\\alpha_M = 12^{\\text{h}} 47^{\\text{m}} 43^{\\text{s}} = 191.929^\\circ\\), \\(\\delta_M = -59^\\circ 41' = -59.683^\\circ\\) (colatitude \\(149.68^\\circ\\))</li>
<li>\\(\\Delta\\alpha = 21^{\\text{m}} 07^{\\text{s}} = 5.279^\\circ\\)</li>
</ul>
<p>By the spherical law of cosines:</p>
<p>$$ \\cos\\theta = \\sin\\delta_A \\sin\\delta_M + \\cos\\delta_A \\cos\\delta_M \\cos\\Delta\\alpha = 0.99725 \\implies \\theta = 4.25^\\circ \\quad (\\text{official rounded key: } 4.4^\\circ) $$</p>
<p><strong>Step 2 — Linear 3D distance between Acrux and Mimosa:</strong> Applying the planar law of cosines with \\(d_A = 321\\text{ ly}\\) and \\(d_M = 352\\text{ ly}\\):</p>
<p>$$ D_{AM} = \\sqrt{321^2 + 352^2 - 2(321)(352)\\cos(4.25^\\circ)} = 39.8\\text{ ly} \\quad (\\text{with } 4.4^\\circ\\text{: } 41.6\\text{ ly}) $$</p>
<p>Halfway along the line segment, Kirara's distance to Mimosa is \\(d_K = D_{AM}/2 = 19.9\\text{ ly}\\) (official key: \\(20.8\\text{ ly}\\)).</p>
<p><strong>Step 3 — Apparent magnitude shift:</strong> By the inverse-square flux law:</p>
<p>$$ m_{\\text{obs}} = m_M - 5\\log_{10}\\!\\left(\\frac{d_M}{d_K}\\right) = 1.25 - 5\\log_{10}\\!\\left(\\frac{352}{19.88}\\right) = 1.25 - 6.24 = \\mathbf{-4.99} $$
$$ (\\text{Official key using rounded } \\theta = 4.4^\\circ, d_K = 20.8\\text{ ly: } 1.25 - 6.14 = \\mathbf{-4.89}) $$</p>`
    },
    {
        uniqueId: "p8_usaaao_nao_2026",
        id: "P8",
        competition: "USAAAO",
        year: 2026,
        round: "NAO / Second Round",
        format: "free-response",
        module: "T2",
        moduleName: "Radiation Physics and Relativity Fundamentals",
        difficultyClass: "hard",
        icon: "fire",
        difficultyText: "8.2 / 10.0",
        title: "Watch Out! Special Relativity, Doppler Power & Relativistic Inelastic Collision (Problem 8)",
        description: `<p><span class="nao-points-tag">[Problem 8 · 55 points]</span> <em>Watch Out!</em></p>
<p>Starting at time \\(t = 0\\), two spaceships A and B begin traveling apart from each other at a relative speed of \\(v = \\beta c\\). Let a given ship's reference frame be the frame in which it is constantly at position \\(x = 0\\). For a given event, if it occurs at position \\(x\\) and time \\(t\\) in A's reference frame (frame \\(S\\)), let \\(x'\\) and \\(t'\\) be the position and time of the event in B's reference frame (frame \\(S'\\)). Assume that the spaceships start at the same position, at which point their clocks are initially synchronized.</p>
<p class="nao-subpart"><strong>(a) (5 points)</strong> Using only Newtonian mechanics, and neglecting all relativistic corrections, write \\(x'\\) and \\(t'\\) in terms of \\(x\\), \\(t\\), and \\(v\\).</p>
<p class="nao-subpart"><strong>(b) (2 points)</strong> Explain the primary physical contradiction that arises in the above system if \\(\\beta\\) is significantly larger than \\(0\\).</p>
<p>Now account for relativistic effects using the Lorentz transformations \\(x' = \\gamma(x - vt)\\), \\(t' = \\gamma(t - vx/c^2)\\) with \\(\\gamma = (1 - v^2/c^2)^{-1/2}\\), along with \\(\\vec{p} = \\gamma m\\vec{v}\\) and \\(E = \\gamma mc^2\\). The spaceships communicate via light signals where red light (\\(\\lambda = 700\\text{ nm}\\)) warns of imminent danger. Spaceship B detects asteroids along A's path and sends a red laser pulse of wavelength \\(\\lambda\\), duration \\(\\Delta t_0\\), and emitted power \\(P\\) (all measured in B's frame). Use \\(\\beta = 0.4\\) for all numerical answers and the color table below:</p>
<div class="nao-table-wrap"><table class="nao-table">
<thead><tr><th>\\(\\lambda\\) (nm)</th><th>\\(\\le 390\\)</th><th>390–420</th><th>420–480</th><th>480–560</th><th>560–585</th><th>585–610</th><th>610–720</th><th>\\(\\ge 720\\)</th></tr></thead>
<tbody><tr><td><strong>Color</strong></td><td>UV</td><td>Purple</td><td>Blue</td><td>Green</td><td>Yellow</td><td>Orange</td><td>Red</td><td>IR</td></tr></tbody>
</table></div>
<p class="nao-subpart"><strong>(c) (27 points)</strong> Relativistic signal transformation:</p>
<ol style="list-style-type: lower-roman; margin-left: 1.5rem;">
<li><strong>(5 points)</strong> In terms of \\(\\Delta t_0\\) and \\(\\beta = v/c\\), how long does B spend emitting the signal in A's reference frame? (Denote this as \\(\\Delta t_1\\).)</li>
<li><strong>(7 points)</strong> Due to the finite travel time of light while B moves away from A, A observes a different received duration \\(\\Delta t_2\\). Calculate \\(\\Delta t_2\\) in terms of \\(\\Delta t_0\\) and \\(\\beta\\).</li>
<li><strong>(3 points)</strong> In terms of \\(\\lambda\\) and \\(\\beta\\), what wavelength \\(\\lambda'\\) does A observe for the signal?</li>
<li><strong>(8 points)</strong> Using your answers to (ii) and (iii), calculate the power \\(P'\\) that A observes in terms of \\(P\\) and \\(\\beta\\) (assuming the entire beam hits A).</li>
<li><strong>(2 points)</strong> Evaluate \\(\\lambda'\\) numerically. What part of the EM spectrum does this correspond to?</li>
<li><strong>(2 points)</strong> For A to observe red light at \\(\\lambda = 700\\text{ nm}\\), evaluate the wavelength \\(\\lambda_2\\) that B must emit. What color/region is this?</li>
</ol>
<p>An asteroid (rest mass \\(5m\\)) travels directly toward spaceship A (rest mass \\(m\\)) at speed \\(0.5c\\) in A's frame. From A's perspective, the asteroid and spaceship B are diametrically opposite each other, and both move in the \\(+x\\) direction. Let \\(F_0\\) be the frame in which A is initially at rest at the origin.</p>
<p class="nao-subpart"><strong>(d) (5 points)</strong> In \\(F_0\\), what are the combined initial momentum \\(p_i\\) and initial total energy \\(E_i\\) of the asteroid and spaceship A?</p>
<p class="nao-subpart"><strong>(e) (11 points)</strong> Spaceship A and the asteroid undergo a completely inelastic collision with no mass or energy escaping. Following the collision, what are the rest mass \\(M\\) and velocity \\(v_0\\) of the resulting object in \\(F_0\\)?</p>
<p class="nao-subpart"><strong>(f) (5 points)</strong> Switching to spaceship B's reference frame, what are the rest mass \\(M'\\) and velocity \\(v_0'\\) of the resulting object? Is it moving toward or away from spaceship B? <em>(Relativistic velocity addition: \\(v' = \\frac{v + u}{1 + vu/c^2}\\).)</em></p>
<img src="assets/img/figures/usaaao_nao/p8_usaaao_nao_2026_desc.svg" alt="USAAAO NAO 2026 P8 — Relativistic Laser Warning &amp; Asteroid–Ship A Collision Setup" class="user-diagram" onclick="window.openImageModal(this)">`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 16px;">Concept: Galilean vs. Lorentz invariance, time dilation + light-travel-time derivation of the relativistic Doppler shift, relativistic power transformation (\\(P'/P = (1-\\beta)/(1+\\beta)\\)), and invariant-mass conservation in relativistic inelastic collisions.</p>
<img src="assets/img/figures/usaaao_nao/p8_usaaao_nao_2026_sol.svg" alt="USAAAO NAO 2026 P8 Solution — Exact Minkowski Spacetime Diagram (β = 0.4) &amp; Relativistic Doppler Shift" class="user-diagram" onclick="window.openImageModal(this)">
<p><strong>Part (a): Galilean Transformations</strong></p>
<p>In Newtonian mechanics, time is absolute and positions shift linearly by \\(vt\\):</p>
<p>$$ \\mathbf{x' = x - vt}, \\qquad \\mathbf{t' = t} $$</p>
<p><strong>Part (b): Physical Contradiction at Large \\(\\beta\\)</strong></p>
<p>Galilean transformations violate the fundamental postulate of special relativity (and Maxwell's equations) that the <strong>speed of light \\(c\\) is invariant in all inertial frames</strong>: a light pulse moving at \\(c\\) in A's frame would erroneously be measured at speed \\(c - v\\) in B's frame.</p>
<p><strong>Part (c): Relativistic Pulse Duration, Wavelength, and Received Power</strong></p>
<ol style="list-style-type: lower-roman; margin-left: 1.5rem;">
<li><strong>Emission duration \\(\\Delta t_1\\) in A's frame:</strong> Inverting the Lorentz transformation gives \\(t = \\gamma(t' + vx'/c^2)\\). Since the pulse starts at \\((x', t') = (0, t_0)\\) and ends at \\((0, t_0 + \\Delta t_0)\\) at B's fixed location \\(x' = 0\\), standard time dilation gives:
$$ \\mathbf{\\Delta t_1 = \\gamma\\,\\Delta t_0 = \\frac{\\Delta t_0}{\\sqrt{1 - \\beta^2}}} $$</li>
<li><strong>Received duration \\(\\Delta t_2\\) at A:</strong> In A's frame, B moves an extra distance \\(\\Delta x = v\\Delta t_1\\) further away during emission, adding extra light-travel time \\(\\Delta x / c = \\beta\\Delta t_1\\) to the end of the pulse relative to its start:
$$ \\Delta t_2 = \\Delta t_1 + \\beta\\Delta t_1 = (1 + \\beta)\\frac{\\Delta t_0}{\\sqrt{1 - \\beta^2}} = \\mathbf{\\Delta t_0\\sqrt{\\frac{1 + \\beta}{1 - \\beta}}} $$</li>
<li><strong>Observed wavelength \\(\\lambda'\\):</strong> Successive wave crests are stretched by the exact same relativistic Doppler factor:
$$ \\mathbf{\\lambda' = \\lambda\\sqrt{\\frac{1 + \\beta}{1 - \\beta}}} $$</li>
<li><strong>Received power \\(P'\\):</strong> Both the total number of emitted photons \\(N\\) is Lorentz-invariant, while each photon's energy drops by \\(E'/E = \\lambda/\\lambda'\\) AND the arrival interval stretches by \\(\\Delta t_2 / \\Delta t_0\\). Combining both factors:
$$ \\frac{P'}{P} = \\frac{N E' / \\Delta t_2}{N E / \\Delta t_0} = \\left(\\frac{\\lambda}{\\lambda'}\\right)\\left(\\frac{\\Delta t_0}{\\Delta t_2}\\right) = \\left(\\sqrt{\\frac{1 - \\beta}{1 + \\beta}}\\right)^2 = \\frac{1 - \\beta}{1 + \\beta} \\implies \\mathbf{P' = P\\,\\frac{1 - \\beta}{1 + \\beta}} $$</li>
<li><strong>Numerical \\(\\lambda'\\) for \\(\\beta = 0.4\\):</strong>
$$ \\lambda' = (700\\text{ nm})\\sqrt{\\frac{1.4}{0.6}} = (700\\text{ nm})\\sqrt{\\frac{7}{3}} \\approx \\mathbf{1069\\text{ nm}} \\approx \\mathbf{1070\\text{ nm}} \\quad (\\mathbf{\\text{Infrared}}) $$</li>
<li><strong>Required emitted wavelength \\(\\lambda_2\\) so A sees \\(700\\text{ nm}\\):</strong>
$$ \\lambda_2 = (700\\text{ nm})\\sqrt{\\frac{0.6}{1.4}} \\approx \\mathbf{458\\text{ nm}} \\approx \\mathbf{460\\text{ nm}} \\quad (\\mathbf{\\text{Blue}}) $$</li>
</ol>
<p><strong>Part (d): Initial Momentum \\(p_i\\) and Total Energy \\(E_i\\) in \\(F_0\\)</strong></p>
<p>For the asteroid (\\(m_a = 5m\\), \\(v_a = +0.5c\\)), \\(\\gamma_a = (1 - 0.5^2)^{-1/2} = \\frac{2}{\\sqrt{3}}\\). Spaceship A is initially at rest (\\(p_A = 0\\), \\(E_A = mc^2\\)). Thus:</p>
<p>$$ \\mathbf{p_i = \\gamma_a (5m)(0.5c) = \\frac{5}{\\sqrt{3}} m c \\approx 2.887\\,mc} $$
$$ \\mathbf{E_i = mc^2 + \\gamma_a (5m) c^2 = \\left(1 + \\frac{10}{\\sqrt{3}}\\right) m c^2 \\approx 6.774\\,mc^2} $$</p>
<p><strong>Part (e): Post-Collision Velocity \\(v_0\\) and Rest Mass \\(M\\) in \\(F_0\\)</strong></p>
<p>By relativistic conservation of momentum (\\(M\\gamma v_0 = p_i\\)) and energy (\\(M\\gamma c^2 = E_i\\)):</p>
<p>$$ \\frac{v_0}{c} = \\frac{p_i c}{E_i} = \\frac{5/\\sqrt{3}}{1 + 10/\\sqrt{3}} = \\frac{5}{\\sqrt{3} + 10} \\approx \\mathbf{0.4262\\,c} \\approx \\mathbf{0.426\\,c} $$
$$ M = \\frac{\\sqrt{E_i^2 - (p_i c)^2}}{c^2} = \\frac{E_i\\sqrt{1 - (v_0/c)^2}}{c^2} = m\\sqrt{26 + \\frac{20}{\\sqrt{3}}} \\approx \\mathbf{6.13\\,m} $$</p>
<p><em>(Notice \\(M = 6.13\\,m > 6m\\) — the dissipated kinetic energy increases the composite rest mass!)</em></p>
<p><strong>Part (f): Mass \\(M'\\) and Velocity \\(v_0'\\) in Spaceship B's Frame</strong></p>
<p>Rest mass is a Lorentz invariant, so \\(\\mathbf{M' = M \\approx 6.13\\,m}\\). Because B moves at \\(+0.4c\\) relative to \\(F_0\\), \\(F_0\\) moves at \\(u = -0.4c\\) relative to B. Applying relativistic velocity addition:</p>
<p>$$ v_0' = \\frac{v_0 - 0.4c}{1 - 0.4(v_0/c)} = \\frac{0.4262c - 0.4c}{1 - (0.4)(0.4262)} = \\frac{0.0262c}{0.8295} = \\mathbf{+0.0316\\,c} $$</p>
<p>Because the merged object started behind B (at \\(x < x_B\\)) and has positive velocity \\(+0.0316c\\) in B's rest frame (faster than B's \\(0.4c\\) in \\(F_0\\)), it is slowly moving <strong>toward spaceship B</strong>!</p>`
    },
    {
        uniqueId: "p9_usaaao_nao_2026",
        id: "P9",
        competition: "USAAAO",
        year: 2026,
        round: "NAO / Second Round",
        format: "free-response",
        module: "T8",
        moduleName: "Stellar Remnants and General Relativity",
        difficultyClass: "hard",
        icon: "fire",
        difficultyText: "9.5 / 10.0",
        title: "Neutron Star Dynamics: Braking Index, GW Quadrupole Radiation & Pulsar Spindown (Problem 9)",
        description: `<p><span class="nao-points-tag">[Problem 9 · 85 points]</span> <em>Neutron Star Dynamics!</em></p>
<p>Over time, a neutron star's rotation rate \\(\\Omega(t)\\) slowly decreases due to energy loss and mass accretion, often following a power law \\(\\dot{\\Omega} \\propto -\\Omega^n\\), where \\(n\\) is the <em>braking index</em> (dots denote time derivatives). Treat each mechanism independently until part (d)(v).</p>
<p class="nao-subpart"><strong>(a) (10 points)</strong> Basic time evolution of \\(\\Omega\\):</p>
<ol style="list-style-type: lower-roman; margin-left: 1.5rem;">
<li><strong>(5 points)</strong> Express \\(n\\) in terms of \\(\\Omega\\), \\(\\dot{\\Omega}\\), and \\(\\ddot{\\Omega}\\).</li>
<li><strong>(3 points)</strong> If \\(n > 1\\), then \\(\\Omega(t) \\propto t^{-\\alpha}\\). Compute \\(\\alpha\\) in terms of \\(n\\).</li>
<li><strong>(2 points)</strong> What type of curve does \\(\\Omega(t)\\) versus \\(t\\) trace if \\(n = 1\\)?</li>
</ol>
<p class="nao-subpart"><strong>(b) (8 points)</strong> Mass accretion onto a uniformly dense sphere of mass \\(M\\) and radius \\(R\\), with constant \\(\\dot{M}\\) and zero infalling angular momentum (so \\(L\\) stays constant):</p>
<ol style="list-style-type: lower-roman; margin-left: 1.5rem;">
<li><strong>(2 points)</strong> Write \\(L\\) in terms of \\(M, R, \\Omega\\) up to a numerical constant.</li>
<li><strong>(3 points)</strong> Assuming constant density \\(\\rho\\) as \\(M\\) grows, calculate \\(n\\).</li>
<li><strong>(3 points)</strong> Assuming constant radius \\(R\\) as \\(M\\) grows (motivated by QCD equations of state), calculate \\(n\\).</li>
</ol>
<p class="nao-subpart"><strong>(c) (40 points)</strong> Gravitational wave emission from a triaxial rotating ellipsoid with traceless mass quadrupole moment \\(Q_{ij} = \\int \\rho(\\mathbf{r})\\left(r_i r_j - \\frac{1}{3}r^2\\delta_{ij}\\right)d^3\\mathbf{r}\\). In body axes \\((x', y', z' = z)\\) rotating at angular speed \\(\\Omega\\) relative to lab axes \\((x, y, z)\\), we have \\(\\int \\rho(\\mathbf{r}') r'_i r'_j\\,d^3\\mathbf{r}' = I_i\\delta_{ij}\\) (with \\(I_x > I_y\\)) and \\(x = x'\\cos(\\Omega t) - y'\\sin(\\Omega t)\\), \\(y = x'\\sin(\\Omega t) + y'\\cos(\\Omega t)\\), \\(z = z'\\).</p>
<div style="text-align: center; margin: 16px 0;"><img src="assets/img/USAAAO_NAO_2026/P9_fig1_USAAAO_NAO_2026.jpeg" class="problem-diagram" onclick="window.openImageModal(this)" alt="Triaxial ellipsoid neutron star rotating around z = z' at angular velocity Omega showing lab axes (x,y,z) and body axes (x',y',z')"></div>
<ol style="list-style-type: lower-roman; margin-left: 1.5rem;">
<li><strong>(12 points)</strong> Calculate all 9 components \\(Q_{ij}\\) in terms of \\(I_x, I_y, I_z\\) and trig functions of \\(\\Omega t\\).</li>
<li><strong>(7 points)</strong> Calculate all second time derivatives \\(\\ddot{Q}_{ij}\\) (assuming constant \\(\\Omega\\)) and indicate which are nonzero.</li>
<li><strong>(3 points)</strong> With GW strain \\(h_{ij}(t) = \\frac{2G}{c^4 d}\\ddot{Q}_{ij}\\), calculate the amplitude \\(h_0\\) and angular frequency \\(\\Omega_{\\text{GW}}\\) of \\(h_{xx}(t)\\) in terms of \\(I_z\\), ellipticity \\(\\epsilon = \\frac{I_x - I_y}{I_z}\\), \\(\\Omega\\), \\(d\\), and constants.</li>
<li><strong>(6 points)</strong> Using \\(P = \\frac{G}{5c^5}\\sum_{i,j}\\left(\\dddot{Q}_{ij}\\right)^2\\), calculate \\(P\\) in terms of \\(I_z, \\epsilon, \\Omega\\), and constants.</li>
<li><strong>(6 points)</strong> Equating \\(P = -\\dot{E}\\) for \\(E = \\frac{1}{2}I_z\\Omega^2\\), calculate \\(\\dot{\\Omega}\\) and extract the GW braking index \\(n\\).</li>
<li><strong>(6 points)</strong> Describe and sketch how \\(h_{xx}(t)\\) evolves in amplitude and period as the star spins down.</li>
</ol>
<p class="nao-subpart"><strong>(d) (27 points)</strong> Oblique magnetic dipole radiation with magnetic moment \\(\\boldsymbol{\\mu}(t) = \\mu(\\sin\\chi\\cos\\Omega t,\\, \\sin\\chi\\sin\\Omega t,\\, \\cos\\chi)\\), inclined at \\(\\chi \\in (0, \\pi/2)\\) to the spin axis:</p>
<div style="text-align: center; margin: 16px 0;"><img src="assets/img/USAAAO_NAO_2026/P9_fig2_USAAAO_NAO_2026.jpeg" class="problem-diagram" onclick="window.openImageModal(this)" alt="Rotating neutron star with magnetic dipole moment mu inclined at angle chi from spin axis Omega"></div>
<ol style="list-style-type: lower-roman; margin-left: 1.5rem;">
<li><strong>(4 points)</strong> Calculate \\(\\ddot{\\boldsymbol{\\mu}}(t)\\) in component form and its magnitude \\(|\\ddot{\\boldsymbol{\\mu}}|\\).</li>
<li><strong>(5 points)</strong> Using Larmor's formula \\(P = \\frac{\\mu_0}{6\\pi c^3}|\\ddot{\\boldsymbol{\\mu}}|^2\\) and \\(P = -\\dot{E}\\), calculate \\(\\dot{\\Omega}\\) and the canonical magnetic dipole braking index \\(n_0\\).</li>
<li><strong>(9 points)</strong> Now allow \\(\\mu(t)\\) and \\(\\chi(t)\\) to vary slowly in time. Using part (a)(i), derive the general braking index \\(n\\) in terms of \\(\\Omega, \\dot{\\Omega}, \\mu, \\dot{\\mu}, \\chi, \\dot{\\chi}\\).</li>
<li><strong>(2 points)</strong> Rewrite \\(n\\) if \\(\\mu(t) \\propto e^{-t/\\tau_B}\\).</li>
<li><strong>(7 points)</strong> The Crab Pulsar has \\(n_{\\text{obs}} = 2.51 \\pm 0.01\\). Starting from \\(n_0\\) (with \\(\\dot{\\Omega} < 0\\), \\(\\chi \\in (0, \\pi/2)\\)), determine whether each effect causes \\(n\\) to deviate <em>toward</em> \\(n_{\\text{obs}}\\), <em>away from</em> \\(n_{\\text{obs}}\\), or <em>no change</em>: (A) gradual increase in \\(\\chi\\); (B) gradual decrease in \\(\\mu\\); (C) gradual accretion at constant \\(R\\); (D) significant GW emission.</li>
</ol>`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 16px;">Concept: Pulsar braking-index formalism, angular-momentum conservation under accretion, full 3D quadrupole gravitational-wave tensor &amp; spindown (\\(n=5\\)), oblique Larmor dipole spindown (\\(n_0=3\\)), and astrophysical interpretation of the Crab Pulsar's \\(n_{\\text{obs}} = 2.51\\).</p>
<p><strong>Part (a): Braking Index Formalism</strong></p>
<ol style="list-style-type: lower-roman; margin-left: 1.5rem;">
<li>Differentiating \\(\\dot{\\Omega} = -k\\Omega^n\\) gives \\(\\ddot{\\Omega} = -nk\\Omega^{n-1}\\dot{\\Omega} = n\\frac{\\dot{\\Omega}^2}{\\Omega}\\), hence \\(\\mathbf{n = \\frac{\\Omega\\ddot{\\Omega}}{\\dot{\\Omega}^2}}\\).</li>
<li>For \\(\\Omega \\propto t^{-\\alpha}\\), \\(\\dot{\\Omega} \\propto t^{-\\alpha-1}\\) and \\(\\Omega^n \\propto t^{-n\\alpha}\\). Equating exponents gives \\(\\alpha + 1 = n\\alpha \\implies \\mathbf{\\alpha = \\frac{1}{n - 1}}\\).</li>
<li>For \\(n = 1\\), \\(\\dot{\\Omega} = -k\\Omega \\implies \\Omega(t) = \\Omega_0 e^{-kt}\\), an <strong>exponential decay</strong> curve.</li>
</ol>
<p><strong>Part (b): Mass Accretion Braking Indices</strong></p>
<ol style="list-style-type: lower-roman; margin-left: 1.5rem;">
<li>For a uniform sphere (\\(I = \\frac{2}{5}MR^2\\)), \\(\\mathbf{L \\propto M R^2 \\Omega}\\).</li>
<li>With constant \\(L\\) and constant density (\\(R \\propto M^{1/3}\\)), \\(\\Omega \\propto M^{-1} R^{-2} \\propto M^{-5/3}\\). Since \\(\\dot{M} = \\text{const}\\) (so \\(M \\propto t\\) up to a shift), \\(\\Omega \\propto t^{-5/3} \\implies \\alpha = \\frac{5}{3} = \\frac{1}{n-1} \\implies \\mathbf{n = \\frac{8}{5} = 1.6}\\).</li>
<li>With constant \\(L\\) and constant \\(R\\), \\(\\Omega \\propto M^{-1} \\propto t^{-1} \\implies \\alpha = 1 = \\frac{1}{n-1} \\implies \\mathbf{n = 2}\\).</li>
</ol>
<p><strong>Part (c): Quadrupole Gravitational Wave Spindown</strong></p>
<ol style="list-style-type: lower-roman; margin-left: 1.5rem;">
<li><strong>All 9 quadrupole components \\(Q_{ij}\\):</strong> Because \\(Q_{ij} = Q_{ji}\\) and all cross body-axis integrals vanish:
<ul>
<li>\\(\\mathbf{Q_{xz} = Q_{zx} = Q_{yz} = Q_{zy} = 0}\\)</li>
<li>\\(\\mathbf{Q_{zz} = \\frac{2I_z - I_x - I_y}{3}}\\) (constant in time!)</li>
<li>\\(\\mathbf{Q_{xx} = I_x\\cos^2(\\Omega t) + I_y\\sin^2(\\Omega t) - \\frac{I_x + I_y + I_z}{3}}\\)</li>
<li>\\(\\mathbf{Q_{yy} = I_y\\cos^2(\\Omega t) + I_x\\sin^2(\\Omega t) - \\frac{I_x + I_y + I_z}{3}}\\)</li>
<li>\\(\\mathbf{Q_{xy} = Q_{yx} = (I_x - I_y)\\sin(\\Omega t)\\cos(\\Omega t) = \\frac{1}{2}(I_x - I_y)\\sin(2\\Omega t)}\\)</li>
</ul></li>
<li><strong>Second time derivatives \\(\\ddot{Q}_{ij}\\):</strong> Rewriting \\(Q_{xx} = \\frac{I_x - I_y}{2}\\cos(2\\Omega t) + \\text{const}\\) and \\(Q_{yy} = -\\frac{I_x - I_y}{2}\\cos(2\\Omega t) + \\text{const}\\):
$$ \\mathbf{\\ddot{Q}_{xx} = -2\\Omega^2(I_x - I_y)\\cos(2\\Omega t)}, \\qquad \\mathbf{\\ddot{Q}_{yy} = +2\\Omega^2(I_x - I_y)\\cos(2\\Omega t)} $$
$$ \\mathbf{\\ddot{Q}_{xy} = \\ddot{Q}_{yx} = -2\\Omega^2(I_x - I_y)\\sin(2\\Omega t)} $$
All other five components (\\(\\ddot{Q}_{zz}, \\ddot{Q}_{xz}, \\ddot{Q}_{zx}, \\ddot{Q}_{yz}, \\ddot{Q}_{zy}\\)) are <strong>identically zero</strong>.</li>
<li><strong>GW strain \\(h_{xx}(t)\\):</strong> Substituting \\(\\ddot{Q}_{xx}\\) and \\(I_x - I_y = I_z\\epsilon\\):
$$ h_{xx}(t) = -\\frac{4 G \\Omega^2 I_z \\epsilon}{c^4 d}\\cos(2\\Omega t) \\implies \\mathbf{h_0 = \\frac{4 G \\Omega^2 I_z \\epsilon}{c^4 d}}, \\qquad \\mathbf{\\Omega_{\\text{GW}} = 2\\Omega} $$
<em>(Quadrupole waves radiate at twice the stellar spin frequency!)</em></li>
<li><strong>Total GW radiated power \\(P\\):</strong> Differentiating once more gives \\(\\dddot{Q}_{xx} = -\\dddot{Q}_{yy} = 4\\Omega^3 I_z\\epsilon\\sin(2\\Omega t)\\) and \\(\\dddot{Q}_{xy} = \\dddot{Q}_{yx} = -4\\Omega^3 I_z\\epsilon\\cos(2\\Omega t)\\). Summing all 4 nonzero squared terms:
$$ P = \\frac{G}{5c^5}\\left[2(4\\Omega^3 I_z\\epsilon)^2\\sin^2(2\\Omega t) + 2(4\\Omega^3 I_z\\epsilon)^2\\cos^2(2\\Omega t)\\right] = \\mathbf{\\frac{32 G}{5 c^5} \\Omega^6 I_z^2 \\epsilon^2} $$</li>
<li><strong>GW spindown rate \\(\\dot{\\Omega}\\) and braking index \\(n\\):</strong> Equating \\(P = -\\dot{E} = -I_z\\Omega\\dot{\\Omega}\\):
$$ \\mathbf{\\dot{\\Omega} = -\\frac{32 G}{5 c^5} I_z \\epsilon^2 \\Omega^5} \\implies \\mathbf{n = 5} $$</li>
<li><strong>Evolution of \\(h_{xx}(t)\\):</strong> As \\(\\Omega\\) decreases over time, both amplitude \\(h_0 \\propto \\Omega^2\\) and frequency \\(\\Omega_{\\text{GW}} = 2\\Omega\\) decrease — producing a decaying-amplitude sinusoid whose period stretches progressively longer over time:
<div style="text-align: center; margin: 14px 0;"><img src="assets/img/USAAAO_NAO_2026/P9_fig3_USAAAO_NAO_2026.jpeg" class="problem-diagram" onclick="window.openImageModal(this)" alt="Sketch of gravitational wave strain h_xx(t) showing decreasing amplitude and increasing period over time as the neutron star spins down"></div></li>
</ol>
<p><strong>Part (d): Oblique Magnetic Dipole Spindown &amp; the Crab Pulsar</strong></p>
<ol style="list-style-type: lower-roman; margin-left: 1.5rem;">
<li><strong>Second derivative \\(\\ddot{\\boldsymbol{\\mu}}(t)\\):</strong> Differentiating \\(\\boldsymbol{\\mu}(t)\\) twice at constant \\(\\Omega\\):
$$ \\mathbf{\\ddot{\\boldsymbol{\\mu}}(t) = \\mu\\big(-\\Omega^2\\sin\\chi\\cos(\\Omega t),\\; -\\Omega^2\\sin\\chi\\sin(\\Omega t),\\; 0\\big)}, \\qquad \\mathbf{|\\ddot{\\boldsymbol{\\mu}}| = \\mu\\Omega^2\\sin\\chi} $$</li>
<li><strong>Canonical Larmor dipole spindown &amp; \\(n_0\\):</strong> Setting \\(-I_z\\Omega\\dot{\\Omega} = \\frac{\\mu_0}{6\\pi c^3}\\mu^2\\Omega^4\\sin^2\\chi\\):
$$ \\mathbf{\\dot{\\Omega} = -\\frac{\\mu_0}{6\\pi c^3 I_z}\\mu^2\\sin^2\\chi\\,\\Omega^3} \\implies \\mathbf{n_0 = 3} $$</li>
<li><strong>Braking index with evolving \\(\\mu(t)\\) and \\(\\chi(t)\\):</strong> Differentiating \\(\\dot{\\Omega} = -C\\mu^2\\Omega^3\\sin^2\\chi\\) by the product rule (where \\(C = \\frac{\\mu_0}{6\\pi c^3 I_z}\\)):
$$ \\ddot{\\Omega} = \\dot{\\Omega}\\left(2\\frac{\\dot{\\mu}}{\\mu} + 3\\frac{\\dot{\\Omega}}{\\Omega} + 2\\dot{\\chi}\\cot\\chi\\right) $$
Substituting into \\(n = \\frac{\\Omega\\ddot{\\Omega}}{\\dot{\\Omega}^2}\\):
$$ \\mathbf{n = 3 + \\frac{2\\Omega}{\\dot{\\Omega}}\\left(\\frac{\\dot{\\mu}}{\\mu} + \\dot{\\chi}\\cot\\chi\\right)} $$</li>
<li><strong>Exponential magnetic field decay (\\(\\mu \\propto e^{-t/\\tau_B} \\implies \\dot{\\mu}/\\mu = -1/\\tau_B\\)):</strong>
$$ \\mathbf{n = 3 + \\frac{2\\Omega}{\\dot{\\Omega}}\\left(\\dot{\\chi}\\cot\\chi - \\frac{1}{\\tau_B}\\right)} $$</li>
<li><strong>Crab Pulsar diagnostics (\\(n_{\\text{obs}} = 2.51 < n_0 = 3\\)):</strong> Since \\(\\dot{\\Omega} < 0\\) and \\(\\cot\\chi > 0\\) on \\((0, \\pi/2)\\), the prefactor \\(\\frac{2\\Omega}{\\dot{\\Omega}}\\) is <em>negative</em>. Thus lowering \\(n\\) toward \\(2.51\\) requires \\(\\frac{\\dot{\\mu}}{\\mu} + \\dot{\\chi}\\cot\\chi > 0\\):
<div class="nao-table-wrap"><table class="nao-table">
<thead><tr><th>Mechanism</th><th>Effect on \\(n\\)</th><th>Direction vs. \\(n_{\\text{obs}} = 2.51\\)</th></tr></thead>
<tbody>
<tr><td><strong>(A)</strong> Gradual increase in \\(\\chi\\) (\\(\\dot{\\chi} > 0\\))</td><td>Decreases \\(n < 3\\)</td><td><strong>Toward \\(n_{\\text{obs}}\\)</strong></td></tr>
<tr><td><strong>(B)</strong> Gradual decrease in \\(\\mu\\) (\\(\\dot{\\mu} < 0\\))</td><td>Increases \\(n > 3\\)</td><td><strong>Away from \\(n_{\\text{obs}}\\)</strong></td></tr>
<tr><td><strong>(C)</strong> Gradual accretion at constant \\(R\\) (pure \\(n=2\\))</td><td>Pulls \\(n\\) downward toward \\(2\\)</td><td><strong>Toward \\(n_{\\text{obs}}\\)</strong></td></tr>
<tr><td><strong>(D)</strong> Significant GW emission (pure \\(n=5\\))</td><td>Pulls \\(n\\) upward toward \\(5\\)</td><td><strong>Away from \\(n_{\\text{obs}}\\)</strong></td></tr>
</tbody>
</table></div></li>
</ol>`
    }
];
