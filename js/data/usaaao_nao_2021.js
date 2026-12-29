// js/data/usaaao_nao_2021.js
// Complete 2021 USAAAO National Astronomy Competition (NAO / Second Round)
// 10 Free-Response Problems: Short (P1–P5), Medium (P6–P8), Long (P9–P10) — 180 points total.

export const usaaao_nao_2021 = [
    {
        uniqueId: "p1_usaaao_nao_2021",
        id: "P1",
        competition: "USAAAO",
        year: 2021,
        round: "NAO / Second Round",
        format: "free-response",
        module: "T9",
        moduleName: "Planetary Systems and Formation",
        difficultyClass: "medium",
        icon: "fire",
        difficultyText: "5.5 / 10.0",
        title: "Jupiter's Intrinsic Temperature & Internal Heat Flux (Short Q1)",
        description: `<p><span class="nao-points-tag">[Short Q1 · 5 points]</span> Jupiter emits more energy to space than it receives from the Sun. The internal heat flux of Jupiter can be quantified by the "intrinsic" temperature of the planet \\(T_{\\text{int}}\\). The effective temperature \\(T_{\\text{eff}}\\) of a planet is related to its intrinsic temperature and equilibrium temperature \\(T_{\\text{eq}}\\) by \\(T_{\\text{eff}}^4 = T_{\\text{eq}}^4 + T_{\\text{int}}^4\\). Given that Jupiter's albedo is \\(0.5\\), its emissivity is \\(1\\), its average separation from the Sun is \\(5.2\\text{ AU}\\), and its effective temperature is \\(134\\text{ K}\\), estimate its intrinsic temperature in Kelvin. You may use the Sun's surface temperature equal to \\(5777\\text{ K}\\).</p>`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 16px;">Concept: Planetary radiative equilibrium temperature and decomposition of total emitted flux into absorbed sunlight plus internal Kelvin–Helmholtz heat.</p>
<img src="assets/img/figures/usaaao_nao/p1_usaaao_nao_2021_sol.svg" alt="USAAAO NAO 2021 P1 Solution — Jupiter Radiative Energy Balance &amp; Internal Heat Flux" class="user-diagram" onclick="window.openImageModal(this)">
<p><strong>Step 1: Equilibrium Temperature of Jupiter (\\(T_{\\text{eq}}\\))</strong></p>
<p>Balancing absorbed solar power \\((1 - A)\\pi R_J^2 \\cdot \\sigma T_\\odot^4 \\left(\\frac{R_\\odot}{a}\\right)^2\\) against isotropic thermal emission \\(4\\pi R_J^2 \\epsilon \\sigma T_{\\text{eq}}^4\\) gives:</p>
<p>$$ T_{\\text{eq}} = T_\\odot \\left(\\frac{R_\\odot}{a}\\right)^{1/2} \\left(\\frac{1 - A}{4\\epsilon}\\right)^{1/4} $$</p>
<p>Substituting \\(T_\\odot = 5777\\text{ K}\\), \\(R_\\odot = 6.957 \\times 10^8\\text{ m}\\), \\(a = 5.2\\text{ AU} = 7.779 \\times 10^{11}\\text{ m}\\), \\(A = 0.5\\), and \\(\\epsilon = 1\\):</p>
<p>$$ T_{\\text{eq}} = 5777\\text{ K} \\left(\\frac{6.957 \\times 10^8}{7.779 \\times 10^{11}}\\right)^{1/2} \\left(\\frac{0.5}{4}\\right)^{1/4} = 5777(0.02991)(0.5946) \\approx 102.7\\text{ K} \\quad (\\text{official key: } 102\\text{ K}) $$</p>
<p><strong>Step 2: Intrinsic Temperature (\\(T_{\\text{int}}\\))</strong></p>
<p>From \\(T_{\\text{eff}}^4 = T_{\\text{eq}}^4 + T_{\\text{int}}^4\\) with \\(T_{\\text{eff}} = 134\\text{ K}\\):</p>
<p>$$ T_{\\text{int}} = \\left(T_{\\text{eff}}^4 - T_{\\text{eq}}^4\\right)^{1/4} = \\left(134^4 - 102.7^4\\right)^{1/4} = \\left(3.224 \\times 10^8 - 1.113 \\times 10^8\\right)^{1/4} \\approx \\mathbf{120.5\\text{ K}} \\approx \\mathbf{121\\text{ K}} $$</p>`
    },
    {
        uniqueId: "p2_usaaao_nao_2021",
        id: "P2",
        competition: "USAAAO",
        year: 2021,
        round: "NAO / Second Round",
        format: "free-response",
        module: "T5",
        moduleName: "Stellar Structure and Atmospheres",
        difficultyClass: "medium",
        icon: "fire",
        difficultyText: "5.8 / 10.0",
        title: "Solar Convection Zone Adiabatic Temperature Bound (Short Q2)",
        description: `<p><span class="nao-points-tag">[Short Q2 · 5 points]</span> The convection zone of the Sun is the major region of the solar interior that is closest to the surface. It is characterized by convection currents that quickly carry heat to the surface. As a pocket of gas rises, it expands and becomes less and less dense. For it to continue to rise, the temperature gradient in the Sun must be steeper than the adiabatic gradient, which is the temperature that the gas would have if it were allowed to expand without any heat input.</p>
<p>In the Sun, the adiabatic gradient satisfies \\(T \\propto p^{0.4}\\), where \\(T\\) is the temperature and \\(p\\) is the pressure at any given point. The bottom of the convection zone is about \\(200{,}000\\text{ km}\\) beneath the surface of the Sun, and has a temperature of about \\(2 \\times 10^6\\text{ K}\\) and a density of about \\(200\\text{ kg/m}^3\\). Estimate an upper bound for the temperature of the convection zone where the density is \\(1.2\\text{ kg/m}^3\\) (the density of air). You may assume the ideal gas law holds in the convective zone.</p>`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 16px;">Concept: Schwarzschild convective instability criterion (super-adiabatic temperature drop) combined with the monatomic ideal-gas adiabat (\\(\\gamma = 5/3\\)).</p>
<img src="assets/img/figures/usaaao_nao/p2_usaaao_nao_2021_sol.svg" alt="USAAAO NAO 2021 P2 Solution — Solar Convection Zone Adiabatic Temperature Upper Bound" class="user-diagram" onclick="window.openImageModal(this)">
<p><strong>Step 1: Relate Temperature and Density Along an Adiabat</strong></p>
<p>Because the actual temperature drops <em>at least as steeply</em> with decreasing density/pressure as the adiabatic gradient (\\(|d\\ln T/d\\ln p| \\ge 0.4\\)), following the exact adiabat outward from the base of the convection zone gives an <strong>upper bound</strong> on the temperature at any lower density. From the ideal gas law \\(p \\propto \\rho T\\) substituted into \\(T \\propto p^{0.4}\\):</p>
<p>$$ T \\propto (\\rho T)^{0.4} = \\rho^{0.4} T^{0.4} \\implies T^{0.6} \\propto \\rho^{0.4} \\implies T \\propto \\rho^{2/3} $$</p>
<p><strong>Step 2: Numerical Evaluation</strong></p>
<p>Evaluating at \\(\\rho = 1.2\\text{ kg/m}^3\\) from the base state (\\(T_0 = 2 \\times 10^6\\text{ K}\\), \\(\\rho_0 = 200\\text{ kg/m}^3\\)):</p>
<p>$$ T_{\\max} = T_0 \\left(\\frac{\\rho}{\\rho_0}\\right)^{2/3} = (2 \\times 10^6\\text{ K})\\left(\\frac{1.2}{200}\\right)^{2/3} = (2 \\times 10^6\\text{ K})(0.03302) \\approx \\mathbf{6.6 \\times 10^4\\text{ K}} \\quad (\\mathbf{66{,}000\\text{ K}}) $$</p>`
    },
    {
        uniqueId: "p3_usaaao_nao_2021",
        id: "P3",
        competition: "USAAAO",
        year: 2021,
        round: "NAO / Second Round",
        format: "free-response",
        module: "T10",
        moduleName: "Galactic Structure",
        difficultyClass: "medium",
        icon: "fire",
        difficultyText: "5.5 / 10.0",
        title: "Distance Independence of Galaxy Surface Brightness (Short Q3)",
        description: `<p><span class="nao-points-tag">[Short Q3 · 5 points]</span> Galaxies are very hard to spot, even those that are nearest to us. For instance, Andromeda, despite having an apparent magnitude of \\(3.44\\), appears very "dim" in the sky. This is because its light is very spread out, since its solid angle in the sky is so large (around 3 times that of the Sun!). Hence, it is often useful to use the surface magnitude of a galaxy, defined as the magnitude that a certain solid angle of that galaxy has. It is usually measured in \\(\\text{mag/arcmin}^2\\). Show that, in a non-expanding universe, the surface magnitude is independent of the distance to the galaxy.</p>`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 16px;">Concept: Conservation of specific intensity (surface brightness \\(I = F/\\Omega\\)) in Euclidean, non-expanding spacetime.</p>
<img src="assets/img/figures/usaaao_nao/p3_usaaao_nao_2021_sol.svg" alt="USAAAO NAO 2021 P3 Solution — Conservation of Surface Brightness in Euclidean Space" class="user-diagram" onclick="window.openImageModal(this)">
<p><strong>Proof via Magnitudes &amp; Distance Modulus:</strong></p>
<p>Let \\(m_{\\text{unit}}\\) be the surface magnitude (magnitude per unit solid angle \\(\\Omega_{\\text{unit}}\\), e.g. \\(1\\text{ arcmin}^2\\)), \\(m_{\\text{total}}\\) the integrated apparent magnitude, \\(F_{\\text{total}}\\) the total received flux, and \\(\\Omega_{\\text{total}}\\) the solid angle subtended by the galaxy. For a uniform patch (or mean surface brightness), the flux from unit solid angle is \\(F_{\\text{unit}} = F_{\\text{total}}(\\Omega_{\\text{unit}} / \\Omega_{\\text{total}})\\). Applying Pogson's equation:</p>
<p>$$ m_{\\text{unit}} - m_{\\text{total}} = -2.5\\log_{10}\\left(\\frac{F_{\\text{unit}}}{F_{\\text{total}}}\\right) = -2.5\\log_{10}\\left(\\frac{\\Omega_{\\text{unit}}}{\\Omega_{\\text{total}}}\\right) $$</p>
<p>$$ m_{\\text{unit}} = m_{\\text{total}} + 2.5\\log_{10}(\\Omega_{\\text{total}}) - 2.5\\log_{10}(\\Omega_{\\text{unit}}) $$</p>
<p>In a static Euclidean universe, a galaxy of physical projected area \\(A\\) at distance \\(d\\) subtends solid angle \\(\\Omega_{\\text{total}} = A / d^2\\), so:</p>
<p>$$ 2.5\\log_{10}(\\Omega_{\\text{total}}) = 2.5\\log_{10}(A) - 5\\log_{10}(d) $$</p>
<p>Meanwhile, by the distance modulus relation, \\(m_{\\text{total}} = M_{\\text{total}} + 5\\log_{10}(d) - 5\\) (with \\(d\\) in parsecs). Substituting both into \\(m_{\\text{unit}}\\):</p>
<p>$$ m_{\\text{unit}} = \\left[M_{\\text{total}} + 5\\log_{10}(d) - 5\\right] + \\left[2.5\\log_{10}(A) - 5\\log_{10}(d)\\right] - 2.5\\log_{10}(\\Omega_{\\text{unit}}) $$</p>
<p>$$ \\mathbf{m_{\\text{unit}} = M_{\\text{total}} + 2.5\\log_{10}(A) - 2.5\\log_{10}(\\Omega_{\\text{unit}}) - 5} $$</p>
<p>The \\(\\pm 5\\log_{10}(d)\\) terms cancel identically (physically, total flux drops as \\(1/d^2\\) while subtended solid angle also drops as \\(1/d^2\\), keeping flux per unit solid angle constant). Hence surface magnitude is strictly independent of distance \\(d\\) in a non-expanding universe. \\(\\blacksquare\\)</p>`
    },
    {
        uniqueId: "p4_usaaao_nao_2021",
        id: "P4",
        competition: "USAAAO",
        year: 2021,
        round: "NAO / Second Round",
        format: "free-response",
        module: "T1",
        moduleName: "Positional Astronomy and Celestial Mechanics",
        difficultyClass: "medium",
        icon: "fire",
        difficultyText: "5.8 / 10.0",
        title: "Orbital Eccentricity from State Vectors (Short Q4)",
        description: `<p><span class="nao-points-tag">[Short Q4 · 5 points]</span> An Earth satellite has the following position (\\(\\vec{r}\\)) and velocity (\\(\\vec{v}\\)) vectors at a given instant:</p>
<p>$$ \\vec{r} = 7000\\,\\hat{i} + 9000\\,\\hat{j}\\text{ (km)}, \\qquad \\vec{v} = -2\\,\\hat{i} + 5\\,\\hat{j}\\text{ (km/s)} $$</p>
<p>Calculate the eccentricity of the satellite orbit. <em>Hint: The eccentricity of the orbit is related to total energy \\(E\\) and angular momentum \\(L\\) as \\(e = \\sqrt{1 + \\frac{2EL^2}{G^2 M^2 m^3}}\\), where \\(M\\) is Earth's mass and \\(m\\) is the mass of the satellite.</em></p>
<img src="assets/img/figures/usaaao_nao/p4_usaaao_nao_2021_desc.svg" alt="USAAAO NAO 2021 P4 — Instantaneous Satellite State Vectors (r, v) in Earth Frame" class="user-diagram" onclick="window.openImageModal(this)">`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 16px;">Concept: Determining Keplerian orbital elements from instantaneous state vectors \\((\\vec{r}, \\vec{v})\\) via specific energy/angular momentum or the Laplace–Runge–Lenz eccentricity vector.</p>
<img src="assets/img/figures/usaaao_nao/p4_usaaao_nao_2021_sol.svg" alt="USAAAO NAO 2021 P4 Solution — Exact Solved Keplerian Ellipse &amp; LRL Eccentricity Vector" class="user-diagram" onclick="window.openImageModal(this)">
<p><strong>Method 1: Specific Energy &amp; Specific Angular Momentum</strong></p>
<p>Converting to SI units with \\(\\mu = GM_\\oplus = (6.6743 \\times 10^{-11})(5.9722 \\times 10^{24}) = 3.986 \\times 10^{14}\\text{ m}^3\\text{s}^{-2}\\):</p>
<ul>
    <li>Distance: \\(r = \\sqrt{7000^2 + 9000^2}\\text{ km} = \\sqrt{1.30 \\times 10^8}\\text{ km} = 1.1402 \\times 10^7\\text{ m}\\).</li>
    <li>Speed squared: \\(v^2 = (-2)^2 + 5^2 = 29\\text{ km}^2/\\text{s}^2 = 2.90 \\times 10^7\\text{ m}^2/\\text{s}^2\\).</li>
    <li>Specific orbital energy:
    $$ \\varepsilon = \\frac{E}{m} = \\frac{v^2}{2} - \\frac{\\mu}{r} = 1.450 \\times 10^7 - \\frac{3.986 \\times 10^{14}}{1.1402 \\times 10^7} = 1.450 \\times 10^7 - 3.496 \\times 10^7 = -2.046 \\times 10^7\\text{ J/kg} $$</li>
    <li>Specific angular momentum:
    $$ h = \\frac{L}{m} = |\\vec{r} \\times \\vec{v}| = |(7000)(5) - (9000)(-2)|\\text{ km}^2/\\text{s} = 53{,}000\\text{ km}^2/\\text{s} = 5.30 \\times 10^{10}\\text{ m}^2/\\text{s} $$</li>
</ul>
<p>Substituting into the eccentricity relation:</p>
<p>$$ e = \\sqrt{1 + \\frac{2\\varepsilon h^2}{\\mu^2}} = \\sqrt{1 + \\frac{2(-2.046 \\times 10^7)(5.30 \\times 10^{10})^2}{(3.986 \\times 10^{14})^2}} = \\sqrt{1 - 0.7234} = \\sqrt{0.2766} \\approx \\mathbf{0.526} \\quad (\\approx \\mathbf{0.53}) $$</p>
<p><strong>Method 2 (Alternative): Laplace–Runge–Lenz Eccentricity Vector</strong></p>
<p>$$ \\vec{e} = \\frac{\\vec{v} \\times (\\vec{r} \\times \\vec{v})}{\\mu} - \\hat{r} = \\frac{h(5\\,\\hat{i} + 2\\,\\hat{j})\\times 10^3}{\\mu} - \\frac{7\\,\\hat{i} + 9\\,\\hat{j}}{\\sqrt{130}} = (0.0509\\,\\hat{i} - 0.5234\\,\\hat{j}) \\implies e = |\\vec{e}| = \\mathbf{0.526} $$</p>`
    },
    {
        uniqueId: "p5_usaaao_nao_2021",
        id: "P5",
        competition: "USAAAO",
        year: 2021,
        round: "NAO / Second Round",
        format: "free-response",
        module: "T1",
        moduleName: "Positional Astronomy and Celestial Mechanics",
        difficultyClass: "medium",
        icon: "fire",
        difficultyText: "5.5 / 10.0",
        title: "Wait Time Until Winter Solstice Sunset in Chicago (Short Q5)",
        description: `<p><span class="nao-points-tag">[Short Q5 · 5 points]</span> An astronomer who lives in Chicago (\\(\\phi = 41.88^\\circ\\text{ N};\\ \\lambda = 87.63^\\circ\\text{ W}\\)) was very bored during the day of the winter solstice in the Northern Hemisphere, so he started thinking about the sunset. The astronomer could not wait to see the sunset on that day. Considering that the true solar time at his location was \\(2{:}30\\text{ pm}\\), how long did he have to wait to see the sunset? The declination of the Sun on the winter solstice is \\(\\delta = -23.44^\\circ\\).</p>`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 16px;">Concept: Sunset hour angle from the spherical law of cosines and conversion to true local solar time.</p>
<img src="assets/img/figures/usaaao_nao/p5_usaaao_nao_2021_sol.svg" alt="USAAAO NAO 2021 P5 Solution — Chicago Winter Solstice Diurnal Arc &amp; Sunset Hour Angle" class="user-diagram" onclick="window.openImageModal(this)">
<p><strong>Step 1: Sunset Hour Angle (\\(H\\))</strong></p>
<p>Neglecting atmospheric refraction and the finite solar disk, the Sun sets when its altitude is \\(h = 0^\\circ\\):</p>
<p>$$ \\sin h = \\sin\\phi\\sin\\delta + \\cos\\phi\\cos\\delta\\cos H = 0 \\implies \\cos H = -\\tan\\phi\\tan\\delta $$</p>
<p>Substituting \\(\\phi = 41.88^\\circ\\) and \\(\\delta = -23.44^\\circ\\):</p>
<p>$$ \\cos H = -\\tan(41.88^\\circ)\\tan(-23.44^\\circ) = (0.8966)(0.4336) = +0.3888 $$</p>
<p>$$ H = \\arccos(0.3888) = 67.12^\\circ = \\frac{67.12^\\circ}{15^\\circ/\\text{h}} = 4.475\\text{ hours} = 4^{\\text{h}}\\,28.5^{\\text{m}} $$</p>
<p><strong>Step 2: Remaining Wait Time After 2:30 pm True Solar Time</strong></p>
<p>By definition of True Solar Time, solar noon (\\(H = 0\\)) is \\(12{:}00\\text{ pm}\\), so sunset occurs at \\(12{:}00\\text{ pm} + 4^{\\text{h}}\\,28.5^{\\text{m}} = 4{:}28.5\\text{ pm}\\) True Solar Time. Subtracting \\(2{:}30\\text{ pm}\\):</p>
<p>$$ \\Delta t = 4^{\\text{h}}\\,28.5^{\\text{m}} - 2^{\\text{h}}\\,30^{\\text{m}} = 1.975\\text{ hours} \\approx \\mathbf{1\\text{ h } 58\\text{ min}} \\quad (\\text{or } 1\\text{ h } 58.5\\text{ min}) $$</p>`
    },
    {
        uniqueId: "p6_usaaao_nao_2021",
        id: "P6",
        competition: "USAAAO",
        year: 2021,
        round: "NAO / Second Round",
        format: "free-response",
        module: "T2",
        moduleName: "Radiation Physics and Relativity Fundamentals",
        difficultyClass: "medium",
        icon: "fire",
        difficultyText: "6.4 / 10.0",
        title: "Relativistic Light Clock & Time Dilation Derivation (Medium Q1)",
        description: `<p><span class="nao-points-tag">[Medium Q1 · 20 points]</span> To measure time accurately outside the Earth, engineers build a special clock, with the design as follows: there is a source of light that sends light particles (photons) straight to a reflector located at distance \\(d\\) away from the source. The reflector sends the photons back to their starting point, where there is a detector. This can measure time accurately because the speed of light \\(c\\) is constant everywhere. Then a group of engineers built a spaceship with this special clock inside. This spaceship with the clock started to move really fast at speed \\(u\\) (perpendicular to the light-clock arm, as illustrated). While the observer in the spaceship reported no issues with the clock inside the spaceship, the observer on Earth has noticed that the clock is functioning differently in a fast-moving spaceship than it is on Earth.</p>
<img src="assets/img/USAAAO_NAO_2021/P6_fig1_USAAAO_NAO_2021.jpeg" class="problem-diagram" onclick="window.openImageModal(this)" alt="USAAAO NAO 2021 P6 Relativistic Light Clock Diagram">
<div class="nao-subpart"><strong>(a)</strong> Given that the clock is at rest, what is the total traveling time (\\(\\Delta t_E\\)) of a photon from its source back to the detector?</div>
<div class="nao-subpart"><strong>(b)</strong> What is the total distance traveled by a photon \\(d_\\gamma\\) from the source back to the detector on the spaceship moving at speed \\(u\\) away from the Earth? (Here, denote the total traveling time of the photon as \\(\\Delta t_S\\).)</div>
<div class="nao-subpart"><strong>(c)</strong> What is the total time \\(\\Delta t_S\\) of a photon as it travels from the source to the detector on the moving spaceship? Answer in terms of \\(d\\), \\(c\\), and \\(\\beta = u/c\\).</div>
<div class="nao-subpart"><strong>(d)</strong> If we relate \\(\\Delta t_E\\) (non-moving frame) to \\(\\Delta t_S\\) (moving frame) as \\(\\Delta t_S = \\gamma \\Delta t_E\\), what does \\(\\gamma\\) equal? What is significant about the range of \\(\\gamma\\)?</div>
<div class="nao-subpart"><strong>(e)</strong> So far, we have only analyzed the motion from the perspective of an observer on Earth. From the perspective of an observer on the moving spaceship, how do the time on the spaceship \\(\\Delta t_S'\\) and the time on Earth \\(\\Delta t_E'\\) relate to each other?</div>
<div class="nao-subpart"><strong>(f)</strong> What can we conclude about the relative passing of time in two different frames that are in relative motion to one another?</div>`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 16px;">Concept: Einstein's postulates of special relativity—constancy of \\(c\\) and equivalence of inertial frames—applied to the transverse light clock.</p>
<img src="assets/img/figures/usaaao_nao/p6_usaaao_nao_2021_sol.svg" alt="USAAAO NAO 2021 P6 Solution — Transverse Light Clock Moving-Frame Geometry &amp; γ(β)" class="user-diagram" onclick="window.openImageModal(this)">
<p><strong>Part (a): Proper Round-Trip Time (Rest Frame)</strong></p>
<p>When the clock is at rest, the photon travels straight out a distance \\(d\\) and back a distance \\(d\\) at speed \\(c\\):</p>
<p>$$ \\mathbf{\\Delta t_E = \\frac{2d}{c}} $$</p>
<p><strong>Part (b): Total Diagonal Path Length in Earth's Frame</strong></p>
<p>In Earth's frame, during the outbound half-trip time \\(\\Delta t_S / 2\\), the spaceship advances horizontally by \\(u\\,\\frac{\\Delta t_S}{2}\\) while the photon traverses transverse distance \\(d\\). By the Pythagorean theorem, each half-leg has length \\(\\sqrt{d^2 + (u\\Delta t_S / 2)^2}\\), so the total round-trip photon path length is:</p>
<p>$$ \\mathbf{d_\\gamma = 2\\sqrt{d^2 + \\left(\\frac{u\\,\\Delta t_S}{2}\\right)^2}} $$</p>
<p><strong>Part (c): Dilated Round-Trip Time \\(\\Delta t_S\\)</strong></p>
<p>By the invariance of the speed of light, \\(d_\\gamma = c\\,\\Delta t_S\\):</p>
<p>$$ 2\\sqrt{d^2 + \\frac{u^2 \\Delta t_S^2}{4}} = c\\,\\Delta t_S \\implies 4d^2 + u^2 \\Delta t_S^2 = c^2 \\Delta t_S^2 \\implies \\Delta t_S^2(c^2 - u^2) = 4d^2 $$</p>
<p>Factoring \\(c^2\\) and substituting \\(\\beta = u/c\\):</p>
<p>$$ \\mathbf{\\Delta t_S = \\frac{2d}{\\sqrt{c^2 - u^2}} = \\frac{2d}{c}\\cdot\\frac{1}{\\sqrt{1 - \\beta^2}}} $$</p>
<p><strong>Part (d): Lorentz Factor \\(\\gamma\\) and Its Range</strong></p>
<p>Comparing \\(\\Delta t_S = \\gamma \\Delta t_E\\) with \\(\\Delta t_E = 2d/c\\) yields:</p>
<p>$$ \\mathbf{\\gamma = \\frac{1}{\\sqrt{1 - \\beta^2}}} $$</p>
<p>Because no massive object can reach or exceed the speed of light (\\(0 \\le \\beta < 1\\)), the Lorentz factor always satisfies \\(\\mathbf{\\gamma \\ge 1}\\) (strictly \\(\\gamma > 1\\) for any non-zero speed \\(u > 0\\)), diverging to \\(+\\infty\\) as \\(\\beta \\to 1^-\\). Thus, a moving clock always ticks more slowly than a stationary clock.</p>
<p><strong>Part (e): Reciprocity from the Spaceship's Inertial Frame</strong></p>
<p>By the principle of relativity, all inertial frames are physically equivalent: from the spaceship observer's frame, the spaceship is at rest and Earth is receding at speed \\(u\\). Therefore, the roles reverse symmetrically:</p>
<p>$$ \\mathbf{\\Delta t_E' = \\gamma\\,\\Delta t_S'} $$</p>
<p>The spaceship observer measures Earth's clocks ticking more slowly by the exact same factor \\(\\gamma\\).</p>
<p><strong>Part (f): Conclusion on Relative Time Passage</strong></p>
<p>Time is not absolute—<strong>time dilation is symmetric between inertial frames</strong>: any inertial observer measures clocks in a frame moving relative to them as running slower by the factor \\(\\gamma = (1 - \\beta^2)^{-1/2}\\) compared to identical clocks at rest in their own frame.</p>`
    },
    {
        uniqueId: "p7_usaaao_nao_2021",
        id: "P7",
        competition: "USAAAO",
        year: 2021,
        round: "NAO / Second Round",
        format: "free-response",
        module: "T1",
        moduleName: "Positional Astronomy and Celestial Mechanics",
        difficultyClass: "hard",
        icon: "fire",
        difficultyText: "7.8 / 10.0",
        title: "Hohmann vs. Bi-Elliptic Transfer Orbits to Jupiter (Medium Q2)",
        description: `<p><span class="nao-points-tag">[Medium Q2 · 30 points]</span> You want to send a rocket with an instrument to analyze the atmosphere of Jupiter. In order to get there, you decide to use a Hohmann transfer orbit. \\(r_E = 1\\text{ AU}\\) and \\(r_J = 5\\text{ AU}\\) represent the radii of Earth's and Jupiter's circular orbits around the Sun, respectively. \\(m\\), \\(M_E\\), \\(M_J\\), and \\(M_S\\) represent the masses of your rocket, Earth, Jupiter, and Sun, respectively. Ignore planetary gravitational influences. You may use any other variables you would like if you clearly define them first. Refer to the figures below. Show your work for all derivations.</p>
<img src="assets/img/USAAAO_NAO_2021/P7_fig1_USAAAO_NAO_2021.jpeg" class="problem-diagram" onclick="window.openImageModal(this)" alt="USAAAO NAO 2021 P7 Figure 1 Hohmann Transfer">
<div style="text-align:center; font-size:0.85rem; color:var(--text-muted); margin-bottom:12px;">Figure 1: Hohmann Transfer</div>
<img src="assets/img/USAAAO_NAO_2021/P7_fig2_USAAAO_NAO_2021.jpeg" class="problem-diagram" onclick="window.openImageModal(this)" alt="USAAAO NAO 2021 P7 Figure 2 Bi-elliptic Transfer">
<div style="text-align:center; font-size:0.85rem; color:var(--text-muted); margin-bottom:16px;">Figure 2: Bi-elliptic Transfer</div>
<div class="nao-subpart"><strong>(a)</strong> Explain which two (relevant) physical quantities are conserved during this transfer orbit. Write down their statements mathematically.</div>
<div class="nao-subpart"><strong>(b)</strong> How long will it take to reach Jupiter?</div>
<div class="nao-subpart"><strong>(c)</strong> Halfway through its path to Jupiter, an unrealistic comet passes right next to your rocket and its icy tail freezes your rocket fuel. What is the maximum amount of time that you can afford to pass until you need the fuel to be once again unfrozen?</div>
<div class="nao-subpart"><strong>(d)</strong> Knowing that this comet will come in the way, your colleague suggests a bi-elliptic transfer orbit instead, with a peak distance of \\(12\\,r_E\\). Write equations describing how long it will now take to reach Jupiter. Will this solution always avoid the comet?</div>
<p>Now that you've compared the orbital times, you want to try and calculate the difference in efficiency.</p>
<div class="nao-subpart"><strong>(e)</strong> Derive the \\(\\Delta v\\) for each orbital transition in the Hohmann transfer, and sum them to find the total \\(\\Delta v\\).</div>
<div class="nao-subpart"><strong>(f)</strong> Derive the \\(\\Delta v\\) for each orbital transition in the bi-elliptic transfer, and sum them to find the total \\(\\Delta v\\).</div>
<div class="nao-subpart"><strong>(g)</strong> Factoring in all your previous results, which transfer would you like to use? Why?</div>`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 16px;">Concept: Conservation laws in two-body Keplerian transfers, transit times via Kepler's Third Law, and \\(\\Delta v\\) efficiency comparison between Hohmann and bi-elliptic transfers (critical radius ratio \\(r_2/r_1 \\approx 11.94\\)).</p>
<img src="assets/img/figures/usaaao_nao/p7_usaaao_nao_2021_sol.svg" alt="USAAAO NAO 2021 P7 Solution — Exact Hohmann vs. Bi-Elliptic Δv/v_1 Crossover Curve" class="user-diagram" onclick="window.openImageModal(this)">
<p><strong>Part (a): Conserved Physical Quantities</strong></p>
<p>During coasting flight solely under the Sun's conservative central gravitational force, both <strong>angular momentum</strong> and <strong>total mechanical energy</strong> are conserved:</p>
<ul>
    <li><strong>Angular Momentum:</strong> \\(L = m|\\vec{r} \\times \\vec{v}| = \\text{const}\\); at perihelion (\\(r_E, v_E\\)) and aphelion (\\(r_J, v_J\\)), \\(m r_E v_E = m r_J v_J\\).</li>
    <li><strong>Total Mechanical Energy:</strong> \\(E_{\\text{tot}} = \\frac{1}{2}mv^2 - \\frac{GM_S m}{r} = -\\frac{GM_S m}{2a} = \\text{const}\\), so \\(\\frac{1}{2}mv_E^2 - \\frac{GM_S m}{r_E} = \\frac{1}{2}mv_J^2 - \\frac{GM_S m}{r_J}\\).</li>
</ul>
<p><strong>Part (b): Hohmann Transfer Transit Time</strong></p>
<p>The Hohmann transfer ellipse has semi-major axis \\(a = \\frac{r_E + r_J}{2} = \\frac{1 + 5}{2} = 3\\text{ AU}\\). By Kepler's Third Law (\\(P_{\\text{yr}} = a_{\\text{AU}}^{3/2}\\)), the one-way transfer time is half the orbital period:</p>
<p>$$ T_{\\text{Hoh}} = \\frac{1}{2}\\left(\\frac{r_E + r_J}{2}\\right)^{3/2} = \\pi\\sqrt{\\frac{(r_E + r_J)^3}{8GM_S}} = \\frac{1}{2}(3)^{3/2}\\text{ yr} \\approx \\mathbf{2.60\\text{ years}} $$</p>
<p><strong>Part (c): Maximum Acceptable Fuel-Freeze Time</strong></p>
<p><strong>Unlimited time.</strong> Because planetary gravitational perturbations are ignored, if the second burn at aphelion is missed, the spacecraft simply remains indefinitely in the closed Hohmann transfer ellipse oscillating between \\(r_E\\) and \\(r_J\\). Whenever the fuel thaws, the mission can simply wait for a subsequent aphelion rendezvous with Jupiter to fire \\(\\Delta v_2\\).</p>
<p><strong>Part (d): Bi-Elliptic Transfer Time &amp; Comet Avoidance</strong></p>
<p>With intermediate apoapsis \\(X = 12\\,r_E = 12\\text{ AU}\\), the two half-ellipses have semi-major axes \\(a_1 = \\frac{r_E + X}{2} = 6.5\\,r_E = 6.5\\text{ AU}\\) and \\(a_2 = \\frac{r_J + X}{2} = \\frac{12r_E + r_J}{2} = 8.5\\text{ AU}\\). Total transit time is the sum of both half-periods:</p>
<p>$$ T_{\\text{bi}} = \\frac{1}{2}\\left(a_1^{3/2} + a_2^{3/2}\\right) = \\pi\\sqrt{\\frac{a_1^3}{GM_S}} + \\pi\\sqrt{\\frac{a_2^3}{GM_S}} = \\frac{1}{2}\\left(6.5^{3/2} + 8.5^{3/2}\\right)\\text{ yr} \\approx 8.29 + 12.39 = \\mathbf{20.68\\text{ years}} $$</p>
<p><strong>Does a bi-elliptic transfer always avoid the comet? No.</strong> Because \\(X > r_J\\) is a free parameter (and even for \\(X = 12\\,r_E\\) the trajectory still crosses the same heliocentric radius belt \\(r_E < r < r_J\\)), if \\(X\\) is close to \\(r_J\\) the first leg nearly overlaps the Hohmann path, and in general any trajectory traversing \\(r_E \\to r_J\\) can still intersect a comet unless timed specifically.</p>
<p><strong>Part (e): Hohmann Transfer \\(\\Delta v\\) Budget</strong></p>
<p>Using the vis-viva equation \\(v^2 = GM_S\\left(\\frac{2}{r} - \\frac{1}{a}\\right)\\) with \\(a = \\frac{r_E + r_J}{2}\\):</p>
<p>$$ \\Delta v_1 = \\sqrt{GM_S\\left(\\frac{2}{r_E} - \\frac{2}{r_E + r_J}\\right)} - \\sqrt{\\frac{GM_S}{r_E}}, \\qquad \\Delta v_2 = \\sqrt{\\frac{GM_S}{r_J}} - \\sqrt{GM_S\\left(\\frac{2}{r_J} - \\frac{2}{r_E + r_J}\\right)} $$</p>
<p>$$ \\Delta v_{\\text{Hoh}} = \\Delta v_1 + \\Delta v_2 = \\sqrt{GM_S}\\left(\\sqrt{\\frac{2}{r_E} - \\frac{2}{r_E+r_J}} - \\sqrt{\\frac{1}{r_E}} + \\sqrt{\\frac{1}{r_J}} - \\sqrt{\\frac{2}{r_J} - \\frac{2}{r_E+r_J}}\\right) $$</p>
<p>For \\(r_E = 1\\text{ AU},\\ r_J = 5\\text{ AU}\\): \\(\\Delta v_1 = (\\sqrt{5/3} - 1)v_E = 0.2910\\,v_E\\), \\(\\Delta v_2 = (\\sqrt{1/5} - \\sqrt{1/15})v_E = 0.1890\\,v_E\\), so \\(\\mathbf{\\Delta v_{\\text{Hoh}} = 0.4800\\,v_E \\approx 14.30\\text{ km/s}}\\).</p>
<p><strong>Part (f): Bi-Elliptic Transfer \\(\\Delta v\\) Budget (\\(X = 12\\,r_E\\))</strong></p>
<p>With \\(a_1 = \\frac{r_E + X}{2} = 6.5\\,r_E\\) and \\(a_2 = \\frac{r_J + X}{2} = 8.5\\,r_E\\), the three tangential impulse burns are:</p>
<ul>
    <li>Burn 1 (Earth departure, prograde): \\(\\Delta v_1 = \\sqrt{GM_S}\\left(\\sqrt{\\frac{2}{r_E} - \\frac{1}{a_1}} - \\sqrt{\\frac{1}{r_E}}\\right) = 0.3587\\,v_E\\).</li>
    <li>Burn 2 (at apoapsis \\(X = 12\\,r_E\\), prograde): \\(\\Delta v_2 = \\sqrt{GM_S}\\left(\\sqrt{\\frac{2}{X} - \\frac{1}{a_2}} - \\sqrt{\\frac{2}{X} - \\frac{1}{a_1}}\\right) = 0.1080\\,v_E\\).</li>
    <li>Burn 3 (Jupiter arrival, retrograde capture): \\(\\Delta v_3 = \\sqrt{GM_S}\\left(\\sqrt{\\frac{2}{r_J} - \\frac{1}{a_2}} - \\sqrt{\\frac{1}{r_J}}\\right) = 0.0844\\,v_E\\).</li>
</ul>
<p>$$ \\Delta v_{\\text{bi}} = \\Delta v_1 + \\Delta v_2 + \\Delta v_3 = \\mathbf{0.5511\\,v_E \\approx 16.41\\text{ km/s}} $$</p>
<p><strong>Part (g): Optimal Transfer Choice</strong></p>
<p>Choose the <strong>Hohmann transfer</strong>. Because \\(r_J / r_E = 5 < 11.94\\) (the critical threshold where bi-elliptic transfers can beat Hohmann in \\(\\Delta v\\)), the Hohmann transfer is <strong>both vastly faster</strong> (\\(2.60\\text{ yr}\\) vs. \\(20.68\\text{ yr}\\)) and <strong>more fuel-efficient</strong> (\\(0.480\\,v_E\\) vs. \\(0.551\\,v_E\\)), and a bi-elliptic transfer does not even guarantee comet avoidance.</p>`
    },
    {
        uniqueId: "p8_usaaao_nao_2021",
        id: "P8",
        competition: "USAAAO",
        year: 2021,
        round: "NAO / Second Round",
        format: "free-response",
        module: "T1",
        moduleName: "Positional Astronomy and Celestial Mechanics",
        difficultyClass: "hard",
        icon: "fire",
        difficultyText: "8.0 / 10.0",
        title: "Radial Satellite Ejection from a Circular Space Station Orbit (Medium Q3)",
        description: `<p><span class="nao-points-tag">[Medium Q3 · 30 points]</span> A space station of mass \\(M\\) (printed as \\(m\\) in the original prompt) is orbiting a planet of mass \\(M_0\\) on a circular orbit of radius \\(r\\). At a certain moment, a satellite of mass \\(m\\) is launched from the space station with a relative velocity \\(\\vec{w}\\) oriented towards the center of the planet. Assume that \\(w < \\sqrt{\\frac{GM_0}{r}}\\).</p>
<img src="assets/img/figures/usaaao_nao/p8_usaaao_nao_2021_desc.svg" alt="USAAAO NAO 2021 P8 — Radial Satellite Ejection from Circular Space Station Orbit" class="user-diagram" onclick="window.openImageModal(this)">
<div class="nao-subpart"><strong>(a)</strong> Justify the shape of the satellite's orbit after launching and, for the satellite–planet system, determine the following quantities:
<ol>
    <li>Satellite's velocity relative to the planet, immediately after launch, \\(v\\)</li>
    <li>Total angular momentum of the satellite–planet system, \\(L_{P,\\text{Sat}}\\)</li>
    <li>Satellite's orbit semi-major and semi-minor axes, \\(a_{\\text{Sat}}\\) and \\(b_{\\text{Sat}}\\)</li>
    <li>Satellite's orbit eccentricity, \\(\\epsilon_{\\text{Sat}}\\)</li>
    <li>Apogee and perigee distances, \\(r_{\\max,\\text{Sat}}\\) and \\(r_{\\min,\\text{Sat}}\\)</li>
    <li>Satellite's minimum velocity, \\(v_{\\min,\\text{Sat}}\\), and maximum velocity, \\(v_{\\max,\\text{Sat}}\\), on its orbit</li>
    <li>Total energy of the satellite–planet system, \\(E_{\\text{Sat},P}\\)</li>
</ol></div>
<div class="nao-subpart"><strong>(b)</strong> Determine the shape of the space station's orbit relative to the planet after the satellite was launched.</div>`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 16px;">Concept: Orthogonal radial impulse perturbation to a circular Keplerian orbit—exact derivation of all orbital elements via conservation of energy and angular momentum.</p>
<img src="assets/img/figures/usaaao_nao/p8_usaaao_nao_2021_sol.svg" alt="USAAAO NAO 2021 P8 Solution — Exact Post-Ejection Ellipse (Semi-Latus Rectum p = r)" class="user-diagram" onclick="window.openImageModal(this)">
<p><strong>Part (a): Satellite Post-Launch Orbit &amp; Complete Orbital Elements</strong></p>
<p>Before launch, the circular orbital speed around the planet is \\(u = \\sqrt{\\frac{GM_0}{r}}\\), directed tangentially (perpendicular to the radial vector \\(\\vec{r}\\)). Immediately after receiving radial velocity \\(\\vec{w} \\perp \\vec{u}\\) toward the planet:</p>
<p><strong>(1) Launch Velocity Magnitude:</strong></p>
<p>$$ \\vec{v} = \\vec{u} + \\vec{w} \\implies \\mathbf{v = \\sqrt{u^2 + w^2} = \\sqrt{w^2 + \\frac{GM_0}{r}}} $$</p>
<p><strong>(7) Total Energy &amp; Justification of Elliptical Orbit:</strong></p>
<p>$$ E_{\\text{Sat},P} = \\frac{1}{2}mv^2 - \\frac{GM_0 m}{r} = \\frac{m}{2}\\left(w^2 + \\frac{GM_0}{r}\\right) - \\frac{GM_0 m}{r} = \\mathbf{\\frac{m}{2}\\left(w^2 - \\frac{GM_0}{r}\\right) = -\\frac{m(GM_0 - rw^2)}{2r}} $$</p>
<p>Since \\(w < \\sqrt{GM_0/r}\\), we have \\(E_{\\text{Sat},P} < 0\\) (bound orbit), and because \\(\\vec{v}\\) now has a non-zero radial component (\\(w > 0\\)), the orbit cannot remain circular. Hence the satellite enters a bound <strong>elliptical orbit</strong> with the planet at one focus.</p>
<p><strong>(2) Total Angular Momentum:</strong></p>
<p>Because \\(\\vec{w}\\) is antiparallel to \\(\\vec{r}\\) (\\(\\vec{r} \\times \\vec{w} = 0\\)) and \\(\\vec{u} \\perp \\vec{r}\\), the radial impulse produces zero torque about the planet:</p>
<p>$$ L_{P,\\text{Sat}} = |\\vec{r} \\times m(\\vec{u} + \\vec{w})| = m r u = \\mathbf{m\\sqrt{GM_0 r}} $$</p>
<p><strong>(3) Semi-Major Axis (\\(a_{\\text{Sat}}\\)) and Semi-Minor Axis (\\(b_{\\text{Sat}}\\)):</strong></p>
<p>From \\(E_{\\text{Sat},P} = -\\frac{GM_0 m}{2a_{\\text{Sat}}}\\):</p>
<p>$$ \\mathbf{a_{\\text{Sat}} = \\frac{GM_0 r}{GM_0 - r w^2}} \\quad (> r) $$</p>
<p>Using the elliptical angular momentum identity \\(L_{P,\\text{Sat}} = m b_{\\text{Sat}} \\sqrt{\\frac{GM_0}{a_{\\text{Sat}}}}\\) (equivalently \\(p = b_{\\text{Sat}}^2 / a_{\\text{Sat}} = \\frac{L^2}{GM_0 m^2} = r\\), notice the semi-latus rectum equals \\(r\\)!):</p>
<p>$$ b_{\\text{Sat}} = \\sqrt{a_{\\text{Sat}}\\,r} = \\mathbf{r\\sqrt{\\frac{GM_0}{GM_0 - r w^2}}} $$</p>
<p><strong>(4) Orbital Eccentricity (\\(\\epsilon_{\\text{Sat}}\\)):</strong></p>
<p>$$ \\epsilon_{\\text{Sat}} = \\sqrt{1 - \\frac{b_{\\text{Sat}}^2}{a_{\\text{Sat}}^2}} = \\sqrt{1 - \\frac{GM_0 - rw^2}{GM_0}} = \\mathbf{w\\sqrt{\\frac{r}{GM_0}}} = \\frac{w}{u} $$</p>
<p><strong>(5) Perigee and Apogee Distances:</strong></p>
<p>Using \\(r_{\\min,\\text{Sat}} = a_{\\text{Sat}}(1 - \\epsilon_{\\text{Sat}})\\) and \\(r_{\\max,\\text{Sat}} = a_{\\text{Sat}}(1 + \\epsilon_{\\text{Sat}})\\) (equivalently solving the quadratic energy–angular momentum equation \\((w^2 - GM_0/r)r_{\\text{aps}}^2 + 2GM_0 r_{\\text{aps}} - GM_0 r = 0\\)):</p>
<p>$$ \\mathbf{r_{\\min,\\text{Sat}} = \\frac{r\\left(GM_0 - w\\sqrt{GM_0 r}\\right)}{GM_0 - r w^2} = \\frac{r}{1 + w\\sqrt{r/(GM_0)}}} $$</p>
<p>$$ \\mathbf{r_{\\max,\\text{Sat}} = \\frac{r\\left(GM_0 + w\\sqrt{GM_0 r}\\right)}{GM_0 - r w^2} = \\frac{r}{1 - w\\sqrt{r/(GM_0)}}} $$</p>
<p><strong>(6) Maximum and Minimum Orbital Speeds:</strong></p>
<p>From angular momentum conservation \\(v_{\\max,\\text{Sat}} = \\frac{\\sqrt{GM_0 r}}{r_{\\min,\\text{Sat}}}\\) and \\(v_{\\min,\\text{Sat}} = \\frac{\\sqrt{GM_0 r}}{r_{\\max,\\text{Sat}}}\\):</p>
<p>$$ \\mathbf{v_{\\max,\\text{Sat}} = \\sqrt{\\frac{GM_0}{r}} + w = \\frac{GM_0 - w^2 r}{GM_0 - w\\sqrt{GM_0 r}}\\sqrt{\\frac{GM_0}{r}}} $$</p>
<p>$$ \\mathbf{v_{\\min,\\text{Sat}} = \\sqrt{\\frac{GM_0}{r}} - w = \\frac{GM_0 - w^2 r}{GM_0 + w\\sqrt{GM_0 r}}\\sqrt{\\frac{GM_0}{r}}} $$</p>
<p><strong>Part (b): Shape of the Space Station's Post-Launch Orbit</strong></p>
<p>By conservation of linear momentum during the radial ejection, the space station (of post-launch mass \\(M \\ge m\\)) acquires an opposite outward radial recoil velocity \\(\\vec{W} = -\\frac{m}{M}\\vec{w}\\) perpendicular to \\(\\vec{u}\\), giving total speed \\(V = \\sqrt{u^2 + W^2}\\) with \\(W = \\frac{m}{M}w \\le w < \\sqrt{GM_0/r}\\). Its post-launch mechanical energy is:</p>
<p>$$ E_{\\text{Sta},P} = \\frac{1}{2}M\\left(W^2 + \\frac{GM_0}{r}\\right) - \\frac{GMM_0}{r} = \\frac{1}{2}M\\left(W^2 - \\frac{GM_0}{r}\\right) < 0 $$</p>
<p>Because \\(E_{\\text{Sta},P} < 0\\) and the station now possesses a non-zero outward radial velocity component \\(W > 0\\), the space station also moves on a bound <strong>elliptical orbit</strong> around the planet.</p>`
    },
    {
        uniqueId: "p9_usaaao_nao_2021",
        id: "P9",
        competition: "USAAAO",
        year: 2021,
        round: "NAO / Second Round",
        format: "free-response",
        module: "T12",
        moduleName: "Cosmology and the Structure of the Universe",
        difficultyClass: "hard",
        icon: "fire",
        difficultyText: "9.0 / 10.0",
        title: "Big Bang Nucleosynthesis, Deuterium Bottleneck & Baryon Asymmetry (Long Q1)",
        description: `<p><span class="nao-points-tag">[Long Q1 · 40 points]</span> In the very early universe, everything is in thermodynamic equilibrium and particles are freely created, destroyed, and converted between each other due to the high temperature. In one such process, the reaction converting between neutrons and protons happens at a very high rate. In thermal equilibrium, the relative number density of particle species is given approximately by the Boltzmann factor:</p>
<p>$$ n_i \\propto \\exp\\left[-\\frac{E_i}{k_B T}\\right], $$</p>
<p>where \\(E_i = m_i c^2\\) is the rest energy. Additionally, the temperature during the radiation-dominated early universe is given by \\(T(t) \\approx 10^{10}\\text{ K}\\left(\\frac{t}{1\\text{ s}}\\right)^{-1/2}\\), where \\(t\\) is the time since the Big Bang.</p>
<div class="nao-subpart"><strong>(a) (4 points)</strong> At a temperature where \\(k_B T \\approx 0.8\\text{ MeV}\\), known as the freeze-out temperature, the neutrino interactions essentially stop, preventing further conversion between protons and neutrons.
<ol style="list-style-type: lower-roman;">
    <li>(2 points) About how long after the Big Bang did this occur?</li>
    <li>(2 points) At the freeze-out temperature, what was the equilibrium ratio of the number density of neutrons to that of protons?</li>
</ol></div>
<div class="nao-subpart"><strong>(b) (3 points)</strong> Free neutrons are unstable, and decay into protons with a characteristic decay time of \\(\\tau = 886\\text{ s}\\) (the time for which the number of neutrons drops to \\(1/e\\) of the original amount). Given that helium nuclei only formed \\(t_{\\text{nuc}} = 200\\text{ s}\\) after freezing out, what was the ratio of the number density of neutrons to that of protons when the helium nuclei formed?</div>
<div class="nao-subpart"><strong>(c) (7 points)</strong> While trace amounts of several small nuclei were formed during Big Bang Nucleosynthesis (BBN), assume that all neutrons go into forming helium-4.
<ol style="list-style-type: lower-roman;">
    <li>(5 points) After the helium nuclei formed, what was the ratio of the number of helium-4 nuclei to the number of hydrogen nuclei?</li>
    <li>(2 points) Approximating the mass of helium-4 as 4 times that of H (for this part only), what fraction of baryonic mass in the universe is helium?</li>
</ol></div>
<div class="nao-subpart"><strong>(d) (2 points)</strong> Albert the Astronomer claims that in older galaxies, the mass fraction of hydrogen should gradually be increasing, as neutrons slowly continue to decay into protons. Is his claim correct? If not, explain.</div>
<div class="nao-subpart"><strong>(e) (7 points)</strong> Suppose a certain region of a galaxy has a density of \\(10^{-19}\\text{ kg/m}^3\\) and is composed of \\(70\\%\\) hydrogen and \\(30\\%\\) helium-4 by mass (ignore any heavier elements). Because the region is gravitationally bound, this density doesn't change significantly with the expansion of the universe; approximate it as constant. Assume hydrogen is converted into helium by the fusion reaction \\(4\\,{}^1\\text{H}^+ + 2e^- \\to {}^4\\text{He}^{2+} + 2\\nu_e\\), where the electron \\(e^-\\) and electron neutrino \\(\\nu_e\\) are of negligible mass, and \\(m_{\\text{He}} = 3728.4\\text{ MeV}/c^2\\).
<ol style="list-style-type: lower-roman;">
    <li>(4 points) Over the entire time since BBN, how much energy does this process release per cubic kiloparsec? Give your answer in joules per cubic kiloparsec.</li>
    <li>(3 points) Assuming the age of the universe is \\(13.8\\text{ billion years}\\), calculate the average luminosity density in solar luminosities per cubic kiloparsec.</li>
</ol></div>
<p>Let's go back and explore how we arrived at \\(t_{\\text{nuc}} \\approx 200\\text{ s}\\), defining \\(t_{\\text{nuc}}\\) as the time at which half the neutrons fused with protons into deuterium (\\({}^2\\text{H}\\)). From the Maxwell–Boltzmann equation, the relative abundances of deuterium, protons, and neutrons satisfy:</p>
<p>$$ \\frac{n_D}{n_p n_n} = 6\\left(\\frac{m_n k_B T}{\\pi \\hbar^2}\\right)^{-3/2}\\exp\\left(\\frac{B_D}{k_B T}\\right), $$</p>
<p>where \\(B_D = (m_p + m_n - m_D)c^2 = 2.22\\text{ MeV}\\) is the deuterium binding energy.</p>
<div class="nao-subpart"><strong>(f) (3 points)</strong> The number density of photons is given by \\(n_\\gamma = 0.243\\left(\\frac{k_B T}{\\hbar c}\\right)^3\\). Find an expression for the number density of protons \\(n_p\\) in terms of the temperature \\(T\\) and the baryon-to-photon ratio \\(\\eta\\). You may use your answer to part (b).</div>
<div class="nao-subpart"><strong>(g) (3 points)</strong> Find the present-day baryon-to-photon ratio. The CMB temperature is \\(2.725\\text{ K}\\), and the present-day density parameter for baryonic matter is \\(\\Omega_{b,0} = \\rho_{b,0}/\\rho_{c,0} = 0.04\\), where \\(\\rho_c = \\frac{3H^2}{8\\pi G}\\) and \\(H_0 = 70\\text{ km/s/Mpc}\\).</div>
<div class="nao-subpart"><strong>(h) (8 points)</strong> Assuming the baryon-to-photon ratio is fixed since the Big Bang:
<ol style="list-style-type: lower-roman;">
    <li>(5 points) Find an equation involving \\(T_{\\text{nuc}}\\) (the temperature at time \\(t = t_{\\text{nuc}}\\)) and known constants.</li>
    <li>(1 point) What temperature \\(T_{\\text{nuc}}\\) does \\(t_{\\text{nuc}} = 200\\text{ s}\\) correspond to?</li>
    <li>(2 points) Verify that this temperature solves your equation in part (h)(i).</li>
</ol></div>
<div class="nao-subpart"><strong>(i) (3 points)</strong> Find the quark–antiquark asymmetry \\(\\delta_q \\equiv \\frac{n_q - n_{\\bar{q}}}{n_q + n_{\\bar{q}}} \\ll 1\\) (assuming \\(\\gamma + \\gamma \\leftrightarrow q + \\bar{q}\\) annihilation leaves over excess quarks to form nucleons) that would yield the baryon-to-photon ratio found in part (g).</div>`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 16px;">Concept: Big Bang Nucleosynthesis (BBN) freeze-out, free-neutron beta decay, primordial helium mass fraction \\(Y_p\\), nuclear Saha equation for the deuterium bottleneck, and baryogenesis asymmetry.</p>
<img src="assets/img/figures/usaaao_nao/p9_usaaao_nao_2021_sol.svg" alt="USAAAO NAO 2021 P9 Solution — BBN Neutron-to-Proton Freeze-Out &amp; Deuterium Bottleneck" class="user-diagram" onclick="window.openImageModal(this)">
<p><strong>Part (a): Weak Freeze-Out Time &amp; Neutron-to-Proton Ratio</strong></p>
<ul>
    <li><strong>(i)</strong> At \\(k_B T = 0.8\\text{ MeV} = 1.282 \\times 10^{-13}\\text{ J}\\), the temperature is \\(T = \\frac{1.282 \\times 10^{-13}}{1.3806 \\times 10^{-23}} = 9.28 \\times 10^9\\text{ K}\\). Solving \\(T(t) = 10^{10}\\text{ K}\\,(t/1\\text{ s})^{-1/2}\\):
    $$ t = \\left(\\frac{10^{10}}{9.28 \\times 10^9}\\right)^2 \\text{ s} \\approx \\mathbf{1.16\\text{ s}} $$</li>
    <li><strong>(ii)</strong> Using \\((m_n - m_p)c^2 = 939.57 - 938.27 = 1.293\\text{ MeV}\\) (official key uses \\(1.3\\text{ MeV}\\)):
    $$ \\left(\\frac{n_n}{n_p}\\right)_0 = \\exp\\left[-\\frac{(m_n - m_p)c^2}{k_B T}\\right] = \\exp\\left(-\\frac{1.3}{0.8}\\right) \\approx \\mathbf{0.197} \\quad (0.199\\text{ with }1.293\\text{ MeV}) $$</li>
</ul>
<p><strong>Part (b): Neutron Decay Before Helium Synthesis (\\(t_{\\text{nuc}} = 200\\text{ s}\\))</strong></p>
<p>Starting from \\(0.197\\) neutrons per proton, free neutron decay reduces neutrons to \\(n_n = 0.197\\,e^{-200/886} = 0.157\\), while each decayed neutron converts into a proton (increasing protons to \\(1 + (0.197 - 0.157) = 1.040\\)):</p>
<p>$$ \\left(\\frac{n_n}{n_p}\\right)_{\\text{nuc}} = \\frac{0.157}{1.040} = \\mathbf{0.151} \\quad (0.152\\text{ unrounded}) $$</p>
<p><strong>Part (c): Primordial Helium-4 Abundance</strong></p>
<ul>
    <li><strong>(i) Number Ratio:</strong> Pairing every 2 neutrons with 2 protons yields \\(n_{\\text{He}} = n_n/2 = 0.0755\\) helium nuclei per original proton, leaving \\(n_{\\text{H}} = n_p - n_n = 1 - 0.151 = 0.849\\) free hydrogen nuclei:
    $$ \\frac{n_{\\text{He}}}{n_{\\text{H}}} = \\frac{0.0755}{0.849} \\approx \\mathbf{0.089} $$</li>
    <li><strong>(ii) Primordial Helium Mass Fraction (\\(Y_p\\)):</strong>
    $$ Y_p = \\frac{4 n_{\\text{He}}}{n_{\\text{H}} + 4 n_{\\text{He}}} = \\frac{4(0.089)}{1 + 4(0.089)} = \\frac{0.356}{1.356} \\approx \\mathbf{26.3\\%} \\quad (\\text{equivalently } \\frac{2(n_n/n_p)}{1 + n_n/n_p} = 0.2624) $$</li>
</ul>
<p><strong>Part (d): Evaluation of Albert's Claim</strong></p>
<p><strong>Albert is incorrect.</strong> Only <em>free</em> neutrons undergo beta decay (\\(\\tau = 886\\text{ s}\\)); neutrons bound inside stable nuclei like \\({}^4\\text{He}\\) do not decay. Moreover, stellar nucleosynthesis over cosmic history fuses hydrogen <em>into</em> helium and heavier elements, so the hydrogen mass fraction <em>decreases</em> rather than increases in older galaxies.</p>
<p><strong>Part (e): Galactic Stellar Fusion Energy &amp; Luminosity Density</strong></p>
<ul>
    <li><strong>(i)</strong> Each \\(4\\,{}^1\\text{H} \\to {}^4\\text{He}\\) reaction releases \\(\\Delta E = 4(938.3) - 3728.4 = 24.8\\text{ MeV}\\) (note: using exact \\(m_p = 938.27\\text{ MeV}\\) gives \\(24.68\\text{ MeV}\\)). Hydrogen mass fraction declined from \\(1 - 0.263 = 73.7\\%\\) to \\(70.0\\%\\), so \\(\\Delta\\rho_{\\text{H}} = 0.037 \\times 10^{-19} = 3.7 \\times 10^{-21}\\text{ kg/m}^3\\) of hydrogen fused into helium. Multiplying by \\((1\\text{ kpc})^3 = (3.086 \\times 10^{19}\\text{ m})^3 = 2.939 \\times 10^{58}\\text{ m}^3\\):
    $$ u_E = \\frac{24.8\\text{ MeV} \\times 1.6022 \\times 10^{-13}\\text{ J/MeV}}{4(1.6726 \\times 10^{-27}\\text{ kg})} \\times (3.7 \\times 10^{-21}\\text{ kg/m}^3) \\times (2.939 \\times 10^{58}\\text{ m}^3/\\text{kpc}^3) \\approx \\mathbf{6.5 \\times 10^{52}\\text{ J/kpc}^3} $$</li>
    <li><strong>(ii)</strong> Dividing by the age of the universe \\(t_0 = 13.8\\text{ Gyr} = 4.355 \\times 10^{17}\\text{ s}\\) and \\(L_\\odot \\approx 3.83 \\times 10^{26}\\text{ W}\\):
    $$ \\mathcal{L} = \\frac{6.5 \\times 10^{52}\\text{ J/kpc}^3}{(4.355 \\times 10^{17}\\text{ s})(3.85 \\times 10^{26}\\text{ W}/L_\\odot)} \\approx \\mathbf{3.9 \\times 10^8\\ L_\\odot/\\text{kpc}^3} $$</li>
</ul>
<p><strong>Part (f): Proton Number Density \\(n_p(T, \\eta)\\)</strong></p>
<p>With \\(n_n/n_p = 0.151\\), protons comprise a fraction \\(\\frac{1}{1 + 0.151} = 0.869\\) of all baryons (\\(n_b = \\eta n_\\gamma\\)):</p>
<p>$$ \\mathbf{n_p = 0.869\\,\\eta n_\\gamma = 0.869(0.243)\\eta\\left(\\frac{k_B T}{\\hbar c}\\right)^3 = 0.211\\,\\eta\\left(\\frac{k_B T}{\\hbar c}\\right)^3} $$</p>
<p><strong>Part (g): Present-Day Baryon-to-Photon Ratio \\(\\eta\\)</strong></p>
<ul>
    <li>CMB photon density at \\(T_0 = 2.725\\text{ K}\\): \\(n_\\gamma = 0.243\\left(\\frac{k_B(2.725)}{\\hbar c}\\right)^3 = 4.095 \\times 10^8\\text{ m}^{-3}\\).</li>
    <li>Critical density with \\(H_0 = 70\\text{ km s}^{-1}\\text{Mpc}^{-1} = 2.268 \\times 10^{-18}\\text{ s}^{-1}\\): \\(\\rho_{c,0} = \\frac{3H_0^2}{8\\pi G} = 9.20 \\times 10^{-27}\\text{ kg/m}^3\\).</li>
    <li>Baryon density: \\(\\rho_{b,0} = 0.04\\,\\rho_{c,0} = 3.68 \\times 10^{-28}\\text{ kg/m}^3 \\implies n_{b,0} = \\rho_{b,0}/m_p = 0.220\\text{ m}^{-3}\\).</li>
</ul>
<p>$$ \\eta = \\frac{n_{b,0}}{n_{\\gamma,0}} = \\frac{0.220}{4.095 \\times 10^8} \\approx \\mathbf{5.4 \\times 10^{-10}} $$</p>
<p><strong>Part (h): Deuterium Bottleneck Equation &amp; Verification</strong></p>
<ul>
    <li><strong>(i)</strong> Setting \\(n_D / n_n = 1\\) (half the neutrons bound in deuterium) and substituting \\(n_p\\) from part (f):
    $$ 1 = 0.211\\,\\eta\\left(\\frac{k_B T_{\\text{nuc}}}{\\hbar c}\\right)^3 \\cdot 6\\left(\\frac{m_n k_B T_{\\text{nuc}}}{\\pi \\hbar^2}\\right)^{-3/2}\\exp\\left(\\frac{B_D}{k_B T_{\\text{nuc}}}\\right) = 1.266\\,\\pi^{3/2}\\,\\eta\\left(\\frac{k_B T_{\\text{nuc}}}{m_n c^2}\\right)^{3/2}\\exp\\left(\\frac{B_D}{k_B T_{\\text{nuc}}}\\right) $$
    Since \\(1.266\\,\\pi^{3/2} \\approx 7.05 \\approx 7\\), this simplifies cleanly to:
    $$ \\mathbf{1 \\approx 7\\,\\eta\\left(\\frac{k_B T_{\\text{nuc}}}{m_n c^2}\\right)^{3/2}\\exp\\left(\\frac{B_D}{k_B T_{\\text{nuc}}}\\right)} $$</li>
    <li><strong>(ii)</strong> At \\(t_{\\text{nuc}} = 200\\text{ s}\\): \\(T_{\\text{nuc}} = 10^{10}\\,(200)^{-1/2} = \\mathbf{7.07 \\times 10^8\\text{ K}}\\), corresponding to \\(k_B T_{\\text{nuc}} = \\mathbf{0.061\\text{ MeV}}\\).</li>
    <li><strong>(iii)</strong> Substituting \\(k_B T_{\\text{nuc}} = 0.061\\text{ MeV}\\), \\(m_n c^2 = 939.6\\text{ MeV}\\), \\(B_D = 2.22\\text{ MeV}\\), and \\(\\eta = 5.4 \\times 10^{-10}\\):
    $$ 7(5.4 \\times 10^{-10})\\left(\\frac{0.061}{939.6}\\right)^{3/2}\\exp\\left(\\frac{2.22}{0.061}\\right) = (3.78 \\times 10^{-9})(5.23 \\times 10^{-7})(6.40 \\times 10^{15}) \\approx 13 $$
    Because \\(\\exp(B_D/k_B T)\\) varies exponentially with small changes in \\(T\\), getting \\(\\mathcal{O}(10)\\) verifies the equation closely (the exact root is \\(k_B T = 0.066\\text{ MeV}\\), corresponding to \\(t_{\\text{nuc}} \\approx 170\\text{ s} \\approx 200\\text{ s}\\) to 1 s.f.).</li>
</ul>
<p><strong>Part (i): Primordial Quark–Antiquark Asymmetry \\(\\delta_q\\)</strong></p>
<p>Each \\(q + \\bar{q} \\to 2\\gamma\\) annihilation destroys \\(2n_{\\bar{q}} \\approx n_q + n_{\\bar{q}}\\) quarks/antiquarks to produce \\(n_\\gamma \\approx 2n_{\\bar{q}} \\approx n_q + n_{\\bar{q}}\\) photons, while the remaining \\(n_q - n_{\\bar{q}}\\) excess quarks bind in triplets to form \\(n_b = (n_q - n_{\\bar{q}})/3\\) baryons. Therefore:</p>
<p>$$ \\eta = \\frac{n_b}{n_\\gamma} = \\frac{(n_q - n_{\\bar{q}})/3}{n_q + n_{\\bar{q}}} = \\frac{1}{3}\\delta_q \\implies \\delta_q = 3\\eta = 3(5.4 \\times 10^{-10}) \\approx \\mathbf{1.6 \\times 10^{-9}} $$</p>`
    },
    {
        uniqueId: "p10_usaaao_nao_2021",
        id: "P10",
        competition: "USAAAO",
        year: 2021,
        round: "NAO / Second Round",
        format: "free-response",
        module: "T1",
        moduleName: "Positional Astronomy and Celestial Mechanics",
        difficultyClass: "hard",
        icon: "fire",
        difficultyText: "8.3 / 10.0",
        title: "The 2020 Great Conjunction: Multi-Planet Alignments, Optics & Extinction (Long Q2)",
        description: `<p><span class="nao-points-tag">[Long Q2 · 35 points]</span> In 2020, during the day of the winter solstice for the Northern Hemisphere, Jupiter and Saturn were at their minimum angular separation (approximately \\(6.11'\\)) during the Great Conjunction.</p>
<p><strong>Given constants:</strong> Mean orbital radius of Jupiter \\(r_J = 5.2\\text{ AU}\\); Mean orbital radius of Saturn \\(r_S = 9.5\\text{ AU}\\); Radius of Jupiter \\(R_J = 7.1492 \\times 10^7\\text{ m}\\); Radius of Saturn \\(R_S = 5.8232 \\times 10^7\\text{ m}\\); Apparent magnitude of the Sun \\(m_\\odot = -26.74\\); Central wavelength of visible light \\(\\lambda = 550\\text{ nm}\\).</p>
<img src="assets/img/figures/usaaao_nao/p10_usaaao_nao_2021_desc.svg" alt="USAAAO NAO 2021 P10 — Concentric Circular Orbits &amp; 2020 Great Conjunction Sightline" class="user-diagram" onclick="window.openImageModal(this)">
<div class="nao-subpart"><strong>(a) (6 points)</strong> Consider a system with three planets in circular, concentric, and coplanar orbits around a star. Suppose that the three planets and the star are initially aligned. Will they necessarily align again after this moment? Prove your answer with quantitative arguments. Assume that the sidereal periods of all planets are rational numbers in terms of some unit period.</div>
<div class="nao-subpart"><strong>(b) (4 points)</strong> Suppose that there were \\(N\\) planets instead of three in the system from part (a), where \\(N > 3\\) is an integer. If the orbits were still circular, concentric, and coplanar, and the planets and star were all initially aligned, would they necessarily align again afterwards? Assume that the sidereal periods of all planets are rational numbers in terms of some unit period.</div>
<div class="nao-subpart"><strong>(c) (8 points)</strong> In the system from (a), if the three planets were not initially aligned with respect to the star, would they necessarily be perfectly aligned at some point? Again, use quantitative arguments to prove your answer.</div>
<div class="nao-subpart"><strong>(d) (4 points)</strong> Suppose that you are an astronomer who wants to use a telescope to observe the conjunction and are going to build your own telescope. The only basic requirement you want to meet is that your telescope must be able to resolve the planets at the minimum separation during the conjunction. Calculate the value of all parameters of your telescope that are relevant for this goal. Do not try to calculate the values of any parameters that are not related to this requirement.</div>
<div class="nao-subpart"><strong>(e) (8 points)</strong> Calculate the total apparent magnitude of the planets together in the conjunction. Assume that the observers see Jupiter and Saturn as a single point in the sky, but Saturn is not covered (totally or partially) by Jupiter. Neglect atmospheric extinction, consider that the planets reflect isotropically, and consider that the albedos of both Jupiter and Saturn are equal to one. Also assume that both Jupiter and Saturn were almost in opposition with respect to Earth (even though this was not the case for this conjunction).</div>
<div class="nao-subpart"><strong>(f) (5 points)</strong> Calculate the difference in the magnitude of the conjunction at the zenith and at a zenith distance of \\(15^\\circ\\). Assume that the zenith optical depth of Earth's atmosphere for visible light is \\(0.50\\).</div>`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 16px;">Concept: Rational-period synodic Diophantine alignment proofs, Rayleigh diffraction limit, reflected planetary photometry, and plane-parallel atmospheric airmass extinction.</p>
<img src="assets/img/figures/usaaao_nao/p10_usaaao_nao_2021_sol.svg" alt="USAAAO NAO 2021 P10 Solution — Diffraction Limit &amp; Plane-Parallel Extinction Curve" class="user-diagram" onclick="window.openImageModal(this)">
<p><strong>Part (a): Triple Alignment When Initially Aligned (3 Planets)</strong></p>
<p><strong>Yes, they will necessarily align again periodically.</strong> Label the planets \\(1, 2, 3\\) outward with rational sidereal periods \\(T_1 < T_2 < T_3\\). The synodic periods relative to planet 1 are:</p>
<p>$$ S_{1,2} = \\frac{T_1 T_2}{T_2 - T_1}, \\qquad S_{1,3} = \\frac{T_1 T_3}{T_3 - T_1} $$</p>
<p>Because \\(\\mathbb{Q}\\) is closed under multiplication, subtraction, and non-zero division, both \\(S_{1,2}\\) and \\(S_{1,3}\\) are positive rational numbers. Starting aligned at \\(t = 0\\), planets 1 &amp; 2 re-align at \\(t = m S_{1,2}\\) and planets 1 &amp; 3 re-align at \\(t = n S_{1,3}\\) for \\(m, n \\in \\mathbb{N}\\). Triple alignment requires:</p>
<p>$$ m S_{1,2} = n S_{1,3} \\iff \\frac{m}{n} = \\frac{S_{1,3}}{S_{1,2}} \\in \\mathbb{Q}^+ $$</p>
<p>Since any positive rational number can be written as a ratio of two positive integers \\(m/n\\), positive integer solutions \\((m, n)\\) always exist.</p>
<p><strong>Part (b): Generalization to \\(N > 3\\) Planets</strong></p>
<p><strong>Yes, they will necessarily align again.</strong> For \\(N\\) planets initially aligned at \\(t = 0\\), all \\(N\\) planets re-align simultaneously at time \\(t > 0\\) whenever \\(t = m_1 S_{1,2} = m_2 S_{1,3} = \\dots = m_{N-1} S_{1,N}\\) for positive integers \\(m_k\\). Writing each positive rational synodic period as \\(S_{1,k+1} = p_k / q_k\\) (\\(p_k, q_k \\in \\mathbb{N}\\)), taking \\(t = \\text{LCM}(p_1, p_2, \\dots, p_{N-1})\\) gives integer \\(m_k = t q_k / p_k \\in \\mathbb{N}\\) for every \\(k\\). Thus a simultaneous alignment of all \\(N\\) planets occurs periodically.</p>
<p><strong>Part (c): Three Planets NOT Initially Aligned</strong></p>
<p><strong>No, they will not necessarily ever align.</strong> Let initial longitudes be \\(\\theta_{i,1}, \\theta_{i,2}, \\theta_{i,3}\\). Planet 1 catches up to planet 2 at times satisfying \\(\\theta_{i,1} + \\frac{2\\pi}{T_1} t = \\theta_{i,2} + \\frac{2\\pi}{T_2} t + 2\\pi m\\), giving:</p>
<p>$$ t_{1,2} = S_{1,2}\\left(\\frac{\\theta_{i,2} - \\theta_{i,1}}{2\\pi} + m\\right), \\qquad t_{1,3} = S_{1,3}\\left(\\frac{\\theta_{i,3} - \\theta_{i,1}}{2\\pi} + n\\right) \\quad (m, n \\in \\mathbb{Z}) $$</p>
<p>Setting \\(t_{1,2} = t_{1,3}\\) and defining \\(\\alpha = S_{1,2}/S_{1,3}\\), \\(\\beta = \\frac{\\theta_{i,2}-\\theta_{i,1}}{2\\pi}\\), \\(\\gamma = \\frac{\\theta_{i,3}-\\theta_{i,1}}{2\\pi}\\), and \\(\\delta = \\gamma - \\alpha\\beta\\) yields the linear equation:</p>
<p>$$ \\alpha m - n = \\delta $$</p>
<p>Because \\(\\alpha\\) depends only on the orbital periods while \\(\\delta\\) depends independently on arbitrary initial angles, this equation has no integer solution \\((m, n)\\) in general. <strong>Counterexample:</strong> Choose periods such that \\(\\alpha = 2\\) and initial phases such that \\(\\delta = 0.5\\) (or \\(3.5\\)). Then \\(2m - n\\) is always an integer for \\(m, n \\in \\mathbb{Z}\\) and can never equal \\(0.5\\). Hence the three planets will never align.</p>
<p><strong>Part (d): Minimum Telescope Aperture Diameter</strong></p>
<p>The only telescope parameter governing angular resolution at fixed wavelength \\(\\lambda = 550\\text{ nm}\\) is the objective <strong>aperture diameter \\(D\\)</strong>. Requiring the Rayleigh limit \\(\\theta = 1.22\\lambda / D \\le 6.11' = 6.11 \\times \\frac{\\pi}{60 \\times 180}\\text{ rad} = 1.777 \\times 10^{-3}\\text{ rad}\\):</p>
<p>$$ D \\ge \\frac{1.22\\lambda}{\\theta} = \\frac{1.22(5.50 \\times 10^{-7}\\text{ m})}{1.777 \\times 10^{-3}\\text{ rad}} = \\mathbf{3.78 \\times 10^{-4}\\text{ m} = 0.378\\text{ mm}} $$</p>
<p><em>(Remark: Any telescope—and indeed the naked human eye with pupil \\(D \\sim 5\\text{ mm}\\)—easily resolves \\(6.11'\\).)</em></p>
<p><strong>Part (e): Combined Apparent Magnitude at Opposition (Albedo \\(= 1\\), Isotropic Reflection)</strong></p>
<p>Each planet at heliocentric distance \\(r_p\\) intercepts solar power \\(P_{\\text{int}} = \\frac{L_\\odot}{4\\pi r_p^2} \\cdot \\pi R_p^2\\) and reflects all of it (\\(A = 1\\)) isotropically over \\(4\\pi (r_p - r_\\oplus)^2\\) at opposition. The combined flux received at Earth is:</p>
<p>$$ F_{\\text{conj}} = \\frac{L_\\odot}{16\\pi}\\left[\\frac{R_J^2}{r_J^2(r_J - r_\\oplus)^2} + \\frac{R_S^2}{r_S^2(r_S - r_\\oplus)^2}\\right] $$</p>
<p>Dividing by the solar flux at Earth \\(F_\\odot = \\frac{L_\\odot}{4\\pi r_\\oplus^2}\\):</p>
<p>$$ \\frac{F_{\\text{conj}}}{F_\\odot} = \\frac{r_\\oplus^2}{4}\\left[\\frac{R_J^2}{r_J^2(r_J - r_\\oplus)^2} + \\frac{R_S^2}{r_S^2(r_S - r_\\oplus)^2}\\right] $$</p>
<p>Evaluating with \\(r_\\oplus = 1.496 \\times 10^{11}\\text{ m}\\), \\(r_J = 5.2\\text{ AU}\\), \\(r_J - r_\\oplus = 4.2\\text{ AU}\\), \\(r_S = 9.5\\text{ AU}\\), \\(r_S - r_\\oplus = 8.5\\text{ AU}\\):</p>
<p>$$ \\frac{F_{\\text{conj}}}{F_\\odot} = \\frac{1}{4(1.496 \\times 10^{11})^2}\\left[\\frac{(7.1492 \\times 10^7)^2}{5.2^2 \\times 4.2^2} + \\frac{(5.8232 \\times 10^7)^2}{9.5^2 \\times 8.5^2}\\right] = 1.197 \\times 10^{-10} + 5.80 \\times 10^{-12} = 1.255 \\times 10^{-10} $$</p>
<p>Applying Pogson's law relative to \\(m_\\odot = -26.74\\):</p>
<p>$$ m_{\\text{conj}} = m_\\odot - 2.5\\log_{10}\\left(1.255 \\times 10^{-10}\\right) = -26.74 + 24.75 = \\mathbf{-1.99} $$</p>
<p><strong>Part (f): Atmospheric Extinction Difference Between Zenith and \\(z = 15^\\circ\\)</strong></p>
<p>Under the plane-parallel atmosphere approximation (valid for small zenith distances \\(z = 15^\\circ\\)), the optical depth scales with airmass \\(\\sec z\\):</p>
<p>$$ \\tau(15^\\circ) = \\tau_z \\sec(15^\\circ) = \\frac{0.50}{\\cos(15^\\circ)} = 0.51764 $$</p>
<p>The flux ratio is \\(F_{15} / F_z = e^{-(\\tau_{15} - \\tau_z)} = e^{-0.01764} = 0.9825\\), corresponding to a magnitude dimming of:</p>
<p>$$ \\Delta m = -2.5\\log_{10}\\left(e^{-(\\tau_{15} - \\tau_z)}\\right) = \\left(2.5\\log_{10} e\\right)(\\tau_{15} - \\tau_z) = 1.0857 \\times 0.01764 = \\mathbf{0.0192\\text{ mag}} \\quad (\\mathbf{1.92 \\times 10^{-2}}) $$</p>`
    }
];
