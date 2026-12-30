// js/data/usaaao_nao_2019.js
// Complete 2019 USAAAO National Astronomy Olympiad (NAO / Second Round)
// 11 Free-Response Problems: Short (P1–P4, 7 pts each), Medium (P5–P9, 15 pts each), Long (P10–P11, 25 pts each) — 153 points total.

export const usaaao_nao_2019 = [
    {
        uniqueId: "p1_usaaao_nao_2019",
        id: "P1",
        competition: "USAAAO",
        year: 2019,
        round: "NAO / Second Round",
        format: "free-response",
        module: "T12",
        moduleName: "Cosmology and the Structure of the Universe",
        difficultyClass: "medium",
        icon: "fire",
        difficultyText: "5.2 / 10.0",
        title: "Baryonic Matter Density at Big Bang Nucleosynthesis (Short Q1)",
        description: `<p><span class="nao-points-tag">[Short Q1 · 7 points]</span> Assuming that the present density of baryonic matter is \\(\\rho_{b0} = 4.17 \\times 10^{-28}\\text{ kg m}^{-3}\\), what was the density of baryonic matter at the time of Big Bang nucleosynthesis (when \\(T \\sim 10^{10}\\text{ K}\\))? Assume the present temperature, \\(T_0\\), to be \\(2.7\\text{ K}\\).</p>`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 16px;">Concept: Cosmological scaling of non-relativistic baryonic matter density (\\(\\rho_b \\propto a^{-3}\\)) and blackbody radiation temperature (\\(T \\propto a^{-1}\\)) with the cosmic scale factor \\(a\\).</p>
<img src="assets/img/figures/usaaao_nao/p1_usaaao_nao_2019_sol.svg" alt="USAAAO NAO 2019 Q1 — Cosmic Baryon Density Scaling to BBN (21.2 kg/m³)" class="user-diagram" onclick="window.openImageModal(this)">
<p><strong>Step 1: Relate Baryon Density to Temperature via the Scale Factor</strong></p>
<p>As the universe expands with scale factor \\(a\\) (normalized to \\(a_0 = 1\\) today), total baryon number is conserved in a comoving volume \\(V \\propto a^3\\), so the baryonic mass density scales as:</p>
<p>$$ \\rho_b(a) = \\rho_{b0}\\,a^{-3} $$</p>
<p>Meanwhile, the wavelength of background photons stretches proportionally to \\(a\\), so the radiation temperature scales inversely with the scale factor:</p>
<p>$$ T(a) = \\frac{T_0}{a} \\implies \\frac{1}{a} = \\frac{T(a)}{T_0} $$</p>
<p><strong>Step 2: Substitute and Evaluate at Big Bang Nucleosynthesis</strong></p>
<p>Eliminating \\(a\\) gives \\(\\rho_b(T) = \\rho_{b0}\\left(\\frac{T}{T_0}\\right)^3\\). Substituting \\(\\rho_{b0} = 4.17 \\times 10^{-28}\\text{ kg m}^{-3}\\), \\(T_{\\text{BBN}} = 10^{10}\\text{ K}\\), and \\(T_0 = 2.7\\text{ K}\\):</p>
<p>$$ \\rho_{b,\\text{BBN}} = (4.17 \\times 10^{-28}\\text{ kg m}^{-3}) \\left(\\frac{10^{10}\\text{ K}}{2.7\\text{ K}}\\right)^3 = (4.17 \\times 10^{-28})(5.0805 \\times 10^{28}) \\approx \\mathbf{21.2\\text{ kg m}^{-3}} \\quad (\\approx \\mathbf{21\\text{ kg m}^{-3}}) $$</p>`
    },
    {
        uniqueId: "p2_usaaao_nao_2019",
        id: "P2",
        competition: "USAAAO",
        year: 2019,
        round: "NAO / Second Round",
        format: "free-response",
        module: "T1",
        moduleName: "Positional Astronomy and Celestial Mechanics",
        difficultyClass: "medium",
        icon: "fire",
        difficultyText: "6.4 / 10.0",
        title: "Supermoon Total Lunar Eclipse Duration (Short Q2)",
        description: `<p><span class="nao-points-tag">[Short Q2 · 7 points]</span> On the night of January 21st, 2019, there was a total lunar eclipse during a supermoon. At the time, the Moon was close to perigee, at a distance of \\(351{,}837\\text{ km}\\) from the Earth, which was \\(1.4721 \\times 10^8\\text{ km}\\) from the Sun. The gamma (\\(\\gamma\\)) of a lunar eclipse refers to the closest distance between the center of the Moon and the center of the shadow, expressed as a fraction of the Earth's radius. For this eclipse, \\(\\gamma = 0.3684\\). Given this information, find the closest estimate for the duration of totality of the eclipse.</p>
<img src="assets/img/figures/usaaao_nao/p2_usaaao_nao_2019_desc.svg" alt="USAAAO NAO 2019 Q2 — Sun–Earth–Moon Umbral Shadow Cone Setup" class="user-diagram" onclick="window.openImageModal(this)">`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 16px;">Concept: Umbral shadow cone geometry, chord length for full immersion of the lunar disk (accounting for both lunar radius and impact parameter \\(\\gamma R_\\oplus\\)), and relative synodic speed of the Moon across Earth's moving shadow via the vis-viva equation.</p>
<img src="assets/img/figures/usaaao_nao/p2_usaaao_nao_2019_sol.svg" alt="USAAAO NAO 2019 Q2 — Exact Umbra Cross-Section &amp;amp; Totality Chord (59.4 min)" class="user-diagram" onclick="window.openImageModal(this)">
<p><strong>Step 1: Radius of Earth's Umbra at the Moon's Distance</strong></p>
<p>Using standard constants \\(R_\\odot = 695{,}700\\text{ km}\\), \\(R_\\oplus = 6371\\text{ km}\\), \\(R_M = 1737\\text{ km}\\), \\(a_M = 384{,}399\\text{ km}\\), \\(a_\\oplus = 1.4960 \\times 10^8\\text{ km}\\), \\(M_\\oplus = 5.972 \\times 10^{24}\\text{ kg}\\), and \\(M_\\odot = 1.989 \\times 10^{30}\\text{ kg}\\). By similar triangles for Earth's conical shadow tapering toward the apex:</p>
<p>$$ r_{\\text{umbra}} = R_\\oplus - \\frac{R_\\odot - R_\\oplus}{d_{\\oplus\\odot}}\\,d_{M} = 6371 - \\frac{695{,}700 - 6371}{1.4721 \\times 10^8}(351{,}837) = 4723.5\\text{ km} $$</p>
<p><strong>Step 2: Path Length of the Moon's Center During Totality</strong></p>
<p>Totality occurs only while the <em>entire</em> lunar disk (radius \\(R_M = 1737\\text{ km}\\)) lies inside the umbra, meaning the Moon's center must stay within a circle of radius \\(r_{\\text{umbra}} - R_M = 2986.5\\text{ km}\\) around the shadow axis. Since the closest approach is \\(b = \\gamma R_\\oplus = 0.3684 \\times 6371 = 2347.1\\text{ km}\\), the chord traversed during totality is:</p>
<p>$$ d_{\\text{tot}} = 2\\sqrt{(r_{\\text{umbra}} - R_M)^2 - (\\gamma R_\\oplus)^2} = 2\\sqrt{(2986.5)^2 - (2347.1)^2} = 3693.4\\text{ km} $$</p>
<p><strong>Step 3: Velocity of the Moon Relative to Earth's Umbra</strong></p>
<p>From the vis-viva equation, the Moon's orbital speed around Earth at \\(d_M = 351{,}837\\text{ km}\\) is:</p>
<p>$$ v_M = \\sqrt{G M_\\oplus \\left(\\frac{2}{d_M} - \\frac{1}{a_M}\\right)} = \\sqrt{(6.674 \\times 10^{-11})(5.972 \\times 10^{24})\\left(\\frac{2}{3.51837 \\times 10^8} - \\frac{1}{3.84399 \\times 10^8}\\right)} = 1.1085\\text{ km/s} $$</p>
<p>Similarly, Earth's orbital speed around the Sun at \\(d_{\\oplus\\odot} = 1.4721 \\times 10^8\\text{ km}\\) is:</p>
<p>$$ v_\\oplus = \\sqrt{G M_\\odot \\left(\\frac{2}{d_{\\oplus\\odot}} - \\frac{1}{a_\\oplus}\\right)} = 30.269\\text{ km/s} $$</p>
<p>Because the shadow axis rotates at Earth's angular orbital speed \\(\\omega_\\oplus = v_\\oplus / d_{\\oplus\\odot}\\), the linear velocity of the umbra at the Moon's distance (in the same prograde direction as the Moon's orbit) is:</p>
<p>$$ v_{\\text{umbra}} = v_\\oplus \\frac{d_M}{d_{\\oplus\\odot}} = 30.269 \\times \\frac{351{,}837}{1.4721 \\times 10^8} = 0.0723\\text{ km/s} $$</p>
<p>Therefore, the speed of the Moon relative to the umbra is \\(v_{\\text{rel}} = v_M - v_{\\text{umbra}} = 1.1085 - 0.0723 = 1.0362\\text{ km/s}\\).</p>
<p><strong>Step 4: Duration of Totality</strong></p>
<p>$$ t_{\\text{totality}} = \\frac{d_{\\text{tot}}}{v_{\\text{rel}}} = \\frac{3693.4\\text{ km}}{1.0362\\text{ km/s}} = 3564.4\\text{ s} \\approx \\mathbf{59.4\\text{ minutes}} $$</p>
<p><em>(Using the exact two-body mass \\(M_\\oplus + M_M\\) in \\(v_M\\) gives \\(59.0\\text{ min}\\); note also that Earth's atmospheric enlargement of the umbra by \\(\\sim 2\\%\\) slightly extends the true observed totality to \\(\\approx 62\\text{ min}\\).)</em></p>`
    },
    {
        uniqueId: "p3_usaaao_nao_2019",
        id: "P3",
        competition: "USAAAO",
        year: 2019,
        round: "NAO / Second Round",
        format: "free-response",
        module: "T1",
        moduleName: "Positional Astronomy and Celestial Mechanics",
        difficultyClass: "medium",
        icon: "fire",
        difficultyText: "5.4 / 10.0",
        title: "Rising & Setting Symmetry of Two Stars (Short Q3)",
        description: `<p><span class="nao-points-tag">[Short Q3 · 7 points]</span> You are in the northern hemisphere and are observing the rise of star A with declination \\(\\delta = -8^\\circ\\), and at the same time a star B with declination \\(\\delta = +16^\\circ\\) is setting. What will happen first: the next setting of star A or the rising of star B?</p>
<img src="assets/img/figures/usaaao_nao/p3_usaaao_nao_2019_desc.svg" alt="USAAAO NAO 2019 Q3 — Star A Rising &amp;amp; Star B Setting Setup" class="user-diagram" onclick="window.openImageModal(this)">`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 16px;">Concept: Diurnal arcs on the celestial sphere — comparing the time spent above the horizon by a southern star (\\(\\delta_A = -8^\\circ\\)) to the time spent below the horizon by a northern star (\\(\\delta_B = +16^\\circ\\)).</p>
<img src="assets/img/figures/usaaao_nao/p3_usaaao_nao_2019_sol.svg" alt="USAAAO NAO 2019 Q3 — Antipodal Symmetry &amp;amp; Diurnal Arc Proof" class="user-diagram" onclick="window.openImageModal(this)">
<p><strong>Method 1: Antipodal Point Symmetry</strong></p>
<p>Let \\(A'\\) be the antipodal point on the celestial sphere directly opposite to star \\(A\\). Because \\(A\\) has declination \\(\\delta_A = -8^\\circ\\), its antipode \\(A'\\) has declination \\(\\delta_{A'} = +8^\\circ\\). Whenever \\(A\\) rises, \\(A'\\) sets; and whenever \\(A\\) sets, \\(A'\\) rises. Therefore, the time from \\(A\\)'s rising to \\(A\\)'s next setting (\\(t_{\\text{up},A}\\)) is strictly equal to the time \\(A'\\) spends below the horizon (\\(t_{\\text{down},A'}\\)).</p>
<p>At the initial moment, both \\(A'\\) (\\(\\delta = +8^\\circ\\)) and star \\(B\\) (\\(\\delta = +16^\\circ\\)) are setting simultaneously. In the northern hemisphere (\\(\\phi > 0\\)), stars with higher positive declination spend <em>more</em> time above the horizon and correspondingly <em>less</em> time below the horizon. Since \\(\\delta_B = +16^\\circ > +8^\\circ = \\delta_{A'}\\), star \\(B\\) spends less time below the horizon than \\(A'\\), so \\(B\\) rises before \\(A'\\) rises (i.e., before \\(A\\) sets).</p>
<p><strong>Method 2: Explicit Diurnal-Arc Formula</strong></p>
<p>For any star of declination \\(\\delta\\) observed from northern latitude \\(\\phi > 0\\), the semi-diurnal hour angle \\(H_0\\) at rising/setting satisfies \\(\\cos H_0 = -\\tan\\phi\\tan\\delta\\):</p>
<ul>
<li>Time star \\(A\\) spends above the horizon: \\(\\Delta H_A = 2 H_{0,A} = 2\\arccos(-\\tan\\phi\\tan(-8^\\circ)) = 2\\arccos(+\\tan\\phi\\tan 8^\\circ)\\).</li>
<li>Time star \\(B\\) spends below the horizon: \\(\\Delta H_B = 2(\\pi - H_{0,B}) = 2\\arccos(-\\cos H_{0,B}) = 2\\arccos(+\\tan\\phi\\tan 16^\\circ)\\).</li>
</ul>
<p>Because \\(\\tan\\phi > 0\\) and \\(\\tan 16^\\circ > \\tan 8^\\circ\\), we have \\(\\tan\\phi\\tan 16^\\circ > \\tan\\phi\\tan 8^\\circ\\). Since \\(\\arccos(x)\\) is strictly decreasing, \\(\\Delta H_B < \\Delta H_A\\). (Note: if \\(\\phi > 74^\\circ\\), star \\(B\\) is circumpolar and never sets; the problem's premise that \\(B\\) sets guarantees \\(0 < \\phi < 74^\\circ\\).)</p>
<p><strong>Conclusion:</strong> <strong>Star B will rise first</strong> (before star A sets).</p>`
    },
    {
        uniqueId: "p4_usaaao_nao_2019",
        id: "P4",
        competition: "USAAAO",
        year: 2019,
        round: "NAO / Second Round",
        format: "free-response",
        module: "T5",
        moduleName: "Stellar Structure and Atmospheres",
        difficultyClass: "medium",
        icon: "fire",
        difficultyText: "5.8 / 10.0",
        title: "Hydrostatic Pressure Gradient for a Non-Uniform Star (Short Q4)",
        description: `<p><span class="nao-points-tag">[Short Q4 · 7 points]</span> Consider a star with mass \\(M\\) and radius \\(R\\). The star's density varies as a function of radius \\(r\\) according to the equation \\(\\rho(r) = \\rho_{\\text{center}}\\left(1 - \\sqrt{\\frac{r}{R}}\\right)\\), where \\(\\rho_{\\text{center}}\\) is the density at the center of the star. Derive an expression for \\(\\frac{dP}{dr}\\) in terms of \\(G\\), \\(M\\), \\(R\\), and \\(r\\), where \\(P\\) is the pressure at a given radius \\(r\\).</p>`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 16px;">Concept: Integrating the mass continuity equation for a power-law density profile and applying stellar hydrostatic equilibrium.</p>
<img src="assets/img/figures/usaaao_nao/p4_usaaao_nao_2019_sol.svg" alt="USAAAO NAO 2019 Q4 — Exact Non-Uniform Star Profiles (ρ, m, |dP/dr|)" class="user-diagram" onclick="window.openImageModal(this)">
<p><strong>Step 1: Enclosed Mass Profile \\(m(r)\\)</strong></p>
<p>Integrating the spherical mass continuity equation \\(dm = 4\\pi r^2 \\rho(r)\\,dr\\) from the center to radius \\(r\\):</p>
<p>$$ m(r) = \\int_0^r 4\\pi r'^2 \\rho_{\\text{center}}\\left(1 - \\frac{r'^{1/2}}{R^{1/2}}\\right) dr' = 4\\pi \\rho_{\\text{center}}\\left[\\frac{r'^3}{3} - \\frac{2}{7}\\frac{r'^{7/2}}{R^{1/2}}\\right]_0^r = \\frac{4\\pi \\rho_{\\text{center}} r^3}{21}\\left(7 - 6\\sqrt{\\frac{r}{R}}\\right) $$</p>
<p><strong>Step 2: Express Central Density \\(\\rho_{\\text{center}}\\) in Terms of \\(M\\) and \\(R\\)</strong></p>
<p>Setting \\(m(R) = M\\) yields:</p>
<p>$$ M = \\frac{4\\pi \\rho_{\\text{center}} R^3}{21}(7 - 6) = \\frac{4\\pi \\rho_{\\text{center}} R^3}{21} \\implies \\rho_{\\text{center}} = \\frac{21 M}{4\\pi R^3} $$</p>
<p>Substituting back into \\(m(r)\\) gives the remarkably clean enclosed mass \\(m(r) = M\\left(\\frac{r}{R}\\right)^3\\left(7 - 6\\sqrt{\\frac{r}{R}}\\right)\\).</p>
<p><strong>Step 3: Apply Hydrostatic Equilibrium</strong></p>
<p>Substituting \\(\\rho(r)\\) and \\(m(r)\\) into \\(\\frac{dP}{dr} = -\\frac{G m(r) \\rho(r)}{r^2}\\):</p>
<p>$$ \\frac{dP}{dr} = -\\frac{G}{r^2} \\cdot M\\frac{r^3}{R^3}\\left(7 - 6\\sqrt{\\frac{r}{R}}\\right) \\cdot \\frac{21 M}{4\\pi R^3}\\left(1 - \\sqrt{\\frac{r}{R}}\\right) $$</p>
<p>Expanding \\(\\left(7 - 6\\sqrt{\\frac{r}{R}}\\right)\\left(1 - \\sqrt{\\frac{r}{R}}\\right) = 7 - 13\\sqrt{\\frac{r}{R}} + 6\\frac{r}{R}\\), we obtain:</p>
<p>$$ \\mathbf{\\frac{dP}{dr} = -\\frac{21 G M^2 r}{4\\pi R^6}\\left(7 - 13\\sqrt{\\frac{r}{R}} + 6\\frac{r}{R}\\right)} $$</p>`
    },
    {
        uniqueId: "p5_usaaao_nao_2019",
        id: "P5",
        competition: "USAAAO",
        year: 2019,
        round: "NAO / Second Round",
        format: "free-response",
        module: "T1",
        moduleName: "Positional Astronomy and Celestial Mechanics",
        difficultyClass: "hard",
        icon: "fire",
        difficultyText: "7.4 / 10.0",
        title: "Hoover Dam Star Map: Axial Precession, Interferometry & Anti-Precession Thrusters (Medium Q5)",
        description: `<p><span class="nao-points-tag">[Medium Q5 · 15 points]</span> An alien spaceship from the planet Kepler-62f is in search of a rocky planet for a remote base. They're attracted to Earth because of a fortunate coincidence: its axis of rotation points directly at their home planet. That means they can have uninterrupted communication with home by planting fixed transmitters on the North Pole. But first, they need to find out if Earth's axis will always point in the same direction or if it undergoes precession. They can't know without years of observation, so they hope that we, its now-extinct intelligence, have left behind the answer.</p>
<p>While orbiting Earth, they see a few remarkable structures, including the Hoover Dam in Nevada. Zooming in on the dam, a colorful plaza with peculiar markings on its floor catches their attention. Descending on the plaza, they realize the markings are a map of the sky when the dam was built, left to indicate the date to posterity. Figure 1 is an overhead architectural map of this plaza. The center-point depicts the north ecliptic pole, and the large circle represents the path of the Earth's axis throughout its counter-clockwise precession. As they interpret the map, they're dismayed to realize that their star has not been and will not be Earth's north star for very long.</p>
<div style="text-align: center; margin: 16px 0;"><img src="assets/img/USAAAO_NAO_2019/P5_fig1_USAAAO_NAO_2019.jpeg" class="problem-diagram" onclick="window.openImageModal(this)" alt="Overhead architectural plan of the Hoover Dam plaza showing the North Ecliptic Pole, Polaris, Kepler-62f, and counter-clockwise angle 167.6 degrees"></div>
<p>For the purpose of this question, assume that the Earth's axial tilt is a constant \\(i = 23.5^\\circ\\) and its axis precesses at a constant rate.</p>
<p class="nao-subpart"><strong>(a)</strong> Using the values on the map, and knowing that the aliens used carbon-aging to determine that the dam is \\(12{,}000\\) years old, find all possible values for the period of Earth's axial precession.</p>
<p class="nao-subpart"><strong>(b)</strong> Using the most optimistic answer (longest period) from part (a), calculate how many arcseconds the Earth's axis precesses each day. Use the period you calculate here in the next two sections.</p>
<p class="nao-subpart"><strong>(c)</strong> If they hadn't been lucky enough to come across the star map and decided to build a radio interferometer to observe the movement of the celestial pole over the course of \\(30\\text{ days}\\) instead, how many kilometers would the baseline of their telescope array have to be, assuming it operated at a \\(20\\text{ cm}\\) wavelength?</p>
<p class="nao-subpart"><strong>(d)</strong> As a last resort, to keep Earth's axis fixed, the aliens decide to counter the forces that cause the Earth's precession by building giant nuclear thrusters on the Earth's surface. Assume Earth's precession is caused by external forces alone and calculate the average force (in \\(\\text{kN}\\)) that a strategically positioned thruster would have to exert to counter them.</p>`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 16px;">Concept: Multi-cycle precession phase ambiguity, small-circle angular motion of the North Celestial Pole (\\(2\\pi\\sin i\\)), radio interferometric baseline resolution (\\(\\theta \\approx \\lambda/D\\)), and rigid-body gyroscopic torque \\(\\vec{\\tau} = d\\vec{L}/dt\\).</p>
<img src="assets/img/figures/usaaao_nao/p5_usaaao_nao_2019_sol.svg" alt="USAAAO NAO 2019 Q5 — Axial Precession Circle (i = 23.5°) &amp;amp; Gyroscopic Torque" class="user-diagram" onclick="window.openImageModal(this)">
<p><strong>Part (a): All Possible Precession Periods</strong></p>
<p>From Figure 1, the North Celestial Pole moved counter-clockwise around the North Ecliptic Pole from Polaris to Kepler-62f by an angle \\(\\theta_0 = 167.6^\\circ\\) modulo full \\(360^\\circ\\) revolutions over \\(t = 12{,}000\\text{ yr}\\). Thus the total precession angle is \\(\\theta_{\\text{total}} = 167.6^\\circ + 360^\\circ n\\) for any non-negative integer \\(n = 0, 1, 2, \\dots\\), giving all possible precession periods:</p>
<p>$$ P_p = \\frac{360^\\circ}{\\theta_{\\text{total}}}\\,t = \\mathbf{\\frac{360^\\circ \\times 12{,}000\\text{ yr}}{167.6^\\circ + 360^\\circ n}} \\qquad (n = 0, 1, 2, \\dots) $$</p>
<ul>
<li>\\(n = 0\\): \\(P_p = \\mathbf{25{,}776\\text{ yr}}\\)</li>
<li>\\(n = 1\\): \\(P_p = \\mathbf{8{,}188\\text{ yr}}\\)</li>
<li>\\(n = 2\\): \\(P_p = \\mathbf{4{,}867\\text{ yr}}\\)</li>
<li>\\(n = 3\\): \\(P_p = \\mathbf{3{,}463\\text{ yr}}\\), and so on.</li>
</ul>
<p><strong>Part (b): Daily Angular Motion of Earth's Axis on the Sky</strong></p>
<p>Taking the longest period \\(P_p = 25{,}775.7\\text{ yr}\\), the Earth's rotation axis traces a <em>small circle</em> of angular radius \\(i = 23.5^\\circ\\) around the North Ecliptic Pole. The total angular path length traversed on the celestial sphere in one full precession period is \\(2\\pi\\sin i\\) radians (not \\(2\\pi\\)!). Dividing by \\(P_p \\times 365.25\\text{ days/yr}\\) and converting to arcseconds (\\(206{,}264.8''/\\text{rad}\\)):</p>
<p>$$ \\frac{d\\theta_{\\text{sky}}}{dt} = \\frac{2\\pi \\sin(23.5^\\circ) \\times 206{,}264.8''}{25{,}775.7 \\times 365.25\\text{ days}} = \\mathbf{0.0549''\\text{ per day}} $$</p>
<p><em>(Note: using \\(365\\text{ days/yr}\\) also gives \\(0.0549''/\\text{day}\\); the official solution sheet contains a slight rounding typo of \\(0.052''/\\text{day}\\) in part (b) while using \\(0.0552''/\\text{day}\\) in part (d).)</em></p>
<p><strong>Part (c): Required Radio Interferometer Baseline</strong></p>
<p>Over \\(\\Delta t = 30\\text{ days}\\), the pole shifts across the sky by:</p>
<p>$$ \\Delta\\theta = 30 \\times 0.0549'' = 1.647'' = 7.984 \\times 10^{-6}\\text{ rad} $$</p>
<p>Using the interferometric angular resolution criterion \\(\\Delta\\theta \\approx \\frac{\\lambda}{D}\\) at \\(\\lambda = 0.20\\text{ m}\\):</p>
<p>$$ D = \\frac{\\lambda}{\\Delta\\theta} = \\frac{0.20\\text{ m}}{7.984 \\times 10^{-6}\\text{ rad}} \\approx \\mathbf{25.0\\text{ km}} $$</p>
<p><em>(Using the Rayleigh factor \\(1.22\\lambda/D\\) gives \\(30.6\\text{ km}\\); either criterion is standard.)</em></p>
<p><strong>Part (d): Thruster Force Required to Halt Precession</strong></p>
<p>To prevent Earth's spin angular momentum vector \\(\\vec{L}\\) from changing direction, the thruster must apply a counter-torque \\(\\vec{\\tau} = \\vec{r} \\times \\vec{F}\\) equal in magnitude to the rate of change of \\(\\vec{L}\\). Because \\(\\vec{L}\\) rotates along a cone of half-angle \\(i\\) at angular rate \\(\\Omega_p = 2\\pi/P_p\\), the tip of the unit axis vector moves at rate \\(\\frac{d\\theta_{\\text{sky}}}{dt} = \\Omega_p \\sin i\\), so:</p>
<p>$$ \\left|\\frac{d\\vec{L}}{dt}\\right| = L\\,\\Omega_p\\sin i = I_\\oplus \\omega_\\oplus \\frac{d\\theta_{\\text{sky}}}{dt} $$</p>
<p>Placing the thruster tangentially at a surface lever arm \\(r = R_\\oplus = 6.371 \\times 10^6\\text{ m}\\) maximizes torque per unit force (\\(|\\vec{\\tau}| = R_\\oplus F\\)). Using Earth's actual polar moment of inertia \\(I_\\oplus = 8.01 \\times 10^{37}\\text{ kg m}^2\\) (i.e., \\(0.3307\\,M_\\oplus R_\\oplus^2\\)), sidereal spin rate \\(\\omega_\\oplus = \\frac{2\\pi}{86164.1\\text{ s}} = 7.292 \\times 10^{-5}\\text{ rad/s}\\), and \\(\\frac{d\\theta_{\\text{sky}}}{dt} = \\frac{0.0549''}{86400\\text{ s}} = 3.080 \\times 10^{-12}\\text{ rad/s}\\):</p>
<p>$$ F = \\frac{I_\\oplus \\omega_\\oplus \\,(d\\theta_{\\text{sky}}/dt)}{R_\\oplus} = \\frac{(8.01 \\times 10^{37})(7.292 \\times 10^{-5})(3.080 \\times 10^{-12})}{6.371 \\times 10^6} = 2.824 \\times 10^{15}\\text{ N} = \\mathbf{2.82 \\times 10^{12}\\text{ kN}} $$</p>
<p><em>(Assuming a uniform-density sphere \\(I = \\frac{2}{5}M_\\oplus R_\\oplus^2 = 9.70 \\times 10^{37}\\text{ kg m}^2\\) yields \\(3.42 \\times 10^{12}\\text{ kN}\\).)</em></p>`
    },
    {
        uniqueId: "p6_usaaao_nao_2019",
        id: "P6",
        competition: "USAAAO",
        year: 2019,
        round: "NAO / Second Round",
        format: "free-response",
        module: "T9",
        moduleName: "Planetary Systems and Formation",
        difficultyClass: "medium",
        icon: "fire",
        difficultyText: "6.6 / 10.0",
        title: "Spitzer Full-Phase Light Curve of Hot Jupiter HD 189733b (Medium Q6)",
        description: `<p><span class="nao-points-tag">[Medium Q6 · 15 points]</span> Figure 2 shows a full-phase light curve ("phase curve") of the exoplanet HD 189733b taken by the Spitzer Space Telescope. Use this figure to answer the following questions. The star HD 189733 has an effective temperature of \\(4785\\text{ K}\\) and a radius of \\(0.805\\) Solar radii.</p>
<div style="text-align: center; margin: 16px 0;"><img src="assets/img/USAAAO_NAO_2019/P6_fig1_USAAAO_NAO_2019.jpeg" class="problem-diagram" onclick="window.openImageModal(this)" alt="Spitzer full-phase light curve of HD 189733b showing primary transit near phase 0 and secondary eclipses plus thermal phase variation near phase ±0.5"></div>
<p class="nao-subpart"><strong>(a)</strong> Use the depth of the planet's transit to estimate the radius of HD 189733b, in Jupiter radii.</p>
<p class="nao-subpart"><strong>(b)</strong> Use the depth of the eclipse of the planet by the host star to estimate the ratio of the flux of the planet HD 189733b to that of the host star HD 189733.</p>
<p class="nao-subpart"><strong>(c)</strong> HD 189733b is so close-in to its host star that it is expected to be tidally locked. Use the phase curve to estimate the ratio of the dayside flux emitted by the planet to the nightside flux emitted by the planet.</p>
<p class="nao-subpart"><strong>(d)</strong> This phase curve also noticeably has a phase curve offset, that is, the maximum in planet and star flux does not occur exactly at secondary eclipse. What process that occurs in a planetary atmosphere could cause such a phase curve offset?</p>`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 16px;">Concept: Exoplanet transit photometry, infrared secondary-eclipse occultation depth, dayside-to-nightside thermal emission contrast, and equatorial super-rotating atmospheric jets.</p>
<img src="assets/img/figures/usaaao_nao/p6_usaaao_nao_2019_sol.svg" alt="USAAAO NAO 2019 Q6 — HD 189733b Orbital Phase Wheel &amp;amp; Eastward Hotspot" class="user-diagram" onclick="window.openImageModal(this)">
<p><strong>Part (a): Planet Radius from Primary Transit Depth</strong></p>
<p>From the top panel of Figure 2, at primary transit (orbital phase \\(0.0\\)), the relative flux drops from \\(\\approx 1.000\\) to \\(\\approx 0.975\\), giving a transit depth of \\(\\delta_{\\text{tr}} \\approx 0.025\\). Ignoring limb darkening and the tiny planetary thermal contribution, the blocked fraction equals the ratio of projected areas:</p>
<p>$$ \\delta_{\\text{tr}} = \\left(\\frac{R_p}{R_s}\\right)^2 \\implies R_p = R_s\\sqrt{\\delta_{\\text{tr}}} $$</p>
<p>Substituting \\(R_s = 0.805\\,R_\\odot = 0.805 \\times 6.957 \\times 10^8\\text{ m} = 5.600 \\times 10^8\\text{ m}\\):</p>
<p>$$ R_p = (5.600 \\times 10^8\\text{ m})\\sqrt{0.025} = 8.855 \\times 10^7\\text{ m} $$</p>
<p>Converting to Jupiter radii (mean \\(R_J = 6.991 \\times 10^7\\text{ m}\\); equatorial \\(7.149 \\times 10^7\\text{ m}\\); official key uses \\(6.91 \\times 10^7\\text{ m}\\)):</p>
<p>$$ R_p \\approx \\mathbf{1.27\\,R_J} \\quad (\\text{official key: } \\mathbf{1.28\\,R_J}) $$</p>
<p><strong>Part (b): Planet-to-Star Flux Ratio from Secondary Eclipse</strong></p>
<p>During secondary eclipse (orbital phase \\(\\pm 0.5\\)), the planet passes behind the host star so only the stellar flux \\(F_s\\) is observed. From the zoomed bottom panel of Figure 2, the baseline at the bottom of secondary eclipse sits at \\(F_s \\approx 0.9985\\), while just outside secondary eclipse the combined flux is \\(F_s + F_{p,\\text{day}} \\approx 1.0005\\), giving an eclipse depth \\(\\Delta F_{\\text{ecl}} \\approx 0.0020\\). Thus:</p>
<p>$$ \\frac{F_p}{F_s} = \\frac{\\Delta F_{\\text{ecl}}}{F_{\\text{bottom}}} = \\frac{0.0020}{0.9985} \\approx \\mathbf{2.0 \\times 10^{-3}} $$</p>
<p><strong>Part (c): Dayside-to-Nightside Planetary Flux Ratio</strong></p>
<p>Subtracting the pure stellar baseline (\\(F_s = 0.9985\\) measured at secondary eclipse) from the total system light curve isolates the planet's own thermal emission across orbital phase:</p>
<ul>
<li><strong>Dayside maximum</strong> (near phase \\(\\pm 0.4\\text{–}0.5\\)): total flux \\(\\approx 1.0005 \\implies F_{p,\\text{day}} \\approx 1.0005 - 0.9985 = 2.0 \\times 10^{-3}\\).</li>
<li><strong>Nightside minimum</strong> (just outside primary transit near phase \\(0.0\\)): total flux \\(\\approx 0.9996 \\implies F_{p,\\text{night}} \\approx 0.9996 - 0.9985 = 1.1 \\times 10^{-3}\\).</li>
</ul>
<p>Taking their ratio:</p>
<p>$$ \\frac{F_{p,\\text{day}}}{F_{p,\\text{night}}} = \\frac{2.0 \\times 10^{-3}}{1.1 \\times 10^{-3}} \\approx \\mathbf{1.8} $$</p>
<p><strong>Part (d): Physical Origin of the Phase Curve Offset</strong></p>
<p>Because HD 189733b is tidally locked, permanent stellar irradiation of the substellar point creates a huge horizontal pressure and temperature gradient between the dayside and nightside. This drives strong <strong>atmospheric circulation (super-rotating eastward equatorial winds/jets)</strong> that advects the hottest gas eastward away from the substellar point before it can radiate away its heat. As a result, the brightest thermal hemisphere faces Earth slightly <em>before</em> secondary eclipse (around orbital phase \\(\\approx 0.4\\)).</p>`
    },
    {
        uniqueId: "p7_usaaao_nao_2019",
        id: "P7",
        competition: "USAAAO",
        year: 2019,
        round: "NAO / Second Round",
        format: "free-response",
        module: "T8",
        moduleName: "Stellar Remnants and General Relativity",
        difficultyClass: "hard",
        icon: "fire",
        difficultyText: "7.5 / 10.0",
        title: "Polytropic Mass–Radius Scaling, Hawking Evaporation & Minimal Black Holes (Medium Q7)",
        description: `<p><span class="nao-points-tag">[Medium Q7 · 15 points]</span></p>
<p class="nao-subpart"><strong>(a) Mass–Radius Relation:</strong> Stellar physics often involves guessing the equation of state for stars, which is typically a relation between the pressure \\(P\\) and the density \\(\\rho\\). A family of such guesses are known as polytropes and go as follows:</p>
<p>$$ P = K\\rho^\\gamma $$</p>
<p>where \\(K\\) is a constant and the exponent \\(\\gamma\\) is fixed to match a certain pressure and core temperature of a star. Given this, show that one can obtain a crude power-law scaling between the mass \\(M\\) of a polytropic star and its radius \\(R\\) of the form \\(M \\propto R^\\alpha\\). Find the exponent \\(\\alpha\\) for polytropic stars (justify all steps in your argument). Also, indicate the exponent \\(\\gamma\\) for which the mass is independent of the radius \\(R\\). <em>Bonus:</em> Why is this case interesting?</p>
<p class="nao-subpart"><strong>(b) Black Holes as Blackbodies:</strong> The mass–radius relation for ideal non-rotating, uncharged black holes is known from relativity to be</p>
<p>$$ R = \\frac{2GM}{c^2} $$</p>
<p>Moreover, Stephen Hawking showed that a black hole behaves like a blackbody, where its temperature (known as the Hawking temperature) is given by</p>
<p>$$ T = \\frac{\\hbar c^3}{8\\pi k_B G M} $$</p>
<p>Given this information, show that the lifetime of a black hole (justify this phrase!) \\(t_*\\) scales with its mass \\(M\\) as</p>
<p>$$ t_* \\propto M^\\beta $$</p>
<p>where you should find the exponent \\(\\beta\\).</p>
<p class="nao-subpart"><strong>(c) Minimal Black Holes:</strong> Using the information of the previous part, and Wien's displacement law, estimate the smallest possible mass of a black hole. State any possible flaws with this estimate.</p>`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 16px;">Concept: Scaling analysis of hydrostatic polytropes (Chandrasekhar limit at \\(\\gamma = 4/3\\)), Stefan–Boltzmann Hawking radiation evaporation lifetime (\\(t_* \\propto M^3\\)), and Planck-scale breakdown of semiclassical black-hole thermodynamics.</p>
<img src="assets/img/figures/usaaao_nao/p7_usaaao_nao_2019_sol.svg" alt="USAAAO NAO 2019 Q7 — Polytropic Scaling α(γ) &amp;amp; Hawking Evaporation Lifetime" class="user-diagram" onclick="window.openImageModal(this)">
<p><strong>Part (a): Polytropic Mass–Radius Scaling</strong></p>
<p>In hydrostatic equilibrium, pressure gradients balance self-gravity: \\(\\frac{dP}{dr} = -\\frac{G m(r)\\rho(r)}{r^2}\\). Approximating the pressure gradient by \\(\\left|\\frac{dP}{dr}\\right| \\sim \\frac{P_c}{R}\\), the enclosed mass by \\(M\\), and the typical density by \\(\\rho \\sim \\frac{M}{R^3}\\):</p>
<p>$$ \\frac{P}{R} \\sim \\frac{G M \\rho}{R^2} \\implies P \\sim \\frac{G M \\rho}{R} \\sim G \\rho^2 R^2 $$</p>
<p>Equating this hydrostatic scaling with the polytropic equation of state \\(P = K\\rho^\\gamma\\):</p>
<p>$$ K\\rho^\\gamma \\sim G \\rho^2 R^2 \\implies \\rho^{\\gamma - 2} \\sim R^2 \\implies \\rho \\propto R^{\\frac{2}{\\gamma - 2}} $$</p>
<p>Since \\(M \\sim \\rho R^3\\), we substitute the scaling for \\(\\rho\\):</p>
<p>$$ M \\propto R^{\\frac{2}{\\gamma - 2}} R^3 = R^{\\frac{3\\gamma - 4}{\\gamma - 2}} \\implies \\mathbf{\\alpha = \\frac{3\\gamma - 4}{\\gamma - 2}} $$</p>
<p>The mass becomes independent of the radius (\\(\\alpha = 0\\)) when \\(3\\gamma - 4 = 0\\), i.e. \\(\\mathbf{\\gamma = \\frac{4}{3}}\\).</p>
<p><em>Bonus:</em> \\(\\gamma = 4/3\\) is the equation of state of an <strong>ultra-relativistic degenerate fermion gas</strong> (and also of radiation pressure). Because \\(M\\) depends only on fundamental constants and not on \\(R\\), there exists a single critical equilibrium mass — the <strong>Chandrasekhar limit</strong> (\\(\\approx 1.4\\,M_\\odot\\)) — above which electron degeneracy pressure can no longer halt gravitational collapse in a white dwarf.</p>
<p><strong>Part (b): Black Hole Evaporation Lifetime</strong></p>
<p>Modeling the black hole horizon (radius \\(R = 2GM/c^2\\)) as a blackbody at the Hawking temperature \\(T = \\frac{\\hbar c^3}{8\\pi k_B G M}\\), the Stefan–Boltzmann radiated power is:</p>
<p>$$ L = \\frac{dE}{dt} = 4\\pi R^2 \\sigma T^4 = 4\\pi \\left(\\frac{2GM}{c^2}\\right)^2 \\sigma \\left(\\frac{\\hbar c^3}{8\\pi k_B G M}\\right)^4 = \\frac{\\sigma \\hbar^4 c^8}{256\\pi^3 k_B^4 G^2}\\,\\frac{1}{M^2} $$</p>
<p>By mass–energy conservation, this radiated energy must come from the rest mass-energy \\(E = Mc^2\\) of the black hole itself, so the black hole steadily loses mass and eventually evaporates completely (justifying the phrase "lifetime of a black hole"):</p>
<p>$$ -c^2\\frac{dM}{dt} = \\frac{K'}{M^2} \\implies M^2\\,dM = -\\frac{K'}{c^2}\\,dt $$</p>
<p>where \\(K' = \\frac{\\sigma \\hbar^4 c^8}{256\\pi^3 k_B^4 G^2}\\) is a constant. Integrating from initial mass \\(M\\) at \\(t = 0\\) to \\(0\\) at \\(t = t_*\\):</p>
<p>$$ \\frac{M^3}{3} = \\frac{K'}{c^2}\\,t_* \\implies t_* \\propto M^3 \\implies \\mathbf{\\beta = 3} $$</p>
<p><strong>Part (c): Minimal Black Hole Mass Estimate</strong></p>
<p>By Wien's displacement law, the peak wavelength of the Hawking blackbody spectrum is \\(\\lambda_{\\text{peak}} = \\frac{b}{T}\\), where \\(b = 2.898 \\times 10^{-3}\\text{ m K}\\). A black hole cannot radiate a single thermal photon carrying more energy than its entire rest mass-energy \\(Mc^2\\) (at least \\(\\mathcal{O}(1)\\) photons are emitted, e.g., two to conserve momentum). Setting the peak photon energy equal to \\(Mc^2\\):</p>
<p>$$ Mc^2 \\approx \\frac{hc}{\\lambda_{\\text{peak}}} = \\frac{2\\pi\\hbar c\\,T}{b} = \\frac{2\\pi\\hbar c}{b}\\left(\\frac{\\hbar c^3}{8\\pi k_B G M}\\right) = \\frac{\\hbar^2 c^4}{4 b k_B G M} $$</p>
<p>Solving for \\(M\\):</p>
<p>$$ M_{\\min} \\approx \\frac{\\hbar c}{2\\sqrt{G k_B b}} = \\frac{(1.0546 \\times 10^{-34})(2.9979 \\times 10^8)}{2\\sqrt{(6.6743 \\times 10^{-11})(1.3806 \\times 10^{-23})(2.8978 \\times 10^{-3})}} \\approx \\mathbf{9.67 \\times 10^{-9}\\text{ kg}} \\approx \\mathbf{4.86 \\times 10^{-39}\\,M_\\odot} $$</p>
<p><em>(Notice this is of order the Planck mass, \\(m_{\\text{Pl}} = \\sqrt{\\hbar c/G} = 2.18 \\times 10^{-8}\\text{ kg}\\), since \\(b \\sim hc/(5k_B)\\).)</em></p>
<p><strong>Flaws in this estimate:</strong> (1) Semiclassical Hawking radiation breaks down when \\(E_{\\gamma} \\sim Mc^2\\) because back-reaction on the spacetime metric and full quantum gravity effects become dominant at the Planck scale; (2) radiation is quantized and momentum conservation prevents a single-photon decay into vacuum; (3) the wavelength-form Wien peak \\(\\lambda_{\\text{peak}} = b/T\\) does not coincide with the frequency-form energy peak \\(h\\nu_{\\text{peak}} \\approx 2.82\\,k_B T\\) or mean photon energy \\(\\approx 2.70\\,k_B T\\); (4) greybody factors modify the pure blackbody spectrum.</p>`
    },
    {
        uniqueId: "p8_usaaao_nao_2019",
        id: "P8",
        competition: "USAAAO",
        year: 2019,
        round: "NAO / Second Round",
        format: "free-response",
        module: "T12",
        moduleName: "Cosmology and the Structure of the Universe",
        difficultyClass: "hard",
        icon: "fire",
        difficultyText: "8.2 / 10.0",
        title: "Varying-G Cosmology: Present Age & Finite-Time Singularity (Medium Q8)",
        description: `<p><span class="nao-points-tag">[Medium Q8 · 15 points]</span> In a rather weird universe, the gravitational constant \\(G\\) varies as a function of the scale factor \\(a(t)\\):</p>
<p>$$ G = G_0\\,f(a) $$</p>
<p>Consider the model \\(f(a) = e^{b(a-1)}\\) where \\(b = 2.09\\).</p>
<p class="nao-subpart"><strong>(a)</strong> Assuming that the universe is flat, dark energy is absent, and the only constituent is matter, estimate the present age of this weird universe according to this model. Assume that the Friedmann equation</p>
<p>$$ H(a)^2 = H_0^2\\,(\\Omega_m + \\Omega_r + \\Omega_k + \\Omega_\\Lambda) $$</p>
<p>still holds in this setting.</p>
<p class="nao-subpart"><strong>(b)</strong> What is the behaviour of the age of the universe \\(t\\) as the scale factor \\(a(t) \\to \\infty\\)?</p>
<p>Note that all parameters with subscript \\(0\\) indicate their present value. Take the value of Hubble's constant as \\(H_0 = 67.8\\text{ km s}^{-1}\\text{ Mpc}^{-1}\\).</p>
<p><em>Hint:</em> You might need the following integrals:</p>
<p>$$ \\int_0^\\infty x^2 e^{-x^2}\\,dx = \\frac{\\sqrt{\\pi}}{4}, \\qquad \\int_0^1 x^2 e^{-x^2}\\,dx \\approx 0.189471 $$</p>`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 16px;">Concept: Integrating the Friedmann equation with an exponentially growing gravitational coupling \\(G(a) = G_0 e^{b(a-1)}\\) (Dungan &amp; Prosper 2009), showing how it mimics cosmic acceleration and produces a finite-time future divergence (\\(a \\to \\infty\\) at finite \\(t\\)).</p>
<img src="assets/img/figures/usaaao_nao/p8_usaaao_nao_2019_sol.svg" alt="USAAAO NAO 2019 Q8 — Varying-G Cosmology Finite-Time Singularity (t_{max} = 34.0 Gyr)" class="user-diagram" onclick="window.openImageModal(this)">
<p><strong>Part (a): Present Age of the Universe</strong></p>
<p>For a flat, matter-only universe (\\(\\Omega_r = \\Omega_k = \\Omega_\\Lambda = 0\\) and \\(\\Omega_{m0} = 1\\)), the Friedmann equation is:</p>
<p>$$ H(a)^2 = \\frac{8\\pi G(a)}{3}\\,\\rho_m(a) = H_0^2\\,\\Omega_m(a) $$</p>
<p>Since \\(G(a) = G_0 f(a)\\) and matter dilutes as \\(\\rho_m(a) = \\rho_{m0} a^{-3}\\), while \\(\\frac{8\\pi G_0}{3}\\rho_{m0} = H_0^2 \\Omega_{m0} = H_0^2\\), we obtain:</p>
<p>$$ H(a)^2 = H_0^2\\,f(a)\\,a^{-3} \\implies H(a) = H_0\\,a^{-3/2}\\,e^{\\frac{b}{2}(a-1)} $$</p>
<p>Using \\(H = \\frac{1}{a}\\frac{da}{dt}\\), we integrate from \\(a' = 0\\) to \\(a' = a(t)\\):</p>
<p>$$ t(a) = \\int_0^{a} \\frac{da'}{a' H(a')} = \\frac{1}{H_0}\\int_0^{a} \\frac{da'}{a'\\sqrt{f(a')\\,a'^{-3}}} = \\frac{e^{b/2}}{H_0}\\int_0^{a} \\sqrt{a'}\\,e^{-ba'/2}\\,da' $$</p>
<p>Make the substitution \\(x = \\sqrt{\\frac{b a'}{2}}\\), so \\(a' = \\frac{2x^2}{b}\\), \\(\\sqrt{a'} = \\sqrt{\\frac{2}{b}}\\,x\\), and \\(da' = \\frac{4x}{b}\\,dx\\):</p>
<p>$$ t(a) = \\frac{e^{b/2}}{H_0}\\int_0^{\\sqrt{ab/2}} \\left(\\sqrt{\\frac{2}{b}}\\,x\\right)\\left(\\frac{4x}{b}\\right) e^{-x^2}\\,dx = \\frac{4\\sqrt{2}\\,e^{b/2}}{b^{3/2} H_0}\\int_0^{\\sqrt{ab/2}} x^2 e^{-x^2}\\,dx $$</p>
<p>First convert \\(H_0\\) to inverse gigayears (\\(1\\text{ Mpc} = 3.0857 \\times 10^{19}\\text{ km}\\), \\(1\\text{ Gyr} = 3.15576 \\times 10^{16}\\text{ s}\\)):</p>
<p>$$ H_0^{-1} = \\frac{3.0857 \\times 10^{19}\\text{ km}}{67.8\\text{ km/s}} = 4.551 \\times 10^{17}\\text{ s} = 14.422\\text{ Gyr} $$</p>
<p>The prefactor with \\(b = 2.09\\) is:</p>
<p>$$ \\frac{4\\sqrt{2}\\,e^{1.045}}{(2.09)^{3/2}}\\,H_0^{-1} = \\frac{5.6569 \\times 2.8434}{3.0215}\\,(14.422\\text{ Gyr}) = 5.3235 \\times 14.422\\text{ Gyr} = 76.775\\text{ Gyr} $$</p>
<p>At the present epoch \\(a = 1\\), the upper limit is \\(\\sqrt{b/2} = \\sqrt{1.045} = 1.0223\\):</p>
<ul>
<li>Using the exact upper limit \\(\\int_0^{1.0223} x^2 e^{-x^2}\\,dx = 0.19766\\) gives \\(t_0 = 76.775 \\times 0.19766 \\approx \\mathbf{15.2\\text{ Gyr}}\\).</li>
<li>Using the exam hint approximation \\(\\sqrt{b/2} \\approx 1\\) with \\(\\int_0^1 x^2 e^{-x^2}\\,dx \\approx 0.189471\\) gives \\(t_0 \\approx 76.775 \\times 0.189471 \\approx \\mathbf{14.5\\text{ Gyr}}\\) (official solution reports \\(\\mathbf{15.0\\text{ billion years}}\\)).</li>
</ul>
<p><strong>Part (b): Behavior of \\(t\\) as \\(a(t) \\to \\infty\\)</strong></p>
<p>Taking \\(a \\to \\infty\\), the upper limit approaches \\(\\infty\\), and the Gaussian integral converges to a <strong>finite value</strong> \\(\\int_0^\\infty x^2 e^{-x^2}\\,dx = \\frac{\\sqrt{\\pi}}{4}\\):</p>
<p>$$ t_{\\max} = \\frac{4\\sqrt{2}\\,e^{b/2}}{b^{3/2} H_0}\\cdot\\frac{\\sqrt{\\pi}}{4} = \\frac{\\sqrt{2\\pi}\\,e^{b/2}}{b^{3/2} H_0} = 76.775\\text{ Gyr} \\times \\frac{\\sqrt{\\pi}}{4} \\approx \\mathbf{34.0\\text{ billion years}} \\quad (\\text{official key: } \\mathbf{34.1\\text{ billion years}}) $$</p>
<p>Remarkably, the scale factor diverges to infinity (\\(a \\to \\infty\\)) in a <strong>finite amount of cosmic time</strong> (at \\(t \\approx 34.0\\text{ Gyr}\\), i.e., \\(\\sim 19\\text{ Gyr}\\) from now), producing a Big-Rip-like future singularity despite having no dark energy.</p>`
    },
    {
        uniqueId: "p9_usaaao_nao_2019",
        id: "P9",
        competition: "USAAAO",
        year: 2019,
        round: "NAO / Second Round",
        format: "free-response",
        module: "T1",
        moduleName: "Positional Astronomy and Celestial Mechanics",
        difficultyClass: "hard",
        icon: "fire",
        difficultyText: "7.6 / 10.0",
        title: "Great-Circle Flight from Boston to Beijing & Arctic Circle Fraction (Medium Q9)",
        description: `<p><span class="nao-points-tag">[Medium Q9 · 15 points]</span></p>
<p class="nao-subpart"><strong>(a)</strong> Find the shortest distance from Boston (\\(42.3601^\\circ\\text{ N},\\, 71.0589^\\circ\\text{ W}\\)) to Beijing (\\(39.9042^\\circ\\text{ N},\\, 116.4074^\\circ\\text{ E}\\)) traveling along the Earth's surface. Assume that the Earth is a uniform sphere of radius \\(6371\\text{ km}\\).</p>
<p class="nao-subpart"><strong>(b)</strong> What fraction of the path lies within the Arctic Circle (north of \\(66.5608^\\circ\\text{ N}\\))?</p>
<img src="assets/img/figures/usaaao_nao/p9_usaaao_nao_2019_desc.svg" alt="USAAAO NAO 2019 Q9 — Boston to Beijing Polar Great-Circle Setup" class="user-diagram" onclick="window.openImageModal(this)">`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 16px;">Concept: Spherical law of cosines for great-circle distance, and great-circle apex latitude (or plane–sphere intersection) to find the arc segment north of the Arctic Circle.</p>
<img src="assets/img/figures/usaaao_nao/p9_usaaao_nao_2019_sol.svg" alt="USAAAO NAO 2019 Q9 — Exact Arctic Crossing &amp;amp; Apex Latitude (85.74° N)" class="user-diagram" onclick="window.openImageModal(this)">
<p><strong>Part (a): Shortest Surface Distance (Great Circle)</strong></p>
<p>Let \\(\\phi_1 = 42.3601^\\circ\\) (Boston) and \\(\\phi_2 = 39.9042^\\circ\\) (Beijing). Their longitude separation across the Pacific/Pole is:</p>
<p>$$ \\Delta\\lambda = 360^\\circ - (71.0589^\\circ + 116.4074^\\circ) = 172.5337^\\circ $$</p>
<p><em>(Note that \\(\\cos(187.4663^\\circ) = \\cos(172.5337^\\circ)\\), so either sign gives the same dot product.)</em> Applying the spherical law of cosines to the spherical triangle formed by the North Pole, Boston, and Beijing:</p>
<p>$$ \\cos\\theta = \\sin\\phi_1\\sin\\phi_2 + \\cos\\phi_1\\cos\\phi_2\\cos\\Delta\\lambda $$</p>
<p>$$ \\cos\\theta = (0.673788)(0.641506) + (0.738925)(0.767118)(-0.991521) = 0.432239 - 0.562036 = -0.129797 $$</p>
<p>Thus the central angle is \\(\\theta = \\arccos(-0.129797) = 97.458^\\circ = 1.70096\\text{ rad}\\), and the shortest distance is:</p>
<p>$$ D = R_\\oplus\\,\\theta = (6371\\text{ km})(1.70096) = \\mathbf{10{,}837\\text{ km}} \\quad (\\approx \\mathbf{10{,}840\\text{ km}}) $$</p>
<p><strong>Part (b): Fraction of Path Within the Arctic Circle</strong></p>
<p><strong>Method 1 (Vertex / Apex of the Great Circle — Clean Spherical Trigonometry):</strong> Place Boston at longitude \\(0^\\circ\\) and Beijing at \\(\\Delta\\lambda = 172.5337^\\circ\\), so their unit position vectors are:</p>
<p>$$ \\hat{r}_1 = (\\cos\\phi_1,\\, 0,\\, \\sin\\phi_1) = (0.738925,\\, 0,\\, 0.673788) $$
$$ \\hat{r}_2 = (\\cos\\phi_2\\cos\\Delta\\lambda,\\, \\cos\\phi_2\\sin\\Delta\\lambda,\\, \\sin\\phi_2) = (-0.760614,\\, 0.099682,\\, 0.641506) $$</p>
<p>The unit normal to the great-circle plane is \\(\\hat{n} = \\frac{\\hat{r}_1 \\times \\hat{r}_2}{|\\hat{r}_1 \\times \\hat{r}_2|}\\), where:</p>
<p>$$ \\hat{r}_1 \\times \\hat{r}_2 = (-0.067164,\\, -0.986517,\\, 0.073657), \\qquad |\\hat{r}_1 \\times \\hat{r}_2| = \\sin\\theta = 0.991541 $$</p>
<p>The inclination \\(i_{\\text{gc}}\\) of the great-circle plane relative to the equatorial plane equals the maximum (apex) latitude \\(\\phi_{\\max}\\) reached along the great circle! Since \\(\\cos i_{\\text{gc}} = |n_z| = \\frac{0.073657}{0.991541} = 0.074286\\), we find:</p>
<p>$$ \\sin\\phi_{\\max} = \\sin i_{\\text{gc}} = \\sqrt{1 - n_z^2} = 0.997237 \\implies \\phi_{\\max} = 85.740^\\circ\\text{ N} $$</p>
<p>Because both Boston and Beijing are well south of the Arctic Circle (\\(\\phi_{\\text{arc}} = 66.5608^\\circ\\)) and the path crosses over the high Arctic near the pole (\\(\\Delta\\lambda \\approx 172.5^\\circ\\)), the apex lies directly between the two cities. Measuring angular distance \\(u\\) along the great circle from the apex, right-spherical-triangle geometry gives \\(\\sin\\phi = \\sin\\phi_{\\max}\\cos u\\). At the two crossings of the Arctic Circle:</p>
<p>$$ \\cos u_{\\text{arc}} = \\frac{\\sin(66.5608^\\circ)}{\\sin\\phi_{\\max}} = \\frac{0.917483}{0.997237} = 0.920025 \\implies u_{\\text{arc}} = 23.070^\\circ $$</p>
<p>The total angular arc spent north of the Arctic Circle is \\(\\Delta\\theta_{\\text{arc}} = 2 u_{\\text{arc}} = 46.141^\\circ\\). Therefore, the fraction of the flight within the Arctic Circle is:</p>
<p>$$ f = \\frac{\\Delta\\theta_{\\text{arc}}}{\\theta} = \\frac{46.141^\\circ}{97.458^\\circ} = \\mathbf{0.4734} \\quad (\\approx \\mathbf{47.3\\%}) $$</p>`
    },
    {
        uniqueId: "p10_usaaao_nao_2019",
        id: "P10",
        competition: "USAAAO",
        year: 2019,
        round: "NAO / Second Round",
        format: "free-response",
        module: "T9",
        moduleName: "Planetary Systems and Formation",
        difficultyClass: "hard",
        icon: "fire",
        difficultyText: "7.8 / 10.0",
        title: "Gyromagnetic Ratio & Magnetic Moment–Angular Momentum Scaling in the Solar System (Long Q10)",
        description: `<p><span class="nao-points-tag">[Long Q10 · 25 points]</span> In this problem, we will try to understand the relationship between magnetic moments and angular momenta, first for charged particles and how this can be extended to planetary objects.</p>
<p class="nao-subpart"><strong>(a) (5 points)</strong> Consider a charge \\(e\\) and mass \\(m\\) moving in a circular orbit of radius \\(r\\) with constant speed \\(v\\). Write down the angular momentum \\(L\\) of the charge and magnetic moment \\(\\mu\\) of the effective current loop. Recall that the magnetic moment of a current loop with current \\(I\\) and radius \\(r\\) is given as \\(\\mu = IA\\) where \\(A\\) is the area of the loop.</p>
<p class="nao-subpart"><strong>(b) (3 points)</strong> Use the above results to find a relationship between the magnetic moment \\(\\mu\\) and angular momentum \\(L\\) in terms of intrinsic properties of the particle (charge, mass).</p>
<p class="nao-subpart"><strong>(c) (2 points)</strong> The relationship from part (b) can be expressed as \\(\\mu = \\gamma L\\). \\(\\gamma\\) is usually referred to as the <em>classical gyromagnetic ratio</em> of a particle. Evaluate the classical gyromagnetic ratio for an electron and for a neutron in SI units.</p>
<p class="nao-subpart"><strong>(d) (7 points)</strong> For extended objects such as planets, the magnetic dipole moment is not directly accessible whereas the surface magnetic field can be measured. Assuming a magnetic dipole of magnetic moment \\(\\mu\\) located at the center of a sphere of radius \\(r\\), write down the expression for the surface magnetic field \\(B_{\\text{surf}}\\) and the surface magnetic moment defined as \\(\\mathcal{M}_{\\text{surf}} = B_{\\text{surf}}\\,r^3\\). You may use the value of the angular dependence at the magnetic equator for the following parts.</p>
<p class="nao-subpart"><strong>(e) (3 points)</strong> Assuming a gyromagnetic relationship exists between magnetic moment \\(\\mu\\) and angular momentum \\(L\\) of an extended object, write down the relationship between the surface magnetic moment \\(\\mathcal{M}_{\\text{surf}}\\) and angular momentum \\(L\\) as \\(\\mathcal{M}_{\\text{surf}} = \\kappa L\\). You will observe that \\(\\kappa\\) depends only on fundamental constants and intrinsic properties of the extended object.</p>
<p class="nao-subpart"><strong>(f) (3 points)</strong> The surface magnetic moments for Mercury and the Sun are \\(5 \\times 10^{12}\\text{ T m}^3\\) and \\(3 \\times 10^{23}\\text{ T m}^3\\) respectively. Assuming the bodies are perfect spheres, evaluate the constant \\(\\kappa\\) for Mercury and the Sun. Comment on the values obtained and whether they fit into the model developed in parts (c) and (d).</p>
<p class="nao-subpart"><strong>(g) (5 points)</strong> The surface magnetic moments \\(\\mathcal{M}_{\\text{surf}}\\) and angular momenta \\(L\\) of various Solar System bodies are plotted in Figure 3. Justify that the data implies \\(\\mathcal{M}_{\\text{surf}} \\sim L^\\alpha\\) and calculate the constant \\(\\alpha\\). What is the expected value of \\(\\alpha\\) from the model developed in parts (c) and (d)?</p>
<div style="text-align: center; margin: 16px 0;"><img src="assets/img/USAAAO_NAO_2019/P10_fig1_USAAAO_NAO_2019.jpeg" class="problem-diagram" onclick="window.openImageModal(this)" alt="Log-log plot of surface magnetic moment in Gauss m^3 versus angular momentum in kg m^2 s^-1 for Solar System objects from Vallee (1998)"></div>
<p class="nao-subpart"><strong>(h) (2 points)</strong> Certain bodies such as Venus, Mars, and the Moon are remarkably separated from the trend observed for other bodies. What can you say about magnetism in these bodies when compared to the others?</p>`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 16px;">Concept: Classical gyromagnetic ratio \\(\\gamma = e/(2m)\\), magnetic dipole field scaling \\(B \\propto r^{-3}\\), the empirical magnetic Bode's law (\\(\\mathcal{M}_{\\text{surf}} \\propto L^\\alpha\\)), and active planetary dynamos vs. extinct remnant crustal magnetism.</p>
<img src="assets/img/figures/usaaao_nao/p10_usaaao_nao_2019_sol.svg" alt="USAAAO NAO 2019 Long Q10 — Gyromagnetic Model &amp;amp; Magnetic Bode&amp;#x27;s Law" class="user-diagram" onclick="window.openImageModal(this)">
<p><strong>Part (a): Angular Momentum and Magnetic Moment of a Circling Charge</strong></p>
<p>The orbital angular momentum of the particle is \\(\\mathbf{L = mvr}\\). The orbital period is \\(T = \\frac{2\\pi r}{v}\\), so the time-averaged current is \\(I = \\frac{e}{T} = \\frac{ev}{2\\pi r}\\). With loop area \\(A = \\pi r^2\\), the magnetic dipole moment is:</p>
<p>$$ \\mu = I A = \\left(\\frac{ev}{2\\pi r}\\right)(\\pi r^2) = \\mathbf{\\frac{evr}{2}} $$</p>
<p><strong>Part (b): Relating \\(\\mu\\) and \\(L\\)</strong></p>
<p>Eliminating \\(vr = L/m\\) yields a direct proportionality depending only on the charge-to-mass ratio:</p>
<p>$$ \\mathbf{\\mu = \\frac{e}{2m}\\,L} $$</p>
<p><strong>Part (c): Classical Gyromagnetic Ratio for Electron and Neutron</strong></p>
<p>Identifying \\(\\gamma = \\frac{e}{2m}\\) (taking magnitude, or signed \\(-\\frac{e}{2m_e}\\) for the negatively charged electron):</p>
<ul>
<li><strong>Electron:</strong> \\(|\\gamma_e| = \\frac{1.6022 \\times 10^{-19}\\text{ C}}{2(9.1094 \\times 10^{-31}\\text{ kg})} = \\mathbf{8.794 \\times 10^{10}\\text{ C/kg}}\\) (or \\(-8.794 \\times 10^{10}\\text{ C/kg}\\) including the negative charge sign).</li>
<li><strong>Neutron:</strong> Since a neutron is electrically neutral (\\(q = 0\\)), its <em>classical</em> gyromagnetic ratio is \\(\\mathbf{\\gamma_n = 0}\\). <em>(In reality, a neutron has a nonzero quantum spin magnetic moment because it is composed of charged quarks.)</em></li>
</ul>
<p><strong>Part (d): Surface Dipole Magnetic Field and Surface Magnetic Moment</strong></p>
<p>In SI units, the magnetic field of a central magnetic dipole \\(\\vec{\\mu}\\) at spherical coordinates \\((r, \\theta)\\) (where \\(\\theta\\) is the magnetic colatitude from the dipole axis) is:</p>
<p>$$ \\vec{B}_{\\text{surf}}(r, \\theta) = \\frac{\\mu_0}{4\\pi}\\frac{\\mu}{r^3}\\left(2\\cos\\theta\\,\\hat{r} + \\sin\\theta\\,\\hat{\\theta}\\right) $$</p>
<p>At the magnetic equator (\\(\\theta = 90^\\circ\\)), the field magnitude is \\(\\mathbf{B_{\\text{surf}} = \\frac{\\mu_0}{4\\pi}\\frac{\\mu}{r^3}}\\). Multiplying by \\(r^3\\) cancels the radius dependence, defining the surface magnetic moment:</p>
<p>$$ \\mathbf{\\mathcal{M}_{\\text{surf}} = B_{\\text{surf}}\\,r^3 = \\frac{\\mu_0}{4\\pi}\\,\\mu} \\qquad \\left(\\text{vector form: } \\frac{\\mu_0}{4\\pi}\\mu(2\\cos\\theta\\,\\hat{r} + \\sin\\theta\\,\\hat{\\theta})\\right) $$</p>
<p><strong>Part (e): Relating \\(\\mathcal{M}_{\\text{surf}}\\) to \\(L\\)</strong></p>
<p>Substituting \\(\\mu = \\gamma L\\) into the equatorial relation \\(\\mathcal{M}_{\\text{surf}} = \\frac{\\mu_0}{4\\pi}\\mu\\) yields:</p>
<p>$$ \\mathcal{M}_{\\text{surf}} = \\left(\\frac{\\mu_0}{4\\pi}\\gamma\\right) L = \\kappa L \\implies \\mathbf{\\kappa = \\frac{\\mu_0}{4\\pi}\\,\\gamma} $$</p>
<p>Thus \\(\\kappa\\) depends only on \\(\\mu_0/(4\\pi)\\) and the effective gyromagnetic ratio \\(\\gamma\\) of the body.</p>
<p><strong>Part (f): Evaluation of \\(\\kappa\\) for Mercury and the Sun</strong></p>
<p>Modeling each body as a uniform sphere with moment of inertia \\(I = \\frac{2}{5}MR^2\\) and spin angular velocity \\(\\omega = 2\\pi/P_{\\text{rot}}\\):</p>
<ul>
<li><strong>Mercury:</strong> \\(M = 3.301 \\times 10^{23}\\text{ kg}\\), \\(R = 2.440 \\times 10^6\\text{ m}\\), \\(P_{\\text{rot}} = 58.65\\text{ d} = 5.067 \\times 10^6\\text{ s}\\), giving \\(L_{\\text{Merc}} = \\frac{2}{5}MR^2\\omega = 9.75 \\times 10^{29}\\text{ kg m}^2/\\text{s} \\approx 1.0 \\times 10^{30}\\text{ kg m}^2/\\text{s}\\). Hence:
$$ \\kappa_{\\text{Merc}} = \\frac{5 \\times 10^{12}\\text{ T m}^3}{9.75 \\times 10^{29}\\text{ kg m}^2/\\text{s}} \\approx \\mathbf{5.1 \\times 10^{-18}\\text{ T m s kg}^{-1}} \\quad (\\text{or } \\mathbf{5 \\times 10^{-18}}\\text{ using } L = 10^{30}) $$</li>
<li><strong>Sun:</strong> \\(M = 1.989 \\times 10^{30}\\text{ kg}\\), \\(R = 6.957 \\times 10^8\\text{ m}\\), \\(P_{\\text{rot}} \\approx 25.4\\text{ d} = 2.19 \\times 10^6\\text{ s}\\), giving uniform-sphere \\(L_\\odot = \\frac{2}{5}MR^2\\omega = 1.10 \\times 10^{42}\\text{ kg m}^2/\\text{s} \\approx 10^{42}\\text{ kg m}^2/\\text{s}\\). Hence:
$$ \\kappa_\\odot = \\frac{3 \\times 10^{23}\\text{ T m}^3}{1.10 \\times 10^{42}\\text{ kg m}^2/\\text{s}} \\approx \\mathbf{2.7 \\times 10^{-19}\\text{ T m s kg}^{-1}} \\quad (\\text{or } \\mathbf{3 \\times 10^{-19}}\\text{ using } L = 10^{42}) $$</li>
</ul>
<p><strong>Comparison with the model:</strong> Despite Mercury and the Sun differing by \\(12\\) orders of magnitude in angular momentum and \\(11\\) orders of magnitude in magnetic moment, their \\(\\kappa\\) values agree to within roughly an order of magnitude (consistent with a common rotational dynamo scaling). However, both values are vastly smaller than a simple free-charge gyromagnetic ratio (\\(\\frac{\\mu_0}{4\\pi}\\gamma_e \\sim 8.8 \\times 10^3\\text{ T m s kg}^{-1}\\)) because macroscopic astronomical bodies are electrically neutral overall; their fields are generated by convective magnetohydrodynamic dynamos rather than net bulk electric charge.</p>
<p><strong>Part (g): Power-Law Exponent \\(\\alpha\\) from Figure 3</strong></p>
<p>Figure 3 plots \\(\\mathcal{M}_{\\text{surf}}\\) against \\(L\\) on a <strong>log–log scale</strong>. Because the active-dynamo Solar System bodies (Mercury, Ganymede, Earth, Uranus, Neptune, Saturn, Jupiter, Sun) fall along a straight line on a log–log plot (\\(\\log \\mathcal{M}_{\\text{surf}} = \\alpha\\log L + \\text{const}\\)), the data obeys a power law \\(\\mathcal{M}_{\\text{surf}} \\propto L^\\alpha\\).</p>
<p>Reading two widely separated points along the dashed "Dipolar dynamo" trend line in Figure 3 — e.g., \\((L_1, \\mathcal{M}_1) \\approx (10^{30}\\text{ kg m}^2/\\text{s},\\, 3 \\times 10^{16}\\text{ G m}^3)\\) and \\((L_2, \\mathcal{M}_2) \\approx (10^{41}\\text{ kg m}^2/\\text{s},\\, 10^{26}\\text{ G m}^3)\\) — the slope is:</p>
<p>$$ \\alpha = \\frac{\\log_{10}(10^{26}) - \\log_{10}(3 \\times 10^{16})}{\\log_{10}(10^{41}) - \\log_{10}(10^{30})} \\approx \\frac{26.0 - 16.5}{41 - 30} \\approx \\mathbf{0.86} \\quad (\\text{official key: } \\mathbf{\\alpha \\approx 0.8},\\; \\alpha < 1.0) $$</p>
<p>By contrast, the simple constant-\\(\\kappa\\) gyromagnetic model from parts (c)–(e) (\\(\\mathcal{M}_{\\text{surf}} = \\kappa L\\)) predicts \\(\\mathbf{\\alpha = 1}\\).</p>
<p><strong>Part (h): Outliers — Venus, Mars, and the Moon</strong></p>
<p>Venus, Mars, and the Moon lie far below the dipolar-dynamo line because they <strong>do not currently possess an active internal magnetic dynamo</strong> (due to slow rotation in Venus, or core cooling/solidification and lack of core convection in Mars and the Moon). The weak magnetic fields detected on Mars and the Moon are merely <strong>remanent (crustal) magnetism</strong> frozen into magnetized rocks from ancient dynamos that have since died out.</p>`
    },
    {
        uniqueId: "p11_usaaao_nao_2019",
        id: "P11",
        competition: "USAAAO",
        year: 2019,
        round: "NAO / Second Round",
        format: "free-response",
        module: "T8",
        moduleName: "Stellar Remnants and General Relativity",
        difficultyClass: "hard",
        icon: "fire",
        difficultyText: "8.6 / 10.0",
        title: "Cygnus X-1 / HDE 226868: Binary Orbit, Black Hole Mass, X-Ray Disk & Kerr Spin (Long Q11)",
        description: `<p><span class="nao-points-tag">[Long Q11 · 25 points]</span> Cygnus X-1/HDE 226868 is a binary system consisting of a black hole Cygnus X-1 and blue supergiant HDE 226868. The mass of HDE 226868 is \\(30\\,M_\\odot\\) and the period of the binary system is \\(5.6\\text{ days}\\). Radial velocity data reveals that the orbital velocity of HDE 226868 is \\(116.68\\text{ km/s}\\) at apoapse and \\(123.03\\text{ km/s}\\) at periapse.</p>
<p class="nao-subpart"><strong>(a) (5 points)</strong> Determine the eccentricity of the orbit of HDE 226868.</p>
<p class="nao-subpart"><strong>(b) (5 points)</strong> Determine the length of the semimajor axis of the orbit of HDE 226868.</p>
<p class="nao-subpart"><strong>(c) (5 points)</strong> Determine the mass of Cygnus X-1, to at least 3 significant figures.</p>
<p>The peak blackbody temperature of an accretion disk occurs at a distance of \\(r_{\\text{peak}}\\) and a temperature of \\(T_{\\text{peak}}\\). One can determine the peak blackbody temperature by assuming that it corresponds to the peak in the X-ray spectrum. Due to relativistic effects, the actual peak blackbody temperature \\(T_{\\text{peak}}\\) is related to the peak color temperature \\(T_{\\text{color}}\\) derived from observed spectral data by \\(T_{\\text{color}} = f_{\\text{GR}} f_{\\text{col}} T_{\\text{peak}}\\), where \\(f_{\\text{GR}} \\approx 0.510\\) and \\(f_{\\text{col}} \\approx 1.7\\). Three X-ray spectra of Cygnus X-1 are shown in Figure 4.</p>
<div style="text-align: center; margin: 16px 0;"><img src="assets/img/USAAAO_NAO_2019/P11_fig1_USAAAO_NAO_2019.jpeg" class="problem-diagram" onclick="window.openImageModal(this)" alt="Three X-ray spectra SP1, SP2, SP3 of Cygnus X-1 from Gou et al. (2011) showing thermal, power-law, reflected, and line components versus photon energy in keV"></div>
<p class="nao-subpart"><strong>(d) (4 points)</strong> Using spectrum SP2, determine the peak blackbody temperature \\(T_{\\text{peak}}\\) of the accretion disk around Cygnus X-1.</p>
<p>The total luminosity of the blackbody component of the accretion disk can be estimated by \\(L_{\\text{disk}} \\approx 4\\pi\\sigma r_{\\text{peak}}^2 T_{\\text{peak}}^4\\) (Makishima et al. 1986). The radius \\(r_{\\text{last}}\\) of the innermost edge of the accretion disk is related to the radius \\(r_{\\text{peak}}\\) of the peak blackbody temperature by \\(r_{\\text{peak}} = \\eta r_{\\text{last}}\\), where \\(\\eta \\approx 0.63\\). In 1996, the blackbody luminosity of the accretion disk around Cygnus X-1 was estimated to be \\(2.2 \\times 10^{37}\\text{ ergs/s}\\).</p>
<p class="nao-subpart"><strong>(e) (4 points)</strong> Determine the radius \\(r_{\\text{last}}\\) of the innermost edge of the accretion disk around Cygnus X-1.</p>
<p>Assume that the innermost edge of the accretion disk is located at the innermost stable circular orbit (ISCO), whose radius \\(r_{\\text{isco}}\\) is a function of the spin of the black hole. The relationship between \\(r_{\\text{isco}}\\) and \\(a_*\\), the spin parameter of the black hole, can be estimated by:</p>
<p>$$ r_{\\text{isco}} = \\frac{GM}{c^2}\\left(\\sqrt{8.354\\cdot\\left[(2 - a_*)^2 - 1\\right]} + 1\\right) $$</p>
<p class="nao-subpart"><strong>(f) (2 points)</strong> Determine the spin parameter \\(a_*\\) of Cygnus X-1.</p>`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 16px;">Concept: Two-body Keplerian orbital mechanics (angular momentum &amp; areal velocity), solving the binary mass function cubically, X-ray continuum-fitting blackbody thermometry, and Kerr black hole ISCO spin estimation.</p>
<img src="assets/img/figures/usaaao_nao/p11_usaaao_nao_2019_sol.svg" alt="USAAAO NAO 2019 Long Q11 — Cygnus X-1 Binary &amp;amp; Kerr Spin Parameter (a_* = 0.61)" class="user-diagram" onclick="window.openImageModal(this)">
<p><strong>Part (a): Orbital Eccentricity of HDE 226868</strong></p>
<p>In a Keplerian two-body orbit around the center of mass, the specific angular momentum of HDE 226868 (star 1) is conserved between periapse (\\(r_{1,p} = a_1(1 - e)\\)) and apoapse (\\(r_{1,a} = a_1(1 + e)\\)):</p>
<p>$$ r_{1,p}\\,v_{1,p} = r_{1,a}\\,v_{1,a} \\implies \\frac{v_{1,p}}{v_{1,a}} = \\frac{1 + e}{1 - e} $$</p>
<p>Solving for the eccentricity \\(e\\):</p>
<p>$$ e = \\frac{v_{1,p} - v_{1,a}}{v_{1,p} + v_{1,a}} = \\frac{123.03 - 116.68}{123.03 + 116.68} = \\frac{6.35}{239.71} = \\mathbf{0.0265} $$</p>
<p><strong>Part (b): Semimajor Axis of HDE 226868's Orbit</strong></p>
<p>By Kepler's second law, the constant areal velocity of star 1 around the center of mass is \\(\\frac{dA}{dt} = \\frac{1}{2}r_{1,a} v_{1,a} = \\frac{\\pi a_1^2\\sqrt{1 - e^2}}{T}\\). Substituting \\(r_{1,a} = a_1(1 + e)\\) gives:</p>
<p>$$ \\pi a_1^2\\sqrt{1 - e^2} = \\frac{1}{2}a_1(1 + e) v_{1,a} T \\implies a_1 = \\sqrt{\\frac{1 + e}{1 - e}}\\,\\frac{v_{1,a} T}{2\\pi} $$</p>
<p>With \\(T = 5.6 \\times 86{,}400\\text{ s} = 4.8384 \\times 10^5\\text{ s}\\) and \\(v_{1,a} = 1.1668 \\times 10^5\\text{ m/s}\\):</p>
<p>$$ a_1 = \\sqrt{\\frac{1.02649}{0.97351}} \\cdot \\frac{(1.1668 \\times 10^5)(4.8384 \\times 10^5)}{2\\pi} = (1.02685)(8.9850 \\times 10^9\\text{ m}) = \\mathbf{9.23 \\times 10^9\\text{ m}} \\quad (\\approx 0.0617\\text{ AU}) $$</p>
<p><strong>Part (c): Mass of Cygnus X-1</strong></p>
<p>Let \\(m_1 = 30\\,M_\\odot\\) be the mass of HDE 226868 and \\(m_2\\) be the mass of Cygnus X-1. From the center-of-mass relation \\(m_1 a_1 = m_2 a_2\\), the total separation semimajor axis is \\(a = a_1 + a_2 = a_1\\left(1 + \\frac{m_1}{m_2}\\right) = a_1\\frac{m_1 + m_2}{m_2}\\). Substituting into Kepler's third law \\(a^3 = \\frac{G(m_1 + m_2)}{4\\pi^2}T^2\\):</p>
<p>$$ \\frac{m_2^3}{(m_1 + m_2)^2} = \\frac{4\\pi^2 a_1^3}{G T^2} $$</p>
<p>Evaluating the right-hand side (the binary mass function) with \\(a_1 = 9.226 \\times 10^9\\text{ m}\\), \\(T = 4.8384 \\times 10^5\\text{ s}\\), and \\(M_\\odot = 1.9885 \\times 10^{30}\\text{ kg}\\):</p>
<p>$$ f(m) = \\frac{4\\pi^2 (9.226 \\times 10^9)^3}{(6.6743 \\times 10^{-11})(4.8384 \\times 10^5)^2} = 1.985 \\times 10^{30}\\text{ kg} = 0.998\\,M_\\odot $$</p>
<p>Solving the cubic equation \\(m_2^3 = 0.998\\,M_\\odot (30\\,M_\\odot + m_2)^2\\) iteratively (starting from \\(m_2 \\approx 12\\,M_\\odot\\)):</p>
<ul>
<li>\\(m_2 = 12.0\\,M_\\odot\\): \\(\\text{LHS} = 1728\\), \\(\\text{RHS} = 0.998(42.0)^2 = 1760\\).</li>
<li>\\(m_2 = 12.09\\,M_\\odot\\): \\(\\text{LHS} = 1767.2\\), \\(\\text{RHS} = 0.998(42.09)^2 = 1768.0\\).</li>
</ul>
<p>Converging to 3 significant figures yields:</p>
<p>$$ m_2 = \\mathbf{12.1\\,M_\\odot} \\approx \\mathbf{2.40 \\times 10^{31}\\text{ kg}} $$</p>
<p><strong>Part (d): Peak Blackbody Temperature \\(T_{\\text{peak}}\\) from Spectrum SP2</strong></p>
<p>From the thermal component (red curve) in panel SP2 of Figure 4, the photon flux peaks at \\(E_{\\text{peak}} \\approx 1.5\\text{ keV} = 2.403 \\times 10^{-16}\\text{ J}\\). Relating the peak photon energy to its wavelength \\(\\lambda_{\\text{peak}} = \\frac{hc}{E_{\\text{peak}}}\\) and applying Wien's displacement law \\(T_{\\text{color}} = \\frac{b}{\\lambda_{\\text{peak}}}\\):</p>
<p>$$ T_{\\text{color}} = \\frac{E_{\\text{peak}}\\,b}{hc} = \\frac{(2.403 \\times 10^{-16}\\text{ J})(2.8978 \\times 10^{-3}\\text{ m K})}{(6.6261 \\times 10^{-34}\\text{ J s})(2.9979 \\times 10^8\\text{ m/s})} = 3.506 \\times 10^6\\text{ K} $$</p>
<p>Correcting for spectral hardening and general relativistic effects via \\(T_{\\text{color}} = f_{\\text{GR}} f_{\\text{col}} T_{\\text{peak}}\\):</p>
<p>$$ T_{\\text{peak}} = \\frac{T_{\\text{color}}}{f_{\\text{GR}} f_{\\text{col}}} = \\frac{3.506 \\times 10^6\\text{ K}}{(0.510)(1.7)} = \\mathbf{4.04 \\times 10^6\\text{ K}} $$</p>
<p><strong>Part (e): Innermost Edge Radius \\(r_{\\text{last}}\\) of the Accretion Disk</strong></p>
<p>Converting luminosity to SI units, \\(L_{\\text{disk}} = 2.2 \\times 10^{37}\\text{ erg/s} = 2.2 \\times 10^{30}\\text{ W}\\). Solving \\(L_{\\text{disk}} = 4\\pi\\sigma r_{\\text{peak}}^2 T_{\\text{peak}}^4\\) for \\(r_{\\text{peak}}\\):</p>
<p>$$ r_{\\text{peak}} = \\frac{1}{T_{\\text{peak}}^2}\\sqrt{\\frac{L_{\\text{disk}}}{4\\pi\\sigma}} = \\frac{1}{(4.044 \\times 10^6\\text{ K})^2}\\sqrt{\\frac{2.2 \\times 10^{30}\\text{ W}}{4\\pi(5.6704 \\times 10^{-8}\\text{ W m}^{-2}\\text{ K}^{-4})}} = 107.5\\text{ km} $$</p>
<p><em>Physical note on the prompt's \\(\\eta\\) relation:</em> In an accretion disk with zero-torque inner boundary, the innermost edge \\(r_{\\text{last}}\\) lies <em>inside</em> the peak-temperature radius \\(r_{\\text{peak}}\\), i.e., \\(r_{\\text{last}} = \\eta\\,r_{\\text{peak}}\\) with \\(\\eta \\approx 0.63\\) (Makishima et al. 1986; the exam prompt inadvertently swapped \\(r_{\\text{peak}}\\) and \\(r_{\\text{last}}\\), while the official USAAAO solution uses \\(r_{\\text{last}} = \\eta\\,r_{\\text{peak}}\\)). Applying \\(r_{\\text{last}} = \\eta\\,r_{\\text{peak}}\\):</p>
<p>$$ r_{\\text{last}} = (0.63)(107.5\\text{ km}) \\approx \\mathbf{67.7\\text{ km}} \\quad (\\text{official key: } \\mathbf{67.8\\text{ km}}) $$</p>
<p><strong>Part (f): Kerr Spin Parameter \\(a_*\\) of Cygnus X-1</strong></p>
<p><em>(Note: The official 2019 NAO solution PDF inadvertently cut off after part (e); we complete the full analytical derivation below.)</em></p>
<p>First compute the gravitational radius \\(r_g = \\frac{GM}{c^2}\\) of Cygnus X-1 using \\(M = m_2 = 2.404 \\times 10^{31}\\text{ kg}\\):</p>
<p>$$ r_g = \\frac{GM}{c^2} = \\frac{(6.6743 \\times 10^{-11})(2.404 \\times 10^{31})}{(2.9979 \\times 10^8)^2} = 17.86\\text{ km} $$</p>
<p>Setting \\(r_{\\text{isco}} = r_{\\text{last}} = 67.7\\text{ km}\\), the dimensionless ISCO radius is \\(\\frac{r_{\\text{isco}}}{r_g} = \\frac{67.7}{17.86} = 3.792\\) (note that \\(r_{\\text{isco}} < 6\\,r_g\\) immediately confirms a prograde spinning Kerr black hole with \\(a_* > 0\\)). Inverting the given relation:</p>
<p>$$ \\frac{r_{\\text{isco}}}{r_g} - 1 = \\sqrt{8.354\\left[(2 - a_*)^2 - 1\\right]} $$</p>
<p>$$ (2 - a_*)^2 = 1 + \\frac{(r_{\\text{isco}}/r_g - 1)^2}{8.354} = 1 + \\frac{(2.792)^2}{8.354} = 1 + 0.933 = 1.933 $$</p>
<p>Taking the positive root (since \\(a_* \\le 1 \\implies 2 - a_* \\ge 1\\)):</p>
<p>$$ 2 - a_* = \\sqrt{1.933} = 1.390 \\implies \\mathbf{a_* \\approx 0.61} $$</p>
<p><em>(Using the official rounded values \\(m_2 = 2.40 \\times 10^{31}\\text{ kg}\\) and \\(r_{\\text{last}} = 67.83\\text{ km}\\) gives \\(r_{\\text{isco}}/r_g = 3.805 \\implies a_* \\approx 0.60\\).)</em></p>`
    }
];
