// js/data/usaaao_2020.js
export const usaaao_2020 = [
    {
        uniqueId: "q1_usaaao_2020",
        id: "Q1",
        competition: "USAAAO",
        year: 2020,
        round: "First Round",
        module: "T2",
        moduleName: "Radiation Physics and Relativity Fundamentals",
        difficultyClass: "easy",
        icon: "bolt",
        difficultyText: "1.1 / 10.0",
        title: "Blackbody Peak Wavelength of a Human Body",
        description: `The spectrum of a blackbody peaks at a wavelength inversely proportional to its temperature. This is known as Wien's law and is used to estimate stellar temperatures. The sun can be approximated as a blackbody with its peak wavelength in the visible portion of the spectrum and a surface temperature of 6000 K. Given this data, estimate the peak wavelength of a human being, assuming it to be a black body.<br><br>
(a) 10 nm <br>
(b) 10 \\(\\mu\\text{m}\\) <br>
(c) 10 mm <br>
(d) 10 m`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 20px;">Concept: Wien's Displacement Law \\(\\lambda_{\\max} = b / T\\) applied to human body temperature (\\(T \\approx 310\\text{ K}\\)).</p>
<img src="assets/img/figures/usaaao_fr/q1_usaaao_2020_sol.svg" alt="USAAAO 2020 Q1 Solution — Blackbody Peak Wavelength of a Human Body" class="user-diagram" onclick="window.openImageModal(this)">
<p><strong>Solution:</strong></p>
<p>A human body has a surface/core temperature of \\(T_{\\text{human}} \\approx 305\\text{--}310\\text{ K}\\) (roughly \\(20\\times\\) cooler than the \\(6000\\text{ K}\\) Sun). Using Wien's Law directly with \\(b = 2.898 \\times 10^{-3}\\text{ m}\\cdot\\text{K}\\):</p>
<p>$$ \\lambda_{\\max} = \\frac{2.898 \\times 10^{-3}\\text{ m}\\cdot\\text{K}}{310\\text{ K}} = 9.35 \\times 10^{-6}\\text{ m} \\approx 10\\,\\mu\\text{m} $$</p>
<p>(Equivalently, scaling from the Sun's \\(\\sim 500\\text{ nm}\\) peak by \\(6000/300 = 20\\) gives \\(20 \\times 0.5\\,\\mu\\text{m} = 10\\,\\mu\\text{m}\\) in the mid-infrared.)</p>
<p><strong>Answer: (b)</strong></p>`
    },
    {
        uniqueId: "q2_3_usaaao_2020",
        id: "Q2-3",
        competition: "USAAAO",
        year: 2020,
        round: "First Round",
        module: "T9",
        moduleName: "Planetary Systems and Formation",
        difficultyClass: "easy",
        icon: "bolt",
        difficultyText: "1.8 / 10.0",
        title: "Solar Reflex Velocity from Jupiter & H-Alpha Doppler Shift",
        description: `Doppler Spectroscopy is a technique used to detect exoplanets. The presence of a large planet causes the star to have a finite velocity around the common center of mass which leads to periodic Doppler shifts in the star's spectral lines.<br><br>
<strong>2.</strong> Calculate the speed of the sun around the center of mass due to the presence of Jupiter. (Use \\(M_\\odot = 1.989 \\times 10^{30}\\text{ kg}\\), \\(M_J = 1.9 \\times 10^{27}\\text{ kg}\\), \\(a_J = 5.2\\text{ AU}\\).)<br>
(a) 6 m/s &nbsp; (b) 12 m/s &nbsp; (c) 600 m/s &nbsp; (d) 1200 m/s<br><br>
<strong>3.</strong> \\(\\text{H}\\alpha\\) is a prominent absorption line in the sun's spectrum with \\(\\lambda = 656.281\\text{ nm}\\). For an observer on \\(\\alpha\\)-Centauri, assuming the Jupiter–Sun orbital plane is in the line of sight, calculate the magnitude of the periodic shift in wavelength (nm) for the \\(\\text{H}\\alpha\\) line.<br>
(a) \\(2.7 \\times 10^{-5}\\text{ nm}\\) &nbsp; (b) \\(2.7 \\times 10^{-4}\\text{ nm}\\) &nbsp; (c) \\(2.7 \\times 10^{-3}\\text{ nm}\\) &nbsp; (d) \\(2.7 \\times 10^{-2}\\text{ nm}\\)`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 20px;">Concept: Barycentric momentum conservation in the Sun–Jupiter system and non-relativistic optical Doppler wavelength shift.</p>
<img src="assets/img/figures/usaaao_fr/q2_3_usaaao_2020_sol.svg" alt="USAAAO 2020 Q2–3 Solution — Solar Reflex Speed from Jupiter & H-α Shift" class="user-diagram" onclick="window.openImageModal(this)">
<p><strong>Solution:</strong></p>
<p><strong>Part 2 (Speed of the Sun Around the Barycenter):</strong></p>
<p>Jupiter's circular orbital speed at \\(a_J = 5.2\\text{ AU} = 7.779 \\times 10^{11}\\text{ m}\\) is:</p>
<p>$$ v_J = \\sqrt{\\frac{G M_\\odot}{a_J}} = \\sqrt{\\frac{(6.6743 \\times 10^{-11})(1.9885 \\times 10^{30})}{7.779 \\times 10^{11}}} = 13{,}062\\text{ m/s} $$</p>
<p>By center-of-mass momentum conservation \\(M_\\odot v_\\odot = M_J v_J\\):</p>
<p>$$ v_\\odot = v_J \\frac{M_J}{M_\\odot} = (13{,}062\\text{ m/s})\\frac{1.9 \\times 10^{27}}{1.9885 \\times 10^{30}} \\approx 12.48\\text{ m/s} \\approx 12\\text{ m/s} $$</p>
<p><strong>Part 3 (\\(\\text{H}\\alpha\\) Doppler Shift Amplitude):</strong></p>
<p>With the orbital plane edge-on to \\(\\alpha\\) Centauri (\\(\\sin i = 1\\)), the semi-amplitude of the periodic wavelength shift is:</p>
<p>$$ \\Delta\\lambda = \\lambda_0 \\frac{v_\\odot}{c} = (656.281\\text{ nm})\\frac{12.48\\text{ m/s}}{2.9979 \\times 10^8\\text{ m/s}} \\approx 2.73 \\times 10^{-5}\\text{ nm} \\approx 2.7 \\times 10^{-5}\\text{ nm} $$</p>
<p><strong>Answers:</strong><br>2. <strong>(b)</strong><br>3. <strong>(a)</strong></p>`
    },
    {
        uniqueId: "q4_usaaao_2020",
        id: "Q4",
        competition: "USAAAO",
        year: 2020,
        round: "First Round",
        module: "T7",
        moduleName: "Stellar Evolution",
        difficultyClass: "theory",
        icon: "brain",
        difficultyText: "THEORY",
        title: "Why Core Helium Burning Lasts Far Shorter Than Hydrogen Burning",
        description: `Why does helium burn much faster than hydrogen in a star?<br><br>
(a) The star enters a different stellar evolution phase before the helium is all used up <br>
(b) The temperature of the star is higher during the phase of helium burning <br>
(c) The fraction of helium is much less than the fraction of hydrogen during early evolutionary phases of a star <br>
(d) The energy released for each helium burning reaction is much smaller than for hydrogen <br>
(e) None of the above`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 20px;">Concept: Specific nuclear energy yield per unit mass of triple-alpha helium fusion vs. hydrogen fusion.</p>
<p><strong>Solution:</strong></p>
<p>Fusing 4 protons into one \\(^4\\text{He}\\) nucleus releases \\(26.73\\text{ MeV}\\) (\\(\\approx 6.7\\text{ MeV/nucleon}\\), converting \\(0.7\\%\\) of mass to energy). By contrast, fusing 3 \\(^4\\text{He}\\) nuclei into one \\(^{12}\\text{C}\\) nucleus via the triple-alpha process releases only \\(7.27\\text{ MeV}\\) across 12 nucleons (\\(\\approx 0.61\\text{ MeV/nucleon}\\), only \\(0.065\\%\\) of mass)—roughly <strong>\\(10\\times\\) less energy per unit mass</strong> (and \\(3.7\\times\\) less per reaction). Combined with the higher stellar luminosity during the horizontal branch / giant phase, the star exhausts its core helium fuel roughly an order of magnitude faster than its main-sequence hydrogen.</p>
<p><strong>Answer: (d)</strong></p>`
    },
    {
        uniqueId: "q5_usaaao_2020",
        id: "Q5",
        competition: "USAAAO",
        year: 2020,
        round: "First Round",
        module: "T1",
        moduleName: "Positional Astronomy and Celestial Mechanics",
        difficultyClass: "easy",
        icon: "bolt",
        difficultyText: "2.9 / 10.0",
        title: "Precession Epoch of a Future North Star",
        description: `The Earth's rotation axis happens to be pointing almost exactly at Polaris now, but Polaris will not always be the North Star. The direction of the rotation axis precesses with a period of 26,000 years. Sometime in the future, star A, which has an angular separation of \\(26^\\circ 11'\\) from Polaris, will be the North Star. How many years from now will star A be the North Star?<br><br>
(a) 1500 years <br>
(b) 13000 years <br>
(c) 2000 years <br>
(d) 5000 years <br>
(e) 26000 years
<img src="assets/img/figures/usaaao_fr/q5_usaaao_2020_desc.svg" alt="USAAAO 2020 Q5 Setup — Axial Precession Circle of the North Celestial Pole" class="user-diagram" onclick="window.openImageModal(this)">`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 20px;">Concept: Spherical trigonometry on the precession cone of angular radius \\(\\varepsilon = 23.44^\\circ\\) centered on the North Ecliptic Pole.</p>
<img src="assets/img/figures/usaaao_fr/q5_usaaao_2020_sol.svg" alt="USAAAO 2020 Q5 Solution — Precession Epoch via Spherical Trigonometry" class="user-diagram" onclick="window.openImageModal(this)">
<p><strong>Solution:</strong></p>
<p>As Earth's rotation axis precesses, the North Celestial Pole traces a small circle of angular radius equal to Earth's obliquity \\(\\varepsilon = 23.44^\\circ\\) around the North Ecliptic Pole (NEP). Consider the isosceles spherical triangle with vertices at the NEP, Polaris (current NCP), and Star A (future NCP):</p>
<ul>
    <li>Two sides equal the obliquity: \\(a = b = \\varepsilon = 23.44^\\circ\\).</li>
    <li>The third side is the great-circle angular separation between Polaris and Star A: \\(c = 26^\\circ 11' = 26.183^\\circ\\).</li>
    <li>Let \\(\\gamma\\) be the interior precession angle at the NEP vertex.</li>
</ul>
<p>Applying the spherical law of cosines (or bisecting the isosceles triangle into two right spherical triangles):</p>
<p>$$ \\sin\\left(\\frac{\\gamma}{2}\\right) = \\frac{\\sin(c/2)}{\\sin\\varepsilon} = \\frac{\\sin(13.092^\\circ)}{\\sin(23.44^\\circ)} = \\frac{0.22651}{0.39779} = 0.56942 $$</p>
<p>$$ \\frac{\\gamma}{2} = \\arcsin(0.56942) = 34.71^\\circ \\implies \\gamma = 69.42^\\circ $$</p>
<p>Converting the precession angle \\(\\gamma\\) to time using the \\(26{,}000\\)-year precession period:</p>
<p>$$ t = \\frac{\\gamma}{360^\\circ} \\times 26{,}000\\text{ yr} = \\frac{69.42^\\circ}{360^\\circ} \\times 26{,}000\\text{ yr} \\approx 5014\\text{ years} \\approx 5000\\text{ years} $$</p>
<p><strong>Answer: (d)</strong></p>`
    },
    {
        uniqueId: "q6_usaaao_2020",
        id: "Q6",
        competition: "USAAAO",
        year: 2020,
        round: "First Round",
        module: "O2",
        moduleName: "Telescope Practice",
        difficultyClass: "easy",
        icon: "bolt",
        difficultyText: "2.6 / 10.0",
        title: "Force on Each Leg of a Telescope Tripod",
        description: `A 13 kg telescope is mounted on a tripod such that the angle between tripod legs is \\(30^\\circ\\). How much is the force exerted on each leg (in Newtons)? Gravitational acceleration \\(g = 9.8\\text{ m/s}^2\\).<br><br>
(a) 42.5 <br>
(b) 44.5 <br>
(c) 49 <br>
(d) 24.5 <br>
(e) 40.5
<img src="assets/img/figures/usaaao_fr/q6_usaaao_2020_desc.svg" alt="USAAAO 2020 Q6 Setup — Symmetric 3-Leg Telescope Tripod" class="user-diagram" onclick="window.openImageModal(this)">`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 20px;">Concept: 3D symmetric tripod geometry (vector dot product / spherical law of cosines) and static vertical force equilibrium.</p>
<img src="assets/img/figures/usaaao_fr/q6_usaaao_2020_sol.svg" alt="USAAAO 2020 Q6 Solution — Force on Each Leg of a Telescope Tripod" class="user-diagram" onclick="window.openImageModal(this)">
<p><strong>Solution:</strong></p>
<p>Let each of the three symmetric tripod legs make an angle \\(\\theta\\) with the vertical axis, spaced \\(120^\\circ\\) apart in azimuth. Representing two adjacent legs by unit vectors \\(\\hat{u}_1 = (\\sin\\theta, 0, \\cos\\theta)\\) and \\(\\hat{u}_2 = (\\sin\\theta\\cos 120^\\circ, \\sin\\theta\\sin 120^\\circ, \\cos\\theta)\\), the angle between them is \\(\\alpha = 30^\\circ\\):</p>
<p>$$ \\cos 30^\\circ = \\hat{u}_1 \\cdot \\hat{u}_2 = \\cos^2\\theta + \\sin^2\\theta \\cos 120^\\circ = \\cos^2\\theta - \\frac{1}{2}(1 - \\cos^2\\theta) = \\frac{3}{2}\\cos^2\\theta - \\frac{1}{2} $$</p>
<p>Solving for \\(\\cos\\theta\\):</p>
<p>$$ \\cos^2\\theta = \\frac{2\\cos 30^\\circ + 1}{3} = \\frac{\\sqrt{3} + 1}{3} = 0.91068 \\implies \\cos\\theta = 0.95430 $$</p>
<p>By vertical static equilibrium across the three legs, \\(3 F \\cos\\theta = m g\\):</p>
<p>$$ F = \\frac{mg}{3\\cos\\theta} = \\frac{(13\\text{ kg})(9.8\\text{ m/s}^2)}{3(0.95430)} = \\frac{127.4}{2.8629} \\approx 44.50\\text{ N} $$</p>
<p><strong>Answer: (b)</strong></p>`
    },
    {
        uniqueId: "q7_usaaao_2020",
        id: "Q7",
        competition: "USAAAO",
        year: 2020,
        round: "First Round",
        module: "T1",
        moduleName: "Positional Astronomy and Celestial Mechanics",
        difficultyClass: "easy",
        icon: "bolt",
        difficultyText: "2.0 / 10.0",
        title: "Altitude of Capella from Boston at Vernal Equinox Midnight",
        description: `Capella, the brightest star in Auriga, has celestial coordinates \\(05^{\\text{h}}18^{\\text{m}}12.78^{\\text{s}}\\), \\(+46^\\circ 00' 59.8''\\). At midnight, local solar time, of the vernal equinox, which of the following is closest to the altitude of Capella above/below the horizon, as viewed from Boston? The coordinates of Boston are \\(42.3601^\\circ\\text{ N},\\ 71.0589^\\circ\\text{ W}\\).<br><br>
(a) \\(-64^\\circ\\) <br>
(b) \\(-32^\\circ\\) <br>
(c) \\(0^\\circ\\) <br>
(d) \\(+23^\\circ\\) <br>
(e) \\(+67^\\circ\\)`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 20px;">Concept: Local Sidereal Time at local solar midnight on the Vernal Equinox and horizontal altitude via spherical trigonometry.</p>
<img src="assets/img/figures/usaaao_fr/q7_usaaao_2020_sol.svg" alt="USAAAO 2020 Q7 Solution — Altitude of Capella from Boston at Vernal Equinox Midnight" class="user-diagram" onclick="window.openImageModal(this)">
<p><strong>Solution:</strong></p>
<p>On the Vernal Equinox, the Sun lies at \\(\\text{RA}_\\odot = 0^{\\text{h}}00^{\\text{m}}\\). At local solar midnight (\\(\\text{HA}_\\odot = 12^{\\text{h}}\\)), the Local Sidereal Time is \\(\\text{LST} = 12^{\\text{h}}00^{\\text{m}}\\). Capella's Hour Angle is therefore:</p>
<p>$$ H = \\text{LST} - \\alpha = 12^{\\text{h}}00^{\\text{m}} - 05^{\\text{h}}18^{\\text{m}}12.78^{\\text{s}} = 6^{\\text{h}}41^{\\text{m}}47.22^{\\text{s}} = 6.6965^{\\text{h}} \\times 15^\\circ/\\text{h} = +100.45^\\circ $$</p>
<p>Applying the spherical altitude equation with \\(\\phi = 42.3601^\\circ\\) and \\(\\delta = 46.0166^\\circ\\):</p>
<p>$$ \\sin h = \\sin\\phi\\sin\\delta + \\cos\\phi\\cos\\delta\\cos H $$</p>
<p>$$ \\sin h = \\sin(42.36^\\circ)\\sin(46.02^\\circ) + \\cos(42.36^\\circ)\\cos(46.02^\\circ)\\cos(100.45^\\circ) $$</p>
<p>$$ \\sin h = (0.67379)(0.71954) + (0.73892)(0.69445)(-0.18133) = 0.48482 - 0.09305 = 0.39177 $$</p>
<p>$$ h = \\arcsin(0.39177) \\approx +23.06^\\circ \\approx +23^\\circ $$</p>
<p><strong>Answer: (d)</strong></p>`
    },
    {
        uniqueId: "q8_usaaao_2020",
        id: "Q8",
        competition: "USAAAO",
        year: 2020,
        round: "First Round",
        module: "T1",
        moduleName: "Positional Astronomy and Celestial Mechanics",
        difficultyClass: "easy",
        icon: "bolt",
        difficultyText: "3.2 / 10.0",
        title: "Apparent Solar Day on a Tilted Exoplanet at the Vernal Equinox",
        description: `Kerbyn is a small rocky planet in a circular orbit around a \\(0.2\\,M_\\odot\\) star with a semimajor axis of 0.1 AU. Kerbyn has an axial tilt of \\(\\epsilon = 42^\\circ\\) and a sidereal rotation period of \\(05^{\\text{h}}59^{\\text{m}}9.4^{\\text{s}}\\). On the vernal equinox, what is the length of the apparent solar day on Kerbyn? The apparent solar day is defined as the interval between successive crossings of the meridian by the sun.<br><br>
(a) \\(05^{\\text{h}}55^{\\text{m}}39.3^{\\text{s}}\\) <br>
(b) \\(05^{\\text{h}}57^{\\text{m}}15.2^{\\text{s}}\\) <br>
(c) \\(06^{\\text{h}}00^{\\text{m}}00.0^{\\text{s}}\\) <br>
(d) \\(06^{\\text{h}}01^{\\text{m}}45.1^{\\text{s}}\\) <br>
(e) \\(06^{\\text{h}}02^{\\text{m}}39.5^{\\text{s}}\\)
<img src="assets/img/figures/usaaao_fr/q8_usaaao_2020_desc.svg" alt="USAAAO 2020 Q8 Setup — Kerbyn Ecliptic Inclined at ε = 42°" class="user-diagram" onclick="window.openImageModal(this)">`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 20px;">Concept: Obliquity component of the Equation of Time—projecting ecliptic orbital motion onto Right Ascension at the vernal equinox.</p>
<img src="assets/img/figures/usaaao_fr/q8_usaaao_2020_sol.svg" alt="USAAAO 2020 Q8 Solution — Apparent Solar Day on Tilted Exoplanet Kerbyn" class="user-diagram" onclick="window.openImageModal(this)">
<p><strong>Solution:</strong></p>
<p><strong>Step 1: Compute Kerbyn's orbital period</strong></p>
<p>By Kepler's Third Law with \\(a = 0.1\\text{ AU}\\) and \\(M = 0.2\\,M_\\odot\\):</p>
<p>$$ P_{\\text{orb}} = \\sqrt{\\frac{a^3}{M}} = \\sqrt{\\frac{0.001}{0.2}} = \\sqrt{0.005}\\text{ yr} = 0.070711\\text{ yr} = 2.2316 \\times 10^6\\text{ s} $$</p>
<p><strong>Step 2: Rate of change of the Sun's Right Ascension at the vernal equinox</strong></p>
<p>For a circular orbit, the Sun advances along the ecliptic at constant angular speed \\(\\dot{\\lambda}_\\odot = \\frac{2\\pi}{P_{\\text{orb}}}\\). From spherical trigonometry along the ecliptic, \\(\\tan\\alpha_\\odot = \\cos\\epsilon\\tan\\lambda_\\odot\\). Differentiating at the vernal equinox (\\(\\lambda_\\odot = 0\\), where \\(\\sec^2 0 = 1\\)):</p>
<p>$$ \\left.\\frac{d\\alpha_\\odot}{dt}\\right|_{\\lambda_\\odot = 0} = \\dot{\\lambda}_\\odot \\cos\\epsilon = \\frac{2\\pi\\cos 42^\\circ}{P_{\\text{orb}}} $$</p>
<p>(Physically, at the equinox the ecliptic crosses the celestial equator at angle \\(\\epsilon = 42^\\circ\\), so only the component \\(\\cos 42^\\circ\\) advances in Right Ascension, making the apparent solar day slightly shorter than the mean solar day!)</p>
<p><strong>Step 3: Compute the apparent solar day</strong></p>
<p>With \\(P_{\\text{sid}} = 5(3600) + 59(60) + 9.4 = 21{,}549.4\\text{ s}\\) and prograde rotation:</p>
<p>$$ \\frac{1}{T_{\\text{app}}} = \\frac{1}{P_{\\text{sid}}} - \\frac{\\cos 42^\\circ}{P_{\\text{orb}}} = \\frac{1}{21{,}549.4} - \\frac{0.74314}{2.2316 \\times 10^6} = 4.64050 \\times 10^{-5} - 3.3301 \\times 10^{-7} = 4.60720 \\times 10^{-5}\\text{ s}^{-1} $$</p>
<p>$$ T_{\\text{app}} = 21{,}705.2\\text{ s} = \\mathbf{06^{\\text{h}}01^{\\text{m}}45.2^{\\text{s}}} \\approx 06^{\\text{h}}01^{\\text{m}}45.1^{\\text{s}} $$</p>
<p><strong>Answer: (d)</strong></p>`
    },
    {
        uniqueId: "q9_usaaao_2020",
        id: "Q9",
        competition: "USAAAO",
        year: 2020,
        round: "First Round",
        module: "T5",
        moduleName: "Stellar Structure and Atmospheres",
        difficultyClass: "theory",
        icon: "brain",
        difficultyText: "THEORY",
        title: "Dominant Continuum Opacity Source in the Solar Photosphere",
        description: `Which of the following is responsible for the opacity of the Sun's photosphere?<br><br>
(a) \\(\\text{He}^{2+}\\) <br>
(b) Fe-56 <br>
(c) \\(\\nu\\) <br>
(d) \\(\\text{H}^-\\) <br>
(e) \\(e^-\\)`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 20px;">Concept: Bound–free and free–free opacity of the negative hydrogen ion (\\(\\text{H}^-\\)) in cool solar-type stellar atmospheres.</p>
<p><strong>Solution:</strong></p>
<p>At the Sun's photospheric temperature (\\(T \\approx 5772\\text{ K}\\)), neutral hydrogen atoms are overwhelmingly in the ground state (\\(n = 1\\)) and cannot absorb optical photons, while low-ionization-potential metals (Na, K, Ca, Fe) supply free electrons. These electrons attach to neutral H atoms to form the weakly bound <strong>negative hydrogen ion \\(\\text{H}^-\\)</strong> (ionization energy \\(0.754\\text{ eV}\\), threshold \\(\\lambda \\le 1644\\text{ nm}\\)). Bound–free and free–free absorption by \\(\\text{H}^-\\) dominates the continuous opacity of the solar photosphere across visible and near-IR wavelengths.</p>
<p><strong>Answer: (d)</strong></p>`
    },
    {
        uniqueId: "q10_usaaao_2020",
        id: "Q10",
        competition: "USAAAO",
        year: 2020,
        round: "First Round",
        module: "T1",
        moduleName: "Positional Astronomy and Celestial Mechanics",
        difficultyClass: "easy",
        icon: "bolt",
        difficultyText: "1.2 / 10.0",
        title: "Orbital Period Range of Hypothetical Planet Nine",
        description: `Planet Nine is a hypothetical planet in the outer Solar System, with a semi-major axis between 400 and 800 AU. Which of the following is a possible orbital period for Planet Nine?<br><br>
(a) 71.1 years <br>
(b) 600 years <br>
(c) 1,500 years <br>
(d) 15,000 years <br>
(e) 360,000 years`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 20px;">Concept: Kepler's Third Law in Solar System units \\(P = a^{3/2}\\).</p>
<p><strong>Solution:</strong></p>
<p>Applying \\(P_{\\text{yr}} = a_{\\text{AU}}^{3/2}\\) to the endpoints of \\(400\\text{ AU} \\le a \\le 800\\text{ AU}\\):</p>
<p>$$ P_{\\min} = 400^{3/2} = (20)^3 = 8{,}000\\text{ years} $$</p>
<p>$$ P_{\\max} = 800^{3/2} = 8{,}000 \\times 2^{3/2} \\approx 22{,}627\\text{ years} $$</p>
<p>The only choice within \\([8{,}000,\\ 22{,}627]\\text{ years}\\) is <strong>15,000 years</strong>.</p>
<p><strong>Answer: (d)</strong></p>`
    },
    {
        uniqueId: "q11_usaaao_2020",
        id: "Q11",
        competition: "USAAAO",
        year: 2020,
        round: "First Round",
        module: "T9",
        moduleName: "Planetary Systems and Formation",
        difficultyClass: "theory",
        icon: "brain",
        difficultyText: "THEORY",
        title: "Energy Source Driving Volcanism on Io",
        description: `The main reason why Io is volcanically active is due to:<br><br>
(a) Its own magnetic field <br>
(b) Tidal forces from Jupiter <br>
(c) Internal heat <br>
(d) Jupiter Torus <br>
(e) Eccentricity of its orbit`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 20px;">Concept: Laplace orbital resonance (Io–Europa–Ganymede 4:2:1) sustaining forced eccentricity and massive tidal heating from Jupiter.</p>
<p><strong>Solution:</strong></p>
<p>Io is locked in a \\(4:2:1\\) mean-motion Laplace resonance with Europa and Ganymede, which continuously maintains a nonzero orbital eccentricity (\\(e \\approx 0.0041\\)). As Io moves between perijove and apojove, Jupiter's immense gravity flexes Io's rocky interior by up to \\(\\sim 100\\text{ m}\\) each 1.77-day orbit. This <strong>tidal heating (tidal forces from Jupiter)</strong> dissipates \\(\\sim 10^{14}\\text{ W}\\) inside Io, making it the most volcanically active body in the Solar System.</p>
<p><strong>Answer: (b)</strong></p>`
    },
    {
        uniqueId: "q12_usaaao_2020",
        id: "Q12",
        competition: "USAAAO",
        year: 2020,
        round: "First Round",
        module: "T1",
        moduleName: "Positional Astronomy and Celestial Mechanics",
        difficultyClass: "easy",
        icon: "bolt",
        difficultyText: "2.3 / 10.0",
        title: "Polar Daylight & Mid-Latitude Daytime Length on Uranus",
        description: `Knowing that the distance between the Sun and Uranus is \\(2.87 \\times 10^9\\text{ km}\\) and Uranus' rotation period is \\(17^{\\text{h}}\\,14^{\\text{m}}\\), determine the approximate amount of time that the Sun is above the horizon for an observer on Uranus in the following situations:<br>
I. At the South pole<br>
II. At latitude \\(30^\\circ 5'\\text{ N}\\) when the declination of the Sun is \\(10^\\circ\\text{ N}\\)<br><br>
(a) I = 84 years and II = 17h 14 min <br>
(b) I = 21 years and II = 12h 47 min <br>
(c) I = 42 years and II = 9h 28 min <br>
(d) I = 21 years and II = 8h 37 min <br>
(e) I = 42 years and II = 14h 53 min
<img src="assets/img/figures/usaaao_fr/q12_usaaao_2020_desc.svg" alt="USAAAO 2020 Q12 Setup — Uranus Polar Daylight & Mid-Latitude Daytime" class="user-diagram" onclick="window.openImageModal(this)">`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 20px;">Concept: Kepler's Third Law for Uranus's orbital period and the sunrise/sunset hour-angle formula \\(\\cos H_0 = -\\tan\\phi\\tan\\delta\\).</p>
<img src="assets/img/figures/usaaao_fr/q12_usaaao_2020_sol.svg" alt="USAAAO 2020 Q12 Solution — Uranus Polar Daylight & Diurnal Solar Curve" class="user-diagram" onclick="window.openImageModal(this)">
<p><strong>Solution:</strong></p>
<p><strong>Part I (Duration of Polar Day at Uranus's South Pole):</strong></p>
<p>Converting Uranus's semi-major axis to AU: \\(a = \\frac{2.87 \\times 10^9\\text{ km}}{1.496 \\times 10^8\\text{ km/AU}} = 19.185\\text{ AU}\\). By Kepler's Third Law:</p>
<p>$$ P_{\\text{Uranus}} = a^{3/2} = (19.185)^{3/2} = 84.0\\text{ years} $$</p>
<p>Just as at Earth's poles, each pole on Uranus experiences continuous sunlight for half an orbital period (between equinoxes):</p>
<p>$$ T_{\\text{I}} = \\frac{P_{\\text{Uranus}}}{2} = \\frac{84\\text{ yr}}{2} = \\mathbf{42\\text{ years}} $$</p>
<p><strong>Part II (Daytime Length at \\(\\phi = 30^\\circ 5'\\text{ N},\\ \\delta = +10^\\circ\\)):</strong></p>
<p>At sunrise/sunset (\\(h = 0^\\circ\\)), the semi-diurnal hour angle \\(H_0\\) satisfies:</p>
<p>$$ \\cos H_0 = -\\tan\\phi\\tan\\delta = -\\tan(30.083^\\circ)\\tan(10^\\circ) = -(0.57929)(0.17633) = -0.10214 $$</p>
<p>$$ H_0 = \\arccos(-0.10214) = 95.86^\\circ $$</p>
<p>With Uranus's rotation period \\(T_{\\text{rot}} = 17^{\\text{h}}14^{\\text{m}} = 1034\\text{ min}\\), the daylight duration is:</p>
<p>$$ T_{\\text{II}} = T_{\\text{rot}} \\cdot \\frac{2 H_0}{360^\\circ} = (1034\\text{ min})\\frac{95.86^\\circ}{180^\\circ} = 550.7\\text{ min} = 9^{\\text{h}}\\,11^{\\text{m}} $$</p>
<p>Among the options with \\(T_{\\text{I}} = 42\\text{ years}\\) (choices (c) and (e)), <strong>(c) I = 42 years and II = 9h 28 min</strong> is the closest match.</p>
<p><strong>Answer: (c)</strong></p>`
    },
    {
        uniqueId: "q13_usaaao_2020",
        id: "Q13",
        competition: "USAAAO",
        year: 2020,
        round: "First Round",
        module: "T4",
        moduleName: "Stellar Parameters and Spectral Classification",
        difficultyClass: "easy",
        icon: "bolt",
        difficultyText: "1.9 / 10.0",
        title: "Effective Temperature Ratio from Angular Diameters & Magnitudes",
        description: `The angular diameter of star A with apparent bolometric magnitude of 2 is 2.5 times greater than the angular diameter of Star B with apparent bolometric magnitude of 7. What is the ratio of the temperature of star A to that of star B?<br><br>
(a) 2.5 <br>
(b) 4 <br>
(c) 2 <br>
(d) 5 <br>
(e) 3.5`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 20px;">Concept: Expressing observed bolometric flux in terms of angular diameter \\(\\theta = 2R/d\\) and effective temperature \\(T\\): \\(F = \\frac{1}{4}\\theta^2 \\sigma T^4\\).</p>
<p><strong>Solution:</strong></p>
<p>Since \\(F = \\frac{L}{4\\pi d^2} = \\frac{4\\pi R^2 \\sigma T^4}{4\\pi d^2} = \\left(\\frac{R}{d}\\right)^2 \\sigma T^4 = \\frac{1}{4}\\theta^2 \\sigma T^4\\), the flux ratio is:</p>
<p>$$ \\frac{F_A}{F_B} = \\left(\\frac{\\theta_A}{\\theta_B}\\right)^2 \\left(\\frac{T_A}{T_B}\\right)^4 $$</p>
<p>From the apparent bolometric magnitudes \\(m_A = 2\\) and \\(m_B = 7\\), \\(m_B - m_A = 5\\), so \\(F_A / F_B = 10^{0.4(5)} = 100\\). Substituting \\(\\theta_A / \\theta_B = 2.5\\):</p>
<p>$$ 100 = (2.5)^2 \\left(\\frac{T_A}{T_B}\\right)^4 = 6.25 \\left(\\frac{T_A}{T_B}\\right)^4 \\implies \\left(\\frac{T_A}{T_B}\\right)^4 = \\frac{100}{6.25} = 16 \\implies \\frac{T_A}{T_B} = 16^{1/4} = 2 $$</p>
<p><strong>Answer: (c)</strong></p>`
    },
    {
        uniqueId: "q14_usaaao_2020",
        id: "Q14",
        competition: "USAAAO",
        year: 2020,
        round: "First Round",
        module: "T5",
        moduleName: "Stellar Structure and Atmospheres",
        difficultyClass: "theory",
        icon: "brain",
        difficultyText: "THEORY",
        title: "Negative Heat Capacity of a Self-Gravitating Star (Virial Theorem)",
        description: `As a consequence of the virial theorem, how does the stellar temperature (\\(T\\)) change if we add more arbitrary energy (\\(E\\)) to the star?<br><br>
(a) Increases <br>
(b) Decreases <br>
(c) Stays the same`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 20px;">Concept: Virial theorem for a self-gravitating ideal monatomic gas sphere (\\(2K + U = 0\\)) and negative gravothermal heat capacity.</p>
<p><strong>Solution:</strong></p>
<p>By the virial theorem for a bound ideal-gas star in hydrostatic equilibrium, \\(2K + U = 0\\), so the total energy is:</p>
<p>$$ E = K + U = -K = \\frac{1}{2} U < 0 $$</p>
<p>Because internal thermal kinetic energy \\(K = \\frac{3}{2} N k_B \\bar{T}\\) is directly proportional to the mean temperature \\(\\bar{T}\\), we have \\(E = -\\frac{3}{2} N k_B \\bar{T}\\), which implies a <strong>negative heat capacity</strong> \\(C = \\frac{dE}{d\\bar{T}} < 0\\). Adding energy (\\(\\Delta E > 0\\), making \\(E\\) less negative) causes the star to expand against gravity (\\(\\Delta U = +2\\Delta E\\)), lowering its internal thermal kinetic energy (\\(\\Delta K = -\\Delta E < 0\\)) so the stellar temperature <strong>decreases</strong>.</p>
<p><strong>Answer: (b)</strong></p>`
    },
    {
        uniqueId: "q15_usaaao_2020",
        id: "Q15",
        competition: "USAAAO",
        year: 2020,
        round: "First Round",
        module: "T7",
        moduleName: "Stellar Evolution",
        difficultyClass: "theory",
        icon: "brain",
        difficultyText: "THEORY",
        title: "Extending Core Hydrogen Fusion Lifetime",
        description: `How do we increase the reaction time (burning lifetime) for hydrogen fusion at the stellar core leaving other factors unchanged?<br><br>
(a) Increase the mass of the star, not by adding hydrogen atoms <br>
(b) Increase the temperature of the stellar core <br>
(c) Increase the amount of hydrogen atoms <br>
(d) None of the above`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 20px;">Concept: Main-sequence nuclear timescale \\(\\tau_{\\text{nuc}} \\propto M_H / L\\) and temperature sensitivity of fusion rates.</p>
<p><strong>Solution:</strong></p>
<ul>
    <li><strong>(a) Decreases lifetime:</strong> Increasing stellar mass without adding hydrogen raises core pressure, temperature, and luminosity (\\(L \\propto M^{3.5}\\)), burning the remaining hydrogen much faster.</li>
    <li><strong>(b) Decreases lifetime:</strong> Raising core temperature sharply accelerates the fusion rate (\\(\\epsilon_{pp} \\propto T^4\\), \\(\\epsilon_{\\text{CNO}} \\propto T^{16}\\)), exhausting fuel faster.</li>
    <li><strong>(c) Increases lifetime:</strong> With other factors unchanged, <strong>increasing the supply of hydrogen fuel atoms</strong> in the core directly increases the available nuclear energy reservoir and extends the hydrogen-burning duration.</li>
</ul>
<p><strong>Answer: (c)</strong></p>`
    },
    {
        uniqueId: "q16_17_usaaao_2020",
        id: "Q16-17",
        competition: "USAAAO",
        year: 2020,
        round: "First Round",
        module: "T8",
        moduleName: "Stellar Remnants and General Relativity",
        difficultyClass: "easy",
        icon: "bolt",
        difficultyText: "3.0 / 10.0",
        title: "Pulsar–Star Binary Timing Delay & Mass Ratio (Voided / Canceled)",
        description: `<em>[CANCELED ON OFFICIAL EXAM — Referenced Graphs 1 &amp; 2 were omitted from the exam paper]</em><br>
From a binary system with a neutron star (N) and a “normal” star A, two different data graphs are obtained. Graph 1 shows the time delay (\\(\\tau\\)) versus time (\\(t\\)) from the neutron star pulsar, and Graph 2 shows the Doppler velocity versus some time (\\(t'\\)).<br><br>
<strong>16.</strong> Calculate the orbital velocity (\\(v_A\\)) of the star A with respect to its center of mass.<br>
(a) \\(\\tau_1\\) &nbsp; (b) \\(\\tau_2\\) &nbsp; (c) \\(\\frac{\\tau_2 - \\tau_1}{2}\\) &nbsp; (d) \\(\\frac{2\\tau_1 - \\tau_2}{3}\\) &nbsp; (e) \\(\\frac{2\\pi\\tau_1 - \\tau_2}{3}\\)<br><br>
<strong>17.</strong> Calculate the ratio between the two masses, the mass of the neutron star to that of star A (\\(M_N / M_A\\)), where the speed of light is \\(c\\) and the speed of the neutron star is \\(v_O\\).<br>
(a) \\(\\frac{2v_A t}{3\\pi c(\\tau_2 - \\tau_1)}\\) &nbsp; (b) \\(\\frac{2\\pi v_O t}{3ic(\\tau_2 + \\tau_1)}\\) &nbsp; (c) \\(\\frac{2\\pi(v_A - v_O t)}{3ic\\tau_2}\\) &nbsp; (d) \\(\\frac{2\\pi(\\tau_2 + \\tau_1)t}{3icv_O}\\) &nbsp; (e) \\(\\frac{2\\pi(\\tau_2 - \\tau_1)(v_A + v_O)}{3ict}\\)`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 20px;">Concept: Roemer pulsar-timing orbit projection and binary momentum conservation (\\(M_N / M_A = v_A / v_N\\)).</p>
<img src="assets/img/figures/usaaao_fr/q16_17_usaaao_2020_sol.svg" alt="USAAAO 2020 Q16–17 Reference — Pulsar Roemer Delay & Binary Mass Ratio" class="user-diagram" onclick="window.openImageModal(this)">
<p><strong>Why Questions 16 &amp; 17 Were Officially Canceled:</strong></p>
<ul>
    <li>Both referenced figures (Graph 1: pulsar timing delay \\(\\tau(t)\\) and Graph 2: Doppler curve of star A) were omitted from the printed 2020 First Round exam PDF, leaving the variables \\(\\tau_1, \\tau_2, t, i\\) undefined.</li>
    <li>Moreover, the answer choices in Q16 are dimensionally inconsistent (expressions in time \\(\\tau\\) rather than velocity), and choices in Q17 mix orbital inclination \\(i\\) linearly rather than via \\(\\sin i\\).</li>
</ul>
<p><strong>Correct Underlying Physics (For Study Reference):</strong></p>
<p>In a circular pulsar–star binary of orbital period \\(P\\) and inclination \\(i\\), the peak-to-peak Roemer light-travel-time delay across the pulsar's orbit is \\(\\Delta\\tau = \\frac{2 a_N \\sin i}{c}\\), giving projected pulsar orbital speed \\(v_N \\sin i = \\frac{2\\pi a_N \\sin i}{P} = \\frac{\\pi c\\,\\Delta\\tau}{P}\\). Meanwhile, the companion star's Doppler curve directly yields \\(v_A \\sin i = K_A\\), so by center-of-mass momentum conservation:</p>
<p>$$ \\frac{M_N}{M_A} = \\frac{v_A}{v_N} = \\frac{v_A \\sin i}{v_N \\sin i} = \\frac{K_A P}{\\pi c\\,\\Delta\\tau} $$</p>
<p><strong>Answers:</strong><br>16. <strong>VOIDED / CANCELED ON OFFICIAL EXAM</strong><br>17. <strong>VOIDED / CANCELED ON OFFICIAL EXAM</strong></p>`
    },
    {
        uniqueId: "q18_19_usaaao_2020",
        id: "Q18-19",
        competition: "USAAAO",
        year: 2020,
        round: "First Round",
        module: "T9",
        moduleName: "Planetary Systems and Formation",
        difficultyClass: "easy",
        icon: "bolt",
        difficultyText: "1.9 / 10.0",
        title: "Semi-Major Axis & Equilibrium Temperature of Proxima Centauri b",
        description: `Recently, the exoplanet Proxima Centauri b was discovered using the radial velocity method. The orbital period of Proxima Centauri b is 11.19 days, and it orbits the star Proxima Centauri (which has a mass of 0.122 Solar masses, a radius of 0.154 Solar radii, and an effective temperature of 3042 Kelvin).<br><br>
<strong>18.</strong> Which of the following is closest to the semi-major axis of Proxima Centauri b?<br>
(a) 0.01 AU &nbsp; (b) 0.05 AU &nbsp; (c) 0.1 AU &nbsp; (d) 0.5 AU &nbsp; (e) 1 AU<br><br>
<strong>19.</strong> Which of the following is closest to the temperature at the surface of Proxima Centauri b? Assume that the surface has an albedo of 0.3, and that the incident radiation is perfectly redistributed around the planet.<br>
(a) 200 K &nbsp; (b) 235 K &nbsp; (c) 275 K &nbsp; (d) 335 K &nbsp; (e) 600 K`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 20px;">Concept: Kepler's Third Law around a low-mass red dwarf and isothermal planetary radiative equilibrium.</p>
<img src="assets/img/figures/usaaao_fr/q18_19_usaaao_2020_sol.svg" alt="USAAAO 2020 Q18–19 Solution — Proxima Centauri b Orbit & Equilibrium Temperature" class="user-diagram" onclick="window.openImageModal(this)">
<p><strong>Solution:</strong></p>
<p><strong>Part 18 (Semi-Major Axis):</strong></p>
<p>Convert period to years: \\(P = \\frac{11.19}{365.25} = 0.030637\\text{ yr}\\). Applying Kepler's Third Law with \\(M_* = 0.122\\,M_\\odot\\):</p>
<p>$$ a = (M_* P^2)^{1/3} = \\left(0.122 \\times 0.030637^2\\right)^{1/3} = (1.145 \\times 10^{-4})^{1/3} = 0.04856\\text{ AU} \\approx 0.05\\text{ AU} $$</p>
<p><strong>Part 19 (Isothermal Equilibrium Temperature):</strong></p>
<p>With Bond albedo \\(A = 0.3\\), \\(R_* = 0.154 R_\\odot = 1.071 \\times 10^8\\text{ m}\\), and \\(a = 0.04856\\text{ AU} = 7.265 \\times 10^9\\text{ m}\\) (or \\(0.05\\text{ AU} = 7.48 \\times 10^9\\text{ m}\\)):</p>
<p>$$ T_{\\text{eq}} = T_* \\sqrt{\\frac{R_*}{2a}} (1 - A)^{1/4} = 3042 \\sqrt{\\frac{1.071 \\times 10^8}{2(7.265 \\times 10^9)}} (0.7)^{1/4} = 3042(0.08586)(0.9147) \\approx 238.9\\text{ K} $$</p>
<p>(Using the rounded \\(a = 0.05\\text{ AU}\\) gives \\(T_{\\text{eq}} = 235.4\\text{ K}\\).) Thus the closest choice is <strong>235 K</strong>.</p>
<p><strong>Answers:</strong><br>18. <strong>(b)</strong><br>19. <strong>(b)</strong></p>`
    },
    {
        uniqueId: "q20_usaaao_2020",
        id: "Q20",
        competition: "USAAAO",
        year: 2020,
        round: "First Round",
        module: "T7",
        moduleName: "Stellar Evolution",
        difficultyClass: "theory",
        icon: "brain",
        difficultyText: "THEORY",
        title: "Estimating Star Cluster Age from Main-Sequence Turnoff Temperature",
        description: `A star cluster with a main-sequence turn-off at around 6000 K effective temperature is about:<br><br>
(a) 10 million years old <br>
(b) 100 million years old <br>
(c) 1 billion years old <br>
(d) 10 billion years old <br>
(e) 100 billion years old`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 20px;">Concept: Main-sequence turnoff dating of star clusters calibrated to the Sun (\\(T_{\\text{eff},\\odot} \\approx 5772\\text{ K}\\), \\(\\tau_{\\text{MS},\\odot} \\approx 10\\text{ Gyr}\\)).</p>
<p><strong>Solution:</strong></p>
<p>A main-sequence star with effective temperature \\(T_{\\text{eff}} \\approx 6000\\text{ K}\\) is a late-F / early-G solar-type star of mass \\(M \\approx 1.0\\text{--}1.1\\,M_\\odot\\). Because stars of this mass have main-sequence lifetimes of \\(\\tau_{\\text{MS}} \\approx 10\\text{ Gyr} \\times (M/M_\\odot)^{-2.5} \\approx 8\\text{--}10\\text{ billion years}\\), a cluster whose stars are just leaving the main sequence near \\(6000\\text{ K}\\) is approximately <strong>10 billion years old</strong> (typical of ancient Milky Way globular clusters).</p>
<p><strong>Answer: (d)</strong></p>`
    },
    {
        uniqueId: "q21_usaaao_2020",
        id: "Q21",
        competition: "USAAAO",
        year: 2020,
        round: "First Round",
        module: "T6",
        moduleName: "Interstellar Medium and Star Formation",
        difficultyClass: "theory",
        icon: "brain",
        difficultyText: "THEORY",
        title: "ISM Gas Phase Traced by the 21 cm Absorption Line",
        description: `The 21 cm absorption line is a tracer for what kind of gas?<br><br>
(a) Cold neutral atomic hydrogen <br>
(b) Cold molecular hydrogen <br>
(c) Warm neutral hydrogen <br>
(d) Warm ionized hydrogen <br>
(e) HII regions`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 20px;">Concept: Hyperfine spin-flip transition of neutral atomic hydrogen (H I) and optical depth dependence on spin temperature (\\(\\tau \\propto N_{\\text{HI}} / T_s\\)).</p>
<p><strong>Solution:</strong></p>
<p>The \\(\\lambda = 21.1\\text{ cm}\\) (\\(\\nu = 1420.4\\text{ MHz}\\)) hyperfine spin-flip line arises strictly in <strong>neutral atomic hydrogen (H I)</strong> (not ionized H II or molecular \\(\\text{H}_2\\)). Furthermore, because the absorption optical depth is inversely proportional to spin temperature (\\(\\tau_{21} \\propto N_{\\text{HI}} / T_s\\)), 21 cm <em>absorption</em> preferentially traces <strong>cold neutral atomic hydrogen</strong> (CNM, \\(T \\sim 50\\text{--}100\\text{ K}\\)) rather than warm neutral gas (WNM, \\(T \\sim 5000\\text{--}8000\\text{ K}\\)).</p>
<p><strong>Answer: (a)</strong></p>`
    },
    {
        uniqueId: "q22_usaaao_2020",
        id: "Q22",
        competition: "USAAAO",
        year: 2020,
        round: "First Round",
        module: "T12",
        moduleName: "Cosmology and the Structure of the Universe",
        difficultyClass: "theory",
        icon: "brain",
        difficultyText: "THEORY",
        title: "Ordering Cosmic Distance Ladder Techniques",
        description: `From the shortest distances to the longest, what is the correct order of distance determination techniques?<br><br>
(a) Parallax, type Ia supernovae, cepheids <br>
(b) Parallax, cepheids, type Ia supernovae <br>
(c) Type Ia supernovae, cepheids, parallax <br>
(d) Cepheids, parallax, type Ia supernovae <br>
(e) Cepheids, type Ia supernovae, parallax`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 20px;">Concept: Standard calibration hierarchy of the astronomical distance ladder.</p>
<p><strong>Solution:</strong></p>
<ol>
    <li><strong>Trigonometric Parallax:</strong> Direct geometric baseline inside the Milky Way (pc to \\(\\sim 10\\text{ kpc}\\)).</li>
    <li><strong>Cepheid Variables:</strong> Calibrated via parallax; luminous enough to reach nearby galaxies out to \\(\\sim 30\\text{--}50\\text{ Mpc}\\).</li>
    <li><strong>Type Ia Supernovae:</strong> Calibrated in Cepheid-host galaxies; ultra-luminous standardizable candles (\\(M_B \\approx -19.3\\)) reaching cosmological distances out to several Gpc.</li>
</ol>
<p><strong>Answer: (b)</strong></p>`
    },
    {
        uniqueId: "q23_24_usaaao_2020",
        id: "Q23-24",
        competition: "USAAAO",
        year: 2020,
        round: "First Round",
        module: "T8",
        moduleName: "Stellar Remnants and General Relativity",
        difficultyClass: "easy",
        icon: "bolt",
        difficultyText: "2.6 / 10.0",
        title: "Compact Black Hole Binary Gas Energy & Accretion Disk Temperature Profile",
        description: `In a particular compact binary system consisting of a black hole and a main sequence star, the black hole has a mass of \\(23.2\\,M_\\odot\\) and the main sequence star has mass of \\(15.6\\,M_\\odot\\). The two stars are separated by 1 AU.<br><br>
<strong>23.</strong> A clump of gas of mass \\(1\\,M_\\odot\\) detaches from the main sequence star. When the gas is 1 km from the black hole, what is its total energy? Neglect viscous forces.<br>
(a) \\(-3.06 \\times 10^{48}\\text{ J}\\) &nbsp; (b) \\(-6.12 \\times 10^{48}\\text{ J}\\) &nbsp; (c) \\(3.06 \\times 10^{48}\\text{ J}\\) &nbsp; (d) \\(6.12 \\times 10^{48}\\text{ J}\\) &nbsp; (e) \\(0\\text{ J}\\)<br><br>
<strong>24.</strong> <em>[CANCELED ON OFFICIAL EXAM]</em> We assume the accretion disk around the black hole is in a steady state (i.e. does not change with time) and that it has a perfectly circular cross section. We further assume that the mass transfer rate is constant. At a distance \\(r_1\\) from the black hole, the temperature of the disk is \\(T_1\\). What is the temperature \\(T_2\\) of the disk at a distance \\(r_2 = 2 r_1\\)? Hint: consider the Stefan–Boltzmann law.<br>
(a) 2.0 &nbsp; (b) 1.4 &nbsp; (c) 0.71 &nbsp; (d) 0.60 &nbsp; (e) 0.50`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 20px;">Concept: Newtonian virial orbital energy (\\(E = -GMm/(2r)\\)) and steady-state optically thick thin accretion disk temperature profile (\\(T(r) \\propto r^{-3/4}\\)).</p>
<img src="assets/img/figures/usaaao_fr/q23_24_usaaao_2020_sol.svg" alt="USAAAO 2020 Q23–24 Solution — Compact BH Binary Energy & Accretion Disk Profile" class="user-diagram" onclick="window.openImageModal(this)">
<p><strong>Solution:</strong></p>
<p><strong>Part 23 (Total Newtonian Orbital Energy):</strong></p>
<p>At distance \\(r = 1\\text{ km} = 1000\\text{ m} \\ll 1\\text{ AU}\\) from the black hole of mass \\(M_{\\text{BH}} = 23.2\\,M_\\odot\\), the potential of the distant companion is negligible. Modeling the accreting clump of mass \\(m = 1\\,M_\\odot\\) in a circular Keplerian orbit via the Newtonian virial theorem (note: in General Relativity, \\(r = 1\\text{ km}\\) lies inside the \\(R_s = 68.5\\text{ km}\\) event horizon, so this problem applies purely Newtonian mechanics):</p>
<p>$$ E = -\\frac{G M_{\\text{BH}} m}{2r} = -\\frac{(6.673 \\times 10^{-11})(23.2 \\times 1.989 \\times 10^{30})(1.989 \\times 10^{30})}{2(1000\\text{ m})} = -3.06 \\times 10^{48}\\text{ J} $$</p>
<p><strong>Part 24 (Thin Accretion Disk Temperature Scaling — Officially Canceled):</strong></p>
<p>In a steady-state, optically thick, geometrically thin accretion disk far from the inner boundary, gravitational potential energy released per unit time in an annulus of width \\(dr\\) is radiated as blackbody flux from both disk faces:</p>
<p>$$ 2 (2\\pi r\\,dr) \\sigma T(r)^4 \\propto \\frac{G M \\dot{M}}{r^2}\\,dr \\implies T(r)^4 \\propto r^{-3} \\implies T(r) \\propto r^{-3/4} $$</p>
<p>Therefore, at \\(r_2 = 2 r_1\\):</p>
<p>$$ \\frac{T_2}{T_1} = \\left(\\frac{r_2}{r_1}\\right)^{-3/4} = 2^{-3/4} = 0.5946 \\approx 0.60 \\; (\\text{choice (d)}) $$</p>
<p><em>Why Q24 was canceled:</em> The prompt asked for “the temperature \\(T_2\\)” rather than the dimensionless ratio \\(T_2 / T_1\\) (omitting \\(T_1\\) from the answer choices) and ambiguously described the disk as having a “circular cross section”.</p>
<p><strong>Answers:</strong><br>23. <strong>(a)</strong><br>24. <strong>VOIDED / CANCELED ON OFFICIAL EXAM</strong> <em>(Exact ratio \\(T_2/T_1 = 2^{-3/4} \\approx 0.60\\), choice (d))</em></p>`
    },
    {
        uniqueId: "q25_usaaao_2020",
        id: "Q25",
        competition: "USAAAO",
        year: 2020,
        round: "First Round",
        module: "T12",
        moduleName: "Cosmology and the Structure of the Universe",
        difficultyClass: "easy",
        icon: "bolt",
        difficultyText: "1.8 / 10.0",
        title: "Galaxy Distance from Redshifted H-Alpha Line",
        description: `The \\(\\text{H}\\alpha\\) line (\\(\\lambda_0 = 656.28\\text{ nm}\\)) of a galaxy is observed to be redshifted to a value \\(\\lambda = 814.35\\text{ nm}\\). Assuming only cosmological redshift, find the approximate distance to the galaxy in Mpc. (Use \\(H_0 = 70\\text{ km s}^{-1}\\text{ Mpc}^{-1}\\).)<br><br>
(a) 124 Mpc <br>
(b) 356 Mpc <br>
(c) 524 Mpc <br>
(d) 910 Mpc <br>
(e) 1030 Mpc`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 20px;">Concept: Computing redshift \\(z\\), applying the relativistic Doppler velocity relation, and estimating distance via Hubble's Law \\(d = v / H_0\\).</p>
<img src="assets/img/figures/usaaao_fr/q25_usaaao_2020_sol.svg" alt="USAAAO 2020 Q25 Solution — Galaxy Distance from Redshifted H-α Line" class="user-diagram" onclick="window.openImageModal(this)">
<p><strong>Solution:</strong></p>
<p>First determine \\(1 + z\\):</p>
<p>$$ 1 + z = \\frac{\\lambda}{\\lambda_0} = \\frac{814.35}{656.28} = 1.24086 \\implies z = 0.24086 $$</p>
<p>Using the relativistic velocity–redshift formula (standard at moderate \\(z \\sim 0.24\\) in USAAAO):</p>
<p>$$ v = c \\frac{(1 + z)^2 - 1}{(1 + z)^2 + 1} = (2.9979 \\times 10^5\\text{ km/s}) \\frac{(1.24086)^2 - 1}{(1.24086)^2 + 1} = (2.9979 \\times 10^5)\\frac{0.53973}{2.53973} = 63{,}711\\text{ km/s} $$</p>
<p>Applying Hubble's Law with \\(H_0 = 70\\text{ km s}^{-1}\\text{ Mpc}^{-1}\\):</p>
<p>$$ d = \\frac{v}{H_0} = \\frac{63{,}711\\text{ km/s}}{70\\text{ km s}^{-1}\\text{ Mpc}^{-1}} \\approx 910.2\\text{ Mpc} \\approx 910\\text{ Mpc} $$</p>
<p><em>(Note: In a flat \\(\\Lambda\\text{CDM}\\) universe with \\(\\Omega_m = 0.3, \\Omega_\\Lambda = 0.7\\), the comoving distance at \\(z = 0.241\\) is \\(\\approx 968\\text{ Mpc}\\), and the linear approximation \\(cz/H_0\\) gives \\(1032\\text{ Mpc}\\); the official 2020 key specifically uses the relativistic velocity formula to get exactly <strong>910 Mpc</strong>.)</em></p>
<p><strong>Answer: (d)</strong></p>`
    },
    {
        uniqueId: "q26_usaaao_2020",
        id: "Q26",
        competition: "USAAAO",
        year: 2020,
        round: "First Round",
        module: "T12",
        moduleName: "Cosmology and the Structure of the Universe",
        difficultyClass: "easy",
        icon: "bolt",
        difficultyText: "1.5 / 10.0",
        title: "Cosmic Redshift When the Universe Peaked at 1 nm",
        description: `At what redshift would the (average) temperature in the universe have been hot enough to emit 1 nm photons? The current CMB temperature of the universe is 2.73 K.<br><br>
(a) \\(10^9\\) <br>
(b) \\(10^8\\) <br>
(c) \\(10^6\\) <br>
(d) \\(10^4\\) <br>
(e) \\(10^2\\)`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 20px;">Concept: Wien's Displacement Law combined with cosmic blackbody temperature evolution \\(T(z) = T_0(1+z)\\).</p>
<p><strong>Solution:</strong></p>
<p>By Wien's Law, a blackbody spectrum peaks at \\(\\lambda_{\\max} = 1\\text{ nm} = 10^{-9}\\text{ m}\\) at temperature:</p>
<p>$$ T(z) = \\frac{b}{\\lambda_{\\max}} = \\frac{2.898 \\times 10^{-3}\\text{ m}\\cdot\\text{K}}{10^{-9}\\text{ m}} = 2.898 \\times 10^6\\text{ K} $$</p>
<p>Since the cosmic radiation temperature scales as \\(T(z) = T_0(1 + z)\\) with \\(T_0 = 2.73\\text{ K}\\):</p>
<p>$$ 1 + z = \\frac{T(z)}{T_0} = \\frac{2.898 \\times 10^6\\text{ K}}{2.73\\text{ K}} = 1.06 \\times 10^6 \\implies z \\approx 10^6 $$</p>
<p><strong>Answer: (c)</strong></p>`
    },
    {
        uniqueId: "q27_usaaao_2020",
        id: "Q27",
        competition: "USAAAO",
        year: 2020,
        round: "First Round",
        module: "T3",
        moduleName: "Astronomical Instrumentation",
        difficultyClass: "easy",
        icon: "bolt",
        difficultyText: "1.8 / 10.0",
        title: "Event Horizon Telescope Baseline Required to Resolve M87*",
        description: `In April [2019], the Event Horizon Telescope released the first image of the supermassive black hole of M87. The black hole has a diameter of approximately 270 AU and is located at a distance of 16.4 Mpc. At the observed wavelength of 1.3 mm, what is the approximate minimum baseline, or effective diameter, required to image the black hole?<br><br>
(a) \\(2 \\times 10^3\\text{ km}\\) <br>
(b) \\(2 \\times 10^4\\text{ km}\\) <br>
(c) \\(2 \\times 10^5\\text{ km}\\) <br>
(d) \\(2 \\times 10^6\\text{ km}\\) <br>
(e) \\(2 \\times 10^7\\text{ km}\\)`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 20px;">Concept: Very Long Baseline Interferometry (VLBI) angular resolution applied to the Event Horizon Telescope observation of M87*.</p>
<img src="assets/img/figures/usaaao_fr/q27_usaaao_2020_sol.svg" alt="USAAAO 2020 Q27 Solution — Event Horizon Telescope VLBI Baseline for M87*" class="user-diagram" onclick="window.openImageModal(this)">
<p><strong>Solution:</strong></p>
<p>First calculate the angular diameter of M87*'s event horizon (\\(D_{\\text{BH}} = 270\\text{ AU}\\) at \\(d = 16.4\\text{ Mpc} = 1.64 \\times 10^7\\text{ pc}\\)):</p>
<p>$$ \\theta = \\frac{270\\text{ AU}}{1.64 \\times 10^7\\text{ pc}} = 1.646 \\times 10^{-5}\\text{ arcsec} = \\frac{1.646 \\times 10^{-5}}{206{,}264.8}\\text{ rad} = 7.982 \\times 10^{-11}\\text{ rad} $$</p>
<p>Applying the Rayleigh diffraction criterion at \\(\\lambda = 1.3\\text{ mm} = 1.3 \\times 10^{-3}\\text{ m}\\):</p>
<p>$$ B = \\frac{1.22\\lambda}{\\theta} = \\frac{1.22(1.3 \\times 10^{-3}\\text{ m})}{7.982 \\times 10^{-11}\\text{ rad}} = 1.987 \\times 10^7\\text{ m} \\approx 2 \\times 10^4\\text{ km} $$</p>
<p>(Notice this requires an Earth-sized VLBI baseline, which is why the Event Horizon Telescope links radio dishes spanning the globe—and resolved the \\(\\approx 42\\,\\mu\\text{as}\\) photon-ring shadow.)</p>
<p><strong>Answer: (b)</strong></p>`
    },
    {
        uniqueId: "q28_usaaao_2020",
        id: "Q28",
        competition: "USAAAO",
        year: 2020,
        round: "First Round",
        module: "T6",
        moduleName: "Interstellar Medium and Star Formation",
        difficultyClass: "theory",
        icon: "brain",
        difficultyText: "THEORY",
        title: "Why Infrared & Sub-mm Observations Penetrate Interstellar Dust",
        description: `At optical wavelengths, star formation is strongly obscured by dust. Studies of protoplanetary disks therefore usually observe at infrared or sub-millimeter wavelengths. Why are these observations less strongly affected by interstellar dust?<br><br>
(a) Higher angular resolution from interferometers averages out dust effects <br>
(b) The thermal emission of interstellar dust is comparatively less at longer wavelengths <br>
(c) Dust grains scatter shorter wavelengths more efficiently than longer wavelengths <br>
(d) The optical obscuration is a result of atomic transitions not present at longer wavelengths <br>
(e) None of the above`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 20px;">Concept: Wavelength dependence of Mie and Rayleigh scattering by sub-micron interstellar dust grains (interstellar reddening).</p>
<p><strong>Solution:</strong></p>
<p>Typical interstellar dust grains have radii \\(a \\sim 0.01\\text{--}0.5\\,\\mu\\text{m}\\), comparable to optical wavelengths (\\(\\sim 0.5\\,\\mu\\text{m}\\)) but much smaller than infrared and sub-millimeter wavelengths (\\(\\lambda \\gg a\\)). Because scattering cross sections drop steeply once \\(\\lambda \\gg a\\) (scaling as \\(\\sigma \\propto \\lambda^{-1}\\) in the Mie regime and \\(\\lambda^{-4}\\) in the Rayleigh limit), <strong>dust grains scatter and extinguish shorter optical wavelengths far more efficiently than longer infrared/sub-mm wavelengths</strong>, making dusty star-forming cores optically thin in the IR/sub-mm.</p>
<p><strong>Answer: (c)</strong></p>`
    },
    {
        uniqueId: "q29_usaaao_2020",
        id: "Q29",
        competition: "USAAAO",
        year: 2020,
        round: "First Round",
        module: "T3",
        moduleName: "Astronomical Instrumentation",
        difficultyClass: "theory",
        icon: "brain",
        difficultyText: "THEORY",
        title: "Effect of Covering Half of a Telescope Objective Lens",
        description: `A very curious astronomer decided to cover the left half of the objective lens of a telescope with an opaque material. If he points this telescope to a region of the night sky, how will the image generated by this telescope be different from the original image generated by uncovered lenses?<br><br>
(a) The astronomer will only see the right half of the original image. <br>
(b) The astronomer will only see the left half of the original image. <br>
(c) The astronomer will see a blurred image. <br>
(d) The astronomer will see almost the same image, but the stars will look fainter <br>
(e) The image will be completely unchanged.
<img src="assets/img/figures/usaaao_fr/q29_usaaao_2020_desc.svg" alt="USAAAO 2020 Q29 Setup — Half-Covered Telescope Objective Lens" class="user-diagram" onclick="window.openImageModal(this)">`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 20px;">Concept: Image formation by a converging objective lens—every element of the aperture collects rays from the entire field of view.</p>
<img src="assets/img/figures/usaaao_fr/q29_usaaao_2020_sol.svg" alt="USAAAO 2020 Q29 Solution — Multi-Field Ray Trace Through Half-Covered Lens" class="user-diagram" onclick="window.openImageModal(this)">
<p><strong>Solution:</strong></p>
<p>Because parallel light rays from every distant star across the entire field of view strike <em>every</em> portion of the objective lens and are refracted to the same focal point in the focal plane, blocking the left half of the objective does <strong>not</strong> cut off half the field of view. Instead, it halves the light-collecting area (reducing brightness by a factor of 2, or \\(+0.75\\text{ mag}\\), while slightly elongating the diffraction PSF along the obscured axis). Thus the astronomer sees <strong>almost the same full field of view, only fainter</strong>.</p>
<p><strong>Answer: (d)</strong></p>`
    },
    {
        uniqueId: "q30_usaaao_2020",
        id: "Q30",
        competition: "USAAAO",
        year: 2020,
        round: "First Round",
        module: "T3",
        moduleName: "Astronomical Instrumentation",
        difficultyClass: "easy",
        icon: "bolt",
        difficultyText: "1.6 / 10.0",
        title: "Resolving Truck Headlights Through 15×70 Binoculars (Voided / Canceled)",
        description: `<em>[CANCELED ON OFFICIAL EXAM]</em> An astronomer decided to use his 15×70 binoculars to observe the vehicles on a highway. If the distance between the headlights of a truck is equal to 2.10 meters, what is the minimum distance between the truck and the astronomer that would allow him to observe both headlights as a single point? Consider that visible light is centered at a wavelength of 550 nm.<br>
<em>Note: 15×70 binoculars have a magnification of 15 times and an aperture of 70 mm.</em><br><br>
(a) \\(3.4 \\times 10^3\\text{ m}\\) <br>
(b) \\(1.6 \\times 10^4\\text{ m}\\) <br>
(c) \\(4.9 \\times 10^4\\text{ m}\\) <br>
(d) \\(1.1 \\times 10^6\\text{ m}\\) <br>
(e) \\(2.2 \\times 10^6\\text{ m}\\)`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 20px;">Concept: Diffraction limit of a 70 mm binocular objective vs. human-eye visual acuity limit under \\(15\\times\\) magnification.</p>
<img src="assets/img/figures/usaaao_fr/q30_usaaao_2020_sol.svg" alt="USAAAO 2020 Q30 Reference — 15×70 Binocular Resolution Limits (Canceled)" class="user-diagram" onclick="window.openImageModal(this)">
<p><strong>Solution:</strong></p>
<p>Applying the Rayleigh diffraction criterion to the \\(D = 70\\text{ mm} = 0.070\\text{ m}\\) objective at \\(\\lambda = 550\\text{ nm}\\):</p>
<p>$$ \\theta_R = 1.22 \\frac{\\lambda}{D} = 1.22 \\frac{5.5 \\times 10^{-7}\\text{ m}}{0.070\\text{ m}} = 9.586 \\times 10^{-6}\\text{ rad} \\; (1.98'') $$</p>
<p>The distance at which two headlights separated by \\(s = 2.10\\text{ m}\\) merge into an unresolved point is:</p>
<p>$$ d = \\frac{s}{\\theta_R} = \\frac{2.10\\text{ m}}{9.586 \\times 10^{-6}\\text{ rad}} = 2.19 \\times 10^5\\text{ m} = 219\\text{ km} $$</p>
<p><strong>Why Question 30 was officially canceled:</strong> The diffraction-limited distance \\(2.19 \\times 10^5\\text{ m}\\) is absent from the five choices (off by a factor of 10 from choice (e) \\(2.2 \\times 10^6\\text{ m}\\)), and furthermore with only \\(15\\times\\) magnification the human eye's \\(\\sim 1'\\) acuity actually limits practical resolution to \\(\\sim 60''/15 = 4''\\) (\\(d \\approx 1.1 \\times 10^5\\text{ m}\\), also off by a factor of 10 from choice (d)). Consequently, USAAAO canceled Question 30.</p>
<p><strong>Answer: VOIDED / CANCELED ON OFFICIAL EXAM</strong> <em>(Exact Rayleigh limit: \\(2.19 \\times 10^5\\text{ m}\\))</em></p>`
    }
];