// js/data/usaaao_nao_2014.js
// Complete 2014 USAAAO National Astronomy Olympiad (2013–2014 Inaugural NAO)
// 19 Problems: Section A Multiple Choice (P1–P16, 32 pts) & Section B Long Questions (P17–P19, 34 pts) — 66 points total.

export const usaaao_nao_2014 = [
    {
        uniqueId: "p1_usaaao_nao_2014",
        id: "P1",
        competition: "USAAAO",
        year: 2014,
        round: "NAO / Second Round",
        format: "mcq",
        module: "O1",
        moduleName: "Observational: Blind Map Practice",
        difficultyClass: "easy",
        icon: "star",
        difficultyText: "3.2 / 10.0",
        title: "Seasonal Constellation Visibility (Section A · Q1)",
        description: `<p><span class="nao-points-tag">[Section A · MCQ #1 · 2 points]</span> Which of the following constellations is visible during the summer (in the Northern Hemisphere)?</p>
<p>(A) Delphinus<br>
(B) Taurus<br>
(C) Monoceros<br>
(D) Eridanus</p>`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 16px;">Concept: Seasonal sky regions by Right Ascension — summer evening constellations lie near \\(\\text{RA} \\approx 16^{\\text{h}}\\text{–}22^{\\text{h}}\\), while winter constellations lie near \\(\\text{RA} \\approx 3^{\\text{h}}\\text{–}8^{\\text{h}}\\).</p>
<p>Check the Right Ascension of each constellation:</p>
<ul>
<li><strong>Delphinus</strong> lies at \\(\\text{RA} \\approx 20^{\\text{h}}\\,40^{\\text{m}}\\), \\(\\text{Dec} \\approx +14^\\circ\\), right next to Aquila and Cygnus (the Summer Triangle) — prominently visible during Northern Hemisphere summer evenings.</li>
<li><strong>Taurus</strong> (\\(\\text{RA} \\approx 4.5^{\\text{h}}\\)), <strong>Monoceros</strong> (\\(\\text{RA} \\approx 7^{\\text{h}}\\)), and <strong>Eridanus</strong> (\\(\\text{RA} \\approx 3.5^{\\text{h}}\\)) are all classic Northern Hemisphere <em>winter</em> constellations near Orion.</li>
</ul>
<p><strong>Answer: (A)</strong></p>`
    },
    {
        uniqueId: "p2_usaaao_nao_2014",
        id: "P2",
        competition: "USAAAO",
        year: 2014,
        round: "NAO / Second Round",
        format: "mcq",
        module: "O1",
        moduleName: "Observational: Blind Map Practice",
        difficultyClass: "easy",
        icon: "star",
        difficultyText: "3.0 / 10.0",
        title: "Stars of the Winter Triangle Asterism (Section A · Q2)",
        description: `<p><span class="nao-points-tag">[Section A · MCQ #2 · 2 points]</span> Which stars make up the Winter Triangle asterism?</p>
<p>(A) Regulus, Spica, Arcturus<br>
(B) Sirius, Procyon, Betelgeuse<br>
(C) Vega, Altair, Deneb<br>
(D) Alpheratz, Algenib, Markab</p>`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 16px;">Concept: Major bright-star seasonal asterisms on the celestial sphere.</p>
<ul>
<li><strong>(A)</strong> Regulus, Spica, and Arcturus form the <em>Spring Triangle</em> (with Denebola often substituted for Regulus).</li>
<li><strong>(B)</strong> <strong>Sirius</strong> (\\(\\alpha\\) Canis Majoris), <strong>Procyon</strong> (\\(\\alpha\\) Canis Minoris), and <strong>Betelgeuse</strong> (\\(\\alpha\\) Orionis) form the nearly equilateral <strong>Winter Triangle</strong>.</li>
<li><strong>(C)</strong> Vega, Altair, and Deneb form the <em>Summer Triangle</em>.</li>
<li><strong>(D)</strong> Alpheratz, Algenib, and Markab (with Scheat) form the <em>Great Square of Pegasus</em> (autumn).</li>
</ul>
<p><strong>Answer: (B)</strong></p>`
    },
    {
        uniqueId: "p3_usaaao_nao_2014",
        id: "P3",
        competition: "USAAAO",
        year: 2014,
        round: "NAO / Second Round",
        format: "mcq",
        module: "T1",
        moduleName: "Positional Astronomy and Celestial Mechanics",
        difficultyClass: "easy",
        icon: "star",
        difficultyText: "3.8 / 10.0",
        title: "Lunar Phase from Meridian Culmination Time (Section A · Q3)",
        description: `<p><span class="nao-points-tag">[Section A · MCQ #3 · 2 points]</span> The Moon is at its upper culmination at \\(8\\text{ pm}\\), mean solar time. Estimate the phase of the Moon.</p>
<p>(A) Waning Gibbous<br>
(B) Waning Crescent<br>
(C) Waxing Gibbous<br>
(D) Waxing Crescent</p>`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 16px;">Concept: Linking lunar upper meridian transit (culmination) time to solar elongation and phase.</p>
<p>At mean solar noon (\\(12\\text{ pm}\\)), the Sun culminates on the local meridian. Because the Moon culminates \\(8\\text{ hours}\\) <em>after</em> the Sun (at \\(8\\text{ pm}\\)), its right ascension exceeds the Sun's by \\(\\Delta\\alpha \\approx 8^{\\text{h}} = 120^\\circ\\) east of the Sun.</p>
<ul>
<li>New Moon culminates at \\(12\\text{ pm}\\) (\\(0^\\circ\\)).</li>
<li>First Quarter culminates at \\(6\\text{ pm}\\) (\\(90^\\circ\\) east).</li>
<li>Full Moon culminates at \\(12\\text{ am}\\) (\\(180^\\circ\\)).</li>
</ul>
<p>Since \\(8\\text{ pm}\\) falls between First Quarter (\\(6\\text{ pm}\\)) and Full Moon (\\(12\\text{ am}\\)), the Moon is in its <strong>Waxing Gibbous</strong> phase.</p>
<p><strong>Answer: (C)</strong></p>`
    },
    {
        uniqueId: "p4_usaaao_nao_2014",
        id: "P4",
        competition: "USAAAO",
        year: 2014,
        round: "NAO / Second Round",
        format: "mcq",
        module: "T7",
        moduleName: "Stellar Evolution",
        difficultyClass: "easy",
        icon: "star",
        difficultyText: "3.4 / 10.0",
        title: "Evolutionary Sequence of a Solar-Mass Star (Section A · Q4)",
        description: `<p><span class="nao-points-tag">[Section A · MCQ #4 · 2 points]</span> Arrange the following stages of the life cycle of a star of one solar mass in chronological order: Red-giant branch, Planetary nebula, White dwarf, Main sequence star, Helium Flash.</p>
<p>(A) Main sequence star, Red-giant branch, Helium Flash, Planetary nebula, White dwarf<br>
(B) Main sequence star, Helium Flash, Red-giant branch, Planetary nebula, White dwarf<br>
(C) Main sequence star, Red-giant branch, Helium Flash, White dwarf, Planetary nebula<br>
(D) Main sequence star, Helium Flash, Red-giant branch, White dwarf, Planetary nebula</p>`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 16px;">Concept: Standard post-main-sequence evolution of a low-mass (\\(1\\,M_\\odot\\)) star.</p>
<p>A \\(1\\,M_\\odot\\) star first burns core hydrogen on the <strong>Main sequence</strong>. Upon core H exhaustion, hydrogen shell burning drives expansion up the <strong>Red-giant branch</strong> (RGB) while the degenerate helium core contracts and heats. At the tip of the RGB (\\(T_c \\approx 10^8\\text{ K}\\)), core helium ignites explosively in the <strong>Helium Flash</strong>. After core He burning (horizontal branch) and AGB thermal pulses, the outer envelope is ejected as a <strong>Planetary nebula</strong>, leaving behind the bare cooling carbon–oxygen <strong>White dwarf</strong>.</p>
<p><strong>Answer: (A)</strong></p>`
    },
    {
        uniqueId: "p5_usaaao_nao_2014",
        id: "P5",
        competition: "USAAAO",
        year: 2014,
        round: "NAO / Second Round",
        format: "mcq",
        module: "T9",
        moduleName: "Planetary Systems and Formation",
        difficultyClass: "easy",
        icon: "star",
        difficultyText: "3.6 / 10.0",
        title: "Origin of Saturn's Ring System (Section A · Q5)",
        description: `<p><span class="nao-points-tag">[Section A · MCQ #5 · 2 points]</span> How are the rings of Saturn thought to be formed?</p>
<p>(A) They coalesced during the formation of the Solar System<br>
(B) They were ejected from the surface of Saturn by a massive meteor impact<br>
(C) They are the disintegrated remains of some of Saturn's moons and captured meteorites<br>
(D) They were gravitationally captured from the interstellar medium</p>`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 16px;">Concept: Tidal disruption within a planet's Roche limit and collisional shattering of icy moons/planetesimals.</p>
<p>Saturn's bright, predominantly water-ice rings lie largely inside Saturn's <strong>Roche limit</strong>, where Saturn's tidal forces prevent ring particles from coalescing into a large moon and shred any icy moon, comet, or captured body that migrates inward or is shattered by collisions. (Option (B) is impossible since Saturn is a gas giant with no solid surface; (A) contradicts the rings' high ice purity and youth.)</p>
<p><strong>Answer: (C)</strong></p>`
    },
    {
        uniqueId: "p6_usaaao_nao_2014",
        id: "P6",
        competition: "USAAAO",
        year: 2014,
        round: "NAO / Second Round",
        format: "mcq",
        module: "T3",
        moduleName: "Astronomical Instrumentation",
        difficultyClass: "easy",
        icon: "star",
        difficultyText: "3.8 / 10.0",
        title: "Advantage of the Sun–Earth L2 Orbit for JWST (Section A · Q6)",
        description: `<p><span class="nao-points-tag">[Section A · MCQ #6 · 2 points]</span> The James Webb Space Telescope is to be sent to the second Lagrange point of the Earth–Sun system. What is the significance of doing so?</p>
<p>(A) The telescope would require little expenditure of energy to maintain its orbit<br>
(B) The Earth would shield the telescope from the intense solar radiation<br>
(C) The Moon would shield the telescope from the intense solar radiation<br>
(D) It allows for ground control to communicate easily with the telescope</p>`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 16px;">Concept: Dynamics of halo orbits around the Sun–Earth \\(L_2\\) gravitational equilibrium point.</p>
<p>At the Sun–Earth \\(L_2\\) point (\\(\\sim 1.5 \\times 10^6\\text{ km}\\) beyond Earth), the combined gravitational pull of the Sun and Earth keeps a spacecraft co-rotating with Earth's 1-year orbital period, so a halo orbit around \\(L_2\\) requires <strong>very little propellant (energy) for station-keeping</strong> (and keeps the Sun, Earth, and Moon all on one side so JWST's sunshield can passively cool its IR instruments). Note that JWST intentionally avoids Earth's shadow (eliminating (B)) so its solar panels stay powered and thermal gradients stay stable.</p>
<p><strong>Answer: (A)</strong></p>`
    },
    {
        uniqueId: "p7_usaaao_nao_2014",
        id: "P7",
        competition: "USAAAO",
        year: 2014,
        round: "NAO / Second Round",
        format: "mcq",
        module: "T9",
        moduleName: "Planetary Systems and Formation",
        difficultyClass: "easy",
        icon: "star",
        difficultyText: "3.2 / 10.0",
        title: "Methods of Exoplanet Detection (Section A · Q7)",
        description: `<p><span class="nao-points-tag">[Section A · MCQ #7 · 2 points]</span> Which of the following is <em>not</em> a possible method of detecting exoplanets?</p>
<p>(A) To observe the wobbling of the parent star due to the gravitational influence of the planet<br>
(B) To observe the Doppler shift of light emitted by the parent star due to the gravitational influence of the planet<br>
(C) To observe the periodic dips in the brightness of the parent star due to planetary transits<br>
(D) All of the above are possible methods for detecting exoplanets</p>`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 16px;">Concept: Core indirect exoplanet detection techniques — astrometry, radial velocity, and transit photometry.</p>
<p>All three listed techniques are established exoplanet detection methods: (A) is <strong>astrometry</strong> (measuring transverse stellar reflex motion on the sky, e.g., Gaia), (B) is the <strong>radial velocity (Doppler) method</strong>, and (C) is the <strong>transit photometry method</strong> (e.g., Kepler/TESS).</p>
<p><strong>Answer: (D)</strong></p>`
    },
    {
        uniqueId: "p8_usaaao_nao_2014",
        id: "P8",
        competition: "USAAAO",
        year: 2014,
        round: "NAO / Second Round",
        format: "mcq",
        module: "T3",
        moduleName: "Astronomical Instrumentation",
        difficultyClass: "easy",
        icon: "star",
        difficultyText: "3.8 / 10.0",
        title: "Magnifying Power of an 8-inch f/6 Dobsonian Telescope (Section A · Q8)",
        description: `<p><span class="nao-points-tag">[Section A · MCQ #8 · 2 points]</span> An \\(8\\text{-inch}\\) Dobsonian telescope with a focal ratio of \\(f/6\\) is used with a \\(12\\text{ mm}\\) Plössl eyepiece. Calculate the magnifying power of the telescope. (\\(1\\text{ inch} = 25.4\\text{ mm}\\))</p>
<p>(A) \\(30\\times\\)<br>
(B) \\(50\\times\\)<br>
(C) \\(100\\times\\)<br>
(D) \\(200\\times\\)</p>`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 16px;">Concept: Telescope objective focal length \\(F = N D\\) and angular magnification \\(M = F/f_e\\).</p>
<p>The aperture diameter is \\(D = 8 \\times 25.4\\text{ mm} = 203.2\\text{ mm}\\). With focal ratio \\(f/6\\), the objective focal length is:</p>
<p>$$ F = 6 \\times 203.2\\text{ mm} = 1219.2\\text{ mm} $$</p>
<p>Dividing by the eyepiece focal length \\(f_e = 12\\text{ mm}\\):</p>
<p>$$ M = \\frac{F}{f_e} = \\frac{1219.2\\text{ mm}}{12\\text{ mm}} = 101.6\\times \\approx \\mathbf{100\\times} $$</p>
<p><strong>Answer: (C)</strong></p>`
    },
    {
        uniqueId: "p9_usaaao_nao_2014",
        id: "P9",
        competition: "USAAAO",
        year: 2014,
        round: "NAO / Second Round",
        format: "mcq",
        module: "T3",
        moduleName: "Astronomical Instrumentation",
        difficultyClass: "easy",
        icon: "star",
        difficultyText: "4.2 / 10.0",
        title: "Limiting Magnitude Gain of a 200 mm Telescope (Section A · Q9)",
        description: `<p><span class="nao-points-tag">[Section A · MCQ #9 · 2 points]</span> Approximately how much higher is the limiting magnitude of a telescope than that of the human eye? Assume that the telescope has an aperture of \\(200\\text{ mm}\\) and the diameter of the human iris is \\(5\\text{ mm}\\). (A magnitude difference of \\(5\\) corresponds to a \\(100\\)-fold difference in luminosity.)</p>
<p>(A) \\(6.0\\)<br>
(B) \\(7.0\\)<br>
(C) \\(8.0\\)<br>
(D) \\(9.0\\)</p>`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 16px;">Concept: Light-gathering power scales with aperture area (\\(\\propto D^2\\)) converted into magnitudes via Pogson's formula.</p>
<p>The ratio of light collected by the telescope to the dark-adapted eye is the ratio of their circular aperture areas:</p>
<p>$$ \\frac{F_{\\text{tel}}}{F_{\\text{eye}}} = \\left(\\frac{D_{\\text{tel}}}{D_{\\text{eye}}}\\right)^2 = \\left(\\frac{200\\text{ mm}}{5\\text{ mm}}\\right)^2 = 40^2 = 1600 $$</p>
<p>Converting this factor into a limiting-magnitude gain:</p>
<p>$$ \\Delta m = 2.5\\log_{10}(1600) = 5\\log_{10}(40) = 5(1.6021) = \\mathbf{8.01} \\approx \\mathbf{8.0\\text{ mag}} $$</p>
<p><strong>Answer: (C)</strong></p>`
    },
    {
        uniqueId: "p10_usaaao_nao_2014",
        id: "P10",
        competition: "USAAAO",
        year: 2014,
        round: "NAO / Second Round",
        format: "mcq",
        module: "O2",
        moduleName: "Observational: Telescope Practice",
        difficultyClass: "easy",
        icon: "star",
        difficultyText: "3.2 / 10.0",
        title: "Equatorial vs. Alt-Azimuth Telescope Mounts (Section A · Q10)",
        description: `<p><span class="nao-points-tag">[Section A · MCQ #10 · 2 points]</span> What is the advantage of an Equatorial telescope mount as compared to an Alt-az mount?</p>
<p>(A) Reduced vibrations and provides a more stable viewing platform<br>
(B) Convenience of tracking the diurnal motion of the stars<br>
(C) It can be made more compact than an Alt-az mount<br>
(D) It is less complex than the Alt-az mount</p>`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 16px;">Concept: Polar alignment of an equatorial mount aligns its Right Ascension axis with Earth's spin axis.</p>
<p>Because an equatorial mount's polar (RA) axis is aligned parallel to Earth's rotation axis, tracking any celestial object against Earth's diurnal rotation requires driving only a <strong>single axis at a constant sidereal rate</strong> (and prevents field rotation during long-exposure astrophotography). By contrast, an alt-az mount is simpler and more compact mechanically, but must slew continuously in both altitude and azimuth at varying rates while introducing field rotation.</p>
<p><strong>Answer: (B)</strong></p>`
    },
    {
        uniqueId: "p11_usaaao_nao_2014",
        id: "P11",
        competition: "USAAAO",
        year: 2014,
        round: "NAO / Second Round",
        format: "mcq",
        module: "T4",
        moduleName: "Stellar Parameters and Spectral Classification",
        difficultyClass: "easy",
        icon: "star",
        difficultyText: "4.4 / 10.0",
        title: "Combined Apparent Magnitude of Albireo (Section A · Q11)",
        description: `<p><span class="nao-points-tag">[Section A · MCQ #11 · 2 points]</span> Albireo (\\(\\beta\\) Cygni) is a double star system in the constellation Cygnus. The magnitudes of the component stars Albireo A &amp; Albireo B are given by \\(3.18\\) and \\(5.82\\) respectively. Find the combined apparent magnitude of Albireo.</p>
<p>(A) \\(2.96\\)<br>
(B) \\(3.09\\)<br>
(C) \\(3.49\\)<br>
(D) \\(4.75\\)</p>`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 16px;">Concept: Adding fluxes of unresolved double-star components on Pogson's logarithmic magnitude scale.</p>
<p>Summing the individual fluxes \\(F_{\\text{tot}} = F_A + F_B\\):</p>
<p>$$ m_{\\text{tot}} = m_A - 2.5\\log_{10}\\!\\left(1 + 10^{-0.4(m_B - m_A)}\\right) = 3.18 - 2.5\\log_{10}\\!\\left(1 + 10^{-0.4(5.82 - 3.18)}\\right) $$</p>
<p>$$ m_{\\text{tot}} = 3.18 - 2.5\\log_{10}\\!\\left(1 + 10^{-1.056}\\right) = 3.18 - 2.5\\log_{10}(1.0879) = 3.18 - 0.0915 = \\mathbf{3.09} $$</p>
<p><strong>Answer: (B)</strong></p>`
    },
    {
        uniqueId: "p12_usaaao_nao_2014",
        id: "P12",
        competition: "USAAAO",
        year: 2014,
        round: "NAO / Second Round",
        format: "mcq",
        module: "T1",
        moduleName: "Positional Astronomy and Celestial Mechanics",
        difficultyClass: "easy",
        icon: "star",
        difficultyText: "4.2 / 10.0",
        title: "Circumpolar Star Criterion from Romania (Section A · Q12)",
        description: `<p><span class="nao-points-tag">[Section A · MCQ #12 · 2 points]</span> Which of the following stars is circumpolar in Romania (\\(44^\\circ\\,25'\\text{ N},\\, 26^\\circ\\,06'\\text{ E}\\))? (Circumpolar stars are stars that never set.)</p>
<p>(A) \\(\\zeta\\) Herculis (\\(16^{\\text{h}}\\,41^{\\text{m}} / +31^\\circ\\,36'\\))<br>
(B) \\(\\beta\\) Boötis (\\(15^{\\text{h}}\\,01^{\\text{m}} / +40^\\circ\\,23'\\))<br>
(C) \\(\\theta\\) Aurigae (\\(5^{\\text{h}}\\,59^{\\text{m}} / +37^\\circ\\,12'\\))<br>
(D) \\(\\gamma\\) Draconis (\\(17^{\\text{h}}\\,56^{\\text{m}} / +51^\\circ\\,26'\\))</p>`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 16px;">Concept: Circumpolar condition \\(\\delta > 90^\\circ - \\phi\\) for a Northern Hemisphere observer.</p>
<p>In the Northern Hemisphere at latitude \\(\\phi = 44^\\circ\\,25'\\text{ N}\\), a star remains permanently above the horizon (never sets at lower culmination) if and only if its declination satisfies:</p>
<p>$$ \\delta > 90^\\circ - \\phi = 90^\\circ - 44^\\circ\\,25' = +45^\\circ\\,35' $$</p>
<p>Comparing the four choices, only <strong>\\(\\gamma\\) Draconis (Eltanin)</strong> with \\(\\delta = +51^\\circ\\,26' > +45^\\circ\\,35'\\) satisfies this criterion.</p>
<p><strong>Answer: (D)</strong></p>`
    },
    {
        uniqueId: "p13_usaaao_nao_2014",
        id: "P13",
        competition: "USAAAO",
        year: 2014,
        round: "NAO / Second Round",
        format: "mcq",
        module: "T1",
        moduleName: "Positional Astronomy and Celestial Mechanics",
        difficultyClass: "easy",
        icon: "star",
        difficultyText: "4.4 / 10.0",
        title: "Next Perihelion Return of Halley's Comet (Section A · Q13)",
        description: `<p><span class="nao-points-tag">[Section A · MCQ #13 · 2 points]</span> Halley's Comet last appeared in the night sky in \\(1986\\). The perihelion and aphelion of its orbit are given by \\(0.586\\text{ AU}\\) and \\(35.1\\text{ AU}\\) respectively. Predict when it will next return.</p>
<p>(A) \\(2036\\)<br>
(B) \\(2052\\)<br>
(C) \\(2061\\)<br>
(D) \\(2096\\)</p>`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 16px;">Concept: Semi-major axis from apsidal distances and Kepler's third law \\(P = a^{3/2}\\).</p>
<p>The semi-major axis of Halley's Comet is:</p>
<p>$$ a = \\frac{r_p + r_a}{2} = \\frac{0.586 + 35.1}{2} = 17.843\\text{ AU} $$</p>
<p>By Kepler's third law (in AU and years):</p>
<p>$$ P = a^{3/2} = (17.843)^{3/2} = 75.37\\text{ yr} $$</p>
<p>Adding \\(75.4\\text{ yr}\\) to its \\(1986\\) perihelion passage predicts its next return in \\(1986 + 75.4 \\approx \\mathbf{2061}\\).</p>
<p><strong>Answer: (C)</strong></p>`
    },
    {
        uniqueId: "p14_usaaao_nao_2014",
        id: "P14",
        competition: "USAAAO",
        year: 2014,
        round: "NAO / Second Round",
        format: "mcq",
        module: "T1",
        moduleName: "Positional Astronomy and Celestial Mechanics",
        difficultyClass: "easy",
        icon: "star",
        difficultyText: "4.4 / 10.0",
        title: "Maximum Heliocentric Speed of a Parabolic Meteor at 1 AU (Section A · Q14)",
        description: `<p><span class="nao-points-tag">[Section A · MCQ #14 · 2 points]</span> What would be the maximum speed of a meteor on a parabolic orbit around the Sun, whose point of closest approach is \\(1\\text{ AU}\\)?</p>
<p>(A) \\(42.1\\text{ km/s}\\)<br>
(B) \\(58.4\\text{ km/s}\\)<br>
(C) \\(77.1\\text{ km/s}\\)<br>
(D) \\(92.8\\text{ km/s}\\)</p>`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 16px;">Concept: A parabolic orbit has zero total orbital energy (\\(E = 0\\)), so its speed equals the local escape velocity \\(v_{\\text{esc}} = \\sqrt{2GM_\\odot/r}\\).</p>
<p>The meteor reaches its maximum heliocentric speed at perihelion (\\(r_p = 1\\text{ AU} = 1.4960 \\times 10^{11}\\text{ m}\\)), where the parabolic (escape) speed is \\(\\sqrt{2}\\) times Earth's circular orbital speed:</p>
<p>$$ v_{\\max} = \\sqrt{\\frac{2 G M_\\odot}{r_p}} = \\sqrt{\\frac{2(6.6743 \\times 10^{-11})(1.9885 \\times 10^{30})}{1.4960 \\times 10^{11}}} = \\mathbf{42.1\\text{ km/s}} $$</p>
<p><strong>Answer: (A)</strong></p>`
    },
    {
        uniqueId: "p15_usaaao_nao_2014",
        id: "P15",
        competition: "USAAAO",
        year: 2014,
        round: "NAO / Second Round",
        format: "mcq",
        module: "T5",
        moduleName: "Stellar Structure and Atmospheres",
        difficultyClass: "medium",
        icon: "fire",
        difficultyText: "5.0 / 10.0",
        title: "Nuclear Fusion Lifespan of the Sun (Section A · Q15)",
        description: `<p><span class="nao-points-tag">[Section A · MCQ #15 · 2 points]</span> Estimate the lifespan of the Sun. (Mass of H: \\(1.00794\\text{ u}\\); Mass of He: \\(4.002602\\text{ u}\\))</p>
<p>(A) \\(8.5\\text{ Billion Years}\\)<br>
(B) \\(9.6\\text{ Billion Years}\\)<br>
(C) \\(10.2\\text{ Billion Years}\\)<br>
(D) \\(10.7\\text{ Billion Years}\\)</p>`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 16px;">Concept: Fractional mass defect of \\(4\\,{}^1\\text{H} \\to {}^4\\text{He}\\) fusion applied to the inner \\(10\\%\\) core mass of the Sun.</p>
<p>When four hydrogen atoms fuse into one helium-4 atom, the fractional mass converted into energy is:</p>
<p>$$ \\epsilon = \\frac{4 m_{\\text{H}} - m_{\\text{He}}}{4 m_{\\text{H}}} = \\frac{4(1.00794) - 4.002602}{4(1.00794)} = \\frac{0.029158}{4.03176} = 0.007232 $$</p>
<p>Assuming the inner \\(f = 10\\%\\) of the Sun's mass (\\(M_\\odot = 1.9885 \\times 10^{30}\\text{ kg}\\)) reaches temperatures high enough for hydrogen fusion at constant luminosity \\(L_\\odot = 3.828 \\times 10^{26}\\text{ W}\\):</p>
<p>$$ t_\\odot = \\frac{f\\,\\epsilon\\,M_\\odot c^2}{L_\\odot} = \\frac{(0.10)(0.007232)(1.9885 \\times 10^{30})(2.9979 \\times 10^8)^2}{3.828 \\times 10^{26}} = 3.377 \\times 10^{17}\\text{ s} = \\mathbf{10.7\\text{ Billion Years}} $$</p>
<p><strong>Answer: (D)</strong></p>`
    },
    {
        uniqueId: "p16_usaaao_nao_2014",
        id: "P16",
        competition: "USAAAO",
        year: 2014,
        round: "NAO / Second Round",
        format: "mcq",
        module: "T1",
        moduleName: "Positional Astronomy and Celestial Mechanics",
        difficultyClass: "medium",
        icon: "fire",
        difficultyText: "5.2 / 10.0",
        title: "Shortest Daylight Duration in Romania (Section A · Q16)",
        description: `<p><span class="nao-points-tag">[Section A · MCQ #16 · 2 points]</span> Calculate the length of the shortest day that can be experienced in Romania (\\(44^\\circ\\,25'\\text{ N},\\, 26^\\circ\\,06'\\text{ E}\\)). (Earth's axial tilt is \\(23.4^\\circ\\).)</p>
<p>(A) \\(8^{\\text{h}}\\,12^{\\text{m}}\\)<br>
(B) \\(8^{\\text{h}}\\,39^{\\text{m}}\\)<br>
(C) \\(9^{\\text{h}}\\,04^{\\text{m}}\\)<br>
(D) \\(9^{\\text{h}}\\,25^{\\text{m}}\\)</p>`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 16px;">Concept: Semi-diurnal hour angle at the winter solstice (\\(\\delta_\\odot = -23.4^\\circ\\)), \\(\\cos H_0 = -\\tan\\phi\\tan\\delta_\\odot\\).</p>
<p>In the Northern Hemisphere, the shortest day occurs at the December solstice when the Sun reaches its minimum declination \\(\\delta_\\odot = -23.4^\\circ\\). For latitude \\(\\phi = 44^\\circ\\,25' = 44.4167^\\circ\\):</p>
<p>$$ \\cos H_0 = -\\tan\\phi\\tan\\delta_\\odot = -\\tan(44.4167^\\circ)\\tan(-23.4^\\circ) = +(0.97984)(0.43274) = 0.42402 $$</p>
<p>Solving for the semi-diurnal hour angle \\(H_0\\) and doubling to obtain the full daylight duration:</p>
<p>$$ H_0 = \\arccos(0.42402) = 64.912^\\circ = 4.3275\\text{ hours} $$</p>
<p>$$ T_{\\text{day}} = 2 H_0 = 8.655\\text{ hours} = \\mathbf{8^{\\text{h}}\\,39^{\\text{m}}} $$</p>
<p><strong>Answer: (B)</strong></p>`
    },
    {
        uniqueId: "p17_usaaao_nao_2014",
        id: "P17",
        competition: "USAAAO",
        year: 2014,
        round: "NAO / Second Round",
        format: "free-response",
        module: "T1",
        moduleName: "Positional Astronomy and Celestial Mechanics",
        difficultyClass: "medium",
        icon: "fire",
        difficultyText: "6.8 / 10.0",
        title: "Hohmann Transfer to Mars: Flight Time & Launch Elongation Angle (Section B · Long Q1)",
        description: `<p><span class="nao-points-tag">[Section B · Long Q1 · 12 points]</span> One way to send a spacecraft to Mars would be to employ an elliptical orbit with Earth at its perihelion and Mars at its aphelion. You may assume that Mars revolves around the Sun in a circular orbit of radius \\(1.52\\text{ AU}\\).</p>
<p class="nao-subpart"><strong>(a) [4 pt]</strong> How long does it take for the spacecraft to reach Mars?</p>
<p class="nao-subpart"><strong>(b) [8 pt]</strong> Assuming that the spacecraft is launched in the prograde direction, what elongation angle of Mars should it be launched at to ensure that the spaceship reaches its destination? <em>(A prograde direction is in the same direction as that of the orbits of the planets. The elongation angle of Mars is the angle between the Sun and Mars as seen from the Earth.)</em></p>`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 16px;">Concept: Kepler's third law for a Hohmann transfer half-orbit, phase-angle synchronization with Mars' circular motion, and the planar law of cosines to convert heliocentric phase angle into Earth-centered elongation.</p>
<p><strong>Part (a): Transfer Flight Time to Mars</strong></p>
<p>With perihelion at Earth (\\(r_e = 1.00\\text{ AU}\\)) and aphelion at Mars (\\(r_m = 1.52\\text{ AU}\\)), the semi-major axis of the Hohmann transfer ellipse is:</p>
<p>$$ a = \\frac{r_e + r_m}{2} = \\frac{1.00 + 1.52}{2} = 1.26\\text{ AU} $$</p>
<p>By Kepler's third law, the full orbital period of the transfer ellipse is \\(T = a^{3/2} = (1.26)^{3/2} = 1.4143\\text{ yr}\\). Since the spacecraft travels from perihelion to aphelion (exactly half an orbit), the transit time is:</p>
<p>$$ t_{\\text{flight}} = \\frac{1}{2}T = \\mathbf{0.707\\text{ years}} \\quad (\\approx \\mathbf{258\\text{ days}}) $$</p>
<p><strong>Part (b): Launch Elongation Angle of Mars</strong></p>
<div style="text-align: center; margin: 16px 0;">
<svg viewBox="0 0 460 280" width="100%" style="max-width: 440px; background: #101115; border: 1px solid rgba(255,255,255,0.12); border-radius: 10px;" xmlns="http://www.w3.org/2000/svg">
  <circle cx="220" cy="145" r="70" fill="none" stroke="#35E6FF" stroke-width="1.3" stroke-dasharray="4,4"/>
  <circle cx="220" cy="145" r="106" fill="none" stroke="#FFC1CC" stroke-width="1.5"/>
  <ellipse cx="220" cy="163" rx="86" ry="88" fill="none" stroke="#B39CD0" stroke-width="2" stroke-dasharray="6,3"/>
  <circle cx="220" cy="145" r="7" fill="#FFCF5C"/>
  <text x="232" y="150" fill="#FFCF5C" font-family="sans-serif" font-size="12">Sun</text>
  <circle cx="220" cy="75" r="5" fill="#35E6FF"/>
  <text x="228" y="69" fill="#35E6FF" font-family="sans-serif" font-size="12" font-weight="bold">E (Launch)</text>
  <circle cx="146" cy="69" r="5" fill="#FFC1CC"/>
  <text x="72" y="64" fill="#FFC1CC" font-family="sans-serif" font-size="12" font-weight="bold">M (Launch)</text>
  <circle cx="220" cy="251" r="5" fill="#FFC1CC"/>
  <text x="230" y="256" fill="#FFC1CC" font-family="sans-serif" font-size="12">M' (Arrival)</text>
  <line x1="220" y1="145" x2="220" y2="75" stroke="#35E6FF" stroke-width="1.6"/>
  <line x1="220" y1="145" x2="146" y2="69" stroke="#FFC1CC" stroke-width="1.6"/>
  <line x1="220" y1="75" x2="146" y2="69" stroke="#e2e8f0" stroke-width="1.6" stroke-dasharray="3,2"/>
  <line x1="220" y1="145" x2="220" y2="251" stroke="rgba(255,255,255,0.25)" stroke-width="1" stroke-dasharray="3,3"/>
  <text x="224" y="114" fill="#35E6FF" font-family="sans-serif" font-size="11">r_e = 1 AU</text>
  <text x="148" y="120" fill="#FFC1CC" font-family="sans-serif" font-size="11">r_m = 1.52 AU</text>
  <text x="172" y="63" fill="#e2e8f0" font-family="sans-serif" font-size="11">ME</text>
  <text x="195" y="106" fill="#FFCF5C" font-family="sans-serif" font-size="11">44.2°</text>
  <text x="194" y="88" fill="#B39CD0" font-family="sans-serif" font-size="12" font-weight="bold">φ</text>
  <text x="192" y="190" fill="#94a3b8" font-family="sans-serif" font-size="11">θ = 135.8°</text>
</svg>
</div>
<p>First find Mars' orbital period by Kepler's third law:</p>
<p>$$ T_{\\text{Mars}} = (1.52)^{3/2} = 1.8740\\text{ yr} $$</p>
<p>While the spacecraft travels \\(180^\\circ\\) around the Sun from launch point \\(E\\) to arrival point \\(M'\\) over \\(t_{\\text{flight}} = 0.7072\\text{ yr}\\), Mars moves prograde through heliocentric angle:</p>
<p>$$ \\theta = \\frac{t_{\\text{flight}}}{T_{\\text{Mars}}} \\times 360^\\circ = \\frac{0.7072}{1.8740} \\times 360^\\circ = 135.85^\\circ \\quad (\\approx 136^\\circ) $$</p>
<p>Therefore, at launch, Mars must be <em>ahead</em> of Earth by heliocentric lead angle \\(\\alpha = 180^\\circ - \\theta = 44.15^\\circ\\). Applying the law of cosines to the Sun–Earth–Mars triangle at launch to find the Earth–Mars distance \\(ME\\):</p>
<p>$$ ME = \\sqrt{r_e^2 + r_m^2 - 2 r_e r_m \\cos(44.15^\\circ)} = \\sqrt{1.00^2 + 1.52^2 - 2(1.00)(1.52)(0.7175)} = \\sqrt{1.1292} = 1.063\\text{ AU} $$</p>
<p>Now apply the law of cosines at Earth (\\(E\\)) to solve for the elongation angle \\(\\varphi = \\angle\\text{Sun–Earth–Mars}\\):</p>
<p>$$ r_m^2 = r_e^2 + ME^2 - 2 r_e (ME)\\cos\\varphi \\implies \\cos\\varphi = \\frac{1.00^2 + 1.0626^2 - 1.52^2}{2(1.00)(1.0626)} = \\frac{-0.1812}{2.1252} = -0.08527 $$</p>
<p>$$ \\varphi = \\arccos(-0.08527) = \\mathbf{94.9^\\circ} \\quad (\\approx \\mathbf{95^\\circ}\\text{ eastern elongation, i.e., ahead of Earth in orbit}) $$</p>`
    },
    {
        uniqueId: "p18_usaaao_nao_2014",
        id: "P18",
        competition: "USAAAO",
        year: 2014,
        round: "NAO / Second Round",
        format: "free-response",
        module: "T1",
        moduleName: "Positional Astronomy and Celestial Mechanics",
        difficultyClass: "medium",
        icon: "fire",
        difficultyText: "6.6 / 10.0",
        title: "Circumpolar Stars: Horizon Condition & Maximum Azimuth (Section B · Long Q2)",
        description: `<p><span class="nao-points-tag">[Section B · Long Q2 · 12 points]</span> Circumpolar stars are stars that never set below the horizon. Consider such a star with declination \\(\\delta\\), as seen by a northern observer at latitude \\(\\phi\\).</p>
<p class="nao-subpart"><strong>(a) [3 pt]</strong> Draw a figure that illustrates the motion of such a star in the sky. Label all relevant angles.</p>
<p class="nao-subpart"><strong>(b) [3 pt]</strong> Find the condition \\(\\delta\\) and \\(\\phi\\) must fulfill for the star to be circumpolar.</p>
<p class="nao-subpart"><strong>(c) [6 pt]</strong> Write an expression (in terms of \\(\\delta\\) and \\(\\phi\\)) for the maximum azimuth of a circumpolar star that cannot reach \\(180^\\circ\\). <em>(The azimuth of a star is its angle from North.)</em></p>`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 16px;">Concept: Diurnal circle geometry around the North Celestial Pole (NCP), lower culmination above the northern horizon, and tangency of a vertical circle to the diurnal circle (greatest elongation).</p>
<p><strong>Part (a): Celestial Sphere Diagram of a Circumpolar Star</strong></p>
<div style="text-align: center; margin: 16px 0;">
<svg viewBox="0 0 560 290" width="100%" style="max-width: 540px; background: #101115; border: 1px solid rgba(255,255,255,0.12); border-radius: 10px;" xmlns="http://www.w3.org/2000/svg">
  <circle cx="155" cy="148" r="105" fill="none" stroke="#64748b" stroke-width="1.4"/>
  <ellipse cx="155" cy="148" rx="105" ry="26" fill="none" stroke="#94a3b8" stroke-width="1.3" stroke-dasharray="4,3"/>
  <circle cx="155" cy="43" r="4" fill="#FFCF5C"/>
  <text x="140" y="32" fill="#FFCF5C" font-family="sans-serif" font-size="12" font-weight="bold">Z (Zenith)</text>
  <circle cx="222" cy="67" r="4" fill="#35E6FF"/>
  <text x="230" y="64" fill="#35E6FF" font-family="sans-serif" font-size="12" font-weight="bold">NCP</text>
  <ellipse cx="212" cy="80" rx="22" ry="34" transform="rotate(-48 212 80)" fill="rgba(179,156,208,0.14)" stroke="#B39CD0" stroke-width="2"/>
  <text x="256" y="152" fill="#e2e8f0" font-family="sans-serif" font-size="12" font-weight="bold">N</text>
  <text x="36" y="152" fill="#e2e8f0" font-family="sans-serif" font-size="12" font-weight="bold">S</text>
  <text x="150" y="186" fill="#e2e8f0" font-family="sans-serif" font-size="11">E</text>
  <text x="150" y="116" fill="#94a3b8" font-family="sans-serif" font-size="11">W</text>
  <text x="172" y="47" fill="#35E6FF" font-family="sans-serif" font-size="11">90°−φ</text>
  <text x="232" y="96" fill="#B39CD0" font-family="sans-serif" font-size="11">90°−δ</text>
  <text x="242" y="122" fill="#94a3b8" font-family="sans-serif" font-size="11">φ</text>
  <text x="34" y="274" fill="#cbd5e1" font-family="sans-serif" font-size="11">(a) Diurnal circle (CCW around NCP, never sets)</text>

  <line x1="295" y1="20" x2="295" y2="275" stroke="rgba(255,255,255,0.1)" stroke-width="1"/>

  <text x="315" y="30" fill="#FFCF5C" font-family="sans-serif" font-size="12" font-weight="bold">(c) Right Spherical Triangle △ZNP</text>
  <path d="M 390 60 Q 435 72 478 105" fill="none" stroke="#35E6FF" stroke-width="2"/>
  <path d="M 390 60 Q 382 125 398 182" fill="none" stroke="#FFCF5C" stroke-width="2"/>
  <path d="M 478 105 Q 445 152 398 182" fill="none" stroke="#B39CD0" stroke-width="2"/>
  <circle cx="390" cy="60" r="4" fill="#FFCF5C"/>
  <circle cx="478" cy="105" r="4" fill="#35E6FF"/>
  <circle cx="398" cy="182" r="4" fill="#FFC1CC"/>
  <rect x="396" y="169" width="11" height="11" transform="rotate(-14 396 169)" fill="none" stroke="#FFC1CC" stroke-width="1.5"/>
  <text x="374" y="54" fill="#FFCF5C" font-family="sans-serif" font-size="12" font-weight="bold">Z</text>
  <text x="485" y="108" fill="#35E6FF" font-family="sans-serif" font-size="12" font-weight="bold">N (NCP)</text>
  <text x="378" y="200" fill="#FFC1CC" font-family="sans-serif" font-size="12" font-weight="bold">P (Star at max A)</text>
  <text x="430" y="70" fill="#35E6FF" font-family="sans-serif" font-size="11">90° − φ</text>
  <text x="444" y="156" fill="#B39CD0" font-family="sans-serif" font-size="11">90° − δ</text>
  <text x="396" y="102" fill="#FFCF5C" font-family="sans-serif" font-size="12" font-weight="bold">A_max</text>
  <text x="315" y="242" fill="#cbd5e1" font-family="sans-serif" font-size="11">Vertical circle ZP tangent to diurnal circle</text>
  <text x="315" y="258" fill="#cbd5e1" font-family="sans-serif" font-size="11">at P ⇒ ∠ZPN = 90° (when δ &gt; φ)</text>
</svg>
</div>
<p>The star traces a small circle (diurnal circle) of angular radius \\(90^\\circ - \\delta\\) counter-clockwise around the North Celestial Pole (NCP), which sits at altitude \\(\\phi\\) directly above the North horizon (and at angular distance \\(90^\\circ - \\phi\\) from the Zenith \\(Z\\)).</p>
<p><strong>Part (b): Condition for a Star to Be Circumpolar</strong></p>
<p>The star reaches its lowest altitude above the northern horizon at lower culmination, where its altitude is \\(h_{\\min} = \\phi - (90^\\circ - \\delta)\\) (equivalently, the sum of polar distance and zenith-to-pole arc must be less than \\(90^\\circ\\): \\((90^\\circ - \\phi) + (90^\\circ - \\delta) < 90^\\circ\\)). Requiring \\(h_{\\min} > 0^\\circ\\) gives:</p>
<p>$$ \\mathbf{\\phi + \\delta > 90^\\circ} \\qquad (\\text{equivalently, } \\delta > 90^\\circ - \\phi) $$</p>
<p><strong>Part (c): Maximum Azimuth \\(A_{\\max}\\) of a Circumpolar Star That Cannot Reach \\(180^\\circ\\)</strong></p>
<p>If \\(\\delta < \\phi\\), the star passes south of the zenith at upper culmination and reaches azimuth \\(180^\\circ\\) (due South). For the star's azimuth from North never to reach \\(180^\\circ\\), its diurnal circle must lie entirely north of the zenith, which requires \\(90^\\circ - \\delta < 90^\\circ - \\phi\\), i.e., \\(\\mathbf{\\delta > \\phi}\\).</p>
<p>When \\(\\delta > \\phi\\), the star achieves its maximum angular deviation \\(A_{\\max}\\) from North (greatest eastern/western elongation) at the point \\(P\\) where the vertical great circle \\(ZP\\) from the zenith is <strong>tangent</strong> to the star's diurnal circle around the NCP (\\(N\\)). Because a circle's radius \\(NP\\) is perpendicular to its tangent \\(ZP\\) at the point of tangency, spherical triangle \\(\\triangle ZPN\\) has a right angle at \\(P\\): \\(\\angle ZPN = 90^\\circ\\).</p>
<p>Applying the spherical law of sines to \\(\\triangle ZPN\\), with side \\(NP = 90^\\circ - \\delta\\) opposite angle \\(\\angle NZP = A_{\\max}\\), and side \\(ZN = 90^\\circ - \\phi\\) opposite \\(\\angle ZPN = 90^\\circ\\):</p>
<p>$$ \\frac{\\sin A_{\\max}}{\\sin(90^\\circ - \\delta)} = \\frac{\\sin 90^\\circ}{\\sin(90^\\circ - \\phi)} \\implies \\sin A_{\\max} = \\frac{\\cos\\delta}{\\cos\\phi} $$</p>
<p>Therefore, the maximum azimuth angle measured from North is:</p>
<p>$$ \\mathbf{A_{\\max} = \\arcsin\\!\\left(\\frac{\\cos\\delta}{\\cos\\phi}\\right)} $$</p>`
    },
    {
        uniqueId: "p19_usaaao_nao_2014",
        id: "P19",
        competition: "USAAAO",
        year: 2014,
        round: "NAO / Second Round",
        format: "free-response",
        module: "T12",
        moduleName: "Cosmology and the Structure of the Universe",
        difficultyClass: "medium",
        icon: "fire",
        difficultyText: "6.0 / 10.0",
        title: "Newtonian Derivation of Critical Density & Evidence for Dark Matter (Section B · Long Q3)",
        description: `<p><span class="nao-points-tag">[Section B · Long Q3 · 10 points]</span> The critical density of the Universe is the density at which the gravitational attraction of matter within the universe is balanced with its expansion in such a way that neither will ultimately prevail. If the density of the universe were lower than this critical density, expansion will continue indefinitely. On the other hand, if the density of the universe were any higher, it would re-collapse upon itself.</p>
<p class="nao-subpart"><strong>(a) [6 pt]</strong> The critical density of the universe is given by:</p>
<p>$$ \\rho_c = \\frac{3 H_0^2}{8\\pi G} $$</p>
<p>It is possible to arrive at this result through classical means. By modeling the universe as having infinite extent and uniform density, expanding linearly with velocity \\(v = H_0 x\\), derive the above expression.</p>
<p class="nao-subpart"><strong>(b) [4 pt]</strong> The density of ordinary (baryonic) matter in the universe is determined to be about \\(3.8 \\times 10^{-28}\\text{ kg m}^{-3}\\). Hence, provide a justification for the existence of dark matter. <em>(Latest estimates of the Hubble constant suggest a value of \\(2.20 \\times 10^{-18}\\text{ s}^{-1}\\).)</em></p>`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 16px;">Concept: Newtonian shell theorem applied to a uniformly expanding cosmic sphere (zero total mechanical energy for critical expansion) and comparing \\(\\rho_b\\) against \\(\\rho_c\\).</p>
<p><strong>Part (a): Classical Derivation of \\(\\rho_c\\)</strong></p>
<p>Consider a test galaxy of mass \\(m\\) located on the surface of a comoving sphere of radius \\(x\\) centered on an arbitrary observer in a homogeneous, isotropic universe of uniform density \\(\\rho\\). By Newton's shell theorem (and Birkhoff's theorem in GR), all spherically symmetric shells outside radius \\(x\\) exert zero net gravitational force on \\(m\\), while the interior sphere of mass \\(M(\\lt x) = \\frac{4}{3}\\pi x^3 \\rho\\) acts as a point mass at the center.</p>
<p>With Hubble recession velocity \\(v = H_0 x\\), the kinetic and gravitational potential energies of the test particle are:</p>
<p>$$ E_k = \\frac{1}{2} m v^2 = \\frac{1}{2} m H_0^2 x^2, \\qquad E_p = -\\frac{G M(\\lt x) m}{x} = -\\frac{G m}{x}\\left(\\frac{4}{3}\\pi x^3 \\rho\\right) = -\\frac{4\\pi}{3} G \\rho m x^2 $$</p>
<p>At the critical density \\(\\rho = \\rho_c\\), the test mass is marginally bound (just barely reaching \\(v \\to 0\\) as \\(x \\to \\infty\\)), meaning its total mechanical energy vanishes: \\(E_{\\text{tot}} = E_k + E_p = 0\\):</p>
<p>$$ \\frac{1}{2} m H_0^2 x^2 - \\frac{4\\pi}{3} G \\rho_c m x^2 = 0 $$</p>
<p>Canceling \\(m x^2\\) (showing the result is independent of scale \\(x\\)) and solving for \\(\\rho_c\\) yields:</p>
<p>$$ \\mathbf{\\rho_c = \\frac{3 H_0^2}{8\\pi G}} $$</p>
<p><strong>Part (b): Numerical Critical Density &amp; Justification for Dark Matter</strong></p>
<p>Substituting \\(H_0 = 2.20 \\times 10^{-18}\\text{ s}^{-1}\\) and \\(G = 6.6743 \\times 10^{-11}\\text{ m}^3\\text{ kg}^{-1}\\text{ s}^{-2}\\):</p>
<p>$$ \\rho_c = \\frac{3(2.20 \\times 10^{-18}\\text{ s}^{-1})^2}{8\\pi(6.6743 \\times 10^{-11}\\text{ m}^3\\text{ kg}^{-1}\\text{ s}^{-2})} = \\mathbf{8.66 \\times 10^{-27}\\text{ kg m}^{-3}} $$</p>
<p>Comparing with the observed baryonic matter density \\(\\rho_b = 3.8 \\times 10^{-28}\\text{ kg m}^{-3}\\):</p>
<p>$$ \\Omega_b = \\frac{\\rho_b}{\\rho_c} = \\frac{3.8 \\times 10^{-28}}{8.66 \\times 10^{-27}} \\approx \\mathbf{0.044} \\quad (\\mathbf{4.4\\%}) $$</p>
<p>Precision Cosmic Microwave Background (CMB) curvature measurements and cosmic inflation theory both establish that the universe is spatially flat, meaning its total density must equal \\(\\rho_c\\) (\\(\\Omega_{\\text{tot}} \\approx 1\\)). Because ordinary baryonic matter accounts for only \\(\\sim 4.4\\%\\) of \\(\\rho_c\\) (\\(\\rho_b \\ll \\rho_c\\)), the vast majority of the universe's energy budget must consist of non-baryonic unseen components — specifically <strong>dark matter</strong> (\\(\\sim 27\\%\\), also independently required by galaxy rotation curves, cluster dynamics, and structure formation) and <strong>dark energy</strong> (\\(\\sim 69\\%\\), driving cosmic acceleration).</p>`
    }
];
