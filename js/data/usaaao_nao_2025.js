// js/data/usaaao_nao_2025.js
// Complete 2025 USAAAO National Astronomy Competition (NAO / Second Round)
// 7 Free-Response Problems (P1–P7) — 180 points total.

export const usaaao_nao_2025 = [
    {
        uniqueId: "p1_usaaao_nao_2025",
        id: "P1",
        competition: "USAAAO",
        year: 2025,
        round: "NAO / Second Round",
        format: "free-response",
        module: "T1",
        moduleName: "Positional Astronomy and Celestial Mechanics",
        difficultyClass: "medium",
        icon: "fire",
        difficultyText: "6.5 / 10.0",
        title: "Tracking a Boötes Exoplanet via Kepler's Equation (Problem 1)",
        description: `<p><span class="nao-points-tag">[Problem 1 · 15 points]</span> <em>Tracking a Boötes Planet</em></p>
<p>David is researching an Earth-like exoplanet near the constellation of Boötes, orbiting a star twice the mass of our Sun. On March 14, 2025, the planet was observed at \\(3\\text{ AU}\\) from its parent star. After some time, David observes it again and finds that it has already passed its farthest point from the star and is now at \\(4\\text{ AU}\\). If the planet is known to have a period of \\(5\\text{ years}\\) and an eccentricity of \\(0.5\\), what is the shortest amount of time that could have passed since the first observation on March 14, 2025? Assume that David views the orbit face-on and that the exoplanet's velocity component along the semimajor axis has opposite sign at the two observation points.</p>
<div style="text-align: center; margin: 16px 0;"><img src="assets/img/USAAAO_NAO_2025/P1_fig1_USAAAO_NAO_2025.jpeg" class="problem-diagram" onclick="window.openImageModal(this)" alt="Face-on elliptical orbit of exoplanet showing first position at 3 AU before apastron and second position at 4 AU after apastron"></div>`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 16px;">Concept: Kepler's Third Law, polar conic equation for true anomaly \\(f\\), conversion to eccentric anomaly \\(E\\), and Kepler's equation \\(M = E - e\\sin E\\) for elapsed orbital time.</p>
<img src="assets/img/figures/usaaao_nao/p1_usaaao_nao_2025_sol.svg" alt="USAAAO NAO 2025 P1 Solution — Exact Face-On Orbit (a = 3.684 AU, e = 0.5) &amp; Auxiliary Circle" class="user-diagram" onclick="window.openImageModal(this)">
<p><strong>Step 1: Semi-Major Axis via Kepler's Third Law</strong></p>
<p>With stellar mass \\(M = 2\\,M_\\odot\\) and orbital period \\(T = 5\\text{ yr}\\):</p>
<p>$$ \\frac{a^3}{T^2} = M \\implies a = \\left(M T^2\\right)^{1/3} = (2 \\times 5^2)^{1/3} = 50^{1/3} \\approx 3.684\\text{ AU} $$</p>
<p><strong>Step 2: True Anomalies \\(f_1\\) and \\(f_2\\)</strong></p>
<p>Because the planet passes apastron (\\(f = 180^\\circ\\)) between the two observations and the shortest time is desired, the first point (\\(r_1 = 3\\text{ AU}\\)) lies on the outbound leg \\(0^\\circ < f_1 < 180^\\circ\\) and the second point (\\(r_2 = 4\\text{ AU}\\)) lies on the inbound leg \\(180^\\circ < f_2 < 360^\\circ\\) (which also matches opposite velocity components along the major axis). From \\(r = \\frac{a(1 - e^2)}{1 + e\\cos f}\\) with \\(e = 0.5\\) and \\(a(1 - e^2) = 2.7630\\text{ AU}\\):</p>
<p>$$ \\cos f = \\frac{1}{e}\\left(\\frac{a(1 - e^2)}{r} - 1\\right) $$</p>
<ul>
<li>At \\(r_1 = 3\\text{ AU}\\): \\(\\cos f_1 = 2\\left(\\frac{2.7630}{3} - 1\\right) = -0.1580 \\implies f_1 = 99.09^\\circ = 99^\\circ 05' 24''\\)</li>
<li>At \\(r_2 = 4\\text{ AU}\\): \\(\\cos f_2 = 2\\left(\\frac{2.7630}{4} - 1\\right) = -0.6185 \\implies f_2 = 360^\\circ - 128.21^\\circ = 231.79^\\circ = 231^\\circ 47' 36''\\)</li>
</ul>
<p><strong>Step 3: Eccentric Anomalies \\(E_1\\) and \\(E_2\\)</strong></p>
<p>Using \\(\\cos E = \\frac{e + \\cos f}{1 + e\\cos f}\\) (or equivalently \\(r = a(1 - e\\cos E) \\implies \\cos E = \\frac{1 - r/a}{e}\\)), with \\(E_1 \\in (0, \\pi)\\) and \\(E_2 \\in (\\pi, 2\\pi)\\):</p>
<ul>
<li>\\(\\cos E_1 = \\frac{1 - 3/3.6840}{0.5} = +0.3713 \\implies E_1 = 68.20^\\circ = 1.1903\\text{ rad}\\)</li>
<li>\\(\\cos E_2 = \\frac{1 - 4/3.6840}{0.5} = -0.1715 \\implies E_2 = 260.12^\\circ = 4.5400\\text{ rad}\\)</li>
</ul>
<p><strong>Step 4: Mean Anomalies &amp; Elapsed Time via Kepler's Equation</strong></p>
<p>Applying Kepler's equation \\(M = E - e\\sin E\\) (in radians):</p>
<p>$$ M_1 = 1.1903 - 0.5\\sin(1.1903) = 0.7261\\text{ rad} $$
$$ M_2 = 4.5400 - 0.5\\sin(4.5400) = 5.0326\\text{ rad} $$</p>
<p>Since mean anomaly increases uniformly at rate \\(\\frac{2\\pi}{T}\\), the shortest elapsed time is:</p>
<p>$$ \\Delta t = \\frac{M_2 - M_1}{2\\pi}\\,T = \\frac{5.0326 - 0.7261}{2\\pi}(5\\text{ yr}) = \\mathbf{3.427\\text{ years}} $$</p>`
    },
    {
        uniqueId: "p2_usaaao_nao_2025",
        id: "P2",
        competition: "USAAAO",
        year: 2025,
        round: "NAO / Second Round",
        format: "free-response",
        module: "T3",
        moduleName: "Astronomical Instrumentation",
        difficultyClass: "medium",
        icon: "fire",
        difficultyText: "5.8 / 10.0",
        title: "The Eye as a Camera: Naked-Eye Limiting Magnitude from Shot Noise (Problem 2)",
        description: `<p><span class="nao-points-tag">[Problem 2 · 15 points]</span> <em>The Eye as a Camera</em></p>
<p>Derive the <em>limiting magnitude</em> for naked-eye visibility of a star in a dark-sky environment, by considering an analogy to a CCD camera. Assume that the dominant noise source is \\(\\sqrt{n}\\) photon shot noise, and "visibility" requires a signal-to-noise ratio \\(\\text{SNR} > 1\\).</p>
<p>You'll need the following information:</p>
<ul>
<li>The dark-adapted human pupil dilates to an aperture of \\(6\\text{ mm}\\). The quantum efficiency of the rod cells used for night vision is around \\(5\\%\\) (averaged across the full visible spectrum), and the effective "exposure time" is roughly \\(30\\text{ ms}\\).</li>
<li>For a convenient magnitude reference, the intensity of sunlight within the visible spectrum is \\(5 \\times 10^2\\text{ W/m}^2\\), and the apparent magnitude of the Sun is \\(-26.7\\).</li>
</ul>
<p>Feel free to approximate all the visible photons as having wavelength \\(\\lambda = 500\\text{ nm}\\), for the purpose of calculating the photon energy. This is near the peak sensitivity for human night vision.</p>`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 16px;">Concept: Photon shot-noise limited detection (\\(\\text{SNR} = \\sqrt{n}\\)), detector quantum efficiency &amp; integration time, aperture flux, and Pogson magnitude calibration against the Sun.</p>
<img src="assets/img/figures/usaaao_nao/p2_usaaao_nao_2025_sol.svg" alt="USAAAO NAO 2025 P2 Solution — Human Eye Shot-Noise SNR vs. Apparent Stellar Magnitude" class="user-diagram" onclick="window.openImageModal(this)">
<p><strong>Step 1: Minimum Photon Arrival Rate \\(I\\) for \\(\\text{SNR} = 1\\)</strong></p>
<p>In the shot-noise-dominated regime (neglecting dark current and read noise), a detector with quantum efficiency \\(Q = 0.05\\) integrating over \\(t = 0.030\\text{ s}\\) records \\(n = I Q t\\) photo-events from an incident photon rate \\(I\\) entering the pupil, giving:</p>
<p>$$ \\text{SNR} = \\frac{I Q t}{\\sqrt{I Q t}} = \\sqrt{I Q t} = 1 \\implies I = \\frac{1}{Q t} = \\frac{1}{(0.05)(0.030\\text{ s})} = 667\\text{ photons/s} \\approx 6.7 \\times 10^2\\text{ photons/s} $$</p>
<p><strong>Step 2: Limiting Optical Flux Entering the \\(6\\text{ mm}\\) Pupil</strong></p>
<p>Each visible photon of wavelength \\(\\lambda = 500\\text{ nm}\\) carries energy \\(E_\\gamma = \\frac{hc}{\\lambda} = 3.973 \\times 10^{-19}\\text{ J}\\). The minimum power entering the pupil (radius \\(r = 3\\text{ mm} = 3 \\times 10^{-3}\\text{ m}\\)) is:</p>
<p>$$ P_{\\text{limit}} = I\\frac{hc}{\\lambda} = (666.7\\text{ s}^{-1})(3.973 \\times 10^{-19}\\text{ J}) = 2.65 \\times 10^{-16}\\text{ W} $$</p>
<p>Dividing by the pupil collecting area \\(A = \\pi r^2 = \\pi(3 \\times 10^{-3}\\text{ m})^2 = 2.827 \\times 10^{-5}\\text{ m}^2\\):</p>
<p>$$ F_{\\text{limit}} = \\frac{P_{\\text{limit}}}{\\pi r^2} = \\frac{2.65 \\times 10^{-16}\\text{ W}}{2.827 \\times 10^{-5}\\text{ m}^2} = 9.37 \\times 10^{-12}\\text{ W/m}^2 \\quad (\\text{official key: } 9 \\times 10^{-12}\\text{ W/m}^2) $$</p>
<p><strong>Step 3: Conversion to Limiting Apparent Magnitude</strong></p>
<p>Comparing against the visible solar flux \\(F_\\odot = 5 \\times 10^2\\text{ W/m}^2\\) and \\(m_\\odot = -26.7\\):</p>
<p>$$ m_{\\text{limit}} = m_\\odot - 2.5\\log_{10}\\!\\left(\\frac{F_{\\text{limit}}}{F_\\odot}\\right) = -26.7 - 2.5\\log_{10}\\!\\left(\\frac{9.37 \\times 10^{-12}}{5 \\times 10^2}\\right) = -26.7 + 34.32 \\approx \\mathbf{7.6\\text{–}7.7\\text{ mag}} $$</p>
<p><em>(Remarkably close to the real dark-sky naked-eye limit of \\(6.5\\text{–}7.0\\text{ mag}\\), where retinal dark noise and sky background slightly raise the threshold!)</em></p>`
    },
    {
        uniqueId: "p3_usaaao_nao_2025",
        id: "P3",
        competition: "USAAAO",
        year: 2025,
        round: "NAO / Second Round",
        format: "free-response",
        module: "T2",
        moduleName: "Radiation Physics and Relativity Fundamentals",
        difficultyClass: "medium",
        icon: "fire",
        difficultyText: "6.5 / 10.0",
        title: "Solar Sailing from the Solar Surface to Jupiter's Orbit (Problem 3)",
        description: `<p><span class="nao-points-tag">[Problem 3 · 15 points]</span> <em>Sailing</em></p>
<p>Consider a hypothetical solar sail that starts its trajectory just outside the surface of the Sun and aims to reach Jupiter's orbit. This is a square sail with a side length of \\(l = 50\\text{ m}\\), a mass of \\(m = 2.0\\text{ kg}\\), and a reflectivity of \\(\\eta = 85\\%\\). The remaining \\(15\\%\\) of the photons are absorbed by the sail. In order to simplify the calculations, only take into account the gravity and radiation pressure from the Sun, and assume that the sail is initially stationary with respect to the Sun. Estimate how long it would take for this sail to reach Jupiter's orbit. Feel free to make reasonable approximations if needed, but be sure to state and justify any approximations you make.</p>
<img src="assets/img/figures/usaaao_nao/p3_usaaao_nao_2025_desc.svg" alt="USAAAO NAO 2025 P3 — Solar Sail Radial Launch from Solar Surface to Jupiter" class="user-diagram" onclick="window.openImageModal(this)">`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 16px;">Concept: Radiation pressure momentum transfer for partial reflection (\\((1+\\eta)F/c\\)), inverse-square competition between radiation force and gravity, work–energy integration, and asymptotic cruise speed.</p>
<img src="assets/img/figures/usaaao_nao/p3_usaaao_nao_2025_sol.svg" alt="USAAAO NAO 2025 P3 Solution — Radial Velocity Profile v(r) &amp; Asymptotic Cruise to Jupiter" class="user-diagram" onclick="window.openImageModal(this)">
<p><strong>Step 1: Net Outward Inverse-Square Acceleration</strong></p>
<p>Each absorbed photon delivers momentum \\(p = E/c\\) to the sail, whereas each reflected photon reverses direction and delivers \\(2E/c\\). For a fraction \\(\\eta = 0.85\\) reflected and \\((1 - \\eta) = 0.15\\) absorbed, the average momentum transfer factor is \\(2\\eta + (1 - \\eta) = 1 + \\eta = 1.85\\), so the radiation pressure at heliocentric distance \\(r\\) is:</p>
<p>$$ P_{\\text{rad}} = \\frac{(1 + \\eta) F_\\odot(r)}{c} = \\frac{(1 + \\eta) L_\\odot}{4\\pi r^2 c} $$</p>
<p>Both outward radiation pressure and inward solar gravity fall off as \\(r^{-2}\\), giving net radial acceleration \\(a(r) = \\frac{k}{r^2}\\), where the constant \\(k\\) is:</p>
<p>$$ k = \\frac{(1 + \\eta) l^2 L_\\odot}{4\\pi c m} - G M_\\odot $$</p>
<p>Substituting \\(\\eta = 0.85\\), \\(l = 50\\text{ m}\\), \\(L_\\odot = 3.828 \\times 10^{26}\\text{ W}\\), \\(c = 2.998 \\times 10^8\\text{ m/s}\\), \\(m = 2.0\\text{ kg}\\), and \\(GM_\\odot = 1.327 \\times 10^{20}\\text{ m}^3\\text{s}^{-2}\\):</p>
<p>$$ k = 2.350 \\times 10^{20} - 1.327 \\times 10^{20} = 1.023 \\times 10^{20}\\text{ m}^3\\text{s}^{-2} \\quad (\\approx 1.0 \\times 10^{20}\\text{ m}^3\\text{s}^{-2}) $$</p>
<p><strong>Step 2: Velocity Profile via Work–Energy Integration</strong></p>
<p>Using \\(a = v\\frac{dv}{dr} = \\frac{k}{r^2}\\) and integrating from rest at \\(r = R_\\odot = 6.957 \\times 10^8\\text{ m}\\):</p>
<p>$$ \\frac{1}{2}v^2 = \\int_{R_\\odot}^{r} \\frac{k}{u^2}\\,du = k\\left(\\frac{1}{R_\\odot} - \\frac{1}{r}\\right) \\implies v(r) = \\sqrt{2k\\left(\\frac{1}{R_\\odot} - \\frac{1}{r}\\right)} $$</p>
<p><strong>Step 3: Transit Time to Jupiter's Orbit (\\(a_J = 5.2\\text{ AU}\\))</strong></p>
<p>Because Jupiter's orbital radius \\(a_J = 5.2\\text{ AU} = 7.779 \\times 10^{11}\\text{ m} \\approx 1118\\,R_\\odot \\gg R_\\odot\\), the sail acquires over \\(95\\%\\) of its terminal speed within the first \\(10\\,R_\\odot\\) (less than \\(1\\%\\) of the journey!) and then coasts at nearly constant asymptotic speed:</p>
<p>$$ v_\\infty = \\sqrt{\\frac{2k}{R_\\odot}} = \\sqrt{\\frac{2(1.023 \\times 10^{20})}{6.957 \\times 10^8}} = 5.42 \\times 10^5\\text{ m/s} $$</p>
<p>Therefore the travel time is approximately:</p>
<p>$$ \\Delta t \\approx \\frac{a_J}{v_\\infty} = \\frac{7.779 \\times 10^{11}\\text{ m}}{5.42 \\times 10^5\\text{ m/s}} = 1.435 \\times 10^6\\text{ s} \\approx \\mathbf{16.6\\text{ days}} \\quad (\\text{official key: } \\mathbf{16\\text{ days}}, \\pm 1\\text{ day accepted}) $$</p>
<p><em>(Verification by exact integration: \\(\\Delta t_{\\text{exact}} = \\frac{R_\\odot}{v_\\infty}\\left[\\sqrt{u(u-1)} + \\operatorname{arccosh}(\\sqrt{u})\\right]_{u = a_J/R_\\odot = 1118} = 1.439 \\times 10^6\\text{ s} = 16.66\\text{ days}\\) — differing from the constant-velocity approximation by only \\(0.3\\%\\)!)</em></p>`
    },
    {
        uniqueId: "p4_usaaao_nao_2025",
        id: "P4",
        competition: "USAAAO",
        year: 2025,
        round: "NAO / Second Round",
        format: "free-response",
        module: "T8",
        moduleName: "Stellar Remnants and General Relativity",
        difficultyClass: "medium",
        icon: "fire",
        difficultyText: "6.8 / 10.0",
        title: "Gravitational Waves & Binary Neutron Star Inspiral Merger Time (Problem 4)",
        description: `<p><span class="nao-points-tag">[Problem 4 · 20 points]</span> <em>Gravitational Waves</em></p>
<p>In a binary neutron star system, two identical neutron stars of mass \\(M\\) each undergo a circular orbit of radius \\(R\\) around their center of mass. This problem explores the general relativistic effect of gravitational waves on this system, but the system can be approximated as Newtonian circular orbits which radiate energy and remain very nearly circular even though the radius is changing very slowly over time.</p>
<p class="nao-subpart"><strong>(a) (5 points)</strong> The total gravitational wave luminosity of the system, \\(L_{\\text{GW}}\\), can be approximated according to general relativity by a single term which includes only a dimensionless constant, the physical constants \\(G\\) and \\(c\\), and \\(M\\) and \\(R\\). Furthermore, \\(c\\) and \\(R\\) are raised to the same power. Using the fact that the dimensionless constant from general relativistic calculations is \\(\\frac{2}{5}\\), determine the expression for \\(L_{\\text{GW}}\\). Use the given value of the dimensionless constant for the remainder of this problem.</p>
<p class="nao-subpart"><strong>(b) (5 points)</strong> Using the expression from part (a), find an expression for \\(\\frac{dR}{dt}\\), the rate of change of the radius \\(R\\) of the circular orbit with respect to time, using the same constants and variables.</p>
<p class="nao-subpart"><strong>(c) (3 points)</strong> Astronomers measure \\(R = 0.750\\text{ AU}\\) and the orbital period \\(P = 387\\text{ days}\\). Calculate \\(M\\), the mass of each neutron star, in solar masses.</p>
<p class="nao-subpart"><strong>(d) (3 points)</strong> Verify that the assumption that each orbit can be approximated as circular is valid by calculating the dimensionless parameter \\(\\frac{dR/dt}{R/P}\\) and commenting on what your calculated value means.</p>
<p class="nao-subpart"><strong>(e) (4 points)</strong> In seconds and years, calculate \\(t_m\\), the time until a merger between the two neutron stars, under the assumptions that the expression from part (b) is always true and that the merger occurs when \\(R = 0\\) since the radii of the neutron stars are negligible compared to the size of the orbit.</p>
<img src="assets/img/figures/usaaao_nao/p4_usaaao_nao_2025_desc.svg" alt="USAAAO NAO 2025 P4 — Equal-Mass Binary Neutron Star Circular Orbit &amp; GW Radiation" class="user-diagram" onclick="window.openImageModal(this)">`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 16px;">Concept: Dimensional analysis of the quadrupole gravitational-wave luminosity formula, adiabatic inspiral \\(dR/dt\\) from orbital energy loss, Kepler's Third Law for equal-mass binaries, and direct integration to coalescence.</p>
<img src="assets/img/figures/usaaao_nao/p4_usaaao_nao_2025_sol.svg" alt="USAAAO NAO 2025 P4 Solution — Gravitational-Wave Inspiral R(t)/R_0 = (1 - t/t_m)^(1/4) &amp; Chirp" class="user-diagram" onclick="window.openImageModal(this)">
<p><strong>Part (a): Dimensional Analysis for \\(L_{\\text{GW}}\\)</strong></p>
<p>Write \\(L_{\\text{GW}} = \\frac{2}{5} G^\\alpha (c R)^\\beta M^\\gamma\\). Matching dimensions \\([L_{\\text{GW}}] = \\mathrm{M}\\,\\mathrm{L}^2\\,\\mathrm{T}^{-3}\\) against \\([G] = \\mathrm{M}^{-1}\\mathrm{L}^3\\mathrm{T}^{-2}\\), \\([cR] = \\mathrm{L}^2\\mathrm{T}^{-1}\\), and \\([M] = \\mathrm{M}\\):</p>
<ul>
<li>Mass \\(\\mathrm{M}\\): \\(-\\alpha + \\gamma = 1\\)</li>
<li>Length \\(\\mathrm{L}\\): \\(3\\alpha + 2\\beta = 2\\)</li>
<li>Time \\(\\mathrm{T}\\): \\(-2\\alpha - \\beta = -3\\)</li>
</ul>
<p>Adding twice the time equation to the length equation gives \\(-\\alpha = -4 \\implies \\alpha = 4\\), then \\(\\beta = 3 - 2(4) = -5\\) and \\(\\gamma = 1 + 4 = 5\\). Therefore:</p>
<p>$$ \\mathbf{L_{\\text{GW}} = \\frac{2 G^4 M^5}{5 R^5 c^5}} $$</p>
<p><em>(This matches the exact Peters–Mathews quadrupole formula \\(\\frac{32}{5}\\frac{G^4}{c^5}\\frac{M_1^2 M_2^2(M_1+M_2)}{a^5}\\) upon substituting \\(M_1 = M_2 = M\\) and separation \\(a = 2R\\)!)</em></p>
<p><strong>Part (b): Orbital Decay Rate \\(\\frac{dR}{dt}\\)</strong></p>
<p>Since the two stars are separated by \\(a = 2R\\), the total Newtonian orbital energy of the binary is:</p>
<p>$$ E = -\\frac{G M^2}{2a} = -\\frac{G M^2}{4R} $$</p>
<p>Differentiating with respect to time and equating energy loss to \\(L_{\\text{GW}} = -\\frac{dE}{dt}\\):</p>
<p>$$ L_{\\text{GW}} = -\\frac{d}{dt}\\left(-\\frac{G M^2}{4R}\\right) = -\\frac{G M^2}{4R^2}\\frac{dR}{dt} \\implies \\frac{dR}{dt} = -\\frac{4R^2}{G M^2}\\cdot\\frac{2 G^4 M^5}{5 R^5 c^5} = \\mathbf{-\\frac{8 G^3 M^3}{5 R^3 c^5}} $$</p>
<p><strong>Part (c): Individual Neutron Star Mass \\(M\\)</strong></p>
<p>From Kepler's Third Law \\(G(2M)P^2 = 4\\pi^2 (2R)^3 \\implies G M P^2 = 16\\pi^2 R^3\\), with \\(R = 0.750\\text{ AU} = 1.122 \\times 10^{11}\\text{ m}\\) and \\(P = 387\\text{ d} = 3.3437 \\times 10^7\\text{ s}\\):</p>
<p>$$ M = \\frac{16\\pi^2 R^3}{G P^2} = \\frac{16\\pi^2(1.122 \\times 10^{11})^3}{(6.674 \\times 10^{-11})(3.3437 \\times 10^7)^2} = 2.989 \\times 10^{30}\\text{ kg} = \\mathbf{1.50\\,M_\\odot} $$</p>
<p><strong>Part (d): Adiabatic Circular-Orbit Verification</strong></p>
<p>The dimensionless ratio \\(\\frac{dR/dt}{R/P} = \\frac{P\\,dR/dt}{R}\\) measures the fractional shrinkage in orbital radius over one full revolution:</p>
<p>$$ \\frac{dR/dt}{R/P} = -\\frac{8 G^3 M^3 P}{5 R^4 c^5} = \\mathbf{-1.11 \\times 10^{-18}} $$</p>
<p>Because \\(\\left|\\frac{dR/dt}{R/P}\\right| \\ll 1\\) (the radius shrinks by only \\(\\sim 10^{-18}\\) per orbit, negative since the orbit contracts), the quasi-circular adiabatic approximation is extraordinarily accurate.</p>
<p><strong>Part (e): Time Until Merger \\(t_m\\)</strong></p>
<p>Separating variables in \\(\\frac{dR}{dt} = -\\frac{8 G^3 M^3}{5 R^3 c^5}\\) and integrating from \\(R = R_0\\) at \\(t = 0\\) to \\(R = 0\\) at \\(t = t_m\\):</p>
<p>$$ t_m = \\frac{5 c^5}{8 G^3 M^3}\\int_0^{R_0} R^3\\,dR = \\frac{5 c^5 R_0^4}{32 G^3 M^3} $$</p>
<p>Evaluating numerically with \\(R_0 = 0.750\\text{ AU}\\) and \\(M = 1.50\\,M_\\odot\\):</p>
<p>$$ t_m = \\mathbf{7.55 \\times 10^{24}\\text{ s}} = \\mathbf{2.39 \\times 10^{17}\\text{ years}} $$</p>
<p><em>(Over \\(10^7\\) times the current age of the Universe — showing why LIGO/Virgo neutron star mergers must begin at vastly tighter separations!)</em></p>`
    },
    {
        uniqueId: "p5_usaaao_nao_2025",
        id: "P5",
        competition: "USAAAO",
        year: 2025,
        round: "NAO / Second Round",
        format: "free-response",
        module: "T1",
        moduleName: "Positional Astronomy and Celestial Mechanics",
        difficultyClass: "hard",
        icon: "fire",
        difficultyText: "7.8 / 10.0",
        title: "Stupendous Man's Saga: Great-Circle Apex & Rising-Balloon Sunset Rate (Problem 5)",
        description: `<p><span class="nao-points-tag">[Problem 5 · 30 points]</span> <em>Stupendous Man's Saga</em></p>
<p>The famous Stupendous Man is on a trip from the headquarters of G.R.O.S.S., his base, to the hideous Shady Acres (a creepy housing development) to save the woods they are encroaching on. He travels on his Flying Carpet, which always takes the optimal path (shortest) between any two points on Earth. Stupendous Man is given the information that Shady Acres has a latitude of \\(23^\\circ\\text{ N}\\). Meanwhile, he overhears that the headquarters of G.R.O.S.S. is also in the northern hemisphere, but does not know the specific latitude. Assume that the Tropic of Cancer resides at \\(23.5^\\circ\\text{ N}\\).</p>
<p class="nao-subpart"><strong>(a) (2 points)</strong> At some moment, Stupendous Man observes that the Flying Carpet is at a latitude of \\(50^\\circ\\text{ N}\\) and is traveling exactly due West. Stupendous Man wonders if he is currently further North than the headquarters of G.R.O.S.S. Is it possible to reliably answer this question without any other information? If so, what is the answer? If not, explain why.</p>
<p class="nao-subpart"><strong>(b) (9 points)</strong> What portion of the rest of the flight path (from his current location to Shady Acres) lies above the Tropic of Cancer?</p>
<p class="nao-subpart"><strong>(c) (2 points)</strong> To destroy Shady Acres, Stupendous Man needs to activate a device which can only be activated if the Sun is directly overhead (at the zenith). For what portion of the flight path would this be a possibility (the time of the year is unknown)?</p>
<p class="nao-subpart"><strong>(d) (2 points)</strong> Stupendous Man finds that the Sun is currently exactly overhead at some point in the flight and is able to activate his device! What is the current month? Only give one answer.</p>
<p class="nao-subpart"><strong>(e) (15 points)</strong> Some time later, it is June 21st and Stupendous Man is back at Shady Acres to show his partner, Hobbes, how successful his attack was. He wants to show Hobbes a great aerial view of the nature that has grown there since with an air balloon ride. He notices that the Sun is currently setting, giving rise to a beautiful view! To mesmerize Hobbes, Stupendous Man wants to keep the Sun at the horizon as they rise. Stupendous Man and Hobbes are in the air balloon currently \\(100\\text{ meters}\\) above the surface of the Earth. At this moment, what should be the instantaneous speed (in \\(\\text{m/s}\\)) of the balloon in order to keep up with the setting Sun (i.e., ensure that the Sun stays at their perceived horizon as it sets)? You may ignore the effects of atmospheric refraction.</p>`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 16px;">Concept: Apex of a terrestrial great-circle geodesic, right spherical triangles, subsolar tropical zone, horizon dip angle \\(\\theta(h) = \\arccos(R_E/(R_E+h))\\), and sunset vertical angular speed \\(da/dt\\).</p>
<p><strong>Part (a): Northernmost Point (Vertex) of a Great Circle</strong></p>
<p><strong>Yes — he is strictly further North than G.R.O.S.S. headquarters.</strong> The shortest path on a sphere is a <strong>great circle</strong>. Any point on a non-equatorial great circle where the heading is exactly due West (or due East) — perpendicular to the meridian — is the unique <strong>northernmost apex</strong> of that great circle in the Northern Hemisphere. Every other point along the arc (including both G.R.O.S.S. headquarters and Shady Acres) must lie at a lower latitude than \\(50^\\circ\\text{ N}\\).</p>
<p><strong>Part (b): Fraction of Remaining Flight Path North of the Tropic of Cancer</strong></p>
<div style="text-align: center; margin: 16px 0;"><img src="assets/img/USAAAO_NAO_2025/P5_fig1_USAAAO_NAO_2025.jpeg" class="problem-diagram" onclick="window.openImageModal(this)" alt="Spherical geometry of great circle flight path from apex A (50 N) through Tropic of Cancer intersection T (23.5 N) to Shady Acres B (23 N)"></div>
<p>Let \\(N\\) be the North Pole, \\(A\\) the current apex (\\(50^\\circ\\text{ N}\\), colatitude \\(NA = 40^\\circ\\)), \\(T\\) the intersection with the Tropic of Cancer (\\(23.5^\\circ\\text{ N}\\), \\(NT = 66.5^\\circ\\)), and \\(B\\) Shady Acres (\\(23^\\circ\\text{ N}\\), \\(NB = 67^\\circ\\)). Because \\(A\\) is the apex, \\(\\angle NAB = \\angle NAT = 90^\\circ\\). Applying the spherical Pythagorean theorem (law of cosines) to right triangles \\(\\triangle NAT\\) and \\(\\triangle NAB\\):</p>
<p>$$ \\cos(AT) = \\frac{\\cos(NT)}{\\cos(NA)} = \\frac{\\cos 66.5^\\circ}{\\cos 40^\\circ} = 0.52054 \\implies AT = 58.63^\\circ $$
$$ \\cos(AB) = \\frac{\\cos(NB)}{\\cos(NA)} = \\frac{\\cos 67^\\circ}{\\cos 40^\\circ} = 0.51006 \\implies AB = 59.33^\\circ $$</p>
<p>Therefore the fraction of the remaining flight path above the Tropic of Cancer is:</p>
<p>$$ \\frac{AT}{AB} = \\frac{58.63^\\circ}{59.33^\\circ} = \\mathbf{0.988} \\quad (\\mathbf{98.8\\%}) $$</p>
<p><strong>Part (c): Portion Where the Sun Can Pass Directly Overhead</strong></p>
<p>The Sun's declination never exceeds \\(+23.5^\\circ\\) (the Tropic of Cancer), so the Sun can only reach the zenith for points <em>south</em> of \\(23.5^\\circ\\text{ N}\\) — i.e., the complement of part (b):</p>
<p>$$ 1 - 0.988 = \\mathbf{0.012} \\quad (\\mathbf{1.2\\%}) $$</p>
<p><strong>Part (d): Month of Overhead Sun</strong></p>
<p>Because the Sun must have declination between \\(23.0^\\circ\\text{ N}\\) and \\(23.5^\\circ\\text{ N}\\), the date must be right around the June Solstice — the month is <strong>June</strong> (early July is also accepted).</p>
<p><strong>Part (e): Instantaneous Balloon Ascent Speed to Track the Setting Sun</strong></p>
<p><strong>Step 1 — Vertical Angular Setting Rate of the Sun (\\(da/dt\\)):</strong> On June 21st, \\(\\delta_\\odot = +23.5^\\circ\\) at latitude \\(\\lambda = +23.0^\\circ\\), and the Sun's hour angle advances at \\(\\omega_c = \\frac{2\\pi}{86{,}400\\text{ s}} = 7.2722 \\times 10^{-5}\\text{ rad/s}\\). Differentiating the altitude equation \\(\\sin a = \\sin\\delta_\\odot \\sin\\lambda + \\cos\\delta_\\odot \\cos\\lambda \\cos H\\):</p>
<p>$$ \\cos a\\,\\frac{da}{dt} = -\\cos\\delta_\\odot \\cos\\lambda \\sin H\\,\\omega_c $$</p>
<p>At sunset (\\(a = 0^\\circ\\), \\(\\cos a = 1\\)), \\(\\cos H = -\\tan\\delta_\\odot \\tan\\lambda\\) and \\(\\sin H = +\\sqrt{1 - \\tan^2\\delta_\\odot \\tan^2\\lambda}\\) (positive since the Sun sets in the West, \\(0 < H < \\pi\\)). Thus:</p>
<p>$$ \\left|\\frac{da}{dt}\\right| = \\omega_c \\cos(23.5^\\circ)\\cos(23.0^\\circ)\\sqrt{1 - \\tan^2(23.5^\\circ)\\tan^2(23.0^\\circ)} = 6.033 \\times 10^{-5}\\text{ rad/s} $$</p>
<p><strong>Step 2 — Rate of Increase of the Horizon Dip Angle (\\(d\\theta/dt\\)):</strong></p>
<div style="text-align: center; margin: 16px 0;"><img src="assets/img/USAAAO_NAO_2025/P5_fig2_USAAAO_NAO_2025.jpeg" class="problem-diagram" onclick="window.openImageModal(this)" alt="Right triangle ADO showing Earth radius RE, balloon altitude h, and horizon dip angle theta"></div>
<p>At height \\(h\\) above Earth's surface (\\(R_E = 6.371 \\times 10^6\\text{ m}\\)), the dip angle \\(\\theta\\) of the geometric horizon below horizontal satisfies \\(\\cos\\theta = \\frac{R_E}{R_E + h}\\). Differentiating implicitly (or via \\(\\frac{d}{dx}\\arccos x = -\\frac{1}{\\sqrt{1-x^2}}\\)) with \\(v = \\frac{dh}{dt}\\):</p>
<p>$$ \\frac{d\\theta}{dt} = \\frac{v}{(R_E + h)\\sqrt{\\frac{2h}{R_E} + \\frac{h^2}{R_E^2}}} \\approx \\frac{v}{\\sqrt{2 h R_E}} \\quad (h \\ll R_E) $$</p>
<p>Equating \\(\\frac{d\\theta}{dt} = \\left|\\frac{da}{dt}\\right|\\) at \\(h = 100\\text{ m}\\):</p>
<p>$$ v = \\left|\\frac{da}{dt}\\right|\\sqrt{2 h R_E} = (6.033 \\times 10^{-5}\\text{ rad/s})\\sqrt{2(100\\text{ m})(6.371 \\times 10^6\\text{ m})} = \\mathbf{2.15\\text{ m/s}} $$</p>`
    },
    {
        uniqueId: "p6_usaaao_nao_2025",
        id: "P6",
        competition: "USAAAO",
        year: 2025,
        round: "NAO / Second Round",
        format: "free-response",
        module: "T10",
        moduleName: "Galactic Structure",
        difficultyClass: "hard",
        icon: "fire",
        difficultyText: "7.5 / 10.0",
        title: "Globular Star Cluster: Virial Contraction, Collisions, Mean Molecular Weight & Metallicity (Problem 6)",
        description: `<p><span class="nao-points-tag">[Problem 6 · 30 points]</span> <em>Spherical Cluster</em></p>
<p>A spherical star cluster, which appears from Earth under a solid angle of \\(4.5 \\times 10^{-5}\\text{ sr}\\), contains approximately \\(2 \\times 10^5\\) stars and has an apparent bolometric magnitude of \\(m_{\\text{bol}} = 5.8\\text{ mag}\\). The spherical cluster is initially at rest, meaning the velocities of the stars are zero.</p>
<p class="nao-subpart"><strong>(a) (5 points)</strong> Estimate the distance to the cluster as well as the mean angular separation between its stars. Ignore interstellar extinction. Also, compute the objective lens diameter of a telescope required to distinguish two stars of the cluster in the optical. State any assumptions you made.</p>
<p class="nao-subpart"><strong>(b) (6 points)</strong> Suppose the cluster undergoes gravitational contraction, which stops when it reaches a state where the virial theorem holds. Find the new radius of the cluster as a function of its initial radius and compute its numerical value.</p>
<p class="nao-subpart"><strong>(c) (7 points)</strong> Calculate the mean time (\\(\\tau\\)) between two successive stellar collisions as a function of the mean mass of a star in the cluster (\\(m\\)), their relative velocity (\\(v\\)), the numerical density of stars (\\(n\\)), and any other parameters you might need. Perform a numerical substitution to find the time \\(\\tau\\), after estimating \\(v\\) and \\(n\\).</p>
<p>We define \\(X, Y, Z\\) as the mass fractions of a star (and consequently a cluster) consisting of hydrogen, helium, and metals (elements heavier than H and He in astrophysics), respectively. Specifically, \\(Z\\) is called the metallicity, given by \\(Z = \\sum_{i > \\text{He}} \\frac{m_i}{m_{\\text{total}}}\\).</p>
<p class="nao-subpart"><strong>(d) (6 points)</strong> First, relate \\(X, Y, Z\\) and compute the mean molecular weight of the Sun. Given are the atomic and mass numbers of \\(^1\\text{H}\\), \\(^4\\text{He}\\), and metals, and you may assume the mass number is approximately twice the atomic number for metals. For the Sun, we have \\(X_\\odot = 0.739\\), \\(Z_\\odot = 0.012\\).</p>
<p>Of particular interest for determining the age of a cluster is the quantity:</p>
<p>$$ \\left[\\frac{\\text{Fe}}{\\text{H}}\\right] \\equiv \\log_{10}\\!\\left(\\frac{(N_{\\text{Fe}}/N_{\\text{H}})_{\\text{cluster}}}{(N_{\\text{Fe}}/N_{\\text{H}})_\\odot}\\right) $$</p>
<p class="nao-subpart"><strong>(e) (4 points)</strong> If the cluster has \\([\\text{Fe/H}] = -2.53\\text{ dex}\\), find the ratio \\((N_{\\text{Fe}}/N_{\\text{H}})_{\\text{cluster}}\\). What does the negative sign in \\([\\text{Fe/H}]\\) indicate?</p>
<p class="nao-subpart"><strong>(f) (2 points)</strong> Give an estimate for the age of the cluster \\(t\\). Compare it to the result in question (c) and to the age of the Universe. Comment on how much the given cluster serves as an indicator of the Universe's age. In which stellar population of the Milky Way do you think it belongs to? You may use the figure below.</p>
<div style="text-align: center; margin: 16px 0;"><img src="assets/img/USAAAO_NAO_2025/P6_fig1_USAAAO_NAO_2025.jpeg" class="problem-diagram" onclick="window.openImageModal(this)" alt="Age-metallicity relation of the Milky Way Galaxy showing Thin disc, Bulge, Thick disc, Young halo GC, and Old halo GC regions"></div>`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 16px;">Concept: Distance modulus &amp; Rayleigh resolution of a star cluster, energy-conserving virial collapse (\\(R_f = R_i/2\\)), gravitational collision mean free path, fully ionized mean molecular weight \\(\\mu\\), and Milky Way globular cluster age–metallicity diagnostics.</p>
<img src="assets/img/figures/usaaao_nao/p6_usaaao_nao_2025_sol.svg" alt="USAAAO NAO 2025 P6 Solution — Energy-Conserving Virial Contraction (R_f = R_i/2) &amp; Halo Cluster Diagnostics" class="user-diagram" onclick="window.openImageModal(this)">
<p><strong>Part (a): Distance, Mean Angular Separation &amp; Resolving Aperture</strong></p>
<p>Assuming each of the \\(N = 2 \\times 10^5\\) stars is approximately Sun-like (\\(L \\approx L_\\odot\\), \\(M_{\\text{bol},\\odot} \\approx 4.8\\)), the total cluster absolute bolometric magnitude is:</p>
<p>$$ M_{\\text{bol}} = 4.8 - 2.5\\log_{10}(2 \\times 10^5) = -8.45 $$</p>
<p>Using the distance modulus \\(m_{\\text{bol}} - M_{\\text{bol}} = 5\\log_{10}(d/10\\text{ pc})\\) with \\(m_{\\text{bol}} = 5.8\\):</p>
<p>$$ d = 10^{(5.8 - (-8.45) + 5)/5}\\text{ pc} = 10^{3.85}\\text{ pc} \\approx \\mathbf{7100\\text{ pc}} \\quad (7.1\\text{ kpc}) $$</p>
<p>The average solid angle per star is \\(\\Omega_{\\star} = \\frac{\\Omega}{N} = \\frac{4.5 \\times 10^{-5}\\text{ sr}}{2 \\times 10^5} = 2.25 \\times 10^{-10}\\text{ sr}\\), giving typical angular separation:</p>
<p>$$ \\theta \\approx \\sqrt{\\Omega_{\\star}} = \\mathbf{1.5 \\times 10^{-5}\\text{ rad}} \\approx \\mathbf{3.1''} $$</p>
<p>To resolve this separation in the optical (\\(\\lambda \\approx 500\\text{ nm}\\)) via the Rayleigh criterion \\(\\theta = 1.22\\lambda/D\\):</p>
<p>$$ D = \\frac{1.22\\lambda}{\\theta} = \\frac{1.22(500 \\times 10^{-9}\\text{ m})}{1.5 \\times 10^{-5}\\text{ rad}} \\approx \\mathbf{0.04\\text{ m}} \\quad (4\\text{ cm}) $$</p>
<p><strong>Part (b): Virialized Cluster Radius \\(R_f\\)</strong></p>
<p>From the projected angular area \\(\\Omega = \\frac{\\pi R_i^2}{d^2}\\), the initial radius is:</p>
<p>$$ R_i = d\\sqrt{\\frac{\\Omega}{\\pi}} = (7100\\text{ pc})\\sqrt{\\frac{4.5 \\times 10^{-5}}{\\pi}} \\approx 26.9\\text{ pc} = 8.3 \\times 10^{17}\\text{ m} $$</p>
<p>Starting from rest (\\(K_i = 0\\)), the total energy is purely gravitational: \\(E_i = U_i = -\\frac{3GM^2}{5R_i}\\). Once virialized (\\(2K_f + U_f = 0 \\implies E_f = \\frac{1}{2}U_f = -\\frac{3GM^2}{10R_f}\\)), energy conservation \\(E_i = E_f\\) gives:</p>
<p>$$ -\\frac{3GM^2}{5R_i} = -\\frac{3GM^2}{10R_f} \\implies \\mathbf{R_f = \\frac{R_i}{2}} \\approx \\mathbf{13.5\\text{ pc}} $$</p>
<p><strong>Part (c): Mean Time Between Stellar Collisions / Strong Gravitational Encounters (\\(\\tau\\))</strong></p>
<p>Following the official strong-encounter criterion (kinetic energy balanced by gravitational binding: \\(\\frac{1}{2}m v^2 < \\frac{Gm^2}{r} \\implies r_{\\text{coll}} = \\frac{2Gm}{v^2}\\)), the cross-section is \\(\\sigma = \\pi r_{\\text{coll}}^2 = \\frac{4\\pi G^2 m^2}{v^4}\\), yielding mean free path \\(\\ell = \\frac{1}{n\\sigma}\\) and collision timescale:</p>
<p>$$ \\tau = \\frac{\\ell}{v} = \\mathbf{\\frac{v^3}{4\\pi G^2 n m^2}} $$</p>
<p><em>(An alternative physical-contact gravitational-focusing derivation gives \\(\\tau = \\frac{v}{\\pi G n m R_\\star}\\), also accepted!)</em></p>
<p>From the virial theorem \\(M v^2 = \\frac{3GM^2}{5R_f}\\) with \\(M = N m = (2 \\times 10^5)M_\\odot\\) and \\(R_f = 13.5\\text{ pc} = 4.16 \\times 10^{17}\\text{ m}\\), we obtain \\(v = \\sqrt{\\frac{3GNm}{5R_f}} \\approx 6.20\\text{ km/s}\\) and number density \\(n = \\frac{3N}{4\\pi R_f^3} \\approx 6.7 \\times 10^{-49}\\text{ m}^{-3}\\). Substituting these exact values into \\(\\tau = \\frac{v^3}{4\\pi G^2 n m^2}\\) yields \\(\\tau \\approx \\mathbf{51\\text{ Gyr}}\\). <em>(Audit note: the official USAAAO solution PDF printed \\(\\tau \\approx 1.3\\text{ Gyr}\\) without displaying intermediate numerical substitutions; using the exact virial velocity and density above gives \\(50.7\\text{ Gyr}\\).)</em></p>
<p><strong>Part (d): Mass Fraction Relation &amp; Mean Molecular Weight of the Sun</strong></p>
<p>By definition of mass fractions, \\(\\mathbf{X + Y + Z = 1}\\), so for the Sun \\(Y_\\odot = 1 - 0.739 - 0.012 = 0.249\\). For a fully ionized gas, each nucleus of mass number \\(A\\) and atomic number \\(Z_i\\) yields \\(Z_i + 1\\) free particles (1 nucleus + \\(Z_i\\) electrons), so \\(\\mu_i = \\frac{A}{Z_i + 1}\\):</p>
<ul>
<li>Hydrogen (\\(^1\\text{H}\\)): \\(\\mu_H = \\frac{1}{1+1} = \\frac{1}{2}\\)</li>
<li>Helium (\\(^4\\text{He}\\)): \\(\\mu_{\\text{He}} = \\frac{4}{2+1} = \\frac{4}{3}\\)</li>
<li>Metals (\\(A_m \\approx 2Z_m \\gg 1\\)): \\(\\mu_m = \\frac{A_m}{Z_m + 1} \\approx \\frac{2Z_m}{Z_m} = 2\\)</li>
</ul>
<p>Combining via \\(\\frac{1}{\\mu} = \\frac{X}{\\mu_H} + \\frac{Y}{\\mu_{\\text{He}}} + \\frac{Z}{\\mu_m}\\):</p>
<p>$$ \\mu = \\frac{1}{2X + \\frac{3}{4}Y + \\frac{1}{2}Z} = \\frac{1}{2(0.739) + \\frac{3}{4}(0.249) + \\frac{1}{2}(0.012)} = \\frac{1}{1.6708} = \\mathbf{0.598} $$</p>
<p><strong>Part (e): Iron-to-Hydrogen Number Ratio &amp; Interpretation</strong></p>
<p>From \\([\\text{Fe/H}] = \\log_{10}\\!\\left(\\frac{(N_{\\text{Fe}}/N_{\\text{H}})_{\\text{cluster}}}{(N_{\\text{Fe}}/N_{\\text{H}})_\\odot}\\right) = -2.53\\), we have \\(\\frac{(N_{\\text{Fe}}/N_{\\text{H}})_{\\text{cluster}}}{(N_{\\text{Fe}}/N_{\\text{H}})_\\odot} = 10^{-2.53} = 2.95 \\times 10^{-3}\\). Using the standard solar photospheric iron number abundance \\((N_{\\text{Fe}}/N_{\\text{H}})_\\odot \\approx 2.9\\text{–}3.2 \\times 10^{-5}\\):</p>
<p>$$ \\left(\\frac{N_{\\text{Fe}}}{N_{\\text{H}}}\\right)_{\\text{cluster}} = 10^{-2.53} \\times (2.9 \\times 10^{-5}) \\approx \\mathbf{8.6 \\times 10^{-8}} \\quad (\\text{or } 9.3 \\times 10^{-8}\\text{ using } 3.16 \\times 10^{-5}) $$</p>
<p><em>(Audit note: In an intermediate step, the official PDF listed \\(Z_\\odot/X_\\odot = 0.016\\) as a proxy for \\(N_{\\text{Fe}}/N_{\\text{H}}\\), which would give \\(4.8 \\times 10^{-5}\\), before stating the true astrophysical iron ratio \\(8.6 \\times 10^{-8}\\).)</em> The <strong>negative sign</strong> in \\([\\text{Fe/H}]\\) indicates that the cluster is vastly more <strong>metal-poor</strong> than the Sun (about \\(340\\times\\) lower iron abundance).</p>
<p><strong>Part (f): Cluster Age, Stellar Population &amp; Cosmological Significance</strong></p>
<p>Reading \\([\\text{Fe/H}] = -2.53\\) on the Age–Metallicity diagram places this system firmly in the <strong>Old Halo Globular Cluster</strong> region (Milky Way <strong>Halo / Population II</strong>), with an estimated age of \\(\\mathbf{t \\approx 13\\text{–}14\\text{ Gyr}}\\). This age is comparable to the accepted age of the Universe (\\(13.8\\text{ Gyr}\\)), making ultra-metal-poor old halo globular clusters crucial lower-bound indicators ("cosmic clocks") for the age of the Universe.</p>`
    },
    {
        uniqueId: "p7_usaaao_nao_2025",
        id: "P7",
        competition: "USAAAO",
        year: 2025,
        round: "NAO / Second Round",
        format: "free-response",
        module: "T1",
        moduleName: "Positional Astronomy and Celestial Mechanics",
        difficultyClass: "hard",
        icon: "fire",
        difficultyText: "9.2 / 10.0",
        title: "Planetary Defense: Gravitational Focusing & Kinetic Deflection of Asteroid B612 (Problem 7)",
        description: `<p><span class="nao-points-tag">[Problem 7 · 55 points]</span> <em>Planetary Defense</em></p>
<p>Oh no! Asteroid B612 is on a collision course with the Earth. Its relevant orbital and physical parameters are as follows:</p>
<div class="nao-table-wrap"><table class="nao-table">
<thead><tr><th>Parameter</th><th>Value</th></tr></thead>
<tbody>
<tr><td>Semi-major axis \\(a\\)</td><td>\\(2.00\\text{ AU}\\)</td></tr>
<tr><td>Eccentricity \\(e\\)</td><td>\\(0.50\\)</td></tr>
<tr><td>Inclination \\(i\\)</td><td>\\(10.0^\\circ\\)</td></tr>
<tr><td>Argument of perihelion \\(\\omega\\)</td><td>\\(0^\\circ\\)</td></tr>
<tr><td>Mass \\(m\\)</td><td>\\(6.40 \\times 10^8\\text{ kg}\\)</td></tr>
</tbody>
</table></div>
<div style="text-align: center; margin: 16px 0;"><img src="assets/img/USAAAO_NAO_2025/P7_fig1_USAAAO_NAO_2025.jpeg" class="problem-diagram" onclick="window.openImageModal(this)" alt="3D orbit diagram of Asteroid B612 inclined by 10 degrees intersecting Earth's circular orbit at B612's perihelion"></div>
<p>The orbit is shown in the diagram (not to scale). B612's orbit crosses Earth's orbit at B612's perihelion. B612 is currently at its aphelion, and is on a course to impact Earth at B612's next perihelion, half an orbit from now. Specifically, its trajectory puts it on a course to precisely intersect the center of the Earth (if it could pass through the surface). Assume for all parts that Earth is on a circular orbit with zero inclination.</p>
<p class="nao-subpart"><strong>(a) (10 points)</strong> Consider an asteroid that is approaching Earth at relative velocity \\(v\\). If unperturbed by Earth's gravity, it would pass a distance \\(b\\) from the Earth's center (\\(b\\) is known as the <em>impact parameter</em>). In the presence of Earth's gravity, this trajectory might be deflected so that the asteroid impacts Earth, even if \\(b > R_\\oplus\\). The largest \\(b\\) such that the asteroid impacts Earth is called \\(R_{\\text{eff}}\\), the effective collision radius. Find an expression for \\(R_{\\text{eff}}\\). What are \\(v\\) and \\(R_{\\text{eff}}\\) for B612's approach?</p>
<div style="text-align: center; margin: 16px 0;"><img src="assets/img/USAAAO_NAO_2025/P7_fig2_USAAAO_NAO_2025.jpeg" class="problem-diagram" onclick="window.openImageModal(this)" alt="Gravitational focusing diagram showing unperturbed impact parameter b and hyperbolic trajectory perturbed by Earth's gravity"></div>
<p><em>Once we have calculated \\(R_{\\text{eff}}\\), we can ignore Earth's gravity for the remaining parts by just assuming there will be an impact if \\(b < R_{\\text{eff}}\\).</em></p>
<p class="nao-subpart"><strong>(b) (5 points)</strong> If B612 were to hit Earth, what would be the kinetic energy of the collision? For comparison, a typical nuclear explosion has an energy of around \\(10^{15}\\) to \\(10^{16}\\text{ J}\\).</p>
<p>Thankfully, a spacecraft similar to the 2022 Double Asteroid Redirection Test (DART) mission has just arrived at B612 to impact it at high speed and deflect its trajectory away from Earth.</p>
<p class="nao-subpart"><strong>(c) (10 points)</strong> The kinetic deflector has a mass of \\(2000\\text{ kg}\\) and will impact B612 with a relative velocity of \\(10\\text{ km/s}\\). DART observed a momentum transfer of about \\(4\\times\\) what would be expected from a fully inelastic collision, due to recoil from ejecta produced by the collision. Assume this collision will have the same \\(4\\times\\) enhancement. How much of a change in velocity (\\(\\Delta v\\)) can we expect to impart with this kinetic deflector?</p>
<p class="nao-subpart"><strong>(d) (5 points)</strong> Make the assumption that the kinetic deflector can hit B612 in any direction, and the achievable impact velocity is independent of the direction. What direction(s) would be most effective for deflecting B612 away from the Earth? Justify your reasoning.</p>
<p>Denote the point in the heliocentric reference frame where B612's and Earth's orbits intersect as point \\(P\\), and the time of the collision as \\(t\\) (when B612 and Earth are both at point \\(P\\)).</p>
<p class="nao-subpart"><strong>(e) (5 points)</strong> Before the deflection (which occurs at B612's aphelion), the perihelion of B612's orbit is at point \\(P\\). After the deflection, the new perihelion is at point \\(P'\\). What is the distance between \\(P'\\) and \\(P\\)? Is this distance on its own enough for B612 to miss the Earth?</p>
<p class="nao-subpart"><strong>(f) (5 points)</strong> After the deflection, B612 reaches point \\(P'\\) at time \\(t'\\). What is \\(|t' - t|\\)? Knowing that Earth still reaches point \\(P\\) at time \\(t\\), how far is Earth from point \\(P\\) at time \\(t'\\)?</p>
<p class="nao-subpart"><strong>(g) (5 points)</strong> Shift to a reference frame where Earth is at rest as B612 passes by. As seen in this reference frame, what is the angle between B612's trajectory and the ecliptic plane as B612 is approaching Earth? <em>(Hint: It's not \\(10^\\circ\\).)</em></p>
<p class="nao-subpart"><strong>(h) (10 points)</strong> After the deflection, what is the minimum approach distance \\(d\\) of B612 to Earth? How does this compare to \\(R_{\\text{eff}}\\)? Is the deflection successful?</p>`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 16px;">Concept: Gravitational focusing cross-section, hyperbolic impact energy, DART momentum enhancement \\(\\beta\\), first-order orbital perturbation (\\(\\Delta r_p\\) and arrival timing shift \\(\\Delta t\\)), and 3D closest-approach geometry in Earth's rest frame.</p>
<p><strong>Part (a): Gravitational Focusing Formula, Relative Speed \\(v\\), and \\(R_{\\text{eff}}\\)</strong></p>
<p>At grazing impact (\\(b = R_{\\text{eff}}\\), skimming Earth's surface at distance \\(R_\\oplus\\) with speed \\(v_s\\)), conservation of angular momentum and energy relative to Earth give:</p>
<p>$$ v_s R_\\oplus = v R_{\\text{eff}}, \\qquad \\frac{1}{2}m v_s^2 - \\frac{G m M_\\oplus}{R_\\oplus} = \\frac{1}{2}m v^2 $$</p>
<p>Eliminating \\(v_s = v(R_{\\text{eff}}/R_\\oplus)\\) yields the gravitational focusing formula:</p>
<p>$$ \\mathbf{R_{\\text{eff}} = R_\\oplus\\sqrt{1 + \\frac{2 G M_\\oplus}{R_\\oplus v^2}}} $$</p>
<p>At B612's perihelion \\(r_p = a(1 - e) = 1.00\\text{ AU}\\), the heliocentric velocities of B612 and Earth are:</p>
<p>$$ v_p = \\sqrt{GM_\\odot\\left(\\frac{2}{1\\text{ AU}} - \\frac{1}{2\\text{ AU}}\\right)} = 36.48\\text{ km/s}, \\qquad v_\\oplus = \\sqrt{\\frac{GM_\\odot}{1\\text{ AU}}} = 29.79\\text{ km/s} $$</p>
<p>Because \\(\\omega = 0^\\circ\\), B612 passes through its ascending node at perihelion at inclination \\(i = 10.0^\\circ\\) to Earth's velocity vector. By the law of cosines:</p>
<p>$$ v = |\\vec{v}_p - \\vec{v}_\\oplus| = \\sqrt{v_p^2 + v_\\oplus^2 - 2 v_p v_\\oplus \\cos 10.0^\\circ} = \\mathbf{8.82\\text{ km/s}} \\approx \\mathbf{8.8\\text{ km/s}} $$</p>
<p>Plugging into \\(R_{\\text{eff}}\\) (with \\(2GM_\\oplus/R_\\oplus = v_{\\text{esc}}^2 = (11.186\\text{ km/s})^2\\)):</p>
<p>$$ R_{\\text{eff}} = R_\\oplus\\sqrt{1 + \\left(\\frac{11.186}{8.82}\\right)^2} = \\mathbf{1.61\\,R_\\oplus} = \\mathbf{1.03 \\times 10^4\\text{ km}} $$</p>
<p><strong>Part (b): Impact Kinetic Energy</strong></p>
<p>Earth's gravity accelerates B612 down to impact speed \\(v_s\\), so its kinetic energy at impact is:</p>
<p>$$ E = \\frac{1}{2}m v_s^2 = \\frac{1}{2}m v^2 + \\frac{G m M_\\oplus}{R_\\oplus} = \\frac{1}{2}(6.40 \\times 10^8)(8820^2 + 11186^2) = \\mathbf{6.5 \\times 10^{16}\\text{ J}} $$</p>
<p><em>(Equivalent to roughly \\(15.5\\text{ megatons of TNT}\\) — a large thermonuclear weapon!)</em></p>
<p><strong>Part (c): Velocity Change \\(\\Delta v\\) Imparted by the Kinetic Impactor</strong></p>
<p>With \\(m_1 = 2000\\text{ kg} \\ll m = 6.40 \\times 10^8\\text{ kg}\\), relative speed \\(v_1 = 10^4\\text{ m/s}\\), and momentum enhancement factor \\(\\beta = 4\\):</p>
<p>$$ \\Delta v = 4\\frac{m_1 v_1}{m} = 4\\frac{(2000\\text{ kg})(10^4\\text{ m/s})}{6.40 \\times 10^8\\text{ kg}} = 0.125\\text{ m/s} = \\mathbf{12.5\\text{ cm/s}} $$</p>
<p><strong>Part (d): Optimal Deflection Direction</strong></p>
<p>The most effective direction is <strong>tangential — directly along (or directly against) B612's heliocentric orbital velocity vector</strong>. A tangential impulse produces the largest first-order change in orbital energy (\\(\\Delta E = \\vec{v} \\cdot \\Delta\\vec{v}\\)), semi-major axis, orbital period (timing at perihelion), and perihelion radius \\(r_p\\); orthogonal (radial or out-of-plane) kicks produce zero first-order change in energy or period.</p>
<p><strong>Part (e): Radial Shift of Perihelion \\(\\Delta r_p = |P' - P|\\)</strong></p>
<p>At aphelion \\(r_a = a(1 + e) = 3.00\\text{ AU}\\), a tangential kick keeps \\(r_a\\) fixed while shifting \\(v_a = \\sqrt{GM_\\odot\\left(\\frac{2}{r_a} - \\frac{2}{r_p + r_a}\\right)} = 12.16\\text{ km/s}\\). Simplifying \\(v_a^2 = \\frac{2 G M_\\odot r_p}{r_a(r_p + r_a)}\\) and differentiating with respect to \\(r_p\\) at fixed \\(r_a\\):</p>
<p>$$ 2 v_a \\frac{dv_a}{dr_p} = \\frac{2 G M_\\odot}{(r_p + r_a)^2} = \\frac{v_a^2 r_a}{r_p(r_p + r_a)} \\implies \\frac{dr_p}{dv_a} = \\frac{2 r_p(r_p + r_a)}{r_a v_a} $$</p>
<p>Substituting \\(r_p = 1.00\\text{ AU}\\) and \\(r_a = 3.00\\text{ AU}\\) (so \\(r_p = \\frac{1}{3}r_a\\) and \\(r_p + r_a = \\frac{4}{3}r_a\\)):</p>
<p>$$ \\frac{dr_p}{dv_a} = \\frac{2\\left(\\frac{1}{3}r_a\\right)\\left(\\frac{4}{3}r_a\\right)}{r_a v_a} = \\frac{8}{9}\\frac{r_a}{v_a} $$</p>
<p>Evaluating numerically with \\(r_a = 3.00\\text{ AU} = 4.488 \\times 10^{11}\\text{ m}\\), \\(v_a = 12.16\\text{ km/s}\\), and \\(\\Delta v_a = 0.125\\text{ m/s}\\):</p>
<p>$$ \\Delta r_p = \\frac{8}{9}\\frac{r_a}{v_a}\\Delta v_a = \\frac{8}{9}\\frac{4.488 \\times 10^{11}\\text{ m}}{12{,}160\\text{ m/s}}(0.125\\text{ m/s}) = \\mathbf{4.10 \\times 10^3\\text{ km}} = \\mathbf{0.40\\,R_{\\text{eff}}} $$</p>
<p>Since \\(\\Delta r_p = 0.40\\,R_{\\text{eff}} < R_{\\text{eff}}\\), the radial orbital shift <strong>alone is NOT enough</strong> to avoid impact.</p>
<p><strong>Part (f): Arrival Timing Shift \\(|t' - t|\\) &amp; Earth's Displacement \\(d_\\oplus\\)</strong></p>
<p>Since \\(a = \\frac{r_p + r_a}{2}\\) with \\(r_a\\) fixed, \\(\\frac{da}{dr_p} = \\frac{1}{2}\\). From Kepler's Third Law \\(T = 2\\pi\\sqrt{a^3/(GM_\\odot)} = 2.828\\text{ yr}\\):</p>
<p>$$ \\frac{dT}{dr_p} = \\frac{dT}{da}\\frac{da}{dr_p} = \\frac{3T}{2a} \\cdot \\frac{1}{2} = \\frac{3T}{4a} \\implies \\Delta T = \\frac{3(2.828\\text{ yr})}{4(2.00\\text{ AU})}(4.10 \\times 10^3\\text{ km}) = 15.3\\text{ min} $$</p>
<p>Since B612 traverses half an orbit from aphelion to perihelion, its arrival time shifts by:</p>
<p>$$ |t' - t| = \\frac{\\Delta T}{2} = \\mathbf{7.65\\text{ min}} \\approx \\mathbf{7.6\\text{ min}} \\quad (459\\text{ s}) $$</p>
<p>In \\(459\\text{ s}\\), Earth moves along its orbit away from \\(P\\) by distance:</p>
<p>$$ d_\\oplus = v_\\oplus |t' - t| = (29.79\\text{ km/s})(459\\text{ s}) = \\mathbf{1.37 \\times 10^4\\text{ km}} $$</p>
<p><strong>Part (g): Approach Angle \\(\\theta\\) to the Ecliptic in Earth's Rest Frame</strong></p>
<p>In the triangle formed by \\(\\vec{v}_p\\), \\(\\vec{v}_\\oplus\\), and \\(\\vec{v} = \\vec{v}_p - \\vec{v}_\\oplus\\), the out-of-ecliptic component of \\(\\vec{v}\\) equals \\(v_p\\sin 10.0^\\circ\\). Thus the angle \\(\\theta\\) between B612's Earth-relative trajectory and the ecliptic plane is:</p>
<p>$$ \\sin\\theta = \\frac{v_p \\sin 10.0^\\circ}{v} = \\frac{36.48\\sin 10.0^\\circ}{8.82} = 0.7180 \\implies \\theta = \\mathbf{45.9^\\circ} \\approx \\mathbf{46^\\circ} $$</p>
<p><em>(Much steeper than \\(10^\\circ\\) because Earth's orbital velocity subtracts out most of B612's forward tangential velocity!)</em></p>
<p><strong>Part (h): True 3D Minimum Approach Distance \\(b\\) &amp; Mission Outcome</strong></p>
<div style="text-align: center; margin: 16px 0;"><img src="assets/img/USAAAO_NAO_2025/P7_fig3_USAAAO_NAO_2025.jpeg" class="problem-diagram" onclick="window.openImageModal(this)" alt="3D Earth-rest-frame closest approach geometry combining timing offset d_perp = d_Earth sin(46 deg) and orthogonal radial shift Delta r_p"></div>
<p>In Earth's rest frame at time \\(t'\\), B612 passes through \\(P'\\), which is displaced from Earth along two mutually perpendicular directions: (1) along Earth's orbital tangent by \\(d_\\oplus = 1.37 \\times 10^4\\text{ km}\\), and (2) radially (perpendicular to both Earth's velocity and the vertical \\(z\\)-axis — hence perpendicular to the entire relative trajectory \\(\\vec{v}\\)!) by \\(\\Delta r_p = 4.10 \\times 10^3\\text{ km}\\).</p>
<p>Projecting \\(d_\\oplus\\) perpendicular to B612's approach line (which makes angle \\(\\theta = 46^\\circ\\) with Earth's orbital tangent) gives the in-plane miss distance:</p>
<p>$$ d_\\perp = d_\\oplus \\sin\\theta = (1.366 \\times 10^4\\text{ km})\\sin(45.9^\\circ) = 9.81 \\times 10^3\\text{ km} \\approx 0.95\\,R_{\\text{eff}} $$</p>
<p>Timing shift alone still falls just shy of \\(R_{\\text{eff}}\\)! However, combining \\(d_\\perp\\) in quadrature with the orthogonal radial perihelion shift \\(\\Delta r_p = 4.10 \\times 10^3\\text{ km}\\) yields the true 3D minimum impact parameter:</p>
<p>$$ d = b = \\sqrt{d_\\perp^2 + (\\Delta r_p)^2} = \\sqrt{(9.81 \\times 10^3)^2 + (4.10 \\times 10^3)^2}\\text{ km} = \\mathbf{1.06 \\times 10^4\\text{ km}} = \\mathbf{1.03\\,R_{\\text{eff}}} $$</p>
<p>Because \\(d = 1.03\\,R_{\\text{eff}} > R_{\\text{eff}}\\), B612 just barely misses Earth — <strong>YES, the planetary defense mission succeeds!</strong></p>`
    }
];
