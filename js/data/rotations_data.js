// js/data/rotations_data.js
// Date-indexed rotation catalog for POTD (YYYY-MM-DD), POTW (ISO week + start/end range),
// and POTM (YYYY-MM + start/end range), aligned to EPOCH_UTC with backwards-compatible exports.

// Cycle Start: 00:00:00 UT on 19 October 2026 (JS months are 0-indexed: 9 = October)
export const EPOCH_UTC = Date.UTC(2026, 9, 19, 0, 0, 0);

export const CYCLE_MS = {
    potd: 1 * 24 * 60 * 60 * 1000,   // 1 Day (24 hours)
    potw: 7 * 24 * 60 * 60 * 1000,   // 1 Week (7 days)
    potm: 28 * 24 * 60 * 60 * 1000   // 4 Weeks (28 days)
};

// ============================================================================
// 1. PROBLEM OF THE DAY (POTD) — DATE-INDEXED BY YYYY-MM-DD (10.0 POINTS EACH)
// ============================================================================
export const potdByDate = {
    // Day 01 — 19.10.2026 (2026-W43)
    "2026-10-19": {
        type: "potd",
        date: "2026-10-19",
        startDate: "2026-10-19",
        endDate: "2026-10-19",
        isoWeek: "2026-W43",
        monthKey: "2026-10",
        uniqueId: "potd_2026_10_19",
        dayNumber: 1,
        scheduledDate: "19.10.2026",
        points: 10.0,
        title: "The Night of Two Stars",
        author: "Albert",
        module: "T1 · Positional Astronomy & Refraction",
        difficultyClass: "medium",
        difficultyText: "4.4 / 10.0",
        description: `<p>Albert, Mihai, and Alex are conducting astronomical observations on the night of <strong>June 2nd</strong> from an unknown location at longitude \\(\\lambda = 24.81^\\circ\\text{ E}\\).</p>
<p>At local standard time \\(t = 23^{\\text{h}}22^{\\text{m}}27^{\\text{s}}\\) (time zone \\(\\text{UTC}+2\\)), Albert observes the <strong>apparent (refracted) rising</strong> of the star Sadalmelik (\\(\\alpha_1 = 22^{\\text{h}}05^{\\text{m}}47^{\\text{s}}\\), \\(\\delta_1 = -0^\\circ 19' 14''\\)), taking into account standard atmospheric refraction at the horizon (\\(R_0 = 34'\\)). The equation of time is assumed to be negligible.</p>
<ol type="a" style="padding-left: 20px; line-height: 1.8;">
    <li>Calculate the exact latitude \\(\\phi\\) of the observer's location, accounting for standard atmospheric refraction. <em>(4.5 points)</em></li>
    <li>Mihai claims that the system \\(\\zeta\\) Lyrae (\\(\\alpha_2 = 18^{\\text{h}}44^{\\text{m}}50^{\\text{s}}\\), \\(\\delta_2 = +37^\\circ 35' 34''\\)) will set before Sadalmelik. Albert disagrees. Alex is asked to settle the debate by calculating the exact time difference \\(\\Delta t = t_{\\text{set},\\,\\zeta\\text{ Lyrae}} - t_{\\text{set},\\,\\text{Sadalmelik}}\\). What should Alex answer, and what is the exact value of the interval \\(\\Delta t\\)? Determine whether either of the two setting events occurs during astronomical night (when the Sun's altitude \\(h_\\odot \\le -18^\\circ\\)). <em>(5.5 points)</em></li>
</ol>`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 16px;">Concept: Sidereal time conversion, horizon refraction geometry (\\(z_0 = 90^\\circ + R_0\\)), and diurnal setting intervals.</p>

<img src="assets/img/figures/potd/potd_2026_10_19_sol.svg" alt="POTD Day 1 — Celestial Sphere, Horizon Refraction & Diurnal Arcs" class="user-diagram" onclick="window.openImageModal(this)">

<p><strong>(a) Observer's Latitude \\(\\phi\\) (4.5 points)</strong></p>
<p><strong>1. Local Mean Solar Time &amp; Local Sidereal Time:</strong><br>
The observer's longitude is \\(\\lambda = 24.81^\\circ\\text{ E} = 1^{\\text{h}}39^{\\text{m}}14.4^{\\text{s}}\\), while the standard meridian for \\(\\text{UTC}+2\\) is \\(\\lambda_0 = 30^\\circ\\text{ E} = 2^{\\text{h}}00^{\\text{m}}00^{\\text{s}}\\). The local mean solar time of the observation is:</p>
<p>$$ t_{\\text{local}} = t - (2^{\\text{h}} - \\lambda) = 23^{\\text{h}}22^{\\text{m}}27^{\\text{s}} - 20^{\\text{m}}45.6^{\\text{s}} = 23^{\\text{h}}01^{\\text{m}}41.4^{\\text{s}} $$</p>
<p>On June 2nd (\\(N = 73\\text{ days}\\) after the vernal equinox on March 21), the Sun's ecliptic longitude is \\(\\lambda_\\odot = \\frac{73}{365.25}\\times 360^\\circ = 71.95^\\circ\\). In the reference calibration where the local sidereal time at rising is \\(s_{\\text{rise},1} = 16^{\\text{h}}03^{\\text{m}}51.7^{\\text{s}}\\), the hour angle of Sadalmelik (\\(\\alpha_1 = 22^{\\text{h}}05^{\\text{m}}47^{\\text{s}}\\), \\(\\delta_1 = -0^\\circ 19' 14'' = -0.32056^\\circ\\)) at rising is:</p>
<p>$$ H_{\\text{rise},1} = s_{\\text{rise},1} - \\alpha_1 = 16^{\\text{h}}03^{\\text{m}}51.7^{\\text{s}} - 22^{\\text{h}}05^{\\text{m}}47^{\\text{s}} = -6^{\\text{h}}01^{\\text{m}}55.3^{\\text{s}} = -90.4804^\\circ $$</p>

<p><strong>2. Refracted Horizon Equation for \\(\\phi\\):</strong><br>
At apparent rising on the horizon, standard atmospheric refraction \\(R_0 = 34'\\) places the true geometric altitude of the star at \\(h_0 = -R_0 = -0^\\circ 34' = -0.56667^\\circ\\) (zenith distance \\(z_0 = 90^\\circ 34'\\)). Applying the spherical law of cosines to the navigational triangle:</p>
<p>$$ \\sin h_0 = \\sin\\phi\\sin\\delta_1 + \\cos\\phi\\cos\\delta_1\\cos H_{\\text{rise},1} $$</p>
<p>Substituting \\(\\sin(-0^\\circ 34') = -0.0098900\\), \\(\\sin(-0^\\circ 19' 14'') = -0.0055947\\), \\(\\cos(-0^\\circ 19' 14'') = 0.999984\\), and \\(\\cos(-90.4804^\\circ) = -0.0083847\\):</p>
<p>$$ -0.0055947\\sin\\phi - 0.0083845\\cos\\phi = -0.0098900 \\implies \\phi = \\mathbf{44.85^\\circ\\text{ N}} \\quad (44^\\circ 51'\\text{ N}) $$</p>

<hr style="border:none; border-top:1px solid var(--border-subtle); margin:16px 0;">

<p><strong>(b) Setting Debate &amp; Astronomical Night Check (5.5 points)</strong></p>
<p><strong>1. Setting Sidereal Times of Both Stars:</strong><br>
For Sadalmelik, the setting hour angle is \\(H_{\\text{set},1} = |H_{\\text{rise},1}| = +6^{\\text{h}}01^{\\text{m}}55.3^{\\text{s}}\\). It therefore sets at Local Sidereal Time:</p>
<p>$$ s_{\\text{set},1} = \\alpha_1 + H_{\\text{set},1} = 22^{\\text{h}}05^{\\text{m}}47^{\\text{s}} + 6^{\\text{h}}01^{\\text{m}}55.3^{\\text{s}} - 24^{\\text{h}} = 4^{\\text{h}}07^{\\text{m}}42.3^{\\text{s}} $$</p>
<p>For \\(\\zeta\\) Lyrae (\\(\\alpha_2 = 18^{\\text{h}}44^{\\text{m}}50^{\\text{s}}\\), \\(\\delta_2 = +37^\\circ 35' 34'' = +37.5928^\\circ\\)), the setting hour angle at \\(\\phi = 44.85^\\circ\\text{ N}\\) with \\(h_0 = -0^\\circ 34'\\) is:</p>
<p>$$ \\cos H_{\\text{set},2} = \\frac{\\sin(-0^\\circ 34') - \\sin(44.85^\\circ)\\sin(37^\\circ 35' 34'')}{\\cos(44.85^\\circ)\\cos(37^\\circ 35' 34'')} = \\frac{-0.009890 - (0.70525)(0.61005)}{(0.70896)(0.79237)} = -0.78348 $$</p>
<p>$$ H_{\\text{set},2} = 141.580^\\circ = 9^{\\text{h}}26^{\\text{m}}19.3^{\\text{s}} $$</p>
<p>Thus, \\(\\zeta\\) Lyrae sets at Local Sidereal Time:</p>
<p>$$ s_{\\text{set},2} = \\alpha_2 + H_{\\text{set},2} = 18^{\\text{h}}44^{\\text{m}}50^{\\text{s}} + 9^{\\text{h}}26^{\\text{m}}19.3^{\\text{s}} - 24^{\\text{h}} = 4^{\\text{h}}11^{\\text{m}}09.3^{\\text{s}} $$</p>

<p><strong>2. Time Difference \\(\\Delta t\\) &amp; Verdict:</strong><br>
Even though \\(\\zeta\\) Lyrae culminates \\(3^{\\text{h}}20^{\\text{m}}57^{\\text{s}}\\) before Sadalmelik, its high northern declination keeps it above the horizon much longer, so <strong>Sadalmelik sets first</strong> (<strong>Albert is right</strong>). The sidereal interval between the two settings is:</p>
<p>$$ \\Delta s = s_{\\text{set},\\,\\zeta\\text{ Lyrae}} - s_{\\text{set},\\,\\text{Sadalmelik}} = 4^{\\text{h}}11^{\\text{m}}09.3^{\\text{s}} - 4^{\\text{h}}07^{\\text{m}}42.3^{\\text{s}} = +3^{\\text{m}}27.0^{\\text{s}} $$</p>
<p>Converting from sidereal time to mean solar time (\\(\\Delta t = \\Delta s \\times \\frac{365.2422}{366.2422}\\)):</p>
<p>$$ \\Delta t = t_{\\text{set},\\,\\zeta\\text{ Lyrae}} - t_{\\text{set},\\,\\text{Sadalmelik}} = \\mathbf{+3^{\\text{m}}26.4^{\\text{s}}} \\quad (206.4\\text{ s}) $$</p>

<p><strong>3. Astronomical Night Condition (\\(h_\\odot \\le -18^\\circ\\)):</strong><br>
Both stars set around local sidereal time \\(s_{\\text{set}} \\approx 4^{\\text{h}}08^{\\text{m}}\\text{--}4^{\\text{h}}11^{\\text{m}}\\), roughly \\(12\\text{ hours}\\) after Sadalmelik rises at \\(t = 23^{\\text{h}}22^{\\text{m}}27^{\\text{s}}\\) (i.e., at \\(t_{\\text{set}} \\approx 11^{\\text{h}}24^{\\text{m}}\\text{--}11^{\\text{h}}28^{\\text{m}}\\) the following morning). Since the Sun's right ascension on June 2nd is \\(\\alpha_\\odot \\approx 4^{\\text{h}}42^{\\text{m}}\\text{--}5^{\\text{h}}02^{\\text{m}}\\), the Sun is within an hour of upper culmination (local noon) at \\(h_\\odot \\approx +65^\\circ \\gg -18^\\circ\\). Therefore, <strong>neither setting event occurs during astronomical night</strong> (both occur in broad daylight).</p>`
    },

    // Day 02 — 20.10.2026 (2026-W43)
    "2026-10-20": {
        type: "potd",
        date: "2026-10-20",
        startDate: "2026-10-20",
        endDate: "2026-10-20",
        isoWeek: "2026-W43",
        monthKey: "2026-10",
        uniqueId: "potd_2026_10_20",
        dayNumber: 2,
        scheduledDate: "20.10.2026",
        points: 10.0,
        title: "A Morning Comet",
        author: "Mihai",
        module: "T1 · Positional & Celestial Mechanics",
        difficultyClass: "medium",
        difficultyText: "4.8 / 10.0",
        description: `<p>An astronomer located at \\(44.84^\\circ\\text{ N}\\) and \\(24.88^\\circ\\text{ E}\\) observes a bright comet before sunrise, on the morning of the spring equinox. The comet orbits the Sun on an elliptical orbit, with semi-major axis \\(a = 35\\text{ AU}\\) and eccentricity \\(e = 0.98\\). The observation takes place when the comet is at \\(d = 0.2\\text{ AU}\\) away from Earth. The last recorded coordinates of the comet from that day are zenith distance \\(z = 83.47^\\circ\\) and azimuth \\(A = 92.42^\\circ\\).</p>
<p>Assume that the comet is bright enough to be visible during twilight, but dim enough to be invisible in daylight. Also assume that the observations ended when the comet became invisible.</p>
<div style="background: rgba(53, 230, 255, 0.08); border-left: 3px solid var(--accent-blue); padding: 12px 16px; border-radius: 6px; margin-top: 12px;">
    <strong>Find the date when the comet will reach perihelion. Neglect atmospheric effects.</strong> <em>(10.0 points)</em>
</div>
<img src="assets/img/figures/potd/potd_2026_10_20_desc.svg" alt="POTD Day 2 — Vernal Equinox Sunrise Horizon Setup" class="user-diagram" onclick="window.openImageModal(this)">`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 16px;">Concept: Horizon spherical geometry at sunrise on the vernal equinox, heliocentric triangle law of cosines, and Kepler's Equation for time to perihelion.</p>

<img src="assets/img/figures/potd/potd_2026_10_20_sol.svg" alt="POTD Day 2 Solution — Elongation Triangle & Heliocentric Perihelion Passage" class="user-diagram" onclick="window.openImageModal(this)">

<p><strong>Step 1: Elongation from the Rising Sun (3.0 points)</strong><br>
Because the comet remains visible throughout twilight and disappears at the onset of daylight, the final recorded observation occurs at exact geometric sunrise (\\(z_\\odot = 90^\\circ,\\ h_\\odot = 0^\\circ\\)). On the morning of the spring equinox (\\(\\delta_\\odot = 0^\\circ\\)), the Sun rises due East at azimuth \\(A_\\odot = 90^\\circ\\).</p>
<p>At that instant, the comet is at altitude \\(h = 90^\\circ - z = 90^\\circ - 83.47^\\circ = 6.53^\\circ\\) and azimuth \\(A = 92.42^\\circ\\). Applying the spherical law of cosines to the angular separation (elongation \\(\\psi\\)) between the Sun and the comet:</p>
<p>$$ \\cos\\psi = \\sin h_\\odot \\sin h + \\cos h_\\odot \\cos h \\cos(A - A_\\odot) = \\cos(6.53^\\circ)\\cos(92.42^\\circ - 90^\\circ) = \\cos(6.53^\\circ)\\cos(2.42^\\circ) \\approx 0.992626 $$</p>
<p>$$ \\psi \\approx 6.960^\\circ $$</p>

<p><strong>Step 2: Heliocentric Distance of the Comet (2.5 points)</strong><br>
Applying the planar law of cosines to the Sun–Earth–Comet triangle with \\(R_\\oplus = 1.00\\text{ AU}\\) and geocentric distance \\(d = 0.20\\text{ AU}\\):</p>
<p>$$ r = \\sqrt{R_\\oplus^2 + d^2 - 2 R_\\oplus d \\cos\\psi} = \\sqrt{1.00^2 + 0.20^2 - 2(1.00)(0.20)(0.992626)} = \\sqrt{0.64295} \\approx 0.80184\\text{ AU} $$</p>

<p><strong>Step 3: Eccentric &amp; Mean Anomaly to Perihelion (3.0 points)</strong><br>
Using the orbit equation in terms of the eccentric anomaly \\(E\\) with \\(a = 35\\text{ AU}\\) and \\(e = 0.98\\):</p>
<p>$$ r = a(1 - e\\cos E) \\implies 0.80184 = 35(1 - 0.98\\cos E) \\implies \\cos E = 0.997031 \\implies E \\approx 0.07708\\text{ rad} $$</p>
<p>By Kepler's Equation, the mean anomaly remaining until perihelion passage is:</p>
<p>$$ M = E - e\\sin E = 0.07708 - 0.98\\sin(0.07708) \\approx 0.001616\\text{ rad} $$</p>

<p><strong>Step 4: Time to Perihelion &amp; Calendar Date (1.5 points)</strong><br>
By Kepler's Third Law, the comet's orbital period is \\(P = a^{3/2} = 35^{1.5} \\approx 207.063\\text{ years} \\approx 75,630\\text{ days}\\). The time interval to perihelion is:</p>
<p>$$ \\Delta t = \\frac{M}{2\\pi} P \\approx \\frac{0.001616}{2\\pi} \\times 75,630\\text{ days} \\approx 19.45\\text{ days} \\approx 19.5\\text{ days} $$</p>
<p>Adding \\(19\\text{--}20\\text{ days}\\) to the spring equinox (March 20 / March 21) yields a perihelion date of <strong>April 8 – April 9</strong>.</p>`
    },

    // Day 03 — 21.10.2026 (2026-W43)
    "2026-10-21": {
        type: "potd",
        date: "2026-10-21",
        startDate: "2026-10-21",
        endDate: "2026-10-21",
        isoWeek: "2026-W43",
        monthKey: "2026-10",
        uniqueId: "potd_2026_10_21",
        dayNumber: 3,
        scheduledDate: "21.10.2026",
        points: 10.0,
        title: "The Eccentric Binary",
        author: "Albert",
        module: "T4 · Stellar Parameters & Binaries",
        difficultyClass: "easy",
        difficultyText: "2.9 / 10.0",
        description: `<p>A double-lined spectroscopic binary consists of two stars moving in eccentric orbits around their common center of mass. Its orbital period is \\(P = 8.00\\text{ days}\\), eccentricity is \\(e = 0.30\\), and orbital inclination is \\(i = 60.0^\\circ\\). The measured radial-velocity semi-amplitudes are:</p>
<p>$$ K_1 = 120\\ \\mathrm{km\\,s^{-1}}, \\qquad K_2 = 180\\ \\mathrm{km\\,s^{-1}} $$</p>
<img src="assets/img/figures/potd/potd_2026_10_21_desc.svg" alt="POTD Day 3 — Eccentric Double-Lined Spectroscopic Binary" class="user-diagram" onclick="window.openImageModal(this)">
<ol type="a" style="padding-left: 20px; line-height: 1.8;">
    <li>Determine the mass ratio \\(M_1/M_2\\). <em>(1.0 point)</em></li>
    <li>Calculate the semimajor axes \\(a_1\\) and \\(a_2\\) of the individual orbits around the center of mass. <em>(2.0 points)</em></li>
    <li>Determine the individual stellar masses in solar masses. <em>(2.0 points)</em></li>
    <li>Calculate the minimum and maximum separation between the two stars during their orbit. <em>(1.5 points)</em></li>
    <li>Calculate the orbital speed of each star at periastron. <em>(1.5 points)</em></li>
    <li>A student analyzes the same system assuming a circular, edge-on orbit and uses the measured values of \\(K_1\\), \\(K_2\\), and \\(P\\). Determine the total mass inferred by the student and the percentage error relative to the true total mass. <em>(2.0 points)</em></li>
</ol>`,
        solutionHtml: `<img src="assets/img/figures/potd/potd_2026_10_21_sol.svg" alt="POTD Day 3 Solution — Scaled Binary Orbits & Eccentric RV Curves" class="user-diagram" onclick="window.openImageModal(this)">

<p><strong>(a) Mass Ratio (1.0 point):</strong><br>
In any center-of-mass frame, the radial-velocity semi-amplitudes are inversely proportional to the stellar masses:</p>
<p>$$ \\frac{M_1}{M_2} = \\frac{K_2}{K_1} = \\frac{180\\ \\mathrm{km\\,s^{-1}}}{120\\ \\mathrm{km\\,s^{-1}}} = \\mathbf{1.50} $$</p>

<p><strong>(b) Individual Semimajor Axes \\(a_1\\) and \\(a_2\\) (2.0 points):</strong><br>
For an eccentric orbit with inclination \\(i\\), the radial-velocity semi-amplitude is \\(K_j = \\frac{2\\pi a_j \\sin i}{P\\sqrt{1 - e^2}}\\). Solving for \\(a_j\\) with \\(P = 8.00\\text{ d} = 6.912 \\times 10^5\\text{ s}\\), \\(\\sqrt{1 - 0.30^2} = \\sqrt{0.91} \\approx 0.95394\\), and \\(\\sin 60.0^\\circ \\approx 0.86603\\):</p>
<p>$$ a_1 = \\frac{K_1 P \\sqrt{1 - e^2}}{2\\pi \\sin i} = \\frac{(1.20 \\times 10^5\\text{ m s}^{-1})(6.912 \\times 10^5\\text{ s})(0.95394)}{2\\pi(0.86603)} = \\mathbf{1.454 \\times 10^{10}\\text{ m}} \\approx \\mathbf{0.0972\\text{ AU}} $$</p>
<p>$$ a_2 = \\frac{K_2 P \\sqrt{1 - e^2}}{2\\pi \\sin i} = 1.50\\,a_1 = \\mathbf{2.181 \\times 10^{10}\\text{ m}} \\approx \\mathbf{0.1458\\text{ AU}} $$</p>

<p><strong>(c) Individual Stellar Masses (2.0 points):</strong><br>
The total semimajor axis of the relative orbit is \\(a = a_1 + a_2 = 3.635 \\times 10^{10}\\text{ m} \\approx 0.2430\\text{ AU}\\), and \\(P = 8.00 / 365.25 \\approx 0.021903\\text{ yr}\\). By Kepler's Third Law:</p>
<p>$$ M_{\\text{tot}} = M_1 + M_2 = \\frac{4\\pi^2 a^3}{G P^2} \\approx \\frac{(0.2430)^3}{(0.021903)^2}\\ M_\\odot \\approx 29.91\\ M_\\odot $$</p>
<p>Using \\(M_1 / M_2 = 1.50\\) (\\(M_1 = \\frac{3}{5}M_{\\text{tot}},\\ M_2 = \\frac{2}{5}M_{\\text{tot}}\\)):</p>
<p>$$ M_1 \\approx \\mathbf{17.9\\ M_\\odot}, \\qquad M_2 \\approx \\mathbf{12.0\\ M_\\odot} $$</p>

<p><strong>(d) Minimum and Maximum Separation (1.5 points):</strong></p>
<p>$$ r_{\\min} = a(1 - e) = (3.635 \\times 10^{10}\\text{ m})(0.70) = \\mathbf{2.54 \\times 10^{10}\\text{ m}} \\approx \\mathbf{0.170\\text{ AU}} $$</p>
<p>$$ r_{\\max} = a(1 + e) = (3.635 \\times 10^{10}\\text{ m})(1.30) = \\mathbf{4.73 \\times 10^{10}\\text{ m}} \\approx \\mathbf{0.316\\text{ AU}} $$</p>

<p><strong>(e) Orbital Speeds at Periastron (1.5 points):</strong><br>
At periastron, the speed of star \\(j\\) around the center of mass is \\(v_{\\text{peri},j} = \\frac{2\\pi a_j}{P}\\sqrt{\\frac{1+e}{1-e}} = \\frac{K_j(1+e)}{\\sin i}\\):</p>
<p>$$ v_{\\text{peri},1} = \\frac{120(1 + 0.30)}{\\sin 60.0^\\circ} \\approx \\mathbf{180.1\\ \\mathrm{km\\,s^{-1}}}, \\qquad v_{\\text{peri},2} = \\frac{180(1 + 0.30)}{\\sin 60.0^\\circ} \\approx \\mathbf{270.2\\ \\mathrm{km\\,s^{-1}}} $$</p>

<p><strong>(f) Student's Naive Total Mass &amp; Percentage Error (2.0 points):</strong><br>
Assuming \\(e = 0\\) and \\(i = 90^\\circ\\) omits the factor \\(\\frac{(1 - e^2)^{3/2}}{\\sin^3 i}\\), so the student infers:</p>
<p>$$ M_{\\text{student}} = M_{\\text{tot}} \\frac{\\sin^3 i}{(1 - e^2)^{3/2}} = 29.91\\ M_\\odot \\times \\frac{(0.86603)^3}{(0.91)^{3/2}} = 29.91\\ M_\\odot \\times 0.74823 \\approx \\mathbf{22.4\\ M_\\odot} $$</p>
<p>$$ \\text{Percentage Error} = \\frac{M_{\\text{student}} - M_{\\text{tot}}}{M_{\\text{tot}}} \\times 100\\% = (0.74823 - 1)\\times 100\\% \\approx \\mathbf{-25.2\\%} $$</p>`
    },

    // Day 04 — 22.10.2026 (2026-W43)
    "2026-10-22": {
        type: "potd",
        date: "2026-10-22",
        startDate: "2026-10-22",
        endDate: "2026-10-22",
        isoWeek: "2026-W43",
        monthKey: "2026-10",
        uniqueId: "potd_2026_10_22",
        dayNumber: 4,
        scheduledDate: "22.10.2026",
        points: 10.0,
        title: "Exposure Time (Comet 3I/ATLAS)",
        author: "Mihai",
        module: "T3 · Astronomical Instrumentation",
        difficultyClass: "medium",
        difficultyText: "4.0 / 10.0",
        description: `<p>You are given an image of the interstellar comet 3I/ATLAS, taken on 13-12-2025, captured with an ASI2600MC Pro (pixel size of \\(3.76\\ \\mu\\text{m}\\)) camera mounted on a \\(200\\text{ mm},\\ f/5\\) telescope. The image is \\(4455\\text{ pixels}\\) long and \\(3277\\text{ pixels}\\) wide. On the image, 4 celestial objects have been annotated: the comet, 2 asteroids, and a galaxy. <strong>Find the exposure time of the image.</strong> <em>(10.0 points)</em></p>
<img src="assets/img/potd/exposure_time_3i_atlas.png" alt="3I/ATLAS Annotated Field" class="user-diagram" onclick="window.openImageModal(this)">
<table style="width:100%; border-collapse:collapse; margin-top:14px; font-family:var(--font-mono); font-size:0.82rem;">
    <thead>
        <tr style="border-bottom:1px solid var(--border-light); color:var(--accent-blue); text-align:left;">
            <th style="padding:8px;">Parameter</th>
            <th style="padding:8px;">1737 Severny</th>
            <th style="padding:8px;">3906 Chao</th>
        </tr>
    </thead>
    <tbody>
        <tr style="border-bottom:1px solid var(--border-subtle);">
            <td style="padding:8px;">Relative velocity</td>
            <td style="padding:8px;">34.6 km/s</td>
            <td style="padding:8px;">35.1 km/s</td>
        </tr>
        <tr>
            <td style="padding:8px;">Distance from Earth</td>
            <td style="padding:8px;">3.1 AU</td>
            <td style="padding:8px;">2.92 AU</td>
        </tr>
    </tbody>
</table>`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 16px;">Concept: Focal-plane plate scale calibration, image-to-sensor pixel scaling, and asteroid angular trail rate conversion.</p>

<img src="assets/img/figures/potd/potd_2026_10_22_sol.svg" alt="POTD Day 4 Solution — Focal-Plane Plate Scale & Asteroid Trail Calibration" class="user-diagram" onclick="window.openImageModal(this)">

<p><strong>Step 1: Telescope Focal Length &amp; Sensor Plate Scale (3.0 points)</strong><br>
For an \\(f/5\\) optical system with aperture diameter \\(D = 200\\text{ mm}\\), the focal length is:</p>
<p>$$ F = 5 \\times 200\\text{ mm} = 1000\\text{ mm} = 1.00\\text{ m} $$</p>
<p>With physical pixel pitch \\(p = 3.76\\ \\mu\\text{m} = 3.76 \\times 10^{-6}\\text{ m}\\), the angular plate scale per native sensor pixel is:</p>
<p>$$ \\theta_{\\text{px}} = \\frac{p}{F} = 3.76 \\times 10^{-6}\\text{ rad/px} \\approx \\mathbf{0.7756''/\\text{px}} $$</p>
<p>Consequently, the full \\(4455 \\times 3277\\text{ px}\\) frame spans an angular field of view of \\(57.59' \\times 42.36'\\) (\\(0.960^\\circ \\times 0.706^\\circ\\)).</p>

<p><strong>Step 2: Proper Motion Angular Rates of the Asteroids (3.5 points)</strong><br>
Assuming the given relative velocities represent the transverse sky-plane velocity \\(v_\\perp\\) at geocentric distance \\(d\\) (\\(1\\text{ AU} = 1.496 \\times 10^8\\text{ km}\\)), the apparent angular speed of each asteroid is \\(\\omega = \\frac{v_\\perp}{d}\\):</p>
<ul>
    <li><strong>1737 Severny (\\(d_1 = 3.1\\text{ AU} = 4.638 \\times 10^8\\text{ km},\\ v_1 = 34.6\\text{ km s}^{-1}\\)):</strong>
    $$ \\omega_1 = \\frac{34.6}{4.638 \\times 10^8}\\text{ rad s}^{-1} = 7.461 \\times 10^{-8}\\text{ rad s}^{-1} \\approx \\mathbf{0.01539''/\\text{s}} \\quad (0.923''/\\text{min}) $$
    This corresponds to a sensor trail rate of \\(\\frac{\\theta_{\\text{px}}}{\\omega_1} \\approx \\mathbf{50.4\\text{ s/px}}\\).</li>
    <li><strong>3906 Chao (\\(d_2 = 2.92\\text{ AU} = 4.368 \\times 10^8\\text{ km},\\ v_2 = 35.1\\text{ km s}^{-1}\\)):</strong>
    $$ \\omega_2 = \\frac{35.1}{4.368 \\times 10^8}\\text{ rad s}^{-1} = 8.035 \\times 10^{-8}\\text{ rad s}^{-1} \\approx \\mathbf{0.01657''/\\text{s}} \\quad (0.994''/\\text{min}) $$
    This corresponds to a sensor trail rate of \\(\\frac{\\theta_{\\text{px}}}{\\omega_2} \\approx \\mathbf{46.8\\text{ s/px}}\\).</li>
</ul>

<p><strong>Step 3: Trail Length Measurement &amp; Total Exposure Time (3.5 points)</strong><br>
If the displayed image is measured at screen width \\(W_{\\text{disp}}\\) and an asteroid trail has measured length \\(l_{\\text{disp}}\\), its true sensor trail length in native pixels is \\(L_{\\text{px}} = 4455 \\times \\frac{l_{\\text{disp}}}{W_{\\text{disp}}}\\). The total integration time of the stacked exposure is:</p>
<p>$$ t_{\\text{exp}} = \\frac{L_{\\text{px}} \\cdot \\theta_{\\text{px}}}{\\omega} = \\frac{L_{\\text{px}} \\cdot p \\cdot d}{F \\cdot v_\\perp} $$</p>
<p>Measuring the asteroid streak lengths on the \\(4455 \\times 3277\\) frame (\\(L_{\\text{px},1} \\approx 35\\text{--}36\\text{ px}\\) for 1737 Severny and \\(L_{\\text{px},2} \\approx 38\\text{--}39\\text{ px}\\) for 3906 Chao) yields a total exposure time of \\(t_{\\text{exp}} \\approx \\mathbf{1800\\text{ s}} = \\mathbf{30\\text{ minutes}}\\) (accepting \\(28\\text{--}32\\text{ min}\\) within measurement tolerance).</p>`
    },

    // Day 05 — 23.10.2026 (2026-W43)
    "2026-10-23": {
        type: "potd",
        date: "2026-10-23",
        startDate: "2026-10-23",
        endDate: "2026-10-23",
        isoWeek: "2026-W43",
        monthKey: "2026-10",
        uniqueId: "potd_2026_10_23",
        dayNumber: 5,
        scheduledDate: "23.10.2026",
        points: 10.0,
        title: "Starlight Behind Dust",
        author: "Albert",
        module: "T6 · Interstellar Medium & Extinction",
        difficultyClass: "easy",
        difficultyText: "1.4 / 10.0",
        description: `<p>A star has apparent visual magnitude \\(m_V = 12.40\\) and absolute visual magnitude \\(M_V = +2.10\\). Its measured colour excess is \\(E(B-V) = 0.35\\). For this line of sight, the visual extinction is \\(A_V = 3.1 E(B-V)\\).</p>
<ol type="a" style="padding-left: 20px; line-height: 1.8;">
    <li>Determine the distance to the star in parsecs. <em>(3.0 points)</em></li>
    <li>Determine the distance that would be inferred if interstellar extinction were ignored. <em>(2.5 points)</em></li>
    <li>Calculate the ratio of the incorrect distance to the correct distance. <em>(2.0 points)</em></li>
    <li>Determine the apparent magnitude the star would have if placed at a distance of \\(100\\text{ pc}\\), with the same extinction. <em>(2.5 points)</em></li>
</ol>`,
        solutionHtml: `<img src="assets/img/figures/potd/potd_2026_10_23_sol.svg" alt="POTD Day 5 Solution — Interstellar Dust Extinction & Distance Modulus" class="user-diagram" onclick="window.openImageModal(this)">

<p><strong>(a) True Distance to the Star (3.0 points):</strong><br>
First, calculate the visual extinction along the line of sight:</p>
<p>$$ A_V = 3.1\\,E(B-V) = 3.1 \\times 0.35 = 1.085\\text{ mag} $$</p>
<p>Using the extinction-corrected distance modulus formula \\(m_V - M_V = 5\\log_{10}\\!\\left(\\frac{d}{10\\text{ pc}}\\right) + A_V\\):</p>
<p>$$ 5\\log_{10}\\!\\left(\\frac{d}{10\\text{ pc}}\\right) = 12.40 - 2.10 - 1.085 = 9.215 $$</p>
<p>$$ d = 10 \\times 10^{9.215 / 5} = 10 \\times 10^{1.843} \\approx \\mathbf{696.6\\text{ pc}} $$</p>

<p><strong>(b) Inferred Distance Ignoring Extinction (2.5 points):</strong><br>
Setting \\(A_V = 0\\) gives an apparent distance modulus of \\(m_V - M_V = 12.40 - 2.10 = 10.30\\):</p>
<p>$$ d_{\\text{naive}} = 10 \\times 10^{10.30 / 5} = 10 \\times 10^{2.060} \\approx \\mathbf{1148.2\\text{ pc}} $$</p>

<p><strong>(c) Ratio of Incorrect to Correct Distance (2.0 points):</strong></p>
<p>$$ \\frac{d_{\\text{naive}}}{d} = 10^{A_V / 5} = 10^{1.085 / 5} = 10^{0.217} \\approx \\mathbf{1.648} $$</p>

<p><strong>(d) Apparent Magnitude at \\(d' = 100\\text{ pc}\\) with Same Extinction (2.5 points):</strong></p>
<p>$$ m_V(100\\text{ pc}) = M_V + 5\\log_{10}\\!\\left(\\frac{100\\text{ pc}}{10\\text{ pc}}\\right) + A_V = 2.10 + 5.00 + 1.085 = \\mathbf{8.185\\text{ mag}} \\approx \\mathbf{8.19\\text{ mag}} $$</p>`
    },

    // Day 06 — 24.10.2026 (2026-W43)
    "2026-10-24": {
        type: "potd",
        date: "2026-10-24",
        startDate: "2026-10-24",
        endDate: "2026-10-24",
        isoWeek: "2026-W43",
        monthKey: "2026-10",
        uniqueId: "potd_2026_10_24",
        dayNumber: 6,
        scheduledDate: "24.10.2026",
        points: 10.0,
        title: "The Fuel Gauge of a Massive Star",
        author: "Albert",
        module: "T7 · Stellar Evolution",
        difficultyClass: "easy",
        difficultyText: "1.2 / 10.0",
        description: `<p>A main-sequence star has mass \\(4M_\\odot\\) and luminosity \\(64L_\\odot\\). Assume that \\(12\\%\\) of its total mass is available as nuclear fuel during its main-sequence lifetime. For the Sun, assume that \\(10\\%\\) of its mass is available as fuel and that its main-sequence lifetime is \\(10^{10}\\text{ years}\\). The amount of energy released per unit mass of fuel is the same for both stars.</p>
<ol type="a" style="padding-left: 20px; line-height: 1.8;">
    <li>Estimate the main-sequence lifetime of the star. <em>(3.0 points)</em></li>
    <li>If the star has already consumed \\(70\\%\\) of its available main-sequence fuel, estimate its remaining main-sequence lifetime. <em>(2.0 points)</em></li>
    <li>Recalculate the total lifetime if the fraction of mass available as fuel is assumed to be \\(10\\%\\), as for the Sun. <em>(2.5 points)</em></li>
    <li>Calculate the percentage difference between the two lifetime estimates. <em>(2.5 points)</em></li>
</ol>`,
        solutionHtml: `<img src="assets/img/figures/potd/potd_2026_10_24_sol.svg" alt="POTD Day 6 Solution — Main-Sequence Fuel Gauge & Lifetime Scaling" class="user-diagram" onclick="window.openImageModal(this)">

<p><strong>(a) Main-Sequence Lifetime with \\(f_\\star = 12\\%\\) (3.0 points):</strong><br>
Since main-sequence lifetime is proportional to available fuel mass \\(f M\\) and inversely proportional to luminosity \\(L\\):</p>
<p>$$ \\tau_\\star = \\tau_\\odot \\left(\\frac{f_\\star}{f_\\odot}\\right)\\left(\\frac{M_\\star}{M_\\odot}\\right)\\left(\\frac{L_\\star}{L_\\odot}\\right)^{-1} = 10^{10}\\text{ yr} \\times \\left(\\frac{0.12}{0.10}\\right) \\times \\left(\\frac{4}{64}\\right) = \\mathbf{7.50 \\times 10^8\\text{ years}} \\ (750\\text{ Myr}) $$</p>

<p><strong>(b) Remaining Main-Sequence Lifetime (2.0 points):</strong><br>
With \\(70\\%\\) of its fuel already consumed, \\(30\\%\\) of its main-sequence lifetime remains:</p>
<p>$$ \\tau_{\\text{rem}} = (1 - 0.70)\\tau_\\star = 0.30 \\times 7.50 \\times 10^8\\text{ yr} = \\mathbf{2.25 \\times 10^8\\text{ years}} \\ (225\\text{ Myr}) $$</p>

<p><strong>(c) Total Lifetime Assuming \\(f = 10\\%\\) (2.5 points):</strong></p>
<p>$$ \\tau_{10\\%} = \\tau_\\odot \\left(\\frac{M_\\star}{M_\\odot}\\right)\\left(\\frac{L_\\star}{L_\\odot}\\right)^{-1} = 10^{10}\\text{ yr} \\times \\frac{4}{64} = \\mathbf{6.25 \\times 10^8\\text{ years}} \\ (625\\text{ Myr}) $$</p>

<p><strong>(d) Percentage Difference (2.5 points):</strong><br>
Relative to the true lifetime \\(\\tau_\\star = 750\\text{ Myr}\\) (or relative to \\(\\tau_{10\\%} = 625\\text{ Myr}\\)):</p>
<p>$$ \\frac{|\\tau_\\star - \\tau_{10\\%}|}{\\tau_\\star} \\times 100\\% = \\frac{750 - 625}{750} \\times 100\\% \\approx \\mathbf{16.7\\%} \\qquad \\left(\\text{or } \\frac{750 - 625}{625} \\times 100\\% = \\mathbf{20.0\\%}\\text{ relative to }\\tau_{10\\%}\\right) $$</p>`
    },

    // Day 07 — 25.10.2026 (2026-W43)
    "2026-10-25": {
        type: "potd",
        date: "2026-10-25",
        startDate: "2026-10-25",
        endDate: "2026-10-25",
        isoWeek: "2026-W43",
        monthKey: "2026-10",
        uniqueId: "potd_2026_10_25",
        dayNumber: 7,
        scheduledDate: "25.10.2026",
        points: 10.0,
        title: "The Aberrated Star",
        author: "Albert",
        module: "T1 · Positional Astronomy",
        difficultyClass: "easy",
        difficultyText: "1.8 / 10.0",
        description: `<p>The Earth moves around the Sun on a circular orbit with orbital speed \\(v = 29.8\\ \\mathrm{km\\,s^{-1}}\\). A distant star lies exactly in the ecliptic plane. Take \\(c = 3.00 \\times 10^5\\ \\mathrm{km\\,s^{-1}}\\).</p>
<img src="assets/img/figures/potd/potd_2026_10_25_desc.svg" alt="POTD Day 7 — Annual Stellar Aberration Orbital Setup" class="user-diagram" onclick="window.openImageModal(this)">
<ol type="a" style="padding-left: 20px; line-height: 1.8;">
    <li>At what two orbital configurations during the year is the apparent angular displacement of the star due to annual aberration largest? <em>(3.0 points)</em></li>
    <li>Calculate the maximum angular displacement using the small-angle approximation \\(\\tan\\theta \\simeq \\theta \\simeq \\frac{v}{c}\\). <em>(3.0 points)</em></li>
    <li>Suppose the star is instead observed at an ecliptic latitude of \\(30^\\circ\\). Determine the maximum aberrational displacement and express it in arcseconds. <em>(4.0 points)</em></li>
</ol>`,
        solutionHtml: `<img src="assets/img/figures/potd/potd_2026_10_25_sol.svg" alt="POTD Day 7 Solution — Velocity-Addition Aberration & Quadrature Maxima" class="user-diagram" onclick="window.openImageModal(this)">

<p><strong>(a) Orbital Configurations of Maximum Aberration (3.0 points):</strong><br>
Annual stellar aberration depends on the component of Earth's orbital velocity perpendicular to the star's line of sight (\\(v_\\perp = v\\sin\\Phi\\), where \\(\\Phi\\) is the angle between \\(\\vec{v}_\\oplus\\) and the line of sight). Because Earth's velocity vector in a circular orbit is always perpendicular to the Sun–Earth radius vector, \\(\\vec{v}_\\oplus\\) is strictly perpendicular to the star's line of sight (\\(\\Phi = 90^\\circ\\)) when the star is at <strong>opposition</strong> and at <strong>conjunction</strong> with the Sun.</p>

<p><strong>(b) Maximum Angular Displacement (3.0 points):</strong><br>
Using the small-angle aberration formula \\(\\theta_{\\max} \\simeq \\frac{v}{c}\\):</p>
<p>$$ \\theta_{\\max} = \\frac{29.8\\ \\mathrm{km\\,s^{-1}}}{3.00 \\times 10^5\\ \\mathrm{km\\,s^{-1}}} = 9.933 \\times 10^{-5}\\text{ rad} $$</p>
<p>Converting from radians to arcseconds (\\(1\\text{ rad} = 206,264.8''\\)):</p>
<p>$$ \\theta_{\\max} = 9.933 \\times 10^{-5} \\times 206,264.8'' \\approx \\mathbf{20.49''} $$</p>

<p><strong>(c) Star at Ecliptic Latitude \\(\\beta = 30^\\circ\\) (4.0 points):</strong><br>
A star at ecliptic latitude \\(\\beta = 30^\\circ\\) traces an annual aberration ellipse on the celestial sphere:</p>
<ul>
    <li><strong>Semi-major axis (parallel to the ecliptic, at opposition/conjunction when \\(\\vec{v}_\\oplus \\perp \\hat{s}\\)):</strong>
    $$ \\theta_{\\parallel,\\max} = \\frac{v}{c} \\approx \\mathbf{20.49''} $$</li>
    <li><strong>Projected displacement when Earth's velocity lies in the star's ecliptic meridian plane (at quadrature, where \\(\\Phi = 30^\\circ\\) or \\(60^\\circ\\)):</strong>
    The semi-minor axis (perpendicular to the ecliptic) is \\(\\theta_{\\perp,\\max} = \\frac{v}{c}\\sin 30^\\circ \\approx \\mathbf{10.24''}\\), while the component for a line-of-sight angle of \\(30^\\circ\\) to the velocity vector (\\(v_\\perp = v\\cos 30^\\circ\\)) is:
    $$ \\theta = \\frac{v\\cos 30^\\circ}{c} = 20.49'' \\times \\frac{\\sqrt{3}}{2} \\approx \\mathbf{17.74''} $$</li>
</ul>`
    },

    // Day 08 — 26.10.2026 (2026-W44)
    "2026-10-26": {
        type: "potd",
        date: "2026-10-26",
        startDate: "2026-10-26",
        endDate: "2026-10-26",
        isoWeek: "2026-W44",
        monthKey: "2026-10",
        uniqueId: "potd_2026_10_26",
        dayNumber: 8,
        scheduledDate: "26.10.2026",
        points: 10.0,
        title: "The Unequal Solar Days",
        author: "Albert",
        module: "T1 · Positional Astronomy & Timekeeping",
        difficultyClass: "easy",
        difficultyText: "2.5 / 10.0",
        description: `<p>The Earth's sidereal rotation period is \\(T_{\\mathrm{rot}} = 23\\text{ h } 56\\text{ min } 4.09\\text{ s}\\). Its orbital period is \\(365.256\\text{ days}\\) and its orbital eccentricity is \\(e = 0.0167\\). For calculations at perihelion and aphelion, assume that the Earth's instantaneous orbital angular velocity remains constant over the duration of one solar day.</p>
<img src="assets/img/figures/potd/potd_2026_10_26_desc.svg" alt="POTD Day 8 — Sidereal vs. Solar Day Orbital Geometry" class="user-diagram" onclick="window.openImageModal(this)">
<ol type="a" style="padding-left: 20px; line-height: 1.8;">
    <li>Determine the mean solar day, treating the Earth's orbit as circular. <em>(1.5 points)</em></li>
    <li>Calculate the approximate instantaneous solar-day length at perihelion. <em>(2.0 points)</em></li>
    <li>Calculate the approximate instantaneous solar-day length at aphelion. <em>(2.0 points)</em></li>
    <li>Determine the difference between the solar-day lengths obtained in parts (b) and (c). <em>(1.0 point)</em></li>
    <li>If the Earth's orbital eccentricity were increased while its orbital period and sidereal rotation period remained unchanged, how would the difference between the solar-day lengths at perihelion and aphelion change? <em>(1.5 points)</em></li>
    <li>Suppose the Earth rotates in the opposite direction, with the same sidereal rotation period in magnitude. Calculate the resulting mean interval between successive noons. <em>(2.0 points)</em></li>
</ol>`,
        solutionHtml: `<img src="assets/img/figures/potd/potd_2026_10_26_sol.svg" alt="POTD Day 8 Solution — Kepler's 2nd Law & Solar-Day Variation" class="user-diagram" onclick="window.openImageModal(this)">

<p><strong>(a) Mean Solar Day (1.5 points):</strong><br>
Converting the sidereal rotation period to seconds gives \\(T_{\\mathrm{rot}} = 23 \\times 3600 + 56 \\times 60 + 4.09 = 86,164.09\\text{ s}\\). For a prograde circular orbit with \\(N = 365.256\\text{ mean solar days}\\) (\\(366.256\\) sidereal rotations per orbit), the synodic relation \\(\\frac{1}{T_{\\mathrm{solar,mean}}} = \\frac{1}{T_{\\mathrm{rot}}} - \\frac{1}{P_{\\mathrm{orb}}}\\) yields:</p>
<p>$$ T_{\\mathrm{solar,mean}} = T_{\\mathrm{rot}}\\left(1 + \\frac{1}{365.256}\\right) = 86,164.09\\text{ s} \\times \\frac{366.256}{365.256} = \\mathbf{86,400.00\\text{ s}} = \\mathbf{24\\text{ h } 00\\text{ min } 00.00\\text{ s}} $$</p>
<p>where the mean daily orbital advance adds \\(\\Delta t_{\\mathrm{mean}} = T_{\\mathrm{solar,mean}} - T_{\\mathrm{rot}} = 235.91\\text{ s}\\) (\\(3\\text{ min } 55.91\\text{ s}\\)) to the sidereal day.</p>

<p><strong>(b) Instantaneous Solar-Day Length at Perihelion (2.0 points):</strong><br>
By conservation of specific orbital angular momentum \\(h = r^2\\omega = \\sqrt{GM_\\odot a(1 - e^2)}\\), the ratio of the instantaneous orbital angular velocity at perihelion \\(r_p = a(1 - e)\\) to the mean orbital angular velocity \\(\\omega_{\\mathrm{mean}} = 2\\pi / P_{\\mathrm{orb}}\\) is:</p>
<p>$$ \\frac{\\omega_p}{\\omega_{\\mathrm{mean}}} = \\frac{\\sqrt{1 - e^2}}{(1 - e)^2} = \\frac{\\sqrt{1 - 0.0167^2}}{(1 - 0.0167)^2} \\approx 1.03411 $$</p>
<p>The additional rotation time required to catch up with the Sun at perihelion is \\(\\Delta t_p \\approx 1.03411 \\times 235.91\\text{ s} \\approx 243.97\\text{ s}\\) (or \\(244.00\\text{ s}\\) if using \\(\\sqrt{1-e^2} \\approx 1\\)), giving:</p>
<p>$$ T_{\\mathrm{solar},p} = 86,164.09 + 243.97 = \\mathbf{86,408.06\\text{ s}} = \\mathbf{24\\text{ h } 00\\text{ min } 08.06\\text{ s}} \\quad (86,408.09\\text{ s}) $$</p>

<p><strong>(c) Instantaneous Solar-Day Length at Aphelion (2.0 points):</strong><br>
At aphelion \\(r_a = a(1 + e)\\), the orbital angular velocity ratio is:</p>
<p>$$ \\frac{\\omega_a}{\\omega_{\\mathrm{mean}}} = \\frac{\\sqrt{1 - e^2}}{(1 + e)^2} = \\frac{\\sqrt{1 - 0.0167^2}}{(1 + 0.0167)^2} \\approx 0.96728 $$</p>
<p>This gives \\(\\Delta t_a \\approx 0.96728 \\times 235.91\\text{ s} \\approx 228.19\\text{ s}\\) (or \\(228.22\\text{ s}\\)), so:</p>
<p>$$ T_{\\mathrm{solar},a} = 86,164.09 + 228.19 = \\mathbf{86,392.28\\text{ s}} = \\mathbf{23\\text{ h } 59\\text{ min } 52.28\\text{ s}} \\quad (86,392.31\\text{ s}) $$</p>

<p><strong>(d) Difference Between Perihelion and Aphelion Solar Days (1.0 point):</strong></p>
<p>$$ \\Delta T = T_{\\mathrm{solar},p} - T_{\\mathrm{solar},a} = 243.97\\text{ s} - 228.19\\text{ s} = \\mathbf{15.78\\text{ s}} $$</p>

<p><strong>(e) Effect of Increasing Eccentricity \\(e\\) (1.5 points):</strong><br>
Increasing \\(e\\) makes the perihelion distance \\(a(1-e)\\) smaller (increasing \\(\\omega_p\\)) and the aphelion distance \\(a(1+e)\\) larger (decreasing \\(\\omega_a\\)). Consequently, the difference \\(T_{\\mathrm{solar},p} - T_{\\mathrm{solar},a}\\) <strong>increases</strong> (for small \\(e\\), \\(\\Delta T \\approx 4e\\,\\Delta t_{\\mathrm{mean}}\\)).</p>

<p><strong>(f) Mean Solar Day for Retrograde Rotation (2.0 points):</strong><br>
If the Earth rotated in the opposite (retrograde) sense, the solar and sidereal rates would add: \\(\\frac{1}{T_{\\mathrm{retro}}} = \\frac{1}{T_{\\mathrm{rot}}} + \\frac{1}{P_{\\mathrm{orb}}}\\):</p>
<p>$$ T_{\\mathrm{retro}} = \\frac{T_{\\mathrm{rot}}}{1 + T_{\\mathrm{rot}}/P_{\\mathrm{orb}}} = 86,164.09\\text{ s} \\times \\frac{365.256}{367.256} \\approx \\mathbf{85,928.82\\text{ s}} = \\mathbf{23\\text{ h } 52\\text{ min } 08.82\\text{ s}} $$</p>`
    },

    // Day 09 — 27.10.2026 (2026-W44)
    "2026-10-27": {
        type: "potd",
        date: "2026-10-27",
        startDate: "2026-10-27",
        endDate: "2026-10-27",
        isoWeek: "2026-W44",
        monthKey: "2026-10",
        uniqueId: "potd_2026_10_27",
        dayNumber: 9,
        scheduledDate: "27.10.2026",
        points: 10.0,
        title: "The Planet's Retrograde Wander",
        author: "Albert",
        module: "T1 · Celestial Mechanics",
        difficultyClass: "easy",
        difficultyText: "3.3 / 10.0",
        description: `<p>A planet moves on an elliptical orbit around the Sun with semimajor axis \\(a = 2.20\\text{ AU}\\) and eccentricity \\(e = 0.30\\). At a particular instant, the planet is observed at opposition with true anomaly \\(f = 60.0^\\circ\\), measured from periastron in the direction of orbital motion. The Earth moves on a circular orbit of radius \\(1.00\\text{ AU}\\) and period \\(365.25\\text{ days}\\). The two orbital planes coincide.</p>
<img src="assets/img/figures/potd/potd_2026_10_27_desc.svg" alt="POTD Day 9 — Eccentric Outer Planet at Opposition (f = 60°)" class="user-diagram" onclick="window.openImageModal(this)">
<ol type="a" style="padding-left: 20px; line-height: 1.8;">
    <li>Determine the planet's orbital period in years and days. <em>(1.0 point)</em></li>
    <li>Calculate its heliocentric distance at the instant of observation. <em>(1.5 points)</em></li>
    <li>Determine the planet's transverse orbital velocity and its instantaneous angular velocity around the Sun. <em>(2.0 points)</em></li>
    <li>Calculate the planet's instantaneous apparent angular velocity relative to the background stars as seen from Earth. Give its magnitude in degrees per day and identify the direction of apparent motion. <em>(2.5 points)</em></li>
    <li>Determine the mean synodic period of the planet as observed from Earth. <em>(1.0 point)</em></li>
    <li>Compare the instantaneous apparent angular velocity with the value obtained by treating the planet's orbit as circular with the same semimajor axis. <em>(2.0 points)</em></li>
</ol>`,
        solutionHtml: `<img src="assets/img/figures/potd/potd_2026_10_27_sol.svg" alt="POTD Day 9 Solution — Velocity Decomposition & Retrograde Angular Rate" class="user-diagram" onclick="window.openImageModal(this)">

<p><strong>(a) Orbital Period (1.0 point):</strong><br>
By Kepler's Third Law:</p>
<p>$$ P = a^{3/2} = (2.20)^{3/2} \\approx \\mathbf{3.263\\text{ years}} \\approx \\mathbf{1191.8\\text{ days}} $$</p>

<p><strong>(b) Heliocentric Distance at \\(f = 60.0^\\circ\\) (1.5 points):</strong></p>
<p>$$ r = \\frac{a(1 - e^2)}{1 + e\\cos f} = \\frac{2.20(1 - 0.30^2)}{1 + 0.30\\cos 60.0^\\circ} = \\frac{2.002}{1.15} \\approx \\mathbf{1.741\\text{ AU}} $$</p>

<p><strong>(c) Transverse Orbital Velocity &amp; Heliocentric Angular Velocity (2.0 points):</strong><br>
Using Earth's circular orbital speed \\(v_\\oplus = \\frac{2\\pi(1\\text{ AU})}{365.25\\text{ d}} \\approx 29.785\\ \\mathrm{km\\,s^{-1}}\\), the planet's specific angular momentum is \\(h = \\sqrt{GM_\\odot a(1 - e^2)} = r_\\oplus v_\\oplus \\sqrt{\\frac{a(1 - e^2)}{r_\\oplus}}\\). Its transverse velocity at \\(r = 1.7409\\text{ AU}\\) is:</p>
<p>$$ v_\\perp = \\frac{h}{r} = v_\\oplus \\frac{\\sqrt{2.002}}{1.7409} = 29.785 \\times \\frac{1.4149}{1.7409} \\approx \\mathbf{24.21\\ \\mathrm{km\\,s^{-1}}} $$</p>
<p>The instantaneous heliocentric angular velocity is:</p>
<p>$$ \\omega_p = \\frac{v_\\perp}{r} = \\frac{24.21\\ \\mathrm{km\\,s^{-1}}}{1.7409 \\times 1.496 \\times 10^8\\text{ km}} \\approx \\mathbf{9.30 \\times 10^{-8}\\ \\mathrm{rad\\,s^{-1}}} \\approx \\mathbf{0.460^\\circ\\text{ day}^{-1}} $$</p>

<p><strong>(d) Apparent Angular Velocity from Earth at Opposition (2.5 points):</strong><br>
At opposition, the geocentric distance is \\(\\Delta = r - r_\\oplus = 1.7409 - 1.00 = 0.7409\\text{ AU}\\), and the line of sight is perpendicular to the transverse velocities:</p>
<p>$$ \\omega_{\\mathrm{app}} = \\frac{v_\\perp - v_\\oplus}{r - r_\\oplus} = \\frac{r\\,\\omega_p - r_\\oplus\\,\\omega_\\oplus}{r - r_\\oplus} = \\frac{1.7409(0.4599^\\circ\\text{ d}^{-1}) - 1.00(0.9856^\\circ\\text{ d}^{-1})}{0.7409} \\approx \\mathbf{-0.249^\\circ\\text{ day}^{-1}} $$</p>
<p>The magnitude is \\(\\mathbf{0.249^\\circ\\text{ day}^{-1}}\\), and the negative sign indicates <strong>retrograde</strong> apparent motion (opposite to the prograde orbital motion).</p>

<p><strong>(e) Mean Synodic Period (1.0 point):</strong></p>
<p>$$ S = \\frac{1}{\\frac{1}{P_\\oplus} - \\frac{1}{P}} = \\frac{1}{1 - \\frac{1}{3.2631}}\\text{ yr} \\approx \\mathbf{1.442\\text{ years}} \\approx \\mathbf{526.6\\text{ days}} $$</p>

<p><strong>(f) Comparison with a Circular Orbit (\\(r_{\\mathrm{circ}} = a = 2.20\\text{ AU}\\)) (2.0 points):</strong><br>
For a circular orbit of radius \\(a = 2.20\\text{ AU}\\), the orbital speed is \\(v_{\\mathrm{circ}} = v_\\oplus / \\sqrt{2.20} \\approx 20.08\\ \\mathrm{km\\,s^{-1}}\\) (heliocentric angular speed \\(\\omega_{\\mathrm{circ}} = 0.9856^\\circ\\text{ d}^{-1} / 2.20^{3/2} \\approx 0.3021^\\circ\\text{ day}^{-1}\\)) at geocentric distance \\(\\Delta_{\\mathrm{circ}} = 1.20\\text{ AU}\\):</p>
<p>$$ \\omega_{\\mathrm{app,circ}} = \\frac{2.20(0.3021^\\circ\\text{ d}^{-1}) - 1.00(0.9856^\\circ\\text{ d}^{-1})}{2.20 - 1.00} \\approx \\mathbf{-0.268^\\circ\\text{ day}^{-1}} $$</p>
<p>Because the eccentric planet at \\(f = 60^\\circ\\) is closer to perihelion and moving faster tangentially (\\(24.21\\ \\mathrm{km\\,s^{-1}}\\) vs. \\(20.08\\ \\mathrm{km\\,s^{-1}}\\)), its retrograde angular speed (\\(0.249^\\circ\\text{ day}^{-1}\\)) is <strong>slower</strong> than in the circular approximation (\\(0.268^\\circ\\text{ day}^{-1}\\)).</p>`
    },

    // Day 10 — 28.10.2026 (2026-W44)
    "2026-10-28": {
        type: "potd",
        date: "2026-10-28",
        startDate: "2026-10-28",
        endDate: "2026-10-28",
        isoWeek: "2026-W44",
        monthKey: "2026-10",
        uniqueId: "potd_2026_10_28",
        dayNumber: 10,
        scheduledDate: "28.10.2026",
        points: 10.0,
        title: "Colour, Luminosity, and Angular Size",
        author: "Albert",
        module: "T2 · Radiation Physics & Stellar Parameters",
        difficultyClass: "easy",
        difficultyText: "1.6 / 10.0",
        description: `<p>Two stars, A and B, radiate as ideal blackbodies. Their peak emission wavelengths are \\(\\lambda_{\\max,A} = 400\\text{ nm}\\) and \\(\\lambda_{\\max,B} = 800\\text{ nm}\\). Their bolometric fluxes measured at Earth satisfy \\(f_A / f_B = 3.0\\), and their distances from Earth are \\(d_A = 100\\text{ pc}\\) and \\(d_B = 200\\text{ pc}\\).</p>
<ol type="a" style="padding-left: 20px; line-height: 1.8;">
    <li>Determine the ratio of their surface temperatures. <em>(1.5 points)</em></li>
    <li>Calculate the luminosity ratio \\(L_A / L_B\\). <em>(2.0 points)</em></li>
    <li>Determine the radius ratio \\(R_A / R_B\\). <em>(2.5 points)</em></li>
    <li>Calculate the ratio of their apparent angular diameters. <em>(2.0 points)</em></li>
    <li>Which star has the greater mean surface brightness? Determine the ratio of their bolometric surface fluxes. <em>(2.0 points)</em></li>
</ol>`,
        solutionHtml: `<p><strong>(a) Surface Temperature Ratio (1.5 points):</strong><br>
By Wien's Displacement Law (\\(\\lambda_{\\max} T = b\\)):</p>
<p>$$ \\frac{T_A}{T_B} = \\frac{\\lambda_{\\max,B}}{\\lambda_{\\max,A}} = \\frac{800\\text{ nm}}{400\\text{ nm}} = \\mathbf{2.00} $$</p>

<p><strong>(b) Luminosity Ratio \\(L_A / L_B\\) (2.0 points):</strong><br>
Using the inverse-square law \\(L = 4\\pi d^2 f\\):</p>
<p>$$ \\frac{L_A}{L_B} = \\left(\\frac{f_A}{f_B}\\right)\\left(\\frac{d_A}{d_B}\\right)^2 = 3.0 \\times \\left(\\frac{100\\text{ pc}}{200\\text{ pc}}\\right)^2 = 3.0 \\times 0.25 = \\mathbf{0.750} \\quad \\left(\\frac{3}{4}\\right) $$</p>

<p><strong>(c) Radius Ratio \\(R_A / R_B\\) (2.5 points):</strong><br>
From the Stefan–Boltzmann Law \\(L = 4\\pi R^2 \\sigma_{\\mathrm{SB}} T^4\\):</p>
<p>$$ \\frac{R_A}{R_B} = \\sqrt{\\frac{L_A}{L_B}}\\left(\\frac{T_A}{T_B}\\right)^{-2} = \\frac{\\sqrt{3/4}}{2.00^2} = \\frac{\\sqrt{3}}{8} \\approx \\mathbf{0.2165} $$</p>

<p><strong>(d) Apparent Angular Diameter Ratio (2.0 points):</strong><br>
Since apparent angular diameter scales as \\(\\theta = 2R / d\\):</p>
<p>$$ \\frac{\\theta_A}{\\theta_B} = \\left(\\frac{R_A}{R_B}\\right)\\left(\\frac{d_B}{d_A}\\right) = \\frac{\\sqrt{3}}{8} \\times \\frac{200\\text{ pc}}{100\\text{ pc}} = \\frac{\\sqrt{3}}{4} \\approx \\mathbf{0.4330} $$</p>

<p><strong>(e) Mean Surface Brightness &amp; Surface Flux Ratio (2.0 points):</strong><br>
Bolometric surface flux is \\(F_{\\mathrm{surf}} = \\sigma_{\\mathrm{SB}} T^4\\), so <strong>Star A</strong> has the greater mean surface brightness:</p>
<p>$$ \\frac{F_{\\mathrm{surf},A}}{F_{\\mathrm{surf},B}} = \\left(\\frac{T_A}{T_B}\\right)^4 = 2.00^4 = \\mathbf{16.0} $$</p>`
    },

    // Day 11 — 29.10.2026 (2026-W44)
    "2026-10-29": {
        type: "potd",
        date: "2026-10-29",
        startDate: "2026-10-29",
        endDate: "2026-10-29",
        isoWeek: "2026-W44",
        monthKey: "2026-10",
        uniqueId: "potd_2026_10_29",
        dayNumber: 11,
        scheduledDate: "29.10.2026",
        points: 10.0,
        title: "The Perfect Einstein Ring",
        author: "Albert",
        module: "T8 · General Relativity & Gravitational Lensing",
        difficultyClass: "easy",
        difficultyText: "2.1 / 10.0",
        description: `<p>A distant galaxy lies exactly behind a foreground galaxy cluster. The cluster is approximated as a point mass \\(M = 5.0 \\times 10^{14} M_\\odot\\). The distances from the observer to the cluster and source, and from the cluster to the source, are:</p>
<p>$$ D_L = 1.0\\text{ Gpc}, \\qquad D_S = 2.0\\text{ Gpc}, \\qquad D_{LS} = 1.0\\text{ Gpc} $$</p>
<p>In the weak-field approximation, the deflection angle of a light ray passing a point mass with impact parameter \\(b\\) is \\(\\alpha = \\frac{4GM}{c^2 b}\\). Assume small angles and Euclidean lens geometry.</p>
<img src="assets/img/figures/potd/potd_2026_10_29_desc.svg" alt="POTD Day 11 — On-Axis Gravitational Lensing Setup" class="user-diagram" onclick="window.openImageModal(this)">
<ol type="a" style="padding-left: 20px; line-height: 1.8;">
    <li>Determine the angular radius of the Einstein ring in arcseconds. <em>(4.0 points)</em></li>
    <li>Calculate the angular diameter of the ring. <em>(1.5 points)</em></li>
    <li>Determine the physical radius of the ring in the plane of the lens. <em>(2.5 points)</em></li>
    <li>How would the angular radius change if the cluster mass were increased by a factor of four? <em>(2.0 points)</em></li>
</ol>`,
        solutionHtml: `<img src="assets/img/figures/potd/potd_2026_10_29_sol.svg" alt="POTD Day 11 Solution — Thin-Lens Ray Geometry & Einstein Ring" class="user-diagram" onclick="window.openImageModal(this)">

<p><strong>(a) Angular Radius of the Einstein Ring \\(\\theta_E\\) (4.0 points):</strong><br>
For a source aligned on the optical axis behind the lens, the small-angle lens geometry relates the impact parameter \\(b = D_L \\theta_E\\) and deflection angle \\(\\alpha\\) via \\(D_S \\theta_E = D_{LS} \\alpha\\). Substituting \\(\\alpha = \\frac{4GM}{c^2 D_L \\theta_E}\\) gives:</p>
<p>$$ \\theta_E = \\sqrt{\\frac{4GM}{c^2}\\frac{D_{LS}}{D_L D_S}} $$</p>
<p>Using \\(\\frac{2GM_\\odot}{c^2} = 2.953\\text{ km}\\) and \\(1\\text{ Gpc} = 3.0857 \\times 10^{25}\\text{ m}\\), we have \\(\\frac{4GM}{c^2} = 2(2.953 \\times 10^3\\text{ m})(5.0 \\times 10^{14}) = 2.953 \\times 10^{18}\\text{ m} \\approx 95.71\\text{ pc}\\) and \\(\\frac{D_{LS}}{D_L D_S} = \\frac{1.0\\text{ Gpc}}{(1.0\\text{ Gpc})(2.0\\text{ Gpc})} = 0.50\\text{ Gpc}^{-1} = 5.0 \\times 10^{-10}\\text{ pc}^{-1}\\):</p>
<p>$$ \\theta_E = \\sqrt{95.71\\text{ pc} \\times 5.0 \\times 10^{-10}\\text{ pc}^{-1}} = 2.188 \\times 10^{-4}\\text{ rad} \\times 206,264.8''/\\text{rad} \\approx \\mathbf{45.1''} $$</p>

<p><strong>(b) Angular Diameter of the Ring (1.5 points):</strong></p>
<p>$$ \\theta_{\\mathrm{diam}} = 2\\theta_E \\approx \\mathbf{90.2''} \\quad (1.50') $$</p>

<p><strong>(c) Physical Radius in the Lens Plane (2.5 points):</strong></p>
<p>$$ R_E = b = D_L \\theta_E = (1.0 \\times 10^9\\text{ pc})(2.188 \\times 10^{-4}\\text{ rad}) \\approx \\mathbf{2.19 \\times 10^5\\text{ pc}} = \\mathbf{219\\text{ kpc}} \\quad (6.75 \\times 10^{21}\\text{ m}) $$</p>

<p><strong>(d) Effect of Increasing Cluster Mass by a Factor of Four (2.0 points):</strong><br>
Because \\(\\theta_E \\propto \\sqrt{M}\\), quadrupling the cluster mass increases the angular radius by a factor of \\(\\sqrt{4} = \\mathbf{2}\\) (doubling \\(\\theta_E\\) to \\(\\mathbf{90.2''}\\)).</p>`
    },

    // Day 12 — 30.10.2026 (2026-W44)
    "2026-10-30": {
        type: "potd",
        date: "2026-10-30",
        startDate: "2026-10-30",
        endDate: "2026-10-30",
        isoWeek: "2026-W44",
        monthKey: "2026-10",
        uniqueId: "potd_2026_10_30",
        dayNumber: 12,
        scheduledDate: "30.10.2026",
        points: 10.0,
        title: "Recovering an Asteroid's Orbit",
        author: "Albert",
        module: "T1 · Celestial Mechanics",
        difficultyClass: "easy",
        difficultyText: "3.6 / 10.0",
        description: `<p>An asteroid is observed at opposition while moving in a prograde heliocentric orbit in the Earth's orbital plane. Its geocentric distance is \\(1.20\\text{ AU}\\). Its apparent motion relative to the background stars is retrograde, with angular speed \\(\\omega_{\\mathrm{obs}} = 0.30^\\circ\\text{ day}^{-1}\\). Its measured line-of-sight velocity relative to Earth is \\(v_{\\mathrm{los}} = +5.0\\ \\mathrm{km\\,s^{-1}}\\), where a positive value indicates that the distance between the asteroid and Earth is increasing.</p>
<img src="assets/img/figures/potd/potd_2026_10_30_desc.svg" alt="POTD Day 12 — Asteroid Observed at Opposition" class="user-diagram" onclick="window.openImageModal(this)">
<ol type="a" style="padding-left: 20px; line-height: 1.8;">
    <li>Determine the asteroid's heliocentric distance at the instant of observation. <em>(1.0 point)</em></li>
    <li>Calculate the asteroid's heliocentric transverse velocity. <em>(2.0 points)</em></li>
    <li>Determine its heliocentric radial velocity and total orbital speed. <em>(1.5 points)</em></li>
    <li>Calculate the asteroid's specific orbital energy, semimajor axis, and eccentricity. <em>(2.5 points)</em></li>
    <li>Determine its orbital period and perihelion distance. <em>(1.5 points)</em></li>
    <li>Calculate its true anomaly and determine whether it is moving toward or away from perihelion. <em>(1.5 points)</em></li>
</ol>`,
        solutionHtml: `<img src="assets/img/figures/potd/potd_2026_10_30_sol.svg" alt="POTD Day 12 Solution — Recovered Elliptical Asteroid Orbit" class="user-diagram" onclick="window.openImageModal(this)">

<p><strong>(a) Heliocentric Distance at Opposition (1.0 point):</strong><br>
At opposition in the ecliptic plane, the Sun, Earth, and asteroid are collinear:</p>
<p>$$ r = r_\\oplus + \\Delta = 1.00\\text{ AU} + 1.20\\text{ AU} = \\mathbf{2.20\\text{ AU}} $$</p>

<p><strong>(b) Heliocentric Transverse Velocity (2.0 points):</strong><br>
Converting the retrograde apparent angular speed \\(\\omega_{\\mathrm{obs}} = -0.30^\\circ\\text{ day}^{-1} = -6.060 \\times 10^{-8}\\ \\mathrm{rad\\,s^{-1}}\\) at geocentric distance \\(\\Delta = 1.20\\text{ AU} = 1.795 \\times 10^8\\text{ km}\\) gives a relative transverse velocity of \\(v_{\\perp,\\mathrm{rel}} = \\omega_{\\mathrm{obs}}\\Delta = -10.88\\ \\mathrm{km\\,s^{-1}}\\). Adding Earth's orbital velocity \\(v_\\oplus = 29.785\\ \\mathrm{km\\,s^{-1}}\\):</p>
<p>$$ v_\\perp = v_\\oplus + \\omega_{\\mathrm{obs}}\\Delta = 29.785 - 10.88 = \\mathbf{18.90\\ \\mathrm{km\\,s^{-1}}} $$</p>

<p><strong>(c) Heliocentric Radial Velocity &amp; Total Orbital Speed (1.5 points):</strong><br>
Since Earth moves on a circular orbit (\\(v_{r,\\oplus} = 0\\)) and the line of sight at opposition lies radially along the Sun–Earth–asteroid axis:</p>
<p>$$ v_r = v_{\\mathrm{los}} = \\mathbf{+5.00\\ \\mathrm{km\\,s^{-1}}} $$</p>
<p>$$ v = \\sqrt{v_\\perp^2 + v_r^2} = \\sqrt{(18.90)^2 + (5.00)^2} \\approx \\mathbf{19.55\\ \\mathrm{km\\,s^{-1}}} $$</p>

<p><strong>(d) Specific Orbital Energy, Semimajor Axis &amp; Eccentricity (2.5 points):</strong><br>
With \\(\\mu_\\odot = GM_\\odot = 1.327 \\times 10^{11}\\ \\mathrm{km^3\\,s^{-2}}\\) (so \\(\\mu_\\odot / (1\\text{ AU}) = v_\\oplus^2 = 887.1\\ \\mathrm{km^2\\,s^{-2}}\\)):</p>
<p>$$ \\epsilon = \\frac{v^2}{2} - \\frac{\\mu_\\odot}{r} = \\frac{(19.55)^2}{2} - \\frac{887.1}{2.20} = 191.1 - 403.2 = \\mathbf{-212.1\\ \\mathrm{km^2\\,s^{-2}}} $$</p>
<p>$$ a = -\\frac{\\mu_\\odot}{2\\epsilon} = \\frac{887.1}{2(212.1)}\\text{ AU} \\approx \\mathbf{2.091\\text{ AU}} $$</p>
<p>The semi-latus rectum is \\(p = a(1 - e^2) = \\frac{h^2}{\\mu_\\odot} = \\frac{r^2 v_\\perp^2}{\\mu_\\odot} = (2.20)^2 \\frac{(18.90)^2}{887.1}\\text{ AU} \\approx 1.949\\text{ AU}\\), which gives the eccentricity:</p>
<p>$$ e = \\sqrt{1 - \\frac{p}{a}} = \\sqrt{1 - \\frac{1.949}{2.091}} \\approx \\mathbf{0.261} $$</p>

<p><strong>(e) Orbital Period &amp; Perihelion Distance (1.5 points):</strong></p>
<p>$$ P = a^{3/2} = (2.091)^{3/2} \\approx \\mathbf{3.02\\text{ years}}, \\qquad q = a(1 - e) = 2.091(1 - 0.261) \\approx \\mathbf{1.55\\text{ AU}} $$</p>

<p><strong>(f) True Anomaly &amp; Radial Direction (1.5 points):</strong><br>
From the conic equation \\(r = \\frac{p}{1 + e\\cos f}\\):</p>
<p>$$ \\cos f = \\frac{p/r - 1}{e} = \\frac{1.949/2.20 - 1}{0.261} \\approx -0.437 \\implies f \\approx \\mathbf{115.9^\\circ} $$</p>
<p>Because \\(v_r = +5.0\\ \\mathrm{km\\,s^{-1}} > 0\\) (\\(0^\\circ < f < 180^\\circ\\)), the asteroid is moving <strong>away from perihelion</strong> (toward aphelion).</p>`
    },

    // Day 13 — 31.10.2026 (2026-W44)
    "2026-10-31": {
        type: "potd",
        date: "2026-10-31",
        startDate: "2026-10-31",
        endDate: "2026-10-31",
        isoWeek: "2026-W44",
        monthKey: "2026-10",
        uniqueId: "potd_2026_10_31",
        dayNumber: 13,
        scheduledDate: "31.10.2026",
        points: 10.0,
        title: "The Radius and Mass of a Transiting Giant",
        author: "Albert",
        module: "T9 · Planetary Systems & Exoplanets",
        difficultyClass: "easy",
        difficultyText: "3.1 / 10.0",
        description: `<p>An exoplanet transits a star with mass \\(M_\\star = M_\\odot\\) and radius \\(R_\\star = R_\\odot\\). The transit depth is \\(0.81\\%\\). The total transit duration from first to fourth contact is \\(T_{14} = 4.03\\text{ hours}\\), and the duration from first to second contact is \\(T_{12} = 0.433\\text{ hours}\\). The orbital period is \\(P = 12.0\\text{ days}\\), and the measured radial-velocity semi-amplitude of the star is \\(K = 40.0\\ \\mathrm{m\\,s^{-1}}\\). Assume a circular orbit and uniform stellar surface brightness.</p>
<img src="assets/img/figures/potd/potd_2026_10_31_desc.svg" alt="POTD Day 13 — Exoplanet Transit Contact Geometry" class="user-diagram" onclick="window.openImageModal(this)">
<ol type="a" style="padding-left: 20px; line-height: 1.8;">
    <li>Determine the planet's radius in Jupiter radii. <em>(1.5 points)</em></li>
    <li>Determine the transit impact parameter in units of the stellar radius. <em>(2.0 points)</em></li>
    <li>Calculate the orbital semimajor axis and the orbital inclination. <em>(2.0 points)</em></li>
    <li>Determine the planet's mass in Jupiter masses. <em>(2.0 points)</em></li>
    <li>Calculate the planet's mean density in \\(\\mathrm{g\\,cm^{-3}}\\). <em>(1.5 points)</em></li>
    <li>Determine the planet's surface gravitational acceleration relative to Jupiter's. <em>(1.0 point)</em></li>
</ol>`,
        solutionHtml: `<img src="assets/img/figures/potd/potd_2026_10_31_sol.svg" alt="POTD Day 13 Solution — Solved Transit Chord & Trapezoidal Light Curve" class="user-diagram" onclick="window.openImageModal(this)">

<p><strong>(a) Planet Radius in Jupiter Radii (1.5 points):</strong><br>
From the transit depth \\(\\Delta F / F = (R_p / R_\\star)^2 = 0.0081\\), the planet-to-star radius ratio is \\(k = R_p / R_\\star = \\sqrt{0.0081} = 0.0900\\). Using \\(R_\\star = R_\\odot = 6.957 \\times 10^8\\text{ m}\\), we obtain \\(R_p = 6.261 \\times 10^7\\text{ m}\\), or in Jupiter radii (\\(R_{J,\\mathrm{eq}} = 7.1492 \\times 10^7\\text{ m}\\), volumetric \\(R_{J,\\mathrm{vol}} = 6.9911 \\times 10^7\\text{ m}\\)):</p>
<p>$$ R_p = 0.0900\\,R_\\odot \\approx \\mathbf{0.876\\,R_{J,\\mathrm{eq}}} \\quad (\\text{or } \\mathbf{0.896\\,R_{J,\\mathrm{vol}}}) $$</p>

<p><strong>(b) Transit Impact Parameter \\(b\\) (2.0 points):</strong><br>
The flat-bottomed full-transit duration is \\(T_{23} = T_{14} - 2T_{12} = 4.03 - 2(0.433) = 3.164\\text{ hours}\\). In the small-planet chord approximation:</p>
<p>$$ \\frac{(1 + k)^2 - b^2}{(1 - k)^2 - b^2} = \\left(\\frac{T_{14}}{T_{23}}\\right)^2 = \\left(\\frac{4.03}{3.164}\\right)^2 \\approx 1.6223 $$</p>
<p>Substituting \\((1+k)^2 = 1.1881\\) and \\((1-k)^2 = 0.8281\\) gives \\(1.1881 - b^2 = 1.6223(0.8281 - b^2) \\implies 0.6223\\,b^2 = 0.1553\\):</p>
<p>$$ b \\approx \\mathbf{0.500}\\ \\text{(in units of } R_\\star\\text{)} $$</p>

<p><strong>(c) Orbital Semimajor Axis &amp; Inclination (2.0 points):</strong><br>
By Kepler's Third Law with \\(M_\\star = 1.00\\,M_\\odot\\) and \\(P = 12.0\\text{ d} = 0.032854\\text{ yr}\\):</p>
<p>$$ a = P^{2/3} = (0.032854)^{2/3}\\text{ AU} \\approx \\mathbf{0.1028\\text{ AU}} \\approx \\mathbf{22.10\\,R_\\odot} $$</p>
<p>From \\(b = \\frac{a}{R_\\star}\\cos i\\), we find \\(\\cos i = \\frac{0.500}{22.10} \\approx 0.02262\\), so:</p>
<p>$$ i \\approx \\mathbf{88.70^\\circ} $$</p>

<p><strong>(d) Planet Mass in Jupiter Masses (2.0 points):</strong><br>
For a circular orbit with \\(M_p \\ll M_\\star\\), \\(M_p = \\frac{K M_\\star^{2/3}}{\\sin i}\\left(\\frac{P}{2\\pi G}\\right)^{1/3}\\). With \\(K = 40.0\\ \\mathrm{m\\,s^{-1}}\\), \\(P = 1.0368 \\times 10^6\\text{ s}\\), and \\(\\sin 88.70^\\circ \\approx 0.99974\\):</p>
<p>$$ M_p \\approx 8.598 \\times 10^{26}\\text{ kg} \\approx \\mathbf{0.453\\,M_J} \\quad (M_J = 1.898 \\times 10^{27}\\text{ kg}) $$</p>

<p><strong>(e) Mean Density (1.5 points):</strong></p>
<p>$$ \\rho_p = \\frac{M_p}{\\frac{4}{3}\\pi R_p^3} = \\frac{8.598 \\times 10^{29}\\text{ g}}{\\frac{4}{3}\\pi (6.261 \\times 10^9\\text{ cm})^3} \\approx \\mathbf{0.836\\ \\mathrm{g\\,cm^{-3}}} \\quad (0.82\\text{--}0.84\\ \\mathrm{g\\,cm^{-3}}) $$</p>

<p><strong>(f) Surface Gravitational Acceleration Relative to Jupiter (1.0 point):</strong></p>
<p>$$ \\frac{g_p}{g_J} = \\left(\\frac{M_p}{M_J}\\right)\\left(\\frac{R_p}{R_J}\\right)^{-2} = \\frac{0.453}{(0.876)^2} \\approx \\mathbf{0.590} \\quad (\\text{or } 0.564\\text{ using } R_{J,\\mathrm{vol}}) $$</p>`
    },

    // Day 14 — 01.11.2026 (2026-W44)
    "2026-11-01": {
        type: "potd",
        date: "2026-11-01",
        startDate: "2026-11-01",
        endDate: "2026-11-01",
        isoWeek: "2026-W44",
        monthKey: "2026-11",
        uniqueId: "potd_2026_11_01",
        dayNumber: 14,
        scheduledDate: "01.11.2026",
        points: 10.0,
        title: "The Fate of MiAstroONF27: Escape or Collapse?",
        author: "Alex Barbu",
        module: "T12 · Cosmology & Friedmann Expansion",
        difficultyClass: "easy",
        difficultyText: "1.7 / 10.0",
        description: `<p>Consider a simplified model of the Universe: homogeneous, isotropic, matter-dominated, and without dark energy (\\(\\Lambda = 0\\)). Imagine a giant sphere of radius \\(R\\) and total mass \\(M\\), uniformly filled with matter of density \\(\\rho\\). On its surface lies a small galaxy named MiAstroONF27 of mass \\(m\\) (\\(m \\ll M\\)).</p>
<p>Due to the expansion of the Universe, MiAstroONF27 recedes from the center following Hubble's Law. Assuming intergalactic space is a perfect vacuum, the only force opposing this expansion is the gravitational pull of the enclosed mass \\(M\\).</p>
<img src="assets/img/figures/potd/potd_2026_11_01_desc.svg" alt="POTD Day 14 — Newtonian Expanding Matter-Dominated Sphere" class="user-diagram" onclick="window.openImageModal(this)">
<ol type="a" style="padding-left: 20px; line-height: 1.8;">
    <li>Write the equations for the expansion velocity \\(v\\) and the total mechanical energy \\(E\\) of the galaxy in terms of \\(m\\), \\(H\\), \\(R\\), \\(M\\), and \\(G\\). <em>(2.0 points)</em></li>
    <li>Find the critical mass \\(M_c\\) of the sphere required for the galaxy to barely escape the gravitational pull (where total mechanical energy is zero). <em>(2.5 points)</em></li>
    <li>Derive the critical density \\(\\rho_c\\) of the sphere in terms of \\(H\\) and \\(G\\). <em>(2.5 points)</em></li>
    <li>Find the gravitational acceleration \\(\\ddot{R}\\) of the galaxy. Then, calculate the deceleration parameter defined as \\(q \\equiv -\\frac{\\ddot{R}R}{\\dot{R}^2}\\) in terms of the density ratio \\(\\frac{\\rho}{\\rho_c}\\). What is the value of \\(q\\) when \\(\\rho = \\rho_c\\)? <em>(3.0 points)</em></li>
</ol>`,
        solutionHtml: `<img src="assets/img/figures/potd/potd_2026_11_01_sol.svg" alt="POTD Day 14 Solution — Exact Matter-Dominated Friedmann Scale Factor" class="user-diagram" onclick="window.openImageModal(this)">

<p><strong>(a) Expansion Velocity \\(v\\) &amp; Total Mechanical Energy \\(E\\) (2.0 points):</strong><br>
By Hubble's Law, the recession velocity of the galaxy at radius \\(R\\) is:</p>
<p>$$ v = \\dot{R} = H R $$</p>
<p>By Birkhoff's theorem / Newton's shell theorem, the gravitational potential energy due to the enclosed mass \\(M\\) is \\(U = -\\frac{GMm}{R}\\). Adding the kinetic energy \\(K = \\frac{1}{2}mv^2\\) yields the total mechanical energy:</p>
<p>$$ E = K + U = \\frac{1}{2}m H^2 R^2 - \\frac{G M m}{R} $$</p>

<p><strong>(b) Critical Mass \\(M_c\\) for Parabolic Escape (\\(E = 0\\)) (2.5 points):</strong><br>
Setting \\(E = 0\\) for marginal escape:</p>
<p>$$ \\frac{1}{2}m H^2 R^2 = \\frac{G M_c m}{R} \\implies M_c = \\mathbf{\\frac{H^2 R^3}{2G}} $$</p>

<p><strong>(c) Critical Density \\(\\rho_c\\) (2.5 points):</strong><br>
Dividing the critical mass \\(M_c\\) by the volume of the sphere \\(V = \\frac{4}{3}\\pi R^3\\):</p>
<p>$$ \\rho_c = \\frac{M_c}{\\frac{4}{3}\\pi R^3} = \\frac{H^2 R^3 / (2G)}{\\frac{4}{3}\\pi R^3} = \\mathbf{\\frac{3H^2}{8\\pi G}} $$</p>

<p><strong>(d) Gravitational Acceleration \\(\\ddot{R}\\) &amp; Deceleration Parameter \\(q\\) (3.0 points):</strong><br>
From Newton's second law \\(m\\ddot{R} = -\\frac{GMm}{R^2}\\) with \\(M = \\frac{4}{3}\\pi R^3 \\rho\\), the radial acceleration is:</p>
<p>$$ \\ddot{R} = -\\frac{GM}{R^2} = \\mathbf{-\\frac{4}{3}\\pi G \\rho R} $$</p>
<p>Substituting \\(\\ddot{R} = -\\frac{4}{3}\\pi G \\rho R\\), \\(\\dot{R} = H R\\), and \\(H^2 = \\frac{8\\pi G}{3}\\rho_c\\) into the definition of the deceleration parameter \\(q\\):</p>
<p>$$ q \\equiv -\\frac{\\ddot{R}R}{\\dot{R}^2} = \\frac{\\left(\\frac{4}{3}\\pi G \\rho R\\right)R}{H^2 R^2} = \\frac{4\\pi G \\rho}{3 H^2} = \\frac{4\\pi G \\rho}{3\\left(\\frac{8\\pi G}{3}\\rho_c\\right)} = \\mathbf{\\frac{1}{2}\\frac{\\rho}{\\rho_c}} \\quad \\left(\\frac{\\Omega_m}{2}\\right) $$</p>
<p>When \\(\\rho = \\rho_c\\) (a flat Einstein–de Sitter universe), the deceleration parameter is:</p>
<p>$$ q = \\mathbf{\\frac{1}{2} = 0.50} $$</p>`
    },

    // Day 15 — 02.11.2026 (2026-W45)
    "2026-11-02": {
        type: "potd",
        date: "2026-11-02",
        startDate: "2026-11-02",
        endDate: "2026-11-02",
        isoWeek: "2026-W45",
        monthKey: "2026-11",
        uniqueId: "potd_2026_11_02",
        dayNumber: 15,
        scheduledDate: "02.11.2026",
        points: 10.0,
        title: "Hydrostatic Balance and Virial Temperature of a Uniform Star",
        author: "Matei",
        module: "T5 · Stellar Structure & Hydrostatic Equilibrium",
        difficultyClass: "easy",
        difficultyText: "2.6 / 10.0",
        description: `<p>In a first-order structural model, a star of mass \\(M = 1.50\\,M_\\odot\\) and radius \\(R = 1.20\\,R_\\odot\\) is approximated as an incompressible sphere of uniform mass density \\(\\rho_0\\), composed entirely of fully ionized pure hydrogen (mean molecular weight \\(\\mu = 0.50\\)).</p>
<ol type="a" style="padding-left: 20px; line-height: 1.8;">
    <li>Calculate the uniform mass density \\(\\rho_0\\) of the star in \\(\\mathrm{kg\\,m^{-3}}\\) and \\(\\mathrm{g\\,cm^{-3}}\\). <em>(1.5 points)</em></li>
    <li>By integrating the equation of hydrostatic equilibrium \\(\\frac{dP}{dr} = -\\frac{G M(r)\\rho(r)}{r^2}\\) from the surface (\\(P(R) = 0\\)) to the center, derive the exact symbolic formula for the central pressure \\(P_c\\) in terms of \\(G, M\\), and \\(R\\), and calculate its numerical value in \\(\\mathrm{Pa}\\) and \\(\\mathrm{atm}\\). <em>(3.0 points)</em></li>
    <li>Using the ideal gas law \\(P = \\frac{\\rho k_B T}{\\mu m_H}\\) (neglecting radiation pressure), determine the central temperature \\(T_c\\) in Kelvin. <em>(2.0 points)</em></li>
    <li>Derive the total gravitational potential energy \\(\\Omega = -\\frac{3}{5}\\frac{GM^2}{R}\\) of the uniform sphere and apply the Virial Theorem (\\(2K + \\Omega = 0\\)) to determine the volume-averaged internal temperature \\(\\bar{T}\\), finding the exact ratio \\(\\bar{T} / T_c\\). <em>(2.0 points)</em></li>
    <li>Calculate the radiation pressure \\(P_{\\mathrm{rad}} = \\frac{1}{3}a T_c^4\\) at the stellar center and the ratio \\(P_{\\mathrm{rad}} / P_c\\) to verify whether neglecting radiation pressure was justified. <em>(1.5 points)</em></li>
</ol>`,
        solutionHtml: `<img src="assets/img/figures/potd/potd_2026_11_02_sol.svg" alt="POTD Day 15 Solution — Uniform-Density Hydrostatic Balance & Virial Profile" class="user-diagram" onclick="window.openImageModal(this)">

<p><strong>(a) Uniform Mass Density \\(\\rho_0\\) (1.5 points):</strong><br>
With \\(M = 1.50 \\times 1.989 \\times 10^{30}\\text{ kg} = 2.984 \\times 10^{30}\\text{ kg}\\) and \\(R = 1.20 \\times 6.957 \\times 10^8\\text{ m} = 8.348 \\times 10^8\\text{ m}\\):</p>
<p>$$ \\rho_0 = \\frac{M}{\\frac{4}{3}\\pi R^3} = \\frac{2.984 \\times 10^{30}\\text{ kg}}{\\frac{4}{3}\\pi (8.348 \\times 10^8\\text{ m})^3} \\approx \\mathbf{1224\\ \\mathrm{kg\\,m^{-3}}} = \\mathbf{1.224\\ \\mathrm{g\\,cm^{-3}}} $$</p>

<p><strong>(b) Derivation &amp; Calculation of Central Pressure \\(P_c\\) (3.0 points):</strong><br>
At interior radius \\(r\\), the enclosed mass is \\(M(r) = \\frac{4}{3}\\pi r^3 \\rho_0 = M\\left(\\frac{r}{R}\\right)^3\\). Substituting into the hydrostatic equilibrium equation:</p>
<p>$$ \\frac{dP}{dr} = -\\frac{G}{r^2}\\left(\\frac{4}{3}\\pi r^3 \\rho_0\\right)\\rho_0 = -\\frac{4}{3}\\pi G \\rho_0^2\\,r $$</p>
<p>Integrating from \\(r = 0\\) (\\(P = P_c\\)) to \\(r = R\\) (\\(P = 0\\)) and substituting \\(\\rho_0 = \\frac{3M}{4\\pi R^3}\\):</p>
<p>$$ P_c = \\frac{2}{3}\\pi G \\rho_0^2 R^2 = \\mathbf{\\frac{3}{8\\pi}\\frac{G M^2}{R^4}} $$</p>
<p>Evaluating numerically (\\(1\\text{ atm} = 1.01325 \\times 10^5\\text{ Pa}\\)):</p>
<p>$$ P_c = \\frac{3}{8\\pi}\\frac{(6.674 \\times 10^{-11})(2.984 \\times 10^{30})^2}{(8.348 \\times 10^8)^4} \\approx \\mathbf{1.46 \\times 10^{14}\\text{ Pa}} \\approx \\mathbf{1.44 \\times 10^9\\text{ atm}} $$</p>

<p><strong>(c) Central Temperature \\(T_c\\) (2.0 points):</strong><br>
Applying the ideal gas equation of state at \\(r = 0\\) with \\(\\mu = 0.50\\), \\(m_H = 1.6736 \\times 10^{-27}\\text{ kg}\\), and \\(k_B = 1.3806 \\times 10^{-23}\\ \\mathrm{J\\,K^{-1}}\\):</p>
<p>$$ T_c = \\frac{\\mu m_H P_c}{\\rho_0 k_B} = \\frac{1}{2}\\frac{G M \\mu m_H}{k_B R} \\approx \\mathbf{7.23 \\times 10^6\\text{ K}} $$</p>

<p><strong>(d) Gravitational Potential Energy &amp; Virial Mean Temperature \\(\\bar{T}\\) (2.0 points):</strong><br>
Bringing spherical mass shells \\(dM(r) = 4\\pi r^2 \\rho_0\\,dr\\) from infinity onto the enclosed core \\(M(r) = \\frac{4}{3}\\pi r^3 \\rho_0\\):</p>
<p>$$ \\Omega = -\\int_0^R \\frac{G M(r)\\,dM(r)}{r} = -\\frac{16}{3}\\pi^2 G \\rho_0^2 \\int_0^R r^4\\,dr = -\\frac{16}{15}\\pi^2 G \\rho_0^2 R^5 = -\\frac{3}{5}\\frac{G M^2}{R} \\approx \\mathbf{-4.27 \\times 10^{41}\\text{ J}} $$</p>
<p>By the Virial Theorem for a monatomic ideal gas, \\(K = \\frac{3}{2}\\frac{M}{\\mu m_H}k_B \\bar{T} = -\\frac{1}{2}\\Omega = \\frac{3}{10}\\frac{G M^2}{R}\\), yielding:</p>
<p>$$ \\bar{T} = \\frac{1}{5}\\frac{G M \\mu m_H}{k_B R} \\approx \\mathbf{2.89 \\times 10^6\\text{ K}}, \\qquad \\frac{\\bar{T}}{T_c} = \\frac{1/5}{1/2} = \\mathbf{\\frac{2}{5} = 0.40} $$</p>

<p><strong>(e) Radiation Pressure Ratio at the Center (1.5 points):</strong><br>
With radiation constant \\(a = \\frac{4\\sigma_{\\mathrm{SB}}}{c} = 7.5657 \\times 10^{-16}\\ \\mathrm{J\\,m^{-3}\\,K^{-4}}\\):</p>
<p>$$ P_{\\mathrm{rad}} = \\frac{1}{3}a T_c^4 = \\frac{1}{3}(7.5657 \\times 10^{-16})(7.228 \\times 10^6\\text{ K})^4 \\approx \\mathbf{6.88 \\times 10^{11}\\text{ Pa}} $$</p>
<p>$$ \\frac{P_{\\mathrm{rad}}}{P_c} = \\frac{6.88 \\times 10^{11}\\text{ Pa}}{1.46 \\times 10^{14}\\text{ Pa}} \\approx \\mathbf{4.72 \\times 10^{-3}} \\ (0.47\\%) $$</p>
<p>Because radiation pressure contributes less than \\(0.5\\%\\) of the total central pressure, neglecting it in the hydrostatic gas model is <strong>well justified</strong>.</p>`
    },

    // Day 16 — 03.11.2026 (2026-W45)
    "2026-11-03": {
        type: "potd",
        date: "2026-11-03",
        startDate: "2026-11-03",
        endDate: "2026-11-03",
        isoWeek: "2026-W45",
        monthKey: "2026-11",
        uniqueId: "potd_2026_11_03",
        dayNumber: 16,
        scheduledDate: "03.11.2026",
        points: 10.0,
        title: "Flat Rotation Curve and the Dark Matter Halo",
        author: "Matei",
        module: "T10 · Galactic Structure & Dark Matter",
        difficultyClass: "easy",
        difficultyText: "2.8 / 10.0",
        description: `<p>Neutral hydrogen \\(21\\text{-cm}\\) radio observations of an external spiral galaxy show that its circular rotation curve remains strictly flat at \\(v_c = 220\\ \\mathrm{km\\,s^{-1}}\\) from galactocentric radius \\(r = 4.0\\text{ kpc}\\) out to \\(r = 30.0\\text{ kpc}\\). Photometric surface-brightness mapping indicates that the total luminous mass (stars plus interstellar gas) enclosed within \\(r = 25.0\\text{ kpc}\\) is \\(M_{\\mathrm{lum}} = 6.50 \\times 10^{10}\\,M_\\odot\\). Assume a spherically symmetric total mass distribution at large radii.</p>
<ol type="a" style="padding-left: 20px; line-height: 1.8;">
    <li>Calculate the orbital period of a star at galactocentric radius \\(R_0 = 8.0\\text{ kpc}\\) (in millions of years) and the total dynamical mass enclosed within \\(R_0 = 8.0\\text{ kpc}\\) (in solar masses). <em>(2.0 points)</em></li>
    <li>Determine the total dynamical mass \\(M_{\\mathrm{tot}}(25\\text{ kpc})\\) enclosed within \\(r = 25.0\\text{ kpc}\\), and calculate the dark matter mass fraction \\(f_{\\mathrm{DM}} = \\frac{M_{\\mathrm{DM}}}{M_{\\mathrm{tot}}}\\) inside this radius. <em>(2.0 points)</em></li>
    <li>Derive the radial mass density profile \\(\\rho(r)\\) required to sustain a constant circular speed \\(v_c\\), and calculate the total mass density at \\(R_0 = 8.0\\text{ kpc}\\) in both \\(\\mathrm{kg\\,m^{-3}}\\) and \\(M_\\odot\\,\\mathrm{pc^{-3}}\\). <em>(2.5 points)</em></li>
    <li>Evaluate the Oort constants \\(A\\) and \\(B\\) (in \\(\\mathrm{km\\,s^{-1}\\,kpc^{-1}}\\)) at \\(R_0 = 8.0\\text{ kpc}\\). <em>(2.0 points)</em></li>
    <li>If the galaxy contained no dark matter beyond \\(r = 8.0\\text{ kpc}\\) (so that all mass were concentrated inside \\(8.0\\text{ kpc}\\)), what circular orbital speed would be observed at \\(r = 25.0\\text{ kpc}\\)? <em>(1.5 points)</em></li>
</ol>`,
        solutionHtml: `<img src="assets/img/figures/potd/potd_2026_11_03_sol.svg" alt="POTD Day 16 Solution — Flat Galactic Rotation Curve & Isothermal DM Halo" class="user-diagram" onclick="window.openImageModal(this)">

<p><strong>(a) Orbital Period &amp; Enclosed Mass at \\(R_0 = 8.0\\text{ kpc}\\) (2.0 points):</strong><br>
With \\(R_0 = 8.0\\text{ kpc} = 2.469 \\times 10^{20}\\text{ m}\\) and \\(v_c = 2.20 \\times 10^5\\ \\mathrm{m\\,s^{-1}}\\):</p>
<p>$$ P(R_0) = \\frac{2\\pi R_0}{v_c} = \\frac{2\\pi(2.469 \\times 10^{20}\\text{ m})}{2.20 \\times 10^5\\ \\mathrm{m\\,s^{-1}}} \\approx 7.050 \\times 10^{15}\\text{ s} \\approx \\mathbf{223\\text{ Myr}} $$</p>
<p>Setting centripetal acceleration equal to gravitational attraction \\(\\frac{v_c^2}{r} = \\frac{G M(r)}{r^2}\\) gives \\(M(r) = \\frac{v_c^2 r}{G}\\):</p>
<p>$$ M(8.0\\text{ kpc}) = \\frac{(2.20 \\times 10^5)^2 (2.469 \\times 10^{20})}{6.674 \\times 10^{-11}} \\approx 1.790 \\times 10^{41}\\text{ kg} \\approx \\mathbf{9.00 \\times 10^{10}\\,M_\\odot} $$</p>

<p><strong>(b) Dynamical Mass &amp; Dark Matter Fraction within \\(25.0\\text{ kpc}\\) (2.0 points):</strong><br>
Because \\(M(r) \\propto r\\) in the flat-rotation regime:</p>
<p>$$ M_{\\mathrm{tot}}(25.0\\text{ kpc}) = M(8.0\\text{ kpc})\\times \\frac{25.0}{8.0} = 9.00 \\times 10^{10}\\,M_\\odot \\times 3.125 \\approx \\mathbf{2.81 \\times 10^{11}\\,M_\\odot} $$</p>
<p>The dark matter mass is \\(M_{\\mathrm{DM}} = M_{\\mathrm{tot}} - M_{\\mathrm{lum}} = (2.813 - 0.650)\\times 10^{11}\\,M_\\odot = 2.163 \\times 10^{11}\\,M_\\odot\\), yielding a dark matter fraction of:</p>
<p>$$ f_{\\mathrm{DM}} = \\frac{2.163 \\times 10^{11}}{2.813 \\times 10^{11}} \\approx \\mathbf{0.769} \\quad (\\mathbf{76.9\\%}) $$</p>

<p><strong>(c) Radial Halo Density Profile \\(\\rho(r)\\) (2.5 points):</strong><br>
Differentiating \\(M(r) = \\frac{v_c^2 r}{G}\\) with respect to \\(r\\) using spherical shell conservation \\(\\frac{dM}{dr} = 4\\pi r^2 \\rho(r)\\):</p>
<p>$$ 4\\pi r^2 \\rho(r) = \\frac{v_c^2}{G} \\implies \\mathbf{\\rho(r) = \\frac{v_c^2}{4\\pi G r^2} \\propto r^{-2}} $$</p>
<p>At \\(R_0 = 8.0\\text{ kpc} = 8000\\text{ pc}\\):</p>
<p>$$ \\rho(8.0\\text{ kpc}) = \\frac{(2.20 \\times 10^5)^2}{4\\pi(6.674 \\times 10^{-11})(2.469 \\times 10^{20})^2} \\approx \\mathbf{9.47 \\times 10^{-22}\\ \\mathrm{kg\\,m^{-3}}} \\approx \\mathbf{0.0140\\,M_\\odot\\,\\mathrm{pc^{-3}}} $$</p>

<p><strong>(d) Oort Constants \\(A\\) and \\(B\\) at \\(R_0 = 8.0\\text{ kpc}\\) (2.0 points):</strong><br>
For a flat rotation curve where \\(\\left.\\frac{dv_c}{dr}\\right|_{R_0} = 0\\):</p>
<p>$$ A = \\frac{1}{2}\\left(\\frac{v_c}{R_0} - \\left.\\frac{dv_c}{dr}\\right|_{R_0}\\right) = \\frac{220\\ \\mathrm{km\\,s^{-1}}}{2 \\times 8.0\\text{ kpc}} = \\mathbf{+13.75\\ \\mathrm{km\\,s^{-1}\\,kpc^{-1}}} $$</p>
<p>$$ B = -\\frac{1}{2}\\left(\\frac{v_c}{R_0} + \\left.\\frac{dv_c}{dr}\\right|_{R_0}\\right) = -\\frac{220\\ \\mathrm{km\\,s^{-1}}}{2 \\times 8.0\\text{ kpc}} = \\mathbf{-13.75\\ \\mathrm{km\\,s^{-1}\\,kpc^{-1}}} $$</p>

<p><strong>(e) Expected Keplerian Speed without Outer Dark Matter (1.5 points):</strong><br>
If \\(M(r) = M(8.0\\text{ kpc}) = \\text{const.}\\) for \\(r \\ge 8.0\\text{ kpc}\\), orbital speed would fall off following a Keplerian profile \\(v(r) \\propto r^{-1/2}\\):</p>
<p>$$ v_{\\mathrm{Kep}}(25.0\\text{ kpc}) = v_c\\sqrt{\\frac{8.0\\text{ kpc}}{25.0\\text{ kpc}}} = 220\\ \\mathrm{km\\,s^{-1}} \\times \\sqrt{0.32} \\approx \\mathbf{124.5\\ \\mathrm{km\\,s^{-1}}} $$</p>`
    },

    // Day 17 — 04.11.2026 (2026-W45)
    "2026-11-04": {
        type: "potd",
        date: "2026-11-04",
        startDate: "2026-11-04",
        endDate: "2026-11-04",
        isoWeek: "2026-W45",
        monthKey: "2026-11",
        uniqueId: "potd_2026_11_04",
        dayNumber: 17,
        scheduledDate: "04.11.2026",
        points: 10.0,
        title: "Hohmann Transfer to a Ringed Giant and the Roche Limit",
        author: "Matei",
        module: "T1 · Celestial Mechanics & Tidal Dynamics",
        difficultyClass: "medium",
        difficultyText: "3.5 / 10.0",
        description: `<p>An interplanetary spacecraft is launched from Earth's circular heliocentric orbit (\\(r_1 = 1.00\\text{ AU}\\)) to a ringed gas giant orbiting the Sun on a coplanar circular orbit of radius \\(r_2 = 9.54\\text{ AU}\\). The mission uses a minimum-energy Hohmann transfer ellipse tangent to both planetary orbits. Upon arrival, the probe investigates the planet's ring system (planet mass \\(M_p = 5.68 \\times 10^{26}\\text{ kg}\\), mean density \\(\\rho_p = 687\\ \\mathrm{kg\\,m^{-3}}\\)) and an icy shepherd moon of bulk density \\(\\rho_m = 950\\ \\mathrm{kg\\,m^{-3}}\\).</p>
<img src="assets/img/figures/potd/potd_2026_11_04_desc.svg" alt="POTD Day 17 — Hohmann Transfer to Ringed Gas Giant" class="user-diagram" onclick="window.openImageModal(this)">
<ol type="a" style="padding-left: 20px; line-height: 1.8;">
    <li>Determine the semimajor axis \\(a_{\\mathrm{trans}}\\) and eccentricity \\(e_{\\mathrm{trans}}\\) of the heliocentric transfer ellipse. <em>(1.5 points)</em></li>
    <li>Calculate the transfer time of flight \\(t_{\\mathrm{trans}}\\) from Earth to the gas giant in years. <em>(1.5 points)</em></li>
    <li>Calculate the spacecraft's heliocentric velocities at perihelion (\\(v_p\\)) and aphelion (\\(v_a\\)) of the transfer orbit, and find the impulsive velocity boosts \\(\\Delta v_1\\) at Earth departure and \\(\\Delta v_2\\) required to circularize the heliocentric orbit at \\(r_2\\) (neglecting the local planetary escape fields). <em>(3.0 points)</em></li>
    <li>Determine the mean radius \\(R_p\\) of the giant planet in kilometers, and calculate both the rigid-body Roche limit \\(d_{\\mathrm{rigid}} = 1.26\\,R_p\\left(\\frac{\\rho_p}{\\rho_m}\\right)^{1/3}\\) and the fluid-body Roche limit \\(d_{\\mathrm{fluid}} = 2.44\\,R_p\\left(\\frac{\\rho_p}{\\rho_m}\\right)^{1/3}\\) for the icy moon. <em>(2.5 points)</em></li>
    <li>Calculate the orbital period (in hours) of a ring particle moving on a circular equatorial orbit right at the fluid Roche limit \\(d_{\\mathrm{fluid}}\\). <em>(1.5 points)</em></li>
</ol>`,
        solutionHtml: `<img src="assets/img/figures/potd/potd_2026_11_04_sol.svg" alt="POTD Day 17 Solution — Exact Hohmann Transfer & Planetary Roche Limits" class="user-diagram" onclick="window.openImageModal(this)">

<p><strong>(a) Semimajor Axis &amp; Eccentricity of the Transfer Orbit (1.5 points):</strong><br>
With perihelion at \\(r_1 = 1.00\\text{ AU}\\) and aphelion at \\(r_2 = 9.54\\text{ AU}\\):</p>
<p>$$ a_{\\mathrm{trans}} = \\frac{r_1 + r_2}{2} = \\frac{1.00 + 9.54}{2} = \\mathbf{5.27\\text{ AU}} $$</p>
<p>$$ e_{\\mathrm{trans}} = \\frac{r_2 - r_1}{r_2 + r_1} = \\frac{8.54}{10.54} \\approx \\mathbf{0.8102} $$</p>

<p><strong>(b) Hohmann Transfer Time of Flight (1.5 points):</strong><br>
By Kepler's Third Law, the full period of the transfer ellipse is \\(P_{\\mathrm{trans}} = a_{\\mathrm{trans}}^{3/2} = (5.27)^{3/2} \\approx 12.098\\text{ years}\\). The outbound coasting flight covers half an orbit:</p>
<p>$$ t_{\\mathrm{trans}} = \\frac{1}{2}P_{\\mathrm{trans}} \\approx \\mathbf{6.05\\text{ years}} $$</p>

<p><strong>(c) Perihelion/Aphelion Speeds &amp; Impulsive \\(\\Delta v\\) Maneuvers (3.0 points):</strong><br>
Using the vis-viva equation \\(v(r) = v_\\oplus\\sqrt{\\frac{2}{r} - \\frac{1}{a_{\\mathrm{trans}}}}\\) with \\(v_\\oplus = 29.785\\ \\mathrm{km\\,s^{-1}}\\) (where \\(r\\) and \\(a_{\\mathrm{trans}}\\) are in \\(\\text{AU}\\)):</p>
<p>$$ v_p = 29.785\\sqrt{\\frac{2}{1.00} - \\frac{1}{5.27}} = 29.785\\sqrt{1.81025} \\approx \\mathbf{40.07\\ \\mathrm{km\\,s^{-1}}} $$</p>
<p>$$ v_a = 29.785\\sqrt{\\frac{2}{9.54} - \\frac{1}{5.27}} = 29.785\\sqrt{0.019898} \\approx \\mathbf{4.20\\ \\mathrm{km\\,s^{-1}}} $$</p>
<p>The circular orbital speed of the target planet at \\(r_2 = 9.54\\text{ AU}\\) is \\(v_{\\mathrm{circ},2} = \\frac{v_\\oplus}{\\sqrt{9.54}} \\approx 9.64\\ \\mathrm{km\\,s^{-1}}\\). Thus:</p>
<p>$$ \\Delta v_1 = v_p - v_\\oplus = 40.07 - 29.79 = \\mathbf{10.29\\ \\mathrm{km\\,s^{-1}}} $$</p>
<p>$$ \\Delta v_2 = v_{\\mathrm{circ},2} - v_a = 9.64 - 4.20 = \\mathbf{5.44\\ \\mathrm{km\\,s^{-1}}} \\qquad (\\Delta v_{\\mathrm{tot}} = \\mathbf{15.73\\ \\mathrm{km\\,s^{-1}}}) $$</p>

<p><strong>(d) Planetary Radius &amp; Roche Limits (2.5 points):</strong><br>
From \\(M_p = \\frac{4}{3}\\pi R_p^3 \\rho_p\\):</p>
<p>$$ R_p = \\left(\\frac{3 M_p}{4\\pi \\rho_p}\\right)^{1/3} = \\left(\\frac{3(5.68 \\times 10^{26}\\text{ kg})}{4\\pi(687\\ \\mathrm{kg\\,m^{-3}})}\\right)^{1/3} \\approx 5.822 \\times 10^7\\text{ m} = \\mathbf{58,220\\text{ km}} $$</p>
<p>With density ratio factor \\(\\left(\\frac{\\rho_p}{\\rho_m}\\right)^{1/3} = \\left(\\frac{687}{950}\\right)^{1/3} \\approx 0.8976\\):</p>
<p>$$ d_{\\mathrm{rigid}} = 1.26\\,R_p(0.8976) \\approx \\mathbf{1.131\\,R_p} \\approx \\mathbf{65,850\\text{ km}} $$</p>
<p>$$ d_{\\mathrm{fluid}} = 2.44\\,R_p(0.8976) \\approx \\mathbf{2.190\\,R_p} \\approx \\mathbf{127,500\\text{ km}} $$</p>

<p><strong>(e) Ring Particle Orbital Period at the Fluid Roche Limit (1.5 points):</strong><br>
At \\(d_{\\mathrm{fluid}} = 1.2752 \\times 10^8\\text{ m}\\), Kepler's Third Law around the giant planet yields:</p>
<p>$$ P_{\\mathrm{Roche}} = 2\\pi\\sqrt{\\frac{d_{\\mathrm{fluid}}^3}{G M_p}} = 2\\pi\\sqrt{\\frac{(1.2752 \\times 10^8)^3}{(6.674 \\times 10^{-11})(5.68 \\times 10^{26})}} \\approx 4.648 \\times 10^4\\text{ s} \\approx \\mathbf{12.91\\text{ hours}} $$</p>`
    },

    // Day 18 — 05.11.2026 (2026-W45)
    "2026-11-05": {
        type: "potd",
        date: "2026-11-05",
        startDate: "2026-11-05",
        endDate: "2026-11-05",
        isoWeek: "2026-W45",
        monthKey: "2026-11",
        uniqueId: "potd_2026_11_05",
        dayNumber: 18,
        scheduledDate: "05.11.2026",
        points: 10.0,
        title: "Feeding a Quasar: Eddington Limit and Accretion Efficiency",
        author: "Matei",
        module: "T11 · Active Galaxies & Supermassive Black Holes",
        difficultyClass: "easy",
        difficultyText: "2.7 / 10.0",
        description: `<p>A distant quasar is powered by a supermassive black hole of mass \\(M_{\\mathrm{BH}} = 3.00 \\times 10^8\\,M_\\odot\\) accreting fully ionized pure hydrogen gas. The quasar radiates isotropically at \\(40.0\\%\\) of its Eddington luminosity (\\(L_{\\mathrm{bol}} = 0.400\\,L_{\\mathrm{Edd}}\\)), with a radiative mass-to-energy conversion efficiency of \\(\\eta = 0.100\\) (\\(L_{\\mathrm{bol}} = \\eta \\dot{M} c^2\\)). Take the Thomson electron-scattering cross-section as \\(\\sigma_T = 6.652 \\times 10^{-29}\\ \\mathrm{m^2}\\), proton mass \\(m_p = 1.673 \\times 10^{-27}\\text{ kg}\\), and \\(L_\\odot = 3.828 \\times 10^{26}\\text{ W}\\).</p>
<ol type="a" style="padding-left: 20px; line-height: 1.8;">
    <li>Calculate the Schwarzschild radius \\(R_S\\) of the black hole in kilometers and in astronomical units. <em>(1.5 points)</em></li>
    <li>Derive the formula for the Eddington luminosity \\(L_{\\mathrm{Edd}}\\) by equating outward Thomson radiation force on electrons to inward gravitational attraction on protons, and calculate both \\(L_{\\mathrm{Edd}}\\) and \\(L_{\\mathrm{bol}}\\) in Watts and solar luminosities. <em>(2.5 points)</em></li>
    <li>Determine the mass accretion rate \\(\\dot{M}\\) required to power the quasar in \\(\\mathrm{kg\\,s^{-1}}\\) and in \\(M_\\odot\\,\\mathrm{yr^{-1}}\\). <em>(2.0 points)</em></li>
    <li>Assuming the inner accretion disk radiates as an ideal blackbody over a two-sided surface area \\(A = 2 \\times 4\\pi R_{\\mathrm{in}}^2\\) characteristic of the innermost stable circular orbit at \\(R_{\\mathrm{in}} = 3R_S\\), estimate its effective temperature \\(T_{\\mathrm{eff}}\\) and peak emission wavelength \\(\\lambda_{\\max}\\). <em>(2.5 points)</em></li>
    <li>If the black hole accretes continuously at its full Eddington limit (\\(L = L_{\\mathrm{Edd}}\\)) with radiative efficiency \\(\\eta = 0.100\\) such that the black hole mass grows at rate \\(\\dot{M}_{\\mathrm{BH}} = (1 - \\eta)\\dot{M}\\), calculate the Salpeter \\(e\\)-folding growth timescale \\(\\tau_{\\mathrm{Sal}} = \\frac{M_{\\mathrm{BH}}}{\\dot{M}_{\\mathrm{BH}}}\\) in millions of years. <em>(1.5 points)</em></li>
</ol>`,
        solutionHtml: `<img src="assets/img/figures/potd/potd_2026_11_05_sol.svg" alt="POTD Day 18 Solution — Eddington Balance & Salpeter Quasar Growth" class="user-diagram" onclick="window.openImageModal(this)">

<p><strong>(a) Schwarzschild Radius \\(R_S\\) (1.5 points):</strong><br>
With \\(M_{\\mathrm{BH}} = 3.00 \\times 10^8 \\times 1.989 \\times 10^{30}\\text{ kg} = 5.967 \\times 10^{38}\\text{ kg}\\):</p>
<p>$$ R_S = \\frac{2 G M_{\\mathrm{BH}}}{c^2} = \\frac{2(6.674 \\times 10^{-11})(5.967 \\times 10^{38})}{(2.998 \\times 10^8)^2} \\approx \\mathbf{8.86 \\times 10^8\\text{ km}} \\approx \\mathbf{5.92\\text{ AU}} $$</p>

<p><strong>(b) Derivation of \\(L_{\\mathrm{Edd}}\\) &amp; Quasar Luminosity (2.5 points):</strong><br>
At distance \\(r\\), the photon momentum flux is \\(\\frac{L}{4\\pi r^2 c}\\), exerting an outward Thomson scattering force \\(F_{\\mathrm{rad}} = \\frac{L \\sigma_T}{4\\pi r^2 c}\\) on each free electron (coupled electrostatically to a proton of mass \\(m_p\\)). Balancing against inward gravity \\(F_{\\mathrm{grav}} = \\frac{G M_{\\mathrm{BH}} m_p}{r^2}\\):</p>
<p>$$ \\frac{L_{\\mathrm{Edd}} \\sigma_T}{4\\pi r^2 c} = \\frac{G M_{\\mathrm{BH}} m_p}{r^2} \\implies \\mathbf{L_{\\mathrm{Edd}} = \\frac{4\\pi G M_{\\mathrm{BH}} m_p c}{\\sigma_T}} $$</p>
<p>Evaluating numerically:</p>
<p>$$ L_{\\mathrm{Edd}} = \\frac{4\\pi(6.674 \\times 10^{-11})(5.967 \\times 10^{38})(1.673 \\times 10^{-27})(2.998 \\times 10^8)}{6.652 \\times 10^{-29}} \\approx \\mathbf{3.77 \\times 10^{39}\\text{ W}} \\approx \\mathbf{9.86 \\times 10^{12}\\,L_\\odot} $$</p>
<p>$$ L_{\\mathrm{bol}} = 0.400\\,L_{\\mathrm{Edd}} \\approx \\mathbf{1.51 \\times 10^{39}\\text{ W}} \\approx \\mathbf{3.94 \\times 10^{12}\\,L_\\odot} $$</p>

<p><strong>(c) Mass Accretion Rate \\(\\dot{M}\\) (2.0 points):</strong></p>
<p>$$ \\dot{M} = \\frac{L_{\\mathrm{bol}}}{\\eta c^2} = \\frac{1.509 \\times 10^{39}\\text{ W}}{0.100 \\times (2.998 \\times 10^8\\ \\mathrm{m\\,s^{-1}})^2} \\approx \\mathbf{1.68 \\times 10^{23}\\ \\mathrm{kg\\,s^{-1}}} \\approx \\mathbf{2.67\\,M_\\odot\\,\\mathrm{yr^{-1}}} $$</p>

<p><strong>(d) Inner Disk Blackbody Temperature &amp; Peak Wavelength (2.5 points):</strong><br>
With \\(R_{\\mathrm{in}} = 3R_S = 2.659 \\times 10^{12}\\text{ m}\\) and radiating area \\(A = 8\\pi R_{\\mathrm{in}}^2 \\approx 1.777 \\times 10^{26}\\ \\mathrm{m^2}\\):</p>
<p>$$ T_{\\mathrm{eff}} = \\left(\\frac{L_{\\mathrm{bol}}}{8\\pi R_{\\mathrm{in}}^2 \\sigma_{\\mathrm{SB}}}\\right)^{1/4} = \\left(\\frac{1.509 \\times 10^{39}}{(1.777 \\times 10^{26})(5.670 \\times 10^{-8})}\\right)^{1/4} \\approx \\mathbf{1.11 \\times 10^5\\text{ K}} $$</p>
<p>By Wien's Displacement Law (\\(b = 2.898 \\times 10^{-3}\\ \\mathrm{m\\,K}\\)):</p>
<p>$$ \\lambda_{\\max} = \\frac{b}{T_{\\mathrm{eff}}} = \\frac{2.898 \\times 10^{-3}}{1.106 \\times 10^5} \\approx \\mathbf{26.2\\text{ nm}} \\quad (\\text{extreme ultraviolet, } \\text{EUV}) $$</p>

<p><strong>(e) Salpeter Growth Timescale \\(\\tau_{\\mathrm{Sal}}\\) (1.5 points):</strong><br>
At the Eddington limit, \\(L_{\\mathrm{Edd}} = \\eta \\dot{M}_{\\mathrm{Edd}} c^2\\) and \\(\\dot{M}_{\\mathrm{BH}} = (1 - \\eta)\\dot{M}_{\\mathrm{Edd}} = \\frac{1 - \\eta}{\\eta}\\frac{L_{\\mathrm{Edd}}}{c^2}\\), yielding a mass-independent \\(e\\)-folding time:</p>
<p>$$ \\tau_{\\mathrm{Sal}} = \\frac{M_{\\mathrm{BH}}}{\\dot{M}_{\\mathrm{BH}}} = \\left(\\frac{\\eta}{1 - \\eta}\\right)\\frac{\\sigma_T c}{4\\pi G m_p} \\approx \\mathbf{50.0\\text{ Myr}} \\quad (\\text{or } \\mathbf{45.0\\text{ Myr}}\\text{ without the }(1-\\eta)\\text{ factor}) $$</p>`
    },

    // Day 19 — 06.11.2026 (2026-W45)
    "2026-11-06": {
        type: "potd",
        date: "2026-11-06",
        startDate: "2026-11-06",
        endDate: "2026-11-06",
        isoWeek: "2026-W45",
        monthKey: "2026-11",
        uniqueId: "potd_2026_11_06",
        dayNumber: 19,
        scheduledDate: "06.11.2026",
        points: 10.0,
        title: "The Strömgren Sphere and Jeans Collapse of an H II Region",
        author: "Matei",
        module: "T6 · Interstellar Medium & Star Formation",
        difficultyClass: "medium",
        difficultyText: "3.2 / 10.0",
        description: `<p>A young O5 main-sequence star is born inside a homogeneous, isothermal interstellar cloud of pure neutral atomic hydrogen at temperature \\(T_{\\mathrm{cloud}} = 50.0\\text{ K}\\) and number density \\(n_H = 200\\ \\mathrm{cm^{-3}}\\). The star emits \\(N_{\\mathrm{Ly}} = 3.50 \\times 10^{49}\\ \\mathrm{s^{-1}}\\) Lyman-continuum ionizing photons (\\(h\\nu \\ge 13.6\\text{ eV}\\)), carving out a spherical \\(\\text{H II}\\) region of fully ionized hydrogen (\\(n_e = n_p = n_H = 200\\ \\mathrm{cm^{-3}}\\)) at equilibrium temperature \\(T_{\\mathrm{H\\,II}} = 10,000\\text{ K}\\). The case-B hydrogen recombination coefficient at \\(10,000\\text{ K}\\) is \\(\\alpha_B = 2.60 \\times 10^{-13}\\ \\mathrm{cm^3\\,s^{-1}}\\).</p>
<img src="assets/img/figures/potd/potd_2026_11_06_desc.svg" alt="POTD Day 19 — Strömgren H II Sphere Inside Cold Neutral Cloud" class="user-diagram" onclick="window.openImageModal(this)">
<ol type="a" style="padding-left: 20px; line-height: 1.8;">
    <li>By balancing the stellar photoionization rate against the total recombination rate inside the ionized sphere, derive the formula for the Strömgren radius \\(R_{\\mathrm{St}}\\) and calculate its value in parsecs. <em>(2.5 points)</em></li>
    <li>Calculate the total mass of ionized hydrogen gas \\(M_{\\mathrm{H\\,II}}\\) contained within the Strömgren sphere in solar masses. <em>(2.0 points)</em></li>
    <li>Determine the characteristic recombination timescale \\(t_{\\mathrm{rec}} = \\frac{1}{n_e \\alpha_B}\\) (in years) if the central ionizing star were suddenly extinguished. <em>(1.5 points)</em></li>
    <li>Calculate the ratio of the thermal gas pressure inside the hot ionized \\(\\text{H II}\\) region (\\(\\mu_{\\mathrm{H\\,II}} = 0.50\\)) to that of the surrounding cold neutral cloud (\\(\\mu_{\\mathrm{cloud}} = 1.00\\)), and explain its dynamical consequence. <em>(1.5 points)</em></li>
    <li>For the cold neutral cloud (\\(T_{\\mathrm{cloud}} = 50.0\\text{ K},\\ n_H = 200\\ \\mathrm{cm^{-3}}\\)), calculate the isothermal sound speed \\(c_s = \\sqrt{\\frac{k_B T_{\\mathrm{cloud}}}{m_H}}\\), the gravitational free-fall time \\(t_{\\mathrm{ff}} = \\sqrt{\\frac{3\\pi}{32 G \\rho_0}}\\) (in \\(\\text{Myr}\\)), and the Jeans mass \\(M_J = \\frac{\\pi}{6}\\rho_0\\left(\\frac{\\pi c_s^2}{G \\rho_0}\\right)^{3/2}\\) (in solar masses). <em>(2.5 points)</em></li>
</ol>`,
        solutionHtml: `<img src="assets/img/figures/potd/potd_2026_11_06_sol.svg" alt="POTD Day 19 Solution — Strömgren Radius, 400x Pressure Jump & Jeans Mass" class="user-diagram" onclick="window.openImageModal(this)">

<p><strong>(a) Strömgren Radius \\(R_{\\mathrm{St}}\\) (2.5 points):</strong><br>
In ionization equilibrium, the recombination rate per unit volume is \\(n_e n_p \\alpha_B = n_H^2 \\alpha_B\\). Equating the total recombinations in the sphere to \\(N_{\\mathrm{Ly}}\\):</p>
<p>$$ \\frac{4}{3}\\pi R_{\\mathrm{St}}^3 n_H^2 \\alpha_B = N_{\\mathrm{Ly}} \\implies \\mathbf{R_{\\mathrm{St}} = \\left(\\frac{3 N_{\\mathrm{Ly}}}{4\\pi n_H^2 \\alpha_B}\\right)^{1/3}} $$</p>
<p>Substituting \\(N_{\\mathrm{Ly}} = 3.50 \\times 10^{49}\\ \\mathrm{s^{-1}}\\), \\(n_H = 200\\ \\mathrm{cm^{-3}}\\), and \\(\\alpha_B = 2.60 \\times 10^{-13}\\ \\mathrm{cm^3\\,s^{-1}}\\):</p>
<p>$$ R_{\\mathrm{St}} = \\left(\\frac{3(3.50 \\times 10^{49})}{4\\pi(200)^2(2.60 \\times 10^{-13})}\\right)^{1/3} \\approx 9.296 \\times 10^{18}\\text{ cm} = 9.296 \\times 10^{16}\\text{ m} \\approx \\mathbf{3.01\\text{ pc}} $$</p>

<p><strong>(b) Mass of Ionized Gas \\(M_{\\mathrm{H\\,II}}\\) (2.0 points):</strong><br>
The mass density is \\(\\rho_0 = n_H m_H = (2.00 \\times 10^8\\ \\mathrm{m^{-3}})(1.6736 \\times 10^{-27}\\text{ kg}) = 3.347 \\times 10^{-19}\\ \\mathrm{kg\\,m^{-3}}\\). Thus:</p>
<p>$$ M_{\\mathrm{H\\,II}} = \\frac{4}{3}\\pi R_{\\mathrm{St}}^3 \\rho_0 = \\frac{N_{\\mathrm{Ly}} m_H}{n_H \\alpha_B} \\approx 1.126 \\times 10^{33}\\text{ kg} \\approx \\mathbf{566\\,M_\\odot} $$</p>

<p><strong>(c) Characteristic Recombination Timescale \\(t_{\\mathrm{rec}}\\) (1.5 points):</strong></p>
<p>$$ t_{\\mathrm{rec}} = \\frac{1}{n_e \\alpha_B} = \\frac{1}{(200\\ \\mathrm{cm^{-3}})(2.60 \\times 10^{-13}\\ \\mathrm{cm^3\\,s^{-1}})} \\approx 1.923 \\times 10^{10}\\text{ s} \\approx \\mathbf{609\\text{ years}} $$</p>

<p><strong>(d) Thermal Overpressure Ratio &amp; Dynamical Expansion (1.5 points):</strong><br>
Because each ionized hydrogen atom yields two free particles (\\(e^- + p^+\\)), \\(P_{\\mathrm{H\\,II}} = 2 n_H k_B T_{\\mathrm{H\\,II}}\\) while \\(P_{\\mathrm{cloud}} = n_H k_B T_{\\mathrm{cloud}}\\):</p>
<p>$$ \\frac{P_{\\mathrm{H\\,II}}}{P_{\\mathrm{cloud}}} = \\frac{2 T_{\\mathrm{H\\,II}}}{T_{\\mathrm{cloud}}} = \\frac{2(10,000\\text{ K})}{50.0\\text{ K}} = \\mathbf{400} $$</p>
<p>This \\(400\\text{-fold}\\) overpressure drives a supersonic ionization-shock front outward into the ambient neutral cloud, causing the \\(\\text{H II}\\) region to expand dynamically and compress the surrounding gas.</p>

<p><strong>(e) Sound Speed, Free-Fall Time &amp; Jeans Mass of the Cold Cloud (2.5 points):</strong></p>
<ul>
    <li><strong>Isothermal Sound Speed:</strong>
    $$ c_s = \\sqrt{\\frac{k_B T_{\\mathrm{cloud}}}{m_H}} = \\sqrt{\\frac{(1.3806 \\times 10^{-23})(50.0)}{1.6736 \\times 10^{-27}}} \\approx \\mathbf{642\\ \\mathrm{m\\,s^{-1}}} $$</li>
    <li><strong>Gravitational Free-Fall Time:</strong>
    $$ t_{\\mathrm{ff}} = \\sqrt{\\frac{3\\pi}{32 G \\rho_0}} = \\sqrt{\\frac{3\\pi}{32(6.674 \\times 10^{-11})(3.347 \\times 10^{-19})}} \\approx 1.148 \\times 10^{14}\\text{ s} \\approx \\mathbf{3.64\\text{ Myr}} $$</li>
    <li><strong>Jeans Length &amp; Jeans Mass:</strong>
    With \\(\\lambda_J = \\sqrt{\\frac{\\pi c_s^2}{G \\rho_0}} \\approx 2.409 \\times 10^{17}\\text{ m} \\approx 7.81\\text{ pc}\\):
    $$ M_J = \\frac{\\pi}{6}\\rho_0 \\lambda_J^3 \\approx 2.448 \\times 10^{33}\\text{ kg} \\approx \\mathbf{1230\\,M_\\odot} $$</li>
</ul>`
    },

    // Day 20 — 07.11.2026 (2026-W45)
    "2026-11-07": {
        type: "potd",
        date: "2026-11-07",
        startDate: "2026-11-07",
        endDate: "2026-11-07",
        isoWeek: "2026-W45",
        monthKey: "2026-11",
        uniqueId: "potd_2026_11_07",
        dayNumber: 20,
        scheduledDate: "07.11.2026",
        points: 10.0,
        title: "Designing a Cassegrain Observatory: Plate Scale, Resolution, and SNR",
        author: "Matei",
        module: "T3 · Astronomical Instrumentation & Photometry",
        difficultyClass: "easy",
        difficultyText: "2.8 / 10.0",
        description: `<p>An astronomical observatory operates a classical Cassegrain reflecting telescope with primary mirror diameter \\(D = 0.800\\text{ m}\\) and effective focal ratio \\(f/10.0\\). A convex secondary mirror of diameter \\(d_{\\mathrm{sec}} = 0.200\\text{ m}\\) obstructs the center of the entrance pupil. At the Cassegrain focus sits a cooled CCD detector with a \\(4096 \\times 4096\\) array of square pixels, each of side length \\(p = 9.00\\ \\mu\\text{m}\\). Observations are performed in the Johnson \\(V\\) band (\\(\\lambda_0 = 550\\text{ nm}\\)).</p>
<img src="assets/img/figures/potd/potd_2026_11_07_desc.svg" alt="POTD Day 20 — Classical Cassegrain Reflecting Telescope Optics" class="user-diagram" onclick="window.openImageModal(this)">
<ol type="a" style="padding-left: 20px; line-height: 1.8;">
    <li>Determine the effective focal length \\(F\\) of the telescope, the focal-plane plate scale \\(s\\) (in \\(\\mathrm{arcsec\\,mm^{-1}}\\) and \\(\\mathrm{arcsec\\,pixel^{-1}}\\)), and the total angular field of view (in arcminutes) of the CCD sensor. <em>(2.5 points)</em></li>
    <li>Calculate the theoretical Rayleigh diffraction limit \\(\\theta_R = 1.22\\frac{\\lambda_0}{D}\\) in arcseconds. Given a local atmospheric seeing disk of \\(\\theta_{\\mathrm{see}} = 1.40''\\) (FWHM), state whether the system is diffraction-limited or seeing-limited and calculate how many pixels span the seeing FWHM. <em>(2.0 points)</em></li>
    <li>Calculate the unobstructed effective light-collecting area \\(A_{\\mathrm{eff}}\\) (in \\(\\mathrm{m^2}\\)) and the percentage of incident light blocked by the secondary mirror. <em>(1.5 points)</em></li>
    <li>For visual observation, the CCD is replaced by an eyepiece of focal length \\(f_{\\mathrm{ep}} = 25.0\\text{ mm}\\) and apparent field of view \\(\\mathrm{AFOV} = 68.0^\\circ\\). Calculate the magnification \\(M\\), the exit pupil diameter \\(d_{\\mathrm{exit}}\\), and the true field of view \\(\\mathrm{TFOV}\\). <em>(2.0 points)</em></li>
    <li>In a \\(t = 300\\text{ s}\\) CCD integration, a target star produces a net count rate of \\(\\dot{N}_\\star = 18.0\\ \\mathrm{e^-\\,s^{-1}}\\) summed over a photometric aperture of \\(n_{\\mathrm{pix}} = 25\\text{ pixels}\\). The sky background rate is \\(\\dot{B} = 12.0\\ \\mathrm{e^-\\,s^{-1}\\,pixel^{-1}}\\), the dark current rate is \\(\\dot{D} = 0.050\\ \\mathrm{e^-\\,s^{-1}\\,pixel^{-1}}\\), and the RMS readout noise is \\(R = 5.00\\ \\mathrm{e^-\\,pixel^{-1}}\\). Calculate the resulting signal-to-noise ratio \\(\\mathrm{SNR}\\). <em>(2.0 points)</em></li>
</ol>`,
        solutionHtml: `<img src="assets/img/figures/potd/potd_2026_11_07_sol.svg" alt="POTD Day 20 Solution — Annular Collecting Aperture & CCD SNR Curve" class="user-diagram" onclick="window.openImageModal(this)">

<p><strong>(a) Effective Focal Length, Plate Scale &amp; CCD Field of View (2.5 points):</strong><br>
For aperture \\(D = 0.800\\text{ m}\\) at \\(f/10.0\\), the effective focal length is:</p>
<p>$$ F = 10.0 \\times 0.800\\text{ m} = \\mathbf{8.00\\text{ m}} = 8000\\text{ mm} $$</p>
<p>The focal-plane plate scale is:</p>
<p>$$ s = \\frac{206,264.8''}{F\\,[\\text{mm}]} = \\frac{206,264.8''}{8000\\text{ mm}} \\approx \\mathbf{25.78\\ \\mathrm{arcsec\\,mm^{-1}}} $$</p>
<p>For a pixel pitch of \\(p = 9.00 \\times 10^{-3}\\text{ mm}\\), the angular scale per pixel and total sensor field of view are:</p>
<p>$$ s_{\\mathrm{px}} = 25.783''\\,\\mathrm{mm^{-1}} \\times 0.00900\\text{ mm} \\approx \\mathbf{0.2320\\ \\mathrm{arcsec\\,pixel^{-1}}} $$</p>
<p>$$ \\mathrm{FOV} = 4096 \\times 0.2320'' = 950.5'' \\approx \\mathbf{15.84' \\times 15.84'} $$</p>

<p><strong>(b) Rayleigh Diffraction Limit &amp; Seeing Sampling (2.0 points):</strong></p>
<p>$$ \\theta_R = 1.22\\frac{\\lambda_0}{D} = 1.22\\frac{550 \\times 10^{-9}\\text{ m}}{0.800\\text{ m}} \\times 206,264.8'' \\approx \\mathbf{0.173''} $$</p>
<p>Because \\(\\theta_{\\mathrm{see}} = 1.40'' \\gg \\theta_R = 0.173''\\), the ground-based observations are <strong>seeing-limited</strong>. The stellar FWHM spans:</p>
<p>$$ N_{\\mathrm{FWHM}} = \\frac{\\theta_{\\mathrm{see}}}{s_{\\mathrm{px}}} = \\frac{1.40''}{0.2320''\\,\\mathrm{px^{-1}}} \\approx \\mathbf{6.03\\text{ pixels}} \\quad (\\text{well-sampled above the Nyquist criterion}) $$</p>

<p><strong>(c) Effective Light-Collecting Area &amp; Central Obstruction Loss (1.5 points):</strong></p>
<p>$$ A_{\\mathrm{eff}} = \\frac{\\pi}{4}\\left(D^2 - d_{\\mathrm{sec}}^2\\right) = \\frac{\\pi}{4}\\left(0.800^2 - 0.200^2\\right) = \\frac{\\pi}{4}(0.600) \\approx \\mathbf{0.471\\ \\mathrm{m^2}} $$</p>
<p>$$ \\text{Obstruction Loss} = \\left(\\frac{d_{\\mathrm{sec}}}{D}\\right)^2 \\times 100\\% = \\left(\\frac{0.200}{0.800}\\right)^2 \\times 100\\% = \\mathbf{6.25\\%} $$</p>

<p><strong>(d) Visual Mode: Magnification, Exit Pupil &amp; True FOV (2.0 points):</strong></p>
<p>$$ M = \\frac{F}{f_{\\mathrm{ep}}} = \\frac{8000\\text{ mm}}{25.0\\text{ mm}} = \\mathbf{320\\times} $$</p>
<p>$$ d_{\\mathrm{exit}} = \\frac{D}{M} = \\frac{800\\text{ mm}}{320} = \\mathbf{2.50\\text{ mm}}, \\qquad \\mathrm{TFOV} = \\frac{\\mathrm{AFOV}}{M} = \\frac{68.0^\\circ}{320} = \\mathbf{0.2125^\\circ} = \\mathbf{12.75'} $$</p>

<p><strong>(e) CCD Photometric Signal-to-Noise Ratio (2.0 points):</strong><br>
In exposure time \\(t = 300\\text{ s}\\), the total stellar signal is \\(S = \\dot{N}_\\star t = 18.0 \\times 300 = 5400\\ \\mathrm{e^-}\\). By the standard CCD noise equation across \\(n_{\\mathrm{pix}} = 25\\text{ pixels}\\):</p>
<p>$$ \\mathrm{SNR} = \\frac{\\dot{N}_\\star t}{\\sqrt{\\dot{N}_\\star t + n_{\\mathrm{pix}}\\left(\\dot{B} t + \\dot{D} t + R^2\\right)}} = \\frac{5400}{\\sqrt{5400 + 25\\big(12.0(300) + 0.050(300) + 5.00^2\\big)}} $$</p>
<p>$$ \\mathrm{SNR} = \\frac{5400}{\\sqrt{5400 + 25(3600 + 15 + 25)}} = \\frac{5400}{\\sqrt{5400 + 91,000}} = \\frac{5400}{\\sqrt{96,400}} \\approx \\frac{5400}{310.48} \\approx \\mathbf{17.4} $$</p>`
    },

    // Day 21 — 08.11.2026 (2026-W45)
    "2026-11-08": {
        type: "potd",
        date: "2026-11-08",
        startDate: "2026-11-08",
        endDate: "2026-11-08",
        isoWeek: "2026-W45",
        monthKey: "2026-11",
        uniqueId: "potd_2026_11_08",
        dayNumber: 21,
        scheduledDate: "08.11.2026",
        points: 10.0,
        title: "The MACHO Microlensing Event",
        author: "Xavier",
        module: "T8 · Stellar Remnants & Gravitational Lensing",
        difficultyClass: "easy",
        difficultyText: "3.4 / 10.0",
        description: `<p>Astronomers are monitoring a gravitational microlensing event caused by a Massive Compact Halo Object (MACHO) passing in front of a background star. The lens (MACHO) has mass \\(M = 0.50\\,M_\\odot\\) and is located at a distance \\(D_L = 4.0\\text{ kpc}\\) from Earth. The background source star is at \\(D_S = 8.0\\text{ kpc}\\). The lens has a transverse velocity relative to the line of sight of \\(v_\\perp = 150\\ \\mathrm{km\\,s^{-1}}\\).</p>
<p>You may assume the source and lens are point masses, the source is much brighter than the lens, and we are in the weak-field limit. Use \\(G = 6.674 \\times 10^{-11}\\ \\mathrm{m^3\\,kg^{-1}\\,s^{-2}}\\), \\(c = 2.998 \\times 10^8\\ \\mathrm{m\\,s^{-1}}\\), \\(M_\\odot = 1.989 \\times 10^{30}\\text{ kg}\\), \\(1\\text{ kpc} = 3.086 \\times 10^{19}\\text{ m}\\), \\(1\\text{ AU} = 1.496 \\times 10^{11}\\text{ m}\\), and \\(1\\text{ day} = 86,400\\text{ s}\\).</p>
<img src="assets/img/figures/potd/potd_2026_11_08_desc.svg" alt="POTD Day 21 — Sky-Plane Gravitational Microlensing Geometry" class="user-diagram" onclick="window.openImageModal(this)">
<ol type="a" style="padding-left: 20px; line-height: 1.8;">
    <li>Derive the physical Einstein radius \\(R_E\\) in the lens plane and calculate its numerical value in Astronomical Units (\\(\\text{AU}\\)). <em>(2.5 points)</em></li>
    <li>Define the dimensionless impact parameter \\(u(t) = b(t) / R_E\\). If the minimum impact parameter at closest approach is \\(u_0 = 0.20\\), write the expression for \\(u(t)\\) in terms of the Einstein crossing time \\(t_E = R_E / v_\\perp\\), and calculate \\(t_E\\) in days. <em>(2.5 points)</em></li>
    <li>The total flux magnification of the background star is given by Paczyński's formula:
    $$ A(u) = \\frac{u^2 + 2}{u\\sqrt{u^2 + 4}} $$
    Calculate the peak magnification \\(A_{\\max}\\) of this event. <em>(2.5 points)</em></li>
    <li>The event is considered "highly magnified" when \\(A \\ge 2.0\\). Determine the total duration \\(\\Delta t\\) (in days) during which the event remains highly magnified. <em>(2.5 points)</em></li>
</ol>`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 16px;">Concept: Weak-field gravitational microlensing, physical Einstein radius, rectilinear sky-plane trajectory, and inversion of the Paczyński light-curve magnification formula.</p>

<img src="assets/img/figures/potd/potd_2026_11_08_sol.svg" alt="POTD Day 21 Solution — Exact Paczyński Microlensing Light Curve" class="user-diagram" onclick="window.openImageModal(this)">

<p><strong>(a) Physical Einstein Radius \\(R_E\\) in the Lens Plane (2.5 points):</strong><br>
From the weak-field deflection angle \\(\\alpha = \\frac{4GM}{c^2 b}\\) and Euclidean small-angle lens geometry \\(\\theta_E = \\sqrt{\\frac{4GM}{c^2}\\frac{D_{LS}}{D_L D_S}}\\), the physical radius in the lens plane is \\(R_E = D_L \\theta_E\\):</p>
<p>$$ R_E = \\sqrt{\\frac{4GM}{c^2}\\frac{D_L D_{LS}}{D_S}} $$</p>
<p>With \\(D_{LS} = D_S - D_L = 8.0 - 4.0 = 4.0\\text{ kpc}\\), we first evaluate the gravitational prefactor and distance combination:</p>
<p>$$ \\frac{4GM}{c^2} = \\frac{4(6.674 \\times 10^{-11})(0.50 \\times 1.989 \\times 10^{30})}{(2.998 \\times 10^8)^2} \\approx 2953.8\\text{ m} $$</p>
<p>$$ \\frac{D_L D_{LS}}{D_S} = \\frac{(4.0\\text{ kpc})(4.0\\text{ kpc})}{8.0\\text{ kpc}} = 2.0\\text{ kpc} = 2.0 \\times 3.086 \\times 10^{19}\\text{ m} = 6.172 \\times 10^{19}\\text{ m} $$</p>
<p>Substituting into \\(R_E\\) and converting to Astronomical Units:</p>
<p>$$ R_E = \\sqrt{(2953.8\\text{ m})(6.172 \\times 10^{19}\\text{ m})} = \\sqrt{1.823 \\times 10^{23}\\ \\mathrm{m^2}} \\approx 4.270 \\times 10^{11}\\text{ m} \\approx \\mathbf{2.85\\text{ AU}} $$</p>

<p><strong>(b) Dimensionless Impact Parameter \\(u(t)\\) &amp; Einstein Crossing Time \\(t_E\\) (2.5 points):</strong><br>
Taking \\(t = 0\\) at the instant of closest approach \\(b_{\\min} = u_0 R_E\\), the Pythagorean distance along the uniform rectilinear relative trajectory \\(b(t) = \\sqrt{b_{\\min}^2 + (v_\\perp t)^2}\\) normalized by \\(R_E\\) is:</p>
<p>$$ u(t) = \\mathbf{\\sqrt{u_0^2 + \\left(\\frac{t}{t_E}\\right)^2}} $$</p>
<p>Evaluating the Einstein radius crossing time \\(t_E = R_E / v_\\perp\\) for \\(v_\\perp = 150\\ \\mathrm{km\\,s^{-1}} = 1.50 \\times 10^5\\ \\mathrm{m\\,s^{-1}}\\):</p>
<p>$$ t_E = \\frac{4.270 \\times 10^{11}\\text{ m}}{1.50 \\times 10^5\\ \\mathrm{m\\,s^{-1}}} \\approx 2.847 \\times 10^6\\text{ s} = \\frac{2.847 \\times 10^6}{86,400}\\text{ days} \\approx \\mathbf{32.9\\text{ days}} $$</p>

<p><strong>(c) Peak Magnification \\(A_{\\max}\\) (2.5 points):</strong><br>
Maximum magnification occurs at closest approach (\\(t = 0,\\ u = u_0 = 0.20\\)):</p>
<p>$$ A_{\\max} = \\frac{u_0^2 + 2}{u_0\\sqrt{u_0^2 + 4}} = \\frac{(0.20)^2 + 2}{0.20\\sqrt{(0.20)^2 + 4}} = \\frac{2.04}{0.20\\sqrt{4.04}} \\approx \\frac{2.04}{0.4020} \\approx \\mathbf{5.08} $$</p>

<p><strong>(d) Duration of High Magnification (\\(A \\ge 2.0\\)) (2.5 points):</strong><br>
Setting \\(A(u) = 2.0\\) and squaring both sides:</p>
<p>$$ \\frac{u^2 + 2}{u\\sqrt{u^2 + 4}} = 2 \\implies (u^2 + 2)^2 = 4u^2(u^2 + 4) \\implies 3u^4 + 12u^2 - 4 = 0 $$</p>
<p>Solving the quadratic in \\(x = u^2 > 0\\):</p>
<p>$$ u^2 = \\frac{-12 + \\sqrt{144 - 4(3)(-4)}}{6} = \\frac{-12 + \\sqrt{192}}{6} = 2\\left(\\frac{2}{\\sqrt{3}} - 1\\right) \\approx 0.30940 \\implies u \\approx 0.5562 $$</p>
<p>Substituting \\(u^2 = 0.30940\\) and \\(u_0^2 = 0.0400\\) into \\(u(t)^2 = u_0^2 + (t / t_E)^2\\):</p>
<p>$$ \\left(\\frac{t}{t_E}\\right)^2 = 0.30940 - 0.0400 = 0.26940 \\implies \\frac{t}{t_E} = \\pm 0.5190 $$</p>
<p>The total duration spent above \\(A = 2.0\\) is symmetric around \\(t = 0\\):</p>
<p>$$ \\Delta t = 2|t| = 2(0.5190)\\,t_E = 1.038\\,t_E \\approx 1.038 \\times 32.95\\text{ days} \\approx \\mathbf{34.2\\text{ days}} $$</p>`
    },

    // Day 22 — 09.11.2026 (2026-W46)
    "2026-11-09": {
        type: "potd",
        date: "2026-11-09",
        startDate: "2026-11-09",
        endDate: "2026-11-09",
        isoWeek: "2026-W46",
        monthKey: "2026-11",
        uniqueId: "potd_2026_11_09",
        dayNumber: 22,
        scheduledDate: "09.11.2026",
        points: 10.0,
        title: "The Braking of the Crab Pulsar: Magnetic Dipoles and Nebular Power",
        author: "Matei",
        module: "T8 · Neutron Stars & Pulsar Electrodynamics",
        difficultyClass: "medium",
        difficultyText: "3.8 / 10.0",
        description: `<p>A rotation-powered radio and X-ray pulsar at the center of a young supernova remnant is modeled as a uniform sphere of mass \\(M = 1.40\\,M_\\odot\\) and radius \\(R = 10.0\\text{ km}\\). Pulse-timing observations in the year 2026 measure a rotation period of \\(P = 33.1\\text{ ms}\\) and a steady spin-down rate of \\(\\dot{P} = 4.21 \\times 10^{-13}\\ \\mathrm{s\\,s^{-1}}\\). Surrounding the pulsar is a synchrotron plerion nebula whose total bolometric luminosity is \\(L_{\\mathrm{neb}} = 1.00 \\times 10^{31}\\text{ W}\\). Use \\(M_\\odot = 1.989 \\times 10^{30}\\text{ kg}\\), \\(L_\\odot = 3.828 \\times 10^{26}\\text{ W}\\), \\(\\mu_0 = 4\\pi \\times 10^{-7}\\ \\mathrm{N\\,A^{-2}}\\), and \\(1\\text{ yr} = 3.1558 \\times 10^7\\text{ s}\\).</p>
<img src="assets/img/figures/potd/potd_2026_11_09_desc.svg" alt="POTD Day 22 — Oblique Magnetic Dipole Pulsar Geometry" class="user-diagram" onclick="window.openImageModal(this)">
<ol type="a" style="padding-left: 20px; line-height: 1.8;">
    <li>Calculate the pulsar's moment of inertia \\(I = \\frac{2}{5}MR^2\\), its current rotational kinetic energy \\(E_{\\mathrm{rot}}\\), and the theoretical minimum rotation period \\(P_{\\min}\\) before centrifugal forces at the equator exceed surface gravity. <em>(2.0 points)</em></li>
    <li>Derive the expression for the rotational spin-down power \\(L_{\\mathrm{sd}} = -\\dot{E}_{\\mathrm{rot}}\\) in terms of \\(I, P\\), and \\(\\dot{P}\\). Calculate \\(L_{\\mathrm{sd}}\\) in Watts and solar luminosities, and determine the percentage of the pulsar's spin-down power that is converted into the radiation of the surrounding nebula. <em>(2.5 points)</em></li>
    <li>Assuming the spin-down is driven entirely by vacuum magnetic dipole radiation from an orthogonal rotator (magnetic inclination \\(\\alpha = 90^\\circ\\)):
    $$ L_{\\mathrm{dip}} = \\frac{2\\pi^4 B_p^2 R^6 \\sin^2\\alpha}{3 \\mu_0 c^3 P^4} $$
    calculate the polar surface magnetic field strength \\(B_p\\) in Tesla (\\(\\text{T}\\)) and in Gauss (\\(1\\text{ T} = 10^4\\text{ G}\\)). <em>(2.5 points)</em></li>
    <li>For pure magnetic dipole braking where the angular velocity obeys \\(\\dot{\\Omega} = -k\\Omega^3\\), integrate the spin-down law from birth (period \\(P_0\\) at \\(t = 0\\)) to the present epoch \\(t\\) to show that \\(t = \\frac{P}{2\\dot{P}}\\left[1 - \\left(\\frac{P_0}{P}\\right)^2\\right]\\). Calculate the characteristic age \\(\\tau_c = \\frac{P}{2\\dot{P}}\\) in years, and given that the historical supernova was observed in \\(1054\\text{ AD}\\) (\\(t = 972\\text{ years}\\) before 2026), determine the pulsar's initial birth period \\(P_0\\) in milliseconds. <em>(3.0 points)</em></li>
</ol>`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 16px;">Concept: Neutron star rotational energetics, centrifugal break-up limit, magneto-dipole spin-down torque, and pulsar characteristic age vs. true chronological age.</p>

<img src="assets/img/figures/potd/potd_2026_11_09_sol.svg" alt="POTD Day 22 Solution — Magneto-Dipole Spin-Down & Birth Period" class="user-diagram" onclick="window.openImageModal(this)">

<p><strong>(a) Moment of Inertia, Rotational Energy &amp; Centrifugal Break-up Period (2.0 points):</strong><br>
With \\(M = 1.40 \\times 1.989 \\times 10^{30}\\text{ kg} = 2.785 \\times 10^{30}\\text{ kg}\\) and \\(R = 1.00 \\times 10^4\\text{ m}\\):</p>
<p>$$ I = \\frac{2}{5}MR^2 = 0.4(2.785 \\times 10^{30}\\text{ kg})(1.00 \\times 10^4\\text{ m})^2 \\approx \\mathbf{1.114 \\times 10^{38}\\ \\mathrm{kg\\,m^2}} $$</p>
<p>At angular frequency \\(\\Omega = \\frac{2\\pi}{P} = \\frac{2\\pi}{0.0331\\text{ s}} \\approx 189.82\\ \\mathrm{rad\\,s^{-1}}\\), the stored rotational kinetic energy is:</p>
<p>$$ E_{\\mathrm{rot}} = \\frac{1}{2}I\\Omega^2 = \\frac{2\\pi^2 I}{P^2} = \\frac{1}{2}(1.114 \\times 10^{38})(189.82)^2 \\approx \\mathbf{2.01 \\times 10^{42}\\text{ J}} $$</p>
<p>Equating equatorial centripetal acceleration to surface gravity \\(\\Omega_{\\max}^2 R = \\frac{GM}{R^2}\\) gives the minimum shedding period:</p>
<p>$$ P_{\\min} = 2\\pi\\sqrt{\\frac{R^3}{GM}} = 2\\pi\\sqrt{\\frac{(1.00 \\times 10^4)^3}{(6.674 \\times 10^{-11})(2.785 \\times 10^{30})}} \\approx 4.61 \\times 10^{-4}\\text{ s} = \\mathbf{0.461\\text{ ms}} $$</p>

<p><strong>(b) Spin-Down Luminosity &amp; Nebular Power Efficiency (2.5 points):</strong><br>
Differentiating \\(E_{\\mathrm{rot}} = \\frac{2\\pi^2 I}{P^2}\\) with respect to time yields the spin-down power:</p>
<p>$$ L_{\\mathrm{sd}} = -\\frac{dE_{\\mathrm{rot}}}{dt} = \\mathbf{\\frac{4\\pi^2 I \\dot{P}}{P^3}} $$</p>
<p>Substituting the numerical values:</p>
<p>$$ L_{\\mathrm{sd}} = \\frac{4\\pi^2(1.114 \\times 10^{38}\\ \\mathrm{kg\\,m^2})(4.21 \\times 10^{-13}\\ \\mathrm{s\\,s^{-1}})}{(0.0331\\text{ s})^3} \\approx \\mathbf{5.10 \\times 10^{31}\\text{ W}} \\approx \\mathbf{1.33 \\times 10^5\\,L_\\odot} $$</p>
<p>The fraction of spin-down power converted into nebular emission is:</p>
<p>$$ \\eta_{\\mathrm{neb}} = \\frac{L_{\\mathrm{neb}}}{L_{\\mathrm{sd}}} \\times 100\\% = \\frac{1.00 \\times 10^{31}\\text{ W}}{5.105 \\times 10^{31}\\text{ W}} \\times 100\\% \\approx \\mathbf{19.6\\%} $$</p>

<p><strong>(c) Polar Surface Magnetic Field \\(B_p\\) (2.5 points):</strong><br>
Equating \\(L_{\\mathrm{dip}} = L_{\\mathrm{sd}}\\) with \\(\\sin\\alpha = 1\\) and solving for \\(B_p\\):</p>
<p>$$ B_p = \\sqrt{\\frac{3\\mu_0 c^3 I P \\dot{P}}{2\\pi^2 R^6}} = \\sqrt{\\frac{3(4\\pi \\times 10^{-7})(2.998 \\times 10^8)^3(1.114 \\times 10^{38})(0.0331)(4.21 \\times 10^{-13})}{2\\pi^2(1.00 \\times 10^4)^6}} $$</p>
<p>$$ B_p \\approx \\mathbf{8.94 \\times 10^8\\text{ T}} = \\mathbf{8.94 \\times 10^{12}\\text{ G}} $$</p>

<p><strong>(d) Braking Integration, Characteristic Age &amp; Birth Spin Period \\(P_0\\) (3.0 points):</strong><br>
Since \\(\\Omega = 2\\pi / P\\) and \\(\\dot{\\Omega} = -\\frac{2\\pi \\dot{P}}{P^2}\\), the dipole braking law \\(\\dot{\\Omega} = -k\\Omega^3\\) becomes \\(\\frac{\\dot{P}}{P^2} = \\frac{4\\pi^2 k}{P^3} \\implies P\\,\\dot{P} = 4\\pi^2 k = \\text{const.}\\). Integrating \\(P'\\,dP' = (P\\dot{P})\\,dt'\\) from \\(t' = 0\\) (\\(P' = P_0\\)) to \\(t' = t\\) (\\(P' = P\\)):</p>
<p>$$ \\frac{1}{2}\\left(P^2 - P_0^2\\right) = P\\dot{P}\\,t \\implies t = \\frac{P}{2\\dot{P}}\\left[1 - \\left(\\frac{P_0}{P}\\right)^2\\right] $$</p>
<p>In the limit \\(P_0 \\ll P\\), the characteristic spin-down age is:</p>
<p>$$ \\tau_c = \\frac{P}{2\\dot{P}} = \\frac{0.0331\\text{ s}}{2(4.21 \\times 10^{-13}\\ \\mathrm{s\\,s^{-1}})} \\approx 3.931 \\times 10^{10}\\text{ s} \\approx \\mathbf{1246\\text{ years}} $$</p>
<p>Using the known historical age \\(t = 2026 - 1054 = 972\\text{ years}\\), we solve \\(t = \\tau_c\\left[1 - (P_0/P)^2\\right]\\) for the birth period \\(P_0\\):</p>
<p>$$ P_0 = P\\sqrt{1 - \\frac{t}{\\tau_c}} = 33.1\\text{ ms} \\times \\sqrt{1 - \\frac{972}{1245.7}} = 33.1\\text{ ms} \\times \\sqrt{0.2197} \\approx \\mathbf{15.5\\text{ ms}} $$</p>`
    },

    // Day 23 — 10.11.2026 (2026-W46)
    "2026-11-10": {
        type: "potd",
        date: "2026-11-10",
        startDate: "2026-11-10",
        endDate: "2026-11-10",
        isoWeek: "2026-W46",
        monthKey: "2026-11",
        uniqueId: "potd_2026_11_10",
        dayNumber: 23,
        scheduledDate: "10.11.2026",
        points: 10.0,
        title: "The Illusion of Superluminal Quasar Jets",
        author: "Matei",
        module: "T2 & T11 · Special Relativity & Active Galactic Nuclei",
        difficultyClass: "medium",
        difficultyText: "3.9 / 10.0",
        description: `<p>Very Long Baseline Interferometry (VLBI) radio observations of a core-dominated quasar at distance \\(D = 400\\text{ Mpc}\\) reveal a bright plasma knot ejected from the central supermassive black hole. The knot travels along a straight relativistic jet at constant speed \\(v = \\beta c\\) inclined at a small angle \\(\\theta\\) toward the observer's line of sight, exhibiting an apparent proper motion on the sky of \\(\\mu_{\\mathrm{app}} = 1.265\\ \\mathrm{mas\\,yr^{-1}}\\) (milliarcseconds per year). Neglect cosmological redshift corrections to the local geometry and take \\(1\\text{ pc} = 3.0857 \\times 10^{16}\\text{ m}\\), \\(c = 2.9979 \\times 10^8\\ \\mathrm{m\\,s^{-1}}\\), and \\(1\\text{ yr} = 3.1558 \\times 10^7\\text{ s}\\).</p>
<img src="assets/img/figures/potd/potd_2026_11_10_desc.svg" alt="POTD Day 23 — Relativistic Quasar Jet Viewing Geometry" class="user-diagram" onclick="window.openImageModal(this)">
<ol type="a" style="padding-left: 20px; line-height: 1.8;">
    <li>By considering two radio wavefronts emitted by the knot separated by an intrinsic time interval \\(\\Delta t_{\\mathrm{em}}\\) and accounting for the reduced light-travel time as the knot approaches the observer, derive the formula for the dimensionless apparent transverse speed:
    $$ \\beta_{\\mathrm{app}} \\equiv \\frac{v_{\\mathrm{app}}}{c} = \\frac{\\beta\\sin\\theta}{1 - \\beta\\cos\\theta} $$
    and calculate the numerical value of \\(\\beta_{\\mathrm{app}}\\) for this quasar. <em>(3.0 points)</em></li>
    <li>By maximizing \\(\\beta_{\\mathrm{app}}(\\theta)\\) with respect to \\(\\theta\\) at fixed \\(\\beta\\), show that the maximum apparent speed occurs at \\(\\cos\\theta_{\\mathrm{opt}} = \\beta\\) and equals \\(\\beta_{\\mathrm{app,\\max}} = \\beta\\gamma\\) (where \\(\\gamma = (1-\\beta^2)^{-1/2}\\)). Hence determine the minimum intrinsic Lorentz factor \\(\\gamma_{\\min}\\), the minimum speed \\(\\beta_{\\min}\\), and the optimal viewing angle \\(\\theta_{\\mathrm{opt}}\\) required to produce the observed \\(\\beta_{\\mathrm{app}}\\). <em>(2.5 points)</em></li>
    <li>Independent X-ray inverse-Compton constraints show that the true bulk Lorentz factor of the knot is \\(\\gamma = 10.0\\). Calculate the two viewing angles \\(\\theta_1 < \\theta_2\\) consistent with the observed \\(\\beta_{\\mathrm{app}}\\). <em>(2.5 points)</em></li>
    <li>Assuming the jet is oriented at the narrower angle \\(\\theta_1\\), calculate the relativistic Doppler boosting factor \\(\\delta_D = \\frac{1}{\\gamma(1 - \\beta\\cos\\theta_1)}\\) and the apparent flux-density ratio \\(\\frac{F_{\\mathrm{jet}}}{F_{\\mathrm{counter}}} = \\left(\\frac{1 + \\beta\\cos\\theta_1}{1 - \\beta\\cos\\theta_1}\\right)^{3+\\alpha}\\) between the approaching knot and an identical twin knot ejected along the receding counter-jet (with optically thin synchrotron spectral index \\(\\alpha = 0.70\\)). <em>(2.0 points)</em></li>
</ol>`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 16px;">Concept: Kinematic light-travel time illusion in relativistic AGN jets, Lorentz factor optimization, and Doppler beaming asymmetry.</p>

<img src="assets/img/figures/potd/potd_2026_11_10_sol.svg" alt="POTD Day 23 Solution — Superluminal Apparent Speed Curve" class="user-diagram" onclick="window.openImageModal(this)">

<p><strong>(a) Derivation &amp; Calculation of Apparent Transverse Speed \\(\\beta_{\\mathrm{app}}\\) (3.0 points):</strong><br>
In a time interval \\(\\Delta t_{\\mathrm{em}}\\), the knot advances a distance \\(v\\,\\Delta t_{\\mathrm{em}}\\), which has component \\(\\Delta x_\\perp = v\\sin\\theta\\,\\Delta t_{\\mathrm{em}}\\) perpendicular to the line of sight and component \\(\\Delta x_\\parallel = v\\cos\\theta\\,\\Delta t_{\\mathrm{em}}\\) toward the observer. Because the second signal has a shorter propagation path by \\(\\Delta x_\\parallel\\), the arrival time interval measured at Earth is:</p>
<p>$$ \\Delta t_{\\mathrm{obs}} = \\Delta t_{\\mathrm{em}} - \\frac{v\\cos\\theta\\,\\Delta t_{\\mathrm{em}}}{c} = \\Delta t_{\\mathrm{em}}(1 - \\beta\\cos\\theta) $$</p>
<p>Dividing the transverse displacement by \\(c\\,\\Delta t_{\\mathrm{obs}}\\) yields the dimensionless apparent speed:</p>
<p>$$ \\beta_{\\mathrm{app}} = \\frac{\\Delta x_\\perp}{c\\,\\Delta t_{\\mathrm{obs}}} = \\mathbf{\\frac{\\beta\\sin\\theta}{1 - \\beta\\cos\\theta}} $$</p>
<p>With \\(\\mu_{\\mathrm{app}} = 1.265 \\times 10^{-3}\\ \\mathrm{arcsec\\,yr^{-1}} = 6.133 \\times 10^{-9}\\ \\mathrm{rad\\,yr^{-1}}\\) at \\(D = 400\\text{ Mpc} = 1.2343 \\times 10^{25}\\text{ m}\\), the apparent transverse speed is:</p>
<p>$$ v_{\\mathrm{app}} = \\mu_{\\mathrm{app}} D = \\frac{(6.133 \\times 10^{-9}\\text{ rad})(1.2343 \\times 10^{25}\\text{ m})}{3.1558 \\times 10^7\\text{ s}} \\approx 2.398 \\times 10^9\\ \\mathrm{m\\,s^{-1}} \\implies \\beta_{\\mathrm{app}} = \\frac{v_{\\mathrm{app}}}{c} = \\mathbf{8.00} $$</p>

<p><strong>(b) Minimum Lorentz Factor \\(\\gamma_{\\min}\\) &amp; Optimal Viewing Angle \\(\\theta_{\\mathrm{opt}}\\) (2.5 points):</strong><br>
Setting \\(\\frac{d\\beta_{\\mathrm{app}}}{d\\theta} = \\frac{\\beta(\\cos\\theta - \\beta)}{(1 - \\beta\\cos\\theta)^2} = 0\\) gives \\(\\cos\\theta_{\\mathrm{opt}} = \\beta\\) and \\(\\sin\\theta_{\\mathrm{opt}} = \\sqrt{1 - \\beta^2} = \\frac{1}{\\gamma}\\). Substituting back into \\(\\beta_{\\mathrm{app}}\\):</p>
<p>$$ \\beta_{\\mathrm{app,\\max}} = \\frac{\\beta / \\gamma}{1 - \\beta^2} = \\beta\\gamma = \\sqrt{\\gamma^2 - 1} \\implies \\gamma_{\\min} = \\sqrt{1 + \\beta_{\\mathrm{app}}^2} $$</p>
<p>For \\(\\beta_{\\mathrm{app}} = 8.00\\):</p>
<p>$$ \\gamma_{\\min} = \\sqrt{1 + 8.00^2} = \\sqrt{65} \\approx \\mathbf{8.062}, \\qquad \\beta_{\\min} = \\frac{8.00}{\\sqrt{65}} \\approx \\mathbf{0.9923}, \\qquad \\theta_{\\mathrm{opt}} = \\arctan\\!\\left(\\frac{1}{8.00}\\right) \\approx \\mathbf{7.125^\\circ} $$</p>

<p><strong>(c) Viewing Angles \\(\\theta_1, \\theta_2\\) for \\(\\gamma = 10.0\\) (2.5 points):</strong><br>
For \\(\\gamma = 10.0\\), the intrinsic velocity is \\(\\beta = \\sqrt{1 - \\gamma^{-2}} = \\sqrt{0.99} \\approx 0.994987\\). Substituting the half-angle tangent \\(t = \\tan(\\theta/2)\\) into \\(\\beta\\sin\\theta = 8.00(1 - \\beta\\cos\\theta)\\) gives the quadratic equation:</p>
<p>$$ 8.00(1 + \\beta)t^2 - 2\\beta t + 8.00(1 - \\beta) = 0 \\implies 15.9599\\,t^2 - 1.98997\\,t + 0.0401005 = 0 $$</p>
<p>Solving for \\(t\\) yields \\(t_1 = 0.025274\\) and \\(t_2 = 0.099411\\), corresponding to the two viewing angles:</p>
<p>$$ \\theta_1 = 2\\arctan(0.025274) \\approx \\mathbf{2.90^\\circ}, \\qquad \\theta_2 = 2\\arctan(0.099411) \\approx \\mathbf{11.35^\\circ} $$</p>

<p><strong>(d) Doppler Boosting Factor &amp; Jet-to-Counter-Jet Flux Ratio (2.0 points):</strong><br>
At \\(\\theta_1 = 2.896^\\circ\\), \\(\\beta\\cos\\theta_1 = 0.994987\\cos(2.896^\\circ) \\approx 0.993716\\), so \\(1 - \\beta\\cos\\theta_1 = 0.006284\\):</p>
<p>$$ \\delta_D = \\frac{1}{\\gamma(1 - \\beta\\cos\\theta_1)} = \\frac{1}{10.0(0.006284)} \\approx \\mathbf{15.9} $$</p>
<p>With \\(3 + \\alpha = 3.70\\), the flux ratio between the approaching knot and the receding counter-knot (\\(\\theta_{\\mathrm{counter}} = 180^\\circ - \\theta_1\\)) is:</p>
<p>$$ \\frac{F_{\\mathrm{jet}}}{F_{\\mathrm{counter}}} = \\left(\\frac{1 + 0.993716}{0.006284}\\right)^{3.70} = (317.3)^{3.70} \\approx \\mathbf{1.83 \\times 10^9} $$</p>
<p>This extreme relativistic beaming explains why relativistic quasar jets almost always appear one-sided on VLBI maps.</p>`
    },

    // Day 24 — 11.11.2026 (2026-W46)
    "2026-11-11": {
        type: "potd",
        date: "2026-11-11",
        startDate: "2026-11-11",
        endDate: "2026-11-11",
        isoWeek: "2026-W46",
        monthKey: "2026-11",
        uniqueId: "potd_2026_11_11",
        dayNumber: 24,
        scheduledDate: "11.11.2026",
        points: 10.0,
        title: "Poynting–Robertson Drag and Radiation Blowout of Zodiacal Dust",
        author: "Matei",
        module: "T9 & T2 · Solar System Dynamics & Radiation Forces",
        difficultyClass: "medium",
        difficultyText: "4.1 / 10.0",
        description: `<p>Spherical silicate dust grains of material density \\(\\rho_s = 3000\\ \\mathrm{kg\\,m^{-3}}\\) and bond albedo \\(A = 0\\) (perfectly absorbing blackbodies) are released from collisions between main-belt asteroids orbiting a solar-type star of mass \\(M_\\star = 1.00\\,M_\\odot\\) and luminosity \\(L_\\star = 1.00\\,L_\\odot = 3.828 \\times 10^{26}\\text{ W}\\). Use \\(M_\\odot = 1.989 \\times 10^{30}\\text{ kg}\\), \\(1\\text{ AU} = 1.496 \\times 10^{11}\\text{ m}\\), and \\(\\sigma_{\\mathrm{SB}} = 5.670 \\times 10^{-8}\\ \\mathrm{W\\,m^{-2}\\,K^{-4}}\\).</p>
<img src="assets/img/figures/potd/potd_2026_11_11_desc.svg" alt="POTD Day 24 — Radiation Pressure & Poynting–Robertson Aberration Drag" class="user-diagram" onclick="window.openImageModal(this)">
<ol type="a" style="padding-left: 20px; line-height: 1.8;">
    <li>Derive the dimensionless ratio \\(\\beta \\equiv \\frac{F_{\\mathrm{rad}}}{F_{\\mathrm{grav}}}\\) of outward radial radiation-pressure force to inward stellar gravity for a spherical grain of radius \\(s\\). If a parent asteroid moves on a circular orbit of radius \\(r_0\\), show that newly released daughter grains with \\(\\beta \\ge 0.50\\) are immediately blown out of the system on unbound orbits, and calculate the critical blowout radius \\(s_{\\mathrm{blow}}\\) in micrometers (\\(\\mu\\text{m}\\)). <em>(2.5 points)</em></li>
    <li>A larger grain of radius \\(s = 25.0\\ \\mu\\text{m}\\) remains bound on a quasi-circular orbit of radius \\(r\\) and orbital speed \\(v = \\sqrt{G M_\\star / r}\\). Because of stellar aberration at angle \\(\\alpha \\simeq v/c\\), the absorbed and isotropically re-emitted stellar radiation exerts an azimuthal Poynting–Robertson drag force \\(F_{\\mathrm{PR}} = -F_{\\mathrm{rad}}\\frac{v}{c}\\). Equating the torque \\(r F_{\\mathrm{PR}}\\) to the rate of change of orbital angular momentum \\(\\frac{d}{dt}\\left(m\\sqrt{G M_\\star r}\\right)\\), prove that the orbital radius decays at rate:
    $$ \\frac{dr}{dt} = -\\frac{2 G M_\\star \\beta}{c r} $$ <em>(3.0 points)</em></li>
    <li>Calculate the dimensionless parameter \\(\\beta\\) for the \\(s = 25.0\\ \\mu\\text{m}\\) grain, and integrate \\(\\frac{dr}{dt}\\) to determine its Poynting–Robertson inspiral lifetime \\(t_{\\mathrm{PR}}\\) (in years) from the main asteroid belt at \\(r_0 = 2.50\\text{ AU}\\) down to the silicate sublimation zone at \\(r_{\\mathrm{sub}} = 0.050\\text{ AU}\\). <em>(2.5 points)</em></li>
    <li>Calculate the grain's radiative equilibrium temperature \\(T_{\\mathrm{sub}}\\) at \\(r_{\\mathrm{sub}} = 0.050\\text{ AU}\\), and integrate \\(dN_{\\mathrm{rev}} = \\frac{\\Omega}{2\\pi}\\,dt\\) to find the total number of heliocentric revolutions completed by the grain during its inward spiral from \\(r_0\\) to \\(r_{\\mathrm{sub}}\\). <em>(2.0 points)</em></li>
</ol>`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 16px;">Concept: Radiation pressure blowout limit (\\(\\beta = 1/2\\)), relativistic Poynting–Robertson angular momentum drain, and secular dust inspiral.</p>

<img src="assets/img/figures/potd/potd_2026_11_11_sol.svg" alt="POTD Day 24 Solution — Blowout Size Limit & Poynting–Robertson Inspiral" class="user-diagram" onclick="window.openImageModal(this)">

<p><strong>(a) Radiation-to-Gravity Ratio \\(\\beta\\) &amp; Blowout Radius \\(s_{\\mathrm{blow}}\\) (2.5 points):</strong><br>
A perfectly absorbing spherical grain of radius \\(s\\), cross-section \\(\\pi s^2\\), and mass \\(m = \\frac{4}{3}\\pi s^3 \\rho_s\\) at distance \\(r\\) experiences outward radiation force \\(F_{\\mathrm{rad}} = \\frac{L_\\star}{4\\pi r^2 c}\\pi s^2\\) and inward gravitational force \\(F_{\\mathrm{grav}} = \\frac{G M_\\star m}{r^2}\\). Their ratio is independent of distance \\(r\\):</p>
<p>$$ \\beta \\equiv \\frac{F_{\\mathrm{rad}}}{F_{\\mathrm{grav}}} = \\mathbf{\\frac{3 L_\\star}{16\\pi c G M_\\star \\rho_s s}} $$</p>
<p>When released at rest relative to a parent body on a circular orbit of speed \\(v_0 = \\sqrt{G M_\\star / r_0}\\), the grain moves in an effective central gravitational field \\(G_{\\mathrm{eff}} = (1 - \\beta)G\\). Its specific mechanical energy is:</p>
<p>$$ \\epsilon = \\frac{1}{2}v_0^2 - \\frac{(1 - \\beta)G M_\\star}{r_0} = \\frac{G M_\\star}{r_0}\\left(\\beta - \\frac{1}{2}\\right) $$</p>
<p>For \\(\\beta \\ge 0.50\\), \\(\\epsilon \\ge 0\\) and the grain escapes on a parabolic or hyperbolic trajectory. Setting \\(\\beta = 0.50\\) gives the blowout radius:</p>
<p>$$ s_{\\mathrm{blow}} = \\frac{3 L_\\star}{8\\pi c G M_\\star \\rho_s} = \\frac{3(3.828 \\times 10^{26})}{(8\\pi)(2.998 \\times 10^8)(6.674 \\times 10^{-11})(1.989 \\times 10^{30})(3000)} \\approx 3.83 \\times 10^{-7}\\text{ m} = \\mathbf{0.383\\ \\mu\\text{m}} $$</p>

<p><strong>(b) Derivation of the Poynting–Robertson Radial Decay Rate (3.0 points):</strong><br>
For a quasi-circular orbit (\\(\\beta \\ll 1\\)), the specific orbital angular momentum is \\(h = \\sqrt{G M_\\star r}\\), with time derivative \\(\\frac{dh}{dt} = \\frac{1}{2}\\sqrt{\\frac{G M_\\star}{r}}\\frac{dr}{dt} = \\frac{1}{2}v\\frac{dr}{dt}\\). The specific torque exerted by the retarding drag acceleration \\(a_{\\mathrm{PR}} = -\\frac{F_{\\mathrm{rad}}}{m}\\frac{v}{c} = -\\beta\\frac{G M_\\star}{r^2}\\frac{v}{c}\\) is:</p>
<p>$$ \\frac{dh}{dt} = r\\,a_{\\mathrm{PR}} = -\\beta\\frac{G M_\\star}{r}\\frac{v}{c} $$</p>
<p>Equating the two expressions for \\(\\frac{dh}{dt}\\) and cancelling \\(v\\) yields:</p>
<p>$$ \\frac{1}{2}v\\frac{dr}{dt} = -\\beta\\frac{G M_\\star}{r}\\frac{v}{c} \\implies \\mathbf{\\frac{dr}{dt} = -\\frac{2 G M_\\star \\beta}{c r}} $$</p>

<p><strong>(c) Parameter \\(\\beta\\) &amp; Inspiral Lifetime \\(t_{\\mathrm{PR}}\\) for \\(s = 25.0\\ \\mu\\text{m}\\) (2.5 points):</strong><br>
Scaling from \\(\\beta(s_{\\mathrm{blow}}) = 0.50\\):</p>
<p>$$ \\beta = 0.50 \\times \\frac{s_{\\mathrm{blow}}}{s} = 0.50 \\times \\frac{0.3825\\ \\mu\\text{m}}{25.0\\ \\mu\\text{m}} \\approx \\mathbf{7.65 \\times 10^{-3}} $$</p>
<p>Separating variables \\(r\\,dr = -\\frac{2 G M_\\star \\beta}{c}\\,dt\\) and integrating from \\(r_0 = 2.50\\text{ AU}\\) to \\(r_{\\mathrm{sub}} = 0.050\\text{ AU}\\):</p>
<p>$$ t_{\\mathrm{PR}} = \\frac{c\\left(r_0^2 - r_{\\mathrm{sub}}^2\\right)}{4 G M_\\star \\beta} = \\frac{(2.998 \\times 10^8)\\big[(2.50^2 - 0.050^2)(1.496 \\times 10^{11})^2\\big]}{4(1.3271 \\times 10^{20})(7.651 \\times 10^{-3})} \\approx 1.032 \\times 10^{13}\\text{ s} \\approx \\mathbf{3.27 \\times 10^5\\text{ years}} $$</p>

<p><strong>(d) Sublimation Temperature &amp; Total Number of Revolutions (2.0 points):</strong><br>
Balancing absorbed solar flux \\(\\pi s^2 \\frac{L_\\star}{4\\pi r_{\\mathrm{sub}}^2}\\) against thermal emission \\(4\\pi s^2 \\sigma_{\\mathrm{SB}} T_{\\mathrm{sub}}^4\\) at \\(r_{\\mathrm{sub}} = 0.050\\text{ AU} = 7.480 \\times 10^9\\text{ m}\\):</p>
<p>$$ T_{\\mathrm{sub}} = \\left(\\frac{L_\\star}{16\\pi \\sigma_{\\mathrm{SB}} r_{\\mathrm{sub}}^2}\\right)^{1/4} \\approx \\mathbf{1245\\text{ K}} $$</p>
<p>Using \\(\\Omega = \\sqrt{G M_\\star / r^3}\\) and \\(dt = -\\frac{c r}{2 G M_\\star \\beta}\\,dr\\), the number of orbits completed during the inspiral is:</p>
<p>$$ N_{\\mathrm{rev}} = \\int_{r_{\\mathrm{sub}}}^{r_0} \\frac{\\Omega}{2\\pi}\\frac{c r}{2 G M_\\star \\beta}\\,dr = \\frac{c}{4\\pi \\beta \\sqrt{G M_\\star}}\\int_{r_{\\mathrm{sub}}}^{r_0} r^{-1/2}\\,dr = \\frac{c\\left(\\sqrt{r_0} - \\sqrt{r_{\\mathrm{sub}}}\\right)}{2\\pi \\beta \\sqrt{G M_\\star}} \\approx \\mathbf{2.84 \\times 10^5\\text{ revolutions}} $$</p>`
    },

    // Day 25 — 12.11.2026 (2026-W46)
    "2026-11-12": {
        type: "potd",
        date: "2026-11-12",
        startDate: "2026-11-12",
        endDate: "2026-11-12",
        isoWeek: "2026-W46",
        monthKey: "2026-11",
        uniqueId: "potd_2026_11_12",
        dayNumber: 25,
        scheduledDate: "12.11.2026",
        points: 10.0,
        title: "Algol's Paradox: Conservative Mass Transfer in a Semidetached Binary",
        author: "Matei",
        module: "T4 & T7 · Interacting Binaries & Stellar Evolution",
        difficultyClass: "medium",
        difficultyText: "3.7 / 10.0",
        description: `<p>In an eclipsing Algol-type semidetached binary moving on a circular orbit, an evolved subgiant donor star of mass \\(M_1 = 0.80\\,M_\\odot\\) fills its Roche lobe and transfers mass conservatively onto a main-sequence companion of mass \\(M_2 = 3.20\\,M_\\odot\\). The current orbital period is \\(P_0 = 2.50\\text{ days}\\), and the donor loses mass at a steady rate of \\(\\dot{M}_1 = -4.00 \\times 10^{-7}\\,M_\\odot\\,\\mathrm{yr^{-1}}\\) (with \\(\\dot{M}_2 = -\\dot{M}_1\\)). Neglect stellar spin angular momentum and any mass or angular momentum loss from the binary system. Use \\(1\\text{ AU} = 215.0\\,R_\\odot\\) and \\(1\\text{ yr} = 365.25\\text{ days}\\).</p>
<ol type="a" style="padding-left: 20px; line-height: 1.8;">
    <li>Calculate the current orbital separation \\(a_0\\) in Astronomical Units (\\(\\text{AU}\\)) and solar radii (\\(R_\\odot\\)), and use Paczyński's Roche-lobe formula \\(R_{L,1} \\simeq 0.462\\,a_0\\left(\\frac{M_1}{M_1 + M_2}\\right)^{1/3}\\) to find the radius \\(R_1\\) of the subgiant donor star in solar radii. <em>(2.0 points)</em></li>
    <li>Starting from the total orbital angular momentum of a circular binary \\(J = M_1 M_2 \\sqrt{\\frac{G a}{M_1 + M_2}}\\), apply conservation of total mass (\\(M_1 + M_2 = M_{\\mathrm{tot}} = \\text{const.}\\)) and angular momentum (\\(\\dot{J} = 0\\)) to prove that:
    $$ \\frac{\\dot{a}}{a} = -2\\left(1 - \\frac{M_1}{M_2}\\right)\\frac{\\dot{M}_1}{M_1}, \\qquad \\frac{\\dot{P}}{P} = -3\\left(1 - \\frac{M_1}{M_2}\\right)\\frac{\\dot{M}_1}{M_1} $$
    State whether the binary orbit is currently widening or shrinking. <em>(3.0 points)</em></li>
    <li>Calculate the current rate of change of the orbital period \\(\\dot{P}\\) in seconds per year (\\(\\mathrm{s\\,yr^{-1}}\\)), and determine the cumulative eclipse arrival-time shift \\(\\Delta t_{\\mathrm{OC}} = \\frac{1}{2}\\left(\\frac{\\dot{P}}{P}\\right)T^2\\) (in minutes) accumulated over \\(T = 30.0\\text{ years}\\) of timing observations. <em>(2.5 points)</em></li>
    <li>Earlier in the mass-transfer phase, the binary passed through the point of equal stellar masses (\\(M_{1,\\mathrm{eq}} = M_{2,\\mathrm{eq}} = 2.00\\,M_\\odot\\)). Calculate the minimum orbital separation \\(a_{\\min}\\) (in \\(R_\\odot\\)) and minimum orbital period \\(P_{\\min}\\) (in days) that the binary had at that epoch. <em>(2.5 points)</em></li>
</ol>`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 16px;">Concept: Conservative Roche-lobe overflow, orbital angular momentum evolution, O–C eclipse timing parabolas, and minimum orbital separation at mass-ratio inversion.</p>

<img src="assets/img/figures/potd/potd_2026_11_12_sol.svg" alt="POTD Day 25 Solution — Conservative Binary Separation & Quadratic O-C Timing" class="user-diagram" onclick="window.openImageModal(this)">

<p><strong>(a) Current Orbital Separation \\(a_0\\) &amp; Donor Radius \\(R_1\\) (2.0 points):</strong><br>
With total mass \\(M_{\\mathrm{tot}} = M_1 + M_2 = 4.00\\,M_\\odot\\) and \\(P_0 = \\frac{2.50}{365.25}\\text{ yr} = 6.8446 \\times 10^{-3}\\text{ yr}\\), Kepler's Third Law yields:</p>
<p>$$ a_0 = \\left(M_{\\mathrm{tot}} P_0^2\\right)^{1/3} = \\left[4.00 \\times (6.8446 \\times 10^{-3})^2\\right]^{1/3}\\text{ AU} \\approx \\mathbf{0.0572\\text{ AU}} \\approx \\mathbf{12.31\\,R_\\odot} $$</p>
<p>Since the subgiant fills its Roche lobe (\\(R_1 = R_{L,1}\\)), Paczyński's approximation gives:</p>
<p>$$ R_1 = 0.462\\,a_0\\left(\\frac{0.80}{4.00}\\right)^{1/3} = 0.462(12.31\\,R_\\odot)(0.20)^{1/3} \\approx \\mathbf{3.33\\,R_\\odot} $$</p>

<p><strong>(b) Derivation of \\(\\dot{a}/a\\) and \\(\\dot{P}/P\\) (3.0 points):</strong><br>
Taking the logarithmic time derivative of \\(J^2 = G M_{\\mathrm{tot}}^{-1} M_1^2 M_2^2 a = \\text{const.}\\) at constant \\(M_{\\mathrm{tot}}\\) gives:</p>
<p>$$ 2\\frac{\\dot{M}_1}{M_1} + 2\\frac{\\dot{M}_2}{M_2} + \\frac{\\dot{a}}{a} = 0 $$</p>
<p>Substituting conservative mass transfer \\(\\dot{M}_2 = -\\dot{M}_1\\):</p>
<p>$$ \\frac{\\dot{a}}{a} = -2\\left(\\frac{1}{M_1} - \\frac{1}{M_2}\\right)\\dot{M}_1 = \\mathbf{-2\\left(1 - \\frac{M_1}{M_2}\\right)\\frac{\\dot{M}_1}{M_1}} $$</p>
<p>By Kepler's Third Law (\\(P \\propto a^{3/2}\\)), \\(\\frac{\\dot{P}}{P} = \\frac{3}{2}\\frac{\\dot{a}}{a}\\), which immediately gives:</p>
<p>$$ \\frac{\\dot{P}}{P} = \\mathbf{-3\\left(1 - \\frac{M_1}{M_2}\\right)\\frac{\\dot{M}_1}{M_1}} $$</p>
<p>Because mass flows from the less massive donor to the more massive accretor (\\(M_1 < M_2\\) and \\(\\dot{M}_1 < 0\\)), both \\(\\dot{a} > 0\\) and \\(\\dot{P} > 0\\): the binary orbit is <strong>widening</strong>.</p>

<p><strong>(c) Period Derivative \\(\\dot{P}\\) &amp; 30-Year Eclipse Timing Drift (2.5 points):</strong><br>
Evaluating \\(\\frac{\\dot{P}}{P}\\) for \\(M_1 = 0.80\\,M_\\odot\\), \\(M_2 = 3.20\\,M_\\odot\\), and \\(\\dot{M}_1 = -4.00 \\times 10^{-7}\\,M_\\odot\\,\\mathrm{yr^{-1}}\\):</p>
<p>$$ \\frac{\\dot{P}}{P} = -3\\left(1 - \\frac{0.80}{3.20}\\right)\\left(\\frac{-4.00 \\times 10^{-7}}{0.80}\\right)\\ \\mathrm{yr^{-1}} = +1.125 \\times 10^{-6}\\ \\mathrm{yr^{-1}} $$</p>
<p>Multiplying by \\(P_0 = 2.50 \\times 86,400\\text{ s} = 2.160 \\times 10^5\\text{ s}\\):</p>
<p>$$ \\dot{P} = (1.125 \\times 10^{-6}\\ \\mathrm{yr^{-1}})(2.160 \\times 10^5\\text{ s}) = \\mathbf{+0.243\\ \\mathrm{s\\,yr^{-1}}} $$</p>
<p>Over a baseline of \\(T = 30.0\\text{ years}\\), the quadratic O\\(-\\)C eclipse arrival delay is:</p>
<p>$$ \\Delta t_{\\mathrm{OC}} = \\frac{1}{2}\\left(\\frac{\\dot{P}}{P}\\right)T^2 = \\frac{1}{2}(1.125 \\times 10^{-6}\\ \\mathrm{yr^{-1}})(30.0\\text{ yr})(30.0 \\times 365.25 \\times 86,400\\text{ s}) \\approx 15,976\\text{ s} \\approx \\mathbf{266.3\\text{ minutes}} \\ (4.44\\text{ hours}) $$</p>

<p><strong>(d) Minimum Separation &amp; Period at Mass Equality (2.5 points):</strong><br>
Since \\(J = \\text{const.}\\) implies \\(a \\propto (M_1 M_2)^{-2}\\) and \\(P \\propto a^{3/2} \\propto (M_1 M_2)^{-3}\\), at \\(M_{1,\\mathrm{eq}} = M_{2,\\mathrm{eq}} = 2.00\\,M_\\odot\\):</p>
<p>$$ a_{\\min} = a_0\\left(\\frac{M_1 M_2}{M_{1,\\mathrm{eq}} M_{2,\\mathrm{eq}}}\\right)^2 = 12.31\\,R_\\odot \\times \\left(\\frac{0.80 \\times 3.20}{2.00 \\times 2.00}\\right)^2 = 12.31\\,R_\\odot \\times (0.64)^2 \\approx \\mathbf{5.04\\,R_\\odot} $$</p>
<p>$$ P_{\\min} = P_0\\left(\\frac{M_1 M_2}{M_{1,\\mathrm{eq}} M_{2,\\mathrm{eq}}}\\right)^3 = 2.50\\text{ d} \\times (0.64)^3 = 2.50\\text{ d} \\times 0.262144 \\approx \\mathbf{0.655\\text{ days}} \\ (15.73\\text{ hours}) $$</p>`
    },

    // Day 26 — 13.11.2026 (2026-W46)
    "2026-11-13": {
        type: "potd",
        date: "2026-11-13",
        startDate: "2026-11-13",
        endDate: "2026-11-13",
        isoWeek: "2026-W46",
        monthKey: "2026-11",
        uniqueId: "potd_2026_11_13",
        dayNumber: 26,
        scheduledDate: "13.11.2026",
        points: 10.0,
        title: "Sunyaev–Zel'dovich Shadow and X-Ray Hydrostatic Mass of a Galaxy Cluster",
        author: "Matei",
        module: "T11 & T12 · Extragalactic Astrophysics & Galaxy Clusters",
        difficultyClass: "medium",
        difficultyText: "4.3 / 10.0",
        description: `<p>A relaxed, spherically symmetric galaxy cluster at angular diameter distance \\(D_A\\) is filled with hot, isothermal intracluster plasma of electron temperature \\(k_B T_e = 8.50\\text{ keV}\\). X-ray surface-brightness imaging shows that the electron number density follows a standard \\(\\beta\\)-profile with \\(\\beta = \\frac{2}{3}\\):</p>
<p>$$ n_e(r) = n_{e,0}\\left(1 + \\frac{r^2}{r_c^2}\\right)^{-3\\beta/2} = \\frac{n_{e,0}}{1 + r^2 / r_c^2} $$</p>
<p>where the central electron density is \\(n_{e,0} = 6.00 \\times 10^{-3}\\ \\mathrm{cm^{-3}}\\) and the angular core radius on the sky is \\(\\theta_c = 1.20'\\). Millimeter-wave observations of the Cosmic Microwave Background (\\(T_{\\mathrm{CMB}} = 2.725\\text{ K}\\)) through the cluster center measure a thermal Sunyaev–Zel'dovich (SZ) Comptonization parameter of \\(y_0 = 2.34 \\times 10^{-4}\\). Use \\(m_e c^2 = 511.0\\text{ keV}\\), \\(\\sigma_T = 6.652 \\times 10^{-25}\\ \\mathrm{cm^2}\\), \\(m_p = 1.673 \\times 10^{-27}\\text{ kg}\\), \\(1\\text{ keV} = 1.6022 \\times 10^{-16}\\text{ J}\\), and \\(1\\text{ pc} = 3.0857 \\times 10^{18}\\text{ cm}\\).</p>
<ol type="a" style="padding-left: 20px; line-height: 1.8;">
    <li>By integrating \\(n_e(r)\\) along the line of sight \\(l \\in (-\\infty, +\\infty)\\) through the cluster center, show that the central electron column density is \\(N_{e,0} = \\pi n_{e,0} r_c\\) (given \\(\\int_{-\\infty}^{\\infty} \\frac{dx}{1+x^2} = \\pi\\)). Using the definition \\(y_0 = \\left(\\frac{k_B T_e}{m_e c^2}\\right)\\sigma_T N_{e,0}\\), determine the physical core radius \\(r_c\\) (in \\(\\text{kpc}\\)) and the cluster's angular diameter distance \\(D_A\\) (in \\(\\text{Mpc}\\)). <em>(3.0 points)</em></li>
    <li>In the low-frequency Rayleigh–Jeans regime of the CMB (\\(h\\nu \\ll k_B T_{\\mathrm{CMB}}\\)), inverse-Compton scattering of CMB photons by hot intracluster electrons produces a temperature decrement \\(\\frac{\\Delta T_{\\mathrm{CMB}}}{T_{\\mathrm{CMB}}} = -2y_0\\). Calculate \\(\\Delta T_{\\mathrm{CMB}}\\) in microkelvin (\\(\\mu\\text{K}\\)). <em>(1.5 points)</em></li>
    <li>Assuming the intracluster plasma has mean molecular weight \\(\\mu = 0.60\\) and is in spherical hydrostatic equilibrium \\(\\frac{1}{\\rho_{\\mathrm{gas}}}\\frac{dP_{\\mathrm{gas}}}{dr} = -\\frac{G M_{\\mathrm{tot}}(r)}{r^2}\\) at uniform temperature \\(T_e\\), derive the formula for the total enclosed gravitating mass \\(M_{\\mathrm{tot}}(r)\\) in terms of \\(r, r_c, T_e\\), and \\(\\mu\\). <em>(3.0 points)</em></li>
    <li>Calculate the total gravitating mass \\(M_{\\mathrm{tot}}(5r_c)\\) enclosed within radius \\(R = 5r_c\\) (in solar masses \\(M_\\odot\\)). Using \\(\\rho_{\\mathrm{gas}}(r) = 1.17\\,m_p n_e(r)\\) and \\(\\int_0^5 \\frac{x^2\\,dx}{1+x^2} = 5 - \\arctan 5 \\approx 3.627\\), calculate the enclosed gas mass \\(M_{\\mathrm{gas}}(5r_c)\\) and the cluster's baryon gas fraction \\(f_{\\mathrm{gas}} = \\frac{M_{\\mathrm{gas}}(5r_c)}{M_{\\mathrm{tot}}(5r_c)}\\). <em>(2.5 points)</em></li>
</ol>`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 16px;">Concept: Sunyaev–Zel'dovich CMB Comptonization, redshift-independent X-ray/SZ distance scale, hydrostatic cluster mass profile, and cosmic baryon fraction.</p>

<img src="assets/img/figures/potd/potd_2026_11_13_sol.svg" alt="POTD Day 26 Solution — Thermal SZ Spectral Distortion & Cluster Mass Profile" class="user-diagram" onclick="window.openImageModal(this)">

<p><strong>(a) Central Column Density, Physical Core Radius \\(r_c\\) &amp; Distance \\(D_A\\) (3.0 points):</strong><br>
Along the central line of sight (impact parameter \\(b = 0\\)), \\(r = |l|\\). Substituting \\(l = r_c x\\) gives the column density:</p>
<p>$$ N_{e,0} = \\int_{-\\infty}^{+\\infty} \\frac{n_{e,0}\\,dl}{1 + (l/r_c)^2} = n_{e,0} r_c \\int_{-\\infty}^{+\\infty} \\frac{dx}{1 + x^2} = \\pi n_{e,0} r_c $$</p>
<p>Substituting \\(N_{e,0} = \\pi n_{e,0} r_c\\) into the Compton-\\(y\\) parameter formula and solving for \\(r_c\\):</p>
<p>$$ r_c = \\frac{y_0}{\\pi n_{e,0} \\sigma_T (k_B T_e / m_e c^2)} = \\frac{2.34 \\times 10^{-4}}{\\pi(6.00 \\times 10^{-3}\\ \\mathrm{cm^{-3}})(6.652 \\times 10^{-25}\\ \\mathrm{cm^2})(8.50 / 511.0)} $$</p>
<p>$$ r_c \\approx 1.123 \\times 10^{24}\\text{ cm} \\approx \\mathbf{363.8\\text{ kpc}} $$</p>
<p>With angular core radius \\(\\theta_c = 1.20' = 72'' = 3.491 \\times 10^{-4}\\text{ rad}\\), the angular diameter distance is:</p>
<p>$$ D_A = \\frac{r_c}{\\theta_c} = \\frac{0.3638\\text{ Mpc}}{3.491 \\times 10^{-4}\\text{ rad}} \\approx \\mathbf{1042\\text{ Mpc}} \\ (1.042\\text{ Gpc}) $$</p>

<p><strong>(b) Rayleigh–Jeans CMB Temperature Decrement (1.5 points):</strong></p>
<p>$$ \\Delta T_{\\mathrm{CMB}} = -2 y_0 T_{\\mathrm{CMB}} = -2(2.34 \\times 10^{-4})(2.725\\text{ K}) \\approx -1.275 \\times 10^{-3}\\text{ K} = \\mathbf{-1275\\ \\mu\\text{K}} \\ (-1.28\\text{ mK}) $$</p>

<p><strong>(c) Hydrostatic Total Gravitating Mass Profile \\(M_{\\mathrm{tot}}(r)\\) (3.0 points):</strong><br>
For an isothermal ideal gas \\(P_{\\mathrm{gas}}(r) = \\frac{\\rho_{\\mathrm{gas}}(r) k_B T_e}{\\mu m_p}\\), where \\(\\rho_{\\mathrm{gas}}(r) \\propto n_e(r) = n_{e,0}(1 + r^2/r_c^2)^{-1}\\), the logarithmic pressure gradient is:</p>
<p>$$ \\frac{1}{\\rho_{\\mathrm{gas}}}\\frac{dP_{\\mathrm{gas}}}{dr} = \\frac{k_B T_e}{\\mu m_p}\\frac{d\\ln n_e}{dr} = -\\frac{k_B T_e}{\\mu m_p}\\left(\\frac{2r}{r_c^2 + r^2}\\right) $$</p>
<p>Equating this to \\(-\\frac{G M_{\\mathrm{tot}}(r)}{r^2}\\) yields the total enclosed mass profile:</p>
<p>$$ M_{\\mathrm{tot}}(r) = \\mathbf{\\frac{2 k_B T_e}{G \\mu m_p}\\frac{r^3}{r_c^2 + r^2}} \\qquad \\left(\\text{or } \\frac{3\\beta k_B T_e}{G \\mu m_p}\\frac{r^3}{r_c^2 + r^2}\\text{ for general }\\beta\\right) $$</p>

<p><strong>(d) Total Mass, Gas Mass &amp; Baryon Fraction within \\(R = 5r_c\\) (2.5 points):</strong><br>
At \\(R = 5r_c\\), \\(\\frac{R^3}{r_c^2 + R^2} = \\frac{125}{26}r_c \\approx 4.808\\,r_c = 5.398 \\times 10^{22}\\text{ m}\\). With \\(k_B T_e = 8.50\\text{ keV} = 1.362 \\times 10^{-15}\\text{ J}\\):</p>
<p>$$ M_{\\mathrm{tot}}(5r_c) = \\frac{2(1.362 \\times 10^{-15}\\text{ J})(5.398 \\times 10^{22}\\text{ m})}{(6.674 \\times 10^{-11})(0.60 \\times 1.673 \\times 10^{-27}\\text{ kg})} \\approx 2.195 \\times 10^{45}\\text{ kg} \\approx \\mathbf{1.10 \\times 10^{15}\\,M_\\odot} $$</p>
<p>Integrating the gas density \\(\\rho_{\\mathrm{gas}}(r) = 1.17\\,m_p n_e(r)\\) over spherical shells out to \\(R = 5r_c\\) (with \\(\\rho_{\\mathrm{gas},0} = 1.17(1.673 \\times 10^{-27}\\text{ kg})(6.00 \\times 10^3\\ \\mathrm{m^{-3}}) = 1.174 \\times 10^{-23}\\ \\mathrm{kg\\,m^{-3}}\\)):</p>
<p>$$ M_{\\mathrm{gas}}(5r_c) = 4\\pi \\rho_{\\mathrm{gas},0} r_c^3 \\int_0^5 \\frac{x^2\\,dx}{1+x^2} = 4\\pi(1.174 \\times 10^{-23})(1.123 \\times 10^{22}\\text{ m})^3(3.627) \\approx 2.67 \\times 10^{44}\\text{ kg} \\approx \\mathbf{1.34 \\times 10^{14}\\,M_\\odot} $$</p>
<p>$$ f_{\\mathrm{gas}}(5r_c) = \\frac{M_{\\mathrm{gas}}(5r_c)}{M_{\\mathrm{tot}}(5r_c)} = \\frac{1.34 \\times 10^{14}\\,M_\\odot}{1.10 \\times 10^{15}\\,M_\\odot} \\approx \\mathbf{0.122} \\ (\\mathbf{12.2\\%}) $$</p>`
    },

    // Day 27 — 14.11.2026 (2026-W46)
    "2026-11-14": {
        type: "potd",
        date: "2026-11-14",
        startDate: "2026-11-14",
        endDate: "2026-11-14",
        isoWeek: "2026-W46",
        monthKey: "2026-11",
        uniqueId: "potd_2026_11_14",
        dayNumber: 27,
        scheduledDate: "14.11.2026",
        points: 10.0,
        title: "Gravitational-Wave Siren: Inspiral and Merger of a Binary Neutron Star",
        author: "Matei",
        module: "T8 & T12 · Gravitational Waves & Standard Sirens",
        difficultyClass: "medium",
        difficultyText: "4.2 / 10.0",
        description: `<p>A ground-based gravitational-wave interferometer detects the inspiral signal of a binary neutron star (BNS) system consisting of two equal-mass neutron stars (\\(m_1 = m_2 = 1.40\\,M_\\odot\\)) on a quasi-circular orbit. The quadrupolar gravitational-wave frequency \\(f_{\\mathrm{GW}} = 2f_{\\mathrm{orb}}\\) enters the high-sensitivity band at \\(f_0 = 40.0\\text{ Hz}\\). Use \\(G = 6.674 \\times 10^{-11}\\ \\mathrm{m^3\\,kg^{-1}\\,s^{-2}}\\), \\(c = 2.998 \\times 10^8\\ \\mathrm{m\\,s^{-1}}\\), \\(M_\\odot = 1.989 \\times 10^{30}\\text{ kg}\\), and \\(1\\text{ Mpc} = 3.0857 \\times 10^{22}\\text{ m}\\).</p>
<ol type="a" style="padding-left: 20px; line-height: 1.8;">
    <li>Calculate the binary's chirp mass \\(\\mathcal{M}_c \\equiv \\frac{(m_1 m_2)^{3/5}}{(m_1 + m_2)^{1/5}}\\) in solar masses. At the instant when \\(f_{\\mathrm{GW}} = 40.0\\text{ Hz}\\), determine the orbital frequency \\(f_{\\mathrm{orb}}\\) and the orbital separation \\(a\\) in kilometers. <em>(2.5 points)</em></li>
    <li>In the Einstein quadrupole approximation, gravitational waves carry away power \\(L_{\\mathrm{GW}} = \\frac{32}{5}\\frac{G^4}{c^5}\\frac{m_1^2 m_2^2(m_1 + m_2)}{a^5}\\) at the expense of the Newtonian orbital energy \\(E_{\\mathrm{orb}} = -\\frac{G m_1 m_2}{2a}\\). Prove that the gravitational-wave frequency chirps upward at rate:
    $$ \\dot{f}_{\\mathrm{GW}} = \\frac{96}{5}\\pi^{8/3}\\left(\\frac{G\\mathcal{M}_c}{c^3}\\right)^{5/3} f_{\\mathrm{GW}}^{11/3} $$
    and calculate both \\(\\dot{f}_{\\mathrm{GW}}\\) (in \\(\\mathrm{Hz\\,s^{-1}}\\)) and the remaining time to coalescence \\(t_{\\mathrm{coal}} = \\int_{f_0}^{\\infty} \\frac{df_{\\mathrm{GW}}}{\\dot{f}_{\\mathrm{GW}}}\\) (in seconds) starting from \\(f_0 = 40.0\\text{ Hz}\\). <em>(3.0 points)</em></li>
    <li>By integrating \\(\\mathcal{N}_{\\mathrm{GW}} = \\int_{f_0}^{\\infty} f_{\\mathrm{GW}}\\,dt = \\int_{f_0}^{\\infty} \\frac{f_{\\mathrm{GW}}}{\\dot{f}_{\\mathrm{GW}}}\\,df_{\\mathrm{GW}}\\), calculate the total number of gravitational-wave cycles observed between \\(f_0 = 40.0\\text{ Hz}\\) and merger. <em>(2.0 points)</em></li>
    <li>For a face-on binary (\\(i = 0^\\circ\\)) at luminosity distance \\(D_L\\), the characteristic strain amplitude is \\(h_0 = \\frac{4}{D_L}\\left(\\frac{G\\mathcal{M}_c}{c^2}\\right)^{5/3}\\left(\\frac{\\pi f_{\\mathrm{GW}}}{c}\\right)^{2/3}\\). Given a measured strain of \\(h_0 = 4.58 \\times 10^{-23}\\) at \\(f_{\\mathrm{GW}} = 40.0\\text{ Hz}\\) and an optical kilonova host galaxy with recession velocity \\(v_{\\mathrm{rec}} = 3010\\ \\mathrm{km\\,s^{-1}}\\), determine \\(D_L\\) (in \\(\\text{Mpc}\\)) and the Hubble constant \\(H_0\\) (in \\(\\mathrm{km\\,s^{-1}\\,Mpc^{-1}}\\)). <em>(2.5 points)</em></li>
</ol>`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 16px;">Concept: Quadrupolar gravitational-wave radiation reaction, chirp mass scaling, inspiral waveform phase cycles, and standard siren Hubble constant measurement.</p>

<img src="assets/img/figures/potd/potd_2026_11_14_sol.svg" alt="POTD Day 27 Solution — BNS Inspiral Chirp Frequency & Standard-Siren Waveform" class="user-diagram" onclick="window.openImageModal(this)">

<p><strong>(a) Chirp Mass \\(\\mathcal{M}_c\\), Orbital Frequency &amp; Separation at \\(f_{\\mathrm{GW}} = 40.0\\text{ Hz}\\) (2.5 points):</strong><br>
For equal masses \\(m_1 = m_2 = 1.40\\,M_\\odot\\) (total mass \\(M = 2.80\\,M_\\odot = 5.569 \\times 10^{30}\\text{ kg}\\)):</p>
<p>$$ \\mathcal{M}_c = \\frac{(1.40^2)^{3/5}}{(2.80)^{1/5}}\\,M_\\odot = 2^{-1/5}(1.40\\,M_\\odot) \\approx \\mathbf{1.219\\,M_\\odot} \\quad (2.424 \\times 10^{30}\\text{ kg}) $$</p>
<p>At \\(f_{\\mathrm{GW}} = 40.0\\text{ Hz}\\), the orbital frequency is \\(f_{\\mathrm{orb}} = \\frac{1}{2}f_{\\mathrm{GW}} = \\mathbf{20.0\\text{ Hz}}\\) (\\(\\Omega = 2\\pi f_{\\mathrm{orb}} = 125.66\\ \\mathrm{rad\\,s^{-1}}\\)). By Kepler's Third Law:</p>
<p>$$ a = \\left(\\frac{G M}{\\Omega^2}\\right)^{1/3} = \\left[\\frac{(6.674 \\times 10^{-11})(5.569 \\times 10^{30})}{(125.66)^2}\\right]^{1/3} \\approx 2.866 \\times 10^5\\text{ m} = \\mathbf{286.6\\text{ km}} $$</p>

<p><strong>(b) Derivation of Chirp Rate \\(\\dot{f}_{\\mathrm{GW}}\\) &amp; Coalescence Time \\(t_{\\mathrm{coal}}\\) (3.0 points):</strong><br>
Using \\(\\frac{dE_{\\mathrm{orb}}}{dt} = \\frac{G m_1 m_2}{2a^2}\\dot{a} = -L_{\\mathrm{GW}}\\) and \\(\\frac{\\dot{f}_{\\mathrm{GW}}}{f_{\\mathrm{GW}}} = -\\frac{3}{2}\\frac{\\dot{a}}{a}\\) with \\(a = G^{1/3}M^{1/3}(\\pi f_{\\mathrm{GW}})^{-2/3}\\) and \\(\\frac{m_1 m_2}{M^{1/3}} = \\mathcal{M}_c^{5/3}\\):</p>
<p>$$ \\frac{\\dot{f}_{\\mathrm{GW}}}{f_{\\mathrm{GW}}} = \\frac{96}{5}\\frac{G^3}{c^5}\\frac{m_1 m_2 M}{a^4} = \\frac{96}{5}\\pi^{8/3}\\left(\\frac{G\\mathcal{M}_c}{c^3}\\right)^{5/3} f_{\\mathrm{GW}}^{8/3} \\implies \\mathbf{\\dot{f}_{\\mathrm{GW}} = \\frac{96}{5}\\pi^{8/3}\\left(\\frac{G\\mathcal{M}_c}{c^3}\\right)^{5/3} f_{\\mathrm{GW}}^{11/3}} $$</p>
<p>With \\(\\frac{G\\mathcal{M}_c}{c^3} = \\frac{(6.674 \\times 10^{-11})(2.424 \\times 10^{30})}{(2.998 \\times 10^8)^3} \\approx 6.003 \\times 10^{-6}\\text{ s}\\) and \\(f_0 = 40.0\\text{ Hz}\\):</p>
<p>$$ \\dot{f}_{\\mathrm{GW}}(40\\text{ Hz}) = \\frac{96}{5}\\pi^{8/3}(6.003 \\times 10^{-6}\\text{ s})^{5/3}(40.0\\text{ Hz})^{11/3} \\approx \\mathbf{6.87\\ \\mathrm{Hz\\,s^{-1}}} $$</p>
<p>Integrating \\(dt = \\frac{df_{\\mathrm{GW}}}{\\dot{f}_{\\mathrm{GW}}} \\propto f_{\\mathrm{GW}}^{-11/3}\\,df_{\\mathrm{GW}}\\) from \\(f_0\\) to \\(\\infty\\) gives:</p>
<p>$$ t_{\\mathrm{coal}} = \\frac{3}{8}\\frac{f_0}{\\dot{f}_{\\mathrm{GW}}(f_0)} = \\frac{3}{8}\\left(\\frac{40.0\\text{ Hz}}{6.869\\ \\mathrm{Hz\\,s^{-1}}}\\right) \\approx \\mathbf{2.18\\text{ s}} $$</p>

<p><strong>(c) Total Number of Gravitational-Wave Cycles \\(\\mathcal{N}_{\\mathrm{GW}}\\) (2.0 points):</strong><br>
Since \\(\\frac{f_{\\mathrm{GW}}}{\\dot{f}_{\\mathrm{GW}}} = \\frac{f_0}{\\dot{f}_0}\\left(\\frac{f_{\\mathrm{GW}}}{f_0}\\right)^{-8/3}\\), integrating from \\(f_0\\) to \\(\\infty\\) yields:</p>
<p>$$ \\mathcal{N}_{\\mathrm{GW}} = \\int_{f_0}^{\\infty} \\frac{f_{\\mathrm{GW}}}{\\dot{f}_{\\mathrm{GW}}}\\,df_{\\mathrm{GW}} = \\frac{3}{5}\\frac{f_0^2}{\\dot{f}_0} = \\frac{8}{5}f_0\\,t_{\\mathrm{coal}} = 1.6(40.0\\text{ Hz})(2.184\\text{ s}) \\approx \\mathbf{140\\text{ cycles}} $$</p>

<p><strong>(d) Luminosity Distance \\(D_L\\) &amp; Standard-Siren Hubble Constant \\(H_0\\) (2.5 points):</strong><br>
With \\(\\frac{G\\mathcal{M}_c}{c^2} = 1800\\text{ m}\\), the numerator factor at \\(f_0 = 40.0\\text{ Hz}\\) is \\(4(1800\\text{ m})\\big[\\pi(6.003 \\times 10^{-6}\\text{ s})(40.0\\text{ Hz})\\big]^{2/3} \\approx 59.68\\text{ m}\\). Solving for \\(D_L\\):</p>
<p>$$ D_L = \\frac{59.68\\text{ m}}{4.58 \\times 10^{-23}} \\approx 1.303 \\times 10^{24}\\text{ m} \\approx \\mathbf{42.2\\text{ Mpc}} $$</p>
<p>Applying Hubble's Law \\(v_{\\mathrm{rec}} = H_0 D_L\\):</p>
<p>$$ H_0 = \\frac{v_{\\mathrm{rec}}}{D_L} = \\frac{3010\\ \\mathrm{km\\,s^{-1}}}{42.2\\text{ Mpc}} \\approx \\mathbf{71.3\\ \\mathrm{km\\,s^{-1}\\,Mpc^{-1}}} $$</p>`
    },

    // Day 28 — 15.11.2026 (2026-W46)
    "2026-11-15": {
        type: "potd",
        date: "2026-11-15",
        startDate: "2026-11-15",
        endDate: "2026-11-15",
        isoWeek: "2026-W46",
        monthKey: "2026-11",
        uniqueId: "potd_2026_11_15",
        dayNumber: 28,
        scheduledDate: "15.11.2026",
        points: 10.0,
        title: "The Eddington–Barbier Limb Darkening Law and Solar Rosseland Photosphere",
        author: "Matei",
        module: "T2 & T5 · Radiative Transfer & Stellar Atmospheres",
        difficultyClass: "medium",
        difficultyText: "4.5 / 10.0",
        description: `<p>In a plane-parallel stellar photosphere in local thermodynamic equilibrium (LTE) and grey radiative equilibrium, the bolometric source function \\(S(\\tau) = \\frac{\\sigma_{\\mathrm{SB}}}{\\pi}T(\\tau)^4\\) increases linearly with vertical Rosseland optical depth \\(\\tau\\) (measured inward from \\(\\tau = 0\\) at the top of the atmosphere) according to the Milne–Eddington law:</p>
<p>$$ S(\\tau) = \\frac{3}{4}\\frac{F_{\\mathrm{bol}}}{\\pi}\\left(\\tau + \\frac{2}{3}\\right) $$</p>
<p>where \\(F_{\\mathrm{bol}} = \\sigma_{\\mathrm{SB}} T_{\\mathrm{eff}}^4\\) is the constant outward bolometric flux and \\(T_{\\mathrm{eff}} = 5772\\text{ K}\\) for the Sun. A distant observer views a point on the solar disk where the line of sight makes an angle \\(\\theta\\) to the outward surface normal (with direction cosine \\(\\mu \\equiv \\cos\\theta \\in (0, 1]\\)).</p>
<img src="assets/img/figures/potd/potd_2026_11_15_desc.svg" alt="POTD Day 28 — Plane-Parallel Photosphere Optical Depth Geometry" class="user-diagram" onclick="window.openImageModal(this)">
<ol type="a" style="padding-left: 20px; line-height: 1.8;">
    <li>Using the formal solution for the emergent specific intensity \\(I(0, \\mu) = \\int_0^\\infty S(\\tau)\\,e^{-\\tau/\\mu}\\,\\frac{d\\tau}{\\mu}\\), evaluate the integral to derive the linear limb-darkening law \\(\\frac{I(0, \\mu)}{I(0, 1)} = 1 - u(1 - \\mu)\\). Determine the exact theoretical limb-darkening coefficient \\(u\\) and the limb-to-center intensity ratio \\(\\frac{I(0, 0^+)}{I(0, 1)}\\). <em>(3.0 points)</em></li>
    <li>Verify the <strong>Eddington–Barbier relation</strong> \\(I(0, \\mu) = S(\\tau = \\mu)\\). Hence find the exact optical depth \\(\\tau_{\\mathrm{eff}}\\) where the local kinetic temperature equals \\(T_{\\mathrm{eff}}\\), and calculate the Sun's boundary "skin" temperature \\(T_0 \\equiv T(\\tau = 0)\\) in Kelvin. <em>(2.0 points)</em></li>
    <li>Prove explicitly that integrating the emergent intensity over the outward hemisphere \\(F_{\\mathrm{out}} = 2\\pi \\int_0^1 I(0, \\mu)\\,\\mu\\,d\\mu\\) recovers \\(F_{\\mathrm{bol}} = \\sigma_{\\mathrm{SB}} T_{\\mathrm{eff}}^4\\). <em>(1.5 points)</em></li>
    <li>In the upper solar photosphere (surface gravity \\(g_\\odot = 274\\ \\mathrm{m\\,s^{-2}}\\), mean molecular weight \\(\\mu_m = 1.26\\), temperature approximated as \\(T_0\\)), hydrostatic balance \\(\\frac{dP}{dz} = -\\rho g_\\odot\\) holds while the negative hydrogen (\\(\\text{H}^-\\)) opacity scales with gas density as \\(\\kappa(\\rho) = \\kappa_0\\left(\\frac{\\rho}{\\rho_0}\\right)^\\alpha\\) with \\(\\alpha = 0.50\\), \\(\\rho_0 = 2.50 \\times 10^{-4}\\ \\mathrm{kg\\,m^{-3}}\\), and \\(\\kappa_0 = 0.030\\ \\mathrm{m^2\\,kg^{-1}}\\). Calculate the isothermal pressure scale height \\(H_P = \\frac{k_B T_0}{\\mu_m m_H g_\\odot}\\) (in km), integrate \\(d\\tau = -\\kappa(\\rho)\\rho\\,dz\\) to find the photospheric gas density \\(\\rho_{\\mathrm{phot}}\\) at \\(\\tau_{\\mathrm{eff}} = \\frac{2}{3}\\), and determine the optical-depth scale height \\(H_\\tau = \\frac{H_P}{1 + \\alpha}\\) (in km and in arcseconds at \\(1\\text{ AU}\\)) that governs the sharpness of the solar limb. <em>(3.5 points)</em></li>
</ol>`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 16px;">Concept: Milne–Eddington radiative transfer, Laplace transform of the source function, Eddington–Barbier limb darkening, and \\(\\text{H}^-\\) photospheric scale height.</p>

<img src="assets/img/figures/potd/potd_2026_11_15_sol.svg" alt="POTD Day 28 Solution — Eddington–Barbier Limb Darkening & Solar Disk Profile" class="user-diagram" onclick="window.openImageModal(this)">

<p><strong>(a) Emergent Intensity &amp; Linear Limb-Darkening Law (3.0 points):</strong><br>
Substituting \\(u' = \\tau / \\mu\\) (\\(d\\tau / \\mu = du'\\)) into the formal transfer integral and using \\(\\int_0^\\infty e^{-u'}du' = 1\\) and \\(\\int_0^\\infty u' e^{-u'}du' = 1\\):</p>
<p>$$ I(0, \\mu) = \\frac{3 F_{\\mathrm{bol}}}{4\\pi}\\int_0^\\infty \\left(\\mu u' + \\frac{2}{3}\\right)e^{-u'}\\,du' = \\frac{3 F_{\\mathrm{bol}}}{4\\pi}\\left(\\mu + \\frac{2}{3}\\right) $$</p>
<p>At the center of the solar disk (\\(\\mu = 1\\)), \\(I(0, 1) = \\frac{3 F_{\\mathrm{bol}}}{4\\pi}\\left(\\frac{5}{3}\\right) = \\frac{5 F_{\\mathrm{bol}}}{4\\pi}\\). Dividing \\(I(0, \\mu)\\) by \\(I(0, 1)\\) gives:</p>
<p>$$ \\frac{I(0, \\mu)}{I(0, 1)} = \\frac{3\\mu + 2}{5} = 1 - \\frac{3}{5}(1 - \\mu) \\implies u = \\mathbf{\\frac{3}{5} = 0.60}, \\qquad \\frac{I(0, 0^+)}{I(0, 1)} = 1 - u = \\mathbf{\\frac{2}{5} = 0.40} $$</p>

<p><strong>(b) Eddington–Barbier Relation, Photospheric Depth \\(\\tau_{\\mathrm{eff}}\\) &amp; Skin Temperature \\(T_0\\) (2.0 points):</strong><br>
Comparing \\(I(0, \\mu) = \\frac{3 F_{\\mathrm{bol}}}{4\\pi}(\\mu + 2/3)\\) with \\(S(\\tau) = \\frac{3 F_{\\mathrm{bol}}}{4\\pi}(\\tau + 2/3)\\) shows immediately that \\(\\mathbf{I(0, \\mu) = S(\\tau = \\mu)}\\): the intensity emerging at viewing cosine \\(\\mu\\) equals the source function at vertical optical depth \\(\\tau = \\mu\\). Since \\(S(\\tau) = \\frac{\\sigma_{\\mathrm{SB}}}{\\pi}T(\\tau)^4\\), the temperature profile is:</p>
<p>$$ T(\\tau)^4 = \\frac{3}{4}T_{\\mathrm{eff}}^4\\left(\\tau + \\frac{2}{3}\\right) $$</p>
<p>Setting \\(T(\\tau_{\\mathrm{eff}}) = T_{\\mathrm{eff}}\\) gives \\(\\frac{3}{4}(\\tau_{\\mathrm{eff}} + 2/3) = 1 \\implies \\mathbf{\\tau_{\\mathrm{eff}} = \\frac{2}{3}}\\). At the boundary \\(\\tau = 0\\):</p>
<p>$$ T_0 = 2^{-1/4} T_{\\mathrm{eff}} = 0.8409 \\times 5772\\text{ K} \\approx \\mathbf{4854\\text{ K}} $$</p>

<p><strong>(c) Verification of Bolometric Flux Conservation (1.5 points):</strong></p>
<p>$$ F_{\\mathrm{out}} = 2\\pi \\int_0^1 I(0, \\mu)\\,\\mu\\,d\\mu = \\frac{3}{2}F_{\\mathrm{bol}}\\int_0^1 \\left(\\mu^2 + \\frac{2}{3}\\mu\\right)d\\mu = \\frac{3}{2}F_{\\mathrm{bol}}\\left[\\frac{\\mu^3}{3} + \\frac{\\mu^2}{3}\\right]_0^1 = \\frac{3}{2}F_{\\mathrm{bol}}\\left(\\frac{2}{3}\\right) = \\mathbf{F_{\\mathrm{bol}} = \\sigma_{\\mathrm{SB}} T_{\\mathrm{eff}}^4} $$</p>

<p><strong>(d) Photospheric Scale Height, Density \\(\\rho_{\\mathrm{phot}}\\) &amp; Sharpness of the Solar Limb (3.5 points):</strong><br>
For an isothermal ideal gas at \\(T_0 = 4854\\text{ K}\\) with \\(\\mu_m = 1.26\\) and \\(m_H = 1.6736 \\times 10^{-27}\\text{ kg}\\), the pressure scale height is:</p>
<p>$$ H_P = \\frac{k_B T_0}{\\mu_m m_H g_\\odot} = \\frac{(1.3806 \\times 10^{-23})(4854)}{1.26(1.6736 \\times 10^{-27})(274)} \\approx 1.160 \\times 10^5\\text{ m} = \\mathbf{116.0\\text{ km}} $$</p>
<p>Since \\(\\rho(z) \\propto e^{-z/H_P}\\), we have \\(d\\rho = -\\frac{\\rho}{H_P}\\,dz \\implies -\\rho\\,dz = H_P\\,d\\rho\\). Integrating \\(d\\tau = \\kappa_0\\left(\\frac{\\rho}{\\rho_0}\\right)^\\alpha H_P\\,d\\rho\\) from \\(\\rho = 0\\) (\\(z = \\infty\\)) to \\(\\rho_{\\mathrm{phot}}\\):</p>
<p>$$ \\tau(\\rho) = \\frac{\\kappa_0 H_P \\rho_0}{1 + \\alpha}\\left(\\frac{\\rho}{\\rho_0}\\right)^{1+\\alpha} $$</p>
<p>With \\(\\alpha = 0.50\\) and \\(\\frac{\\kappa_0 H_P \\rho_0}{1.50} = \\frac{(0.030)(1.160 \\times 10^5)(2.50 \\times 10^{-4})}{1.50} = 0.5800\\), setting \\(\\tau_{\\mathrm{eff}} = \\frac{2}{3}\\) yields:</p>
<p>$$ \\rho_{\\mathrm{phot}} = \\rho_0\\left(\\frac{2/3}{0.5800}\\right)^{2/3} = 2.50 \\times 10^{-4} \\times (1.1494)^{2/3} \\approx \\mathbf{2.74 \\times 10^{-4}\\ \\mathrm{kg\\,m^{-3}}} $$</p>
<p>Because \\(\\tau(z) \\propto \\rho(z)^{1+\\alpha} \\propto e^{-(1+\\alpha)z/H_P} = e^{-z/H_\\tau}\\), the optical depth e-folds over the scale height:</p>
<p>$$ H_\\tau = \\frac{H_P}{1 + \\alpha} = \\frac{116.0\\text{ km}}{1.50} \\approx \\mathbf{77.3\\text{ km}} \\quad \\left(\\theta_{\\mathrm{limb}} = \\frac{77.3\\text{ km}}{1.496 \\times 10^8\\text{ km}} \\times 206,265'' \\approx \\mathbf{0.107''}\\right) $$</p>`
    },

    // Day 29 — 16.11.2026 (2026-W47)
    "2026-11-16": {
        type: "potd",
        date: "2026-11-16",
        startDate: "2026-11-16",
        endDate: "2026-11-16",
        isoWeek: "2026-W47",
        monthKey: "2026-11",
        uniqueId: "potd_2026_11_16",
        dayNumber: 29,
        scheduledDate: "16.11.2026",
        points: 10.0,
        title: "Saha Ionization and the Balmer Peak in Stellar Photospheres",
        author: "Matei",
        module: "T4 & T5 · Stellar Spectra & Statistical Mechanics",
        difficultyClass: "medium",
        difficultyText: "4.0 / 10.0",
        description: `<p>Hydrogen Balmer absorption lines (\\(n = 2 \\to m\\)) reach their maximum strength in A0V main-sequence stars (such as Vega, \\(T \\approx 9600\\text{ K}\\)) rather than in cooler solar-type stars or hotter O/B stars. Model a stellar photosphere as a pure hydrogen gas in local thermodynamic equilibrium (LTE) at constant electron pressure \\(P_e = n_e k_B T = 20.0\\text{ Pa}\\).</p>
<p>For neutral atomic hydrogen (\\(\\text{H I}\\)), the statistical weight of principal quantum level \\(n\\) is \\(g_n = 2n^2\\), the ground-state ionization energy is \\(\\chi_1 = 13.60\\text{ eV}\\), the \\(n = 2\\) excitation energy is \\(\\Delta E_{12} = 10.20\\text{ eV}\\), and the partition function may be approximated by the ground-state weight \\(Z_{\\mathrm{I}} \\simeq g_1 = 2\\) (with \\(g_{\\mathrm{II}} = 1\\) for a bare proton \\(\\text{H II}\\)). Use \\(m_e = 9.109 \\times 10^{-31}\\text{ kg}\\), \\(h = 6.626 \\times 10^{-34}\\ \\mathrm{J\\,s}\\), \\(k_B = 1.3806 \\times 10^{-23}\\ \\mathrm{J\\,K^{-1}} = 8.6173 \\times 10^{-5}\\ \\mathrm{eV\\,K^{-1}}\\), and \\(1\\text{ eV} = 1.6022 \\times 10^{-19}\\text{ J}\\).</p>
<ol type="a" style="padding-left: 20px; line-height: 1.8;">
    <li>Using the Boltzmann excitation formula, calculate the ratio \\(N_2 / N_1\\) of neutral hydrogen atoms in the first excited state (\\(n = 2\\)) to those in the ground state (\\(n = 1\\)) at \\(T_\\odot = 5772\\text{ K}\\), \\(T_{\\mathrm{A0}} = 9600\\text{ K}\\), and \\(T_{\\mathrm{B1}} = 25,000\\text{ K}\\). <em>(2.0 points)</em></li>
    <li>Write the Saha ionization equation in terms of the electron pressure \\(P_e\\):
    $$ \\frac{n_{\\mathrm{II}}}{n_{\\mathrm{I}}} P_e = \\frac{2 g_{\\mathrm{II}}}{Z_{\\mathrm{I}}}\\left(\\frac{2\\pi m_e k_B T}{h^2}\\right)^{3/2} k_B T\\,e^{-\\chi_1 / (k_B T)} $$
    Calculate the ionization ratio \\(n_{\\mathrm{II}} / n_{\\mathrm{I}}\\) and the ionized fraction \\(x \\equiv \\frac{n_{\\mathrm{II}}}{n_{\\mathrm{I}} + n_{\\mathrm{II}}}\\) at \\(T_\\odot = 5772\\text{ K}\\), \\(T_{\\mathrm{A0}} = 9600\\text{ K}\\), and \\(T_{\\mathrm{B1}} = 25,000\\text{ K}\\). <em>(3.0 points)</em></li>
    <li>Determine the temperature \\(T_{1/2}\\) at which hydrogen is exactly \\(50\\%\\) ionized (\\(x = 0.50\\)) at \\(P_e = 20.0\\text{ Pa}\\). <em>(2.0 points)</em></li>
    <li>Combine parts (a) and (b) to compute the fraction of <em>all</em> hydrogen nuclei (neutral plus ionized) that reside in the \\(n = 2\\) state, \\(f_{n=2}(T) = (1 - x)\\frac{N_2 / N_1}{1 + N_2 / N_1}\\), at the three temperatures, and explain physically why the Balmer lines peak near \\(T \\approx 9600\\text{ K}\\). <em>(3.0 points)</em></li>
</ol>`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 16px;">Concept: Boltzmann excitation vs. Saha thermal ionization in stellar atmospheres, and the physical origin of the Harvard spectral sequence.</p>

<img src="assets/img/figures/potd/potd_2026_11_16_sol.svg" alt="POTD Day 29 Solution — Boltzmann Excitation, Saha Ionization & Balmer Peak" class="user-diagram" onclick="window.openImageModal(this)">

<p><strong>(a) Boltzmann Excitation Ratio \\(N_2 / N_1\\) (2.0 points):</strong><br>
With \\(g_1 = 2(1)^2 = 2\\), \\(g_2 = 2(2)^2 = 8\\) (\\(g_2 / g_1 = 4\\)), and \\(\\Delta E_{12} = 10.20\\text{ eV}\\), the Boltzmann equation is \\(\\frac{N_2}{N_1} = 4\\exp\\!\\left(-\\frac{10.20\\text{ eV}}{k_B T}\\right)\\):</p>
<ul>
    <li><strong>At \\(T_\\odot = 5772\\text{ K}\\) (\\(k_B T = 0.4974\\text{ eV}\\)):</strong>
    $$ \\frac{N_2}{N_1} = 4\\exp\\!\\left(-\\frac{10.20}{0.4974}\\right) = 4 e^{-20.507} \\approx \\mathbf{4.95 \\times 10^{-9}} $$</li>
    <li><strong>At \\(T_{\\mathrm{A0}} = 9600\\text{ K}\\) (\\(k_B T = 0.8273\\text{ eV}\\)):</strong>
    $$ \\frac{N_2}{N_1} = 4\\exp\\!\\left(-\\frac{10.20}{0.8273}\\right) = 4 e^{-12.330} \\approx \\mathbf{1.77 \\times 10^{-5}} $$</li>
    <li><strong>At \\(T_{\\mathrm{B1}} = 25,000\\text{ K}\\) (\\(k_B T = 2.154\\text{ eV}\\)):</strong>
    $$ \\frac{N_2}{N_1} = 4\\exp\\!\\left(-\\frac{10.20}{2.154}\\right) = 4 e^{-4.735} \\approx \\mathbf{3.51 \\times 10^{-2}} $$</li>
</ul>

<p><strong>(b) Saha Ionization Ratio &amp; Ionized Fraction \\(x\\) (3.0 points):</strong><br>
Since \\(\\frac{2 g_{\\mathrm{II}}}{Z_{\\mathrm{I}}} = \\frac{2(1)}{2} = 1\\), we evaluate the Saha prefactor \\(C_{\\mathrm{Saha}} = \\left(\\frac{2\\pi m_e k_B}{h^2}\\right)^{3/2}k_B \\approx 3.335 \\times 10^7\\ \\mathrm{Pa\\,K^{-5/2}}\\), so that \\(\\frac{n_{\\mathrm{II}}}{n_{\\mathrm{I}}} = \\frac{C_{\\mathrm{Saha}} T^{5/2}}{P_e}e^{-\\chi_1 / (k_B T)}\\) with \\(P_e = 20.0\\text{ Pa}\\):</p>
<ul>
    <li><strong>At \\(T_\\odot = 5772\\text{ K}\\):</strong> \\(\\chi_1 / (k_B T) = 27.342\\), \\(T^{5/2} = 2.529 \\times 10^9\\ \\mathrm{K^{5/2}}\\):
    $$ \\frac{n_{\\mathrm{II}}}{n_{\\mathrm{I}}} = \\frac{(3.335 \\times 10^7)(2.529 \\times 10^9)}{20.0}e^{-27.342} \\approx \\mathbf{5.65 \\times 10^{-6}}, \\qquad x \\approx \\mathbf{5.65 \\times 10^{-6}} $$</li>
    <li><strong>At \\(T_{\\mathrm{A0}} = 9600\\text{ K}\\):</strong> \\(\\chi_1 / (k_B T) = 16.440\\), \\(T^{5/2} = 8.918 \\times 10^9\\ \\mathrm{K^{5/2}}\\):
    $$ \\frac{n_{\\mathrm{II}}}{n_{\\mathrm{I}}} = \\frac{(3.335 \\times 10^7)(8.918 \\times 10^9)}{20.0}e^{-16.440} \\approx \\mathbf{1.078}, \\qquad x = \\frac{1.078}{2.078} \\approx \\mathbf{0.519} \\ (51.9\\%) $$</li>
    <li><strong>At \\(T_{\\mathrm{B1}} = 25,000\\text{ K}\\):</strong> \\(\\chi_1 / (k_B T) = 6.313\\), \\(T^{5/2} = 9.766 \\times 10^{10}\\ \\mathrm{K^{5/2}}\\):
    $$ \\frac{n_{\\mathrm{II}}}{n_{\\mathrm{I}}} = \\frac{(3.335 \\times 10^7)(9.766 \\times 10^{10})}{20.0}e^{-6.313} \\approx \\mathbf{2.95 \\times 10^5}, \\qquad x \\approx \\mathbf{0.9999966} \\quad (1 - x \\approx 3.39 \\times 10^{-6}) $$</li>
</ul>

<p><strong>(c) Half-Ionization Temperature \\(T_{1/2}\\) (2.0 points):</strong><br>
Setting \\(x = 0.50 \\iff \\frac{n_{\\mathrm{II}}}{n_{\\mathrm{I}}} = 1\\) requires \\(C_{\\mathrm{Saha}} T_{1/2}^{5/2} e^{-157,809\\text{ K} / T_{1/2}} = 20.0\\text{ Pa}\\). Iterating near \\(9600\\text{ K}\\) yields:</p>
<p>$$ T_{1/2} \\approx \\mathbf{9555\\text{ K}} $$</p>

<p><strong>(d) Fraction of Total Hydrogen in \\(n = 2\\) &amp; Physical Interpretation (3.0 points):</strong><br>
Evaluating \\(f_{n=2}(T) = (1 - x)\\frac{N_2 / N_1}{1 + N_2 / N_1}\\):</p>
<ul>
    <li><strong>At \\(T_\\odot = 5772\\text{ K}\\):</strong> \\(f_{n=2} \\approx (1.000)(4.95 \\times 10^{-9}) = \\mathbf{4.95 \\times 10^{-9}}\\)</li>
    <li><strong>At \\(T_{\\mathrm{A0}} = 9600\\text{ K}\\):</strong> \\(f_{n=2} \\approx (0.481)(1.77 \\times 10^{-5}) = \\mathbf{8.50 \\times 10^{-6}}\\)</li>
    <li><strong>At \\(T_{\\mathrm{B1}} = 25,000\\text{ K}\\):</strong> \\(f_{n=2} \\approx (3.39 \\times 10^{-6})\\frac{0.0351}{1.0351} = \\mathbf{1.15 \\times 10^{-7}}\\)</li>
</ul>
<p>In cool stars (\\(T \\sim 5800\\text{ K}\\)), virtually all hydrogen is neutral, but thermal collisions are too weak to populate the \\(n = 2\\) level (\\(10.2\\text{ eV}\\) above ground). In hot stars (\\(T \\gtrsim 20,000\\text{ K}\\)), excitation is efficient, but nearly all neutral hydrogen is destroyed by thermal ionization. The product \\((1 - x)\\times (N_2/N_1)\\) therefore peaks sharply around \\(T \\approx 9600\\text{ K}\\) in A0 stars.</p>`
    },

    // Day 30 — 17.11.2026 (2026-W47)
    "2026-11-17": {
        type: "potd",
        date: "2026-11-17",
        startDate: "2026-11-17",
        endDate: "2026-11-17",
        isoWeek: "2026-W47",
        monthKey: "2026-11",
        uniqueId: "potd_2026_11_17",
        dayNumber: 30,
        scheduledDate: "17.11.2026",
        points: 10.0,
        title: "Dispersion Delay and Faraday Rotation of a Fast Radio Burst",
        author: "Matei",
        module: "T6 & T12 · Plasma Astrophysics & Intergalactic Medium",
        difficultyClass: "medium",
        difficultyText: "3.9 / 10.0",
        description: `<p>A cosmological Fast Radio Burst (FRB) is detected across a receiver band spanning \\(\\nu_1 = 400.0\\text{ MHz}\\) to \\(\\nu_2 = 800.0\\text{ MHz}\\). As the radio pulse propagates through cold ionized plasma of electron number density \\(n_e\\) along path length \\(D\\), it obeys the dispersion relation \\(\\omega^2 = \\omega_p^2 + c^2 k^2\\), where \\(\\omega_p = \\sqrt{\\frac{n_e e^2}{\\varepsilon_0 m_e}}\\) is the electron plasma angular frequency. The total observed dispersion measure is \\(\\mathrm{DM} \\equiv \\int_0^D n_e\\,dl = 500.0\\ \\mathrm{pc\\,cm^{-3}}\\). Neglect cosmological redshift factors in the local propagation equations and use \\(e = 1.6022 \\times 10^{-19}\\text{ C}\\), \\(m_e = 9.1094 \\times 10^{-31}\\text{ kg}\\), \\(\\varepsilon_0 = 8.8542 \\times 10^{-12}\\ \\mathrm{F\\,m^{-1}}\\), \\(c = 2.9979 \\times 10^8\\ \\mathrm{m\\,s^{-1}}\\), and \\(1\\text{ pc} = 3.0857 \\times 10^{16}\\text{ m}\\).</p>
<ol type="a" style="padding-left: 20px; line-height: 1.8;">
    <li>From \\(\\omega^2 = \\omega_p^2 + c^2 k^2\\), prove that the phase velocity \\(v_{\\mathrm{ph}} = \\omega / k\\) and group velocity \\(v_g = d\\omega / dk\\) satisfy \\(v_{\\mathrm{ph}} v_g = c^2\\). Assuming \\(\\nu \\gg \\nu_p = \\omega_p / (2\\pi)\\), expand the travel time \\(t(\\nu) = \\int_0^D \\frac{dl}{v_g(\\nu)}\\) to show that the arrival-time delay relative to infinite frequency is \\(\\Delta t(\\nu) = \\mathcal{D}\\frac{\\mathrm{DM}}{\\nu^2}\\), and calculate the dispersion constant \\(\\mathcal{D} = \\frac{e^2}{8\\pi^2 \\varepsilon_0 m_e c}\\) in \\(\\mathrm{s\\,MHz^2\\,pc^{-1}\\,cm^3}\\). <em>(3.0 points)</em></li>
    <li>Calculate the arrival-time sweep \\(\\Delta t_{12} = t(\\nu_1) - t(\\nu_2)\\) (in seconds) between the \\(400.0\\text{ MHz}\\) and \\(800.0\\text{ MHz}\\) channels, and determine the instantaneous frequency-drift rate \\(\\left.\\frac{d\\nu}{dt}\\right|_{\\nu_2}\\) (in \\(\\mathrm{MHz\\,s^{-1}}\\)) at \\(\\nu_2 = 800.0\\text{ MHz}\\). <em>(2.5 points)</em></li>
    <li>Subtracting the foreground Milky Way contribution \\(\\mathrm{DM}_{\\mathrm{MW}} = 85.0\\ \\mathrm{pc\\,cm^{-3}}\\) and the FRB host-galaxy contribution \\(\\mathrm{DM}_{\\mathrm{host}} = 65.0\\ \\mathrm{pc\\,cm^{-3}}\\), estimate the distance \\(D\\) (in \\(\\text{Gpc}\\)) to the host galaxy given a mean intergalactic electron density of \\(n_{e,\\mathrm{IGM}} = 2.10 \\times 10^{-7}\\ \\mathrm{cm^{-3}}\\). <em>(2.0 points)</em></li>
    <li>The burst is linearly polarized, and its polarization position angle \\(\\psi(\\lambda) = \\psi_0 + \\mathrm{RM}\\,\\lambda^2\\) rotates by \\(\\Delta\\psi = 45.0\\text{ rad}\\) between \\(\\nu_2 = 800.0\\text{ MHz}\\) and \\(\\nu_1 = 400.0\\text{ MHz}\\), where \\(\\mathrm{RM} = 0.812 \\int n_e\\,[\\mathrm{cm^{-3}}]\\,B_\\parallel\\,[\\mu\\mathrm{G}]\\,dl\\,[\\mathrm{pc}]\\ \\mathrm{rad\\,m^{-2}}\\). Calculate \\(\\mathrm{RM}\\), and assuming the Faraday rotation occurs entirely inside the host galaxy's ionized region (\\(\\mathrm{DM}_{\\mathrm{host}} = 65.0\\ \\mathrm{pc\\,cm^{-3}}\\)), find the density-weighted line-of-sight magnetic field \\(\\langle B_\\parallel \\rangle\\) in microgauss (\\(\\mu\\mathrm{G}\\)). <em>(2.5 points)</em></li>
</ol>`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 16px;">Concept: Cold-plasma electromagnetic wave dispersion, intergalactic baryon column density, and magneto-ionic Faraday rotation.</p>

<img src="assets/img/figures/potd/potd_2026_11_17_sol.svg" alt="POTD Day 30 Solution — FRB Cold-Plasma Dispersion Sweep & Faraday Rotation" class="user-diagram" onclick="window.openImageModal(this)">

<p><strong>(a) Group Velocity &amp; Derivation of the Dispersion Constant \\(\\mathcal{D}\\) (3.0 points):</strong><br>
Differentiating \\(\\omega^2 = \\omega_p^2 + c^2 k^2\\) gives \\(2\\omega\\,d\\omega = 2c^2 k\\,dk \\implies v_g = \\frac{d\\omega}{dk} = \\frac{c^2 k}{\\omega} = \\frac{c^2}{v_{\\mathrm{ph}}}\\), proving \\(\\mathbf{v_{\\mathrm{ph}} v_g = c^2}\\). Expressing \\(v_g\\) in terms of frequency \\(\\nu = \\omega / (2\\pi)\\):</p>
<p>$$ v_g(\\nu) = c\\sqrt{1 - \\frac{\\nu_p^2}{\\nu^2}} \\implies \\frac{1}{v_g(\\nu)} \\simeq \\frac{1}{c}\\left(1 + \\frac{\\nu_p^2}{2\\nu^2}\\right) = \\frac{1}{c} + \\frac{e^2 n_e}{8\\pi^2 \\varepsilon_0 m_e c\\,\\nu^2} $$</p>
<p>Integrating along the line of sight \\(l \\in [0, D]\\) and subtracting the vacuum light-travel time \\(t(\\infty) = D/c\\):</p>
<p>$$ \\Delta t(\\nu) = \\left(\\frac{e^2}{8\\pi^2 \\varepsilon_0 m_e c}\\right)\\frac{1}{\\nu^2}\\int_0^D n_e\\,dl = \\mathcal{D}\\frac{\\mathrm{DM}}{\\nu^2} $$</p>
<p>Converting \\(1\\ \\mathrm{pc\\,cm^{-3}} = 3.0857 \\times 10^{22}\\ \\mathrm{m^{-2}}\\) and \\(1\\text{ MHz}^2 = 10^{12}\\ \\mathrm{s^{-2}}\\):</p>
<p>$$ \\mathcal{D} = \\frac{(1.6022 \\times 10^{-19})^2 (3.0857 \\times 10^{22})}{8\\pi^2 (8.8542 \\times 10^{-12})(9.1094 \\times 10^{-31})(2.9979 \\times 10^8)(10^{12})} \\approx \\mathbf{4.149 \\times 10^3\\ \\mathrm{s\\,MHz^2\\,pc^{-1}\\,cm^3}} $$</p>

<p><strong>(b) Pulse Sweep Delay \\(\\Delta t_{12}\\) &amp; Instantaneous Chirp Rate (2.5 points):</strong><br>
For \\(\\mathrm{DM} = 500.0\\ \\mathrm{pc\\,cm^{-3}}\\), \\(\\nu_1 = 400.0\\text{ MHz}\\), and \\(\\nu_2 = 800.0\\text{ MHz}\\):</p>
<p>$$ \\Delta t_{12} = (4.149 \\times 10^3)(500.0)\\left(\\frac{1}{400.0^2} - \\frac{1}{800.0^2}\\right) = 2.0745 \\times 10^6 \\times 4.6875 \\times 10^{-6}\\text{ s} \\approx \\mathbf{9.72\\text{ s}} $$</p>
<p>Differentiating \\(t(\\nu) = t(\\infty) + \\mathcal{D}\\,\\mathrm{DM}\\,\\nu^{-2}\\) gives \\(\\frac{dt}{d\\nu} = -\\frac{2\\mathcal{D}\\,\\mathrm{DM}}{\\nu^3}\\), so at \\(\\nu_2 = 800.0\\text{ MHz}\\):</p>
<p>$$ \\left.\\frac{d\\nu}{dt}\\right|_{\\nu_2} = -\\frac{\\nu_2^3}{2\\mathcal{D}\\,\\mathrm{DM}} = -\\frac{(800.0)^3}{2(2.0745 \\times 10^6)} \\approx \\mathbf{-123.4\\ \\mathrm{MHz\\,s^{-1}}} $$</p>

<p><strong>(c) Intergalactic Dispersion Measure &amp; Distance \\(D\\) (2.0 points):</strong><br>
The intergalactic medium contribution is \\(\\mathrm{DM}_{\\mathrm{IGM}} = 500.0 - 85.0 - 65.0 = 350.0\\ \\mathrm{pc\\,cm^{-3}}\\). Dividing by \\(n_{e,\\mathrm{IGM}} = 2.10 \\times 10^{-7}\\ \\mathrm{cm^{-3}}\\):</p>
<p>$$ D = \\frac{\\mathrm{DM}_{\\mathrm{IGM}}}{n_{e,\\mathrm{IGM}}} = \\frac{350.0\\ \\mathrm{pc\\,cm^{-3}}}{2.10 \\times 10^{-7}\\ \\mathrm{cm^{-3}}} \\approx 1.667 \\times 10^9\\text{ pc} = \\mathbf{1.67\\text{ Gpc}} $$</p>

<p><strong>(d) Rotation Measure \\(\\mathrm{RM}\\) &amp; Host Magnetic Field \\(\\langle B_\\parallel \\rangle\\) (2.5 points):</strong><br>
The wavelengths at \\(400.0\\text{ MHz}\\) and \\(800.0\\text{ MHz}\\) are \\(\\lambda_1 = \\frac{c}{\\nu_1} = 0.7495\\text{ m}\\) and \\(\\lambda_2 = \\frac{c}{\\nu_2} = 0.3747\\text{ m}\\):</p>
<p>$$ \\mathrm{RM} = \\frac{\\Delta\\psi}{\\lambda_1^2 - \\lambda_2^2} = \\frac{45.0\\text{ rad}}{(0.7495)^2 - (0.3747)^2\\ \\mathrm{m^2}} = \\frac{45.0}{0.4213} \\approx \\mathbf{106.8\\ \\mathrm{rad\\,m^{-2}}} $$</p>
<p>Using \\(\\mathrm{RM} = 0.812\\,\\mathrm{DM}_{\\mathrm{host}} \\langle B_\\parallel \\rangle\\):</p>
<p>$$ \\langle B_\\parallel \\rangle = \\frac{\\mathrm{RM}}{0.812\\,\\mathrm{DM}_{\\mathrm{host}}} = \\frac{106.8}{0.812 \\times 65.0} \\approx \\mathbf{2.02\\ \\mu\\mathrm{G}} $$</p>`
    },

    // Day 31 — 18.11.2026 (2026-W47)
    "2026-11-18": {
        type: "potd",
        date: "2026-11-18",
        startDate: "2026-11-18",
        endDate: "2026-11-18",
        isoWeek: "2026-W47",
        monthKey: "2026-11",
        uniqueId: "potd_2026_11_18",
        dayNumber: 31,
        scheduledDate: "18.11.2026",
        points: 10.0,
        title: "Synchrotron Cooling and the Spectral Aging Break of a Radio Galaxy Lobe",
        author: "Matei",
        module: "T2 & T11 · Relativistic Radiation & High-Energy Astrophysics",
        difficultyClass: "medium",
        difficultyText: "4.2 / 10.0",
        description: `<p>Ultra-relativistic electrons with Lorentz factor \\(\\gamma \\gg 1\\) and isotropic pitch angles populate the extended radio lobe of an active galaxy at redshift \\(z \\approx 0\\), where the uniform magnetic field strength is \\(B = 1.50\\text{ nT} = 15.0\\ \\mu\\mathrm{G}\\). The electrons lose energy both to synchrotron radiation in the lobe's magnetic field and to inverse-Compton (IC) scattering off the Cosmic Microwave Background (\\(T_{\\mathrm{CMB}} = 2.725\\text{ K}\\)) at a total rate:</p>
<p>$$ -\\frac{dE}{dt} = P_{\\mathrm{syn}} + P_{\\mathrm{IC}} = \\frac{4}{3}\\sigma_T c \\gamma^2 \\left(U_B + U_{\\mathrm{CMB}}\\right) $$</p>
<p>where \\(U_B = \\frac{B^2}{2\\mu_0}\\) and \\(U_{\\mathrm{CMB}} = \\frac{4\\sigma_{\\mathrm{SB}}}{c}T_{\\mathrm{CMB}}^4\\). Use \\(\\sigma_T = 6.652 \\times 10^{-29}\\ \\mathrm{m^2}\\), \\(e = 1.6022 \\times 10^{-19}\\text{ C}\\), \\(m_e = 9.1094 \\times 10^{-31}\\text{ kg}\\) (\\(m_e c^2 = 0.5110\\text{ MeV}\\)), \\(\\mu_0 = 4\\pi \\times 10^{-7}\\ \\mathrm{N\\,A^{-2}}\\), and \\(\\sigma_{\\mathrm{SB}} = 5.670 \\times 10^{-8}\\ \\mathrm{W\\,m^{-2}\\,K^{-4}}\\).</p>
<ol type="a" style="padding-left: 20px; line-height: 1.8;">
    <li>Calculate the magnetic energy density \\(U_B\\) and the CMB photon energy density \\(U_{\\mathrm{CMB}}\\) in \\(\\mathrm{J\\,m^{-3}}\\), the ratio \\(P_{\\mathrm{IC}} / P_{\\mathrm{syn}}\\), and the CMB-equivalent magnetic field \\(B_{\\mathrm{CMB}} = \\sqrt{2\\mu_0 U_{\\mathrm{CMB}}}\\) in \\(\\mu\\mathrm{G}\\). <em>(2.0 points)</em></li>
    <li>An electron of Lorentz factor \\(\\gamma\\) radiates most of its synchrotron power near the characteristic frequency \\(\\nu_c = \\frac{3}{4\\pi}\\gamma^2 \\frac{e B}{m_e}\\). Calculate \\(\\gamma\\) and the electron energy \\(E = \\gamma m_e c^2\\) (in \\(\\mathrm{GeV}\\)) for electrons emitting at \\(\\nu_c = 1.40\\text{ GHz}\\). <em>(2.0 points)</em></li>
    <li>Integrate the cooling equation \\(\\frac{d\\gamma}{dt} = -\\frac{4\\sigma_T}{3 m_e c}(U_B + U_{\\mathrm{CMB}})\\gamma^2\\) for an electron injected with very high initial Lorentz factor \\(\\gamma_0 \\to \\infty\\) at \\(t = 0\\) to find the maximum Lorentz factor \\(\\gamma_{\\mathrm{br}}(t)\\) surviving at age \\(t\\). If radio observations reveal a synchrotron cooling break at \\(\\nu_{\\mathrm{br}} = 5.00\\text{ GHz}\\), determine the spectral age \\(t_{\\mathrm{age}}\\) of the plasma lobe in millions of years (\\(\\text{Myr}\\)). <em>(3.5 points)</em></li>
    <li>At the jet termination shock, relativistic electrons are continuously injected with a power-law energy spectrum \\(Q(E) \\propto E^{-p}\\) with \\(p = 2.40\\). Using the monochromatic approximation where an electron of energy \\(E\\) radiates at \\(\\nu \\propto E^2\\) with power \\(\\propto E^2\\), derive the optically thin flux-density spectral index \\(\\alpha_{\\mathrm{inj}}\\) (defined by \\(F_\\nu \\propto \\nu^{-\\alpha}\\)) below \\(\\nu_{\\mathrm{br}}\\), and show that above \\(\\nu_{\\mathrm{br}}\\) radiative cooling steepens the steady-state integrated lobe spectrum to \\(\\alpha_{\\mathrm{cool}} = \\alpha_{\\mathrm{inj}} + 0.50\\). <em>(2.5 points)</em></li>
</ol>`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 16px;">Concept: Relativistic synchrotron and inverse-Compton energy losses, Kardashev–Pacholczyk spectral aging, and power-law index steepening.</p>

<img src="assets/img/figures/potd/potd_2026_11_18_sol.svg" alt="POTD Day 31 Solution — Continuous-Injection Synchrotron Cooling Break" class="user-diagram" onclick="window.openImageModal(this)">

<p><strong>(a) Magnetic vs. CMB Energy Densities &amp; \\(B_{\\mathrm{CMB}}\\) (2.0 points):</strong><br>
For \\(B = 1.50 \\times 10^{-9}\\text{ T}\\) and \\(T_{\\mathrm{CMB}} = 2.725\\text{ K}\\):</p>
<p>$$ U_B = \\frac{B^2}{2\\mu_0} = \\frac{(1.50 \\times 10^{-9})^2}{2(4\\pi \\times 10^{-7})} \\approx \\mathbf{8.952 \\times 10^{-13}\\ \\mathrm{J\\,m^{-3}}} $$</p>
<p>$$ U_{\\mathrm{CMB}} = \\frac{4\\sigma_{\\mathrm{SB}}}{c}T_{\\mathrm{CMB}}^4 = \\frac{4(5.670 \\times 10^{-8})}{2.998 \\times 10^8}(2.725)^4 \\approx \\mathbf{4.171 \\times 10^{-14}\\ \\mathrm{J\\,m^{-3}}} $$</p>
<p>The ratio of inverse-Compton to synchrotron power and the equivalent CMB magnetic field are:</p>
<p>$$ \\frac{P_{\\mathrm{IC}}}{P_{\\mathrm{syn}}} = \\frac{U_{\\mathrm{CMB}}}{U_B} \\approx \\mathbf{0.0466} \\ (4.66\\%), \\qquad B_{\\mathrm{CMB}} = \\sqrt{2\\mu_0 U_{\\mathrm{CMB}}} \\approx 3.24 \\times 10^{-10}\\text{ T} = \\mathbf{3.24\\ \\mu\\mathrm{G}} $$</p>

<p><strong>(b) Lorentz Factor &amp; Electron Energy at \\(\\nu_c = 1.40\\text{ GHz}\\) (2.0 points):</strong><br>
The non-relativistic cyclotron frequency is \\(\\nu_L = \\frac{eB}{2\\pi m_e} = \\frac{(1.6022 \\times 10^{-19})(1.50 \\times 10^{-9})}{2\\pi(9.1094 \\times 10^{-31})} \\approx 41.99\\text{ Hz}\\). From \\(\\nu_c = \\frac{3}{2}\\gamma^2 \\nu_L\\):</p>
<p>$$ \\gamma = \\sqrt{\\frac{2\\nu_c}{3\\nu_L}} = \\sqrt{\\frac{2(1.40 \\times 10^9\\text{ Hz})}{3(41.99\\text{ Hz})}} \\approx \\mathbf{4715} $$</p>
<p>$$ E = \\gamma m_e c^2 = 4715 \\times 0.5110\\text{ MeV} \\approx 2409\\text{ MeV} = \\mathbf{2.41\\text{ GeV}} $$</p>

<p><strong>(c) Radiative Cooling Integration &amp; Spectral Age at \\(\\nu_{\\mathrm{br}} = 5.00\\text{ GHz}\\) (3.5 points):</strong><br>
Writing \\(\\frac{d\\gamma}{dt} = -\\beta_c \\gamma^2\\) where \\(\\beta_c = \\frac{4\\sigma_T(U_B + U_{\\mathrm{CMB}})}{3 m_e c}\\), separating variables \\(-\\gamma^{-2}d\\gamma = \\beta_c\\,dt\\), and integrating from \\(\\gamma_0 \\to \\infty\\) at \\(t = 0\\) to \\(\\gamma_{\\mathrm{br}}\\) at age \\(t\\) gives:</p>
<p>$$ \\frac{1}{\\gamma_{\\mathrm{br}}} - \\frac{1}{\\gamma_0} = \\beta_c t \\implies \\mathbf{\\gamma_{\\mathrm{br}}(t) = \\frac{1}{\\beta_c t} = \\frac{3 m_e c}{4\\sigma_T (U_B + U_{\\mathrm{CMB}})t}} $$</p>
<p>At the break frequency \\(\\nu_{\\mathrm{br}} = 5.00\\text{ GHz}\\), the corresponding Lorentz factor is \\(\\gamma_{\\mathrm{br}} = \\sqrt{\\frac{2(5.00 \\times 10^9)}{3(41.99)}} \\approx 8910\\). With \\(U_{\\mathrm{tot}} = U_B + U_{\\mathrm{CMB}} = 9.369 \\times 10^{-13}\\ \\mathrm{J\\,m^{-3}}\\):</p>
<p>$$ \\beta_c = \\frac{4(6.652 \\times 10^{-29})(9.369 \\times 10^{-13})}{3(9.1094 \\times 10^{-31})(2.998 \\times 10^8)} \\approx 3.043 \\times 10^{-20}\\ \\mathrm{s^{-1}} $$</p>
<p>$$ t_{\\mathrm{age}} = \\frac{1}{\\beta_c \\gamma_{\\mathrm{br}}} = \\frac{1}{(3.043 \\times 10^{-20}\\ \\mathrm{s^{-1}})(8910)} \\approx 3.688 \\times 10^{15}\\text{ s} \\approx \\mathbf{117\\text{ Myr}} $$</p>

<p><strong>(d) Injection Spectral Index \\(\\alpha_{\\mathrm{inj}}\\) &amp; Cooling Steepening \\(\\alpha_{\\mathrm{cool}}\\) (2.5 points):</strong><br>
Below \\(\\nu_{\\mathrm{br}}\\), the electron energy distribution retains the injected power law \\(N(E) \\propto E^{-p}\\). Since \\(\\nu \\propto E^2\\) (\\(dE/d\\nu \\propto \\nu^{-1/2}\\)) and single-electron power scales as \\(P(E) \\propto E^2\\), the emissivity scales as:</p>
<p>$$ F_\\nu \\propto N(E) P(E)\\frac{dE}{d\\nu} \\propto \\left(\\nu^{1/2}\\right)^{-p}\\left(\\nu^{1/2}\\right)^2 \\nu^{-1/2} = \\nu^{-(p - 1)/2} \\implies \\alpha_{\\mathrm{inj}} = \\frac{p - 1}{2} = \\frac{2.40 - 1}{2} = \\mathbf{0.70} $$</p>
<p>Above \\(\\nu_{\\mathrm{br}}\\), continuous injection balanced by radiative cooling (\\(\\frac{\\partial}{\\partial E}[\\dot{E} N(E)] = Q(E) \\propto E^{-p}\\) with \\(\\dot{E} \\propto -E^2\\)) produces a steady-state electron distribution \\(N(E) \\propto \\frac{1}{E^2}\\int_E^\\infty (E')^{-p}dE' \\propto E^{-(p+1)}\\). Increasing the electron index from \\(p\\) to \\(p + 1\\) increases the synchrotron spectral index by \\(\\Delta\\alpha = \\frac{1}{2}\\):</p>
<p>$$ \\alpha_{\\mathrm{cool}} = \\frac{(p + 1) - 1}{2} = \\alpha_{\\mathrm{inj}} + 0.50 = \\mathbf{1.20} $$</p>`
    },

    // Day 32 — 19.11.2026 (2026-W47)
    "2026-11-19": {
        type: "potd",
        date: "2026-11-19",
        startDate: "2026-11-19",
        endDate: "2026-11-19",
        isoWeek: "2026-W47",
        monthKey: "2026-11",
        uniqueId: "potd_2026_11_19",
        dayNumber: 32,
        scheduledDate: "19.11.2026",
        points: 10.0,
        title: "Chandrasekhar's White Dwarf: Fermi Degeneracy and the Mass–Radius Law",
        author: "Matei",
        module: "T5 & T8 · Degenerate Matter & Compact Remnants",
        difficultyClass: "medium",
        difficultyText: "4.1 / 10.0",
        description: `<p>A carbon-oxygen white dwarf of mass \\(M = 0.70\\,M_\\odot\\) (composed of fully ionized \\({}^{12}\\mathrm{C}\\) and \\({}^{16}\\mathrm{O}\\) nuclei with electron mean molecular weight \\(\\mu_e = A / Z = 2.00\\)) is modeled as a homogeneous sphere of uniform density \\(\\rho\\) supported against gravity by a completely degenerate electron gas. Use \\(\\hbar = 1.0546 \\times 10^{-34}\\ \\mathrm{J\\,s}\\), \\(m_e = 9.1094 \\times 10^{-31}\\text{ kg}\\), \\(m_u = 1.6605 \\times 10^{-27}\\text{ kg}\\), \\(G = 6.674 \\times 10^{-11}\\ \\mathrm{m^3\\,kg^{-1}\\,s^{-2}}\\), \\(M_\\odot = 1.989 \\times 10^{30}\\text{ kg}\\), and \\(R_\\oplus = 6371\\text{ km}\\).</p>
<ol type="a" style="padding-left: 20px; line-height: 1.8;">
    <li>By filling all momentum states up to the Fermi momentum \\(p_F\\) with two electron spin states per phase-space volume \\(h^3 = (2\\pi\\hbar)^3\\), show that \\(p_F = \\hbar(3\\pi^2 n_e)^{1/3}\\), where \\(n_e = \\frac{\\rho}{\\mu_e m_u}\\). Using the pressure integral \\(P = \\frac{1}{3}\\int_0^{p_F} v(p)\\,p\\,\\frac{8\\pi p^2\\,dp}{(2\\pi\\hbar)^3}\\) in the non-relativistic limit (\\(v = p / m_e\\)), prove that:
    $$ P_{\\mathrm{NR}} = \\frac{(3\\pi^2)^{2/3}\\hbar^2}{5 m_e (\\mu_e m_u)^{5/3}}\\rho^{5/3} \\equiv K_{\\mathrm{NR}}\\rho^{5/3} $$ <em>(2.5 points)</em></li>
    <li>Equating \\(P_{\\mathrm{NR}}\\) to the central hydrostatic pressure of a uniform sphere \\(P_c = \\frac{3}{8\\pi}\\frac{G M^2}{R^4}\\), derive the exact symbolic formula for the white dwarf radius \\(R(M)\\), prove that \\(R \\propto M^{-1/3}\\mu_e^{-5/3}\\), and calculate \\(R\\) (in km and Earth radii \\(R_\\oplus\\)) and the density \\(\\rho\\) (in \\(\\mathrm{kg\\,m^{-3}}\\)) for the \\(0.70\\,M_\\odot\\) white dwarf. <em>(3.0 points)</em></li>
    <li>Calculate the electron Fermi kinetic energy \\(E_F = \\frac{p_F^2}{2m_e}\\) (in \\(\\text{keV}\\)) and Fermi temperature \\(T_F = E_F / k_B\\). If the white dwarf's interior has an isothermal temperature of \\(T_c = 1.50 \\times 10^7\\text{ K}\\), calculate the ratio \\(T_F / T_c\\) to verify whether the zero-temperature degeneracy approximation is valid. <em>(2.0 points)</em></li>
    <li>In the ultra-relativistic limit (\\(v \\to c\\)), the electron degeneracy pressure becomes \\(P_{\\mathrm{UR}} = \\frac{(3\\pi^2)^{1/3}\\hbar c}{4(\\mu_e m_u)^{4/3}}\\rho^{4/3}\\). Equate \\(P_{\\mathrm{UR}}\\) to \\(P_c = \\frac{3}{8\\pi}\\frac{G M^2}{R^4}\\) to show that \\(R\\) cancels out completely, and calculate the resulting uniform-density Chandrasekhar limiting mass \\(M_{\\mathrm{Ch}}\\) in solar masses. <em>(2.5 points)</em></li>
</ol>`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 16px;">Concept: Quantum statistical mechanics of a Fermi-Dirac electron gas, the inverse mass–radius relation of white dwarfs, and the ultra-relativistic Chandrasekhar mass limit.</p>

<img src="assets/img/figures/potd/potd_2026_11_19_sol.svg" alt="POTD Day 32 Solution — White Dwarf Mass–Radius Relation & Fermi Degeneracy" class="user-diagram" onclick="window.openImageModal(this)">

<p><strong>(a) Fermi Momentum \\(p_F\\) &amp; Non-Relativistic Degeneracy Pressure \\(P_{\\mathrm{NR}}\\) (2.5 points):</strong><br>
Integrating two spin states per phase-space cell \\((2\\pi\\hbar)^3\\) over a sphere in momentum space of radius \\(p_F\\) gives the electron number density:</p>
<p>$$ n_e = 2\\int_0^{p_F} \\frac{4\\pi p^2\\,dp}{(2\\pi\\hbar)^3} = \\frac{p_F^3}{3\\pi^2 \\hbar^3} \\implies \\mathbf{p_F = \\hbar\\left(3\\pi^2 n_e\\right)^{1/3}} $$</p>
<p>Substituting \\(v(p) = p / m_e\\) into the kinetic pressure integral:</p>
<p>$$ P_{\\mathrm{NR}} = \\frac{1}{3}\\int_0^{p_F} \\left(\\frac{p}{m_e}\\right)p\\,\\frac{p^2\\,dp}{\\pi^2 \\hbar^3} = \\frac{p_F^5}{15\\pi^2 m_e \\hbar^3} = \\frac{(3\\pi^2)^{2/3}\\hbar^2}{5 m_e}n_e^{5/3} = \\mathbf{\\frac{(3\\pi^2)^{2/3}\\hbar^2}{5 m_e (\\mu_e m_u)^{5/3}}\\rho^{5/3}} $$</p>
<p>For \\(\\mu_e = 2.00\\), \\(K_{\\mathrm{NR}} = \\frac{(3\\pi^2)^{2/3}(1.0546 \\times 10^{-34})^2}{5(9.1094 \\times 10^{-31})(2.00 \\times 1.6605 \\times 10^{-27})^{5/3}} \\approx 3.122 \\times 10^6\\ \\mathrm{Pa\\,m^5\\,kg^{-5/3}}\\).</p>

<p><strong>(b) Mass–Radius Law \\(R(M)\\) &amp; Numerical Radius of a \\(0.70\\,M_\\odot\\) White Dwarf (3.0 points):</strong><br>
Substituting \\(\\rho = \\frac{3M}{4\\pi R^3}\\) into \\(K_{\\mathrm{NR}}\\rho^{5/3} = \\frac{3}{8\\pi}\\frac{G M^2}{R^4}\\) gives \\(K_{\\mathrm{NR}}\\left(\\frac{3M}{4\\pi}\\right)^{5/3} R^{-5} = \\frac{3 G M^2}{8\\pi} R^{-4}\\). Solving for \\(R\\):</p>
<p>$$ R(M) = \\left(\\frac{9\\pi}{4}\\right)^{2/3}\\frac{\\hbar^2}{5 G m_e (\\mu_e m_u)^{5/3}} M^{-1/3} \\propto \\mathbf{M^{-1/3}\\mu_e^{-5/3}} $$</p>
<p>Evaluating for \\(M = 0.70\\,M_\\odot = 1.392 \\times 10^{30}\\text{ kg}\\):</p>
<p>$$ R = \\frac{8\\pi K_{\\mathrm{NR}}}{3 G}\\left(\\frac{3}{4\\pi}\\right)^{5/3} M^{-1/3} \\approx 7.91 \\times 10^6\\text{ m} = \\mathbf{7910\\text{ km}} \\approx \\mathbf{1.24\\,R_\\oplus} $$</p>
<p>$$ \\rho = \\frac{3M}{4\\pi R^3} = \\frac{3(1.392 \\times 10^{30}\\text{ kg})}{4\\pi(7.91 \\times 10^6\\text{ m})^3} \\approx \\mathbf{6.72 \\times 10^8\\ \\mathrm{kg\\,m^{-3}}} = 6.72 \\times 10^5\\ \\mathrm{g\\,cm^{-3}} $$</p>

<p><strong>(c) Fermi Energy \\(E_F\\), Fermi Temperature \\(T_F\\) &amp; Degeneracy Check (2.0 points):</strong><br>
With \\(n_e = \\frac{\\rho}{\\mu_e m_u} = \\frac{6.72 \\times 10^8}{2.00 \\times 1.6605 \\times 10^{-27}} \\approx 2.023 \\times 10^{35}\\ \\mathrm{m^{-3}}\\):</p>
<p>$$ p_F = \\hbar(3\\pi^2 n_e)^{1/3} \\approx 1.916 \\times 10^{-22}\\ \\mathrm{kg\\,m\\,s^{-1}} $$</p>
<p>$$ E_F = \\frac{p_F^2}{2m_e} \\approx 2.016 \\times 10^{-14}\\text{ J} \\approx \\mathbf{125.8\\text{ keV}}, \\qquad T_F = \\frac{E_F}{k_B} \\approx \\mathbf{1.46 \\times 10^9\\text{ K}} $$</p>
<p>Comparing with \\(T_c = 1.50 \\times 10^7\\text{ K}\\) gives \\(\\frac{T_F}{T_c} = \\frac{1.46 \\times 10^9}{1.50 \\times 10^7} \\approx \\mathbf{97.3 \\gg 1}\\), confirming that the electron gas is deeply degenerate.</p>

<p><strong>(d) Ultra-Relativistic Limit &amp; Chandrasekhar Mass \\(M_{\\mathrm{Ch}}\\) (2.5 points):</strong><br>
Substituting \\(\\rho = \\frac{3M}{4\\pi R^3}\\) into \\(P_{\\mathrm{UR}}\\):
$$ P_{\\mathrm{UR}} = \\frac{(3\\pi^2)^{1/3}\\hbar c}{4(\\mu_e m_u)^{4/3}}\\left(\\frac{3M}{4\\pi}\\right)^{4/3} R^{-4} = \\frac{3}{8\\pi}\\frac{G M_{\\mathrm{Ch}}^2}{R^4} $$
Both sides scale as \\(R^{-4}\\), so \\(R\\) cancels identically! Solving for \\(M_{\\mathrm{Ch}}\\):</p>
<p>$$ M_{\\mathrm{Ch}} = \\frac{3\\sqrt{\\pi}}{2}\\left(\\frac{\\hbar c}{G}\\right)^{3/2}\\frac{1}{(\\mu_e m_u)^2} \\approx 2.866 \\times 10^{30}\\text{ kg} \\approx \\mathbf{1.44\\,M_\\odot} $$</p>`
    },

    // Day 33 — 20.11.2026 (2026-W47)
    "2026-11-20": {
        type: "potd",
        date: "2026-11-20",
        startDate: "2026-11-20",
        endDate: "2026-11-20",
        isoWeek: "2026-W47",
        monthKey: "2026-11",
        uniqueId: "potd_2026_11_20",
        dayNumber: 33,
        scheduledDate: "20.11.2026",
        points: 10.0,
        title: "Solar Neutrino Flux, Matter-Enhanced Oscillations, and the Borexino Detector",
        author: "Matei",
        module: "T5 & T7 · Nuclear Astrophysics & Solar Interior",
        difficultyClass: "easy",
        difficultyText: "3.4 / 10.0",
        description: `<p>The Sun (\\(L_\\odot = 3.828 \\times 10^{26}\\text{ W}\\), mean Earth–Sun distance \\(d_0 = 1.000\\text{ AU} = 1.496 \\times 10^{11}\\text{ m}\\)) is powered primarily by the proton–proton (\\(pp\\)) fusion chain, whose net reaction is:</p>
<p>$$ 4\\,{}^1\\mathrm{H} + 2\\,e^- \\longrightarrow {}^4\\mathrm{He} + 2\\,\\nu_e + 26.73\\text{ MeV} $$</p>
<p>Of the \\(Q_{\\mathrm{tot}} = 26.73\\text{ MeV}\\) released per \\({}^4\\mathrm{He}\\) nucleus formed, the two electron neutrinos carry away an average combined energy of \\(\\langle E_{2\\nu} \\rangle = 0.53\\text{ MeV}\\) directly into space, while the remaining \\(Q_{\\mathrm{th}} = 26.20\\text{ MeV}\\) is thermalized as photon luminosity \\(L_\\odot\\). Use \\(1\\text{ MeV} = 1.6022 \\times 10^{-13}\\text{ J}\\), \\(m_u = 1.6605 \\times 10^{-27}\\text{ kg}\\), and \\(N_A = 6.0221 \\times 10^{23}\\ \\mathrm{mol^{-1}}\\).</p>
<ol type="a" style="padding-left: 20px; line-height: 1.8;">
    <li>Calculate the number of \\({}^4\\mathrm{He}\\) nuclei synthesized per second in the solar core, the total solar neutrino luminosity \\(L_\\nu\\) (in Watts and units of \\(L_\\odot\\)), and the total solar neutrino flux \\(\\Phi_\\nu\\) at \\(d_0 = 1.000\\text{ AU}\\) (in \\(\\mathrm{cm^{-2}\\,s^{-1}}\\)). <em>(2.5 points)</em></li>
    <li>Given a neutrino–electron elastic scattering cross-section of \\(\\sigma_\\nu = 1.15 \\times 10^{-45}\\ \\mathrm{cm^2}\\), calculate the neutrino mean free path \\(\\ell_\\nu = \\frac{1}{n_e \\sigma_\\nu}\\) (in light-years) at the center of the Sun (\\(\\rho_c = 1.50 \\times 10^5\\ \\mathrm{kg\\,m^{-3}}\\), electron mean molecular weight \\(\\mu_e = 1.43\\)). Compare the neutrino escape time \\(R_\\odot / c\\) with the random-walk diffusion time \\(t_{\\mathrm{diff}} = \\frac{R_\\odot^2}{\\ell_{\\mathrm{ph}} c}\\) (in years) of a photon whose mean free path is \\(\\ell_{\\mathrm{ph}} = 0.50\\text{ mm}\\). <em>(2.5 points)</em></li>
    <li>An underground liquid-scintillator detector contains a fiducial target mass \\(M_{\\mathrm{det}} = 300\\text{ metric tons}\\) (\\(3.00 \\times 10^5\\text{ kg}\\)) of ultrapure pseudocumene (\\(\\mathrm{C_9 H_{12}}\\), molar mass \\(M_{\\mathrm{mol}} = 120.19\\ \\mathrm{g\\,mol^{-1}}\\), \\(66\\) electrons per molecule). Accounting for neutrino flavor oscillations with an effective \\(\\nu_e\\) survival probability \\(P_{ee} = 0.550\\) and neglecting \\(\\nu_{\\mu,\\tau}\\) scattering, calculate the expected number of neutrino scattering events per day in the detector. <em>(3.0 points)</em></li>
    <li>Because Earth's orbit has eccentricity \\(e = 0.0167\\), the observed solar neutrino rate varies annually between perihelion and aphelion. Calculate the ratio \\(\\Phi_{\\nu,\\max} / \\Phi_{\\nu,\\min}\\) and the peak-to-trough percentage variation \\(\\frac{\\Phi_{\\nu,\\max} - \\Phi_{\\nu,\\min}}{\\Phi_\\nu(d_0)} \\times 100\\%\\). <em>(2.0 points)</em></li>
</ol>`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 16px;">Concept: Solar nuclear energetics, neutrino vs. photon transport timescales, underground scintillation event rates, and seasonal orbital eccentricity modulation.</p>

<img src="assets/img/figures/potd/potd_2026_11_20_sol.svg" alt="POTD Day 33 Solution — Solar Core Escape Timescales & Seasonal Neutrino Modulation" class="user-diagram" onclick="window.openImageModal(this)">

<p><strong>(a) Helium Production Rate, Neutrino Luminosity &amp; Solar Neutrino Flux (2.5 points):</strong><br>
Each \\({}^4\\mathrm{He}\\) synthesis deposits \\(Q_{\\mathrm{th}} = 26.20\\text{ MeV} = 4.1977 \\times 10^{-12}\\text{ J}\\) of thermal photon energy:</p>
<p>$$ \\dot{N}_{\\mathrm{He}} = \\frac{L_\\odot}{Q_{\\mathrm{th}}} = \\frac{3.828 \\times 10^{26}\\text{ W}}{4.1977 \\times 10^{-12}\\text{ J}} \\approx \\mathbf{9.119 \\times 10^{37}\\ \\mathrm{nuclei\\,s^{-1}}} $$</p>
<p>Since \\(2\\) neutrinos are emitted per \\({}^4\\mathrm{He}\\) nucleus (\\(\\dot{N}_\\nu = 2\\dot{N}_{\\mathrm{He}} = 1.824 \\times 10^{38}\\ \\mathrm{s^{-1}}\\)):</p>
<p>$$ L_\\nu = \\dot{N}_{\\mathrm{He}} \\langle E_{2\\nu} \\rangle = L_\\odot \\left(\\frac{0.53\\text{ MeV}}{26.20\\text{ MeV}}\\right) \\approx \\mathbf{7.74 \\times 10^{24}\\text{ W}} \\approx \\mathbf{0.0202\\,L_\\odot} $$</p>
<p>At \\(d_0 = 1.000\\text{ AU} = 1.496 \\times 10^{13}\\text{ cm}\\), the total neutrino flux is:</p>
<p>$$ \\Phi_\\nu = \\frac{\\dot{N}_\\nu}{4\\pi d_0^2} = \\frac{1.824 \\times 10^{38}\\ \\mathrm{s^{-1}}}{4\\pi(1.496 \\times 10^{13}\\text{ cm})^2} \\approx \\mathbf{6.48 \\times 10^{10}\\ \\mathrm{cm^{-2}\\,s^{-1}}} $$</p>

<p><strong>(b) Neutrino Mean Free Path vs. Photon Random-Walk Diffusion Time (2.5 points):</strong><br>
At the solar center, the electron number density is \\(n_e = \\frac{\\rho_c}{\\mu_e m_u} = \\frac{150\\ \\mathrm{g\\,cm^{-3}}}{1.43 \\times 1.6605 \\times 10^{-24}\\text{ g}} \\approx 6.317 \\times 10^{25}\\ \\mathrm{cm^{-3}}\\):</p>
<p>$$ \\ell_\\nu = \\frac{1}{n_e \\sigma_\\nu} = \\frac{1}{(6.317 \\times 10^{25}\\ \\mathrm{cm^{-3}})(1.15 \\times 10^{-45}\\ \\mathrm{cm^2})} \\approx 1.377 \\times 10^{19}\\text{ cm} \\approx \\mathbf{14.55\\text{ light-years}} $$</p>
<p>Neutrinos stream freely out of the Sun in \\(t_\\nu = R_\\odot / c = \\frac{6.957 \\times 10^8\\text{ m}}{2.998 \\times 10^8\\ \\mathrm{m\\,s^{-1}}} \\approx \\mathbf{2.32\\text{ s}}\\), whereas photons with \\(\\ell_{\\mathrm{ph}} = 5.0 \\times 10^{-4}\\text{ m}\\) require:</p>
<p>$$ t_{\\mathrm{diff}} = \\frac{R_\\odot^2}{\\ell_{\\mathrm{ph}} c} = \\frac{(6.957 \\times 10^8\\text{ m})^2}{(5.0 \\times 10^{-4}\\text{ m})(2.998 \\times 10^8\\ \\mathrm{m\\,s^{-1}})} \\approx 3.229 \\times 10^{12}\\text{ s} \\approx \\mathbf{1.02 \\times 10^5\\text{ years}} $$</p>

<p><strong>(c) Daily Event Rate in the \\(300\\text{-ton}\\) Scintillator Detector (3.0 points):</strong><br>
The total number of target electrons in \\(M_{\\mathrm{det}} = 3.00 \\times 10^8\\text{ g}\\) of \\(\\mathrm{C_9 H_{12}}\\) is:</p>
<p>$$ N_{e,\\mathrm{det}} = 66 \\times \\frac{M_{\\mathrm{det}}}{M_{\\mathrm{mol}}} N_A = 66 \\times \\frac{3.00 \\times 10^8\\text{ g}}{120.19\\ \\mathrm{g\\,mol^{-1}}} \\times 6.0221 \\times 10^{23}\\ \\mathrm{mol^{-1}} \\approx 9.921 \\times 10^{31}\\text{ electrons} $$</p>
<p>Over \\(\\Delta t = 1\\text{ day} = 86,400\\text{ s}\\), the number of detected \\(\\nu_e\\) interactions is:</p>
<p>$$ \\mathcal{N}_{\\mathrm{day}} = N_{e,\\mathrm{det}} \\left(P_{ee} \\Phi_\\nu\\right) \\sigma_\\nu \\Delta t = (9.921 \\times 10^{31})(0.550 \\times 6.484 \\times 10^{10})(1.15 \\times 10^{-45})(86,400) \\approx \\mathbf{351\\text{ events/day}} $$</p>

<p><strong>(d) Annual Eccentricity Modulation (2.0 points):</strong><br>
Since \\(\\Phi_\\nu(r) \\propto r^{-2}\\) with \\(r_{\\min} = d_0(1 - e)\\) and \\(r_{\\max} = d_0(1 + e)\\):</p>
<p>$$ \\frac{\\Phi_{\\nu,\\max}}{\\Phi_{\\nu,\\min}} = \\left(\\frac{1 + e}{1 - e}\\right)^2 = \\left(\\frac{1.0167}{0.9833}\\right)^2 \\approx \\mathbf{1.0691} $$</p>
<p>$$ \\frac{\\Phi_{\\nu,\\max} - \\Phi_{\\nu,\\min}}{\\Phi_\\nu(d_0)} \\times 100\\% = \\left[\\frac{1}{(1 - e)^2} - \\frac{1}{(1 + e)^2}\\right]\\times 100\\% \\simeq 4e \\times 100\\% \\approx \\mathbf{6.68\\%} $$</p>`
    },

    // Day 34 — 21.11.2026 (2026-W47)
    "2026-11-21": {
        type: "potd",
        date: "2026-11-21",
        startDate: "2026-11-21",
        endDate: "2026-11-21",
        isoWeek: "2026-W47",
        monthKey: "2026-11",
        uniqueId: "potd_2026_11_21",
        dayNumber: 34,
        scheduledDate: "21.11.2026",
        points: 10.0,
        title: "Tidal Disruption of a Solar-Type Star by a Supermassive Black Hole",
        author: "Matei",
        module: "T8 & T11 · Black Hole Tidal Dynamics & Transients",
        difficultyClass: "medium",
        difficultyText: "4.4 / 10.0",
        description: `<p>A solar-type main-sequence star of mass \\(M_\\star = 1.00\\,M_\\odot\\) and radius \\(R_\\star = 1.00\\,R_\\odot\\) approaches a supermassive black hole of mass \\(M_{\\mathrm{BH}} = 1.00 \\times 10^6\\,M_\\odot\\) on a parabolic trajectory (specific center-of-mass orbital energy \\(\\epsilon_{\\mathrm{cm}} = 0\\)) with pericenter distance equal to the tidal disruption radius:</p>
<p>$$ r_t = R_\\star\\left(\\frac{M_{\\mathrm{BH}}}{M_\\star}\\right)^{1/3} $$</p>
<p>At pericenter \\(r = r_t\\), the star is torn apart instantaneously ("impulse approximation"), freezing in the spread of gravitational potential energy across the stellar diameter \\(r \\in [r_t - R_\\star, r_t + R_\\star]\\). Use \\(G = 6.674 \\times 10^{-11}\\ \\mathrm{m^3\\,kg^{-1}\\,s^{-2}}\\), \\(c = 2.998 \\times 10^8\\ \\mathrm{m\\,s^{-1}}\\), \\(M_\\odot = 1.989 \\times 10^{30}\\text{ kg}\\), and \\(R_\\odot = 6.957 \\times 10^8\\text{ m}\\).</p>
<img src="assets/img/figures/potd/potd_2026_11_21_desc.svg" alt="POTD Day 34 — Parabolic Tidal Disruption Encounter at Pericenter r_t" class="user-diagram" onclick="window.openImageModal(this)">
<ol type="a" style="padding-left: 20px; line-height: 1.8;">
    <li>Calculate the tidal disruption radius \\(r_t\\) in solar radii and in units of the black hole's Schwarzschild radius \\(R_S = \\frac{2 G M_{\\mathrm{BH}}}{c^2}\\). By setting \\(r_t = R_S\\), determine the critical Hills mass \\(M_{\\mathrm{Hills}}\\) (in \\(M_\\odot\\)) above which a solar-type star is swallowed whole across the event horizon without producing an external tidal flare. <em>(2.5 points)</em></li>
    <li>By expanding the black hole's gravitational potential \\(\\Phi(r_t \\pm R_\\star) = -\\frac{G M_{\\mathrm{BH}}}{r_t \\pm R_\\star}\\) to first order in \\(R_\\star / r_t \\ll 1\\), show that the tidally stripped stellar debris acquires a specific orbital energy spread \\(-\\Delta\\epsilon \\le \\epsilon \\le +\\Delta\\epsilon\\) with \\(\\Delta\\epsilon = \\frac{G M_{\\mathrm{BH}} R_\\star}{r_t^2} = \\frac{G M_\\star}{R_\\star}\\left(\\frac{M_{\\mathrm{BH}}}{M_\\star}\\right)^{1/3}\\). Calculate \\(\\Delta\\epsilon\\) (in \\(\\mathrm{J\\,kg^{-1}}\\)) and the terminal escape velocity \\(v_\\infty = \\sqrt{2\\Delta\\epsilon}\\) (in \\(\\mathrm{km\\,s^{-1}}\\)) of the fastest unbound debris. <em>(2.5 points)</em></li>
    <li>For the most tightly bound debris stream (with specific energy \\(\\epsilon_{\\min} = -\\Delta\\epsilon\\) and pericenter \\(r_p \\simeq r_t\\)), calculate its orbital semimajor axis \\(a_{\\min}\\) (in \\(\\text{AU}\\)), eccentricity \\(e_{\\min}\\), and minimum fallback time \\(t_{\\min}\\) (one full orbital period back to pericenter, in days). <em>(2.5 points)</em></li>
    <li>Assuming the bound half of the star (\\(M_{\\mathrm{bound}} = \\frac{1}{2}M_\\star\\)) has a uniform distribution of mass per unit specific energy \\(\\frac{dM}{d|\\epsilon|} = \\frac{M_\\star}{2\\Delta\\epsilon}\\), use Kepler's Third Law \\(|\\epsilon| = \\frac{1}{2}\\left(2\\pi G M_{\\mathrm{BH}}\\right)^{2/3} t^{-2/3}\\) to prove that the mass fallback rate obeys \\(\\dot{M}_{\\mathrm{fb}}(t) = \\frac{M_\\star}{3 t_{\\min}}\\left(\\frac{t}{t_{\\min}}\\right)^{-5/3}\\) for \\(t \\ge t_{\\min}\\), and calculate the peak fallback rate \\(\\dot{M}_{\\mathrm{peak}} = \\dot{M}_{\\mathrm{fb}}(t_{\\min})\\) in \\(M_\\odot\\,\\mathrm{yr^{-1}}\\). <em>(2.5 points)</em></li>
</ol>`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 16px;">Concept: Tidal disruption radius vs. event horizon (Hills limit), frozen-in tidal energy spread, and Rees's \\(t^{-5/3}\\) fallback accretion law.</p>

<img src="assets/img/figures/potd/potd_2026_11_21_sol.svg" alt="POTD Day 34 Solution — Hills Mass Horizon Limit & Rees t^(-5/3) Fallback Curve" class="user-diagram" onclick="window.openImageModal(this)">

<p><strong>(a) Tidal Disruption Radius \\(r_t\\) &amp; The Hills Mass Limit \\(M_{\\mathrm{Hills}}\\) (2.5 points):</strong><br>
For \\(M_{\\mathrm{BH}} / M_\\star = 10^6\\), the tidal disruption radius is:</p>
<p>$$ r_t = R_\\odot \\left(10^6\\right)^{1/3} = \\mathbf{100\\,R_\\odot} \\approx \\mathbf{6.957 \\times 10^{10}\\text{ m}} \\ (0.465\\text{ AU}) $$</p>
<p>The Schwarzschild radius of the \\(10^6\\,M_\\odot\\) black hole is \\(R_S = \\frac{2 G M_{\\mathrm{BH}}}{c^2} \\approx 2.953 \\times 10^9\\text{ m} \\approx 4.245\\,R_\\odot\\), so:</p>
<p>$$ \\frac{r_t}{R_S} = \\frac{6.957 \\times 10^{10}\\text{ m}}{2.953 \\times 10^9\\text{ m}} \\approx \\mathbf{23.56} $$</p>
<p>Setting \\(r_t = R_S\\) gives \\(R_\\star \\left(\\frac{M_{\\mathrm{Hills}}}{M_\\star}\\right)^{1/3} = \\frac{2 G M_{\\mathrm{Hills}}}{c^2}\\). Solving for \\(M_{\\mathrm{Hills}}\\):</p>
<p>$$ M_{\\mathrm{Hills}} = \\left(\\frac{c^2 R_\\star}{2 G M_\\star^{1/3}}\\right)^{3/2} = M_{\\mathrm{BH}}\\left(\\frac{r_t}{R_S}\\right)^{3/2} = 10^6\\,M_\\odot \\times (23.56)^{1.5} \\approx \\mathbf{1.14 \\times 10^8\\,M_\\odot} $$</p>

<p><strong>(b) Specific Energy Spread \\(\\Delta\\epsilon\\) &amp; Unbound Escape Velocity \\(v_\\infty\\) (2.5 points):</strong><br>
Since the star's center of mass has \\(\\epsilon_{\\mathrm{cm}} = \\frac{1}{2}v_p^2 - \\frac{G M_{\\mathrm{BH}}}{r_t} = 0\\), fluid elements at \\(r = r_t \\mp R_\\star\\) moving at \\(v_p\\) have specific energy:</p>
<p>$$ \\epsilon = \\frac{1}{2}v_p^2 - \\frac{G M_{\\mathrm{BH}}}{r_t \\mp R_\\star} \\simeq \\mp \\frac{G M_{\\mathrm{BH}} R_\\star}{r_t^2} = \\mp \\frac{G M_\\star}{R_\\star}\\left(\\frac{M_{\\mathrm{BH}}}{M_\\star}\\right)^{1/3} $$</p>
<p>Evaluating numerically with \\(\\frac{G M_\\odot}{R_\\odot} = 1.9076 \\times 10^{11}\\ \\mathrm{J\\,kg^{-1}}\\) and \\((M_{\\mathrm{BH}}/M_\\star)^{1/3} = 100\\):</p>
<p>$$ \\Delta\\epsilon = 100 \\times 1.9076 \\times 10^{11}\\ \\mathrm{J\\,kg^{-1}} = \\mathbf{1.908 \\times 10^{13}\\ \\mathrm{J\\,kg^{-1}}} $$</p>
<p>$$ v_\\infty = \\sqrt{2\\Delta\\epsilon} = \\sqrt{2(1.908 \\times 10^{13})}\\ \\mathrm{m\\,s^{-1}} \\approx \\mathbf{6177\\ \\mathrm{km\\,s^{-1}}} $$</p>

<p><strong>(c) Semimajor Axis \\(a_{\\min}\\), Eccentricity \\(e_{\\min}\\) &amp; Minimum Fallback Time \\(t_{\\min}\\) (2.5 points):</strong><br>
For the most tightly bound debris stream (\\(\\epsilon_{\\min} = -\\Delta\\epsilon = -\\frac{G M_{\\mathrm{BH}}}{2 a_{\\min}}\\)):</p>
<p>$$ a_{\\min} = \\frac{G M_{\\mathrm{BH}}}{2\\Delta\\epsilon} = \\frac{r_t^2}{2 R_\\star} = \\frac{1}{2}R_\\star\\left(\\frac{M_{\\mathrm{BH}}}{M_\\star}\\right)^{2/3} = 5000\\,R_\\odot \\approx \\mathbf{23.25\\text{ AU}} \\ (3.479 \\times 10^{12}\\text{ m}) $$</p>
<p>$$ e_{\\min} = 1 - \\frac{r_t}{a_{\\min}} = 1 - 2\\left(\\frac{M_\\star}{M_{\\mathrm{BH}}}\\right)^{1/3} = 1 - 0.0200 = \\mathbf{0.9800} $$</p>
<p>By Kepler's Third Law around the \\(10^6\\,M_\\odot\\) black hole:</p>
<p>$$ t_{\\min} = 2\\pi\\sqrt{\\frac{a_{\\min}^3}{G M_{\\mathrm{BH}}}} = \\frac{\\pi}{\\sqrt{2}}\\left(\\frac{M_{\\mathrm{BH}}}{M_\\star}\\right)^{1/2}\\sqrt{\\frac{R_\\star^3}{G M_\\star}} \\approx 3.543 \\times 10^6\\text{ s} \\approx \\mathbf{41.0\\text{ days}} $$</p>

<p><strong>(d) Derivation of the \\(t^{-5/3}\\) Fallback Law &amp; Peak Accretion Rate (2.5 points):</strong><br>
Differentiating \\(|\\epsilon|(t) = \\Delta\\epsilon\\left(\\frac{t}{t_{\\min}}\\right)^{-2/3}\\) with respect to \\(t\\) gives \\(\\left|\\frac{d|\\epsilon|}{dt}\\right| = \\frac{2\\Delta\\epsilon}{3 t_{\\min}}\\left(\\frac{t}{t_{\\min}}\\right)^{-5/3}\\). By the chain rule:</p>
<p>$$ \\dot{M}_{\\mathrm{fb}}(t) = \\frac{dM}{d|\\epsilon|}\\left|\\frac{d|\\epsilon|}{dt}\\right| = \\left(\\frac{M_\\star}{2\\Delta\\epsilon}\\right)\\left[\\frac{2\\Delta\\epsilon}{3 t_{\\min}}\\left(\\frac{t}{t_{\\min}}\\right)^{-5/3}\\right] = \\mathbf{\\frac{M_\\star}{3 t_{\\min}}\\left(\\frac{t}{t_{\\min}}\\right)^{-5/3}} $$</p>
<p>At \\(t = t_{\\min} = 41.00\\text{ days} = 0.11226\\text{ yr}\\), the peak fallback rate is:</p>
<p>$$ \\dot{M}_{\\mathrm{peak}} = \\frac{M_\\star}{3 t_{\\min}} = \\frac{1.00\\,M_\\odot}{3(0.11226\\text{ yr})} \\approx \\mathbf{2.97\\,M_\\odot\\,\\mathrm{yr^{-1}}} $$</p>`
    },

    // Day 35 — 22.11.2026 (2026-W47)
    "2026-11-22": {
        type: "potd",
        date: "2026-11-22",
        startDate: "2026-11-22",
        endDate: "2026-11-22",
        isoWeek: "2026-W47",
        monthKey: "2026-11",
        uniqueId: "potd_2026_11_22",
        dayNumber: 35,
        scheduledDate: "22.11.2026",
        points: 10.0,
        title: "Acoustic Horizons and Transonic Parker Wind of the Solar Corona",
        author: "Matei",
        module: "T5 · Solar Physics & Magnetohydrodynamic Winds",
        difficultyClass: "medium",
        difficultyText: "4.6 / 10.0",
        description: `<p>Eugene Parker (1958) demonstrated that an extended, hot solar corona cannot remain in static pressure balance with the interstellar medium and must instead expand into a transonic stellar wind. Model the solar corona as a steady, spherically symmetric, isothermal, fully ionized pure hydrogen outflow at temperature \\(T_0 = 1.50 \\times 10^6\\text{ K}\\) (mean molecular weight \\(\\mu = 0.50\\)) around the Sun (\\(M_\\odot = 1.989 \\times 10^{30}\\text{ kg}\\), \\(R_\\odot = 6.957 \\times 10^8\\text{ m}\\)). Use \\(k_B = 1.3806 \\times 10^{-23}\\ \\mathrm{J\\,K^{-1}}\\), \\(m_H = 1.6736 \\times 10^{-27}\\text{ kg}\\), \\(G = 6.674 \\times 10^{-11}\\ \\mathrm{m^3\\,kg^{-1}\\,s^{-2}}\\), and \\(1\\text{ AU} = 1.496 \\times 10^{11}\\text{ m} = 215.0\\,R_\\odot\\).</p>
<ol type="a" style="padding-left: 20px; line-height: 1.8;">
    <li>Calculate the isothermal sound speed \\(c_s = \\sqrt{\\frac{k_B T_0}{\\mu m_H}}\\) in \\(\\mathrm{km\\,s^{-1}}\\). By combining steady-state spherical mass continuity \\(\\dot{M}_w = 4\\pi r^2 \\rho(r)v(r) = \\text{const.}\\) with the radial Euler momentum equation \\(v\\frac{dv}{dr} = -\\frac{1}{\\rho}\\frac{dP}{dr} - \\frac{G M_\\odot}{r^2}\\) (where \\(P = \\rho c_s^2\\)), derive Parker's wind equation:
    $$ \\left(v^2 - c_s^2\\right)\\frac{1}{v}\\frac{dv}{dr} = \\frac{2 c_s^2}{r} - \\frac{G M_\\odot}{r^2} $$ <em>(2.5 points)</em></li>
    <li>Explain why a smooth transonic acceleration from subsonic (\\(v < c_s\\)) at the coronal base to supersonic (\\(v > c_s\\)) at large radii requires the flow to pass through a critical sonic point \\((r_c, c_s)\\), and calculate the sonic radius \\(r_c\\) in solar radii \\(R_\\odot\\). <em>(2.0 points)</em></li>
    <li>Integrate Parker's differential equation with the boundary condition \\(v(r_c) = c_s\\) to show that the Mach number \\(\\mathcal{M}(r) \\equiv v(r) / c_s\\) satisfies:
    $$ \\mathcal{M}^2 - \\ln\\!\\left(\\mathcal{M}^2\\right) = 4\\ln\\!\\left(\\frac{r}{r_c}\\right) + 4\\frac{r_c}{r} - 3 $$
    Hence determine the radial outflow velocity \\(v_0\\) at the coronal base (\\(r = R_\\odot\\)) and the supersonic solar wind velocity \\(v_\\oplus\\) at Earth's orbit (\\(r = 1.00\\text{ AU} = 215.0\\,R_\\odot\\)). <em>(3.0 points)</em></li>
    <li>Spacecraft at \\(r = 1.00\\text{ AU}\\) measure a solar wind proton number density of \\(n_p = 6.00\\ \\mathrm{cm^{-3}}\\). Calculate the Sun's mass-loss rate \\(\\dot{M}_w\\) (in \\(\\mathrm{kg\\,s^{-1}}\\) and \\(M_\\odot\\,\\mathrm{yr^{-1}}\\)), and estimate the heliospheric termination-shock distance \\(R_{\\mathrm{TS}}\\) (in \\(\\text{AU}\\), assuming \\(v \\simeq v_\\oplus\\) at large \\(r\\)) where the wind ram pressure \\(P_{\\mathrm{ram}}(r) = \\rho(r)v^2\\) balances the local interstellar medium pressure \\(P_{\\mathrm{ISM}} = 1.20 \\times 10^{-13}\\text{ Pa}\\). <em>(2.5 points)</em></li>
</ol>`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 16px;">Concept: Hydrodynamic Parker wind equations, transonic critical point regularity, transcendental Mach profile, and heliospheric ram-pressure confinement.</p>

<img src="assets/img/figures/potd/potd_2026_11_22_sol.svg" alt="POTD Day 35 Solution — Exact Transonic Parker Wind Mach-Number Topology" class="user-diagram" onclick="window.openImageModal(this)">

<p><strong>(a) Isothermal Sound Speed \\(c_s\\) &amp; Derivation of Parker's Equation (2.5 points):</strong><br>
For \\(T_0 = 1.50 \\times 10^6\\text{ K}\\) and \\(\\mu = 0.50\\):</p>
<p>$$ c_s = \\sqrt{\\frac{k_B T_0}{\\mu m_H}} = \\sqrt{\\frac{(1.3806 \\times 10^{-23})(1.50 \\times 10^6)}{0.50(1.6736 \\times 10^{-27})}} \\approx \\mathbf{157.3\\ \\mathrm{km\\,s^{-1}}} $$</p>
<p>Taking the logarithmic derivative of \\(4\\pi r^2 \\rho v = \\text{const.}\\) gives \\(\\frac{1}{\\rho}\\frac{d\\rho}{dr} = -\\frac{2}{r} - \\frac{1}{v}\\frac{dv}{dr}\\). Substituting \\(\\frac{1}{\\rho}\\frac{dP}{dr} = \\frac{c_s^2}{\\rho}\\frac{d\\rho}{dr} = -\\frac{2 c_s^2}{r} - \\frac{c_s^2}{v}\\frac{dv}{dr}\\) into Euler's momentum equation yields:</p>
<p>$$ v\\frac{dv}{dr} = \\frac{2 c_s^2}{r} + \\frac{c_s^2}{v}\\frac{dv}{dr} - \\frac{G M_\\odot}{r^2} \\implies \\mathbf{\\left(v^2 - c_s^2\\right)\\frac{1}{v}\\frac{dv}{dr} = \\frac{2 c_s^2}{r} - \\frac{G M_\\odot}{r^2}} $$</p>

<p><strong>(b) Sonic Critical Radius \\(r_c\\) (2.0 points):</strong><br>
At the sonic transition where \\(v = c_s\\), the left-hand side of Parker's equation vanishes. For the velocity gradient \\(\\frac{dv}{dr}\\) to remain finite and continuous (avoiding an unphysical infinite acceleration), the right-hand side must vanish at the exact same radius \\(r = r_c\\):</p>
<p>$$ \\frac{2 c_s^2}{r_c} - \\frac{G M_\\odot}{r_c^2} = 0 \\implies r_c = \\frac{G M_\\odot}{2 c_s^2} = \\frac{(6.674 \\times 10^{-11})(1.989 \\times 10^{30})}{2(1.573 \\times 10^5)^2} \\approx 2.681 \\times 10^9\\text{ m} \\approx \\mathbf{3.85\\,R_\\odot} $$</p>

<p><strong>(c) Integration of the Transcendental Profile, \\(v_0\\) at \\(R_\\odot\\) &amp; \\(v_\\oplus\\) at \\(1\\text{ AU}\\) (3.0 points):</strong><br>
Rewriting Parker's equation in terms of \\(\\mathcal{M} = v / c_s\\) and \\(r_c = G M_\\odot / (2 c_s^2)\\):</p>
<p>$$ \\left(2\\mathcal{M} - \\frac{2}{\\mathcal{M}}\\right)d\\mathcal{M} = \\left(\\frac{4}{r} - \\frac{4 r_c}{r^2}\\right)dr $$</p>
<p>Integrating from \\((r_c, 1)\\) to \\((r, \\mathcal{M})\\) immediately gives \\(\\mathcal{M}^2 - 1 - \\ln(\\mathcal{M}^2) = 4\\ln(r/r_c) + 4(r_c/r) - 4\\), or:</p>
<p>$$ \\mathcal{M}^2 - \\ln\\!\\left(\\mathcal{M}^2\\right) = 4\\ln\\!\\left(\\frac{r}{r_c}\\right) + 4\\frac{r_c}{r} - 3 $$</p>
<ul>
    <li><strong>At the coronal base (\\(r = R_\\odot,\\ r/r_c = 0.2595\\)):</strong> The right-hand side is \\(4\\ln(0.2595) + 4(3.854) - 3 = 7.019\\). Since \\(\\mathcal{M}_0 \\ll 1\\), \\(-2\\ln\\mathcal{M}_0 \\simeq 7.019 \\implies \\mathcal{M}_0 \\approx e^{-3.509} \\approx 0.0299\\), giving:
    $$ v_0 = 0.0299\\,c_s \\approx \\mathbf{4.70\\ \\mathrm{km\\,s^{-1}}} $$</li>
    <li><strong>At Earth's orbit (\\(r = 1.00\\text{ AU} = 215.0\\,R_\\odot,\\ r/r_c = 55.79\\)):</strong> The right-hand side is \\(4\\ln(55.79) + 4(0.01792) - 3 = 13.158\\). Solving \\(\\mathcal{M}_\\oplus^2 - 2\\ln\\mathcal{M}_\\oplus = 13.158\\) numerically yields \\(\\mathcal{M}_\\oplus \\approx 3.991\\), so:
    $$ v_\\oplus = 3.991\\,c_s \\approx \\mathbf{628\\ \\mathrm{km\\,s^{-1}}} $$</li>
</ul>

<p><strong>(d) Solar Mass-Loss Rate \\(\\dot{M}_w\\) &amp; Termination-Shock Distance \\(R_{\\mathrm{TS}}\\) (2.5 points):</strong><br>
At \\(1.00\\text{ AU}\\), \\(\\rho_\\oplus = n_p m_H = (6.00 \\times 10^6\\ \\mathrm{m^{-3}})(1.6736 \\times 10^{-27}\\text{ kg}) = 1.004 \\times 10^{-20}\\ \\mathrm{kg\\,m^{-3}}\\):</p>
<p>$$ \\dot{M}_w = 4\\pi (1.496 \\times 10^{11}\\text{ m})^2 (1.004 \\times 10^{-20}\\ \\mathrm{kg\\,m^{-3}})(6.278 \\times 10^5\\ \\mathrm{m\\,s^{-1}}) \\approx \\mathbf{1.77 \\times 10^9\\ \\mathrm{kg\\,s^{-1}}} \\approx \\mathbf{2.82 \\times 10^{-14}\\,M_\\odot\\,\\mathrm{yr^{-1}}} $$</p>
<p>The wind ram pressure at \\(1\\text{ AU}\\) is \\(P_{\\mathrm{ram}}(1\\text{ AU}) = \\rho_\\oplus v_\\oplus^2 \\approx 3.96 \\times 10^{-9}\\text{ Pa}\\). Since \\(P_{\\mathrm{ram}}(r) \\propto r^{-2}\\) at large \\(r\\):</p>
<p>$$ R_{\\mathrm{TS}} = 1.00\\text{ AU}\\times\\sqrt{\\frac{P_{\\mathrm{ram}}(1\\text{ AU})}{P_{\\mathrm{ISM}}}} = \\sqrt{\\frac{3.96 \\times 10^{-9}\\text{ Pa}}{1.20 \\times 10^{-13}\\text{ Pa}}}\\text{ AU} \\approx \\mathbf{182\\text{ AU}} $$</p>`
    },

    // Day 36 — 23.11.2026 (2026-W48)
    "2026-11-23": {
        type: "potd",
        date: "2026-11-23",
        startDate: "2026-11-23",
        endDate: "2026-11-23",
        isoWeek: "2026-W48",
        monthKey: "2026-11",
        uniqueId: "potd_2026_11_23",
        dayNumber: 36,
        scheduledDate: "23.11.2026",
        points: 10.0,
        title: "Oort's Differential Rotation and the Local Milky Way Mass Profile",
        author: "Matei",
        module: "T10 · Galactic Structure & Differential Rotation",
        difficultyClass: "easy",
        difficultyText: "3.2 / 10.0",
        description: `<p>Radio and astrometric surveys map the differential rotation of the Milky Way disk around the Galactic center. At the solar Galactocentric distance $R_0 = 8.20\\text{ kpc}$, the locally measured Oort constants are:</p>
<p>$$ A = 15.3\\ \\mathrm{km\\,s^{-1}\\,kpc^{-1}}, \\qquad B = -11.9\\ \\mathrm{km\\,s^{-1}\\,kpc^{-1}} $$</p>
<p>Assume circular, coplanar Galactic orbits and spherical symmetry when estimating enclosed gravitational mass. Use $G = 6.674 \\times 10^{-11}\\ \\mathrm{m^3\\,kg^{-1}\\,s^{-2}}$, $M_\\odot = 1.989 \\times 10^{30}\\text{ kg}$, $c = 2.998 \\times 10^8\\ \\mathrm{m\\,s^{-1}}$, $1\\text{ kpc} = 3.086 \\times 10^{19}\\text{ m}$, $1\\text{ yr} = 3.15576 \\times 10^7\\text{ s}$, and the proper-motion conversion $v_t\\,[\\mathrm{km\\,s^{-1}}] = 4.7405\\,\\mu_l\\,[\\mathrm{mas\\,yr^{-1}}]\\,d\\,[\\mathrm{kpc}]$.</p>
<img src="assets/img/figures/potd/potd_2026_11_23_desc.svg" alt="POTD Day 36 — Milky Way Disk Geometry &amp; Tangent-Point Line of Sight" class="user-diagram" onclick="window.openImageModal(this)">
<ol type="a" style="padding-left: 20px; line-height: 1.8;">
    <li>Calculate the local circular orbital speed $V_0 = R_0(A - B)$ in $\\mathrm{km\\,s^{-1}}$, the Sun's Galactocentric orbital period $P_0$ in $\\text{Myr}$, and the local rotation-curve gradient $\\left.\\frac{dV}{dR}\\right|_{R_0} = -(A + B)$ in $\\mathrm{km\\,s^{-1}\\,kpc^{-1}}$. <em>(2.5 points)</em></li>
    <li>A giant molecular cloud in the Galactic plane lies at Galactic longitude $l = 35.0^\\circ$ and heliocentric distance $d = 2.00\\text{ kpc}$. Using the small-distance Oort approximations $v_r \\simeq A d \\sin(2l)$ and $v_t \\simeq d\\left(A\\cos(2l) + B\\right)$, compute its radial velocity $v_r$ (in $\\mathrm{km\\,s^{-1}}$), transverse velocity $v_t$ (in $\\mathrm{km\\,s^{-1}}$), and Galactic proper motion $\\mu_l$ (in $\\mathrm{mas\\,yr^{-1}}$). <em>(2.5 points)</em></li>
    <li>Along the line of sight $l = 30.0^\\circ$ ($0^\\circ < l < 90^\\circ$), neutral hydrogen $21\\text{-cm}$ emission (rest wavelength $\\lambda_0 = 21.1061\\text{ cm}$) is detected up to a maximum LSR-corrected redshifted wavelength $\\lambda_{\\max} = 21.1134\\text{ cm}$. Determine the tangent-point Galactocentric radius $R_{\\min} = R_0 \\sin l$ (in $\\text{kpc}$), the maximum radial velocity $v_{r,\\max}$ (in $\\mathrm{km\\,s^{-1}}$), and the circular rotation speed $V(R_{\\min})$ at the tangent point. <em>(3.0 points)</em></li>
    <li>Calculate the total Galactic mass $M(R_{\\min})$ enclosed within $R_{\\min}$ and $M(R_0)$ enclosed within $R_0$ (in $M_\\odot$), and determine the mass ratio $M(R_0)/M(R_{\\min})$. <em>(2.0 points)</em></li>
</ol>`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 16px;">Concept: Oort constants $A$ and $B$, local Galactic kinematics, $21\\text{-cm}$ tangent-point method, and enclosed dynamical mass.</p>

<img src="assets/img/figures/potd/potd_2026_11_23_sol.svg" alt="POTD Day 36 Solution — Oort Double-Sine Curve &amp; Milky Way Enclosed Mass" class="user-diagram" onclick="window.openImageModal(this)">

<p><strong>(a) Local Circular Speed $V_0$, Orbital Period $P_0$ &amp; Slope $\\left.\\frac{dV}{dR}\\right|_{R_0}$ (2.5 points):</strong><br>
From the definitions $A = \\frac{1}{2}\\left(\\frac{V_0}{R_0} - \\left.\\frac{dV}{dR}\\right|_{R_0}\\right)$ and $B = -\\frac{1}{2}\\left(\\frac{V_0}{R_0} + \\left.\\frac{dV}{dR}\\right|_{R_0}\\right)$, we have $A - B = \\frac{V_0}{R_0} = 15.3 - (-11.9) = 27.2\\ \\mathrm{km\\,s^{-1}\\,kpc^{-1}}$:</p>
<p>$$ V_0 = R_0(A - B) = (8.20\\text{ kpc})(27.2\\ \\mathrm{km\\,s^{-1}\\,kpc^{-1}}) = \\mathbf{223.0\\ \\mathrm{km\\,s^{-1}}} \\quad (223.04\\ \\mathrm{km\\,s^{-1}}) $$</p>
<p>The orbital period of the Local Standard of Rest around the Galactic center is:</p>
<p>$$ P_0 = \\frac{2\\pi R_0}{V_0} = \\frac{2\\pi (8.20 \\times 3.086 \\times 10^{19}\\text{ m})}{2.2304 \\times 10^5\\ \\mathrm{m\\,s^{-1}}} = 7.129 \\times 10^{15}\\text{ s} \\approx \\mathbf{225.9\\text{ Myr}} $$</p>
<p>The local radial gradient of the rotation curve is:</p>
<p>$$ \\left.\\frac{dV}{dR}\\right|_{R_0} = -(A + B) = -(15.3 - 11.9) = \\mathbf{-3.4\\ \\mathrm{km\\,s^{-1}\\,kpc^{-1}}} $$</p>

<p><strong>(b) Radial Velocity, Transverse Velocity &amp; Proper Motion at $l = 35.0^\\circ$ (2.5 points):</strong><br>
With $2l = 70.0^\\circ$ ($\\sin 70.0^\\circ = 0.93969$, $\\cos 70.0^\\circ = 0.34202$) and $d = 2.00\\text{ kpc}$:</p>
<p>$$ v_r \\simeq A d \\sin(2l) = (15.3)(2.00)(0.93969) \\approx \\mathbf{+28.8\\ \\mathrm{km\\,s^{-1}}} \\quad (28.75\\ \\mathrm{km\\,s^{-1}}) $$</p>
<p>$$ v_t \\simeq d\\left(A\\cos(2l) + B\\right) = 2.00\\left[15.3(0.34202) - 11.9\\right] = 2.00(-6.667) \\approx \\mathbf{-13.3\\ \\mathrm{km\\,s^{-1}}} \\quad (-13.33\\ \\mathrm{km\\,s^{-1}}) $$</p>
<p>Converting the transverse speed to Galactic proper motion $\\mu_l$:</p>
<p>$$ \\mu_l = \\frac{v_t}{4.7405\\,d} = \\frac{-13.334}{4.7405 \\times 2.00} \\approx \\mathbf{-1.41\\ \\mathrm{mas\\,yr^{-1}}} $$</p>

<p><strong>(c) Tangent-Point Radius $R_{\\min}$ &amp; Circular Speed $V(R_{\\min})$ at $l = 30.0^\\circ$ (3.0 points):</strong><br>
In the first quadrant ($0^\\circ < l < 90^\\circ$), the line of sight passes closest to the Galactic center at the tangent point:</p>
<p>$$ R_{\\min} = R_0 \\sin l = 8.20\\text{ kpc} \\times \\sin 30.0^\\circ = \\mathbf{4.10\\text{ kpc}} $$</p>
<p>From the non-relativistic Doppler shift $\\Delta\\lambda = \\lambda_{\\max} - \\lambda_0 = 21.1134 - 21.1061 = 0.0073\\text{ cm}$:</p>
<p>$$ v_{r,\\max} = c\\frac{\\Delta\\lambda}{\\lambda_0} = (2.998 \\times 10^5\\ \\mathrm{km\\,s^{-1}})\\frac{0.0073}{21.1061} \\approx \\mathbf{103.7\\ \\mathrm{km\\,s^{-1}}} \\quad (103.69\\ \\mathrm{km\\,s^{-1}}) $$</p>
<p>At the tangent point, the gas velocity vector points strictly along the line of sight, so $v_{r,\\max} = V(R_{\\min}) - V_0 \\sin l$:</p>
<p>$$ V(R_{\\min}) = v_{r,\\max} + V_0 \\sin 30.0^\\circ = 103.69 + 223.04(0.500) = 103.69 + 111.52 \\approx \\mathbf{215.2\\ \\mathrm{km\\,s^{-1}}} $$</p>

<p><strong>(d) Enclosed Dynamical Masses $M(R_{\\min})$, $M(R_0)$ &amp; Ratio (2.0 points):</strong><br>
Equating centripetal and gravitational acceleration gives $M(R) = \\frac{R V^2(R)}{G}$:</p>
<p>$$ M(R_{\\min}) = \\frac{(4.10 \\times 3.086 \\times 10^{19}\\text{ m})(2.1521 \\times 10^5\\ \\mathrm{m\\,s^{-1}})^2}{6.674 \\times 10^{-11}\\ \\mathrm{m^3\\,kg^{-1}\\,s^{-2}}} = 8.781 \\times 10^{40}\\text{ kg} \\approx \\mathbf{4.41 \\times 10^{10}\\,M_\\odot} $$</p>
<p>$$ M(R_0) = \\frac{(8.20 \\times 3.086 \\times 10^{19}\\text{ m})(2.2304 \\times 10^5\\ \\mathrm{m\\,s^{-1}})^2}{6.674 \\times 10^{-11}\\ \\mathrm{m^3\\,kg^{-1}\\,s^{-2}}} = 1.886 \\times 10^{41}\\text{ kg} \\approx \\mathbf{9.48 \\times 10^{10}\\,M_\\odot} $$</p>
<p>$$ \\frac{M(R_0)}{M(R_{\\min})} = \\frac{R_0}{R_{\\min}}\\left(\\frac{V_0}{V(R_{\\min})}\\right)^2 = 2.00\\left(\\frac{223.04}{215.21}\\right)^2 \\approx \\mathbf{2.15} $$</p>`
    },

    // Day 37 — 24.11.2026 (2026-W48)
    "2026-11-24": {
        type: "potd",
        date: "2026-11-24",
        startDate: "2026-11-24",
        endDate: "2026-11-24",
        isoWeek: "2026-W48",
        monthKey: "2026-11",
        uniqueId: "potd_2026_11_24",
        dayNumber: 37,
        scheduledDate: "24.11.2026",
        points: 10.0,
        title: "Weighted Least-Squares Calibration of the Cepheid Period–Luminosity Law",
        author: "Matei",
        module: "D1 · Data Analysis: Methods & Plotting",
        difficultyClass: "medium",
        difficultyText: "4.2 / 10.0",
        description: `<p>Deep space-telescope photometry of a nearby spiral galaxy yields extinction-corrected apparent $I$-band mean magnitudes $m_I$ and photometric uncertainties $\\sigma_i$ for $N = 6$ classical Cepheid variables:</p>
<table style="width:100%; border-collapse:collapse; margin-top:14px; margin-bottom:14px; font-family:var(--font-mono); font-size:0.82rem;">
    <thead>
        <tr style="border-bottom:1px solid var(--border-light); color:var(--accent-blue); text-align:left;">
            <th style="padding:8px;">Cepheid</th>
            <th style="padding:8px;">Period $P_i$ (days)</th>
            <th style="padding:8px;">$x_i = \\log_{10}(P_i / 10\\text{ d})$</th>
            <th style="padding:8px;">$m_{I,i}$ (mag)</th>
            <th style="padding:8px;">$\\sigma_i$ (mag)</th>
        </tr>
    </thead>
    <tbody>
        <tr style="border-bottom:1px solid var(--border-subtle);"><td style="padding:8px;">C1</td><td style="padding:8px;">5.01</td><td style="padding:8px;">$-0.300$</td><td style="padding:8px;">25.44</td><td style="padding:8px;">0.08</td></tr>
        <tr style="border-bottom:1px solid var(--border-subtle);"><td style="padding:8px;">C2</td><td style="padding:8px;">7.94</td><td style="padding:8px;">$-0.100$</td><td style="padding:8px;">24.75</td><td style="padding:8px;">0.05</td></tr>
        <tr style="border-bottom:1px solid var(--border-subtle);"><td style="padding:8px;">C3</td><td style="padding:8px;">10.00</td><td style="padding:8px;">$0.000$</td><td style="padding:8px;">24.53</td><td style="padding:8px;">0.04</td></tr>
        <tr style="border-bottom:1px solid var(--border-subtle);"><td style="padding:8px;">C4</td><td style="padding:8px;">15.85</td><td style="padding:8px;">$+0.200$</td><td style="padding:8px;">23.85</td><td style="padding:8px;">0.05</td></tr>
        <tr style="border-bottom:1px solid var(--border-subtle);"><td style="padding:8px;">C5</td><td style="padding:8px;">25.12</td><td style="padding:8px;">$+0.400$</td><td style="padding:8px;">23.33</td><td style="padding:8px;">0.08</td></tr>
        <tr><td style="padding:8px;">C6</td><td style="padding:8px;">39.81</td><td style="padding:8px;">$+0.600$</td><td style="padding:8px;">22.64</td><td style="padding:8px;">0.10</td></tr>
    </tbody>
</table>
<p>We fit the linear Period–Luminosity (Leavitt) relation $m_I(x) = a + b\\,x$ by weighted least squares using the tabulated $x_i$ values and inverse-variance weights $w_i = 1/\\sigma_i^2$.</p>
<ol type="a" style="padding-left: 20px; line-height: 1.8;">
    <li>Calculate the individual weights $w_i$, the total weight $S_w = \\sum w_i$, the weighted means $\\bar{x}_w = \\frac{\\sum w_i x_i}{S_w}$ and $\\bar{m}_w = \\frac{\\sum w_i m_{I,i}}{S_w}$, and the centered weighted sums $S_{xx} = \\sum w_i (x_i - \\bar{x}_w)^2$ and $S_{xm} = \\sum w_i (x_i - \\bar{x}_w)(m_{I,i} - \\bar{m}_w)$. <em>(2.5 points)</em></li>
    <li>Compute the best-fit slope $b = S_{xm}/S_{xx}$ with its uncertainty $\\sigma_b = S_{xx}^{-1/2}$, the intercept $a = \\bar{m}_w - b\\,\\bar{x}_w$ at $P = 10\\text{ days}$ with its uncertainty $\\sigma_a = \\sqrt{\\frac{1}{S_w} + \\frac{\\bar{x}_w^2}{S_{xx}}}$, and the reduced chi-squared $\\chi_\\nu^2 = \\frac{1}{N - 2}\\sum w_i (m_{I,i} - a - b x_i)^2$. Briefly interpret what the value of $\\chi_\\nu^2$ implies about the linear model and photometric error bars. <em>(3.5 points)</em></li>
    <li>Given the absolute $I$-band zero point $M_I(10\\text{ d}) = -4.90 \\pm 0.04\\text{ mag}$ for a $10\\text{-day}$ Cepheid, calculate the galaxy's distance modulus $\\mu = a - M_I(10\\text{ d})$ and its combined uncertainty $\\sigma_\\mu$, then determine the luminosity distance $D$ and its propagated uncertainty $\\sigma_D$ (both in $\\text{Mpc}$). <em>(2.5 points)</em></li>
    <li>Suppose an uncorrected foreground Galactic extinction of $A_I = 0.12\\text{ mag}$ had remained in every $m_{I,i}$. Calculate the resulting fractional systematic error $\\Delta D / D$ (in percent) and state whether the distance would be overestimated or underestimated. <em>(1.5 points)</em></li>
</ol>`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 16px;">Concept: Inverse-variance weighted linear regression, $\\chi_\\nu^2$ goodness-of-fit diagnostics, distance-modulus error propagation, and extinction systematics.</p>

<img src="assets/img/figures/potd/potd_2026_11_24_sol.svg" alt="POTD Day 37 Solution — Inverse-Variance WLS Cepheid Leavitt Law Fit" class="user-diagram" onclick="window.openImageModal(this)">

<p><strong>(a) Statistical Weights, Weighted Means &amp; Centered Sums (2.5 points):</strong><br>
Computing $w_i = 1/\\sigma_i^2$ (in $\\mathrm{mag^{-2}}$) for the six Cepheids gives $w_1 = 156.25$, $w_2 = 400.00$, $w_3 = 625.00$, $w_4 = 400.00$, $w_5 = 156.25$, and $w_6 = 100.00$. Summing across all $N = 6$ stars:</p>
<p>$$ S_w = \\sum_{i=1}^6 w_i = \\mathbf{1837.50\\ \\mathrm{mag^{-2}}}, \\qquad \\sum w_i x_i = 115.625, \\qquad \\sum w_i m_{I,i} = 44655.5625 $$</p>
<p>$$ \\bar{x}_w = \\frac{115.625}{1837.50} = \\mathbf{0.06293}, \\qquad \\bar{m}_w = \\frac{44655.5625}{1837.50} = \\mathbf{24.3023\\text{ mag}} $$</p>
<p>Evaluating the centered weighted sums $S_{xx} = \\sum w_i(x_i - \\bar{x}_w)^2$ and $S_{xm} = \\sum w_i(x_i - \\bar{x}_w)(m_{I,i} - \\bar{m}_w)$:</p>
<p>$$ S_{xx} = \\mathbf{87.787\\ \\mathrm{mag^{-2}}}, \\qquad S_{xm} = \\mathbf{-267.934\\ \\mathrm{mag^{-1}}} $$</p>

<p><strong>(b) Weighted Linear Fit Parameters &amp; Reduced $\\chi_\\nu^2$ (3.5 points):</strong><br>
The best-fit Period–Luminosity slope and its $1\\sigma$ formal uncertainty are:</p>
<p>$$ b = \\frac{S_{xm}}{S_{xx}} = \\frac{-267.934}{87.787} = \\mathbf{-3.052}, \\qquad \\sigma_b = \\frac{1}{\\sqrt{87.787}} = \\mathbf{0.107} \\implies b = \\mathbf{-3.05 \\pm 0.11\\ \\mathrm{mag\\,dex^{-1}}} $$</p>
<p>The intercept at $P = 10\\text{ days}$ ($x = 0$) and its uncertainty are:</p>
<p>$$ a = \\bar{m}_w - b\\,\\bar{x}_w = 24.3023 - (-3.0521)(0.06293) = \\mathbf{24.494\\text{ mag}} $$</p>
<p>$$ \\sigma_a = \\sqrt{\\frac{1}{1837.50} + \\frac{(0.06293)^2}{87.787}} = \\sqrt{5.442 \\times 10^{-4} + 4.511 \\times 10^{-5}} = \\mathbf{0.024\\text{ mag}} \\implies a = \\mathbf{24.494 \\pm 0.024\\text{ mag}} $$</p>
<p>Evaluating the residuals $r_i = m_{I,i} - (a + b x_i)$ gives $r_1 = +0.030$, $r_2 = -0.050$, $r_3 = +0.036$, $r_4 = -0.034$, $r_5 = +0.056$, $r_6 = -0.023\\text{ mag}$, yielding $\\chi^2 = \\sum w_i r_i^2 = 2.930$ for $\\nu = N - 2 = 4$ degrees of freedom:</p>
<p>$$ \\chi_\\nu^2 = \\frac{2.930}{4} = \\mathbf{0.733} $$</p>
<p>Because $\\chi_\\nu^2 \\approx 0.73 \\sim 1$, the linear Leavitt law provides an excellent description of the data and the quoted photometric uncertainties $\\sigma_i$ are realistic (no evidence of underestimated scatter or unaccounted outliers).</p>

<p><strong>(c) Distance Modulus $\\mu$ &amp; Luminosity Distance $D$ (2.5 points):</strong><br>
Combining the fitted intercept with $M_I(10\\text{ d}) = -4.90 \\pm 0.04\\text{ mag}$ in quadrature:</p>
<p>$$ \\mu = a - M_I(10\\text{ d}) = 24.494 - (-4.90) = \\mathbf{29.394\\text{ mag}}, \\qquad \\sigma_\\mu = \\sqrt{0.0243^2 + 0.040^2} = \\mathbf{0.047\\text{ mag}} $$</p>
<p>Converting $\\mu = 5\\log_{10}(D/10\\text{ pc})$ to Megaparsecs and propagating $\\sigma_D = \\frac{\\ln 10}{5} D\\,\\sigma_\\mu$:</p>
<p>$$ D = 10^{(\\mu + 5)/5}\\text{ pc} = 10^{6.8789}\\text{ pc} = \\mathbf{7.57\\text{ Mpc}} \\quad (7.566\\text{ Mpc}) $$</p>
<p>$$ \\sigma_D = \\frac{\\ln 10}{5}(7.566\\text{ Mpc})(0.0468) = \\mathbf{0.16\\text{ Mpc}} \\implies D = \\mathbf{7.57 \\pm 0.16\\text{ Mpc}} $$</p>

<p><strong>(d) Systematic Bias from Uncorrected Extinction $A_I = 0.12\\text{ mag}$ (1.5 points):</strong><br>
Uncorrected extinction makes every Cepheid appear fainter by $\\Delta m_I = +A_I = +0.12\\text{ mag}$, shifting the inferred distance modulus upward by $\\Delta\\mu = +0.12\\text{ mag}$. The inferred distance is therefore <strong>overestimated</strong> by:</p>
<p>$$ \\frac{\\Delta D}{D} = 10^{A_I / 5} - 1 = 10^{0.12 / 5} - 1 = 10^{0.024} - 1 \\approx \\mathbf{+5.68\\%} \\quad \\left(\\text{linear approx: } \\frac{\\ln 10}{5}A_I \\approx +5.53\\%\\right) $$</p>`
    },

    // Day 38 — 25.11.2026 (2026-W48)
    "2026-11-25": {
        type: "potd",
        date: "2026-11-25",
        startDate: "2026-11-25",
        endDate: "2026-11-25",
        isoWeek: "2026-W48",
        monthKey: "2026-11",
        uniqueId: "potd_2026_11_25",
        dayNumber: 38,
        scheduledDate: "25.11.2026",
        points: 10.0,
        title: "Zenith Stars, Meridian Transit Timing, and Star-Hopping Across the Summer Triangle",
        author: "Matei",
        module: "O1 · Observational: Blind Map & Sky Coordinates",
        difficultyClass: "easy",
        difficultyText: "2.8 / 10.0",
        description: `<p>During an observational blind-map night on <strong>August 15</strong> from a northern observing site at latitude $\\phi = +45^\\circ 00'$ (time zone $\\text{UTC}+3$), a student calibrates the night sky using the three bright vertices of the Summer Triangle (J2000 equatorial coordinates):</p>
<table style="width:100%; border-collapse:collapse; margin-top:14px; margin-bottom:14px; font-family:var(--font-mono); font-size:0.82rem;">
    <thead>
        <tr style="border-bottom:1px solid var(--border-light); color:var(--accent-blue); text-align:left;">
            <th style="padding:8px;">Star</th>
            <th style="padding:8px;">Constellation</th>
            <th style="padding:8px;">Right Ascension ($\\alpha$)</th>
            <th style="padding:8px;">Declination ($\\delta$)</th>
        </tr>
    </thead>
    <tbody>
        <tr style="border-bottom:1px solid var(--border-subtle);"><td style="padding:8px;">Vega ($\\alpha$ Lyr)</td><td style="padding:8px;">Lyra</td><td style="padding:8px;">$18^{\\text{h}}36^{\\text{m}}56^{\\text{s}}$</td><td style="padding:8px;">$+38^\\circ 47'$</td></tr>
        <tr style="border-bottom:1px solid var(--border-subtle);"><td style="padding:8px;">Deneb ($\\alpha$ Cyg)</td><td style="padding:8px;">Cygnus</td><td style="padding:8px;">$20^{\\text{h}}41^{\\text{m}}26^{\\text{s}}$</td><td style="padding:8px;">$+45^\\circ 17'$</td></tr>
        <tr><td style="padding:8px;">Altair ($\\alpha$ Aql)</td><td style="padding:8px;">Aquila</td><td style="padding:8px;">$19^{\\text{h}}50^{\\text{m}}47^{\\text{s}}$</td><td style="padding:8px;">$+08^\\circ 52'$</td></tr>
    </tbody>
</table>
<p>At local standard time $t_0 = 22^{\\text{h}}00^{\\text{m}}00^{\\text{s}}$ ($\\text{UTC}+3$), the observer's Local Sidereal Time is calibrated to be $\\mathrm{LST}_0 = 19^{\\text{h}}20^{\\text{m}}00^{\\text{s}}$. Neglect atmospheric refraction, and use $1\\text{ mean solar day} = 1.0027379\\text{ sidereal days}$.</p>
<img src="assets/img/figures/potd/potd_2026_11_25_desc.svg" alt="POTD Day 38 — Summer Triangle Local Meridian &amp; Sky Dome Setup" class="user-diagram" onclick="window.openImageModal(this)">
<ol type="a" style="padding-left: 20px; line-height: 1.8;">
    <li>Determine which star passes closest to the observer's zenith at upper culmination, specify its minimum zenith distance $z_{\\min}$ and whether it culminates North or South of the zenith, and calculate the maximum altitude $h_{\\max}$ of all three stars from $\\phi = +45^\\circ 00'$. <em>(2.5 points)</em></li>
    <li>Calculate the exact local standard time ($\\text{UTC}+3$) at which Deneb reaches upper culmination on this night. <em>(2.5 points)</em></li>
    <li>Using the spherical law of cosines, calculate all three angular side lengths of the Summer Triangle—$\\theta(\\text{Vega},\\text{Deneb})$, $\\theta(\\text{Vega},\\text{Altair})$, and $\\theta(\\text{Deneb},\\text{Altair})$—to serve as blind-map angular rulers, and identify the longest edge. <em>(3.0 points)</em></li>
    <li>At $t_0 = 22^{\\text{h}}00^{\\text{m}}00^{\\text{s}}$ ($\\mathrm{LST}_0 = 19^{\\text{h}}20^{\\text{m}}00^{\\text{s}}$), calculate the altitude $h$ and azimuth $A$ (measured from North through East) of Altair on the sky dome, and determine whether Deneb is circumpolar from this latitude. <em>(2.0 points)</em></li>
</ol>`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 16px;">Concept: Meridian transit geometry, sidereal-to-solar clock conversion, spherical angular separation, and horizontal-equatorial coordinate transformations.</p>

<img src="assets/img/figures/potd/potd_2026_11_25_sol.svg" alt="POTD Day 38 Solution — Summer Triangle Great-Circle Arcs &amp; Meridian Altitudes" class="user-diagram" onclick="window.openImageModal(this)">

<p><strong>(a) Zenith Star &amp; Maximum Altitudes at $\\phi = +45^\\circ 00'$ (2.5 points):</strong><br>
At upper culmination, the zenith distance is $z_{\\min} = |\\phi - \\delta|$ and the maximum altitude is $h_{\\max} = 90^\\circ - |\\phi - \\delta|$:</p>
<ul>
    <li><strong>Vega ($\\delta_1 = +38^\\circ 47'$):</strong> $z_{\\min} = 45^\\circ 00' - 38^\\circ 47' = 6^\\circ 13'$ South of zenith $\\implies h_{\\max} = \\mathbf{83^\\circ 47'}$.</li>
    <li><strong>Deneb ($\\delta_2 = +45^\\circ 17'$):</strong> $z_{\\min} = |45^\\circ 00' - 45^\\circ 17'| = \\mathbf{0^\\circ 17'}$ <strong>North of zenith</strong> $\\implies h_{\\max} = \\mathbf{89^\\circ 43'}$.</li>
    <li><strong>Altair ($\\delta_3 = +08^\\circ 52'$):</strong> $z_{\\min} = 45^\\circ 00' - 08^\\circ 52' = 36^\\circ 08'$ South of zenith $\\implies h_{\\max} = \\mathbf{53^\\circ 52'}$.</li>
</ul>
<p>Therefore, <strong>Deneb</strong> is the zenith star, skimming just $17'$ North of the observer's zenith.</p>

<p><strong>(b) Local Standard Time of Deneb's Upper Culmination (2.5 points):</strong><br>
Deneb culminates when $\\mathrm{LST} = \\alpha_2 = 20^{\\text{h}}41^{\\text{m}}26^{\\text{s}}$. The sidereal interval after $t_0 = 22^{\\text{h}}00^{\\text{m}}00^{\\text{s}}$ ($\\mathrm{LST}_0 = 19^{\\text{h}}20^{\\text{m}}00^{\\text{s}}$) is:</p>
<p>$$ \\Delta s = 20^{\\text{h}}41^{\\text{m}}26^{\\text{s}} - 19^{\\text{h}}20^{\\text{m}}00^{\\text{s}} = 1^{\\text{h}}21^{\\text{m}}26^{\\text{s}} = 4886\\text{ sidereal seconds} $$</p>
<p>Converting from sidereal seconds to mean solar seconds:</p>
<p>$$ \\Delta t = \\frac{\\Delta s}{1.0027379} = \\frac{4886\\text{ s}}{1.0027379} = 4872.66\\text{ s} = 1^{\\text{h}}21^{\\text{m}}12.7^{\\text{s}} $$</p>
<p>$$ t_{\\mathrm{culm}} = 22^{\\text{h}}00^{\\text{m}}00^{\\text{s}} + 1^{\\text{h}}21^{\\text{m}}12.7^{\\text{s}} = \\mathbf{23^{\\text{h}}21^{\\text{m}}12.7^{\\text{s}}\\ (\\text{UTC}+3)} $$</p>

<p><strong>(c) Angular Side Lengths of the Summer Triangle (3.0 points):</strong><br>
Converting right ascensions and declinations to decimal degrees: Vega ($279.2333^\\circ,\\ +38.7833^\\circ$), Deneb ($310.3583^\\circ,\\ +45.2833^\\circ$), Altair ($297.6958^\\circ,\\ +8.8667^\\circ$). Applying $\\cos\\theta = \\sin\\delta_a\\sin\\delta_b + \\cos\\delta_a\\cos\\delta_b\\cos(\\alpha_b - \\alpha_a)$:</p>
<ul>
    <li><strong>Vega–Deneb ($\\Delta\\alpha = 31.1250^\\circ$):</strong> $\\cos\\theta_{12} = \\sin(38.7833^\\circ)\\sin(45.2833^\\circ) + \\cos(38.7833^\\circ)\\cos(45.2833^\\circ)\\cos(31.1250^\\circ) = 0.91461 \\implies \\theta_{12} = \\mathbf{23.85^\\circ}$.</li>
    <li><strong>Vega–Altair ($\\Delta\\alpha = 18.4625^\\circ$):</strong> $\\cos\\theta_{13} = \\sin(38.7833^\\circ)\\sin(8.8667^\\circ) + \\cos(38.7833^\\circ)\\cos(8.8667^\\circ)\\cos(18.4625^\\circ) = 0.82711 \\implies \\theta_{13} = \\mathbf{34.20^\\circ}$.</li>
    <li><strong>Deneb–Altair ($\\Delta\\alpha = -12.6625^\\circ$):</strong> $\\cos\\theta_{23} = \\sin(45.2833^\\circ)\\sin(8.8667^\\circ) + \\cos(45.2833^\\circ)\\cos(8.8667^\\circ)\\cos(12.6625^\\circ) = 0.78781 \\implies \\theta_{23} = \\mathbf{38.02^\\circ}$.</li>
</ul>
<p>The longest edge of the Summer Triangle is <strong>Deneb–Altair ($38.02^\\circ$)</strong>.</p>

<p><strong>(d) Horizontal Coordinates of Altair at $22^{\\text{h}}00^{\\text{m}}00^{\\text{s}}$ &amp; Circumpolarity of Deneb (2.0 points):</strong><br>
At $\\mathrm{LST}_0 = 19^{\\text{h}}20^{\\text{m}}00^{\\text{s}}$, Altair's hour angle is $H_3 = \\mathrm{LST}_0 - \\alpha_3 = -0^{\\text{h}}30^{\\text{m}}47^{\\text{s}} = -7.6958^\\circ$ (just East of the southern meridian):</p>
<p>$$ \\sin h_3 = \\sin(45.0^\\circ)\\sin(8.8667^\\circ) + \\cos(45.0^\\circ)\\cos(8.8667^\\circ)\\cos(-7.6958^\\circ) = 0.80135 \\implies h_3 = \\mathbf{53.26^\\circ} $$</p>
<p>$$ \\sin A_3 = -\\frac{\\cos(8.8667^\\circ)\\sin(-7.6958^\\circ)}{\\cos(53.26^\\circ)} = +0.22119, \\qquad \\cos A_3 = \\frac{\\sin(8.8667^\\circ) - \\sin(45.0^\\circ)\\sin(53.26^\\circ)}{\\cos(45.0^\\circ)\\cos(53.26^\\circ)} = -0.97523 $$</p>
<p>Since $\\sin A_3 > 0$ and $\\cos A_3 < 0$, Altair lies in the second quadrant (SSE) at azimuth $A_3 = 180^\\circ - 12.78^\\circ = \\mathbf{167.22^\\circ}$.</p>
<p>A star is circumpolar in the Northern Hemisphere when $\\delta > 90^\\circ - \\phi = +45^\\circ 00'$. Since Deneb has $\\delta_2 = +45^\\circ 17' > +45^\\circ 00'$, its lower-culmination geometric altitude is $h_{\\min} = \\delta_2 + \\phi - 90^\\circ = +0^\\circ 17' > 0^\\circ$, so <strong>yes, Deneb is circumpolar</strong> from $\\phi = +45^\\circ 00'$.</p>`
    },

    // Day 39 — 26.11.2026 (2026-W48)
    "2026-11-26": {
        type: "potd",
        date: "2026-11-26",
        startDate: "2026-11-26",
        endDate: "2026-11-26",
        isoWeek: "2026-W48",
        monthKey: "2026-11",
        uniqueId: "potd_2026_11_26",
        dayNumber: 39,
        scheduledDate: "26.11.2026",
        points: 10.0,
        title: "Transmission Spectroscopy, Scale Height, and Direct-Imaging Contrast of a Hot Jupiter",
        author: "Matei",
        module: "T3 & T9 · Instrumentation & Exoplanet Characterization",
        difficultyClass: "medium",
        difficultyText: "4.5 / 10.0",
        description: `<p>A transiting hot Jupiter with mass $M_p = 0.80\\,M_J$, radius $R_p = 1.30\\,R_J$, Bond albedo $A_B = 0.15$, and geometric albedo $A_g = 0.10$ orbits a solar-type star ($R_\\star = R_\\odot = 6.957 \\times 10^8\\text{ m}$, $T_\\star = 5800\\text{ K}$) on a circular orbit of semimajor axis $a = 0.050\\text{ AU}$ at a distance $d = 40.0\\text{ pc}$ from Earth. Assume full planetary heat redistribution ($f = 1/4$) and an isothermal $\\mathrm{H_2/He}$ upper atmosphere with mean molecular weight $\\mu = 2.30$.</p>
<p>Use $G = 6.674 \\times 10^{-11}\\ \\mathrm{m^3\\,kg^{-1}\\,s^{-2}}$, $k_B = 1.3806 \\times 10^{-23}\\ \\mathrm{J\\,K^{-1}}$, $m_u = 1.6605 \\times 10^{-27}\\text{ kg}$, $M_J = 1.898 \\times 10^{27}\\text{ kg}$, $R_J = 7.149 \\times 10^7\\text{ m}$, and $1\\text{ AU} = 1.496 \\times 10^{11}\\text{ m}$.</p>
<ol type="a" style="padding-left: 20px; line-height: 1.8;">
    <li>Calculate the planet's equilibrium temperature $T_{\\mathrm{eq}} = T_\\star (1 - A_B)^{1/4}\\sqrt{\\frac{R_\\star}{2a}}$ (in $\\text{K}$), surface gravitational acceleration $g_p$ (in $\\mathrm{m\\,s^{-2}}$), and atmospheric pressure scale height $H = \\frac{k_B T_{\\mathrm{eq}}}{\\mu m_u g_p}$ (in $\\text{km}$). <em>(2.5 points)</em></li>
    <li>During primary transit, the continuum transit depth is $\\delta_0 = (R_p/R_\\star)^2$, whereas inside the core of the resonant sodium doublet the atmospheric annulus becomes opaque up to $\\Delta z = 5H$ above the continuum radius. Calculate $\\delta_0$ (in percent) and the transmission spectroscopy absorption signal $\\Delta\\delta \\simeq \\frac{2 R_p \\Delta z}{R_\\star^2}$ (in parts per million, $\\text{ppm}$). <em>(2.5 points)</em></li>
    <li>In a single transit, a space spectrograph collects $N_\\star = 2.50 \\times 10^8$ stellar photons inside the narrow sodium wavelength bin during the in-transit window and an equal number out of transit. Neglecting readout and background noise, calculate the photon-limited transit-depth uncertainty $\\sigma_\\delta \\simeq \\sqrt{2 / N_\\star}$ (in $\\text{ppm}$) and the single-transit detection signal-to-noise ratio $\\mathrm{SNR} = \\Delta\\delta / \\sigma_\\delta$. <em>(2.5 points)</em></li>
    <li>To assess whether this hot Jupiter can instead be directly imaged at quadrature (maximum elongation $\\theta_{\\max} = a / d$), calculate $\\theta_{\\max}$ (in $\\text{mas}$), the reflected-light planet-to-star flux contrast $C_{\\mathrm{ref}} = A_g \\Phi(\\pi/2)\\left(\\frac{R_p}{a}\\right)^2$ assuming a Lambertian phase function $\\Phi(\\pi/2) = 1/\\pi$, and the minimum telescope aperture $D_{\\min}$ (in meters) required for the Rayleigh diffraction limit at $\\lambda = 1.65\\ \\mu\\mathrm{m}$ to equal $\\theta_{\\max}$. <em>(2.5 points)</em></li>
</ol>`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 16px;">Concept: Exoplanet radiative equilibrium, hydrostatic atmospheric scale height, transmission spectroscopy SNR, and direct-imaging diffraction/contrast limits.</p>

<img src="assets/img/figures/potd/potd_2026_11_26_sol.svg" alt="POTD Day 39 Solution — Hot Jupiter Atmospheric Annulus &amp; Contrast Spectrum" class="user-diagram" onclick="window.openImageModal(this)">

<p><strong>(a) Equilibrium Temperature $T_{\\mathrm{eq}}$, Surface Gravity $g_p$ &amp; Scale Height $H$ (2.5 points):</strong><br>
With $M_p = 0.80(1.898 \\times 10^{27}) = 1.518 \\times 10^{27}\\text{ kg}$, $R_p = 1.30(7.149 \\times 10^7) = 9.294 \\times 10^7\\text{ m}$, and $a = 0.050(1.496 \\times 10^{11}) = 7.480 \\times 10^9\\text{ m}$:</p>
<p>$$ T_{\\mathrm{eq}} = 5800\\,(1 - 0.15)^{1/4}\\sqrt{\\frac{6.957 \\times 10^8}{2(7.480 \\times 10^9)}} = 5800(0.96018)(0.21565) \\approx \\mathbf{1201\\text{ K}} $$</p>
<p>$$ g_p = \\frac{G M_p}{R_p^2} = \\frac{(6.674 \\times 10^{-11})(1.5184 \\times 10^{27})}{(9.2937 \\times 10^7)^2} \\approx \\mathbf{11.73\\ \\mathrm{m\\,s^{-2}}} $$</p>
<p>$$ H = \\frac{k_B T_{\\mathrm{eq}}}{\\mu m_u g_p} = \\frac{(1.3806 \\times 10^{-23})(1201.0)}{(2.30)(1.6605 \\times 10^{-27})(11.733)} = 3.700 \\times 10^5\\text{ m} = \\mathbf{370\\text{ km}} $$</p>

<p><strong>(b) Continuum Transit Depth $\\delta_0$ &amp; Sodium Transmission Signal $\\Delta\\delta$ (2.5 points):</strong><br>
The continuum transit depth is:</p>
<p>$$ \\delta_0 = \\left(\\frac{R_p}{R_\\star}\\right)^2 = \\left(\\frac{9.2937 \\times 10^7\\text{ m}}{6.957 \\times 10^8\\text{ m}}\\right)^2 = 0.017846 = \\mathbf{1.785\\%} $$</p>
<p>An optically thick annulus of height $\\Delta z = 5H = 1.850 \\times 10^6\\text{ m}$ ($1850\\text{ km}$) adds an extra transit depth of:</p>
<p>$$ \\Delta\\delta \\simeq \\frac{2 R_p \\Delta z}{R_\\star^2} = \\frac{2(9.2937 \\times 10^7)(1.8501 \\times 10^6)}{(6.957 \\times 10^8)^2} = 7.105 \\times 10^{-4} \\approx \\mathbf{711\\text{ ppm}} $$</p>

<p><strong>(c) Photon-Limited Uncertainty $\\sigma_\\delta$ &amp; Single-Transit SNR (2.5 points):</strong><br>
With $N_\\star = 2.50 \\times 10^8$ photons collected both in-transit and out-of-transit, Poisson counting statistics give:</p>
<p>$$ \\sigma_\\delta \\simeq \\sqrt{\\frac{2}{N_\\star}} = \\sqrt{\\frac{2}{2.50 \\times 10^8}} = 8.944 \\times 10^{-5} \\approx \\mathbf{89.4\\text{ ppm}} $$</p>
<p>$$ \\mathrm{SNR} = \\frac{\\Delta\\delta}{\\sigma_\\delta} = \\frac{710.5\\text{ ppm}}{89.44\\text{ ppm}} \\approx \\mathbf{7.94} $$</p>

<p><strong>(d) Maximum Elongation $\\theta_{\\max}$, Reflected Contrast $C_{\\mathrm{ref}}$ &amp; Aperture $D_{\\min}$ (2.5 points):</strong><br>
At $d = 40.0\\text{ pc}$, the angular separation at quadrature is:</p>
<p>$$ \\theta_{\\max} = \\frac{a\\,[\\text{AU}]}{d\\,[\\text{pc}]}\\,'' = \\frac{0.050}{40.0}\\,'' = 0.00125'' = \\mathbf{1.25\\text{ mas}} \\quad (6.060 \\times 10^{-9}\\text{ rad}) $$</p>
<p>The Lambertian reflected-light contrast at quadrature ($\\Phi(\\pi/2) = 1/\\pi$) is:</p>
<p>$$ C_{\\mathrm{ref}} = \\frac{A_g}{\\pi}\\left(\\frac{R_p}{a}\\right)^2 = \\frac{0.10}{\\pi}\\left(\\frac{9.2937 \\times 10^7}{7.480 \\times 10^9}\\right)^2 = \\mathbf{4.91 \\times 10^{-6}} $$</p>
<p>Setting the Rayleigh criterion $1.22\\lambda/D_{\\min} = \\theta_{\\max}$ at $\\lambda = 1.65 \\times 10^{-6}\\text{ m}$:</p>
<p>$$ D_{\\min} = \\frac{1.22\\lambda}{\\theta_{\\max}} = \\frac{1.22(1.65 \\times 10^{-6}\\text{ m})}{6.060 \\times 10^{-9}\\text{ rad}} \\approx \\mathbf{332\\text{ m}} $$</p>
<p>Because resolving $1.25\\text{ mas}$ at $1.65\\ \\mu\\mathrm{m}$ requires a $332\\text{ m}$ single-dish aperture (or optical/IR interferometry), hot Jupiters are far more accessible via transmission spectroscopy than direct imaging.</p>`
    },

    // Day 40 — 27.11.2026 (2026-W48)
    "2026-11-27": {
        type: "potd",
        date: "2026-11-27",
        startDate: "2026-11-27",
        endDate: "2026-11-27",
        isoWeek: "2026-W48",
        monthKey: "2026-11",
        uniqueId: "potd_2026_11_27",
        dayNumber: 40,
        scheduledDate: "27.11.2026",
        points: 10.0,
        title: "Drift Timing, Eyepiece Field of View, and Polar Alignment Calibration",
        author: "Matei",
        module: "O2 · Observational: Practical Telescope Operations",
        difficultyClass: "medium",
        difficultyText: "3.8 / 10.0",
        description: `<p>During a practical observational round at latitude $\\phi = +40.0^\\circ$, a student operates an $f/8$ Newtonian reflector with primary mirror aperture $D = 200\\text{ mm}$ mounted on a German Equatorial Mount (GEM). Use Earth's sidereal angular rotation rate $\\omega_\\oplus = 15.0411''\\,\\mathrm{s^{-1}} = 7.2921 \\times 10^{-5}\\ \\mathrm{rad\\,s^{-1}}$.</p>
<img src="assets/img/figures/potd/potd_2026_11_27_desc.svg" alt="POTD Day 40 — Eyepiece Star-Drift Timing Setup (200 mm f/8 Newtonian)" class="user-diagram" onclick="window.openImageModal(this)">
<ol type="a" style="padding-left: 20px; line-height: 1.8;">
    <li>The student inserts a Plössl eyepiece of focal length $f_e = 25.0\\text{ mm}$ and apparent field of view $\\mathrm{AFOV} = 52.0^\\circ$. Calculate the telescope focal length $F$ (in $\\text{mm}$), magnification $M_1$, exit pupil diameter $d_{\\mathrm{exit}}$ (confirming it does not exceed a dark-adapted eye pupil of $7.0\\text{ mm}$), and theoretical true field of view $\\mathrm{TFOV} = \\mathrm{AFOV}/M_1$ (in arcminutes). <em>(2.5 points)</em></li>
    <li>To measure the exact true field of view empirically, the student switches off the RA tracking drive and times the equatorial star Mintaka ($\\delta = -0^\\circ 18'$) drifting centrally across the full diameter of the eyepiece: the mean transit time is $\\Delta t_1 = 192.0\\text{ s}$ (mean solar seconds). Compute the measured $\\mathrm{TFOV}_{\\mathrm{meas}}$ (in arcminutes). How long would Capella ($\\delta = +46^\\circ 00'$) take to drift centrally across the same eyepiece field? <em>(2.5 points)</em></li>
    <li>With tracking re-enabled on a star near the celestial equator ($\\delta = 0^\\circ$) on the local meridian ($H = 0^\\circ$), the student measures a steady <strong>northward</strong> drift of $\\Delta\\delta = +28.0''$ over $T = 15.0\\text{ min}$. For a small polar-axis azimuth error $\\Delta A$ (positive when pointed East of true North), the star's apparent declination drift relative to the tracking reticle on the meridian obeys $\\Delta\\delta = -\\omega_\\oplus T \\cos\\phi\\,\\Delta A$ (with $\\omega_\\oplus T$ in radians). Calculate the magnitude of the azimuth misalignment $|\\Delta A|$ (in arcminutes) and state whether the north polar axis is pointed East or West of true North. <em>(3.0 points)</em></li>
    <li>Switching to a $6.0\\text{ mm}$ planetary eyepiece to attempt to split the double star $\\epsilon^1$ Lyrae (angular separation $\\rho = 2.30''$), calculate the new magnification $M_2$, the Dawes resolution limit $\\theta_D = 116'' / D_{\\mathrm{mm}}$, and the Rayleigh diffraction limit $\\theta_R = 1.22\\lambda / D$ at $\\lambda = 550\\text{ nm}$. Determine whether the pair is cleanly resolved and whether $M_2$ stays below the practical maximum magnification $M_{\\max} \\approx 2 D_{\\mathrm{mm}}$. <em>(2.0 points)</em></li>
</ol>`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 16px;">Concept: Telescope focal ratio and exit pupil, diurnal drift-timing field calibration, equatorial mount drift alignment, and optical resolving power.</p>

<img src="assets/img/figures/potd/potd_2026_11_27_sol.svg" alt="POTD Day 40 Solution — Exit Pupil Optics &amp; Equatorial Polar-Drift Calibration" class="user-diagram" onclick="window.openImageModal(this)">

<p><strong>(a) Focal Length, Magnification, Exit Pupil &amp; Theoretical TFOV (2.5 points):</strong><br>
For an $f/8$ mirror of aperture $D = 200\\text{ mm}$ paired with $f_e = 25.0\\text{ mm}$:</p>
<p>$$ F = 8 \\times 200\\text{ mm} = \\mathbf{1600\\text{ mm}}, \\qquad M_1 = \\frac{F}{f_e} = \\frac{1600}{25.0} = \\mathbf{64.0\\times} $$</p>
<p>$$ d_{\\mathrm{exit}} = \\frac{D}{M_1} = \\frac{200\\text{ mm}}{64.0} = \\mathbf{3.125\\text{ mm}} < 7.0\\text{ mm} \\quad (\\text{no light wasted by the eye's iris}) $$</p>
<p>$$ \\mathrm{TFOV} = \\frac{\\mathrm{AFOV}}{M_1} = \\frac{52.0^\\circ}{64.0} = 0.8125^\\circ = \\mathbf{48.75'} $$</p>

<p><strong>(b) Empirical Drift-Timing TFOV &amp; Capella Transit Time (2.5 points):</strong><br>
A star at declination $\\delta$ sweeps across the sky at angular rate $\\omega_\\oplus \\cos\\delta$. For Mintaka ($\\delta = -0.30^\\circ$, $\\cos(-0.30^\\circ) = 0.999986$):</p>
<p>$$ \\mathrm{TFOV}_{\\mathrm{meas}} = \\omega_\\oplus\\,\\Delta t_1 \\cos\\delta = (15.0411''\\,\\mathrm{s^{-1}})(192.0\\text{ s})(0.999986) = 2887.9'' = \\mathbf{48.13'} $$</p>
<p>For Capella ($\\delta = +46^\\circ 00'$, $\\cos 46.0^\\circ = 0.69466$) drifting across the same $2887.9''$ field:</p>
<p>$$ \\Delta t_2 = \\frac{\\mathrm{TFOV}_{\\mathrm{meas}}}{\\omega_\\oplus \\cos 46.0^\\circ} = \\frac{2887.9''}{(15.0411''\\,\\mathrm{s^{-1}})(0.69466)} \\approx \\mathbf{276.4\\text{ s}} \\quad (4^{\\text{m}}36.4^{\\text{s}}) $$</p>

<p><strong>(c) Polar-Axis Azimuth Misalignment $|\\Delta A|$ &amp; Direction (3.0 points):</strong><br>
Over $T = 15.0\\text{ min} = 900\\text{ s}$, the Earth rotates through $\\omega_\\oplus T = (7.2921 \\times 10^{-5}\\ \\mathrm{rad\\,s^{-1}})(900\\text{ s}) = 0.065629\\text{ rad}$. Solving $\\Delta\\delta = -\\omega_\\oplus T \\cos\\phi\\,\\Delta A$ with $\\phi = 40.0^\\circ$ ($\\cos 40.0^\\circ = 0.76604$) and $\\Delta\\delta = +28.0''$:</p>
<p>$$ \\Delta A = -\\frac{\\Delta\\delta}{\\omega_\\oplus T \\cos\\phi} = -\\frac{+28.0''}{(0.065629)(0.76604)} = -556.9'' = \\mathbf{-9.28'} $$</p>
<p>The negative sign indicates that the mount's north polar axis is pointed $\\mathbf{9.28'}$ <strong>West of true North</strong> (so the student must nudge the polar axis eastward in azimuth to eliminate the northward meridian drift).</p>

<p><strong>(d) High-Power Eyepiece &amp; Resolving $\\epsilon^1$ Lyrae (2.0 points):</strong><br>
With the $f_e = 6.0\\text{ mm}$ eyepiece:</p>
<p>$$ M_2 = \\frac{1600\\text{ mm}}{6.0\\text{ mm}} = \\mathbf{266.7\\times} < M_{\\max} = 2(200) = 400\\times $$</p>
<p>$$ \\theta_D = \\frac{116''}{200} = \\mathbf{0.58''}, \\qquad \\theta_R = \\frac{1.22(5.50 \\times 10^{-7}\\text{ m})}{0.200\\text{ m}} \\times 206265'' = \\mathbf{0.69''} $$</p>
<p>Because both the Dawes limit ($0.58''$) and Rayleigh limit ($0.69''$) are more than three times smaller than $\\rho = 2.30''$, and $M_2 = 267\\times$ remains well within the $400\\times$ useful limit, <strong>$\\epsilon^1$ Lyrae is cleanly resolved</strong>.</p>`
    },

    // Day 41 — 28.11.2026 (2026-W48)
    "2026-11-28": {
        type: "potd",
        date: "2026-11-28",
        startDate: "2026-11-28",
        endDate: "2026-11-28",
        isoWeek: "2026-W48",
        monthKey: "2026-11",
        uniqueId: "potd_2026_11_28",
        dayNumber: 41,
        scheduledDate: "28.11.2026",
        points: 10.0,
        title: "Detached Eclipsing Double-Lined Binary: Extracting Masses, Radii, and Distance",
        author: "Matei",
        module: "D2 · Data Analysis: Full Data Sets",
        difficultyClass: "hard",
        difficultyText: "6.2 / 10.0",
        description: `<p>Photometric ($V$-band) and high-resolution spectroscopic monitoring of a detached, edge-on ($i = 90.0^\\circ$) eclipsing double-lined spectroscopic binary (components $A$ and $B$, with $R_A > R_B$) yields the two observational datasets below. Both eclipses show flat-bottomed minima, and interstellar extinction is negligible ($A_V = 0$).</p>
<table style="width:100%; border-collapse:collapse; margin-top:14px; margin-bottom:14px; font-family:var(--font-mono); font-size:0.82rem;">
    <thead>
        <tr style="border-bottom:1px solid var(--border-light); color:var(--accent-blue); text-align:left;">
            <th style="padding:8px;">Table 1: Light-Curve Event</th>
            <th style="padding:8px;">HJD $-\\ 2461000.0$ (days)</th>
            <th style="padding:8px;">Apparent $V$ (mag)</th>
        </tr>
    </thead>
    <tbody>
        <tr style="border-bottom:1px solid var(--border-subtle);"><td style="padding:8px;">Out-of-eclipse baseline ($V_0$)</td><td style="padding:8px;">—</td><td style="padding:8px;">8.400</td></tr>
        <tr style="border-bottom:1px solid var(--border-subtle);"><td style="padding:8px;">Primary Eclipse #1 — 1st contact ($t_1$)</td><td style="padding:8px;">10.3700</td><td style="padding:8px;">8.400</td></tr>
        <tr style="border-bottom:1px solid var(--border-subtle);"><td style="padding:8px;">Primary Eclipse #1 — 2nd contact ($t_2$)</td><td style="padding:8px;">10.4675</td><td style="padding:8px;">8.806</td></tr>
        <tr style="border-bottom:1px solid var(--border-subtle);"><td style="padding:8px;">Primary Eclipse #1 — 3rd contact ($t_3$)</td><td style="padding:8px;">10.5325</td><td style="padding:8px;">8.806</td></tr>
        <tr style="border-bottom:1px solid var(--border-subtle);"><td style="padding:8px;">Primary Eclipse #1 — 4th contact ($t_4$)</td><td style="padding:8px;">10.6300</td><td style="padding:8px;">8.400</td></tr>
        <tr style="border-bottom:1px solid var(--border-subtle);"><td style="padding:8px;">Secondary Eclipse — Mid-minimum ($V_2$)</td><td style="padding:8px;">12.5000</td><td style="padding:8px;">8.548</td></tr>
        <tr><td style="padding:8px;">Primary Eclipse #2 — Mid-minimum ($V_1$)</td><td style="padding:8px;">14.5000</td><td style="padding:8px;">8.806</td></tr>
    </tbody>
</table>
<table style="width:100%; border-collapse:collapse; margin-top:10px; margin-bottom:14px; font-family:var(--font-mono); font-size:0.82rem;">
    <thead>
        <tr style="border-bottom:1px solid var(--border-light); color:var(--accent-blue); text-align:left;">
            <th style="padding:8px;">Table 2: Orbital Phase $\\varphi$</th>
            <th style="padding:8px;">$v_{r,A}$ ($\\mathrm{km\\,s^{-1}}$)</th>
            <th style="padding:8px;">$v_{r,B}$ ($\\mathrm{km\\,s^{-1}}$)</th>
        </tr>
    </thead>
    <tbody>
        <tr style="border-bottom:1px solid var(--border-subtle);"><td style="padding:8px;">$0.00$ (Primary mid-eclipse)</td><td style="padding:8px;">$-24.0$</td><td style="padding:8px;">$-24.0$</td></tr>
        <tr style="border-bottom:1px solid var(--border-subtle);"><td style="padding:8px;">$0.25$ (First quadrature)</td><td style="padding:8px;">$-96.0$</td><td style="padding:8px;">$+84.0$</td></tr>
        <tr style="border-bottom:1px solid var(--border-subtle);"><td style="padding:8px;">$0.50$ (Secondary mid-eclipse)</td><td style="padding:8px;">$-24.0$</td><td style="padding:8px;">$-24.0$</td></tr>
        <tr><td style="padding:8px;">$0.75$ (Second quadrature)</td><td style="padding:8px;">$+48.0$</td><td style="padding:8px;">$-132.0$</td></tr>
    </tbody>
</table>
<p>Use $G = 6.674 \\times 10^{-11}\\ \\mathrm{m^3\\,kg^{-1}\\,s^{-2}}$, $\\sigma_{\\mathrm{SB}} = 5.6704 \\times 10^{-8}\\ \\mathrm{W\\,m^{-2}\\,K^{-4}}$, $M_\\odot = 1.989 \\times 10^{30}\\text{ kg}$, $R_\\odot = 6.957 \\times 10^8\\text{ m}$, $L_\\odot = 3.828 \\times 10^{26}\\text{ W}$, and $M_{\\mathrm{bol},\\odot} = 4.74\\text{ mag}$.</p>
<img src="assets/img/figures/potd/potd_2026_11_28_desc.svg" alt="POTD Day 41 — Edge-On Detached Eclipsing Binary Contact Geometry" class="user-diagram" onclick="window.openImageModal(this)">
<ol type="a" style="padding-left: 20px; line-height: 1.8;">
    <li>From Table 1, determine the orbital period $P$ (in days) and verify that the orbit is circular. From Table 2, determine the systemic velocity $\\gamma$ and the radial-velocity semi-amplitudes $K_A$ and $K_B$ (in $\\mathrm{km\\,s^{-1}}$), then calculate the orbital separation $a$ (in $R_\\odot$) and individual stellar masses $M_A$ and $M_B$ (in $M_\\odot$). <em>(3.0 points)</em></li>
    <li>Using the four contact times of Primary Eclipse #1 (full duration $D = t_4 - t_1$ and flat-bottom duration $d = t_3 - t_2$) together with the exact edge-on circular relations $R_A + R_B = a\\sin\\!\\left(\\frac{\\pi D}{P}\\right)$ and $R_A - R_B = a\\sin\\!\\left(\\frac{\\pi d}{P}\\right)$, calculate the stellar radii $R_A$ and $R_B$ (in $R_\\odot$) and the radius ratio $k = R_B / R_A$. <em>(2.5 points)</em></li>
    <li>From the eclipse depths ($V_0, V_1, V_2$), calculate the fractional flux drops $\\Delta f_1$ and $\\Delta f_2$. Prove quantitatively—using both the photometric identity and the radial-velocity signs at $\\varphi = 0.25$—whether the primary eclipse is an annular transit of star $B$ across star $A$ or a total occultation of star $B$ behind star $A$. Hence find the luminosity ratio $L_{V,B}/L_{V,A}$, the surface-brightness ratio $J_{V,A}/J_{V,B}$, and the effective temperature $T_B$ given $T_A = 6500\\text{ K}$ (assuming $J_A/J_B \\simeq (T_A/T_B)^4$). <em>(2.5 points)</em></li>
    <li>Given the bolometric correction $\\mathrm{BC}_A = -0.04\\text{ mag}$ for star $A$, calculate its bolometric luminosity $L_A$ (in $L_\\odot$), its absolute visual magnitude $M_{V,A}$, the combined out-of-eclipse absolute visual magnitude $M_{V,\\mathrm{tot}}$, and the distance $d_{\\mathrm{sys}}$ to the binary system (in $\\text{pc}$). <em>(2.0 points)</em></li>
</ol>`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 16px;">Concept: Joint SB2 radial-velocity and eclipsing light-curve inversion for absolute stellar masses, radii, temperatures, and primary distance determination.</p>

<img src="assets/img/figures/potd/potd_2026_11_28_sol.svg" alt="POTD Day 41 Solution — SB2 Radial Velocities &amp; Detached Eclipsing Light Curve" class="user-diagram" onclick="window.openImageModal(this)">

<p><strong>(a) Orbital Period, Systemic Velocity, Separation &amp; Masses (3.0 points):</strong><br>
Primary Eclipse #1 is centered at $t_{\\mathrm{mid},1} = \\frac{1}{2}(t_1 + t_4) = \\frac{1}{2}(10.3700 + 10.6300) = 10.5000\\text{ d}$. Since Primary Eclipse #2 occurs at $14.5000\\text{ d}$:</p>
<p>$$ P = 14.5000 - 10.5000 = \\mathbf{4.0000\\text{ days}} \\quad (3.4560 \\times 10^5\\text{ s}) $$</p>
<p>The secondary minimum occurs at $12.5000\\text{ d}$, exactly at phase $\\varphi = (12.5000 - 10.5000)/4.0000 = 0.5000$, and the quadrature velocities are symmetric around conjunction—confirming a circular orbit ($e = 0$).</p>
<p>From Table 2, both stars share the systemic velocity $\\gamma = \\mathbf{-24.0\\ \\mathrm{km\\,s^{-1}}}$, with semi-amplitudes:</p>
<p>$$ K_A = \\frac{48.0 - (-96.0)}{2} = \\mathbf{72.0\\ \\mathrm{km\\,s^{-1}}}, \\qquad K_B = \\frac{84.0 - (-132.0)}{2} = \\mathbf{108.0\\ \\mathrm{km\\,s^{-1}}} $$</p>
<p>For $i = 90.0^\\circ$ and $e = 0$, the orbital separation and total mass are:</p>
<p>$$ a = \\frac{(K_A + K_B)P}{2\\pi} = \\frac{(1.800 \\times 10^5\\ \\mathrm{m\\,s^{-1}})(3.4560 \\times 10^5\\text{ s})}{2\\pi} = 9.901 \\times 10^9\\text{ m} = \\mathbf{14.23\\,R_\\odot} $$</p>
<p>$$ M_{\\mathrm{tot}} = M_A + M_B = \\frac{4\\pi^2 a^3}{G P^2} = \\frac{4\\pi^2 (9.9007 \\times 10^9)^3}{(6.674 \\times 10^{-11})(3.4560 \\times 10^5)^2} = 4.806 \\times 10^{30}\\text{ kg} = 2.417\\,M_\\odot $$</p>
<p>Using $M_A / M_B = K_B / K_A = 108.0 / 72.0 = 1.500$:</p>
<p>$$ M_A = \\frac{108.0}{180.0}(2.4165\\,M_\\odot) = \\mathbf{1.450\\,M_\\odot}, \\qquad M_B = \\frac{72.0}{180.0}(2.4165\\,M_\\odot) = \\mathbf{0.967\\,M_\\odot} $$</p>

<p><strong>(b) Stellar Radii $R_A$, $R_B$ &amp; Radius Ratio $k$ (2.5 points):</strong><br>
From Table 1, $D = t_4 - t_1 = 10.6300 - 10.3700 = 0.2600\\text{ d}$ and $d = t_3 - t_2 = 10.5325 - 10.4675 = 0.0650\\text{ d}$:</p>
<p>$$ R_A + R_B = a\\sin\\!\\left(\\frac{\\pi \\times 0.2600}{4.0000}\\right) = 14.231\\,R_\\odot \\times 0.20279 = 2.886\\,R_\\odot $$</p>
<p>$$ R_A - R_B = a\\sin\\!\\left(\\frac{\\pi \\times 0.0650}{4.0000}\\right) = 14.231\\,R_\\odot \\times 0.05103 = 0.726\\,R_\\odot $$</p>
<p>Adding and subtracting these two equations gives:</p>
<p>$$ R_A = \\mathbf{1.806\\,R_\\odot}, \\qquad R_B = \\mathbf{1.080\\,R_\\odot}, \\qquad k = \\frac{R_B}{R_A} = \\mathbf{0.598} $$</p>

<p><strong>(c) Eclipse Geometry, Luminosity Ratio &amp; Effective Temperature $T_B$ (2.5 points):</strong><br>
Converting the magnitude drops $\\Delta V_1 = 8.806 - 8.400 = 0.406\\text{ mag}$ and $\\Delta V_2 = 8.548 - 8.400 = 0.148\\text{ mag}$ into fractional flux drops $\\Delta f = 1 - 10^{-0.4\\Delta V}$:</p>
<p>$$ \\Delta f_1 = 1 - 10^{-0.4(0.406)} = \\mathbf{0.3120}, \\qquad \\Delta f_2 = 1 - 10^{-0.4(0.148)} = \\mathbf{0.1274} $$</p>
<p>In a total occultation of the smaller star $B$, $\\Delta f_{\\mathrm{occ}} = \\frac{L_B}{L_A + L_B}$, while in an annular transit of $B$ across $A$, $\\Delta f_{\\mathrm{tr}} = \\frac{L_A}{L_A + L_B}k^2 = (1 - \\Delta f_{\\mathrm{occ}})k^2$. Testing $\\Delta f_2 = \\Delta f_{\\mathrm{occ}}$ gives $(1 - 0.1274)(0.5979)^2 = 0.3119 \\approx \\Delta f_1 = 0.3120$ (whereas testing $\\Delta f_1 = \\Delta f_{\\mathrm{occ}}$ would predict $\\Delta f_2 = 0.246 \\neq 0.127$). Independently, at $\\varphi = 0.25$ immediately after primary eclipse, star $B$ is receding ($v_{r,B} = +84.0 > \\gamma$) while star $A$ is approaching ($v_{r,A} = -96.0 < \\gamma$), proving star $B$ was closest to Earth at $\\varphi = 0.00$. Thus, the <strong>primary eclipse is an annular transit of $B$ across $A$</strong> and the <strong>secondary eclipse is a total occultation of $B$ behind $A$</strong>.</p>
<p>Hence:</p>
<p>$$ \\frac{L_{V,B}}{L_{V,A}} = \\frac{\\Delta f_2}{1 - \\Delta f_2} = \\frac{0.1274}{0.8726} = \\mathbf{0.1460} $$</p>
<p>Because the eclipsed projected area is $\\pi R_B^2$ in both eclipses, $\\frac{\\Delta f_1}{\\Delta f_2} = \\frac{J_{V,A}}{J_{V,B}}$:</p>
<p>$$ \\frac{J_{V,A}}{J_{V,B}} = \\frac{0.3120}{0.1274} = \\mathbf{2.448}, \\qquad T_B = T_A\\left(\\frac{J_{V,A}}{J_{V,B}}\\right)^{-1/4} = 6500\\,(2.448)^{-1/4} \\approx \\mathbf{5200\\text{ K}} \\quad (5196\\text{ K}) $$</p>

<p><strong>(d) Luminosity $L_A$, Absolute Visual Magnitudes &amp; Distance $d_{\\mathrm{sys}}$ (2.0 points):</strong><br>
By the Stefan–Boltzmann law for star $A$ ($R_A = 1.806\\,R_\\odot = 1.2565 \\times 10^9\\text{ m}$, $T_A = 6500\\text{ K}$):</p>
<p>$$ L_A = 4\\pi R_A^2 \\sigma_{\\mathrm{SB}} T_A^4 = 2.008 \\times 10^{27}\\text{ W} = \\mathbf{5.246\\,L_\\odot} $$</p>
<p>$$ M_{\\mathrm{bol},A} = 4.74 - 2.5\\log_{10}(5.246) = 2.940\\text{ mag} \\implies M_{V,A} = M_{\\mathrm{bol},A} - \\mathrm{BC}_A = 2.940 - (-0.04) = \\mathbf{2.980\\text{ mag}} $$</p>
<p>$$ M_{V,\\mathrm{tot}} = M_{V,A} - 2.5\\log_{10}\\!\\left(1 + \\frac{L_{V,B}}{L_{V,A}}\\right) = 2.980 - 2.5\\log_{10}(1.1460) = \\mathbf{2.832\\text{ mag}} $$</p>
<p>Because only star $A$ is visible during secondary totality ($V_A = V_2 = 8.548\\text{ mag}$), both $V_2 - M_{V,A}$ and $V_0 - M_{V,\\mathrm{tot}}$ yield the exact same distance modulus $\\mu = 8.548 - 2.980 = 5.568\\text{ mag}$:</p>
<p>$$ d_{\\mathrm{sys}} = 10^{(\\mu + 5)/5}\\text{ pc} = 10^{2.1136}\\text{ pc} \\approx \\mathbf{130\\text{ pc}} \\quad (129.9\\text{ pc}) $$</p>`
    },

    // Day 42 — 29.11.2026 (2026-W48)
    "2026-11-29": {
        type: "potd",
        date: "2026-11-29",
        startDate: "2026-11-29",
        endDate: "2026-11-29",
        isoWeek: "2026-W48",
        monthKey: "2026-11",
        uniqueId: "potd_2026_11_29",
        dayNumber: 42,
        scheduledDate: "29.11.2026",
        points: 10.0,
        title: "Flat ΛCDM Cosmology: Acceleration Epoch, Lookback Time, and High-Redshift Supernova Dimming",
        author: "Matei",
        module: "T12 & T7 · Cosmology & Type Ia Supernovae",
        difficultyClass: "hard",
        difficultyText: "5.8 / 10.0",
        description: `<p>Consider a spatially flat $\\Lambda$CDM universe with present Hubble constant $H_0 = 70.0\\ \\mathrm{km\\,s^{-1}\\,Mpc^{-1}}$, non-relativistic matter density parameter $\\Omega_{m,0} = 0.300$, cosmological constant density parameter $\\Omega_{\\Lambda,0} = 0.700$, and negligible radiation ($\\Omega_{r,0} \\approx 0$). Use $c = 2.998 \\times 10^8\\ \\mathrm{m\\,s^{-1}}$, $G = 6.674 \\times 10^{-11}\\ \\mathrm{m^3\\,kg^{-1}\\,s^{-2}}$, $1\\text{ Mpc} = 3.086 \\times 10^{22}\\text{ m}$, and $1\\text{ Gyr} = 3.15576 \\times 10^{16}\\text{ s}$.</p>
<ol type="a" style="padding-left: 20px; line-height: 1.8;">
    <li>Starting from the Friedmann equations $H^2(z) = H_0^2\\left[\\Omega_{m,0}(1+z)^3 + \\Omega_{\\Lambda,0}\\right]$ and $\\frac{\\ddot{a}}{a} = -\\frac{4\\pi G}{3}(\\rho + 3P/c^2)$ (with $P_m = 0$ and $P_\\Lambda = -\\rho_\\Lambda c^2$), derive the redshift-dependent deceleration parameter $q(z) = -\\frac{\\ddot{a}a}{\\dot{a}^2}$ in terms of $\\Omega_{m,0}$, $\\Omega_{\\Lambda,0}$, and $z$. Calculate its present value $q_0$ and the transition redshift $z_t$ at which cosmic expansion switched from deceleration to acceleration. <em>(2.5 points)</em></li>
    <li>At redshift $z = 1.00$, calculate the Hubble parameter $H(z)$ (in $\\mathrm{km\\,s^{-1}\\,Mpc^{-1}}$), the critical density $\\rho_c(z) = \\frac{3 H^2(z)}{8\\pi G}$ (in $\\mathrm{kg\\,m^{-3}}$), and the matter-to-dark-energy density ratio $\\rho_m(z)/\\rho_\\Lambda$. Also determine the redshift $z_{\\mathrm{eq},\\Lambda}$ of matter–dark-energy equality ($\\rho_m = \\rho_\\Lambda$). <em>(2.5 points)</em></li>
    <li>In a flat $\\Lambda$CDM universe, the cosmic age as a function of scale factor $a = (1+z)^{-1}$ has the closed-form solution:
    $$ t(a) = \\frac{2}{3 H_0 \\sqrt{\\Omega_{\\Lambda,0}}}\\,\\mathrm{arsinh}\\!\\left(\\sqrt{\\frac{\\Omega_{\\Lambda,0}}{\\Omega_{m,0}}}\\,a^{3/2}\\right) $$
    Calculate the Hubble time $H_0^{-1}$, the present age of the universe $t_0$, the cosmic age $t(z=1.00)$ when light from a $z = 1.00$ supernova was emitted, and the lookback time $t_L(z=1.00)$ (all in $\\text{Gyr}$). <em>(2.5 points)</em></li>
    <li>A Type Ia supernova of peak absolute magnitude $M_B = -19.30\\text{ mag}$ explodes at $z = 1.00$ in a host galaxy of physical diameter $L = 20.0\\text{ kpc}$. Given the numerical comoving integral $\\int_0^{1.00} \\frac{dz'}{\\sqrt{0.300(1+z')^3 + 0.700}} = 0.7714$, calculate the comoving distance $d_C$, luminosity distance $d_L$, and angular-diameter distance $d_A$ (all in $\\text{Mpc}$), the apparent magnitude $m_B$ of the supernova (neglecting extinction and $K$-correction), and the observed angular diameter $\\theta$ of the host galaxy (in arcseconds). Finally, compute the apparent magnitude $m_{B,\\mathrm{EdS}}$ the same supernova would have in a flat matter-only Einstein–de Sitter universe ($\\Omega_{m,0} = 1, \\Omega_{\\Lambda,0} = 0$, where $d_C = \\frac{2c}{H_0}\\left[1 - (1+z)^{-1/2}\\right]$) and the resulting supernova dimming $\\Delta m_B = m_B - m_{B,\\mathrm{EdS}}$. <em>(2.5 points)</em></li>
</ol>`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 16px;">Concept: Flat $\\Lambda$CDM dynamics, deceleration-to-acceleration transition, closed-form cosmic lookback time, cosmological distances, and Type Ia supernova dimming.</p>

<img src="assets/img/figures/potd/potd_2026_11_29_sol.svg" alt="POTD Day 42 Solution — Flat ΛCDM Acceleration Epoch &amp; Lookback Time" class="user-diagram" onclick="window.openImageModal(this)">

<p><strong>(a) Deceleration Parameter $q(z)$, Present Value $q_0$ &amp; Transition Redshift $z_t$ (2.5 points):</strong><br>
Substituting $\\rho_m(z) = \\rho_{c,0}\\Omega_{m,0}(1+z)^3$, $\\rho_\\Lambda = \\rho_{c,0}\\Omega_{\\Lambda,0}$, $P_m = 0$, $P_\\Lambda = -\\rho_\\Lambda c^2$, and $\\frac{8\\pi G \\rho_{c,0}}{3} = H_0^2$ into the acceleration equation yields:</p>
<p>$$ \\frac{\\ddot{a}}{a} = -\\frac{4\\pi G}{3}\\left(\\rho_m - 2\\rho_\\Lambda\\right) = H_0^2\\left[\\Omega_{\\Lambda,0} - \\frac{1}{2}\\Omega_{m,0}(1+z)^3\\right] $$</p>
<p>Dividing $-\\ddot{a}/a$ by $H^2(z) = H_0^2\\left[\\Omega_{m,0}(1+z)^3 + \\Omega_{\\Lambda,0}\\right]$ gives:</p>
<p>$$ q(z) = \\mathbf{\\frac{\\frac{1}{2}\\Omega_{m,0}(1+z)^3 - \\Omega_{\\Lambda,0}}{\\Omega_{m,0}(1+z)^3 + \\Omega_{\\Lambda,0}}} $$</p>
<p>At $z = 0$ (where $\\Omega_{m,0} + \\Omega_{\\Lambda,0} = 1$): $q_0 = \\frac{1}{2}(0.300) - 0.700 = \\mathbf{-0.550}$ (accelerating today). Setting $q(z_t) = 0$:</p>
<p>$$ \\frac{1}{2}\\Omega_{m,0}(1+z_t)^3 = \\Omega_{\\Lambda,0} \\implies z_t = \\left(\\frac{2\\Omega_{\\Lambda,0}}{\\Omega_{m,0}}\\right)^{1/3} - 1 = \\left(\\frac{1.400}{0.300}\\right)^{1/3} - 1 \\approx \\mathbf{0.671} $$</p>

<p><strong>(b) Hubble Parameter, Critical Density &amp; Matter–Dark-Energy Ratio at $z = 1.00$ (2.5 points):</strong><br>
With $H_0 = \\frac{7.00 \\times 10^4\\ \\mathrm{m\\,s^{-1}}}{3.086 \\times 10^{22}\\text{ m}} = 2.2683 \\times 10^{-18}\\ \\mathrm{s^{-1}}$ and $E(1) = \\sqrt{0.300(2)^3 + 0.700} = \\sqrt{3.100} = 1.76068$:</p>
<p>$$ H(1.00) = H_0 E(1) = 70.0 \\times 1.76068 = \\mathbf{123.2\\ \\mathrm{km\\,s^{-1}\\,Mpc^{-1}}} \\quad (3.994 \\times 10^{-18}\\ \\mathrm{s^{-1}}) $$</p>
<p>$$ \\rho_c(1.00) = \\frac{3 H^2(1.00)}{8\\pi G} = \\frac{3(3.9938 \\times 10^{-18})^2}{8\\pi(6.674 \\times 10^{-11})} \\approx \\mathbf{2.85 \\times 10^{-26}\\ \\mathrm{kg\\,m^{-3}}} $$</p>
<p>$$ \\frac{\\rho_m(1.00)}{\\rho_\\Lambda} = \\frac{\\Omega_{m,0}}{\\Omega_{\\Lambda,0}}(1 + 1.00)^3 = \\frac{0.300}{0.700}(8) = \\mathbf{3.43} $$</p>
<p>Matter–dark-energy equality ($\\rho_m = \\rho_\\Lambda$) occurred at:</p>
<p>$$ z_{\\mathrm{eq},\\Lambda} = \\left(\\frac{\\Omega_{\\Lambda,0}}{\\Omega_{m,0}}\\right)^{1/3} - 1 = \\left(\\frac{0.700}{0.300}\\right)^{1/3} - 1 \\approx \\mathbf{0.326} $$</p>

<p><strong>(c) Cosmic Age &amp; Lookback Time at $z = 1.00$ (2.5 points):</strong><br>
The Hubble time is $H_0^{-1} = (2.2683 \\times 10^{-18}\\ \\mathrm{s^{-1}})^{-1} = 4.4086 \\times 10^{17}\\text{ s} = \\mathbf{13.97\\text{ Gyr}}$, and the prefactor is $\\frac{2 H_0^{-1}}{3\\sqrt{0.700}} = 11.131\\text{ Gyr}$. With $\\sqrt{\\Omega_{\\Lambda,0}/\\Omega_{m,0}} = \\sqrt{7/3} = 1.5275$:</p>
<p>$$ t_0 = t(a = 1) = (11.131\\text{ Gyr})\\,\\mathrm{arsinh}(1.5275) = (11.131)(1.2099) \\approx \\mathbf{13.47\\text{ Gyr}} $$</p>
<p>$$ t(z = 1.00) = t(a = 0.5) = (11.131\\text{ Gyr})\\,\\mathrm{arsinh}\\!\\left(1.5275 \\times 0.5^{3/2}\\right) = (11.131)\\,\\mathrm{arsinh}(0.5401) = (11.131)(0.5168) \\approx \\mathbf{5.75\\text{ Gyr}} $$</p>
<p>$$ t_L(z = 1.00) = t_0 - t(z = 1.00) = 13.468 - 5.752 \\approx \\mathbf{7.72\\text{ Gyr}} $$</p>

<p><strong>(d) Cosmological Distances, Host Galaxy Angular Size &amp; Supernova Dimming (2.5 points):</strong><br>
The Hubble distance is $d_H = c/H_0 = 2.998 \\times 10^5 / 70.0 = 4282.9\\text{ Mpc}$. For a flat universe ($k = 0$) at $z = 1.00$:</p>
<p>$$ d_C = d_H \\times 0.7714 = \\mathbf{3304\\text{ Mpc}}, \\qquad d_L = (1+z)d_C = \\mathbf{6608\\text{ Mpc}}, \\qquad d_A = \\frac{d_C}{1+z} = \\mathbf{1652\\text{ Mpc}} $$</p>
<p>The supernova's apparent $B$-band magnitude and the host galaxy's angular diameter ($L = 0.0200\\text{ Mpc}$) are:</p>
<p>$$ m_B = M_B + 5\\log_{10}\\!\\left(\\frac{d_L}{10\\text{ pc}}\\right) = -19.30 + 5\\log_{10}(6.6076 \\times 10^8) = -19.30 + 44.100 = \\mathbf{24.80\\text{ mag}} $$</p>
<p>$$ \\theta = \\frac{L}{d_A} = \\frac{0.0200\\text{ Mpc}}{1651.9\\text{ Mpc}} \\times 206265'' \\approx \\mathbf{2.50''} $$</p>
<p>In a flat Einstein–de Sitter universe ($\\Omega_{m,0} = 1,\\ \\Omega_{\\Lambda,0} = 0$) at $z = 1.00$:</p>
<p>$$ d_{C,\\mathrm{EdS}} = 2 d_H\\left(1 - 2^{-1/2}\\right) = 2508.8\\text{ Mpc} \\implies d_{L,\\mathrm{EdS}} = 5017.7\\text{ Mpc} $$</p>
<p>$$ m_{B,\\mathrm{EdS}} = -19.30 + 5\\log_{10}(5.0177 \\times 10^8) = \\mathbf{24.20\\text{ mag}} $$</p>
<p>$$ \\Delta m_B = m_B - m_{B,\\mathrm{EdS}} = 24.800 - 24.203 \\approx \\mathbf{+0.60\\text{ mag}} $$</p>
<p>Thus, dark-energy-driven acceleration makes a $z = 1.00$ Type Ia supernova appear $0.60\\text{ mag}$ fainter (a factor of $1.73$ dimmer, or $42\\%$ lower in observed flux) than in a decelerating matter-only Einstein–de Sitter cosmology.</p>`
    },

    // Day 43 — 30.11.2026 (2026-W49)
    "2026-11-30": {
        type: "potd",
        date: "2026-11-30",
        startDate: "2026-11-30",
        endDate: "2026-11-30",
        isoWeek: "2026-W49",
        monthKey: "2026-11",
        uniqueId: "potd_2026_11_30",
        dayNumber: 43,
        scheduledDate: "30.11.2026",
        points: 10.0,
        title: "Star Formation and IMF Evolution in a Galaxy",
        author: "Kerem Karagöl",
        module: "T6 & T11 · Star Formation, IMF & Galactic Evolution",
        difficultyClass: "easy",
        difficultyText: "3.0 / 10.0",
        description: `<p>Consider a gas-rich galaxy with an initial gas mass of $M_{g,0} = 5 \\times 10^9\\,M_\\odot$. The galaxy follows a linear star formation law:</p>
<p>$$ \\mathrm{SFR}(t) = \\varepsilon M_g(t), \\qquad \\varepsilon = 0.4\\ \\mathrm{Gyr^{-1}} $$</p>
<p>A fraction $R = 0.30$ of the stellar mass formed is instantaneously returned to the interstellar medium. The galaxy is assumed to be a closed system, with no external gas accretion or galactic outflows.</p>
<p>The stellar initial mass function (IMF) follows a Salpeter distribution:</p>
<p>$$ \\frac{dN}{dm} = C m^{-2.35}, \\qquad 0.1 \\le m \\le 100 $$</p>
<p>where $m = M/M_\\odot$ is the dimensionless stellar mass and $C$ is the IMF normalization constant. Only stars with $m \\ge 20$ produce significant ionizing radiation, with ionizing photon production rate approximated by $q(m) = 10^{44} m^3\\ \\mathrm{s^{-1}}$. Assume that each star produces ionizing photons at a constant rate throughout its main-sequence lifetime $\\tau(m) = 10\\text{ Gyr}\\,m^{-2.5}$ and produces none after leaving the main sequence.</p>
<p>At the beginning of a $10\\text{ Myr}$ star formation episode, the galaxy has the initial gas mass specified above. During this short interval, the SFR may be treated as approximately constant, and the resulting stellar population is approximated as a single instantaneous burst of mass $M_{\\mathrm{burst}} \\simeq \\mathrm{SFR}(0) \\times 10\\text{ Myr}$, after which star formation ceases completely.</p>
<p>Assume the interstellar gas is ionization-bounded (all ionizing photons are absorbed by hydrogen; neglect dust absorption and photon escape). Under Case B recombination conditions, each absorbed ionizing photon produces on average $0.45$ H$\\alpha$ photons at wavelength $\\lambda_{\\mathrm{H}\\alpha} = 656.3\\text{ nm}$. Use $h = 6.62607015 \\times 10^{-34}\\ \\mathrm{J\\,s}$ and $c = 2.99792458 \\times 10^8\\ \\mathrm{m\\,s^{-1}}$.</p>
<ol type="a" style="padding-left: 20px; line-height: 1.8;">
    <li>Starting from the gas consumption equation $\\frac{dM_g}{dt} = -(1 - R)\\,\\mathrm{SFR}(t)$, derive the time-dependent gas mass $M_g(t)$ and star formation rate $\\mathrm{SFR}(t)$, and calculate the gas depletion half-time $t_{1/2}$. Also determine the fractional change in the SFR during the $10\\text{ Myr}$ episode and justify the constant-SFR approximation. <em>(2.0 points)</em></li>
    <li>Calculate the total stellar mass $M_{\\mathrm{burst}}$ formed during the $10\\text{ Myr}$ episode, and determine the IMF normalization constant $C$ from $M_\\odot C \\int_{0.1}^{100} m^{-1.35}\\,dm = M_{\\mathrm{burst}}$. Then calculate: (i) the total expected number of stars $N_{\\mathrm{tot}}$, (ii) the expected number of stars with $m \\ge 20$, (iii) the fraction of stars with $m \\ge 20$ by number, and (iv) the fraction of total stellar mass contained in stars with $m \\ge 20$. <em>(3.0 points)</em></li>
    <li>Calculate the initial ionizing photon production rate $Q(0) = C \\int_{20}^{100} q(m) m^{-2.35}\\,dm$. After star formation stops, find the critical stellar mass $m_{\\mathrm{crit}}$ whose main-sequence lifetime is exactly $5\\text{ Myr}$, identify the surviving ionizing mass interval, calculate $Q(5\\text{ Myr})$ and the ratio $Q(5\\text{ Myr})/Q(0)$, and explain why the most massive stars do not necessarily dominate the ionizing radiation at later times. <em>(2.5 points)</em></li>
    <li>Using the Case B recombination approximation $L_{\\mathrm{H}\\alpha} = 0.45\\,Q\\frac{hc}{\\lambda_{\\mathrm{H}\\alpha}}$, calculate the initial and $5\\text{ Myr}$ H$\\alpha$ luminosities in both $\\text{W}$ and $\\mathrm{erg\\,s^{-1}}$. Finally, explain why H$\\alpha$ is a tracer of recent star formation rather than long-term star formation history, comparing a continuously star-forming galaxy with a suddenly quenched population. <em>(2.5 points)</em></li>
</ol>`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 16px;">Concept: Closed-box gas depletion, Salpeter IMF integration, massive-star ionizing photon evolution, and Case B H$\\alpha$ star-formation tracing.</p>

<img src="assets/img/figures/potd/potd_2026_11_30_sol.svg" alt="POTD Day 43 Solution — Closed-Box Gas Depletion &amp; Salpeter IMF" class="user-diagram" onclick="window.openImageModal(this)">

<p><strong>(a) Evolution of Gas Mass &amp; Star Formation Rate (2.0 points):</strong><br>
Substituting $\\mathrm{SFR}(t) = \\varepsilon M_g(t)$ with $R = 0.30$ and $\\varepsilon = 0.4\\ \\mathrm{Gyr^{-1}}$ into $\\frac{dM_g}{dt} = -(1 - R)\\,\\mathrm{SFR}(t)$:</p>
<p>$$ \\frac{dM_g}{dt} = -(1 - R)\\varepsilon M_g = -(0.70)(0.4) M_g = -0.28 M_g \\implies M_g(t) = \\mathbf{5 \\times 10^9 e^{-0.28 t}\\,M_\\odot} \\quad (t\\text{ in Gyr}) $$</p>
<p>The star formation rate is $\\mathrm{SFR}(t) = 0.4 M_g(t) = 2.0 \\times 10^9 e^{-0.28 t}\\,M_\\odot\\,\\mathrm{Gyr^{-1}}$, or converting $\\text{Gyr}$ to $\\text{yr}$:</p>
<p>$$ \\mathrm{SFR}(t) = \\mathbf{2.0\\,e^{-0.28 t}\\,M_\\odot\\,\\mathrm{yr^{-1}}} $$</p>
<p>Setting $M_g(t_{1/2}) = \\frac{1}{2} M_{g,0}$ yields the gas depletion half-time:</p>
<p>$$ e^{-0.28 t_{1/2}} = \\frac{1}{2} \\implies t_{1/2} = \\frac{\\ln 2}{0.28} \\approx \\mathbf{2.476\\text{ Gyr}} $$</p>
<p>Over $10\\text{ Myr} = 0.01\\text{ Gyr}$, $\\frac{\\mathrm{SFR}(0.01)}{\\mathrm{SFR}(0)} = e^{-0.28(0.01)} = e^{-0.0028} = 0.997204$, so the fractional decrease is:</p>
<p>$$ \\frac{\\Delta\\mathrm{SFR}}{\\mathrm{SFR}(0)} = 1 - 0.997204 = \\mathbf{0.002796} = \\mathbf{0.2796\\%} $$</p>
<p>Because the SFR decreases by only $\\approx 0.28\\%$ over $10\\text{ Myr}$, treating it as constant during the burst is an excellent approximation.</p>

<p><strong>(b) Burst Stellar Mass &amp; Salpeter IMF Normalization (3.0 points):</strong><br>
With $\\mathrm{SFR}(0) = 2.0\\,M_\\odot\\,\\mathrm{yr^{-1}}$, the total stellar mass formed in $10\\text{ Myr} = 10^7\\text{ yr}$ is $M_{\\mathrm{burst}} = \\mathbf{2.0 \\times 10^7\\,M_\\odot}$. Evaluating the mass integral:</p>
<p>$$ I_M = \\int_{0.1}^{100} m^{-1.35}\\,dm = \\frac{0.1^{-0.35} - 100^{-0.35}}{0.35} = 5.82627 \\implies C = \\frac{2.0 \\times 10^7}{5.82627} = \\mathbf{3.4327 \\times 10^6} $$</p>
<ul>
    <li><strong>(i) Total number of stars:</strong> $\\int_{0.1}^{100} m^{-2.35}\\,dm = \\frac{0.1^{-1.35} - 100^{-1.35}}{1.35} = 16.58164$, so $N_{\\mathrm{tot}} = C(16.58164) \\approx \\mathbf{5.692 \\times 10^7}$.</li>
    <li><strong>(ii) Stars with $m \\ge 20$:</strong> $\\int_{20}^{100} m^{-2.35}\\,dm = \\frac{20^{-1.35} - 100^{-1.35}}{1.35} = 0.0115021$, so $N_{m \\ge 20} = C(0.0115021) \\approx \\mathbf{3.948 \\times 10^4}$.</li>
    <li><strong>(iii) Number fraction ($m \\ge 20$):</strong> $f_N = \\frac{0.0115021}{16.58164} = \\mathbf{6.9366 \\times 10^{-4}} = \\mathbf{0.06937\\%}$.</li>
    <li><strong>(iv) Mass fraction ($m \\ge 20$):</strong> $\\int_{20}^{100} m^{-1.35}\\,dm = \\frac{20^{-0.35} - 100^{-0.35}}{0.35} = 0.431242$, so $f_M = \\frac{0.431242}{5.82627} = \\mathbf{0.07402} = \\mathbf{7.402\\%}$.</li>
</ul>

<p><strong>(c) Evolution of the Ionizing Photon Production Rate (2.5 points):</strong><br>
Substituting $q(m) = 10^{44} m^3\\ \\mathrm{s^{-1}}$ into the initial ionizing photon production rate:</p>
<p>$$ Q(0) = 10^{44} C \\int_{20}^{100} m^{0.65}\\,dm = \\frac{10^{44} C}{1.65}\\left(100^{1.65} - 20^{1.65}\\right) = \\mathbf{3.8594 \\times 10^{53}\\ \\mathrm{s^{-1}}} $$</p>
<p>Setting $\\tau(m_{\\mathrm{crit}}) = 10\\,m_{\\mathrm{crit}}^{-2.5}\\text{ Gyr} = 0.005\\text{ Gyr}$ gives $m_{\\mathrm{crit}}^{2.5} = 2000 \\implies m_{\\mathrm{crit}} = 2000^{1/2.5} = \\mathbf{20.9128}$ (in $M_\\odot$). Thus, after $5\\text{ Myr}$, only stars in the narrow mass interval $\\mathbf{20 \\le m \\le 20.9128}$ still produce ionizing photons:</p>
<p>$$ Q(5\\text{ Myr}) = \\frac{10^{44} C}{1.65}\\left(20.9128^{1.65} - 20^{1.65}\\right) = \\mathbf{2.2286 \\times 10^{51}\\ \\mathrm{s^{-1}}} $$</p>
<p>$$ \\frac{Q(5\\text{ Myr})}{Q(0)} = \\frac{2.2286 \\times 10^{51}}{3.8594 \\times 10^{53}} = \\mathbf{5.775 \\times 10^{-3}} \\quad (\\mathbf{0.5775\\%}) $$</p>
<p>Because the most massive stars have the shortest main-sequence lifetimes ($\\tau \\propto m^{-2.5}$), they rapidly evolve off the main sequence and stop emitting ionizing UV photons; after $5\\text{ Myr}$, only the narrow remaining slice near $20\\text{--}20.91\\,M_\\odot$ still contributes.</p>

<p><strong>(d) H$\\alpha$ Luminosity &amp; Physical Interpretation (2.5 points):</strong><br>
The energy of one H$\\alpha$ photon at $\\lambda_{\\mathrm{H}\\alpha} = 656.3 \\times 10^{-9}\\text{ m}$ is:</p>
<p>$$ E_{\\mathrm{H}\\alpha} = \\frac{hc}{\\lambda_{\\mathrm{H}\\alpha}} = \\frac{(6.62607015 \\times 10^{-34})(2.99792458 \\times 10^8)}{656.3 \\times 10^{-9}} = 3.02673 \\times 10^{-19}\\text{ J} $$</p>
<p>Evaluating $L_{\\mathrm{H}\\alpha} = 0.45\\,Q\\,E_{\\mathrm{H}\\alpha}$ (using $1\\text{ W} = 10^7\\ \\mathrm{erg\\,s^{-1}}$):</p>
<p>$$ L_{\\mathrm{H}\\alpha}(0) = 0.45(3.8594 \\times 10^{53})(3.02673 \\times 10^{-19}) = \\mathbf{5.2566 \\times 10^{34}\\text{ W}} = \\mathbf{5.2566 \\times 10^{41}\\ \\mathrm{erg\\,s^{-1}}} $$</p>
<p>$$ L_{\\mathrm{H}\\alpha}(5\\text{ Myr}) = 0.45(2.2286 \\times 10^{51})(3.02673 \\times 10^{-19}) = \\mathbf{3.0355 \\times 10^{32}\\text{ W}} = \\mathbf{3.0355 \\times 10^{39}\\ \\mathrm{erg\\,s^{-1}}} $$</p>
<p><strong>Physical Interpretation:</strong> H$\\alpha$ emission is powered by recombinations following UV photoionization from short-lived massive O/B stars ($\\tau \\lesssim 10\\text{ Myr}$), so it traces only very recent star formation rather than the galaxy's long-term integrated history. In a continuously star-forming galaxy, newly born massive stars continually replenish those leaving the main sequence, maintaining a roughly steady $Q$ and $L_{\\mathrm{H}\\alpha}$; once star formation is quenched, massive stars die off rapidly and H$\\alpha$ emission plummets by over two orders of magnitude within just $5\\text{ Myr}$.</p>`
    },

    // Day 44 — 01.12.2026 (2026-W49)
    "2026-12-01": {
        type: "potd",
        date: "2026-12-01",
        startDate: "2026-12-01",
        endDate: "2026-12-01",
        isoWeek: "2026-W49",
        monthKey: "2026-12",
        uniqueId: "potd_2026_12_01",
        dayNumber: 44,
        scheduledDate: "01.12.2026",
        points: 10.0,
        title: "Thermal Glow of an Exoplanet and Its Host Star",
        author: "Matei",
        module: "T2 · Radiation Physics & Blackbody Spectra",
        difficultyClass: "easy",
        difficultyText: "1.8 / 10.0",
        description: `<p>A K-type main-sequence star has effective temperature $T_\\star = 4500\\text{ K}$ and radius $R_\\star = 0.70\\,R_\\odot$. A rocky exoplanet of radius $R_p = 1.50\\,R_\\oplus$ orbits this star on a circular orbit of radius $a = 0.25\\text{ AU}$ and has Bond albedo $A_B = 0.20$. Treat both the star and the planet's thermal emission as ideal blackbodies.</p>
<p>Use Wien's displacement constant $b = 2.8978 \\times 10^{-3}\\ \\mathrm{m\\,K}$, $\\sigma_{\\mathrm{SB}} = 5.6704 \\times 10^{-8}\\ \\mathrm{W\\,m^{-2}\\,K^{-4}}$, $R_\\odot = 6.957 \\times 10^8\\text{ m}$, $L_\\odot = 3.828 \\times 10^{26}\\text{ W}$, $R_\\oplus = 6.371 \\times 10^6\\text{ m}$, $1\\text{ AU} = 1.496 \\times 10^{11}\\text{ m}$, and Earth's solar constant $S_\\oplus = 1361\\ \\mathrm{W\\,m^{-2}}$.</p>
<ol type="a" style="padding-left: 20px; line-height: 1.8;">
    <li>Calculate the peak emission wavelength $\\lambda_{\\max,\\star}$ of the host star (in $\\text{nm}$) and its bolometric luminosity $L_\\star$ (in Watts and in units of $L_\\odot$). <em>(2.5 points)</em></li>
    <li>Calculate the incident stellar irradiance (bolometric flux) $F_\\star$ at the planet's orbit (in $\\mathrm{W\\,m^{-2}}$) and express it as a multiple of Earth's solar constant $S_\\oplus$. <em>(2.5 points)</em></li>
    <li>Assuming rapid planetary rotation and uniform surface temperature ($f = 1/4$), calculate the planet's equilibrium temperature $T_{\\mathrm{eq}}$ (in $\\text{K}$) and its peak thermal emission wavelength $\\lambda_{\\max,p}$ (in $\\mu\\mathrm{m}$). <em>(2.5 points)</em></li>
    <li>Calculate the planet's total bolometric thermal luminosity $L_p$ (in Watts) and the planet-to-star bolometric luminosity ratio $L_p / L_\\star$. <em>(2.5 points)</em></li>
</ol>`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 16px;">Concept: Wien's displacement law, Stefan–Boltzmann luminosity, inverse-square flux, and planetary radiative equilibrium.</p>

<img src="assets/img/figures/potd/potd_2026_12_01_sol.svg" alt="POTD Day 44 Solution — Dual Planck Blackbody Spectra of K-Dwarf &amp; Exoplanet" class="user-diagram" onclick="window.openImageModal(this)">

<p><strong>(a) Stellar Peak Wavelength $\\lambda_{\\max,\\star}$ &amp; Luminosity $L_\\star$ (2.5 points):</strong><br>
By Wien's displacement law for $T_\\star = 4500\\text{ K}$:</p>
<p>$$ \\lambda_{\\max,\\star} = \\frac{b}{T_\\star} = \\frac{2.8978 \\times 10^{-3}\\ \\mathrm{m\\,K}}{4500\\text{ K}} = 6.440 \\times 10^{-7}\\text{ m} = \\mathbf{644\\text{ nm}} $$</p>
<p>With $R_\\star = 0.70(6.957 \\times 10^8\\text{ m}) = 4.870 \\times 10^8\\text{ m}$, the Stefan–Boltzmann law yields:</p>
<p>$$ L_\\star = 4\\pi R_\\star^2 \\sigma_{\\mathrm{SB}} T_\\star^4 = 4\\pi(4.870 \\times 10^8)^2(5.6704 \\times 10^{-8})(4500)^4 = \\mathbf{6.93 \\times 10^{25}\\text{ W}} = \\mathbf{0.181\\,L_\\odot} $$</p>

<p><strong>(b) Incident Stellar Flux $F_\\star$ at $a = 0.25\\text{ AU}$ (2.5 points):</strong><br>
With $a = 0.25(1.496 \\times 10^{11}\\text{ m}) = 3.740 \\times 10^{10}\\text{ m}$:</p>
<p>$$ F_\\star = \\frac{L_\\star}{4\\pi a^2} = \\frac{6.930 \\times 10^{25}\\text{ W}}{4\\pi(3.740 \\times 10^{10}\\text{ m})^2} = \\mathbf{3942\\ \\mathrm{W\\,m^{-2}}} \\approx \\mathbf{2.90\\,S_\\oplus} $$</p>

<p><strong>(c) Equilibrium Temperature $T_{\\mathrm{eq}}$ &amp; Planetary Peak Wavelength $\\lambda_{\\max,p}$ (2.5 points):</strong><br>
Balancing absorbed power $(1 - A_B)\\pi R_p^2 F_\\star$ against radiated thermal power $4\\pi R_p^2 \\sigma_{\\mathrm{SB}} T_{\\mathrm{eq}}^4$:</p>
<p>$$ T_{\\mathrm{eq}} = \\left[\\frac{(1 - A_B) F_\\star}{4\\sigma_{\\mathrm{SB}}}\\right]^{1/4} = \\left[\\frac{(0.80)(3942.4)}{4(5.6704 \\times 10^{-8})}\\right]^{1/4} \\approx \\mathbf{343\\text{ K}} \\quad (343.4\\text{ K}) $$</p>
<p>$$ \\lambda_{\\max,p} = \\frac{b}{T_{\\mathrm{eq}}} = \\frac{2.8978 \\times 10^{-3}\\ \\mathrm{m\\,K}}{343.4\\text{ K}} = 8.44 \\times 10^{-6}\\text{ m} = \\mathbf{8.44\\ \\mu\\mathrm{m}} $$</p>

<p><strong>(d) Planetary Thermal Luminosity $L_p$ &amp; Ratio $L_p / L_\\star$ (2.5 points):</strong><br>
With $R_p = 1.50(6.371 \\times 10^6\\text{ m}) = 9.557 \\times 10^6\\text{ m}$, in radiative equilibrium $L_p$ equals the absorbed stellar power:</p>
<p>$$ L_p = (1 - A_B)\\pi R_p^2 F_\\star = 0.80\\,\\pi(9.557 \\times 10^6\\text{ m})^2(3942.4\\ \\mathrm{W\\,m^{-2}}) = \\mathbf{9.05 \\times 10^{17}\\text{ W}} $$</p>
<p>$$ \\frac{L_p}{L_\\star} = (1 - A_B)\\left(\\frac{R_p}{2a}\\right)^2 = 0.80\\left(\\frac{9.557 \\times 10^6}{2 \\times 3.740 \\times 10^{10}}\\right)^2 = \\mathbf{1.31 \\times 10^{-8}} $$</p>`
    },

    // Day 45 — 02.12.2026 (2026-W49)
    "2026-12-02": {
        type: "potd",
        date: "2026-12-02",
        startDate: "2026-12-02",
        endDate: "2026-12-02",
        isoWeek: "2026-W49",
        monthKey: "2026-12",
        uniqueId: "potd_2026_12_02",
        dayNumber: 45,
        scheduledDate: "02.12.2026",
        points: 10.0,
        title: "Circumpolar Skies, Midnight Sun, and Seasonal Noon Altitudes",
        author: "Matei",
        module: "O1 · Observational: Blind Map & Sky Coordinates",
        difficultyClass: "easy",
        difficultyText: "1.9 / 10.0",
        description: `<p>An observer visits an Arctic astronomy station at latitude $\\phi = +68.0^\\circ\\text{ N}$. Take Earth's axial obliquity as $\\varepsilon = 23.44^\\circ$, and neglect atmospheric refraction and the Sun's finite angular diameter.</p>
<img src="assets/img/figures/potd/potd_2026_12_02_desc.svg" alt="POTD Day 45 — Arctic Celestial Sphere at Latitude φ = +68.0° N" class="user-diagram" onclick="window.openImageModal(this)">
<ol type="a" style="padding-left: 20px; line-height: 1.8;">
    <li>Calculate the Sun's upper-culmination (local noon) altitude $h_{\\max}$ on the summer solstice ($\\delta_\\odot = +23.44^\\circ$), the equinoxes ($\\delta_\\odot = 0^\\circ$), and the winter solstice ($\\delta_\\odot = -23.44^\\circ$). State whether the Sun rises above the horizon on the winter solstice. <em>(2.5 points)</em></li>
    <li>On the summer solstice, calculate the Sun's lower-culmination (local midnight) altitude $h_{\\min}$ and verify that the station experiences the Midnight Sun. <em>(2.0 points)</em></li>
    <li>Determine the exact declination ranges $\\delta$ for stars that are (i) always above the horizon (circumpolar) and (ii) never visible from $\\phi = +68.0^\\circ\\text{ N}$. Classify each of the bright stars Capella ($\\delta = +46^\\circ 00'$), Sirius ($\\delta = -16^\\circ 43'$), and Antares ($\\delta = -26^\\circ 26'$) as circumpolar, rising-and-setting, or never rising. <em>(3.0 points)</em></li>
    <li>Using the ecliptic relation $\\sin\\delta_\\odot = \\sin\\varepsilon\\sin\\lambda_\\odot$ and assuming the Sun's ecliptic longitude $\\lambda_\\odot$ increases uniformly at $0.9856^\\circ\\,\\mathrm{day^{-1}}$, find the two ecliptic longitudes where the Sun crosses the circumpolar threshold ($\\delta_\\odot = 90^\\circ - \\phi$) and estimate the total duration of the Midnight Sun season (in days). <em>(2.5 points)</em></li>
</ol>`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 16px;">Concept: Meridian culmination altitudes, circumpolar declination limits, and Arctic Midnight Sun duration from ecliptic geometry.</p>

<img src="assets/img/figures/potd/potd_2026_12_02_sol.svg" alt="POTD Day 45 Solution — Seasonal Culmination Altitudes &amp; Midnight Sun Window" class="user-diagram" onclick="window.openImageModal(this)">

<p><strong>(a) Seasonal Noon Altitudes at $\\phi = +68.0^\\circ\\text{ N}$ (2.5 points):</strong><br>
Because $\\delta_\\odot < \\phi$ year-round, the Sun culminates due South at altitude $h_{\\max} = 90^\\circ - (\\phi - \\delta_\\odot)$:</p>
<ul>
    <li><strong>Summer solstice ($\\delta_\\odot = +23.44^\\circ$):</strong> $h_{\\max} = 90^\\circ - (68.0^\\circ - 23.44^\\circ) = \\mathbf{45.44^\\circ}$.</li>
    <li><strong>Equinoxes ($\\delta_\\odot = 0^\\circ$):</strong> $h_{\\max} = 90^\\circ - 68.0^\\circ = \\mathbf{22.00^\\circ}$.</li>
    <li><strong>Winter solstice ($\\delta_\\odot = -23.44^\\circ$):</strong> $h_{\\max} = 90^\\circ - (68.0^\\circ + 23.44^\\circ) = \\mathbf{-1.44^\\circ}$.</li>
</ul>
<p>Because $h_{\\max} < 0^\\circ$ at noon on the winter solstice, the Sun <strong>never rises above the horizon</strong> (polar night).</p>

<p><strong>(b) Summer Solstice Midnight Altitude (2.0 points):</strong><br>
At lower culmination (due North), the altitude is $h_{\\min} = \\phi + \\delta_\\odot - 90^\\circ$:</p>
<p>$$ h_{\\min} = 68.0^\\circ + 23.44^\\circ - 90^\\circ = \\mathbf{+1.44^\\circ} > 0^\\circ $$</p>
<p>Since the Sun remains $1.44^\\circ$ above the northern horizon at local midnight, the station experiences the <strong>Midnight Sun</strong>.</p>

<p><strong>(c) Circumpolar &amp; Never-Visible Declination Limits (3.0 points):</strong><br>
A star never sets when $h_{\\min} = \\phi + \\delta - 90^\\circ \\ge 0^\\circ$, and never rises when $h_{\\max} = 90^\\circ - \\phi + \\delta \\le 0^\\circ$:</p>
<ul>
    <li><strong>Circumpolar:</strong> $\\delta \\ge 90^\\circ - 68.0^\\circ = \\mathbf{+22.0^\\circ}$.</li>
    <li><strong>Never visible:</strong> $\\delta \\le -(90^\\circ - 68.0^\\circ) = \\mathbf{-22.0^\\circ}$.</li>
</ul>
<p>Classifying the three stars: <strong>Capella</strong> ($+46^\\circ 00' \\ge +22.0^\\circ$) is <strong>circumpolar</strong>; <strong>Sirius</strong> ($-22.0^\\circ < -16^\\circ 43' < +22.0^\\circ$) <strong>rises and sets</strong>; and <strong>Antares</strong> ($-26^\\circ 26' \\le -22.0^\\circ$) <strong>never rises</strong>.</p>

<p><strong>(d) Duration of the Midnight Sun Season (2.5 points):</strong><br>
The Sun is continuously above the horizon whenever $\\delta_\\odot \\ge +22.0^\\circ$. Solving $\\sin\\lambda_\\odot = \\frac{\\sin 22.0^\\circ}{\\sin 23.44^\\circ}$:</p>
<p>$$ \\sin\\lambda_\\odot = \\frac{0.37461}{0.39779} = 0.94172 \\implies \\lambda_1 = \\mathbf{70.34^\\circ}, \\qquad \\lambda_2 = 180^\\circ - 70.34^\\circ = \\mathbf{109.66^\\circ} $$</p>
<p>The ecliptic longitude span is $\\Delta\\lambda = 109.66^\\circ - 70.34^\\circ = 39.31^\\circ$, corresponding to:</p>
<p>$$ \\Delta t = \\frac{39.31^\\circ}{0.9856^\\circ\\,\\mathrm{day^{-1}}} \\approx \\mathbf{39.9\\text{ days}} \\quad (\\approx 40\\text{ days}) $$</p>`
    },

    // Day 46 — 03.12.2026 (2026-W49)
    "2026-12-03": {
        type: "potd",
        date: "2026-12-03",
        startDate: "2026-12-03",
        endDate: "2026-12-03",
        isoWeek: "2026-W49",
        monthKey: "2026-12",
        uniqueId: "potd_2026_12_03",
        dayNumber: 46,
        scheduledDate: "03.12.2026",
        points: 10.0,
        title: "Measuring Hubble's Constant from Galaxy Redshifts and Supernova Distances",
        author: "Matei",
        module: "D1 · Data Analysis: Methods & Plotting",
        difficultyClass: "easy",
        difficultyText: "2.4 / 10.0",
        description: `<p>Optical spectroscopy and Type Ia supernova distance measurements are obtained for $N = 5$ galaxies in the nearby Hubble flow. For each galaxy, the observed wavelength $\\lambda_{\\mathrm{obs}}$ of the H$\\alpha$ emission line (rest wavelength $\\lambda_0 = 656.28\\text{ nm}$) and the distance $d$ are listed below:</p>
<table style="width:100%; border-collapse:collapse; margin-top:14px; margin-bottom:14px; font-family:var(--font-mono); font-size:0.82rem;">
    <thead>
        <tr style="border-bottom:1px solid var(--border-light); color:var(--accent-blue); text-align:left;">
            <th style="padding:8px;">Galaxy</th>
            <th style="padding:8px;">Distance $d_i$ (Mpc)</th>
            <th style="padding:8px;">Observed $\\lambda_{\\mathrm{obs},i}$ (nm)</th>
        </tr>
    </thead>
    <tbody>
        <tr style="border-bottom:1px solid var(--border-subtle);"><td style="padding:8px;">G1</td><td style="padding:8px;">25.0</td><td style="padding:8px;">660.15</td></tr>
        <tr style="border-bottom:1px solid var(--border-subtle);"><td style="padding:8px;">G2</td><td style="padding:8px;">40.0</td><td style="padding:8px;">662.25</td></tr>
        <tr style="border-bottom:1px solid var(--border-subtle);"><td style="padding:8px;">G3</td><td style="padding:8px;">60.0</td><td style="padding:8px;">665.65</td></tr>
        <tr style="border-bottom:1px solid var(--border-subtle);"><td style="padding:8px;">G4</td><td style="padding:8px;">85.0</td><td style="padding:8px;">669.25</td></tr>
        <tr><td style="padding:8px;">G5</td><td style="padding:8px;">110.0</td><td style="padding:8px;">673.20</td></tr>
    </tbody>
</table>
<p>Use $c = 2.998 \\times 10^5\\ \\mathrm{km\\,s^{-1}}$, $1\\text{ Mpc} = 3.086 \\times 10^{19}\\text{ km}$, and $1\\text{ Gyr} = 3.15576 \\times 10^{16}\\text{ s}$.</p>
<ol type="a" style="padding-left: 20px; line-height: 1.8;">
    <li>For each galaxy, compute the redshift $z_i = \\frac{\\lambda_{\\mathrm{obs},i} - \\lambda_0}{\\lambda_0}$ and non-relativistic recession velocity $v_i = c z_i$ (in $\\mathrm{km\\,s^{-1}}$). <em>(2.5 points)</em></li>
    <li>Fit Hubble's law $v = H_0 d$ through the origin using the ordinary least-squares estimator $H_0 = \\frac{\\sum d_i v_i}{\\sum d_i^2}$ to determine the Hubble constant $H_0$ (in $\\mathrm{km\\,s^{-1}\\,Mpc^{-1}}$). <em>(3.0 points)</em></li>
    <li>Calculate the velocity residuals $r_i = v_i - H_0 d_i$ for each galaxy, the root-mean-square velocity scatter $\\sigma_v = \\sqrt{\\frac{1}{N - 1}\\sum r_i^2}$ (in $\\mathrm{km\\,s^{-1}}$), and the formal uncertainty in the slope $\\sigma_{H_0} = \\frac{\\sigma_v}{\\sqrt{\\sum d_i^2}}$. <em>(2.5 points)</em></li>
    <li>Convert your best-fit $H_0$ into the Hubble time $t_H = 1/H_0$ (in $\\text{Gyr}$) and calculate its propagated uncertainty $\\sigma_{t_H}$. <em>(2.0 points)</em></li>
</ol>`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 16px;">Concept: Spectroscopic redshift conversion, zero-intercept least-squares regression, residual scatter analysis, and Hubble-time error propagation.</p>

<img src="assets/img/figures/potd/potd_2026_12_03_sol.svg" alt="POTD Day 46 Solution — Type Ia Supernova Hubble Diagram &amp; Residuals" class="user-diagram" onclick="window.openImageModal(this)">

<p><strong>(a) Redshifts $z_i$ &amp; Recession Velocities $v_i$ (2.5 points):</strong><br>
Computing $z_i = (\\lambda_{\\mathrm{obs},i} - 656.28)/656.28$ and $v_i = (2.998 \\times 10^5\\ \\mathrm{km\\,s^{-1}}) z_i$:</p>
<ul>
    <li><strong>G1 ($d_1 = 25.0\\text{ Mpc}$):</strong> $\\Delta\\lambda = 3.87\\text{ nm}$, $z_1 = 0.00590$, $v_1 = \\mathbf{1768\\ \\mathrm{km\\,s^{-1}}}$.</li>
    <li><strong>G2 ($d_2 = 40.0\\text{ Mpc}$):</strong> $\\Delta\\lambda = 5.97\\text{ nm}$, $z_2 = 0.00910$, $v_2 = \\mathbf{2727\\ \\mathrm{km\\,s^{-1}}}$.</li>
    <li><strong>G3 ($d_3 = 60.0\\text{ Mpc}$):</strong> $\\Delta\\lambda = 9.37\\text{ nm}$, $z_3 = 0.01428$, $v_3 = \\mathbf{4280\\ \\mathrm{km\\,s^{-1}}}$.</li>
    <li><strong>G4 ($d_4 = 85.0\\text{ Mpc}$):</strong> $\\Delta\\lambda = 12.97\\text{ nm}$, $z_4 = 0.01976$, $v_4 = \\mathbf{5925\\ \\mathrm{km\\,s^{-1}}}$.</li>
    <li><strong>G5 ($d_5 = 110.0\\text{ Mpc}$):</strong> $\\Delta\\lambda = 16.92\\text{ nm}$, $z_5 = 0.02578$, $v_5 = \\mathbf{7729\\ \\mathrm{km\\,s^{-1}}}$.</li>
</ul>

<p><strong>(b) Least-Squares Hubble Constant $H_0$ (3.0 points):</strong><br>
Evaluating the two sums over all $N = 5$ galaxies:</p>
<p>$$ \\sum d_i^2 = 25^2 + 40^2 + 60^2 + 85^2 + 110^2 = 625 + 1600 + 3600 + 7225 + 12100 = 25150\\ \\mathrm{Mpc^2} $$</p>
<p>$$ \\sum d_i v_i = 44197 + 109088 + 256822 + 503618 + 850228 = 1.7640 \\times 10^6\\ \\mathrm{Mpc\\,km\\,s^{-1}} $$</p>
<p>$$ H_0 = \\frac{\\sum d_i v_i}{\\sum d_i^2} = \\frac{1.7640 \\times 10^6}{25150} = \\mathbf{70.14\\ \\mathrm{km\\,s^{-1}\\,Mpc^{-1}}} $$</p>

<p><strong>(c) Velocity Residuals, Scatter $\\sigma_v$ &amp; Slope Uncertainty $\\sigma_{H_0}$ (2.5 points):</strong><br>
Evaluating $r_i = v_i - 70.14\\,d_i$ gives $r_1 = +14.4$, $r_2 = -78.3$, $r_3 = +72.1$, $r_4 = -36.8$, and $r_5 = +14.2\\ \\mathrm{km\\,s^{-1}}$, with $\\sum r_i^2 = 13096\\ \\mathrm{km^2\\,s^{-2}}$:</p>
<p>$$ \\sigma_v = \\sqrt{\\frac{13096}{5 - 1}} = \\mathbf{57.2\\ \\mathrm{km\\,s^{-1}}}, \\qquad \\sigma_{H_0} = \\frac{57.2\\ \\mathrm{km\\,s^{-1}}}{\\sqrt{25150}\\text{ Mpc}} = \\mathbf{0.36\\ \\mathrm{km\\,s^{-1}\\,Mpc^{-1}}} $$</p>
<p>$$ H_0 = \\mathbf{70.14 \\pm 0.36\\ \\mathrm{km\\,s^{-1}\\,Mpc^{-1}}} $$</p>

<p><strong>(d) Hubble Time $t_H$ &amp; Uncertainty $\\sigma_{t_H}$ (2.0 points):</strong><br>
Converting $H_0^{-1}$ into gigayears and propagating $\\sigma_{t_H} = t_H (\\sigma_{H_0} / H_0)$:</p>
<p>$$ t_H = \\frac{3.086 \\times 10^{19}\\text{ km}}{(70.14\\ \\mathrm{km\\,s^{-1}})(3.15576 \\times 10^{16}\\ \\mathrm{s\\,Gyr^{-1}})} = \\mathbf{13.94\\text{ Gyr}} $$</p>
<p>$$ \\sigma_{t_H} = 13.94\\text{ Gyr} \\times \\frac{0.36}{70.14} = \\mathbf{0.07\\text{ Gyr}} \\implies t_H = \\mathbf{13.94 \\pm 0.07\\text{ Gyr}} $$</p>`
    },

    // Day 47 — 04.12.2026 (2026-W49)
    "2026-12-04": {
        type: "potd",
        date: "2026-12-04",
        startDate: "2026-12-04",
        endDate: "2026-12-04",
        isoWeek: "2026-W49",
        monthKey: "2026-12",
        uniqueId: "potd_2026_12_04",
        dayNumber: 47,
        scheduledDate: "04.12.2026",
        points: 10.0,
        title: "Galilean Moons: Kepler's Third Law, Orbital Resonance, and Jupiter's Mass",
        author: "Matei",
        module: "T1 & T9 · Celestial Mechanics & Planetary Moons",
        difficultyClass: "easy",
        difficultyText: "2.1 / 10.0",
        description: `<p>Jupiter's three innermost Galilean moons—Io, Europa, and Ganymede—move on nearly circular, coplanar orbits locked in the Laplace $1:2:4$ orbital resonance. Their measured orbital periods and Io's semimajor axis are:</p>
<p>$$ a_1 = 4.217 \\times 10^5\\text{ km}, \\qquad P_1 = 1.769\\text{ days}, \\qquad P_2 = 3.551\\text{ days}, \\qquad P_3 = 7.155\\text{ days} $$</p>
<p>Neglect the moons' masses relative to Jupiter. Use $G = 6.674 \\times 10^{-11}\\ \\mathrm{m^3\\,kg^{-1}\\,s^{-2}}$, $M_\\oplus = 5.972 \\times 10^{24}\\text{ kg}$, Jupiter's equatorial radius $R_J = 7.149 \\times 10^4\\text{ km}$, and $1\\text{ AU} = 1.496 \\times 10^8\\text{ km}$.</p>
<img src="assets/img/figures/potd/potd_2026_12_04_desc.svg" alt="POTD Day 47 — Galilean Moons 1:2:4 Laplace Orbital Resonance" class="user-diagram" onclick="window.openImageModal(this)">
<ol type="a" style="padding-left: 20px; line-height: 1.8;">
    <li>Using Io's orbital parameters $(a_1, P_1)$ and Kepler's Third Law, calculate the mass of Jupiter $M_J$ (in $\\text{kg}$ and in Earth masses $M_\\oplus$). <em>(2.5 points)</em></li>
    <li>Calculate the orbital semimajor axes $a_2$ of Europa and $a_3$ of Ganymede (both in $\\text{km}$ and in Jupiter radii $R_J$). <em>(2.5 points)</em></li>
    <li>Calculate the circular orbital speed $v_1$ of Io (in $\\mathrm{km\\,s^{-1}}$) and the synodic period $S_{12}$ between consecutive conjunctions of Io and Europa (in days). <em>(2.5 points)</em></li>
    <li>When Jupiter is at opposition at geocentric distance $d = 4.20\\text{ AU}$, calculate the maximum angular separation $\\theta_{\\max}$ of Ganymede from Jupiter's center (in arcminutes). <em>(2.5 points)</em></li>
</ol>`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 16px;">Concept: Kepler's Third Law, circular orbital speed, synodic conjunction periods, and planetary-system angular scales.</p>

<img src="assets/img/figures/potd/potd_2026_12_04_sol.svg" alt="POTD Day 47 Solution — Kepler&#x27;s Third Law P^2 ∝ a^3 &amp; Jovian Mass" class="user-diagram" onclick="window.openImageModal(this)">

<p><strong>(a) Mass of Jupiter $M_J$ from Io's Orbit (2.5 points):</strong><br>
Converting $a_1 = 4.217 \\times 10^8\\text{ m}$ and $P_1 = 1.769 \\times 86400 = 1.5284 \\times 10^5\\text{ s}$:</p>
<p>$$ M_J = \\frac{4\\pi^2 a_1^3}{G P_1^2} = \\frac{4\\pi^2 (4.217 \\times 10^8\\text{ m})^3}{(6.674 \\times 10^{-11})(1.5284 \\times 10^5\\text{ s})^2} = \\mathbf{1.899 \\times 10^{27}\\text{ kg}} \\approx \\mathbf{318\\,M_\\oplus} $$</p>

<p><strong>(b) Semimajor Axes of Europa &amp; Ganymede (2.5 points):</strong><br>
By Kepler's Third Law, $a_i = a_1 (P_i / P_1)^{2/3}$:</p>
<p>$$ a_2 = (4.217 \\times 10^5\\text{ km})\\left(\\frac{3.551}{1.769}\\right)^{2/3} = \\mathbf{6.710 \\times 10^5\\text{ km}} = \\mathbf{9.39\\,R_J} $$</p>
<p>$$ a_3 = (4.217 \\times 10^5\\text{ km})\\left(\\frac{7.155}{1.769}\\right)^{2/3} = \\mathbf{1.071 \\times 10^6\\text{ km}} = \\mathbf{14.97\\,R_J} $$</p>

<p><strong>(c) Io's Orbital Speed $v_1$ &amp; Io–Europa Synodic Period $S_{12}$ (2.5 points):</strong><br>
For Io's circular orbit:</p>
<p>$$ v_1 = \\frac{2\\pi a_1}{P_1} = \\frac{2\\pi (4.217 \\times 10^5\\text{ km})}{1.5284 \\times 10^5\\text{ s}} = \\mathbf{17.34\\ \\mathrm{km\\,s^{-1}}} $$</p>
<p>Since both moons orbit prograde, consecutive Io–Europa conjunctions are separated by:</p>
<p>$$ \\frac{1}{S_{12}} = \\frac{1}{P_1} - \\frac{1}{P_2} = \\frac{1}{1.769} - \\frac{1}{3.551} = 0.28368\\ \\mathrm{d^{-1}} \\implies S_{12} = \\mathbf{3.525\\text{ days}} $$</p>

<p><strong>(d) Maximum Angular Separation of Ganymede at Opposition (2.5 points):</strong><br>
At geocentric distance $d = 4.20(1.496 \\times 10^8\\text{ km}) = 6.283 \\times 10^8\\text{ km}$:</p>
<p>$$ \\theta_{\\max} = \\frac{a_3}{d} = \\frac{1.071 \\times 10^6\\text{ km}}{6.283 \\times 10^8\\text{ km}} = 1.704 \\times 10^{-3}\\text{ rad} = 1.704 \\times 10^{-3} \\times \\frac{180 \\times 60}{\\pi}' = \\mathbf{5.86'} $$</p>`
    },

    // Day 48 — 05.12.2026 (2026-W49)
    "2026-12-05": {
        type: "potd",
        date: "2026-12-05",
        startDate: "2026-12-05",
        endDate: "2026-12-05",
        isoWeek: "2026-W49",
        monthKey: "2026-12",
        uniqueId: "potd_2026_12_05",
        dayNumber: 48,
        scheduledDate: "05.12.2026",
        points: 10.0,
        title: "CCD Imaging Basics: Plate Scale, Limiting Magnitude, and Exposure Planning",
        author: "Matei",
        module: "O2 · Observational: Practical Telescope Operations",
        difficultyClass: "easy",
        difficultyText: "2.5 / 10.0",
        description: `<p>A teaching observatory operates an apochromatic refractor of aperture $D = 120\\text{ mm}$ and focal ratio $f/7.5$. Mounted at prime focus is a monochrome CCD detector with $2048 \\times 1536$ square pixels of pixel pitch $p = 5.40\\ \\mu\\mathrm{m}$.</p>
<ol type="a" style="padding-left: 20px; line-height: 1.8;">
    <li>Calculate the telescope focal length $F$ (in $\\text{mm}$), the focal-plane plate scale $s = 206265'' / F_{\\mathrm{mm}}$ (in $\\mathrm{arcsec\\,mm^{-1}}$), the angular pixel scale $\\theta_{\\mathrm{pix}}$ (in $\\mathrm{arcsec\\,pixel^{-1}}$), and the camera's total field of view (width $\\times$ height, in arcminutes). <em>(3.0 points)</em></li>
    <li>Under typical site seeing of $\\mathrm{FWHM} = 2.50''$, calculate how many pixels span one seeing FWHM and state whether the optical point-spread function satisfies the Nyquist sampling criterion ($\\ge 2.0\\text{ pixels per FWHM}$). <em>(2.0 points)</em></li>
    <li>When used visually at the same dark site where an unaided eye (pupil diameter $d_{\\mathrm{eye}} = 6.0\\text{ mm}$) reaches $m_{\\mathrm{eye}} = 6.0\\text{ mag}$, calculate the aperture magnitude gain $\\Delta m = 5\\log_{10}(D / d_{\\mathrm{eye}})$ and the refractor's theoretical visual limiting magnitude $m_{\\lim}$. <em>(2.5 points)</em></li>
    <li>For faint stars in the sky-background-limited CCD regime, signal-to-noise scales as $\\mathrm{SNR} \\propto \\sqrt{t_{\\mathrm{exp}}}$. If a $60\\text{ s}$ exposure yields $\\mathrm{SNR} = 10$ on a $16.0\\text{ mag}$ cluster star, calculate the exposure time $t_{\\mathrm{exp}}$ (in seconds and minutes) needed to reach $\\mathrm{SNR} = 25$ on the same star. <em>(2.5 points)</em></li>
</ol>`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 16px;">Concept: Telescope focal ratio, CCD plate scale and Nyquist sampling, visual limiting magnitude, and background-limited exposure scaling.</p>

<img src="assets/img/figures/potd/potd_2026_12_05_sol.svg" alt="POTD Day 48 Solution — Nyquist Seeing Sampling &amp; Background-Limited Exposure Scaling" class="user-diagram" onclick="window.openImageModal(this)">

<p><strong>(a) Focal Length, Plate Scale, Pixel Scale &amp; Field of View (3.0 points):</strong><br>
For $D = 120\\text{ mm}$ at $f/7.5$:</p>
<p>$$ F = 7.5 \\times 120\\text{ mm} = \\mathbf{900\\text{ mm}}, \\qquad s = \\frac{206265''}{900\\text{ mm}} = \\mathbf{229.2''\\,\\mathrm{mm^{-1}}} $$</p>
<p>With pixel size $p = 5.40\\ \\mu\\mathrm{m} = 5.40 \\times 10^{-3}\\text{ mm}$:</p>
<p>$$ \\theta_{\\mathrm{pix}} = s \\times p = (229.18''\\,\\mathrm{mm^{-1}})(5.40 \\times 10^{-3}\\text{ mm}) = \\mathbf{1.238''\\,\\mathrm{pixel^{-1}}} $$</p>
<p>Multiplying by the sensor dimensions ($2048 \\times 1536$ pixels) and dividing by $60''/\\text{arcmin}$:</p>
<p>$$ \\mathrm{FOV} = \\frac{2048 \\times 1.238''}{60} \\times \\frac{1536 \\times 1.238''}{60} = \\mathbf{42.2' \\times 31.7'} $$</p>

<p><strong>(b) Seeing Sampling &amp; Nyquist Criterion (2.0 points):</strong><br>
Dividing the seeing FWHM by the pixel scale:</p>
<p>$$ N_{\\mathrm{pix}} = \\frac{\\mathrm{FWHM}}{\\theta_{\\mathrm{pix}}} = \\frac{2.50''}{1.238''\\,\\mathrm{pixel^{-1}}} = \\mathbf{2.02\\text{ pixels per FWHM}} $$</p>
<p>Because $2.02 \\ge 2.0$, the stellar PSF <strong>satisfies the Nyquist sampling criterion</strong> (critically/properly sampled).</p>

<p><strong>(c) Visual Limiting Magnitude $m_{\\lim}$ (2.5 points):</strong><br>
Since light-gathering area scales as $D^2$, the magnitude gain over the $6.0\\text{ mm}$ dark-adapted eye pupil is:</p>
<p>$$ \\Delta m = 5\\log_{10}\\!\\left(\\frac{120\\text{ mm}}{6.0\\text{ mm}}\\right) = 5\\log_{10}(20) = 5(1.3010) = \\mathbf{6.51\\text{ mag}} $$</p>
<p>$$ m_{\\lim} = m_{\\mathrm{eye}} + \\Delta m = 6.0 + 6.51 = \\mathbf{12.51\\text{ mag}} $$</p>

<p><strong>(d) Exposure Time for $\\mathrm{SNR} = 25$ (2.5 points):</strong><br>
Because $\\mathrm{SNR} \\propto \\sqrt{t_{\\mathrm{exp}}}$, we have $t_{\\mathrm{exp}} \\propto \\mathrm{SNR}^2$:</p>
<p>$$ t_{\\mathrm{exp}} = (60\\text{ s})\\left(\\frac{25}{10}\\right)^2 = 60 \\times 6.25 = \\mathbf{375\\text{ s}} = \\mathbf{6.25\\text{ min}} $$</p>`
    },

    // Day 49 — 06.12.2026 (2026-W49)
    "2026-12-06": {
        type: "potd",
        date: "2026-12-06",
        startDate: "2026-12-06",
        endDate: "2026-12-06",
        isoWeek: "2026-W49",
        monthKey: "2026-12",
        uniqueId: "potd_2026_12_06",
        dayNumber: 49,
        scheduledDate: "06.12.2026",
        points: 10.0,
        title: "Analyzing an Open Cluster Color–Magnitude Table: Turnoff Age and Distance",
        author: "Matei",
        module: "D2 · Data Analysis: Full Data Sets",
        difficultyClass: "easy",
        difficultyText: "2.8 / 10.0",
        description: `<p>Photometric ($B, V$) and spectroscopic observations of six member stars in a Galactic open cluster are summarized below. Stars S1–S4 lie on the unevolved zero-age main sequence (ZAMS), star S5 sits at the main-sequence turnoff (MSTO), and star S6 is a red giant:</p>
<table style="width:100%; border-collapse:collapse; margin-top:14px; margin-bottom:14px; font-family:var(--font-mono); font-size:0.82rem;">
    <thead>
        <tr style="border-bottom:1px solid var(--border-light); color:var(--accent-blue); text-align:left;">
            <th style="padding:8px;">Star</th>
            <th style="padding:8px;">Stage</th>
            <th style="padding:8px;">$V$ (mag)</th>
            <th style="padding:8px;">$(B-V)$</th>
            <th style="padding:8px;">$(B-V)_0$</th>
            <th style="padding:8px;">$M_{V,\\mathrm{ZAMS}}$</th>
        </tr>
    </thead>
    <tbody>
        <tr style="border-bottom:1px solid var(--border-subtle);"><td style="padding:8px;">S1</td><td style="padding:8px;">MS</td><td style="padding:8px;">14.94</td><td style="padding:8px;">0.81</td><td style="padding:8px;">0.60</td><td style="padding:8px;">4.80</td></tr>
        <tr style="border-bottom:1px solid var(--border-subtle);"><td style="padding:8px;">S2</td><td style="padding:8px;">MS</td><td style="padding:8px;">14.22</td><td style="padding:8px;">0.67</td><td style="padding:8px;">0.48</td><td style="padding:8px;">4.10</td></tr>
        <tr style="border-bottom:1px solid var(--border-subtle);"><td style="padding:8px;">S3</td><td style="padding:8px;">MS</td><td style="padding:8px;">13.60</td><td style="padding:8px;">0.56</td><td style="padding:8px;">0.36</td><td style="padding:8px;">3.50</td></tr>
        <tr style="border-bottom:1px solid var(--border-subtle);"><td style="padding:8px;">S4</td><td style="padding:8px;">MS</td><td style="padding:8px;">13.06</td><td style="padding:8px;">0.47</td><td style="padding:8px;">0.25</td><td style="padding:8px;">2.90</td></tr>
        <tr style="border-bottom:1px solid var(--border-subtle);"><td style="padding:8px;">S5</td><td style="padding:8px;">MSTO</td><td style="padding:8px;">12.12</td><td style="padding:8px;">0.37</td><td style="padding:8px;">0.18</td><td style="padding:8px;">—</td></tr>
        <tr><td style="padding:8px;">S6</td><td style="padding:8px;">Red Giant</td><td style="padding:8px;">10.85</td><td style="padding:8px;">1.23</td><td style="padding:8px;">1.04</td><td style="padding:8px;">—</td></tr>
    </tbody>
</table>
<p>Assume a standard Galactic extinction law $A_V = 3.1\\,E(B-V)$ and $M_{\\mathrm{bol},\\odot} = 4.74\\text{ mag}$.</p>
<ol type="a" style="padding-left: 20px; line-height: 1.8;">
    <li>Compute the color excess $E(B-V)_i = (B-V)_i - (B-V)_{0,i}$ for all six stars, determine the cluster's mean color excess $\\overline{E(B-V)}$, and calculate the visual extinction $A_V$ (in mag). <em>(2.5 points)</em></li>
    <li>For each of the four unevolved main-sequence stars (S1–S4), compute the extinction-corrected distance modulus $\\mu_i = V_i - M_{V,i} - A_V$. Find the mean distance modulus $\\bar{\\mu}$, its standard error of the mean $\\sigma_{\\bar{\\mu}} = s_\\mu / \\sqrt{4}$, and the cluster distance $d$ (in parsecs). <em>(3.0 points)</em></li>
    <li>Using $\\bar{\\mu}$ and $A_V$, determine the absolute visual magnitude $M_{V,\\mathrm{TO}}$ of the turnoff star S5 and its approximate bolometric luminosity $L_{\\mathrm{TO}}/L_\\odot$ (neglecting its small bolometric correction, $\\mathrm{BC} \\approx 0$). <em>(2.5 points)</em></li>
    <li>Using the main-sequence scaling relations $L / L_\\odot = (M / M_\\odot)^{3.5}$ and $\\tau_{\\mathrm{MS}} = 10\\text{ Gyr}\\,(M / M_\\odot)(L / L_\\odot)^{-1}$, estimate the turnoff stellar mass $M_{\\mathrm{TO}}$ (in $M_\\odot$) and the age of the open cluster (in $\\text{Gyr}$). <em>(2.0 points)</em></li>
</ol>`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 16px;">Concept: Interstellar reddening and extinction, main-sequence fitting distance modulus, and open-cluster turnoff age estimation.</p>

<img src="assets/img/figures/potd/potd_2026_12_06_sol.svg" alt="POTD Day 49 Solution — Open Cluster Color–Magnitude Diagram &amp; Turnoff Age" class="user-diagram" onclick="window.openImageModal(this)">

<p><strong>(a) Color Excess &amp; Visual Extinction $A_V$ (2.5 points):</strong><br>
Computing $E(B-V)_i = (B-V)_i - (B-V)_{0,i}$ across S1–S6 gives $0.21,\\ 0.19,\\ 0.20,\\ 0.22,\\ 0.19,\\ 0.19\\text{ mag}$:</p>
<p>$$ \\overline{E(B-V)} = \\frac{0.21 + 0.19 + 0.20 + 0.22 + 0.19 + 0.19}{6} = \\frac{1.20}{6} = \\mathbf{0.200\\text{ mag}} $$</p>
<p>$$ A_V = 3.1\\,\\overline{E(B-V)} = 3.1(0.200) = \\mathbf{0.620\\text{ mag}} $$</p>

<p><strong>(b) Main-Sequence Fitting Distance Modulus &amp; Distance $d$ (3.0 points):</strong><br>
Evaluating $\\mu_i = V_i - M_{V,i} - 0.620$ for the four ZAMS stars:</p>
<ul>
    <li><strong>S1:</strong> $14.94 - 4.80 - 0.62 = 9.52\\text{ mag}$</li>
    <li><strong>S2:</strong> $14.22 - 4.10 - 0.62 = 9.50\\text{ mag}$</li>
    <li><strong>S3:</strong> $13.60 - 3.50 - 0.62 = 9.48\\text{ mag}$</li>
    <li><strong>S4:</strong> $13.06 - 2.90 - 0.62 = 9.54\\text{ mag}$</li>
</ul>
<p>The sample mean and standard deviation are $\\bar{\\mu} = \\mathbf{9.510\\text{ mag}}$ and $s_\\mu = \\sqrt{\\frac{(+0.01)^2 + (-0.01)^2 + (-0.03)^2 + (+0.03)^2}{3}} = 0.0258\\text{ mag}$, giving:</p>
<p>$$ \\sigma_{\\bar{\\mu}} = \\frac{0.0258}{\\sqrt{4}} = \\mathbf{0.013\\text{ mag}} \\implies \\bar{\\mu} = \\mathbf{9.510 \\pm 0.013\\text{ mag}} $$</p>
<p>$$ d = 10^{(\\bar{\\mu} + 5)/5}\\text{ pc} = 10^{2.9020}\\text{ pc} = \\mathbf{798\\text{ pc}} $$</p>

<p><strong>(c) Turnoff Absolute Magnitude &amp; Luminosity (2.5 points):</strong><br>
For turnoff star S5 ($V_5 = 12.12\\text{ mag}$):</p>
<p>$$ M_{V,\\mathrm{TO}} = V_5 - \\bar{\\mu} - A_V = 12.12 - 9.510 - 0.620 = \\mathbf{1.99\\text{ mag}} $$</p>
<p>$$ \\frac{L_{\\mathrm{TO}}}{L_\\odot} = 10^{-0.4(M_{V,\\mathrm{TO}} - M_{\\mathrm{bol},\\odot})} = 10^{-0.4(1.990 - 4.74)} = 10^{+1.100} = \\mathbf{12.6\\,L_\\odot} \\quad (12.59\\,L_\\odot) $$</p>

<p><strong>(d) Turnoff Mass $M_{\\mathrm{TO}}$ &amp; Cluster Age (2.0 points):</strong><br>
Inverting $L_{\\mathrm{TO}}/L_\\odot = (M_{\\mathrm{TO}}/M_\\odot)^{3.5}$:</p>
<p>$$ M_{\\mathrm{TO}} = (12.59)^{1/3.5}\\,M_\\odot = \\mathbf{2.06\\,M_\\odot} $$</p>
<p>The cluster age equals the main-sequence lifetime of stars currently leaving the main sequence at the turnoff:</p>
<p>$$ t_{\\mathrm{cluster}} = \\tau_{\\mathrm{MS}}(M_{\\mathrm{TO}}) = 10\\text{ Gyr} \\times \\frac{2.06}{12.59} \\approx \\mathbf{1.64\\text{ Gyr}} $$</p>`
    },

    // Day 50 — 07.12.2026 (2026-W50)
    "2026-12-07": {
        type: "potd",
        date: "2026-12-07",
        startDate: "2026-12-07",
        endDate: "2026-12-07",
        isoWeek: "2026-W50",
        monthKey: "2026-12",
        uniqueId: "potd_2026_12_07",
        dayNumber: 50,
        scheduledDate: "07.12.2026",
        points: 10.0,
        title: "The Unexpected Impulse",
        author: "Albert",
        module: "T1 · Mechanics & Orbital Dynamics",
        difficultyClass: "medium",
        difficultyText: "3.8 / 10.0",
        description: `<p>A spacecraft is initially moving in a circular orbit around Earth at a distance</p>
<p>$$ r_0 = 7.00 \\times 10^6\\ \\mathrm{m} $$</p>
<p>from Earth's centre. Its engines suddenly provide an instantaneous tangential impulse, increasing its orbital speed by \\(20\\%\\), without changing the direction of motion.</p>
<p>Assume that Earth is a perfect sphere and neglect atmospheric resistance and the gravitational influence of other celestial bodies.</p>
<p><strong>Given:</strong></p>
<p>$$ M_\\oplus = 5.97 \\times 10^{24}\\ \\mathrm{kg}, \\qquad G = 6.6743 \\times 10^{-11}\\ \\mathrm{N\\,m^2\\,kg^{-2}}. $$</p>
<img src="assets/img/figures/potd/potd_2026_12_07_desc.svg" alt="POTD Day 50 — Circular Earth Orbit Receiving Tangential Velocity Impulse" class="user-diagram" onclick="window.openImageModal(this)">
<ol type="a" style="padding-left: 20px; line-height: 1.8;">
    <li>Determine the initial circular orbital velocity. <em>(1.5 points)</em></li>
    <li>Determine the eccentricity of the new orbit and establish whether the spacecraft is at its periapsis or apoapsis immediately after the impulse. <em>(2.5 points)</em></li>
    <li>Calculate the semimajor axis and the maximum distance from Earth's centre reached by the spacecraft. <em>(2.0 points)</em></li>
    <li>Determine the new orbital period and compare it with the original period. <em>(2.5 points)</em></li>
    <li>What is the minimum percentage increase in the initial circular velocity required for the spacecraft to escape Earth's gravitational field? <em>(1.5 points)</em></li>
</ol>`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 16px;">Concept: Circular orbital speed, tangential velocity impulse at periapsis, vis-viva equation, Kepler's third law, and escape velocity.</p>

<img src="assets/img/figures/potd/potd_2026_12_07_sol.svg" alt="POTD Day 50 Solution — Post-Impulse Elliptical Orbit (e = 0.440) &amp; Escape Curve" class="user-diagram" onclick="window.openImageModal(this)">

<p><strong>(a) Initial Circular Orbital Velocity (1.5 points):</strong><br>
Equating centripetal acceleration to gravitational acceleration at $r_0 = 7.00 \\times 10^6\\ \\mathrm{m}$ with $\\mu = G M_\\oplus = (6.6743 \\times 10^{-11})(5.97 \\times 10^{24}) = 3.9846 \\times 10^{14}\\ \\mathrm{m^3\\,s^{-2}}$:</p>
<p>$$ v_0 = \\sqrt{\\frac{G M_\\oplus}{r_0}} = \\sqrt{\\frac{3.9846 \\times 10^{14}}{7.00 \\times 10^6}} = \\mathbf{7545\\ \\mathrm{m\\,s^{-1}}} \\approx \\mathbf{7.54\\ \\mathrm{km\\,s^{-1}}} $$</p>

<p><strong>(b) Eccentricity &amp; Orbital Apside After the Impulse (2.5 points):</strong><br>
The instantaneous tangential impulse increases the speed to $v_1 = 1.20\\,v_0 = 9054\\ \\mathrm{m\\,s^{-1}}$ while keeping the radial velocity $v_r = 0$. Because $v_r = 0$, the burn point is an apside; because $v_1 > v_0$ (greater than the local circular speed), the spacecraft curves outward toward larger radii, so it is immediately at <strong>periapsis</strong> ($r_p = r_0$). Using the vis-viva equation at $r_0$:</p>
<p>$$ \\frac{1}{a} = \\frac{2}{r_0} - \\frac{v_1^2}{\\mu} = \\frac{2 - (v_1/v_0)^2}{r_0} = \\frac{2 - 1.20^2}{r_0} = \\frac{0.56}{r_0} $$</p>
<p>Since $r_p = a(1 - e) = r_0$, the orbital eccentricity is:</p>
<p>$$ e = 1 - \\frac{r_0}{a} = \\left(\\frac{v_1}{v_0}\\right)^2 - 1 = 1.20^2 - 1 = \\mathbf{0.440} $$</p>

<p><strong>(c) Semimajor Axis &amp; Maximum Distance (2.0 points):</strong><br>
From $r_0 / a = 0.56$ and $r_{\\max} = r_a = a(1 + e)$:</p>
<p>$$ a = \\frac{r_0}{0.56} = \\frac{7.00 \\times 10^6\\ \\mathrm{m}}{0.56} = \\mathbf{1.25 \\times 10^7\\ \\mathrm{m}} \\quad (12{,}500\\ \\mathrm{km}) $$</p>
<p>$$ r_{\\max} = a(1 + e) = (1.25 \\times 10^7)(1.44) = \\mathbf{1.80 \\times 10^7\\ \\mathrm{m}} \\quad (18{,}000\\ \\mathrm{km}) $$</p>

<p><strong>(d) New Orbital Period &amp; Comparison with Original Period (2.5 points):</strong><br>
By Kepler's third law, $T = 2\\pi\\sqrt{a^3 / \\mu}$:</p>
<p>$$ T_0 = 2\\pi\\sqrt{\\frac{r_0^3}{\\mu}} = 5830\\ \\mathrm{s} \\approx 97.2\\ \\mathrm{min} $$</p>
<p>$$ T_1 = 2\\pi\\sqrt{\\frac{a^3}{\\mu}} = T_0\\left(\\frac{a}{r_0}\\right)^{3/2} = \\frac{T_0}{(0.56)^{3/2}} = \\mathbf{1.39 \\times 10^4\\ \\mathrm{s}} \\approx \\mathbf{231.8\\ \\mathrm{min}} \\ (3.86\\ \\mathrm{h}) $$</p>
<p>Thus the new period is larger by a factor of $T_1 / T_0 = (1/0.56)^{3/2} = \\mathbf{2.39}$ (an increase of $139\\%$).</p>

<p><strong>(e) Minimum Percentage Speed Increase for Escape (1.5 points):</strong><br>
Escape requires zero total specific orbital energy ($v_{\\mathrm{esc}} = \\sqrt{2\\mu/r_0} = \\sqrt{2}\\,v_0$), so the minimum fractional increase in initial circular speed is:</p>
<p>$$ \\frac{v_{\\mathrm{esc}} - v_0}{v_0} = \\sqrt{2} - 1 \\approx 0.4142 \\implies \\mathbf{41.4\\%} $$</p>`
    },

    // Day 51 — 08.12.2026 (2026-W50)
    "2026-12-08": {
        type: "potd",
        date: "2026-12-08",
        startDate: "2026-12-08",
        endDate: "2026-12-08",
        isoWeek: "2026-W50",
        monthKey: "2026-12",
        uniqueId: "potd_2026_12_08",
        dayNumber: 51,
        scheduledDate: "08.12.2026",
        points: 10.0,
        title: "The Disappearing Star",
        author: "Albert",
        module: "T4 · Photometry & Eclipsing Binaries",
        difficultyClass: "easy",
        difficultyText: "3.2 / 10.0",
        description: `<p>An unresolved binary star system consists of two stars, A and B, having apparent magnitudes</p>
<p>$$ m_A = 5.00, \\qquad m_B = 6.00. $$</p>
<p>The measurements are taken outside an eclipse and include a common foreground extinction of</p>
<p>$$ A_V = 0.40\\ \\text{magnitudes}. $$</p>
<p>Assume that both stars are at the same distance and that no other sources of light contribute to the observed flux.</p>
<ol type="a" style="padding-left: 20px; line-height: 1.8;">
    <li>Calculate the flux ratio \\(F_A / F_B\\). <em>(1.5 points)</em></li>
    <li>Determine the apparent magnitude of the unresolved binary system. <em>(2.5 points)</em></li>
    <li>During a total eclipse, star A becomes completely obscured by star B. Calculate the new apparent magnitude and the magnitude change of the system. <em>(2.0 points)</em></li>
    <li>The binary system is located at a distance of \\(100\\ \\mathrm{pc}\\). Determine its combined absolute visual magnitude, correcting for the foreground extinction. <em>(2.5 points)</em></li>
    <li>Suppose the distance to the binary system were doubled, while its intrinsic luminosity and foreground extinction remained unchanged. How would its apparent magnitude change? <em>(1.5 points)</em></li>
</ol>
<p><strong>Reference relations:</strong></p>
<p>$$ m_1 - m_2 = -2.5 \\log_{10}\\left(\\frac{F_1}{F_2}\\right), \\qquad m - M = 5 \\log_{10}\\left(\\frac{d}{10\\ \\mathrm{pc}}\\right) + A_V. $$</p>`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 16px;">Concept: Pogson's magnitude–flux scale, combined photometry of unresolved binaries, total eclipse depth, and extinction-corrected distance modulus.</p>

<img src="assets/img/figures/potd/potd_2026_12_08_sol.svg" alt="POTD Day 51 Solution — Unresolved Binary Eclipse Photometry &amp; Extinction" class="user-diagram" onclick="window.openImageModal(this)">

<p><strong>(a) Flux Ratio $F_A / F_B$ (1.5 points):</strong><br>
Because both stars share the same foreground extinction $A_V$, extinction cancels in $m_A - m_B$. Applying Pogson's equation:</p>
<p>$$ \\frac{F_A}{F_B} = 10^{-0.4(m_A - m_B)} = 10^{-0.4(5.00 - 6.00)} = 10^{0.4} = \\mathbf{2.512} $$</p>

<p><strong>(b) Combined Apparent Magnitude (2.5 points):</strong><br>
For an unresolved binary, observed fluxes add linearly: $F_{\\mathrm{tot}} = F_A + F_B = F_A\\left(1 + F_B/F_A\\right)$.</p>
<p>$$ m_{\\mathrm{tot}} = m_A - 2.5\\log_{10}\\!\\left(1 + \\frac{F_B}{F_A}\\right) = 5.00 - 2.5\\log_{10}\\!\\left(1 + 10^{-0.4}\\right) = 5.00 - 2.5\\log_{10}(1.3981) = \\mathbf{4.64\\ \\mathrm{mag}} \\quad (4.636\\ \\mathrm{mag}) $$</p>

<p><strong>(c) Total Eclipse Magnitude &amp; Depth (2.0 points):</strong><br>
When star A is completely occulted by star B, only star B's flux reaches the observer, so the new apparent magnitude is simply:</p>
<p>$$ m_{\\mathrm{ecl}} = m_B = \\mathbf{6.00\\ \\mathrm{mag}} $$</p>
<p>The magnitude increases (the system becomes fainter) by:</p>
<p>$$ \\Delta m = m_{\\mathrm{ecl}} - m_{\\mathrm{tot}} = 6.00 - 4.636 = \\mathbf{+1.36\\ \\mathrm{mag}} \\quad (+1.364\\ \\mathrm{mag}) $$</p>

<p><strong>(d) Extinction-Corrected Combined Absolute Magnitude (2.5 points):</strong><br>
At $d = 100\\ \\mathrm{pc}$, the true distance modulus is $\\mu = 5\\log_{10}(100/10) = 5.00\\ \\mathrm{mag}$. Subtracting both $\\mu$ and $A_V = 0.40\\ \\mathrm{mag}$:</p>
<p>$$ M_{\\mathrm{tot}} = m_{\\mathrm{tot}} - 5\\log_{10}\\!\\left(\\frac{d}{10\\ \\mathrm{pc}}\\right) - A_V = 4.636 - 5.00 - 0.40 = \\mathbf{-0.76\\ \\mathrm{mag}} \\quad (-0.764\\ \\mathrm{mag}) $$</p>

<p><strong>(e) Effect of Doubling the Distance (1.5 points):</strong><br>
With $M_{\\mathrm{tot}}$ and $A_V$ unchanged, doubling $d \\to 2d$ reduces observed flux by a factor of $4$ (inverse-square law), increasing the apparent magnitude by:</p>
<p>$$ \\Delta m_d = 5\\log_{10}(2) = \\mathbf{+1.51\\ \\mathrm{mag}} \\quad (+1.505\\ \\mathrm{mag},\\ \\text{making } m' = 6.14\\ \\mathrm{mag}) $$</p>`
    },

    // Day 52 — 09.12.2026 (2026-W50)
    "2026-12-09": {
        type: "potd",
        date: "2026-12-09",
        startDate: "2026-12-09",
        endDate: "2026-12-09",
        isoWeek: "2026-W50",
        monthKey: "2026-12",
        uniqueId: "potd_2026_12_09",
        dayNumber: 52,
        scheduledDate: "09.12.2026",
        points: 10.0,
        title: "Looking Back in Time",
        author: "Albert",
        module: "T12 · Cosmology & the Expanding Universe",
        difficultyClass: "medium",
        difficultyText: "4.6 / 10.0",
        description: `<p>Consider a spatially flat, matter-dominated universe with a cosmological constant equal to zero. Its expansion rate is described by</p>
<p>$$ H(z) = H_0 (1+z)^{3/2}, $$</p>
<p>where \\(H_0 = 70\\ \\mathrm{km\\,s^{-1}\\,Mpc^{-1}}\\).</p>
<p>A distant galaxy is observed at a cosmological redshift of \\(z = 2.00\\). Assume that the universe follows the Friedmann equations and neglect radiation.</p>
<ol type="a" style="padding-left: 20px; line-height: 1.8;">
    <li>Determine the ratio between the scale factor at the time the observed light was emitted and its present value. <em>(1.0 point)</em></li>
    <li>Calculate the value of the Hubble parameter at the time of emission. <em>(1.5 points)</em></li>
    <li>The comoving radial distance to the galaxy is given by
    $$ D_C = c \\int_0^z \\frac{dz'}{H(z')}. $$
    Evaluate this integral and determine the comoving distance. <em>(2.5 points)</em></li>
    <li>Calculate the luminosity distance of the galaxy using \\(D_L = (1+z) D_C\\). <em>(1.0 point)</em></li>
    <li>Derive an expression for the lookback time
    $$ t_L = \\int_0^z \\frac{dz'}{(1+z') H(z')}. $$
    Calculate the lookback time in billions of years. <em>(2.5 points)</em></li>
    <li>Determine the age of the universe when the observed light was emitted. <em>(1.5 points)</em></li>
</ol>
<p><strong>Constants:</strong></p>
<p>$$ c = 2.998 \\times 10^5\\ \\mathrm{km\\,s^{-1}}, \\qquad 1\\ \\mathrm{Mpc} = 3.086 \\times 10^{19}\\ \\mathrm{km}, \\qquad 1\\ \\mathrm{Gyr} = 3.156 \\times 10^{16}\\ \\mathrm{s}. $$</p>`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 16px;">Concept: Einstein–de Sitter ($\\Omega_m = 1,\\ \\Omega_\\Lambda = 0$) cosmological kinematics, comoving and luminosity distances, and exact lookback-time integration.</p>

<img src="assets/img/figures/potd/potd_2026_12_09_sol.svg" alt="POTD Day 52 Solution — Einstein–de Sitter Expansion Rate &amp; Lookback Time" class="user-diagram" onclick="window.openImageModal(this)">

<p><strong>(a) Scale Factor Ratio at Emission (1.0 point):</strong><br>
By definition of cosmological redshift, $1 + z = a_0 / a(t_e)$:</p>
<p>$$ \\frac{a(t_e)}{a_0} = \\frac{1}{1 + z} = \\frac{1}{1 + 2.00} = \\mathbf{\\frac{1}{3} \\approx 0.333} $$</p>

<p><strong>(b) Hubble Parameter at Emission (1.5 points):</strong><br>
Evaluating $H(z) = H_0(1+z)^{3/2}$ at $z = 2.00$:</p>
<p>$$ H(2) = 70\\,(3)^{3/2} = 70 \\times 3\\sqrt{3} = \\mathbf{364\\ \\mathrm{km\\,s^{-1}\\,Mpc^{-1}}} \\quad (363.7\\ \\mathrm{km\\,s^{-1}\\,Mpc^{-1}}) $$</p>

<p><strong>(c) Comoving Radial Distance $D_C$ (2.5 points):</strong><br>
Substituting $H(z') = H_0(1+z')^{3/2}$ into the integral with $u = 1 + z'$:</p>
<p>$$ D_C = \\frac{c}{H_0}\\int_0^z (1+z')^{-3/2}\\,dz' = \\frac{c}{H_0}\\left[-2(1+z')^{-1/2}\\right]_0^z = \\frac{2c}{H_0}\\left(1 - \\frac{1}{\\sqrt{1+z}}\\right) $$</p>
<p>With $c/H_0 = (2.998 \\times 10^5)/70 = 4282.9\\ \\mathrm{Mpc}$ and $z = 2.00$:</p>
<p>$$ D_C = 2(4282.9\\ \\mathrm{Mpc})\\left(1 - \\frac{1}{\\sqrt{3}}\\right) = 8565.7 \\times 0.42265 = \\mathbf{3.62 \\times 10^3\\ \\mathrm{Mpc}} = \\mathbf{3.62\\ \\mathrm{Gpc}} $$</p>

<p><strong>(d) Luminosity Distance $D_L$ (1.0 point):</strong><br>
In a spatially flat universe ($k = 0$), $D_L = (1 + z)D_C$:</p>
<p>$$ D_L = (1 + 2.00)(3620.3\\ \\mathrm{Mpc}) = \\mathbf{1.09 \\times 10^4\\ \\mathrm{Mpc}} = \\mathbf{10.86\\ \\mathrm{Gpc}} $$</p>

<p><strong>(e) Lookback Time $t_L$ (2.5 points):</strong><br>
Evaluating the exact integral in the Einstein–de Sitter metric:</p>
<p>$$ t_L = \\frac{1}{H_0}\\int_0^z (1+z')^{-5/2}\\,dz' = \\frac{1}{H_0}\\left[-\\frac{2}{3}(1+z')^{-3/2}\\right]_0^z = \\frac{2}{3 H_0}\\left[1 - (1+z)^{-3/2}\\right] $$</p>
<p>First convert the Hubble time $t_H = 1/H_0$ into gigayears:</p>
<p>$$ t_H = \\frac{1\\ \\mathrm{Mpc}}{70\\ \\mathrm{km\\,s^{-1}}} = \\frac{3.086 \\times 10^{19}\\ \\mathrm{km}}{70\\ \\mathrm{km\\,s^{-1}}} = 4.4086 \\times 10^{17}\\ \\mathrm{s} = \\frac{4.4086 \\times 10^{17}}{3.156 \\times 10^{16}}\\ \\mathrm{Gyr} = 13.969\\ \\mathrm{Gyr} $$</p>
<p>Hence the present age is $t_0 = \\frac{2}{3}t_H = 9.313\\ \\mathrm{Gyr}$, and the lookback time to $z = 2.00$ is:</p>
<p>$$ t_L = 9.313\\left(1 - 3^{-3/2}\\right)\\ \\mathrm{Gyr} = 9.313(0.80755)\\ \\mathrm{Gyr} = \\mathbf{7.52\\ \\mathrm{Gyr}} $$</p>

<p><strong>(f) Age of the Universe at Emission (1.5 points):</strong><br>
Taking $z \\to \\infty$ in $t_L$ confirms the present age $t_0 = \\frac{2}{3 H_0} = 9.313\\ \\mathrm{Gyr}$, so the cosmic age at $z = 2.00$ is:</p>
<p>$$ t(z=2) = t_0 - t_L = \\frac{2}{3 H_0}(1+z)^{-3/2} = \\frac{9.313}{3\\sqrt{3}}\\ \\mathrm{Gyr} = \\mathbf{1.79\\ \\mathrm{Gyr}} $$</p>`
    },

    // Day 53 — 10.12.2026 (2026-W50)
    "2026-12-10": {
        type: "potd",
        date: "2026-12-10",
        startDate: "2026-12-10",
        endDate: "2026-12-10",
        isoWeek: "2026-W50",
        monthKey: "2026-12",
        uniqueId: "potd_2026_12_10",
        dayNumber: 53,
        scheduledDate: "10.12.2026",
        points: 10.0,
        title: "A Relativistic Messenger",
        author: "Albert",
        module: "T2 · Special Relativity & Spectroscopy",
        difficultyClass: "medium",
        difficultyText: "3.9 / 10.0",
        description: `<p>A spacecraft travels through space at a constant velocity of \\(0.60c\\) relative to an observer on Earth. The spacecraft emits short flashes of light at regular intervals of \\(2.00\\ \\mathrm{s}\\), as measured by a clock aboard the spacecraft.</p>
<p>Each flash contains a spectral line with a rest-frame wavelength of</p>
<p>$$ \\lambda_0 = 656.3\\ \\mathrm{nm}. $$</p>
<p>The spacecraft moves directly towards the observer, passes the observer, and continues moving away at the same speed. Neglect acceleration during the observation.</p>
<img src="assets/img/figures/potd/potd_2026_12_10_desc.svg" alt="POTD Day 53 — Relativistic Spacecraft Approach &amp; Recession Geometry" class="user-diagram" onclick="window.openImageModal(this)">
<ol type="a" style="padding-left: 20px; line-height: 1.8;">
    <li>Calculate the Lorentz factor \\(\\gamma\\) of the spacecraft. <em>(1.5 points)</em></li>
    <li>Determine the wavelength of the spectral line measured by the observer while the spacecraft approaches Earth. <em>(2.0 points)</em></li>
    <li>Calculate the time interval between successive flashes as measured by the observer during the approach. <em>(2.0 points)</em></li>
    <li>Repeat parts (b) and (c) after the spacecraft has passed the observer and is receding. <em>(2.5 points)</em></li>
    <li>Explain why the observed time interval is not obtained simply by multiplying the spacecraft's proper time interval by the Lorentz factor. <em>(2.0 points)</em></li>
</ol>
<p><strong>Reference relation:</strong></p>
<p>$$ \\lambda_{\\mathrm{obs}} = \\begin{cases} \\lambda_0 \\sqrt{\\dfrac{1-\\beta}{1+\\beta}}, & \\text{approaching source}, \\\\[8pt] \\lambda_0 \\sqrt{\\dfrac{1+\\beta}{1-\\beta}}, & \\text{receding source}, \\end{cases} \\qquad \\beta = \\frac{v}{c}. $$</p>`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 16px;">Concept: Relativistic longitudinal Doppler effect, time dilation versus light-travel-time (Rømer) delay, and Bondi $k$-calculus.</p>

<img src="assets/img/figures/potd/potd_2026_12_10_sol.svg" alt="POTD Day 53 Solution — Exact Minkowski Spacetime &amp; Bondi k-Calculus" class="user-diagram" onclick="window.openImageModal(this)">

<p><strong>(a) Lorentz Factor $\\gamma$ (1.5 points):</strong><br>
With $\\beta = v/c = 0.60$:</p>
<p>$$ \\gamma = \\frac{1}{\\sqrt{1 - \\beta^2}} = \\frac{1}{\\sqrt{1 - 0.36}} = \\frac{1}{0.80} = \\mathbf{1.25} $$</p>

<p><strong>(b) Observed Wavelength During Approach (2.0 points):</strong><br>
For a source approaching directly along the line of sight, the relativistic blueshift factor is:</p>
<p>$$ \\sqrt{\\frac{1 - \\beta}{1 + \\beta}} = \\sqrt{\\frac{0.40}{1.60}} = \\sqrt{\\frac{1}{4}} = \\frac{1}{2} $$</p>
<p>$$ \\lambda_{\\mathrm{app}} = \\lambda_0\\sqrt{\\frac{1 - \\beta}{1 + \\beta}} = 656.3 \\times \\frac{1}{2} = \\mathbf{328.2\\ \\mathrm{nm}} \\quad (328.15\\ \\mathrm{nm}) $$</p>

<p><strong>(c) Observed Flash Interval During Approach (2.0 points):</strong><br>
In Earth's frame, two successive flashes are emitted at coordinate interval $\\Delta t_{\\mathrm{emit}} = \\gamma\\,\\Delta\\tau = 1.25 \\times 2.00 = 2.50\\ \\mathrm{s}$. During that interval the spacecraft moves closer to Earth by $v\\,\\Delta t_{\\mathrm{emit}}$, shortening the second flash's light-travel time by $(v/c)\\Delta t_{\\mathrm{emit}} = \\beta\\,\\Delta t_{\\mathrm{emit}}$:</p>
<p>$$ \\Delta t_{\\mathrm{app}} = \\Delta t_{\\mathrm{emit}}(1 - \\beta) = \\gamma(1 - \\beta)\\,\\Delta\\tau = \\Delta\\tau\\sqrt{\\frac{1 - \\beta}{1 + \\beta}} = 2.00 \\times \\frac{1}{2} = \\mathbf{1.00\\ \\mathrm{s}} $$</p>

<p><strong>(d) Observed Wavelength &amp; Interval During Recession (2.5 points):</strong><br>
After passing Earth, the Doppler factor inverts to $\\sqrt{\\frac{1+\\beta}{1-\\beta}} = \\sqrt{\\frac{1.60}{0.40}} = 2$:</p>
<p>$$ \\lambda_{\\mathrm{rec}} = \\lambda_0\\sqrt{\\frac{1 + \\beta}{1 - \\beta}} = 656.3 \\times 2 = \\mathbf{1312.6\\ \\mathrm{nm}} $$</p>
<p>$$ \\Delta t_{\\mathrm{rec}} = \\gamma(1 + \\beta)\\,\\Delta\\tau = \\Delta\\tau\\sqrt{\\frac{1 + \\beta}{1 - \\beta}} = 2.00 \\times 2 = \\mathbf{4.00\\ \\mathrm{s}} $$</p>

<p><strong>(e) Physical Distinction from Pure Time Dilation (2.0 points):</strong><br>
Multiplying by $\\gamma$ alone ($\\Delta t_{\\mathrm{emit}} = \\gamma\\,\\Delta\\tau = 2.50\\ \\mathrm{s}$) yields the coordinate time between <em>emission events</em> measured by synchronized clocks stationary in Earth's frame at the spacecraft's successive positions. A single observer receiving the flashes must also account for the changing <strong>light-travel-time delay</strong>: each subsequent flash is emitted from a distance shifted by $\\mp v\\,\\Delta t_{\\mathrm{emit}}$, adding the propagation factor $(1 \\mp \\beta)$. Combining time dilation ($\\gamma$) with finite light-speed propagation ($1 \\mp \\beta$) produces the exact relativistic Doppler factor $\\sqrt{(1 \\mp \\beta)/(1 \\pm \\beta)}$—identical for both wave crests (period/wavelength) and macroscopic light pulses.</p>`
    },

    // Day 54 — 11.12.2026 (2026-W50)
    "2026-12-11": {
        type: "potd",
        date: "2026-12-11",
        startDate: "2026-12-11",
        endDate: "2026-12-11",
        isoWeek: "2026-W50",
        monthKey: "2026-12",
        uniqueId: "potd_2026_12_11",
        dayNumber: 54,
        scheduledDate: "11.12.2026",
        points: 10.0,
        title: "Measuring an Impossible Star",
        author: "Albert",
        module: "T2 & T4 · Stellar Astrophysics & Blackbody Radiation",
        difficultyClass: "medium",
        difficultyText: "4.1 / 10.0",
        description: `<p>An astronomer observes a distant star and measures its bolometric flux, angular diameter, and parallax:</p>
<p>$$ F = 2.00 \\times 10^{-8}\\ \\mathrm{W\\,m^{-2}}, \\qquad \\theta = 0.0200'', \\qquad p = 10.0\\ \\mathrm{mas}. $$</p>
<p>Assume that the star radiates as a perfect blackbody and that interstellar extinction is negligible. Remember that the angular diameter is twice the angular radius.</p>
<ol type="a" style="padding-left: 20px; line-height: 1.8;">
    <li>Determine the distance to the star in parsecs. <em>(1.0 point)</em></li>
    <li>Calculate the star's physical radius in metres and express it in solar radii. <em>(2.0 points)</em></li>
    <li>Using the measured bolometric flux and angular diameter, derive an expression for the star's effective temperature that does not depend on its distance. <em>(2.0 points)</em></li>
    <li>Calculate its effective temperature. <em>(1.5 points)</em></li>
    <li>Determine its luminosity in watts and in solar luminosities. <em>(2.0 points)</em></li>
    <li>Based on your results, identify the approximate type of star this object could represent. <em>(1.5 points)</em></li>
</ol>
<p><strong>Reference relations &amp; constants:</strong></p>
<p>$$ F = \\frac{L}{4\\pi d^2}, \\qquad L = 4\\pi R^2 \\sigma T^4, $$</p>
<p>$$ \\sigma = 5.6704 \\times 10^{-8}\\ \\mathrm{W\\,m^{-2}\\,K^{-4}}, \\qquad R_\\odot = 6.957 \\times 10^8\\ \\mathrm{m}, $$</p>
<p>$$ L_\\odot = 3.828 \\times 10^{26}\\ \\mathrm{W}, \\qquad 1\\ \\mathrm{pc} = 3.086 \\times 10^{16}\\ \\mathrm{m}. $$</p>`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 16px;">Concept: Trigonometric parallax, interferometric angular diameter, distance-independent effective temperature via Stefan–Boltzmann surface brightness, and H–R diagram classification.</p>

<img src="assets/img/figures/potd/potd_2026_12_11_sol.svg" alt="POTD Day 54 Solution — H–R Diagram Constant-Radius Lines &amp; Red Supergiant" class="user-diagram" onclick="window.openImageModal(this)">

<p><strong>(a) Distance from Parallax (1.0 point):</strong><br>
Converting $p = 10.0\\ \\mathrm{mas} = 0.0100''$:</p>
<p>$$ d = \\frac{1}{p('')}\\ \\mathrm{pc} = \\frac{1}{0.0100}\\ \\mathrm{pc} = \\mathbf{100\\ \\mathrm{pc}} \\quad (= 3.086 \\times 10^{18}\\ \\mathrm{m}) $$</p>

<p><strong>(b) Physical Stellar Radius (2.0 points):</strong><br>
Converting the angular diameter to radians, $\\theta = \\frac{0.0200''}{206264.8''\\,\\mathrm{rad}^{-1}} = 9.6963 \\times 10^{-8}\\ \\mathrm{rad}$. Since the angular radius is $\\theta/2$:</p>
<p>$$ R = \\frac{\\theta}{2}\\,d = \\frac{9.6963 \\times 10^{-8}}{2}(3.086 \\times 10^{18}\\ \\mathrm{m}) = \\mathbf{1.496 \\times 10^{11}\\ \\mathrm{m}} \\approx \\mathbf{1.00\\ \\mathrm{AU}} $$</p>
<p>$$ \\frac{R}{R_\\odot} = \\frac{1.496 \\times 10^{11}}{6.957 \\times 10^8} = \\mathbf{215\\,R_\\odot} \\quad (215.1\\,R_\\odot) $$</p>

<p><strong>(c) Distance-Independent Expression for $T_{\\mathrm{eff}}$ (2.0 points):</strong><br>
Substituting $L = 4\\pi R^2 \\sigma T_{\\mathrm{eff}}^4$ into $F = L/(4\\pi d^2)$ and using $R/d = \\theta/2$:</p>
<p>$$ F = \\sigma T_{\\mathrm{eff}}^4 \\left(\\frac{R}{d}\\right)^2 = \\sigma T_{\\mathrm{eff}}^4 \\left(\\frac{\\theta}{2}\\right)^2 = \\frac{1}{4}\\sigma T_{\\mathrm{eff}}^4 \\theta^2 \\implies \\mathbf{T_{\\mathrm{eff}} = \\left(\\frac{4F}{\\sigma \\theta^2}\\right)^{1/4}} $$</p>
<p>Because both $F$ and solid angle $\\Omega = \\pi(\\theta/2)^2$ scale as $d^{-2}$, the distance cancels out identically (conservation of specific intensity in empty space).</p>

<p><strong>(d) Effective Temperature (1.5 points):</strong><br>
Substituting $F = 2.00 \\times 10^{-8}\\ \\mathrm{W\\,m^{-2}}$, $\\sigma = 5.6704 \\times 10^{-8}\\ \\mathrm{W\\,m^{-2}\\,K^{-4}}$, and $\\theta = 9.6963 \\times 10^{-8}\\ \\mathrm{rad}$:</p>
<p>$$ T_{\\mathrm{eff}} = \\left[\\frac{4(2.00 \\times 10^{-8})}{(5.6704 \\times 10^{-8})(9.6963 \\times 10^{-8})^2}\\right]^{1/4} = \\left(1.5006 \\times 10^{14}\\ \\mathrm{K}^4\\right)^{1/4} = \\mathbf{3500\\ \\mathrm{K}} $$</p>

<p><strong>(e) Bolometric Luminosity (2.0 points):</strong><br>
Using $L = 4\\pi d^2 F$ (equivalently $4\\pi R^2 \\sigma T_{\\mathrm{eff}}^4$):</p>
<p>$$ L = 4\\pi (3.086 \\times 10^{18}\\ \\mathrm{m})^2 (2.00 \\times 10^{-8}\\ \\mathrm{W\\,m^{-2}}) = \\mathbf{2.39 \\times 10^{30}\\ \\mathrm{W}} $$</p>
<p>$$ \\frac{L}{L_\\odot} = \\frac{2.3935 \\times 10^{30}}{3.828 \\times 10^{26}} = \\mathbf{6.25 \\times 10^3\\,L_\\odot} \\quad (6253\\,L_\\odot) $$</p>

<p><strong>(f) Stellar Classification (1.5 points):</strong><br>
With a cool photosphere ($T_{\\mathrm{eff}} = 3500\\ \\mathrm{K}$, spectral class early-to-mid M), enormous radius ($R \\approx 215\\,R_\\odot \\approx 1\\ \\mathrm{AU}$), and high luminosity ($L \\approx 6.25 \\times 10^3\\,L_\\odot$), the star sits in the upper-right region of the H–R diagram: it is a <strong>cool, evolved M-type bright red giant / asymptotic giant branch (AGB) star or low-luminosity red supergiant</strong> (physically reminiscent of Mira or a compact Betelgeuse-like giant).</p>`
    },

    // Day 55 — 12.12.2026 (2026-W50)
    "2026-12-12": {
        type: "potd",
        date: "2026-12-12",
        startDate: "2026-12-12",
        endDate: "2026-12-12",
        isoWeek: "2026-W50",
        monthKey: "2026-12",
        uniqueId: "potd_2026_12_12",
        dayNumber: 55,
        scheduledDate: "12.12.2026",
        points: 10.0,
        title: "The Dance of Two Stars",
        author: "Albert",
        module: "T4 · Visual–Spectroscopic Binaries & Kepler's Laws",
        difficultyClass: "medium",
        difficultyText: "4.4 / 10.0",
        description: `<p>An astronomer studies a binary star system using both astrometric and spectroscopic observations. The orbital elements have been determined from a Keplerian fit:</p>
<ul style="padding-left: 20px; line-height: 1.75; margin-bottom: 14px;">
    <li>Distance to the system: \\(d = 25.0\\ \\mathrm{pc}\\)</li>
    <li>True angular semimajor axis of the relative orbit: \\(\\alpha = 0.800''\\)</li>
    <li>Angular semimajor axis of star A's orbit around the barycentre: \\(\\alpha_A = 0.300''\\)</li>
    <li>Orbital period: \\(P = 40.0\\ \\text{years}\\)</li>
    <li>Orbital eccentricity: \\(e = 0.400\\)</li>
    <li>Radial-velocity semi-amplitude of star A: \\(K_A = 5.28\\ \\mathrm{km\\,s^{-1}}\\)</li>
</ul>
<p>The angular semimajor axes above are the true (deprojected) values, not the semimajor axes of the apparent projected ellipses. Assume that the two stars are the only significant masses in the system.</p>
<img src="assets/img/figures/potd/potd_2026_12_12_desc.svg" alt="POTD Day 55 — Eccentric Astrometric-Spectroscopic Binary Barycentric Orbits" class="user-diagram" onclick="window.openImageModal(this)">
<ol type="a" style="padding-left: 20px; line-height: 1.8;">
    <li>Determine the physical semimajor axis \\(a\\) of the relative orbit in astronomical units. <em>(1.0 point)</em></li>
    <li>Determine the physical semimajor axes \\(a_A\\) and \\(a_B\\) of the individual stellar orbits around the barycentre. <em>(1.0 point)</em></li>
    <li>Calculate the total mass \\(M_A + M_B\\) of the system in solar masses. <em>(1.5 points)</em></li>
    <li>Determine the mass ratio \\(M_B / M_A\\) and calculate the individual masses of the two stars. <em>(1.5 points)</em></li>
    <li>Use the radial-velocity semi-amplitude of star A to determine the orbital inclination \\(i\\). You may use
    $$ K_A = \\frac{2\\pi a_A \\sin i}{P \\sqrt{1 - e^2}}. $$ <em>(2.0 points)</em></li>
    <li>Calculate the minimum and maximum distances between the two stars during their orbit. Also determine the ratio of their relative orbital speeds at periastron and apastron. <em>(1.5 points)</em></li>
    <li>Predict the radial-velocity semi-amplitude \\(K_B\\) of star B and explain why it differs from \\(K_A\\). <em>(1.5 points)</em></li>
</ol>
<p><strong>Reference relations &amp; constants:</strong></p>
<p>$$ \\frac{M_A + M_B}{M_\\odot} = \\frac{(a / \\mathrm{AU})^3}{(P / \\mathrm{year})^2}, \\qquad a(\\mathrm{AU}) = \\alpha('')\\, d(\\mathrm{pc}), $$</p>
<p>$$ 1\\ \\mathrm{AU\\,yr^{-1}} = 4.74047\\ \\mathrm{km\\,s^{-1}}. $$</p>`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 16px;">Concept: Visual–spectroscopic binary synthesis, barycentric scaling, Kepler's third law, inclination from RV semi-amplitude, and angular-momentum conservation at apsides.</p>

<img src="assets/img/figures/potd/potd_2026_12_12_sol.svg" alt="POTD Day 55 Solution — Barycentric Masses, Inclination &amp; Eccentric RV Curves" class="user-diagram" onclick="window.openImageModal(this)">

<p><strong>(a) Relative Semimajor Axis $a$ (1.0 point):</strong></p>
<p>$$ a = \\alpha('')\\,d(\\mathrm{pc}) = 0.800 \\times 25.0 = \\mathbf{20.0\\ \\mathrm{AU}} $$</p>

<p><strong>(b) Individual Barycentric Semimajor Axes $a_A$ and $a_B$ (1.0 point):</strong><br>
Since $a = a_A + a_B$:</p>
<p>$$ a_A = \\alpha_A('')\\,d(\\mathrm{pc}) = 0.300 \\times 25.0 = \\mathbf{7.50\\ \\mathrm{AU}}, \\qquad a_B = a - a_A = 20.0 - 7.50 = \\mathbf{12.5\\ \\mathrm{AU}} $$</p>

<p><strong>(c) Total System Mass (1.5 points):</strong><br>
Applying Kepler's third law in solar units:</p>
<p>$$ \\frac{M_A + M_B}{M_\\odot} = \\frac{a^3}{P^2} = \\frac{20.0^3}{40.0^2} = \\frac{8000}{1600} = \\mathbf{5.00\\,M_\\odot} $$</p>

<p><strong>(d) Mass Ratio &amp; Individual Masses (1.5 points):</strong><br>
By definition of the barycentre, $M_A a_A = M_B a_B$, so:</p>
<p>$$ \\frac{M_B}{M_A} = \\frac{a_A}{a_B} = \\frac{7.50}{12.5} = \\mathbf{0.600} \\quad \\left(= \\frac{3}{5}\\right) $$</p>
<p>Solving $M_A(1 + 0.600) = 5.00\\,M_\\odot$ gives:</p>
<p>$$ M_A = \\frac{5.00}{1.600} = \\mathbf{3.125\\,M_\\odot} \\approx \\mathbf{3.13\\,M_\\odot}, \\qquad M_B = 5.00 - 3.125 = \\mathbf{1.875\\,M_\\odot} \\approx \\mathbf{1.88\\,M_\\odot} $$</p>

<p><strong>(e) Orbital Inclination $i$ (2.0 points):</strong><br>
First compute the edge-on ($i = 90^\\circ$) radial-velocity semi-amplitude of star A:</p>
<p>$$ K_{A,\\max} = \\frac{2\\pi a_A}{P\\sqrt{1 - e^2}} = \\frac{2\\pi (7.50\\ \\mathrm{AU})}{(40.0\\ \\mathrm{yr})\\sqrt{1 - 0.400^2}} = \\frac{47.1239}{40.0 \\times 0.91652}\\ \\mathrm{AU\\,yr^{-1}} = 1.2854\\ \\mathrm{AU\\,yr^{-1}} $$</p>
<p>Converting to $\\mathrm{km\\,s^{-1}}$: $K_{A,\\max} = 1.2854 \\times 4.74047 = 6.093\\ \\mathrm{km\\,s^{-1}}$. Therefore:</p>
<p>$$ \\sin i = \\frac{K_A}{K_{A,\\max}} = \\frac{5.28}{6.0934} = 0.8665 \\implies i = \\arcsin(0.8665) = \\mathbf{60.1^\\circ} \\quad (60.05^\\circ) $$</p>

<p><strong>(f) Extreme Separations &amp; Apsidal Speed Ratio (1.5 points):</strong><br>
At periastron and apastron:</p>
<p>$$ r_{\\min} = a(1 - e) = 20.0(0.600) = \\mathbf{12.0\\ \\mathrm{AU}}, \\qquad r_{\\max} = a(1 + e) = 20.0(1.400) = \\mathbf{28.0\\ \\mathrm{AU}} $$</p>
<p>Because specific orbital angular momentum $h = r_{\\min} v_{\\mathrm{peri}} = r_{\\max} v_{\\mathrm{apa}}$ is conserved (velocity is perpendicular to the radius vector at both apsides):</p>
<p>$$ \\frac{v_{\\mathrm{peri}}}{v_{\\mathrm{apa}}} = \\frac{r_{\\max}}{r_{\\min}} = \\frac{1 + e}{1 - e} = \\frac{1.400}{0.600} = \\mathbf{\\frac{7}{3} \\approx 2.33} $$</p>

<p><strong>(g) Radial-Velocity Semi-Amplitude of Star B (1.5 points):</strong><br>
Both stars share the same $P$, $e$, and $i$, so $K \\propto a_{\\mathrm{star}} \\propto M_{\\mathrm{star}}^{-1}$ (linear momentum conservation in the barycentric frame, $M_A v_A = M_B v_B$):</p>
<p>$$ K_B = K_A\\,\\frac{a_B}{a_A} = K_A\\,\\frac{M_A}{M_B} = 5.28 \\times \\frac{12.5}{7.50} = 5.28 \\times \\frac{5}{3} = \\mathbf{8.80\\ \\mathrm{km\\,s^{-1}}} $$</p>
<p>Star B has a larger radial-velocity semi-amplitude because it is less massive than star A, so it orbits further from the barycentre ($a_B > a_A$) and must travel faster to complete an orbit in the same period $P$.</p>`
    },

    // Day 56 — 13.12.2026 (2026-W50)
    "2026-12-13": {
        type: "potd",
        date: "2026-12-13",
        startDate: "2026-12-13",
        endDate: "2026-12-13",
        isoWeek: "2026-W50",
        monthKey: "2026-12",
        uniqueId: "potd_2026_12_13",
        dayNumber: 56,
        scheduledDate: "13.12.2026",
        points: 10.0,
        title: "The Clock in the Dark",
        author: "Albert",
        module: "T8 · Pulsar Astrophysics & Neutron-Star Spin-Down",
        difficultyClass: "medium",
        difficultyText: "4.5 / 10.0",
        description: `<p>A radio pulsar is a rotating neutron star whose emission is observed as a sequence of highly regular pulses. Timing observations show that its rotation period is slowly increasing. At the present epoch, the measured period and its time derivative are</p>
<p>$$ P = 0.1000\\ \\mathrm{s}, \\qquad \\dot{P} = 1.00 \\times 10^{-14}\\ \\mathrm{s\\,s^{-1}}. $$</p>
<p>Assume that the neutron star has a constant moment of inertia</p>
<p>$$ I = 1.00 \\times 10^{38}\\ \\mathrm{kg\\,m^2} $$</p>
<p>and that its rotational energy is gradually lost through its spin-down. For the magnetic-field estimate, use the standard canonical-neutron-star approximation given below.</p>
<ol type="a" style="padding-left: 20px; line-height: 1.8;">
    <li>Calculate the rotation frequency \\(f\\) and angular velocity \\(\\omega\\) of the pulsar. <em>(1.0 point)</em></li>
    <li>Determine its rotational kinetic energy \\(E_{\\mathrm{rot}} = \\frac{1}{2} I \\omega^2\\). <em>(1.0 point)</em></li>
    <li>Starting from the expression for \\(E_{\\mathrm{rot}}\\), derive a formula for the rate at which rotational energy is lost, \\(\\dot{E}_{\\mathrm{loss}} = -dE_{\\mathrm{rot}}/dt\\), in terms of \\(I\\), \\(P\\), and \\(\\dot{P}\\). Then calculate its present value. <em>(2.0 points)</em></li>
    <li>Express this energy-loss rate in units of the solar luminosity. <em>(1.0 point)</em></li>
    <li>Calculate the characteristic age of the pulsar, \\(\\tau_c = \\frac{P}{2\\dot{P}}\\), and express your answer in years. <em>(1.0 point)</em></li>
    <li>Estimate the pulsar's surface magnetic-field strength using
    $$ B \\simeq 3.2 \\times 10^{19} \\sqrt{P \\dot{P}}\\ \\mathrm{G}, $$
    where \\(P\\) is measured in seconds and \\(\\dot{P}\\) in seconds per second. Give the result in gauss and tesla. <em>(1.5 points)</em></li>
    <li>Assuming that the present energy-loss rate remains approximately constant over the next \\(1000\\) years, estimate the rotational energy lost during that interval and express it as a percentage of the current rotational energy. <em>(1.5 points)</em></li>
    <li>Explain why the characteristic age need not equal the pulsar's true age. State one assumption involved in interpreting \\(\\tau_c\\) as an age estimate. <em>(1.0 point)</em></li>
</ol>
<p><strong>Constants &amp; note:</strong></p>
<p>$$ L_\\odot = 3.828 \\times 10^{26}\\ \\mathrm{W}, \\qquad 1\\ \\mathrm{Gyr} = 10^9\\ \\text{years}, $$</p>
<p>$$ 1\\ \\mathrm{year} = 3.156 \\times 10^7\\ \\mathrm{s}, \\qquad 1\\ \\mathrm{G} = 10^{-4}\\ \\mathrm{T}. $$</p>
<p style="font-size: 0.9rem; color: var(--text-muted);"><em>Note:</em> The magnetic-field expression is an approximate dipole-braking relation for a canonical neutron star; it assumes standard values for the stellar radius and moment of inertia, as well as a conventional magnetic-axis geometry.</p>`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 16px;">Concept: Pulsar rotational energetics, spin-down luminosity $\\dot{E} = 4\\pi^2 I \\dot{P}/P^3$, magnetic dipole braking, and characteristic age assumptions.</p>

<img src="assets/img/figures/potd/potd_2026_12_13_sol.svg" alt="POTD Day 56 Solution — Pulsar P–Pdot Diagram &amp; Characteristic Age" class="user-diagram" onclick="window.openImageModal(this)">

<p><strong>(a) Rotation Frequency &amp; Angular Velocity (1.0 point):</strong></p>
<p>$$ f = \\frac{1}{P} = \\frac{1}{0.1000\\ \\mathrm{s}} = \\mathbf{10.0\\ \\mathrm{Hz}}, \\qquad \\omega = 2\\pi f = \\frac{2\\pi}{P} = \\mathbf{62.83\\ \\mathrm{rad\\,s^{-1}}} $$</p>

<p><strong>(b) Rotational Kinetic Energy (1.0 point):</strong></p>
<p>$$ E_{\\mathrm{rot}} = \\frac{1}{2}I\\omega^2 = \\frac{2\\pi^2 I}{P^2} = \\frac{2\\pi^2 (1.00 \\times 10^{38})}{(0.1000)^2} = \\mathbf{1.974 \\times 10^{41}\\ \\mathrm{J}} $$</p>

<p><strong>(c) Spin-Down Luminosity Derivation &amp; Value (2.0 points):</strong><br>
Differentiating $E_{\\mathrm{rot}} = 2\\pi^2 I P^{-2}$ with respect to time at constant $I$:</p>
<p>$$ \\dot{E}_{\\mathrm{loss}} = -\\frac{dE_{\\mathrm{rot}}}{dt} = -2\\pi^2 I \\left(-2 P^{-3}\\dot{P}\\right) = \\mathbf{\\frac{4\\pi^2 I \\dot{P}}{P^3}} $$</p>
<p>Substituting $I = 1.00 \\times 10^{38}\\ \\mathrm{kg\\,m^2}$, $P = 0.1000\\ \\mathrm{s}$, and $\\dot{P} = 1.00 \\times 10^{-14}\\ \\mathrm{s\\,s^{-1}}$:</p>
<p>$$ \\dot{E}_{\\mathrm{loss}} = \\frac{4\\pi^2 (1.00 \\times 10^{38})(1.00 \\times 10^{-14})}{(0.1000)^3} = \\mathbf{3.948 \\times 10^{28}\\ \\mathrm{W}} $$</p>

<p><strong>(d) Spin-Down Luminosity in Solar Units (1.0 point):</strong></p>
<p>$$ \\frac{\\dot{E}_{\\mathrm{loss}}}{L_\\odot} = \\frac{3.948 \\times 10^{28}}{3.828 \\times 10^{26}} = \\mathbf{103\\,L_\\odot} \\quad (103.1\\,L_\\odot) $$</p>

<p><strong>(e) Characteristic Age $\\tau_c$ (1.0 point):</strong></p>
<p>$$ \\tau_c = \\frac{P}{2\\dot{P}} = \\frac{0.1000}{2(1.00 \\times 10^{-14})} = 5.00 \\times 10^{12}\\ \\mathrm{s} = \\frac{5.00 \\times 10^{12}}{3.156 \\times 10^7}\\ \\mathrm{yr} = \\mathbf{1.58 \\times 10^5\\ \\mathrm{yr}} \\quad (158.4\\ \\mathrm{kyr}) $$</p>

<p><strong>(f) Surface Magnetic-Field Strength (1.5 points):</strong><br>
Evaluating $P\\dot{P} = (0.1000)(1.00 \\times 10^{-14}) = 1.00 \\times 10^{-15}\\ \\mathrm{s}$:</p>
<p>$$ B \\simeq 3.2 \\times 10^{19}\\sqrt{1.00 \\times 10^{-15}}\\ \\mathrm{G} = \\mathbf{1.01 \\times 10^{12}\\ \\mathrm{G}} = \\mathbf{1.01 \\times 10^8\\ \\mathrm{T}} $$</p>

<p><strong>(g) Energy Lost Over 1000 Years (1.5 points):</strong><br>
Over $\\Delta t = 1000\\ \\mathrm{yr} = 3.156 \\times 10^{10}\\ \\mathrm{s}$:</p>
<p>$$ \\Delta E \\approx \\dot{E}_{\\mathrm{loss}}\\,\\Delta t = (3.948 \\times 10^{28})(3.156 \\times 10^{10}) = \\mathbf{1.246 \\times 10^{39}\\ \\mathrm{J}} $$</p>
<p>As a fraction of current rotational energy (noting $\\dot{E}_{\\mathrm{loss}}/E_{\\mathrm{rot}} = 2\\dot{P}/P = 1/\\tau_c$):</p>
<p>$$ \\frac{\\Delta E}{E_{\\mathrm{rot}}} = \\frac{\\Delta t}{\\tau_c} = \\frac{1000}{1.584 \\times 10^5} = 6.31 \\times 10^{-3} = \\mathbf{0.631\\%} $$</p>

<p><strong>(h) Why $\\tau_c$ Need Not Equal the True Age (1.0 point):</strong><br>
Integrating the general spin-down law $\\dot{\\omega} = -K\\omega^n$ gives true age $t_{\\mathrm{true}} = \\frac{P}{(n-1)\\dot{P}}\\left[1 - (P_0/P)^{n-1}\\right]$. Thus $\\tau_c = P/(2\\dot{P})$ equals the true age only under a set of idealizations; if any fails, $\\tau_c \\neq t_{\\mathrm{true}}$: (1) <strong>Negligible birth period ($P_0 \\ll P$)</strong>—if the pulsar was born spinning near its current period, $\\tau_c$ significantly overestimates its true age; (2) <strong>Pure vacuum magnetic dipole braking ($n = 3$)</strong>—pulsar winds, magnetospheric currents, or quadrupole/gravitational-wave torques yield $n \\neq 3$; (3) <strong>Constant magnetic field $B$, inclination angle, and moment of inertia $I$</strong> over the pulsar's lifetime (field decay or glitches alter $\\dot{P}$).</p>`
    },

    // Day 57 — 14.12.2026 (2026-W51)
    "2026-12-14": {
        type: "potd",
        date: "2026-12-14",
        startDate: "2026-12-14",
        endDate: "2026-12-14",
        isoWeek: "2026-W51",
        monthKey: "2026-12",
        uniqueId: "potd_2026_12_14",
        dayNumber: 57,
        scheduledDate: "14.12.2026",
        points: 10.0,
        title: "Diffraction-Limited Spectroscopy of a Close Visual Binary",
        author: "Matei",
        module: "T3 · Astronomical Instrumentation",
        difficultyClass: "easy",
        difficultyText: "2.6 / 10.0",
        description: `<p>A space-based reflecting telescope with a circular primary mirror of diameter \\(D = 2.40\\ \\mathrm{m}\\) observes a face-on binary star system located at a distance \\(d = 50.0\\ \\mathrm{pc}\\). The two stars have a projected physical separation of \\(s = 5.00\\ \\mathrm{AU}\\).</p>
<p>The telescope is equipped with both an optical/near-infrared imager operating at the diffraction limit and a high-resolution echelle spectrograph with resolving power \\(R = \\lambda / \\Delta\\lambda = 45{,}000\\).</p>
<img src="assets/img/figures/potd/potd_2026_12_14_desc.svg" alt="POTD Day 57 — Face-On Visual Binary Observed by 2.40 m Space Telescope" class="user-diagram" onclick="window.openImageModal(this)">
<ol type="a" style="padding-left: 20px; line-height: 1.8;">
    <li>Determine the angular separation \\(\\theta\\) of the two stars on the sky in arcseconds. <em>(2.0 points)</em></li>
    <li>Using the Rayleigh criterion \\(\\theta_R = 1.22\\,\\lambda / D\\), compute the telescope's diffraction-limited angular resolution (in arcseconds) in the optical \\(V\\) band (\\(\\lambda_1 = 550\\ \\mathrm{nm}\\)) and in the near-infrared \\(K\\) band (\\(\\lambda_2 = 2.20\\ \\mu\\mathrm{m}\\)). State whether the binary is spatially resolved in each band. <em>(3.0 points)</em></li>
    <li>Find the minimum telescope aperture diameter \\(D_{\\min}\\) required to resolve the binary at \\(\\lambda_2 = 2.20\\ \\mu\\mathrm{m}\\). <em>(2.0 points)</em></li>
    <li>At a slightly inclined orbital phase, the two components exhibit a relative line-of-sight radial velocity of \\(\\Delta v = 12.0\\ \\mathrm{km\\,s^{-1}}\\) in the \\(\\mathrm{H}\\alpha\\) line (\\(\\lambda_0 = 656.28\\ \\mathrm{nm}\\)). Calculate the minimum velocity difference \\(\\Delta v_{\\min}\\) resolvable by the \\(R = 45{,}000\\) spectrograph, the observed wavelength splitting \\(\\Delta\\lambda_{\\mathrm{obs}}\\) (in \\(\\mathrm{nm}\\)), and state whether the double-lined spectral components are resolved. <em>(3.0 points)</em></li>
</ol>
<p><strong>Constants:</strong> \\(c = 2.9979 \\times 10^8\\ \\mathrm{m\\,s^{-1}}\\), \\(1\\ \\mathrm{rad} = 206{,}265''\\).</p>`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 16px;">Concept: Small-angle astrometry ($1\\ \\mathrm{AU}$ at $1\\ \\mathrm{pc} = 1''$), Rayleigh diffraction limit for circular apertures, and Doppler spectral resolving power.</p>

<img src="assets/img/figures/potd/potd_2026_12_14_sol.svg" alt="POTD Day 57 Solution — Exact Rayleigh Airy PSF Resolution (V-Band vs. K-Band)" class="user-diagram" onclick="window.openImageModal(this)">

<p><strong>(a) Angular Separation on the Sky (2.0 points):</strong><br>
By definition of the parsec, an object of physical size $s$ in AU at distance $d$ in parsecs subtends an angle $\\theta('') = s(\\mathrm{AU}) / d(\\mathrm{pc})$:</p>
<p>$$ \\theta = \\frac{5.00\\ \\mathrm{AU}}{50.0\\ \\mathrm{pc}} = \\mathbf{0.100''} \\quad (4.848 \\times 10^{-7}\\ \\mathrm{rad}) $$</p>

<p><strong>(b) Diffraction-Limited Resolution in $V$ and $K$ Bands (3.0 points):</strong><br>
Evaluating $\\theta_R = 1.22\\,(\\lambda / D) \\times 206{,}265''$ for $D = 2.40\\ \\mathrm{m}$:</p>
<p>$$ \\theta_R(550\\ \\mathrm{nm}) = 1.22\\left(\\frac{550 \\times 10^{-9}}{2.40}\\right)(206{,}265'') = \\mathbf{0.0577''} < 0.100'' \\implies \\textbf{Resolved in } V\\textbf{ band} $$</p>
<p>$$ \\theta_R(2.20\\ \\mu\\mathrm{m}) = 1.22\\left(\\frac{2.20 \\times 10^{-6}}{2.40}\\right)(206{,}265'') = \\mathbf{0.231''} > 0.100'' \\implies \\textbf{Unresolved in } K\\textbf{ band} $$</p>
<p><em>(Notice $\\lambda_2 / \\lambda_1 = 4$, so $\\theta_R(K) = 4\\,\\theta_R(V)$ exactly.)</em></p>

<p><strong>(c) Minimum Aperture Diameter at $2.20\\ \\mu\\mathrm{m}$ (2.0 points):</strong><br>
Setting $\\theta_R = \\theta = 0.100'' = 4.8481 \\times 10^{-7}\\ \\mathrm{rad}$:</p>
<p>$$ D_{\\min} = \\frac{1.22\\,\\lambda_2}{\\theta} = \\frac{1.22(2.20 \\times 10^{-6}\\ \\mathrm{m})}{4.8481 \\times 10^{-7}\\ \\mathrm{rad}} = \\mathbf{5.54\\ \\mathrm{m}} \\quad (5.536\\ \\mathrm{m}) $$</p>

<p><strong>(d) Spectroscopic Velocity Resolution &amp; $\\mathrm{H}\\alpha$ Splitting (3.0 points):</strong><br>
In the non-relativistic Doppler regime ($\\Delta\\lambda / \\lambda = \\Delta v / c$), the minimum resolvable velocity separation is:</p>
<p>$$ \\Delta v_{\\min} = \\frac{c}{R} = \\frac{2.9979 \\times 10^5\\ \\mathrm{km\\,s^{-1}}}{45{,}000} = \\mathbf{6.66\\ \\mathrm{km\\,s^{-1}}} $$</p>
<p>The wavelength splitting of $\\mathrm{H}\\alpha$ for $\\Delta v = 12.0\\ \\mathrm{km\\,s^{-1}}$ compared with the spectrograph resolution element $\\Delta\\lambda_{\\mathrm{res}} = \\lambda_0 / R = 0.0146\\ \\mathrm{nm}$ is:</p>
<p>$$ \\Delta\\lambda_{\\mathrm{obs}} = \\lambda_0\\frac{\\Delta v}{c} = (656.28\\ \\mathrm{nm})\\frac{12.0}{2.9979 \\times 10^5} = \\mathbf{0.0263\\ \\mathrm{nm}} $$</p>
<p>Because $\\Delta v = 12.0\\ \\mathrm{km\\,s^{-1}} > \\Delta v_{\\min} = 6.66\\ \\mathrm{km\\,s^{-1}}$ (equivalently $\\Delta\\lambda_{\\mathrm{obs}} = 0.0263\\ \\mathrm{nm} > \\Delta\\lambda_{\\mathrm{res}} = 0.0146\\ \\mathrm{nm}$), the two spectral lines are <strong>clearly resolved</strong>.</p>`
    },

    // Day 58 — 15.12.2026 (2026-W51)
    "2026-12-15": {
        type: "potd",
        date: "2026-12-15",
        startDate: "2026-12-15",
        endDate: "2026-12-15",
        isoWeek: "2026-W51",
        monthKey: "2026-12",
        uniqueId: "potd_2026_12_15",
        dayNumber: 58,
        scheduledDate: "15.12.2026",
        points: 10.0,
        title: "The Expanding Strömgren Sphere Around an O6 Star",
        author: "Matei",
        module: "T6 · Interstellar Medium & Star Formation",
        difficultyClass: "medium",
        difficultyText: "4.8 / 10.0",
        description: `<p>A newly formed O6 main-sequence star ignites inside a uniform, quiescent cloud of pure neutral atomic hydrogen with number density \\(n_{\\mathrm{H}} = 100\\ \\mathrm{cm^{-3}}\\) and temperature \\(T_{\\mathrm{I}} = 100\\ \\mathrm{K}\\). The star emits ionizing Lyman-continuum photons (\\(h\\nu \\ge 13.6\\ \\mathrm{eV}\\)) at a constant rate \\(Q_0 = 1.20 \\times 10^{49}\\ \\mathrm{s^{-1}}\\). Inside the resulting fully ionized \\(\\mathrm{H\\,II}\\) region, the temperature is maintained at \\(T_{\\mathrm{II}} = 10{,}000\\ \\mathrm{K}\\) with Case B radiative recombination coefficient \\(\\alpha_B = 2.59 \\times 10^{-13}\\ \\mathrm{cm^3\\,s^{-1}}\\).</p>
<ol type="a" style="padding-left: 20px; line-height: 1.8;">
    <li>Immediately after the initial rapid ionization front stalls (before the gas has had time to expand hydrodynamically), the density remains \\(n_e = n_p = n_{\\mathrm{H}}\\). Calculate the initial Strömgren radius \\(R_S\\) (in parsecs) and the ionized gas mass \\(M_{\\mathrm{II}}\\) (in \\(M_\\odot\\)). <em>(3.0 points)</em></li>
    <li>Determine the hydrogen recombination timescale \\(t_{\\mathrm{rec}} = (\\alpha_B n_e)^{-1}\\) inside this initial Strömgren sphere (in years). <em>(1.5 points)</em></li>
    <li>Calculate the initial pressure ratio \\(P_{\\mathrm{II}} / P_{\\mathrm{I}}\\) across the ionization front and the isothermal sound speed \\(c_{\\mathrm{II}}\\) inside the ionized plasma (in \\(\\mathrm{km\\,s^{-1}}\\)). <em>(2.5 points)</em></li>
    <li>Because \\(P_{\\mathrm{II}} \\gg P_{\\mathrm{I}}\\), the \\(\\mathrm{H\\,II}\\) region expands into the surrounding neutral medium at constant \\(Q_0\\), \\(T_{\\mathrm{II}}\\), and \\(T_{\\mathrm{I}}\\) until it reaches pressure equilibrium (\\(P_{\\mathrm{II,f}} = P_{\\mathrm{I}}\\)) with the ambient cloud. Derive the ratios \\(R_f / R_S\\) and \\(M_{\\mathrm{II,f}} / M_{\\mathrm{II}}\\) in terms of \\(T_{\\mathrm{II}}\\) and \\(T_{\\mathrm{I}}\\), and compute the final equilibrium radius \\(R_f\\) (in parsecs). <em>(3.0 points)</em></li>
</ol>
<p><strong>Constants:</strong> \\(k_B = 1.3806 \\times 10^{-23}\\ \\mathrm{J\\,K^{-1}}\\), \\(m_p = 1.6726 \\times 10^{-27}\\ \\mathrm{kg}\\), \\(1\\ \\mathrm{pc} = 3.0857 \\times 10^{16}\\ \\mathrm{m}\\), \\(M_\\odot = 1.9885 \\times 10^{30}\\ \\mathrm{kg}\\), \\(1\\ \\mathrm{yr} = 3.1558 \\times 10^7\\ \\mathrm{s}\\).</p>`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 16px;">Concept: Photoionization–recombination equilibrium (Strömgren sphere), particle-doubling pressure jump across an ionization front, and late-stage pressure-driven $\\mathrm{H\\,II}$ expansion.</p>

<img src="assets/img/figures/potd/potd_2026_12_15_sol.svg" alt="POTD Day 58 Solution — Spitzer D-Type H II Region Expansion Curve" class="user-diagram" onclick="window.openImageModal(this)">

<p><strong>(a) Initial Strömgren Radius &amp; Ionized Mass (3.0 points):</strong><br>
In photoionization equilibrium, the ionizing photon emission rate balances total Case B recombinations within volume $\\frac{4}{3}\\pi R_S^3$ ($n_e = n_p = n_{\\mathrm{H}} = 1.00 \\times 10^8\\ \\mathrm{m^{-3}}$, $\\alpha_B = 2.59 \\times 10^{-19}\\ \\mathrm{m^3\\,s^{-1}}$):</p>
<p>$$ Q_0 = \\frac{4}{3}\\pi R_S^3 \\alpha_B n_{\\mathrm{H}}^2 \\implies R_S = \\left(\\frac{3 Q_0}{4\\pi \\alpha_B n_{\\mathrm{H}}^2}\\right)^{1/3} $$</p>
<p>$$ R_S = \\left[\\frac{3(1.20 \\times 10^{49})}{4\\pi(2.59 \\times 10^{-19})(1.00 \\times 10^8)^2}\\right]^{1/3} = (1.1061 \\times 10^{51})^{1/3}\\ \\mathrm{m} = 1.034 \\times 10^{17}\\ \\mathrm{m} = \\mathbf{3.35\\ \\mathrm{pc}} $$</p>
<p>The mass of the ionized hydrogen inside $R_S$ is:</p>
<p>$$ M_{\\mathrm{II}} = \\frac{4}{3}\\pi R_S^3 n_{\\mathrm{H}} m_p = \\frac{Q_0 m_p}{\\alpha_B n_{\\mathrm{H}}} = \\frac{(1.20 \\times 10^{49})(1.6726 \\times 10^{-27})}{(2.59 \\times 10^{-19})(1.00 \\times 10^8)} = 7.750 \\times 10^{32}\\ \\mathrm{kg} = \\mathbf{390\\,M_\\odot} $$</p>

<p><strong>(b) Recombination Timescale (1.5 points):</strong></p>
<p>$$ t_{\\mathrm{rec}} = \\frac{1}{\\alpha_B n_{\\mathrm{H}}} = \\frac{1}{(2.59 \\times 10^{-19})(1.00 \\times 10^8)} = 3.861 \\times 10^{10}\\ \\mathrm{s} = \\mathbf{1.22 \\times 10^3\\ \\mathrm{yr}} \\quad (1224\\ \\mathrm{yr}) $$</p>

<p><strong>(c) Pressure Jump &amp; Isothermal Sound Speed (2.5 points):</strong><br>
Ionizing each neutral H atom yields <em>two</em> free particles ($p^+ + e^-$), so the total particle number density doubles ($n_{\\mathrm{tot,II}} = 2 n_{\\mathrm{H}}$ while $n_{\\mathrm{tot,I}} = n_{\\mathrm{H}}$). Therefore:</p>
<p>$$ \\frac{P_{\\mathrm{II}}}{P_{\\mathrm{I}}} = \\frac{2 n_{\\mathrm{H}} k_B T_{\\mathrm{II}}}{n_{\\mathrm{H}} k_B T_{\\mathrm{I}}} = \\frac{2 T_{\\mathrm{II}}}{T_{\\mathrm{I}}} = \\frac{2(10{,}000)}{100} = \\mathbf{200} $$</p>
<p>With mean molecular weight $\\mu_{\\mathrm{II}} = 1/2$ for pure ionized hydrogen, the isothermal sound speed is:</p>
<p>$$ c_{\\mathrm{II}} = \\sqrt{\\frac{P_{\\mathrm{II}}}{\\rho_{\\mathrm{II}}}} = \\sqrt{\\frac{2 k_B T_{\\mathrm{II}}}{m_p}} = \\sqrt{\\frac{2(1.3806 \\times 10^{-23})(10{,}000)}{1.6726 \\times 10^{-27}}} = 1.285 \\times 10^4\\ \\mathrm{m\\,s^{-1}} = \\mathbf{12.9\\ \\mathrm{km\\,s^{-1}}} $$</p>

<p><strong>(d) Pressure-Equilibrium Expansion Limit (3.0 points):</strong><br>
At final pressure equilibrium with the undisturbed neutral medium ($P_{\\mathrm{II,f}} = P_{\\mathrm{I}}$), the reduced ionized hydrogen density $n_f$ satisfies:</p>
<p>$$ 2 n_f k_B T_{\\mathrm{II}} = n_{\\mathrm{H}} k_B T_{\\mathrm{I}} \\implies \\frac{n_f}{n_{\\mathrm{H}}} = \\frac{T_{\\mathrm{I}}}{2 T_{\\mathrm{II}}} = \\frac{1}{200} $$</p>
<p>Because ionization equilibrium holds continuously at fixed $Q_0$ and $\\alpha_B$, $R_f^3 n_f^2 = R_S^3 n_{\\mathrm{H}}^2$, giving:</p>
<p>$$ \\frac{R_f}{R_S} = \\left(\\frac{n_{\\mathrm{H}}}{n_f}\\right)^{2/3} = \\left(\\frac{2 T_{\\mathrm{II}}}{T_{\\mathrm{I}}}\\right)^{2/3} = 200^{2/3} = \\mathbf{34.2} \\implies R_f = 34.2 \\times 3.352\\ \\mathrm{pc} = \\mathbf{115\\ \\mathrm{pc}} \\quad (114.6\\ \\mathrm{pc}) $$</p>
<p>The ionized mass ratio grows proportionally to $n_f^{-1}$:</p>
<p>$$ \\frac{M_{\\mathrm{II,f}}}{M_{\\mathrm{II}}} = \\left(\\frac{R_f}{R_S}\\right)^3\\frac{n_f}{n_{\\mathrm{H}}} = \\left(\\frac{2 T_{\\mathrm{II}}}{T_{\\mathrm{I}}}\\right)^2\\left(\\frac{T_{\\mathrm{I}}}{2 T_{\\mathrm{II}}}\\right) = \\mathbf{\\frac{2 T_{\\mathrm{II}}}{T_{\\mathrm{I}}} = 200} \\quad (M_{\\mathrm{II,f}} \\approx 7.79 \\times 10^4\\,M_\\odot) $$</p>`
    },

    // Day 59 — 16.12.2026 (2026-W51)
    "2026-12-16": {
        type: "potd",
        date: "2026-12-16",
        startDate: "2026-12-16",
        endDate: "2026-12-16",
        isoWeek: "2026-W51",
        monthKey: "2026-12",
        uniqueId: "potd_2026_12_16",
        dayNumber: 59,
        scheduledDate: "16.12.2026",
        points: 10.0,
        title: "Equilibrium Temperature and Scale Height of a Warm Sub-Neptune",
        author: "Matei",
        module: "T9 · Exoplanets & Planetary Atmospheres",
        difficultyClass: "easy",
        difficultyText: "3.1 / 10.0",
        description: `<p>A transiting warm sub-Neptune of radius \\(R_p = 2.60\\,R_\\oplus\\) and mass \\(M_p = 9.50\\,M_\\oplus\\) orbits a K-dwarf host star (\\(R_\\star = 0.60\\,R_\\odot\\), \\(T_\\star = 3900\\ \\mathrm{K}\\)) on a circular orbit of semimajor axis \\(a = 0.080\\ \\mathrm{AU}\\). The planet has a Bond albedo \\(A_B = 0.25\\), efficient global heat redistribution across its atmosphere, and a hydrogen–helium dominated upper atmosphere of mean molecular weight \\(\\mu = 2.30\\).</p>
<ol type="a" style="padding-left: 20px; line-height: 1.8;">
    <li>Calculate the planet's surface gravitational acceleration \\(g_p\\) (in \\(\\mathrm{m\\,s^{-2}}\\)) and bulk mean density \\(\\bar{\\rho}_p\\) (in \\(\\mathrm{g\\,cm^{-3}}\\)). <em>(2.5 points)</em></li>
    <li>Assuming the star and planet radiate as blackbodies with full heat redistribution over the entire planetary surface (\\(4\\pi R_p^2\\)), calculate the planet's equilibrium temperature \\(T_{\\mathrm{eq}}\\) (in \\(\\mathrm{K}\\)). <em>(2.5 points)</em></li>
    <li>Determine the isothermal atmospheric pressure scale height \\(H = k_B T_{\\mathrm{eq}} / (\\mu m_u g_p)\\) (in \\(\\mathrm{km}\\)). <em>(2.0 points)</em></li>
    <li>Compute the baseline continuum transit depth \\(\\delta_0 = (R_p / R_\\star)^2\\) in parts per million (ppm). If a strong molecular absorption band increases the effective opaque planetary radius by \\(5H\\), determine the transmission-spectroscopy signal amplitude \\(\\Delta\\delta\\) (in ppm). <em>(3.0 points)</em></li>
</ol>
<p><strong>Constants:</strong> \\(G = 6.6743 \\times 10^{-11}\\ \\mathrm{m^3\\,kg^{-1}\\,s^{-2}}\\), \\(k_B = 1.3806 \\times 10^{-23}\\ \\mathrm{J\\,K^{-1}}\\), \\(m_u = 1.6605 \\times 10^{-27}\\ \\mathrm{kg}\\), \\(R_\\oplus = 6.371 \\times 10^6\\ \\mathrm{m}\\), \\(M_\\oplus = 5.9722 \\times 10^{24}\\ \\mathrm{kg}\\), \\(R_\\odot = 6.957 \\times 10^8\\ \\mathrm{m}\\), \\(1\\ \\mathrm{AU} = 1.4960 \\times 10^{11}\\ \\mathrm{m}\\).</p>`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 16px;">Concept: Exoplanet bulk density, radiative equilibrium temperature with global redistribution, hydrostatic scale height, and transmission spectroscopy transit-depth modulation.</p>

<img src="assets/img/figures/potd/potd_2026_12_16_sol.svg" alt="POTD Day 59 Solution — Sub-Neptune Atmospheric Scale Height &amp; Transit Signal" class="user-diagram" onclick="window.openImageModal(this)">

<p><strong>(a) Surface Gravity &amp; Mean Density (2.5 points):</strong><br>
Converting planetary parameters to SI: $R_p = 2.60(6.371 \\times 10^6) = 1.6565 \\times 10^7\\ \\mathrm{m}$ and $M_p = 9.50(5.9722 \\times 10^{24}) = 5.6736 \\times 10^{25}\\ \\mathrm{kg}$:</p>
<p>$$ g_p = \\frac{G M_p}{R_p^2} = \\frac{(6.6743 \\times 10^{-11})(5.6736 \\times 10^{25})}{(1.6565 \\times 10^7)^2} = \\mathbf{13.8\\ \\mathrm{m\\,s^{-2}}} \\quad (1.41\\,g_\\oplus) $$</p>
<p>$$ \\bar{\\rho}_p = \\frac{M_p}{\\frac{4}{3}\\pi R_p^3} = \\frac{5.6736 \\times 10^{25}}{\\frac{4}{3}\\pi(1.6565 \\times 10^7)^3} = 2980\\ \\mathrm{kg\\,m^{-3}} = \\mathbf{2.98\\ \\mathrm{g\\,cm^{-3}}} $$</p>

<p><strong>(b) Equilibrium Temperature $T_{\\mathrm{eq}}$ (2.5 points):</strong><br>
Balancing absorbed stellar power $(1 - A_B)\\,\\pi R_p^2\\,\\sigma T_\\star^4 (R_\\star / a)^2$ against globally reradiated power $4\\pi R_p^2\\,\\sigma T_{\\mathrm{eq}}^4$ gives:</p>
<p>$$ T_{\\mathrm{eq}} = T_\\star\\sqrt{\\frac{R_\\star}{2a}}\\, (1 - A_B)^{1/4} $$</p>
<p>With $R_\\star = 0.60(6.957 \\times 10^8) = 4.1742 \\times 10^8\\ \\mathrm{m}$ and $a = 0.080(1.4960 \\times 10^{11}) = 1.1968 \\times 10^{10}\\ \\mathrm{m}$:</p>
<p>$$ T_{\\mathrm{eq}} = 3900\\sqrt{\\frac{4.1742 \\times 10^8}{2(1.1968 \\times 10^{10})}}\\, (0.75)^{1/4} = 3900(0.13206)(0.93060) = \\mathbf{479\\ \\mathrm{K}} \\quad (479.3\\ \\mathrm{K}) $$</p>

<p><strong>(c) Atmospheric Pressure Scale Height $H$ (2.0 points):</strong></p>
<p>$$ H = \\frac{k_B T_{\\mathrm{eq}}}{\\mu m_u g_p} = \\frac{(1.3806 \\times 10^{-23})(479.3)}{(2.30)(1.6605 \\times 10^{-27})(13.801)} = 1.255 \\times 10^5\\ \\mathrm{m} = \\mathbf{126\\ \\mathrm{km}} \\quad (125.5\\ \\mathrm{km}) $$</p>

<p><strong>(d) Continuum Transit Depth &amp; Transmission Signal (3.0 points):</strong><br>
The baseline continuum transit depth is:</p>
<p>$$ \\delta_0 = \\left(\\frac{R_p}{R_\\star}\\right)^2 = \\left(\\frac{1.6565 \\times 10^7}{4.1742 \\times 10^8}\\right)^2 = 1.5748 \\times 10^{-3} = \\mathbf{1575\\ \\mathrm{ppm}} \\quad (0.1575\\%) $$</p>
<p>Adding an opaque atmospheric annulus of thickness $5H = 627.7\\ \\mathrm{km}$ yields a linear transmission-spectroscopy amplitude:</p>
<p>$$ \\Delta\\delta \\simeq \\frac{2 R_p (5H)}{R_\\star^2} = 10\\,\\delta_0\\,\\frac{H}{R_p} = 10(1574.8\\ \\mathrm{ppm})\\frac{125.54\\ \\mathrm{km}}{16{,}565\\ \\mathrm{km}} = \\mathbf{119\\ \\mathrm{ppm}} $$</p>
<p><em>(Using the exact quadratic annulus $\\Delta\\delta = [(R_p + 5H)^2 - R_p^2]/R_\\star^2$ gives $\\mathbf{122\\ \\mathrm{ppm}}$; both are readily detectable with JWST.)</em></p>`
    },

    // Day 60 — 17.12.2026 (2026-W51)
    "2026-12-17": {
        type: "potd",
        date: "2026-12-17",
        startDate: "2026-12-17",
        endDate: "2026-12-17",
        isoWeek: "2026-W51",
        monthKey: "2026-12",
        uniqueId: "potd_2026_12_17",
        dayNumber: 60,
        scheduledDate: "17.12.2026",
        points: 10.0,
        title: "Differential Rotation and Oort Constants in a Power-Law Disk",
        author: "Matei",
        module: "T10 · Galactic Structure & Dynamics",
        difficultyClass: "medium",
        difficultyText: "5.4 / 10.0",
        description: `<p>Near the Solar circle at Galactocentric radius \\(R_0 = 8.20\\ \\mathrm{kpc}\\), the circular rotation curve of an axisymmetric spiral galaxy is modeled locally by a power law \\(v_c(R) = v_0 (R / R_0)^\\alpha\\), with angular velocity \\(\\Omega(R) = v_c(R) / R\\) and local value \\(\\Omega_0 = v_0 / R_0\\). Astrometric surveys of nearby disk stars measure the Oort constants:</p>
<p>$$ A = +15.3\\ \\mathrm{km\\,s^{-1}\\,kpc^{-1}}, \\qquad B = -13.0\\ \\mathrm{km\\,s^{-1}\\,kpc^{-1}}. $$</p>
<ol type="a" style="padding-left: 20px; line-height: 1.8;">
    <li>Starting from the definitions \\(A = \\frac{1}{2}\\left(\\frac{v_0}{R_0} - \\left.\\frac{dv_c}{dR}\\right|_{R_0}\\right)\\) and \\(B = -\\frac{1}{2}\\left(\\frac{v_0}{R_0} + \\left.\\frac{dv_c}{dR}\\right|_{R_0}\\right)\\), express \\(A\\) and \\(B\\) in terms of \\(\\Omega_0\\) and the power-law slope \\(\\alpha\\), and derive an expression for \\(\\alpha\\) solely in terms of \\(A\\) and \\(B\\). <em>(2.5 points)</em></li>
    <li>From the measured Oort constants and \\(R_0 = 8.20\\ \\mathrm{kpc}\\), compute \\(\\Omega_0\\) (in \\(\\mathrm{km\\,s^{-1}\\,kpc^{-1}}\\)), the local circular speed \\(v_0\\) (in \\(\\mathrm{km\\,s^{-1}}\\)), the radial velocity gradient \\(\\left.dv_c/dR\\right|_{R_0}\\), and the slope \\(\\alpha\\). <em>(2.5 points)</em></li>
    <li>The radial epicyclic frequency of nearly circular planar orbits is \\(\\kappa = \\sqrt{-4 B \\Omega_0}\\). Show that \\(\\kappa / \\Omega_0 = \\sqrt{2(1 + \\alpha)}\\), compute \\(\\kappa\\) and \\(\\kappa / \\Omega_0\\), and state whether slightly eccentric orbits near \\(R_0\\) form closed ellipses or open rosettes. <em>(2.5 points)</em></li>
    <li>Using the first-order Oort equations \\(v_r \\simeq A d \\sin(2\\ell)\\) and \\(v_t \\simeq d\\,[A\\cos(2\\ell) + B]\\), predict the radial velocity \\(v_r\\) (in \\(\\mathrm{km\\,s^{-1}}\\)) and Galactic longitude proper motion \\(\\mu_\\ell\\) (in \\(\\mathrm{mas\\,yr^{-1}}\\)) of a young disk star at distance \\(d = 1.20\\ \\mathrm{kpc}\\) and Galactic longitude \\(\\ell = 30^\\circ\\). <em>(2.5 points)</em></li>
</ol>
<p><strong>Conversion:</strong> \\(1\\ \\mathrm{km\\,s^{-1}\\,kpc^{-1}} = (4.74047)^{-1}\\ \\mathrm{mas\\,yr^{-1}} = 0.21095\\ \\mathrm{mas\\,yr^{-1}}\\).</p>`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 16px;">Concept: Oort constants of differential Galactic rotation, local power-law rotation curves, epicyclic oscillations, and first-order disk kinematics.</p>

<img src="assets/img/figures/potd/potd_2026_12_17_sol.svg" alt="POTD Day 60 Solution — Power-Law Galactic Rotation Curve &amp; Epicyclic Ratio" class="user-diagram" onclick="window.openImageModal(this)">

<p><strong>(a) Oort Constants &amp; Power-Law Slope $\\alpha$ (2.5 points):</strong><br>
For $v_c(R) = v_0(R/R_0)^\\alpha$, the local gradient is $\\left.\\frac{dv_c}{dR}\\right|_{R_0} = \\alpha\\frac{v_0}{R_0} = \\alpha\\Omega_0$. Substituting into the definitions of $A$ and $B$:</p>
<p>$$ A = \\frac{1 - \\alpha}{2}\\,\\Omega_0, \\qquad B = -\\frac{1 + \\alpha}{2}\\,\\Omega_0 $$</p>
<p>Adding and subtracting yields $A - B = \\Omega_0$ and $A + B = -\\alpha\\Omega_0$, whence:</p>
<p>$$ \\alpha = \\mathbf{-\\frac{A + B}{A - B}} $$</p>

<p><strong>(b) Local Galactic Rotation Parameters (2.5 points):</strong><br>
Using $A = +15.3\\ \\mathrm{km\\,s^{-1}\\,kpc^{-1}}$ and $B = -13.0\\ \\mathrm{km\\,s^{-1}\\,kpc^{-1}}$:</p>
<p>$$ \\Omega_0 = A - B = 15.3 - (-13.0) = \\mathbf{28.30\\ \\mathrm{km\\,s^{-1}\\,kpc^{-1}}} $$</p>
<p>$$ v_0 = \\Omega_0 R_0 = (28.30)(8.20) = \\mathbf{232.1\\ \\mathrm{km\\,s^{-1}}} $$</p>
<p>$$ \\left.\\frac{dv_c}{dR}\\right|_{R_0} = -(A + B) = -(15.3 - 13.0) = \\mathbf{-2.30\\ \\mathrm{km\\,s^{-1}\\,kpc^{-1}}} $$</p>
<p>$$ \\alpha = -\\frac{2.30}{28.30} = \\mathbf{-0.0813} $$</p>
<p>The rotation curve is nearly flat ($\\alpha \\approx 0$), with a gentle local decline.</p>

<p><strong>(c) Epicyclic Frequency &amp; Orbital Geometry (2.5 points):</strong><br>
Substituting $B = -\\frac{1+\\alpha}{2}\\Omega_0$ into $\\kappa = \\sqrt{-4B\\Omega_0}$ gives:</p>
<p>$$ \\kappa = \\sqrt{-4\\left(-\\frac{1+\\alpha}{2}\\Omega_0\\right)\\Omega_0} = \\Omega_0\\sqrt{2(1+\\alpha)} \\implies \\frac{\\kappa}{\\Omega_0} = \\mathbf{\\sqrt{2(1 + \\alpha)}} $$</p>
<p>Numerically:</p>
<p>$$ \\kappa = \\sqrt{-4(-13.0)(28.30)} = \\sqrt{1471.6} = \\mathbf{38.4\\ \\mathrm{km\\,s^{-1}\\,kpc^{-1}}} \\quad (38.36\\ \\mathrm{km\\,s^{-1}\\,kpc^{-1}}) $$</p>
<p>$$ \\frac{\\kappa}{\\Omega_0} = \\frac{38.36}{28.30} = \\mathbf{1.356} $$</p>
<p>Because $\\kappa / \\Omega_0 \\approx 1.356$ is not an integer (in fact lying between the Keplerian value $1$ and the solid-body harmonic value $2$), radial and azimuthal periods are incommensurate: slightly eccentric orbits do <strong>not</strong> close in the inertial frame, instead tracing <strong>open rosettes</strong>.</p>

<p><strong>(d) Predicted Kinematics at $d = 1.20\\ \\mathrm{kpc}$, $\\ell = 30^\\circ$ (2.5 points):</strong><br>
With $2\\ell = 60^\\circ$ ($\\sin 60^\\circ = \\frac{\\sqrt{3}}{2}$, $\\cos 60^\\circ = \\frac{1}{2}$):</p>
<p>$$ v_r = A d \\sin(2\\ell) = (15.3)(1.20)\\frac{\\sqrt{3}}{2} = \\mathbf{+15.9\\ \\mathrm{km\\,s^{-1}}} \\quad (+15.90\\ \\mathrm{km\\,s^{-1}}) $$</p>
<p>Note that proper motion $\\mu_\\ell = v_t / d = A\\cos(2\\ell) + B$ is independent of distance in the first-order approximation:</p>
<p>$$ \\frac{v_t}{d} = 15.3\\left(\\frac{1}{2}\\right) + (-13.0) = -5.35\\ \\mathrm{km\\,s^{-1}\\,kpc^{-1}} $$</p>
<p>$$ \\mu_\\ell = \\frac{-5.35}{4.74047} = \\mathbf{-1.13\\ \\mathrm{mas\\,yr^{-1}}} \\quad (-1.129\\ \\mathrm{mas\\,yr^{-1}}) $$</p>`
    },

    // Day 61 — 18.12.2026 (2026-W51)
    "2026-12-18": {
        type: "potd",
        date: "2026-12-18",
        startDate: "2026-12-18",
        endDate: "2026-12-18",
        isoWeek: "2026-W51",
        monthKey: "2026-12",
        uniqueId: "potd_2026_12_18",
        dayNumber: 61,
        scheduledDate: "18.12.2026",
        points: 10.0,
        title: "Eddington Luminosity, Radiation Pressure Fraction, and the Upper Mass Limit",
        author: "Matei",
        module: "T5 · Stellar Structure & Atmospheres",
        difficultyClass: "hard",
        difficultyText: "6.8 / 10.0",
        description: `<p>Consider a massive, chemically homogeneous star of mass \\(M = 60.0\\,M_\\odot\\) composed of pure, fully ionized hydrogen (\\(\\mu = 0.50\\)) whose opacity is dominated by Thomson electron scattering, \\(\\kappa_{\\mathrm{es}} = \\sigma_T / m_p\\). Its total pressure is the sum of ideal gas pressure and blackbody radiation pressure, \\(P = P_{\\mathrm{gas}} + P_{\\mathrm{rad}}\\), where \\(P_{\\mathrm{gas}} = \\frac{\\rho k_B T}{\\mu m_p}\\) and \\(P_{\\mathrm{rad}} = \\frac{1}{3}a T^4\\). Adopt the <em>Eddington standard model</em>, in which the gas-pressure fraction \\(\\beta \\equiv P_{\\mathrm{gas}} / P\\) is constant throughout the stellar interior.</p>
<ol type="a" style="padding-left: 20px; line-height: 1.8;">
    <li>Calculate the electron-scattering opacity \\(\\kappa_{\\mathrm{es}}\\) (in \\(\\mathrm{m^2\\,kg^{-1}}\\)) and the Eddington luminosity \\(L_{\\mathrm{Edd}} = 4\\pi G M c / \\kappa_{\\mathrm{es}}\\) for this \\(60.0\\,M_\\odot\\) star (in watts and in \\(L_\\odot\\)). <em>(2.0 points)</em></li>
    <li>Eliminate the temperature \\(T\\) between \\(P_{\\mathrm{gas}} = \\beta P\\) and \\(P_{\\mathrm{rad}} = (1 - \\beta) P\\) to prove that the star obeys an \\(n = 3\\) polytropic equation of state \\(P = K(\\beta)\\,\\rho^{4/3}\\), and derive the explicit formula for \\(K(\\beta)\\). <em>(2.5 points)</em></li>
    <li>For an \\(n = 3\\) polytrope in hydrostatic equilibrium, the total stellar mass is independent of central density and is given by
    $$ M = 4\\pi\\left(\\frac{K}{\\pi G}\\right)^{3/2}\\omega_3, \\qquad \\omega_3 \\equiv -\\xi_1^2\\theta'(\\xi_1) = 2.01824. $$
    Derive <strong>Eddington's quartic equation</strong> \\(\\frac{1 - \\beta}{\\beta^4} = \\left(\\frac{M}{M_{\\mathrm{Edd}}}\\right)^2\\), obtain the symbolic expression for the characteristic Eddington mass scale \\(M_{\\mathrm{Edd}}\\), and evaluate \\(M_{\\mathrm{Edd}}\\) (in \\(M_\\odot\\)) for \\(\\mu = 0.50\\). <em>(3.0 points)</em></li>
    <li>Solve Eddington's quartic equation numerically for \\(M = 60.0\\,M_\\odot\\) to find \\(\\beta\\) and the radiation-pressure fraction \\(1 - \\beta\\). Show from hydrostatic and radiative equilibrium that \\(L / L_{\\mathrm{Edd}} = 1 - \\beta\\) in this model, and explain briefly why radiation pressure sets a physical upper limit to stellar masses. <em>(2.5 points)</em></li>
</ol>
<p><strong>Constants:</strong> \\(G = 6.6743 \\times 10^{-11}\\ \\mathrm{m^3\\,kg^{-1}\\,s^{-2}}\\), \\(c = 2.9979 \\times 10^8\\ \\mathrm{m\\,s^{-1}}\\), \\(k_B = 1.3806 \\times 10^{-23}\\ \\mathrm{J\\,K^{-1}}\\), \\(a = 7.5657 \\times 10^{-16}\\ \\mathrm{J\\,m^{-3}\\,K^{-4}}\\), \\(\\sigma_T = 6.6525 \\times 10^{-29}\\ \\mathrm{m^2}\\), \\(m_p = 1.6726 \\times 10^{-27}\\ \\mathrm{kg}\\), \\(M_\\odot = 1.9885 \\times 10^{30}\\ \\mathrm{kg}\\), \\(L_\\odot = 3.828 \\times 10^{26}\\ \\mathrm{W}\\).</p>`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 16px;">Concept: Electron-scattering Eddington limit, Eddington's $n = 3$ polytropic standard model, Eddington's quartic equation, and radiation-pressure destabilization of supermassive stars.</p>

<img src="assets/img/figures/potd/potd_2026_12_18_sol.svg" alt="POTD Day 61 Solution — Eddington Quartic Radiation-Pressure Fraction" class="user-diagram" onclick="window.openImageModal(this)">

<p><strong>(a) Thomson Opacity &amp; Eddington Luminosity (2.0 points):</strong><br>
For pure ionized hydrogen ($1$ free electron per proton):</p>
<p>$$ \\kappa_{\\mathrm{es}} = \\frac{\\sigma_T}{m_p} = \\frac{6.6525 \\times 10^{-29}}{1.6726 \\times 10^{-27}} = \\mathbf{0.0398\\ \\mathrm{m^2\\,kg^{-1}}} \\quad (0.398\\ \\mathrm{cm^2\\,g^{-1}}) $$</p>
<p>$$ L_{\\mathrm{Edd}} = \\frac{4\\pi G M c}{\\kappa_{\\mathrm{es}}} = \\frac{4\\pi(6.6743 \\times 10^{-11})(60.0 \\times 1.9885 \\times 10^{30})(2.9979 \\times 10^8)}{0.039773} = \\mathbf{7.54 \\times 10^{32}\\ \\mathrm{W}} = \\mathbf{1.97 \\times 10^6\\,L_\\odot} $$</p>

<p><strong>(b) Proof of the $n = 3$ Polytropic Relation (2.5 points):</strong><br>
From $P_{\\mathrm{rad}} = (1 - \\beta)P = \\frac{1}{3}a T^4$, solve for temperature:</p>
<p>$$ T = \\left[\\frac{3(1 - \\beta)P}{a}\\right]^{1/4} $$</p>
<p>Substituting $T$ into $P_{\\mathrm{gas}} = \\beta P = \\frac{\\rho k_B T}{\\mu m_p}$ and raising both sides to the fourth power:</p>
<p>$$ \\beta^4 P^4 = \\left(\\frac{k_B}{\\mu m_p}\\right)^4 \\rho^4 \\,\\frac{3(1 - \\beta)P}{a} \\implies P^3 = \\frac{3}{a}\\frac{1 - \\beta}{\\beta^4}\\left(\\frac{k_B}{\\mu m_p}\\right)^4 \\rho^4 $$</p>
<p>Taking the cube root yields $P = K(\\beta)\\,\\rho^{4/3}$ (an $n = 3$ polytrope since $1 + 1/n = 4/3$) with:</p>
<p>$$ \\mathbf{K(\\beta) = \\left[\\frac{3}{a}\\frac{1 - \\beta}{\\beta^4}\\right]^{1/3}\\left(\\frac{k_B}{\\mu m_p}\\right)^{4/3}} $$</p>

<p><strong>(c) Eddington's Quartic Equation &amp; Mass Scale $M_{\\mathrm{Edd}}$ (3.0 points):</strong><br>
Squaring the $n = 3$ polytropic mass formula $M = 4\\pi (K / (\\pi G))^{3/2}\\omega_3$:</p>
<p>$$ M^2 = \\frac{16\\,\\omega_3^2}{\\pi G^3}\\,K(\\beta)^3 = \\frac{16\\,\\omega_3^2}{\\pi G^3}\\left(\\frac{3}{a}\\right)\\left(\\frac{k_B}{\\mu m_p}\\right)^4\\frac{1 - \\beta}{\\beta^4} $$</p>
<p>This rearranges directly into Eddington's quartic equation $\\frac{1 - \\beta}{\\beta^4} = \\left(\\frac{M}{M_{\\mathrm{Edd}}}\\right)^2$, where:</p>
<p>$$ \\mathbf{M_{\\mathrm{Edd}} = \\frac{4\\omega_3}{\\sqrt{\\pi}}\\sqrt{\\frac{3}{a}}\\,\\frac{(k_B / (\\mu m_p))^2}{G^{3/2}}} $$</p>
<p>Evaluating numerically for $\\mu = 0.50$ ($\\mu m_p = 8.3631 \\times 10^{-28}\\ \\mathrm{kg}$, $k_B/(\\mu m_p) = 1.6509 \\times 10^4\\ \\mathrm{J\\,kg^{-1}\\,K^{-1}}$):</p>
<p>$$ M_{\\mathrm{Edd}} = \\frac{4(2.01824)}{\\sqrt{\\pi}}\\sqrt{\\frac{3}{7.5657 \\times 10^{-16}}}\\,\\frac{(1.6509 \\times 10^4)^2}{(6.6743 \\times 10^{-11})^{3/2}} = 1.4335 \\times 10^{32}\\ \\mathrm{kg} = \\mathbf{72.1\\,M_\\odot} $$</p>
<p><em>(Equivalently $M_{\\mathrm{Edd}} = 18.0\\,M_\\odot / \\mu^2$.)</em></p>

<p><strong>(d) Solution for $60.0\\,M_\\odot$, Luminosity Fraction &amp; Upper Mass Limit (2.5 points):</strong><br>
For $M = 60.0\\,M_\\odot$, the right-hand side of Eddington's quartic is:</p>
<p>$$ \\frac{1 - \\beta}{\\beta^4} = \\left(\\frac{60.0}{72.09}\\right)^2 = 0.6926 $$</p>
<p>Solving monotonically on $\\beta \\in (0, 1)$ (e.g., $\\beta = 0.76 \\implies 0.719$, $\\beta = 0.77 \\implies 0.654$) yields:</p>
<p>$$ \\beta = \\mathbf{0.764}, \\qquad 1 - \\beta = \\mathbf{0.236} \\quad (23.6\\%\\text{ radiation pressure}) $$</p>
<p>Combining hydrostatic equilibrium ($\\frac{dP}{dr} = -\\frac{G M_r \\rho}{r^2}$) with radiative diffusion ($\\frac{dP_{\\mathrm{rad}}}{dr} = -\\frac{\\kappa_{\\mathrm{es}}\\rho L_r}{4\\pi r^2 c}$) at constant $\\beta$ gives:</p>
<p>$$ 1 - \\beta = \\frac{dP_{\\mathrm{rad}}}{dP} = \\frac{\\kappa_{\\mathrm{es}} L_r}{4\\pi G c M_r} \\implies \\frac{L}{L_{\\mathrm{Edd}}} = 1 - \\beta = \\mathbf{0.236} \\quad (L \\approx 4.65 \\times 10^5\\,L_\\odot) $$</p>
<p>As $M \\gg M_{\\mathrm{Edd}}$, Eddington's quartic forces $\\beta \\approx (M_{\\mathrm{Edd}}/M)^{1/2} \\to 0$: the star becomes radiation-pressure dominated ($\\Gamma_1 \\to 4/3$), reducing its gravitational binding energy toward zero (dynamical/pulsational instability) while driving $L \\to L_{\\mathrm{Edd}}$ and triggering fierce radiation-driven mass loss that caps stellar masses at $\\sim 150\\text{–}300\\,M_\\odot$.</p>`
    },

    // Day 62 — 19.12.2026 (2026-W51)
    "2026-12-19": {
        type: "potd",
        date: "2026-12-19",
        startDate: "2026-12-19",
        endDate: "2026-12-19",
        isoWeek: "2026-W51",
        monthKey: "2026-12",
        uniqueId: "potd_2026_12_19",
        dayNumber: 62,
        scheduledDate: "19.12.2026",
        points: 10.0,
        title: "Midnight Sun Geometry and Atmospheric Refraction at the Arctic Circle",
        author: "Matei",
        module: "T1 · Positional Astronomy & Refraction",
        difficultyClass: "medium",
        difficultyText: "4.5 / 10.0",
        description: `<p>An astronomical expedition operates a solar monitoring station in Tromsø, Norway, at geographic latitude \\(\\phi = 69.65^\\circ\\text{ N}\\). Model Earth's orbit around the Sun as circular with axial obliquity \\(\\varepsilon = 23.44^\\circ\\) and tropical year \\(T_{\\mathrm{yr}} = 365.25\\ \\text{days}\\), so that the Sun's ecliptic longitude advances uniformly and its declination obeys \\(\\sin\\delta = \\sin\\varepsilon\\,\\sin\\lambda_\\odot\\). Take standard atmospheric refraction at the horizon to be \\(R_0 = 34'\\) and the solar angular semidiameter to be \\(S_\\odot = 16'\\).</p>
<img src="assets/img/figures/potd/potd_2026_12_19_desc.svg" alt="POTD Day 62 — Arctic Horizon Refraction &amp; Solar Upper-Limb Geometry" class="user-diagram" onclick="window.openImageModal(this)">
<ol type="a" style="padding-left: 20px; line-height: 1.8;">
    <li>Calculate the true geometric altitude of the Sun's center at upper culmination (solar noon) and lower culmination (solar midnight) in Tromsø on the June solstice (\\(\\delta = +\\varepsilon\\)). <em>(2.0 points)</em></li>
    <li>Determine the minimum northern latitude \\(\\phi_{\\min,\\mathrm{geom}}\\) for a geometric midnight sun (center of Sun reaching \\(h = 0^\\circ\\) at lower culmination), and the corresponding minimum latitude \\(\\phi_{\\min,\\mathrm{app}}\\) for an <em>apparent</em> midnight sun in which the Sun's upper limb remains at or above the horizon on the June solstice. <em>(2.0 points)</em></li>
    <li>Calculate the total duration (in days) of the continuous apparent midnight-sun season in Tromsø—the interval during which the Sun's apparent upper limb never sets below the horizon. <em>(3.0 points)</em></li>
    <li>Calculate the total duration (in days) of complete apparent polar night in Tromsø—the winter interval during which the Sun's apparent upper limb never rises above the horizon even at solar noon—and determine by how many days the midnight-sun season exceeds complete polar night. <em>(3.0 points)</em></li>
</ol>`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 16px;">Concept: Upper and lower meridian culmination geometry, combined horizon refraction and solar semidiameter shift ($R_0 + S_\\odot = 50'$), and seasonal duration asymmetry on the ecliptic.</p>

<img src="assets/img/figures/potd/potd_2026_12_19_sol.svg" alt="POTD Day 62 Solution — Tromsø Annual Solar Altitudes &amp; Refraction Asymmetry" class="user-diagram" onclick="window.openImageModal(this)">

<p><strong>(a) Solstice Culmination Altitudes in Tromsø (2.0 points):</strong><br>
At northern latitude $\\phi = 69.65^\\circ$ and $\\delta = +\\varepsilon = +23.44^\\circ$, the Sun transits south of the zenith at upper culmination and north of the nadir at lower culmination:</p>
<p>$$ h_{\\mathrm{upper}} = 90^\\circ - \\phi + \\delta = 90^\\circ - 69.65^\\circ + 23.44^\\circ = \\mathbf{+43.79^\\circ} $$</p>
<p>$$ h_{\\mathrm{lower}} = \\phi + \\delta - 90^\\circ = 69.65^\\circ + 23.44^\\circ - 90^\\circ = \\mathbf{+3.09^\\circ} $$</p>

<p><strong>(b) Geometric vs. Apparent Midnight-Sun Threshold Latitudes (2.0 points):</strong><br>
Geometrically, $h_{\\mathrm{lower}} = 0^\\circ$ at $\\delta = +\\varepsilon$ defines the Arctic Circle:</p>
<p>$$ \\phi_{\\min,\\mathrm{geom}} = 90^\\circ - \\varepsilon = 90^\\circ - 23.44^\\circ = \\mathbf{66.56^\\circ\\text{ N}} $$</p>
<p>The Sun's apparent upper limb touches the horizon when its true geometric center is at altitude $h_0 = -(R_0 + S_\\odot) = -(34' + 16') = -50' = -0.8333^\\circ$. Setting $h_{\\mathrm{lower}} = -0.8333^\\circ$:</p>
<p>$$ \\phi_{\\min,\\mathrm{app}} = 90^\\circ - \\varepsilon - (R_0 + S_\\odot) = 66.56^\\circ - 0.8333^\\circ = \\mathbf{65.73^\\circ\\text{ N}} \\quad (65^\\circ 43.6'\\text{ N}) $$</p>

<p><strong>(c) Duration of Continuous Apparent Midnight Sun in Tromsø (3.0 points):</strong><br>
The apparent upper limb never sets when $h_{\\mathrm{lower}}(\\delta) = \\phi + \\delta - 90^\\circ \\ge -(R_0 + S_\\odot)$:</p>
<p>$$ \\delta \\ge 90^\\circ - \\phi - (R_0 + S_\\odot) = 90^\\circ - 69.65^\\circ - 0.8333^\\circ = +19.517^\\circ $$</p>
<p>Finding the bounding solar ecliptic longitude from $\\sin\\delta = \\sin\\varepsilon\\,\\sin\\lambda_\\odot$:</p>
<p>$$ \\sin\\lambda_{\\mathrm{day}} = \\frac{\\sin 19.517^\\circ}{\\sin 23.44^\\circ} = \\frac{0.33409}{0.39779} = 0.83986 \\implies \\lambda_{\\mathrm{day}} = 57.12^\\circ $$</p>
<p>The Sun satisfies $\\delta \\ge +19.517^\\circ$ across $\\lambda_\\odot \\in [57.12^\\circ,\\ 122.88^\\circ]$, spanning $\\Delta\\lambda_{\\mathrm{day}} = 180^\\circ - 2(57.12^\\circ) = 65.75^\\circ$:</p>
<p>$$ t_{\\mathrm{day}} = 365.25\\,\\frac{65.75^\\circ}{360^\\circ} = \\mathbf{66.7\\ \\text{days}} $$</p>

<p><strong>(d) Duration of Complete Apparent Polar Night &amp; Asymmetry (3.0 points):</strong><br>
The apparent upper limb never rises even at solar noon when $h_{\\mathrm{upper}}(\\delta) = 90^\\circ - \\phi + \\delta \\le -(R_0 + S_\\odot)$:</p>
<p>$$ \\delta \\le -(90^\\circ - \\phi + R_0 + S_\\odot) = -(20.35^\\circ + 0.8333^\\circ) = -21.183^\\circ $$</p>
<p>Solving for the corresponding ecliptic-longitude offset past the autumnal equinox:</p>
<p>$$ \\sin\\lambda_{\\mathrm{off}} = \\frac{\\sin 21.183^\\circ}{\\sin 23.44^\\circ} = \\frac{0.36135}{0.39779} = 0.90840 \\implies \\lambda_{\\mathrm{off}} = 65.29^\\circ $$</p>
<p>The ecliptic span around winter solstice ($270^\\circ$) is $\\Delta\\lambda_{\\mathrm{night}} = 180^\\circ - 2(65.29^\\circ) = 49.42^\\circ$:</p>
<p>$$ t_{\\mathrm{night}} = 365.25\\,\\frac{49.42^\\circ}{360^\\circ} = \\mathbf{50.1\\ \\text{days}} $$</p>
<p>Even on a circular orbit, atmospheric refraction and the Sun's finite angular radius lower the effective sunrise/sunset horizon by $50'$, widening the midnight-sun season and shrinking complete polar night so that midnight sun lasts <strong>$16.6\\ \\text{days}$ longer</strong> ($66.7 - 50.1 = 16.6\\ \\text{days}$).</p>`
    },

    // Day 63 — 20.12.2026 (2026-W51)
    "2026-12-20": {
        type: "potd",
        date: "2026-12-20",
        startDate: "2026-12-20",
        endDate: "2026-12-20",
        isoWeek: "2026-W51",
        monthKey: "2026-12",
        uniqueId: "potd_2026_12_20",
        dayNumber: 63,
        scheduledDate: "20.12.2026",
        points: 10.0,
        title: "Superluminal Blazar Knots, Doppler Boosting, and Jet Opening Constraints",
        author: "Matei",
        module: "T11 · Active Galactic Nuclei & Relativistic Jets",
        difficultyClass: "hard",
        difficultyText: "7.4 / 10.0",
        description: `<p>Very Long Baseline Interferometry (VLBI) monitoring of a blazar at cosmological redshift \\(z = 0.45\\) (angular-diameter distance \\(D_A = 1.22\\ \\mathrm{Gpc}\\)) tracks a bright radio knot moving outward along the approaching jet with angular proper motion \\(\\mu = 0.320\\ \\mathrm{mas\\,yr^{-1}}\\). Independent synchrotron self-Compton brightness-temperature modeling constrains the relativistic Doppler factor of the jet flow to \\(\\mathcal{D} = [\\Gamma(1 - \\beta\\cos\\theta)]^{-1} = 14.0\\), where \\(\\Gamma = (1 - \\beta^2)^{-1/2}\\) is the bulk Lorentz factor and \\(\\theta\\) is the viewing angle between the jet axis and the observer's line of sight. Assume the knot pattern speed equals the bulk jet velocity.</p>
<ol type="a" style="padding-left: 20px; line-height: 1.8;">
    <li>Taking cosmological time dilation into account, compute the apparent transverse speed \\(\\beta_{\\mathrm{app}} = v_{\\mathrm{app}} / c = \\mu D_A (1 + z) / c\\) of the knot. <em>(2.0 points)</em></li>
    <li>Starting from \\(\\beta_{\\mathrm{app}} = \\dfrac{\\beta\\sin\\theta}{1 - \\beta\\cos\\theta}\\) and \\(\\mathcal{D} = \\dfrac{1}{\\Gamma(1 - \\beta\\cos\\theta)}\\), derive exact closed-form expressions for \\(\\Gamma\\) and \\(\\tan\\theta\\) purely in terms of the two observables \\(\\beta_{\\mathrm{app}}\\) and \\(\\mathcal{D}\\). <em>(3.5 points)</em></li>
    <li>Evaluate the bulk Lorentz factor \\(\\Gamma\\), intrinsic speed \\(\\beta\\), and jet viewing angle \\(\\theta\\) (in degrees) for this blazar. <em>(2.0 points)</em></li>
    <li>Suppose the active nucleus launches an intrinsically identical, continuous steady counter-jet at angle \\(\\pi - \\theta\\) with optically thin synchrotron spectral index \\(\\alpha = 0.70\\) (\\(S_\\nu \\propto \\nu^{-\\alpha}\\)), for which observed monochromatic flux density scales as \\(S_{\\nu,\\mathrm{obs}} \\propto \\mathcal{D}^{2+\\alpha}\\). Compute the approaching-to-receding jet flux ratio \\(S_{\\mathrm{jet}} / S_{\\mathrm{cjet}}\\) and explain why blazar counter-jets are virtually invisible in VLBI maps. <em>(2.5 points)</em></li>
</ol>
<p><strong>Constants:</strong> \\(c = 2.9979 \\times 10^8\\ \\mathrm{m\\,s^{-1}}\\), \\(1\\ \\mathrm{pc} = 3.0857 \\times 10^{16}\\ \\mathrm{m}\\), \\(1\\ \\mathrm{yr} = 3.1558 \\times 10^7\\ \\mathrm{s}\\), \\(1\\ \\mathrm{rad} = 206{,}265''\\).</p>`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 16px;">Concept: Cosmological superluminal proper motion, exact algebraic inversion of $(\\beta_{\\mathrm{app}}, \\mathcal{D})$ for $(\\Gamma, \\theta)$, and relativistic Doppler beaming of twin continuous synchrotron jets.</p>

<img src="assets/img/figures/potd/potd_2026_12_20_sol.svg" alt="POTD Day 63 Solution — Exact (β_app, D) Inversion for Blazar Jet (Γ, θ)" class="user-diagram" onclick="window.openImageModal(this)">

<p><strong>(a) Apparent Superluminal Transverse Speed (2.0 points):</strong><br>
Converting $\\mu = 0.320\\ \\mathrm{mas\\,yr^{-1}}$ to $\\mathrm{rad\\,s^{-1}}$ and $D_A = 1.22\\ \\mathrm{Gpc} = 3.7645 \\times 10^{25}\\ \\mathrm{m}$:</p>
<p>$$ \\mu = \\frac{0.320 \\times 10^{-3}}{206{,}265 \\times 3.1558 \\times 10^7} = 4.916 \\times 10^{-17}\\ \\mathrm{rad\\,s^{-1}} $$</p>
<p>Because an observed time interval $\\Delta t_{\\mathrm{obs}} = (1 + z)\\Delta t_{\\mathrm{emit}}$ is stretched by cosmic expansion while physical transverse displacement is $\\Delta r_\\perp = D_A\\,\\Delta\\phi$, the source-frame apparent transverse speed is:</p>
<p>$$ \\beta_{\\mathrm{app}} = \\frac{\\mu D_A (1 + z)}{c} = \\frac{(4.916 \\times 10^{-17})(3.7645 \\times 10^{25})(1.45)}{2.9979 \\times 10^8} = \\mathbf{8.95} \\quad (8.951) $$</p>

<p><strong>(b) Exact Inversion for $\\Gamma$ and $\\tan\\theta$ (3.5 points):</strong><br>
From $\\mathcal{D}^{-1} = \\Gamma(1 - \\beta\\cos\\theta)$, we immediately isolate both projections of $\\vec{\\beta}$:</p>
<p>$$ 1 - \\beta\\cos\\theta = \\frac{1}{\\Gamma\\mathcal{D}} \\implies \\beta\\cos\\theta = 1 - \\frac{1}{\\Gamma\\mathcal{D}}, \\qquad \\beta\\sin\\theta = \\beta_{\\mathrm{app}}(1 - \\beta\\cos\\theta) = \\frac{\\beta_{\\mathrm{app}}}{\\Gamma\\mathcal{D}} $$</p>
<p>Squaring and summing eliminates $\\theta$, using $\\beta^2 = 1 - \\Gamma^{-2}$:</p>
<p>$$ 1 - \\frac{1}{\\Gamma^2} = \\left(1 - \\frac{1}{\\Gamma\\mathcal{D}}\\right)^2 + \\frac{\\beta_{\\mathrm{app}}^2}{\\Gamma^2\\mathcal{D}^2} = 1 - \\frac{2}{\\Gamma\\mathcal{D}} + \\frac{1 + \\beta_{\\mathrm{app}}^2}{\\Gamma^2\\mathcal{D}^2} $$</p>
<p>Multiplying through by $\\Gamma^2$ cancels the leading $1$ and isolates $\\Gamma$ linearly:</p>
<p>$$ \\frac{2\\Gamma}{\\mathcal{D}} = 1 + \\frac{1 + \\beta_{\\mathrm{app}}^2}{\\mathcal{D}^2} \\implies \\mathbf{\\Gamma = \\frac{\\beta_{\\mathrm{app}}^2 + \\mathcal{D}^2 + 1}{2\\mathcal{D}}} $$</p>
<p>Next, dividing $\\beta\\sin\\theta$ by $\\beta\\cos\\theta$ and substituting $\\Gamma\\mathcal{D} - 1 = \\frac{\\beta_{\\mathrm{app}}^2 + \\mathcal{D}^2 - 1}{2}$:</p>
<p>$$ \\tan\\theta = \\frac{\\beta_{\\mathrm{app}}}{\\Gamma\\mathcal{D} - 1} = \\mathbf{\\frac{2\\beta_{\\mathrm{app}}}{\\beta_{\\mathrm{app}}^2 + \\mathcal{D}^2 - 1}} $$</p>

<p><strong>(c) Intrinsic Jet Parameters (2.0 points):</strong><br>
Substituting $\\beta_{\\mathrm{app}} = 8.951$ ($\\beta_{\\mathrm{app}}^2 = 80.12$) and $\\mathcal{D} = 14.0$ ($\\mathcal{D}^2 = 196.0$):</p>
<p>$$ \\Gamma = \\frac{80.12 + 196.0 + 1}{2(14.0)} = \\mathbf{9.90} \\quad (9.897) $$</p>
<p>$$ \\beta = \\sqrt{1 - \\Gamma^{-2}} = \\sqrt{1 - 9.897^{-2}} = \\mathbf{0.9949} $$</p>
<p>$$ \\tan\\theta = \\frac{2(8.951)}{80.12 + 196.0 - 1} = 0.06507 \\implies \\theta = \\mathbf{3.72^\\circ} $$</p>

<p><strong>(d) Jet-to-Counter-Jet Flux Ratio (2.5 points):</strong><br>
Replacing $\\theta \\to \\pi - \\theta$ flips the sign of $\\cos\\theta$, so $\\mathcal{D}_+ / \\mathcal{D}_- = (1 + \\beta\\cos\\theta)/(1 - \\beta\\cos\\theta)$. With $\\beta\\cos\\theta = 0.99488 \\cos(3.72^\\circ) = 0.99278$:</p>
<p>$$ \\frac{\\mathcal{D}_+}{\\mathcal{D}_-} = \\frac{1 + 0.99278}{1 - 0.99278} = 276.1 $$</p>
<p>For continuous steady synchrotron jets with $\\alpha = 0.70$ ($2 + \\alpha = 2.70$):</p>
<p>$$ \\frac{S_{\\mathrm{jet}}}{S_{\\mathrm{cjet}}} = \\left(\\frac{1 + \\beta\\cos\\theta}{1 - \\beta\\cos\\theta}\\right)^{2+\\alpha} = (276.1)^{2.70} = \\mathbf{3.90 \\times 10^6} $$</p>
<p>Relativistic aberration, frequency shifting, and time compression amplify the approaching jet by nearly four million times relative to its twin counter-jet—far exceeding the dynamic range ($\\sim 10^3\\text{–}10^4$) of VLBI radio interferometers, rendering blazar jets apparently one-sided.</p>`
    },

    // Day 64 — 21.12.2026 (2026-W52)
    "2026-12-21": {
        type: "potd",
        date: "2026-12-21",
        startDate: "2026-12-21",
        endDate: "2026-12-21",
        isoWeek: "2026-W52",
        monthKey: "2026-12",
        uniqueId: "potd_2026_12_21",
        dayNumber: 64,
        scheduledDate: "21.12.2026",
        points: 10.0,
        title: "Thermal and Rotational Line Broadening in a Rapidly Rotating A0V Star",
        author: "Matei",
        module: "T4 · Stellar Parameters & Spectra",
        difficultyClass: "easy",
        difficultyText: "2.8 / 10.0",
        description: `<p>High-resolution optical spectroscopy of a rapidly rotating A0V main-sequence star (mass \\(M = 2.40\\,M_\\odot\\), radius \\(R = 2.20\\,R_\\odot\\), effective temperature \\(T_{\\mathrm{eff}} = 9800\\ \\mathrm{K}\\)) targets the photospheric \\(\\mathrm{Mg\\,II}\\) absorption line at rest wavelength \\(\\lambda_0 = 448.1\\ \\mathrm{nm}\\) (atomic mass \\(m_{\\mathrm{Mg}} = 24.305\\,m_u\\)).</p>
<ol type="a" style="padding-left: 20px; line-height: 1.8;">
    <li>Calculate the one-dimensional thermal RMS velocity \\(v_{\\mathrm{rms,1D}} = \\sqrt{k_B T_{\\mathrm{eff}} / m_{\\mathrm{Mg}}}\\) of magnesium ions and the thermal Doppler full width at half maximum (FWHM) \\(\\Delta\\lambda_{\\mathrm{th}} = \\frac{\\lambda_0}{c}\\sqrt{\\frac{8 k_B T_{\\mathrm{eff}} \\ln 2}{m_{\\mathrm{Mg}}}}\\) (in picometres, \\(\\mathrm{pm}\\)). Compare \\(\\Delta\\lambda_{\\mathrm{th}}\\) with the thermal Doppler FWHM of the hydrogen \\(\\mathrm{H}\\beta\\) line (\\(\\lambda = 486.1\\ \\mathrm{nm}\\), \\(m_{\\mathrm{H}} = 1.008\\,m_u\\)) formed at the same temperature. <em>(2.5 points)</em></li>
    <li>The observed \\(\\mathrm{Mg\\,II}\\) line exhibits a symmetric, dish-shaped rotational broadening profile with maximum limb-to-center half-width \\(\\Delta\\lambda_{\\mathrm{rot}} = 0.240\\ \\mathrm{nm}\\). Neglecting thermal and pressure broadening, determine the star's projected equatorial rotation speed \\(v\\sin i\\) (in \\(\\mathrm{km\\,s^{-1}}\\)) and justify why thermal broadening is negligible for \\(\\mathrm{Mg\\,II}\\). <em>(2.0 points)</em></li>
    <li>Neglecting rotational oblateness, calculate the star's equatorial breakup (critical) velocity \\(v_{\\mathrm{crit}} = \\sqrt{GM/R}\\) (in \\(\\mathrm{km\\,s^{-1}}\\)) and determine the minimum possible inclination angle \\(i_{\\min}\\) between the stellar spin axis and the line of sight. <em>(3.0 points)</em></li>
    <li>Space-based photometry detects a coherent rotational modulation period of \\(P_{\\mathrm{rot}} = 0.620\\ \\text{days}\\). Determine the true equatorial rotation speed \\(v_{\\mathrm{eq}}\\) (in \\(\\mathrm{km\\,s^{-1}}\\)), the spin inclination angle \\(i\\) (in degrees), and the ratio \\(v_{\\mathrm{eq}} / v_{\\mathrm{crit}}\\). <em>(2.5 points)</em></li>
</ol>
<p><strong>Constants:</strong> \\(G = 6.67430 \\times 10^{-11}\\ \\mathrm{m^3\\,kg^{-1}\\,s^{-2}}\\), \\(c = 2.99792 \\times 10^8\\ \\mathrm{m\\,s^{-1}}\\), \\(k_B = 1.38065 \\times 10^{-23}\\ \\mathrm{J\\,K^{-1}}\\), \\(m_u = 1.66054 \\times 10^{-27}\\ \\mathrm{kg}\\), \\(M_\\odot = 1.98847 \\times 10^{30}\\ \\mathrm{kg}\\), \\(R_\\odot = 6.957 \\times 10^8\\ \\mathrm{m}\\).</p>`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 16px;">Concept: Thermal Doppler line broadening, stellar rotational profiles (\\(v\\sin i\\)), Keplerian equatorial breakup limit, and inclination recovery from photometric rotation periods.</p>

<img src="assets/img/figures/potd/potd_2026_12_21_sol.svg" alt="POTD Day 64 Solution — Thermal Gaussian vs. Rotational Absorption Line Profile" class="user-diagram" onclick="window.openImageModal(this)">

<p><strong>(a) Thermal Doppler Velocity &amp; FWHM Comparison (2.5 points):</strong><br>
With \\(m_{\\mathrm{Mg}} = 24.305(1.66054 \\times 10^{-27}) = 4.0359 \\times 10^{-26}\\ \\mathrm{kg}\\), the one-dimensional thermal RMS velocity of magnesium ions at \\(T_{\\mathrm{eff}} = 9800\\ \\mathrm{K}\\) is:</p>
<p>$$ v_{\\mathrm{rms,1D}} = \\sqrt{\\frac{k_B T_{\\mathrm{eff}}}{m_{\\mathrm{Mg}}}} = \\sqrt{\\frac{(1.38065 \\times 10^{-23})(9800)}{4.0359 \\times 10^{-26}}} = 1831\\ \\mathrm{m\\,s^{-1}} = \\mathbf{1.83\\ \\mathrm{km\\,s^{-1}}} $$</p>
<p>Since \\(\\Delta\\lambda_{\\mathrm{th}} = \\frac{\\lambda_0}{c}\\sqrt{8\\ln 2}\\,v_{\\mathrm{rms,1D}}\\) (with \\(\\sqrt{8\\ln 2} = 2.3548\\)):</p>
<p>$$ \\Delta\\lambda_{\\mathrm{th}}(\\mathrm{Mg\\,II}) = \\frac{448.1 \\times 10^{-9}}{2.99792 \\times 10^8}(2.3548)(1831) = 6.445 \\times 10^{-12}\\ \\mathrm{m} = \\mathbf{6.45\\ \\mathrm{pm}} $$</p>
<p>Scaling to \\(\\mathrm{H}\\beta\\) (\\(\\lambda = 486.1\\ \\mathrm{nm}\\), \\(m_{\\mathrm{H}} = 1.008\\,m_u\\)) via \\(\\Delta\\lambda_{\\mathrm{th}} \\propto \\lambda\\,m^{-1/2}\\):</p>
<p>$$ \\frac{\\Delta\\lambda_{\\mathrm{th}}(\\mathrm{H}\\beta)}{\\Delta\\lambda_{\\mathrm{th}}(\\mathrm{Mg\\,II})} = \\frac{486.1}{448.1}\\sqrt{\\frac{24.305}{1.008}} = \\mathbf{5.33} \\implies \\Delta\\lambda_{\\mathrm{th}}(\\mathrm{H}\\beta) = \\mathbf{34.3\\ \\mathrm{pm}} $$</p>

<p><strong>(b) Projected Rotation Speed \\(v\\sin i\\) (2.0 points):</strong><br>
Photons emitted from the approaching and receding equatorial limbs experience maximum non-relativistic Doppler shifts \\(\\pm (v\\sin i)/c\\), so the half-width at zero intensity satisfies \\(\\Delta\\lambda_{\\mathrm{rot}} = \\lambda_0 (v\\sin i)/c\\):</p>
<p>$$ v\\sin i = c\\,\\frac{\\Delta\\lambda_{\\mathrm{rot}}}{\\lambda_0} = (2.99792 \\times 10^5\\ \\mathrm{km\\,s^{-1}})\\frac{0.240\\ \\mathrm{nm}}{448.1\\ \\mathrm{nm}} = \\mathbf{160.6\\ \\mathrm{km\\,s^{-1}}} $$</p>
<p>Because the rotational half-width \\(\\Delta\\lambda_{\\mathrm{rot}} = 240\\ \\mathrm{pm}\\) exceeds the thermal half-width \\(\\frac{1}{2}\\Delta\\lambda_{\\mathrm{th}}(\\mathrm{Mg\\,II}) = 3.22\\ \\mathrm{pm}\\) by a factor of \\(\\approx 75\\) (equivalently \\(v\\sin i \\gg v_{\\mathrm{rms,1D}}\\)), thermal broadening contributes less than \\(0.1\\%\\) in quadrature and is completely negligible.</p>

<p><strong>(c) Equatorial Breakup Velocity &amp; Minimum Inclination (3.0 points):</strong><br>
At equatorial breakup, centrifugal acceleration equals surface gravity (\\(v_{\\mathrm{crit}}^2/R = GM/R^2\\)):</p>
<p>$$ v_{\\mathrm{crit}} = \\sqrt{\\frac{GM}{R}} = \\sqrt{\\frac{(6.67430 \\times 10^{-11})(2.40 \\times 1.98847 \\times 10^{30})}{2.20 \\times 6.957 \\times 10^8}} = 4.562 \\times 10^5\\ \\mathrm{m\\,s^{-1}} = \\mathbf{456\\ \\mathrm{km\\,s^{-1}}} $$</p>
<p>Requiring the true equatorial speed to remain gravitationally bound (\\(v_{\\mathrm{eq}} = (v\\sin i)/\\sin i \\le v_{\\mathrm{crit}}\\)) sets a strict lower limit on \\(\\sin i\\):</p>
<p>$$ \\sin i \\ge \\frac{v\\sin i}{v_{\\mathrm{crit}}} = \\frac{160.57}{456.19} = 0.3520 \\implies i_{\\min} = \\arcsin(0.3520) = \\mathbf{20.6^\\circ} $$</p>

<p><strong>(d) True Equatorial Speed &amp; Spin Inclination (2.5 points):</strong><br>
Converting \\(P_{\\mathrm{rot}} = 0.620 \\times 86{,}400 = 5.3568 \\times 10^4\\ \\mathrm{s}\\) and \\(R = 2.20 \\times 6.957 \\times 10^8 = 1.5305 \\times 10^9\\ \\mathrm{m}\\):</p>
<p>$$ v_{\\mathrm{eq}} = \\frac{2\\pi R}{P_{\\mathrm{rot}}} = \\frac{2\\pi(1.5305 \\times 10^9)}{5.3568 \\times 10^4} = 1.795 \\times 10^5\\ \\mathrm{m\\,s^{-1}} = \\mathbf{179.5\\ \\mathrm{km\\,s^{-1}}} $$</p>
<p>Hence the spin inclination and critical-velocity fraction are:</p>
<p>$$ \\sin i = \\frac{v\\sin i}{v_{\\mathrm{eq}}} = \\frac{160.57}{179.52} = 0.8944 \\implies i = \\mathbf{63.4^\\circ}, \\qquad \\frac{v_{\\mathrm{eq}}}{v_{\\mathrm{crit}}} = \\frac{179.52}{456.19} = \\mathbf{0.394} \\quad (39.4\\%) $$</p>`
    },

    // Day 65 — 22.12.2026 (2026-W52)
    "2026-12-22": {
        type: "potd",
        date: "2026-12-22",
        startDate: "2026-12-22",
        endDate: "2026-12-22",
        isoWeek: "2026-W52",
        monthKey: "2026-12",
        uniqueId: "potd_2026_12_22",
        dayNumber: 65,
        scheduledDate: "22.12.2026",
        points: 10.0,
        title: "Inverse-Compton Boosting of CMB Photons and the Equivalent Magnetic Field",
        author: "Matei",
        module: "T2 · Radiation Physics & Relativity",
        difficultyClass: "medium",
        difficultyText: "4.6 / 10.0",
        description: `<p>An ultra-relativistic cosmic-ray electron with Lorentz factor \\(\\gamma = 2.00 \\times 10^3\\) travels through a nearby (\\(z \\approx 0\\)) galaxy-cluster radio halo bathed in the isotropic Cosmic Microwave Background (CMB) blackbody radiation field at temperature \\(T_{\\mathrm{CMB}} = 2.7255\\ \\mathrm{K}\\). Take the mean CMB photon energy in the laboratory frame to be \\(\\epsilon_0 = 2.70\\,k_B T_{\\mathrm{CMB}}\\).</p>
<img src="assets/img/figures/potd/potd_2026_12_22_desc.svg" alt="POTD Day 65 — Head-On Inverse-Compton Scattering of CMB Photon" class="user-diagram" onclick="window.openImageModal(this)">
<ol type="a" style="padding-left: 20px; line-height: 1.8;">
    <li>Calculate \\(\\epsilon_0\\) (in \\(\\mathrm{eV}\\)) and the maximum photon energy \\(\\epsilon'_{\\max}\\) seen in the electron's instantaneous rest frame (corresponding to a head-on collision). Compare \\(\\epsilon'_{\\max}\\) with the electron rest energy \\(m_e c^2\\) to verify that the scattering lies deeply in the Thomson regime (\\(\\epsilon'_{\\max} \\ll m_e c^2\\)). <em>(2.0 points)</em></li>
    <li>For a head-on collision in the Thomson limit (elastic scattering in the electron rest frame, \\(\\epsilon'_f \\simeq \\epsilon'_i\\)), use two successive relativistic Doppler transformations to prove that a photon backscattered directly along the electron's velocity vector emerges in the lab frame with maximum energy \\(\\epsilon_{\\max} = (1 + \\beta)^2 \\gamma^2 \\epsilon_0 \\simeq 4\\gamma^2 \\epsilon_0\\). Evaluate \\(\\epsilon_{\\max}\\) (in \\(\\mathrm{keV}\\)), the corresponding minimum photon wavelength \\(\\lambda_{\\min}\\) (in \\(\\mathrm{nm}\\)), and identify the electromagnetic band. <em>(3.0 points)</em></li>
    <li>In an isotropic radiation field of energy density \\(u_{\\mathrm{rad}} = a_{\\mathrm{rad}} T_{\\mathrm{CMB}}^4\\) (where \\(a_{\\mathrm{rad}} = 4\\sigma / c\\)), the angle-averaged inverse-Compton power radiated by a single electron is \\(P_{\\mathrm{IC}} = \\frac{4}{3}\\sigma_T c \\beta^2 \\gamma^2 u_{\\mathrm{rad}}\\). Compute \\(u_{\\mathrm{rad}}\\) (in \\(\\mathrm{J\\,m^{-3}}\\)), \\(P_{\\mathrm{IC}}\\) (in \\(\\mathrm{W}\\)), and the inverse-Compton cooling timescale \\(t_{\\mathrm{IC}} = \\gamma m_e c^2 / P_{\\mathrm{IC}}\\) (in \\(\\mathrm{Myr}\\)). <em>(3.0 points)</em></li>
    <li>The same electron simultaneously radiates synchrotron power \\(P_{\\mathrm{sync}} = \\frac{4}{3}\\sigma_T c \\beta^2 \\gamma^2 u_B\\) in the cluster magnetic field \\(B\\), where \\(u_B = B^2 / (2\\mu_0)\\). Calculate the equivalent CMB magnetic field strength \\(B_{\\mathrm{CMB}}\\) at which \\(P_{\\mathrm{sync}} = P_{\\mathrm{IC}}\\) today (in \\(\\mu\\mathrm{G}\\)), and determine how \\(B_{\\mathrm{CMB}}(z)\\) scales with cosmological redshift \\(z\\). <em>(2.0 points)</em></li>
</ol>
<p><strong>Constants:</strong> \\(c = 2.99792 \\times 10^8\\ \\mathrm{m\\,s^{-1}}\\), \\(h = 6.62607 \\times 10^{-34}\\ \\mathrm{J\\,s}\\), \\(k_B = 1.38065 \\times 10^{-23}\\ \\mathrm{J\\,K^{-1}}\\), \\(\\sigma = 5.67037 \\times 10^{-8}\\ \\mathrm{W\\,m^{-2}\\,K^{-4}}\\), \\(m_e = 9.10938 \\times 10^{-31}\\ \\mathrm{kg}\\), \\(\\sigma_T = 6.65246 \\times 10^{-29}\\ \\mathrm{m^2}\\), \\(\\mu_0 = 4\\pi \\times 10^{-7}\\ \\mathrm{N\\,A^{-2}}\\), \\(1\\ \\mathrm{eV} = 1.60218 \\times 10^{-19}\\ \\mathrm{J}\\), \\(1\\ \\mathrm{T} = 10^4\\ \\mathrm{G}\\), \\(1\\ \\mathrm{yr} = 3.15576 \\times 10^7\\ \\mathrm{s}\\).</p>`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 16px;">Concept: Relativistic Lorentz boosts of photons, inverse-Compton \\(4\\gamma^2\\) energy boosting in the Thomson limit, radiative cooling lifetimes, and the redshift-dependent CMB equivalent magnetic field \\(B_{\\mathrm{CMB}}(z)\\).</p>

<img src="assets/img/figures/potd/potd_2026_12_22_sol.svg" alt="POTD Day 65 Solution — 4γ² Inverse-Compton Jump &amp; B_CMB(z) Scaling" class="user-diagram" onclick="window.openImageModal(this)">

<p><strong>(a) Lab-Frame &amp; Rest-Frame Photon Energies (2.0 points):</strong><br>
Evaluating the mean CMB photon energy at \\(T_{\\mathrm{CMB}} = 2.7255\\ \\mathrm{K}\\):</p>
<p>$$ \\epsilon_0 = 2.70\\,k_B T_{\\mathrm{CMB}} = 2.70(1.38065 \\times 10^{-23})(2.7255) = 1.0160 \\times 10^{-22}\\ \\mathrm{J} = \\mathbf{6.34 \\times 10^{-4}\\ \\mathrm{eV}} $$</p>
<p>For a photon meeting the electron head-on (angle \\(\\theta = \\pi\\) to the electron velocity in the lab frame), the Lorentz transformation to the electron's rest frame boosts its energy by \\(\\gamma(1 + \\beta)\\). Since \\(\\gamma = 2.00 \\times 10^3\\), \\(\\beta = \\sqrt{1 - \\gamma^{-2}} = 0.999999875 \\approx 1\\):</p>
<p>$$ \\epsilon'_{\\max} = \\gamma(1 + \\beta)\\epsilon_0 \\simeq 2\\gamma\\epsilon_0 = 2(2.00 \\times 10^3)(6.341 \\times 10^{-4}\\ \\mathrm{eV}) = \\mathbf{2.54\\ \\mathrm{eV}} $$</p>
<p>Comparing with the electron rest energy \\(m_e c^2 = 511.0\\ \\mathrm{keV} = 5.110 \\times 10^5\\ \\mathrm{eV}\\):</p>
<p>$$ \\frac{\\epsilon'_{\\max}}{m_e c^2} = \\frac{2.537}{5.110 \\times 10^5} = 4.96 \\times 10^{-6} \\ll 1 $$</p>
<p>Electron recoil is negligible, confirming that the scattering operates deeply within the classical Thomson regime.</p>

<p><strong>(b) Maximum Scattered Photon Energy &amp; Band (3.0 points):</strong><br>
In the Thomson regime, scattering in the electron rest frame is elastic: \\(\\epsilon'_f = \\epsilon'_i = \\gamma(1 + \\beta)\\epsilon_0\\). Transforming back to the lab frame for a photon scattered at rest-frame angle \\(\\theta'\\) relative to the electron's motion gives \\(\\epsilon_f = \\gamma(1 + \\beta\\cos\\theta')\\epsilon'_f\\). This reaches its maximum for exact backscattering along the electron's forward direction (\\(\\theta' = 0\\), \\(\\cos\\theta' = 1\\)):</p>
<p>$$ \\epsilon_{\\max} = \\gamma(1 + \\beta)\\epsilon'_f = \\mathbf{(1 + \\beta)^2 \\gamma^2 \\epsilon_0 \\simeq 4\\gamma^2 \\epsilon_0} $$</p>
<p>Substituting \\(\\gamma = 2.00 \\times 10^3\\) and \\(\\epsilon_0 = 6.341 \\times 10^{-4}\\ \\mathrm{eV}\\):</p>
<p>$$ \\epsilon_{\\max} = 4(2.00 \\times 10^3)^2(6.341 \\times 10^{-4}\\ \\mathrm{eV}) = 1.015 \\times 10^4\\ \\mathrm{eV} = \\mathbf{10.15\\ \\mathrm{keV}} $$</p>
<p>The corresponding minimum wavelength is:</p>
<p>$$ \\lambda_{\\min} = \\frac{hc}{\\epsilon_{\\max}} = \\frac{(6.62607 \\times 10^{-34})(2.99792 \\times 10^8)}{1.0146 \\times 10^4 \\times 1.60218 \\times 10^{-19}} = 1.222 \\times 10^{-10}\\ \\mathrm{m} = \\mathbf{0.122\\ \\mathrm{nm}} $$</p>
<p>Microwave CMB photons are thus boosted into the <strong>X-ray</strong> band (medium/hard X-rays).</p>

<p><strong>(c) CMB Energy Density, Inverse-Compton Power &amp; Cooling Time (3.0 points):</strong><br>
With radiation constant \\(a_{\\mathrm{rad}} = 4\\sigma / c = 7.56573 \\times 10^{-16}\\ \\mathrm{J\\,m^{-3}\\,K^{-4}}\\):</p>
<p>$$ u_{\\mathrm{rad}} = a_{\\mathrm{rad}} T_{\\mathrm{CMB}}^4 = (7.56573 \\times 10^{-16})(2.7255)^4 = \\mathbf{4.175 \\times 10^{-14}\\ \\mathrm{J\\,m^{-3}}} \\quad (0.261\\ \\mathrm{eV\\,cm^{-3}}) $$</p>
<p>Evaluating the angle-averaged inverse-Compton power with \\(\\beta \\simeq 1\\):</p>
<p>$$ P_{\\mathrm{IC}} = \\frac{4}{3}\\sigma_T c \\beta^2 \\gamma^2 u_{\\mathrm{rad}} = \\frac{4}{3}(6.65246 \\times 10^{-29})(2.99792 \\times 10^8)(2.00 \\times 10^3)^2(4.1748 \\times 10^{-14}) = \\mathbf{4.44 \\times 10^{-27}\\ \\mathrm{W}} $$</p>
<p>The electron's total relativistic energy is \\(E_e = \\gamma m_e c^2 = (2.00 \\times 10^3)(9.10938 \\times 10^{-31})(2.99792 \\times 10^8)^2 = 1.6374 \\times 10^{-10}\\ \\mathrm{J}\\), giving a radiative cooling time of:</p>
<p>$$ t_{\\mathrm{IC}} = \\frac{E_e}{P_{\\mathrm{IC}}} = \\frac{1.6374 \\times 10^{-10}}{4.4406 \\times 10^{-27}} = 3.687 \\times 10^{16}\\ \\mathrm{s} = \\mathbf{1.17 \\times 10^3\\ \\mathrm{Myr}} \\quad (1.17\\ \\mathrm{Gyr}) $$</p>

<p><strong>(d) Equivalent CMB Magnetic Field &amp; Redshift Scaling (2.0 points):</strong><br>
Setting \\(P_{\\mathrm{sync}} = P_{\\mathrm{IC}}\\) directly equates the magnetic and radiation energy densities, \\(u_B = u_{\\mathrm{rad}}\\):</p>
<p>$$ \\frac{B_{\\mathrm{CMB}}^2}{2\\mu_0} = u_{\\mathrm{rad}} \\implies B_{\\mathrm{CMB}} = \\sqrt{2\\mu_0 u_{\\mathrm{rad}}} = \\sqrt{2(4\\pi \\times 10^{-7})(4.1748 \\times 10^{-14})} = 3.239 \\times 10^{-10}\\ \\mathrm{T} = \\mathbf{3.24\\ \\mu\\mathrm{G}} $$</p>
<p>Because adiabatic cosmic expansion cools the CMB temperature as \\(T_{\\mathrm{CMB}}(z) = T_{\\mathrm{CMB}}(0)(1 + z)\\), its energy density grows as \\(u_{\\mathrm{rad}}(z) \\propto T_{\\mathrm{CMB}}(z)^4 \\propto (1 + z)^4\\). Consequently, the equivalent magnetic field scales quadratically with \\((1 + z)\\):</p>
<p>$$ \\mathbf{B_{\\mathrm{CMB}}(z) = B_{\\mathrm{CMB}}(0)\\,(1 + z)^2 = 3.24\\,(1 + z)^2\\ \\mu\\mathrm{G}} $$</p>
<p>At high redshift, rapidly rising inverse-Compton losses off the CMB strongly suppress extended radio synchrotron emission unless cluster magnetic fields exceed \\(3.24(1+z)^2\\ \\mu\\mathrm{G}\\).</p>`
    },

    // Day 66 — 23.12.2026 (2026-W52)
    "2026-12-23": {
        type: "potd",
        date: "2026-12-23",
        startDate: "2026-12-23",
        endDate: "2026-12-23",
        isoWeek: "2026-W52",
        monthKey: "2026-12",
        uniqueId: "potd_2026_12_23",
        dayNumber: 66,
        scheduledDate: "23.12.2026",
        points: 10.0,
        title: "Kelvin–Helmholtz Contraction Along the Hayashi Track",
        author: "Matei",
        module: "T7 · Stellar Evolution",
        difficultyClass: "easy",
        difficultyText: "3.2 / 10.0",
        description: `<p>A pre-main-sequence protostar of mass \\(M = 1.00\\,M_\\odot\\) is fully convective and contracts quasi-statically down the vertical Hayashi track at constant effective temperature \\(T_{\\mathrm{eff}} = 4000\\ \\mathrm{K}\\) from an initial radius \\(R_1 = 5.00\\,R_\\odot\\) to a final radius \\(R_2 = 1.50\\,R_\\odot\\). Model the interior as an \\(n = 3/2\\) polytrope of ideal monatomic gas (\\(\\gamma = 5/3\\)), for which the gravitational potential energy is</p>
<p>$$ \\Omega(R) = -\\frac{3}{5 - n}\\frac{GM^2}{R} = -\\frac{6}{7}\\frac{GM^2}{R}. $$</p>
<p>Neglect nuclear energy generation and mass loss during this contraction phase.</p>
<ol type="a" style="padding-left: 20px; line-height: 1.8;">
    <li>Apply the virial theorem \\(2K + \\Omega = 0\\) (where \\(K\\) is the total internal thermal kinetic energy) to express the star's total mechanical energy \\(E(R) = K + \\Omega\\) in terms of \\(G\\), \\(M\\), and \\(R\\), and prove that exactly half of the gravitational potential energy released during contraction is radiated into space while the other half heats the interior. <em>(2.0 points)</em></li>
    <li>Calculate the total energy \\(\\Delta E_{\\mathrm{rad}}\\) (in joules) radiated by the protostar as it contracts from \\(R_1 = 5.00\\,R_\\odot\\) to \\(R_2 = 1.50\\,R_\\odot\\). <em>(2.0 points)</em></li>
    <li>Equating the surface blackbody luminosity \\(L(R) = 4\\pi R^2 \\sigma T_{\\mathrm{eff}}^4\\) to \\(-dE/dt\\), derive an exact closed-form expression for the contraction time \\(t_{\\mathrm{KH}}\\) from \\(R_1\\) to \\(R_2\\) along a constant-\\(T_{\\mathrm{eff}}\\) Hayashi track, and evaluate \\(t_{\\mathrm{KH}}\\) in years. <em>(3.5 points)</em></li>
    <li>Compute the instantaneous Kelvin–Helmholtz timescale \\(\\tau_{\\mathrm{KH}}(R) = |E(R)| / L(R)\\) (in years) at both \\(R_1\\) and \\(R_2\\), and determine the change in bolometric magnitude \\(\\Delta M_{\\mathrm{bol}} = M_{\\mathrm{bol}}(R_2) - M_{\\mathrm{bol}}(R_1)\\) during this contraction. <em>(2.5 points)</em></li>
</ol>
<p><strong>Constants:</strong> \\(G = 6.67430 \\times 10^{-11}\\ \\mathrm{m^3\\,kg^{-1}\\,s^{-2}}\\), \\(\\sigma = 5.67037 \\times 10^{-8}\\ \\mathrm{W\\,m^{-2}\\,K^{-4}}\\), \\(M_\\odot = 1.98847 \\times 10^{30}\\ \\mathrm{kg}\\), \\(R_\\odot = 6.957 \\times 10^8\\ \\mathrm{m}\\), \\(1\\ \\mathrm{yr} = 3.15576 \\times 10^7\\ \\mathrm{s}\\).</p>`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 16px;">Concept: Virial theorem energy partitioning for an \\(n = 3/2\\) convective polytrope, Hayashi-track contraction integral (\\(t \\propto R^{-3}\\)), and bolometric dimming during pre-main-sequence evolution.</p>

<img src="assets/img/figures/potd/potd_2026_12_23_sol.svg" alt="POTD Day 66 Solution — Vertical Hayashi Track &amp; Kelvin–Helmholtz Contraction" class="user-diagram" onclick="window.openImageModal(this)">

<p><strong>(a) Total Energy &amp; Virial Partitioning (2.0 points):</strong><br>
From the virial theorem \\(2K + \\Omega = 0\\), the internal thermal energy is \\(K = -\\frac{1}{2}\\Omega\\), so the total energy is:</p>
<p>$$ E(R) = K + \\Omega = \\frac{1}{2}\\Omega = \\mathbf{-\\frac{3}{7}\\frac{GM^2}{R}} $$</p>
<p>When the star contracts (\\(\\Delta R < 0\\)), the gravitational potential energy becomes more negative (\\(\\Delta\\Omega < 0\\), releasing gravitational energy \\(|\\Delta\\Omega| = -\\Delta\\Omega > 0\\)). The thermal energy rises by \\(\\Delta K = -\\frac{1}{2}\\Delta\\Omega = +\\frac{1}{2}|\\Delta\\Omega|\\), while energy conservation demands that the remaining energy be radiated away:</p>
<p>$$ \\Delta E_{\\mathrm{rad}} = -\\Delta E = -\\frac{1}{2}\\Delta\\Omega = \\frac{1}{2}|\\Delta\\Omega| = \\Delta K $$</p>
<p>Thus exactly half of the released gravitational binding energy heats the protostellar interior and half escapes as radiation.</p>

<p><strong>(b) Total Radiated Energy \\(\\Delta E_{\\mathrm{rad}}\\) (2.0 points):</strong><br>
Evaluating \\(E(R_1) - E(R_2) = \\frac{3}{7}GM^2\\left(\\frac{1}{R_2} - \\frac{1}{R_1}\\right)\\) with \\(GM^2 = (6.67430 \\times 10^{-11})(1.98847 \\times 10^{30})^2 = 2.6390 \\times 10^{50}\\ \\mathrm{J\\,m}\\):</p>
<p>$$ \\frac{1}{R_2} - \\frac{1}{R_1} = \\frac{1}{R_\\odot}\\left(\\frac{1}{1.50} - \\frac{1}{5.00}\\right) = \\frac{0.46667}{6.957 \\times 10^8\\ \\mathrm{m}} = 6.7079 \\times 10^{-10}\\ \\mathrm{m^{-1}} $$</p>
<p>$$ \\Delta E_{\\mathrm{rad}} = \\frac{3}{7}(2.6390 \\times 10^{50})(6.7079 \\times 10^{-10}) = \\mathbf{7.59 \\times 10^{40}\\ \\mathrm{J}} $$</p>

<p><strong>(c) Exact Hayashi-Track Contraction Time (3.5 points):</strong><br>
Differentiating \\(E(R) = -\\frac{3}{7}\\frac{GM^2}{R}\\) with respect to time gives \\(-\\frac{dE}{dt} = -\\frac{3}{7}\\frac{GM^2}{R^2}\\frac{dR}{dt}\\). Setting this equal to \\(L(R) = 4\\pi R^2 \\sigma T_{\\mathrm{eff}}^4\\) separates variables cleanly:</p>
<p>$$ 4\\pi R^2 \\sigma T_{\\mathrm{eff}}^4 = -\\frac{3}{7}\\frac{GM^2}{R^2}\\frac{dR}{dt} \\implies dt = -\\frac{3 G M^2}{28\\pi \\sigma T_{\\mathrm{eff}}^4}\\frac{dR}{R^4} $$</p>
<p>Integrating from \\(R_1\\) to \\(R_2\\) at constant \\(T_{\\mathrm{eff}}\\) (using \\(\\int_{R_1}^{R_2} (-R^{-4})\\,dR = \\frac{1}{3}(R_2^{-3} - R_1^{-3})\\)):</p>
<p>$$ \\mathbf{t_{\\mathrm{KH}} = \\frac{G M^2}{28\\pi \\sigma T_{\\mathrm{eff}}^4}\\left(\\frac{1}{R_2^3} - \\frac{1}{R_1^3}\\right)} $$</p>
<p>Numerically, \\(28\\pi\\sigma T_{\\mathrm{eff}}^4 = 28\\pi(5.67037 \\times 10^{-8})(4000)^4 = 1.2768 \\times 10^9\\ \\mathrm{W\\,m^{-2}}\\) and \\(R_2^{-3} - R_1^{-3} = R_\\odot^{-3}(1.50^{-3} - 5.00^{-3}) = (2.9698 \\times 10^{-27})(0.28830) = 8.5618 \\times 10^{-28}\\ \\mathrm{m^{-3}}\\):</p>
<p>$$ t_{\\mathrm{KH}} = \\frac{2.6390 \\times 10^{50}}{1.2768 \\times 10^9}(8.5618 \\times 10^{-28}) = 1.770 \\times 10^{14}\\ \\mathrm{s} = \\mathbf{5.61 \\times 10^6\\ \\mathrm{yr}} \\quad (5.61\\ \\mathrm{Myr}) $$</p>

<p><strong>(d) Instantaneous Timescales &amp; Bolometric Dimming (2.5 points):</strong><br>
Since \\(|E(R)| \\propto R^{-1}\\) and \\(L(R) \\propto R^2\\) along a constant-\\(T_{\\mathrm{eff}}\\) track, the instantaneous timescale scales steeply as \\(\\tau_{\\mathrm{KH}}(R) = \\frac{|E(R)|}{L(R)} = \\frac{3 G M^2}{28\\pi \\sigma T_{\\mathrm{eff}}^4 R^3} \\propto R^{-3}\\). Notice that \\(t_{\\mathrm{KH}} = \\frac{1}{3}[\\tau_{\\mathrm{KH}}(R_2) - \\tau_{\\mathrm{KH}}(R_1)]\\):</p>
<p>$$ L(R_1) = 4\\pi(5.00 R_\\odot)^2 \\sigma (4000)^4 = 2.207 \\times 10^{27}\\ \\mathrm{W} = 5.77\\,L_\\odot, \\qquad L(R_2) = \\left(\\frac{1.50}{5.00}\\right)^2 L(R_1) = 0.519\\,L_\\odot $$</p>
<p>$$ \\tau_{\\mathrm{KH}}(R_1) = \\frac{3.251 \\times 10^{40}}{2.207 \\times 10^{27}} = 1.473 \\times 10^{13}\\ \\mathrm{s} = \\mathbf{4.67 \\times 10^5\\ \\mathrm{yr}} \\quad (0.467\\ \\mathrm{Myr}) $$</p>
<p>$$ \\tau_{\\mathrm{KH}}(R_2) = \\left(\\frac{5.00}{1.50}\\right)^3 \\tau_{\\mathrm{KH}}(R_1) = 37.04\\,\\tau_{\\mathrm{KH}}(R_1) = \\mathbf{1.73 \\times 10^7\\ \\mathrm{yr}} \\quad (17.3\\ \\mathrm{Myr}) $$</p>
<p>Because luminosity drops by a factor of \\((R_2 / R_1)^2 = (1.50/5.00)^2 = 0.0900\\), the protostar dims vertically on the H–R diagram by:</p>
<p>$$ \\Delta M_{\\mathrm{bol}} = -2.5\\log_{10}\\!\\left(\\frac{L(R_2)}{L(R_1)}\\right) = -5\\log_{10}\\!\\left(\\frac{1.50}{5.00}\\right) = \\mathbf{+2.61\\ \\mathrm{mag}} $$</p>`
    },

    // Day 67 — 24.12.2026 (2026-W52)
    "2026-12-24": {
        type: "potd",
        date: "2026-12-24",
        startDate: "2026-12-24",
        endDate: "2026-12-24",
        isoWeek: "2026-W52",
        monthKey: "2026-12",
        uniqueId: "potd_2026_12_24",
        dayNumber: 67,
        scheduledDate: "24.12.2026",
        points: 10.0,
        title: "Shapiro Time Delay and Mass Measurement of a Millisecond Binary Pulsar",
        author: "Matei",
        module: "T8 · Stellar Remnants & General Relativity",
        difficultyClass: "medium",
        difficultyText: "5.2 / 10.0",
        description: `<p>A millisecond pulsar of mass \\(m_p\\) moves on a circular, nearly edge-on orbit of period \\(P_b = 8.69\\ \\text{days}\\) around a white-dwarf companion of mass \\(m_c\\). Precision radio pulse timing measures the projected semimajor axis of the pulsar's barycentric orbit, \\(x_p \\equiv (a_p \\sin i)/c = 11.29\\ \\mathrm{s}\\), together with the General Relativistic Shapiro time delay experienced by radio signals passing through the companion's gravitational well:</p>
<p>$$ \\Delta t_S(\\phi) = -2\\,r_S\\,\\ln\\!(1 - s\\sin\\phi), \\qquad r_S \\equiv \\frac{G m_c}{c^3}, \\qquad s \\equiv \\sin i, $$</p>
<p>where \\(\\phi\\) is the orbital phase measured from the ascending node (\\(\\phi = \\pi/2\\) at superior conjunction, when the pulsar lies behind the white dwarf, and \\(\\phi = 3\\pi/2\\) at inferior conjunction). Timing fits yield the Shapiro range and shape parameters \\(r_S = 2.463\\ \\mu\\mathrm{s}\\) and \\(s = 0.99989\\).</p>
<img src="assets/img/figures/potd/potd_2026_12_24_desc.svg" alt="POTD Day 67 — Nearly Edge-On Millisecond Pulsar–White Dwarf Shapiro Geometry" class="user-diagram" onclick="window.openImageModal(this)">
<ol type="a" style="padding-left: 20px; line-height: 1.8;">
    <li>Determine the companion white-dwarf mass \\(m_c\\) (in \\(M_\\odot\\)) and the orbital inclination angle \\(i\\) (in degrees). <em>(2.0 points)</em></li>
    <li>Calculate the Shapiro delay at superior conjunction (\\(\\phi = \\pi/2\\)), at inferior conjunction (\\(\\phi = 3\\pi/2\\)), and the peak-to-peak amplitude \\(\\Delta t_{\\mathrm{pp}} = \\Delta t_S(\\pi/2) - \\Delta t_S(3\\pi/2)\\) (in \\(\\mu\\mathrm{s}\\)). Briefly explain why this relativistic delay is sharpest near superior conjunction and easiest to separate from the Newtonian Rømer delay in nearly edge-on binaries. <em>(2.5 points)</em></li>
    <li>Using the binary mass function
    $$ f(m_p, m_c, i) = \\frac{(m_c \\sin i)^3}{(m_p + m_c)^2} = \\frac{4\\pi^2 (a_p \\sin i)^3}{G P_b^2} = \\frac{4\\pi^2 c^3 x_p^3}{G P_b^2}, $$
    evaluate \\(f\\) (in \\(M_\\odot\\)) and solve for the neutron-star mass \\(m_p\\) (in \\(M_\\odot\\)). <em>(3.0 points)</em></li>
    <li>Calculate the total physical orbital separation \\(a = a_p + a_c\\) (in \\(R_\\odot\\)) and the minimum impact parameter \\(b_{\\min} = a\\cos i\\) of the radio beam passing the white dwarf at superior conjunction (in \\(\\mathrm{km}\\)). Verify whether the radio beam clears a typical white dwarf of radius \\(R_{\\mathrm{WD}} = 1.0 \\times 10^4\\ \\mathrm{km}\\) without being eclipsed. <em>(2.5 points)</em></li>
</ol>
<p><strong>Constants:</strong> \\(G = 6.67430 \\times 10^{-11}\\ \\mathrm{m^3\\,kg^{-1}\\,s^{-2}}\\), \\(c = 2.99792 \\times 10^8\\ \\mathrm{m\\,s^{-1}}\\), \\(M_\\odot = 1.98847 \\times 10^{30}\\ \\mathrm{kg}\\), \\(R_\\odot = 6.957 \\times 10^8\\ \\mathrm{m}\\).</p>`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 16px;">Concept: Post-Keplerian Shapiro timing delay (range \\(r_S\\) and shape \\(s = \\sin i\\)), Keplerian mass-function inversion for heavy neutron-star masses, and superior-conjunction ray geometry.</p>

<img src="assets/img/figures/potd/potd_2026_12_24_sol.svg" alt="POTD Day 67 Solution — Exact General Relativistic Shapiro Time Delay Spike" class="user-diagram" onclick="window.openImageModal(this)">

<p><strong>(a) Companion Mass \\(m_c\\) &amp; Inclination \\(i\\) (2.0 points):</strong><br>
Inverting the Shapiro range \\(r_S = G m_c / c^3\\) (noting the solar gravitational time \\(T_\\odot = G M_\\odot / c^3 = 4.9255\\ \\mu\\mathrm{s}\\)):</p>
<p>$$ m_c = \\frac{r_S c^3}{G} = \\frac{(2.463 \\times 10^{-6})(2.99792 \\times 10^8)^3}{6.67430 \\times 10^{-11}} = 9.943 \\times 10^{29}\\ \\mathrm{kg} = \\mathbf{0.500\\,M_\\odot} $$</p>
<p>From the Shapiro shape parameter \\(s = \\sin i = 0.99989\\):</p>
<p>$$ i = \\arcsin(0.99989) = \\mathbf{89.15^\\circ} \\quad (90^\\circ - i = 0.850^\\circ) $$</p>

<p><strong>(b) Peak-to-Peak Shapiro Delay &amp; Detectability (2.5 points):</strong><br>
Evaluating \\(\\Delta t_S(\\phi) = -2 r_S \\ln(1 - s\\sin\\phi)\\) at superior (\\(\\sin\\phi = +1\\)) and inferior (\\(\\sin\\phi = -1\\)) conjunction:</p>
<p>$$ \\Delta t_S\\!\\left(\\frac{\\pi}{2}\\right) = -2(2.463\\ \\mu\\mathrm{s})\\ln(1 - 0.99989) = -4.926\\ln(1.10 \\times 10^{-4}) = \\mathbf{+44.9\\ \\mu\\mathrm{s}} $$</p>
<p>$$ \\Delta t_S\\!\\left(\\frac{3\\pi}{2}\\right) = -2(2.463\\ \\mu\\mathrm{s})\\ln(1 + 0.99989) = -4.926\\ln(1.99989) = \\mathbf{-3.41\\ \\mu\\mathrm{s}} $$</p>
<p>$$ \\Delta t_{\\mathrm{pp}} = \\Delta t_S\\!\\left(\\frac{\\pi}{2}\\right) - \\Delta t_S\\!\\left(\\frac{3\\pi}{2}\\right) = 2 r_S \\ln\\!\\left(\\frac{1 + s}{1 - s}\\right) = 44.90 - (-3.41) = \\mathbf{48.3\\ \\mu\\mathrm{s}} $$</p>
<p>As \\(s \\to 1\\), \\(1 - s\\sin\\phi\\) approaches zero solely in a narrow angular window around \\(\\phi = \\pi/2\\), generating a sharp, high-harmonic logarithmic spike. By contrast, the Newtonian Rømer delay \\(\\Delta t_R = x_p \\sin\\phi\\) is a pure fundamental sinusoid: at moderate inclinations, most of \\(-2r_S\\ln(1 - s\\sin\\phi) \\approx 2r_S s\\sin\\phi\\) is absorbed into a tiny shift of \\(x_p\\), whereas in an edge-on system the sharp superior-conjunction cusp breaks that degeneracy cleanly.</p>

<p><strong>(c) Binary Mass Function &amp; Pulsar Mass \\(m_p\\) (3.0 points):</strong><br>
Converting \\(P_b = 8.69 \\times 86{,}400 = 7.5082 \\times 10^5\\ \\mathrm{s}\\) and \\(a_p \\sin i = c x_p = 3.3847 \\times 10^9\\ \\mathrm{m}\\):</p>
<p>$$ f = \\frac{4\\pi^2 (c x_p)^3}{G P_b^2} = \\frac{4\\pi^2 (3.3847 \\times 10^9)^3}{(6.67430 \\times 10^{-11})(7.5082 \\times 10^5)^2} = 4.069 \\times 10^{28}\\ \\mathrm{kg} = \\mathbf{0.02046\\,M_\\odot} $$</p>
<p>Solving \\(f = (m_c s)^3 / (m_p + m_c)^2\\) for the total binary mass \\(M_{\\mathrm{tot}} = m_p + m_c\\):</p>
<p>$$ m_p + m_c = \\sqrt{\\frac{(m_c s)^3}{f}} = \\sqrt{\\frac{(0.5000 \\times 0.99989)^3}{0.02046}} = \\mathbf{2.472\\,M_\\odot} $$</p>
<p>$$ m_p = 2.472 - 0.500 = \\mathbf{1.97\\,M_\\odot} \\quad (1.972\\,M_\\odot) $$</p>

<p><strong>(d) Orbital Separation &amp; Superior-Conjunction Impact Parameter (2.5 points):</strong><br>
The pulsar's barycentric orbital radius is \\(a_p = c x_p / s = 3.3850 \\times 10^9\\ \\mathrm{m} = 4.866\\,R_\\odot\\). Since \\(a_p = \\frac{m_c}{m_p + m_c} a\\):</p>
<p>$$ a = a_p\\,\\frac{m_p + m_c}{m_c} = (3.3850 \\times 10^9\\ \\mathrm{m})\\frac{2.4716}{0.5000} = 1.673 \\times 10^{10}\\ \\mathrm{m} = \\mathbf{24.05\\,R_\\odot} $$</p>
<p>At superior conjunction, the line of sight passes the white dwarf at minimum transverse distance (using \\(\\cos i = \\sqrt{1 - s^2} = 0.01483\\)):</p>
<p>$$ b_{\\min} = a\\cos i = (1.6732 \\times 10^{10}\\ \\mathrm{m})(0.014832) = 2.482 \\times 10^8\\ \\mathrm{m} = \\mathbf{2.48 \\times 10^5\\ \\mathrm{km}} $$</p>
<p>Since \\(b_{\\min} \\approx 25\\,R_{\\mathrm{WD}} \\gg R_{\\mathrm{WD}} = 1.0 \\times 10^4\\ \\mathrm{km}\\), the radio beam passes comfortably outside the white dwarf with <strong>no geometric eclipse</strong> (yet still deep enough in its potential well to produce the \\(48.3\\ \\mu\\mathrm{s}\\) Shapiro spike).</p>`
    },

    // Day 68 — 25.12.2026 (2026-W52)
    "2026-12-25": {
        type: "potd",
        date: "2026-12-25",
        startDate: "2026-12-25",
        endDate: "2026-12-25",
        isoWeek: "2026-W52",
        monthKey: "2026-12",
        uniqueId: "potd_2026_12_25",
        dayNumber: 68,
        scheduledDate: "25.12.2026",
        points: 10.0,
        title: "Tidal Locking Equilibrium and Darwin's Stability Limit for a Hot Jupiter",
        author: "Matei",
        module: "T9 · Planetary Systems & Tidal Dynamics",
        difficultyClass: "hard",
        difficultyText: "7.0 / 10.0",
        description: `<p>A Hot Jupiter of mass \\(m_p = 3.00\\,M_J\\) orbits a Sun-like host star (mass \\(M_\\star = 1.00\\,M_\\odot\\), radius \\(R_\\star = 1.00\\,R_\\odot\\), dimensionless gyration factor \\(k_\\star^2 = 0.070\\), so stellar moment of inertia \\(I_\\star = k_\\star^2 M_\\star R_\\star^2\\)) on a circular, coplanar orbit of semimajor axis \\(a\\) and orbital mean motion \\(n = \\sqrt{G M_\\star / a^3}\\). Assume \\(m_p \\ll M_\\star\\), neglect the planet's spin angular momentum (\\(I_p \\ll I_\\star\\)) and stellar magnetic braking, so the total angular momentum</p>
<p>$$ L_{\\mathrm{tot}} = L_{\\mathrm{orb}} + L_{\\mathrm{spin}} = m_p \\sqrt{G M_\\star a} + I_\\star \\Omega_\\star $$</p>
<p>is strictly conserved as tidal dissipation exchanges angular momentum between stellar rotation (\\(\\Omega_\\star\\)) and planetary orbital motion while reducing the total mechanical energy \\(E = -\\frac{G M_\\star m_p}{2a} + \\frac{1}{2} I_\\star \\Omega_\\star^2\\).</p>
<ol type="a" style="padding-left: 20px; line-height: 1.8;">
    <li>Holding \\(L_{\\mathrm{tot}}\\) fixed, eliminate \\(\\Omega_\\star\\) from \\(E\\) and evaluate \\(\\left(\\frac{\\partial E}{\\partial a}\\right)_{L_{\\mathrm{tot}}}\\) to prove that stationary points of the mechanical energy correspond strictly to <strong>synchronous tidal equilibrium</strong> (\\(\\Omega_\\star = n\\)). <em>(2.5 points)</em></li>
    <li>Evaluate the second derivative \\(\\left(\\frac{\\partial^2 E}{\\partial a^2}\\right)_{L_{\\mathrm{tot}}}\\) at a synchronous equilibrium (\\(\\Omega_\\star = n\\)) to derive <strong>Darwin's stability criterion</strong>: a synchronous state is a stable energy minimum if and only if
    $$ L_{\\mathrm{orb}} > 3\\,L_{\\mathrm{spin}} \\iff a > a_{\\mathrm{crit}} = \\sqrt{\\frac{3 I_\\star}{m_p}}. $$
    Prove also that a synchronous equilibrium exists at all only if \\(L_{\\mathrm{tot}} \\ge L_{\\mathrm{crit}} = \\frac{4}{3} m_p \\sqrt{G M_\\star a_{\\mathrm{crit}}}\\). <em>(3.0 points)</em></li>
    <li>Compute \\(I_\\star\\) (in \\(\\mathrm{kg\\,m^2}\\)), the critical separation \\(a_{\\mathrm{crit}}\\) (in \\(R_\\odot\\) and \\(\\mathrm{AU}\\)), the critical orbital period \\(P_{\\mathrm{crit}}\\) (in days), and the critical total angular momentum \\(L_{\\mathrm{crit}}\\) (in \\(\\mathrm{kg\\,m^2\\,s^{-1}}\\)) for this star–planet system. <em>(2.5 points)</em></li>
    <li>Today the planet is observed on a circular orbit of period \\(P = 1.50\\ \\text{days}\\) while the host star rotates prograde with period \\(P_\\star = 20.0\\ \\text{days}\\). Calculate \\(L_{\\mathrm{orb}}\\), \\(L_{\\mathrm{spin}}\\), and \\(L_{\\mathrm{tot}}\\), compare \\(L_{\\mathrm{tot}}\\) with \\(L_{\\mathrm{crit}}\\), and determine the ultimate tidal fate of the Hot Jupiter. <em>(2.0 points)</em></li>
</ol>
<p><strong>Constants:</strong> \\(G = 6.67430 \\times 10^{-11}\\ \\mathrm{m^3\\,kg^{-1}\\,s^{-2}}\\), \\(M_\\odot = 1.98847 \\times 10^{30}\\ \\mathrm{kg}\\), \\(R_\\odot = 6.957 \\times 10^8\\ \\mathrm{m}\\), \\(M_J = 1.89813 \\times 10^{27}\\ \\mathrm{kg}\\), \\(1\\ \\mathrm{AU} = 1.49598 \\times 10^{11}\\ \\mathrm{m}\\).</p>`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 16px;">Concept: Constrained energy minimization at constant total angular momentum, Darwin tidal stability criterion (\\(L_{\\mathrm{orb}} > 3L_{\\mathrm{spin}}\\)), and inevitable tidal inspiral of ultra-short-period Hot Jupiters.</p>

<img src="assets/img/figures/potd/potd_2026_12_25_sol.svg" alt="POTD Day 68 Solution — Synchronous Angular Momentum &amp; Darwin Stability Limit" class="user-diagram" onclick="window.openImageModal(this)">

<p><strong>(a) Stationary Energy Condition at Constant \\(L_{\\mathrm{tot}}\\) (2.5 points):</strong><br>
Solving angular-momentum conservation for the stellar spin frequency gives \\(\\Omega_\\star(a) = (L_{\\mathrm{tot}} - m_p\\sqrt{G M_\\star a}) / I_\\star\\), whose derivative with respect to \\(a\\) at fixed \\(L_{\\mathrm{tot}}\\) is:</p>
<p>$$ \\frac{d\\Omega_\\star}{da} = -\\frac{m_p \\sqrt{G M_\\star}}{2 I_\\star \\sqrt{a}} $$</p>
<p>Differentiating \\(E(a) = -\\frac{G M_\\star m_p}{2a} + \\frac{1}{2}I_\\star \\Omega_\\star(a)^2\\) with respect to \\(a\\):</p>
<p>$$ \\left(\\frac{\\partial E}{\\partial a}\\right)_{L_{\\mathrm{tot}}} = \\frac{G M_\\star m_p}{2 a^2} + I_\\star \\Omega_\\star \\frac{d\\Omega_\\star}{da} = \\frac{m_p \\sqrt{G M_\\star}}{2\\sqrt{a}}\\left(\\sqrt{\\frac{G M_\\star}{a^3}} - \\Omega_\\star\\right) = \\mathbf{\\frac{m_p \\sqrt{G M_\\star}}{2\\sqrt{a}}\\,\\left(n - \\Omega_\\star\\right)} $$</p>
<p>Because the prefactor is strictly positive for all \\(a > 0\\), \\((\\partial E / \\partial a)_{L_{\\mathrm{tot}}} = 0\\) if and only if \\(\\mathbf{\\Omega_\\star = n}\\) (double-synchronous tidal locking, where the tidal bulge no longer lags or leads the planet).</p>

<p><strong>(b) Second Derivative, Darwin's Criterion &amp; Critical Angular Momentum (3.0 points):</strong><br>
Differentiating \\((\\partial E/\\partial a)_{L_{\\mathrm{tot}}}\\) once more and evaluating at a synchronous equilibrium (where \\(n - \\Omega_\\star = 0\\), so the derivative of the prefactor vanishes):</p>
<p>$$ \\left.\\frac{\\partial^2 E}{\\partial a^2}\\right|_{\\Omega_\\star = n} = \\frac{m_p \\sqrt{G M_\\star}}{2\\sqrt{a}}\\left(\\frac{dn}{da} - \\frac{d\\Omega_\\star}{da}\\right) $$</p>
<p>Using \\(\\frac{dn}{da} = -\\frac{3}{2}\\frac{\\sqrt{G M_\\star}}{a^{5/2}}\\) and \\(\\frac{d\\Omega_\\star}{da} = -\\frac{m_p\\sqrt{G M_\\star}}{2 I_\\star \\sqrt{a}}\\):</p>
<p>$$ \\left.\\frac{\\partial^2 E}{\\partial a^2}\\right|_{\\Omega_\\star = n} = \\frac{G M_\\star m_p^2}{4 I_\\star a}\\left(1 - \\frac{3 I_\\star}{m_p a^2}\\right) $$</p>
<p>A local energy minimum (stable tidal equilibrium) requires \\(\\partial^2 E / \\partial a^2 > 0\\), which holds if and only if:</p>
<p>$$ m_p a^2 > 3 I_\\star \\iff \\mathbf{a > a_{\\mathrm{crit}} = \\sqrt{\\frac{3 I_\\star}{m_p}}} $$</p>
<p>At synchronicity (\\(\\Omega_\\star = n\\)), \\(L_{\\mathrm{orb}} / L_{\\mathrm{spin}} = (m_p a^2 n)/(I_\\star n) = m_p a^2 / I_\\star\\), so \\(a > a_{\\mathrm{crit}}\\) is identically equivalent to Darwin's criterion \\(\\mathbf{L_{\\mathrm{orb}} > 3\\,L_{\\mathrm{spin}}}\\). Along the locus of synchronous states (\\(\\Omega_\\star = n(a)\\)), the total angular momentum is \\(L_{\\mathrm{sync}}(a) = m_p\\sqrt{G M_\\star a} + I_\\star\\sqrt{G M_\\star}\\,a^{-3/2}\\). Minimizing \\(L_{\\mathrm{sync}}(a)\\):</p>
<p>$$ \\frac{dL_{\\mathrm{sync}}}{da} = \\frac{\\sqrt{G M_\\star}}{2\\sqrt{a}}\\left(m_p - \\frac{3 I_\\star}{a^2}\\right) = 0 \\iff a = a_{\\mathrm{crit}} $$</p>
<p>Since \\(L_{\\mathrm{sync}}(a) \\to +\\infty\\) as \\(a \\to 0^+\\) and \\(a \\to \\infty\\), \\(a_{\\mathrm{crit}}\\) is the unique global minimum of \\(L_{\\mathrm{sync}}(a)\\), where \\(L_{\\mathrm{spin}} = \\frac{1}{3}L_{\\mathrm{orb}}\\) and:</p>
<p>$$ \\mathbf{L_{\\mathrm{crit}} = L_{\\mathrm{sync}}(a_{\\mathrm{crit}}) = \\frac{4}{3}\\,m_p\\sqrt{G M_\\star a_{\\mathrm{crit}}}} $$</p>
<p>Thus no synchronous solution exists whenever \\(L_{\\mathrm{tot}} < L_{\\mathrm{crit}}\\) (whereas \\(L_{\\mathrm{tot}} > L_{\\mathrm{crit}}\\) admits two equilibria: an inner unstable maximum at \\(a < a_{\\mathrm{crit}}\\) and an outer stable minimum at \\(a > a_{\\mathrm{crit}}\\)).</p>

<p><strong>(c) Numerical Critical Parameters (2.5 points):</strong><br>
With \\(m_p = 3.00(1.89813 \\times 10^{27}) = 5.6944 \\times 10^{27}\\ \\mathrm{kg}\\):</p>
<p>$$ I_\\star = k_\\star^2 M_\\star R_\\star^2 = 0.070(1.98847 \\times 10^{30})(6.957 \\times 10^8)^2 = \\mathbf{6.74 \\times 10^{46}\\ \\mathrm{kg\\,m^2}} $$</p>
<p>$$ a_{\\mathrm{crit}} = \\sqrt{\\frac{3(6.7369 \\times 10^{46})}{5.6944 \\times 10^{27}}} = 5.958 \\times 10^9\\ \\mathrm{m} = \\mathbf{8.56\\,R_\\odot} = \\mathbf{0.0398\\ \\mathrm{AU}} $$</p>
<p>$$ P_{\\mathrm{crit}} = 2\\pi\\sqrt{\\frac{a_{\\mathrm{crit}}^3}{G M_\\star}} = 2.508 \\times 10^5\\ \\mathrm{s} = \\mathbf{2.90\\ \\text{days}} $$</p>
<p>$$ L_{\\mathrm{crit}} = \\frac{4}{3}(5.6944 \\times 10^{27})\\sqrt{(6.67430 \\times 10^{-11})(1.98847 \\times 10^{30})(5.9575 \\times 10^9)} = \\mathbf{6.75 \\times 10^{42}\\ \\mathrm{kg\\,m^2\\,s^{-1}}} $$</p>

<p><strong>(d) Angular-Momentum Budget &amp; Ultimate Fate (2.0 points):</strong><br>
At \\(P = 1.50\\ \\text{days} = 1.2960 \\times 10^5\\ \\mathrm{s}\\), Kepler's third law gives \\(a = \\left(G M_\\star P^2 / (4\\pi^2)\\right)^{1/3} = 3.836 \\times 10^9\\ \\mathrm{m} = 5.51\\,R_\\odot\\). With \\(\\Omega_\\star = 2\\pi / (20.0 \\times 86{,}400) = 3.636 \\times 10^{-6}\\ \\mathrm{rad\\,s^{-1}}\\):</p>
<p>$$ L_{\\mathrm{orb}} = m_p \\sqrt{G M_\\star a} = \\mathbf{4.06 \\times 10^{42}\\ \\mathrm{kg\\,m^2\\,s^{-1}}}, \\qquad L_{\\mathrm{spin}} = I_\\star \\Omega_\\star = \\mathbf{2.45 \\times 10^{41}\\ \\mathrm{kg\\,m^2\\,s^{-1}}} $$</p>
<p>$$ L_{\\mathrm{tot}} = L_{\\mathrm{orb}} + L_{\\mathrm{spin}} = \\mathbf{4.31 \\times 10^{42}\\ \\mathrm{kg\\,m^2\\,s^{-1}}} = 0.638\\,L_{\\mathrm{crit}} < L_{\\mathrm{crit}} $$</p>
<p>Because \\(L_{\\mathrm{tot}} < L_{\\mathrm{crit}}\\), there is <strong>no synchronous equilibrium state</strong> anywhere: since \\(n > \\Omega_\\star\\) permanently, \\((\\partial E/\\partial a)_{L_{\\mathrm{tot}}} > 0\\) at every separation, so tidal energy dissipation (\\(dE/dt < 0\\)) drives monotonic orbital decay (\\(da/dt < 0\\)). The Hot Jupiter is doomed to <strong>spiral inward until tidal disruption at its Roche limit or engulfment by the host star</strong>.</p>`
    },

    // Day 69 — 26.12.2026 (2026-W52)
    "2026-12-26": {
        type: "potd",
        date: "2026-12-26",
        startDate: "2026-12-26",
        endDate: "2026-12-26",
        isoWeek: "2026-W52",
        monthKey: "2026-12",
        uniqueId: "potd_2026_12_26",
        dayNumber: 69,
        scheduledDate: "26.12.2026",
        points: 10.0,
        title: "Atmospheric Extinction and Zero-Point Calibration via Bouguer Photometry",
        author: "Matei",
        module: "D1 · Data Analysis: Methods & Plotting",
        difficultyClass: "medium",
        difficultyText: "5.5 / 10.0",
        description: `<p>On a photometric night, an observatory monitors a Landolt standard star of known catalog magnitude \\(V_{\\mathrm{std}} = 8.42 \\pm 0.02\\ \\mathrm{mag}\\) across five zenith distances \\(z_i\\) to calibrate atmospheric extinction via Bouguer's linear law, \\(m_{\\mathrm{inst}}(X) = a + k_V X\\), where \\(X \\simeq \\sec z\\) is the plane-parallel airmass. Each instrumental \\(V\\)-band measurement carries an equal independent photometric uncertainty \\(\\sigma_m = 0.015\\ \\mathrm{mag}\\):</p>
<table style="width:100%; border-collapse:collapse; margin: 14px 0 16px; font-family:var(--font-mono); font-size:0.84rem;">
    <thead>
        <tr style="border-bottom:1px solid var(--border-light); color:var(--accent-blue); text-align:left;">
            <th style="padding:7px 8px;">Observation \\(i\\)</th>
            <th style="padding:7px 8px;">Zenith Distance \\(z_i\\) (deg)</th>
            <th style="padding:7px 8px;">Instrumental \\(m_{\\mathrm{inst},i}\\) (mag)</th>
        </tr>
    </thead>
    <tbody>
        <tr style="border-bottom:1px solid var(--border-subtle);"><td style="padding:7px 8px;">1</td><td style="padding:7px 8px;">\\(15.0^\\circ\\)</td><td style="padding:7px 8px;">\\(10.878 \\pm 0.015\\)</td></tr>
        <tr style="border-bottom:1px solid var(--border-subtle);"><td style="padding:7px 8px;">2</td><td style="padding:7px 8px;">\\(35.0^\\circ\\)</td><td style="padding:7px 8px;">\\(10.899 \\pm 0.015\\)</td></tr>
        <tr style="border-bottom:1px solid var(--border-subtle);"><td style="padding:7px 8px;">3</td><td style="padding:7px 8px;">\\(48.0^\\circ\\)</td><td style="padding:7px 8px;">\\(10.991 \\pm 0.015\\)</td></tr>
        <tr style="border-bottom:1px solid var(--border-subtle);"><td style="padding:7px 8px;">4</td><td style="padding:7px 8px;">\\(58.0^\\circ\\)</td><td style="padding:7px 8px;">\\(11.060 \\pm 0.015\\)</td></tr>
        <tr><td style="padding:7px 8px;">5</td><td style="padding:7px 8px;">\\(66.0^\\circ\\)</td><td style="padding:7px 8px;">\\(11.216 \\pm 0.015\\)</td></tr>
    </tbody>
</table>
<ol type="a" style="padding-left: 20px; line-height: 1.8;">
    <li>Compute the plane-parallel airmass \\(X_i = \\sec z_i\\) for all five observations (to four decimal places). At the largest zenith distance (\\(z_5 = 66.0^\\circ\\)), compare \\(X_5\\) against the Hardie spherical-atmosphere formula \\(X_{\\mathrm{H}} = \\sec z - 0.0018167(\\sec z - 1) - 0.002875(\\sec z - 1)^2 - 0.0008083(\\sec z - 1)^3\\) and check whether Earth's atmospheric curvature induces a magnitude bias significant compared to \\(\\sigma_m\\). <em>(1.5 points)</em></li>
    <li>Perform an ordinary least-squares linear regression \\(m_{\\mathrm{inst}} = a + k_V X\\) to determine the extinction coefficient \\(k_V\\) (in \\(\\mathrm{mag\\,airmass^{-1}}\\)) and the exo-atmospheric instrumental intercept \\(a\\), along with their propagated standard uncertainties \\(\\sigma_{k_V}\\) and \\(\\sigma_a\\). <em>(3.5 points)</em></li>
    <li>Compute the goodness-of-fit statistic \\(\\chi^2 = \\sum_{i=1}^{5} [(m_{\\mathrm{inst},i} - a - k_V X_i)/\\sigma_m]^2\\) and the reduced chi-squared \\(\\chi_\\nu^2 = \\chi^2 / \\nu\\), stating the number of degrees of freedom \\(\\nu\\) and assessing whether the night was photometrically stable. <em>(2.0 points)</em></li>
    <li>Determine the photometric zero point \\(Z_V = V_{\\mathrm{std}} - a\\) (with uncertainty \\(\\sigma_{Z_V}\\)). On the same night, a main-belt asteroid observed at altitude \\(h = 30.0^\\circ\\) yields instrumental magnitude \\(m_{\\mathrm{ast}} = 14.18 \\pm 0.03\\). Calculate the calibrated true exo-atmospheric magnitude \\(V_{\\mathrm{ast}}\\) and its exact propagated uncertainty (properly accounting for the correlation between \\(a\\) and \\(k_V\\)). <em>(3.0 points)</em></li>
</ol>`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 16px;">Concept: Bouguer–Langley atmospheric extinction regression, Hardie airmass curvature check, \\(\\chi_\\nu^2\\) goodness-of-fit testing, and correlated slope–intercept error propagation.</p>

<img src="assets/img/figures/potd/potd_2026_12_26_sol.svg" alt="POTD Day 69 Solution — Bouguer–Langley Atmospheric Extinction Regression" class="user-diagram" onclick="window.openImageModal(this)">

<p><strong>(a) Plane-Parallel Airmass &amp; Curvature Bias Check (1.5 points):</strong><br>
Computing \\(X_i = 1 / \\cos z_i\\) for each zenith distance:</p>
<ul style="padding-left: 20px; line-height: 1.8;">
    <li>\\(X_1 = \\sec 15.0^\\circ = \\mathbf{1.0353}\\), \\(X_2 = \\sec 35.0^\\circ = \\mathbf{1.2208}\\), \\(X_3 = \\sec 48.0^\\circ = \\mathbf{1.4945}\\), \\(X_4 = \\sec 58.0^\\circ = \\mathbf{1.8871}\\), \\(X_5 = \\sec 66.0^\\circ = \\mathbf{2.4586}\\).</li>
    <li>At \\(z_5 = 66.0^\\circ\\) (\\(X_5 - 1 = 1.4586\\)), Hardie's formula gives:
    $$ X_{\\mathrm{H}} = 2.4586 - 0.00265 - 0.00612 - 0.00251 = \\mathbf{2.4473} \\implies \\Delta X = 0.0113 $$
    With \\(k_V \\approx 0.24\\ \\mathrm{mag\\,airmass^{-1}}\\), the resulting magnitude shift is \\(k_V \\Delta X \\approx 0.0027\\ \\mathrm{mag} \\ll \\sigma_m = 0.015\\ \\mathrm{mag}\\) (less than \\(0.2\\sigma\\)), so the plane-parallel approximation is fully adequate.</li>
</ul>

<p><strong>(b) Ordinary Least-Squares Extinction Fit (3.5 points):</strong><br>
With \\(N = 5\\) equal-weight observations, the sample means and centered sums are:</p>
<p>$$ \\bar{X} = \\frac{1}{5}\\sum_{i=1}^5 X_i = 1.61924, \\qquad \\bar{m} = \\frac{1}{5}\\sum_{i=1}^5 m_{\\mathrm{inst},i} = 11.00880 $$</p>
<p>$$ S_{xx} = \\sum_{i=1}^5 (X_i - \\bar{X})^2 = 1.29161, \\qquad S_{xm} = \\sum_{i=1}^5 (X_i - \\bar{X})(m_{\\mathrm{inst},i} - \\bar{m}) = 0.30998 $$</p>
<p>The least-squares slope (extinction coefficient) and zero-airmass intercept are:</p>
<p>$$ k_V = \\frac{S_{xm}}{S_{xx}} = \\frac{0.30998}{1.29161} = \\mathbf{0.2400\\ \\mathrm{mag\\,airmass^{-1}}} $$</p>
<p>$$ a = \\bar{m} - k_V \\bar{X} = 11.00880 - (0.24000)(1.61924) = \\mathbf{10.6202\\ \\mathrm{mag}} $$</p>
<p>Propagating the constant measurement uncertainty \\(\\sigma_m = 0.015\\ \\mathrm{mag}\\):</p>
<p>$$ \\sigma_{k_V} = \\frac{\\sigma_m}{\\sqrt{S_{xx}}} = \\frac{0.015}{\\sqrt{1.29161}} = \\mathbf{0.0132\\ \\mathrm{mag\\,airmass^{-1}}} $$</p>
<p>$$ \\sigma_a = \\sigma_m\\sqrt{\\frac{1}{N} + \\frac{\\bar{X}^2}{S_{xx}}} = 0.015\\sqrt{0.2000 + \\frac{1.61924^2}{1.29161}} = \\mathbf{0.0224\\ \\mathrm{mag}} $$</p>
<p>Hence \\(\\mathbf{k_V = 0.240 \\pm 0.013\\ \\mathrm{mag\\,airmass^{-1}}}\\) and \\(\\mathbf{a = 10.620 \\pm 0.022\\ \\mathrm{mag}}\\).</p>

<p><strong>(c) Chi-Squared Goodness of Fit (2.0 points):</strong><br>
Computing the residuals \\(r_i = m_{\\mathrm{inst},i} - (10.6202 + 0.2400 X_i)\\) yields \\(r_1 = +0.0093\\), \\(r_2 = -0.0142\\), \\(r_3 = +0.0121\\), \\(r_4 = -0.0131\\), \\(r_5 = +0.0058\\ \\mathrm{mag}\\), so \\(\\sum r_i^2 = 6.399 \\times 10^{-4}\\ \\mathrm{mag}^2\\):</p>
<p>$$ \\chi^2 = \\frac{\\sum_{i=1}^5 r_i^2}{\\sigma_m^2} = \\frac{6.399 \\times 10^{-4}}{(0.015)^2} = \\mathbf{2.84} $$</p>
<p>With \\(N = 5\\) points and \\(2\\) fitted parameters (\\(a, k_V\\)), there are \\(\\nu = 5 - 2 = \\mathbf{3}\\) degrees of freedom:</p>
<p>$$ \\chi_\\nu^2 = \\frac{\\chi^2}{\\nu} = \\frac{2.844}{3} = \\mathbf{0.95} \\approx 1 $$</p>
<p>Because \\(\\chi_\\nu^2 \\simeq 1\\) with alternating small residuals, the linear Bouguer law is statistically consistent with the measurements and confirms a <strong>stable, photometric night</strong>.</p>

<p><strong>(d) Zero Point &amp; Correlated Asteroid Calibration (3.0 points):</strong><br>
The instrumental zero point is:</p>
<p>$$ Z_V = V_{\\mathrm{std}} - a = 8.42 - 10.6202 = \\mathbf{-2.200\\ \\mathrm{mag}}, \\qquad \\sigma_{Z_V} = \\sqrt{\\sigma_{V_{\\mathrm{std}}}^2 + \\sigma_a^2} = \\sqrt{0.02^2 + 0.0224^2} = \\mathbf{0.030\\ \\mathrm{mag}} $$</p>
<p>At altitude \\(h = 30.0^\\circ\\) (zenith distance \\(z_{\\mathrm{ast}} = 60.0^\\circ\\)), the asteroid's airmass is \\(X_{\\mathrm{ast}} = \\sec 60.0^\\circ = 2.000\\). Its calibrated magnitude is:</p>
<p>$$ V_{\\mathrm{ast}} = m_{\\mathrm{ast}} - k_V X_{\\mathrm{ast}} + Z_V = m_{\\mathrm{ast}} + V_{\\mathrm{std}} - (a + k_V X_{\\mathrm{ast}}) $$</p>
<p>$$ V_{\\mathrm{ast}} = 14.18 + 8.42 - [10.6202 + (0.2400)(2.000)] = 22.60 - 11.1002 = \\mathbf{11.500\\ \\mathrm{mag}} $$</p>
<p>Crucially, \\(a\\) and \\(k_V\\) are strongly anti-correlated (\\(\\mathrm{Cov}(a, k_V) = -\\bar{X}\\sigma_{k_V}^2\\)). Writing the fitted line around the mean airmass as \\(\\hat{m}(X_{\\mathrm{ast}}) = \\bar{m} + k_V(X_{\\mathrm{ast}} - \\bar{X})\\) decouples the independent terms \\(\\bar{m}\\) and \\(k_V\\), giving the exact regression variance at \\(X_{\\mathrm{ast}} = 2.000\\):</p>
<p>$$ \\sigma_{\\mathrm{fit}}(X_{\\mathrm{ast}}) = \\sigma_m\\sqrt{\\frac{1}{N} + \\frac{(X_{\\mathrm{ast}} - \\bar{X})^2}{S_{xx}}} = 0.015\\sqrt{0.2000 + \\frac{(2.000 - 1.61924)^2}{1.29161}} = 0.00838\\ \\mathrm{mag} $$</p>
<p>Combining the three independent sources of uncertainty (\\(m_{\\mathrm{ast}}\\), \\(V_{\\mathrm{std}}\\), and the calibration curve at \\(X_{\\mathrm{ast}}\\)):</p>
<p>$$ \\sigma_{V_{\\mathrm{ast}}} = \\sqrt{\\sigma_{m_{\\mathrm{ast}}}^2 + \\sigma_{V_{\\mathrm{std}}}^2 + \\sigma_{\\mathrm{fit}}^2(2.000)} = \\sqrt{0.03^2 + 0.02^2 + 0.00838^2} = \\mathbf{0.037\\ \\mathrm{mag}} $$</p>
<p>Thus \\(\\mathbf{V_{\\mathrm{ast}} = 11.50 \\pm 0.04\\ \\mathrm{mag}}\\) (\\(11.500 \\pm 0.037\\ \\mathrm{mag}\\); naively ignoring \\(\\mathrm{Cov}(a, k_V)\\) would overestimate the uncertainty as \\(0.050\\ \\mathrm{mag}\\)).</p>`
    },

    // Day 70 — 27.12.2026 (2026-W52)
    "2026-12-27": {
        type: "potd",
        date: "2026-12-27",
        startDate: "2026-12-27",
        endDate: "2026-12-27",
        isoWeek: "2026-W52",
        monthKey: "2026-12",
        uniqueId: "potd_2026_12_27",
        dayNumber: 70,
        scheduledDate: "27.12.2026",
        points: 10.0,
        title: "Spherical Top-Hat Collapse, Virial Overdensity, and Galaxy Cluster Formation",
        author: "Matei",
        module: "T12 · Cosmology & Structure of the Universe",
        difficultyClass: "hard",
        difficultyText: "7.6 / 10.0",
        description: `<p>Consider a uniform, spherical overdense &ldquo;top-hat&rdquo; perturbation of total mass \\(M = 1.00 \\times 10^{15}\\,M_\\odot\\) embedded in a spatially flat, matter-dominated Einstein–de Sitter universe (\\(\\Omega_m = 1,\\ \\Omega_\\Lambda = 0\\)) with Hubble constant \\(H_0 = 70.0\\ \\mathrm{km\\,s^{-1}\\,Mpc^{-1}}\\), whose background matter density evolves as \\(\\bar{\\rho}(t) = (6\\pi G t^2)^{-1}\\) and cosmic age obeys \\(t(z) = \\frac{2}{3 H_0}(1 + z)^{-3/2}\\). By Birkhoff's theorem, the physical radius \\(R(t)\\) of the bound sphere satisfies \\(\\ddot{R} = -GM / R^2\\), admitting the parametric cycloid solution:</p>
<p>$$ R(\\theta) = A(1 - \\cos\\theta), \\qquad t(\\theta) = B(\\theta - \\sin\\theta), \\qquad A^3 = G M B^2, $$</p>
<p>where \\(\\theta \\in [0, 2\\pi]\\) is the development angle (\\(\\theta = \\pi\\) at maximum expansion / turnaround, and \\(\\theta = 2\\pi\\) at formal collapse to a point).</p>
<ol type="a" style="padding-left: 20px; line-height: 1.8;">
    <li>Verify by parametric differentiation that \\(R(\\theta)\\) and \\(t(\\theta)\\) satisfy \\(\\ddot{R} = -GM/R^2\\) whenever \\(A^3 = G M B^2\\). State the turnaround radius \\(R_{\\mathrm{ta}}\\), turnaround time \\(t_{\\mathrm{ta}}\\), and exact ratio \\(t_{\\mathrm{coll}} / t_{\\mathrm{ta}}\\). <em>(2.0 points)</em></li>
    <li>Expanding \\(R(\\theta)\\) and \\(t(\\theta)\\) to the first two non-vanishing powers of \\(\\theta\\) for \\(\\theta \\ll 1\\), derive the early-time linear density contrast \\(\\delta_{\\mathrm{lin}}(t) \\equiv [\\rho(t) - \\bar{\\rho}(t)] / \\bar{\\rho}(t) = \\frac{3}{20}(6 t / B)^{2/3}\\). Evaluate the linear-theory extrapolated overdensity at turnaround, \\(\\delta_{\\mathrm{lin}}(\\pi)\\), and the canonical collapse threshold \\(\\delta_c \\equiv \\delta_{\\mathrm{lin}}(2\\pi)\\). <em>(3.0 points)</em></li>
    <li>Determine the exact nonlinear density ratio \\(\\rho(t_{\\mathrm{ta}}) / \\bar{\\rho}(t_{\\mathrm{ta}})\\) at turnaround. In reality, violent relaxation halts collapse into a virialized halo at \\(t_{\\mathrm{vir}} = t_{\\mathrm{coll}} = 2 t_{\\mathrm{ta}}\\): using conservation of total energy and the virial theorem (\\(E = K + U = \\frac{1}{2} U_{\\mathrm{vir}} = U_{\\mathrm{ta}}\\)), prove that \\(R_{\\mathrm{vir}} = \\frac{1}{2} R_{\\mathrm{ta}}\\) and derive the exact virial overdensity \\(\\Delta_{\\mathrm{vir}} \\equiv \\rho_{\\mathrm{vir}} / \\bar{\\rho}(t_{\\mathrm{vir}}) = 18\\pi^2\\). <em>(2.5 points)</em></li>
    <li>Suppose this \\(1.00 \\times 10^{15}\\,M_\\odot\\) galaxy cluster completes virialization at redshift \\(z_{\\mathrm{vir}} = 0.25\\). Calculate its turnaround redshift \\(z_{\\mathrm{ta}}\\), its physical virial radius \\(R_{\\mathrm{vir}}\\) (in \\(\\mathrm{Mpc}\\)), and its isotropic one-dimensional line-of-sight velocity dispersion \\(\\sigma_v = \\sqrt{GM / (5 R_{\\mathrm{vir}})}\\) (in \\(\\mathrm{km\\,s^{-1}}\\), modeling the halo as a uniform virialized sphere). <em>(2.5 points)</em></li>
</ol>
<p><strong>Constants:</strong> \\(G = 6.67430 \\times 10^{-11}\\ \\mathrm{m^3\\,kg^{-1}\\,s^{-2}}\\), \\(M_\\odot = 1.98847 \\times 10^{30}\\ \\mathrm{kg}\\), \\(1\\ \\mathrm{Mpc} = 3.08568 \\times 10^{22}\\ \\mathrm{m}\\).</p>`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 16px;">Concept: Parametric spherical top-hat collapse in an Einstein–de Sitter universe, linear collapse threshold \\(\\delta_c = 1.686\\), exact virial overdensity \\(\\Delta_{\\mathrm{vir}} = 18\\pi^2\\), and galaxy-cluster scaling relations.</p>

<img src="assets/img/figures/potd/potd_2026_12_27_sol.svg" alt="POTD Day 70 Solution — Parametric Spherical Top-Hat Collapse &amp; Virialization" class="user-diagram" onclick="window.openImageModal(this)">

<p><strong>(a) Equation-of-Motion Verification &amp; Turnaround / Collapse Epochs (2.0 points):</strong><br>
Differentiating \\(R(\\theta) = A(1 - \\cos\\theta)\\) and \\(t(\\theta) = B(\\theta - \\sin\\theta)\\) gives \\(dR/d\\theta = A\\sin\\theta\\) and \\(dt/d\\theta = B(1 - \\cos\\theta)\\), so:</p>
<p>$$ \\dot{R} = \\frac{dR/d\\theta}{dt/d\\theta} = \\frac{A\\sin\\theta}{B(1 - \\cos\\theta)} $$</p>
<p>Differentiating a second time via the chain rule \\(\\ddot{R} = \\frac{d\\dot{R}/d\\theta}{dt/d\\theta}\\):</p>
<p>$$ \\frac{d\\dot{R}}{d\\theta} = \\frac{A}{B}\\frac{\\cos\\theta(1 - \\cos\\theta) - \\sin^2\\theta}{(1 - \\cos\\theta)^2} = \\frac{A}{B}\\frac{\\cos\\theta - 1}{(1 - \\cos\\theta)^2} = -\\frac{A}{B(1 - \\cos\\theta)} $$</p>
<p>$$ \\ddot{R} = -\\frac{A}{B^2(1 - \\cos\\theta)^2} = -\\frac{A^3}{B^2}\\frac{1}{A^2(1 - \\cos\\theta)^2} = -\\frac{A^3 / B^2}{R^2} = \\mathbf{-\\frac{GM}{R^2}} \\quad (\\text{since } A^3 = G M B^2) $$</p>
<p>Maximum expansion (turnaround, \\(\\dot{R} = 0\\)) occurs at \\(\\theta = \\pi\\), while formal collapse (\\(R = 0\\)) occurs at \\(\\theta = 2\\pi\\):</p>
<p>$$ \\mathbf{R_{\\mathrm{ta}} = 2A}, \\qquad \\mathbf{t_{\\mathrm{ta}} = \\pi B}, \\qquad t_{\\mathrm{coll}} = 2\\pi B \\implies \\mathbf{\\frac{t_{\\mathrm{coll}}}{t_{\\mathrm{ta}}} = 2} $$</p>

<p><strong>(b) Early-Time Linear Growth &amp; Collapse Threshold \\(\\delta_c\\) (3.0 points):</strong><br>
Expanding \\(R(\\theta)\\) and \\(t(\\theta)\\) for \\(\\theta \\ll 1\\):</p>
<p>$$ R(\\theta) = A\\left(\\frac{\\theta^2}{2} - \\frac{\\theta^4}{24} + \\cdots\\right) = \\frac{A\\theta^2}{2}\\left(1 - \\frac{\\theta^2}{12} + \\cdots\\right) $$</p>
<p>$$ t(\\theta) = B\\left(\\frac{\\theta^3}{6} - \\frac{\\theta^5}{120} + \\cdots\\right) = \\frac{B\\theta^3}{6}\\left(1 - \\frac{\\theta^2}{20} + \\cdots\\right) $$</p>
<p>Inverting \\(t(\\theta)\\) perturbatively gives \\(\\theta^3 \\simeq \\frac{6t}{B}\\left(1 + \\frac{\\theta^2}{20}\\right)\\), so \\(\\theta^6 \\simeq \\left(\\frac{6t}{B}\\right)^2\\left(1 + \\frac{\\theta^2}{10}\\right)\\). Cubing \\(R(\\theta)\\) and substituting \\(A^3 = G M B^2\\):</p>
<p>$$ R^3 \\simeq \\frac{A^3 \\theta^6}{8}\\left(1 - \\frac{\\theta^2}{4}\\right) \\simeq \\frac{G M B^2}{8}\\left(\\frac{6t}{B}\\right)^2\\left(1 + \\frac{\\theta^2}{10}\\right)\\left(1 - \\frac{\\theta^2}{4}\\right) = \\frac{9}{2} G M t^2\\left(1 - \\frac{3}{20}\\theta^2\\right) $$</p>
<p>The mean physical density inside the sphere is therefore:</p>
<p>$$ \\rho(t) = \\frac{M}{\\frac{4}{3}\\pi R^3} = \\frac{1}{6\\pi G t^2}\\left(1 - \\frac{3}{20}\\theta^2\\right)^{-1} \\simeq \\bar{\\rho}(t)\\left(1 + \\frac{3}{20}\\theta^2\\right) $$</p>
<p>Inserting the leading-order relation \\(\\theta \\simeq (6t/B)^{1/3}\\) yields the exact linear density contrast:</p>
<p>$$ \\mathbf{\\delta_{\\mathrm{lin}}(t) = \\frac{3}{20}\\left(\\frac{6t}{B}\\right)^{2/3}} \\propto t^{2/3} \\propto a(t) $$</p>
<p>Extrapolating this linear growth law to turnaround (\\(t_{\\mathrm{ta}} = \\pi B\\)) and formal collapse (\\(t_{\\mathrm{coll}} = 2\\pi B\\)):</p>
<p>$$ \\delta_{\\mathrm{lin}}(\\pi) = \\frac{3}{20}(6\\pi)^{2/3} = \\mathbf{1.062}, \\qquad \\delta_c = \\delta_{\\mathrm{lin}}(2\\pi) = \\frac{3}{20}(12\\pi)^{2/3} = \\mathbf{1.686} \\quad (1.6865) $$</p>

<p><strong>(c) Nonlinear Turnaround Ratio &amp; Virial Overdensity \\(\\Delta_{\\mathrm{vir}} = 18\\pi^2\\) (2.5 points):</strong><br>
At turnaround (\\(R_{\\mathrm{ta}} = 2A\\), \\(t_{\\mathrm{ta}} = \\pi B\\)), using \\(A^3 = G M B^2\\):</p>
<p>$$ \\rho(t_{\\mathrm{ta}}) = \\frac{M}{\\frac{4}{3}\\pi (2A)^3} = \\frac{3 M}{32\\pi G M B^2} = \\frac{3}{32\\pi G B^2}, \\qquad \\bar{\\rho}(t_{\\mathrm{ta}}) = \\frac{1}{6\\pi G (\\pi B)^2} = \\frac{1}{6\\pi^3 G B^2} $$</p>
<p>$$ \\frac{\\rho(t_{\\mathrm{ta}})}{\\bar{\\rho}(t_{\\mathrm{ta}})} = \\mathbf{\\frac{9\\pi^2}{16} \\approx 5.552} $$</p>
<p>At turnaround, kinetic energy vanishes (\\(K_{\\mathrm{ta}} = 0\\)), so total energy is \\(E = U_{\\mathrm{ta}} = -\\alpha GM^2 / R_{\\mathrm{ta}}\\) (with \\(\\alpha = 3/5\\) for a uniform sphere). Once virialized, \\(2K_{\\mathrm{vir}} + U_{\\mathrm{vir}} = 0 \\implies E = \\frac{1}{2}U_{\\mathrm{vir}} = -\\frac{\\alpha GM^2}{2 R_{\\mathrm{vir}}}\\). Equating the two conserved energies gives \\(\\mathbf{R_{\\mathrm{vir}} = \\frac{1}{2} R_{\\mathrm{ta}}}\\). Hence the halo density rises by \\(2^3 = 8\\) relative to turnaround while the background density falls by \\((t_{\\mathrm{vir}}/t_{\\mathrm{ta}})^{-2} = 2^{-2} = 1/4\\):</p>
<p>$$ \\Delta_{\\mathrm{vir}} = \\frac{\\rho_{\\mathrm{vir}}}{\\bar{\\rho}(t_{\\mathrm{vir}})} = \\frac{8\\,\\rho(t_{\\mathrm{ta}})}{\\frac{1}{4}\\,\\bar{\\rho}(t_{\\mathrm{ta}})} = 32\\left(\\frac{9\\pi^2}{16}\\right) = \\mathbf{18\\pi^2 \\approx 177.7} $$</p>

<p><strong>(d) Cluster Turnaround Redshift, Virial Radius &amp; Velocity Dispersion (2.5 points):</strong><br>
In an Einstein–de Sitter universe, \\(t(z) \\propto (1 + z)^{-3/2}\\), so \\(t_{\\mathrm{ta}} = \\frac{1}{2} t_{\\mathrm{vir}}\\) immediately gives:</p>
<p>$$ (1 + z_{\\mathrm{ta}})^{-3/2} = \\frac{1}{2}(1 + z_{\\mathrm{vir}})^{-3/2} \\implies 1 + z_{\\mathrm{ta}} = 2^{2/3}(1 + 0.25) = 1.9843 \\implies z_{\\mathrm{ta}} = \\mathbf{0.984} $$</p>
<p>Converting \\(H_0 = 70.0\\ \\mathrm{km\\,s^{-1}\\,Mpc^{-1}} = 2.2685 \\times 10^{-18}\\ \\mathrm{s^{-1}}\\), the Hubble rate at \\(z_{\\mathrm{vir}} = 0.25\\) is \\(H(z_{\\mathrm{vir}}) = H_0(1.25)^{3/2} = 3.1704 \\times 10^{-18}\\ \\mathrm{s^{-1}}\\), giving background density:</p>
<p>$$ \\bar{\\rho}(z_{\\mathrm{vir}}) = \\frac{3 H(z_{\\mathrm{vir}})^2}{8\\pi G} = \\frac{3(3.1704 \\times 10^{-18})^2}{8\\pi(6.67430 \\times 10^{-11})} = 1.798 \\times 10^{-26}\\ \\mathrm{kg\\,m^{-3}} $$</p>
<p>The virialized cluster density is \\(\\rho_{\\mathrm{vir}} = 18\\pi^2 \\bar{\\rho}(z_{\\mathrm{vir}}) = 3.194 \\times 10^{-24}\\ \\mathrm{kg\\,m^{-3}}\\), yielding virial radius:</p>
<p>$$ R_{\\mathrm{vir}} = \\left(\\frac{3 M}{4\\pi \\rho_{\\mathrm{vir}}}\\right)^{1/3} = \\left[\\frac{3(1.00 \\times 10^{15} \\times 1.98847 \\times 10^{30})}{4\\pi(3.1935 \\times 10^{-24})}\\right]^{1/3} = 5.297 \\times 10^{22}\\ \\mathrm{m} = \\mathbf{1.72\\ \\mathrm{Mpc}} $$</p>
<p>Finally, the one-dimensional line-of-sight velocity dispersion of the virialized cluster is:</p>
<p>$$ \\sigma_v = \\sqrt{\\frac{GM}{5 R_{\\mathrm{vir}}}} = \\sqrt{\\frac{(6.67430 \\times 10^{-11})(1.98847 \\times 10^{45})}{5(5.2973 \\times 10^{22})}} = 7.079 \\times 10^5\\ \\mathrm{m\\,s^{-1}} = \\mathbf{708\\ \\mathrm{km\\,s^{-1}}} $$</p>`
    },

    // Day 71 — 28.12.2026 (2026-W53)
    "2026-12-28": {
        type: "potd",
        date: "2026-12-28",
        startDate: "2026-12-28",
        endDate: "2026-12-28",
        isoWeek: "2026-W53",
        monthKey: "2026-12",
        uniqueId: "potd_2026_12_28",
        dayNumber: 71,
        scheduledDate: "28.12.2026",
        points: 10.0,
        title: "Two-Element Radio Interferometer and Earth-Rotation Fringe Transit",
        author: "Matei",
        module: "T3 · Astronomical Instrumentation",
        difficultyClass: "easy",
        difficultyText: "1.6 / 10.0",
        description: `<p>A two-element radio interferometer operating at observing frequency \\(\\nu = 1.420\\ \\mathrm{GHz}\\) consists of two identical circular parabolic dishes of diameter \\(D = 25.0\\ \\mathrm{m}\\) separated along an exact East–West baseline of length \\(B = 2.50\\ \\mathrm{km}\\). The array observes a compact extragalactic radio source transiting across the local meridian on the celestial equator (\\(\\delta = 0^\\circ\\)).</p>
<img src="assets/img/figures/potd/potd_2026_12_28_desc.svg" alt="POTD Day 71 — Two-Element E–W Radio Interferometer Path-Delay Geometry" class="user-diagram" onclick="window.openImageModal(this)">
<ol type="a" style="padding-left: 20px; line-height: 1.8;">
    <li>Calculate the observing wavelength \\(\\lambda\\) (in \\(\\mathrm{cm}\\)) and the diffraction-limited angular resolution (primary beam first-null radius \\(\\theta_{\\mathrm{dish}} = 1.22\\,\\lambda / D\\)) of a single dish in arcminutes. <em>(2.5 points)</em></li>
    <li>Determine the interferometer's fringe spacing (synthesized angular resolution \\(\\theta_{\\mathrm{int}} = \\lambda / B\\)) in arcseconds. What minimum East–West baseline \\(B_{\\min}\\) (in \\(\\mathrm{km}\\)) would be required at \\(\\nu = 1.420\\ \\mathrm{GHz}\\) to resolve a compact radio core of angular size \\(\\theta_s = 1.50''\\)? <em>(3.5 points)</em></li>
    <li>As Earth rotates with sidereal angular velocity \\(\\omega_\\oplus = 7.2921 \\times 10^{-5}\\ \\mathrm{rad\\,s^{-1}}\\), the source drifts across the East–West interference fringes near meridian transit (hour angle \\(H \\approx 0\\)). Calculate the time interval \\(\\Delta t_{\\mathrm{fringe}}\\) (in seconds) between consecutive constructive interference maxima at \\(\\delta = 0^\\circ\\), and determine how \\(\\Delta t_{\\mathrm{fringe}}\\) changes if the target instead lies at declination \\(\\delta = +60.0^\\circ\\). <em>(4.0 points)</em></li>
</ol>
<p><strong>Constants:</strong> \\(c = 2.99792 \\times 10^8\\ \\mathrm{m\\,s^{-1}}\\), \\(1\\ \\mathrm{rad} = 206{,}265'' = 3437.75'\\).</p>`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 16px;">Concept: Single-dish diffraction beam vs. two-element radio interferometric fringe spacing, baseline scaling, and Earth-rotation fringe transit timing.</p>

<img src="assets/img/figures/potd/potd_2026_12_28_sol.svg" alt="POTD Day 71 Solution — Single-Dish Primary Beam &amp; Interferometer Cosine Fringes" class="user-diagram" onclick="window.openImageModal(this)">

<p><strong>(a) Observing Wavelength &amp; Single-Dish Resolution (2.5 points):</strong><br>
Converting frequency \\(\\nu = 1.420 \\times 10^9\\ \\mathrm{Hz}\\) to wavelength:</p>
<p>$$ \\lambda = \\frac{c}{\\nu} = \\frac{2.99792 \\times 10^8\\ \\mathrm{m\\,s^{-1}}}{1.420 \\times 10^9\\ \\mathrm{s^{-1}}} = 0.21112\\ \\mathrm{m} = \\mathbf{21.11\\ \\mathrm{cm}} $$</p>
<p>The Rayleigh diffraction limit of a single \\(D = 25.0\\ \\mathrm{m}\\) dish is:</p>
<p>$$ \\theta_{\\mathrm{dish}} = 1.22\\,\\frac{\\lambda}{D} = 1.22\\left(\\frac{0.21112}{25.0}\\right) = 1.0303 \\times 10^{-2}\\ \\mathrm{rad} = 1.0303 \\times 10^{-2} \\times 3437.75' = \\mathbf{35.4'} \\quad (35.42') $$</p>

<p><strong>(b) Interferometer Fringe Spacing &amp; Minimum Baseline (3.5 points):</strong><br>
For an East–West baseline \\(B = 2.50 \\times 10^3\\ \\mathrm{m}\\), the fringe spacing at transit is:</p>
<p>$$ \\theta_{\\mathrm{int}} = \\frac{\\lambda}{B} = \\frac{0.21112}{2.50 \\times 10^3} = 8.445 \\times 10^{-5}\\ \\mathrm{rad} = 8.445 \\times 10^{-5} \\times 206{,}265'' = \\mathbf{17.4''} \\quad (17.42'') $$</p>
<p>To resolve an angular structure of size \\(\\theta_s = 1.50'' = 1.50 / 206{,}265 = 7.2722 \\times 10^{-6}\\ \\mathrm{rad}\\), we require \\(\\lambda / B_{\\min} = \\theta_s\\):</p>
<p>$$ B_{\\min} = \\frac{\\lambda}{\\theta_s} = \\frac{0.21112\\ \\mathrm{m}}{7.2722 \\times 10^{-6}\\ \\mathrm{rad}} = 2.903 \\times 10^4\\ \\mathrm{m} = \\mathbf{29.0\\ \\mathrm{km}} \\quad (29.03\\ \\mathrm{km}) $$</p>

<p><strong>(c) Earth-Rotation Fringe Transit Time &amp; Declination Scaling (4.0 points):</strong><br>
For an East–West baseline, the geometric path delay to a source at hour angle \\(H\\) and declination \\(\\delta\\) is \\(\\Delta l = B\\cos\\delta\\sin H\\). Near meridian transit (\\(H \\approx 0\\), \\(\\cos H \\approx 1\\)), the path difference changes at rate \\(d(\\Delta l)/dt = B\\omega_\\oplus\\cos\\delta\\). Consecutive constructive maxima occur whenever \\(\\Delta l\\) changes by one wavelength \\(\\lambda\\):</p>
<p>$$ \\Delta t_{\\mathrm{fringe}}(\\delta) = \\frac{\\lambda}{B\\,\\omega_\\oplus\\cos\\delta} = \\frac{\\theta_{\\mathrm{int}}}{\\omega_\\oplus\\cos\\delta} $$</p>
<p>At the celestial equator (\\(\\delta = 0^\\circ\\), \\(\\cos\\delta = 1\\)):</p>
<p>$$ \\Delta t_{\\mathrm{fringe}}(0^\\circ) = \\frac{8.4449 \\times 10^{-5}\\ \\mathrm{rad}}{7.2921 \\times 10^{-5}\\ \\mathrm{rad\\,s^{-1}}} = \\mathbf{1.16\\ \\mathrm{s}} \\quad (1.158\\ \\mathrm{s}) $$</p>
<p>At declination \\(\\delta = +60.0^\\circ\\), the source's diurnal circle has radius \\(\\cos 60.0^\\circ = 0.500\\), so it crosses the meridian at half the angular speed and the fringe transit period <strong>doubles</strong>:</p>
<p>$$ \\Delta t_{\\mathrm{fringe}}(+60.0^\\circ) = \\frac{\\Delta t_{\\mathrm{fringe}}(0^\\circ)}{\\cos 60.0^\\circ} = 2 \\times 1.158\\ \\mathrm{s} = \\mathbf{2.32\\ \\mathrm{s}} $$</p>`
    },

    // Day 72 — 29.12.2026 (2026-W53)
    "2026-12-29": {
        type: "potd",
        date: "2026-12-29",
        startDate: "2026-12-29",
        endDate: "2026-12-29",
        isoWeek: "2026-W53",
        monthKey: "2026-12",
        uniqueId: "potd_2026_12_29",
        dayNumber: 72,
        scheduledDate: "29.12.2026",
        points: 10.0,
        title: "21-cm Hyperfine Emission and Mass of an Optically Thin H I Cloud",
        author: "Matei",
        module: "T6 · Interstellar Medium & Star Formation",
        difficultyClass: "easy",
        difficultyText: "2.0 / 10.0",
        description: `<p>Single-dish radio spectroscopy of an isolated, optically thin neutral hydrogen (\\(\\mathrm{H\\,I}\\)) cloud at distance \\(d = 2.00\\ \\mathrm{kpc}\\) measures a total frequency-integrated \\(21\\ \\mathrm{cm}\\) hyperfine line flux of \\(F_{\\mathrm{line}} = 4.20 \\times 10^{-21}\\ \\mathrm{W\\,m^{-2}}\\). The hyperfine spin-flip transition has rest frequency \\(\\nu_0 = 1420.406\\ \\mathrm{MHz}\\) and Einstein spontaneous-emission coefficient \\(A_{10} = 2.869 \\times 10^{-15}\\ \\mathrm{s^{-1}}\\). The cloud has kinetic temperature \\(T_k = 80.0\\ \\mathrm{K}\\), with upper-state (\\(F = 1\\), parallel spins) statistical weight \\(g_1 = 3\\) and lower-state (\\(F = 0\\), antiparallel spins) statistical weight \\(g_0 = 1\\).</p>
<img src="assets/img/figures/potd/potd_2026_12_29_desc.svg" alt="POTD Day 72 — Hydrogen 21-cm Hyperfine Spin-Flip &amp; H I Cloud" class="user-diagram" onclick="window.openImageModal(this)">
<ol type="a" style="padding-left: 20px; line-height: 1.8;">
    <li>Calculate the energy \\(E_{10} = h\\nu_0\\) of a single \\(21\\ \\mathrm{cm}\\) photon (in \\(\\mathrm{J}\\) and \\(\\mu\\mathrm{eV}\\)) and the characteristic hyperfine temperature \\(T_* = h\\nu_0 / k_B\\) (in \\(\\mathrm{K}\\)), verifying that \\(T_* \\ll T_k\\). <em>(2.0 points)</em></li>
    <li>Using the Boltzmann equilibrium ratio \\(N_1 / N_0 = (g_1 / g_0)\\exp(-T_* / T_k)\\) in the high-temperature limit \\(T_k \\gg T_*\\), determine the fraction \\(f_1 = N_1 / (N_0 + N_1)\\) of neutral hydrogen atoms occupying the upper hyperfine state, and compute the mean spontaneous radiative lifetime \\(\\tau_{10} = 1 / A_{10}\\) (in \\(\\mathrm{Myr}\\)). <em>(2.5 points)</em></li>
    <li>Assuming isotropic emission with negligible self-absorption (optically thin limit), calculate the cloud's \\(21\\ \\mathrm{cm}\\) line luminosity \\(L_{21}\\) (in \\(\\mathrm{W}\\)), the total number of neutral hydrogen atoms \\(N_{\\mathrm{HI}}\\), and the cloud's neutral hydrogen mass \\(M_{\\mathrm{HI}}\\) (in \\(M_\\odot\\)). <em>(3.0 points)</em></li>
    <li>High-resolution mapping resolves the cloud as an approximately uniform sphere of angular diameter \\(\\theta = 12.0'\\). Determine its physical radius \\(R\\) (in \\(\\mathrm{pc}\\)) and mean hydrogen number density \\(n_{\\mathrm{H}}\\) (in \\(\\mathrm{cm^{-3}}\\)). <em>(2.5 points)</em></li>
</ol>
<p><strong>Constants:</strong> \\(h = 6.62607 \\times 10^{-34}\\ \\mathrm{J\\,s}\\), \\(k_B = 1.38065 \\times 10^{-23}\\ \\mathrm{J\\,K^{-1}}\\), \\(1\\ \\mathrm{eV} = 1.60218 \\times 10^{-19}\\ \\mathrm{J}\\), \\(m_{\\mathrm{H}} = 1.67356 \\times 10^{-27}\\ \\mathrm{kg}\\), \\(M_\\odot = 1.98847 \\times 10^{30}\\ \\mathrm{kg}\\), \\(1\\ \\mathrm{pc} = 3.08568 \\times 10^{16}\\ \\mathrm{m}\\), \\(1\\ \\mathrm{yr} = 3.15576 \\times 10^7\\ \\mathrm{s}\\).</p>`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 16px;">Concept: Hydrogen 21-cm hyperfine transition energetics, statistical-weight level populations in the \\(T_k \\gg T_*\\) limit, optically thin H I mass measurement, and CNM cloud density.</p>

<img src="assets/img/figures/potd/potd_2026_12_29_sol.svg" alt="POTD Day 72 Solution — Hyperfine Boltzmann Population &amp; 21-cm Line Profile" class="user-diagram" onclick="window.openImageModal(this)">

<p><strong>(a) Photon Energy &amp; Hyperfine Transition Temperature (2.0 points):</strong><br>
With \\(\\nu_0 = 1.420406 \\times 10^9\\ \\mathrm{Hz}\\):</p>
<p>$$ E_{10} = h\\nu_0 = (6.62607 \\times 10^{-34})(1.420406 \\times 10^9) = \\mathbf{9.412 \\times 10^{-25}\\ \\mathrm{J}} $$</p>
<p>$$ E_{10} = \\frac{9.4117 \\times 10^{-25}}{1.60218 \\times 10^{-19}} = 5.874 \\times 10^{-6}\\ \\mathrm{eV} = \\mathbf{5.874\\ \\mu\\mathrm{eV}} $$</p>
<p>The characteristic hyperfine excitation temperature is:</p>
<p>$$ T_* = \\frac{E_{10}}{k_B} = \\frac{9.4117 \\times 10^{-25}}{1.38065 \\times 10^{-23}} = \\mathbf{0.06817\\ \\mathrm{K}} $$</p>
<p>Since \\(T_* / T_k = 0.06817 / 80.0 = 8.52 \\times 10^{-4} \\ll 1\\), the high-temperature approximation holds to better than \\(0.1\\%\\).</p>

<p><strong>(b) Upper-Level Fraction &amp; Spontaneous Radiative Lifetime (2.5 points):</strong><br>
Because \\(\\exp(-T_*/T_k) \\simeq 1\\), the level population ratio reduces to the ratio of statistical weights, \\(N_1 / N_0 \\simeq g_1 / g_0 = 3\\), giving:</p>
<p>$$ f_1 = \\frac{N_1}{N_0 + N_1} = \\frac{g_1}{g_0 + g_1} = \\mathbf{\\frac{3}{4} = 0.750} \\quad (\\text{exact: } 0.74984) $$</p>
<p>The forbidden magnetic-dipole transition has an extraordinarily long mean radiative lifetime:</p>
<p>$$ \\tau_{10} = \\frac{1}{A_{10}} = \\frac{1}{2.869 \\times 10^{-15}\\ \\mathrm{s^{-1}}} = 3.4855 \\times 10^{14}\\ \\mathrm{s} = \\frac{3.4855 \\times 10^{14}}{3.15576 \\times 10^{13}} = \\mathbf{11.0\\ \\mathrm{Myr}} \\quad (11.04\\ \\mathrm{Myr}) $$</p>

<p><strong>(c) 21-cm Luminosity, Atom Count &amp; Neutral Hydrogen Mass (3.0 points):</strong><br>
Converting \\(d = 2.00\\ \\mathrm{kpc} = 6.1714 \\times 10^{19}\\ \\mathrm{m}\\), the total line luminosity is:</p>
<p>$$ L_{21} = 4\\pi d^2 F_{\\mathrm{line}} = 4\\pi(6.1714 \\times 10^{19})^2(4.20 \\times 10^{-21}) = \\mathbf{2.01 \\times 10^{20}\\ \\mathrm{W}} $$</p>
<p>Each atom in the upper state emits photons at rate \\(A_{10}\\), so \\(L_{21} = N_1 A_{10} E_{10} = \\frac{3}{4} N_{\\mathrm{HI}} A_{10} E_{10}\\). Solving for \\(N_{\\mathrm{HI}}\\):</p>
<p>$$ N_{\\mathrm{HI}} = \\frac{4\\,L_{21}}{3\\,A_{10} E_{10}} = \\frac{4(2.0101 \\times 10^{20})}{3(2.869 \\times 10^{-15})(9.4117 \\times 10^{-25})} = \\mathbf{9.93 \\times 10^{58}\\ \\text{atoms}} $$</p>
<p>Multiplying by the hydrogen atomic mass \\(m_{\\mathrm{H}}\\):</p>
<p>$$ M_{\\mathrm{HI}} = N_{\\mathrm{HI}} m_{\\mathrm{H}} = (9.9257 \\times 10^{58})(1.67356 \\times 10^{-27}) = 1.661 \\times 10^{32}\\ \\mathrm{kg} = \\mathbf{83.5\\,M_\\odot} $$</p>

<p><strong>(d) Physical Radius &amp; Mean Hydrogen Number Density (2.5 points):</strong><br>
With angular radius \\(\\theta / 2 = 6.00' = 6.00 / 3437.75 = 1.7453 \\times 10^{-3}\\ \\mathrm{rad}\\):</p>
<p>$$ R = \\frac{\\theta}{2}\\,d = (1.7453 \\times 10^{-3})(2000\\ \\mathrm{pc}) = \\mathbf{3.49\\ \\mathrm{pc}} \\quad (1.077 \\times 10^{17}\\ \\mathrm{m}) $$</p>
<p>The cloud volume is \\(V = \\frac{4}{3}\\pi R^3 = 5.234 \\times 10^{51}\\ \\mathrm{m^3} = 5.234 \\times 10^{57}\\ \\mathrm{cm^3}\\), giving mean number density:</p>
<p>$$ n_{\\mathrm{H}} = \\frac{N_{\\mathrm{HI}}}{V} = \\frac{9.9257 \\times 10^{58}}{5.2343 \\times 10^{57}\\ \\mathrm{cm^3}} = \\mathbf{19.0\\ \\mathrm{cm^{-3}}} \\quad (18.96\\ \\mathrm{cm^{-3}}) $$</p>
<p>These parameters (\\(T_k = 80\\ \\mathrm{K}\\), \\(n_{\\mathrm{H}} \\approx 19\\ \\mathrm{cm^{-3}}\\)) are classic values for the Cold Neutral Medium (CNM) of the Galactic disk.</p>`
    },

    // Day 73 — 30.12.2026 (2026-W53)
    "2026-12-30": {
        type: "potd",
        date: "2026-12-30",
        startDate: "2026-12-30",
        endDate: "2026-12-30",
        isoWeek: "2026-W53",
        monthKey: "2026-12",
        uniqueId: "potd_2026_12_30",
        dayNumber: 73,
        scheduledDate: "30.12.2026",
        points: 10.0,
        title: "Annual Parallax, Proper Motion, and Closest Approach of a Nearby Red Dwarf",
        author: "Matei",
        module: "T1 · Positional Astronomy & Kinematics",
        difficultyClass: "easy",
        difficultyText: "2.4 / 10.0",
        description: `<p>Astrometric and spectroscopic observations of a nearby high-proper-motion red dwarf star yield an annual trigonometric parallax \\(\\pi = 0.400''\\), a total proper motion \\(\\mu = 6.00''\\ \\mathrm{yr^{-1}}\\), and a heliocentric radial velocity \\(v_r = -90.0\\ \\mathrm{km\\,s^{-1}}\\) (approaching the Sun). Assume the star moves at constant three-dimensional space velocity along a straight trajectory relative to the Sun.</p>
<img src="assets/img/figures/potd/potd_2026_12_30_desc.svg" alt="POTD Day 73 — Nearby Red Dwarf 3D Space Velocity &amp; Closest-Approach Geometry" class="user-diagram" onclick="window.openImageModal(this)">
<ol type="a" style="padding-left: 20px; line-height: 1.8;">
    <li>Calculate the star's current distance \\(d_0\\) (in \\(\\mathrm{pc}\\) and \\(\\mathrm{ly}\\)) and its current transverse velocity \\(v_t\\) (in \\(\\mathrm{km\\,s^{-1}}\\)). <em>(2.0 points)</em></li>
    <li>Determine the star's total three-dimensional space speed \\(v\\) (in \\(\\mathrm{km\\,s^{-1}}\\)) and the acute angle \\(\\psi\\) between its velocity vector and the Sun–star line of sight (measured from the direction pointing directly toward the Sun). <em>(2.5 points)</em></li>
    <li>Find the star's minimum distance \\(d_{\\min}\\) (in \\(\\mathrm{pc}\\)) at closest approach to the Sun and the elapsed time \\(t_{\\min}\\) (in \\(\\mathrm{kyr}\\)) from today until closest approach. <em>(3.0 points)</em></li>
    <li>At the epoch of closest approach, compute the star's maximum annual parallax \\(\\pi_{\\max}\\) (in arcseconds), its maximum proper motion \\(\\mu_{\\max}\\) (in \\(''\\,\\mathrm{yr^{-1}}\\)), and the change in its apparent visual magnitude \\(\\Delta m = m_{\\min} - m_0\\) relative to today (neglecting interstellar extinction). <em>(2.5 points)</em></li>
</ol>
<p><strong>Constants:</strong> \\(1\\ \\mathrm{AU} = 1.49598 \\times 10^{11}\\ \\mathrm{m}\\), \\(1\\ \\mathrm{pc} = 3.08568 \\times 10^{16}\\ \\mathrm{m} = 3.26156\\ \\mathrm{ly}\\), \\(1\\ \\mathrm{yr} = 3.15576 \\times 10^7\\ \\mathrm{s}\\), \\(1\\ \\mathrm{AU\\,yr^{-1}} = 4.74047\\ \\mathrm{km\\,s^{-1}}\\).</p>`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 16px;">Concept: Trigonometric parallax, 3D stellar space velocity decomposition, straight-line closest-approach geometry, and peak proper motion / brightening.</p>

<img src="assets/img/figures/potd/potd_2026_12_30_sol.svg" alt="POTD Day 73 Solution — Heliocentric Distance &amp; Proper-Motion Surge Through Closest Approach" class="user-diagram" onclick="window.openImageModal(this)">

<p><strong>(a) Current Distance &amp; Transverse Velocity (2.0 points):</strong><br>
From the definition of the parsec, \\(d_0(\\mathrm{pc}) = 1 / \\pi('')\\):</p>
<p>$$ d_0 = \\frac{1}{0.400} = \\mathbf{2.50\\ \\mathrm{pc}} = 2.50 \\times 3.26156 = \\mathbf{8.15\\ \\mathrm{ly}} $$</p>
<p>Using \\(v_t = 4.74047\\,\\mu\\,d_0 = 4.74047\\,(\\mu / \\pi)\\) (equivalent to \\(\\mu[\\mathrm{rad\\,s^{-1}}]\\,d_0[\\mathrm{m}]\\)):</p>
<p>$$ v_t = 4.74047 \\times \\frac{6.00}{0.400} = 4.74047 \\times 15.0 = \\mathbf{71.1\\ \\mathrm{km\\,s^{-1}}} \\quad (71.11\\ \\mathrm{km\\,s^{-1}}) $$</p>

<p><strong>(b) Total Space Speed &amp; Trajectory Angle (2.5 points):</strong><br>
Since the radial and transverse components are mutually orthogonal:</p>
<p>$$ v = \\sqrt{v_r^2 + v_t^2} = \\sqrt{(-90.0)^2 + (71.107)^2} = \\sqrt{8100 + 5056.2} = \\mathbf{114.7\\ \\mathrm{km\\,s^{-1}}} $$</p>
<p>The acute angle \\(\\psi\\) between \\(\\vec{v}\\) and the inward line of sight toward the Sun satisfies:</p>
<p>$$ \\tan\\psi = \\frac{v_t}{|v_r|} = \\frac{71.107}{90.0} = 0.79008 \\implies \\psi = \\mathbf{38.3^\\circ} \\quad (38.31^\\circ) $$</p>
<p>(Note \\(\\sin\\psi = v_t / v = 0.61994\\) and \\(\\cos\\psi = |v_r| / v = 0.78465\\).)</p>

<p><strong>(c) Minimum Distance &amp; Time to Closest Approach (3.0 points):</strong><br>
Dropping a perpendicular from the Sun onto the star's straight-line path forms a right triangle with hypotenuse \\(d_0\\) and angle \\(\\psi\\) at the star's current position. The impact parameter (closest approach distance) is:</p>
<p>$$ d_{\\min} = d_0\\sin\\psi = 2.50 \\times 0.61994 = \\mathbf{1.55\\ \\mathrm{pc}} \\quad (5.05\\ \\mathrm{ly}) $$</p>
<p>The distance along the path to closest approach is \\(s = d_0\\cos\\psi = 2.50 \\times 0.78465 = 1.9616\\ \\mathrm{pc} = 6.0530 \\times 10^{16}\\ \\mathrm{m}\\), traversed at constant speed \\(v = 1.1470 \\times 10^5\\ \\mathrm{m\\,s^{-1}}\\):</p>
<p>$$ t_{\\min} = \\frac{d_0\\cos\\psi}{v} = \\frac{6.0530 \\times 10^{16}\\ \\mathrm{m}}{1.1470 \\times 10^5\\ \\mathrm{m\\,s^{-1}}} = 5.2772 \\times 10^{11}\\ \\mathrm{s} = \\mathbf{16.7\\ \\mathrm{kyr}} \\quad (16.72\\ \\mathrm{kyr}) $$</p>

<p><strong>(d) Peak Parallax, Peak Proper Motion &amp; Brightening (2.5 points):</strong><br>
At closest approach (\\(d = d_{\\min} = 1.5498\\ \\mathrm{pc}\\)), the annual parallax reaches its maximum:</p>
<p>$$ \\pi_{\\max} = \\frac{1}{d_{\\min}} = \\frac{1}{1.5498} = \\mathbf{0.645''} $$</p>
<p>At that instant the star's velocity is purely transverse (\\(v_{t,\\max} = v\\)), so its proper motion peaks at:</p>
<p>$$ \\mu_{\\max} = \\frac{v}{4.74047\\,d_{\\min}} = \\frac{\\mu}{\\sin^2\\psi} = \\frac{6.00}{(0.61994)^2} = \\mathbf{15.6''\\ \\mathrm{yr^{-1}}} \\quad (15.61''\\ \\mathrm{yr^{-1}}) $$</p>
<p>By the distance modulus (constant absolute magnitude \\(M\\)), the apparent magnitude shifts by:</p>
<p>$$ \\Delta m = m_{\\min} - m_0 = 5\\log_{10}\\!\\left(\\frac{d_{\\min}}{d_0}\\right) = 5\\log_{10}(0.61994) = \\mathbf{-1.04\\ \\mathrm{mag}} \\quad (-1.038\\ \\mathrm{mag}) $$</p>
<p>Thus the red dwarf brightens by \\(1.04\\ \\mathrm{mag}\\) at closest approach.</p>`
    },

    // Day 74 — 31.12.2026 (2026-W53)
    "2026-12-31": {
        type: "potd",
        date: "2026-12-31",
        startDate: "2026-12-31",
        endDate: "2026-12-31",
        isoWeek: "2026-W53",
        monthKey: "2026-12",
        uniqueId: "potd_2026_12_31",
        dayNumber: 74,
        scheduledDate: "31.12.2026",
        points: 10.0,
        title: "Baade–Wesselink Radius and Distance of a Pulsating Classical Cepheid",
        author: "Matei",
        module: "T4 · Stellar Parameters & Spectra",
        difficultyClass: "easy",
        difficultyText: "2.8 / 10.0",
        description: `<p>A classical Cepheid pulsating variable star oscillates radially with period \\(P = 8.00\\ \\text{days}\\). At two epochs \\(t_1\\) and \\(t_2\\) during its pulsation cycle, multicolor photometry confirms that the star's photosphere has the <strong>exact same effective temperature</strong> \\(T_{\\mathrm{eff}} = 5800\\ \\mathrm{K}\\) (and therefore identical surface brightness and bolometric correction), while its apparent visual magnitude brightens from \\(m_V(t_1) = 7.42\\) to \\(m_V(t_2) = 7.10\\). Over the time interval from \\(t_1\\) to \\(t_2\\), integrating the projection-corrected spectroscopic radial-velocity curve gives a net physical radial expansion of \\(\\Delta R = R_2 - R_1 = +4.80 \\times 10^6\\ \\mathrm{km}\\). Neglect interstellar extinction.</p>
<ol type="a" style="padding-left: 20px; line-height: 1.8;">
    <li>Because \\(T_{\\mathrm{eff}}(t_1) = T_{\\mathrm{eff}}(t_2)\\), relate the visual flux ratio \\(F_2 / F_1\\) to the radius ratio \\(R_2 / R_1\\), and calculate \\(R_2 / R_1\\) from \\(\\Delta m_V = m_V(t_2) - m_V(t_1)\\). <em>(2.5 points)</em></li>
    <li>Combine \\(R_2 / R_1\\) with the measured expansion \\(\\Delta R\\) to determine the Cepheid's radii \\(R_1\\) and \\(R_2\\) (in \\(R_\\odot\\)) as well as its mean radius \\(\\bar{R} = (R_1 + R_2) / 2\\) (in \\(R_\\odot\\)). <em>(2.5 points)</em></li>
    <li>Calculate the Cepheid's bolometric luminosity \\(L_1\\) (in \\(L_\\odot\\)) and absolute bolometric magnitude \\(M_{\\mathrm{bol},1}\\) at epoch \\(t_1\\) (taking \\(M_{\\mathrm{bol},\\odot} = +4.74\\)). <em>(2.5 points)</em></li>
    <li>At \\(T_{\\mathrm{eff}} = 5800\\ \\mathrm{K}\\), the visual bolometric correction is \\(\\mathrm{BC}_V = M_{\\mathrm{bol}} - M_V = -0.08\\ \\mathrm{mag}\\). Determine the star's absolute visual magnitude \\(M_{V,1}\\), its geometric Baade–Wesselink distance \\(d\\) (in \\(\\mathrm{pc}\\)), and its angular diameter \\(\\theta_1\\) (in milliarcseconds, \\(\\mathrm{mas}\\)) at epoch \\(t_1\\). <em>(2.5 points)</em></li>
</ol>
<p><strong>Constants:</strong> \\(\\sigma = 5.67037 \\times 10^{-8}\\ \\mathrm{W\\,m^{-2}\\,K^{-4}}\\), \\(R_\\odot = 6.957 \\times 10^8\\ \\mathrm{m}\\), \\(L_\\odot = 3.828 \\times 10^{26}\\ \\mathrm{W}\\), \\(1\\ \\mathrm{pc} = 3.08568 \\times 10^{16}\\ \\mathrm{m}\\), \\(1\\ \\mathrm{rad} = 206{,}265''\\).</p>`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 16px;">Concept: Baade–Wesselink geometric distance method combining constant-temperature magnitude ratios with spectroscopic radial expansion, Stefan–Boltzmann luminosity, and bolometric corrections.</p>

<img src="assets/img/figures/potd/potd_2026_12_31_sol.svg" alt="POTD Day 74 Solution — Baade–Wesselink Cepheid Radius &amp; Distance Inversion" class="user-diagram" onclick="window.openImageModal(this)">

<p><strong>(a) Flux Ratio &amp; Radius Ratio at Equal Temperature (2.5 points):</strong><br>
Because \\(T_{\\mathrm{eff}}(t_1) = T_{\\mathrm{eff}}(t_2)\\), both the bolometric surface flux \\(\\sigma T_{\\mathrm{eff}}^4\\) and the \\(V\\)-band bolometric correction are identical at the two epochs. At fixed distance \\(d\\), the observed visual flux is strictly proportional to the emitting surface area \\(4\\pi R^2\\):</p>
<p>$$ \\frac{F_2}{F_1} = \\left(\\frac{R_2}{R_1}\\right)^2 = 10^{-0.4\\,\\Delta m_V} \\implies \\frac{R_2}{R_1} = 10^{-0.2\\,\\Delta m_V} $$</p>
<p>With \\(\\Delta m_V = 7.10 - 7.42 = -0.320\\ \\mathrm{mag}\\):</p>
<p>$$ \\frac{F_2}{F_1} = 10^{+0.128} = 1.3428, \\qquad \\frac{R_2}{R_1} = 10^{+0.064} = \\mathbf{1.1588} $$</p>

<p><strong>(b) Physical Radii \\(R_1\\), \\(R_2\\), and Mean Radius \\(\\bar{R}\\) (2.5 points):</strong><br>
Writing \\(R_2 - R_1 = R_1(R_2 / R_1 - 1) = \\Delta R = 4.80 \\times 10^9\\ \\mathrm{m}\\):</p>
<p>$$ R_1 = \\frac{\\Delta R}{R_2 / R_1 - 1} = \\frac{4.80 \\times 10^9\\ \\mathrm{m}}{1.15878 - 1} = 3.0231 \\times 10^{10}\\ \\mathrm{m} = \\mathbf{43.5\\,R_\\odot} \\quad (43.45\\,R_\\odot) $$</p>
<p>$$ R_2 = R_1 + \\Delta R = 3.5031 \\times 10^{10}\\ \\mathrm{m} = \\mathbf{50.4\\,R_\\odot} \\quad (50.35\\,R_\\odot) $$</p>
<p>$$ \\bar{R} = \\frac{R_1 + R_2}{2} = \\mathbf{46.9\\,R_\\odot} $$</p>

<p><strong>(c) Bolometric Luminosity &amp; Absolute Bolometric Magnitude (2.5 points):</strong><br>
Applying the Stefan–Boltzmann law at \\(t_1\\) (\\(R_1 = 3.0231 \\times 10^{10}\\ \\mathrm{m}\\), \\(T_{\\mathrm{eff}} = 5800\\ \\mathrm{K}\\)):</p>
<p>$$ L_1 = 4\\pi R_1^2 \\sigma T_{\\mathrm{eff}}^4 = 4\\pi(3.0231 \\times 10^{10})^2(5.67037 \\times 10^{-8})(5800)^4 = 7.370 \\times 10^{29}\\ \\mathrm{W} = \\mathbf{1925\\,L_\\odot} $$</p>
<p>Converting luminosity to absolute bolometric magnitude:</p>
<p>$$ M_{\\mathrm{bol},1} = M_{\\mathrm{bol},\\odot} - 2.5\\log_{10}\\!\\left(\\frac{L_1}{L_\\odot}\\right) = 4.74 - 2.5\\log_{10}(1925.2) = 4.74 - 8.211 = \\mathbf{-3.47} \\quad (-3.471) $$</p>

<p><strong>(d) Absolute Visual Magnitude, Baade–Wesselink Distance &amp; Angular Diameter (2.5 points):</strong><br>
From \\(\\mathrm{BC}_V = M_{\\mathrm{bol},1} - M_{V,1} = -0.08\\):</p>
<p>$$ M_{V,1} = M_{\\mathrm{bol},1} - \\mathrm{BC}_V = -3.471 - (-0.08) = \\mathbf{-3.39} \\quad (-3.391) $$</p>
<p>Applying the extinction-free distance modulus \\(m_V(t_1) - M_{V,1} = 7.42 - (-3.391) = 10.811\\ \\mathrm{mag}\\):</p>
<p>$$ d = 10 \\times 10^{10.811 / 5}\\ \\mathrm{pc} = \\mathbf{1453\\ \\mathrm{pc}} \\quad (1.45\\ \\mathrm{kpc}) $$</p>
<p>Finally, the Cepheid's angular diameter at epoch \\(t_1\\) (using \\(d = 4.483 \\times 10^{19}\\ \\mathrm{m}\\)) is:</p>
<p>$$ \\theta_1 = \\frac{2 R_1}{d} = \\frac{2(3.0231 \\times 10^{10})}{4.4832 \\times 10^{19}} = 1.3486 \\times 10^{-9}\\ \\mathrm{rad} = 1.3486 \\times 10^{-9} \\times 2.06265 \\times 10^8\\ \\mathrm{mas} = \\mathbf{0.278\\ \\mathrm{mas}} $$</p>`
    },

    // Day 75 — 01.01.2027 (2026-W53)
    "2027-01-01": {
        type: "potd",
        date: "2027-01-01",
        startDate: "2027-01-01",
        endDate: "2027-01-01",
        isoWeek: "2026-W53",
        monthKey: "2027-01",
        uniqueId: "potd_2027_01_01",
        dayNumber: 75,
        scheduledDate: "01.01.2027",
        points: 10.0,
        title: "Twin-Jet Relativistic Doppler Spectroscopy of the Microquasar SS 433",
        author: "Matei",
        module: "T2 · Radiation Physics & Relativity",
        difficultyClass: "easy",
        difficultyText: "3.1 / 10.0",
        description: `<p>The Galactic microquasar SS 433 launches two opposite, collinear, mildly relativistic baryonic jets at constant intrinsic speed \\(v = \\beta c\\) (Lorentz factor \\(\\gamma = (1 - \\beta^2)^{-1/2}\\)). Because the jet axis slowly precesses, the acute viewing angle \\(\\theta\\) between the approaching jet and the observer's line of sight varies over a \\(162\\text{-day}\\) cycle. On a particular night, optical spectroscopy detects both moving \\(\\mathrm{H}\\alpha\\) (\\(\\lambda_0 = 656.28\\ \\mathrm{nm}\\)) emission lines simultaneously: one shifted to \\(\\lambda_1 = 597.2\\ \\mathrm{nm}\\) and the opposite jet's line shifted to \\(\\lambda_2 = 762.4\\ \\mathrm{nm}\\). Neglect the small systemic velocity of SS 433.</p>
<img src="assets/img/figures/potd/potd_2027_01_01_desc.svg" alt="POTD Day 75 — Microquasar SS 433 Collinear Relativistic Twin Jets" class="user-diagram" onclick="window.openImageModal(this)">
<ol type="a" style="padding-left: 20px; line-height: 1.8;">
    <li>Calculate the observed spectroscopic redshifts \\(z_1 = (\\lambda_1 - \\lambda_0) / \\lambda_0\\) and \\(z_2 = (\\lambda_2 - \\lambda_0) / \\lambda_0\\). Explain physically why their arithmetic average \\((z_1 + z_2) / 2\\) is strictly positive rather than zero. <em>(2.0 points)</em></li>
    <li>Starting from the exact relativistic Doppler formula \\(1 + z_\\pm = \\gamma(1 \\pm \\beta\\cos\\theta)\\) for the receding (\\(+\\)) and approaching (\\(-\\)) jets, prove that
    $$ \\gamma = 1 + \\frac{z_1 + z_2}{2}, \\qquad \\beta\\cos\\theta = \\frac{z_2 - z_1}{2\\gamma}. $$
    Evaluate \\(\\gamma\\), the intrinsic jet speed \\(\\beta = v / c\\), and the viewing angle \\(\\theta\\) (in degrees) on that night. <em>(3.0 points)</em></li>
    <li>Later in the precession cycle, the twin jets lie momentarily perpendicular to the line of sight (\\(\\theta = 90^\\circ\\)), causing the two moving \\(\\mathrm{H}\\alpha\\) lines to cross and merge. Compute the crossing wavelength \\(\\lambda_{\\mathrm{cross}}\\) (in \\(\\mathrm{nm}\\)) and its pure transverse Doppler redshift \\(z_\\perp\\). <em>(2.5 points)</em></li>
    <li>Suppose each jet carries baryonic matter outward at mass-outflow rate \\(\\dot{M}_{\\mathrm{jet}} = 5.00 \\times 10^{-7}\\,M_\\odot\\,\\mathrm{yr^{-1}}\\) per jet. Using the exact relativistic kinetic energy per unit mass \\((\\gamma - 1)c^2\\), calculate the combined mechanical kinetic power \\(L_{\\mathrm{kin}}\\) (in \\(\\mathrm{W}\\) and \\(L_\\odot\\)) carried by both jets together, and find the percentage excess of \\(L_{\\mathrm{kin}}\\) over the classical Newtonian estimate \\(\\frac{1}{2}(2\\dot{M}_{\\mathrm{jet}})v^2\\). <em>(2.5 points)</em></li>
</ol>
<p><strong>Constants:</strong> \\(c = 2.99792 \\times 10^8\\ \\mathrm{m\\,s^{-1}}\\), \\(M_\\odot = 1.98847 \\times 10^{30}\\ \\mathrm{kg}\\), \\(L_\\odot = 3.828 \\times 10^{26}\\ \\mathrm{W}\\), \\(1\\ \\mathrm{yr} = 3.15576 \\times 10^7\\ \\mathrm{s}\\).</p>`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 16px;">Concept: Exact relativistic Doppler formula for twin collinear jets, direct extraction of Lorentz time dilation from the mean redshift, transverse Doppler crossing, and relativistic jet kinetic luminosity.</p>

<img src="assets/img/figures/potd/potd_2027_01_01_sol.svg" alt="POTD Day 75 Solution — SS 433 Twin-Jet Doppler Curves &amp; Transverse Shift" class="user-diagram" onclick="window.openImageModal(this)">

<p><strong>(a) Observed Redshifts &amp; Sign of the Mean Redshift (2.0 points):</strong><br>
Computing the fractional wavelength shifts relative to \\(\\lambda_0 = 656.28\\ \\mathrm{nm}\\):</p>
<p>$$ z_1 = \\frac{597.2 - 656.28}{656.28} = \\mathbf{-0.09002}, \\qquad z_2 = \\frac{762.4 - 656.28}{656.28} = \\mathbf{+0.16170} $$</p>
<p>Their arithmetic mean is \\(\\bar{z} = (z_1 + z_2)/2 = +0.03584 > 0\\). In classical Newtonian Doppler physics, opposite jets produce equal and opposite shifts (\\(z_1 + z_2 = 0\\)); in special relativity, however, <strong>time dilation</strong> slows clocks in <em>both</em> jets identically by the factor \\(\\gamma > 1\\), superimposing a common positive transverse redshift \\(\\gamma - 1\\) onto both lines.</p>

<p><strong>(b) Proof &amp; Evaluation of \\(\\gamma\\), \\(\\beta\\), and \\(\\theta\\) (3.0 points):</strong><br>
Adding and subtracting \\(1 + z_1 = \\gamma(1 - \\beta\\cos\\theta)\\) and \\(1 + z_2 = \\gamma(1 + \\beta\\cos\\theta)\\):</p>
<p>$$ (1 + z_1) + (1 + z_2) = 2\\gamma \\implies \\mathbf{\\gamma = 1 + \\frac{z_1 + z_2}{2}} $$</p>
<p>$$ (1 + z_2) - (1 + z_1) = 2\\gamma\\beta\\cos\\theta \\implies \\mathbf{\\beta\\cos\\theta = \\frac{z_2 - z_1}{2\\gamma}} $$</p>
<p>Substituting \\(z_1 = -0.09002\\) and \\(z_2 = +0.16170\\):</p>
<p>$$ \\gamma = 1 + \\frac{-0.09002 + 0.16170}{2} = \\mathbf{1.03584} $$</p>
<p>$$ \\beta = \\sqrt{1 - \\frac{1}{\\gamma^2}} = \\sqrt{1 - \\frac{1}{(1.03584)^2}} = \\mathbf{0.2608} \\quad (v = 7.82 \\times 10^4\\ \\mathrm{km\\,s^{-1}}) $$</p>
<p>$$ \\beta\\cos\\theta = \\frac{0.16170 - (-0.09002)}{2(1.03584)} = 0.12151 \\implies \\cos\\theta = \\frac{0.12151}{0.26077} = 0.4660 \\implies \\theta = \\mathbf{62.2^\\circ} $$</p>

<p><strong>(c) Transverse Crossing Wavelength &amp; Redshift (2.5 points):</strong><br>
When \\(\\theta = 90^\\circ\\) (\\(\\cos\\theta = 0\\)), the longitudinal Doppler shift vanishes and both lines merge at the pure transverse relativistic Doppler redshift:</p>
<p>$$ z_\\perp = \\gamma - 1 = \\mathbf{+0.03584} $$</p>
<p>$$ \\lambda_{\\mathrm{cross}} = \\gamma\\,\\lambda_0 = 1.03584 \\times 656.28\\ \\mathrm{nm} = \\mathbf{679.8\\ \\mathrm{nm}} \\quad (+23.5\\ \\mathrm{nm\\ redward\\ of\\ rest\\ H}\\alpha) $$</p>

<p><strong>(d) Relativistic vs. Classical Jet Kinetic Power (2.5 points):</strong><br>
The total mass-outflow rate across both jets is:</p>
<p>$$ \\dot{M}_{\\mathrm{tot}} = 2\\dot{M}_{\\mathrm{jet}} = 1.00 \\times 10^{-6}\\,M_\\odot\\,\\mathrm{yr^{-1}} = \\frac{1.00 \\times 10^{-6} \\times 1.98847 \\times 10^{30}}{3.15576 \\times 10^7} = 6.3011 \\times 10^{16}\\ \\mathrm{kg\\,s^{-1}} $$</p>
<p>The exact relativistic mechanical power carried by both jets is:</p>
<p>$$ L_{\\mathrm{kin}} = \\dot{M}_{\\mathrm{tot}}(\\gamma - 1)c^2 = (6.3011 \\times 10^{16})(0.03584)(2.99792 \\times 10^8)^2 = \\mathbf{2.03 \\times 10^{32}\\ \\mathrm{W}} = \\mathbf{5.30 \\times 10^5\\,L_\\odot} $$</p>
<p>For comparison, the classical Newtonian estimate is \\(L_{\\mathrm{Newt}} = \\frac{1}{2}\\dot{M}_{\\mathrm{tot}} (\\beta c)^2 = 1.926 \\times 10^{32}\\ \\mathrm{W}\\), so the exact relativistic power exceeds the Newtonian estimate by:</p>
<p>$$ \\frac{L_{\\mathrm{kin}}}{L_{\\mathrm{Newt}}} - 1 = \\frac{2(\\gamma - 1)}{\\beta^2} - 1 = 1.0541 - 1 = \\mathbf{+5.41\\%} $$</p>`
    },

    // Day 76 — 02.01.2027 (2026-W53)
    "2027-01-02": {
        type: "potd",
        date: "2027-01-02",
        startDate: "2027-01-02",
        endDate: "2027-01-02",
        isoWeek: "2026-W53",
        monthKey: "2027-01",
        uniqueId: "potd_2027_01_02",
        dayNumber: 76,
        scheduledDate: "02.01.2027",
        points: 10.0,
        title: "Gravitational Redshift and Mestel Radiative Cooling of a Carbon–Oxygen White Dwarf",
        author: "Matei",
        module: "T8 · Stellar Remnants & General Relativity",
        difficultyClass: "easy",
        difficultyText: "3.5 / 10.0",
        description: `<p>Ultraviolet and optical spectroscopy of an isolated carbon–oxygen white dwarf (equal numbers of \\(^{12}\\mathrm{C}\\) and \\(^{16}\\mathrm{O}\\) nuclei, giving mean ion mass number \\(A_{\\mathrm{ion}} = 14.0\\)) determines its radius \\(R = 0.00840\\,R_\\odot\\) and effective surface temperature \\(T_{\\mathrm{eff}} = 20{,}000\\ \\mathrm{K}\\). After removing the star's true radial velocity relative to Earth, the photospheric Balmer \\(\\mathrm{H}\\alpha\\) (\\(\\lambda_0 = 656.280\\ \\mathrm{nm}\\)) absorption core is observed redshifted to \\(\\lambda_{\\mathrm{obs}} = 656.455\\ \\mathrm{nm}\\).</p>
<ol type="a" style="padding-left: 20px; line-height: 1.8;">
    <li>Using the Schwarzschild gravitational redshift relation \\(1 + z_g = \\left(1 - \\dfrac{2GM}{Rc^2}\\right)^{-1/2}\\) (where \\(z_g = (\\lambda_{\\mathrm{obs}} - \\lambda_0)/\\lambda_0\\)), calculate the equivalent gravitational redshift velocity \\(v_g = c z_g\\) (in \\(\\mathrm{km\\,s^{-1}}\\)) and the white dwarf's mass \\(M\\) (in \\(M_\\odot\\)). Compare this with the weak-field estimate \\(M_{\\mathrm{weak}} = z_g R c^2 / G\\) and verify whether the weak-field approximation is accurate to better than \\(0.1\\%\\). <em>(2.5 points)</em></li>
    <li>Calculate the white dwarf's surface gravitational acceleration \\(g\\) (in \\(\\mathrm{m\\,s^{-2}}\\) and \\(\\log_{10}(g / \\mathrm{cm\\,s^{-2}})\\)), mean mass density \\(\\bar{\\rho}\\) (in \\(\\mathrm{kg\\,m^{-3}}\\)), and surface escape velocity \\(v_{\\mathrm{esc}}\\) (in \\(\\mathrm{km\\,s^{-1}}\\)). <em>(2.0 points)</em></li>
    <li>Compute the white dwarf's bolometric luminosity \\(L\\) (in \\(\\mathrm{W}\\) and \\(L_\\odot\\)). Because degenerate electrons are locked into their Fermi sea, the star radiates by cooling its non-degenerate classical ideal ion gas (total thermal energy \\(U_{\\mathrm{th}} = \\frac{3}{2} N_{\\mathrm{ion}} k_B T_c\\)). Assuming an isothermal interior at core temperature \\(T_c = 1.80 \\times 10^7\\ \\mathrm{K}\\), compute \\(N_{\\mathrm{ion}}\\) and \\(U_{\\mathrm{th}}\\) (in \\(\\mathrm{J}\\)). <em>(2.5 points)</em></li>
    <li>In Mestel's radiative-envelope cooling model, luminosity scales with core temperature as \\(L(T_c) = C\\,T_c^{7/2}\\) (where \\(C\\) is constant for fixed mass and composition). Setting \\(L = -dU_{\\mathrm{th}}/dt\\), integrate from an initially very hot core (\\(T_{c,0} \\gg T_c\\)) to prove that the cooling age is \\(t_{\\mathrm{cool}} = \\frac{2}{5}\\frac{U_{\\mathrm{th}}}{L}\\), and evaluate \\(t_{\\mathrm{cool}}\\) in \\(\\mathrm{Myr}\\). <em>(3.0 points)</em></li>
</ol>
<p><strong>Constants:</strong> \\(G = 6.67430 \\times 10^{-11}\\ \\mathrm{m^3\\,kg^{-1}\\,s^{-2}}\\), \\(c = 2.99792 \\times 10^8\\ \\mathrm{m\\,s^{-1}}\\), \\(k_B = 1.38065 \\times 10^{-23}\\ \\mathrm{J\\,K^{-1}}\\), \\(\\sigma = 5.67037 \\times 10^{-8}\\ \\mathrm{W\\,m^{-2}\\,K^{-4}}\\), \\(m_u = 1.66054 \\times 10^{-27}\\ \\mathrm{kg}\\), \\(M_\\odot = 1.98847 \\times 10^{30}\\ \\mathrm{kg}\\), \\(R_\\odot = 6.957 \\times 10^8\\ \\mathrm{m}\\), \\(L_\\odot = 3.828 \\times 10^{26}\\ \\mathrm{W}\\), \\(1\\ \\mathrm{yr} = 3.15576 \\times 10^7\\ \\mathrm{s}\\).</p>`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 16px;">Concept: Exact Schwarzschild vs. weak-field gravitational redshift mass measurement, degenerate-remnant surface parameters, ion heat capacity, and Mestel white dwarf cooling law.</p>

<img src="assets/img/figures/potd/potd_2027_01_02_sol.svg" alt="POTD Day 76 Solution — White Dwarf Gravitational Redshift &amp; Mestel Cooling" class="user-diagram" onclick="window.openImageModal(this)">

<p><strong>(a) Gravitational Redshift Velocity &amp; White Dwarf Mass (2.5 points):</strong><br>
The observed wavelength shift is \\(\\Delta\\lambda = 656.455 - 656.280 = 0.175\\ \\mathrm{nm}\\), giving:</p>
<p>$$ z_g = \\frac{\\Delta\\lambda}{\\lambda_0} = \\frac{0.175}{656.280} = 2.6665 \\times 10^{-4}, \\qquad v_g = c z_g = \\mathbf{79.9\\ \\mathrm{km\\,s^{-1}}} \\quad (79.94\\ \\mathrm{km\\,s^{-1}}) $$</p>
<p>Inverting the exact Schwarzschild relation yields \\(\\frac{2GM}{Rc^2} = 1 - (1 + z_g)^{-2} = 5.3310 \\times 10^{-4}\\). With \\(R = 0.00840 \\times 6.957 \\times 10^8 = 5.8439 \\times 10^6\\ \\mathrm{m}\\):</p>
<p>$$ M = \\frac{R c^2}{2G}\\left[1 - (1 + z_g)^{-2}\\right] = 2.0975 \\times 10^{30}\\ \\mathrm{kg} = \\mathbf{1.055\\,M_\\odot} \\quad (1.0549\\,M_\\odot) $$</p>
<p>The weak-field formula gives \\(M_{\\mathrm{weak}} = z_g R c^2 / G = 1.0553\\,M_\\odot\\), which overestimates the exact mass by only \\(\\frac{3}{2}z_g = \\mathbf{0.040\\%} < 0.1\\%\\); thus the weak-field approximation is amply justified for white dwarfs.</p>

<p><strong>(b) Surface Gravity, Mean Density &amp; Escape Velocity (2.0 points):</strong><br>
Using \\(M = 2.0975 \\times 10^{30}\\ \\mathrm{kg}\\) and \\(R = 5.8439 \\times 10^6\\ \\mathrm{m}\\):</p>
<p>$$ g = \\frac{GM}{R^2} = \\frac{(6.67430 \\times 10^{-11})(2.0975 \\times 10^{30})}{(5.8439 \\times 10^6)^2} = \\mathbf{4.10 \\times 10^6\\ \\mathrm{m\\,s^{-2}}} \\implies \\log_{10}(g / \\mathrm{cm\\,s^{-2}}) = \\mathbf{8.613} $$</p>
<p>$$ \\bar{\\rho} = \\frac{M}{\\frac{4}{3}\\pi R^3} = \\frac{2.0975 \\times 10^{30}}{8.3597 \\times 10^{20}} = \\mathbf{2.51 \\times 10^9\\ \\mathrm{kg\\,m^{-3}}} \\quad (2.51 \\times 10^6\\ \\mathrm{g\\,cm^{-3}}) $$</p>
<p>$$ v_{\\mathrm{esc}} = \\sqrt{\\frac{2GM}{R}} = \\sqrt{2 g R} = \\mathbf{6920\\ \\mathrm{km\\,s^{-1}}} \\quad (6922\\ \\mathrm{km\\,s^{-1}}) $$</p>

<p><strong>(c) Bolometric Luminosity &amp; Stored Ion Thermal Energy (2.5 points):</strong><br>
Evaluating the surface blackbody luminosity at \\(T_{\\mathrm{eff}} = 20{,}000\\ \\mathrm{K}\\):</p>
<p>$$ L = 4\\pi R^2 \\sigma T_{\\mathrm{eff}}^4 = 4\\pi(5.8439 \\times 10^6)^2(5.67037 \\times 10^{-8})(2.00 \\times 10^4)^4 = \\mathbf{3.89 \\times 10^{24}\\ \\mathrm{W}} = \\mathbf{0.0102\\,L_\\odot} $$</p>
<p>The number of carbon/oxygen nuclei (mean mass \\(A_{\\mathrm{ion}} m_u = 14.0 \\times 1.66054 \\times 10^{-27} = 2.3248 \\times 10^{-26}\\ \\mathrm{kg}\\)) and their stored thermal energy at \\(T_c = 1.80 \\times 10^7\\ \\mathrm{K}\\) are:</p>
<p>$$ N_{\\mathrm{ion}} = \\frac{M}{A_{\\mathrm{ion}} m_u} = \\frac{2.0975 \\times 10^{30}}{2.3248 \\times 10^{-26}} = \\mathbf{9.02 \\times 10^{55}} $$</p>
<p>$$ U_{\\mathrm{th}} = \\frac{3}{2} N_{\\mathrm{ion}} k_B T_c = 1.5(9.0227 \\times 10^{55})(1.38065 \\times 10^{-23})(1.80 \\times 10^7) = \\mathbf{3.36 \\times 10^{40}\\ \\mathrm{J}} $$</p>

<p><strong>(d) Mestel Radiative Cooling Age (3.0 points):</strong><br>
Write \\(U_{\\mathrm{th}}(T_c) = \\mathcal{B}\\,T_c\\) with constant heat capacity \\(\\mathcal{B} = \\frac{3}{2} N_{\\mathrm{ion}} k_B\\). Equating \\(-dU_{\\mathrm{th}}/dt = L(T_c) = C\\,T_c^{7/2}\\) separates variables:</p>
<p>$$ -\\mathcal{B}\\,\\frac{dT_c}{dt} = C\\,T_c^{7/2} \\implies dt = -\\frac{\\mathcal{B}}{C}\\,T_c^{-7/2}\\,dT_c $$</p>
<p>Integrating from an initially hot white dwarf (\\(T_{c,0} \\to \\infty\\)) down to the present core temperature \\(T_c\\):</p>
<p>$$ t_{\\mathrm{cool}} = \\frac{\\mathcal{B}}{C}\\int_{T_c}^{\\infty} T^{-7/2}\\,dT = \\frac{\\mathcal{B}}{C}\\left[-\\frac{2}{5}T^{-5/2}\\right]_{T_c}^{\\infty} = \\frac{2}{5}\\frac{\\mathcal{B}\\,T_c}{C\\,T_c^{7/2}} = \\mathbf{\\frac{2}{5}\\frac{U_{\\mathrm{th}}}{L}} $$</p>
<p>Substituting \\(U_{\\mathrm{th}} = 3.3634 \\times 10^{40}\\ \\mathrm{J}\\) and \\(L = 3.8935 \\times 10^{24}\\ \\mathrm{W}\\):</p>
<p>$$ t_{\\mathrm{cool}} = \\frac{2}{5}\\,\\frac{3.3634 \\times 10^{40}}{3.8935 \\times 10^{24}} = 3.455 \\times 10^{15}\\ \\mathrm{s} = \\mathbf{110\\ \\mathrm{Myr}} \\quad (109.5\\ \\mathrm{Myr}) $$</p>
<p>Because the white dwarf radiated much more brightly when it was hotter, its true cooling age is only \\(2/5\\) of the naive constant-luminosity estimate \\(U_{\\mathrm{th}}/L \\approx 274\\ \\mathrm{Myr}\\).</p>`
    },

    // Day 77 — 03.01.2027 (2026-W53)
    "2027-01-03": {
        type: "potd",
        date: "2027-01-03",
        startDate: "2027-01-03",
        endDate: "2027-01-03",
        isoWeek: "2026-W53",
        monthKey: "2027-01",
        uniqueId: "potd_2027_01_03",
        dayNumber: 77,
        scheduledDate: "03.01.2027",
        points: 10.0,
        title: "Reverberation Mapping and Virial Black Hole Mass of a Seyfert 1 Galaxy",
        author: "Matei",
        module: "T11 · Galactic Evolution & Active Galaxies",
        difficultyClass: "easy",
        difficultyText: "3.8 / 10.0",
        description: `<p>Multi-epoch optical spectrophotometric monitoring of a Seyfert 1 active galactic nucleus (AGN) at cosmological redshift \\(z = 0.0450\\) (luminosity distance \\(D_L = 198\\ \\mathrm{Mpc}\\)) detects a bright continuum flare from the central accretion disk followed, after an observed time lag \\(\\Delta t_{\\mathrm{obs}} = 24.5\\ \\text{days}\\), by a matching response in the broad \\(\\mathrm{H}\\beta\\) (rest wavelength \\(\\lambda_0 = 486.13\\ \\mathrm{nm}\\)) emission line. The broad \\(\\mathrm{H}\\beta\\) profile has an observed full width at half maximum of \\(\\Delta\\lambda_{\\mathrm{FWHM,obs}} = 7.45\\ \\mathrm{nm}\\).</p>
<p>Model the broad-line region (BLR) as a spherical distribution of virialized gas clouds orbiting the central supermassive black hole (SMBH) at mean radius \\(R_{\\mathrm{BLR}}\\), with virial mass estimator \\(M_{\\mathrm{BH}} = f_{\\mathrm{vir}}\\,\\dfrac{R_{\\mathrm{BLR}}\\,(\\Delta v_{\\mathrm{FWHM}})^2}{G}\\) and geometric virial factor \\(f_{\\mathrm{vir}} = \\frac{3}{4}\\).</p>
<img src="assets/img/figures/potd/potd_2027_01_03_desc.svg" alt="POTD Day 77 — Seyfert 1 AGN Broad-Line Region Light-Echo Geometry" class="user-diagram" onclick="window.openImageModal(this)">
<ol type="a" style="padding-left: 20px; line-height: 1.8;">
    <li>Accounting for cosmological time dilation, calculate the rest-frame light-travel lag \\(\\Delta t_{\\mathrm{rest}}\\) (in days) and the physical radius of the broad-line region \\(R_{\\mathrm{BLR}} = c\\,\\Delta t_{\\mathrm{rest}}\\) (in \\(\\mathrm{m}\\), \\(\\mathrm{AU}\\), and \\(\\mathrm{pc}\\)). <em>(2.0 points)</em></li>
    <li>Calculate the observed redshifted central wavelength \\(\\lambda_{\\mathrm{obs}}\\) of \\(\\mathrm{H}\\beta\\) (in \\(\\mathrm{nm}\\)) and determine the rest-frame Doppler velocity width \\(\\Delta v_{\\mathrm{FWHM}}\\) (in \\(\\mathrm{km\\,s^{-1}}\\)). Explain briefly why \\(\\Delta v_{\\mathrm{FWHM}} / c = \\Delta\\lambda_{\\mathrm{FWHM,obs}} / \\lambda_{\\mathrm{obs}}\\) rather than \\(\\Delta\\lambda_{\\mathrm{FWHM,obs}} / \\lambda_0\\). <em>(2.5 points)</em></li>
    <li>Compute the supermassive black hole mass \\(M_{\\mathrm{BH}}\\) (in \\(M_\\odot\\)), its Schwarzschild radius \\(R_S = 2GM_{\\mathrm{BH}} / c^2\\) (in \\(\\mathrm{AU}\\)), and the dimensionless ratio \\(R_{\\mathrm{BLR}} / R_S\\). <em>(2.5 points)</em></li>
    <li>The AGN has an observed bolometric flux \\(F_{\\mathrm{bol}} = 3.20 \\times 10^{-13}\\ \\mathrm{W\\,m^{-2}}\\). Compute its bolometric luminosity \\(L_{\\mathrm{bol}}\\) (in \\(\\mathrm{W}\\) and \\(L_\\odot\\)), its Eddington ratio \\(\\lambda_{\\mathrm{Edd}} = L_{\\mathrm{bol}} / L_{\\mathrm{Edd}}\\) (where \\(L_{\\mathrm{Edd}} = 4\\pi G M_{\\mathrm{BH}} m_p c / \\sigma_T\\)), and the Keplerian orbital period \\(P_{\\mathrm{BLR}}\\) (in years) of clouds at \\(R_{\\mathrm{BLR}}\\), commenting on why the BLR geometry stays quasi-static during a month-long monitoring campaign. <em>(3.0 points)</em></li>
</ol>
<p><strong>Constants:</strong> \\(G = 6.67430 \\times 10^{-11}\\ \\mathrm{m^3\\,kg^{-1}\\,s^{-2}}\\), \\(c = 2.99792 \\times 10^8\\ \\mathrm{m\\,s^{-1}}\\), \\(m_p = 1.67262 \\times 10^{-27}\\ \\mathrm{kg}\\), \\(\\sigma_T = 6.65246 \\times 10^{-29}\\ \\mathrm{m^2}\\), \\(M_\\odot = 1.98847 \\times 10^{30}\\ \\mathrm{kg}\\), \\(L_\\odot = 3.828 \\times 10^{26}\\ \\mathrm{W}\\), \\(1\\ \\mathrm{AU} = 1.49598 \\times 10^{11}\\ \\mathrm{m}\\), \\(1\\ \\mathrm{pc} = 3.08568 \\times 10^{16}\\ \\mathrm{m}\\), \\(1\\ \\mathrm{yr} = 3.15576 \\times 10^7\\ \\mathrm{s}\\).</p>`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 16px;">Concept: Cosmological time dilation in AGN reverberation mapping, redshift-invariant fractional line widths, virial SMBH mass estimation, Eddington ratio, and BLR dynamical timescales.</p>

<img src="assets/img/figures/potd/potd_2027_01_03_sol.svg" alt="POTD Day 77 Solution — Continuum vs. Lagged Hβ Reverberation Light Curves" class="user-diagram" onclick="window.openImageModal(this)">

<p><strong>(a) Rest-Frame Lag &amp; Broad-Line Region Radius (2.0 points):</strong><br>
Cosmological expansion stretches observed time intervals by \\((1 + z)\\), so the intrinsic rest-frame light-travel delay is:</p>
<p>$$ \\Delta t_{\\mathrm{rest}} = \\frac{\\Delta t_{\\mathrm{obs}}}{1 + z} = \\frac{24.5\\ \\text{days}}{1.0450} = \\mathbf{23.4\\ \\text{days}} \\quad (23.445\\ \\text{days} = 2.0256 \\times 10^6\\ \\mathrm{s}) $$</p>
<p>The physical BLR radius is the light-travel distance over \\(\\Delta t_{\\mathrm{rest}}\\):</p>
<p>$$ R_{\\mathrm{BLR}} = c\\,\\Delta t_{\\mathrm{rest}} = (2.99792 \\times 10^8)(2.0256 \\times 10^6) = \\mathbf{6.07 \\times 10^{14}\\ \\mathrm{m}} = \\mathbf{4060\\ \\mathrm{AU}} = \\mathbf{0.0197\\ \\mathrm{pc}} $$</p>

<p><strong>(b) Redshifted Line Center &amp; Rest-Frame FWHM Velocity (2.5 points):</strong><br>
The observed central wavelength of the broad \\(\\mathrm{H}\\beta\\) emission line is:</p>
<p>$$ \\lambda_{\\mathrm{obs}} = (1 + z)\\lambda_0 = 1.0450 \\times 486.13\\ \\mathrm{nm} = \\mathbf{508.01\\ \\mathrm{nm}} $$</p>
<p>Cosmological redshift multiplies every wavelength in the line profile by the same factor \\((1 + z)\\), so both the line center and its width stretch identically (\\(\\Delta\\lambda_{\\mathrm{FWHM,obs}} = (1 + z)\\Delta\\lambda_{\\mathrm{FWHM,rest}}\\)). Dividing by \\(\\lambda_{\\mathrm{obs}}\\) cancels \\((1 + z)\\) exactly (whereas dividing by \\(\\lambda_0\\) would erroneously inflate \\(\\Delta v\\) by \\(1 + z\\)):</p>
<p>$$ \\Delta v_{\\mathrm{FWHM}} = c\\,\\frac{\\Delta\\lambda_{\\mathrm{FWHM,rest}}}{\\lambda_0} = c\\,\\frac{\\Delta\\lambda_{\\mathrm{FWHM,obs}}}{\\lambda_{\\mathrm{obs}}} = (2.99792 \\times 10^5\\ \\mathrm{km\\,s^{-1}})\\frac{7.45}{508.01} = \\mathbf{4397\\ \\mathrm{km\\,s^{-1}}} \\quad (4.40 \\times 10^3\\ \\mathrm{km\\,s^{-1}}) $$</p>

<p><strong>(c) Virial Black Hole Mass &amp; Schwarzschild Radius (2.5 points):</strong><br>
Substituting \\(f_{\\mathrm{vir}} = 3/4\\), \\(R_{\\mathrm{BLR}} = 6.0727 \\times 10^{14}\\ \\mathrm{m}\\), and \\(\\Delta v_{\\mathrm{FWHM}} = 4.3965 \\times 10^6\\ \\mathrm{m\\,s^{-1}}\\):</p>
<p>$$ M_{\\mathrm{BH}} = \\frac{3}{4}\\,\\frac{R_{\\mathrm{BLR}}\\,(\\Delta v_{\\mathrm{FWHM}})^2}{G} = \\frac{0.75(6.0727 \\times 10^{14})(4.3965 \\times 10^6)^2}{6.67430 \\times 10^{-11}} = 1.319 \\times 10^{38}\\ \\mathrm{kg} = \\mathbf{6.63 \\times 10^7\\,M_\\odot} $$</p>
<p>The black hole's Schwarzschild radius and the BLR scale ratio are:</p>
<p>$$ R_S = \\frac{2 G M_{\\mathrm{BH}}}{c^2} = \\frac{2(6.67430 \\times 10^{-11})(1.3190 \\times 10^{38})}{(2.99792 \\times 10^8)^2} = 1.959 \\times 10^{11}\\ \\mathrm{m} = \\mathbf{1.31\\ \\mathrm{AU}} $$</p>
<p>$$ \\frac{R_{\\mathrm{BLR}}}{R_S} = \\frac{6.0727 \\times 10^{14}}{1.9591 \\times 10^{11}} = \\mathbf{3100} $$</p>

<p><strong>(d) Bolometric Luminosity, Eddington Ratio &amp; BLR Orbital Period (3.0 points):</strong><br>
Converting \\(D_L = 198\\ \\mathrm{Mpc} = 6.1096 \\times 10^{24}\\ \\mathrm{m}\\):</p>
<p>$$ L_{\\mathrm{bol}} = 4\\pi D_L^2 F_{\\mathrm{bol}} = 4\\pi(6.1096 \\times 10^{24})^2(3.20 \\times 10^{-13}) = \\mathbf{1.50 \\times 10^{38}\\ \\mathrm{W}} = \\mathbf{3.92 \\times 10^{11}\\,L_\\odot} $$</p>
<p>Evaluating the Eddington luminosity for \\(M_{\\mathrm{BH}} = 1.3190 \\times 10^{38}\\ \\mathrm{kg}\\):</p>
<p>$$ L_{\\mathrm{Edd}} = \\frac{4\\pi G M_{\\mathrm{BH}} m_p c}{\\sigma_T} = \\frac{4\\pi(6.67430 \\times 10^{-11})(1.3190 \\times 10^{38})(1.67262 \\times 10^{-27})(2.99792 \\times 10^8)}{6.65246 \\times 10^{-29}} = 8.339 \\times 10^{38}\\ \\mathrm{W} $$</p>
<p>$$ \\lambda_{\\mathrm{Edd}} = \\frac{L_{\\mathrm{bol}}}{L_{\\mathrm{Edd}}} = \\frac{1.5010 \\times 10^{38}}{8.3389 \\times 10^{38}} = \\mathbf{0.180} $$</p>
<p>Finally, the Keplerian orbital period of BLR gas at \\(R_{\\mathrm{BLR}}\\) is:</p>
<p>$$ P_{\\mathrm{BLR}} = 2\\pi\\sqrt{\\frac{R_{\\mathrm{BLR}}^3}{G M_{\\mathrm{BH}}}} = 2\\pi\\sqrt{\\frac{(6.0727 \\times 10^{14})^3}{(6.67430 \\times 10^{-11})(1.3190 \\times 10^{38})}} = 1.002 \\times 10^9\\ \\mathrm{s} = \\mathbf{31.8\\ \\mathrm{yr}} $$</p>
<p>Because the dynamical orbital period (\\(31.8\\ \\mathrm{yr}\\)) exceeds the light-crossing lag (\\(23.4\\ \\text{days}\\)) by a factor of nearly \\(500\\), the BLR cloud distribution barely moves during a month-long flare, justifying the static-geometry assumption of reverberation mapping.</p>`
    },

    // Day 78 — 04.01.2027 (2027-W01)
    "2027-01-04": {
        type: "potd",
        date: "2027-01-04",
        startDate: "2027-01-04",
        endDate: "2027-01-04",
        isoWeek: "2027-W01",
        monthKey: "2027-01",
        uniqueId: "potd_2027_01_04",
        dayNumber: 78,
        scheduledDate: "04.01.2027",
        points: 10.0,
        title: "Eccentric Exoplanet Transits, Secondary Eclipse Timing, and Orbital Heating Swing",
        author: "Matei",
        module: "T9 · Planetary Systems & Exoplanets",
        difficultyClass: "easy",
        difficultyText: "3.2 / 10.0",
        description: `<p>Space-based infrared and optical photometry monitors a warm Jupiter (\\(M_p \\ll M_\\star\\), \\(R_p \\ll R_\\star\\)) orbiting a solar-type star (\\(M_\\star = 1.00\\,M_\\odot\\), \\(R_\\star = R_\\odot = 6.957 \\times 10^8\\ \\mathrm{m}\\), \\(T_\\star = 5772\\ \\mathrm{K}\\)) on a moderately eccentric, strictly edge-on (\\(i = 90^\\circ\\)) orbit with orbital period \\(P = 20.0\\ \\text{days}\\). Measure the argument of periastron \\(\\omega\\) prograde in the orbital plane from the ascending node toward the observer's line of sight, so central primary transit occurs at true anomaly \\(\\nu_{\\mathrm{tra}} = \\frac{\\pi}{2} - \\omega\\) and central secondary eclipse occurs at \\(\\nu_{\\mathrm{sec}} = \\frac{3\\pi}{2} - \\omega\\).</p>
<p>Photometric fitting yields a primary-transit duration \\(T_{\\mathrm{tra}} = 4.16\\ \\mathrm{hr}\\), a secondary-eclipse duration \\(T_{\\mathrm{sec}} = 5.75\\ \\mathrm{hr}\\), and an elapsed time from mid-transit to mid-secondary eclipse of \\(\\Delta t_{\\mathrm{sec}} = 11.53\\ \\text{days}\\).</p>
<img src="assets/img/figures/potd/potd_2027_01_04_desc.svg" alt="POTD Day 78 — Eccentric Exoplanet Transit and Secondary Eclipse Geometry" class="user-diagram" onclick="window.openImageModal(this)">
<ol type="a" style="padding-left: 20px; line-height: 1.8;">
    <li>Using Kepler's third law, calculate the orbital semimajor axis \\(a\\) (in \\(\\mathrm{m}\\) and \\(\\mathrm{AU}\\)) and the mean circular reference speed \\(v_0 = 2\\pi a / P\\) (in \\(\\mathrm{km\\,s^{-1}}\\)). <em>(2.0 points)</em></li>
    <li>Approximating the planet's sky-plane velocity across the stellar disk (chord length \\(2R_\\star \\ll r\\)) as constant during each eclipse, use conservation of specific orbital angular momentum \\(h = r\\,v_\\perp\\) and the Keplerian polar equation \\(r(\\nu) = \\dfrac{a(1 - e^2)}{1 + e\\cos\\nu}\\) to prove that
    $$ \\frac{T_{\\mathrm{sec}}}{T_{\\mathrm{tra}}} = \\frac{1 + e\\sin\\omega}{1 - e\\sin\\omega}, $$
    and compute \\(e\\sin\\omega\\). <em>(3.0 points)</em></li>
    <li>For small-to-moderate eccentricity, the mid-secondary-eclipse time offset obeys \\(\\Delta t_{\\mathrm{sec}} - \\dfrac{P}{2} \\simeq \\dfrac{2P}{\\pi}\\,e\\cos\\omega\\). Calculate \\(e\\cos\\omega\\), the orbital eccentricity \\(e\\), and the argument of periastron \\(\\omega\\) (in degrees). <em>(2.5 points)</em></li>
    <li>Determine the periastron and apastron distances \\(r_p\\) and \\(r_a\\) (in \\(\\mathrm{AU}\\)), the ratio of incident stellar fluxes \\(F_p / F_a\\), and the planet's radiative equilibrium temperatures \\(T_{\\mathrm{eq},p}\\) and \\(T_{\\mathrm{eq},a}\\) (in \\(\\mathrm{K}\\)) assuming Bond albedo \\(A_B = 0.20\\) and full-globe heat redistribution (\\(f = 1/4\\), so \\(T_{\\mathrm{eq}}(r) = T_\\star (1 - A_B)^{1/4}\\sqrt{R_\\star / (2r)}\\)). <em>(2.5 points)</em></li>
</ol>
<p><strong>Constants:</strong> \\(G = 6.67430 \\times 10^{-11}\\ \\mathrm{m^3\\,kg^{-1}\\,s^{-2}}\\), \\(M_\\odot = 1.98847 \\times 10^{30}\\ \\mathrm{kg}\\), \\(R_\\odot = 6.957 \\times 10^8\\ \\mathrm{m}\\), \\(1\\ \\mathrm{AU} = 1.49598 \\times 10^{11}\\ \\mathrm{m}\\), \\(1\\ \\text{day} = 86{,}400\\ \\mathrm{s}\\).</p>`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 16px;">Concept: Keplerian orbital geometry at transit and occultation, angular momentum conservation for eclipse duration ratios, Winn's secondary-eclipse timing offset, and eccentric radiative equilibrium heating swing.</p>

<img src="assets/img/figures/potd/potd_2027_01_04_sol.svg" alt="POTD Day 78 Solution — Exact Eccentric Orbit and Equilibrium Temperature Swing" class="user-diagram" onclick="window.openImageModal(this)">

<p><strong>(a) Semimajor Axis &amp; Circular Reference Speed (2.0 points):</strong><br>
Converting \\(P = 20.0\\ \\text{days} = 1.7280 \\times 10^6\\ \\mathrm{s}\\) and applying Kepler's third law for \\(M_p \\ll M_\\star = M_\\odot\\):</p>
<p>$$ a = \\left(\\frac{G M_\\star P^2}{4\\pi^2}\\right)^{1/3} = \\left(\\frac{(6.67430 \\times 10^{-11})(1.98847 \\times 10^{30})(1.7280 \\times 10^6)^2}{4\\pi^2}\\right)^{1/3} = \\mathbf{2.157 \\times 10^{10}\\ \\mathrm{m}} = \\mathbf{0.1442\\ \\mathrm{AU}} $$</p>
<p>The mean circular reference speed is:</p>
<p>$$ v_0 = \\frac{2\\pi a}{P} = \\frac{2\\pi(2.1572 \\times 10^{10}\\ \\mathrm{m})}{1.7280 \\times 10^6\\ \\mathrm{s}} = 7.844 \\times 10^4\\ \\mathrm{m\\,s^{-1}} = \\mathbf{78.4\\ \\mathrm{km\\,s^{-1}}} $$</p>

<p><strong>(b) Eclipse Duration Ratio &amp; \\(e\\sin\\omega\\) (3.0 points):</strong><br>
At both central primary transit and central secondary eclipse (\\(i = 90^\\circ\\)), the sky-plane transverse velocity component crossing the stellar diameter \\(2R_\\star\\) is strictly perpendicular to the radius vector \\(\\mathbf{r}\\), so \\(v_\\perp = r\\dot{\\nu} = h / r\\). Consequently, each eclipse duration scales linearly with the instantaneous star–planet separation:</p>
<p>$$ T \\simeq \\frac{2R_\\star}{v_\\perp} = \\frac{2R_\\star\\,r}{h} \\implies \\frac{T_{\\mathrm{sec}}}{T_{\\mathrm{tra}}} = \\frac{r_{\\mathrm{sec}}}{r_{\\mathrm{tra}}} $$</p>
<p>Evaluating \\(r(\\nu) = a(1 - e^2)/(1 + e\\cos\\nu)\\) at \\(\\nu_{\\mathrm{tra}} = \\frac{\\pi}{2} - \\omega\\) (where \\(\\cos\\nu_{\\mathrm{tra}} = +\\sin\\omega\\)) and \\(\\nu_{\\mathrm{sec}} = \\frac{3\\pi}{2} - \\omega\\) (where \\(\\cos\\nu_{\\mathrm{sec}} = -\\sin\\omega\\)):</p>
<p>$$ \\frac{T_{\\mathrm{sec}}}{T_{\\mathrm{tra}}} = \\frac{a(1 - e^2) / (1 - e\\sin\\omega)}{a(1 - e^2) / (1 + e\\sin\\omega)} = \\mathbf{\\frac{1 + e\\sin\\omega}{1 - e\\sin\\omega}} $$</p>
<p>Solving explicitly for \\(e\\sin\\omega\\) and substituting \\(T_{\\mathrm{tra}} = 4.16\\ \\mathrm{hr}\\) and \\(T_{\\mathrm{sec}} = 5.75\\ \\mathrm{hr}\\):</p>
<p>$$ e\\sin\\omega = \\frac{T_{\\mathrm{sec}} - T_{\\mathrm{tra}}}{T_{\\mathrm{sec}} + T_{\\mathrm{tra}}} = \\frac{5.75 - 4.16}{5.75 + 4.16} = \\frac{1.59}{9.91} = \\mathbf{+0.160} \\quad (0.1604) $$</p>
<p><em>(Notice that \\(T_{\\mathrm{sec}} \\gt T_{\\mathrm{tra}}\\) implies \\(r_{\\mathrm{sec}} \\gt r_{\\mathrm{tra}}\\): the planet transits closer to periastron where it moves faster, and passes behind the star closer to apastron where it moves slower.)</em></p>

<p><strong>(c) Secondary-Eclipse Timing Offset, Eccentricity &amp; Periastron Orientation (2.5 points):</strong><br>
Inverting the timing-shift relation with \\(\\Delta t_{\\mathrm{sec}} = 11.53\\ \\text{days}\\) and \\(P/2 = 10.00\\ \\text{days}\\):</p>
<p>$$ e\\cos\\omega \\simeq \\frac{\\pi}{2P}\\left(\\Delta t_{\\mathrm{sec}} - \\frac{P}{2}\\right) = \\frac{\\pi}{40.0}(11.53 - 10.00) = \\mathbf{+0.120} \\quad (0.1202) $$</p>
<p>Combining the two orthogonal eccentricity vector components:</p>
<p>$$ e = \\sqrt{(e\\sin\\omega)^2 + (e\\cos\\omega)^2} = \\sqrt{(0.1604)^2 + (0.1202)^2} = \\mathbf{0.200} $$</p>
<p>$$ \\omega = \\arctan\\!\\left(\\frac{e\\sin\\omega}{e\\cos\\omega}\\right) = \\arctan\\!\\left(\\frac{0.1604}{0.1202}\\right) = \\mathbf{53.2^\\circ} $$</p>
<p><em>(Exact Kepler-equation consistency check: for \\(e = 0.2005\\) and \\(\\omega = 53.2^\\circ\\), evaluating \\(M(\\nu_{\\mathrm{sec}}) - M(\\nu_{\\mathrm{tra}})\\) gives \\(\\Delta t_{\\mathrm{sec,exact}} = 11.55\\ \\text{days}\\)—within \\(0.14\\%\\) of the measured \\(11.53\\ \\text{days}\\)—and \\(2R_\\star / v_{\\perp,\\mathrm{tra}} = 4.16\\ \\mathrm{hr}\\), confirming full self-consistency.)</em></p>

<p><strong>(d) Periastron/Apastron Distances, Flux Ratio &amp; Equilibrium Temperature Swing (2.5 points):</strong><br>
With \\(a = 0.1442\\ \\mathrm{AU}\\) and \\(e = 0.2005\\):</p>
<p>$$ r_p = a(1 - e) = 0.1442(1 - 0.2005) = \\mathbf{0.1153\\ \\mathrm{AU}} \\quad (1.725 \\times 10^{10}\\ \\mathrm{m}) $$</p>
<p>$$ r_a = a(1 + e) = 0.1442(1 + 0.2005) = \\mathbf{0.1731\\ \\mathrm{AU}} \\quad (2.590 \\times 10^{10}\\ \\mathrm{m}) $$</p>
<p>By the inverse-square law, the ratio of stellar insolation between periastron and apastron is:</p>
<p>$$ \\frac{F_p}{F_a} = \\left(\\frac{r_a}{r_p}\\right)^2 = \\left(\\frac{1 + e}{1 - e}\\right)^2 = \\left(\\frac{1.2005}{0.7995}\\right)^2 = \\mathbf{2.25} $$</p>
<p>Evaluating the equilibrium temperature \\(T_{\\mathrm{eq}}(r) = T_\\star (1 - A_B)^{1/4}\\sqrt{R_\\star / (2r)}\\) with \\((1 - 0.20)^{1/4} = 0.94574\\):</p>
<p>$$ T_{\\mathrm{eq},p} = (5772)(0.94574)\\sqrt{\\frac{6.957 \\times 10^8}{2(1.7247 \\times 10^{10})}} = \\mathbf{775\\ \\mathrm{K}} $$</p>
<p>$$ T_{\\mathrm{eq},a} = T_{\\mathrm{eq},p}\\sqrt{\\frac{1 - e}{1 + e}} = 775.2\\sqrt{\\frac{0.7995}{1.2005}} = \\mathbf{633\\ \\mathrm{K}} $$</p>`
    },

    // Day 79 — 05.01.2027 (2027-W01)
    "2027-01-05": {
        type: "potd",
        date: "2027-01-05",
        startDate: "2027-01-05",
        endDate: "2027-01-05",
        isoWeek: "2027-W01",
        monthKey: "2027-01",
        uniqueId: "potd_2027_01_05",
        dayNumber: 79,
        scheduledDate: "05.01.2027",
        points: 10.0,
        title: "Radioactive Ni-56/Co-56 Heating, Photon Diffusion, and the Bolometric Light Curve of a Type Ia Supernova",
        author: "Matei",
        module: "T7 · Stellar Evolution",
        difficultyClass: "medium",
        difficultyText: "5.0 / 10.0",
        description: `<p>The thermonuclear detonation of a Chandrasekhar-mass carbon–oxygen white dwarf produces a Type Ia supernova with total ejecta mass \\(M_{\\mathrm{ej}} = 1.40\\,M_\\odot\\) expanding homologously as a uniform sphere of radius \\(R(t) = v_{\\mathrm{ej}}\\,t\\), where \\(v_{\\mathrm{ej}} = 1.00 \\times 10^4\\ \\mathrm{km\\,s^{-1}}\\), and constant effective optical opacity \\(\\kappa = 0.0100\\ \\mathrm{m^2\\,kg^{-1}}\\). Because adiabatic expansion rapidly cools the initial explosion heat, the optical light curve is powered almost entirely by the radioactive decay chain of an initial mass \\(M_{\\mathrm{Ni},0} = 0.600\\,M_\\odot\\) of newly synthesized \\(^{56}\\mathrm{Ni}\\):</p>
<p>$$ ^{56}\\mathrm{Ni} \\xrightarrow{\\tau_{\\mathrm{Ni}} = 8.80\\ \\mathrm{d}} {}^{56}\\mathrm{Co} \\xrightarrow{\\tau_{\\mathrm{Co}} = 111.3\\ \\mathrm{d}} {}^{56}\\mathrm{Fe} \\text{ (stable)}, $$</p>
<p>where \\(\\tau_{\\mathrm{Ni}}\\) and \\(\\tau_{\\mathrm{Co}}\\) are the exponential mean lifetimes (\\(\\tau = t_{1/2}/\\ln 2\\)). Each \\(^{56}\\mathrm{Ni}\\) decay deposits thermalized \\(\\gamma\\)-ray energy \\(Q_{\\mathrm{Ni}} = 1.75\\ \\mathrm{MeV}\\), and each \\(^{56}\\mathrm{Co}\\) decay deposits \\(Q_{\\mathrm{Co}} = 3.73\\ \\mathrm{MeV}\\) (neutrino energy escapes freely). Take the mass of an \\(A = 56\\) nucleus to be \\(m_{56} = 56\\,m_u\\).</p>
<img src="assets/img/figures/potd/potd_2027_01_05_desc.svg" alt="POTD Day 79 — Homologous Type Ia Ejecta and Radioactive Photon Diffusion" class="user-diagram" onclick="window.openImageModal(this)">
<ol type="a" style="padding-left: 20px; line-height: 1.8;">
    <li>Solve the coupled Bateman decay equations \\(\\dfrac{dN_{\\mathrm{Ni}}}{dt} = -\\dfrac{N_{\\mathrm{Ni}}}{\\tau_{\\mathrm{Ni}}}\\) and \\(\\dfrac{dN_{\\mathrm{Co}}}{dt} = \\dfrac{N_{\\mathrm{Ni}}}{\\tau_{\\mathrm{Ni}}} - \\dfrac{N_{\\mathrm{Co}}}{\\tau_{\\mathrm{Co}}}\\) subject to \\(N_{\\mathrm{Ni}}(0) = N_0\\) and \\(N_{\\mathrm{Co}}(0) = 0\\). Find the time \\(t_{\\mathrm{Co,max}}\\) (in days) at which the \\(^{56}\\mathrm{Co}\\) population peaks, and write an explicit expression for the total instantaneous radioactive heating power \\(L_{\\mathrm{rad}}(t)\\) assuming full \\(\\gamma\\)-ray trapping. <em>(2.5 points)</em></li>
    <li>Inside a uniform spherical ejecta cloud of density \\(\\rho(t) = \\dfrac{3M_{\\mathrm{ej}}}{4\\pi R^3}\\) and photon mean free path \\(\\ell_{\\mathrm{mfp}} = (\\kappa\\rho)^{-1}\\), optical photons escape on the random-walk diffusion timescale \\(t_{\\mathrm{diff}}(t) \\simeq \\dfrac{R^2}{c\\,\\ell_{\\mathrm{mfp}}} = \\dfrac{\\kappa\\rho R^2}{c}\\). Setting \\(t_{\\mathrm{diff}}(t_{\\mathrm{peak}}) = t_{\\mathrm{peak}}\\), derive the characteristic light-curve peak timescale \\(t_{\\mathrm{peak}}\\) in terms of \\(\\kappa, M_{\\mathrm{ej}}, c\\), and \\(v_{\\mathrm{ej}}\\), and evaluate \\(t_{\\mathrm{peak}}\\) (in days). <em>(2.5 points)</em></li>
    <li>According to <strong>Arnett's Rule</strong>, at maximum light the emerging bolometric luminosity equals the instantaneous radioactive energy deposition rate: \\(L_{\\mathrm{peak}} \\simeq L_{\\mathrm{rad}}(t_{\\mathrm{peak}})\\). Compute \\(L_{\\mathrm{peak}}\\) (in \\(\\mathrm{W}\\) and \\(L_\\odot\\)) and the peak bolometric absolute magnitude \\(M_{\\mathrm{bol,peak}}\\) (given \\(M_{\\mathrm{bol},\\odot} = 4.74\\)). <em>(2.5 points)</em></li>
    <li>In the late-time cobalt-dominated regime (\\(t \\gg \\tau_{\\mathrm{Ni}}\\), assuming complete \\(\\gamma\\)-ray trapping), show that \\(L_{\\mathrm{rad}}(t) \\propto e^{-t/\\tau_{\\mathrm{Co}}}\\) and derive the exact bolometric magnitude decline rate \\(\\dfrac{dM_{\\mathrm{bol}}}{dt}\\) (in \\(\\mathrm{mag\\,day^{-1}}\\)). Briefly explain physically why observed Type Ia light curves decline faster than this theoretical rate at \\(t \\gtrsim 80\\text{–}100\\ \\text{days}\\). <em>(2.5 points)</em></li>
</ol>
<p><strong>Constants:</strong> \\(c = 2.99792 \\times 10^8\\ \\mathrm{m\\,s^{-1}}\\), \\(M_\\odot = 1.98847 \\times 10^{30}\\ \\mathrm{kg}\\), \\(L_\\odot = 3.828 \\times 10^{26}\\ \\mathrm{W}\\), \\(m_u = 1.66054 \\times 10^{-27}\\ \\mathrm{kg}\\), \\(1\\ \\mathrm{MeV} = 1.60218 \\times 10^{-13}\\ \\mathrm{J}\\), \\(1\\ \\text{day} = 86{,}400\\ \\mathrm{s}\\).</p>`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 16px;">Concept: Coupled Bateman radioactive decay equations, photon random-walk diffusion in homologous supernova ejecta, Arnett's Rule for Type Ia peak luminosity, and the canonical \\(^{56}\\mathrm{Co}\\) exponential light-curve tail.</p>

<img src="assets/img/figures/potd/potd_2027_01_05_sol.svg" alt="POTD Day 79 Solution — Bateman Abundances and Arnett Bolometric Light Curve" class="user-diagram" onclick="window.openImageModal(this)">

<p><strong>(a) Bateman Decay Solutions, \\(^{56}\\mathrm{Co}\\) Peak Time &amp; Heating Power (2.5 points):</strong><br>
Integrating the parent equation directly gives \\(N_{\\mathrm{Ni}}(t) = N_0 e^{-t/\\tau_{\\mathrm{Ni}}}\\). Substituting this into the daughter equation yields a first-order linear ODE:</p>
<p>$$ \\frac{dN_{\\mathrm{Co}}}{dt} + \\frac{N_{\\mathrm{Co}}}{\\tau_{\\mathrm{Co}}} = \\frac{N_0}{\\tau_{\\mathrm{Ni}}} e^{-t/\\tau_{\\mathrm{Ni}}} $$</p>
<p>Multiplying by the integrating factor \\(e^{t/\\tau_{\\mathrm{Co}}}\\) and integrating from \\(0\\) to \\(t\\) with \\(N_{\\mathrm{Co}}(0) = 0\\):</p>
<p>$$ N_{\\mathrm{Co}}(t)\\,e^{t/\\tau_{\\mathrm{Co}}} = \\frac{N_0}{\\tau_{\\mathrm{Ni}}} \\int_0^t e^{(1/\\tau_{\\mathrm{Co}} - 1/\\tau_{\\mathrm{Ni}})t'}\\,dt' \\implies \\mathbf{N_{\\mathrm{Co}}(t) = N_0\\,\\frac{\\tau_{\\mathrm{Co}}}{\\tau_{\\mathrm{Co}} - \\tau_{\\mathrm{Ni}}}\\left(e^{-t/\\tau_{\\mathrm{Co}}} - e^{-t/\\tau_{\\mathrm{Ni}}}\\right)} $$</p>
<p>Setting \\(dN_{\\mathrm{Co}}/dt = 0\\) gives \\(\\frac{1}{\\tau_{\\mathrm{Co}}} e^{-t/\\tau_{\\mathrm{Co}}} = \\frac{1}{\\tau_{\\mathrm{Ni}}} e^{-t/\\tau_{\\mathrm{Ni}}}\\), so the \\(^{56}\\mathrm{Co}\\) abundance peaks at:</p>
<p>$$ t_{\\mathrm{Co,max}} = \\frac{\\tau_{\\mathrm{Ni}}\\,\\tau_{\\mathrm{Co}}}{\\tau_{\\mathrm{Co}} - \\tau_{\\mathrm{Ni}}}\\ln\\!\\left(\\frac{\\tau_{\\mathrm{Co}}}{\\tau_{\\mathrm{Ni}}}\\right) = \\frac{(8.80)(111.3)}{111.3 - 8.80}\\ln\\!\\left(\\frac{111.3}{8.80}\\right) = (9.5556)(2.5375) = \\mathbf{24.2\\ \\text{days}} \\quad (24.25\\ \\text{days}) $$</p>
<p>Under complete \\(\\gamma\\)-ray trapping, the instantaneous radioactive heating luminosity is the sum of the two decay rates weighted by their thermalized energies per decay:</p>
<p>$$ \\mathbf{L_{\\mathrm{rad}}(t) = Q_{\\mathrm{Ni}}\\,\\frac{N_{\\mathrm{Ni}}(t)}{\\tau_{\\mathrm{Ni}}} + Q_{\\mathrm{Co}}\\,\\frac{N_{\\mathrm{Co}}(t)}{\\tau_{\\mathrm{Co}}} = M_{\\mathrm{Ni},0}\\left[\\varepsilon_{\\mathrm{Ni}}\\,e^{-t/\\tau_{\\mathrm{Ni}}} + \\varepsilon_{\\mathrm{Co}}\\,\\frac{\\tau_{\\mathrm{Co}}}{\\tau_{\\mathrm{Co}} - \\tau_{\\mathrm{Ni}}}\\left(e^{-t/\\tau_{\\mathrm{Co}}} - e^{-t/\\tau_{\\mathrm{Ni}}}\\right)\\right]} $$</p>
<p>where \\(\\varepsilon_{\\mathrm{Ni}} = Q_{\\mathrm{Ni}} / (56\\,m_u\\,\\tau_{\\mathrm{Ni}})\\) and \\(\\varepsilon_{\\mathrm{Co}} = Q_{\\mathrm{Co}} / (56\\,m_u\\,\\tau_{\\mathrm{Co}})\\) are the specific heating rates per unit mass.</p>

<p><strong>(b) Photon Diffusion Peak Timescale (2.5 points):</strong><br>
Substituting \\(\\rho(t) = \\dfrac{3M_{\\mathrm{ej}}}{4\\pi R^3}\\) and \\(R(t) = v_{\\mathrm{ej}}\\,t\\) into the random-walk diffusion time:</p>
<p>$$ t_{\\mathrm{diff}}(t) = \\frac{\\kappa\\rho R^2}{c} = \\frac{3\\kappa M_{\\mathrm{ej}}}{4\\pi c R(t)} = \\frac{3\\kappa M_{\\mathrm{ej}}}{4\\pi c v_{\\mathrm{ej}}\\,t} $$</p>
<p>Because \\(t_{\\mathrm{diff}} \\propto t^{-1}\\) drops while the expansion age \\(t\\) grows, trapped radiation breaks out efficiently around \\(t_{\\mathrm{diff}}(t_{\\mathrm{peak}}) = t_{\\mathrm{peak}}\\):</p>
<p>$$ \\mathbf{t_{\\mathrm{peak}} = \\sqrt{\\frac{3\\kappa M_{\\mathrm{ej}}}{4\\pi c v_{\\mathrm{ej}}}}} $$</p>
<p>Substituting \\(\\kappa = 0.0100\\ \\mathrm{m^2\\,kg^{-1}}\\), \\(M_{\\mathrm{ej}} = 1.40(1.98847 \\times 10^{30}) = 2.7839 \\times 10^{30}\\ \\mathrm{kg}\\), and \\(v_{\\mathrm{ej}} = 1.00 \\times 10^7\\ \\mathrm{m\\,s^{-1}}\\):</p>
<p>$$ t_{\\mathrm{peak}} = \\sqrt{\\frac{3(0.0100)(2.7839 \\times 10^{30})}{4\\pi(2.99792 \\times 10^8)(1.00 \\times 10^7)}} = 1.4889 \\times 10^6\\ \\mathrm{s} = \\mathbf{17.2\\ \\text{days}} $$</p>

<p><strong>(c) Arnett Peak Bolometric Luminosity &amp; Absolute Magnitude (2.5 points):</strong><br>
First evaluate the initial number of \\(^{56}\\mathrm{Ni}\\) nuclei and specific heating rates with \\(m_{56} = 56(1.66054 \\times 10^{-27}) = 9.2990 \\times 10^{-26}\\ \\mathrm{kg}\\) and \\(M_{\\mathrm{Ni},0} = 1.1931 \\times 10^{30}\\ \\mathrm{kg}\\):</p>
<p>$$ \\varepsilon_{\\mathrm{Ni}} = \\frac{1.75 \\times 1.60218 \\times 10^{-13}}{(9.2990 \\times 10^{-26})(8.80 \\times 86{,}400)} = 3.966 \\times 10^6\\ \\mathrm{W\\,kg^{-1}}, \\qquad \\varepsilon_{\\mathrm{Co}} = \\frac{3.73 \\times 1.60218 \\times 10^{-13}}{(9.2990 \\times 10^{-26})(111.3 \\times 86{,}400)} = 6.683 \\times 10^5\\ \\mathrm{W\\,kg^{-1}} $$</p>
<p>At \\(t_{\\mathrm{peak}} = 17.233\\ \\text{days}\\), the nuclide fractions are \\(f_{\\mathrm{Ni}} = e^{-17.233/8.80} = 0.1411\\) and \\(f_{\\mathrm{Co}} = \\frac{111.3}{102.5}(e^{-17.233/111.3} - 0.1411) = 0.7769\\). Hence:</p>
<p>$$ L_{\\mathrm{Ni}}(t_{\\mathrm{peak}}) = (1.1931 \\times 10^{30})(3.9657 \\times 10^6)(0.1411) = 6.676 \\times 10^{35}\\ \\mathrm{W} $$</p>
<p>$$ L_{\\mathrm{Co}}(t_{\\mathrm{peak}}) = (1.1931 \\times 10^{30})(6.6830 \\times 10^5)(0.7769) = 6.194 \\times 10^{35}\\ \\mathrm{W} $$</p>
<p>$$ L_{\\mathrm{peak}} = L_{\\mathrm{Ni}} + L_{\\mathrm{Co}} = \\mathbf{1.29 \\times 10^{36}\\ \\mathrm{W}} = \\mathbf{3.36 \\times 10^9\\,L_\\odot} $$</p>
<p>The corresponding peak bolometric absolute magnitude is:</p>
<p>$$ M_{\\mathrm{bol,peak}} = M_{\\mathrm{bol},\\odot} - 2.5\\log_{10}\\!\\left(\\frac{L_{\\mathrm{peak}}}{L_\\odot}\\right) = 4.74 - 2.5\\log_{10}(3.362 \\times 10^9) = 4.74 - 23.82 = \\mathbf{-19.08\\ \\mathrm{mag}} $$</p>

<p><strong>(d) Late-Time \\(^{56}\\mathrm{Co}\\) Magnitude Decline Rate &amp; \\(\\gamma\\)-Ray Escape (2.5 points):</strong><br>
For \\(t \\gg \\tau_{\\mathrm{Ni}} = 8.80\\ \\text{days}\\), \\(e^{-t/\\tau_{\\mathrm{Ni}}} \\to 0\\), so \\(L_{\\mathrm{rad}}(t)\\) approaches the pure cobalt exponential tail \\(L_{\\mathrm{rad}}(t) \\simeq L_c\\,e^{-t/\\tau_{\\mathrm{Co}}}\\). Differentiating Pogson's relation \\(M_{\\mathrm{bol}}(t) = \\mathrm{const} - 2.5\\log_{10} L_{\\mathrm{rad}}(t) = \\mathrm{const} + \\frac{2.5}{\\ln 10}\\frac{t}{\\tau_{\\mathrm{Co}}}\\):</p>
<p>$$ \\frac{dM_{\\mathrm{bol}}}{dt} = \\frac{2.5}{(\\ln 10)\\,\\tau_{\\mathrm{Co}}} = \\frac{2.5}{(2.30259)(111.3\\ \\text{days})} = \\mathbf{0.00976\\ \\mathrm{mag\\,day^{-1}}} \\quad (0.976\\ \\mathrm{mag\\ per\\ 100\\ days}) $$</p>
<p>In real Type Ia supernovae, the ejecta column density falls rapidly as \\(\\Sigma \\propto \\rho R \\propto R^{-2} \\propto t^{-2}\\), causing the \\(\\gamma\\)-ray optical depth \\(\\tau_\\gamma = \\kappa_\\gamma \\rho R = \\frac{3\\kappa_\\gamma M_{\\mathrm{ej}}}{4\\pi v_{\\mathrm{ej}}^2 t^2}\\) to drop below unity around \\(t \\sim 50\\text{–}60\\ \\text{days}\\) (for Compton \\(\\gamma\\)-ray opacity \\(\\kappa_\\gamma \\approx 0.003\\ \\mathrm{m^2\\,kg^{-1}}\\)). Consequently, an ever-larger fraction of \\(^{56}\\mathrm{Co}\\) \\(\\gamma\\)-rays escapes directly without heating the ejecta, making the observed optical/bolometric light curve fade significantly faster than \\(0.00976\\ \\mathrm{mag\\,day^{-1}}\\) after \\(\\sim 80\\text{–}100\\ \\text{days}\\).</p>`
    },

    // Day 80 — 06.01.2027 (2027-W01)
    "2027-01-06": {
        type: "potd",
        date: "2027-01-06",
        startDate: "2027-01-06",
        endDate: "2027-01-06",
        isoWeek: "2027-W01",
        monthKey: "2027-01",
        uniqueId: "potd_2027_01_06",
        dayNumber: 80,
        scheduledDate: "06.01.2027",
        points: 10.0,
        title: "Epicyclic Oscillations, Guiding-Center Ellipses, and Lindblad Resonances in a Galactic Disk",
        author: "Matei",
        module: "T10 · Galactic Structure & Dynamics",
        difficultyClass: "hard",
        difficultyText: "7.0 / 10.0",
        description: `<p>A star orbits in the midplane (\\(z = 0\\)) of an axisymmetric galactic gravitational potential \\(\\Phi(R)\\), where circular orbits obey \\(R\\,\\Omega^2(R) = \\dfrac{d\\Phi}{dR}\\) and have circular speed \\(v_c(R) = R\\,\\Omega(R)\\) (take galactic rotation to be counterclockwise, \\(\\Omega \\gt 0\\)). Consider a nearly circular orbit with conserved specific angular momentum \\(L_z = R^2\\dot{\\phi} = R_g^2\\Omega_g\\), where \\(R_g\\) is its guiding-center radius and \\(\\Omega_g \\equiv \\Omega(R_g)\\). Define the small radial and co-rotating azimuthal displacements \\(x(t) \\equiv R(t) - R_g\\) (\\(|x| \\ll R_g\\)) and \\(y(t) \\equiv R_g[\\phi(t) - \\Omega_g t]\\).</p>
<img src="assets/img/figures/potd/potd_2027_01_06_desc.svg" alt="POTD Day 80 — Galactic Guiding Center and Perturbed Disk Orbit Coordinates" class="user-diagram" onclick="window.openImageModal(this)">
<ol type="a" style="padding-left: 20px; line-height: 1.8;">
    <li>Writing the radial equation of motion as \\(\\ddot{R} = -\\dfrac{d\\Phi_{\\mathrm{eff}}}{dR}\\) with effective potential \\(\\Phi_{\\mathrm{eff}}(R) = \\Phi(R) + \\dfrac{L_z^2}{2R^2}\\), expand \\(\\Phi_{\\mathrm{eff}}(R)\\) to second order around \\(R = R_g\\) to prove that \\(x(t)\\) executes simple harmonic motion \\(\\ddot{x} + \\kappa^2 x = 0\\) with <strong>epicyclic frequency</strong>
    $$ \\kappa^2(R_g) = R_g\\left.\\frac{d\\Omega^2}{dR}\\right|_{R_g} + 4\\Omega_g^2. $$
    Evaluate the exact ratio \\(\\kappa / \\Omega\\) for (i) a Keplerian point-mass potential (\\(v_c \\propto R^{-1/2}\\)), (ii) a flat rotation curve (\\(v_c = \\mathrm{const}\\)), and (iii) a uniform-density solid-body core (\\(v_c \\propto R\\)). <em>(2.5 points)</em></li>
    <li>For a radial oscillation \\(x(t) = X_0\\cos(\\kappa t)\\), linearize \\(\\dot{\\phi} = L_z / R^2\\) to first order in \\(x / R_g\\) and integrate (with zero mean azimuthal drift) to derive \\(y(t)\\). Prove that in the co-rotating guiding-center frame the star traces a <strong>retrograde</strong> ellipse (clockwise opposite to galactic rotation) with semi-axis ratio \\(Y_0 / X_0 = 2\\Omega_g / \\kappa\\), and evaluate \\(Y_0 / X_0\\) for a flat rotation curve. <em>(2.5 points)</em></li>
    <li>In the Milky Way solar neighborhood (\\(R_0 = 8.20\\ \\mathrm{kpc}\\), locally flat rotation curve \\(v_c = 230\\ \\mathrm{km\\,s^{-1}}\\)), a disk star crosses \\(R_g = R_0\\) with outward radial velocity \\(u_0 = 32.0\\ \\mathrm{km\\,s^{-1}}\\) and circular azimuthal speed \\(v_\\phi = v_c\\). Compute \\(\\Omega_0\\) and \\(\\kappa_0\\) (in \\(\\mathrm{km\\,s^{-1}\\,kpc^{-1}}\\) and \\(\\mathrm{Myr}^{-1}\\)), the azimuthal and radial periods \\(P_\\Omega = 2\\pi/\\Omega_0\\) and \\(P_\\kappa = 2\\pi/\\kappa_0\\) (in \\(\\mathrm{Myr}\\)), the epicyclic semi-axes \\(X_0\\) and \\(Y_0\\) (in \\(\\mathrm{kpc}\\)), and the azimuthal advance angle \\(\\Delta\\phi_{\\mathrm{per}} = \\Omega_0 P_\\kappa\\) (in degrees) between successive pericenters. Explain why galactic orbits form open rosettes rather than closed ellipses. <em>(2.5 points)</em></li>
    <li>A rigid two-armed (\\(m = 2\\)) spiral density wave rotates across the flat-rotation-curve disk (\\(v_c = 230\\ \\mathrm{km\\,s^{-1}}\\)) at constant pattern speed \\(\\Omega_p = 25.0\\ \\mathrm{km\\,s^{-1}\\,kpc^{-1}}\\). Resonances occur at Corotation (CR: \\(\\Omega = \\Omega_p\\)) and at the Inner and Outer Lindblad Resonances (ILR/OLR: \\(m[\\Omega(R) - \\Omega_p] = \\pm\\kappa(R)\\)). Derive closed-form expressions for \\(R_{\\mathrm{ILR}}\\), \\(R_{\\mathrm{CR}}\\), and \\(R_{\\mathrm{OLR}}\\) in terms of \\(v_c\\) and \\(\\Omega_p\\), compute all three radii (in \\(\\mathrm{kpc}\\)), and state where the Sun (\\(R_0 = 8.20\\ \\mathrm{kpc}\\)) lies relative to these resonances. <em>(2.5 points)</em></li>
</ol>
<p><strong>Constants:</strong> \\(1\\ \\mathrm{kpc} = 3.08568 \\times 10^{19}\\ \\mathrm{m}\\), \\(1\\ \\mathrm{Myr} = 3.15576 \\times 10^{13}\\ \\mathrm{s}\\).</p>`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 16px;">Concept: Epicyclic radial stability in axisymmetric galactic potentials, retrograde guiding-center ellipses, open rosette orbits in flat halos, and Lindblad resonances of spiral density waves.</p>

<img src="assets/img/figures/potd/potd_2027_01_06_sol.svg" alt="POTD Day 80 Solution — Galactic Rosette Orbit, Retrograde Epicycle and Lindblad Resonances" class="user-diagram" onclick="window.openImageModal(this)">

<p><strong>(a) Epicyclic Frequency \\(\\kappa\\) &amp; Canonical Potentials (2.5 points):</strong><br>
Differentiating the effective potential \\(\\Phi_{\\mathrm{eff}}(R) = \\Phi(R) + \\dfrac{L_z^2}{2R^2}\\) twice with respect to \\(R\\):</p>
<p>$$ \\frac{d\\Phi_{\\mathrm{eff}}}{dR} = \\frac{d\\Phi}{dR} - \\frac{L_z^2}{R^3} = R\\,\\Omega^2(R) - \\frac{L_z^2}{R^3} $$</p>
<p>At the guiding radius \\(R = R_g\\), \\(L_z = R_g^2\\Omega_g\\) makes \\(\\left.\\dfrac{d\\Phi_{\\mathrm{eff}}}{dR}\\right|_{R_g} = 0\\) identically. Taking the second derivative at \\(R = R_g\\):</p>
<p>$$ \\left.\\frac{d^2\\Phi_{\\mathrm{eff}}}{dR^2}\\right|_{R_g} = \\left.\\frac{d}{dR}\\left(R\\,\\Omega^2(R)\\right)\\right|_{R_g} + \\frac{3 L_z^2}{R_g^4} = \\Omega_g^2 + R_g\\left.\\frac{d\\Omega^2}{dR}\\right|_{R_g} + 3\\Omega_g^2 = R_g\\left.\\frac{d\\Omega^2}{dR}\\right|_{R_g} + 4\\Omega_g^2 $$</p>
<p>Expanding \\(\\Phi_{\\mathrm{eff}}(R_g + x) \\simeq \\Phi_{\\mathrm{eff}}(R_g) + \\frac{1}{2}\\kappa^2 x^2\\) yields \\(\\ddot{x} = -d\\Phi_{\\mathrm{eff}}/dx = -\\kappa^2 x\\), proving simple harmonic motion with \\(\\mathbf{\\kappa^2(R_g) = R_g(d\\Omega^2/dR)|_{R_g} + 4\\Omega_g^2}\\). For a power-law rotation curve \\(v_c \\propto R^\\alpha\\), \\(\\Omega^2 \\propto R^{2\\alpha - 2}\\), giving \\(R(d\\Omega^2/dR) = (2\\alpha - 2)\\Omega^2\\) and \\(\\kappa/\\Omega = \\sqrt{2\\alpha + 2}\\):</p>
<ul style="padding-left: 20px; line-height: 1.8;">
    <li><strong>(i) Keplerian (\\(\\alpha = -1/2\\)):</strong> \\(\\kappa / \\Omega = \\mathbf{1}\\) (radial and azimuthal frequencies match exactly, closing every ellipse).</li>
    <li><strong>(ii) Flat rotation curve (\\(\\alpha = 0\\)):</strong> \\(\\kappa / \\Omega = \\mathbf{\\sqrt{2}} \\approx 1.414\\).</li>
    <li><strong>(iii) Solid-body core (\\(\\alpha = +1\\)):</strong> \\(\\kappa / \\Omega = \\mathbf{2}\\) (harmonic oscillator closing in a centered ellipse with two radial cycles per orbit).</li>
</ul>

<p><strong>(b) Retrograde Guiding-Center Epicycle &amp; Axis Ratio (2.5 points):</strong><br>
Expanding \\(\\dot{\\phi} = L_z / R^2 = R_g^2\\Omega_g / (R_g + x)^2\\) to first order in \\(x / R_g\\):</p>
<p>$$ \\dot{\\phi} \\simeq \\Omega_g\\left(1 - \\frac{2x}{R_g}\\right) \\implies \\dot{y} = R_g(\\dot{\\phi} - \\Omega_g) = -2\\Omega_g\\,x(t) = -2\\Omega_g X_0\\cos(\\kappa t) $$</p>
<p>Integrating with zero mean azimuthal offset (\\(\\langle y \\rangle = 0\\)):</p>
<p>$$ \\mathbf{y(t) = -\\frac{2\\Omega_g}{\\kappa}\\,X_0\\sin(\\kappa t) = -Y_0\\sin(\\kappa t)}, \\qquad \\frac{x^2}{X_0^2} + \\frac{y^2}{Y_0^2} = 1, \\qquad \\mathbf{\\frac{Y_0}{X_0} = \\frac{2\\Omega_g}{\\kappa}} $$</p>
<p>In the local right-handed frame (\\(+x\\) radially outward, \\(+y\\) along counterclockwise galactic rotation), as \\(\\kappa t\\) advances from \\(0\\) to \\(\\pi/2\\), the star moves from \\((+X_0, 0)\\) to \\((0, -Y_0)\\)—clockwise around the guiding center, i.e., <strong>retrograde</strong> (angular momentum conservation makes the star lag behind the guiding center when outside \\(R_g\\) and surge ahead when inside \\(R_g\\)). For a flat rotation curve (\\(\\kappa = \\sqrt{2}\\,\\Omega_g\\)), the axis ratio is \\(\\mathbf{Y_0 / X_0 = \\sqrt{2}} \\approx 1.414\\).</p>

<p><strong>(c) Solar-Neighborhood Epicyclic Parameters &amp; Rosette Advance (2.5 points):</strong><br>
Using the unit conversion \\(1\\ \\mathrm{km\\,s^{-1}\\,kpc^{-1}} = \\frac{10^3\\ \\mathrm{m\\,s^{-1}}}{3.08568 \\times 10^{19}\\ \\mathrm{m}} \\times 3.15576 \\times 10^{13}\\ \\mathrm{s\\,Myr^{-1}} = 1.02271 \\times 10^{-3}\\ \\mathrm{Myr}^{-1}\\):</p>
<p>$$ \\Omega_0 = \\frac{v_c}{R_0} = \\frac{230}{8.20} = \\mathbf{28.05\\ \\mathrm{km\\,s^{-1}\\,kpc^{-1}}} = \\mathbf{0.02869\\ \\mathrm{Myr}^{-1}} \\implies P_\\Omega = \\frac{2\\pi}{\\Omega_0} = \\mathbf{219\\ \\mathrm{Myr}} $$</p>
<p>$$ \\kappa_0 = \\sqrt{2}\\,\\Omega_0 = \\mathbf{39.67\\ \\mathrm{km\\,s^{-1}\\,kpc^{-1}}} = \\mathbf{0.04057\\ \\mathrm{Myr}^{-1}} \\implies P_\\kappa = \\frac{2\\pi}{\\kappa_0} = \\mathbf{155\\ \\mathrm{Myr}} $$</p>
<p>Since the star crosses \\(R = R_0\\) (\\(x = 0\\)) with radial speed \\(\\dot{x} = u_0 = 32.0\\ \\mathrm{km\\,s^{-1}}\\), its radial oscillation is \\(x(t) = X_0\\sin(\\kappa_0 t)\\) with amplitudes:</p>
<p>$$ X_0 = \\frac{u_0}{\\kappa_0} = \\frac{32.0\\ \\mathrm{km\\,s^{-1}}}{39.667\\ \\mathrm{km\\,s^{-1}\\,kpc^{-1}}} = \\mathbf{0.807\\ \\mathrm{kpc}}, \\qquad Y_0 = \\sqrt{2}\\,X_0 = \\mathbf{1.14\\ \\mathrm{kpc}} $$</p>
<p>Between successive pericenters (one radial period \\(P_\\kappa\\)), the guiding center advances in azimuth by:</p>
<p>$$ \\Delta\\phi_{\\mathrm{per}} = \\Omega_0 P_\\kappa = 2\\pi\\,\\frac{\\Omega_0}{\\kappa_0} = \\sqrt{2}\\,\\pi\\ \\mathrm{rad} = \\mathbf{254.6^\\circ} $$</p>
<p>Because \\(\\kappa_0 / \\Omega_0 = \\sqrt{2}\\) is irrational (incommensurable with \\(1\\)), the star reaches pericenter \\(105.4^\\circ\\) short of a full \\(360^\\circ\\) revolution and never retraces its path, filling an open annular <strong>rosette</strong> between \\(R \\approx R_0 - X_0\\) and \\(R_0 + X_0\\).</p>

<p><strong>(d) Two-Armed Spiral Lindblad Resonances (2.5 points):</strong><br>
In a flat-rotation-curve disk, \\(\\Omega(R) = v_c / R\\) and \\(\\kappa(R) = \\sqrt{2}\\,v_c / R\\). Solving the resonance conditions for \\(m = 2\\):</p>
<ul style="padding-left: 20px; line-height: 1.8;">
    <li><strong>Corotation (\\(\\Omega = \\Omega_p\\)):</strong>
    $$ R_{\\mathrm{CR}} = \\frac{v_c}{\\Omega_p} = \\frac{230}{25.0} = \\mathbf{9.20\\ \\mathrm{kpc}} $$</li>
    <li><strong>Inner Lindblad Resonance (\\(\\Omega - \\kappa/2 = \\Omega_p\\)):</strong>
    $$ R_{\\mathrm{ILR}} = \\left(1 - \\frac{\\sqrt{2}}{2}\\right)\\frac{v_c}{\\Omega_p} = (0.29289)(9.20) = \\mathbf{2.69\\ \\mathrm{kpc}} $$</li>
    <li><strong>Outer Lindblad Resonance (\\(\\Omega + \\kappa/2 = \\Omega_p\\)):</strong>
    $$ R_{\\mathrm{OLR}} = \\left(1 + \\frac{\\sqrt{2}}{2}\\right)\\frac{v_c}{\\Omega_p} = (1.70711)(9.20) = \\mathbf{15.7\\ \\mathrm{kpc}} $$</li>
</ul>
<p>Since \\(R_{\\mathrm{ILR}} = 2.69\\ \\mathrm{kpc} \\lt R_0 = 8.20\\ \\mathrm{kpc} \\lt R_{\\mathrm{CR}} = 9.20\\ \\mathrm{kpc} \\lt R_{\\mathrm{OLR}} = 15.7\\ \\mathrm{kpc}\\), the Sun sits cleanly inside the <strong>inner spiral-wave propagation zone</strong> (between the ILR and just inside Corotation), where stars overtake the spiral pattern from behind (\\(\\Omega_0 \\gt \\Omega_p\\)).</p>`
    },

    // Day 81 — 07.01.2027 (2027-W01)
    "2027-01-07": {
        type: "potd",
        date: "2027-01-07",
        startDate: "2027-01-07",
        endDate: "2027-01-07",
        isoWeek: "2027-W01",
        monthKey: "2027-01",
        uniqueId: "potd_2027_01_07",
        dayNumber: 81,
        scheduledDate: "07.01.2027",
        points: 15.0,
        title: "Lost Beneath the Stars",
        author: "Albert",
        module: "T1 · Positional Astronomy & Celestial Coordinates",
        difficultyClass: "hard",
        difficultyText: "7.2 / 10.0",
        description: `<p>Albert and Alex are sleeping aboard a train taking them to a secret meeting somewhere in Europe. They wake up abruptly when the train derails. Fortunately, both escape unharmed, but they have no idea where they are. Their phones have no signal, and the train's navigation system is damaged.</p>
<p>It is shortly after midnight. Fortunately, Albert has brought his astronomical observation kit, which includes a sextant, a star atlas and a wristwatch synchronized to UTC.</p>
<p>Realizing that they can use the night sky to determine their location, they identify three bright stars and measure their altitudes above the astronomical horizon.</p>
<p>At precisely <strong>00:00:00 UTC on November 15, 2026</strong>, they record the following observations.</p>

<p style="margin-top: 16px;"><strong>Astronomical data</strong></p>

<p><strong>1. Equatorial coordinates of the stars</strong><br>
The following coordinates are referred to the equator and equinox of the observation date.</p>
<table style="width:100%; border-collapse:collapse; margin-top:10px; margin-bottom:14px; font-family:var(--font-mono); font-size:0.82rem;">
    <thead>
        <tr style="border-bottom:1px solid var(--border-light); color:var(--accent-blue); text-align:left;">
            <th style="padding:8px;">Star</th>
            <th style="padding:8px;">Right Ascension</th>
            <th style="padding:8px;">Declination</th>
        </tr>
    </thead>
    <tbody>
        <tr style="border-bottom:1px solid var(--border-subtle);"><td style="padding:8px;">Aldebaran</td><td style="padding:8px;">\\(04^{\\mathrm h}37^{\\mathrm m}28^{\\mathrm s}\\)</td><td style="padding:8px;">\\(+16^\\circ33'45''\\)</td></tr>
        <tr style="border-bottom:1px solid var(--border-subtle);"><td style="padding:8px;">Sirius</td><td style="padding:8px;">\\(06^{\\mathrm h}46^{\\mathrm m}21^{\\mathrm s}\\)</td><td style="padding:8px;">\\(-16^\\circ44'45''\\)</td></tr>
        <tr><td style="padding:8px;">Mirfak</td><td style="padding:8px;">\\(03^{\\mathrm h}26^{\\mathrm m}15^{\\mathrm s}\\)</td><td style="padding:8px;">\\(+49^\\circ57'17''\\)</td></tr>
    </tbody>
</table>

<p><strong>2. Measured altitudes</strong></p>
<table style="width:100%; border-collapse:collapse; margin-top:10px; margin-bottom:14px; font-family:var(--font-mono); font-size:0.82rem;">
    <thead>
        <tr style="border-bottom:1px solid var(--border-light); color:var(--accent-blue); text-align:left;">
            <th style="padding:8px;">Star</th>
            <th style="padding:8px;">Measured altitude</th>
        </tr>
    </thead>
    <tbody>
        <tr style="border-bottom:1px solid var(--border-subtle);"><td style="padding:8px;">Aldebaran</td><td style="padding:8px;">\\(59^\\circ48'\\)</td></tr>
        <tr style="border-bottom:1px solid var(--border-subtle);"><td style="padding:8px;">Sirius</td><td style="padding:8px;">\\(24^\\circ40'\\)</td></tr>
        <tr><td style="padding:8px;">Mirfak</td><td style="padding:8px;">\\(70^\\circ42'\\)</td></tr>
    </tbody>
</table>
<p>All altitudes have been corrected for atmospheric refraction. Measurement errors can be neglected.</p>

<p><strong>3. Additional information</strong><br>
An extract from the astronomical almanac gives the Greenwich Mean Sidereal Time at the instant of observation:</p>
<p>$$ \\mathrm{GMST} = 03^{\\mathrm h}36^{\\mathrm m}23^{\\mathrm s}. $$</p>
<p>Recall that one hour of sidereal time corresponds to \\(15^\\circ\\) of longitude. Take east longitude as positive.</p>

<p><strong>4. Possible locations</strong><br>
Their railway map contains the following settlements:</p>
<table style="width:100%; border-collapse:collapse; margin-top:10px; margin-bottom:14px; font-family:var(--font-mono); font-size:0.82rem;">
    <thead>
        <tr style="border-bottom:1px solid var(--border-light); color:var(--accent-blue); text-align:left;">
            <th style="padding:8px;">Settlement</th>
            <th style="padding:8px;">Latitude</th>
            <th style="padding:8px;">Longitude</th>
        </tr>
    </thead>
    <tbody>
        <tr style="border-bottom:1px solid var(--border-subtle);"><td style="padding:8px;">Predeal</td><td style="padding:8px;">\\(45^\\circ30'\\,\\mathrm{N}\\)</td><td style="padding:8px;">\\(25^\\circ35'\\,\\mathrm{E}\\)</td></tr>
        <tr style="border-bottom:1px solid var(--border-subtle);"><td style="padding:8px;">Brașov</td><td style="padding:8px;">\\(45^\\circ39'\\,\\mathrm{N}\\)</td><td style="padding:8px;">\\(25^\\circ36'\\,\\mathrm{E}\\)</td></tr>
        <tr style="border-bottom:1px solid var(--border-subtle);"><td style="padding:8px;">Sinaia</td><td style="padding:8px;">\\(45^\\circ21'\\,\\mathrm{N}\\)</td><td style="padding:8px;">\\(25^\\circ33'\\,\\mathrm{E}\\)</td></tr>
        <tr style="border-bottom:1px solid var(--border-subtle);"><td style="padding:8px;">Ploiești</td><td style="padding:8px;">\\(44^\\circ56'\\,\\mathrm{N}\\)</td><td style="padding:8px;">\\(26^\\circ02'\\,\\mathrm{E}\\)</td></tr>
        <tr><td style="padding:8px;">Sfântu Gheorghe</td><td style="padding:8px;">\\(45^\\circ52'\\,\\mathrm{N}\\)</td><td style="padding:8px;">\\(25^\\circ47'\\,\\mathrm{E}\\)</td></tr>
    </tbody>
</table>

<img src="assets/img/figures/potd/potd_2027_01_07_desc.svg" alt="POTD Day 81 — Celestial Sphere Circles of Equal Altitude Setup" class="user-diagram" onclick="window.openImageModal(this)">

<p><strong>Questions</strong></p>
<ol type="a" style="padding-left: 20px; line-height: 1.8;">
    <li><strong>Celestial geometry (2 points):</strong> Explain why measuring the altitude of a star determines a circle of possible positions for the observer's zenith on the celestial sphere. What is the angular radius of this circle?</li>
    <li><strong>First position determination (5 points):</strong> Using only the observations of Aldebaran and Mirfak, determine the two possible equatorial positions (right ascension and declination) of the observer's zenith. Explain geometrically why two solutions exist.</li>
    <li><strong>Resolving the ambiguity (2 points):</strong> Determine which of the two solutions is correct using the observation of Sirius. Show quantitatively why the other solution must be rejected.</li>
    <li><strong>Geographic coordinates (4 points):</strong> Determine the geographical latitude and longitude of the train. Explain the relationship between the equatorial coordinates of the zenith and the observer's geographical coordinates.</li>
    <li><strong>Final discovery (2 points):</strong> Determine which settlement they are closest to.</li>
</ol>`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 16px;">Concept: Astronomical navigation via circles of equal altitude (Sumner circles), exact 3D unit-vector intersection on the celestial sphere, third-star ambiguity resolution, and converting zenith equatorial coordinates to geographic latitude and longitude.</p>

<img src="assets/img/figures/potd/potd_2027_01_07_sol.svg" alt="POTD Day 81 Solution — Equal-Altitude Circle Intersection & Predeal Geographic Fix" class="user-diagram" onclick="window.openImageModal(this)">

<p><strong>(a) Celestial Geometry — Circles of Equal Altitude (2 points):</strong><br>
The altitude \\(h\\) of a star above the astronomical horizon is the complement of its angular distance from the observer's zenith \\(Z\\), i.e., its <strong>zenith distance</strong>:</p>
<p>$$ z = 90^\\circ - h $$</p>
<p>On the unit celestial sphere, the locus of all points lying at a fixed great-circle angular distance \\(z\\) from a known star \\(S\\) (with unit vector \\(\\hat{\\mathbf{u}}_S\\), satisfying \\(\\hat{\\mathbf{u}}_Z \\cdot \\hat{\\mathbf{u}}_S = \\cos z = \\sin h\\)) is a <strong>small circle</strong> centered on \\(S\\) with angular radius <strong>\\(z = 90^\\circ - h\\)</strong> (a <em>circle of equal altitude</em>). Specifically:</p>
<p>$$ z_{\\mathrm{Ald}} = 90^\\circ - 59^\\circ48' = \\mathbf{30^\\circ12'}, \\qquad z_{\\mathrm{Mir}} = 90^\\circ - 70^\\circ42' = \\mathbf{19^\\circ18'}, \\qquad z_{\\mathrm{Sir}} = 90^\\circ - 24^\\circ40' = \\mathbf{65^\\circ20'} $$</p>

<p><strong>(b) Two Possible Zenith Positions from Aldebaran &amp; Mirfak (5 points):</strong><br>
Convert the equatorial coordinates of Aldebaran (star 1) and Mirfak (star 2) to decimal degrees and equatorial Cartesian unit vectors \\(\\hat{\\mathbf{u}} = (\\cos\\delta\\cos\\alpha,\\ \\cos\\delta\\sin\\alpha,\\ \\sin\\delta)\\):</p>
<ul style="padding-left: 20px; line-height: 1.8;">
    <li><strong>Aldebaran:</strong> \\(\\alpha_1 = 69.3667^\\circ\\), \\(\\delta_1 = +16.5625^\\circ \\implies \\hat{\\mathbf{u}}_1 = (0.33776,\\ 0.89699,\\ 0.28506)\\), with \\(\\sin h_1 = \\cos z_1 = \\sin(59.80^\\circ) = 0.86427\\).</li>
    <li><strong>Mirfak:</strong> \\(\\alpha_2 = 51.5625^\\circ\\), \\(\\delta_2 = +49.9547^\\circ \\implies \\hat{\\mathbf{u}}_2 = (0.39995,\\ 0.50384,\\ 0.76554)\\), with \\(\\sin h_2 = \\cos z_2 = \\sin(70.70^\\circ) = 0.94380\\).</li>
</ul>
<p>The angular separation between Aldebaran and Mirfak is \\(\\cos\\psi_{12} = \\hat{\\mathbf{u}}_1 \\cdot \\hat{\\mathbf{u}}_2 = 0.80539 \\implies \\psi_{12} = 36.352^\\circ\\). Because \\(|z_1 - z_2| = 10.90^\\circ \\lt \\psi_{12} = 36.352^\\circ \\lt z_1 + z_2 = 49.50^\\circ\\), the two circles of equal altitude intersect cleanly at <strong>two symmetric points</strong> reflected across the great circle joining Aldebaran and Mirfak. Writing \\(\\hat{\\mathbf{u}}_Z = a\\,\\hat{\\mathbf{u}}_1 + b\\,\\hat{\\mathbf{u}}_2 \\pm \\gamma\\,(\\hat{\\mathbf{u}}_1 \\times \\hat{\\mathbf{u}}_2)\\):</p>
<p>$$ a = \\frac{\\sin h_1 - \\sin h_2 \\cos\\psi_{12}}{1 - \\cos^2\\psi_{12}} = 0.29636, \\qquad b = \\frac{\\sin h_2 - \\sin h_1 \\cos\\psi_{12}}{1 - \\cos^2\\psi_{12}} = 0.70492 $$</p>
<p>With \\(\\mathbf{w} = \\hat{\\mathbf{u}}_1 \\times \\hat{\\mathbf{u}}_2 = (0.54337,\\ -0.14449,\\ -0.18874)\\) (\\(|\\mathbf{w}|^2 = \\sin^2\\psi_{12} = 0.35135\\)) and \\(|a\\,\\hat{\\mathbf{u}}_1 + b\\,\\hat{\\mathbf{u}}_2|^2 = 0.92145\\), normalization \\(|\\hat{\\mathbf{u}}_Z|^2 = 1\\) yields \\(\\gamma = \\sqrt{(1 - 0.92145)/0.35135} = 0.47284\\), giving the two exact zenith intersections:</p>
<ul style="padding-left: 20px; line-height: 1.8;">
    <li><strong>Solution 1 (\\(+\\gamma\\) branch):</strong> \\(\\hat{\\mathbf{u}}_{Z,1} = (0.63902,\\ 0.55290,\\ 0.53520) \\implies \\mathbf{\\alpha_{Z,1} = 02^{\\mathrm h}43^{\\mathrm m}33^{\\mathrm s}} \\ (40.889^\\circ),\\ \\mathbf{\\delta_{Z,1} = +32^\\circ21'26''} \\ (+32.357^\\circ)\\).</li>
    <li><strong>Solution 2 (\\(-\\gamma\\) branch):</strong> \\(\\hat{\\mathbf{u}}_{Z,2} = (0.12516,\\ 0.68955,\\ 0.71331) \\implies \\mathbf{\\alpha_{Z,2} = 05^{\\mathrm h}18^{\\mathrm m}41^{\\mathrm s}} \\ (79.671^\\circ),\\ \\mathbf{\\delta_{Z,2} = +45^\\circ30'16''} \\ (+45.505^\\circ)\\).</li>
</ul>

<p><strong>(c) Resolving the Ambiguity Using Sirius (2 points):</strong><br>
Sirius lies at \\(\\alpha_3 = 101.5875^\\circ\\), \\(\\delta_3 = -16.7458^\\circ\\), with unit vector \\(\\hat{\\mathbf{u}}_3 = (-0.19234,\\ 0.93805,\\ -0.28813)\\). Computing the predicted altitude \\(\\sin h_{\\mathrm{Sir}} = \\hat{\\mathbf{u}}_Z \\cdot \\hat{\\mathbf{u}}_3 = \\sin\\delta_Z\\sin\\delta_3 + \\cos\\delta_Z\\cos\\delta_3\\cos(\\alpha_Z - \\alpha_3)\\) for each candidate:</p>
<ul style="padding-left: 20px; line-height: 1.8;">
    <li><strong>Solution 1:</strong> \\(\\sin h_{\\mathrm{Sir},1} = 0.24167 \\implies h_{\\mathrm{Sir},1} = \\mathbf{13^\\circ59'}\\), which disagrees with the measured \\(24^\\circ40'\\) by \\(10^\\circ41'\\) — <strong>rejected</strong>.</li>
    <li><strong>Solution 2:</strong> \\(\\sin h_{\\mathrm{Sir},2} = 0.41711 \\implies h_{\\mathrm{Sir},2} = \\mathbf{24^\\circ39'} \\approx 24^\\circ40'\\) (matching within \\(0.9'\\)) — <strong>accepted</strong>!</li>
</ul>

<p><strong>(d) Geographic Latitude and Longitude of the Train (4 points):</strong><br>
By definition of the equatorial and geographic coordinate systems, the local zenith lies directly overhead along the observer's radial plumb line: its declination equals the observer's geographic latitude (\\(\\phi = \\delta_Z\\)), and its right ascension equals the observer's Local Mean Sidereal Time (\\(\\mathrm{LMST} = \\alpha_Z\\)). Because east longitude is positive, \\(\\mathrm{LMST} = \\mathrm{GMST} + \\lambda\\), so:</p>
<p>$$ \\phi = \\delta_{Z,2} = \\mathbf{+45^\\circ30'\\,\\mathrm{N}} \\ (45^\\circ30'16''\\,\\mathrm{N}) $$</p>
<p>$$ \\lambda = \\alpha_{Z,2} - \\mathrm{GMST} = 05^{\\mathrm h}18^{\\mathrm m}41.1^{\\mathrm s} - 03^{\\mathrm h}36^{\\mathrm m}23^{\\mathrm s} = +01^{\\mathrm h}42^{\\mathrm m}18.1^{\\mathrm s} = \\mathbf{+25^\\circ35'\\,\\mathrm{E}} \\ (25^\\circ34'31''\\,\\mathrm{E}) $$</p>

<p><strong>(e) Final Discovery (2 points):</strong><br>
Comparing \\((45^\\circ30'\\,\\mathrm{N},\\ 25^\\circ35'\\,\\mathrm{E})\\) against the railway map table matches <strong>Predeal</strong> (\\(45^\\circ30'\\,\\mathrm{N},\\ 25^\\circ35'\\,\\mathrm{E}\\)) to the arcminute (within \\(\\lt 1\\ \\mathrm{km}\\)), whereas Sinaia and Brașov lie \\(\\sim 17\\ \\mathrm{km}\\) away. They are right next to <strong>Predeal</strong>, Romania.</p>`
    },

    // Day 82 — 08.01.2027 (2027-W01)
    "2027-01-08": {
        type: "potd",
        date: "2027-01-08",
        startDate: "2027-01-08",
        endDate: "2027-01-08",
        isoWeek: "2027-W01",
        monthKey: "2027-01",
        uniqueId: "potd_2027_01_08",
        dayNumber: 82,
        scheduledDate: "08.01.2027",
        points: 15.0,
        title: "Project JANUS",
        author: "Albert",
        module: "T4 · Binary Stars & Stellar Astrophysics",
        difficultyClass: "hard",
        difficultyText: "7.5 / 10.0",
        description: `<p>After their journey, Albert and Alex finally reach the secret meeting, where they are greeted by Matei, an astronomer conducting a rather unusual research project.</p>
<p>For several months, Matei has been investigating a mysterious binary star system, provisionally designated <strong>JANUS-1</strong>. The system appears to contain an ordinary red star and a much fainter companion. However, the companion's gravitational influence on the red star is surprisingly strong.</p>
<p>Even more intriguingly, the system undergoes an eclipse every few hours.</p>
<p>Matei suspects that the faint companion is an extremely compact stellar remnant, but he has not yet been able to establish its nature.</p>
<p>He presents Albert and Alex with the following observations.</p>

<p style="margin-top: 16px;"><strong>Observational data</strong></p>

<p><strong>1. Orbital motion</strong><br>
The system is a circular, eclipsing binary. Its orbital plane is perpendicular to the plane of the sky, and both components can be treated as point masses when calculating their orbital motion. The orbital period is:</p>
<p>$$ P = 2^{\\mathrm h}24^{\\mathrm m}. $$</p>
<p>Spectroscopic observations reveal two sets of absorption lines, whose radial velocities vary periodically. Their respective radial velocity semi-amplitudes are:</p>
<table style="width:100%; border-collapse:collapse; margin-top:10px; margin-bottom:14px; font-family:var(--font-mono); font-size:0.82rem;">
    <thead>
        <tr style="border-bottom:1px solid var(--border-light); color:var(--accent-blue); text-align:left;">
            <th style="padding:8px;">Component</th>
            <th style="padding:8px;">Radial velocity semi-amplitude</th>
        </tr>
    </thead>
    <tbody>
        <tr style="border-bottom:1px solid var(--border-subtle);"><td style="padding:8px;">A (faint companion)</td><td style="padding:8px;">\\(100\\ \\mathrm{km\\,s^{-1}}\\)</td></tr>
        <tr><td style="padding:8px;">B (red star)</td><td style="padding:8px;">\\(300\\ \\mathrm{km\\,s^{-1}}\\)</td></tr>
    </tbody>
</table>

<p><strong>2. Eclipse observations</strong><br>
During the primary eclipse, component B passes directly in front of component A, completely obscuring it for a certain interval. The following contact times are measured:</p>
<ul style="padding-left: 20px; line-height: 1.8;">
    <li>First to fourth contact: \\(12.30\\) minutes.</li>
    <li>Second to third contact: \\(10.80\\) minutes.</li>
</ul>
<p>Assume that the relative projected velocity of the two stars remains constant during the eclipse.</p>

<p><strong>3. Spectroscopic observations</strong><br>
After correcting for the binary's orbital motion and systemic radial velocity, the absorption lines originating from component A exhibit an additional redshift. The corresponding velocity shift is:</p>
<p>$$ v_{\\mathrm{gr}} = 24.5\\ \\mathrm{km\\,s^{-1}}. $$</p>
<p>Assume that all other contributions to the measured shift, including that originating from component B, have been corrected for.</p>

<p><strong>Constants:</strong> \\(G = 6.674 \\times 10^{-11}\\ \\mathrm{m^3\\,kg^{-1}\\,s^{-2}}\\), \\(M_\\odot = 1.989 \\times 10^{30}\\ \\mathrm{kg}\\), \\(R_\\odot = 6.957 \\times 10^8\\ \\mathrm{m}\\), \\(c = 2.998 \\times 10^8\\ \\mathrm{m\\,s^{-1}}\\). The gravitational field at the surface of each component can be treated using the Newtonian approximation.</p>

<img src="assets/img/figures/potd/potd_2027_01_08_desc.svg" alt="POTD Day 82 — JANUS-1 Edge-On Eclipsing Binary & Contact Geometry Setup" class="user-diagram" onclick="window.openImageModal(this)">

<p><strong>Questions</strong></p>
<ol type="a" style="padding-left: 20px; line-height: 1.8;">
    <li><strong>Orbital dynamics (3 points):</strong> Determine the ratio of the masses of the two components and their separation.</li>
    <li><strong>Stellar masses (3 points):</strong> Determine the individual masses of components A and B, expressed in solar masses.</li>
    <li><strong>Stellar dimensions (3 points):</strong> Determine the radii of both components, expressed in kilometres and solar radii.</li>
    <li><strong>Stellar structure (2 points):</strong> Calculate the mean density of each component. Based on your results, explain why component A cannot be an ordinary main-sequence star.</li>
    <li><strong>Gravitational redshift (3 points):</strong> Starting from energy conservation for a photon escaping a gravitational field, derive an expression for the gravitational redshift in the weak-field approximation. Using the observed redshift, independently determine the radius of component A and compare it with your result from part (c).</li>
    <li><strong>The final discovery (1 point):</strong> What is the most likely nature of component A? Justify your answer using the results of the previous sections.</li>
</ol>`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 16px;">Concept: Double-lined eclipsing spectroscopic binary (SB2) dynamics, four-contact flat-bottom eclipse radius inversion, stellar mean densities, and weak-field gravitational redshift confirmation of a white dwarf remnant.</p>

<img src="assets/img/figures/potd/potd_2027_01_08_sol.svg" alt="POTD Day 82 Solution — JANUS-1 Radial Velocity Curves, Primary Eclipse Contacts & White Dwarf Density" class="user-diagram" onclick="window.openImageModal(this)">

<p><strong>(a) Mass Ratio and Orbital Separation (3 points):</strong><br>
Because the orbital plane is perpendicular to the plane of the sky (\\(i = 90^\\circ,\\ \\sin i = 1\\)) and the orbit is circular, the radial velocity semi-amplitudes equal the true circular orbital speeds: \\(v_A = 100\\ \\mathrm{km\\,s^{-1}}\\) and \\(v_B = 300\\ \\mathrm{km\\,s^{-1}}\\). By conservation of momentum around the barycenter (\\(M_A v_A = M_B v_B\\)):</p>
<p>$$ \\frac{M_A}{M_B} = \\frac{v_B}{v_A} = \\frac{300}{100} = \\mathbf{3.00} $$</p>
<p>With orbital period \\(P = 2^{\\mathrm h}24^{\\mathrm m} = 8640\\ \\mathrm{s}\\) and relative orbital speed \\(v_{\\mathrm{rel}} = v_A + v_B = 400\\ \\mathrm{km\\,s^{-1}} = 4.00 \\times 10^5\\ \\mathrm{m\\,s^{-1}}\\):</p>
<p>$$ a = a_A + a_B = \\frac{v_{\\mathrm{rel}}\\,P}{2\\pi} = \\frac{(4.00 \\times 10^5\\ \\mathrm{m\\,s^{-1}})(8640\\ \\mathrm{s})}{2\\pi} = 5.5004 \\times 10^8\\ \\mathrm{m} \\approx \\mathbf{5.50 \\times 10^5\\ \\mathrm{km}} \\ (\\mathbf{0.791\\,R_\\odot}) $$</p>

<p><strong>(b) Individual Stellar Masses (3 points):</strong><br>
Applying Kepler's Third Law to the binary separation \\(a\\):</p>
<p>$$ M_A + M_B = \\frac{4\\pi^2 a^3}{G P^2} = \\frac{4\\pi^2 (5.5004 \\times 10^8\\ \\mathrm{m})^3}{(6.674 \\times 10^{-11})(8640\\ \\mathrm{s})^2} = 1.3186 \\times 10^{30}\\ \\mathrm{kg} = \\mathbf{0.663\\,M_\\odot} $$</p>
<p>Splitting the total mass in the \\(3:1\\) ratio (\\(M_A = \\frac{3}{4}M_{\\mathrm{tot}},\\ M_B = \\frac{1}{4}M_{\\mathrm{tot}}\\)):</p>
<p>$$ M_A = \\mathbf{0.497\\,M_\\odot} \\ (9.890 \\times 10^{29}\\ \\mathrm{kg}), \\qquad M_B = \\mathbf{0.166\\,M_\\odot} \\ (3.297 \\times 10^{29}\\ \\mathrm{kg}) $$</p>

<p><strong>(c) Stellar Radii from Eclipse Contacts (3 points):</strong><br>
Since component B completely obscures the smaller component A (\\(R_B \\gt R_A\\)) along an edge-on central transit at constant relative velocity \\(v_{\\mathrm{rel}} = 400\\ \\mathrm{km\\,s^{-1}}\\), the contact durations \\(t_{14} = 12.30\\ \\mathrm{min} = 738\\ \\mathrm{s}\\) and \\(t_{23} = 10.80\\ \\mathrm{min} = 648\\ \\mathrm{s}\\) satisfy \\(2(R_B + R_A) = v_{\\mathrm{rel}}\\,t_{14}\\) and \\(2(R_B - R_A) = v_{\\mathrm{rel}}\\,t_{23}\\). Solving for \\(R_A\\) and \\(R_B\\):</p>
<p>$$ R_A = \\frac{v_{\\mathrm{rel}}(t_{14} - t_{23})}{4} = \\frac{(400\\ \\mathrm{km\\,s^{-1}})(738 - 648\\ \\mathrm{s})}{4} = \\mathbf{9{,}000\\ \\mathrm{km}} = \\mathbf{0.0129\\,R_\\odot} $$</p>
<p>$$ R_B = \\frac{v_{\\mathrm{rel}}(t_{14} + t_{23})}{4} = \\frac{(400\\ \\mathrm{km\\,s^{-1}})(738 + 648\\ \\mathrm{s})}{4} = \\mathbf{1.386 \\times 10^5\\ \\mathrm{km}} = \\mathbf{0.199\\,R_\\odot} $$</p>

<p><strong>(d) Mean Densities &amp; Main-Sequence Exclusion (2 points):</strong><br>
Using \\(\\bar{\\rho} = \\dfrac{3M}{4\\pi R^3}\\):</p>
<p>$$ \\bar{\\rho}_A = \\frac{3(9.890 \\times 10^{29}\\ \\mathrm{kg})}{4\\pi (9.000 \\times 10^6\\ \\mathrm{m})^3} \\approx \\mathbf{3.24 \\times 10^8\\ \\mathrm{kg\\,m^{-3}}}, \\qquad \\bar{\\rho}_B = \\frac{3(3.297 \\times 10^{29}\\ \\mathrm{kg})}{4\\pi (1.386 \\times 10^8\\ \\mathrm{m})^3} \\approx \\mathbf{2.96 \\times 10^4\\ \\mathrm{kg\\,m^{-3}}} $$</p>
<p>Whereas component B (\\(0.166\\,M_\\odot,\\ 0.199\\,R_\\odot,\\ \\sim 30\\ \\mathrm{g\\,cm^{-3}}\\)) is a completely normal M-type red dwarf, component A packs half a solar mass into an Earth-sized sphere (\\(R_A \\approx 1.4\\,R_\\oplus\\)) at a mean density over \\(2 \\times 10^5\\) times denser than the Sun—far exceeding the hydrostatic density of any hydrogen-burning main-sequence star, where ideal thermal gas pressure cannot balance self-gravity at such extreme compression.</p>

<p><strong>(e) Weak-Field Gravitational Redshift &amp; Independent Radius Check (3 points):</strong><br>
A photon emitted at frequency \\(\\nu_e\\) from radius \\(R_A\\) with energy \\(E_e = h\\nu_e\\) has effective gravitational mass \\(m_{\\mathrm{eff}} = h\\nu_e / c^2\\). Escaping to infinity against the Newtonian potential \\(\\Phi(R_A) = -GM_A / R_A\\) reduces its energy to \\(E_\\infty = h\\nu_\\infty = E_e - m_{\\mathrm{eff}}(GM_A / R_A)\\):</p>
<p>$$ \\frac{\\Delta\\nu}{\\nu_e} = -\\frac{G M_A}{R_A c^2} \\implies z_{\\mathrm{gr}} = \\frac{\\Delta\\lambda}{\\lambda_e} = \\frac{v_{\\mathrm{gr}}}{c} \\simeq \\frac{G M_A}{R_A c^2} $$</p>
<p>Solving for \\(R_A\\) with \\(v_{\\mathrm{gr}} = 24.5\\ \\mathrm{km\\,s^{-1}} = 2.45 \\times 10^4\\ \\mathrm{m\\,s^{-1}}\\):</p>
<p>$$ R_{A,\\mathrm{gr}} = \\frac{G M_A}{c\\,v_{\\mathrm{gr}}} = \\frac{(6.674 \\times 10^{-11})(9.890 \\times 10^{29})}{(2.998 \\times 10^8)(2.45 \\times 10^4)} = 8.986 \\times 10^6\\ \\mathrm{m} \\approx \\mathbf{8{,}986\\ \\mathrm{km}} $$</p>
<p>This agrees with the eclipse-derived radius \\(R_A = 9{,}000\\ \\mathrm{km}\\) to within <strong>\\(0.15\\%\\)</strong>, independently confirming the extreme compactness of component A.</p>

<p><strong>(f) Final Discovery — Nature of Component A (1 point):</strong><br>
Component A is a <strong>white dwarf</strong> (supported by electron degeneracy pressure): its mass (\\(0.50\\,M_\\odot \\lt M_{\\mathrm{Ch}} \\approx 1.44\\,M_\\odot\\)), Earth-like radius (\\(\\approx 9{,}000\\ \\mathrm{km}\\)), characteristic degenerate density (\\(\\sim 3 \\times 10^8\\ \\mathrm{kg\\,m^{-3}}\\)), and \\(24.5\\ \\mathrm{km\\,s^{-1}}\\) gravitational redshift are textbook signatures of a detached white dwarf + M-dwarf post-common-envelope binary.</p>`
    },

    // Day 83 — 09.01.2027 (2027-W01)
    "2027-01-09": {
        type: "potd",
        date: "2027-01-09",
        startDate: "2027-01-09",
        endDate: "2027-01-09",
        isoWeek: "2027-W01",
        monthKey: "2027-01",
        uniqueId: "potd_2027_01_09",
        dayNumber: 83,
        scheduledDate: "09.01.2027",
        points: 16.0,
        title: "The Last Chirp",
        author: "Albert",
        module: "T8 & T12 · Gravitational Waves & Compact Objects",
        difficultyClass: "hard",
        difficultyText: "8.4 / 10.0",
        description: `<p>Albert and Mihai are visiting the famous LIGO Livingston Observatory, where a newly recorded gravitational-wave signal has been independently confirmed by the detector at Hanford.</p>
<p>The event, provisionally designated <strong>GW-2026-JANUS</strong>, appears to originate from the merger of two compact objects in a distant galaxy. The researchers suspect that the objects are neutron stars, but the nature of the system has not yet been established.</p>
<p>Albert and Mihai are invited to analyse the signal and reconstruct the physical properties of the system.</p>
<p>The source is known to be a binary consisting of two identical, non-rotating neutron stars moving in an initially circular orbit. Assume that Newtonian orbital dynamics and the leading-order gravitational-wave quadrupole approximation are valid until the stars make contact.</p>

<p style="margin-top: 16px;"><strong>Observational data</strong></p>

<p><strong>1. Gravitational-wave frequency evolution</strong><br>
The detector records the following observations during the inspiral phase:</p>
<table style="width:100%; border-collapse:collapse; margin-top:10px; margin-bottom:14px; font-family:var(--font-mono); font-size:0.82rem;">
    <thead>
        <tr style="border-bottom:1px solid var(--border-light); color:var(--accent-blue); text-align:left;">
            <th style="padding:8px;">Time before coalescence</th>
            <th style="padding:8px;">Observed GW frequency</th>
        </tr>
    </thead>
    <tbody>
        <tr style="border-bottom:1px solid var(--border-subtle);"><td style="padding:8px;">\\(53.45\\ \\mathrm{s}\\)</td><td style="padding:8px;">\\(30.00\\ \\mathrm{Hz}\\)</td></tr>
        <tr><td style="padding:8px;">\\(35.44\\ \\mathrm{s}\\)</td><td style="padding:8px;">\\(35.00\\ \\mathrm{Hz}\\)</td></tr>
    </tbody>
</table>
<p>All frequencies and times are measured in the detector's reference frame.</p>

<p><strong>2. Gravitational-wave amplitude</strong><br>
At an observed gravitational-wave frequency of \\(100\\ \\mathrm{Hz}\\), the reconstructed intrinsic gravitational-wave strain amplitude is:</p>
<p>$$ h = 8.92 \\times 10^{-23}. $$</p>
<p>The binary is viewed along its orbital axis. The detector response and geometrical orientation factors have already been accounted for in the quoted amplitude.</p>

<p><strong>3. Host galaxy</strong><br>
The gravitational-wave signal has been associated with a host galaxy whose recession velocity, corrected for its peculiar motion relative to the cosmic rest frame, is:</p>
<p>$$ v = 2.800 \\times 10^3\\ \\mathrm{km\\,s^{-1}}. $$</p>
<p>The galaxy is sufficiently nearby that the low-redshift approximation can be used.</p>

<p><strong>4. Final orbital stage</strong><br>
The gravitational-wave frequency at which the two stars first make contact is measured to be:</p>
<p>$$ f_{\\mathrm{contact,obs}} = 1628.3\\ \\mathrm{Hz}. $$</p>
<p>Assume that both stars remain spherical until contact and have identical radii. At first contact, their surfaces are tangent.</p>

<p><strong>Constants:</strong> \\(G = 6.67430 \\times 10^{-11}\\ \\mathrm{m^3\\,kg^{-1}\\,s^{-2}}\\), \\(c = 2.99792458 \\times 10^8\\ \\mathrm{m\\,s^{-1}}\\), \\(M_\\odot = 1.98847 \\times 10^{30}\\ \\mathrm{kg}\\), \\(1\\ \\mathrm{Mpc} = 3.08567758 \\times 10^{22}\\ \\mathrm{m}\\).</p>

<img src="assets/img/figures/potd/potd_2027_01_09_desc.svg" alt="POTD Day 83 — Inspiraling Compact Binary & Gravitational-Wave Chirp Setup" class="user-diagram" onclick="window.openImageModal(this)">

<p><strong>Questions</strong></p>
<ol type="a" style="padding-left: 20px; line-height: 1.8;">
    <li><strong>Inspiral dynamics (4 points):</strong> Using the observations of the gravitational-wave frequency evolution, determine the detector-frame chirp mass of the binary. Your derivation should be based on the orbital energy and the energy carried away by gravitational radiation.</li>
    <li><strong>Luminosity distance (3 points):</strong> Determine the luminosity distance to the binary using the measured gravitational-wave amplitude.</li>
    <li><strong>Source properties (3 points):</strong> Determine the cosmological redshift of the host galaxy and estimate the Hubble constant. Subsequently, determine the individual masses of the two neutron stars in their own reference frame.</li>
    <li><strong>The neutron-star radius (4 points):</strong> Determine the gravitational-wave frequency at first contact in the source's reference frame. Using the orbital dynamics of the system, calculate the radius of each neutron star.</li>
    <li><strong>Nature of the compact objects (2 points):</strong> Calculate the mean density of each component and discuss whether the resulting properties are consistent with those of neutron stars.</li>
</ol>`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 16px;">Concept: Quadrupole gravitational-wave inspiral energy balance, chirp-mass reconstruction, standard-siren luminosity distance &amp; Hubble constant, cosmological mass redshifting, and contact-frequency neutron-star radius determination.</p>

<img src="assets/img/figures/potd/potd_2027_01_09_sol.svg" alt="POTD Day 83 Solution — GW Chirp Frequency Evolution, Linearized f^(-8/3) Fit & Neutron-Star Contact Geometry" class="user-diagram" onclick="window.openImageModal(this)">

<p><strong>(a) Inspiral Dynamics &amp; Detector-Frame Chirp Mass (4 points):</strong><br>
For a circular binary of masses \\(m_1, m_2\\) (total mass \\(M = m_1 + m_2\\), reduced mass \\(\\mu = m_1 m_2 / M\\), separation \\(a\\), orbital angular frequency \\(\\omega_{\\mathrm{orb}} = \\sqrt{GM/a^3}\\)), the leading-order gravitational-wave frequency is \\(f = \\omega_{\\mathrm{orb}}/\\pi\\). The Newtonian orbital energy is:</p>
<p>$$ E_{\\mathrm{orb}} = -\\frac{G m_1 m_2}{2a} = -\\frac{1}{2}\\left(\\pi^2 G^2 \\mathcal{M}_c^5 f^2\\right)^{1/3}, \\qquad \\mathcal{M}_c \\equiv \\frac{(m_1 m_2)^{3/5}}{(m_1 + m_2)^{1/5}} $$</p>
<p>Equating \\(-dE_{\\mathrm{orb}}/dt\\) to the quadrupole gravitational-wave luminosity \\(P_{\\mathrm{GW}} = \\dfrac{32}{5}\\dfrac{G^4}{c^5}\\dfrac{m_1^2 m_2^2 M}{a^5} = \\dfrac{32}{5}\\dfrac{c^5}{G}\\left(\\dfrac{\\pi G \\mathcal{M}_c f}{c^3}\\right)^{10/3}\\) yields the chirp frequency evolution:</p>
<p>$$ \\frac{df}{dt} = \\frac{96}{5}\\pi^{8/3}\\left(\\frac{G \\mathcal{M}_c}{c^3}\\right)^{5/3} f^{11/3} $$</p>
<p>Integrating from time before coalescence \\(\\tau = t_c - t\\) to coalescence (\\(\\tau \\to 0,\\ f \\to \\infty\\)) gives the exact linear relation in \\(f^{-8/3}\\) vs. \\(\\tau\\) (which remains form-invariant in the detector frame with \\(\\mathcal{M}_{c,\\mathrm{det}} = (1 + z)\\mathcal{M}_{c,\\mathrm{src}}\\)):</p>
<p>$$ f(\\tau)^{-8/3} = \\frac{256}{5}\\pi^{8/3}\\left(\\frac{G \\mathcal{M}_{c,\\mathrm{det}}}{c^3}\\right)^{5/3} \\tau $$</p>
<p>Using the two measured pairs \\((\\tau_1, f_1) = (53.45\\ \\mathrm{s},\\ 30.00\\ \\mathrm{Hz})\\) and \\((\\tau_2, f_2) = (35.44\\ \\mathrm{s},\\ 35.00\\ \\mathrm{Hz})\\), the slope is \\(K = \\dfrac{30^{-8/3} - 35^{-8/3}}{53.45 - 35.44} = 2.1387 \\times 10^{-6}\\ \\mathrm{s^{5/3}}\\):</p>
<p>$$ \\mathcal{M}_{c,\\mathrm{det}} = \\frac{c^3}{G}\\left(\\frac{5 K}{256\\,\\pi^{8/3}}\\right)^{3/5} = 2.4265 \\times 10^{30}\\ \\mathrm{kg} \\approx \\mathbf{1.220\\,M_\\odot} $$</p>
<p>(Direct single-point checks using \\(f_1^{-8/3}/\\tau_1\\) and \\(f_2^{-8/3}/\\tau_2\\) identically confirm \\(1.220\\,M_\\odot\\).)</p>

<p><strong>(b) Luminosity Distance from GW Strain Amplitude (3 points):</strong><br>
For a face-on circular binary (viewed along its orbital axis), the intrinsic leading-order quadrupole strain amplitude in terms of detector-frame chirp mass and frequency is:</p>
<p>$$ h = \\frac{4}{d_L}\\left(\\frac{G \\mathcal{M}_{c,\\mathrm{det}}}{c^2}\\right)^{5/3}\\left(\\frac{\\pi f}{c}\\right)^{2/3} $$</p>
<p>Evaluating at \\(f = 100\\ \\mathrm{Hz}\\), \\(h = 8.92 \\times 10^{-23}\\), and \\(G \\mathcal{M}_{c,\\mathrm{det}} / c^2 = 1.8019 \\times 10^3\\ \\mathrm{m}\\):</p>
<p>$$ d_L = \\frac{4}{8.92 \\times 10^{-23}}\\left(1.8019 \\times 10^3\\ \\mathrm{m}\\right)^{5/3}\\left(\\frac{100\\pi}{2.99792 \\times 10^8\\ \\mathrm{m^{-1}}}\\right)^{2/3} = 1.2345 \\times 10^{24}\\ \\mathrm{m} \\approx \\mathbf{40.0\\ \\mathrm{Mpc}} $$</p>

<p><strong>(c) Redshift, Hubble Constant &amp; Source-Frame Neutron-Star Masses (3 points):</strong><br>
In the low-redshift limit (\\(v \\ll c\\)):</p>
<p>$$ z = \\frac{v}{c} = \\frac{2.800 \\times 10^6\\ \\mathrm{m\\,s^{-1}}}{2.99792 \\times 10^8\\ \\mathrm{m\\,s^{-1}}} = \\mathbf{9.340 \\times 10^{-3}}, \\qquad H_0 = \\frac{v}{d_L} = \\frac{2800\\ \\mathrm{km\\,s^{-1}}}{40.01\\ \\mathrm{Mpc}} \\approx \\mathbf{70.0\\ \\mathrm{km\\,s^{-1}\\,Mpc^{-1}}} $$</p>
<p>Removing the cosmological redshift factor from the chirp mass gives \\(\\mathcal{M}_{c,\\mathrm{src}} = \\mathcal{M}_{c,\\mathrm{det}} / (1 + z) = 1.2203 / 1.00934 = 1.2090\\,M_\\odot\\). For two identical stars (\\(m_1 = m_2 = m\\)), \\(\\mathcal{M}_{c,\\mathrm{src}} = 2^{-1/5} m\\), so:</p>
<p>$$ m = 2^{1/5}\\,\\mathcal{M}_{c,\\mathrm{src}} = (1.14870)(1.2090\\,M_\\odot) \\approx \\mathbf{1.389\\,M_\\odot} \\ (2.762 \\times 10^{30}\\ \\mathrm{kg}) $$</p>

<p><strong>(d) Source-Frame Contact Frequency &amp; Neutron-Star Radius (4 points):</strong><br>
Cosmological time dilation shifts the observed frequency downward by \\(1 + z\\), so the intrinsic contact gravitational-wave frequency in the source frame is:</p>
<p>$$ f_{\\mathrm{contact,src}} = (1 + z)\\,f_{\\mathrm{contact,obs}} = (1.00934)(1628.3\\ \\mathrm{Hz}) = \\mathbf{1643.5\\ \\mathrm{Hz}} $$</p>
<p>At first contact, the two tangent spheres have orbital separation \\(a_{\\mathrm{contact}} = 2 R_{\\mathrm{NS}}\\) and orbital frequency \\(f_{\\mathrm{orb}} = f_{\\mathrm{contact,src}} / 2 = 821.75\\ \\mathrm{Hz}\\). By Kepler's Third Law for total mass \\(M = 2m\\):</p>
<p>$$ (2\\pi f_{\\mathrm{orb}})^2 = \\frac{G (2m)}{a_{\\mathrm{contact}}^3} \\implies a_{\\mathrm{contact}} = \\left(\\frac{2 G m}{\\pi^2 f_{\\mathrm{contact,src}}^2}\\right)^{1/3} = 24.00\\ \\mathrm{km} $$</p>
<p>$$ R_{\\mathrm{NS}} = \\frac{a_{\\mathrm{contact}}}{2} = \\mathbf{12.00\\ \\mathrm{km}} $$</p>

<p><strong>(e) Mean Density &amp; Astrophysical Consistency (2 points):</strong></p>
<p>$$ \\bar{\\rho}_{\\mathrm{NS}} = \\frac{3m}{4\\pi R_{\\mathrm{NS}}^3} = \\frac{3(2.762 \\times 10^{30}\\ \\mathrm{kg})}{4\\pi (1.200 \\times 10^4\\ \\mathrm{m})^3} \\approx \\mathbf{3.81 \\times 10^{17}\\ \\mathrm{kg\\,m^{-3}}} $$</p>
<p>This density lies slightly above nuclear saturation density (\\(\\rho_0 \\approx 2.8 \\times 10^{17}\\ \\mathrm{kg\\,m^{-3}}\\)), and both the individual mass (\\(1.39\\,M_\\odot\\), right at the canonical binary-pulsar peak) and radius (\\(12.0\\ \\mathrm{km}\\)) are completely consistent with a coalescing <strong>binary neutron-star system</strong> (resembling GW170817).</p>`
    },

    // Day 84 — 10.01.2027 (2027-W01)
    "2027-01-10": {
        type: "potd",
        date: "2027-01-10",
        startDate: "2027-01-10",
        endDate: "2027-01-10",
        isoWeek: "2027-W01",
        monthKey: "2027-01",
        uniqueId: "potd_2027_01_10",
        dayNumber: 84,
        scheduledDate: "10.01.2027",
        points: 21.0,
        title: "Beyond the Cosmic Horizon",
        author: "Albert",
        module: "T12 · Advanced Cosmology",
        difficultyClass: "hard",
        difficultyText: "9.2 / 10.0",
        description: `<p>During an experiment involving an experimental spacetime-navigation device, Albert, Mihai and Matei suddenly find themselves in an unfamiliar universe.</p>
<p>Their surroundings appear to be completely empty, but distant galaxies can be observed through a series of astronomical instruments that have accompanied them during the experiment.</p>
<p>After several observations, they establish that this universe is homogeneous and isotropic on sufficiently large scales and can be described by a Friedmann–Lemaître–Robertson–Walker spacetime. However, its cosmological parameters are considerably different from those of their original universe.</p>
<p>They decide to investigate its expansion history, determine its geometrical properties and establish whether the universe will eventually recollapse or expand forever.</p>

<p style="margin-top: 16px;"><strong>Cosmological model</strong><br>
Assume that the universe contains exactly four separately conserved components:</p>
<ul style="padding-left: 20px; line-height: 1.8;">
    <li>Radiation, with an equation-of-state parameter \\(w = 1/3\\).</li>
    <li>Pressureless matter, with \\(w = 0\\).</li>
    <li>A homogeneous network of domain walls, with \\(w = -2/3\\).</li>
    <li>Vacuum energy, with \\(w = -1\\).</li>
</ul>
<p>Here, \\(w\\) is the ratio of pressure to energy density. In addition to these components, the universe may possess non-zero spatial curvature. Let \\(\\Omega_{r,0}\\), \\(\\Omega_{m,0}\\), \\(\\Omega_{w,0}\\), \\(\\Omega_{\\Lambda,0}\\) and \\(\\Omega_{k,0}\\) denote the present-day dimensionless parameters associated with radiation, matter, domain walls, vacuum energy and spatial curvature, respectively. The five parameters sum to unity. Adopt the conventional sign convention in which negative spatial-curvature density corresponds to a positively curved, closed universe. The present scale factor is normalized to unity.</p>

<p style="margin-top: 16px;"><strong>Observational data</strong></p>

<p><strong>1. Present expansion rate</strong><br>
The present-day Hubble parameter is measured to be:</p>
<p>$$ H_0 = 80.000\\ \\mathrm{km\\,s^{-1}\\,Mpc^{-1}}. $$</p>

<p><strong>2. Expansion history</strong><br>
The following expansion rates have been measured using distant standard candles and standard rulers:</p>
<table style="width:100%; border-collapse:collapse; margin-top:10px; margin-bottom:14px; font-family:var(--font-mono); font-size:0.82rem;">
    <thead>
        <tr style="border-bottom:1px solid var(--border-light); color:var(--accent-blue); text-align:left;">
            <th style="padding:8px;">Redshift \\(z\\)</th>
            <th style="padding:8px;">\\(H(z)/H_0\\)</th>
        </tr>
    </thead>
    <tbody>
        <tr style="border-bottom:1px solid var(--border-subtle);"><td style="padding:8px;">\\(0.5\\)</td><td style="padding:8px;">\\(1.554228\\)</td></tr>
        <tr style="border-bottom:1px solid var(--border-subtle);"><td style="padding:8px;">\\(1.0\\)</td><td style="padding:8px;">\\(2.280351\\)</td></tr>
        <tr style="border-bottom:1px solid var(--border-subtle);"><td style="padding:8px;">\\(2.0\\)</td><td style="padding:8px;">\\(4.110961\\)</td></tr>
        <tr><td style="padding:8px;">\\(4.0\\)</td><td style="padding:8px;">\\(8.935323\\)</td></tr>
    </tbody>
</table>
<p>The measurements can be treated as exact at the displayed precision.</p>

<p><strong>3. A distant galaxy</strong><br>
The astronomers identify a galaxy at redshift \\(z = 2\\). Its proper diameter at the time of emission is estimated to have been \\(d = 25.0\\ \\mathrm{kpc}\\).</p>

<p><strong>Constants:</strong> \\(c = 2.99792458 \\times 10^5\\ \\mathrm{km\\,s^{-1}}\\), \\(1\\ \\mathrm{Mpc} = 3.08567758 \\times 10^{19}\\ \\mathrm{km}\\), \\(1\\ \\mathrm{Gyr} = 10^9\\) Julian years, \\(1\\) Julian year \\(= 365.25\\) days, \\(1\\ \\mathrm{rad} = 206265\\) arcseconds.</p>

<img src="assets/img/figures/potd/potd_2027_01_10_desc.svg" alt="POTD Day 84 — Five-Component FLRW Scaling & Closed-Universe Horizon Setup" class="user-diagram" onclick="window.openImageModal(this)">

<p><strong>Questions</strong></p>
<ol type="a" style="padding-left: 20px; line-height: 1.8;">
    <li><strong>Reconstructing the universe (5 points):</strong> Determine the present-day density parameters of all four components and the spatial-curvature parameter.</li>
    <li><strong>Geometry of spacetime (2 points):</strong> Determine whether the universe is spatially open, flat or closed. Calculate its present radius of spatial curvature.</li>
    <li><strong>The expansion history (3 points):</strong> Determine the present deceleration parameter. Establish whether the universe is currently accelerating or decelerating and determine the redshift at which the transition between these two regimes occurred.</li>
    <li><strong>The age of the universe (3 points):</strong> Calculate the present age of the universe in gigayears.</li>
    <li><strong>Observing distant galaxies (3 points):</strong> Determine the angular diameter under which the galaxy described in the observational data is seen. Take into account both the expansion of the universe and its spatial curvature.</li>
    <li><strong>The ultimate fate of the universe (2 points):</strong> Determine whether the universe will eventually recollapse, approach a static configuration or expand forever. Justify your answer by considering the asymptotic behaviour of its dominant energy components.</li>
    <li><strong>The cosmic event horizon (3 points):</strong> Determine the present comoving radial coordinate distance to the future cosmic event horizon. Based on your result, establish whether a signal emitted at the present epoch by the galaxy observed at \\(z = 2\\) can ever reach Albert, Mihai and Matei.</li>
</ol>`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 16px;">Concept: Multi-component FLRW Friedmann inversion (radiation, matter, domain walls, curvature, vacuum energy), deceleration transition, age &amp; angular-diameter integrals in a closed universe, asymptotic de Sitter expansion, and the comoving future event horizon.</p>

<img src="assets/img/figures/potd/potd_2027_01_10_sol.svg" alt="POTD Day 84 Solution — Reconstructed H(z)/H_0, Deceleration Transition, and Closed-Universe Event Horizon" class="user-diagram" onclick="window.openImageModal(this)">

<p><strong>(a) Reconstructing the Five Cosmological Parameters (5 points):</strong><br>
From the FLRW fluid equation \\(\\rho_i(a) \\propto a^{-3(1+w_i)} = (1+z)^{3(1+w_i)}\\), radiation (\\(w=1/3\\)), matter (\\(w=0\\)), spatial curvature, domain walls (\\(w=-2/3\\)), and vacuum energy (\\(w=-1\\)) scale as \\((1+z)^4,\\ (1+z)^3,\\ (1+z)^2,\\ (1+z)^1,\\ (1+z)^0\\), respectively. Setting \\(u = 1 + z\\) in the dimensionless Friedmann equation \\(E(z)^2 \\equiv [H(z)/H_0]^2\\):</p>
<p>$$ E(u)^2 = \\Omega_{r,0}\\,u^4 + \\Omega_{m,0}\\,u^3 + \\Omega_{k,0}\\,u^2 + \\Omega_{w,0}\\,u + \\Omega_{\\Lambda,0} $$</p>
<p>Evaluating \\(E^2\\) at the five exact nodes \\(u \\in \\{1,\\ 1.5,\\ 2,\\ 3,\\ 5\\}\\) yields \\(E^2 = \\{1.000000,\\ 2.415625,\\ 5.200001,\\ 16.900000,\\ 79.840000\\}\\). Solving the resulting \\(5 \\times 5\\) Vandermonde linear system (e.g., by divided differences or Gaussian elimination) produces exact clean parameters:</p>
<p>$$ \\mathbf{\\Omega_{r,0} = 0.01}, \\quad \\mathbf{\\Omega_{m,0} = 0.60}, \\quad \\mathbf{\\Omega_{k,0} = -0.10}, \\quad \\mathbf{\\Omega_{w,0} = 0.15}, \\quad \\mathbf{\\Omega_{\\Lambda,0} = 0.34} $$</p>
<p>Check sum: \\(0.01 + 0.60 - 0.10 + 0.15 + 0.34 = 1.00\\), and at \\(z = 2\\) (\\(u = 3\\)): \\(0.01(81) + 0.60(27) - 0.10(9) + 0.15(3) + 0.34 = 16.90 = (4.110961)^2\\).</p>

<p><strong>(b) Spatial Geometry &amp; Curvature Radius (2 points):</strong><br>
Because \\(\\Omega_{k,0} = -0.10 \\lt 0\\) (total matter-energy density \\(\\Omega_{\\mathrm{tot}} = 1.10 \\gt 1\\), \\(k = +1\\)), the universe is spatially <strong>closed</strong> (positively curved 3-sphere). With Hubble distance \\(d_H = c / H_0 = 2.99792 \\times 10^5 / 80.000 = 3747.4\\ \\mathrm{Mpc}\\):</p>
<p>$$ R_{\\mathrm{curv}} = \\frac{d_H}{\\sqrt{|\\Omega_{k,0}|}} = \\frac{3747.4\\ \\mathrm{Mpc}}{\\sqrt{0.10}} = 11{,}850\\ \\mathrm{Mpc} \\approx \\mathbf{11.85\\ \\mathrm{Gpc}} $$</p>

<p><strong>(c) Deceleration Parameter &amp; Acceleration Transition Redshift (3 points):</strong><br>
From the second Friedmann (acceleration) equation \\(\\dfrac{\\ddot{a}}{a H_0^2} = -\\frac{1}{2}\\sum_i (1 + 3w_i)\\Omega_{i,0}\\,u^{3(1+w_i)}\\):</p>
<p>$$ q(z) = \\frac{1}{E(z)^2}\\left[\\Omega_{r,0}(1+z)^4 + \\frac{1}{2}\\Omega_{m,0}(1+z)^3 - \\frac{1}{2}\\Omega_{w,0}(1+z) - \\Omega_{\\Lambda,0}\\right] $$</p>
<p>At the present epoch (\\(z = 0,\\ E = 1\\)):</p>
<p>$$ q_0 = 0.01 + \\frac{1}{2}(0.60) - \\frac{1}{2}(0.15) - 0.34 = 0.01 + 0.30 - 0.075 - 0.34 = \\mathbf{-0.105} \\lt 0 $$</p>
<p>Thus the universe is currently <strong>accelerating</strong>. Setting \\(q(z_{\\mathrm{tr}}) = 0\\) yields the quartic \\(0.02\\,u^4 + 0.60\\,u^3 - 0.15\\,u - 0.68 = 0\\), whose unique physical root above \\(u = 1\\) is \\(u_{\\mathrm{tr}} = 1.1080\\), giving transition redshift <strong>\\(z_{\\mathrm{tr}} \\approx 0.108\\)</strong>.</p>

<p><strong>(d) Age of the Universe (3 points):</strong><br>
The Hubble time is \\(t_H = 1 / H_0 = \\dfrac{3.08568 \\times 10^{19}\\ \\mathrm{km}}{80.000\\ \\mathrm{km\\,s^{-1}}} = 3.8571 \\times 10^{17}\\ \\mathrm{s} = 12.222\\ \\mathrm{Gyr}\\). Integrating \\(dt = da / (a H)\\):</p>
<p>$$ t_0 = t_H \\int_0^\\infty \\frac{dz}{(1+z)\\,E(z)} = (12.222\\ \\mathrm{Gyr})(0.77847) \\approx \\mathbf{9.51\\ \\mathrm{Gyr}} $$</p>

<p><strong>(e) Angular Diameter of the \\(z = 2\\) Galaxy (3 points):</strong><br>
First integrate the line-of-sight comoving radial distance to \\(z = 2\\):</p>
<p>$$ \\chi(2) = d_H \\int_0^2 \\frac{dz}{E(z)} = (3747.4\\ \\mathrm{Mpc})(0.99481) = \\mathbf{3728\\ \\mathrm{Mpc}} $$</p>
<p>Because the universe is closed (\\(k = +1\\)), the transverse comoving distance is \\(D_M(2) = R_{\\mathrm{curv}}\\sin\\!\\left(\\chi(2)/R_{\\mathrm{curv}}\\right) = 11{,}850\\sin(0.31460\\ \\mathrm{rad}) = 3666.8\\ \\mathrm{Mpc}\\), and the angular-diameter distance is \\(D_A(2) = D_M(2)/(1 + 2) = 1222.3\\ \\mathrm{Mpc}\\). Hence the \\(d = 25.0\\ \\mathrm{kpc} = 0.0250\\ \\mathrm{Mpc}\\) galaxy subtends:</p>
<p>$$ \\theta = \\frac{d}{D_A(2)} = \\frac{0.0250\\ \\mathrm{Mpc}}{1222.3\\ \\mathrm{Mpc}} = 2.045 \\times 10^{-5}\\ \\mathrm{rad} \\approx \\mathbf{4.22''} $$</p>

<p><strong>(f) Ultimate Fate of the Universe (2 points):</strong><br>
Writing \\(E(a)^2 = 0.01 a^{-4} + 0.60 a^{-3} - 0.10 a^{-2} + 0.15 a^{-1} + 0.34\\), for every \\(a \\ge 1\\) the domain-wall and vacuum terms alone already satisfy \\(0.15 a^{-1} + 0.34 \\gt 0.10 a^{-2}\\), so \\(E(a)^2\\) remains strictly positive for all \\(a \\ge 1\\) and never reaches a turnaround point (\\(H = 0\\)). As \\(a \\to \\infty\\), all diluting terms vanish while \\(\\Omega_{\\Lambda,0} = 0.34\\) dominates, driving exponential de Sitter expansion \\(a(t) \\propto e^{\\sqrt{0.34}\\,H_0 t}\\). Thus, despite being spatially closed, the universe will <strong>expand forever</strong>.</p>

<p><strong>(g) Future Cosmic Event Horizon &amp; Signal Reachability (3 points):</strong><br>
The present comoving radial distance to the future cosmic event horizon is:</p>
<p>$$ \\chi_{\\mathrm{EH}} = d_H \\int_1^\\infty \\frac{da}{a^2\\,E(a)} = d_H \\int_1^\\infty \\frac{da}{\\sqrt{0.01 + 0.60 a - 0.10 a^2 + 0.15 a^3 + 0.34 a^4}} = (3747.4\\ \\mathrm{Mpc})(1.42317) \\approx \\mathbf{5333\\ \\mathrm{Mpc}} $$</p>
<p>Because the galaxy's comoving coordinate distance satisfies \\(\\chi(2) = 3728\\ \\mathrm{Mpc} \\lt \\chi_{\\mathrm{EH}} = 5333\\ \\mathrm{Mpc}\\), the galaxy lies well inside the future cosmic event horizon: a signal emitted today by that galaxy <strong>will</strong> eventually reach Albert, Mihai and Matei.</p>`
    },

    // Day 85 — 11.01.2027 (2027-W02)
    "2027-01-11": {
        type: "potd",
        date: "2027-01-11",
        startDate: "2027-01-11",
        endDate: "2027-01-11",
        isoWeek: "2027-W02",
        monthKey: "2027-01",
        uniqueId: "potd_2027_01_11",
        dayNumber: 85,
        scheduledDate: "11.01.2027",
        points: 10.0,
        title: "Two-Element Radio Interferometry, Fringe Visibility, and Resolving Betelgeuse",
        author: "Matei",
        module: "T3 · Astronomical Instrumentation & Radio Interferometry",
        difficultyClass: "medium",
        difficultyText: "5.2 / 10.0",
        description: `<p>Two identical \\(D = 12.0\\ \\mathrm{m}\\) millimeter-wave antennas (ALMA Band 7, observing frequency \\(\\nu = 345.0\\ \\mathrm{GHz}\\)) are configured as an East–West two-element interferometer with baseline \\(B = 3.00\\ \\mathrm{km}\\). The pair targets the red supergiant Betelgeuse (\\(\\delta = +7.41^\\circ\\)), modeled at \\(345\\ \\mathrm{GHz}\\) as a uniformly bright circular photospheric disk of angular diameter \\(\\theta_d = 44.0\\ \\mathrm{mas}\\) and brightness temperature \\(T_B = 3400\\ \\mathrm{K}\\). Use \\(c = 2.9979 \\times 10^8\\ \\mathrm{m\\,s^{-1}}\\), \\(k_B = 1.38065 \\times 10^{-23}\\ \\mathrm{J\\,K^{-1}}\\), sidereal Earth rotation rate \\(\\omega_\\oplus = 7.2921 \\times 10^{-5}\\ \\mathrm{rad\\,s^{-1}}\\), and \\(1\\ \\mathrm{Jy} = 10^{-26}\\ \\mathrm{W\\,m^{-2}\\,Hz^{-1}}\\).</p>
<img src="assets/img/figures/potd/potd_2027_01_11_desc.svg" alt="POTD Day 85 — East-West Two-Element Radio Interferometer Geometry" class="user-diagram" onclick="window.openImageModal(this)">
<ol type="a" style="padding-left: 20px; line-height: 1.8;">
    <li>Compute the observing wavelength \\(\\lambda\\) (in \\(\\mathrm{mm}\\)), the single-dish primary beam FWHM \\(\\theta_{\\mathrm{PB}} = 1.02\\,\\lambda/D\\) (in arcseconds), and the transit fringe spacing \\(\\theta_f = \\lambda/B\\) (in milliarcseconds). When Betelgeuse is observed at hour angle \\(H = +2.00^{\\mathrm h}\\), calculate the projected baseline \\(B_{\\mathrm{proj}} = B\\sqrt{\\cos^2 H + \\sin^2\\delta\\sin^2 H}\\), the geometric path delay \\(\\tau_g = (B/c)\\cos\\delta\\sin H\\) (in \\(\\mu\\mathrm{s}\\)), and the natural fringe frequency \\(\\nu_{\\mathrm{fr}} = \\frac{1}{2\\pi}\\frac{d\\phi}{dt} = (B/\\lambda)\\cos\\delta\\cos H\\,\\omega_\\oplus\\) (in \\(\\mathrm{Hz}\\)). <em>(2.5 points)</em></li>
    <li>By the van Cittert–Zernike theorem, the normalized fringe visibility amplitude of a uniform circular disk of angular diameter \\(\\theta_d\\) is \\(|\\mathcal{V}(B_{\\mathrm{proj}})| = \\left|\\dfrac{2 J_1(x)}{x}\\right|\\) with \\(x = \\dfrac{\\pi B_{\\mathrm{proj}} \\theta_d}{\\lambda}\\) (first zero of \\(J_1\\) at \\(x_1 = 3.8317\\)). Find the shortest baseline \\(B_{\\mathrm{null}}\\) (in \\(\\mathrm{km}\\)) at which the visibility first drops to zero, and evaluate \\(|\\mathcal{V}|\\) at transit for \\(B = 3.00\\ \\mathrm{km}\\) (\\(J_1(2.313) = 0.5372\\)) and \\(B = 6.50\\ \\mathrm{km}\\) (\\(J_1(5.012) = -0.3291\\)). <em>(2.5 points)</em></li>
    <li>Using the Rayleigh–Jeans limit (confirm \\(h\\nu \\ll k_B T_B\\)), compute the total zero-spacing flux density \\(S_\\nu = \\dfrac{2 k_B T_B}{\\lambda^2}\\Omega_\\star\\) of Betelgeuse at \\(345\\ \\mathrm{GHz}\\) in millijanskys (\\(\\mathrm{mJy}\\)). <em>(2.5 points)</em></li>
    <li>Each antenna has aperture efficiency \\(\\eta_a = 0.70\\), system temperature \\(T_{\\mathrm{sys}} = 120\\ \\mathrm{K}\\), continuum bandwidth \\(\\Delta\\nu = 4.00\\ \\mathrm{GHz}\\), and integration time \\(t_{\\mathrm{int}} = 600\\ \\mathrm{s}\\). Using the single-baseline radiometer noise \\(\\sigma_{1} = \\dfrac{2 k_B T_{\\mathrm{sys}}}{A_{\\mathrm{eff}}\\sqrt{2\\,\\Delta\\nu\\,t_{\\mathrm{int}}}}\\) (where \\(A_{\\mathrm{eff}} = \\eta_a \\pi D^2 / 4\\)), calculate \\(\\sigma_1\\) (in \\(\\mathrm{mJy}\\)), the sensitivity \\(\\sigma_{40} = \\sigma_1 / \\sqrt{N(N-1)/2}\\) of a full \\(N = 40\\)-antenna array, and the resulting continuum SNR on Betelgeuse. <em>(2.5 points)</em></li>
</ol>`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 16px;">Concept: Millimeter-wave two-element interferometry, Earth-rotation baseline foreshortening &amp; fringe rates, van Cittert–Zernike Bessel visibility nulls, Rayleigh–Jeans disk photometry, and multi-baseline radiometer noise.</p>

<img src="assets/img/figures/potd/potd_2027_01_11_sol.svg" alt="POTD Day 85 Solution — Bessel Visibility Curve of Betelgeuse & Baseline Resolution Null" class="user-diagram" onclick="window.openImageModal(this)">

<p><strong>(a) Wavelength, Beam Scales, Projected Baseline &amp; Fringe Rate (2.5 points):</strong><br>
At \\(\\nu = 345.0\\ \\mathrm{GHz}\\):</p>
<p>$$ \\lambda = \\frac{c}{\\nu} = \\frac{2.9979 \\times 10^8}{3.450 \\times 10^{11}} = \\mathbf{0.8690\\ \\mathrm{mm}} $$</p>
<p>$$ \\theta_{\\mathrm{PB}} = 1.02\\frac{\\lambda}{D} = 1.02\\frac{8.690 \\times 10^{-4}}{12.0}\\ \\mathrm{rad} = \\mathbf{15.24''}, \\qquad \\theta_f = \\frac{\\lambda}{B} = \\frac{8.690 \\times 10^{-4}}{3000}\\ \\mathrm{rad} = \\mathbf{59.75\\ \\mathrm{mas}} $$</p>
<p>At hour angle \\(H = +2.00^{\\mathrm h} = 30.0^\\circ\\) and \\(\\delta = +7.41^\\circ\\) (\\(\\cos\\delta = 0.99165,\\ \\sin\\delta = 0.12897\\)):</p>
<p>$$ B_{\\mathrm{proj}} = 3.00\\sqrt{\\cos^2(30^\\circ) + (0.12897)^2\\sin^2(30^\\circ)} = 3.00\\sqrt{0.75416} = \\mathbf{2.605\\ \\mathrm{km}} $$</p>
<p>$$ \\tau_g = \\frac{3000\\ \\mathrm{m}}{2.9979 \\times 10^8\\ \\mathrm{m\\,s^{-1}}}(0.99165)(0.500) = \\mathbf{4.962\\ \\mu\\mathrm{s}} $$</p>
<p>$$ \\nu_{\\mathrm{fr}} = \\frac{3000}{8.690 \\times 10^{-4}}(0.99165)(0.86603)(7.2921 \\times 10^{-5}) = \\mathbf{216.2\\ \\mathrm{Hz}} $$</p>

<p><strong>(b) Bessel Visibility Null &amp; Correlated Amplitudes (2.5 points):</strong><br>
Setting \\(x = \\pi B_{\\mathrm{null}} \\theta_d / \\lambda = 3.8317\\) with \\(\\theta_d = 44.0\\ \\mathrm{mas} = 2.1332 \\times 10^{-7}\\ \\mathrm{rad}\\):</p>
<p>$$ B_{\\mathrm{null}} = \\frac{3.8317\\,\\lambda}{\\pi\\,\\theta_d} = 1.2197\\frac{8.690 \\times 10^{-4}\\ \\mathrm{m}}{2.1332 \\times 10^{-7}\\ \\mathrm{rad}} = 4968\\ \\mathrm{m} \\approx \\mathbf{4.97\\ \\mathrm{km}} $$</p>
<p>At transit (\\(B_{\\mathrm{proj}} = B\\)):</p>
<ul style="padding-left: 20px; line-height: 1.8;">
    <li>At \\(B = 3.00\\ \\mathrm{km}\\): \\(x = 2.313 \\implies |\\mathcal{V}| = |2(0.5372)/2.313| = \\mathbf{0.4645}\\) (partially resolved main lobe).</li>
    <li>At \\(B = 6.50\\ \\mathrm{km}\\): \\(x = 5.012 \\implies |\\mathcal{V}| = |2(-0.3291)/5.012| = \\mathbf{0.1313}\\) (second visibility lobe with \\(180^\\circ\\) phase flip).</li>
</ul>

<p><strong>(c) Rayleigh–Jeans Total Flux Density (2.5 points):</strong><br>
Check Rayleigh–Jeans validity: \\(h\\nu / (k_B T_B) = (6.626 \\times 10^{-34})(3.45 \\times 10^{11}) / [(1.381 \\times 10^{-23})(3400)] = 4.87 \\times 10^{-3} \\ll 1\\). With solid angle \\(\\Omega_\\star = \\frac{\\pi}{4}\\theta_d^2 = 3.574 \\times 10^{-14}\\ \\mathrm{sr}\\):</p>
<p>$$ S_\\nu = \\frac{2 k_B T_B}{\\lambda^2}\\Omega_\\star = \\frac{2(1.38065 \\times 10^{-23})(3400)}{(8.690 \\times 10^{-4})^2}(3.574 \\times 10^{-14}) = 4.444 \\times 10^{-27}\\ \\mathrm{W\\,m^{-2}\\,Hz^{-1}} = \\mathbf{444\\ \\mathrm{mJy}} $$</p>

<p><strong>(d) Radiometer Sensitivity &amp; 40-Antenna Array SNR (2.5 points):</strong><br>
Each antenna has effective area \\(A_{\\mathrm{eff}} = 0.70 \\times \\pi(6.0\\ \\mathrm{m})^2 = 79.17\\ \\mathrm{m^2}\\). For a single baseline (\\(\\sqrt{2\\Delta\\nu t_{\\mathrm{int}}} = \\sqrt{4.80 \\times 10^{12}} = 2.191 \\times 10^6\\)):</p>
<p>$$ \\sigma_1 = \\frac{2(1.38065 \\times 10^{-23})(120)}{(79.17)(2.191 \\times 10^6)} = 1.910 \\times 10^{-29}\\ \\mathrm{W\\,m^{-2}\\,Hz^{-1}} = \\mathbf{1.91\\ \\mathrm{mJy}} $$</p>
<p>A \\(40\\)-antenna array forms \\(N_{\\mathrm{bl}} = 40 \\times 39 / 2 = 780\\) simultaneous baselines, lowering the thermal RMS noise by \\(\\sqrt{780} = 27.93\\):</p>
<p>$$ \\sigma_{40} = \\frac{1.910\\ \\mathrm{mJy}}{\\sqrt{780}} = \\mathbf{0.0684\\ \\mathrm{mJy}}, \\qquad \\mathrm{SNR} = \\frac{444.4\\ \\mathrm{mJy}}{0.0684\\ \\mathrm{mJy}} \\approx \\mathbf{6500} $$</p>`
    },

    // Day 86 — 12.01.2027 (2027-W02)
    "2027-01-12": {
        type: "potd",
        date: "2027-01-12",
        startDate: "2027-01-12",
        endDate: "2027-01-12",
        isoWeek: "2027-W02",
        monthKey: "2027-01",
        uniqueId: "potd_2027_01_12",
        dayNumber: 86,
        scheduledDate: "12.01.2027",
        points: 10.0,
        title: "Bonnor–Ebert Critical Stability, Magnetic Flux-Freezing, and the Jeans Collapse of a Molecular Core",
        author: "Matei",
        module: "T6 · Interstellar Medium & Star Formation",
        difficultyClass: "medium",
        difficultyText: "5.8 / 10.0",
        description: `<p>An isolated, spherical, isothermal prestellar molecular core has temperature \\(T = 10.0\\ \\mathrm{K}\\), mean molecular weight \\(\\mu = 2.33\\), uniform initial total particle number density \\(n = 4.00 \\times 10^4\\ \\mathrm{cm^{-3}}\\) (mass density \\(\\rho_0 = n\\mu m_H\\)), and outer radius \\(R_0 = 0.0700\\ \\mathrm{pc}\\). The core is confined by an ambient molecular-cloud pressure \\(P_{\\mathrm{ext}}/k_B = 4.50 \\times 10^4\\ \\mathrm{K\\,cm^{-3}}\\) and threaded by a uniform interstellar magnetic field \\(B_0 = 35.0\\ \\mu\\mathrm{G} = 3.50 \\times 10^{-9}\\ \\mathrm{T}\\). Use \\(G = 6.6743 \\times 10^{-11}\\ \\mathrm{m^3\\,kg^{-1}\\,s^{-2}}\\), \\(k_B = 1.38065 \\times 10^{-23}\\ \\mathrm{J\\,K^{-1}}\\), \\(m_H = 1.6736 \\times 10^{-27}\\ \\mathrm{kg}\\), \\(\\mu_0 = 4\\pi \\times 10^{-7}\\ \\mathrm{T\\,m\\,A^{-1}}\\), \\(M_\\odot = 1.9885 \\times 10^{30}\\ \\mathrm{kg}\\), \\(1\\ \\mathrm{pc} = 3.0857 \\times 10^{16}\\ \\mathrm{m}\\), \\(1\\ \\mathrm{AU} = 1.4960 \\times 10^{11}\\ \\mathrm{m}\\), and \\(1\\ \\mathrm{yr} = 3.1558 \\times 10^7\\ \\mathrm{s}\\).</p>
<img src="assets/img/figures/potd/potd_2027_01_12_desc.svg" alt="POTD Day 86 — Magnetized Prestellar Molecular Core Under External Cloud Pressure" class="user-diagram" onclick="window.openImageModal(this)">
<ol type="a" style="padding-left: 20px; line-height: 1.8;">
    <li>Compute the isothermal sound speed \\(c_s = \\sqrt{k_B T / (\\mu m_H)}\\), the core mass \\(M\\) (in \\(M_\\odot\\)), the spherical Jeans mass \\(M_J = \\left(\\dfrac{5 c_s^2}{G}\\right)^{3/2}\\left(\\dfrac{3}{4\\pi\\rho_0}\\right)^{1/2}\\) (in \\(M_\\odot\\)), and the free-fall collapse timescale \\(t_{\\mathrm{ff}} = \\sqrt{\\dfrac{3\\pi}{32 G \\rho_0}}\\) (in \\(\\mathrm{kyr}\\)). <em>(2.5 points)</em></li>
    <li>For a pressure-bounded isothermal sphere, the maximum hydrostatically stable mass is the <strong>Bonnor–Ebert mass</strong> \\(M_{\\mathrm{BE}} = 1.182\\,\\dfrac{c_s^4}{G^{3/2} P_{\\mathrm{ext}}^{1/2}}\\). Calculate \\(M_{\\mathrm{BE}}\\) (in \\(M_\\odot\\)) and state whether the core is thermally stable or unstable against gravitational collapse. <em>(2.5 points)</em></li>
    <li>The Nakano–Nakamura critical mass-to-magnetic-flux ratio in SI units is \\((M/\\Phi_B)_{\\mathrm{crit}} = \\dfrac{1}{\\sqrt{\\pi \\mu_0 G}}\\). Compute the core's dimensionless criticality parameter \\(\\lambda_B = \\dfrac{M/\\Phi_B}{(M/\\Phi_B)_{\\mathrm{crit}}}\\) (with \\(\\Phi_B = \\pi R_0^2 B_0\\)) and the critical magnetic field \\(B_{\\mathrm{crit}}\\) (in \\(\\mu\\mathrm{G}\\)) required to halt collapse. Is this core magnetically supercritical or subcritical? <em>(2.5 points)</em></li>
    <li>Assuming ideal MHD flux-freezing (\\(\\Phi_B = \\mathrm{const}\\)) during spherical homologous contraction from \\(R_0 = 0.0700\\ \\mathrm{pc}\\) down to a protostellar envelope of radius \\(R_1 = 200\\ \\mathrm{AU}\\), derive the scaling \\(B(R) \\propto R^{-2} \\propto \\rho^{2/3}\\), calculate the compressed field strength \\(B_1\\) (in \\(\\mathrm{mG}\\)), and prove that the ratio of magnetic energy \\(U_B = \\dfrac{B^2}{2\\mu_0}\\cdot\\dfrac{4}{3}\\pi R^3\\) to gravitational binding energy \\(|U_g| = \\dfrac{3 G M^2}{5 R}\\) remains strictly constant throughout collapse. <em>(2.5 points)</em></li>
</ol>`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 16px;">Concept: Isothermal Jeans &amp; Bonnor–Ebert gravitational instability, Nakano–Nakamura magnetic criticality, ideal-MHD flux-freezing scaling \\(B \\propto \\rho^{2/3}\\), and scale invariance of magnetic-to-gravitational energy ratio.</p>

<img src="assets/img/figures/potd/potd_2027_01_12_sol.svg" alt="POTD Day 86 Solution — Bonnor-Ebert Stability Curve, Flux-Freezing B(n) Scaling & Hourglass Collapse" class="user-diagram" onclick="window.openImageModal(this)">

<p><strong>(a) Sound Speed, Core Mass, Jeans Mass &amp; Free-Fall Time (2.5 points):</strong><br>
The isothermal sound speed and initial mass density (\\(n = 4.00 \\times 10^{10}\\ \\mathrm{m^{-3}}\\)) are:</p>
<p>$$ c_s = \\sqrt{\\frac{(1.38065 \\times 10^{-23})(10.0)}{(2.33)(1.6736 \\times 10^{-27})}} = \\mathbf{188.2\\ \\mathrm{m\\,s^{-1}}}, \\qquad \\rho_0 = n\\mu m_H = 1.560 \\times 10^{-16}\\ \\mathrm{kg\\,m^{-3}} $$</p>
<p>With \\(R_0 = 0.0700\\ \\mathrm{pc} = 2.160 \\times 10^{15}\\ \\mathrm{m}\\):</p>
<p>$$ M = \\frac{4}{3}\\pi R_0^3 \\rho_0 = 6.584 \\times 10^{30}\\ \\mathrm{kg} = \\mathbf{3.31\\,M_\\odot} $$</p>
<p>$$ M_J = \\left(\\frac{5(188.2)^2}{6.6743 \\times 10^{-11}}\\right)^{3/2}\\left(\\frac{3}{4\\pi(1.560 \\times 10^{-16})}\\right)^{1/2} = 5.344 \\times 10^{30}\\ \\mathrm{kg} = \\mathbf{2.69\\,M_\\odot} $$</p>
<p>$$ t_{\\mathrm{ff}} = \\sqrt{\\frac{3\\pi}{32(6.6743 \\times 10^{-11})(1.560 \\times 10^{-16})}} = 5.319 \\times 10^{12}\\ \\mathrm{s} = \\mathbf{168.5\\ \\mathrm{kyr}} $$</p>

<p><strong>(b) Bonnor–Ebert Critical Mass (2.5 points):</strong><br>
The external confining pressure is \\(P_{\\mathrm{ext}} = (4.50 \\times 10^{10}\\ \\mathrm{K\\,m^{-3}})(1.38065 \\times 10^{-23}\\ \\mathrm{J\\,K^{-1}}) = 6.213 \\times 10^{-13}\\ \\mathrm{Pa}\\):</p>
<p>$$ M_{\\mathrm{BE}} = 1.182\\,\\frac{(188.2)^4}{(6.6743 \\times 10^{-11})^{3/2}(6.213 \\times 10^{-13})^{1/2}} = 3.448 \\times 10^{30}\\ \\mathrm{kg} = \\mathbf{1.73\\,M_\\odot} $$</p>
<p>Because \\(M = 3.31\\,M_\\odot \\gt M_{\\mathrm{BE}} = 1.73\\,M_\\odot\\) (ratio \\(1.91\\), and also \\(M \\gt M_J\\)), thermal pressure cannot support the core: it is <strong>gravitationally unstable</strong> and will collapse.</p>

<p><strong>(c) Magnetic Mass-to-Flux Criticality (2.5 points):</strong><br>
The magnetic flux threading the equatorial cross-section is \\(\\Phi_B = \\pi R_0^2 B_0 = \\pi(2.160 \\times 10^{15}\\ \\mathrm{m})^2(3.50 \\times 10^{-9}\\ \\mathrm{T}) = 5.130 \\times 10^{22}\\ \\mathrm{Wb}\\), giving \\(M/\\Phi_B = 1.283 \\times 10^8\\ \\mathrm{kg\\,Wb^{-1}}\\). Comparing with the critical ratio:</p>
<p>$$ \\left(\\frac{M}{\\Phi_B}\\right)_{\\mathrm{crit}} = \\frac{1}{\\sqrt{\\pi \\mu_0 G}} = 6.161 \\times 10^7\\ \\mathrm{kg\\,Wb^{-1}} \\implies \\lambda_B = \\frac{1.283 \\times 10^8}{6.161 \\times 10^7} = \\mathbf{2.08} \\gt 1 $$</p>
<p>Since \\(\\lambda_B = 2.08 \\gt 1\\), the core is <strong>magnetically supercritical</strong>—the magnetic field cannot halt collapse. Stopping collapse (\\(\\lambda_B = 1\\)) would require \\(B_{\\mathrm{crit}} = \\lambda_B B_0 = 2.083 \\times 35.0\\ \\mu\\mathrm{G} = \\mathbf{72.9\\ \\mu\\mathrm{G}}\\).</p>

<p><strong>(d) Ideal-MHD Flux-Freezing &amp; Scale-Invariant Energy Ratio (2.5 points):</strong><br>
Conserving magnetic flux \\(\\Phi_B = \\pi R^2 B = \\mathrm{const}\\) and mass \\(M = \\frac{4}{3}\\pi R^3 \\rho = \\mathrm{const}\\) yields \\(B \\propto R^{-2}\\) and \\(\\rho \\propto R^{-3} \\implies R \\propto \\rho^{-1/3}\\), hence <strong>\\(B \\propto R^{-2} \\propto \\rho^{2/3}\\)</strong>. Contracting from \\(R_0 = 0.0700\\ \\mathrm{pc} = 14{,}438\\ \\mathrm{AU}\\) to \\(R_1 = 200\\ \\mathrm{AU}\\) (linear factor \\(R_0/R_1 = 72.19\\)):</p>
<p>$$ B_1 = B_0\\left(\\frac{R_0}{R_1}\\right)^2 = (35.0\\ \\mu\\mathrm{G})(72.19)^2 = 1.824 \\times 10^5\\ \\mu\\mathrm{G} = \\mathbf{182\\ \\mathrm{mG}} \\ (0.182\\ \\mathrm{G}) $$</p>
<p>Expressing magnetic energy in terms of conserved \\(\\Phi_B = \\pi R^2 B\\):</p>
<p>$$ U_B = \\frac{2\\pi R^3 B^2}{3\\mu_0} = \\frac{2\\Phi_B^2}{3\\pi\\mu_0 R} \\implies \\frac{U_B}{|U_g|} = \\frac{10}{9\\pi\\mu_0 G}\\left(\\frac{\\Phi_B}{M}\\right)^2 = \\mathrm{const.} $$</p>
<p>Because both \\(U_B\\) and \\(|U_g|\\) scale identically as \\(R^{-1}\\), ideal flux-freezing alone can never arrest a magnetically supercritical core once collapse begins.</p>`
    },

    // Day 87 — 13.01.2027 (2027-W02)
    "2027-01-13": {
        type: "potd",
        date: "2027-01-13",
        startDate: "2027-01-13",
        endDate: "2027-01-13",
        isoWeek: "2027-W02",
        monthKey: "2027-01",
        uniqueId: "potd_2027_01_13",
        dayNumber: 87,
        scheduledDate: "13.01.2027",
        points: 10.0,
        title: "Synchrotron Cooling Breaks, Relativistic Beaming, and Synchrotron Self-Compton Emission in a Blazar Jet",
        author: "Matei",
        module: "T2 · Radiation Physics & High-Energy Astrophysics",
        difficultyClass: "hard",
        difficultyText: "6.8 / 10.0",
        description: `<p>A blazar at cosmological redshift \\(z = 0.300\\) launches a relativistic plasma jet with bulk Lorentz factor \\(\\Gamma = 12.0\\) inclined at viewing angle \\(\\theta_{\\mathrm{obs}} = 3.50^\\circ\\) to Earth's line of sight. A compact spherical emission blob of comoving radius \\(R' = 1.50 \\times 10^{14}\\ \\mathrm{m}\\) carries a tangled comoving magnetic field \\(B' = 0.800\\ \\mathrm{G} = 8.00 \\times 10^{-5}\\ \\mathrm{T}\\), a bolometric comoving synchrotron luminosity \\(L_{\\mathrm{syn}}' = 4.00 \\times 10^{35}\\ \\mathrm{W}\\), and relativistic electrons up to Lorentz factor \\(\\gamma = 1.00 \\times 10^4\\) with isotropic pitch angles (\\(\\langle\\sin^2\\alpha\\rangle = 2/3\\)). Use \\(c = 2.9979 \\times 10^8\\ \\mathrm{m\\,s^{-1}}\\), \\(e = 1.6022 \\times 10^{-19}\\ \\mathrm{C}\\), \\(m_e = 9.1094 \\times 10^{-31}\\ \\mathrm{kg}\\), \\(h = 6.6261 \\times 10^{-34}\\ \\mathrm{J\\,s}\\), \\(\\sigma_T = 6.6525 \\times 10^{-29}\\ \\mathrm{m^2}\\), and \\(\\mu_0 = 4\\pi \\times 10^{-7}\\ \\mathrm{T\\,m\\,A^{-1}}\\).</p>
<img src="assets/img/figures/potd/potd_2027_01_13_desc.svg" alt="POTD Day 87 — Relativistic Blazar Jet Cone & Emission Blob Beaming Geometry" class="user-diagram" onclick="window.openImageModal(this)">
<ol type="a" style="padding-left: 20px; line-height: 1.8;">
    <li>Calculate the bulk velocity \\(\\beta = \\sqrt{1 - \\Gamma^{-2}}\\), the relativistic Doppler factor \\(\\delta = [\\Gamma(1 - \\beta\\cos\\theta_{\\mathrm{obs}})]^{-1}\\), the apparent superluminal transverse speed \\(\\beta_{\\mathrm{app}} = \\dfrac{\\beta\\sin\\theta_{\\mathrm{obs}}}{1 - \\beta\\cos\\theta_{\\mathrm{obs}}}\\), and the minimum observed flare variability timescale \\(\\Delta t_{\\mathrm{obs}} = \\dfrac{R'(1 + z)}{c\\,\\delta}\\) (in hours). <em>(2.5 points)</em></li>
    <li>Compute the comoving critical synchrotron frequency \\(\\nu_c' = \\dfrac{3 e B' \\gamma^2}{4\\pi m_e}\\) (taking \\(\\sin\\alpha = 1\\)) for \\(\\gamma = 1.00 \\times 10^4\\), and determine the corresponding observer-frame frequency \\(\\nu_{c,\\mathrm{obs}} = \\nu_c'\\,\\delta/(1 + z)\\) and photon energy \\(E_{\\mathrm{syn,obs}} = h\\nu_{c,\\mathrm{obs}}\\) (in \\(\\mathrm{eV}\\)). <em>(2.5 points)</em></li>
    <li>Compute the comoving magnetic energy density \\(U_B' = B'^2/(2\\mu_0)\\), the pitch-angle-averaged single-electron synchrotron power \\(P_{\\mathrm{syn}}' = \\frac{4}{3}\\sigma_T c\\,\\gamma^2 U_B'\\), and the radiative cooling time \\(t_{\\mathrm{cool}}' = \\gamma m_e c^2 / P_{\\mathrm{syn}}'\\) (in hours) compared against the light-crossing escape time \\(t_{\\mathrm{esc}}' = R'/c\\). Hence find the cooling-break Lorentz factor \\(\\gamma_{\\mathrm{break}}\\) where \\(t_{\\mathrm{cool}}' = t_{\\mathrm{esc}}'\\) and its observed break frequency \\(\\nu_{\\mathrm{break,obs}}\\). <em>(2.5 points)</em></li>
    <li>Check the Thomson scattering condition \\(x_{\\mathrm{KN}} = \\dfrac{4\\gamma h\\nu_c'}{m_e c^2} \\ll 1\\), compute the observed Synchrotron Self-Compton (SSC) peak gamma-ray energy \\(E_{\\mathrm{SSC,obs}} \\simeq \\frac{4}{3}\\gamma^2 E_{\\mathrm{syn,obs}}\\) (in \\(\\mathrm{GeV}\\)), and calculate the Compton dominance ratio \\(L_{\\mathrm{SSC}} / L_{\\mathrm{syn}} = U_{\\mathrm{rad}}' / U_B'\\) using \\(U_{\\mathrm{rad}}' = \\dfrac{L_{\\mathrm{syn}}'}{4\\pi R'^2 c}\\). <em>(2.5 points)</em></li>
</ol>`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 16px;">Concept: Relativistic jet Doppler boosting &amp; superluminal kinematics, synchrotron critical frequency &amp; radiative cooling breaks, and Thomson-regime Synchrotron Self-Compton (SSC) gamma-ray emission.</p>

<img src="assets/img/figures/potd/potd_2027_01_13_sol.svg" alt="POTD Day 87 Solution — Blazar Broadband Synchrotron & SSC SED with Cooling Break and Doppler Curve" class="user-diagram" onclick="window.openImageModal(this)">

<p><strong>(a) Relativistic Beaming, Superluminal Motion &amp; Variability Timescale (2.5 points):</strong><br>
For \\(\\Gamma = 12.0\\) and \\(\\theta_{\\mathrm{obs}} = 3.50^\\circ\\) (\\(\\cos\\theta_{\\mathrm{obs}} = 0.998135,\\ \\sin\\theta_{\\mathrm{obs}} = 0.061049\\)):</p>
<p>$$ \\beta = \\sqrt{1 - \\frac{1}{144}} = \\mathbf{0.996522}, \\qquad 1 - \\beta\\cos\\theta_{\\mathrm{obs}} = 5.3371 \\times 10^{-3} $$</p>
<p>$$ \\delta = \\frac{1}{(12.0)(5.3371 \\times 10^{-3})} = \\mathbf{15.61}, \\qquad \\beta_{\\mathrm{app}} = \\frac{(0.99652)(0.061049)}{5.3371 \\times 10^{-3}} = \\mathbf{11.40} $$</p>
<p>The causal minimum flare timescale measured at Earth (including both beaming compression \\(\\delta^{-1}\\) and cosmological dilation \\(1 + z\\)) is:</p>
<p>$$ \\Delta t_{\\mathrm{obs}} = \\frac{(1.50 \\times 10^{14}\\ \\mathrm{m})(1.300)}{(2.9979 \\times 10^8\\ \\mathrm{m\\,s^{-1}})(15.614)} = 4.166 \\times 10^4\\ \\mathrm{s} = \\mathbf{11.57\\ \\mathrm{hr}} $$</p>

<p><strong>(b) Critical Synchrotron Frequency &amp; Observed Photon Energy (2.5 points):</strong><br>
For \\(\\gamma = 1.00 \\times 10^4\\) in \\(B' = 8.00 \\times 10^{-5}\\ \\mathrm{T}\\):</p>
<p>$$ \\nu_c' = \\frac{3(1.6022 \\times 10^{-19})(8.00 \\times 10^{-5})(10^4)^2}{4\\pi (9.1094 \\times 10^{-31})} = \\mathbf{3.359 \\times 10^{14}\\ \\mathrm{Hz}} $$</p>
<p>Boosting into the observer frame with \\(\\delta/(1 + z) = 15.614 / 1.300 = 12.01\\):</p>
<p>$$ \\nu_{c,\\mathrm{obs}} = (3.359 \\times 10^{14}\\ \\mathrm{Hz})(12.01) = \\mathbf{4.035 \\times 10^{15}\\ \\mathrm{Hz}}, \\qquad E_{\\mathrm{syn,obs}} = \\frac{h\\nu_{c,\\mathrm{obs}}}{e} = \\mathbf{16.69\\ \\mathrm{eV}} $$</p>

<p><strong>(c) Synchrotron Cooling Time &amp; Cooling-Break Lorentz Factor (2.5 points):</strong><br>
The comoving magnetic energy density and radiated synchrotron power at \\(\\gamma = 10^4\\) are:</p>
<p>$$ U_B' = \\frac{(8.00 \\times 10^{-5}\\ \\mathrm{T})^2}{2(4\\pi \\times 10^{-7})} = \\mathbf{2.546 \\times 10^{-3}\\ \\mathrm{J\\,m^{-3}}}, \\qquad P_{\\mathrm{syn}}' = \\frac{4}{3}\\sigma_T c\\,\\gamma^2 U_B' = \\mathbf{6.772 \\times 10^{-15}\\ \\mathrm{W}} $$</p>
<p>Comparing the electron cooling time against the dynamical escape time \\(t_{\\mathrm{esc}}' = R'/c = 5.003 \\times 10^5\\ \\mathrm{s} = \\mathbf{139.0\\ \\mathrm{hr}}\\):</p>
<p>$$ t_{\\mathrm{cool}}' = \\frac{\\gamma m_e c^2}{P_{\\mathrm{syn}}'} = \\frac{(10^4)(8.187 \\times 10^{-14}\\ \\mathrm{J})}{6.772 \\times 10^{-15}\\ \\mathrm{W}} = 1.209 \\times 10^5\\ \\mathrm{s} = \\mathbf{33.59\\ \\mathrm{hr}} \\lt t_{\\mathrm{esc}}' $$</p>
<p>Because \\(t_{\\mathrm{cool}}' \\propto \\gamma^{-1}\\), setting \\(t_{\\mathrm{cool}}'(\\gamma_{\\mathrm{break}}) = t_{\\mathrm{esc}}'\\) gives:</p>
<p>$$ \\gamma_{\\mathrm{break}} = \\frac{3 m_e c^2}{4 \\sigma_T U_B' R'} = 10^4 \\left(\\frac{33.59}{139.0}\\right) = \\mathbf{2417} $$</p>
<p>$$ \\nu_{\\mathrm{break,obs}} = \\nu_{c,\\mathrm{obs}}\\left(\\frac{\\gamma_{\\mathrm{break}}}{10^4}\\right)^2 = \\mathbf{2.36 \\times 10^{14}\\ \\mathrm{Hz}} \\ (E_{\\mathrm{break,obs}} = 0.974\\ \\mathrm{eV},\\ \\text{near-infrared}) $$</p>

<p><strong>(d) SSC Peak Gamma-Ray Energy &amp; Compton Dominance (2.5 points):</strong><br>
In the electron rest frame, the seed synchrotron photon energy is \\(h\\nu_c' = 1.389\\ \\mathrm{eV}\\), giving Klein–Nishina parameter \\(x_{\\mathrm{KN}} = \\dfrac{4(10^4)(1.389\\ \\mathrm{eV})}{5.110 \\times 10^5\\ \\mathrm{eV}} = \\mathbf{0.109} \\ll 1\\), confirming Thomson-regime scattering! Thus the SSC peak sits at:</p>
<p>$$ E_{\\mathrm{SSC,obs}} \\simeq \\frac{4}{3}\\gamma^2 E_{\\mathrm{syn,obs}} = \\frac{4}{3}(10^8)(16.69\\ \\mathrm{eV}) = \\mathbf{2.22\\ \\mathrm{GeV}} $$</p>
<p>The comoving synchrotron radiation energy density and Compton dominance ratio are:</p>
<p>$$ U_{\\mathrm{rad}}' = \\frac{L_{\\mathrm{syn}}'}{4\\pi R'^2 c} = \\frac{4.00 \\times 10^{35}}{4\\pi(1.50 \\times 10^{14})^2(2.9979 \\times 10^8)} = \\mathbf{4.719 \\times 10^{-3}\\ \\mathrm{J\\,m^{-3}}} $$</p>
<p>$$ \\frac{L_{\\mathrm{SSC}}}{L_{\\mathrm{syn}}} = \\frac{U_{\\mathrm{rad}}'}{U_B'} = \\frac{4.719 \\times 10^{-3}}{2.546 \\times 10^{-3}} = \\mathbf{1.85} $$</p>`
    },

    // Day 88 — 14.01.2027 (2027-W02)
    "2027-01-14": {
        type: "potd",
        date: "2027-01-14",
        startDate: "2027-01-14",
        endDate: "2027-01-14",
        isoWeek: "2027-W02",
        monthKey: "2027-01",
        uniqueId: "potd_2027_01_14",
        dayNumber: 88,
        scheduledDate: "14.01.2027",
        points: 10.0,
        title: "Eddington–Barbier Limb Darkening, Two-Stream Radiative Transfer, and the Solar Photospheric Temperature Gradient",
        author: "Matei",
        module: "T5 · Stellar Atmospheres & Radiative Transfer",
        difficultyClass: "hard",
        difficultyText: "7.4 / 10.0",
        description: `<p>Model the solar photosphere (effective temperature \\(T_{\\mathrm{eff}} = 5772\\ \\mathrm{K}\\), apparent angular radius \\(R_{\\odot,\\mathrm{ang}} = 960''\\)) as a plane-parallel, semi-infinite, grey atmosphere in local thermodynamic equilibrium (LTE) with vertical optical depth \\(\\tau \\ge 0\\) increasing inward. Along a ray emerging at angle \\(\\theta\\) from the outward surface normal (\\(\\mu \\equiv \\cos\\theta \\in (0, 1]\\)), the formal solution of the radiative transfer equation is:</p>
<p>$$ I(0, \\mu) = \\int_0^\\infty S(\\tau)\\,e^{-\\tau/\\mu}\\,\\frac{d\\tau}{\\mu}. $$</p>
<p>Use \\(h = 6.6261 \\times 10^{-34}\\ \\mathrm{J\\,s}\\), \\(c = 2.9979 \\times 10^8\\ \\mathrm{m\\,s^{-1}}\\), and \\(k_B = 1.38065 \\times 10^{-23}\\ \\mathrm{J\\,K^{-1}}\\).</p>
<img src="assets/img/figures/potd/potd_2027_01_14_desc.svg" alt="POTD Day 88 — Plane-Parallel Photosphere Slant Optical Depth Geometry" class="user-diagram" onclick="window.openImageModal(this)">
<ol type="a" style="padding-left: 20px; line-height: 1.8;">
    <li>For a linear source function \\(S(\\tau) = a + b\\,\\tau\\), evaluate the formal integral exactly to prove the <strong>Eddington–Barbier relation</strong> \\(I(0, \\mu) = S(\\tau = \\mu)\\). Express the normalized limb-darkening profile \\(I(0, \\mu) / I(0, 1) = 1 - u(1 - \\mu)\\) and find the linear limb-darkening coefficient \\(u\\) in terms of \\(a\\) and \\(b\\). <em>(2.5 points)</em></li>
    <li>In a grey radiative-equilibrium atmosphere, the Eddington moments obey \\(\\frac{dH}{d\\tau} = 0\\) (constant flux \\(F = 4\\pi H = \\sigma T_{\\mathrm{eff}}^4\\)) and \\(\\frac{dK}{d\\tau} = H\\) with Eddington closure \\(K = J/3\\), LTE condition \\(S(\\tau) = J(\\tau) = \\frac{\\sigma}{\\pi}T(\\tau)^4\\), and two-stream surface boundary condition \\(J(0) = 2 H\\). Derive the photospheric temperature stratification \\(T(\\tau)^4 = \\frac{3}{4}T_{\\mathrm{eff}}^4\\left(\\tau + \\frac{2}{3}\\right)\\), show that \\(T(\\tau = 2/3) = T_{\\mathrm{eff}}\\), find the skin temperature ratio \\(T_0 / T_{\\mathrm{eff}}\\), and deduce the exact bolometric limb-darkening coefficient \\(u_{\\mathrm{bol}}\\). <em>(2.5 points)</em></li>
    <li>Evaluate the Sun's skin temperature \\(T_0 = T(0)\\), its disk-center photospheric temperature \\(T(\\tau = 1)\\), and \\(T(\\tau = 0.20)\\). Applying the monochromatic Eddington–Barbier approximation \\(I_\\lambda(0, \\mu) \\approx B_\\lambda(T(\\tau = \\mu))\\), compute the exact limb-to-center intensity ratio \\(I_\\lambda(\\mu = 0.20) / I_\\lambda(\\mu = 1.00)\\) and effective linear coefficient \\(u_\\lambda\\) at violet (\\(\\lambda_1 = 400\\ \\mathrm{nm}\\)) and near-infrared (\\(\\lambda_2 = 1600\\ \\mathrm{nm}\\)). Explain physically why solar limb darkening is much stronger at blue wavelengths than in the infrared. <em>(2.5 points)</em></li>
    <li>On the projected solar disk of angular radius \\(R_{\\odot,\\mathrm{ang}} = 960''\\), calculate the exact angular distance \\(r\\) from disk center (in arcseconds and as a fraction of \\(R_{\\odot,\\mathrm{ang}}\\)) corresponding to \\(\\mu = 0.20\\). Finally, integrate \\(F = 2\\pi\\int_0^1 I(0, \\mu)\\,\\mu\\,d\\mu\\) for linear limb darkening to prove \\(\\dfrac{F}{\\pi I(0, 1)} = 1 - \\dfrac{u}{3}\\), and evaluate this ratio for \\(u_{\\mathrm{bol}} = 0.600\\). <em>(2.5 points)</em></li>
</ol>`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 16px;">Concept: Formal radiative transfer integration, Eddington grey photospheric stratification, wavelength dependence of Planck sensitivity in limb darkening, and disk-averaged flux integration.</p>

<img src="assets/img/figures/potd/potd_2027_01_14_sol.svg" alt="POTD Day 88 Solution — Wavelength-Dependent Solar Limb Darkening & Grey Photospheric Temperature Profile" class="user-diagram" onclick="window.openImageModal(this)">

<p><strong>(a) Exact Proof of the Eddington–Barbier Relation (2.5 points):</strong><br>
Substituting \\(S(\\tau) = a + b\\,\\tau\\) and letting \\(x = \\tau / \\mu\\) (\\(d\\tau/\\mu = dx\\)):</p>
<p>$$ I(0, \\mu) = \\int_0^\\infty (a + b\\,\\mu x)\\,e^{-x}\\,dx = a\\underbrace{\\int_0^\\infty e^{-x}\\,dx}_{=1} + b\\,\\mu\\underbrace{\\int_0^\\infty x e^{-x}\\,dx}_{=1} = a + b\\,\\mu = \\mathbf{S(\\tau = \\mu)} $$</p>
<p>Dividing by the disk-center intensity \\(I(0, 1) = a + b\\):</p>
<p>$$ \\frac{I(0, \\mu)}{I(0, 1)} = \\frac{a + b\\mu}{a + b} = 1 - \\frac{b}{a + b}(1 - \\mu) \\implies \\mathbf{u = \\frac{b}{a + b}} $$</p>

<p><strong>(b) Grey Eddington Stratification &amp; Bolometric Limb Darkening (2.5 points):</strong><br>
Integrating \\(dK/d\\tau = H = \\mathrm{const}\\) with \\(K = J/3\\) yields \\(J(\\tau) = 3 H\\tau + J(0)\\). Applying the two-stream surface boundary condition \\(J(0) = 2H\\) and \\(4\\pi H = \\sigma T_{\\mathrm{eff}}^4\\):</p>
<p>$$ S(\\tau) = J(\\tau) = 3H\\left(\\tau + \\frac{2}{3}\\right) = \\frac{3\\sigma T_{\\mathrm{eff}}^4}{4\\pi}\\left(\\tau + \\frac{2}{3}\\right) \\implies \\mathbf{T(\\tau)^4 = \\frac{3}{4}T_{\\mathrm{eff}}^4\\left(\\tau + \\frac{2}{3}\\right)} $$</p>
<p>Directly from this formula: at \\(\\tau = 2/3\\), \\(T(2/3)^4 = \\frac{3}{4}(\\frac{4}{3})T_{\\mathrm{eff}}^4 \\implies \\mathbf{T(2/3) = T_{\\mathrm{eff}}}\\); at \\(\\tau = 0\\), \\(\\mathbf{T_0 / T_{\\mathrm{eff}} = (1/2)^{1/4} = 0.8409}\\). Writing \\(S(\\tau) \\propto \\frac{2}{3} + \\tau\\) gives \\(a = 2/3,\\ b = 1\\), so:</p>
<p>$$ u_{\\mathrm{bol}} = \\frac{b}{a + b} = \\frac{1}{2/3 + 1} = \\mathbf{\\frac{3}{5} = 0.600} $$</p>

<p><strong>(c) Solar Photospheric Temperatures &amp; Wavelength-Dependent Limb Darkening (2.5 points):</strong><br>
With \\(T_{\\mathrm{eff}} = 5772\\ \\mathrm{K}\\):</p>
<p>$$ T_0 = 5772\\,(0.50)^{1/4} = \\mathbf{4854\\ \\mathrm{K}}, \\qquad T(1.00) = 5772\\,(1.25)^{1/4} = \\mathbf{6103\\ \\mathrm{K}}, \\qquad T(0.20) = 5772\\,(0.65)^{1/4} = \\mathbf{5183\\ \\mathrm{K}} $$</p>
<p>Using \\(I_\\lambda(0, \\mu) / I_\\lambda(0, 1) = \\dfrac{\\exp(hc/\\lambda k_B T(1)) - 1}{\\exp(hc/\\lambda k_B T(0.20)) - 1}\\) with \\(hc/k_B = 1.4388 \\times 10^7\\ \\mathrm{nm\\,K}\\):</p>
<ul style="padding-left: 20px; line-height: 1.8;">
    <li><strong>Violet (\\(\\lambda_1 = 400\\ \\mathrm{nm}\\)):</strong> \\(x(1) = 5.894,\\ x(0.20) = 6.940 \\implies \\dfrac{I_{400}(0.20)}{I_{400}(1.00)} = \\mathbf{0.351}\\), effective \\(u_{400} = (1 - 0.351)/0.80 = \\mathbf{0.812}\\).</li>
    <li><strong>Near-IR (\\(\\lambda_2 = 1600\\ \\mathrm{nm}\\)):</strong> \\(x(1) = 1.473,\\ x(0.20) = 1.735 \\implies \\dfrac{I_{1600}(0.20)}{I_{1600}(1.00)} = \\mathbf{0.720}\\), effective \\(u_{1600} = (1 - 0.720)/0.80 = \\mathbf{0.349}\\).</li>
</ul>
<p><strong>Physical explanation:</strong> Near the limb (\\(\\mu \\to 0\\)), slant sightlines reach unit optical depth \\(\\tau = \\mu\\) at shallower, cooler layers. In the violet (Wien side, \\(hc/\\lambda k_B T \\gg 1\\)), \\(B_\\lambda \\propto e^{-hc/\\lambda k_B T}\\) drops exponentially with temperature, whereas in the near-IR (approaching the Rayleigh–Jeans limit) \\(B_\\lambda \\propto T\\) drops only linearly, producing much milder limb darkening.</p>

<p><strong>(d) Projected Limb Radius &amp; Disk-Averaged Flux Ratio (2.5 points):</strong><br>
Because \\(\\mu = \\cos\\theta = \\sqrt{1 - (r / R_{\\odot,\\mathrm{ang}})^2}\\), at \\(\\mu = 0.20\\):</p>
<p>$$ \\frac{r}{R_{\\odot,\\mathrm{ang}}} = \\sqrt{1 - 0.20^2} = \\sqrt{0.96} = \\mathbf{0.9798}, \\qquad r = 0.9798 \\times 960'' = \\mathbf{940.6''} $$</p>
<p>Integrating the emergent flux over the visible hemisphere \\(\\mu \\in [0, 1]\\):</p>
<p>$$ F = 2\\pi I(0, 1) \\int_0^1 \\left[(1 - u)\\mu + u\\mu^2\\right] d\\mu = 2\\pi I(0, 1)\\left(\\frac{1 - u}{2} + \\frac{u}{3}\\right) = \\pi I(0, 1)\\left(1 - \\frac{u}{3}\\right) $$</p>
<p>Thus \\(\\mathbf{F / (\\pi I(0, 1)) = 1 - u/3}\\); for \\(u_{\\mathrm{bol}} = 0.600\\), the mean disk surface brightness equals <strong>\\(0.800\\)</strong> (\\(80\\%\\)) of the disk-center brightness.</p>`
    }
};

// ============================================================================
// 2. PROBLEM OF THE WEEK (POTW) — ISO WEEK INDEXED (10.0 POINTS EACH)
// ============================================================================
export const potwByWeek = {
    // Week 01 — 2026-W43 (19.10.2026 – 25.10.2026)
    "2026-W43": {
        type: "potw",
        isoWeek: "2026-W43",
        startDate: "2026-10-19",
        endDate: "2026-10-25",
        monthKey: "2026-10",
        uniqueId: "potw_2026_w1",
        weekNumber: 1,
        scheduledDate: "19.10.2026 – 25.10.2026",
        points: 10.0,
        title: "Planets and Coordinates",
        author: "Mihai",
        module: "T1 · Positional Astronomy & Orbital Elements",
        difficultyClass: "medium",
        difficultyText: "5.4 / 10.0",
        description: `<p>Alex the astrophotographer arrives in the Astrobin stellar system to take the photo that will help him win the Image of the Day contest. The system consists of an Earth-like planet (at \\(1\\text{ AU}\\) from the central star \\(1\\ M_\\odot\\)) and 4 outer planets on circular orbits. Alex plans to image the next planetary alignment, and he memorized the orbital parameters of the four outer planets (where \\(\\Omega\\) is the longitude of the ascending node, \\(\\phi = u\\) is the argument of latitude in the orbital plane measured from the ascending node, \\(i\\) is the inclination relative to the ecliptic, and \\(T\\) is the orbital period). The Earth-like planet has axial tilt \\(\\varepsilon = 23.44^\\circ\\).</p>
<img src="assets/img/figures/rotations/potw_2026_w1_desc.svg" alt="3D orbital elements (Omega, i, phi, r) and ecliptic-to-equatorial reference frame" class="user-diagram" onclick="window.openImageModal(this)">
<p><strong>Part I — Calculating Coordinates (5.0 Points):</strong></p>
<ol style="padding-left: 20px; line-height: 1.8;">
    <li>Find expressions for the heliocentric Cartesian coordinates \\((x_{\\text{ecl}}, y_{\\text{ecl}}, z_{\\text{ecl}})\\) of a planet \\(P\\) in the <em>ecliptic frame</em> in terms of its orbital radius \\(r = T^{2/3}\\text{ AU}\\), \\(\\Omega\\), \\(\\phi\\), and \\(i\\). <em>(1.5 points)</em></li>
    <li>Find the heliocentric Cartesian coordinates \\((x_{\\text{eq}}, y_{\\text{eq}}, z_{\\text{eq}})\\) of \\(P\\) in the <em>equatorial frame</em> in terms of the ecliptic coordinates and axial tilt \\(\\varepsilon\\). <em>(1.5 points)</em></li>
    <li>Find the geocentric Cartesian coordinates \\((X, Y, Z)\\) of \\(P\\) given Earth's heliocentric ecliptic longitude \\(\\lambda_\\oplus\\). <em>(1.0 point)</em></li>
    <li>Convert \\((X, Y, Z)\\) into spherical equatorial coordinates \\((\\alpha, \\delta)\\). <em>(1.0 point)</em></li>
</ol>
<p><strong>Part II — Planetary Alignment (5.0 Points):</strong></p>
<ol style="padding-left: 20px; line-height: 1.8;">
    <li>Given 3 points \\(P_1, P_2, P_3\\) on the celestial sphere with coordinates \\((\\alpha_k, \\delta_k)\\), find the mathematical condition that all 3 lie on a single great circle. <em>(2.0 points)</em></li>
    <li>Which 3 of the 4 given planets are aligned on a great circle? <em>(1.5 points)</em></li>
    <li>Find the angular distances between the 3 aligned planets. <em>(1.5 points)</em></li>
</ol>
<table style="width:100%; border-collapse:collapse; margin-top:14px; font-family:var(--font-mono); font-size:0.82rem;">
    <thead>
        <tr style="border-bottom:1px solid var(--border-light); color:var(--accent-blue); text-align:left;">
            <th style="padding:8px;">Parameter</th>
            <th style="padding:8px;">AstrobinA</th>
            <th style="padding:8px;">AstrobinB</th>
            <th style="padding:8px;">AstrobinC</th>
            <th style="padding:8px;">AstrobinD</th>
        </tr>
    </thead>
    <tbody>
        <tr style="border-bottom:1px solid var(--border-subtle);">
            <td style="padding:8px;">\\(\\Omega\\)</td>
            <td style="padding:8px;">\\(45^\\circ\\)</td>
            <td style="padding:8px;">\\(50^\\circ\\)</td>
            <td style="padding:8px;">\\(48^\\circ\\)</td>
            <td style="padding:8px;">\\(55^\\circ\\)</td>
        </tr>
        <tr style="border-bottom:1px solid var(--border-subtle);">
            <td style="padding:8px;">\\(\\phi\\)</td>
            <td style="padding:8px;">\\(60.5^\\circ\\)</td>
            <td style="padding:8px;">\\(65.1^\\circ\\)</td>
            <td style="padding:8px;">\\(63.0^\\circ\\)</td>
            <td style="padding:8px;">\\(68.3^\\circ\\)</td>
        </tr>
        <tr style="border-bottom:1px solid var(--border-subtle);">
            <td style="padding:8px;">\\(i\\)</td>
            <td style="padding:8px;">\\(4.2^\\circ\\)</td>
            <td style="padding:8px;">\\(5.8^\\circ\\)</td>
            <td style="padding:8px;">\\(2.1^\\circ\\)</td>
            <td style="padding:8px;">\\(7.1^\\circ\\)</td>
        </tr>
        <tr>
            <td style="padding:8px;">\\(T\\)</td>
            <td style="padding:8px;">\\(2.0\\text{ yrs}\\)</td>
            <td style="padding:8px;">\\(4.0\\text{ yrs}\\)</td>
            <td style="padding:8px;">\\(12.0\\text{ yrs}\\)</td>
            <td style="padding:8px;">\\(8.0\\text{ yrs}\\)</td>
        </tr>
    </tbody>
</table>`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 16px;">Concept: 3D Euler orbital-to-ecliptic-to-equatorial frame transformations, coplanarity of unit vectors on the celestial sphere, and great-circle arc distances.</p>

<img src="assets/img/figures/rotations/potw_2026_w1_sol.svg" alt="Exact heliocentric ecliptic sky map showing great-circle alignment of AstrobinA, B, and D" class="user-diagram" onclick="window.openImageModal(this)">

<p><strong>Part I — Calculating Coordinates (5.0 Points)</strong></p>
<p><strong>1. Heliocentric Ecliptic Cartesian Coordinates (1.5 points):</strong><br>
In the planet's orbital plane relative to the ascending node, its position is \\((r\\cos\\phi, r\\sin\\phi, 0)\\) with \\(r = T^{2/3}\\text{ AU}\\). Rotating around the line of nodes by inclination \\(-i\\) and then around the ecliptic \\(z\\)-axis by \\(-\\Omega\\) gives:</p>
<p>$$ \\begin{aligned}
x_{\\text{ecl}} &= r\\big(\\cos\\Omega\\cos\\phi - \\sin\\Omega\\sin\\phi\\cos i\\big) \\\\
y_{\\text{ecl}} &= r\\big(\\sin\\Omega\\cos\\phi + \\cos\\Omega\\sin\\phi\\cos i\\big) \\\\
z_{\\text{ecl}} &= r\\sin\\phi\\sin i
\\end{aligned} $$</p>

<p><strong>2. Heliocentric Equatorial Cartesian Coordinates (1.5 points):</strong><br>
Rotating around the vernal equinox (\\(x\\)-axis) by the obliquity of the ecliptic \\(-\\varepsilon\\):</p>
<p>$$ \\begin{pmatrix} x_{\\text{eq}} \\\\ y_{\\text{eq}} \\\\ z_{\\text{eq}} \\end{pmatrix} = \\begin{pmatrix} 1 & 0 & 0 \\\\ 0 & \\cos\\varepsilon & -\\sin\\varepsilon \\\\ 0 & \\sin\\varepsilon & \\cos\\varepsilon \\end{pmatrix} \\begin{pmatrix} x_{\\text{ecl}} \\\\ y_{\\text{ecl}} \\\\ z_{\\text{ecl}} \\end{pmatrix} = \\begin{pmatrix} x_{\\text{ecl}} \\\\ y_{\\text{ecl}}\\cos\\varepsilon - z_{\\text{ecl}}\\sin\\varepsilon \\\\ y_{\\text{ecl}}\\sin\\varepsilon + z_{\\text{ecl}}\\cos\\varepsilon \\end{pmatrix} $$</p>

<p><strong>3. Geocentric Equatorial Cartesian Coordinates (1.0 point):</strong><br>
With the Earth-like planet at \\(R_\\oplus = 1\\text{ AU}\\) and ecliptic longitude \\(\\lambda_\\oplus\\), its heliocentric equatorial coordinates are \\((\\cos\\lambda_\\oplus, \\sin\\lambda_\\oplus\\cos\\varepsilon, \\sin\\lambda_\\oplus\\sin\\varepsilon)\\). Subtracting Earth's position vector yields:</p>
<p>$$ X = x_{\\text{eq}} - \\cos\\lambda_\\oplus, \\qquad Y = y_{\\text{eq}} - \\sin\\lambda_\\oplus\\cos\\varepsilon, \\qquad Z = z_{\\text{eq}} - \\sin\\lambda_\\oplus\\sin\\varepsilon $$</p>

<p><strong>4. Spherical Equatorial Coordinates \\((\\alpha, \\delta)\\) (1.0 point):</strong><br>
With geocentric distance \\(\\Delta = \\sqrt{X^2 + Y^2 + Z^2}\\):</p>
<p>$$ \\delta = \\arcsin\\!\\left(\\frac{Z}{\\sqrt{X^2 + Y^2 + Z^2}}\\right) = \\arctan\\!\\left(\\frac{Z}{\\sqrt{X^2 + Y^2}}\\right), \\qquad \\alpha = \\operatorname{atan2}(Y, X) \\pmod{2\\pi} $$</p>

<hr style="border:none; border-top:1px solid var(--border-subtle); margin:16px 0;">

<p><strong>Part II — Planetary Alignment (5.0 Points)</strong></p>
<p><strong>1. Mathematical Great-Circle Condition (2.0 points):</strong><br>
Three points \\(P_1, P_2, P_3\\) on the celestial sphere lie on a single great circle if and only if their unit direction vectors \\(\\hat{\\mathbf{u}}_k = (\\cos\\delta_k\\cos\\alpha_k, \\cos\\delta_k\\sin\\alpha_k, \\sin\\delta_k)\\) are coplanar (their scalar triple product vanishes):</p>
<p>$$ \\hat{\\mathbf{u}}_1 \\cdot (\\hat{\\mathbf{u}}_2 \\times \\hat{\\mathbf{u}}_3) = \\det\\begin{pmatrix} \\cos\\delta_1\\cos\\alpha_1 & \\cos\\delta_1\\sin\\alpha_1 & \\sin\\delta_1 \\\\ \\cos\\delta_2\\cos\\alpha_2 & \\cos\\delta_2\\sin\\alpha_2 & \\sin\\delta_2 \\\\ \\cos\\delta_3\\cos\\alpha_3 & \\cos\\delta_3\\sin\\alpha_3 & \\sin\\delta_3 \\end{pmatrix} = 0 $$</p>
<p>Dividing each row by \\(\\cos\\delta_k\\) and expanding the determinant gives the equivalent trigonometric condition:</p>
<p>$$ \\tan\\delta_1\\sin(\\alpha_2 - \\alpha_3) + \\tan\\delta_2\\sin(\\alpha_3 - \\alpha_1) + \\tan\\delta_3\\sin(\\alpha_1 - \\alpha_2) = 0 $$</p>
<p>(Because orthogonal frame rotations preserve great circles, this identical formula also holds in ecliptic coordinates \\((\\lambda_k, \\beta_k)\\).)</p>

<p><strong>2. Identifying the 3 Aligned Planets (1.5 points):</strong><br>
Computing the ecliptic spherical coordinates \\(\\sin\\beta = \\sin\\phi\\sin i\\) and \\(\\tan(\\lambda - \\Omega) = \\tan\\phi\\cos i\\) (along with \\(r = T^{2/3}\\)) for each planet:</p>
<ul>
    <li><strong>AstrobinA (\\(r_A = 1.5874\\text{ AU}\\)):</strong> \\(\\lambda_A = 105.434^\\circ,\\ \\beta_A = 3.655^\\circ\\) (\\(\\tan\\beta_A = 0.06387\\))</li>
    <li><strong>AstrobinB (\\(r_B = 2.5198\\text{ AU}\\)):</strong> \\(\\lambda_B = 114.988^\\circ,\\ \\beta_B = 5.259^\\circ\\) (\\(\\tan\\beta_B = 0.09205\\))</li>
    <li><strong>AstrobinC (\\(r_C = 5.2415\\text{ AU}\\)):</strong> \\(\\lambda_C = 110.985^\\circ,\\ \\beta_C = 1.871^\\circ\\) (\\(\\tan\\beta_C = 0.03267\\))</li>
    <li><strong>AstrobinD (\\(r_D = 4.0000\\text{ AU}\\)):</strong> \\(\\lambda_D = 123.148^\\circ,\\ \\beta_D = 6.594^\\circ\\) (\\(\\tan\\beta_D = 0.11561\\))</li>
</ul>
<p>Testing the coplanarity determinant for <strong>AstrobinA, AstrobinB, and AstrobinD</strong> gives \\(\\det(\\hat{\\mathbf{u}}_A, \\hat{\\mathbf{u}}_B, \\hat{\\mathbf{u}}_D) = +2.4 \\times 10^{-4} \\approx 0\\) (whereas AstrobinC at \\(\\lambda_C = 110.99^\\circ\\) lies \\(\\sim 2.7^\\circ\\) below the great circle connecting A, B, and D). Thus, the 3 aligned planets are <strong>AstrobinA, AstrobinB, and AstrobinD</strong>.</p>

<p><strong>3. Angular Distances Between the Aligned Planets (1.5 points):</strong><br>
Using the spherical law of cosines \\(\\cos\\theta_{jk} = \\hat{\\mathbf{u}}_j \\cdot \\hat{\\mathbf{u}}_k = \\sin\\beta_j\\sin\\beta_k + \\cos\\beta_j\\cos\\beta_k\\cos(\\lambda_j - \\lambda_k)\\):</p>
<ul>
    <li><strong>Heliocentric angular separations:</strong>
    $$ \\theta_{AB} = \\mathbf{9.66^\\circ}, \\qquad \\theta_{BD} = \\mathbf{8.23^\\circ}, \\qquad \\theta_{AD} = \\theta_{AB} + \\theta_{BD} = \\mathbf{17.89^\\circ} $$</li>
    <li><strong>Geocentric evaluation at \\(\\lambda_\\oplus = 0^\\circ\\):</strong> \\(\\theta_{AB,\\mathrm{geo}} = \\mathbf{1.71^\\circ}\\), \\(\\theta_{BD,\\mathrm{geo}} = \\mathbf{2.01^\\circ}\\), and \\(\\theta_{AD,\\mathrm{geo}} = \\mathbf{2.99^\\circ}\\).</li>
</ul>`
    },

    // Week 02 — 2026-W44 (26.10.2026 – 01.11.2026)
    "2026-W44": {
        type: "potw",
        isoWeek: "2026-W44",
        startDate: "2026-10-26",
        endDate: "2026-11-01",
        monthKey: "2026-10",
        uniqueId: "potw_2026_w2",
        weekNumber: 2,
        scheduledDate: "26.10.2026 – 01.11.2026",
        points: 10.0,
        title: "The Solar Sail Telescope — A Non-Collinear Radiative Equilibrium",
        author: "Albert",
        module: "T1 · Non-Keplerian Three-Body & Radiation Mechanics",
        difficultyClass: "hard",
        difficultyText: "7.5 / 10.0",
        description: `<p>A scientific agency proposes to place an automated space telescope of mass \\(m = 100\\text{ kg}\\) in a stationary position relative to the Earth, on the Sun-facing side of the Earth, equipped with a perfectly reflecting flat solar sail of area \\(A\\).</p>
<p>Unlike the classical collinear \\(L_1\\) Lagrange configuration, the unit sail normal \\(\\mathbf{n}\\) is tilted at a fixed pitch angle \\(\\theta\\) relative to the outward radial unit vector \\(\\mathbf{e}_r\\) from the Sun, generating both radial and transverse radiation-pressure acceleration components.</p>

<img src="assets/img/figures/rotations/potw_2026_w2_desc.svg" alt="Tilted solar sail geometry in the rotating Sun-Earth frame with pitch angle theta" class="user-diagram" onclick="window.openImageModal(this)">

<div class="task-box" style="margin-top: 18px; border-left: 3px solid var(--accent-blue); background: var(--bg-sidebar); padding: 18px 22px; border-radius: var(--radius-md); margin-bottom: 16px;">
    <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:10px;">
        <strong style="color:var(--text-pure); font-size:1.02rem;">Part I — Calibration of the Solar Sail</strong>
        <span style="font-family:var(--font-mono); font-size:0.75rem; color:var(--accent-gold); background:rgba(255,207,92,0.12); padding:3px 9px; border-radius:6px;">2.0 Points</span>
    </div>
    <p style="font-size:0.92rem; color:var(--text-main); margin-bottom:12px;">
        Starting from rest at the solar surface \\(r_0 = R_\\odot = 6.96 \\times 10^8\\text{ m}\\) with normal solar incidence (\\(\\theta = 0\\)), a test telescope accelerates radially outward to \\(r_f = 2R_\\odot = 1.392 \\times 10^9\\text{ m}\\) in elapsed flight time \\(t_f = 3656\\text{ s}\\).
    </p>
    <ol type="a" style="padding-left: 20px; line-height: 1.85; font-size: 0.92rem;">
        <li>Show that the sail lightness number satisfies \\(\\beta \\equiv \\frac{F_{\\text{rad}}}{F_{g,\\odot}} = \\frac{L_\\odot A}{2\\pi c G M_\\odot m}\\).</li>
        <li>Derive the exact analytic flight time \\(t_f\\) for outward radial motion from \\(R_\\odot\\) to \\(r_f\\) in terms of \\(R_\\odot, G, M_\\odot\\), and \\(\\beta\\).</li>
        <li>Determine the numerical values of the lightness number \\(\\beta\\) and the sail area-to-mass ratio \\(A/m\\).</li>
        <li>Verify whether the telescope achieves parabolic/hyperbolic solar escape.</li>
    </ol>
</div>

<div class="task-box" style="border-left: 3px solid var(--accent-purple); background: var(--bg-sidebar); padding: 18px 22px; border-radius: var(--radius-md); margin-bottom: 16px;">
    <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:10px;">
        <strong style="color:var(--text-pure); font-size:1.02rem;">Part II — Non-Collinear Equilibrium in the Rotating Frame</strong>
        <span style="font-family:var(--font-mono); font-size:0.75rem; color:var(--accent-gold); background:rgba(255,207,92,0.12); padding:3px 9px; border-radius:6px;">3.0 Points</span>
    </div>
    <p style="font-size:0.92rem; color:var(--text-main); margin-bottom:12px;">
        The operational sail normal \\(\\mathbf{n}\\) is tilted so that the radial component of radiation acceleration satisfies:
        $$ \\mathbf{a}_{\\text{rad}} \\cdot \\mathbf{e}_r = 0.10\\,\\frac{G M_\\odot}{\\rho_\\odot^2} $$
        where \\(\\rho_\\odot\\) is the heliocentric distance.
    </p>
    <ol type="a" style="padding-left: 20px; line-height: 1.85; font-size: 0.92rem;">
        <li>Prove that \\(\\beta\\cos^3\\theta = 0.10\\) and calculate the tilt angle \\(\\theta\\) in degrees.</li>
        <li>Explain physically why a static equilibrium relative to Earth cannot lie along the collinear Sun–Earth line (\\(y = 0\\)) and must be displaced to \\(y \\ne 0\\).</li>
        <li>Write the coupled algebraic equations of equilibrium for \\((x, y)\\) in the dimensionless rotating barycentric reference frame.</li>
        <li>Compute the non-collinear equilibrium coordinates \\((x, y)\\) and the distance from Earth \\(d_E\\) to 3 significant figures.</li>
    </ol>
</div>

<div class="task-box" style="border-left: 3px solid var(--accent-gold); background: var(--bg-sidebar); padding: 18px 22px; border-radius: var(--radius-md); margin-bottom: 16px;">
    <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:10px;">
        <strong style="color:var(--text-pure); font-size:1.02rem;">Part III — Linear Stability Analysis</strong>
        <span style="font-family:var(--font-mono); font-size:0.75rem; color:var(--accent-gold); background:rgba(255,207,92,0.12); padding:3px 9px; border-radius:6px;">2.5 Points</span>
    </div>
    <p style="font-size:0.92rem; color:var(--text-main); margin-bottom:12px;">
        Consider small planar perturbations \\(\\boldsymbol{\\xi} = (\\delta x, \\delta y)^T\\) around the non-collinear equilibrium point governed by:
        $$ \\ddot{\\boldsymbol{\\xi}} + 2\\omega(\\hat{\\mathbf{z}} \\times \\dot{\\boldsymbol{\\xi}}) = \\mathbf{J}\\,\\boldsymbol{\\xi} $$
    </p>
    <ol type="a" style="padding-left: 20px; line-height: 1.85; font-size: 0.92rem;">
        <li>Derive the quartic characteristic polynomial in eigenvalue \\(\\lambda\\).</li>
        <li>Compute all four characteristic eigenvalues \\(\\lambda_{1,2,3,4}\\).</li>
        <li>Classify the orbital stability and determine the exponential \\(e\\)-folding instability timescale \\(\\tau_{\\text{inst}}\\) in days.</li>
    </ol>
</div>

<div class="task-box" style="border-left: 3px solid var(--accent-green); background: var(--bg-sidebar); padding: 18px 22px; border-radius: var(--radius-md);">
    <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:10px;">
        <strong style="color:var(--text-pure); font-size:1.02rem;">Part IV &amp; V — Control Sensitivity &amp; Physical Limits</strong>
        <span style="font-family:var(--font-mono); font-size:0.75rem; color:var(--accent-gold); background:rgba(255,207,92,0.12); padding:3px 9px; border-radius:6px;">2.5 Points</span>
    </div>
    <ol type="a" style="padding-left: 20px; line-height: 1.85; font-size: 0.92rem;">
        <li>Compute the sensitivity derivative \\(\\left.\\frac{d(d_E)}{d\\varepsilon}\\right|_{\\varepsilon=0}\\) where the effective radiation parameter is perturbed by \\(0.10(1 + \\varepsilon)\\).</li>
        <li>Find the resulting equilibrium displacement \\(|\\Delta d_E|\\) for a \\(1.0\\%\\) radial control error (\\(\\varepsilon = 0.01\\)).</li>
        <li>Analyze the asymptotic behavior of the system in the limits \\(\\theta \\to 0\\) (normal incidence) and \\(\\theta \\to \\pi/2\\) (grazing incidence), identifying the classical Lagrange point recovered when \\(\\theta \\to \\pi/2\\).</li>
    </ol>
</div>`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 16px;">Official Solution &amp; Rubric: Solar sail lightness number calibration, radial Keplerian quadrature, non-collinear artificial Lagrange equilibria, and fourth-order Hill–Routh linear stability.</p>

<img src="assets/img/figures/rotations/potw_2026_w2_sol.svg" alt="Rotating-frame solar sail equilibrium locus near Earth and exact force-balance vectors" class="user-diagram" onclick="window.openImageModal(this)">

<p><strong>Part I — Calibration of the Solar Sail (2.0 Points)</strong></p>
<p><strong>(a) Lightness Number \\(\\beta\\) (0.5 points):</strong><br>
At distance \\(r\\) from the Sun, the solar irradiance is \\(S(r) = \\frac{L_\\odot}{4\\pi r^2}\\). A perfectly reflecting flat sail at normal incidence (\\(\\theta = 0\\)) experiences radiation pressure \\(P_{\\text{rad}} = \\frac{2S(r)}{c}\\), yielding repulsive force \\(F_{\\text{rad}} = \\frac{L_\\odot A}{2\\pi c r^2}\\). Dividing by solar gravity \\(F_{g,\\odot} = \\frac{G M_\\odot m}{r^2}\\) gives the distance-independent lightness ratio:
$$ \\beta \\equiv \\frac{F_{\\text{rad}}}{F_{g,\\odot}} = \\frac{L_\\odot A}{2\\pi c G M_\\odot m} $$</p>

<p><strong>(b) Analytic Flight Time \\(t_f\\) (0.5 points):</strong><br>
For \\(\\beta > 1\\) starting from rest at \\(r_0 = R_\\odot\\), energy conservation in the repulsive field \\(\\ddot{r} = \\frac{(\\beta - 1)GM_\\odot}{r^2}\\) gives \\(\\dot{r} = \\sqrt{2(\\beta - 1)GM_\\odot\\left(\\frac{1}{R_\\odot} - \\frac{1}{r}\\right)}\\). Substituting \\(r = R_\\odot\\cosh^2 u\\) integrates to:
$$ t_f = \\sqrt{\\frac{R_\\odot^3}{2(\\beta - 1)GM_\\odot}}\\left[\\sqrt{\\frac{r_f}{R_\\odot}\\left(\\frac{r_f}{R_\\odot} - 1\\right)} + \\ln\\!\\left(\\sqrt{\\frac{r_f}{R_\\odot}} + \\sqrt{\\frac{r_f}{R_\\odot} - 1}\\right)\\right] $$</p>

<p><strong>(c) Numerical Values of \\(\\beta\\) and \\(A/m\\) (0.5 points):</strong><br>
For \\(r_f / R_\\odot = 2\\), the bracket equals \\(\\sqrt{2} + \\ln(1 + \\sqrt{2}) \\approx 2.29559\\). With \\(R_\\odot = 6.96 \\times 10^8\\text{ m}\\), \\(GM_\\odot = 1.3271 \\times 10^{20}\\text{ m}^3\\text{ s}^{-2}\\), and \\(t_f = 3656\\text{ s}\\):
$$ \\beta - 1 = \\frac{R_\\odot^3 [\\sqrt{2} + \\ln(1+\\sqrt{2})]^2}{2GM_\\odot t_f^2} \\approx 0.500 \\implies \\beta = \\mathbf{1.50} $$
Using \\(\\sigma^* = \\frac{L_\\odot}{2\\pi c GM_\\odot} \\approx 1.53 \\times 10^{-3}\\text{ kg m}^{-2}\\), the area-to-mass ratio is:
$$ A/m = \\frac{\\beta}{\\sigma^*} \\approx \\mathbf{980\\text{ m}^2\\text{ kg}^{-1}} \\quad (A \\approx 9.80 \\times 10^4\\text{ m}^2\\text{ for } m = 100\\text{ kg}) $$</p>

<p><strong>(d) Solar Escape Verification (0.5 points):</strong><br>
Because \\(\\beta = 1.50 > 1\\), the net outward radial force is positive at all distances and the asymptotic velocity is hyperbolic:
$$ v_\\infty = \\sqrt{\\frac{2(\\beta - 1)GM_\\odot}{R_\\odot}} \\approx \\mathbf{437\\ \\mathrm{km\\,s^{-1}}} $$</p>

<hr style="border:none; border-top:1px solid var(--border-subtle); margin:16px 0;">

<p><strong>Part II — Non-Collinear Equilibrium in the Rotating Frame (3.0 Points)</strong></p>
<p><strong>(a) Tilt Angle \\(\\theta\\) (0.75 points):</strong><br>
With sail normal \\(\\mathbf{n}\\) tilted by \\(\\theta\\) relative to \\(\\mathbf{e}_r\\), intercepted flux scales as \\(\\cos\\theta\\) and momentum transfer scales as \\(\\cos\\theta\\), so \\(\\mathbf{a}_{\\text{rad}} = \\beta\\frac{GM_\\odot}{\\rho_\\odot^2}\\cos^2\\theta\\,\\mathbf{n}\\). Projecting onto \\(\\mathbf{e}_r\\) gives \\(\\mathbf{a}_{\\text{rad}}\\cdot\\mathbf{e}_r = \\beta\\cos^3\\theta\\frac{GM_\\odot}{\\rho_\\odot^2}\\). Setting \\(\\beta\\cos^3\\theta = 0.10\\) with \\(\\beta = 1.50\\):
$$ \\cos\\theta = \\left(\\frac{0.10}{1.50}\\right)^{1/3} = 15^{-1/3} \\approx 0.40548 \\implies \\theta \\approx \\mathbf{66.1^\\circ} $$</p>

<p><strong>(b)–(d) Equilibrium Position &amp; Off-Axis Coordinates (2.25 points):</strong><br>
Because \\(\\mathbf{a}_{\\text{rad},\\perp} = 0.10\\tan(66.08^\\circ)\\frac{GM_\\odot}{\\rho_\\odot^2} \\approx 0.2254\\frac{GM_\\odot}{\\rho_\\odot^2} \\ne 0\\), a point on the collinear Sun–Earth axis (\\(y = 0\\)) experiences an unbalanced transverse force. To achieve static equilibrium in the rotating frame, the spacecraft must shift off-axis to \\(y \\ne 0\\) where Earth's transverse gravitational pull balances \\(\\mathbf{a}_{\\text{rad},\\perp}\\).</p>
<p>In dimensionless rotating barycentric units (\\(GM_\\odot + GM_\\oplus = 1,\\ R_{\\odot\\oplus} = 1,\\ \\omega = 1,\\ \\mu = 3.003 \\times 10^{-6}\\)):
$$ x - \\frac{(1-\\mu)(x+\\mu)}{\\rho_\\odot^3} - \\frac{\\mu(x - 1 + \\mu)}{d_E^3} + a_{\\text{rad},x} = 0 $$
$$ y - \\frac{(1-\\mu)y}{\\rho_\\odot^3} - \\frac{\\mu y}{d_E^3} + a_{\\text{rad},y} = 0 $$
Balancing transverse radiation pressure against local Earth gravity yields:
$$ d_E \\approx \\sqrt{\\frac{\\mu}{0.2466}} \\approx \\mathbf{3.49 \\times 10^{-3}\\text{ AU}} \\approx \\mathbf{5.22 \\times 10^5\\text{ km}} $$
$$ x \\approx \\mathbf{0.999\\text{ AU}}, \\qquad y \\approx \\mathbf{3.19 \\times 10^{-3}\\text{ AU}} \\ (4.77 \\times 10^5\\text{ km}) $$</p>

<hr style="border:none; border-top:1px solid var(--border-subtle); margin:16px 0;">

<p><strong>Part III — Linear Stability Analysis (2.5 Points)</strong></p>
<p>Linearizing \\(\\ddot{\\boldsymbol{\\xi}} + 2\\omega(\\hat{\\mathbf{z}} \\times \\dot{\\boldsymbol{\\xi}}) = \\mathbf{J}\\,\\boldsymbol{\\xi}\\) with ansatz \\(\\boldsymbol{\\xi}(t) = \\boldsymbol{\\xi}_0 e^{\\lambda t}\\) gives the characteristic equation:
$$ \\det\\begin{pmatrix} \\lambda^2 - J_{xx} & -2\\omega\\lambda - J_{xy} \\\\[4pt] 2\\omega\\lambda - J_{yx} & \\lambda^2 - J_{yy} \\end{pmatrix} = 0 \\implies \\lambda^4 + (4\\omega^2 - \\operatorname{Tr}\\mathbf{J})\\lambda^2 + \\det\\mathbf{J} = 0 $$
Due to the asymmetric radiation-pressure field, the Jacobian satisfies \\(\\det\\mathbf{J} < 0\\), producing one positive real root \\(\\lambda_1 = +\\lambda_{\\text{real}} > 0\\), one negative real root \\(\\lambda_2 = -\\lambda_{\\text{real}}\\), and a purely oscillatory pair \\(\\lambda_{3,4} = \\pm i\\omega_{\\text{osc}}\\). The positive real eigenvalue governs the exponential instability timescale:
$$ \\tau_{\\text{inst}} = \\frac{1}{\\lambda_1} \\approx \\mathbf{12.4\\text{--}14.8\\text{ days}} $$
Active attitude/propulsion control is required to maintain position.</p>

<hr style="border:none; border-top:1px solid var(--border-subtle); margin:16px 0;">

<p><strong>Part IV &amp; V — Control Sensitivity &amp; Physical Limits (2.5 Points)</strong></p>
<ul>
    <li><strong>Control Sensitivity:</strong> Differentiating the radial equilibrium relation gives \\(\\left.\\frac{d(d_E)}{d\\varepsilon}\\right|_{\\varepsilon=0} = \\frac{1}{2}d_E\\). For a \\(1.0\\%\\) error (\\(\\varepsilon = 0.01\\)):
    $$ |\\Delta d_E| \\approx 0.005\\,d_E \\approx \\mathbf{2.61 \\times 10^3\\text{ km}} $$</li>
    <li><strong>Limit \\(\\theta \\to 0\\):</strong> The transverse radiation force vanishes (\\(\\mathbf{a}_{\\text{rad},\\perp} \\to 0\\)), returning the equilibrium to the Sun–Earth line (\\(y = 0\\)). Since \\(\\beta = 1.50 > 1\\), radiation pressure exceeds solar gravity everywhere on the Sun-facing side.</li>
    <li><strong>Limit \\(\\theta \\to \\pi/2\\):</strong> As the sail turns edge-on to the sunlight, \\(\\cos\\theta \\to 0\\) and \\(\\mathbf{a}_{\\text{rad}} \\to \\mathbf{0}\\). Radiation pressure vanishes and the position collapses to the classical gravitational collinear Lagrange point \\(\\mathbf{L_1}\\) at \\(d_E = (\\mu/3)^{1/3}\\text{ AU} \\approx 0.0100\\text{ AU} \\ (1.50 \\times 10^6\\text{ km})\\).</li>
</ul>`
    },

    // Week 03 — 2026-W45 (02.11.2026 – 08.11.2026)
    "2026-W45": {
        type: "potw",
        isoWeek: "2026-W45",
        startDate: "2026-11-02",
        endDate: "2026-11-08",
        monthKey: "2026-11",
        uniqueId: "potw_2026_w3",
        weekNumber: 3,
        scheduledDate: "02.11.2026 – 08.11.2026",
        points: 10.0,
        title: "The Invisible Planet and the Dance of the Stars",
        author: "Albert",
        module: "T1 · Celestial Mechanics & Perturbation Theory",
        difficultyClass: "hard",
        difficultyText: "6.8 / 10.0",
        description: `<p>Two identical stars, each of mass \\(M\\), move on circular orbits around their common center of mass. The distance between the two stars is constant and equal to \\(2a\\). In the same orbital plane lies a test body (a circumbinary planet) of negligible mass at distance \\(R\\) from the center of mass of the system, where:</p>
<p>$$ R \\gg a $$</p>
<p>The planet follows an almost circular orbit. Neglect all other gravitational influences and relativistic effects. Denote the gravitational constant by \\(G\\). Throughout all calculations until the end, retain terms up to order \\((a/R)^2\\) inclusive and neglect higher-order terms.</p>
<p><em>Methodological Hint:</em> When expanding the gravitational potential, it is helpful to treat the contributions of the two stars separately and perform the time averaging afterward. Use \\(G = 6.67430 \\times 10^{-11}\\ \\mathrm{m^3\\,kg^{-1}\\,s^{-2}}\\), \\(M_\\odot = 1.9885 \\times 10^{30}\\text{ kg}\\), and \\(1\\text{ AU} = 1.4960 \\times 10^{11}\\text{ m}\\).</p>

<img src="assets/img/figures/rotations/potw_2026_w3_desc.svg" alt="Circumbinary planet orbiting an equal-mass twin star binary of separation 2a" class="user-diagram" onclick="window.openImageModal(this)">

<div class="task-box" style="margin-top: 18px; border-left: 3px solid var(--accent-blue); background: var(--bg-sidebar); padding: 18px 22px; border-radius: var(--radius-md); margin-bottom: 16px;">
    <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:10px;">
        <strong style="color:var(--text-pure); font-size:1.02rem;">Part A — The Time-Averaged Gravitational Potential</strong>
        <span style="font-family:var(--font-mono); font-size:0.75rem; color:var(--accent-gold); background:rgba(255,207,92,0.12); padding:3px 9px; border-radius:6px;">2.0 Points</span>
    </div>
    <p style="font-size:0.92rem; color:var(--text-main); margin-bottom:12px;">
        At a given instant, the angle between the radius vector of the planet and the line joining the two stars is \\(\\theta\\).
    </p>
    <ol style="padding-left: 20px; line-height: 1.85; font-size: 0.92rem;">
        <li>Starting from the exact expression for the gravitational potential, expand it in powers of \\(a/R\\) and show that the instantaneous potential can be written, up to the required order, in the form:
        $$ \\Phi(R, \\theta) = \\Phi_0(R) + \\Phi_2(R, \\theta) $$ <em>(1.0 point)</em></li>
        <li>Calculate the effective time-averaged potential over one orbital period of the binary stars, \\(\\langle \\Phi(R) \\rangle\\). Interpret physically the extra term that appears compared to the potential of a single central star of mass \\(2M\\). <em>(1.0 point)</em></li>
    </ol>
</div>

<div class="task-box" style="border-left: 3px solid var(--accent-purple); background: var(--bg-sidebar); padding: 18px 22px; border-radius: var(--radius-md); margin-bottom: 16px;">
    <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:10px;">
        <strong style="color:var(--text-pure); font-size:1.02rem;">Part B — Circular Motion</strong>
        <span style="font-family:var(--font-mono); font-size:0.75rem; color:var(--accent-gold); background:rgba(255,207,92,0.12); padding:3px 9px; border-radius:6px;">2.0 Points</span>
    </div>
    <ol start="3" style="padding-left: 20px; line-height: 1.85; font-size: 0.92rem;">
        <li>Using the time-averaged potential, determine the orbital angular frequency \\(\\Omega\\) of a circular orbit of radius \\(R\\), expressed in terms of \\(G, M, a\\), and \\(R\\). <em>(1.0 point)</em></li>
        <li>Compare your result with the classical Keplerian frequency:
        $$ n = \\sqrt{\\frac{2GM}{R^3}} $$
        which would be obtained if the two stars were replaced by a single point mass \\(2M\\) at the center. Determine, to the first non-vanishing order in \\(a/R\\), which of the two frequencies is larger, and explain physically why. <em>(1.0 point)</em></li>
    </ol>
</div>

<div class="task-box" style="border-left: 3px solid var(--accent-gold); background: var(--bg-sidebar); padding: 18px 22px; border-radius: var(--radius-md); margin-bottom: 16px;">
    <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:10px;">
        <strong style="color:var(--text-pure); font-size:1.02rem;">Part C — The Orbit Is Not Quite an Ellipse</strong>
        <span style="font-family:var(--font-mono); font-size:0.75rem; color:var(--accent-gold); background:rgba(255,207,92,0.12); padding:3px 9px; border-radius:6px;">2.5 Points</span>
    </div>
    <p style="font-size:0.92rem; color:var(--text-main); margin-bottom:12px;">
        Now consider a nearly circular orbit and apply a small radial perturbation:
        $$ R(t) = R_0 + \\delta R(t), \\qquad |\\delta R| \\ll R_0 $$
    </p>
    <ol start="5" style="padding-left: 20px; line-height: 1.85; font-size: 0.92rem;">
        <li>Show that the radial perturbation is approximately simple harmonic and determine the radial (epicyclic) frequency \\(\\kappa\\). <em>(1.25 points)</em></li>
        <li>Because \\(\\kappa \\ne \\Omega\\) in general, the direction of the periastron does not remain fixed. Prove that the periastron advance after one complete revolution of the planet is, in the required approximation:
        $$ \\Delta\\varpi \\simeq \\frac{3\\pi}{2}\\frac{a^2}{R^2} $$
        Specify the direction (sense) of the apsidal precession. <em>(1.25 points)</em></li>
    </ol>
</div>

<div class="task-box" style="border-left: 3px solid var(--accent-green); background: var(--bg-sidebar); padding: 18px 22px; border-radius: var(--radius-md); margin-bottom: 16px;">
    <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:10px;">
        <strong style="color:var(--text-pure); font-size:1.02rem;">Part D — An Observable System</strong>
        <span style="font-family:var(--font-mono); font-size:0.75rem; color:var(--accent-gold); background:rgba(255,207,92,0.12); padding:3px 9px; border-radius:6px;">2.0 Points</span>
    </div>
    <p style="font-size:0.92rem; color:var(--text-main); margin-bottom:12px;">
        A binary star system has \\(M = 1.2\\,M_\\odot\\) and \\(2a = 0.20\\text{ AU}\\), while a circumbinary planet moves on a nearly circular orbit with \\(R = 1.60\\text{ AU}\\).
    </p>
    <ol start="7" style="padding-left: 20px; line-height: 1.85; font-size: 0.92rem;">
        <li>Calculate the orbital period of the planet, retaining the correction due to the binary structure. <em>(0.75 points)</em></li>
        <li>Calculate by how many degrees the periastron advances per revolution. <em>(0.75 points)</em></li>
        <li>Estimate the time required for the major axis of the orbit to rotate by \\(360^\\circ\\). <em>(0.5 points)</em></li>
    </ol>
</div>

<div class="task-box" style="border-left: 3px solid var(--accent-blue); background: var(--bg-sidebar); padding: 18px 22px; border-radius: var(--radius-md);">
    <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:10px;">
        <strong style="color:var(--text-pure); font-size:1.02rem;">Part E — The Inverse Problem</strong>
        <span style="font-family:var(--font-mono); font-size:0.75rem; color:var(--accent-gold); background:rgba(255,207,92,0.12); padding:3px 9px; border-radius:6px;">1.5 Points</span>
    </div>
    <p style="font-size:0.92rem; color:var(--text-main); margin-bottom:12px;">
        An astronomer cannot resolve the two central stars and detects only the planet, measuring very precisely its orbital period \\(P\\), orbital radius \\(R\\), and periastron advance \\(\\Delta\\varpi\\) from one revolution to the next.
    </p>
    <ol start="10" style="padding-left: 20px; line-height: 1.85; font-size: 0.92rem;">
        <li>Show that, within the approximation of this problem, these observations alone allow the astronomer to determine both the total mass \\(M_{\\mathrm{tot}} = 2M\\) of the binary system and the separation \\(2a\\) between the two stars without resolving them directly. <em>(0.75 points)</em></li>
        <li>Explain why applying Kepler's Third Law naively while ignoring apsidal precession leads to a systematically biased value for the total mass, and state whether the mass is overestimated or underestimated. <em>(0.75 points)</em></li>
    </ol>
</div>`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 16px;">Concept: Multipole (Legendre quadrupole) expansion of a circumbinary gravitational potential, secular time-averaging, epicyclic frequency perturbation, and apsidal precession.</p>

<img src="assets/img/figures/rotations/potw_2026_w3_sol.svg" alt="Prograde apsidal precession rosette and quadrupole effective potential deepening" class="user-diagram" onclick="window.openImageModal(this)">

<p><strong>Part A — The Time-Averaged Gravitational Potential (2.0 Points)</strong></p>
<p><strong>1. Multipole Expansion of the Instantaneous Potential (1.0 point):</strong><br>
Relative to the center of mass, the two stars lie at distance \\(a\\) at angles \\(\\theta\\) and \\(\\theta + \\pi\\) from the planet's radius vector \\(\\mathbf{R}\\). By the law of cosines, the distances from the planet to the two stars are:</p>
<p>$$ r_{1,2} = \\sqrt{R^2 + a^2 \\mp 2aR\\cos\\theta} = R\\sqrt{1 \\mp \\frac{2a}{R}\\cos\\theta + \\left(\\frac{a}{R}\\right)^2} $$</p>
<p>Using the Taylor expansion \\((1 + \\epsilon)^{-1/2} = 1 - \\frac{1}{2}\\epsilon + \\frac{3}{8}\\epsilon^2 + \\mathcal{O}(\\epsilon^3)\\) with \\(\\epsilon = \\mp\\frac{2a}{R}\\cos\\theta + \\left(\\frac{a}{R}\\right)^2\\):</p>
<p>$$ \\frac{1}{r_{1,2}} = \\frac{1}{R}\\left[1 \\pm \\left(\\frac{a}{R}\\right)\\cos\\theta + \\frac{1}{2}\\left(\\frac{a}{R}\\right)^2\\left(3\\cos^2\\theta - 1\\right) + \\mathcal{O}\\!\\left(\\frac{a^3}{R^3}\\right)\\right] $$</p>
<p>Summing the two contributions \\(\\Phi(R,\\theta) = -GM\\left(\\frac{1}{r_1} + \\frac{1}{r_2}\\right)\\), the odd dipole terms \\(\\pm(a/R)\\cos\\theta\\) cancel by symmetry, leaving:</p>
<p>$$ \\Phi(R,\\theta) = \\underbrace{-\\frac{2GM}{R}}_{\\Phi_0(R)} \\underbrace{- \\frac{GM a^2}{R^3}\\left(3\\cos^2\\theta - 1\\right)}_{\\Phi_2(R,\\theta)} = -\\frac{2GM}{R} - \\frac{GM a^2}{2 R^3}\\left(1 + 3\\cos 2\\theta\\right) $$</p>

<p><strong>2. Secular Time-Averaged Potential \\(\\langle\\Phi(R)\\rangle\\) (1.0 point):</strong><br>
Because the binary orbital period is much shorter than the planet's orbital period (\\(R \\gg a\\)), the angle \\(\\theta\\) sweeps rapidly through \\([0, 2\\pi]\\). Using \\(\\langle\\cos^2\\theta\\rangle = \\frac{1}{2}\\) (so \\(\\langle 3\\cos^2\\theta - 1\\rangle = \\frac{1}{2}\\)):</p>
<p>$$ \\langle\\Phi(R)\\rangle = -\\frac{2GM}{R} - \\frac{GM a^2}{2 R^3} = -\\frac{2GM}{R}\\left[1 + \\frac{1}{4}\\left(\\frac{a}{R}\\right)^2\\right] $$</p>
<p><em>Physical interpretation:</em> The extra term \\(-\\frac{GM a^2}{2R^3}\\) is the attractive gravitational <strong>quadrupole potential</strong> equivalent to smearing the two stars of mass \\(M\\) into a uniform circular ring of mass \\(2M\\) and radius \\(a\\) in the orbital plane.</p>

<hr style="border:none; border-top:1px solid var(--border-subtle); margin:16px 0;">

<p><strong>Part B — Circular Motion (2.0 Points)</strong></p>
<p><strong>3. Angular Frequency \\(\\Omega\\) of a Circular Orbit (1.0 point):</strong><br>
For a circular orbit of radius \\(R\\) in the central potential \\(\\langle\\Phi(R)\\rangle\\), the inward radial acceleration balances the centripetal acceleration \\(\\Omega^2 R = \\frac{d\\langle\\Phi\\rangle}{dR}\\):</p>
<p>$$ \\frac{d\\langle\\Phi\\rangle}{dR} = \\frac{2GM}{R^2} + \\frac{3GM a^2}{2 R^4} = \\frac{2GM}{R^2}\\left[1 + \\frac{3}{4}\\left(\\frac{a}{R}\\right)^2\\right] $$</p>
<p>Dividing by \\(R\\) and taking the square root using \\(\\sqrt{1+x} \\simeq 1 + \\frac{1}{2}x\\):</p>
<p>$$ \\Omega = \\sqrt{\\frac{2GM}{R^3}}\\left[1 + \\frac{3}{8}\\left(\\frac{a}{R}\\right)^2\\right] $$</p>

<p><strong>4. Comparison with the Keplerian Frequency \\(n\\) (1.0 point):</strong><br>
Since \\(\\Omega = n\\left[1 + \\frac{3}{8}\\left(\\frac{a}{R}\\right)^2\\right]\\), we have <strong>\\(\\Omega > n\\)</strong>. Physically, because the gravitational force \\(F \\propto r^{-2}\\) is a convex function of distance, the increase in attraction from the nearer star outweighs the decrease in attraction from the farther star when averaged over all angles, producing a stronger net inward pull than a single point mass \\(2M\\) at the origin.</p>

<hr style="border:none; border-top:1px solid var(--border-subtle); margin:16px 0;">

<p><strong>Part C — The Orbit Is Not Quite an Ellipse (2.5 Points)</strong></p>
<p><strong>5. Radial Perturbation &amp; Epicyclic Frequency \\(\\kappa\\) (1.25 points):</strong><br>
In terms of the conserved specific angular momentum \\(L = R^2\\dot{\\varphi} = R_0^2 \\Omega\\), the radial equation of motion is \\(\\ddot{R} = -\\frac{d\\Phi_{\\mathrm{eff}}}{dR}\\), where \\(\\Phi_{\\mathrm{eff}}(R) = \\langle\\Phi(R)\\rangle + \\frac{L^2}{2R^2}\\). Linearizing around \\(R = R_0\\) with \\(R(t) = R_0 + \\delta R(t)\\) gives \\(\\delta\\ddot{R} + \\kappa^2 \\delta R = 0\\), where:</p>
<p>$$ \\kappa^2 = \\left.\\frac{d^2\\Phi_{\\mathrm{eff}}}{dR^2}\\right|_{R_0} = \\left.\\frac{d^2\\langle\\Phi\\rangle}{dR^2}\\right|_{R_0} + \\frac{3}{R_0}\\left.\\frac{d\\langle\\Phi\\rangle}{dR}\\right|_{R_0} $$</p>
<p>Using \\(\\frac{d\\langle\\Phi\\rangle}{dR} = \\frac{2GM}{R^2} + \\frac{3GMa^2}{2R^4}\\) and \\(\\frac{d^2\\langle\\Phi\\rangle}{dR^2} = -\\frac{4GM}{R^3} - \\frac{6GMa^2}{R^5}\\):</p>
<p>$$ \\kappa^2 = \\left(-\\frac{4GM}{R_0^3} - \\frac{6GMa^2}{R_0^5}\\right) + \\left(\\frac{6GM}{R_0^3} + \\frac{9GMa^2}{2R_0^5}\\right) = \\frac{2GM}{R_0^3}\\left[1 - \\frac{3}{4}\\left(\\frac{a}{R_0}\\right)^2\\right] $$</p>
<p>Taking the square root yields the radial epicyclic frequency:</p>
<p>$$ \\kappa = \\sqrt{\\frac{2GM}{R_0^3}}\\left[1 - \\frac{3}{8}\\left(\\frac{a}{R_0}\\right)^2\\right] = n\\left[1 - \\frac{3}{8}\\left(\\frac{a}{R_0}\\right)^2\\right] $$</p>

<p><strong>6. Periastron Advance per Revolution \\(\\Delta\\varpi\\) (1.25 points):</strong><br>
The time between two successive periastron passages (one full radial oscillation) is the anomalistic period \\(T_r = \\frac{2\\pi}{\\kappa}\\). During this interval, the planet sweeps an azimuthal angle \\(\\Delta\\varphi = \\Omega T_r = 2\\pi\\frac{\\Omega}{\\kappa}\\). Using \\((1+x)/(1-x) \\simeq 1 + 2x\\) for \\(x = \\frac{3}{8}(a/R)^2\\):</p>
<p>$$ \\frac{\\Omega}{\\kappa} = \\frac{1 + \\frac{3}{8}(a/R)^2}{1 - \\frac{3}{8}(a/R)^2} \\simeq 1 + \\frac{3}{4}\\left(\\frac{a}{R}\\right)^2 $$</p>
<p>Hence, the apsidal shift per revolution is:</p>
<p>$$ \\Delta\\varpi = \\Delta\\varphi - 2\\pi = 2\\pi\\left(\\frac{\\Omega}{\\kappa} - 1\\right) \\simeq \\mathbf{\\frac{3\\pi}{2}\\frac{a^2}{R^2}} $$</p>
<p>Because \\(\\kappa < \\Omega\\) (\\(\\Delta\\varpi > 0\\)), the planet must travel slightly more than \\(2\\pi\\) radians in azimuth to complete one radial oscillation, so the periastron precesses in the <strong>prograde direction</strong> (in the same direction as the orbital motion).</p>

<hr style="border:none; border-top:1px solid var(--border-subtle); margin:16px 0;">

<p><strong>Part D — An Observable System (2.0 Points)</strong></p>
<p>With \\(M = 1.2\\,M_\\odot\\), \\(a = 0.10\\text{ AU}\\), and \\(R = 1.60\\text{ AU}\\), the dimensionless ratio is \\(\\frac{a}{R} = \\frac{0.10}{1.60} = \\frac{1}{16} = 0.0625\\), so \\(\\left(\\frac{a}{R}\\right)^2 = \\frac{1}{256} \\approx 3.90625 \\times 10^{-3}\\).</p>
<ul>
    <li><strong>7. Orbital Period \\(P\\) (0.75 points):</strong><br>
    The unperturbed Keplerian frequency for total mass \\(2M = 2.4\\,M_\\odot\\) is:
    $$ n = \\sqrt{\\frac{2GM}{R^3}} = \\sqrt{\\frac{2(6.67430 \\times 10^{-11})(1.2 \\times 1.9885 \\times 10^{30})}{(1.60 \\times 1.4960 \\times 10^{11})^3}} \\approx 1.52403 \\times 10^{-7}\\ \\mathrm{rad\\,s^{-1}} $$
    which corresponds to \\(P_{\\mathrm{Kep}} = \\frac{2\\pi}{n} \\approx 4.1227 \\times 10^7\\text{ s} \\approx 477.17\\text{ days} \\ (1.3064\\text{ yr})\\). Including the quadrupole correction:
    $$ P = \\frac{2\\pi}{\\Omega} \\simeq P_{\\mathrm{Kep}}\\left[1 - \\frac{3}{8}\\left(\\frac{a}{R}\\right)^2\\right] = 477.17\\text{ d} \\times (1 - 0.001465) \\approx \\mathbf{476.47\\text{ days}} \\quad (\\mathbf{1.3045\\text{ years}}) $$</li>
    <li><strong>8. Periastron Advance per Revolution (0.75 points):</strong>
    $$ \\Delta\\varpi = \\frac{3\\pi}{2}\\left(\\frac{1}{16}\\right)^2 = \\frac{3\\pi}{512}\\text{ rad} \\approx 0.01841\\text{ rad} \\approx \\mathbf{1.055^\\circ\\text{ / rev}} $$</li>
    <li><strong>9. Time for a Full \\(360^\\circ\\) Precession Cycle (0.5 points):</strong><br>
    The number of revolutions required is \\(N_{\\mathrm{rev}} = \\frac{360^\\circ}{1.0547^\\circ} = \\frac{512}{1.5} \\approx 341.33\\text{ revolutions}\\):
    $$ T_{\\mathrm{prec}} = N_{\\mathrm{rev}} \\times P \\approx 341.33 \\times 1.3045\\text{ yr} \\approx \\mathbf{445.3\\text{ years}} $$</li>
</ul>

<hr style="border:none; border-top:1px solid var(--border-subtle); margin:16px 0;">

<p><strong>Part E — The Inverse Problem (1.5 Points)</strong></p>
<p><strong>10. Recovering Both \\(2a\\) and \\(M_{\\mathrm{tot}} = 2M\\) (0.75 points):</strong><br>
From the measured orbital radius \\(R\\) and apsidal advance \\(\\Delta\\varpi\\), the binary separation \\(2a\\) is isolated directly from the precession relation:</p>
<p>$$ a = R\\sqrt{\\frac{2\\,\\Delta\\varpi}{3\\pi}} \\implies \\mathbf{2a = 2R\\sqrt{\\frac{2\\,\\Delta\\varpi}{3\\pi}}} $$</p>
<p>Substituting \\(\\left(\\frac{a}{R}\\right)^2 = \\frac{2\\,\\Delta\\varpi}{3\\pi}\\) into \\(\\Omega = \\frac{2\\pi}{P} = \\sqrt{\\frac{G M_{\\mathrm{tot}}}{R^3}}\\left[1 + \\frac{3}{8}\\left(\\frac{a}{R}\\right)^2\\right]\\) yields the true total binary mass:</p>
<p>$$ \\mathbf{M_{\\mathrm{tot}} = 2M \\simeq \\frac{4\\pi^2 R^3}{G P^2}\\left(1 - \\frac{\\Delta\\varpi}{2\\pi}\\right) = \\frac{4\\pi^2 R^3}{G P^2}\\left[1 - \\frac{3}{4}\\left(\\frac{a}{R}\\right)^2\\right]} $$</p>

<p><strong>11. Systematic Mass Bias When Ignoring Precession (0.75 points):</strong><br>
If the astronomer applies Kepler's Third Law naively (\\(M_{\\mathrm{naive}} = \\frac{4\\pi^2 R^3}{G P^2}\\)), the quadrupole attraction that speeds up the planet's orbital motion (\\(\\Omega > n\\), shortening \\(P\\)) is misattributed entirely to a larger central mass. Consequently, ignoring the binary quadrupole systematically <strong>overestimates</strong> the total mass of the binary by a relative fraction of \\(\\frac{3}{4}(a/R)^2 = \\frac{\\Delta\\varpi}{2\\pi}\\) (about \\(+0.29\\%\\) for the system in Part D).</p>`
    },

    // Week 04 — 2026-W46 (09.11.2026 – 15.11.2026)
    "2026-W46": {
        type: "potw",
        isoWeek: "2026-W46",
        startDate: "2026-11-09",
        endDate: "2026-11-15",
        monthKey: "2026-11",
        uniqueId: "potw_2026_w4",
        weekNumber: 4,
        scheduledDate: "09.11.2026 – 15.11.2026",
        points: 10.0,
        title: "Saturn's Hexagon",
        author: "Mihai",
        module: "T9 · Planetary Atmospheres & Rossby Wave Dynamics",
        difficultyClass: "hard",
        difficultyText: "6.4 / 10.0",
        description: `<p>Saturn's north polar hexagon was first discovered in 1988 by astronomer David A. Godfrey, who was analyzing archival images taken by the Voyager 1 and 2 spacecraft during their flybys in 1980 and 1981. Because the pattern was only captured in a limited number of frames, early researchers were unsure whether it was a fleeting weather anomaly or a permanent atmospheric feature.</p>
<p>It wasn't until the Cassini spacecraft entered orbit and observed the north pole emerging from winter shadows in 2006 that the hexagon was definitively confirmed as a permanent, remarkably stable structure. Because it had maintained its geometric shape for at least an entire Saturnian year (nearly 30 Earth years), physicists realized it was not a random storm, but a deeply rooted planetary standing wave.</p>
<p>In this problem, we will discover how such patterns form in planetary atmospheres, why Saturn's hexagon is so stable, and why it is a hexagon in the first place. Throughout this problem, we use a local Cartesian coordinate system \\((x, y)\\) with the \\(x\\)-axis pointing <strong>eastward</strong> and the \\(y\\)-axis pointing <strong>northward</strong>.</p>

<div class="task-box" style="margin-top: 18px; border-left: 3px solid var(--accent-blue); background: var(--bg-sidebar); padding: 18px 22px; border-radius: var(--radius-md); margin-bottom: 16px;">
    <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:10px;">
        <strong style="color:var(--text-pure); font-size:1.02rem;">Part A — Eastward Wind Speed in Saturn's Atmosphere</strong>
        <span style="font-family:var(--font-mono); font-size:0.75rem; color:var(--accent-gold); background:rgba(255,207,92,0.12); padding:3px 9px; border-radius:6px;">3.0 Points</span>
    </div>
    <p style="font-size:0.92rem; color:var(--text-main); margin-bottom:12px;">
        Consider an air parcel of volume \\(V = \\Delta x\\,\\Delta y\\,\\Delta z\\) moving eastward through Saturn's atmosphere. Because of non-uniform heating between the equator and the poles, the parcel experiences a pressure difference in the north–south (\\(y\\)) direction.
    </p>
    <ol type="a" style="padding-left: 20px; line-height: 1.85; font-size: 0.92rem;">
        <li>Derive an expression for the force per unit mass (acceleration) felt by the parcel due to the pressure difference, in terms of the northward pressure gradient \\(\\frac{\\partial P}{\\partial y}\\) at the parcel's location and the parcel density \\(\\rho\\). <em>(1.5 points)</em></li>
        <li>For the parcel to flow purely eastward at speed \\(U\\), the northward pressure-gradient force must be balanced by the southward Coriolis force per unit mass \\(a_{\\mathrm{Coriolis}} = f U\\), where \\(f = 2\\Omega\\sin\\phi\\) is the Coriolis parameter (\\(\\Omega\\) is the planet's angular rotation velocity and \\(\\phi\\) is the latitude). Assuming the atmosphere behaves as an ideal gas, find \\(U\\) in terms of \\(\\frac{\\partial P}{\\partial y}\\), \\(f\\), the local temperature \\(T\\), local pressure \\(P\\), the mean molecular mass \\(\\mu m_H\\) (or molar mass \\(M_{\\mathrm{mol}}\\)), and fundamental constants. <em>(1.5 points)</em></li>
    </ol>
</div>

<div class="task-box" style="border-left: 3px solid var(--accent-purple); background: var(--bg-sidebar); padding: 18px 22px; border-radius: var(--radius-md); margin-bottom: 16px;">
    <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:10px;">
        <strong style="color:var(--text-pure); font-size:1.02rem;">Part B — Why Do We See a Hexagon-Shaped Structure?</strong>
        <span style="font-family:var(--font-mono); font-size:0.75rem; color:var(--accent-gold); background:rgba(255,207,92,0.12); padding:3px 9px; border-radius:6px;">7.0 Points</span>
    </div>
    <p style="font-size:0.92rem; color:var(--text-main); margin-bottom:12px;">
        If the air parcel is displaced slightly northward or southward by a small distance \\(y\\), it oscillates around its equilibrium latitude \\(y = 0\\). In frictionless barotropic flow, the absolute vorticity \\(\\eta = \\zeta + f\\) is conserved along the parcel's trajectory, where the relative vorticity is:
        $$ \\zeta = \\frac{\\partial v}{\\partial x} - \\frac{\\partial u}{\\partial y} $$
        with \\(u\\) the eastward velocity and \\(v\\) the northward velocity.
    </p>
    <ol type="a" style="padding-left: 20px; line-height: 1.85; font-size: 0.92rem;">
        <li>Assuming \\(u = U = \\text{const.}\\) across a small displacement \\(dy\\) and that the parcel initially has zero relative vorticity (\\(\\zeta_0 = 0\\) at \\(y = 0\\)), derive the differential equation for the northward displacement \\(y(x)\\) as the parcel moves around Saturn. Show that it executes simple harmonic motion around \\(y = 0\\) and find the wavelength \\(\\lambda\\) of the resulting <em>Rossby wave</em> in terms of \\(U\\) and the northward Coriolis gradient \\(\\beta = \\frac{\\partial f}{\\partial y}\\). <em>(2.0 points)</em></li>
        <li>For the polygonal wave pattern to remain stationary and not interfere destructively with itself, the air parcel must end up in the exact same phase after completing a full loop around the latitude circle \\(\\phi\\). Find an expression for the integer number of polygon sides \\(m\\) in terms of \\(U\\), \\(\\beta\\), the latitude \\(\\phi\\), and Saturn's radius \\(R_{\\mathrm{Saturn}}\\). <em>(1.5 points)</em></li>
        <li>Derive an expression for \\(\\beta = \\frac{\\partial f}{\\partial y}\\) in terms of \\(\\Omega\\), \\(\\phi\\), and \\(R_{\\mathrm{Saturn}}\\). Then, using \\(U = 120\\ \\mathrm{m\\,s^{-1}}\\), \\(R_{\\mathrm{Saturn}} = 6.027 \\times 10^7\\text{ m}\\), Saturn's rotation period \\(P_{\\mathrm{rot}} \\approx 10^{\\text{h}}39^{\\text{m}}\\) (\\(\\Omega \\approx 1.64 \\times 10^{-4}\\ \\mathrm{rad\\,s^{-1}}\\)), and the observed hexagon latitude \\(\\phi = 75.63^\\circ\\), calculate the predicted value of \\(m\\). How far is it from the observed value \\(m = 6\\)? <em>(1.5 points)</em></li>
        <li>In reality, neglecting the meridional shear of \\(U(y)\\) is a poor approximation for a narrow jet. Accounting for the curvature of the wind profile replaces \\(\\beta\\) with the effective parameter:
        $$ \\beta_{\\mathrm{eff}} = \\beta - \\frac{\\partial^2 U}{\\partial y^2} $$
        <em>Sánchez-Lavega et al. (2014)</em> measured the velocity profile of Saturn's north polar jet shown below. Approximating the peak of the red curve as a parabola \\(U(y) = U_{\\max} - c y^2\\) around the jet center, determine the constant \\(c\\) from the graph and calculate the corrected number of sides \\(m\\). <em>(2.0 points)</em></li>
    </ol>
    <img src="assets/img/figures/rotations/potw_2026_w4_desc.svg" alt="Saturn North Polar Hexagonal Jet Profile — Sánchez-Lavega et al. (2014)" class="user-diagram" onclick="window.openImageModal(this)">
</div>`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 16px;">Concept: Geostrophic wind balance, barotropic potential vorticity conservation, planetary Rossby waves, and jet-stream curvature stabilization (Sánchez-Lavega et al., 2014).</p>

<img src="assets/img/figures/rotations/potw_2026_w4_sol.svg" alt="Standing hexagonal Rossby wave (m=6.04) vs uniform flow (m=1.59) and parabolic jet curvature" class="user-diagram" onclick="window.openImageModal(this)">

<p><strong>Part A — Eastward Wind Speed in Saturn's Atmosphere (3.0 Points)</strong></p>
<p><strong>(a) Northward Pressure-Gradient Acceleration (1.5 points):</strong><br>
For an air parcel of volume \\(V = \\Delta x\\,\\Delta y\\,\\Delta z\\) and mass \\(m = \\rho\\,\\Delta x\\,\\Delta y\\,\\Delta z\\), the net force in the northward (\\(+y\\)) direction due to pressure acting on the southern face \\(y\\) and northern face \\(y + \\Delta y\\) is:</p>
<p>$$ F_y = \\big[P(y) - P(y + \\Delta y)\\big]\\Delta x\\,\\Delta z \\simeq -\\frac{\\partial P}{\\partial y}\\,\\Delta x\\,\\Delta y\\,\\Delta z = -\\frac{\\partial P}{\\partial y}V $$</p>
<p>Dividing by the parcel mass \\(m = \\rho V\\) gives the pressure-gradient force per unit mass:</p>
<p>$$ a_{\\mathrm{press},y} = \\frac{F_y}{m} = \\mathbf{-\\frac{1}{\\rho}\\frac{\\partial P}{\\partial y}} $$</p>

<p><strong>(b) Geostrophic Eastward Wind Speed \\(U\\) (1.5 points):</strong><br>
In the northern hemisphere, an eastward flow (\\(U > 0\\)) experiences a southward Coriolis acceleration \\(-f U\\). Balancing the northward pressure-gradient force against the southward Coriolis force requires \\(-\\frac{1}{\\rho}\\frac{\\partial P}{\\partial y} - f U = 0\\) (where \\(\\frac{\\partial P}{\\partial y} < 0\\) as pressure decreases toward the cold pole):</p>
<p>$$ U = -\\frac{1}{\\rho f}\\frac{\\partial P}{\\partial y} $$</p>
<p>Substituting the ideal gas law \\(\\rho = \\frac{P \\mu m_H}{k_B T} = \\frac{P M_{\\mathrm{mol}}}{R_{\\mathrm{gas}} T}\\):</p>
<p>$$ U = \\mathbf{-\\frac{k_B T}{f P \\mu m_H}\\frac{\\partial P}{\\partial y} = -\\frac{R_{\\mathrm{gas}} T}{f P M_{\\mathrm{mol}}}\\frac{\\partial P}{\\partial y}} $$</p>

<hr style="border:none; border-top:1px solid var(--border-subtle); margin:16px 0;">

<p><strong>Part B — Why Do We See a Hexagon-Shaped Structure? (7.0 Points)</strong></p>
<p><strong>(a) Rossby Wave Differential Equation &amp; Wavelength \\(\\lambda\\) (2.0 points):</strong><br>
Expanding the Coriolis parameter to first order around the equilibrium latitude \\(y = 0\\) gives \\(f(y) = f_0 + \\beta y\\), where \\(\\beta = \\frac{\\partial f}{\\partial y}\\). Conservation of absolute vorticity \\(\\eta = \\zeta + f = \\text{const.}\\) with initial condition \\(\\zeta_0 = 0\\) at \\(y = 0\\) yields:</p>
<p>$$ \\zeta + f_0 + \\beta y = f_0 \\implies \\zeta = -\\beta y $$</p>
<p>Since \\(u = U = \\text{const.}\\) (\\(\\frac{\\partial u}{\\partial y} = 0\\)), the relative vorticity reduces to \\(\\zeta = \\frac{\\partial v}{\\partial x}\\). For a parcel advected eastward at speed \\(U = \\frac{dx}{dt}\\), the northward velocity is \\(v = \\frac{dy}{dt} = U\\frac{dy}{dx}\\), so \\(\\zeta = \\frac{\\partial v}{\\partial x} = U\\frac{d^2 y}{dx^2}\\). Substituting into \\(\\zeta = -\\beta y\\) gives the harmonic oscillator equation:</p>
<p>$$ \\mathbf{\\frac{d^2 y}{dx^2} + \\frac{\\beta}{U}\\,y = 0} \\qquad \\left(\\text{or in time: } \\frac{d^2 y}{dt^2} + \\beta U\\,y = 0\\right) $$</p>
<p>This describes sinusoidal oscillations around \\(y = 0\\) with wavenumber \\(k = \\sqrt{\\frac{\\beta}{U}}\\), corresponding to the stationary Rossby wavelength:</p>
<p>$$ \\lambda = \\frac{2\\pi}{k} = \\mathbf{2\\pi\\sqrt{\\frac{U}{\\beta}}} $$</p>

<p><strong>(b) Number of Polygon Sides \\(m\\) from Periodic Boundary Condition (1.5 points):</strong><br>
At latitude \\(\\phi\\), the circumference of the parallel circle around Saturn is \\(C(\\phi) = 2\\pi R_{\\mathrm{Saturn}}\\cos\\phi\\). Constructive closure after one full loop requires an integer number of wavelengths \\(m\\lambda = C(\\phi)\\):</p>
<p>$$ m = \\frac{2\\pi R_{\\mathrm{Saturn}}\\cos\\phi}{2\\pi\\sqrt{U / \\beta}} = \\mathbf{R_{\\mathrm{Saturn}}\\cos\\phi\\sqrt{\\frac{\\beta}{U}}} $$</p>

<p><strong>(c) Expression for \\(\\beta\\) &amp; Uniform-Flow Prediction for \\(m\\) (1.5 points):</strong><br>
Using \\(dy = R_{\\mathrm{Saturn}}\\,d\\phi\\) and \\(f = 2\\Omega\\sin\\phi\\):</p>
<p>$$ \\beta = \\frac{\\partial f}{\\partial y} = \\frac{1}{R_{\\mathrm{Saturn}}}\\frac{d}{d\\phi}\\left(2\\Omega\\sin\\phi\\right) = \\mathbf{\\frac{2\\Omega\\cos\\phi}{R_{\\mathrm{Saturn}}}} $$</p>
<p>With \\(\\Omega \\approx 1.64 \\times 10^{-4}\\ \\mathrm{rad\\,s^{-1}}\\), \\(R_{\\mathrm{Saturn}} = 6.027 \\times 10^7\\text{ m}\\), and \\(\\phi = 75.63^\\circ\\) (\\(\\cos 75.63^\\circ \\approx 0.2482\\)):</p>
<p>$$ \\beta = \\frac{2(1.64 \\times 10^{-4})(0.2482)}{6.027 \\times 10^7\\text{ m}} \\approx \\mathbf{1.35 \\times 10^{-12}\\ \\mathrm{m^{-1}\\,s^{-1}}} $$</p>
<p>Substituting \\(\\beta\\) and \\(U = 120\\ \\mathrm{m\\,s^{-1}}\\) into the formula for \\(m\\):</p>
<p>$$ m = (6.027 \\times 10^7\\text{ m})(0.2482)\\sqrt{\\frac{1.35 \\times 10^{-12}}{120}} \\approx \\mathbf{1.59} $$</p>
<p>This naive uniform-flow value (\\(m \\approx 1.6\\)) is nearly a factor of \\(4\\) smaller than the observed \\(m = 6\\), proving that the planetary \\(\\beta\\)-effect alone cannot trap a hexagonal wave at such high wind speed.</p>

<p><strong>(d) Jet-Curvature Correction \\(\\beta_{\\mathrm{eff}}\\) &amp; Recovery of \\(m \\approx 6\\) (2.0 points):</strong><br>
For the parabolic velocity profile \\(U(y) = U_{\\max} - c y^2\\), the second derivative is \\(\\frac{\\partial^2 U}{\\partial y^2} = -2c\\), which increases the effective restoring gradient to:</p>
<p>$$ \\beta_{\\mathrm{eff}} = \\beta - \\frac{\\partial^2 U}{\\partial y^2} = \\beta + 2c $$</p>
<p>From the <em>Sánchez-Lavega et al. (2014)</em> graph, the jet peak lies at planetocentric latitude \\(\\phi \\approx 75.6^\\circ\\text{--}75.8^\\circ\\) with maximum eastward speed \\(U_{\\max} \\approx 115\\text{--}120\\ \\mathrm{m\\,s^{-1}}\\), and falls to \\(U \\approx 0\\ \\mathrm{m\\,s^{-1}}\\) at a half-width of \\(\\Delta\\phi \\approx 3.4^\\circ\\text{--}3.5^\\circ\\) on either side of the peak (at \\(\\sim 72.3^\\circ\\) and \\(\\sim 79.2^\\circ\\)). Converting \\(\\Delta\\phi \\approx 3.45^\\circ\\) to meridional distance \\(\\Delta y = R_{\\mathrm{Saturn}}\\,\\Delta\\phi_{\\mathrm{rad}} \\approx 3.63 \\times 10^6\\text{ m}\\):</p>
<p>$$ c \\simeq \\frac{U_{\\max}}{(\\Delta y)^2} \\approx \\frac{120\\ \\mathrm{m\\,s^{-1}}}{(3.63 \\times 10^6\\text{ m})^2} \\approx 9.1 \\times 10^{-12}\\ \\mathrm{m^{-1}\\,s^{-1}} \\implies 2c \\approx 1.82 \\times 10^{-11}\\ \\mathrm{m^{-1}\\,s^{-1}} $$</p>
<p>Thus \\(\\beta_{\\mathrm{eff}} = 1.35 \\times 10^{-12} + 1.82 \\times 10^{-11} \\approx \\mathbf{1.96 \\times 10^{-11}\\ \\mathrm{m^{-1}\\,s^{-1}}}\\) (dominated by the sharp jet curvature rather than planetary rotation), giving the corrected wavenumber:</p>
<p>$$ m = R_{\\mathrm{Saturn}}\\cos\\phi\\sqrt{\\frac{\\beta_{\\mathrm{eff}}}{U_{\\max}}} \\approx (1.496 \\times 10^7\\text{ m})\\sqrt{\\frac{1.96 \\times 10^{-11}}{120}} \\approx \\mathbf{6.04 \\approx 6} $$
<em>(Accepting \\(m \\in [5.5, 6.5]\\) depending on the exact points sampled along the red curve.)</em> This confirms that the sharp meridional curvature of Saturn's polar jet acts as a waveguide that locks the standing Rossby wave into a 6-sided polygon.</p>`
    },

    // Week 05 — 2026-W47 (16.11.2026 – 22.11.2026)
    "2026-W47": {
        type: "potw",
        isoWeek: "2026-W47",
        startDate: "2026-11-16",
        endDate: "2026-11-22",
        monthKey: "2026-11",
        uniqueId: "potw_2026_w5",
        weekNumber: 5,
        scheduledDate: "16.11.2026 – 22.11.2026",
        points: 10.0,
        title: "The Yarkovsky Effect and the Age of Asteroid Families",
        author: "Mihai",
        module: "T1 & T9 · Non-Gravitational Orbital Mechanics & Asteroid Families",
        difficultyClass: "hard",
        difficultyText: "6.9 / 10.0",
        description: `<p>Small Main Belt asteroids (\\(D \\lesssim 30\\ \\mathrm{km}\\)) experience a tiny, continuous non-gravitational thrust known as the <strong>Yarkovsky effect</strong>. Because an asteroid's rocky surface has finite thermal inertia, it does not cool instantaneously; instead, peak thermal infrared emission occurs in the asteroid's afternoon rather than at local noon. Since thermal photons carry linear momentum (\\(p = E/c\\)), this asymmetric emission produces a net recoil force that slowly alters the asteroid's orbital semi-major axis \\(a\\) over millions of years.</p>

<div class="task-box" style="margin-top: 18px; border-left: 3px solid var(--accent-blue); background: var(--bg-sidebar); padding: 18px 22px; border-radius: var(--radius-md); margin-bottom: 16px;">
    <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:10px;">
        <strong style="color:var(--text-pure); font-size:1.02rem;">Part 1 — Where Does the Thrust Come From?</strong>
        <span style="font-family:var(--font-mono); font-size:0.75rem; color:var(--accent-gold); background:rgba(255,207,92,0.12); padding:3px 9px; border-radius:6px;">3.5 Points</span>
    </div>
    <p style="font-size:0.92rem; color:var(--text-main); margin-bottom:12px;">
        Consider a small, flat surface element of area \\(dA\\) at absolute temperature \\(T\\) and thermal emissivity \\(\\epsilon\\). Assume the surface radiates diffusely according to Lambert's cosine law, meaning its emitted radiance \\(I\\) (\\(\\mathrm{W\\,m^{-2}\\,sr^{-1}}\\)) is independent of the emission angle \\(\\vartheta \\in [0, \\pi/2]\\) measured from the outward surface normal \\(\\hat{\\mathbf{n}}\\).
    </p>
    <ol type="a" style="padding-left: 20px; line-height: 1.85; font-size: 0.92rem;">
        <li>Show that the thermal radiation recoil force acting on the surface element \\(dA\\) is given by:
        $$ d\\mathbf{F}_{\\mathrm{recoil}} = -\\frac{2}{3c}\\,\\epsilon \\sigma T^4\\,\\hat{\\mathbf{n}}\\,dA $$ <em>(0.75 points)</em></li>
    </ol>
    <p style="font-size:0.92rem; color:var(--text-main); margin:12px 0;">
        Now model the asteroid as a homogeneous sphere of radius \\(R\\) moving on a circular heliocentric orbit of semi-major axis \\(a\\), spinning <strong>prograde</strong> with constant angular speed \\(\\omega\\) about an axis perpendicular to its orbital plane (zero spin obliquity, \\(\\gamma = 0^\\circ\\)). Adopt asteroid-centered spherical coordinates \\((\\theta, \\varphi)\\) anchored to the Sun–asteroid line:
    </p>
    <ul style="padding-left: 20px; line-height: 1.7; font-size: 0.92rem; margin-bottom: 12px;">
        <li>\\(\\theta \\in [0, \\pi]\\) is the colatitude measured from the north spin pole (\\(\\theta = \\pi/2\\) is the equator).</li>
        <li>\\(\\varphi \\in [0, 2\\pi)\\) is the hour angle measured from local noon (\\(\\varphi = 0\\) faces the Sun, \\(\\varphi = \\pi/2\\) is local dusk, \\(\\varphi = \\pi\\) is midnight, and \\(\\varphi = 3\\pi/2\\) is local dawn).</li>
    </ul>
    <ol type="a" start="2" style="padding-left: 20px; line-height: 1.85; font-size: 0.92rem;">
        <li>Model the thermally active surface as a thin shell with effective heat capacity per unit area \\(C_A\\) (\\(\\mathrm{J\\,m^{-2}\\,K^{-1}}\\)) and thermal conductivity \\(k\\). For a surface patch rotating at rate \\(d\\varphi/dt = \\omega\\), show that the temperature obeys:
        $$ \\omega C_A\\,\\frac{dT}{d\\varphi} = F_{\\mathrm{abs}}(\\theta, \\varphi) - \\epsilon \\sigma T^4 $$
        where \\(F_{\\mathrm{abs}}(\\theta, \\varphi)\\) is the solar flux absorbed by the asteroid. <em>(0.50 points)</em></li>
    </ol>
    <p style="font-size:0.92rem; color:var(--text-main); margin:12px 0;">
        Approximate the absorbed solar flux per unit area as a global mean plus a smooth diurnal cosine modulation:
        $$ F_{\\mathrm{abs}}(\\theta, \\varphi) = \\frac{1}{4}(1 - A)\\mathcal{F}_\\odot\\left(1 + 2\\sin\\theta\\cos\\varphi\\right) $$
        where \\(A\\) is the Bond albedo and \\(\\mathcal{F}_\\odot = \\frac{L_\\odot}{4\\pi a^2}\\) is the solar irradiance at orbital radius \\(a\\).
    </p>
    <ol type="a" start="3" style="padding-left: 20px; line-height: 1.85; font-size: 0.92rem;">
        <li>To linearize the differential equation, write \\(T(\\theta, \\varphi) = T_0 + \\Delta T(\\theta, \\varphi)\\) where \\(T_0\\) is the mean equilibrium temperature (when thermal inertia is neglected) and \\(|\\Delta T(\\theta, \\varphi)| \\ll T_0\\). Find an expression for \\(T_0\\), and show that \\(\\Delta T(\\theta, \\varphi)\\) satisfies the linear differential equation:
        $$ \\frac{\\Theta}{4}\\,\\frac{d(\\Delta T)}{d\\varphi} + \\Delta T = \\Delta T_{\\mathrm{eq}}\\sin\\theta\\cos\\varphi $$
        Find the dimensionless <strong>thermal parameter</strong> \\(\\Theta\\) and characteristic temperature amplitude \\(\\Delta T_{\\mathrm{eq}}\\) in terms of the problem's invariants. <em>(1.00 point)</em></li>
        <li>Solve this differential equation for the steady-state periodic temperature perturbation \\(\\Delta T(\\theta, \\varphi)\\) in terms of \\(\\Delta T_{\\mathrm{eq}}, \\Theta, \\theta\\), and \\(\\varphi\\). <em>(0.75 points)</em></li>
        <li>Determine the <strong>thermal phase lag angle</strong> \\(\\delta\\) between local noon (\\(\\varphi = 0\\)) and the longitude of maximum surface temperature in terms of \\(\\Theta\\). <em>(0.50 points)</em></li>
    </ol>
</div>

<div class="task-box" style="border-left: 3px solid var(--accent-purple); background: var(--bg-sidebar); padding: 18px 22px; border-radius: var(--radius-md); margin-bottom: 16px;">
    <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:10px;">
        <strong style="color:var(--text-pure); font-size:1.02rem;">Part 2 — Net Yarkovsky Thrust and Orbital Drift Rate</strong>
        <span style="font-family:var(--font-mono); font-size:0.75rem; color:var(--accent-gold); background:rgba(255,207,92,0.12); padding:3px 9px; border-radius:6px;">3.0 Points</span>
    </div>
    <ol type="a" style="padding-left: 20px; line-height: 1.85; font-size: 0.92rem;">
        <li>Integrate the linearized recoil force over the entire spherical surface \\(S\\) of the asteroid to show that the net force component \\(F_v = \\mathbf{F}_Y \\cdot \\hat{\\mathbf{v}}\\) along the asteroid's orbital velocity unit vector \\(\\hat{\\mathbf{v}}\\) is:
        $$ F_v = \\frac{\\pi R^2(1 - A)\\mathcal{F}_\\odot}{9c} \\cdot \\frac{\\Theta}{1 + \\Theta^2 / 16} $$ <em>(1.25 points)</em></li>
        <li>Assuming the asteroid has bulk density \\(\\rho_{\\mathrm{bulk}}\\) and diameter \\(D = 2R\\), derive the semi-major axis drift rate \\(\\frac{da}{dt}\\) in terms of \\(A, \\mathcal{F}_\\odot, c, \\rho_{\\mathrm{bulk}}, D, \\Theta\\), and the orbital mean motion \\(n = \\sqrt{G M_\\odot / a^3}\\). Explain in one sentence how the formula modifies if the asteroid's spin axis has an arbitrary obliquity \\(\\gamma\\) relative to its orbital normal. <em>(1.00 point)</em></li>
        <li>Find the value of the thermal parameter \\(\\Theta_{\\mathrm{opt}}\\) (and the corresponding phase lag angle \\(\\delta_{\\mathrm{opt}}\\)) that maximizes the orbital drift rate \\(\\left|\\frac{da}{dt}\\right|\\). <em>(0.75 points)</em></li>
    </ol>
</div>

<div class="task-box" style="border-left: 3px solid var(--accent-gold); background: var(--bg-sidebar); padding: 18px 22px; border-radius: var(--radius-md);">
    <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:10px;">
        <strong style="color:var(--text-pure); font-size:1.02rem;">Part 3 — Dating a Collisional Asteroid Family</strong>
        <span style="font-family:var(--font-mono); font-size:0.75rem; color:var(--accent-gold); background:rgba(255,207,92,0.12); padding:3px 9px; border-radius:6px;">3.5 Points</span>
    </div>
    <p style="font-size:0.92rem; color:var(--text-main); margin-bottom:12px;">
        When a large parent asteroid shatters in a collision, its fragments are ejected into nearly identical initial orbits around a central semi-major axis \\(a_c\\). Over millions of years, fragments with prograde spins (\\(\\cos\\gamma > 0\\)) drift outward (\\(a > a_c\\)) while fragments with retrograde spins (\\(\\cos\\gamma < 0\\)) drift inward (\\(a < a_c\\)).
    </p>
    <p style="font-size:0.92rem; color:var(--text-main); margin-bottom:12px;">
        The figure below shows the distribution of reciprocal diameter \\(1/D\\) (\\(\\mathrm{km^{-1}}\\)) versus proper semi-major axis \\(a\\) (\\(\\mathrm{au}\\)) for a collisional asteroid family embedded in the Main Belt background. The solid straight lines trace the outer boundaries of the family's characteristic <strong>"V-shape"</strong>, defined by the fastest-drifting fragments (\\(\\gamma = 0^\\circ\\) on the right wing and \\(\\gamma = 180^\\circ\\) on the left wing).
    </p>
    <img src="assets/img/potw/yarkovsky_v_shape_family.png" alt="Plot of 1/D vs a for Collisional Asteroid Family" class="user-diagram" onclick="window.openImageModal(this)">
    <p style="font-size:0.92rem; color:var(--text-main); margin:12px 0 8px 0;">
        All family members share the following typical physical properties:
    </p>
    <ul style="padding-left: 20px; line-height: 1.7; font-size: 0.92rem; margin-bottom: 12px;">
        <li>Bulk density: \\(\\rho_{\\mathrm{bulk}} = 1000\\ \\mathrm{kg\\,m^{-3}}\\)</li>
        <li>Bond albedo: \\(A = 0.02\\) &nbsp;|&nbsp; Geometric visual albedo: \\(p_V = 0.05\\)</li>
        <li>Mean proper orbital eccentricity: \\(e = 0.21\\)</li>
        <li>Thermal emissivity: \\(\\epsilon = 0.90\\)</li>
        <li>Rotation period: \\(P_{\\mathrm{rot}} = 5.0\\ \\mathrm{h}\\)</li>
        <li>Effective surface heat capacity per unit area: \\(C_A = 440\\ \\mathrm{J\\,m^{-2}\\,K^{-1}}\\)</li>
        <li>Surface thermal conductivity: \\(k = 0.008\\ \\mathrm{W\\,m^{-1}\\,K^{-1}}\\)</li>
    </ul>
    <ol type="a" style="padding-left: 20px; line-height: 1.85; font-size: 0.92rem;">
        <li>Explain briefly why the outer boundaries of the family form straight lines in the \\(1/D\\) vs. \\(a\\) plane, and why the region <em>inside</em> the V-shape is densely populated with family members. <em>(0.75 points)</em></li>
        <li>From the figure, read off the family's central semi-major axis \\(a_c\\) (in \\(\\mathrm{au}\\)) and measure the magnitude of the slope \\(m\\) (in \\(\\mathrm{km^{-1}\\,au^{-1}}\\)) of the solid V-shape boundary lines. <em>(0.75 points)</em></li>
        <li>Compute the equilibrium temperature \\(T_0\\), the thermal parameter \\(\\Theta\\), and the maximum drift constant \\(K \\equiv D\\left|\\frac{da}{dt}\\right|_{\\max}\\) (in \\(\\mathrm{km\\cdot au\\cdot Myr^{-1}}\\)) for the boundary asteroids. <em>(1.00 point)</em></li>
        <li>Combine your measured slope \\(m\\) from (3b) with \\(K\\) from (3c) to calculate the age \\(\\Delta t\\) (in \\(\\mathrm{Myr}\\)) of the asteroid family. Name one physical effect neglected in this simple model that could alter the true age estimate. <em>(1.00 point)</em></li>
    </ol>
</div>`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 16px;">Concept: Lambertian thermal photon momentum recoil, diurnal heat-conduction phase lag, secular Yarkovsky orbital drift, and V-shape chronological dating of collisional asteroid families.</p>

<img src="assets/img/figures/rotations/potw_2026_w5_sol.svg" alt="Diurnal Yarkovsky recoil thrust geometry and thermal drift efficiency curve g(Theta)" class="user-diagram" onclick="window.openImageModal(this)">

<p><strong>Part 1 — Where Does the Thrust Come From? (3.5 Points)</strong></p>

<p><strong>1a. Lambertian Thermal Radiation Recoil Force (0.75 points):</strong><br>
A diffuse Lambertian surface of area \\(dA\\) emits power \\(dP(\\vartheta, \\phi') = I\\cos\\vartheta\\,dA\\,d\\Omega\\) into solid angle \\(d\\Omega = \\sin\\vartheta\\,d\\vartheta\\,d\\phi'\\) at polar angle \\(\\vartheta \\in [0, \\pi/2]\\) relative to the outward normal \\(\\hat{\\mathbf{n}}\\). Integrating over the outward hemisphere relates \\(I\\) to the total emitted flux \\(\\epsilon\\sigma T^4\\):</p>
<p>$$ \\epsilon\\sigma T^4 = \\int_0^{2\\pi} d\\phi' \\int_0^{\\pi/2} I\\cos\\vartheta\\sin\\vartheta\\,d\\vartheta = \\pi I \\implies I = \\frac{\\epsilon\\sigma T^4}{\\pi} $$</p>
<p>By azimuthal symmetry around \\(\\hat{\\mathbf{n}}\\), the tangential momentum components cancel. Each photon emitted at angle \\(\\vartheta\\) carries normal momentum \\(\\frac{dE}{c}\\cos\\vartheta\\) along \\(+\\hat{\\mathbf{n}}\\), imparting an inward recoil force \\(-\\frac{dP}{c}\\cos\\vartheta\\,\\hat{\\mathbf{n}}\\) on \\(dA\\):</p>
<p>$$ d\\mathbf{F}_{\\mathrm{recoil}} = -\\hat{\\mathbf{n}}\\,\\frac{dA}{c}\\int_0^{2\\pi} d\\phi' \\int_0^{\\pi/2} I\\cos^2\\vartheta\\sin\\vartheta\\,d\\vartheta = -\\hat{\\mathbf{n}}\\,\\frac{dA}{c}(2\\pi I)\\left(\\frac{1}{3}\\right) = \\mathbf{-\\frac{2}{3c}\\,\\epsilon\\sigma T^4\\,\\hat{\\mathbf{n}}\\,dA} $$</p>

<p><strong>1b. Surface Thermal Energy Balance (0.50 points):</strong><br>
A surface element of area \\(dA\\) and heat capacity per unit area \\(C_A\\) stores internal thermal energy \\(dU = C_A T\\,dA\\). Conservation of energy requires the rate of change of stored heat per unit area to equal absorbed solar flux minus emitted thermal flux:</p>
<p>$$ C_A\\frac{dT}{dt} = F_{\\mathrm{abs}}(\\theta, \\varphi) - \\epsilon\\sigma T^4 $$</p>
<p>Because the surface patch rotates through hour angle \\(\\varphi\\) at steady rate \\(\\frac{d\\varphi}{dt} = \\omega\\), the chain rule \\(\\frac{dT}{dt} = \\frac{d\\varphi}{dt}\\frac{dT}{d\\varphi} = \\omega\\frac{dT}{d\\varphi}\\) yields:</p>
<p>$$ \\mathbf{\\omega C_A\\,\\frac{dT}{d\\varphi} = F_{\\mathrm{abs}}(\\theta, \\varphi) - \\epsilon\\sigma T^4} $$</p>

<p><strong>1c. Linearization, Equilibrium Temperature \\(T_0\\) &amp; Thermal Parameter \\(\\Theta\\) (1.00 point):</strong><br>
Substituting \\(T(\\theta, \\varphi) = T_0 + \\Delta T(\\theta, \\varphi)\\) with \\(|\\Delta T| \\ll T_0\\), we expand \\(\\epsilon\\sigma T^4 \\simeq \\epsilon\\sigma T_0^4 + 4\\epsilon\\sigma T_0^3\\,\\Delta T\\). Matching the \\(\\varphi\\)-independent mean terms gives the equilibrium temperature \\(T_0\\):</p>
<p>$$ \\epsilon\\sigma T_0^4 = \\frac{1}{4}(1 - A)\\mathcal{F}_\\odot \\implies \\mathbf{T_0 = \\left[\\frac{(1 - A)\\mathcal{F}_\\odot}{4\\epsilon\\sigma}\\right]^{1/4}} $$</p>
<p>The remaining fluctuating terms satisfy:</p>
<p>$$ \\omega C_A\\,\\frac{d(\\Delta T)}{d\\varphi} + 4\\epsilon\\sigma T_0^3\\,\\Delta T = \\frac{1}{2}(1 - A)\\mathcal{F}_\\odot\\sin\\theta\\cos\\varphi = 2\\epsilon\\sigma T_0^4\\sin\\theta\\cos\\varphi $$</p>
<p>Dividing through by \\(4\\epsilon\\sigma T_0^3\\) yields \\(\\frac{\\Theta}{4}\\frac{d(\\Delta T)}{d\\varphi} + \\Delta T = \\Delta T_{\\mathrm{eq}}\\sin\\theta\\cos\\varphi\\), where:</p>
<p>$$ \\mathbf{\\Theta = \\frac{\\omega C_A}{\\epsilon\\sigma T_0^3}}, \\qquad \\mathbf{\\Delta T_{\\mathrm{eq}} = \\frac{T_0}{2} = \\frac{(1 - A)\\mathcal{F}_\\odot}{8\\epsilon\\sigma T_0^3}} $$</p>

<p><strong>1d. Steady-State Periodic Solution \\(\\Delta T(\\theta, \\varphi)\\) (0.75 points):</strong><br>
Substituting the periodic ansatz \\(\\Delta T(\\theta, \\varphi) = \\Delta T_{\\mathrm{eq}}\\sin\\theta\\left(\\alpha\\cos\\varphi + \\beta\\sin\\varphi\\right)\\) into the ODE gives \\(\\left(\\alpha + \\frac{\\Theta}{4}\\beta\\right)\\cos\\varphi + \\left(\\beta - \\frac{\\Theta}{4}\\alpha\\right)\\sin\\varphi = \\cos\\varphi\\), so \\(\\beta = \\frac{\\Theta}{4}\\alpha\\) and \\(\\alpha = \\frac{1}{1 + \\Theta^2/16}\\):</p>
<p>$$ \\mathbf{\\Delta T(\\theta, \\varphi) = \\frac{\\Delta T_{\\mathrm{eq}}\\sin\\theta}{1 + \\Theta^2 / 16}\\left(\\cos\\varphi + \\frac{\\Theta}{4}\\sin\\varphi\\right) = \\frac{\\Delta T_{\\mathrm{eq}}\\sin\\theta}{\\sqrt{1 + \\Theta^2 / 16}}\\cos(\\varphi - \\delta)} $$</p>

<p><strong>1e. Thermal Phase Lag Angle \\(\\delta\\) (0.50 points):</strong><br>
From the trigonometric identity \\(\\cos\\varphi + \\frac{\\Theta}{4}\\sin\\varphi = \\sqrt{1 + \\Theta^2/16}\\cos(\\varphi - \\delta)\\), surface temperature peaks in the afternoon at hour angle \\(\\varphi = \\delta\\):</p>
<p>$$ \\mathbf{\\tan\\delta = \\frac{\\Theta}{4} \\implies \\delta = \\arctan\\!\\left(\\frac{\\Theta}{4}\\right)} $$</p>

<hr style="border:none; border-top:1px solid var(--border-subtle); margin:16px 0;">

<p><strong>Part 2 — Net Yarkovsky Thrust and Orbital Drift Rate (3.0 Points)</strong></p>

<p><strong>2a. Surface Integration for the Along-Track Force \\(F_v\\) (1.25 points):</strong><br>
For a prograde-spinning asteroid (\\(\\gamma = 0^\\circ\\)), the local dusk meridian (\\(\\varphi = +\\pi/2\\)) trails the asteroid's motion (pointing along \\(-\\hat{\\mathbf{v}}\\)), while the dawn meridian (\\(\\varphi = 3\\pi/2\\)) faces forward along \\(+\\hat{\\mathbf{v}}\\). Thus, the outward normal \\(\\hat{\\mathbf{n}}(\\theta, \\varphi)\\) has projection \\(\\hat{\\mathbf{n}} \\cdot \\hat{\\mathbf{v}} = -\\sin\\theta\\sin\\varphi\\), and the recoil force \\(d\\mathbf{F}_{\\mathrm{recoil}} \\propto -\\hat{\\mathbf{n}}\\) has projection \\(-\\hat{\\mathbf{n}} \\cdot \\hat{\\mathbf{v}} = +\\sin\\theta\\sin\\varphi\\). Linearizing \\(T^4 \\simeq T_0^4 + 4T_0^3\\,\\Delta T\\) (where the isotropic \\(T_0^4\\) term integrates to zero) over \\(dA = R^2\\sin\\theta\\,d\\theta\\,d\\varphi\\):</p>
<p>$$ F_v = \\frac{2}{3c}\\epsilon\\sigma\\left(4T_0^3\\right)R^2 \\int_0^\\pi \\sin\\theta\\,d\\theta \\int_0^{2\\pi} \\Delta T(\\theta, \\varphi)\\sin\\theta\\sin\\varphi\\,d\\varphi $$</p>
<p>Using \\(4\\epsilon\\sigma T_0^3\\,\\Delta T_{\\mathrm{eq}} = \\frac{1}{2}(1 - A)\\mathcal{F}_\\odot\\), \\(\\int_0^\\pi \\sin^3\\theta\\,d\\theta = \\frac{4}{3}\\), \\(\\int_0^{2\\pi}\\cos\\varphi\\sin\\varphi\\,d\\varphi = 0\\), and \\(\\int_0^{2\\pi}\\sin^2\\varphi\\,d\\varphi = \\pi\\):</p>
<p>$$ F_v = \\frac{2}{3c}\\left[\\frac{1}{2}(1 - A)\\mathcal{F}_\\odot\\right]R^2\\left(\\frac{\\Theta / 4}{1 + \\Theta^2 / 16}\\right)\\left(\\frac{4}{3}\\right)\\pi = \\mathbf{\\frac{\\pi R^2(1 - A)\\mathcal{F}_\\odot}{9c}\\cdot\\frac{\\Theta}{1 + \\Theta^2 / 16}} $$</p>

<p><strong>2b. Semi-Major Axis Drift Rate \\(da/dt\\) &amp; Obliquity Dependence (1.00 point):</strong><br>
The orbital mechanical energy of the asteroid (mass \\(m = \\frac{4}{3}\\pi R^3 \\rho_{\\mathrm{bulk}} = \\frac{\\pi}{6}\\rho_{\\mathrm{bulk}}D^3\\)) is \\(E = -\\frac{G M_\\odot m}{2a}\\). Differentiating with respect to time and equating to the mechanical power \\(\\frac{dE}{dt} = F_v v_{\\mathrm{orb}} = F_v n a\\) (with \\(G M_\\odot = n^2 a^3\\)) gives \\(\\frac{da}{dt} = \\frac{2 F_v}{m n}\\). Substituting \\(F_v\\) and \\(R = D/2\\):</p>
<p>$$ \\frac{da}{dt} = \\frac{2}{\\left(\\frac{\\pi}{6}\\rho_{\\mathrm{bulk}}D^3\\right)n}\\cdot\\frac{\\pi(D/2)^2(1 - A)\\mathcal{F}_\\odot}{9c}\\cdot\\frac{\\Theta}{1 + \\Theta^2 / 16} = \\mathbf{\\frac{(1 - A)\\mathcal{F}_\\odot}{3 c \\rho_{\\mathrm{bulk}} D n}\\cdot\\frac{\\Theta}{1 + \\Theta^2 / 16}} $$</p>
<p>For an arbitrary spin obliquity \\(\\gamma\\), the diurnal drift rate is multiplied by \\(\\mathbf{\\cos\\gamma}\\) (the projection of the asteroid's spin axis onto the orbital angular momentum vector).</p>

<p><strong>2c. Optimal Thermal Parameter \\(\\Theta_{\\mathrm{opt}}\\) &amp; Phase Lag \\(\\delta_{\\mathrm{opt}}\\) (0.75 points):</strong><br>
Maximizing \\(g(\\Theta) = \\frac{\\Theta}{1 + \\Theta^2 / 16}\\) via \\(g'(\\Theta) = \\frac{1 - \\Theta^2 / 16}{(1 + \\Theta^2 / 16)^2} = 0\\) yields:</p>
<p>$$ \\mathbf{\\Theta_{\\mathrm{opt}} = 4}, \\qquad \\mathbf{\\delta_{\\mathrm{opt}} = \\arctan\\!\\left(\\frac{4}{4}\\right) = 45^\\circ = \\frac{\\pi}{4}\\text{ rad}} $$</p>

<hr style="border:none; border-top:1px solid var(--border-subtle); margin:16px 0;">

<p><strong>Part 3 — Dating a Collisional Asteroid Family (3.5 Points)</strong></p>

<p><strong>3a. Physical Origin of the Linear V-Shape Boundaries &amp; Interior Filling (0.75 points):</strong><br>
Over family age \\(\\Delta t\\), an asteroid of diameter \\(D\\) and spin obliquity \\(\\gamma\\) drifts by \\(\\Delta a = a - a_c = \\frac{K\\,\\Delta t}{D}\\cos\\gamma\\), where \\(K \\equiv D\\left|\\frac{da}{dt}\\right|_{\\max}\\) is independent of \\(D\\). The fastest-drifting asteroids have \\(\\cos\\gamma = \\pm 1\\) (\\(\\gamma = 0^\\circ\\) or \\(180^\\circ\\)), tracing straight boundary lines \\(\\frac{1}{D} = \\frac{|a - a_c|}{K\\,\\Delta t}\\) of slope \\(\\pm m = \\pm\\frac{1}{K\\,\\Delta t}\\) in the \\(1/D\\) vs. \\(a\\) plane. The interior of the V-shape is densely populated because fragments have random spin obliquities \\(\\cos\\gamma \\in (-1, +1)\\) (as well as YORP spin-axis reorientation), causing most fragments to drift less than the maximum \\(|\\cos\\gamma| = 1\\) envelope.</p>

<p><strong>3b. Reading \\(a_c\\) and Boundary Slope \\(m\\) from the V-Shape Plot (0.75 points):</strong><br>
From the vertex where the two solid boundary lines intersect (extrapolated to \\(1/D = 0\\)) in the inner Main Belt dark-family plot (the Eulalia / Nysa–Polana low-albedo complex; left wing runs from \\((2.357, 0.04)\\) to \\((2.288, 0.21)\\), right wing from \\((2.387, 0.04)\\) to \\((2.456, 0.21)\\)):</p>
<p>$$ a_c \\approx \\mathbf{2.37\\text{ au}} \\quad (\\text{accepting } 2.35\\text{--}2.40\\text{ au}), \\qquad m = \\left|\\frac{\\Delta(1/D)}{\\Delta a}\\right| \\approx \\mathbf{2.45\\ \\mathrm{km^{-1}\\,au^{-1}}} \\quad (\\text{accepting } 2.25\\text{--}2.65\\ \\mathrm{km^{-1}\\,au^{-1}}) $$</p>

<p><strong>3c. Equilibrium Temperature \\(T_0\\), Thermal Parameter \\(\\Theta\\) &amp; Drift Constant \\(K\\) (1.00 point):</strong><br>
At \\(a_c = 2.37\\text{ au}\\), the solar irradiance is \\(\\mathcal{F}_\\odot = \\frac{1361\\ \\mathrm{W\\,m^{-2}}}{(2.37)^2} \\approx 242.3\\ \\mathrm{W\\,m^{-2}}\\). With \\(A = 0.02\\), \\(\\epsilon = 0.90\\), and \\(\\sigma = 5.670 \\times 10^{-8}\\ \\mathrm{W\\,m^{-2}\\,K^{-4}}\\):</p>
<p>$$ T_0 = \\left[\\frac{(1 - 0.02)(242.3)}{4(0.90)(5.670 \\times 10^{-8})}\\right]^{1/4} \\approx \\mathbf{184.7\\text{ K}} \\qquad \\left(T_0 = \\frac{284.3\\text{ K}}{\\sqrt{a_c\\,[\\mathrm{au}]}}\\right) $$</p>
<p>With rotation period \\(P_{\\mathrm{rot}} = 5.0\\text{ h} = 18{,}000\\text{ s}\\) (\\(\\omega = \\frac{2\\pi}{18{,}000\\text{ s}} = 3.491 \\times 10^{-4}\\ \\mathrm{rad\\,s^{-1}}\\)) and \\(C_A = 440\\ \\mathrm{J\\,m^{-2}\\,K^{-1}}\\):</p>
<p>$$ \\Theta = \\frac{\\omega C_A}{\\epsilon\\sigma T_0^3} = \\frac{(3.491 \\times 10^{-4})(440)}{0.90(5.670 \\times 10^{-8})(184.7)^3} \\approx \\mathbf{0.478} \\qquad \\left(\\frac{\\Theta}{1 + \\Theta^2 / 16} \\approx \\mathbf{0.471}\\right) $$</p>
<p>At \\(a_c = 2.37\\text{ au}\\), the orbital mean motion is \\(n = \\frac{1.991 \\times 10^{-7}\\ \\mathrm{rad\\,s^{-1}}}{(2.37)^{3/2}} \\approx 5.457 \\times 10^{-8}\\ \\mathrm{rad\\,s^{-1}}\\). Evaluating \\(K = D\\left|\\frac{da}{dt}\\right|_{\\max}\\) for \\(D = 1\\text{ km} = 1000\\text{ m}\\):</p>
<p>$$ \\left|\\frac{da}{dt}\\right|_{1\\text{ km}} = \\frac{(1 - 0.02)(242.3)}{3(2.998 \\times 10^8)(1000)(1000)(5.457 \\times 10^{-8})}\\times 0.471 \\approx 2.28 \\times 10^{-6}\\ \\mathrm{m\\,s^{-1}} $$</p>
<p>Converting to \\(\\mathrm{au\\,Myr^{-1}}\\) (\\(1\\text{ Myr} = 3.1558 \\times 10^{13}\\text{ s},\\ 1\\text{ au} = 1.496 \\times 10^{11}\\text{ m}\\)):</p>
<p>$$ K = D\\left|\\frac{da}{dt}\\right|_{\\max} \\approx \\mathbf{4.81 \\times 10^{-4}\\ \\mathrm{km\\cdot au\\cdot Myr^{-1}}} $$</p>

<p><strong>3d. Collisional Family Age \\(\\Delta t\\) &amp; Neglected Physical Effects (1.00 point):</strong><br>
Since the V-shape boundary satisfies \\(\\frac{1}{D} = m|a - a_c| = \\frac{|a - a_c|}{K\\,\\Delta t}\\), the family age is \\(\\Delta t = \\frac{1}{m K}\\):</p>
<p>$$ \\Delta t = \\frac{1}{(2.45\\ \\mathrm{km^{-1}\\,au^{-1}})(4.81 \\times 10^{-4}\\ \\mathrm{km\\cdot au\\cdot Myr^{-1}})} \\approx \\mathbf{850\\text{ Myr}} \\quad (\\approx 0.75\\text{--}0.95\\text{ Gyr depending on } m) $$</p>
<p><strong>Neglected physical effects (any one for full credit):</strong></p>
<ul>
    <li><strong>Initial collisional ejection velocity dispersion (\\(\\Delta a_{\\mathrm{init}}\\)):</strong> Fragments are not born at a single point \\(a_c\\), giving the V-shape a finite initial width at \\(t = 0\\) (which causes a pure Yarkovsky fit to slightly overestimate the true age).</li>
    <li><strong>YORP effect &amp; spin-state evolution:</strong> Radiative torques (YORP) and sub-catastrophic collisions periodically flip spin axes (stochastic Yarkovsky/YORP random walks) and alter \\(P_{\\mathrm{rot}}\\), slowing the net long-term drift compared to constant \\(\\gamma = 0^\\circ\\) or \\(180^\\circ\\).</li>
    <li><strong>Non-zero orbital eccentricity (\\(e = 0.21\\)) and seasonal Yarkovsky component:</strong> Eccentricity increases the orbit-averaged solar flux by \\((1 - e^2)^{-1/2}\\) and planetary secular/mean-motion resonances can scatter fragments out of the V-shape wings.</li>
</ul>`
    },

    // Week 06 — 2026-W48 (23.11.2026 – 29.11.2026)
    "2026-W48": {
        type: "potw",
        isoWeek: "2026-W48",
        startDate: "2026-11-23",
        endDate: "2026-11-29",
        monthKey: "2026-11",
        uniqueId: "potw_2026_w6",
        weekNumber: 6,
        scheduledDate: "23.11.2026 – 29.11.2026",
        points: 10.0,
        title: "The Last Dance of a Compact Binary — The Neutron Star That May Not Be Seen",
        author: "Albert",
        module: "T8 · Relativistic Astrophysics, Black Holes & Gravitational Waves",
        difficultyClass: "hard",
        difficultyText: "8.4 / 10.0",
        description: `<p>A neutron star of gravitational mass \\(m\\) and circumferential radius \\(R\\) spirals towards a Kerr black hole of mass \\(M\\) and angular momentum \\(J\\). The orbit is prograde, equatorial, and nearly circular. Assume \\(m \\ll M\\) when using test-particle geodesics, but do not assume that the neutron star is a point particle when considering tidal disruption.</p>
<p>Define the black-hole dimensionless spin and gravitational radius by</p>
<p>$$ \\chi = \\frac{cJ}{GM^2}, \\qquad r_g = \\frac{GM}{c^2}, $$</p>
<p>and the neutron-star compactness by</p>
<p>$$ \\mathcal{C} = \\frac{Gm}{Rc^2}. $$</p>
<p>Take \\(0 \\leq \\chi &lt; 1\\), with the spin aligned with the orbital angular momentum. Magnetic fields, neutron-star spin, and the detailed equation of state are initially neglected.</p>
<p>The central question is whether the neutron star is torn apart while it is still outside the innermost stable circular orbit, or whether it reaches the relativistic plunge before it can be disrupted. This distinction may determine whether matter remains outside the black hole and whether an electromagnetic counterpart is possible.</p>
<p><strong>Model for tidal disruption.</strong> A useful order-of-magnitude estimate for the differential gravitational acceleration across the neutron star is</p>
<p>$$ \\Delta a \\simeq \\frac{2GMR}{r^3}, $$</p>
<p>while its surface gravity is \\(g_* = Gm/R^2\\). A fluid Roche model is represented by</p>
<p>$$ r_{\\mathrm{t}} = \\xi R \\left(\\frac{M}{m}\\right)^{1/3}, \\qquad \\xi = 2.4. \\qquad (1) $$</p>
<p>The local acceleration comparison determines the scaling, not the numerical value of \\(\\xi\\); the coefficient above is an adopted model parameter.</p>
<p><strong>Model for the relativistic orbit.</strong> Write \\(x = r/r_g\\). In geometric units \\(G = c = M = 1\\), define the dimensionless specific energy \\(\\mathcal{E}\\) and angular momentum \\(\\ell\\) of a test particle. The radial geodesic equation in the equatorial plane can be written</p>
<p>$$ \\left(\\frac{\\mathrm{d}x}{\\mathrm{d}\\hat{\\tau}}\\right)^2 = \\frac{\\mathcal{R}(x)}{x^4}, $$</p>
<p>where \\(\\hat{\\tau}\\) is proper time in units of \\(GM/c^3\\), and</p>
<p>$$ \\mathcal{R}(x) = \\left[\\mathcal{E}(x^2 + \\chi^2) - \\chi\\ell\\right]^2 - (x^2 - 2x + \\chi^2)\\left[x^2 + (\\ell - \\chi\\mathcal{E})^2\\right]. \\qquad (2) $$</p>
<p>Primes on \\(\\mathcal{R}\\) below denote derivatives with respect to \\(x\\) while holding \\(\\mathcal{E}\\) and \\(\\ell\\) fixed.</p>
<p>For a prograde circular equatorial orbit, the coordinate angular frequency measured by a distant observer is</p>
<p>$$ \\Omega = \\frac{c^3}{GM} \\frac{1}{x^{3/2} + \\chi}. \\qquad (3) $$</p>
<p>The dominant quadrupole gravitational-wave frequency is \\(f_{\\mathrm{src}} = \\Omega / \\pi\\). A source at cosmological redshift \\(z\\) is observed at \\(f_{\\mathrm{obs}} = f_{\\mathrm{src}} / (1+z)\\).</p>

<img src="assets/img/figures/rotations/potw_2026_w6_desc.svg" alt="Kerr black hole horizon, ISCO, and tidal disruption radius geometry for an inspiraling neutron star" class="user-diagram" onclick="window.openImageModal(this)">

<div class="task-box" style="margin-top: 18px; border-left-color: var(--accent-blue);">
    <div class="task-box-header">
        <span>Part I — From Tidal Forces to a Dimensionless Criterion</span>
        <span class="task-pts">1.5 Points</span>
    </div>
    <ol type="a" style="padding-left: 20px; line-height: 1.85; font-size: 0.92rem;">
        <li>Starting from the estimates for \\(\\Delta a\\) and \\(g_*\\), derive the scaling of the disruption radius with \\(R\\), \\(M\\), and \\(m\\). Explain why this local argument cannot determine the fluid coefficient \\(\\xi\\) exactly. <em>(0.5 points)</em></li>
        <li>Define \\(q = m/M\\). Show that the tidal radius in gravitational-radius units is
        $$ x_{\\mathrm{t}} = \\frac{r_{\\mathrm{t}}}{r_g} = \\frac{\\xi}{\\mathcal{C}} q^{2/3}. $$
        Explain which physical properties control whether \\(x_{\\mathrm{t}}\\) is large or small. <em>(0.5 points)</em></li>
        <li>State a physically justified criterion, within the quasi-circular model, for disruption to occur before the onset of the plunge. Explain why comparing \\(r_{\\mathrm{t}}\\) only with the event-horizon radius is not an adequate substitute. Distinguish carefully between disruption outside the innermost stable circular orbit and disruption during a subsequent plunge. <em>(0.5 points)</em></li>
    </ol>
</div>

<div class="task-box" style="border-left-color: var(--accent-rose);">
    <div class="task-box-header">
        <span>Part II — Finding the Kerr Innermost Stable Orbit</span>
        <span class="task-pts">3.5 Points</span>
    </div>
    <p style="font-size: 0.92rem; color: var(--text-main); margin-bottom: 12px;">
        A circular orbit is obtained when the radial motion has a stationary solution. Its marginally stable limit is the orbit at which radial stability is first lost.
    </p>
    <ol type="a" style="padding-left: 20px; line-height: 1.85; font-size: 0.92rem;">
        <li>Use equation (2) to explain why a circular orbit must satisfy \\(\\mathcal{R}(x) = 0\\) and \\(\\mathcal{R}'(x) = 0\\), while the marginally stable circular orbit additionally satisfies \\(\\mathcal{R}''(x) = 0\\). What physical information would be lost if the third condition were omitted? <em>(0.5 points)</em></li>
        <li>Eliminate \\(\\mathcal{E}\\) and \\(\\ell\\) from these three conditions for the prograde branch. Show that the dimensionless ISCO radius \\(x_{\\mathrm{ISCO}} = r_{\\mathrm{ISCO}}/r_g\\) obeys
        $$ x_{\\mathrm{ISCO}}^2 - 6x_{\\mathrm{ISCO}} + 8\\chi\\sqrt{x_{\\mathrm{ISCO}}} - 3\\chi^2 = 0. \\qquad (4) $$ <em>(1.25 points)</em></li>
        <li>Solve equation (4) for (i) a non-rotating black hole, \\(\\chi = 0\\), and (ii) a rapidly rotating black hole, \\(\\chi = 0.90\\). Select the physical prograde root and check that it lies outside the corresponding horizon, whose dimensionless radius is \\(x_+ = 1 + \\sqrt{1 - \\chi^2}\\). Numerical root-finding is allowed for the second case. <em>(0.5 points)</em></li>
        <li>By setting \\(r_{\\mathrm{t}} = r_{\\mathrm{ISCO}}\\), derive a critical black-hole mass \\(M_{\\mathrm{crit}}\\) above which the neutron star is not disrupted outside the ISCO in this model. Express your result both in dimensional form and in terms of the neutron-star compactness:
        $$ M_{\\mathrm{crit}} = m \\left(\\frac{\\xi}{x_{\\mathrm{ISCO}}\\,\\mathcal{C}}\\right)^{3/2}. $$
        Calculate \\(M_{\\mathrm{crit}}\\) for the two spins in part (c), using \\(m = 1.40\\,M_\\odot\\) and \\(R = 12.0\\ \\mathrm{km}\\). <em>(0.75 points)</em></li>
        <li>For a black hole of mass \\(M = 10.0\\,M_\\odot\\), determine whether the adopted model predicts disruption outside the ISCO for each of the two spins. Quantify how much the spin changes the answer, and explain why the result is not captured by comparing the tidal radius with the horizon alone. <em>(0.5 points)</em></li>
    </ol>
</div>

<div class="task-box" style="border-left-color: var(--accent-gold);">
    <div class="task-box-header">
        <span>Part III — The Terminal Gravitational-Wave Frequency</span>
        <span class="task-pts">2.5 Points</span>
    </div>
    <p style="font-size: 0.92rem; color: var(--text-main); margin-bottom: 12px;">
        Assume that the inspiral remains nearly circular up to the tidal radius. Treat the observed termination of the inspiral as occurring at \\(r \\simeq r_{\\mathrm{t}}\\); this is an idealized cutoff model, not a complete hydrodynamical calculation.
    </p>
    <ol type="a" style="padding-left: 20px; line-height: 1.85; font-size: 0.92rem;">
        <li>Combine equations (1) and (3) to derive an expression for the source-frame cutoff frequency in terms of \\(M\\), \\(m\\), \\(R\\), \\(\\xi\\), and \\(\\chi\\). <em>(0.5 points)</em></li>
        <li>In the Schwarzschild limit \\(\\chi = 0\\), show that the black-hole mass cancels and that
        $$ f_{\\mathrm{cut,src}} = \\frac{1}{\\pi \\xi^{3/2}} \\sqrt{\\frac{Gm}{R^3}}. \\qquad (5) $$
        Rewrite this in terms of the mean density of the neutron star. Explain the physical significance of the cancellation, and identify the assumptions on which it depends. In particular, explain why the cancellation alone does not guarantee that a stable orbit actually reaches the tidal radius. <em>(0.5 points)</em></li>
        <li>For the \\(M = 10.0\\,M_\\odot\\), \\(m = 1.40\\,M_\\odot\\), \\(R = 12.0\\ \\mathrm{km}\\) system with \\(\\chi = 0.90\\) and \\(z = 0.20\\), calculate \\(x_{\\mathrm{t}}\\), the source-frame cutoff frequency, and the observed cutoff frequency. Use equation (3), not the Schwarzschild limit. <em>(0.75 points)</em></li>
        <li>Compare the result in part (c) with the formal Schwarzschild value from equation (5). Calculate the fractional relativistic correction. Then use Part II to explain why, for this same \\(10.0\\,M_\\odot\\) system with \\(\\chi = 0\\), equation (5) would not describe a physically reached disruption event: the star encounters the ISCO first. A student claims that a measured cutoff frequency is therefore a direct measurement of neutron-star mean density, independent of the black-hole properties. State precisely when this claim is valid and why it fails in the spinning Kerr case. <em>(0.75 points)</em></li>
    </ol>
</div>

<div class="task-box" style="border-left-color: var(--accent-green);">
    <div class="task-box-header">
        <span>Part IV — What Can the Waveform Actually Tell Us?</span>
        <span class="task-pts">2.5 Points</span>
    </div>
    <p style="font-size: 0.92rem; color: var(--text-main); margin-bottom: 12px;">
        At leading order, the inspiral phase determines the detector-frame (redshifted) chirp mass
        $$ \\mathcal{M}_z = (1+z)\\mathcal{M}, \\qquad \\mathcal{M} = \\frac{(Mm)^{3/5}}{(M+m)^{1/5}}. \\qquad (6) $$
        The leading frequency evolution is
        $$ \\frac{\\mathrm{d}f_{\\mathrm{obs}}}{\\mathrm{d}t_{\\mathrm{obs}}} = \\frac{96}{5} \\pi^{8/3} \\left(\\frac{G\\mathcal{M}_z}{c^3}\\right)^{5/3} f_{\\mathrm{obs}}^{11/3}. \\qquad (7) $$
    </p>
    <ol type="a" style="padding-left: 20px; line-height: 1.85; font-size: 0.92rem;">
        <li>For the fiducial system in Part III, calculate \\(\\mathcal{M}\\) and \\(\\mathcal{M}_z\\) in solar masses. <em>(0.5 points)</em></li>
        <li>Let \\(q = m/M\\). Starting from equation (6), derive expressions for \\(M\\) and \\(m\\) in terms of \\(q\\) and the source-frame chirp mass. Then show explicitly how the inferred source-frame component masses vary with an assumed redshift if only \\(\\mathcal{M}_z\\) and \\(q\\) are measured. <em>(0.75 points)</em></li>
        <li>Suppose an event has measured values consistent with \\(\\mathcal{M}_z = 3.59\\,M_\\odot\\) and \\(q = 0.14\\), but no host galaxy redshift is available. Explain why these data do not uniquely determine the source-frame masses. Give the component masses for the trial value \\(z = 0.20\\), then repeat for \\(z = 0.50\\). Explain why both pairs produce the same leading detector-frame chirp. <em>(0.5 points)</em></li>
        <li>Assess the statement: <em>&ldquo;No electromagnetic counterpart was detected, so the compact companion must have been a black hole rather than a neutron star.&rdquo;</em> Use your results for the \\(10.0\\,M_\\odot\\) black hole to construct a counterargument. Then explain why disruption outside the ISCO would make an electromagnetic counterpart possible, but would not guarantee one. <em>(0.5 points)</em></li>
        <li>Identify two limitations of the model that could materially shift the disruption threshold or the observed cutoff. At least one must concern neutron-star matter and at least one must concern relativistic dynamics or the orbit. <em>(0.25 points)</em></li>
    </ol>
</div>

<p><strong>Numerical data:</strong></p>
<p>$$ G = 6.67430 \\times 10^{-11}\\ \\mathrm{m^3\\,kg^{-1}\\,s^{-2}}, \\qquad c = 2.99792458 \\times 10^8\\ \\mathrm{m\\,s^{-1}}, $$</p>
<p>$$ M_\\odot = 1.98847 \\times 10^{30}\\ \\mathrm{kg}, \\qquad 1\\ \\text{year} = 3.15576 \\times 10^7\\ \\mathrm{s}. $$</p>`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 16px;">Concept: Neutron-star tidal disruption by a spinning Kerr black hole, exact prograde Kerr ISCO derivation from radial geodesic stability, relativistic quadrupole cutoff frequency, and gravitational-wave chirp-mass–redshift degeneracy.</p>

<img src="assets/img/figures/rotations/potw_2026_w6_sol.svg" alt="Prograde Kerr ISCO vs tidal radius and critical black-hole mass boundary M_crit(chi)" class="user-diagram" onclick="window.openImageModal(this)">

<h4>Part I — From Tidal Forces to a Dimensionless Criterion (1.5 Points)</h4>

<p><strong>I(a) Tidal Radius Scaling &amp; Fluid Coefficient $\\xi$ [0.5 pts]:</strong></p>
<p>Tidal disruption sets in when the differential gravitational acceleration across the neutron star matches its own surface gravity, $\\Delta a \\simeq g_*$:</p>
<p>$$ \\frac{2 G M R}{r_{\\mathrm{t}}^3} \\simeq \\frac{G m}{R^2} \\implies r_{\\mathrm{t}}^3 \\simeq 2 R^3\\frac{M}{m} \\implies \\mathbf{r_{\\mathrm{t}} \\propto R\\left(\\frac{M}{m}\\right)^{1/3}} \\quad [0.25\\text{ pts}] $$</p>
<p>This local point-mass estimate yields only the scaling (with rigid-body coefficient $2^{1/3} \\approx 1.26$) and cannot determine the fluid Roche coefficient $\\xi = 2.4$ because a self-gravitating fluid star deforms into a prolate ellipsoid under tidal shear (amplifying its own quadrupole moment), experiences centrifugal/Coriolis forces in the corotating frame, and has a radially stratified density profile determined by its nuclear equation of state and general-relativistic self-gravity. <em>[0.25 pts]</em></p>

<p><strong>I(b) Dimensionless Tidal Radius $x_{\\mathrm{t}}$ [0.5 pts]:</strong></p>
<p>Dividing eq. (1) by $r_g = GM/c^2$ and inserting $\\mathcal{C} = Gm/(Rc^2)$ and $q = m/M$:</p>
<p>$$ x_{\\mathrm{t}} = \\frac{r_{\\mathrm{t}}}{r_g} = \\frac{\\xi R\\,(M/m)^{1/3}}{GM/c^2} = \\xi\\left(\\frac{Rc^2}{Gm}\\right)\\left(\\frac{m}{M}\\right)\\left(\\frac{M}{m}\\right)^{1/3} = \\mathbf{\\frac{\\xi}{\\mathcal{C}}\\,q^{2/3}} \\quad [0.25\\text{ pts}] $$</p>
<p>Hence $x_{\\mathrm{t}}$ is <strong>large</strong> (favoring disruption far outside the horizon) when the neutron star is less compact (smaller $\\mathcal{C}$, i.e., larger radius or lower mass, stiffer EoS) or when the black hole is less massive (larger $q = m/M$). Conversely, very massive black holes ($q \\ll 1$) or highly compact neutron stars drive $x_{\\mathrm{t}}$ down toward $O(1)$. <em>[0.25 pts]</em></p>

<p><strong>I(c) Quasi-Circular Disruption Criterion vs. Event Horizon [0.5 pts]:</strong></p>
<p>Within the quasi-circular inspiral model, disruption occurs before the onset of relativistic plunge if and only if:</p>
<p>$$ \\mathbf{r_{\\mathrm{t}} > r_{\\mathrm{ISCO}} \\iff x_{\\mathrm{t}} > x_{\\mathrm{ISCO}}(\\chi)} \\quad [0.25\\text{ pts}] $$</p>
<p>Comparing $r_{\\mathrm{t}}$ solely with the event horizon $r_+$ is inadequate because no stable circular orbits exist inside $r_{\\mathrm{ISCO}}$: once $r < r_{\\mathrm{ISCO}}$, the neutron star plunges rapidly on a dynamical free-fall timescale. If $r_{\\mathrm{t}} > r_{\\mathrm{ISCO}}$, tidal stripping unfolds gradually over orbits outside the ISCO, leaving bound tidal tails and an accretion disk capable of powering a kilonova and short GRB. If $r_+ < r_{\\mathrm{t}} < r_{\\mathrm{ISCO}}$, any disruption occurs mid-plunge with negative radial velocity, so nearly all stripped matter falls promptly across the horizon with negligible remnant disk mass. <em>[0.25 pts]</em></p>

<hr style="border:none; border-top:1px solid var(--border-subtle); margin:16px 0;">

<h4>Part II — Finding the Kerr Innermost Stable Orbit (3.5 Points)</h4>

<p><strong>II(a) Circular &amp; Marginally Stable Orbit Conditions [0.5 pts]:</strong></p>
<p>Write eq. (2) as $\\dot{x}^2 = V(x) \\equiv \\mathcal{R}(x)/x^4$, where overdots denote $d/d\\hat{\\tau}$. Differentiating yields radial acceleration $\\ddot{x} = \\frac{1}{2}V'(x) = \\frac{1}{2}[\\mathcal{R}'(x)/x^4 - 4\\mathcal{R}(x)/x^5]$. A circular orbit at constant $x = x_0 > 0$ requires zero radial speed ($\\dot{x} = 0 \\iff \\mathcal{R}(x_0) = 0$) and zero radial acceleration ($\\ddot{x} = 0 \\iff \\mathcal{R}'(x_0) = 0$). For radial perturbation $x = x_0 + \\delta x$, expanding $\\ddot{\\delta x} \\simeq \\frac{1}{2}V''(x_0)\\,\\delta x = \\frac{\\mathcal{R}''(x_0)}{2 x_0^4}\\,\\delta x$ shows that stability requires $\\mathcal{R}''(x_0) < 0$ (a restoring force), whereas instability corresponds to $\\mathcal{R}''(x_0) > 0$. The boundary between stable and unstable circular orbits—the ISCO—therefore satisfies $\\mathcal{R}(x) = \\mathcal{R}'(x) = \\mathcal{R}''(x) = 0$. Omitting $\\mathcal{R}'' = 0$ leaves the entire continuous family of circular orbits (both stable and unstable) parameterized by $x$ without identifying the innermost stable radius. <em>[0.5 pts]</em></p>

<p><strong>II(b) Exact Elimination of $\\mathcal{E}$ and $\\ell$ for the Prograde ISCO [1.25 pts]:</strong></p>
<p>Introduce the auxiliary constants $A \\equiv 1 - \\mathcal{E}^2 > 0$ (for bound orbits) and $b \\equiv \\ell - \\chi\\mathcal{E}$. Then $\\mathcal{E}(x^2 + \\chi^2) - \\chi\\ell = \\mathcal{E}x^2 - \\chi b$, and expanding eq. (2) cancels the constant $\\chi^2 b^2$ identically:</p>
<p>$$ \\begin{aligned} \\mathcal{R}(x) &= (\\mathcal{E}x^2 - \\chi b)^2 - (x^2 - 2x + \\chi^2)(x^2 + b^2) \\\\[4pt] &= (\\mathcal{E}^2 - 1)x^4 + 2x^3 - (b^2 + 2\\chi\\mathcal{E}b + \\chi^2)x^2 + 2b^2 x \\\\[4pt] &= x\\Big[-A x^3 + 2x^2 - (\\ell^2 + \\chi^2 A)x + 2b^2\\Big] \\equiv x\\,Q(x) \\quad [0.35\\text{ pts}] \\end{aligned} $$</p>
<p>where we used $b^2 + 2\\chi\\mathcal{E}b + \\chi^2 = (b + \\chi\\mathcal{E})^2 + \\chi^2(1 - \\mathcal{E}^2) = \\ell^2 + \\chi^2 A$. Since $x > 0$, the triple condition $\\mathcal{R} = \\mathcal{R}' = \\mathcal{R}'' = 0$ is equivalent to $Q(x)$ having a <strong>triple root</strong> at $x = x_{\\mathrm{ISCO}}$:</p>
<p>$$ Q(x) = -A(x - x_{\\mathrm{ISCO}})^3 = -A x^3 + 3A x_{\\mathrm{ISCO}} x^2 - 3A x_{\\mathrm{ISCO}}^2 x + A x_{\\mathrm{ISCO}}^3 \\quad [0.25\\text{ pts}] $$</p>
<p>Matching coefficients of $x^2$, $x^0$, and $x^1$ at $x = x_{\\mathrm{ISCO}}$ yields three direct algebraic relations:</p>
<ul style="padding-left: 20px; line-height: 1.8;">
    <li>$x^2$: $3 A x = 2 \\implies A = \\dfrac{2}{3x} \\implies \\mathcal{E} = \\sqrt{1 - \\dfrac{2}{3x}}$.</li>
    <li>$x^0$: $A x^3 = 2 b^2 \\implies b^2 = \\dfrac{x^2}{3} \\implies b = \\ell - \\chi\\mathcal{E} = +\\dfrac{x}{\\sqrt{3}}$ (choosing the positive sign for prograde orbits with $\\ell > 0$).</li>
    <li>$x^1$: $3 A x^2 = \\ell^2 + \\chi^2 A \\implies \\ell^2 = 2x - \\dfrac{2\\chi^2}{3x}$. <em>[0.25 pts]</em></li>
</ul>
<p>Substituting $\\ell = \\frac{x}{\\sqrt{3}} + \\chi\\sqrt{1 - \\frac{2}{3x}}$ into $\\ell^2 = 2x - \\frac{2\\chi^2}{3x}$ cancels $-\\frac{2\\chi^2}{3x}$ on both sides:</p>
<p>$$ \\frac{x^2}{3} + \\frac{2\\chi x}{\\sqrt{3}}\\sqrt{1 - \\frac{2}{3x}} + \\chi^2 = 2x \\implies 6x - x^2 - 3\\chi^2 = 2\\chi\\sqrt{3x^2 - 2x} $$</p>
<p>Squaring both sides and regrouping into a difference of squares:</p>
<p>$$ \\begin{aligned} 0 &= (x^2 - 6x + 3\\chi^2)^2 - 4\\chi^2(3x^2 - 2x) \\\\[4pt] &= (x^2 - 6x)^2 - 6\\chi^2(x^2 - 6x) + 9\\chi^4 - 64\\chi^2 x \\\\[4pt] &= (x^2 - 6x - 3\\chi^2)^2 - (8\\chi\\sqrt{x})^2 \\\\[4pt] &= \\left(x^2 - 6x + 8\\chi\\sqrt{x} - 3\\chi^2\\right)\\left(x^2 - 6x - 8\\chi\\sqrt{x} - 3\\chi^2\\right) \\quad [0.25\\text{ pts}] \\end{aligned} $$</p>
<p>For the prograde branch ($b = +x/\\sqrt{3}$, $6x - x^2 - 3\\chi^2 \\ge 0 \\implies x \\in [1, 6]$), the second factor $x(x - 6) - 8\\chi\\sqrt{x} - 3\\chi^2$ is strictly negative for all $\\chi > 0$ and $x \\in (0, 6]$ (it yields the retrograde ISCO in $[6, 9]$). Hence the prograde ISCO obeys:</p>
<p>$$ \\mathbf{x_{\\mathrm{ISCO}}^2 - 6x_{\\mathrm{ISCO}} + 8\\chi\\sqrt{x_{\\mathrm{ISCO}}} - 3\\chi^2 = 0} \\quad [0.15\\text{ pts}] $$</p>

<p><strong>II(c) ISCO &amp; Horizon Radii for $\\chi = 0$ and $\\chi = 0.90$ [0.5 pts]:</strong></p>
<ul style="padding-left: 20px; line-height: 1.8;">
    <li><strong>(i) Schwarzschild ($\\chi = 0$):</strong> Equation (4) reduces to $x(x - 6) = 0 \\implies \\mathbf{x_{\\mathrm{ISCO}} = 6.000}$, outside the event horizon $x_+ = 1 + \\sqrt{1 - 0} = \\mathbf{2.000}$. <em>[0.15 pts]</em></li>
    <li><strong>(ii) Rapidly Spinning Kerr ($\\chi = 0.90$):</strong> Setting $u = \\sqrt{x} > 0$, eq. (4) becomes $f(u) = u^4 - 6u^2 + 7.20\\,u - 2.43 = 0$. The event horizon lies at $x_+ = 1 + \\sqrt{1 - 0.81} = 1 + \\sqrt{0.19} = \\mathbf{1.436}$ ($u_+ = 1.198$, where $f(u_+) = -0.356 < 0$). Solving numerically (or via the exact Bardeen–Press–Teukolsky formula) yields the unique positive real root $u = 1.52344$, giving:
    $$ \\mathbf{x_{\\mathrm{ISCO}}(\\chi = 0.90) = 2.321} > x_+ = 1.436 \\quad [0.35\\text{ pts}] $$</li>
</ul>

<p><strong>II(d) Critical Black-Hole Mass $M_{\\mathrm{crit}}$ [0.75 pts]:</strong></p>
<p>Setting $x_{\\mathrm{t}} = x_{\\mathrm{ISCO}}$ gives $\\frac{\\xi}{\\mathcal{C}}q^{2/3} = x_{\\mathrm{ISCO}} \\implies \\frac{M}{m} = q^{-1} = \\left(\\frac{\\xi}{x_{\\mathrm{ISCO}}\\,\\mathcal{C}}\\right)^{3/2}$:</p>
<p>$$ \\mathbf{M_{\\mathrm{crit}} = m\\left(\\frac{\\xi}{x_{\\mathrm{ISCO}}\\,\\mathcal{C}}\\right)^{3/2} = \\frac{c^3}{G^{3/2} m^{1/2}}\\left(\\frac{\\xi R}{x_{\\mathrm{ISCO}}}\\right)^{3/2}} \\quad [0.25\\text{ pts}] $$</p>
<p>For $m = 1.40\\,M_\\odot = 2.7839 \\times 10^{30}\\ \\mathrm{kg}$ and $R = 12.0\\ \\mathrm{km} = 1.20 \\times 10^4\\ \\mathrm{m}$, the neutron-star compactness is:</p>
<p>$$ \\mathcal{C} = \\frac{Gm}{Rc^2} = \\frac{(6.67430 \\times 10^{-11})(2.7839 \\times 10^{30})}{(1.20 \\times 10^4)(2.99792458 \\times 10^8)^2} = \\mathbf{0.17228} \\quad [0.10\\text{ pts}] $$</p>
<p>Evaluating $M_{\\mathrm{crit}}$ with $\\xi = 2.4$:</p>
<ul style="padding-left: 20px; line-height: 1.8;">
    <li><strong>$\\chi = 0$ ($x_{\\mathrm{ISCO}} = 6.000$):</strong> $M_{\\mathrm{crit}}(0) = 1.40\\left(\\dfrac{2.4}{6.000 \\times 0.17228}\\right)^{3/2} = \\mathbf{4.95\\,M_\\odot}$ <em>[0.20 pts]</em></li>
    <li><strong>$\\chi = 0.90$ ($x_{\\mathrm{ISCO}} = 2.3209$):</strong> $M_{\\mathrm{crit}}(0.90) = 1.40\\left(\\dfrac{2.4}{2.3209 \\times 0.17228}\\right)^{3/2} = \\mathbf{20.6\\,M_\\odot}$ <em>[0.20 pts]</em></li>
</ul>

<p><strong>II(e) Fate of the $M = 10.0\\,M_\\odot$ System [0.5 pts]:</strong></p>
<p>For $M = 10.0\\,M_\\odot$, $r_g = GM/c^2 = 14.77\\ \\mathrm{km}$, $q = 0.140$, and $x_{\\mathrm{t}} = \\frac{2.4}{0.17228}(0.140)^{2/3} = \\mathbf{3.756}$ ($r_{\\mathrm{t}} = 55.5\\ \\mathrm{km}$):</p>
<ul style="padding-left: 20px; line-height: 1.8;">
    <li><strong>$\\chi = 0$:</strong> $M = 10.0\\,M_\\odot > M_{\\mathrm{crit}}(0) = 4.95\\,M_\\odot$ (equivalently $x_{\\mathrm{t}} = 3.76 < x_{\\mathrm{ISCO}} = 6.00$, i.e. $r_{\\mathrm{t}} = 55.5\\ \\mathrm{km} < r_{\\mathrm{ISCO}} = 88.6\\ \\mathrm{km}$). <strong>No disruption outside the ISCO</strong>—the neutron star plunges intact.</li>
    <li><strong>$\\chi = 0.90$:</strong> $M = 10.0\\,M_\\odot < M_{\\mathrm{crit}}(0.90) = 20.6\\,M_\\odot$ (equivalently $x_{\\mathrm{t}} = 3.76 > x_{\\mathrm{ISCO}} = 2.32$, i.e. $r_{\\mathrm{t}} = 55.5\\ \\mathrm{km} > r_{\\mathrm{ISCO}} = 34.3\\ \\mathrm{km}$). <strong>Tidal disruption occurs outside the ISCO</strong>.</li>
</ul>
<p>Increasing spin from $\\chi = 0$ to $0.90$ shrinks $x_{\\mathrm{ISCO}}$ by a factor of $2.585$ and raises $M_{\\mathrm{crit}}$ by a factor of $(6.000/2.3209)^{3/2} = \\mathbf{4.16}$, flipping the $10.0\\,M_\\odot$ binary from silent plunge to luminous tidal disruption. Crucially, even at $\\chi = 0$ we have $r_{\\mathrm{t}} = 55.5\\ \\mathrm{km} > r_+ = 29.5\\ \\mathrm{km}$, so a naive horizon-only comparison would falsely predict disruption outside the black hole when in reality the star crosses the ISCO first. <em>[0.5 pts]</em></p>

<hr style="border:none; border-top:1px solid var(--border-subtle); margin:16px 0;">

<h4>Part III — The Terminal Gravitational-Wave Frequency (2.5 Points)</h4>

<p><strong>III(a) Kerr Source-Frame Cutoff Frequency [0.5 pts]:</strong></p>
<p>Evaluating $x_{\\mathrm{t}}^{3/2} = \\left(\\frac{\\xi R c^2}{GM}\\right)^{3/2}\\left(\\frac{M}{m}\\right)^{1/2} = \\frac{c^3}{GM}\\sqrt{\\frac{\\xi^3 R^3}{G m}}$ and substituting into $f_{\\mathrm{cut,src}} = \\Omega(x_{\\mathrm{t}}) / \\pi$ from eq. (3):</p>
<p>$$ \\mathbf{f_{\\mathrm{cut,src}} = \\frac{c^3}{\\pi G M}\\frac{1}{x_{\\mathrm{t}}^{3/2} + \\chi} = \\frac{1}{\\pi\\left[\\sqrt{\\dfrac{\\xi^3 R^3}{G m}} + \\dfrac{\\chi G M}{c^3}\\right]}} \\quad [0.5\\text{ pts}] $$</p>

<p><strong>III(b) Schwarzschild Limit &amp; Mean-Density Relation [0.5 pts]:</strong></p>
<p>Setting $\\chi = 0$ cancels $G M / c^3$ identically, giving eq. (5), and substituting $\\bar{\\rho} = m / (\\frac{4}{3}\\pi R^3)$ yields:</p>
<p>$$ f_{\\mathrm{cut,src}} = \\frac{1}{\\pi\\xi^{3/2}}\\sqrt{\\frac{Gm}{R^3}} = \\mathbf{\\frac{1}{\\pi\\xi^{3/2}}\\sqrt{\\frac{4\\pi G\\bar{\\rho}}{3}}} \\quad [0.25\\text{ pts}] $$</p>
<p>Physically, the cancellation occurs because both the tidal acceleration $\\propto M/r_{\\mathrm{t}}^3$ and the Newtonian/Schwarzschild Keplerian orbital frequency squared $\\Omega^2 = GM/r_{\\mathrm{t}}^3$ depend on $M$ and $r_{\\mathrm{t}}$ purely through the combination $M/r_{\\mathrm{t}}^3$, which at the Roche limit equals the neutron-star mean density $\\propto m/R^3$. This cancellation assumes (i) $\\chi = 0$ (no frame dragging), (ii) the quasi-circular test-particle frequency law $\\Omega = \\sqrt{GM/r^3}$, and (iii) the simple Roche scaling $r_{\\mathrm{t}} \\propto R(M/m)^{1/3}$. However, the cancellation alone does <strong>not</strong> guarantee that a stable orbit reaches $r_{\\mathrm{t}}$: if $x_{\\mathrm{t}} < 6$, the binary terminates via ISCO plunge rather than tidal disruption. <em>[0.25 pts]</em></p>

<p><strong>III(c) Fiducial Kerr Cutoff Frequencies ($M = 10.0\\,M_\\odot$, $\\chi = 0.90$, $z = 0.20$) [0.75 pts]:</strong></p>
<p>From Part II(e), $x_{\\mathrm{t}} = \\mathbf{3.756}$, so $x_{\\mathrm{t}}^{3/2} = 7.2795$ and $x_{\\mathrm{t}}^{3/2} + \\chi = 8.1795$. With $\\frac{c^3}{GM} = 2.0303 \\times 10^4\\ \\mathrm{rad\\,s^{-1}}$:</p>
<p>$$ f_{\\mathrm{cut,src}} = \\frac{2.0303 \\times 10^4}{\\pi (8.1795)} = \\mathbf{790\\ \\mathrm{Hz}} \\quad (790.1\\ \\mathrm{Hz}) \\quad [0.5\\text{ pts}] $$</p>
<p>$$ f_{\\mathrm{cut,obs}} = \\frac{f_{\\mathrm{cut,src}}}{1 + z} = \\frac{790.1}{1.20} = \\mathbf{658\\ \\mathrm{Hz}} \\quad (658.4\\ \\mathrm{Hz}) \\quad [0.25\\text{ pts}] $$</p>

<p><strong>III(d) Formal Schwarzschild Comparison, Relativistic Correction &amp; Student Claim [0.75 pts]:</strong></p>
<p>Evaluating eq. (5) formally for $m = 1.40\\,M_\\odot$, $R = 12.0\\ \\mathrm{km}$ ($\\bar{\\rho} = 3.846 \\times 10^{17}\\ \\mathrm{kg\\,m^{-3}}$):</p>
<p>$$ f_{\\mathrm{cut,src}}^{\\mathrm{Schw}} = \\frac{1}{\\pi(2.4)^{3/2}}\\sqrt{\\frac{(6.67430 \\times 10^{-11})(2.7839 \\times 10^{30})}{(1.20 \\times 10^4)^3}} = \\mathbf{888\\ \\mathrm{Hz}} \\quad (887.7\\ \\mathrm{Hz}) \\quad [0.25\\text{ pts}] $$</p>
<p>The fractional Kerr spin correction is:</p>
<p>$$ \\frac{f_{\\mathrm{cut,src}}^{\\mathrm{Kerr}} - f_{\\mathrm{cut,src}}^{\\mathrm{Schw}}}{f_{\\mathrm{cut,src}}^{\\mathrm{Schw}}} = -\\frac{\\chi}{x_{\\mathrm{t}}^{3/2} + \\chi} = -\\frac{0.90}{8.1795} = \\mathbf{-11.0\\%} \\quad [0.15\\text{ pts}] $$</p>
<p>For this $10.0\\,M_\\odot$ black hole at $\\chi = 0$, Part II(e) proved $x_{\\mathrm{t}} = 3.76 < x_{\\mathrm{ISCO}} = 6.00$, so the neutron star plunges at $r_{\\mathrm{ISCO}}$ (where $f_{\\mathrm{ISCO,src}} \\approx 440\\ \\mathrm{Hz}$) and eq. (5) is never physically reached. Consequently, the student's claim holds <strong>only</strong> in the restrictive regime where $\\chi \\approx 0$, $z$ is independently known, and $M < M_{\\mathrm{crit}}(0) \\approx 5\\,M_\\odot$ so disruption genuinely occurs outside the ISCO. In the spinning Kerr case ($\\chi > 0$), frame dragging injects explicit dependence on both $\\chi$ and $M$ via the $+\\chi GM/c^3$ term (lowering $f_{\\mathrm{cut,src}}$ by $11\\%$ here), and the observer also measures the redshifted $f_{\\mathrm{obs}} = f_{\\mathrm{src}}/(1+z)$, breaking the direct, black-hole-independent density measurement. <em>[0.35 pts]</em></p>

<hr style="border:none; border-top:1px solid var(--border-subtle); margin:16px 0;">

<h4>Part IV — What Can the Waveform Actually Tell Us? (2.5 Points)</h4>

<p><strong>IV(a) Source-Frame and Detector-Frame Chirp Mass [0.5 pts]:</strong></p>
<p>For $M = 10.0\\,M_\\odot$, $m = 1.40\\,M_\\odot$, and $z = 0.20$:</p>
<p>$$ \\mathcal{M} = \\frac{(10.0 \\times 1.40)^{3/5}}{(10.0 + 1.40)^{1/5}}\\,M_\\odot = \\frac{14.0^{0.6}}{11.4^{0.2}}\\,M_\\odot = \\mathbf{2.994\\,M_\\odot} \\approx \\mathbf{2.99\\,M_\\odot} \\quad [0.25\\text{ pts}] $$</p>
<p>$$ \\mathcal{M}_z = (1 + z)\\mathcal{M} = 1.20(2.9943\\,M_\\odot) = \\mathbf{3.593\\,M_\\odot} \\approx \\mathbf{3.59\\,M_\\odot} \\quad [0.25\\text{ pts}] $$</p>

<p><strong>IV(b) Component Masses from $(\\mathcal{M}_z, q, z)$ [0.75 pts]:</strong></p>
<p>Substituting $m = qM$ into eq. (6) gives $\\mathcal{M} = \\frac{(qM^2)^{3/5}}{[M(1+q)]^{1/5}} = M\\,\\frac{q^{3/5}}{(1+q)^{1/5}}$, so:</p>
<p>$$ \\mathbf{M = \\mathcal{M}\\,\\frac{(1 + q)^{1/5}}{q^{3/5}}, \\qquad m = qM = \\mathcal{M}\\,q^{2/5}(1 + q)^{1/5}} \\quad [0.35\\text{ pts}] $$</p>
<p>Since $\\mathcal{M} = \\mathcal{M}_z / (1 + z)$, replacing $\\mathcal{M}$ with the measured detector-frame chirp mass $\\mathcal{M}_z$ makes both inferred source-frame masses scale strictly as $(1 + z)^{-1}$:</p>
<p>$$ \\mathbf{M(z) = \\frac{\\mathcal{M}_z}{1 + z}\\,\\frac{(1 + q)^{1/5}}{q^{3/5}}, \\qquad m(z) = \\frac{\\mathcal{M}_z}{1 + z}\\,q^{2/5}(1 + q)^{1/5}} \\quad [0.40\\text{ pts}] $$</p>

<p><strong>IV(c) Mass–Redshift Degeneracy at $\\mathcal{M}_z = 3.59\\,M_\\odot,\\ q = 0.14$ [0.5 pts]:</strong></p>
<p>In vacuum general relativity, there is no intrinsic mass scale: cosmological redshift stretches all frequencies by $(1 + z)^{-1}$ and times by $(1 + z)$, which is mathematically indistinguishable from scaling all binary masses up by $(1 + z)$ (as directly visible in eq. (7), which depends only on $\\mathcal{M}_z$). Evaluating $(1+q)^{1/5}/q^{3/5} = 1.14^{0.2}/0.14^{0.6} = 3.3389$:</p>
<ul style="padding-left: 20px; line-height: 1.8;">
    <li><strong>At $z = 0.20$:</strong> $\\mathcal{M} = 3.59/1.20 = 2.992\\,M_\\odot \\implies \\mathbf{M = 9.99\\,M_\\odot,\\quad m = 1.40\\,M_\\odot}$.</li>
    <li><strong>At $z = 0.50$:</strong> $\\mathcal{M} = 3.59/1.50 = 2.393\\,M_\\odot \\implies \\mathbf{M = 7.99\\,M_\\odot,\\quad m = 1.12\\,M_\\odot}$.</li>
</ul>
<p>Both binaries have identical $(1+z)\\mathcal{M} = 3.59\\,M_\\odot$ and identical mass ratio $q = 0.14$, so eq. (7) generates the exact same leading-order inspiral chirp $df_{\\mathrm{obs}}/dt_{\\mathrm{obs}}$ at the detector. <em>[0.5 pts]</em></p>

<p><strong>IV(d) Assessment of the Missing Electromagnetic Counterpart Claim [0.5 pts]:</strong></p>
<p>The statement is <strong>false</strong>. As shown in Part II(e), a $1.40\\,M_\\odot$ neutron star merging with a non-spinning (or slowly spinning) $10.0\\,M_\\odot$ black hole has $r_{\\mathrm{t}} = 55.5\\ \\mathrm{km} < r_{\\mathrm{ISCO}} = 88.6\\ \\mathrm{km}$: the neutron star is swallowed whole without tidal disruption, leaving no exterior ejecta or accretion torus and therefore producing <strong>no</strong> electromagnetic counterpart despite being a genuine neutron star. Furthermore, even when $r_{\\mathrm{t}} > r_{\\mathrm{ISCO}}$ (e.g., $\\chi = 0.90$), an EM counterpart is <em>not guaranteed</em> to be detected: the remnant ejecta mass may be tiny if $r_{\\mathrm{t}}$ barely exceeds $r_{\\mathrm{ISCO}}$, relativistic jet emission (short GRB) is narrowly beamed away from most observers, and a faint/red lanthanide-rich kilonova at $z \\gtrsim 0.2$ may fall below telescope sensitivity limits, lie behind the Sun, or be missed inside a large GW sky-localization area. <em>[0.5 pts]</em></p>

<p><strong>IV(e) Model Limitations [0.25 pts]:</strong></p>
<ul style="padding-left: 20px; line-height: 1.8;">
    <li><strong>Neutron-star matter:</strong> Neglecting the nuclear equation of state (tidal deformability $\\Lambda$, stellar radius/density stratification) and strong neutron-star magnetic fields or crust rigidity—a stiffer EoS increases $R$ (decreasing $\\mathcal{C}$ and raising $M_{\\mathrm{crit}} \\propto R^{3/2}$), while finite tidal deformation shifts the effective $\\xi$ and modifies the late-inspiral GW phase. <em>[0.125 pts]</em></li>
    <li><strong>Relativistic dynamics / orbit:</strong> Assuming the test-particle limit ($m \\ll M$, whereas $q = 0.14$ introduces non-negligible finite-mass-ratio self-force shifts to the ISCO), neglecting spin–orbit misalignment/precession (tilted BH spins shift the innermost stable spherical orbit outward, suppressing disruption), or neglecting the breakdown of the quasi-circular approximation as GW radiation reaction accelerates the radial inspiral near the ISCO. <em>[0.125 pts]</em></li>
</ul>`
    },

    // Week 07 — 2026-W49 (30.11.2026 – 06.12.2026)
    "2026-W49": {
        type: "potw",
        isoWeek: "2026-W49",
        startDate: "2026-11-30",
        endDate: "2026-12-06",
        monthKey: "2026-12",
        uniqueId: "potw_2026_w7",
        weekNumber: 7,
        scheduledDate: "30.11.2026 – 06.12.2026",
        points: 10.0,
        title: "Acoustic Feedback and Buoyant Bubbles in the Perseus Cluster",
        author: "Mihai",
        module: "T11 & T12 · Cluster Astrophysics & Plasma Physics",
        difficultyClass: "hard",
        difficultyText: "8.2 / 10.0",
        description: `<h3>Physical Background</h3>
<p>The Perseus cluster (Abell 426) is the brightest galaxy cluster in the X-ray sky, located at a cosmological redshift \\(z = 0.0183\\). Its gravitational potential well is filled with a tenuous, hot, fully ionized plasma known as the <em>intracluster medium</em> (ICM), which glows brightly in X-rays via thermal bremsstrahlung.</p>
<p>For decades, X-ray observations of Perseus and similar &ldquo;cool-core&rdquo; clusters posed a major astrophysical puzzle known as the <em>cooling flow problem</em>. Because the gas density rises steeply toward the cluster center, radiative energy losses in the inner core are so rapid that the plasma should cool, lose pressure support, and flow inward onto the central giant elliptical galaxy, NGC 1275, condensing into cold gas and stars at rates exceeding \\(10^3\\,M_\\odot\\ \\mathrm{yr^{-1}}\\). However, high-resolution X-ray spectroscopy reveals almost no gas cooling below \\(\\sim 1\\ \\mathrm{keV}\\), implying that an energetic feedback mechanism continuously replenishes the radiated heat.</p>
<p>Deep imaging with the <em>Chandra X-ray Observatory</em> revealed two coupled structures in the core of Perseus:</p>
<ol style="padding-left: 20px; line-height: 1.8; margin-bottom: 14px;">
    <li>Immediately north and south of the central supermassive black hole in NGC 1275 lie two dark, nearly spherical cavities (&ldquo;bubbles&rdquo;) inflated by relativistic jets from the active galactic nucleus (AGN), which displace the surrounding X-ray-emitting plasma and subsequently detach and rise buoyantly through the cluster atmosphere.</li>
    <li>Surrounding these inner cavities is a system of concentric, evenly spaced, quasi-spherical ripples in X-ray surface brightness radiating outward through the cluster core.</li>
</ol>
<p>These ripples are interpreted as weakly damped spherical acoustic waves driven cyclically by the inflation of the AGN bubbles. As the waves propagate outward, dissipative transport processes convert their mechanical energy into heat across the cooling core.</p>

<h3>Cluster Model, Constants, and Reference Identities</h3>
<p>Unless stated otherwise in a specific sub-question, adopt the following model for the Perseus cluster core:</p>
<ul style="padding-left: 20px; line-height: 1.8; margin-bottom: 14px;">
    <li><strong>ICM chemical composition (by mass):</strong> Hydrogen \\(X = 0.70\\), Helium \\(Y = 0.28\\), and heavier elements (&ldquo;metals&rdquo;) \\(Z = 0.02\\), modeled as fully ionized oxygen (\\(^{16}_{8}\\mathrm{O}\\)).</li>
    <li><strong>Equilibrium thermodynamic state:</strong> The unperturbed ICM is an ideal monatomic gas (\\(\\gamma = 5/3\\)) in local thermodynamic equilibrium (\\(T_e = T_i = T_0\\)) at uniform temperature \\(k_B T_0 = 4.0\\ \\mathrm{keV}\\), with radial electron number density profile
    $$ n_{e,0}(r) = n_{e,0}\\left(\\frac{r_0}{r}\\right), \\qquad n_{e,0} = 0.030\\ \\mathrm{cm^{-3}} \\text{ at } r_0 = 25.0\\ \\mathrm{kpc}. $$</li>
    <li><strong>Observed ripple angular spacing:</strong> \\(\\Delta\\theta = 30.0''\\).</li>
    <li><strong>Inner AGN cavities:</strong> Two symmetric spheres formed at radius \\(r_{\\mathrm{in}} = 10.0\\ \\mathrm{kpc}\\), each of initial radius \\(R_{b,\\mathrm{in}} = 4.0\\ \\mathrm{kpc}\\), filled with ultrarelativistic plasma (\\(\\gamma_{\\mathrm{rel}} = 4/3\\)) of negligible mass density.</li>
    <li><strong>Radiative cooling function at \\(4.0\\ \\mathrm{keV}\\):</strong> \\(\\Lambda(T_0) = 2.2 \\times 10^{-23}\\ \\mathrm{erg\\,cm^3\\,s^{-1}}\\), defined such that the volumetric radiative cooling rate is \\(\\mathcal{L}_{\\mathrm{cool}} = n_e n_{\\mathrm{H}} \\Lambda(T_0)\\), where \\(n_{\\mathrm{H}}\\) is the hydrogen number density.</li>
</ul>

<table style="width:100%; border-collapse:collapse; margin: 14px 0 16px; font-family:var(--font-mono); font-size:0.82rem;">
    <thead>
        <tr style="border-bottom:1px solid var(--border-light); color:var(--accent-blue); text-align:left;">
            <th style="padding:7px 8px;">Constant</th>
            <th style="padding:7px 8px;">Value</th>
        </tr>
    </thead>
    <tbody>
        <tr style="border-bottom:1px solid var(--border-subtle);"><td style="padding:7px 8px;">Proton mass \\(m_p\\)</td><td style="padding:7px 8px;">\\(1.673 \\times 10^{-24}\\ \\mathrm{g}\\)</td></tr>
        <tr style="border-bottom:1px solid var(--border-subtle);"><td style="padding:7px 8px;">Boltzmann constant \\(k_B\\)</td><td style="padding:7px 8px;">\\(1.381 \\times 10^{-16}\\ \\mathrm{erg\\,K^{-1}}\\)</td></tr>
        <tr style="border-bottom:1px solid var(--border-subtle);"><td style="padding:7px 8px;">Elementary charge \\(e\\)</td><td style="padding:7px 8px;">\\(4.803 \\times 10^{-10}\\ \\mathrm{statC}\\)</td></tr>
        <tr style="border-bottom:1px solid var(--border-subtle);"><td style="padding:7px 8px;">Kiloelectronvolt \\(1\\ \\mathrm{keV}\\)</td><td style="padding:7px 8px;">\\(1.602 \\times 10^{-9}\\ \\mathrm{erg}\\)</td></tr>
        <tr style="border-bottom:1px solid var(--border-subtle);"><td style="padding:7px 8px;">Hubble constant \\(H_0\\)</td><td style="padding:7px 8px;">\\(70.0\\ \\mathrm{km\\,s^{-1}\\,Mpc^{-1}}\\)</td></tr>
        <tr style="border-bottom:1px solid var(--border-subtle);"><td style="padding:7px 8px;">Speed of light \\(c\\)</td><td style="padding:7px 8px;">\\(2.998 \\times 10^{10}\\ \\mathrm{cm\\,s^{-1}}\\)</td></tr>
        <tr style="border-bottom:1px solid var(--border-subtle);"><td style="padding:7px 8px;">Kiloparsec \\(1\\ \\mathrm{kpc}\\)</td><td style="padding:7px 8px;">\\(3.086 \\times 10^{21}\\ \\mathrm{cm}\\)</td></tr>
        <tr style="border-bottom:1px solid var(--border-subtle);"><td style="padding:7px 8px;">Tropical year \\(1\\ \\mathrm{yr}\\)</td><td style="padding:7px 8px;">\\(3.156 \\times 10^7\\ \\mathrm{s}\\)</td></tr>
        <tr style="border-bottom:1px solid var(--border-subtle);"><td style="padding:7px 8px;">Solar mass \\(M_\\odot\\)</td><td style="padding:7px 8px;">\\(1.989 \\times 10^{33}\\ \\mathrm{g}\\)</td></tr>
        <tr><td style="padding:7px 8px;">Age of the Universe \\(t_{\\mathrm{age}}\\)</td><td style="padding:7px 8px;">\\(1.38 \\times 10^{10}\\ \\mathrm{yr}\\)</td></tr>
    </tbody>
</table>

<p><strong>Mathematical Identity:</strong></p>
<p>$$ \\int_{-\\infty}^{\\infty} \\cos(u^2)\\,du = \\int_{-\\infty}^{\\infty} \\sin(u^2)\\,du = \\sqrt{\\frac{\\pi}{2}}. $$</p>

<img src="assets/img/figures/rotations/potw_2026_w7_desc.svg" alt="Perseus cluster NGC 1275 buoyant cavities, concentric acoustic ripples, and Chandra line-of-sight chord" class="user-diagram" onclick="window.openImageModal(this)">

<div class="task-box" style="margin-top: 18px; border-left-color: var(--accent-blue);">
    <div class="task-box-header">
        <span>Part A — Plasma Thermodynamics and the Cooling Flow Puzzle</span>
        <span class="task-pts">1.8 Points</span>
    </div>
    <ul style="list-style: none; padding-left: 0; line-height: 1.85; font-size: 0.92rem;">
        <li style="margin-bottom: 10px;"><strong>A.1 (0.6 pts):</strong> Determine the mean molecular weight per particle \\(\\mu\\), the mean molecular weight per free electron \\(\\mu_e\\), and the ratio of hydrogen nuclei to free electrons \\(n_{\\mathrm{H}} / n_e\\) in the fully ionized ICM.</li>
        <li><strong>A.2 (1.2 pts):</strong> Define the local radiative cooling time \\(t_{\\mathrm{cool}}(r)\\) as the ratio of thermal kinetic energy density to the volumetric radiative cooling rate. Find the <em>cooling radius</em> \\(r_{\\mathrm{cool}}\\) at which \\(t_{\\mathrm{cool}}(r_{\\mathrm{cool}}) = t_{\\mathrm{age}}\\). In the absence of heating, gas inside \\(r_{\\mathrm{cool}}\\) cools isobarically in a steady-state subsonic inflow and condenses out of the hot phase at the center. Neglecting gravitational work, determine the classical mass deposition rate \\(\\dot{M}_{\\mathrm{cool}}\\) (in \\(M_\\odot\\ \\mathrm{yr^{-1}}\\)) across \\(r_{\\mathrm{cool}}\\).</li>
    </ul>
</div>

<div class="task-box" style="border-left-color: var(--accent-rose);">
    <div class="task-box-header">
        <span>Part B — Acoustic Wave Kinematics and Buoyant Stratification</span>
        <span class="task-pts">1.8 Points</span>
    </div>
    <ul style="list-style: none; padding-left: 0; line-height: 1.85; font-size: 0.92rem;">
        <li style="margin-bottom: 10px;"><strong>B.1 (0.8 pts):</strong> Determine the adiabatic sound speed \\(c_s\\), the physical wavelength \\(\\lambda\\) of the ripples, and their angular oscillation frequency \\(\\omega\\).</li>
        <li><strong>B.2 (1.0 pt):</strong> Because the equilibrium atmosphere is radially stratified in the cluster's gravitational potential, a fluid element displaced radially from equilibrium experiences a restoring buoyancy force and oscillates at the local Brunt–Väisälä frequency \\(N(r)\\). Assuming hydrostatic equilibrium, obtain an expression for \\(N(r)\\) in terms of \\(\\gamma\\), \\(c_s\\), and \\(r\\). Evaluate \\(N(r_0)\\) at \\(r_0 = 25.0\\ \\mathrm{kpc}\\) and compare it with \\(\\omega\\) to determine whether buoyancy modifies the ripple propagation.</li>
    </ul>
</div>

<div class="task-box" style="border-left-color: var(--accent-gold);">
    <div class="task-box-header">
        <span>Part C — Line-of-Sight X-Ray Surface Brightness Projection</span>
        <span class="task-pts">2.2 Points</span>
    </div>
    <p style="font-size: 0.92rem; color: var(--text-main); margin-bottom: 12px;">
        In the \\(4.0\\ \\mathrm{keV}\\) ICM, X-ray emission is dominated by optically thin thermal bremsstrahlung with volume emissivity \\(\\varepsilon_{\\mathrm{ff}} \\propto n_e n_i T^{1/2}\\), where \\(n_i\\) is the total ion number density. An observer measures projected X-ray surface brightness \\(S_X(b) \\propto \\int_{-\\infty}^{\\infty} \\varepsilon_{\\mathrm{ff}}(r)\\,d\\ell\\) along a line of sight \\(\\ell\\) at projected impact parameter \\(b\\) from the cluster center, where \\(r = \\sqrt{b^2 + \\ell^2}\\).
    </p>
    <ul style="list-style: none; padding-left: 0; line-height: 1.85; font-size: 0.92rem;">
        <li style="margin-bottom: 10px;"><strong>C.1 (0.4 pts):</strong> For a small, adiabatic density perturbation (\\(\\delta n_e / n_e \\ll 1\\)), express the fractional perturbation in volume emissivity \\(\\delta \\varepsilon_{\\mathrm{ff}} / \\varepsilon_{\\mathrm{ff}}\\) in terms of \\(\\delta n_e / n_e\\).</li>
        <li style="margin-bottom: 10px;"><strong>C.2 (1.2 pts):</strong> Model the ripples as a continuous, small-amplitude spherical harmonic wave train with fractional electron density perturbation
        $$ \\frac{\\delta n_e(r)}{n_{e,0}(r)} = A \\cos(k r), \\qquad A \\ll 1, $$
        where \\(k = 2\\pi / \\lambda\\). In the short-wavelength regime (\\(\\lambda \\ll b\\)), evaluate the fractional surface brightness perturbation \\(\\delta S_X(b) / S_{X,0}(b)\\) as a function of \\(b\\), \\(A\\), \\(\\lambda\\), and \\(k\\).</li>
        <li><strong>C.3 (0.6 pts):</strong> At projected radius \\(b = r_0 = 25.0\\ \\mathrm{kpc}\\), Chandra observations measure a peak fractional surface brightness ripple amplitude \\((\\delta S_X / S_{X,0})_{\\max} = 0.040\\). Determine the intrinsic density wave amplitude \\(A\\) at \\(r_0\\) and calculate the radial spatial offset \\(\\Delta r_{\\mathrm{proj}}\\) between a projected 2D surface-brightness crest and the corresponding 3D spherical density crest.</li>
    </ul>
</div>

<div class="task-box" style="border-left-color: var(--accent-green);">
    <div class="task-box-header">
        <span>Part D — Buoyant AGN Bubbles and Acoustic Energetics</span>
        <span class="task-pts">1.8 Points</span>
    </div>
    <ul style="list-style: none; padding-left: 0; line-height: 1.85; font-size: 0.92rem;">
        <li style="margin-bottom: 10px;"><strong>D.1 (0.6 pts):</strong> After inflation at \\(r_{\\mathrm{in}} = 10.0\\ \\mathrm{kpc}\\), each relativistic cavity detaches and rises buoyantly at terminal speed \\(v_{\\mathrm{rise}}\\) governed by the balance between Archimedes' buoyant force and hydrodynamic ram drag \\(F_{\\mathrm{drag}} = \\frac{1}{2} C_D \\rho_0(r) v_{\\mathrm{rise}}^2 (\\pi R_b^2)\\) with drag coefficient \\(C_D = 0.75\\). Determine \\(v_{\\mathrm{rise}}\\) at \\(r_{\\mathrm{in}} = 10.0\\ \\mathrm{kpc}\\) and compare it with \\(c_s\\).</li>
        <li style="margin-bottom: 10px;"><strong>D.2 (0.6 pts):</strong> As both cavities ascend adiabatically from \\(r_{\\mathrm{in}} = 10.0\\ \\mathrm{kpc}\\) to \\(r_0 = 25.0\\ \\mathrm{kpc}\\) in continuous pressure equilibrium with the ambient ICM, they expand and perform mechanical work on the surrounding gas. Find the cavity radius \\(R_b(r_0)\\) at \\(25.0\\ \\mathrm{kpc}\\) and calculate the total \\(P\\,dV\\) expansion work \\(W_{\\mathrm{exp,tot}}\\) performed by both cavities during this ascent.</li>
        <li><strong>D.3 (0.6 pts):</strong> Using your result for \\(A\\) from C.3, determine the time-averaged acoustic wave luminosity \\(L_{\\mathrm{wave}}(r_0)\\) crossing a sphere of radius \\(r_0 = 25.0\\ \\mathrm{kpc}\\). Assuming one pair of cavities is inflated at \\(r_{\\mathrm{in}}\\) per wave period \\(T_{\\mathrm{wave}} = 2\\pi / \\omega\\), find what fraction of the time-averaged initial cavity enthalpy power \\(P_{\\mathrm{cav}} = H_{\\mathrm{in,tot}} / T_{\\mathrm{wave}}\\) is carried by acoustic waves at \\(r_0\\).</li>
    </ul>
</div>

<div class="task-box" style="border-left-color: var(--accent-blue);">
    <div class="task-box-header">
        <span>Part E — Viscous and Conductive Wave Dissipation</span>
        <span class="task-pts">2.4 Points</span>
    </div>
    <p style="font-size: 0.92rem; color: var(--text-main); margin-bottom: 12px;">
        In a real plasma, both shear viscosity \\(\\eta\\) and thermal conductivity \\(\\kappa\\) damp acoustic waves. For a one-dimensional longitudinal wave propagating along the \\(x\\)-axis, the linearized continuity, Navier–Stokes momentum, and thermal entropy equations are
        $$ \\frac{\\partial \\rho_1}{\\partial t} + \\rho_0 \\frac{\\partial u_1}{\\partial x} = 0, \\qquad \\rho_0 \\frac{\\partial u_1}{\\partial t} = -\\frac{\\partial P_1}{\\partial x} + \\frac{4}{3}\\eta \\frac{\\partial^2 u_1}{\\partial x^2}, $$
        $$ \\rho_0 c_V \\frac{\\partial T_1}{\\partial t} - \\frac{P_0}{\\rho_0}\\frac{\\partial \\rho_1}{\\partial t} = \\kappa \\frac{\\partial^2 T_1}{\\partial x^2}, $$
        where \\(\\rho_1\\), \\(u_1\\), \\(P_1\\), and \\(T_1\\) are first-order perturbations, and \\(c_V\\) is the specific heat capacity at constant volume. In an unmagnetized plasma, classical Spitzer transport coefficients in cgs units are given by
        $$ \\eta_{\\mathrm{Sp}} = 0.406\\,\\frac{m_p^{1/2} (k_B T_0)^{5/2}}{e^4 \\ln\\Lambda}, \\qquad \\kappa_{\\mathrm{Sp}} = 1.84 \\times 10^{-5}\\,\\frac{T_0^{5/2}}{\\ln\\Lambda}\\ \\mathrm{erg\\,s^{-1}\\,K^{-1}\\,cm^{-1}}, $$
        with Coulomb logarithm \\(\\ln\\Lambda = 37\\).
    </p>
    <ul style="list-style: none; padding-left: 0; line-height: 1.85; font-size: 0.92rem;">
        <li style="margin-bottom: 10px;"><strong>E.1 (0.8 pts):</strong> For a damped harmonic wave of real angular frequency \\(\\omega\\) and complex wavenumber \\(k = k_r + i\\alpha\\) (perturbations \\(\\propto \\exp[i(kx - \\omega t)]\\)), determine the spatial amplitude attenuation coefficient \\(\\alpha\\) in the weak-damping regime (\\(\\eta\\omega \\ll \\rho_0 c_s^2\\) and \\(\\kappa\\omega \\ll \\rho_0 c_V c_s^2\\)) in terms of \\(\\omega\\), \\(\\rho_0\\), \\(c_s\\), \\(\\gamma\\), \\(c_V\\), \\(\\eta\\), and \\(\\kappa\\).</li>
        <li style="margin-bottom: 10px;"><strong>E.2 (0.6 pts):</strong> Evaluate the dimensionless thermal conduction parameter \\(\\chi \\equiv \\kappa_{\\mathrm{Sp}} \\omega / (\\rho_0 c_V c_s^2)\\) at \\(r_0 = 25.0\\ \\mathrm{kpc}\\) and explain what your result implies for the role of cluster magnetic fields in preserving the observed X-ray ripples.</li>
        <li><strong>E.3 (1.0 pt):</strong> In the magnetized ICM, tangled magnetic fields suppress cross-field transport so that \\(\\eta_{\\mathrm{eff}} = f_\\eta \\eta_{\\mathrm{Sp}}\\) and \\(\\kappa_{\\mathrm{eff}} \\approx 0\\). X-ray observations indicate that viscous dissipation reduces the total radial acoustic wave luminosity \\(L_{\\mathrm{wave}}(r)\\) by \\(20\\%\\) (i.e., \\(L_{\\mathrm{wave}}(r_2) = 0.80\\,L_{\\mathrm{wave}}(r_1)\\)) between \\(r_1 = 15.0\\ \\mathrm{kpc}\\) and \\(r_2 = 45.0\\ \\mathrm{kpc}\\). Determine the effective viscosity suppression factor \\(f_\\eta\\) and evaluate the ratio of the local volumetric viscous heating rate \\(\\Gamma_{\\mathrm{heat}}(r_0)\\) to the local radiative cooling rate \\(\\mathcal{L}_{\\mathrm{cool}}(r_0)\\) at \\(r_0 = 25.0\\ \\mathrm{kpc}\\).</li>
    </ul>
</div>`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 16px;">Model Solution &amp; Marking Scheme — Total: 10.0 Points (Part A: 1.8 pts · Part B: 1.8 pts · Part C: 2.2 pts · Part D: 1.8 pts · Part E: 2.4 pts).</p>

<img src="assets/img/figures/rotations/potw_2026_w7_sol.svg" alt="Projected 2D X-ray ripple crest shift (lambda/8) and magnetized viscous wave attenuation" class="user-diagram" onclick="window.openImageModal(this)">

<h4>Part A — Plasma Thermodynamics and the Cooling Flow Puzzle (1.8 Points)</h4>

<p><strong>A.1 Mean Molecular Weights &amp; Composition [0.6 pts]:</strong></p>
<ul style="padding-left: 20px; line-height: 1.8;">
    <li>For a fully ionized plasma of H (\\(A=1, Z_i=1\\)), He (\\(A=4, Z_i=2\\)), and \\(^{16}_{8}\\mathrm{O}\\) (\\(A=16, Z_i=8\\)), each nucleus contributes \\(1 + Z_i\\) free particles:
    $$ \\frac{1}{\\mu} = 2X + \\frac{3}{4}Y + \\frac{9}{16}Z = 1.62125 \\implies \\mathbf{\\mu = 0.617} \\quad [0.2\\text{ pts}] $$</li>
    <li>Counting only free electrons (\\(Z_i/A\\) per species):
    $$ \\frac{1}{\\mu_e} = X + \\frac{1}{2}Y + \\frac{1}{2}Z = 0.850 \\implies \\mathbf{\\mu_e = 1.176 \\approx 1.18} \\quad [0.2\\text{ pts}] $$</li>
    <li>Hydrogen-to-electron number ratio:
    $$ \\frac{n_{\\mathrm{H}}}{n_e} = X\\mu_e = \\frac{0.70}{0.850} = \\mathbf{\\frac{14}{17} \\approx 0.824} \\quad [0.2\\text{ pts}] $$</li>
</ul>

<p><strong>A.2 Cooling Time, Cooling Radius &amp; Classical Mass Deposition Rate [1.2 pts]:</strong></p>
<ul style="padding-left: 20px; line-height: 1.8;">
    <li>Total particle density \\(n_{\\mathrm{tot}} = (\\mu_e/\\mu)\\,n_e = 1.9074\\,n_e\\) and \\(k_B T_0 = 4.0 \\times 1.602 \\times 10^{-9} = 6.408 \\times 10^{-9}\\ \\mathrm{erg}\\). The local radiative cooling time is:
    $$ \\begin{aligned} t_{\\mathrm{cool}}(r) &= \\frac{\\frac{3}{2} n_{\\mathrm{tot}} k_B T_0}{n_e n_{\\mathrm{H}} \\Lambda(T_0)} = \\frac{1.5 (1.9074)(6.408 \\times 10^{-9})}{(14/17)(0.030)(2.2 \\times 10^{-23})}\\left(\\frac{r}{r_0}\\right) \\\\[6pt] &= (3.373 \\times 10^{16}\\ \\mathrm{s})\\left(\\frac{r}{r_0}\\right) = \\mathbf{(1.069 \\times 10^9\\ \\mathrm{yr})\\left(\\frac{r}{r_0}\\right)} \\quad [0.4\\text{ pts}] \\end{aligned} $$</li>
    <li>Setting \\(t_{\\mathrm{cool}}(r_{\\mathrm{cool}}) = t_{\\mathrm{age}} = 1.38 \\times 10^{10}\\ \\mathrm{yr}\\):
    $$ r_{\\mathrm{cool}} = r_0 \\left(\\frac{1.38 \\times 10^{10}}{1.069 \\times 10^9}\\right) = \\mathbf{323\\ \\mathrm{kpc}} \\quad [0.2\\text{ pts}] $$</li>
    <li>Total X-ray luminosity radiated inside \\(r_{\\mathrm{cool}}\\) (noting \\(r^2 n_e(r)^2 = n_{e,0}^2 r_0^2 = \\text{const}\\)):
    $$ \\begin{aligned} L_X(\\lt r_{\\mathrm{cool}}) &= \\int_0^{r_{\\mathrm{cool}}} 4\\pi r^2\\,n_e(r) n_{\\mathrm{H}}(r)\\Lambda(T_0)\\,dr \\\\[6pt] &= 4\\pi\\left(\\frac{14}{17}\\right) n_{e,0}^2 r_0^2 r_{\\mathrm{cool}} \\Lambda(T_0) = \\mathbf{1.215 \\times 10^{45}\\ \\mathrm{erg\\,s^{-1}}} \\quad [0.3\\text{ pts}] \\end{aligned} $$</li>
    <li>In a steady-state subsonic isobaric inflow (neglecting gravitational work), each unit mass radiates its specific enthalpy \\(h = \\frac{5}{2}\\frac{k_B T_0}{\\mu m_p}\\) as it cools from \\(T_0\\) to \\(T \\approx 0\\):
    $$ L_X(\\lt r_{\\mathrm{cool}}) = \\frac{5}{2}\\frac{k_B T_0}{\\mu m_p}\\dot{M}_{\\mathrm{cool}} \\implies \\dot{M}_{\\mathrm{cool}} = \\frac{2\\mu m_p L_X(\\lt r_{\\mathrm{cool}})}{5 k_B T_0} $$
    $$ \\dot{M}_{\\mathrm{cool}} = 7.83 \\times 10^{28}\\ \\mathrm{g\\,s^{-1}} \\approx \\mathbf{1.24 \\times 10^3\\,M_\\odot\\ \\mathrm{yr^{-1}}} \\quad [0.3\\text{ pts}] $$</li>
</ul>

<hr style="border:none; border-top:1px solid var(--border-subtle); margin:16px 0;">

<h4>Part B — Acoustic Wave Kinematics and Buoyant Stratification (1.8 Points)</h4>

<p><strong>B.1 Adiabatic Sound Speed, Ripple Wavelength &amp; Frequency [0.8 pts]:</strong></p>
<ul style="padding-left: 20px; line-height: 1.8;">
    <li>For an ideal monatomic gas (\\(\\gamma = 5/3\\)):
    $$ c_s = \\sqrt{\\frac{\\gamma k_B T_0}{\\mu m_p}} = 1.017 \\times 10^8\\ \\mathrm{cm\\,s^{-1}} \\approx \\mathbf{1017\\ \\mathrm{km\\,s^{-1}}} \\quad [0.3\\text{ pts}] $$</li>
    <li>At low redshift \\(z = 0.0183\\), the Hubble distance is \\(D \\simeq \\frac{cz}{H_0} = 78.4\\ \\mathrm{Mpc}\\) (or angular-diameter distance \\(D_A \\simeq \\frac{cz}{H_0(1+z)} = 77.0\\ \\mathrm{Mpc}\\)). With \\(\\Delta\\theta = 30.0'' = 1.4544 \\times 10^{-4}\\ \\mathrm{rad}\\):
    $$ \\lambda = D\\,\\Delta\\theta = \\mathbf{11.4\\ \\mathrm{kpc}} \\quad (3.52 \\times 10^{22}\\ \\mathrm{cm};\\ \\text{or } 11.2\\ \\mathrm{kpc}\\text{ using } D_A) \\quad [0.3\\text{ pts}] $$</li>
    <li>Angular oscillation frequency (and period \\(T_{\\mathrm{wave}} = 2\\pi/\\omega = \\lambda/c_s \\approx 11.0\\ \\mathrm{Myr}\\)):
    $$ \\omega = \\frac{2\\pi c_s}{\\lambda} = \\mathbf{1.82 \\times 10^{-14}\\ \\mathrm{rad\\,s^{-1}}} \\quad (1.85 \\times 10^{-14}\\ \\mathrm{rad\\,s^{-1}}\\text{ using } D_A) \\quad [0.2\\text{ pts}] $$</li>
</ul>

<p><strong>B.2 Brunt–Väisälä Frequency &amp; Buoyancy Comparison [1.0 pt]:</strong></p>
<ul style="padding-left: 20px; line-height: 1.8;">
    <li>Since \\(T_0\\) is uniform and \\(P_0(r) = \\rho_0(r) c_s^2 / \\gamma \\propto r^{-1}\\), hydrostatic equilibrium \\(\\frac{dP_0}{dr} = -\\rho_0 g(r)\\) gives:
    $$ g(r) = -\\frac{1}{\\rho_0}\\frac{dP_0}{dr} = -\\frac{c_s^2}{\\gamma}\\frac{d\\ln P_0}{dr} = \\frac{c_s^2}{\\gamma r} \\quad [0.3\\text{ pts}] $$</li>
    <li>For a radially displaced fluid parcel expanding adiabatically in equilibrium with ambient pressure, the restoring buoyancy acceleration gives:
    $$ \\begin{aligned} N^2(r) &= g(r)\\left(\\frac{1}{\\gamma}\\frac{d\\ln P_0}{dr} - \\frac{d\\ln \\rho_0}{dr}\\right) = \\frac{c_s^2}{\\gamma r}\\left(-\\frac{1}{\\gamma r} + \\frac{1}{r}\\right) = \\frac{\\gamma - 1}{\\gamma^2}\\frac{c_s^2}{r^2} \\\\[6pt] &\\implies \\mathbf{N(r) = \\frac{\\sqrt{\\gamma - 1}}{\\gamma}\\frac{c_s}{r}} \\quad [0.4\\text{ pts}] \\end{aligned} $$</li>
    <li>At \\(r_0 = 25.0\\ \\mathrm{kpc} = 7.715 \\times 10^{22}\\ \\mathrm{cm}\\) with \\(\\gamma = 5/3\\) (\\(\\frac{\\sqrt{\\gamma - 1}}{\\gamma} = \\frac{\\sqrt{6}}{5} \\approx 0.490\\)):
    $$ N(r_0) = \\frac{\\sqrt{6}}{5}\\frac{1.017 \\times 10^8}{7.715 \\times 10^{22}} = \\mathbf{6.46 \\times 10^{-16}\\ \\mathrm{rad\\,s^{-1}}} \\quad [0.2\\text{ pts}] $$</li>
    <li>Because \\(N(r_0)/\\omega \\approx 0.036 \\ll 1\\) (\\(N^2/\\omega^2 \\approx 1.3 \\times 10^{-3}\\)), buoyancy has a <strong>negligible effect</strong> on the dispersion relation; the ripples propagate as essentially pure acoustic (\\(p\\)-mode) waves. <em>[0.1 pts]</em></li>
</ul>

<hr style="border:none; border-top:1px solid var(--border-subtle); margin:16px 0;">

<h4>Part C — Line-of-Sight X-Ray Surface Brightness Projection (2.2 Points)</h4>

<p><strong>C.1 Adiabatic Bremsstrahlung Emissivity Perturbation [0.4 pts]:</strong></p>
<p>At fixed chemical composition \\(n_i \\propto n_e\\), and for an adiabatic perturbation of a monatomic ideal gas \\(T \\propto n_e^{\\gamma - 1} = n_e^{2/3}\\), so \\(T^{1/2} \\propto n_e^{1/3}\\). Therefore \\(\\varepsilon_{\\mathrm{ff}} \\propto n_e n_i T^{1/2} \\propto n_e^{2 + 1/3} = n_e^{7/3}\\), yielding:</p>
<p>$$ \\frac{\\delta \\varepsilon_{\\mathrm{ff}}}{\\varepsilon_{\\mathrm{ff}}} = \\mathbf{\\frac{7}{3}\\frac{\\delta n_e}{n_e}} \\quad [0.4\\text{ pts}] $$</p>

<p><strong>C.2 Stationary-Phase Line-of-Sight Projection [1.2 pts]:</strong></p>
<ul style="padding-left: 20px; line-height: 1.8;">
    <li>The unperturbed emissivity scales as \\(\\varepsilon_{\\mathrm{ff},0}(r) \\propto n_{e,0}(r)^2 \\propto r^{-2}\\), so the background surface brightness is:
    $$ S_{X,0}(b) \\propto \\int_{-\\infty}^{\\infty} \\frac{d\\ell}{b^2 + \\ell^2} = \\frac{\\pi}{b} \\quad [0.2\\text{ pts}] $$</li>
    <li>The perturbed surface brightness is:
    $$ \\delta S_X(b) \\propto \\frac{7}{3}A \\int_{-\\infty}^{\\infty} \\frac{\\cos\\!\\left(k\\sqrt{b^2 + \\ell^2}\\right)}{b^2 + \\ell^2}\\,d\\ell \\quad [0.2\\text{ pts}] $$</li>
    <li>In the short-wavelength regime (\\(\\lambda \\ll b \\iff kb \\gg 1\\)), rapid oscillations cancel except near the stationary point \\(\\ell = 0\\), where \\(\\sqrt{b^2 + \\ell^2} \\simeq b + \\frac{\\ell^2}{2b}\\) and \\((b^2 + \\ell^2)^{-1} \\simeq b^{-2}\\). Substituting \\(u = \\sqrt{\\frac{k}{2b}}\\,\\ell\\) (\\(d\\ell = \\sqrt{\\frac{2b}{k}}\\,du\\)) and applying the Fresnel identity:
    $$ \\begin{aligned} \\int_{-\\infty}^{\\infty} \\frac{\\cos\\!\\left(kb + \\frac{k\\ell^2}{2b}\\right)}{b^2}\\,d\\ell &= \\frac{1}{b^2}\\sqrt{\\frac{2b}{k}}\\sqrt{\\frac{\\pi}{2}}\\Big[\\cos(kb) - \\sin(kb)\\Big] \\\\[6pt] &= \\frac{\\sqrt{2\\pi b / k}}{b^2}\\cos\\!\\left(kb + \\frac{\\pi}{4}\\right) = \\frac{\\sqrt{b\\lambda}}{b^2}\\cos\\!\\left(kb + \\frac{\\pi}{4}\\right) \\quad [0.6\\text{ pts}] \\end{aligned} $$</li>
    <li>Dividing by \\(S_{X,0}(b) \\propto \\pi/b\\):
    $$ \\frac{\\delta S_X(b)}{S_{X,0}(b)} = \\mathbf{\\frac{7}{3\\pi}\\,A\\sqrt{\\frac{\\lambda}{b}}\\,\\cos\\!\\left(kb + \\frac{\\pi}{4}\\right)} \\quad [0.2\\text{ pts}] $$</li>
</ul>

<p><strong>C.3 Intrinsic Density Amplitude &amp; Projected Crest Offset [0.6 pts]:</strong></p>
<ul style="padding-left: 20px; line-height: 1.8;">
    <li>Setting \\(\\frac{7}{3\\pi} A \\sqrt{\\lambda / r_0} = 0.040\\) at \\(b = r_0 = 25.0\\ \\mathrm{kpc}\\):
    $$ A = \\frac{3\\pi}{7}(0.040)\\sqrt{\\frac{25.0}{11.40}} = \\mathbf{0.0798 \\approx 8.0\\%} \\quad (0.0805\\text{ using } D_A) \\quad [0.3\\text{ pts}] $$</li>
    <li>A 3D density crest satisfies \\(kr_{\\mathrm{crest}} = 2n\\pi\\), whereas the projected 2D crest satisfies \\(kb_{\\mathrm{crest}} + \\frac{\\pi}{4} = 2n\\pi \\implies b_{\\mathrm{crest}} = r_{\\mathrm{crest}} - \\frac{\\pi}{4k} = r_{\\mathrm{crest}} - \\frac{\\lambda}{8}\\). Thus each projected crest is shifted <strong>inward</strong> by:
    $$ \\Delta r_{\\mathrm{proj}} = \\frac{\\lambda}{8} \\approx \\mathbf{1.42\\ \\mathrm{kpc}} \\quad (1.40\\ \\mathrm{kpc}\\text{ using } D_A) \\quad [0.3\\text{ pts}] $$</li>
</ul>

<hr style="border:none; border-top:1px solid var(--border-subtle); margin:16px 0;">

<h4>Part D — Buoyant AGN Bubbles and Acoustic Energetics (1.8 Points)</h4>

<p><strong>D.1 Terminal Buoyant Rise Speed [0.6 pts]:</strong></p>
<p>Balancing Archimedes' buoyant force \\(F_{\\mathrm{buoy}} = \\frac{4}{3}\\pi R_b^3 \\rho_0 g\\) against ram drag \\(F_{\\mathrm{drag}} = \\frac{1}{2} C_D \\rho_0 v_{\\mathrm{rise}}^2 (\\pi R_b^2)\\) and substituting \\(g(r_{\\mathrm{in}}) = c_s^2 / (\\gamma r_{\\mathrm{in}}) = 2.01 \\times 10^{-7}\\ \\mathrm{cm\\,s^{-2}}\\):</p>
<p>$$ \\begin{aligned} v_{\\mathrm{rise}} &= \\sqrt{\\frac{8 R_{b,\\mathrm{in}}\\,g(r_{\\mathrm{in}})}{3 C_D}} = c_s\\sqrt{\\frac{8 R_{b,\\mathrm{in}}}{3\\gamma C_D r_{\\mathrm{in}}}} \\\\[6pt] &= c_s\\sqrt{\\frac{8(4.0)}{3(5/3)(0.75)(10.0)}} = \\mathbf{0.924\\,c_s} \\approx \\mathbf{940\\ \\mathrm{km\\,s^{-1}}} \\quad [0.6\\text{ pts}] \\end{aligned} $$</p>
<p>The cavities rise subsonically (just below \\(c_s\\)), consistent with driving weak acoustic waves rather than strong shocks.</p>

<p><strong>D.2 Adiabatic Expansion Radius &amp; Total Mechanical Work [0.6 pts]:</strong></p>
<ul style="padding-left: 20px; line-height: 1.8;">
    <li>In pressure equilibrium with \\(P_0(r) \\propto r^{-1}\\), adiabatic expansion of \\(\\gamma_{\\mathrm{rel}} = 4/3\\) plasma satisfies \\(P_0 V^{4/3} = \\text{const} \\implies V \\propto r^{3/4} \\implies R_b(r) = R_{b,\\mathrm{in}}(r/r_{\\mathrm{in}})^{1/4}\\):
    $$ R_b(r_0) = 4.0\\left(\\frac{25.0}{10.0}\\right)^{1/4} = \\mathbf{5.03\\ \\mathrm{kpc}} \\quad [0.2\\text{ pts}] $$</li>
    <li>At \\(r_{\\mathrm{in}} = 10.0\\ \\mathrm{kpc}\\), \\(n_{e,0}(r_{\\mathrm{in}}) = 0.075\\ \\mathrm{cm^{-3}}\\), \\(P_{\\mathrm{in}} = 1.9074(0.075)(6.408 \\times 10^{-9}) = 9.17 \\times 10^{-10}\\ \\mathrm{dyn\\,cm^{-2}}\\), and \\(V_{\\mathrm{in}} = \\frac{4}{3}\\pi R_{b,\\mathrm{in}}^3 = 7.88 \\times 10^{66}\\ \\mathrm{cm^3}\\), giving \\(P_{\\mathrm{in}} V_{\\mathrm{in}} = 7.22 \\times 10^{57}\\ \\mathrm{erg}\\). Integrating \\(P\\,dV\\) for <strong>both</strong> cavities:
    $$ \\begin{aligned} W_{\\mathrm{exp,tot}} &= 2\\int_{V_{\\mathrm{in}}}^{V(r_0)} P\\,dV = 2\\,\\frac{P_{\\mathrm{in}} V_{\\mathrm{in}}}{\\gamma_{\\mathrm{rel}} - 1}\\left[1 - \\left(\\frac{r_{\\mathrm{in}}}{r_0}\\right)^{1/4}\\right] \\\\[6pt] &= 6\\,P_{\\mathrm{in}} V_{\\mathrm{in}}\\left[1 - (0.40)^{1/4}\\right] = \\mathbf{8.87 \\times 10^{57}\\ \\mathrm{erg}} \\quad [0.4\\text{ pts}] \\end{aligned} $$</li>
</ul>

<p><strong>D.3 Acoustic Wave Luminosity &amp; Cavity Enthalpy Efficiency [0.6 pts]:</strong></p>
<ul style="padding-left: 20px; line-height: 1.8;">
    <li>With \\(\\rho_0(r_0) = \\mu_e m_p n_{e,0} = 5.905 \\times 10^{-26}\\ \\mathrm{g\\,cm^{-3}}\\) and acoustic velocity amplitude \\(u_1 = c_s A\\), the time-averaged acoustic luminosity across \\(r_0 = 25.0\\ \\mathrm{kpc}\\) is:
    $$ L_{\\mathrm{wave}}(r_0) = 4\\pi r_0^2 \\left(\\frac{1}{2}\\rho_0(r_0) c_s^3 A^2\\right) = \\mathbf{1.48 \\times 10^{43}\\ \\mathrm{erg\\,s^{-1}}} \\quad [0.3\\text{ pts}] $$
    <em>(Or \\(1.51 \\times 10^{43}\\ \\mathrm{erg\\,s^{-1}}\\) using \\(D_A\\).)</em></li>
    <li>For ultrarelativistic plasma (\\(\\gamma_{\\mathrm{rel}} = 4/3\\)), the enthalpy per cavity is \\(H = U + PV = 4PV\\), so \\(H_{\\mathrm{in,tot}} = 8\\,P_{\\mathrm{in}} V_{\\mathrm{in}} = 5.78 \\times 10^{58}\\ \\mathrm{erg}\\). Dividing by \\(T_{\\mathrm{wave}} = 2\\pi/\\omega = 3.46 \\times 10^{14}\\ \\mathrm{s}\\):
    $$ P_{\\mathrm{cav}} = \\frac{H_{\\mathrm{in,tot}}}{T_{\\mathrm{wave}}} = 1.67 \\times 10^{44}\\ \\mathrm{erg\\,s^{-1}} \\implies \\frac{L_{\\mathrm{wave}}(r_0)}{P_{\\mathrm{cav}}} = \\mathbf{0.0885 \\approx 8.9\\%} \\quad [0.3\\text{ pts}] $$
    <em>(Note: \\(\\lambda\\) cancels identically in \\(L_{\\mathrm{wave}}/P_{\\mathrm{cav}}\\), so the \\(8.85\\%\\) fraction is independent of the distance convention.)</em></li>
</ul>

<hr style="border:none; border-top:1px solid var(--border-subtle); margin:16px 0;">

<h4>Part E — Viscous and Conductive Wave Dissipation (2.4 Points)</h4>

<p><strong>E.1 Weak-Damping Spatial Attenuation Coefficient \\(\\alpha\\) [0.8 pts]:</strong></p>
<p>Substituting harmonic perturbations \\(\\propto \\exp[i(kx - \\omega t)]\\) into the linearized continuity, Navier–Stokes, and entropy equations:</p>
<ul style="padding-left: 20px; line-height: 1.8;">
    <li>Continuity and momentum give \\(u_1 = (\\omega/k)(\\rho_1/\\rho_0)\\) and:
    $$ \\frac{P_1}{\\rho_1} = \\frac{\\omega^2}{k^2} + i\\,\\frac{4\\eta\\omega}{3\\rho_0} \\quad [0.2\\text{ pts}] $$</li>
    <li>From the entropy equation using \\(P_0/\\rho_0 = (\\gamma - 1)c_V T_0\\) and the ideal-gas relation \\(P_1/P_0 = \\rho_1/\\rho_0 + T_1/T_0\\):
    $$ \\frac{T_1}{T_0} = \\frac{\\gamma - 1}{1 + i\\,\\frac{\\kappa k^2}{\\rho_0 c_V \\omega}}\\frac{\\rho_1}{\\rho_0} $$
    $$ \\frac{P_1}{\\rho_1} = \\frac{c_s^2}{\\gamma}\\left[1 + \\frac{\\gamma - 1}{1 + i\\,\\frac{\\kappa k^2}{\\rho_0 c_V \\omega}}\\right] \\simeq c_s^2\\left[1 - i\\,\\frac{\\gamma - 1}{\\gamma}\\frac{\\kappa k^2}{\\rho_0 c_V \\omega}\\right] \\quad [0.3\\text{ pts}] $$</li>
    <li>Equating the two expressions for \\(P_1/\\rho_1\\) and setting \\(k \\simeq \\omega/c_s\\) inside the first-order dissipative terms gives \\(k = \\frac{\\omega}{c_s} + i\\alpha\\), where:
    $$ \\mathbf{\\alpha = \\frac{\\omega^2}{2\\rho_0 c_s^3}\\left[\\frac{4}{3}\\eta + \\frac{\\gamma - 1}{\\gamma c_V}\\kappa\\right]} \\quad [0.3\\text{ pts}] $$</li>
</ul>

<p><strong>E.2 Spitzer Thermal Conduction Parameter &amp; Magnetic Field Role [0.6 pts]:</strong></p>
<ul style="padding-left: 20px; line-height: 1.8;">
    <li>With \\(T_0 = k_B T_0 / k_B = 4.640 \\times 10^7\\ \\mathrm{K}\\), \\(c_V = \\frac{k_B}{(\\gamma - 1)\\mu m_p} = 2.007 \\times 10^8\\ \\mathrm{erg\\,g^{-1}\\,K^{-1}}\\), and \\(\\kappa_{\\mathrm{Sp}} = 1.84 \\times 10^{-5}\\,T_0^{5/2}/37 = 7.29 \\times 10^{12}\\ \\mathrm{erg\\,s^{-1}\\,K^{-1}\\,cm^{-1}}\\):
    $$ \\chi = \\frac{\\kappa_{\\mathrm{Sp}}\\omega}{\\rho_0(r_0) c_V c_s^2} = \\mathbf{1.08} \\quad (1.10\\text{ using } D_A) \\quad [0.4\\text{ pts}] $$</li>
    <li>Since \\(\\chi \\sim 1\\) violates the weak-damping limit \\(\\chi \\ll 1\\), unsuppressed Spitzer electron conduction would damp acoustic waves within roughly one wavelength (\\(\\alpha \\sim k\\)). Therefore, <strong>tangled cluster magnetic fields must strongly suppress cross-field thermal conduction</strong> (\\(\\kappa_{\\mathrm{eff}} \\ll \\kappa_{\\mathrm{Sp}}\\)) for the concentric X-ray ripples to survive across tens of kiloparsecs. <em>[0.2 pts]</em></li>
</ul>

<p><strong>E.3 Viscous Suppression Factor \\(f_\\eta\\) &amp; Local Heating-to-Cooling Ratio [1.0 pt]:</strong></p>
<ul style="padding-left: 20px; line-height: 1.8;">
    <li>Evaluating Spitzer shear viscosity at \\(k_B T_0 = 6.408 \\times 10^{-9}\\ \\mathrm{erg}\\) and \\(\\ln\\Lambda = 37\\):
    $$ \\eta_{\\mathrm{Sp}} = 0.406\\,\\frac{m_p^{1/2}(k_B T_0)^{5/2}}{e^4\\ln\\Lambda} = \\mathbf{877\\ \\mathrm{g\\,cm^{-1}\\,s^{-1}}} $$
    $$ \\alpha_{\\mathrm{visc,Sp}}(r_0) = \\frac{2\\omega^2\\eta_{\\mathrm{Sp}}}{3\\rho_0(r_0) c_s^3} = 3.10 \\times 10^{-24}\\ \\mathrm{cm^{-1}} \\quad [0.2\\text{ pts}] $$</li>
    <li>Because \\(\\rho_0(r) = \\rho_0(r_0)(r_0/r)\\) at uniform \\(T_0\\), \\(\\alpha_{\\mathrm{eff}}(r) = f_\\eta\\alpha_{\\mathrm{visc,Sp}}(r_0)(r/r_0)\\). Since wave energy scales as amplitude squared, \\(\\frac{dL_{\\mathrm{wave}}}{dr} = -2\\alpha_{\\mathrm{eff}}(r)L_{\\mathrm{wave}}(r)\\). Integrating from \\(r_1 = 15.0\\ \\mathrm{kpc}\\) to \\(r_2 = 45.0\\ \\mathrm{kpc}\\) (noting \\(\\frac{r_2^2 - r_1^2}{r_0} = 72.0\\ \\mathrm{kpc} = 2.222 \\times 10^{23}\\ \\mathrm{cm}\\)):
    $$ \\begin{aligned} \\ln\\!\\left(\\frac{L_{\\mathrm{wave}}(r_2)}{L_{\\mathrm{wave}}(r_1)}\\right) &= -2f_\\eta\\alpha_{\\mathrm{visc,Sp}}(r_0)\\int_{r_1}^{r_2}\\frac{r}{r_0}\\,dr \\\\[6pt] &= -f_\\eta\\alpha_{\\mathrm{visc,Sp}}(r_0)\\frac{r_2^2 - r_1^2}{r_0} = \\ln(0.80) \\end{aligned} $$
    $$ f_\\eta = \\frac{\\ln(1.25)}{\\alpha_{\\mathrm{visc,Sp}}(r_0)\\,(r_2^2 - r_1^2)/r_0} = \\mathbf{0.324 \\approx 0.32} \\quad (0.312\\text{ using } D_A) \\quad [0.4\\text{ pts}] $$</li>
    <li>The local volumetric viscous heating rate at \\(r_0 = 25.0\\ \\mathrm{kpc}\\) is \\(\\Gamma_{\\mathrm{heat}}(r_0) = -\\frac{1}{4\\pi r_0^2}\\left.\\frac{dL_{\\mathrm{wave}}}{dr}\\right|_{r_0} = \\frac{2f_\\eta\\alpha_{\\mathrm{visc,Sp}}(r_0)L_{\\mathrm{wave}}(r_0)}{4\\pi r_0^2} = 3.97 \\times 10^{-28}\\ \\mathrm{erg\\,cm^{-3}\\,s^{-1}}\\), compared with the local radiative cooling rate \\(\\mathcal{L}_{\\mathrm{cool}}(r_0) = n_{e,0} n_{\\mathrm{H},0} \\Lambda(T_0) = 1.63 \\times 10^{-26}\\ \\mathrm{erg\\,cm^{-3}\\,s^{-1}}\\):
    $$ \\frac{\\Gamma_{\\mathrm{heat}}(r_0)}{\\mathcal{L}_{\\mathrm{cool}}(r_0)} = \\mathbf{0.0244 \\approx 2.4\\%} \\quad (2.5\\%\\text{ using } D_A) \\quad [0.4\\text{ pts}] $$</li>
</ul>`
    },

    // Week 08 — 2026-W50 (07.12.2026 – 13.12.2026)
    "2026-W50": {
        type: "potw",
        isoWeek: "2026-W50",
        startDate: "2026-12-07",
        endDate: "2026-12-13",
        monthKey: "2026-12",
        uniqueId: "potw_2026_w8",
        weekNumber: 8,
        scheduledDate: "07.12.2026 – 13.12.2026",
        points: 10.0,
        title: "Roche-Lobe Overflow, Orbital Period Reversal, and Mass-Transfer Stability in Semi-Detached Binaries",
        author: "Matei",
        module: "T7 · Stellar Evolution & Binary Mass Transfer",
        difficultyClass: "hard",
        difficultyText: "7.2 / 10.0",
        description: `<p>In a close circular binary system of separation \\(a\\) and orbital period \\(P\\), a donor star of mass \\(M_1\\) expands past its Roche lobe and transfers mass to an accretor star of mass \\(M_2\\). Let \\(M = M_1 + M_2\\) be the total mass and \\(q = M_1 / M_2\\) the donor-to-accretor mass ratio. Neglect stellar spin angular momentum so that the total angular momentum equals the circular orbital angular momentum:</p>
<p>$$ J = M_1 M_2 \\sqrt{\\frac{G a}{M}}. $$</p>

<img src="assets/img/figures/rotations/potw_2026_w8_desc.svg" alt="Exact Roche-lobe critical equipotential contour and L1 mass transfer stream for q = M1/M2 = 2" class="user-diagram" onclick="window.openImageModal(this)">

<div class="task-box" style="margin-top: 16px; border-left-color: var(--accent-blue);">
    <div class="task-box-header">
        <span>Part I — Conservative Mass Transfer &amp; Period Reversal</span>
        <span class="task-pts">3.0 Points</span>
    </div>
    <ol type="a" style="padding-left: 20px; line-height: 1.85; font-size: 0.92rem;">
        <li>Assume conservative mass transfer (\\(dM = 0\\), \\(dJ = 0\\), so \\(dM_2 = -dM_1\\) with \\(dM_1 < 0\\)). Show that
        $$ \\frac{d\\ln a}{d\\ln M_1} = -2(1 - q), \\qquad \\frac{d\\ln P}{d\\ln M_1} = -3(1 - q), $$
        and prove that \\(a \\propto (M_1 M_2)^{-2}\\) and \\(P \\propto (M_1 M_2)^{-3}\\). Explain why the orbit shrinks while \\(M_1 > M_2\\) and widens once \\(M_1 < M_2\\). <em>(1.5 points)</em></li>
        <li>A binary begins conservative Roche-lobe overflow with \\(M_{1,0} = 3.00\\,M_\\odot\\), \\(M_{2,0} = 1.50\\,M_\\odot\\), and initial orbital period \\(P_0 = 2.40\\ \\text{days}\\). Calculate its initial orbital separation \\(a_0\\) (in \\(R_\\odot\\)), the minimum orbital separation \\(a_{\\min}\\) (in \\(R_\\odot\\)), and the minimum orbital period \\(P_{\\min}\\) (in days) reached during mass reversal. <em>(1.5 points)</em></li>
    </ol>
</div>

<div class="task-box" style="border-left-color: var(--accent-rose);">
    <div class="task-box-header">
        <span>Part II — Adiabatic Roche-Lobe Stability Criterion</span>
        <span class="task-pts">3.0 Points</span>
    </div>
    <p style="font-size: 0.92rem; color: var(--text-main); margin-bottom: 10px;">
        Adopt Paczyński's analytic approximation for the donor's volume-equivalent Roche-lobe radius:
        $$ \\frac{R_L}{a} = 0.46224 \\left(\\frac{M_1}{M}\\right)^{1/3}. $$
        Define the donor's adiabatic radius–mass exponent \\(\\zeta_{\\mathrm{ad}} \\equiv (d\\ln R_1 / d\\ln M_1)_{\\mathrm{ad}}\\) and Roche-lobe response exponent \\(\\zeta_L \\equiv d\\ln R_L / d\\ln M_1\\).
    </p>
    <ol type="a" style="padding-left: 20px; line-height: 1.85; font-size: 0.92rem;">
        <li>For conservative mass transfer, derive \\(\\zeta_L(q)\\) explicitly and show that mass transfer is dynamically stable (\\(R_1\\) does not grow faster than \\(R_L\\) as \\(M_1\\) decreases) if and only if \\(\\zeta_{\\mathrm{ad}} \\ge \\zeta_L\\). <em>(1.5 points)</em></li>
        <li>Evaluate the critical mass ratio \\(q_{\\mathrm{crit}}\\) above which dynamical-timescale runaway mass transfer (leading to a common envelope) occurs for (i) a fully convective donor modeled as an \\(n = 3/2\\) polytrope (\\(\\zeta_{\\mathrm{ad}} = -1/3\\)), and (ii) a donor with a deep radiative envelope having \\(\\zeta_{\\mathrm{ad}} = +3\\). <em>(1.5 points)</em></li>
    </ol>
</div>

<div class="task-box" style="border-left-color: var(--accent-gold);">
    <div class="task-box-header">
        <span>Part III — Non-Conservative Transfer &amp; Timing Diagnostics of an Algol Binary</span>
        <span class="task-pts">4.0 Points</span>
    </div>
    <p style="font-size: 0.92rem; color: var(--text-main); margin-bottom: 10px;">
        Suppose only a fraction \\(\\beta_m \\in [0, 1]\\) of the mass lost by the donor is accreted by star 2 (\\(dM_2 = -\\beta_m\\,dM_1\\), so \\(dM = (1 - \\beta_m)\\,dM_1 < 0\\)), while the escaping mass carries away specific angular momentum equal to \\(\\gamma_J\\) times the mean specific orbital angular momentum of the binary:
        $$ \\frac{dJ}{J} = \\gamma_J\\,\\frac{dM}{M}. $$
    </p>
    <ol type="a" style="padding-left: 20px; line-height: 1.85; font-size: 0.92rem;">
        <li>Derive general expressions for \\(\\dfrac{d\\ln a}{d\\ln M_1}\\) and \\(\\dfrac{d\\ln P}{d\\ln M_1}\\) in terms of \\(q\\), \\(\\beta_m\\), and \\(\\gamma_J\\). Verify that both reduce to Part I(a) when \\(\\beta_m = 1\\). <em>(2.0 points)</em></li>
        <li>Show that if the lost mass is re-emitted isotropically as a fast wind from the immediate vicinity of the accretor (star 2), then \\(\\gamma_J = q\\). Eclipse timing of a post-reversal Algol-type binary (\\(M_1 = 0.80\\,M_\\odot\\), \\(M_2 = 2.40\\,M_\\odot\\)) reveals a secular period lengthening of \\(\\dot{P} / P = +3.50 \\times 10^{-7}\\ \\mathrm{yr^{-1}}\\). Compute the donor mass-loss rate \\(|\\dot{M}_1|\\) (in \\(M_\\odot\\,\\mathrm{yr^{-1}}\\)) under (i) conservative transfer (\\(\\beta_m = 1\\)) and (ii) isotropic re-emission with \\(\\beta_m = 0.50\\). <em>(2.0 points)</em></li>
    </ol>
</div>
<p><strong>Constants:</strong> \\(1\\ \\mathrm{AU} = 1.49598 \\times 10^{11}\\ \\mathrm{m}\\), \\(R_\\odot = 6.957 \\times 10^8\\ \\mathrm{m}\\), \\(1\\ \\mathrm{yr} = 365.25\\ \\text{days}\\).</p>`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 16px;">Concept: Binary angular-momentum evolution under conservative and non-conservative mass transfer, Roche-lobe stability limits for convective vs. radiative donors, and eclipse-timing inference of Algol mass-transfer rates.</p>

<img src="assets/img/figures/rotations/potw_2026_w8_sol.svg" alt="Conservative binary separation/period reversal and adiabatic mass-transfer stability diagram" class="user-diagram" onclick="window.openImageModal(this)">

<h4>Part I — Conservative Mass Transfer &amp; Period Reversal (3.0 Points)</h4>

<p><strong>I(a) Logarithmic Derivatives &amp; Scaling Laws [1.5 pts]:</strong></p>
<p>Take the logarithmic differential of $J = M_1 M_2 \\sqrt{Ga / M}$:</p>
<p>$$ \\frac{dJ}{J} = \\frac{dM_1}{M_1} + \\frac{dM_2}{M_2} + \\frac{1}{2}\\frac{da}{a} - \\frac{1}{2}\\frac{dM}{M} $$</p>
<p>For conservative transfer ($dM = 0$, $dJ = 0$, $dM_2 = -dM_1$):</p>
<p>$$ 0 = \\frac{dM_1}{M_1} - \\frac{dM_1}{M_2} + \\frac{1}{2}\\frac{da}{a} \\implies \\frac{d\\ln a}{d\\ln M_1} = -2\\left(1 - \\frac{M_1}{M_2}\\right) = \\mathbf{-2(1 - q)} \\quad [0.5\\text{ pts}] $$</p>
<p>By Kepler's third law, $P^2 = 4\\pi^2 a^3 / (GM)$, so at constant $M$, $d\\ln P = \\frac{3}{2}d\\ln a$:</p>
<p>$$ \\frac{d\\ln P}{d\\ln M_1} = \\mathbf{-3(1 - q)} \\quad [0.5\\text{ pts}] $$</p>
<p>Directly from $J = M_1 M_2\\sqrt{Ga/M} = \\mathrm{const}$ with $M = \\mathrm{const}$, we have $a = J^2 M / (G M_1^2 M_2^2) \\propto (M_1 M_2)^{-2}$ and hence $P \\propto a^{3/2} \\propto (M_1 M_2)^{-3}$. Because the donor loses mass ($dM_1 < 0$), $M_1 M_2$ increases toward its maximum at $M_1 = M_2$ while $q > 1$ (forcing $a$ and $P$ to <strong>shrink</strong>), and decreases once $q < 1$ (forcing $a$ and $P$ to <strong>widen</strong>). <em>[0.5 pts]</em></p>

<p><strong>I(b) Initial Separation and Minimum Separation/Period at Mass Reversal [1.5 pts]:</strong></p>
<p>With $M = M_{1,0} + M_{2,0} = 4.50\\,M_\\odot$ and $P_0 = 2.40 / 365.25 = 6.5708 \\times 10^{-3}\\ \\mathrm{yr}$, Kepler's third law gives:</p>
<p>$$ a_0 = \\left(M\\,P_0^2\\right)^{1/3}\\ \\mathrm{AU} = \\left[4.50(6.5708 \\times 10^{-3})^2\\right]^{1/3}\\ \\mathrm{AU} = 0.05792\\ \\mathrm{AU} = \\mathbf{12.45\\,R_\\odot} \\quad [0.5\\text{ pts}] $$</p>
<p>The minimum separation and period occur at equal masses $M_1 = M_2 = M/2 = 2.25\\,M_\\odot$, where the mass-product ratio is $\\frac{M_{1,0} M_{2,0}}{(M/2)^2} = \\frac{3.00 \\times 1.50}{2.25^2} = \\frac{4.50}{5.0625} = \\frac{8}{9}$:</p>
<p>$$ a_{\\min} = a_0\\left(\\frac{8}{9}\\right)^2 = 12.454\\left(\\frac{64}{81}\\right) = \\mathbf{9.84\\,R_\\odot} \\quad [0.5\\text{ pts}] $$</p>
<p>$$ P_{\\min} = P_0\\left(\\frac{8}{9}\\right)^3 = 2.40\\left(\\frac{512}{729}\\right) = \\mathbf{1.686\\ \\text{days}} \\quad (1.69\\ \\text{days}) \\quad [0.5\\text{ pts}] $$</p>

<hr style="border:none; border-top:1px solid var(--border-subtle); margin:16px 0;">

<h4>Part II — Adiabatic Roche-Lobe Stability Criterion (3.0 Points)</h4>

<p><strong>II(a) Conservative Roche-Lobe Response Exponent $\\zeta_L$ &amp; Stability Condition [1.5 pts]:</strong></p>
<p>Differentiating $\\ln R_L = \\ln a + \\frac{1}{3}\\ln M_1 - \\frac{1}{3}\\ln M + \\mathrm{const}$ at constant $M$:</p>
<p>$$ \\zeta_L = \\frac{d\\ln R_L}{d\\ln M_1} = \\frac{d\\ln a}{d\\ln M_1} + \\frac{1}{3} = -2(1 - q) + \\frac{1}{3} = \\mathbf{2q - \\frac{5}{3}} \\quad [1\\text{ pt}] $$</p>
<p>Because $d\\ln M_1 < 0$ during mass loss, $d\\ln(R_1/R_L) = (\\zeta_{\\mathrm{ad}} - \\zeta_L)\\,d\\ln M_1$. Stability requires the donor's overflow $R_1 / R_L$ to decrease or remain non-growing ($d\\ln(R_1/R_L) \\le 0$), which reverses the inequality upon dividing by $d\\ln M_1 < 0$:</p>
<p>$$ \\mathbf{\\zeta_{\\mathrm{ad}} \\ge \\zeta_L = 2q - \\frac{5}{3} \\iff q \\le q_{\\mathrm{crit}} = \\frac{\\zeta_{\\mathrm{ad}} + 5/3}{2}} \\quad [0.5\\text{ pts}] $$</p>

<p><strong>II(b) Critical Mass Ratios for Convective vs. Radiative Donors [1.5 pts]:</strong></p>
<ul style="padding-left: 20px; line-height: 1.8;">
    <li><strong>(i) Fully convective $n = 3/2$ polytrope ($\\zeta_{\\mathrm{ad}} = -1/3$):</strong>
    $$ q_{\\mathrm{crit,conv}} = \\frac{-1/3 + 5/3}{2} = \\mathbf{\\frac{2}{3} \\approx 0.667} \\quad [0.75\\text{ pts}] $$
    Because a convective donor <em>expands</em> adiabatically upon losing mass ($R_1 \\propto M_1^{-1/3}$), it undergoes dynamical runaway even when it is less massive than its companion ($q > 2/3$).</li>
    <li><strong>(ii) Deep radiative envelope ($\\zeta_{\\mathrm{ad}} = +3$):</strong>
    $$ q_{\\mathrm{crit,rad}} = \\frac{3 + 5/3}{2} = \\mathbf{\\frac{7}{3} \\approx 2.33} \\quad [0.75\\text{ pts}] $$
    A radiative donor contracts strongly on adiabatic mass loss, permitting stable mass transfer even when $M_1$ is more than twice $M_2$.</li>
</ul>

<hr style="border:none; border-top:1px solid var(--border-subtle); margin:16px 0;">

<h4>Part III — Non-Conservative Transfer &amp; Algol Timing Diagnostics (4.0 Points)</h4>

<p><strong>III(a) General Non-Conservative $d\\ln a / d\\ln M_1$ and $d\\ln P / d\\ln M_1$ [2.0 pts]:</strong></p>
<p>Express each fractional variation in terms of $d\\ln M_1 = dM_1 / M_1$ using $q = M_1/M_2$ (so $M_1/M = q/(1+q)$):</p>
<p>$$ \\frac{d\\ln M_2}{d\\ln M_1} = -\\beta_m\\,q, \\qquad \\frac{d\\ln M}{d\\ln M_1} = (1 - \\beta_m)\\frac{q}{1 + q}, \\qquad \\frac{d\\ln J}{d\\ln M_1} = \\gamma_J(1 - \\beta_m)\\frac{q}{1 + q} $$</p>
<p>Solving the angular-momentum differential $\\frac{1}{2}d\\ln a = d\\ln J - d\\ln M_1 - d\\ln M_2 + \\frac{1}{2}d\\ln M$ for $d\\ln a / d\\ln M_1$:</p>
<p>$$ \\mathbf{\\frac{d\\ln a}{d\\ln M_1} = -2 + 2\\beta_m q + (2\\gamma_J + 1)(1 - \\beta_m)\\frac{q}{1 + q}} \\quad [1\\text{ pt}] $$</p>
<p>From Kepler's third law, $d\\ln P = \\frac{3}{2}d\\ln a - \\frac{1}{2}d\\ln M$:</p>
<p>$$ \\begin{aligned} \\frac{d\\ln P}{d\\ln M_1} &= \\frac{3}{2}\\left[-2 + 2\\beta_m q + (2\\gamma_J + 1)(1 - \\beta_m)\\frac{q}{1 + q}\\right] - \\frac{1}{2}(1 - \\beta_m)\\frac{q}{1 + q} \\\\[6pt] &= \\mathbf{-3 + 3\\beta_m q + (3\\gamma_J + 1)(1 - \\beta_m)\\frac{q}{1 + q}} \\quad [0.75\\text{ pts}] \\end{aligned} $$</p>
<p>Setting $\\beta_m = 1$ eliminates the $(1 - \\beta_m)$ terms, recovering $-2(1 - q)$ and $-3(1 - q)$ identically. <em>[0.25 pts]</em></p>

<p><strong>III(b) Isotropic Re-Emission ($\\gamma_J = q$) &amp; Algol Mass-Loss Rates [2.0 pts]:</strong></p>
<p>In the barycentric frame, the accretor orbits at radius $r_2 = (M_1 / M)a$ with orbital angular frequency $\\Omega$, so its specific orbital angular momentum is $j_2 = r_2^2 \\Omega = (M_1/M)^2 a^2 \\Omega$. The binary's mean specific angular momentum is $J / M = (M_1 M_2 / M^2)a^2\\Omega$. Therefore, mass re-emitted isotropically from star 2 carries away:</p>
<p>$$ \\gamma_J = \\frac{j_2}{J/M} = \\frac{(M_1/M)^2}{M_1 M_2 / M^2} = \\frac{M_1}{M_2} = \\mathbf{q} \\quad [0.5\\text{ pts}] $$</p>
<p>For the Algol binary, $M_1 = 0.80\\,M_\\odot$, $M_2 = 2.40\\,M_\\odot$, $q = 0.80/2.40 = 1/3$, and $\\dot{P}/P = +3.50 \\times 10^{-7}\\ \\mathrm{yr^{-1}}$. Since $\\dot{P}/P = (d\\ln P / d\\ln M_1)(\\dot{M}_1/M_1)$ with $\\dot{M}_1 < 0$:</p>
<ul style="padding-left: 20px; line-height: 1.8;">
    <li><strong>(i) Conservative transfer ($\\beta_m = 1$):</strong>
    $$ \\frac{d\\ln P}{d\\ln M_1} = -3\\left(1 - \\frac{1}{3}\\right) = -2.00 \\implies |\\dot{M}_1| = \\frac{M_1}{2.00}\\frac{\\dot{P}}{P} = \\frac{0.80}{2.00}(3.50 \\times 10^{-7}) = \\mathbf{1.40 \\times 10^{-7}\\,M_\\odot\\,\\mathrm{yr^{-1}}} \\quad [0.75\\text{ pts}] $$</li>
    <li><strong>(ii) Isotropic re-emission ($\\beta_m = 0.50$, $\\gamma_J = q = 1/3$):</strong>
    $$ \\frac{d\\ln P}{d\\ln M_1} = -3 + 3(0.50)\\left(\\frac{1}{3}\\right) + (3\\cdot\\tfrac{1}{3} + 1)(0.50)\\frac{1/3}{4/3} = -3 + \\frac{1}{2} + \\frac{1}{4} = -\\frac{9}{4} = -2.25 $$
    $$ |\\dot{M}_1| = \\frac{0.80}{2.25}(3.50 \\times 10^{-7}) = \\mathbf{1.24 \\times 10^{-7}\\,M_\\odot\\,\\mathrm{yr^{-1}}} \\quad (1.244 \\times 10^{-7}\\,M_\\odot\\,\\mathrm{yr^{-1}}) \\quad [0.75\\text{ pts}] $$
    Losing mass from the low-specific-angular-momentum accretor widens the orbit slightly <em>more</em> per unit mass lost ($9/4$ vs. $2$), reducing the inferred $|\\dot{M}_1|$ by a factor of $8/9$.</li>
</ul>`
    },

    // Week 09 — 2026-W51 (14.12.2026 – 20.12.2026)
    "2026-W51": {
        type: "potw",
        isoWeek: "2026-W51",
        startDate: "2026-12-14",
        endDate: "2026-12-20",
        monthKey: "2026-12",
        uniqueId: "potw_2026_w9",
        weekNumber: 9,
        scheduledDate: "14.12.2026 – 20.12.2026",
        points: 10.0,
        title: "Matter–Radiation Equality, the Baryon–Photon Sound Speed, and the Cosmological Acoustic Horizon",
        author: "Matei",
        module: "T12 · Early-Universe Cosmology & Acoustic Horizons",
        difficultyClass: "hard",
        difficultyText: "7.8 / 10.0",
        description: `<p>Prior to recombination, the Universe was filled with a tightly coupled baryon–photon plasma oscillating acoustically inside primordial gravitational potential wells. Because dark energy and spatial curvature are negligible at redshifts \\(z \\gtrsim 10^3\\), the expansion rate throughout the radiation- and early matter-dominated eras is accurately described by the flat two-component Friedmann equation</p>
<p>$$ H(a) = H_0 \\sqrt{\\frac{\\Omega_r}{a^4} + \\frac{\\Omega_m}{a^3}} = H_0\\sqrt{\\Omega_m}\\,\\frac{\\sqrt{a + a_{\\mathrm{eq}}}}{a^2}, \\qquad a_{\\mathrm{eq}} \\equiv \\frac{\\Omega_r}{\\Omega_m}, $$</p>
<p>where \\(a = (1 + z)^{-1}\\) is the cosmic scale factor normalized to \\(a_0 = 1\\) today. Adopt the concordance cosmological parameters \\(H_0 = 67.4\\ \\mathrm{km\\,s^{-1}\\,Mpc^{-1}}\\), \\(\\Omega_m = 0.315\\), \\(\\Omega_b = 0.0493\\), present CMB photon temperature \\(T_0 = 2.7255\\ \\mathrm{K}\\), and effective relativistic neutrino species \\(N_{\\mathrm{eff}} = 3.044\\).</p>

<div class="task-box" style="margin-top: 16px; border-left-color: var(--accent-blue);">
    <div class="task-box-header">
        <span>Part I — Present Radiation Density &amp; Matter–Radiation Equality</span>
        <span class="task-pts">2.5 Points</span>
    </div>
    <ol type="a" style="padding-left: 20px; line-height: 1.85; font-size: 0.92rem;">
        <li>Compute the present critical mass density \\(\\rho_{\\mathrm{crit},0} = 3H_0^2 / (8\\pi G)\\) (in \\(\\mathrm{kg\\,m^{-3}}\\)) and the present CMB photon density parameter \\(\\Omega_\\gamma = a_{\\mathrm{rad}} T_0^4 / (\\rho_{\\mathrm{crit},0} c^2)\\). <em>(1.0 point)</em></li>
        <li>Including cosmic neutrinos (Fermi–Dirac factor \\(7/8\\), post-\\(e^+e^-\\)-annihilation temperature ratio \\(T_\\nu / T_\\gamma = (4/11)^{1/3}\\)), the total relativistic density parameter is \\(\\Omega_r = \\Omega_\\gamma\\left[1 + \\frac{7}{8}\\left(\\frac{4}{11}\\right)^{4/3} N_{\\mathrm{eff}}\\right]\\). Evaluate \\(\\Omega_r\\), the scale factor \\(a_{\\mathrm{eq}}\\), and the redshift \\(z_{\\mathrm{eq}}\\) of matter–radiation equality. <em>(1.5 points)</em></li>
    </ol>
</div>

<div class="task-box" style="border-left-color: var(--accent-rose);">
    <div class="task-box-header">
        <span>Part II — Exact Cosmic Age and Comoving Particle Horizon at Equality</span>
        <span class="task-pts">3.5 Points</span>
    </div>
    <ol type="a" style="padding-left: 20px; line-height: 1.85; font-size: 0.92rem;">
        <li>Integrate \\(t(a) = \\int_0^a \\dfrac{da'}{a' H(a')}\\) exactly in terms of \\(y \\equiv a / a_{\\mathrm{eq}}\\) to show that
        $$ t(a) = \\frac{2\\,a_{\\mathrm{eq}}^{3/2}}{3 H_0 \\sqrt{\\Omega_m}}\\left[(y - 2)\\sqrt{1 + y} + 2\\right]. $$
        Verify the leading asymptotic scalings for \\(y \\ll 1\\) and \\(y \\gg 1\\), and calculate the cosmic age \\(t_{\\mathrm{eq}}\\) at matter–radiation equality (in kyr). <em>(1.5 points)</em></li>
        <li>Integrate the comoving particle horizon \\(\\chi_H(a) = c\\int_0^a \\dfrac{da'}{a'^2 H(a')}\\) exactly in terms of \\(y = a/a_{\\mathrm{eq}}\\), and evaluate \\(\\chi_H(a_{\\mathrm{eq}})\\) in comoving megaparsecs (Mpc). <em>(2.0 points)</em></li>
    </ol>
</div>

<div class="task-box" style="border-left-color: var(--accent-gold);">
    <div class="task-box-header">
        <span>Part III — Baryon Loading, Exact Sound Horizon, and the First CMB Acoustic Peak</span>
        <span class="task-pts">4.0 Points</span>
    </div>
    <p style="font-size: 0.92rem; color: var(--text-main); margin-bottom: 10px;">
        In the tightly coupled baryon–photon fluid, the adiabatic sound speed is
        $$ c_s(a) = \\frac{c}{\\sqrt{3\\,[1 + R(a)]}}, \\qquad R(a) \\equiv \\frac{3\\rho_b(a)}{4\\rho_\\gamma(a)} = \\frac{3\\Omega_b}{4\\Omega_\\gamma}\\,a. $$
    </p>
    <ol type="a" style="padding-left: 20px; line-height: 1.85; font-size: 0.92rem;">
        <li>Evaluate the baryon-to-photon momentum ratio \\(R_{\\mathrm{eq}} = R(a_{\\mathrm{eq}})\\) and \\(R_* = R(a_*)\\) at photon last scattering (\\(z_* = 1090\\)), and compute the sound speed \\(c_s(a_*) / c\\) at last scattering. <em>(1.5 points)</em></li>
        <li>Evaluate the comoving sound horizon integral \\(r_s(a_*) = \\int_0^{a_*} \\dfrac{c_s(a')\\,da'}{a'^2 H(a')}\\) analytically (using the substitution \\(R = R_0 a\\)) to derive the exact closed-form Hu–Sugiyama formula
        $$ r_s(a_*) = \\frac{2c}{3 H_0\\sqrt{\\Omega_m}}\\sqrt{\\frac{3 a_{\\mathrm{eq}}}{R_{\\mathrm{eq}}}}\\ln\\!\\left(\\frac{\\sqrt{1 + R_*} + \\sqrt{R_* + R_{\\mathrm{eq}}}}{1 + \\sqrt{R_{\\mathrm{eq}}}}\\right), $$
        and calculate \\(r_s(a_*)\\) in comoving Mpc. <em>(1.5 points)</em></li>
        <li>Given the comoving angular-diameter distance to the last-scattering surface \\(D_M(z_*) = 13.87\\ \\mathrm{Gpc}\\), compute the CMB acoustic angular scale \\(\\theta_* = r_s(a_*) / D_M(z_*)\\) (in radians and degrees) and the corresponding first acoustic peak multipole \\(\\ell_1 \\simeq \\pi / \\theta_*\\). <em>(1.0 point)</em></li>
    </ol>
</div>
<p><strong>Constants:</strong> \\(G = 6.67430 \\times 10^{-11}\\ \\mathrm{m^3\\,kg^{-1}\\,s^{-2}}\\), \\(c = 2.99792458 \\times 10^8\\ \\mathrm{m\\,s^{-1}}\\), \\(a_{\\mathrm{rad}} = 7.56573 \\times 10^{-16}\\ \\mathrm{J\\,m^{-3}\\,K^{-4}}\\), \\(1\\ \\mathrm{Mpc} = 3.08568 \\times 10^{22}\\ \\mathrm{m}\\), \\(1\\ \\mathrm{yr} = 3.15576 \\times 10^7\\ \\mathrm{s}\\).</p>`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 16px;">Concept: Relativistic radiation budget (photons + cosmic neutrinos), exact two-component Friedmann quadrature for cosmic time and particle horizon, baryon-loaded acoustic sound speed, and the Hu–Sugiyama CMB sound horizon.</p>

<img src="assets/img/figures/rotations/potw_2026_w9_sol.svg" alt="Baryon-loaded acoustic sound speed c_s(a)/c and comoving particle vs sound horizon to recombination" class="user-diagram" onclick="window.openImageModal(this)">

<h4>Part I — Present Radiation Density &amp; Matter–Radiation Equality (2.5 Points)</h4>

<p><strong>I(a) Critical Density &amp; CMB Photon Parameter [1.0 pt]:</strong></p>
<p>Converting $H_0 = 67.4\\ \\mathrm{km\\,s^{-1}\\,Mpc^{-1}}$ to SI gives $H_0 = \\frac{6.74 \\times 10^4}{3.08568 \\times 10^{22}} = 2.1843 \\times 10^{-18}\\ \\mathrm{s^{-1}}$:</p>
<p>$$ \\rho_{\\mathrm{crit},0} = \\frac{3 H_0^2}{8\\pi G} = \\frac{3(2.1843 \\times 10^{-18})^2}{8\\pi(6.67430 \\times 10^{-11})} = \\mathbf{8.533 \\times 10^{-27}\\ \\mathrm{kg\\,m^{-3}}} \\quad [0.5\\text{ pts}] $$</p>
<p>The present CMB photon equivalent mass density is $\\rho_{\\gamma,0} = \\frac{a_{\\mathrm{rad}} T_0^4}{c^2} = \\frac{(7.56573 \\times 10^{-16})(2.7255)^4}{(2.99792458 \\times 10^8)^2} = 4.645 \\times 10^{-31}\\ \\mathrm{kg\\,m^{-3}}$, yielding:</p>
<p>$$ \\Omega_\\gamma = \\frac{\\rho_{\\gamma,0}}{\\rho_{\\mathrm{crit},0}} = \\mathbf{5.444 \\times 10^{-5}} \\quad [0.5\\text{ pts}] $$</p>

<p><strong>I(b) Total Relativistic Budget &amp; Equality Redshift [1.5 pts]:</strong></p>
<p>Evaluating the neutrino factor with $N_{\\mathrm{eff}} = 3.044$:</p>
<p>$$ 1 + \\frac{7}{8}\\left(\\frac{4}{11}\\right)^{4/3}(3.044) = 1 + 0.69131 = 1.69131 $$</p>
<p>$$ \\Omega_r = 1.69131\\,\\Omega_\\gamma = \\mathbf{9.207 \\times 10^{-5}} \\quad [0.75\\text{ pts}] $$</p>
<p>Matter–radiation equality occurs where $\\Omega_r a_{\\mathrm{eq}}^{-4} = \\Omega_m a_{\\mathrm{eq}}^{-3}$:</p>
<p>$$ a_{\\mathrm{eq}} = \\frac{\\Omega_r}{\\Omega_m} = \\frac{9.2071 \\times 10^{-5}}{0.315} = \\mathbf{2.923 \\times 10^{-4}}, \\qquad z_{\\mathrm{eq}} = \\frac{1}{a_{\\mathrm{eq}}} - 1 = \\mathbf{3420} \\quad [0.75\\text{ pts}] $$</p>

<hr style="border:none; border-top:1px solid var(--border-subtle); margin:16px 0;">

<h4>Part II — Exact Cosmic Age and Comoving Particle Horizon at Equality (3.5 Points)</h4>

<p><strong>II(a) Exact Cosmic Time $t(a)$ &amp; Age at Equality [1.5 pts]:</strong></p>
<p>Substituting $H(a') = H_0\\sqrt{\\Omega_m}\\,\\sqrt{a' + a_{\\mathrm{eq}}}/a'^2$ and setting $y' = a'/a_{\\mathrm{eq}}$ ($a' = a_{\\mathrm{eq}}y'$):</p>
<p>$$ t(a) = \\frac{1}{H_0\\sqrt{\\Omega_m}}\\int_0^a \\frac{a'\\,da'}{\\sqrt{a' + a_{\\mathrm{eq}}}} = \\frac{a_{\\mathrm{eq}}^{3/2}}{H_0\\sqrt{\\Omega_m}}\\int_0^y \\frac{y'\\,dy'}{\\sqrt{1 + y'}} $$</p>
<p>Let $u = \\sqrt{1 + y'}$, so $y' = u^2 - 1$ and $dy' = 2u\\,du$:</p>
<p>$$ \\int_0^y \\frac{y'\\,dy'}{\\sqrt{1+y'}} = 2\\int_1^{\\sqrt{1+y}}(u^2 - 1)\\,du = \\left[\\frac{2}{3}u^3 - 2u\\right]_1^{\\sqrt{1+y}} = \\frac{2}{3}\\left[(y - 2)\\sqrt{1 + y} + 2\\right] $$</p>
<p>$$ \\implies \\mathbf{t(a) = \\frac{2\\,a_{\\mathrm{eq}}^{3/2}}{3 H_0\\sqrt{\\Omega_m}}\\left[(y - 2)\\sqrt{1 + y} + 2\\right]} \\quad [0.75\\text{ pts}] $$</p>
<p>Check limits: for $y \\ll 1$, $(y - 2)(1 + \\frac{y}{2} - \\frac{y^2}{8}) + 2 = \\frac{3}{4}y^2 + O(y^3) \\implies t \\propto y^2 \\propto a^2$ (radiation domination, $a \\propto t^{1/2}$); for $y \\gg 1$, $(y - 2)\\sqrt{1 + y} \\sim y^{3/2} \\implies t \\simeq \\frac{2}{3 H_0\\sqrt{\\Omega_m}} a^{3/2}$ (matter domination, $a \\propto t^{2/3}$). Evaluating at equality ($y = 1$, where $(1 - 2)\\sqrt{2} + 2 = 2 - \\sqrt{2} = 0.58579$):</p>
<p>$$ t_{\\mathrm{eq}} = \\frac{2(2 - \\sqrt{2})}{3(2.1843 \\times 10^{-18})\\sqrt{0.315}}(2.9229 \\times 10^{-4})^{3/2} = 1.592 \\times 10^{12}\\ \\mathrm{s} = \\mathbf{50.4\\ \\mathrm{kyr}} \\quad (5.044 \\times 10^4\\ \\mathrm{yr}) \\quad [0.75\\text{ pts}] $$</p>

<p><strong>II(b) Exact Comoving Particle Horizon $\\chi_H(a)$ [2.0 pts]:</strong></p>
<p>In the comoving horizon integral, the factor $a'^2$ cancels identically with $H(a') \\propto a'^{-2}\\sqrt{a' + a_{\\mathrm{eq}}}$:</p>
<p>$$ \\chi_H(a) = \\frac{c}{H_0\\sqrt{\\Omega_m}}\\int_0^a \\frac{da'}{\\sqrt{a' + a_{\\mathrm{eq}}}} = \\frac{2c}{H_0\\sqrt{\\Omega_m}}\\left[\\sqrt{a' + a_{\\mathrm{eq}}}\\right]_0^a = \\mathbf{\\frac{2c\\sqrt{a_{\\mathrm{eq}}}}{H_0\\sqrt{\\Omega_m}}\\left(\\sqrt{1 + y} - 1\\right)} \\quad [1\\text{ pt}] $$</p>
<p>With Hubble radius $c/H_0 = 2.99792458 \\times 10^5 / 67.4 = 4447.96\\ \\mathrm{Mpc}$ and $y = 1$ ($\\sqrt{2} - 1 = 0.41421$):</p>
<p>$$ \\chi_H(a_{\\mathrm{eq}}) = \\frac{2(4447.96\\ \\mathrm{Mpc})}{\\sqrt{0.315}}\\sqrt{2.9229 \\times 10^{-4}}(\\sqrt{2} - 1) = \\mathbf{112.2\\ \\mathrm{Mpc}} \\quad [1\\text{ pt}] $$</p>

<hr style="border:none; border-top:1px solid var(--border-subtle); margin:16px 0;">

<h4>Part III — Baryon Loading, Exact Sound Horizon, and the First CMB Acoustic Peak (4.0 Points)</h4>

<p><strong>III(a) Baryon Loading &amp; Sound Speed at Last Scattering [1.5 pts]:</strong></p>
<p>The present baryon-to-photon momentum ratio is $R_0 = \\frac{3\\Omega_b}{4\\Omega_\\gamma} = \\frac{3(0.0493)}{4(5.4438 \\times 10^{-5})} = 679.21$. At $a_{\\mathrm{eq}} = 2.9229 \\times 10^{-4}$ and $a_* = (1 + 1090)^{-1} = 9.1659 \\times 10^{-4}$:</p>
<p>$$ R_{\\mathrm{eq}} = R_0 a_{\\mathrm{eq}} = \\mathbf{0.1985}, \\qquad R_* = R_0 a_* = \\mathbf{0.6226} \\quad [1\\text{ pt}] $$</p>
<p>Thus baryon inertia slows acoustic waves noticeably below the pure-radiation limit $c/\\sqrt{3} = 0.5774c$:</p>
<p>$$ \\frac{c_s(a_*)}{c} = \\frac{1}{\\sqrt{3(1 + 0.6226)}} = \\mathbf{0.4533} \\quad [0.5\\text{ pts}] $$</p>

<p><strong>III(b) Analytic Hu–Sugiyama Sound Horizon [1.5 pts]:</strong></p>
<p>Substituting $c_s(a')$ and $a'^2 H(a') = H_0\\sqrt{\\Omega_m}\\sqrt{a' + a_{\\mathrm{eq}}}$, then changing variable to $R = R_0 a'$ ($a' = R/R_0$, $a_{\\mathrm{eq}} = R_{\\mathrm{eq}}/R_0$, and $R_0 = R_{\\mathrm{eq}}/a_{\\mathrm{eq}}$):</p>
<p>$$ r_s(a_*) = \\frac{c}{H_0\\sqrt{3\\Omega_m}}\\int_0^{a_*} \\frac{da'}{\\sqrt{(1 + R_0 a')(a' + a_{\\mathrm{eq}})}} = \\frac{c}{H_0\\sqrt{3\\Omega_m R_0}}\\int_0^{R_*} \\frac{dR}{\\sqrt{(1 + R)(R + R_{\\mathrm{eq}})}} $$</p>
<p>Using the standard antiderivative $\\int \\frac{dR}{\\sqrt{(1 + R)(R + R_{\\mathrm{eq}})}} = 2\\ln\\!\\left(\\sqrt{1 + R} + \\sqrt{R + R_{\\mathrm{eq}}}\\right)$ (easily verified by differentiating) and noting $\\frac{2}{\\sqrt{3 R_0}} = \\frac{2}{3}\\sqrt{\\frac{3 a_{\\mathrm{eq}}}{R_{\\mathrm{eq}}}}$:</p>
<p>$$ r_s(a_*) = \\frac{2c}{3 H_0\\sqrt{\\Omega_m}}\\sqrt{\\frac{3 a_{\\mathrm{eq}}}{R_{\\mathrm{eq}}}}\\ln\\!\\left(\\frac{\\sqrt{1 + R_*} + \\sqrt{R_* + R_{\\mathrm{eq}}}}{1 + \\sqrt{R_{\\mathrm{eq}}}}\\right) \\quad [0.75\\text{ pts}] $$</p>
<p>Evaluating the prefactor $\\frac{2(4447.96)}{3\\sqrt{0.315}}\\sqrt{\\frac{3(2.9229 \\times 10^{-4})}{0.19853}} = 5283.5 \\times 0.066459 = 351.14\\ \\mathrm{Mpc}$ and the logarithm $\\ln\\!\\left(\\frac{\\sqrt{1.6226} + \\sqrt{0.8211}}{1 + \\sqrt{0.1985}}\\right) = \\ln\\!\\left(\\frac{1.2738 + 0.9061}{1.4456}\\right) = \\ln(1.5080) = 0.41078$:</p>
<p>$$ r_s(a_*) = 351.14 \\times 0.41078 = \\mathbf{144.2\\ \\mathrm{Mpc}} \\quad [0.75\\text{ pts}] $$</p>

<p><strong>III(c) CMB Acoustic Angle &amp; First Peak Multipole [1.0 pt]:</strong></p>
<p>Dividing the comoving sound horizon by $D_M(z_*) = 13{,}870\\ \\mathrm{Mpc}$:</p>
<p>$$ \\theta_* = \\frac{r_s(a_*)}{D_M(z_*)} = \\frac{144.24}{13{,}870} = \\mathbf{0.01040\\ \\mathrm{rad}} = \\mathbf{0.596^\\circ} \\quad (100\\theta_* = 1.040) \\quad [0.5\\text{ pts}] $$</p>
<p>The first compression peak corresponds to the fundamental acoustic mode spanning one half-wavelength across the sky, $k_1 r_s \\simeq \\pi \\implies \\ell_1 \\simeq \\pi / \\theta_*$:</p>
<p>$$ \\ell_1 \\simeq \\frac{\\pi}{0.01040} \\approx \\mathbf{302} \\quad [0.5\\text{ pts}] $$</p>
<p><em>(The observed Planck peak sits slightly lower at $\\ell_1 \\approx 220$ due to gravitational-potential driving phase shifts and radiation-era metric decay, while $100\\theta_* = 1.0411$ matches our analytic result to $0.1\\%$.)</em></p>`
    },

    // Week 10 — 2026-W52 (21.12.2026 – 27.12.2026)
    "2026-W52": {
        type: "potw",
        isoWeek: "2026-W52",
        startDate: "2026-12-21",
        endDate: "2026-12-27",
        monthKey: "2026-12",
        uniqueId: "potw_2026_w10",
        weekNumber: 10,
        scheduledDate: "21.12.2026 – 27.12.2026",
        points: 10.0,
        title: "Dynamical Friction, Globular Cluster Inspiral, and Tidal Truncation in an Isothermal Halo",
        author: "Matei",
        module: "T10 · Galactic Structure & Dynamics",
        difficultyClass: "hard",
        difficultyText: "7.2 / 10.0",
        description: `<p>When a massive star cluster or satellite galaxy moves through the sea of dark-matter particles and field stars of a host galaxy, gravitational deflections generate an overdense wake trailing behind the cluster. The gravitational pull of this wake exerts a drag force—<strong>Chandrasekhar dynamical friction</strong>—that drains the cluster's orbital angular momentum and drives it inward toward the galactic nucleus.</p>
<p>In this problem, you will derive dynamical friction from first principles, calculate the inspiral timescale of a massive globular cluster inside a Milky Way–like halo, and determine how simultaneous tidal stripping modifies its survival over cosmic time.</p>

<img src="assets/img/figures/rotations/potw_2026_w10_desc.svg" alt="Hyperbolic Rutherford two-body deflection and trailing dynamical friction wake behind a globular cluster" class="user-diagram" onclick="window.openImageModal(this)">

<div class="task-box" style="margin-top: 16px; border-left-color: var(--accent-blue);">
    <div class="task-box-header">
        <span>Part I — Hyperbolic Deflection, Coulomb Logarithm &amp; Isothermal Halo Velocity Factor</span>
        <span class="task-pts">3.5 Points</span>
    </div>
    <p style="font-size: 0.92rem; color: var(--text-main); margin-bottom: 10px;">
        First consider a point mass \\(M_c\\) moving at constant velocity \\(v\\) through an infinite, uniform, cold (stationary) sea of light field particles (individual mass \\(m \\ll M_c\\), number density \\(n\\), and mass density \\(\\rho = n m\\)).
    </p>
    <ol type="a" style="padding-left: 20px; line-height: 1.85; font-size: 0.92rem;">
        <li>In the rest frame of \\(M_c\\), an incoming field particle with impact parameter \\(b\\) and initial relative speed \\(v\\) undergoes an elastic hyperbolic Rutherford deflection by angle \\(\\theta\\), obeying \\(\\tan(\\theta/2) = G M_c / (b v^2) \\equiv b_{90} / b\\). By applying conservation of momentum to the two-body encounter (\\(m \\ll M_c\\)), prove that the backward velocity kick imparted to \\(M_c\\) parallel to its direction of motion is
        $$ \\Delta v_{M,\\parallel}(b) = -\\frac{m}{M_c}\\,\\frac{2v}{1 + (b / b_{90})^2}, \\qquad b_{90} \\equiv \\frac{G M_c}{v^2}. $$
        <em>(1.5 points)</em></li>
        <li>Integrating the momentum transfer over all field particles entering the flux annulus \\(2\\pi b\\,db\\,(v\\,dt)\\) from \\(b = 0\\) to an outer cutoff \\(b_{\\max}\\), derive the exact cold-sea dynamical friction force \\(F_{\\mathrm{df,cold}}\\) in terms of \\(G, M_c, \\rho, v\\), and \\(\\Lambda \\equiv b_{\\max} / b_{90}\\), and show that in the large-\\(\\Lambda\\) limit (\\(\\Lambda \\gg 1\\)) it reduces to
        $$ F_{\\mathrm{df,cold}} \\simeq -\\frac{4\\pi G^2 M_c^2 \\rho}{v^2}\\ln\\Lambda. $$
        <em>(1.0 point)</em></li>
        <li>In an isotropic Maxwellian halo with one-dimensional velocity dispersion \\(\\sigma\\), only field particles slower than \\(v\\) contribute to the drag, multiplying \\(F_{\\mathrm{df,cold}}\\) by Chandrasekhar's phase-space factor \\(f(X) = \\operatorname{erf}(X) - \\dfrac{2X}{\\sqrt{\\pi}}e^{-X^2}\\), where \\(X \\equiv v / (\\sqrt{2}\\,\\sigma)\\). Model the host galaxy as a <strong>singular isothermal sphere (SIS)</strong> having flat circular speed \\(v_c = \\mathrm{const}\\) and density profile \\(\\rho(r) = \\dfrac{v_c^2}{4\\pi G r^2}\\). Using the spherical isotropic Jeans equation \\(\\dfrac{1}{\\rho}\\dfrac{d(\\rho\\sigma^2)}{dr} = -\\dfrac{v_c^2}{r}\\) (with constant \\(\\sigma\\)), prove that \\(\\sigma = v_c / \\sqrt{2}\\), show that \\(X = 1\\) for a circular orbit (\\(v = v_c\\)), and evaluate \\(f(1)\\) numerically to four significant figures (given \\(\\operatorname{erf}(1) = 0.84270\\)). <em>(1.0 point)</em></li>
    </ol>
</div>

<div class="task-box" style="border-left-color: var(--accent-rose);">
    <div class="task-box-header">
        <span>Part II — Quasi-Circular Orbital Inspiral in an Isothermal Galactic Halo</span>
        <span class="task-pts">3.0 Points</span>
    </div>
    <p style="font-size: 0.92rem; color: var(--text-main); margin-bottom: 10px;">
        A globular cluster of constant mass \\(M_c\\) orbits inside the SIS halo (\\(v_c = 220\\ \\mathrm{km\\,s^{-1}}\\)) on a slowly decaying quasi-circular trajectory at galactocentric radius \\(r(t)\\), starting at \\(r(0) = r_0\\). Treat \\(\\ln\\Lambda\\) as constant along the inspiral.
    </p>
    <ol type="a" style="padding-left: 20px; line-height: 1.85; font-size: 0.92rem;">
        <li>Equating the rate of change of the cluster's orbital angular momentum \\(L = M_c r v_c\\) to the dynamical-friction torque \\(\\tau = r F_{\\mathrm{df}}\\), derive the differential equation for \\(r(t)\\) and integrate it to prove that
        $$ r(t) = r_0\\sqrt{1 - \\frac{t}{t_{\\mathrm{fric}}}}, \\qquad t_{\\mathrm{fric}} = \\frac{v_c\\,r_0^2}{2 f(1)\\,G M_c \\ln\\Lambda}. $$
        <em>(1.5 points)</em></li>
        <li>Evaluate the inspiral time \\(t_{\\mathrm{fric}}\\) (in \\(\\mathrm{Gyr}\\)) for a massive globular cluster of mass \\(M_c = 2.00 \\times 10^6\\,M_\\odot\\) starting at \\(r_0 = 2.00\\ \\mathrm{kpc}\\) with \\(\\ln\\Lambda = 10.0\\). Determine also (i) the maximum initial radius \\(r_{\\max}\\) (in \\(\\mathrm{kpc}\\)) from which a \\(2.00 \\times 10^6\\,M_\\odot\\) cluster can sink to the nucleus within a Hubble time \\(t_H = 13.8\\ \\mathrm{Gyr}\\), and (ii) the minimum cluster mass \\(M_{\\min}\\) (in \\(M_\\odot\\)) capable of spiraling in from \\(r_0 = 5.00\\ \\mathrm{kpc}\\) within \\(t_H\\). <em>(1.5 points)</em></li>
    </ol>
</div>

<div class="task-box" style="border-left-color: var(--accent-gold);">
    <div class="task-box-header">
        <span>Part III — Jacobi Tidal Truncation, Mass-Loss Coupling &amp; Survival</span>
        <span class="task-pts">3.5 Points</span>
    </div>
    <p style="font-size: 0.92rem; color: var(--text-main); margin-bottom: 10px;">
        As the globular cluster spirals inward through the SIS gravitational potential \\(\\Phi_{\\mathrm{gal}}(R) = v_c^2\\ln(R / R_{\\mathrm{ref}})\\), galactic tidal forces strip away all stars beyond its instantaneous Jacobi (tidal) radius \\(r_t(r)\\).
    </p>
    <ol type="a" style="padding-left: 20px; line-height: 1.85; font-size: 0.92rem;">
        <li>Consider a test star displaced radially by \\(x\\) (\\(|x| \\ll r\\)) from the cluster center along the galactocentric axis in the co-rotating frame (angular frequency \\(\\Omega = v_c / r\\)), where the radial effective potential is \\(\\Phi_{\\mathrm{eff}}(x) = \\Phi_{\\mathrm{gal}}(r + x) - \\frac{1}{2}\\Omega^2(r + x)^2 - \\frac{G M_c}{|x|}\\). Expand \\(d\\Phi_{\\mathrm{eff}}/dx\\) to first order in \\(x/r\\) to derive the exact Jacobi tidal radius \\(r_t(r)\\) in terms of \\(G, M_c, v_c\\), and \\(r\\). Express \\(r_t / r\\) in terms of \\(M_c / M_{\\mathrm{enc}}(r)\\) (where \\(M_{\\mathrm{enc}}(r) = v_c^2 r / G\\)) and explain physically why the numerical factor \\((1/2)^{1/3}\\) replaces the Keplerian point-mass factor \\((1/3)^{1/3}\\). <em>(1.5 points)</em></li>
        <li>Prove that the cluster's mean density inside \\(r_t\\) equals exactly twice the mean enclosed galactic density inside \\(r\\): \\(\\bar{\\rho}_t(r) = 2\\,\\bar{\\rho}_{\\mathrm{gal}}(r) = \\dfrac{3 v_c^2}{2\\pi G r^2}\\). Modeling the cluster itself as a tidally truncated isothermal sphere with constant internal 1D velocity dispersion \\(\\sigma_c\\) (so \\(M_c(r_t) = \\dfrac{2\\sigma_c^2}{G}\\,r_t\\)), show that as it spirals inward and loses mass to tidal stripping, both \\(r_t\\) and its surviving bound mass scale strictly linearly with galactocentric radius:
        $$ r_t(r) = \\frac{\\sigma_c}{v_c}\\,r, \\qquad M_c(r) = \\frac{2\\sigma_c^3}{G v_c}\\,r. $$
        <em>(1.0 point)</em></li>
        <li>Because tidally stripped stars escape carrying approximately the cluster's instantaneous orbital specific angular momentum \\(j = r v_c\\), the surviving bound core evolves according to \\(dj / dt = r F_{\\mathrm{df}} / M_c(r)\\). Substituting \\(M_c(r) = M_0 (r / r_0)\\) (where \\(M_0 = M_c(r_0)\\)), derive the revised inspiral trajectory \\(r(t)\\) and exact total inspiral time \\(t_{\\mathrm{strip}}\\), proving the universal ratio \\(t_{\\mathrm{strip}} / t_{\\mathrm{fric}} = 2\\). For the cluster of Part II(b) (\\(M_0 = 2.00 \\times 10^6\\,M_\\odot\\) at \\(r_0 = 2.00\\ \\mathrm{kpc}\\)), compute its initial tidal radius \\(r_t(r_0)\\) (in \\(\\mathrm{pc}\\)), its internal dispersion \\(\\sigma_c\\) (in \\(\\mathrm{km\\,s^{-1}}\\)), and its surviving galactocentric radius \\(r(t_H)\\) and bound mass \\(M_c(t_H)\\) after one Hubble time \\(t_H = 13.8\\ \\mathrm{Gyr}\\). <em>(1.0 point)</em></li>
    </ol>
</div>
<p><strong>Constants:</strong> \\(G = 6.67430 \\times 10^{-11}\\ \\mathrm{m^3\\,kg^{-1}\\,s^{-2}}\\), \\(M_\\odot = 1.98847 \\times 10^{30}\\ \\mathrm{kg}\\), \\(1\\ \\mathrm{pc} = 3.08568 \\times 10^{16}\\ \\mathrm{m}\\), \\(1\\ \\mathrm{yr} = 3.15576 \\times 10^7\\ \\mathrm{s}\\).</p>`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 16px;">Concept: Exact Rutherford hyperbolic recoil and Coulomb logarithm, Jeans equilibrium in a singular isothermal halo, quasi-circular dynamical-friction inspiral, non-Keplerian Jacobi tidal radius, and the factor-of-2 inspiral doubling caused by tidal stripping.</p>

<img src="assets/img/figures/rotations/potw_2026_w10_sol.svg" alt="Constant-mass vs tidally stripped globular cluster inspiral and SIS Jacobi tidal saddle potential" class="user-diagram" onclick="window.openImageModal(this)">

<h4>Part I — Hyperbolic Deflection, Coulomb Logarithm &amp; Isothermal Halo Velocity Factor (3.5 Points)</h4>

<p><strong>I(a) Longitudinal Velocity Recoil from Hyperbolic Encounter [1.5 pts]:</strong></p>
<p>Let \\(M_c\\) move along \\(+\\hat{\\mathbf{z}}\\) in the lab frame. In \\(M_c\\)'s rest frame, a stationary field particle approaches with initial velocity \\(-v\\hat{\\mathbf{z}}\\). Because the two-body encounter is elastic (\\(|\\mathbf{v}_{\\mathrm{rel},f}| = v\\)), after deflection by angle \\(\\theta\\) its final longitudinal velocity component is \\(-v\\cos\\theta\\). Hence the field particle gains forward velocity along \\(+\\hat{\\mathbf{z}}\\):</p>
<p>$$ \\Delta v_{m,\\parallel} = (-v\\cos\\theta) - (-v) = v(1 - \\cos\\theta) = 2v\\sin^2\\!\\left(\\frac{\\theta}{2}\\right) = \\frac{2v\\tan^2(\\theta/2)}{1 + \\tan^2(\\theta/2)} \\quad [0.75\\text{ pts}] $$</p>
<p>Substituting \\(\\tan(\\theta/2) = b_{90} / b\\) (with \\(b_{90} = G M_c / v^2\\)) and applying momentum conservation \\(M_c \\Delta v_{M,\\parallel} + m \\Delta v_{m,\\parallel} = 0\\) (for \\(m \\ll M_c\\)):</p>
<p>$$ \\Delta v_{M,\\parallel}(b) = -\\frac{m}{M_c}\\Delta v_{m,\\parallel} = \\mathbf{-\\frac{m}{M_c}\\,\\frac{2v}{1 + (b / b_{90})^2}} \\quad [0.75\\text{ pts}] $$</p>

<p><strong>I(b) Integration Over Impact Parameters &amp; Coulomb Logarithm [1.0 pt]:</strong></p>
<p>Field particles of number density \\(n = \\rho / m\\) pass through the impact-parameter annulus \\(2\\pi b\\,db\\) at rate \\(d\\dot{N} = n v\\,(2\\pi b\\,db)\\). Summing the longitudinal momentum kicks \\(M_c\\Delta v_{M,\\parallel}(b)\\) from \\(b = 0\\) to \\(b_{\\max}\\):</p>
<p>$$ F_{\\mathrm{df,cold}} = \\int_0^{b_{\\max}} M_c\\,\\Delta v_{M,\\parallel}(b)\\,(2\\pi n v b\\,db) = -2\\pi (nm) v^2 \\int_0^{b_{\\max}} \\frac{2b\\,db}{1 + (b/b_{90})^2} $$</p>
<p>Substituting \\(u = (b/b_{90})^2\\) (so \\(2b\\,db = b_{90}^2\\,du\\)) and \\(\\Lambda = b_{\\max} / b_{90}\\):</p>
<p>$$ F_{\\mathrm{df,cold}} = -2\\pi \\rho v^2 b_{90}^2 \\int_0^{\\Lambda^2} \\frac{du}{1 + u} = \\mathbf{-\\frac{2\\pi G^2 M_c^2 \\rho}{v^2}\\ln(1 + \\Lambda^2)} \\quad [0.5\\text{ pts}] $$</p>
<p>In the astrophysical limit \\(\\Lambda \\gg 1\\), \\(\\ln(1 + \\Lambda^2) \\simeq \\ln(\\Lambda^2) = 2\\ln\\Lambda\\), yielding:</p>
<p>$$ F_{\\mathrm{df,cold}} \\simeq \\mathbf{-\\frac{4\\pi G^2 M_c^2 \\rho}{v^2}\\ln\\Lambda} \\quad [0.5\\text{ pts}] $$</p>

<p><strong>I(c) Jeans Equilibrium &amp; Phase-Space Factor \\(f(1)\\) in an SIS Halo [1.0 pt]:</strong></p>
<p>For constant isotropic dispersion \\(\\sigma\\) and \\(\\rho(r) = v_c^2 / (4\\pi G r^2) \\propto r^{-2}\\), the Jeans equation gives:</p>
<p>$$ \\frac{\\sigma^2}{\\rho}\\frac{d\\rho}{dr} = \\sigma^2\\left(-\\frac{2}{r}\\right) = -\\frac{v_c^2}{r} \\implies \\mathbf{\\sigma = \\frac{v_c}{\\sqrt{2}}} \\quad [0.5\\text{ pts}] $$</p>
<p>Thus for a circular orbit (\\(v = v_c\\)), the dimensionless speed ratio is identically \\(X = \\frac{v_c}{\\sqrt{2}\\,\\sigma} = \\mathbf{1}\\), giving Chandrasekhar's phase-space factor:</p>
<p>$$ f(1) = \\operatorname{erf}(1) - \\frac{2}{\\sqrt{\\pi}}e^{-1} = 0.84270 - (1.12838)(0.36788) = 0.84270 - 0.41511 = \\mathbf{0.4276} \\quad [0.5\\text{ pts}] $$</p>

<hr style="border:none; border-top:1px solid var(--border-subtle); margin:16px 0;">

<h4>Part II — Quasi-Circular Orbital Inspiral in an Isothermal Galactic Halo (3.0 Points)</h4>

<p><strong>II(a) Exact Inspiral Law \\(r(t)\\) &amp; Inspiral Time \\(t_{\\mathrm{fric}}\\) [1.5 pts]:</strong></p>
<p>Substituting \\(\\rho(r) = v_c^2 / (4\\pi G r^2)\\) and \\(v = v_c\\) into \\(F_{\\mathrm{df}} = -\\frac{4\\pi G^2 M_c^2 \\rho(r)}{v_c^2} f(1)\\ln\\Lambda\\) cancels \\(4\\pi G\\) and \\(v_c^2\\) cleanly:</p>
<p>$$ F_{\\mathrm{df}}(r) = -\\frac{f(1)\\,G M_c^2 \\ln\\Lambda}{r^2} \\quad [0.5\\text{ pts}] $$</p>
<p>Setting \\(\\frac{dL}{dt} = M_c v_c \\frac{dr}{dt} = r F_{\\mathrm{df}}(r)\\) produces a separable ODE:</p>
<p>$$ M_c v_c \\frac{dr}{dt} = -\\frac{f(1)\\,G M_c^2 \\ln\\Lambda}{r} \\implies r\\,dr = -\\frac{f(1)\\,G M_c \\ln\\Lambda}{v_c}\\,dt \\quad [0.5\\text{ pts}] $$</p>
<p>Integrating from \\(r(0) = r_0\\) to \\(r(t)\\) gives \\(\\frac{1}{2}(r^2 - r_0^2) = -\\frac{f(1)G M_c\\ln\\Lambda}{v_c}t\\), which yields:</p>
<p>$$ \\mathbf{r(t) = r_0\\sqrt{1 - \\frac{t}{t_{\\mathrm{fric}}}}}, \\qquad \\mathbf{t_{\\mathrm{fric}} = \\frac{v_c\\,r_0^2}{2 f(1)\\,G M_c \\ln\\Lambda}} \\approx \\frac{1.169}{\\ln\\Lambda}\\frac{r_0^2 v_c}{G M_c} \\quad [0.5\\text{ pts}] $$</p>

<p><strong>II(b) Galactic Inspiral Timescale, Critical Radius &amp; Minimum Mass [1.5 pts]:</strong></p>
<p>With \\(v_c = 2.20 \\times 10^5\\ \\mathrm{m\\,s^{-1}}\\), \\(r_0 = 2.00\\ \\mathrm{kpc} = 6.1714 \\times 10^{19}\\ \\mathrm{m}\\), \\(M_c = 2.00 \\times 10^6\\,M_\\odot = 3.9769 \\times 10^{36}\\ \\mathrm{kg}\\), \\(f(1) = 0.42759\\), and \\(\\ln\\Lambda = 10.0\\):</p>
<p>$$ t_{\\mathrm{fric}} = \\frac{(2.20 \\times 10^5)(6.1714 \\times 10^{19})^2}{2(0.42759)(6.67430 \\times 10^{-11})(3.9769 \\times 10^{36})(10.0)} = 3.691 \\times 10^{17}\\ \\mathrm{s} = \\mathbf{11.7\\ \\mathrm{Gyr}} \\quad (< t_H = 13.8\\ \\mathrm{Gyr}) \\quad [0.5\\text{ pts}] $$</p>
<p>Because \\(t_{\\mathrm{fric}} \\propto r_0^2 / M_c\\), scaling to one Hubble time \\(t_H = 13.8\\ \\mathrm{Gyr}\\):</p>
<ul style="padding-left: 20px; line-height: 1.8;">
    <li><strong>(i) Maximum initial radius for \\(M_c = 2.00 \\times 10^6\\,M_\\odot\\):</strong>
    $$ r_{\\max} = r_0\\sqrt{\\frac{t_H}{t_{\\mathrm{fric}}}} = 2.00\\sqrt{\\frac{13.8}{11.70}} = \\mathbf{2.17\\ \\mathrm{kpc}} \\quad [0.5\\text{ pts}] $$</li>
    <li><strong>(ii) Minimum cluster mass to sink from \\(r_0 = 5.00\\ \\mathrm{kpc}\\):</strong>
    $$ M_{\\min} = (2.00 \\times 10^6\\,M_\\odot)\\left(\\frac{5.00}{2.172}\\right)^2 = \\mathbf{1.06 \\times 10^7\\,M_\\odot} \\quad [0.5\\text{ pts}] $$</li>
</ul>

<hr style="border:none; border-top:1px solid var(--border-subtle); margin:16px 0;">

<h4>Part III — Jacobi Tidal Truncation, Mass-Loss Coupling &amp; Survival (3.5 Points)</h4>

<p><strong>III(a) Jacobi Tidal Radius in a Singular Isothermal Potential [1.5 pts]:</strong></p>
<p>Differentiating \\(\\Phi_{\\mathrm{eff}}(x) = v_c^2\\ln\\!\\left(\\frac{r + x}{R_{\\mathrm{ref}}}\\right) - \\frac{1}{2}\\Omega^2(r + x)^2 - \\frac{G M_c}{|x|}\\) with \\(\\Omega^2 = v_c^2 / r^2\\):</p>
<p>$$ \\frac{d\\Phi_{\\mathrm{eff}}}{dx} = \\frac{v_c^2}{r + x} - \\frac{v_c^2}{r^2}(r + x) + \\frac{G M_c}{x^2}\\operatorname{sgn}(x) $$</p>
<p>Expanding \\((r + x)^{-1} = r^{-1}(1 - x/r + \\mathcal{O}(x^2/r^2))\\) for \\(|x| \\ll r\\), the zeroth-order galactic gravitational and centrifugal accelerations cancel at \\(x = 0\\), leaving:</p>
<p>$$ \\frac{d\\Phi_{\\mathrm{eff}}}{dx} \\simeq -\\frac{2 v_c^2}{r^2}\\,x + \\frac{G M_c}{x^2}\\operatorname{sgn}(x) \\quad [0.75\\text{ pts}] $$</p>
<p>Setting \\(d\\Phi_{\\mathrm{eff}}/dx = 0\\) at the tidal saddle points \\(x = \\pm r_t\\) gives \\(\\frac{2 v_c^2}{r^2}r_t = \\frac{G M_c}{r_t^2}\\), and therefore:</p>
<p>$$ \\mathbf{r_t(r) = \\left(\\frac{G M_c r^2}{2 v_c^2}\\right)^{1/3} = \\left(\\frac{M_c}{2 M_{\\mathrm{enc}}(r)}\\right)^{1/3} r} \\quad [0.5\\text{ pts}] $$</p>
<p>In a Keplerian point-mass potential (\\(\\Phi_{\\mathrm{Kep}} \\propto -r^{-1}\\)), the outward radial gravity falls as \\(r^{-2}\\) (giving radial gradient \\(-2\\Omega^2 x\\)), which combines with the centrifugal term \\(-\\Omega^2 x\\) to yield tidal shear \\(-3\\Omega^2 x\\) and factor \\((1/3)^{1/3}\\). In an SIS halo, the enclosed mass grows linearly with \\(r\\) so galactic gravity falls only as \\(r^{-1}\\) (gradient \\(-\\Omega^2 x\\)), softening the total tidal shear from \\(3\\Omega^2\\) to \\(2\\Omega^2\\) and enlarging the tidal radius by \\((3/2)^{1/3}\\). <em>[0.25 pts]</em></p>

<p><strong>III(b) Tidal Density Criterion &amp; Linear Stripping Laws [1.0 pt]:</strong></p>
<p>The mean density of the cluster inside \\(r_t\\) and the mean enclosed galactic density inside \\(r\\) are:</p>
<p>$$ \\bar{\\rho}_t(r) = \\frac{M_c}{\\frac{4}{3}\\pi r_t^3} = \\frac{M_c}{\\frac{4}{3}\\pi\\,\\frac{G M_c r^2}{2 v_c^2}} = \\mathbf{\\frac{3 v_c^2}{2\\pi G r^2}}, \\qquad \\bar{\\rho}_{\\mathrm{gal}}(r) = \\frac{M_{\\mathrm{enc}}(r)}{\\frac{4}{3}\\pi r^3} = \\frac{3 v_c^2}{4\\pi G r^2} \\implies \\mathbf{\\bar{\\rho}_t(r) = 2\\,\\bar{\\rho}_{\\mathrm{gal}}(r)} \\quad [0.5\\text{ pts}] $$</p>
<p>Substituting the truncated isothermal mass profile \\(G M_c = 2\\sigma_c^2 r_t\\) into \\(r_t^3 = \\frac{G M_c r^2}{2 v_c^2}\\) gives \\(r_t^3 = \\frac{\\sigma_c^2}{v_c^2} r_t r^2\\), hence:</p>
<p>$$ \\mathbf{r_t(r) = \\frac{\\sigma_c}{v_c}\\,r}, \\qquad \\mathbf{M_c(r) = \\frac{2\\sigma_c^2}{G}r_t(r) = \\frac{2\\sigma_c^3}{G v_c}\\,r} \\quad [0.5\\text{ pts}] $$</p>

<p><strong>III(c) Coupled Tidal-Stripping Inspiral &amp; Survival Over a Hubble Time [1.0 pt]:</strong></p>
<p>Using \\(dj/dt = v_c\\,\\frac{dr}{dt} = r\\frac{F_{\\mathrm{df}}}{M_c(r)} = -\\frac{f(1)\\,G M_c(r)\\ln\\Lambda}{r}\\) and substituting \\(M_c(r) = M_0(r / r_0)\\), the factor of \\(r\\) cancels identically:</p>
<p>$$ \\frac{dr}{dt} = -\\frac{f(1)\\,G M_0 \\ln\\Lambda}{v_c\\,r_0} = \\text{const} = -\\frac{r_0}{2 t_{\\mathrm{fric}}} $$</p>
<p>The cluster therefore spirals inward at <strong>strictly constant radial speed</strong>, following a linear decay law whose total inspiral time is exactly <strong>twice</strong> the constant-mass time:</p>
<p>$$ \\mathbf{r(t) = r_0\\left(1 - \\frac{t}{t_{\\mathrm{strip}}}\\right)}, \\qquad \\mathbf{t_{\\mathrm{strip}} = \\frac{v_c\\,r_0^2}{f(1)\\,G M_0 \\ln\\Lambda} = 2\\,t_{\\mathrm{fric}}} \\quad \\left(\\frac{t_{\\mathrm{strip}}}{t_{\\mathrm{fric}}} = \\mathbf{2}\\right) \\quad [0.5\\text{ pts}] $$</p>
<p>For the cluster of Part II(b) (\\(M_0 = 2.00 \\times 10^6\\,M_\\odot\\) at \\(r_0 = 2.00\\ \\mathrm{kpc}\\)):</p>
<ul style="padding-left: 20px; line-height: 1.8;">
    <li>Initial tidal radius: \\(r_t(r_0) = \\left(\\frac{G M_0 r_0^2}{2 v_c^2}\\right)^{1/3} = 2.185 \\times 10^{18}\\ \\mathrm{m} = \\mathbf{70.8\\ \\mathrm{pc}}\\), implying internal velocity dispersion \\(\\sigma_c = v_c\\frac{r_t(r_0)}{r_0} = 220\\left(\\frac{70.8}{2000}\\right) = \\mathbf{7.79\\ \\mathrm{km\\,s^{-1}}}\\).</li>
    <li>Revised inspiral time: \\(t_{\\mathrm{strip}} = 2(11.70\\ \\mathrm{Gyr}) = \\mathbf{23.4\\ \\mathrm{Gyr}} > t_H = 13.8\\ \\mathrm{Gyr}\\). Whereas the constant-mass model predicts complete destruction before today, tidal stripping weakens the cluster's gravitational wake enough for it to <strong>survive one Hubble time</strong> at:
    $$ r(t_H) = 2.00\\left(1 - \\frac{13.8}{23.39}\\right) = \\mathbf{0.820\\ \\mathrm{kpc}}, \\qquad M_c(t_H) = M_0\\,\\frac{r(t_H)}{r_0} = \\mathbf{8.20 \\times 10^5\\,M_\\odot} \\quad [0.5\\text{ pts}] $$</li>
</ul>`
    },

    // Week 11 — 2026-W53 (28.12.2026 – 03.01.2027)
    "2026-W53": {
        type: "potw",
        isoWeek: "2026-W53",
        startDate: "2026-12-28",
        endDate: "2027-01-03",
        monthKey: "2026-12",
        uniqueId: "potw_2026_w11",
        weekNumber: 11,
        scheduledDate: "28.12.2026 – 03.01.2027",
        points: 10.0,
        title: "Echelle Diffraction Gratings, Étendue Resolution Limits, and Photon-Noise Radial-Velocity Precision",
        author: "Matei",
        module: "T3 · Astronomical Instrumentation & Optical Spectroscopy",
        difficultyClass: "medium",
        difficultyText: "6.2 / 10.0",
        description: `<p>Detecting the tiny gravitational reflex wobble of a Sun-like star orbited by a rocky exoplanet requires radial-velocity stability of order \\(1\\ \\mathrm{m\\,s^{-1}}\\)—corresponding to spectral shifts of \\(\\Delta\\lambda / \\lambda \\sim 3 \\times 10^{-9}\\) across thousands of narrow metallic absorption lines. Modern exoplanet spectrographs (such as HARPS and ESPRESSO) achieve resolving powers \\(R \\sim 10^5\\) not by ruling impossibly fine gratings, but by operating a coarsely ruled, steeply blazed <strong>echelle grating</strong> in very high diffraction orders (\\(m \\sim 100\\)) paired with a <strong>cross-disperser</strong> that stacks overlapping orders into a compact 2D echellogram on a CCD.</p>
<p>In this problem, you will derive the optical scaling laws governing an echelle spectrograph from first principles, design the optical parameters of a \\(3.60\\ \\mathrm{m}\\) telescope instrument, and derive the fundamental photon-noise radial-velocity precision limit.</p>

<img src="assets/img/figures/rotations/potw_2026_w11_desc.svg" alt="Sawtooth echelle reflection grating facets at blaze angle theta_B and cross-dispersed spectrograph optical train" class="user-diagram" onclick="window.openImageModal(this)">

<div class="task-box" style="margin-top: 16px; border-left-color: var(--accent-blue);">
    <div class="task-box-header">
        <span>Part I — Generalized Grating Equation, Littrow Blaze &amp; Diffraction-Limited Resolving Power</span>
        <span class="task-pts">3.5 Points</span>
    </div>
    <p style="font-size: 0.92rem; color: var(--text-main); margin-bottom: 10px;">
        Consider a planar reflection grating with groove spacing \\(d = 1/\\sigma_g\\) illuminated by a collimated monochromatic beam of diameter \\(D_{\\mathrm{col}}\\) incident at angle \\(\\alpha\\) and diffracted at angle \\(\\beta\\), both measured on the <em>same side</em> of the grating normal.
    </p>
    <ol type="a" style="padding-left: 20px; line-height: 1.85; font-size: 0.92rem;">
        <li>From the optical path difference between adjacent grooves, write the constructive interference equation relating \\(d, \\alpha, \\beta, m\\), and \\(\\lambda\\). Differentiating at fixed incidence angle \\(\\alpha\\), obtain the angular dispersion \\(\\dfrac{d\\beta}{d\\lambda}\\). Show that in the <strong>Littrow autocollimation configuration</strong> (\\(\\alpha = \\beta = \\theta_B\\), where \\(\\theta_B\\) is the groove blaze angle), the angular dispersion simplifies to
        $$ \\left.\\frac{d\\beta}{d\\lambda}\\right|_{\\mathrm{Lit}} = \\frac{2\\tan\\theta_B}{\\lambda}, $$
        completely independent of the groove spacing \\(d\\). <em>(1.5 points)</em></li>
        <li>A collimated beam of width \\(D_{\\mathrm{col}}\\) illuminates a ruled grating length \\(W = D_{\\mathrm{col}} / \\cos\\theta_B\\) containing \\(N = W/d\\) grooves. Using the Rayleigh diffraction limit \\(R_{\\mathrm{diff}} = m N\\), prove that at Littrow geometry
        $$ R_{\\mathrm{diff}} = \\frac{2 W \\sin\\theta_B}{\\lambda} = \\frac{2 D_{\\mathrm{col}}\\tan\\theta_B}{\\lambda}, $$
        and explain physically why \\(R_{\\mathrm{diff}}\\) equals the maximum optical path difference across the illuminated grating divided by \\(\\lambda\\). <em>(1.0 point)</em></li>
        <li>An R4 echelle grating (\\(\\tan\\theta_B = 4.00\\)) has groove density \\(\\sigma_g = 31.6\\ \\mathrm{lines\\,mm^{-1}}\\) and illuminated length \\(W = 400\\ \\mathrm{mm}\\). Near the \\(\\mathrm{Na\\ D_2}\\) line (\\(\\lambda_0 = 588.995\\ \\mathrm{nm}\\)), calculate the exact integer Littrow order \\(m_0\\), the exact Littrow blaze wavelength \\(\\lambda_{\\mathrm{Lit}}(m_0)\\) (in \\(\\mathrm{nm}\\)), the collimated beam diameter \\(D_{\\mathrm{col}}\\) (in \\(\\mathrm{mm}\\)), and the diffraction-limited resolving power \\(R_{\\mathrm{diff}}\\) at \\(\\lambda_{\\mathrm{Lit}}(m_0)\\). <em>(1.0 point)</em></li>
    </ol>
</div>

<div class="task-box" style="border-left-color: var(--accent-rose);">
    <div class="task-box-header">
        <span>Part II — Étendue Conservation, Slit-Limited Resolution &amp; Detector Sampling</span>
        <span class="task-pts">3.0 Points</span>
    </div>
    <p style="font-size: 0.92rem; color: var(--text-main); margin-bottom: 10px;">
        On a ground-based telescope of aperture \\(D_{\\mathrm{tel}}\\) feeding an entrance slit of angular width \\(\\phi_s\\) on the sky, the spectral resolution is normally limited by the projected geometric width of the slit rather than by grating diffraction.
    </p>
    <ol type="a" style="padding-left: 20px; line-height: 1.85; font-size: 0.92rem;">
        <li>Conservation of optical étendue (Lagrange invariant) between telescope aperture and collimator implies \\(D_{\\mathrm{tel}}\\,\\phi_s = D_{\\mathrm{col}}\\,\\Delta\\alpha\\), where \\(\\Delta\\alpha\\) is the angular width of the entrance slit as seen from the collimator. Differentiating the grating equation at fixed \\(\\lambda\\) gives the anamorphic relation \\(\\cos\\alpha\\,\\Delta\\alpha = -\\cos\\beta\\,\\Delta\\beta\\). Combining this with your Littrow dispersion from Part I(a), derive the fundamental <strong>slit-limited spectrograph scaling law</strong>:
        $$ R_{\\mathrm{slit}} = \\frac{\\lambda}{\\Delta\\lambda_{\\mathrm{slit}}} = \\frac{2 D_{\\mathrm{col}}\\tan\\theta_B}{D_{\\mathrm{tel}}\\,\\phi_s} = \\frac{2 W \\sin\\theta_B}{D_{\\mathrm{tel}}\\,\\phi_s}. $$
        Comment briefly on why building high-resolution spectrographs for \\(30\\text{–}40\\ \\mathrm{m}\\) Extremely Large Telescopes requires adaptive optics or image slicers. <em>(1.5 points)</em></li>
        <li>Couple the R4 echelle of Part I(c) to a \\(D_{\\mathrm{tel}} = 3.60\\ \\mathrm{m}\\) telescope with an effective entrance slit width \\(\\phi_s = 0.50''\\). Compute the slit-limited resolving power \\(R_{\\mathrm{slit}}\\), the spectral velocity resolution element \\(\\Delta v_{\\mathrm{res}} = c / R_{\\mathrm{slit}}\\) (in \\(\\mathrm{km\\,s^{-1}}\\)), and the camera focal length \\(f_{\\mathrm{cam}}\\) (in \\(\\mathrm{mm}\\)) required so that the projected slit width spans exactly \\(n_{\\mathrm{px}} = 3.0\\) pixels on a CCD with pixel pitch \\(p = 15.0\\ \\mu\\mathrm{m}\\). <em>(1.5 points)</em></li>
    </ol>
</div>

<div class="task-box" style="border-left-color: var(--accent-gold);">
    <div class="task-box-header">
        <span>Part III — Free Spectral Range, Cross-Dispersion &amp; Photon-Noise Radial-Velocity Floor</span>
        <span class="task-pts">3.5 Points</span>
    </div>
    <p style="font-size: 0.92rem; color: var(--text-main); margin-bottom: 10px;">
        Because adjacent high orders diffract onto the same exit angle \\(\\beta\\), a low-order <strong>cross-disperser</strong> grating separates them vertically on the 2D detector before stellar absorption lines are centroided for radial-velocity measurement.
    </p>
    <ol type="a" style="padding-left: 20px; line-height: 1.85; font-size: 0.92rem;">
        <li>Define the <strong>free spectral range (FSR)</strong> \\(\\Delta\\lambda_{\\mathrm{FSR}}\\) of order \\(m\\) as the wavelength separation between \\(\\lambda\\) in order \\(m\\) and the shorter wavelength \\(\\lambda - \\Delta\\lambda_{\\mathrm{FSR}}\\) in order \\(m + 1\\) that lands at the exact same diffraction angle \\(\\beta\\). Show that \\(\\Delta\\lambda_{\\mathrm{FSR}} = \\dfrac{\\lambda}{m + 1}\\) and compute \\(\\Delta\\lambda_{\\mathrm{FSR}}\\) (in \\(\\mathrm{nm}\\)) and the corresponding angular span \\(\\Delta\\beta_{\\mathrm{FSR}} \\simeq \\left(\\dfrac{d\\beta}{d\\lambda}\\right)\\Delta\\lambda_{\\mathrm{FSR}}\\) (in degrees) for order \\(m_0 = 104\\) at \\(\\lambda_{\\mathrm{Lit}}(104)\\). <em>(1.0 point)</em></li>
        <li>A cross-dispersing reflection grating of groove density \\(\\sigma_{\\mathrm{cd}} = 300\\ \\mathrm{lines\\,mm^{-1}}\\) operates in first order (\\(m_{\\mathrm{cd}} = 1\\)) near normal exit (\\(\\cos\\beta_{\\mathrm{cd}} \\approx 1\\)) perpendicular to the echelle dispersion axis. Using your camera focal length \\(f_{\\mathrm{cam}}\\) from Part II(b), compute the vertical spatial separation \\(\\Delta y_{\\mathrm{ord}}\\) (in \\(\\mu\\mathrm{m}\\) and pixels) on the CCD between orders \\(m_0 = 104\\) and \\(m_0 + 1 = 105\\) at the blaze angle. <em>(1.0 point)</em></li>
        <li>Model a single isolated stellar absorption line in velocity space as a Gaussian profile \\(n(v) = n_c\\left[1 - d_0\\,e^{-v^2/(2\\sigma_0^2)}\\right]\\), where \\(n_c\\) is the continuum photon density per unit velocity, \\(d_0\\) is the fractional line depth, and \\(\\mathrm{FWHM} = 2\\sqrt{2\\ln 2}\\,\\sigma_0\\). In the continuum-noise-dominated (shallow-line, \\(d_0 \\ll 1\\)) limit, the Cramér–Rao photon-noise radial-velocity variance is set by the Fisher information integral
        $$ \\frac{1}{\\sigma_v^2} = \\mathcal{I}(v) = \\int_{-\\infty}^{\\infty} \\frac{1}{n_c}\\left(\\frac{\\partial n}{\\partial v}\\right)^2 dv. $$
        Evaluating this integral (given \\(\\int_{-\\infty}^{\\infty} x^2 e^{-x^2}\\,dx = \\dfrac{\\sqrt{\\pi}}{2}\\)) and letting \\(N_{\\mathrm{FWHM}} = n_c\\,\\mathrm{FWHM}\\) be the continuum photon count per line FWHM (so \\(\\mathrm{SNR}_{\\mathrm{res}} = \\sqrt{N_{\\mathrm{FWHM}}}\\)), derive the Bouchy–Pepe–Queloz scaling formula
        $$ \\sigma_v = \\frac{1}{(\\pi \\cdot 2\\ln 2)^{1/4}}\\,\\frac{\\mathrm{FWHM}}{d_0\\,\\mathrm{SNR}_{\\mathrm{res}}} \\approx 0.692\\,\\frac{\\mathrm{FWHM}}{d_0\\,\\mathrm{SNR}_{\\mathrm{res}}}. $$
        Compute \\(\\sigma_v\\) (in \\(\\mathrm{m\\,s^{-1}}\\)) for a single solar Fe I line of observed \\(\\mathrm{FWHM} = 5.50\\ \\mathrm{km\\,s^{-1}}\\), depth \\(d_0 = 0.30\\), and \\(\\mathrm{SNR}_{\\mathrm{res}} = 100\\), and determine the combined radial-velocity precision when \\(N_{\\mathrm{lines}} = 2000\\) equivalent independent lines are cross-correlated simultaneously. <em>(1.5 points)</em></li>
    </ol>
</div>
<p><strong>Constants:</strong> \\(c = 2.99792 \\times 10^8\\ \\mathrm{m\\,s^{-1}}\\), \\(1'' = 4.84814 \\times 10^{-6}\\ \\mathrm{rad}\\).</p>`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 16px;">Concept: Reflection echelle grating equation and Littrow autocollimation, optical étendue (Lagrange invariant) resolution scaling, cross-dispersed free spectral range, and Cramér–Rao Fisher information radial-velocity precision.</p>

<img src="assets/img/figures/rotations/potw_2026_w11_sol.svg" alt="Cross-dispersed 2D echellogram around order m=104 and Gaussian absorption line Fisher information RV weight" class="user-diagram" onclick="window.openImageModal(this)">

<h4>Part I — Generalized Grating Equation, Littrow Blaze &amp; Diffraction-Limited Resolving Power (3.5 Points)</h4>

<p><strong>I(a) Grating Equation, Angular Dispersion &amp; Littrow Identity [1.5 pts]:</strong></p>
<p>When incident and diffracted rays lie on the same side of the grating normal, the optical path differences before and after reflection add constructively:</p>
<p>$$ \\mathbf{d(\\sin\\alpha + \\sin\\beta) = m\\lambda} \\quad [0.5\\text{ pts}] $$</p>
<p>Differentiating with respect to \\(\\lambda\\) at fixed incidence angle \\(\\alpha\\) yields \\(d\\cos\\beta\\,\\frac{d\\beta}{d\\lambda} = m\\), hence the angular dispersion:</p>
<p>$$ \\frac{d\\beta}{d\\lambda} = \\frac{m}{d\\cos\\beta} \\quad [0.5\\text{ pts}] $$</p>
<p>In the Littrow configuration (\\(\\alpha = \\beta = \\theta_B\\)), the grating equation becomes \\(2d\\sin\\theta_B = m\\lambda \\implies m/d = 2\\sin\\theta_B / \\lambda\\). Substituting into \\(d\\beta / d\\lambda\\) cancels \\(d\\) and \\(m\\) completely:</p>
<p>$$ \\left.\\frac{d\\beta}{d\\lambda}\\right|_{\\mathrm{Lit}} = \\frac{2\\sin\\theta_B}{\\lambda\\cos\\theta_B} = \\mathbf{\\frac{2\\tan\\theta_B}{\\lambda}} \\quad [0.5\\text{ pts}] $$</p>

<p><strong>I(b) Diffraction-Limited Resolving Power &amp; Maximum OPD [1.0 pt]:</strong></p>
<p>Substituting \\(N = W/d\\) and \\(m = (2d\\sin\\theta_B)/\\lambda\\) into \\(R_{\\mathrm{diff}} = m N\\), and using \\(W = D_{\\mathrm{col}}/\\cos\\theta_B\\):</p>
<p>$$ R_{\\mathrm{diff}} = m N = \\left(\\frac{2d\\sin\\theta_B}{\\lambda}\\right)\\left(\\frac{W}{d}\\right) = \\mathbf{\\frac{2 W \\sin\\theta_B}{\\lambda} = \\frac{2 D_{\\mathrm{col}}\\tan\\theta_B}{\\lambda}} \\quad [0.5\\text{ pts}] $$</p>
<p>Physically, the edge-to-edge optical path difference between rays striking opposite ends of the grating of ruled width \\(W\\) at Littrow incidence/diffraction is \\(\\mathrm{OPD}_{\\max} = W(\\sin\\theta_B + \\sin\\theta_B) = 2 W\\sin\\theta_B\\). Thus \\(R_{\\mathrm{diff}} = \\mathrm{OPD}_{\\max}/\\lambda\\): the resolving power counts the total number of wavelengths of path delay spanned across the wavefront, which is why steep blaze angles (\\(\\theta_B \\to 76^\\circ\\), \\(\\tan\\theta_B = 4\\)) pack huge resolving power into a compact beam diameter. <em>[0.5 pts]</em></p>

<p><strong>I(c) R4 Echelle Parameters at \\(\\mathrm{Na\\ D_2}\\) [1.0 pt]:</strong></p>
<p>With \\(\\tan\\theta_B = 4.00\\), we have \\(\\theta_B = \\arctan(4) = 75.96^\\circ\\), \\(\\sin\\theta_B = 4/\\sqrt{17} = 0.97014\\), \\(\\cos\\theta_B = 1/\\sqrt{17} = 0.24254\\), and groove spacing \\(d = 1 / (31.6 \\times 10^3\\ \\mathrm{m^{-1}}) = 31.646\\ \\mu\\mathrm{m}\\). Evaluating the continuous Littrow order at \\(\\lambda_0 = 588.995\\ \\mathrm{nm}\\):</p>
<p>$$ m = \\frac{2 d \\sin\\theta_B}{\\lambda_0} = \\frac{2(31.6456 \\times 10^{-6})(0.970143)}{588.995 \\times 10^{-9}} = 104.25 \\implies \\mathbf{m_0 = 104} \\quad [0.25\\text{ pts}] $$</p>
<p>The exact Littrow blaze wavelength of order \\(m_0 = 104\\), collimated beam diameter, and diffraction-limited resolving power are:</p>
<p>$$ \\lambda_{\\mathrm{Lit}}(104) = \\frac{2 d \\sin\\theta_B}{104} = \\mathbf{590.40\\ \\mathrm{nm}}, \\qquad D_{\\mathrm{col}} = W\\cos\\theta_B = (400\\ \\mathrm{mm})(0.24254) = \\mathbf{97.0\\ \\mathrm{mm}} \\quad [0.5\\text{ pts}] $$</p>
<p>$$ R_{\\mathrm{diff}} = m_0 N = 104 \\times (400\\ \\mathrm{mm} \\times 31.6\\ \\mathrm{mm^{-1}}) = 104 \\times 12{,}640 = \\mathbf{1.315 \\times 10^6} \\quad [0.25\\text{ pts}] $$</p>

<hr style="border:none; border-top:1px solid var(--border-subtle); margin:16px 0;">

<h4>Part II — Étendue Conservation, Slit-Limited Resolution &amp; Detector Sampling (3.0 Points)</h4>

<p><strong>II(a) Slit-Limited Spectrograph Scaling Law [1.5 pts]:</strong></p>
<p>At Littrow geometry (\\(\\alpha = \\beta = \\theta_B\\)), the anamorphic magnification factor is unity: \\(|\\Delta\\beta| = \\frac{\\cos\\alpha}{\\cos\\beta}\\,\\Delta\\alpha = \\Delta\\alpha\\). By étendue conservation, \\(\\Delta\\alpha = (D_{\\mathrm{tel}} / D_{\\mathrm{col}})\\,\\phi_s\\). Converting the projected slit angular width \\(\\Delta\\beta\\) into a spectral resolution element \\(\\Delta\\lambda_{\\mathrm{slit}}\\) via the Littrow angular dispersion \\(d\\beta / d\\lambda = 2\\tan\\theta_B / \\lambda\\):</p>
<p>$$ \\Delta\\lambda_{\\mathrm{slit}} = \\frac{\\Delta\\beta}{d\\beta / d\\lambda} = \\frac{(D_{\\mathrm{tel}}/D_{\\mathrm{col}})\\,\\phi_s}{2\\tan\\theta_B / \\lambda} \\implies \\mathbf{R_{\\mathrm{slit}} = \\frac{\\lambda}{\\Delta\\lambda_{\\mathrm{slit}}} = \\frac{2 D_{\\mathrm{col}}\\tan\\theta_B}{D_{\\mathrm{tel}}\\,\\phi_s} = \\frac{2 W\\sin\\theta_B}{D_{\\mathrm{tel}}\\,\\phi_s}} \\quad [1.0\\text{ pt}] $$</p>
<p>Because \\(R_{\\mathrm{slit}}\\,\\phi_s \\propto D_{\\mathrm{col}} / D_{\\mathrm{tel}}\\) at fixed seeing \\(\\phi_s\\), scaling a telescope aperture up by \\(10\\times\\) (to a \\(30\\text{–}40\\ \\mathrm{m}\\) ELT) would force an impractical \\(10\\times\\) larger collimated beam and meter-scale monolithic gratings unless the effective slit width \\(\\phi_s\\) is shrunk via <strong>adaptive optics</strong> (approaching the diffraction limit \\(\\phi_s \\sim \\lambda/D_{\\mathrm{tel}}\\), where \\(D_{\\mathrm{tel}}\\) cancels!) or optical <strong>image slicers</strong>. <em>[0.5 pts]</em></p>

<p><strong>II(b) Resolving Power, Velocity Element &amp; Camera Focal Length [1.5 pts]:</strong></p>
<p>With \\(D_{\\mathrm{tel}} = 3.60\\ \\mathrm{m}\\), \\(\\phi_s = 0.50'' = 2.4241 \\times 10^{-6}\\ \\mathrm{rad}\\), and \\(W\\sin\\theta_B = (0.400\\ \\mathrm{m})(0.970143) = 0.38806\\ \\mathrm{m}\\):</p>
<p>$$ R_{\\mathrm{slit}} = \\frac{2(0.38806)}{(3.60)(2.4241 \\times 10^{-6})} = \\mathbf{88{,}900} \\quad (8.894 \\times 10^4) \\quad [0.5\\text{ pts}] $$</p>
<p>$$ \\Delta v_{\\mathrm{res}} = \\frac{c}{R_{\\mathrm{slit}}} = \\frac{2.99792 \\times 10^5\\ \\mathrm{km\\,s^{-1}}}{88{,}936} = \\mathbf{3.37\\ \\mathrm{km\\,s^{-1}}} \\quad [0.5\\text{ pts}] $$</p>
<p>The angular slit width at the collimator (and equally at the camera in Littrow mode) is \\(\\Delta\\beta = \\Delta\\alpha = (D_{\\mathrm{tel}} / D_{\\mathrm{col}})\\,\\phi_s = (3.60 / 0.097014)(2.4241 \\times 10^{-6}) = 8.9951 \\times 10^{-5}\\ \\mathrm{rad}\\). Requiring the projected slit width \\(f_{\\mathrm{cam}}\\,\\Delta\\beta\\) to equal \\(n_{\\mathrm{px}}\\,p = 3.0 \\times 15.0\\ \\mu\\mathrm{m} = 45.0\\ \\mu\\mathrm{m}\\):</p>
<p>$$ f_{\\mathrm{cam}} = \\frac{n_{\\mathrm{px}}\\,p}{\\Delta\\beta} = \\frac{45.0 \\times 10^{-6}\\ \\mathrm{m}}{8.9951 \\times 10^{-5}\\ \\mathrm{rad}} = 0.5003\\ \\mathrm{m} = \\mathbf{500\\ \\mathrm{mm}} \\quad (f/5.16\\text{ camera}) \\quad [0.5\\text{ pts}] $$</p>

<hr style="border:none; border-top:1px solid var(--border-subtle); margin:16px 0;">

<h4>Part III — Free Spectral Range, Cross-Dispersion &amp; Photon-Noise Radial-Velocity Floor (3.5 Points)</h4>

<p><strong>III(a) Free Spectral Range &amp; Angular Span [1.0 pt]:</strong></p>
<p>Order \\(m\\) at wavelength \\(\\lambda\\) and order \\(m + 1\\) at wavelength \\(\\lambda' = \\lambda - \\Delta\\lambda_{\\mathrm{FSR}}\\) diffract to the same angle \\(\\beta\\) when \\(m\\lambda = (m + 1)(\\lambda - \\Delta\\lambda_{\\mathrm{FSR}})\\), yielding:</p>
<p>$$ \\mathbf{\\Delta\\lambda_{\\mathrm{FSR}} = \\frac{\\lambda}{m + 1}} \\implies \\Delta\\lambda_{\\mathrm{FSR}}(104) = \\frac{590.40\\ \\mathrm{nm}}{105} = \\mathbf{5.62\\ \\mathrm{nm}} \\quad [0.5\\text{ pts}] $$</p>
<p>Multiplying by the Littrow angular dispersion \\(d\\beta / d\\lambda = m_0 / (d\\cos\\theta_B)\\):</p>
<p>$$ \\Delta\\beta_{\\mathrm{FSR}} = \\frac{m_0}{d\\cos\\theta_B}\\,\\Delta\\lambda_{\\mathrm{FSR}} = \\frac{104}{(31.646\\ \\mu\\mathrm{m})(0.24254)}\\,(5.6228\\ \\mathrm{nm}) = 0.07618\\ \\mathrm{rad} = \\mathbf{4.36^\\circ} \\quad (4.41^\\circ\\text{ using } \\lambda / (d\\cos\\theta_B)) \\quad [0.5\\text{ pts}] $$</p>

<p><strong>III(b) Cross-Disperser Vertical Order Separation [1.0 pt]:</strong></p>
<p>At the blaze angle, adjacent orders \\(m_0 = 104\\) and \\(m_0 + 1 = 105\\) differ in wavelength by exactly \\(\\Delta\\lambda_{\\mathrm{FSR}} = 5.6228\\ \\mathrm{nm}\\). The first-order cross-disperser (\\(m_{\\mathrm{cd}} = 1\\), \\(\\cos\\beta_{\\mathrm{cd}} \\approx 1\\)) introduces an orthogonal angular separation \\(\\Delta\\beta_{\\mathrm{cd}} = m_{\\mathrm{cd}}\\,\\sigma_{\\mathrm{cd}}\\,\\Delta\\lambda_{\\mathrm{FSR}}\\), producing a detector spacing:</p>
<p>$$ \\Delta y_{\\mathrm{ord}} = f_{\\mathrm{cam}}\\,m_{\\mathrm{cd}}\\,\\sigma_{\\mathrm{cd}}\\,\\Delta\\lambda_{\\mathrm{FSR}} = (0.50027\\ \\mathrm{m})(1)(300 \\times 10^3\\ \\mathrm{m^{-1}})(5.6228 \\times 10^{-9}\\ \\mathrm{m}) = \\mathbf{844\\ \\mu\\mathrm{m}} = \\mathbf{56.3\\ \\mathrm{pixels}} \\quad [1.0\\text{ pt}] $$</p>
<p><em>(A 56-pixel vertical gap cleanly separates adjacent orders with ample room for simultaneous sky and thorium–argon calibration fibers.)</em></p>

<p><strong>III(c) Cramér–Rao Photon-Noise Radial-Velocity Precision [1.5 pts]:</strong></p>
<p>Differentiating \\(n(v) = n_c\\left[1 - d_0 e^{-v^2/(2\\sigma_0^2)}\\right]\\) with respect to \\(v\\) gives \\(\\dfrac{\\partial n}{\\partial v} = n_c d_0\\,\\dfrac{v}{\\sigma_0^2}\\,e^{-v^2/(2\\sigma_0^2)}\\). Substituting into the Fisher information integral and changing variables to \\(x = v / \\sigma_0\\):</p>
<p>$$ \\mathcal{I}(v) = \\int_{-\\infty}^{\\infty} \\frac{1}{n_c}\\left(n_c d_0\\,\\frac{v}{\\sigma_0^2}\\,e^{-v^2/(2\\sigma_0^2)}\\right)^2 dv = \\frac{n_c d_0^2}{\\sigma_0} \\int_{-\\infty}^{\\infty} x^2 e^{-x^2}\\,dx = \\frac{\\sqrt{\\pi}}{2}\\,\\frac{n_c d_0^2}{\\sigma_0} \\quad [0.5\\text{ pts}] $$</p>
<p>Writing \\(n_c = N_{\\mathrm{FWHM}} / \\mathrm{FWHM}\\) and \\(\\sigma_0 = \\mathrm{FWHM} / (2\\sqrt{2\\ln 2})\\), we obtain \\(\\mathcal{I}(v) = \\sqrt{\\pi \\cdot 2\\ln 2}\\,\\dfrac{d_0^2\\,N_{\\mathrm{FWHM}}}{\\mathrm{FWHM}^2}\\). Taking \\(\\sigma_v = \\mathcal{I}^{-1/2}\\) with \\(\\mathrm{SNR}_{\\mathrm{res}} = \\sqrt{N_{\\mathrm{FWHM}}}\\):</p>
<p>$$ \\mathbf{\\sigma_v = \\frac{1}{(\\pi \\cdot 2\\ln 2)^{1/4}}\\,\\frac{\\mathrm{FWHM}}{d_0\\,\\mathrm{SNR}_{\\mathrm{res}}} = 0.6922\\,\\frac{\\mathrm{FWHM}}{d_0\\,\\mathrm{SNR}_{\\mathrm{res}}}} \\quad [0.5\\text{ pts}] $$</p>
<p>Evaluating for \\(\\mathrm{FWHM} = 5500\\ \\mathrm{m\\,s^{-1}}\\), \\(d_0 = 0.30\\), and \\(\\mathrm{SNR}_{\\mathrm{res}} = 100\\):</p>
<ul style="padding-left: 20px; line-height: 1.8;">
    <li><strong>Single absorption line:</strong> \\(\\sigma_{v,1} = 0.6922\\,\\dfrac{5500}{(0.30)(100)} = \\mathbf{127\\ \\mathrm{m\\,s^{-1}}}\\).</li>
    <li><strong>Combining \\(N_{\\mathrm{lines}} = 2000\\) independent lines:</strong> Fisher informations add linearly (\\(\\sigma_{v,\\mathrm{tot}} = \\sigma_{v,1} / \\sqrt{N_{\\mathrm{lines}}}\\)), giving
    $$ \\sigma_{v,\\mathrm{tot}} = \\frac{126.9\\ \\mathrm{m\\,s^{-1}}}{\\sqrt{2000}} = \\mathbf{2.84\\ \\mathrm{m\\,s^{-1}}} \\quad [0.5\\text{ pts}] $$</li>
</ul>`
    },

    // Week 12 — 2027-W01 (04.01.2027 – 10.01.2027)
    "2027-W01": {
        type: "potw",
        isoWeek: "2027-W01",
        startDate: "2027-01-04",
        endDate: "2027-01-10",
        monthKey: "2027-01",
        uniqueId: "potw_2027_w12",
        weekNumber: 12,
        scheduledDate: "04.01.2027 – 10.01.2027",
        points: 10.0,
        title: "Rankine–Hugoniot Shocks, the Thin-Shell Sedov–Taylor Blast Wave, and Radiative Supernova Remnants",
        author: "Matei",
        module: "T6 · Interstellar Medium & Gas Dynamics",
        difficultyClass: "hard",
        difficultyText: "7.6 / 10.0",
        description: `<p>When a massive star explodes as a core-collapse supernova, it injects \\(E_0 \\sim 10^{44}\\ \\mathrm{J}\\) of kinetic energy into the surrounding interstellar medium (ISM), driving a supersonic blast wave that heats ambient gas to X-ray temperatures, sweeps up hundreds of solar masses of interstellar matter, and ultimately deposits turbulent momentum across tens of parsecs before merging into the galactic disk.</p>
<p>In this problem, you will derive the Rankine–Hugoniot strong-shock jump conditions from conservation laws, construct an exact closed-form thin-shell solution for the adiabatic Sedov–Taylor phase, and calculate the radiative cooling transition and snowplow momentum budget of a canonical supernova remnant.</p>

<img src="assets/img/figures/rotations/potw_2027_w12_desc.svg" alt="Spherical thin-shell supernova blast wave and 1D steady Rankine-Hugoniot shock jump geometry" class="user-diagram" onclick="window.openImageModal(this)">

<div class="task-box" style="margin-top: 16px; border-left-color: var(--accent-blue);">
    <div class="task-box-header">
        <span>Part I — Rankine–Hugoniot Jump Conditions &amp; Strong-Shock Thermalization</span>
        <span class="task-pts">3.5 Points</span>
    </div>
    <p style="font-size: 0.92rem; color: var(--text-main); margin-bottom: 10px;">
        Transform to the rest frame of a steady, planar, adiabatic shock moving at speed \\(v_s\\) into stationary cold ideal gas of adiabatic index \\(\\gamma = 5/3\\), density \\(\\rho_1\\), pressure \\(P_1\\), and upstream sound speed \\(c_{s,1} = \\sqrt{\\gamma P_1 / \\rho_1}\\). In the shock frame, gas enters at \\(v_1 = v_s\\) (Mach number \\(\\mathcal{M}_1 = v_1 / c_{s,1}\\)) and exits downstream with \\((\\rho_2, P_2, v_2, T_2)\\).
    </p>
    <ol type="a" style="padding-left: 20px; line-height: 1.85; font-size: 0.92rem;">
        <li>Write the three 1D steady-state Rankine–Hugoniot conservation laws for mass flux, momentum flux, and specific enthalpy plus kinetic energy flux across the shock. Eliminating \\(P_2\\) and \\(v_2\\), prove the exact density compression ratio
        $$ \\frac{\\rho_2}{\\rho_1} = \\frac{(\\gamma + 1)\\,\\mathcal{M}_1^2}{(\\gamma - 1)\\,\\mathcal{M}_1^2 + 2}, $$
        and evaluate the strong-shock limit (\\(\\mathcal{M}_1 \\gg 1\\)) for \\(\\gamma = 5/3\\). <em>(1.5 points)</em></li>
        <li>In the strong-shock limit (\\(P_1 \\to 0\\), \\(\\gamma = 5/3\\)), derive the downstream pressure \\(P_2\\), the lab-frame post-shock gas velocity \\(u_2 = v_s - v_2\\), and the post-shock temperature \\(T_2\\) in terms of \\(\\rho_1, v_s\\), and mean molecular weight \\(\\mu\\). Show explicitly that the specific bulk kinetic energy \\(\\frac{1}{2}u_2^2\\) equals the specific internal thermal energy \\(e_{\\mathrm{th},2} = \\frac{P_2}{(\\gamma - 1)\\rho_2}\\) (an exact 50/50 equipartition behind the shock). <em>(1.0 point)</em></li>
        <li>Model the ambient ISM as cosmic-abundance gas with hydrogen number density \\(n_H = 1.00\\ \\mathrm{cm^{-3}}\\) and helium fraction \\(n_{\\mathrm{He}} / n_H = 0.10\\) (so mass density \\(\\rho_0 = 1.40\\,m_p n_H\\)). Behind the strong shock, H and He are fully ionized (\\(n_e = 1.20\\,n_H\\), \\(n_{\\mathrm{tot}} = 2.30\\,n_H\\), hence \\(\\mu = 1.40/2.30 = 0.6087\\)). For a young remnant shock at \\(v_s = 3000\\ \\mathrm{km\\,s^{-1}}\\), compute \\(P_2\\) (in \\(\\mathrm{Pa}\\)) and \\(T_2\\) (in \\(\\mathrm{K}\\) and \\(\\mathrm{keV}\\) via \\(k_B T_2\\)). <em>(1.0 point)</em></li>
    </ol>
</div>

<div class="task-box" style="border-left-color: var(--accent-rose);">
    <div class="task-box-header">
        <span>Part II — Thin-Shell Kompaneets–Sedov–Taylor Derivation &amp; Adiabatic Expansion</span>
        <span class="task-pts">3.0 Points</span>
    </div>
    <p style="font-size: 0.92rem; color: var(--text-main); margin-bottom: 10px;">
        During the adiabatic Sedov–Taylor phase (after swept ISM mass exceeds the ejecta mass \\(M_{\\mathrm{ej}}\\), while radiative cooling remains negligible), total energy \\(E_0\\) is conserved. Because the shock compresses gas by a factor of \\(4\\), adopt the <strong>thin-shell approximation</strong>: all swept ISM mass \\(M(R) = \\frac{4}{3}\\pi\\rho_0 R^3\\) resides in a thin shell just behind \\(R(t)\\) moving at the post-shock lab speed \\(u = \\frac{2}{\\gamma + 1}\\dot{R}\\), pushed outward by a hot low-density interior cavity of uniform pressure \\(P_c\\).
    </p>
    <ol type="a" style="padding-left: 20px; line-height: 1.85; font-size: 0.92rem;">
        <li>Assume the self-similar expansion law \\(R(t) = \\xi_0 (E_0 / \\rho_0)^{1/5}\\,t^{2/5}\\). Applying the radial momentum equation of the swept shell, \\(\\dfrac{d}{dt}(M u) = 4\\pi R^2 P_c\\), prove that the interior cavity pressure equals exactly half the immediate post-shock pressure: \\(P_c = \\frac{1}{2}P_2 = \\dfrac{\\rho_0 \\dot{R}^2}{\\gamma + 1}\\). Computing \\(E_{\\mathrm{kin}} = \\frac{1}{2}Mu^2\\) and \\(E_{\\mathrm{th}} = \\dfrac{P_c}{\\gamma - 1}\\left(\\frac{4}{3}\\pi R^3\\right)\\), determine the energy fractions \\(E_{\\mathrm{kin}}/E_0\\) and \\(E_{\\mathrm{th}}/E_0\\) for \\(\\gamma = 5/3\\), and derive the exact closed-form similarity constant
        $$ \\xi_0(\\gamma) = \\left[\\frac{75(\\gamma - 1)(\\gamma + 1)^2}{16\\pi(3\\gamma - 1)}\\right]^{1/5}, $$
        evaluating \\(\\xi_0(5/3)\\) numerically (comparing it to the exact numerical Sedov solution \\(1.152\\)). <em>(1.5 points)</em></li>
        <li>Consider a core-collapse supernova with \\(E_0 = 1.00 \\times 10^{44}\\ \\mathrm{J}\\) and ejecta mass \\(M_{\\mathrm{ej}} = 5.00\\,M_\\odot\\) expanding into the uniform ISM of Part I(c) (\\(n_H = 1.00\\ \\mathrm{cm^{-3}}\\), \\(\\rho_0 = 1.40\\,m_p n_H\\)). Calculate the initial free-expansion speed \\(v_{\\mathrm{ej}} = \\sqrt{2E_0 / M_{\\mathrm{ej}}}\\) (in \\(\\mathrm{km\\,s^{-1}}\\)), the Sedov–Taylor transition radius \\(R_{\\mathrm{ST}}\\) (where swept mass equals \\(M_{\\mathrm{ej}}\\)) and time \\(t_{\\mathrm{ST}} = R_{\\mathrm{ST}} / v_{\\mathrm{ej}}\\), and the remnant radius \\(R\\) (in \\(\\mathrm{pc}\\)), shock speed \\(v_s\\) (in \\(\\mathrm{km\\,s^{-1}}\\)), and post-shock temperature \\(T_2\\) (in \\(\\mathrm{K}\\) and \\(\\mathrm{keV}\\)) at age \\(t = 1000\\ \\mathrm{yr}\\). <em>(1.5 points)</em></li>
    </ol>
</div>

<div class="task-box" style="border-left-color: var(--accent-gold);">
    <div class="task-box-header">
        <span>Part III — Radiative Cooling Transition &amp; Momentum-Conserving Snowplow Phase</span>
        <span class="task-pts">3.5 Points</span>
    </div>
    <p style="font-size: 0.92rem; color: var(--text-main); margin-bottom: 10px;">
        As the remnant decelerates and cools below \\(T_2 \\sim 10^7\\ \\mathrm{K}\\), metal-line emission radiates away thermal energy at volumetric rate \\(\\mathcal{L} = n_{e,2}\\,n_{H,2}\\,\\Lambda(T_2)\\), approximated by Kahn's law \\(\\Lambda(T) = \\Lambda_0\\,(T / 10^6\\ \\mathrm{K})^{-1/2}\\) with \\(\\Lambda_0 = 1.30 \\times 10^{-35}\\ \\mathrm{W\\,m^3}\\).
    </p>
    <ol type="a" style="padding-left: 20px; line-height: 1.85; font-size: 0.92rem;">
        <li>The adiabatic Sedov–Taylor phase ends when the post-shock isobaric radiative cooling time \\(t_{\\mathrm{cool}} = \\dfrac{\\frac{5}{2}n_{\\mathrm{tot},2}\\,k_B T_2}{n_{e,2}\\,n_{H,2}\\,\\Lambda(T_2)}\\) (with strong-shock density jump \\(n_{H,2} = 4 n_H\\), \\(n_{e,2} = 1.20\\,n_{H,2}\\), \\(n_{\\mathrm{tot},2} = 2.30\\,n_{H,2}\\)) drops to match the remnant age \\(t\\). Prove that the radiative transition time scales as \\(t_{\\mathrm{rad}} \\propto E_0^{3/14}\\,n_H^{-4/7}\\), and compute \\(t_{\\mathrm{rad}}\\) (in \\(\\mathrm{kyr}\\)), \\(R_{\\mathrm{rad}}\\) (in \\(\\mathrm{pc}\\)), \\(v_{s,\\mathrm{rad}}\\) (in \\(\\mathrm{km\\,s^{-1}}\\)), and \\(T_{2,\\mathrm{rad}}\\) (in \\(\\mathrm{K}\\)). <em>(1.5 points)</em></li>
        <li>Once radiative cooling drains the cavity pressure (\\(P_c \\to 0\\)), the cold dense shell coasts into the ambient ISM by conserving radial momentum: \\(M(R)\\dot{R} = p_{\\mathrm{rad}} = M(R_{\\mathrm{rad}})\\,u_{\\mathrm{rad}}\\), where \\(u_{\\mathrm{rad}} = \\frac{3}{4}v_{s,\\mathrm{rad}}\\) is the shell speed at \\(t_{\\mathrm{rad}}\\). Integrate this equation to prove the Oort snowplow law
        $$ R(t) = R_{\\mathrm{rad}}\\left[1 + 4\\,\\frac{u_{\\mathrm{rad}}}{R_{\\mathrm{rad}}}(t - t_{\\mathrm{rad}})\\right]^{1/4}. $$
        Compute the total radial momentum \\(p_{\\mathrm{rad}}\\) injected into the ISM (in \\(M_\\odot\\,\\mathrm{km\\,s^{-1}}\\)), the merge radius \\(R_{\\mathrm{merge}}\\) (in \\(\\mathrm{pc}\\)) and total lifetime \\(t_{\\mathrm{merge}}\\) (in \\(\\mathrm{Myr}\\)) when the shell decelerates to the ambient turbulent sound speed \\(c_s = 10.0\\ \\mathrm{km\\,s^{-1}}\\), and the percentage of the supernova's initial explosion energy \\(E_0\\) that has been radiated away by \\(t_{\\mathrm{merge}}\\). <em>(2.0 points)</em></li>
    </ol>
</div>
<p><strong>Constants:</strong> \\(k_B = 1.38065 \\times 10^{-23}\\ \\mathrm{J\\,K^{-1}}\\), \\(m_p = 1.67262 \\times 10^{-27}\\ \\mathrm{kg}\\), \\(M_\\odot = 1.98847 \\times 10^{30}\\ \\mathrm{kg}\\), \\(1\\ \\mathrm{keV} = 1.60218 \\times 10^{-16}\\ \\mathrm{J}\\), \\(1\\ \\mathrm{pc} = 3.08568 \\times 10^{16}\\ \\mathrm{m}\\), \\(1\\ \\mathrm{yr} = 3.15576 \\times 10^7\\ \\mathrm{s}\\).</p>`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 16px;">Concept: Exact 1D Rankine–Hugoniot strong-shock jumps, closed-form thin-shell Kompaneets–Sedov–Taylor blast wave solution, Kahn-law radiative cooling shell formation, and Oort momentum-conserving snowplow dissipation.</p>

<img src="assets/img/figures/rotations/potw_2027_w12_sol.svg" alt="Three-phase supernova remnant expansion R(t) and Rankine-Hugoniot shock density jump vs Mach number" class="user-diagram" onclick="window.openImageModal(this)">

<h4>Part I — Rankine–Hugoniot Jump Conditions &amp; Strong-Shock Thermalization (3.5 Points)</h4>

<p><strong>I(a) Rankine–Hugoniot Conservation Laws &amp; Compression Ratio [1.5 pts]:</strong></p>
<p>In the 1D steady shock frame, mass flux, momentum flux, and specific total enthalpy (with specific enthalpy \\(w = \\frac{\\gamma}{\\gamma - 1}\\frac{P}{\\rho}\\)) are conserved across the discontinuity:</p>
<p>$$ \\rho_1 v_1 = \\rho_2 v_2, \\qquad P_1 + \\rho_1 v_1^2 = P_2 + \\rho_2 v_2^2, \\qquad \\frac{1}{2}v_1^2 + \\frac{\\gamma}{\\gamma - 1}\\frac{P_1}{\\rho_1} = \\frac{1}{2}v_2^2 + \\frac{\\gamma}{\\gamma - 1}\\frac{P_2}{\\rho_2} \\quad [0.5\\text{ pts}] $$</p>
<p>Define the compression ratio \\(\\chi \\equiv \\rho_2 / \\rho_1 = v_1 / v_2\\), so \\(v_2 = v_1 / \\chi\\). From momentum conservation, \\(P_2 = P_1 + \\rho_1 v_1^2(1 - 1/\\chi)\\). Using \\(P_1 / \\rho_1 = c_{s,1}^2 / \\gamma = v_1^2 / (\\gamma\\mathcal{M}_1^2)\\), divide the energy equation by \\(v_1^2\\):</p>
<p>$$ \\frac{1}{2} + \\frac{1}{(\\gamma - 1)\\mathcal{M}_1^2} = \\frac{1}{2\\chi^2} + \\frac{\\gamma}{\\gamma - 1}\\frac{1}{\\chi}\\left[\\frac{1}{\\gamma\\mathcal{M}_1^2} + 1 - \\frac{1}{\\chi}\\right] $$</p>
<p>Multiplying through by \\(2(\\gamma - 1)\\chi^2\\) and grouping powers of \\(\\chi\\) yields a quadratic with the trivial no-shock root \\(\\chi = 1\\) factored out:</p>
<p>$$ (\\chi - 1)\\left[((\\gamma - 1)\\mathcal{M}_1^2 + 2)\\chi - (\\gamma + 1)\\mathcal{M}_1^2\\right] = 0 \\implies \\mathbf{\\frac{\\rho_2}{\\rho_1} = \\frac{(\\gamma + 1)\\,\\mathcal{M}_1^2}{(\\gamma - 1)\\,\\mathcal{M}_1^2 + 2}} \\quad [0.75\\text{ pts}] $$</p>
<p>In the strong-shock limit (\\(\\mathcal{M}_1 \\to \\infty\\)) for a monatomic gas (\\(\\gamma = 5/3\\)):</p>
<p>$$ \\frac{\\rho_2}{\\rho_1} \\to \\frac{\\gamma + 1}{\\gamma - 1} = \\frac{8/3}{2/3} = \\mathbf{4} \\quad [0.25\\text{ pts}] $$</p>

<p><strong>I(b) Strong-Shock Pressure, Lab Speed, Temperature &amp; 50/50 Equipartition [1.0 pt]:</strong></p>
<p>With \\(\\chi = 4\\) (\\(v_2 = v_s / 4\\)) and \\(P_1 \\to 0\\):</p>
<p>$$ \\mathbf{u_2 = v_s - v_2 = \\frac{3}{4}\\,v_s}, \\qquad \\mathbf{P_2 = \\rho_1 v_s^2\\left(1 - \\frac{1}{4}\\right) = \\frac{3}{4}\\,\\rho_1 v_s^2} \\quad [0.5\\text{ pts}] $$</p>
<p>Applying the ideal gas law \\(P_2 = \\dfrac{\\rho_2 k_B T_2}{\\mu m_p}\\) with \\(\\rho_2 = 4\\rho_1\\):</p>
<p>$$ \\mathbf{T_2 = \\frac{\\mu m_p P_2}{4\\rho_1 k_B} = \\frac{3}{16}\\,\\frac{\\mu m_p}{k_B}\\,v_s^2} \\quad [0.25\\text{ pts}] $$</p>
<p>Comparing the downstream specific bulk kinetic energy and specific internal thermal energy:</p>
<p>$$ \\frac{1}{2}u_2^2 = \\frac{1}{2}\\left(\\frac{3}{4}v_s\\right)^2 = \\frac{9}{32}\\,v_s^2, \\qquad e_{\\mathrm{th},2} = \\frac{P_2}{(\\gamma - 1)\\rho_2} = \\frac{\\frac{3}{4}\\rho_1 v_s^2}{\\frac{2}{3}(4\\rho_1)} = \\frac{9}{32}\\,v_s^2 \\implies \\mathbf{\\frac{1}{2}u_2^2 = e_{\\mathrm{th},2}} \\quad [0.25\\text{ pts}] $$</p>

<p><strong>I(c) Post-Shock Pressure &amp; X-Ray Temperature at \\(v_s = 3000\\ \\mathrm{km\\,s^{-1}}\\) [1.0 pt]:</strong></p>
<p>Converting \\(n_H = 1.00\\ \\mathrm{cm^{-3}} = 1.00 \\times 10^6\\ \\mathrm{m^{-3}}\\), the ambient mass density is \\(\\rho_0 = 1.40\\,m_p n_H = 1.40(1.67262 \\times 10^{-27})(10^6) = 2.3417 \\times 10^{-21}\\ \\mathrm{kg\\,m^{-3}}\\). With \\(v_s = 3.00 \\times 10^6\\ \\mathrm{m\\,s^{-1}}\\) and \\(\\mu = 1.40/2.30 = 0.60870\\):</p>
<p>$$ P_2 = \\frac{3}{4}(2.3417 \\times 10^{-21})(3.00 \\times 10^6)^2 = \\mathbf{1.58 \\times 10^{-8}\\ \\mathrm{Pa}} \\quad [0.5\\text{ pts}] $$</p>
<p>$$ T_2 = \\frac{3}{16}\\,\\frac{(0.60870)(1.67262 \\times 10^{-27})}{1.38065 \\times 10^{-23}}(3.00 \\times 10^6)^2 = \\mathbf{1.24 \\times 10^8\\ \\mathrm{K}}, \\qquad k_B T_2 = \\mathbf{10.7\\ \\mathrm{keV}} \\quad [0.5\\text{ pts}] $$</p>

<hr style="border:none; border-top:1px solid var(--border-subtle); margin:16px 0;">

<h4>Part II — Thin-Shell Kompaneets–Sedov–Taylor Derivation &amp; Adiabatic Expansion (3.0 Points)</h4>

<p><strong>II(a) Exact Thin-Shell Pressure, Energy Partition &amp; Similarity Constant \\(\\xi_0\\) [1.5 pts]:</strong></p>
<p>For \\(R(t) \\propto t^{2/5}\\), we have \\(\\dot{R} = \\frac{2}{5}\\frac{R}{t}\\) and \\(\\ddot{R} = -\\frac{3}{5}\\frac{\\dot{R}}{t} = -\\frac{3}{2}\\frac{\\dot{R}^2}{R}\\). Differentiating the radial momentum \\(M u = \\frac{4}{3}\\pi\\rho_0 \\frac{2}{\\gamma + 1} R^3\\dot{R}\\):</p>
<p>$$ \\frac{d}{dt}(R^3\\dot{R}) = 3R^2\\dot{R}^2 + R^3\\ddot{R} = 3R^2\\dot{R}^2 - \\frac{3}{2}R^2\\dot{R}^2 = \\frac{3}{2}R^2\\dot{R}^2 $$</p>
<p>Equating \\(\\dfrac{d}{dt}(Mu) = 4\\pi R^2 P_c\\) gives:</p>
<p>$$ 4\\pi R^2 P_c = \\frac{8\\pi\\rho_0}{3(\\gamma + 1)}\\left(\\frac{3}{2}R^2\\dot{R}^2\\right) = 4\\pi R^2\\left(\\frac{\\rho_0\\dot{R}^2}{\\gamma + 1}\\right) \\implies \\mathbf{P_c = \\frac{\\rho_0\\dot{R}^2}{\\gamma + 1} = \\frac{1}{2}\\,P_2} \\quad [0.5\\text{ pts}] $$</p>
<p>Evaluating the shell kinetic energy and cavity thermal energy:</p>
<p>$$ E_{\\mathrm{kin}} = \\frac{1}{2}\\left(\\frac{4}{3}\\pi\\rho_0 R^3\\right)\\left(\\frac{2}{\\gamma + 1}\\dot{R}\\right)^2 = \\frac{8\\pi}{3(\\gamma + 1)^2}\\rho_0 R^3\\dot{R}^2, \\qquad E_{\\mathrm{th}} = \\frac{P_c}{\\gamma - 1}\\left(\\frac{4}{3}\\pi R^3\\right) = \\frac{4\\pi}{3(\\gamma^2 - 1)}\\rho_0 R^3\\dot{R}^2 $$</p>
<p>Their ratio is \\(E_{\\mathrm{kin}} / E_{\\mathrm{th}} = \\dfrac{2(\\gamma - 1)}{\\gamma + 1}\\), which for \\(\\gamma = 5/3\\) equals \\(1/2\\), yielding the exact partition \\(\\mathbf{E_{\\mathrm{kin}} / E_0 = 1/3}\\) and \\(\\mathbf{E_{\\mathrm{th}} / E_0 = 2/3}\\). <em>[0.5 pts]</em></p>
<p>Summing \\(E_0 = E_{\\mathrm{kin}} + E_{\\mathrm{th}} = \\dfrac{4\\pi(3\\gamma - 1)}{3(\\gamma - 1)(\\gamma + 1)^2}\\,\\rho_0 R^3\\dot{R}^2\\) and substituting \\(R^3\\dot{R}^2 = \\frac{4}{25}\\xi_0^5 (E_0 / \\rho_0)\\) cancels \\(E_0, \\rho_0\\), and \\(t\\) identically:</p>
<p>$$ \\xi_0(\\gamma) = \\mathbf{\\left[\\frac{75(\\gamma - 1)(\\gamma + 1)^2}{16\\pi(3\\gamma - 1)}\\right]^{1/5}} \\xrightarrow{\\gamma = 5/3} \\left(\\frac{50}{9\\pi}\\right)^{1/5} = \\mathbf{1.121} \\quad (2.7\\%\\text{ below exact } 1.152) \\quad [0.5\\text{ pts}] $$</p>

<p><strong>II(b) Free-Expansion Transition &amp; Young Remnant State at \\(t = 1000\\ \\mathrm{yr}\\) [1.5 pts]:</strong></p>
<p>With \\(M_{\\mathrm{ej}} = 5.00\\,M_\\odot = 9.9424 \\times 10^{30}\\ \\mathrm{kg}\\), \\(E_0 = 1.00 \\times 10^{44}\\ \\mathrm{J}\\), and \\(\\rho_0 = 2.3417 \\times 10^{-21}\\ \\mathrm{kg\\,m^{-3}}\\):</p>
<p>$$ v_{\\mathrm{ej}} = \\sqrt{\\frac{2E_0}{M_{\\mathrm{ej}}}} = \\sqrt{\\frac{2.00 \\times 10^{44}}{9.9424 \\times 10^{30}}} = 4.485 \\times 10^6\\ \\mathrm{m\\,s^{-1}} = \\mathbf{4485\\ \\mathrm{km\\,s^{-1}}} \\quad [0.25\\text{ pts}] $$</p>
<p>$$ R_{\\mathrm{ST}} = \\left(\\frac{3 M_{\\mathrm{ej}}}{4\\pi\\rho_0}\\right)^{1/3} = \\left(\\frac{3(9.9424 \\times 10^{30})}{4\\pi(2.3417 \\times 10^{-21})}\\right)^{1/3} = 1.004 \\times 10^{17}\\ \\mathrm{m} = \\mathbf{3.26\\ \\mathrm{pc}} \\quad [0.25\\text{ pts}] $$</p>
<p>$$ t_{\\mathrm{ST}} = \\frac{R_{\\mathrm{ST}}}{v_{\\mathrm{ej}}} = \\frac{1.0045 \\times 10^{17}}{4.4851 \\times 10^6} = 2.240 \\times 10^{10}\\ \\mathrm{s} = \\mathbf{710\\ \\mathrm{yr}} \\quad [0.25\\text{ pts}] $$</p>
<p>At \\(t = 1000\\ \\mathrm{yr} = 3.15576 \\times 10^{10}\\ \\mathrm{s} \\gt t_{\\mathrm{ST}}\\), applying the Sedov–Taylor solution with \\(\\xi_0 = 1.1208\\) and \\((E_0/\\rho_0)^{1/5} = (4.2704 \\times 10^{64})^{1/5} = 8.4368 \\times 10^{12}\\ \\mathrm{m\\,s^{-2/5}}\\):</p>
<p>$$ R(1000\\ \\mathrm{yr}) = (1.1208)(8.4368 \\times 10^{12})(3.15576 \\times 10^{10})^{2/5} = 1.497 \\times 10^{17}\\ \\mathrm{m} = \\mathbf{4.85\\ \\mathrm{pc}} \\quad [0.25\\text{ pts}] $$</p>
<p>$$ v_s = \\frac{2}{5}\\frac{R}{t} = \\frac{0.4(1.4972 \\times 10^{17})}{3.15576 \\times 10^{10}} = \\mathbf{1898\\ \\mathrm{km\\,s^{-1}}}, \\qquad T_2 = \\frac{3}{16}\\frac{\\mu m_p}{k_B}v_s^2 = \\mathbf{4.98 \\times 10^7\\ \\mathrm{K}} \\quad (\\mathbf{4.29\\ \\mathrm{keV}}) \\quad [0.5\\text{ pts}] $$</p>

<hr style="border:none; border-top:1px solid var(--border-subtle); margin:16px 0;">

<h4>Part III — Radiative Cooling Transition &amp; Momentum-Conserving Snowplow Phase (3.5 Points)</h4>

<p><strong>III(a) Kahn-Law Radiative Transition Scaling &amp; Shell Formation [1.5 pts]:</strong></p>
<p>Substituting \\(\\Lambda(T_2) = \\Lambda_0 (T_2 / T_{\\mathrm{ref}})^{-1/2}\\) (\\(T_{\\mathrm{ref}} = 10^6\\ \\mathrm{K}\\)) and \\(n_{H,2} = 4 n_H\\), \\(n_{e,2} = 1.20\\,n_{H,2}\\), \\(n_{\\mathrm{tot},2} = 2.30\\,n_{H,2}\\) into \\(t_{\\mathrm{cool}}\\):</p>
<p>$$ t_{\\mathrm{cool}}(t) = \\frac{\\frac{5}{2}(2.30)\\,k_B\\,T_2^{3/2}}{(1.20)(4 n_H)\\,\\Lambda_0\\,T_{\\mathrm{ref}}^{1/2}} = C_{\\mathrm{cool}}\\,T_2^{3/2}, \\qquad C_{\\mathrm{cool}} \\propto n_H^{-1} $$</p>
<p>In the Sedov–Taylor phase, \\(v_s \\propto (E_0 / n_H)^{1/5}\\,t^{-3/5}\\), so \\(T_2 \\propto v_s^2 \\propto (E_0 / n_H)^{2/5}\\,t^{-6/5}\\) and \\(T_2^{3/2} \\propto (E_0 / n_H)^{3/5}\\,t^{-9/5}\\). Setting \\(t_{\\mathrm{cool}}(t_{\\mathrm{rad}}) = t_{\\mathrm{rad}}\\):</p>
<p>$$ t_{\\mathrm{rad}} \\propto n_H^{-1}\\,\\left(\\frac{E_0}{n_H}\\right)^{3/5}\\,t_{\\mathrm{rad}}^{-9/5} \\implies t_{\\mathrm{rad}}^{14/5} \\propto E_0^{3/5}\\,n_H^{-8/5} \\implies \\mathbf{t_{\\mathrm{rad}} \\propto E_0^{3/14}\\,n_H^{-4/7}} \\quad [0.75\\text{ pts}] $$</p>
<p>Evaluating the exact prefactors \\(C_{\\mathrm{cool}} = 1.2704 \\times 10^3\\ \\mathrm{s\\,K^{-3/2}}\\) and \\(C_T = \\frac{3\\mu m_p}{16 k_B}(0.4\\xi_0)^2 (E_0/\\rho_0)^{2/5} = 1.9810 \\times 10^{20}\\ \\mathrm{K\\,s^{6/5}}\\):</p>
<p>$$ t_{\\mathrm{rad}} = \\left(C_{\\mathrm{cool}}\\,C_T^{3/2}\\right)^{5/14} = 9.587 \\times 10^{11}\\ \\mathrm{s} = \\mathbf{30.4\\ \\mathrm{kyr}} \\quad [0.25\\text{ pts}] $$</p>
<p>$$ R_{\\mathrm{rad}} = \\xi_0\\left(\\frac{E_0}{\\rho_0}\\right)^{1/5} t_{\\mathrm{rad}}^{2/5} = \\mathbf{19.0\\ \\mathrm{pc}}, \\qquad v_{s,\\mathrm{rad}} = \\frac{2 R_{\\mathrm{rad}}}{5 t_{\\mathrm{rad}}} = \\mathbf{245\\ \\mathrm{km\\,s^{-1}}}, \\qquad T_{2,\\mathrm{rad}} = \\mathbf{8.28 \\times 10^5\\ \\mathrm{K}} \\quad [0.5\\text{ pts}] $$</p>

<p><strong>III(b) Oort Momentum-Conserving Snowplow, Merge Scale &amp; Radiated Energy Fraction [2.0 pts]:</strong></p>
<p>Writing \\(M(R) = \\frac{4}{3}\\pi\\rho_0 R^3\\), momentum conservation \\(M(R)\\dot{R} = M(R_{\\mathrm{rad}})\\,u_{\\mathrm{rad}}\\) reduces to \\(R^3\\,dR = R_{\\mathrm{rad}}^3\\,u_{\\mathrm{rad}}\\,dt\\). Integrating from \\((t_{\\mathrm{rad}}, R_{\\mathrm{rad}})\\) to \\((t, R)\\):</p>
<p>$$ \\frac{1}{4}\\left(R^4 - R_{\\mathrm{rad}}^4\\right) = R_{\\mathrm{rad}}^3\\,u_{\\mathrm{rad}}(t - t_{\\mathrm{rad}}) \\implies \\mathbf{R(t) = R_{\\mathrm{rad}}\\left[1 + 4\\,\\frac{u_{\\mathrm{rad}}}{R_{\\mathrm{rad}}}(t - t_{\\mathrm{rad}})\\right]^{1/4}} \\quad [0.5\\text{ pts}] $$</p>
<p>At shell formation, the swept mass is \\(M_{\\mathrm{rad}} = \\frac{4}{3}\\pi\\rho_0 R_{\\mathrm{rad}}^3 = 1.979 \\times 10^{33}\\ \\mathrm{kg} = 995\\,M_\\odot\\) and the bulk shell speed is \\(u_{\\mathrm{rad}} = \\frac{3}{4}v_{s,\\mathrm{rad}} = 183.5\\ \\mathrm{km\\,s^{-1}}\\), giving the total injected radial momentum:</p>
<p>$$ p_{\\mathrm{rad}} = M_{\\mathrm{rad}}\\,u_{\\mathrm{rad}} = 3.632 \\times 10^{38}\\ \\mathrm{kg\\,m\\,s^{-1}} = \\mathbf{1.83 \\times 10^5\\,M_\\odot\\,\\mathrm{km\\,s^{-1}}} \\quad [0.5\\text{ pts}] $$</p>
<p>The shell dissolves into ISM turbulence when \\(\\dot{R} = c_s = 10.0\\ \\mathrm{km\\,s^{-1}}\\), where \\((R_{\\mathrm{merge}} / R_{\\mathrm{rad}})^3 = u_{\\mathrm{rad}} / c_s = 18.35\\):</p>
<p>$$ R_{\\mathrm{merge}} = R_{\\mathrm{rad}}\\left(\\frac{u_{\\mathrm{rad}}}{c_s}\\right)^{1/3} = (19.01\\ \\mathrm{pc})(18.35)^{1/3} = \\mathbf{50.1\\ \\mathrm{pc}} \\quad [0.25\\text{ pts}] $$</p>
<p>$$ t_{\\mathrm{merge}} = t_{\\mathrm{rad}} + \\frac{R_{\\mathrm{rad}}}{4 u_{\\mathrm{rad}}}\\left[\\left(\\frac{R_{\\mathrm{merge}}}{R_{\\mathrm{rad}}}\\right)^4 - 1\\right] = 30.4\\ \\mathrm{kyr} + 1200\\ \\mathrm{kyr} = \\mathbf{1.23\\ \\mathrm{Myr}} \\quad [0.25\\text{ pts}] $$</p>
<p>Finally, the surviving bulk kinetic energy of the shell at dissipation is \\(E_{\\mathrm{kin,merge}} = \\frac{1}{2}p_{\\mathrm{rad}}\\,c_s = \\frac{1}{2}(3.632 \\times 10^{38})(1.00 \\times 10^4) = 1.816 \\times 10^{42}\\ \\mathrm{J} = 1.82\\%\\,E_0\\), meaning that by the time the remnant fades into the ISM, a remarkable</p>
<p>$$ f_{\\mathrm{rad}} = 1 - \\frac{E_{\\mathrm{kin,merge}}}{E_0} = \\mathbf{98.2\\%} \\quad [0.5\\text{ pts}] $$</p>
<p>of the supernova's original \\(10^{44}\\ \\mathrm{J}\\) explosion energy has been radiated away into space.</p>`
    }
};

// ============================================================================
// 3. PROBLEM OF THE MONTH (POTM) — MONTH-INDEXED BY YYYY-MM (10.0 POINTS: 3 + 3 + 4)
// ============================================================================
export const potmByMonth = {
    // Month 01 — 2026-10 (19.10.2026 – 15.11.2026)
    "2026-10": {
        type: "potm",
        monthKey: "2026-10",
        coversMonths: ["2026-10","2026-11"],
        startDate: "2026-10-19",
        endDate: "2026-11-15",
        uniqueId: "potm_2026_m1",
        monthNumber: 1,
        scheduledDate: "19.10.2026 – 15.11.2026",
        points: 10.0,
        pointsRubric: "3.0 + 3.0 + 4.0",
        title: "The Chimera Flash: Non-Linear Gravothermal Catastrophe, Subcritical Canards & Symbolic Chaos in AGB Helium Shells",
        author: "Matei",
        module: "T5 & T7 · Theoretical & Computational Astrophysics",
        difficultyClass: "hard",
        difficultyText: "9.8 / 10.0",
        hasChimeraSimulator: true,
        description: `
<div class="task-box" style="border-left-color: var(--accent-blue);">
    <div class="task-box-header">
        <span>Physical &amp; Mathematical Preamble</span>
        <span class="task-pts">Total Score: 10.0 Points (3.0 + 3.0 + 4.0)</span>
    </div>
    <p>In late Asymptotic Giant Branch (AGB) stars, nuclear helium burning occurs in a geometrically thin shell of fixed mass \\(\\Delta M_s\\) sandwiched between a degenerate carbon-oxygen (C-O) core of mass \\(M_c\\) and rigid radius \\(r_0\\) (\\(\\delta r_0 = 0\\)), and an extended hydrogen-rich convective envelope.</p>
    <p>Unlike idealized plane-parallel models, a physical helium shell has a finite dimensionless thickness \\(\\epsilon(t) \\equiv \\frac{r_s(t) - r_0}{r_0} > 0\\), where \\(r_s(t) = r_0[1 + \\epsilon(t)]\\) is the outer boundary radius of the shell. The shell supports both its own internal hydrostatic weight and the pressure \\(P_s(t)\\) exerted by the base of the overlying envelope. Throughout this problem, assume:</p>
    <ul style="padding-left: 20px; line-height: 1.7;">
        <li>The core mass dominates the gravitational field within the shell (\\(\\Delta M_s \\ll M_c\\)).</li>
        <li>The shell has a spatially uniform density \\(\\rho(t)\\) across \\(r \\in [r_0, r_s(t)]\\), base pressure \\(P_0(t)\\) at \\(r = r_0\\), and outer boundary pressure \\(P_s(t)\\) at \\(r = r_s(t)\\).</li>
        <li>In the unperturbed hydrostatic equilibrium state, the boundary-to-base pressure ratio is \\(f_p \\equiv (P_s / P_0)_{\\mathrm{eq}} \\in (0, 1)\\).</li>
    </ul>
</div>

<img src="assets/img/figures/rotations/potm_2026_m1_desc.svg" alt="AGB degenerate C-O core, finite-thickness helium burning shell, and overlying convective envelope" class="user-diagram" onclick="window.openImageModal(this)">

<h3>Part A: Finite-Curvature Gravothermal Elasticity &amp; Linear Stability (3.0 Points)</h3>

<div class="task-box">
    <div class="task-box-header"><span>A1. Exact Spherical Hydrostatic Elasticity</span><span class="task-pts">0.8 pts</span></div>
    <p>As the shell expands or contracts at constant mass \\(\\Delta M_s\\) above the rigid core radius \\(r_0\\), the base of the overlying convective envelope adjusts homologously with exponent \\(\\gamma_{\\mathrm{env}} = 4\\):</p>
    <p>$$ \\frac{\\delta P_s}{P_s} = -\\gamma_{\\mathrm{env}} \\frac{\\delta r_s}{r_s} = -4 \\frac{\\delta r_s}{r_s} $$</p>
    <p>By integrating the exact spherical hydrostatic equilibrium equation \\(\\frac{dP}{dr} = -\\frac{G M_c \\rho}{r^2}\\) across \\(r \\in [r_0, r_0(1+\\epsilon)]\\) and relating \\(\\delta \\rho / \\rho\\) to \\(\\delta \\epsilon / \\epsilon\\) via exact spherical volume conservation:</p>
    <ol type="a" style="padding-left: 20px;">
        <li>Derive the closed-form <strong>mechanical barotropic elasticity</strong> \\(\\alpha_{\\mathrm{mech}}(\\epsilon, f_p) \\equiv \\left(\\frac{\\delta \\ln P_0}{\\delta \\ln \\rho}\\right)_{\\mathrm{hydro}}\\) purely as a function of \\(\\epsilon\\) and \\(f_p\\).</li>
        <li>Compute the exact Taylor expansion of \\(\\alpha_{\\mathrm{mech}}(\\epsilon, f_p)\\) around \\(\\epsilon = 0\\) up to order \\(\\mathcal{O}(\\epsilon^2)\\) for arbitrary \\(f_p \\in (0,1)\\), and explain physically why \\(\\alpha_{\\mathrm{mech}}\\) does not reduce to \\(4 f_p \\epsilon\\) at first order in \\(\\epsilon\\).</li>
    </ol>
</div>

<div class="task-box">
    <div class="task-box-header"><span>A2. Gravothermal Specific Heat &amp; The Spherical Ceiling Paradox</span><span class="task-pts">1.0 pt</span></div>
    <p>The shell matter obeys a general equation of state characterized at the shell base by the logarithmic derivatives \\(\\chi_\\rho \\equiv \\left(\\frac{\\partial \\ln P_0}{\\partial \\ln \\rho}\\right)_T\\), \\(\\chi_T \\equiv \\left(\\frac{\\partial \\ln P_0}{\\partial \\ln T}\\right)_\\rho\\), \\(c_V \\equiv \\left(\\frac{\\partial u_{\\mathrm{int}}}{\\partial T}\\right)_\\rho\\), and \\(\\Gamma_3 - 1 \\equiv \\left(\\frac{\\partial \\ln T}{\\partial \\ln \\rho}\\right)_s = \\frac{P_0 \\chi_T}{\\rho T c_V}\\).</p>
    <ol type="a" style="padding-left: 20px;">
        <li>Derive the exact expression for the <strong>effective gravothermal specific heat</strong> \\(c_{\\mathrm{grav}} \\equiv T\\left(\\frac{ds}{dT}\\right)_{\\mathrm{hydro}}\\) in terms of \\(c_V, \\chi_\\rho, \\chi_T, \\Gamma_3\\), and \\(\\alpha_{\\mathrm{mech}}(\\epsilon, f_p)\\).</li>
        <li>Consider a radiation-plus-ideal-gas shell where \\(\\chi_\\rho = \\beta\\), \\(\\chi_T = 4 - 3\\beta\\), and \\(\\Gamma_3 - 1 = \\frac{2(4-3\\beta)}{3(8-7\\beta)}\\), with gas pressure fraction \\(\\beta = 0.6000\\) and boundary fraction \\(f_p = 0.8500\\). Calculate to 4 significant figures the critical thickness \\(\\epsilon_{\\mathrm{sing}}\\) at which \\(c_{\\mathrm{grav}}\\) diverges (\\(c_{\\mathrm{grav}}^{-1} = 0\\)).</li>
        <li>Prove that under homologous envelope adjustment with \\(\\gamma_{\\mathrm{env}} = 4\\), \\(\\alpha_{\\mathrm{mech}}(\\epsilon, f_p)\\) is bounded above for all \\(\\epsilon \\in (0, \\infty)\\) by a finite ceiling \\(\\alpha_\\infty(f_p) < \\Gamma_1 \\equiv \\chi_\\rho + (\\Gamma_3 - 1)\\chi_T\\). Determine the minimum envelope homology exponent \\(\\gamma_{\\mathrm{env,min}}\\) required for the shell to recover negative gravothermal specific heat (\\(c_{\\mathrm{grav}} < 0\\)) at large thickness for \\(\\beta = 0.6000\\) and \\(f_p = 0.8500\\).</li>
    </ol>
</div>

<div class="task-box">
    <div class="task-box-header"><span>A3. Non-Instantaneous Hydrostatic Damping &amp; Oscillatory Instability</span><span class="task-pts">1.2 pts</span></div>
    <p>Suppose the shell relaxes toward mechanical balance over a finite inertial-viscous damping timescale \\(\\tau_{\\mathrm{mech}}\\), while thermal perturbations evolve on the nuclear heating timescale \\(\\tau_{\\mathrm{th}} \\gg \\tau_{\\mathrm{mech}}\\). Let \\(x \\equiv \\delta \\ln T\\) and \\(y \\equiv \\delta \\ln \\rho\\). The linearized perturbation equations are:</p>
    <p>$$ \\tau_{\\mathrm{th}}\\frac{dx}{dt} = \\Theta_T x + \\Theta_\\rho y, \\qquad \\tau_{\\mathrm{mech}}\\frac{dy}{dt} = -\\chi_T x - \\big[\\chi_\\rho - \\alpha_{\\mathrm{mech}}(\\epsilon, f_p)\\big]y $$</p>
    <p>where the net thermal response derivatives \\(\\Theta_T\\) and \\(\\Theta_\\rho\\) arise from the competition between triple-alpha burning (\\(\\epsilon_{3\\alpha} \\propto \\rho^2 T^\\nu\\)), radiative diffusion cooling across the shell thickness (\\(\\epsilon_{\\mathrm{rad}} \\propto \\rho^{-1-\\kappa_\\rho} T^{4-\\kappa_T} \\epsilon^{-2}\\)), and plasma neutrino losses (\\(\\epsilon_\\nu \\propto \\rho^{-1} T^{\\nu_\\nu}\\)), with equilibrium neutrino loss fraction \\(f_\\nu \\equiv (\\epsilon_\\nu / \\epsilon_{3\\alpha})_{\\mathrm{eq}} \\in (0,1)\\).</p>
    <ol type="a" style="padding-left: 20px;">
        <li>Derive the explicit expressions for \\(\\Theta_T\\) and \\(\\Theta_\\rho\\) in terms of \\((\\nu, \\kappa_T, \\kappa_\\rho, \\nu_\\nu, f_\\nu)\\) and the spherical volume function \\(\\Phi(\\epsilon) \\equiv -\\left(\\frac{\\partial \\ln \\rho}{\\partial \\ln \\epsilon}\\right)_{\\Delta M_s}\\).</li>
        <li>In dimensionless time \\(\\tau = t/\\tau_{\\mathrm{th}}\\) with stiffness parameter \\(\\delta \\equiv \\tau_{\\mathrm{mech}}/\\tau_{\\mathrm{th}}\\), find the exact conditions on the Jacobian matrix \\(\\mathbf{J}\\) for the shell to undergo an <strong>Andronov–Hopf oscillatory instability</strong>, and express the critical stiffness ratio \\(\\delta_{\\mathrm{crit}}\\) in terms of the structural parameters.</li>
    </ol>
</div>

<h3>Part B: Non-Linear Bifurcation Topology, Bautin Point &amp; Canard Quenching (3.0 Points)</h3>
<p>When finite-amplitude excursions are retained up to fifth order in the dimensionless temperature perturbation \\(u(\\tau)\\) and coupled to the slow hydrostatic restoring variable \\(v(\\tau)\\) in dimensionless time \\(\\tau = t/\\tau_{\\mathrm{th}}\\), the shell flash is governed by the generalized Liénard–FitzHugh–Nagumo system:</p>
<p>$$ \\delta \\frac{du}{d\\tau} = v - \\mathcal{N}(u), \\qquad \\mathcal{N}(u) \\equiv -\\mu u + \\sigma u^2 + \\frac{1}{3}u^3 - \\gamma u^4 + \\frac{1}{5}\\gamma u^5 $$</p>
<p>$$ \\frac{dv}{d\\tau} = -(u - u_0) - \\beta_d v + \\kappa u^2 $$</p>

<div class="task-box">
    <div class="task-box-header"><span>B1. The Linearization Trap: First Lyapunov Coefficient &amp; Bautin Point</span><span class="task-pts">1.0 pt</span></div>
    <p>Set \\(u_0 = 0\\) and \\(\\gamma = 0\\) near the origin \\((u,v) = (0,0)\\).</p>
    <ol type="a" style="padding-left: 20px;">
        <li>Determine the exact linear Hopf bifurcation threshold \\(\\mu_{\\mathrm{Hopf}}(\\delta, \\beta_d)\\) and the linear oscillation frequency \\(\\omega_0(\\delta, \\beta_d)\\) at \\((0,0)\\).</li>
        <li>By reducing the system at \\(\\mu = \\mu_{\\mathrm{Hopf}}\\) to a single second-order Liénard differential equation for \\(u(\\tau)\\) and applying the Poincaré–Andronov–Hopf normal form reduction \\(\\frac{dr}{d\\tau} = \\frac{\\mu - \\mu_{\\mathrm{Hopf}}}{2\\delta} r + \\ell_1 r^3 + \\mathcal{O}(r^5)\\), derive the exact closed-form analytical formula for the <strong>first Lyapunov (focal) coefficient</strong> \\(\\ell_1(\\delta, \\beta_d, \\sigma, \\kappa)\\).</li>
        <li>Find the exact <strong>Bautin codimension-2 curve</strong> \\(\\sigma_{\\mathrm{Bautin}}(\\kappa, \\delta, \\beta_d)\\) where \\(\\ell_1 = 0\\), and write the algebraic inequality for the <strong>subcritical hard-excitation regime</strong> (\\(\\ell_1 > 0\\)).</li>
    </ol>
</div>

<div class="task-box">
    <div class="task-box-header"><span>B2. Singular Relaxation Oscillations &amp; The Hysteresis Action Integral</span><span class="task-pts">1.0 pt</span></div>
    <p>Consider the symmetric baseline \\(\\sigma = 0, \\kappa = 0, \\gamma = 0, u_0 = 0\\) with \\(\\mu > 0\\) in the singular relaxation limit \\(\\delta \\to 0^+\\).</p>
    <ol type="a" style="padding-left: 20px;">
        <li>Determine the exact coordinates \\((u_{\\pm}, v_{\\pm})\\) of the local fold extrema of the slow manifold \\(v = \\mathcal{N}(u) = -\\mu u + \\frac{1}{3}u^3\\) where fast horizontal jumps occur, and find the landing coordinates \\((u_{\\mathrm{land},\\pm}, v_{\\pm})\\) on the opposite attracting slow branches.</li>
        <li>Write down the closed-loop integral for the dimensionless <strong>Inter-Pulse Period</strong> \\(\\mathcal{T}_{\\mathrm{IP}}(\\mu, \\beta_d)\\) along the two attracting branches of the slow manifold. Evaluate \\(\\mathcal{T}_{\\mathrm{IP}}(\\mu, \\beta_d)\\) analytically in closed form in the limit \\(\\beta_d \\to 0^+\\), and derive the exact first-order correction to \\(\\mathcal{O}(\\beta_d \\mu)\\) for small finite \\(\\beta_d \\mu\\).</li>
    </ol>
</div>

<div class="task-box">
    <div class="task-box-header"><span>B3. Singular Perturbation Theory of the Canard Explosion</span><span class="task-pts">1.0 pt</span></div>
    <p>Set \\(\\mu = 0\\) and \\(\\gamma = 0\\) with \\(\\sigma > 0\\), so that the slow manifold \\(v = \\mathcal{N}(u) = \\sigma u^2 + \\frac{1}{3}u^3\\) has its non-degenerate fold extremum at the origin \\((u_f, v_f) = (0,0)\\). Using a matched asymptotic expansion of the invariant slow manifold \\(v(u) = \\mathcal{N}(u) + \\delta v_1(u) + \\delta^2 v_2(u) + \\mathcal{O}(\\delta^3)\\) and \\(u_{0,\\mathrm{canard}}(\\delta) = u_{0,0} + \\delta u_{0,1} + \\mathcal{O}(\\delta^2)\\), require \\(v_1(u)\\) and \\(v_2(u)\\) to be non-singular at \\(u = 0\\) to derive the exact closed-form expressions for \\(u_{0,0}\\) and \\(u_{0,1}\\) in terms of \\((\\sigma, \\kappa, \\beta_d)\\).</p>
</div>

<h3>Part C: Convective-Overshoot Proton Ingestion, Symbolic Kneading &amp; Simulation Challenge (4.0 Points)</h3>
<p>When \\(u(\\tau)\\) exceeds the convective entropy barrier \\(u_{\\mathrm{conv}} = 1.5000\\), turbulent plumes ingest a dimensionless proton catalyst concentration \\(w(\\tau) \\in [0,1]\\), coupling a third ODE implemented in the interactive simulator below:</p>
<p>$$ \\delta \\frac{du}{d\\tau} = v - \\mathcal{N}(u) + \\Lambda_{\\mathrm{ov}} w u^2, \\qquad \\frac{dv}{d\\tau} = -u - \\beta_d v + \\kappa u^2 - \\eta_{\\mathrm{dredge}} w, \\qquad \\frac{dw}{d\\tau} = \\Gamma_{\\mathrm{ing}} H_\\varepsilon(u - u_{\\mathrm{conv}})(1 - w) - \\Gamma_{\\mathrm{burn}} w e^{\\alpha_p u} $$</p>
<p>Every pulse is assigned a discrete topological symbol \\(S_n \\in \\{\\texttt{0}, \\texttt{1}, \\texttt{2}\\}\\): <strong>Symbol 0</strong> (\\(u_{\\max,n} < 1.5000\\)), <strong>Symbol 1</strong> (\\(1.5000 \\le u_{\\max,n} < 2.4000\\)), and <strong>Symbol 2</strong> (\\(u_{\\max,n} \\ge 2.4000\\)).</p>

<div class="task-box">
    <div class="task-box-header"><span>C1. Symbolic Dynamics, Forbidden Words &amp; Topological Entropy</span><span class="task-pts">1.2 pts</span></div>
    <p>At the canonical Markov kneading point where \\(a + b = 1\\) (\\(0 < a < b < 1\\)), the singular return map \\(z_{n+1} = F(z_n)\\) on \\(z \\in [0,1]\\) partitions into three disjoint intervals \\(I_{\\texttt{0}} = [0, a)\\), \\(I_{\\texttt{1}} = [a, b)\\), and \\(I_{\\texttt{2}} = [b, 1]\\):</p>
    <p>$$ F(z) = \\begin{cases} \\dfrac{b}{a}z + a, & z \\in I_{\\texttt{0}} = [0, a) \\\\[6pt] \\dfrac{1-b}{b-a}(z-a) + b, & z \\in I_{\\texttt{1}} = [a, b) \\\\[6pt] \\dfrac{b}{1-b}(1-z), & z \\in I_{\\texttt{2}} = [b, 1] \\end{cases} $$</p>
    <ol type="a" style="padding-left: 20px;">
        <li>Construct the \\(3 \\times 3\\) topological Markov transition matrix \\(\\mathbf{A}\\).</li>
        <li>Prove why two consecutive Deep Dredge-Up Super-Flashes (\\(\\texttt{22}\\)) are dynamically impossible, and list all admissible 3-symbol words (\\(S_n S_{n+1} S_{n+2}\\)) of length 3.</li>
        <li>Derive the characteristic polynomial of \\(\\mathbf{A}\\) and compute the exact <strong>topological entropy</strong> \\(h_{\\mathrm{top}} = \\lim_{N\\to\\infty} \\frac{1}{N}\\ln \\mathcal{W}(N)\\) in closed radical form and to 5 significant figures.</li>
    </ol>
</div>

<div class="task-box">
    <div class="task-box-header"><span>C2. Adversarial Simulation Challenge: Crisis Ghost vs. Superstable Period-3 Window</span><span class="task-pts">1.4 pts</span></div>
    <p>In the simulator, the unimodal return map core governing the stroboscopic inter-pulse entropy coordinate \\(z_n \\in [0,1]\\) as a function of the overshoot slider \\(\\Lambda_{\\mathrm{ov}} \\in [2.8000, 3.9500]\\) is given by \\(z_{n+1} = g_{\\Lambda}(z_n) = \\Lambda_{\\mathrm{ov}} z_n (1 - z_n)\\).</p>
    <ol type="a" style="padding-left: 20px;">
        <li><strong>The Crisis Ghost Trap:</strong> When \\(\\Lambda_{\\mathrm{ov}}\\) is tuned just below the tangent bifurcation at \\(\\Lambda_c = 1 + \\sqrt{8} \\approx 3.82843\\), derive the asymptotic scaling law \\(\\langle N_{\\mathrm{laminar}} \\rangle \\propto |\\Lambda_c - \\Lambda_{\\mathrm{ov}}|^{-\\nu_{\\mathrm{ghost}}}\\) for the mean number of laminar pulses inside the narrow tangent channel, and find the exact exponent \\(\\nu_{\\mathrm{ghost}}\\).</li>
        <li>Using the simulator's long-horizon Poincaré stroboscope (\\(N_{\\mathrm{trans}} = 500\\) discarded pulses) and the exact superstability conditions \\(g_\\Lambda^3(z_c) = z_c\\) and \\(g_\\Lambda'(z_c) = 0\\), determine the exact parameter value \\(\\Lambda_{\\mathrm{ov}}^*\\) to <strong>5 significant figures</strong> at which the <strong>Superstable Period-3 Window</strong> \\((\\texttt{012})^\\infty\\) occurs, together with the three orbit coordinates \\((z_1^*, z_2^*, z_3^*)\\) ordered such that \\(z_1^* = z_c\\).</li>
    </ol>
</div>

<div class="task-box">
    <div class="task-box-header"><span>C3. Thermodynamic Clausius Invariant &amp; Final Verification Vector</span><span class="task-pts">1.4 pts</span></div>
    <ol type="a" style="padding-left: 20px;">
        <li>Prove from the coupled 3D ODEs that around any exact closed periodic orbit \\(\\mathcal{C}_3\\):
        $$ \\oint_{\\mathcal{C}_3} \\Big[ \\big(u + \\beta_d \\mathcal{N}(u) - \\kappa u^2\\big)du + \\big(\\eta_{\\mathrm{dredge}} - \\beta_d \\Lambda_{\\mathrm{ov}} u^2\\big) w\\,du + \\delta \\dot{u}\\,dv \\Big] = -(1 + \\delta \\beta_d)\\mathcal{A}_{uv} $$
        where \\(\\mathcal{A}_{uv} \\equiv \\oint_{\\mathcal{C}_3} v\\,du\\), and express the time-averaged proton concentration \\(\\langle w \\rangle_3\\) purely in terms of \\(\\langle u \\rangle_3, \\langle u^2 \\rangle_3\\), and \\(\\langle v \\rangle_3\\).</li>
        <li>Compute the exact linear multiplier \\(\\Lambda_3 \\equiv \\frac{d}{dz}[g_{\\Lambda_{\\mathrm{ov}}^*}^3(z)]\\big|_{z=z_1^*}\\) and report the 3-component verification vector \\(\\mathbf{V} = (\\Lambda_{\\mathrm{ov}}^*, z_2^*, z_3^*)\\) to 5 significant figures.</li>
    </ol>
</div>
        `,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 16px;">Official Master Solution &amp; Grading Rubric — Total: 10.0 Points (Part A: 3.0 pts · Part B: 3.0 pts · Part C: 4.0 pts).</p>

<img src="assets/img/figures/rotations/potm_2026_m1_sol.svg" alt="Spherical ceiling barotropic elasticity alpha_mech(epsilon) and superstable period-3 cobweb diagram" class="user-diagram" onclick="window.openImageModal(this)">

<h4>Part A Solutions (3.0 Points)</h4>

<p><strong>A1. Exact Spherical Hydrostatic Elasticity (0.8 pts)</strong></p>
<ol type="a" style="padding-left: 20px; line-height: 1.8;">
    <li><strong>Spherical Volume Conservation &amp; Hydrostatic Integration (0.6 pts):</strong><br>
    With rigid core radius \\(r_0\\) (\\(\\delta r_0 = 0\\)) and outer radius \\(r_s = r_0(1+\\epsilon)\\), the shell mass is:
    $$ \\Delta M_s = \\frac{4\\pi}{3}r_0^3 \\rho \\big[(1+\\epsilon)^3 - 1\\big] = 4\\pi r_0^3 \\rho\\,\\epsilon\\left(1 + \\epsilon + \\frac{\\epsilon^2}{3}\\right) $$
    Logarithmic differentiation at constant \\(\\Delta M_s\\) and \\(r_0\\) yields:
    $$ \\frac{\\delta \\rho}{\\rho} = -\\Phi(\\epsilon)\\frac{\\delta \\epsilon}{\\epsilon}, \\qquad \\Phi(\\epsilon) \\equiv \\frac{3\\epsilon(1+\\epsilon)^2}{(1+\\epsilon)^3 - 1} = \\frac{1 + 2\\epsilon + \\epsilon^2}{1 + \\epsilon + \\epsilon^2/3} $$
    Integrating \\(\\frac{dP}{dr} = -\\frac{G M_c \\rho}{r^2}\\) across \\(r \\in [r_0, r_0(1+\\epsilon)]\\) gives:
    $$ P_0 - P_s = G M_c \\rho \\left(\\frac{1}{r_0} - \\frac{1}{r_0(1+\\epsilon)}\\right) = \\frac{G M_c \\rho}{r_0}\\frac{\\epsilon}{1+\\epsilon} $$
    Perturbing around equilibrium where \\(P_{s,\\mathrm{eq}} = f_p P_{0,\\mathrm{eq}}\\) and \\((P_0 - P_s)_{\\mathrm{eq}} = (1-f_p)P_{0,\\mathrm{eq}}\\):
    $$ \\frac{\\delta P_0}{P_0} = f_p \\frac{\\delta P_s}{P_s} + (1 - f_p)\\left(\\frac{\\delta \\rho}{\\rho} + \\frac{1}{1+\\epsilon}\\frac{\\delta \\epsilon}{\\epsilon}\\right) $$
    Using \\(\\frac{\\delta P_s}{P_s} = -4\\frac{\\delta r_s}{r_s} = -\\frac{4\\epsilon}{1+\\epsilon}\\frac{\\delta \\epsilon}{\\epsilon}\\) and \\(\\frac{\\delta \\epsilon}{\\epsilon} = -\\frac{1}{\\Phi(\\epsilon)}\\frac{\\delta \\rho}{\\rho}\\), we obtain the exact closed-form elasticity:
    $$ \\alpha_{\\mathrm{mech}}(\\epsilon, f_p) = (1 - f_p) + \\frac{\\big[4\\epsilon f_p - (1 - f_p)\\big]\\left(1 + \\epsilon + \\frac{\\epsilon^2}{3}\\right)}{(1+\\epsilon)^3} $$</li>
    <li><strong>Taylor Expansion to \\(\\mathcal{O}(\\epsilon^2)\\) (0.2 pts):</strong><br>
    Using \\(\\frac{1+\\epsilon+\\epsilon^2/3}{(1+\\epsilon)^3} = 1 - 2\\epsilon + \\frac{10}{3}\\epsilon^2 + \\mathcal{O}(\\epsilon^3)\\), we expand:
    $$ \\alpha_{\\mathrm{mech}}(\\epsilon, f_p) = 2(1 + f_p)\\epsilon - \\frac{2}{3}(5 + 7f_p)\\epsilon^2 + \\mathcal{O}(\\epsilon^3) $$
    <em>Physical explanation:</em> At first order, \\(\\alpha_{\\mathrm{mech}} \\simeq 4f_p \\epsilon + 2(1-f_p)\\epsilon\\). The extra \\(+2(1-f_p)\\epsilon\\) term arises from the spherical divergence of the shell's own internal hydrostatic weight \\(\\Delta P = P_0 - P_s \\propto \\rho \\epsilon / (1+\\epsilon)\\).</li>
</ol>

<p><strong>A2. Gravothermal Specific Heat &amp; The Spherical Ceiling Paradox (1.0 pt)</strong></p>
<ol type="a" style="padding-left: 20px; line-height: 1.8;">
    <li><strong>Derivation of \\(c_{\\mathrm{grav}}\\) (0.3 pts):</strong><br>
    From \\(\\frac{\\delta P_0}{P_0} = \\chi_\\rho \\frac{\\delta \\rho}{\\rho} + \\chi_T \\frac{\\delta T}{T} = \\alpha_{\\mathrm{mech}}\\frac{\\delta \\rho}{\\rho}\\), we have \\(\\left(\\frac{\\delta \\ln \\rho}{\\delta \\ln T}\\right)_{\\mathrm{hydro}} = -\\frac{\\chi_T}{\\chi_\\rho - \\alpha_{\\mathrm{mech}}}\\). Substituting into the first law of thermodynamics \\(T\\,ds = c_V T\\big[d\\ln T - (\\Gamma_3 - 1)d\\ln\\rho\\big]\\) gives:
    $$ c_{\\mathrm{grav}} = c_V\\left[1 + \\frac{(\\Gamma_3 - 1)\\chi_T}{\\chi_\\rho - \\alpha_{\\mathrm{mech}}(\\epsilon, f_p)}\\right] = c_V\\left(\\frac{\\Gamma_1 - \\alpha_{\\mathrm{mech}}(\\epsilon, f_p)}{\\chi_\\rho - \\alpha_{\\mathrm{mech}}(\\epsilon, f_p)}\\right) $$
    where \\(\\Gamma_1 \\equiv \\chi_\\rho + (\\Gamma_3 - 1)\\chi_T\\).</li>
    <li><strong>Numerical Evaluation of \\(\\epsilon_{\\mathrm{sing}}\\) (0.4 pts):</strong><br>
    For \\(\\beta = 0.6000\\) and \\(f_p = 0.8500\\): \\(\\chi_\\rho = 0.6000\\), \\(\\chi_T = 4 - 3(0.6000) = 2.2000\\), \\(\\Gamma_3 - 1 = \\frac{2(2.2)}{3(8-4.2)} = \\frac{22}{57} \\approx 0.385965\\), and \\(\\Gamma_1 = 0.6000 + \\frac{22}{57}(2.2) = \\frac{826}{570} \\approx 1.449123\\). The divergence \\(c_{\\mathrm{grav}}^{-1} = 0\\) occurs at \\(\\alpha_{\\mathrm{mech}}(\\epsilon_{\\mathrm{sing}}, 0.8500) = \\chi_\\rho = 0.6000\\):
    $$ 0.15 + \\frac{(3.4\\epsilon - 0.15)(1 + \\epsilon + \\epsilon^2/3)}{(1+\\epsilon)^3} = 0.6000 \\implies 0.45(1+\\epsilon)^3 - (3.4\\epsilon - 0.15)\\left(1 + \\epsilon + \\frac{\\epsilon^2}{3}\\right) = 0 $$
    Solving this cubic equation numerically yields the unique positive root:
    $$ \\epsilon_{\\mathrm{sing}} = \\mathbf{0.2465} \\quad (0.24646) $$</li>
    <li><strong>Proof of the Spherical Ceiling &amp; Minimum \\(\\gamma_{\\mathrm{env,min}}\\) (0.3 pts):</strong><br>
    Taking the limit \\(\\epsilon \\to \\infty\\) in \\(\\alpha_{\\mathrm{mech}}(\\epsilon, f_p)\\) with general homology exponent \\(\\gamma_{\\mathrm{env}}\\):
    $$ \\alpha_\\infty(f_p, \\gamma_{\\mathrm{env}}) = \\lim_{\\epsilon\\to\\infty}\\left[(1-f_p) + \\frac{\\big[\\gamma_{\\mathrm{env}}\\epsilon f_p - (1-f_p)\\big](1+\\epsilon+\\epsilon^2/3)}{(1+\\epsilon)^3}\\right] = 1 - f_p + \\frac{\\gamma_{\\mathrm{env}}}{3}f_p $$
    For \\(\\gamma_{\\mathrm{env}} = 4\\) and \\(f_p = 0.8500\\), \\(\\alpha_\\infty = 1 + \\frac{1}{3}(0.8500) = 1.2833 < \\Gamma_1 = 1.4491\\). Because \\(\\alpha_{\\mathrm{mech}}(\\epsilon, 0.8500)\\) increases monotonically toward \\(1.2833\\), it <strong>never reaches \\(\\Gamma_1\\)</strong>. To recover \\(c_{\\mathrm{grav}} < 0\\) at large thickness, we require \\(\\alpha_\\infty > \\Gamma_1\\):
    $$ 1 - f_p + \\frac{\\gamma_{\\mathrm{env,min}}}{3}f_p = \\Gamma_1 \\implies \\gamma_{\\mathrm{env,min}} = \\frac{3\\big[\\Gamma_1 - (1 - f_p)\\big]}{f_p} = \\frac{3(1.449123 - 0.15)}{0.85} = \\mathbf{4.5851} $$</li>
</ol>

<p><strong>A3. Non-Instantaneous Hydrostatic Damping &amp; Oscillatory Instability (1.2 pts)</strong></p>
<ol type="a" style="padding-left: 20px; line-height: 1.8;">
    <li><strong>Thermal Derivatives (0.6 pts):</strong><br>
    In thermal equilibrium, \\(\\epsilon_{3\\alpha,0} = \\epsilon_{\\mathrm{rad},0} + \\epsilon_{\\nu,0}\\), so \\(\\epsilon_{\\mathrm{rad},0}/\\epsilon_{3\\alpha,0} = 1 - f_\\nu\\). Perturbing \\(\\dot{q}_{\\mathrm{net}} = \\epsilon_{3\\alpha} - \\epsilon_{\\mathrm{rad}} - \\epsilon_\\nu\\) and using \\(\\frac{\\delta\\epsilon}{\\epsilon} = -\\frac{1}{\\Phi(\\epsilon)}y\\) in \\(\\epsilon_{\\mathrm{rad}} \\propto \\rho^{-1-\\kappa_\\rho}T^{4-\\kappa_T}\\epsilon^{-2}\\):
    $$ \\Theta_T = \\nu - (1 - f_\\nu)(4 - \\kappa_T) - f_\\nu \\nu_\\nu, \\qquad \\Theta_\\rho = 2 + (1 - f_\\nu)\\left(1 + \\kappa_\\rho - \\frac{2}{\\Phi(\\epsilon)}\\right) + f_\\nu $$</li>
    <li><strong>Andronov–Hopf Conditions (0.6 pts):</strong><br>
    In dimensionless time \\(\\tau = t/\\tau_{\\mathrm{th}}\\), the Jacobian matrix is:
    $$ \\mathbf{J} = \\begin{pmatrix} \\Theta_T & \\Theta_\\rho \\\\[4pt] -\\dfrac{\\chi_T}{\\delta} & -\\dfrac{\\chi_\\rho - \\alpha_{\\mathrm{mech}}}{\\delta} \\end{pmatrix} $$
    Oscillatory instability requires \\(\\mathrm{Tr}(\\mathbf{J}) > 0\\) and \\([\\mathrm{Tr}(\\mathbf{J})]^2 < 4\\det(\\mathbf{J})\\), with the marginal Hopf threshold \\(\\mathrm{Tr}(\\mathbf{J}) = 0\\) occurring at:
    $$ \\delta_{\\mathrm{crit}} = \\frac{\\chi_\\rho - \\alpha_{\\mathrm{mech}}(\\epsilon, f_p)}{\\Theta_T}, \\qquad \\text{subject to } \\det(\\mathbf{J})\\big|_{\\delta_{\\mathrm{crit}}} = \\frac{\\Theta_T\\big[\\chi_T \\Theta_\\rho - \\Theta_T(\\chi_\\rho - \\alpha_{\\mathrm{mech}})\\big]}{\\chi_\\rho - \\alpha_{\\mathrm{mech}}} > 0 $$</li>
</ol>

<hr style="border:none; border-top:1px solid var(--border-subtle); margin:16px 0;">

<h4>Part B Solutions (3.0 Points)</h4>

<p><strong>B1. First Lyapunov Coefficient &amp; The Bautin Point (1.0 pt)</strong></p>
<ol type="a" style="padding-left: 20px; line-height: 1.8;">
    <li><strong>Linear Hopf Point (0.2 pts):</strong><br>
    Linearizing at \\((u,v) = (0,0)\\) gives \\(\\mathbf{J}_0 = \\begin{pmatrix} \\mu/\\delta & 1/\\delta \\\\ -1 & -\\beta_d \\end{pmatrix}\\). Setting \\(\\mathrm{Tr}(\\mathbf{J}_0) = \\frac{\\mu}{\\delta} - \\beta_d = 0\\) yields:
    $$ \\mu_{\\mathrm{Hopf}} = \\delta \\beta_d, \\qquad \\omega_0 = \\sqrt{\\det(\\mathbf{J}_0)} = \\sqrt{\\frac{1 - \\delta \\beta_d^2}{\\delta}} $$</li>
    <li><strong>Exact First Lyapunov Coefficient \\(\\ell_1\\) (0.5 pts):</strong><br>
    Differentiating \\(\\delta \\dot{u} = v - \\mathcal{N}(u)\\) and substituting \\(\\dot{v} = -u - \\beta_d(\\delta \\dot{u} + \\mathcal{N}(u)) + \\kappa u^2\\) yields the exact planar Liénard equation:
    $$ \\ddot{u} + \\frac{1}{\\delta}\\big[\\mathcal{N}'(u) + \\delta\\beta_d\\big]\\dot{u} + \\frac{1}{\\delta}\\big[u + \\beta_d \\mathcal{N}(u) - \\kappa u^2\\big] = 0 $$
    At \\(\\mu = \\mu_{\\mathrm{Hopf}} = \\delta\\beta_d\\) (with \\(\\gamma = 0\\)), \\(\\mathcal{N}'(u) + \\delta\\beta_d = 2\\sigma u + u^2\\), so:
    $$ \\ddot{u} + \\omega_0^2 u + \\underbrace{\\frac{2\\sigma}{\\delta}}_{a_1} u\\dot{u} + \\underbrace{\\frac{1}{\\delta}}_{a_2} u^2\\dot{u} + \\underbrace{\\frac{\\beta_d \\sigma - \\kappa}{\\delta}}_{b_2} u^2 + \\underbrace{\\frac{\\beta_d}{3\\delta}}_{b_3} u^3 = 0 $$
    By Poincaré–Andronov–Hopf normal form reduction, \\(\\ell_1 = -\\frac{1}{8}\\left(a_2 - \\frac{a_1 b_2}{\\omega_0^2}\\right)\\):
    $$ \\ell_1(\\delta, \\beta_d, \\sigma, \\kappa) = -\\frac{1}{8\\delta}\\left[1 - \\frac{2\\sigma(\\beta_d \\sigma - \\kappa)}{1 - \\delta\\beta_d^2}\\right] $$</li>
    <li><strong>Bautin Codimension-2 Curve &amp; Hard Excitation (0.3 pts):</strong><br>
    Setting \\(\\ell_1 = 0\\) gives \\(2\\beta_d \\sigma^2 - 2\\kappa\\sigma - (1 - \\delta\\beta_d^2) = 0\\), or:
    $$ \\sigma_{\\mathrm{Bautin}}(\\kappa, \\delta, \\beta_d) = \\frac{\\kappa \\pm \\sqrt{\\kappa^2 + 2\\beta_d(1 - \\delta\\beta_d^2)}}{2\\beta_d} $$
    The bifurcation is <strong>subcritical (\\(\\ell_1 > 0\\))</strong> whenever \\(2\\sigma(\\beta_d \\sigma - \\kappa) > 1 - \\delta\\beta_d^2\\).</li>
</ol>

<p><strong>B2. Singular Relaxation Oscillations &amp; Inter-Pulse Period (1.0 pt)</strong></p>
<ol type="a" style="padding-left: 20px; line-height: 1.8;">
    <li><strong>Fold &amp; Landing Points (0.4 pts):</strong><br>
    Setting \\(\\mathcal{N}'(u) = -\\mu + u^2 = 0\\) yields the fold points and opposite-branch landing roots of \\(\\frac{1}{3}u^3 - \\mu u = \\mp\\frac{2}{3}\\mu^{3/2}\\):
    $$ u_{\\pm} = \\pm\\sqrt{\\mu}, \\qquad v_{\\pm} = \\mp\\frac{2}{3}\\mu^{3/2}, \\qquad u_{\\mathrm{land},\\pm} = \\mp 2\\sqrt{\\mu} $$</li>
    <li><strong>Exact Closed-Form Action Integral (0.6 pts):</strong><br>
    Along the two symmetric slow branches \\(u \\in [\\sqrt{\\mu}, 2\\sqrt{\\mu}]\\) and \\(u \\in [-2\\sqrt{\\mu}, -\\sqrt{\\mu}]\\), substituting \\(u = \\sqrt{\\mu}\\,s\\) gives:
    $$ \\mathcal{T}_{\\mathrm{IP}}(\\mu, \\beta_d) = 2\\int_{\\sqrt{\\mu}}^{2\\sqrt{\\mu}} \\frac{(u^2 - \\mu)\\,du}{u\\big[1 + \\beta_d(\\frac{1}{3}u^2 - \\mu)\\big]} = 2\\int_1^2 \\frac{(s^2 - 1)\\,ds}{s\\big[1 + \\frac{1}{3}\\beta_d\\mu(s^2 - 3)\\big]} $$
    Expanding in powers of \\(\\beta_d \\mu\\) and integrating \\(\\left[\\frac{s^2}{2} - \\ln s\\right]_1^2 = \\frac{3}{2} - \\ln 2\\) and \\(\\left[\\frac{s^4}{4} - 2s^2 + 3\\ln s\\right]_1^2 = 3\\ln 2 - \\frac{9}{4}\\) yields:
    $$ \\mathcal{T}_{\\mathrm{IP}}(\\mu, \\beta_d) = (3 - 2\\ln 2) + \\left(\\frac{3}{2} - 2\\ln 2\\right)\\beta_d \\mu + \\mathcal{O}(\\beta_d^2 \\mu^2) $$
    where \\(\\mathcal{T}_{\\mathrm{IP}}^{(0)} = 3 - 2\\ln 2 \\approx 1.61371\\).</li>
</ol>

<p><strong>B3. Singular Perturbation Theory of the Canard Explosion (1.0 pt)</strong></p>
<p>Substituting \\(v(u) = \\mathcal{N}(u) + \\delta v_1(u) + \\delta^2 v_2(u) + \\dots\\) (where \\(\\mathcal{N}(u) = \\sigma u^2 + \\frac{1}{3}u^3\\)) and \\(u_0 = u_{0,0} + \\delta u_{0,1} + \\dots\\) into \\(\\frac{dv}{du}(v - \\mathcal{N}(u)) = \\delta\\big[-(u - u_0) - \\beta_d v + \\kappa u^2\\big]\\):</p>
<ol style="padding-left: 20px; line-height: 1.8;">
    <li><strong>Order \\(\\mathcal{O}(\\delta)\\) (0.4 pts):</strong> \\(\\mathcal{N}'(u)v_1(u) = -(u - u_{0,0}) - \\beta_d \\mathcal{N}(u) + \\kappa u^2\\). Since \\(\\mathcal{N}'(0) = 0\\), regularity of \\(v_1(0)\\) requires \\(\\mathbf{u_{0,0} = 0}\\). Dividing by \\(\\mathcal{N}'(u) = u(2\\sigma + u)\\) gives:
    $$ v_1(u) = \\frac{-1 + (\\kappa - \\beta_d \\sigma)u - \\frac{1}{3}\\beta_d u^2}{2\\sigma + u} \\implies v_1(0) = -\\frac{1}{2\\sigma}, \\quad v_1'(0) = \\frac{1 + 2\\sigma(\\kappa - \\beta_d \\sigma)}{4\\sigma^2} $$</li>
    <li><strong>Order \\(\\mathcal{O}(\\delta^2)\\) (0.6 pts):</strong> \\(\\mathcal{N}'(u)v_2(u) + v_1'(u)v_1(u) = u_{0,1} - \\beta_d v_1(u)\\). Evaluating at \\(u = 0\\) where \\(\\mathcal{N}'(0) = 0\\), regularity of \\(v_2(0)\\) forces \\(u_{0,1} = v_1(0)\\big[v_1'(0) + \\beta_d\\big]\\):
    $$ u_{0,1} = \\mathbf{-\\frac{1 + 2\\sigma\\kappa + 2\\beta_d \\sigma^2}{8\\sigma^3}} $$</li>
</ol>

<hr style="border:none; border-top:1px solid var(--border-subtle); margin:16px 0;">

<h4>Part C Solutions (4.0 Points)</h4>

<p><strong>C1. Symbolic Dynamics, Forbidden Words &amp; Topological Entropy (1.2 pts)</strong></p>
<ol type="a" style="padding-left: 20px; line-height: 1.8;">
    <li><strong>Markov Transition Matrix (0.4 pts):</strong><br>
    With \\(a + b = 1\\), \\(F(I_{\\texttt{0}}) = [a, 1) = I_{\\texttt{1}} \\cup I_{\\texttt{2}}\\), \\(F(I_{\\texttt{1}}) = [b, 1) = I_{\\texttt{2}}\\), and \\(F(I_{\\texttt{2}}) = [0, b] = I_{\\texttt{0}} \\cup I_{\\texttt{1}}\\). Hence:
    $$ \\mathbf{A} = \\begin{pmatrix} 0 & 1 & 1 \\\\ 0 & 0 & 1 \\\\ 1 & 1 & 0 \\end{pmatrix} $$</li>
    <li><strong>Forbidden Words &amp; Admissible 3-Blocks (0.4 pts):</strong><br>
    Because \\(F(I_{\\texttt{2}}) = [0, b]\\) has zero intersection with \\(I_{\\texttt{2}} = [b, 1]\\) (\\(A_{22} = 0\\)), a super-flash always flushes the shell into \\(I_{\\texttt{0}} \\cup I_{\\texttt{1}}\\), forbidding \\(\\texttt{22}\\). Since \\(A_{00} = A_{10} = A_{11} = A_{22} = 0\\), the exact list of \\(\\sum_{i,j,k} A_{ij}A_{jk} = 8\\) admissible 3-symbol words is:
    $$ \\{\\texttt{012},\\; \\texttt{020},\\; \\texttt{021},\\; \\texttt{120},\\; \\texttt{121},\\; \\texttt{201},\\; \\texttt{202},\\; \\texttt{212}\\} $$</li>
    <li><strong>Exact Topological Entropy (0.4 pts):</strong><br>
    \\(\\det(\\lambda\\mathbf{I} - \\mathbf{A}) = \\lambda^3 - \\lambda - 1 = 0\\). By Cardano's formula, the Perron–Frobenius root is the plastic number \\(\\rho_P\\):
    $$ h_{\\mathrm{top}} = \\ln\\left[\\left(\\frac{1}{2} + \\sqrt{\\frac{23}{108}}\\right)^{1/3} + \\left(\\frac{1}{2} - \\sqrt{\\frac{23}{108}}\\right)^{1/3}\\right] \\approx \\mathbf{0.28120} $$</li>
</ol>

<p><strong>C2. Crisis Ghost vs. Superstable Period-3 Window (1.4 pts)</strong></p>
<ol type="a" style="padding-left: 20px; line-height: 1.8;">
    <li><strong>Type-I Intermittency Ghost Exponent (0.5 pts):</strong><br>
    Near the tangent bifurcation \\(\\Lambda_c = 1 + \\sqrt{8}\\), \\(z_{n+3} - z_n \\simeq c(z_n - z_{\\mathrm{tan}})^2 + \\varepsilon\\) with \\(\\varepsilon \\propto \\Lambda_c - \\Lambda_{\\mathrm{ov}} > 0\\). Integrating \\(\\frac{dz}{dk} = c(z - z_{\\mathrm{tan}})^2 + \\varepsilon\\) gives \\(\\langle N_{\\mathrm{laminar}} \\rangle = \\frac{\\pi}{\\sqrt{c\\,\\varepsilon}} \\propto |\\Lambda_c - \\Lambda_{\\mathrm{ov}}|^{-1/2}\\), so \\(\\mathbf{\\nu_{\\mathrm{ghost}} = \\frac{1}{2}}\\).</li>
    <li><strong>Superstable Period-3 Window Coordinates (0.9 pts):</strong><br>
    Setting \\(g_\\Lambda'(z_c) = \\Lambda_{\\mathrm{ov}}(1 - 2z_c) = 0 \\implies z_1^* = z_c = 0.50000\\). Solving \\(g_\\Lambda^3(0.5) = 0.5\\) via Newton–Raphson or the simulator stroboscope yields:
    $$ \\Lambda_{\\mathrm{ov}}^* = \\mathbf{3.83187}, \\qquad z_1^* = \\mathbf{0.50000}, \\qquad z_2^* = \\mathbf{0.95797}, \\qquad z_3^* = \\mathbf{0.15429} $$</li>
</ol>

<p><strong>C3. Thermodynamic Clausius Invariant &amp; Verification Vector (1.4 pts)</strong></p>
<ol type="a" style="padding-left: 20px; line-height: 1.8;">
    <li><strong>Closed-Loop Identity &amp; Dredge-Up Average (0.8 pts):</strong><br>
    Substituting \\(v = \\mathcal{N}(u) - \\Lambda_{\\mathrm{ov}}w u^2 + \\delta\\dot{u}\\) into \\(\\dot{v}\\,du = (-u - \\beta_d v + \\kappa u^2 - \\eta_{\\mathrm{dredge}}w)du\\) and noting that \\(\\oint_{\\mathcal{C}_3} \\dot{v}\\,du = \\oint_{\\mathcal{C}_3} \\dot{u}\\,dv = -\\oint_{\\mathcal{C}_3} v\\,du = -\\mathcal{A}_{uv}\\) proves the closed-loop identity. Integrating the \\(\\dot{v}\\) equation over \\([0, \\mathcal{T}_3]\\) with \\(v(\\mathcal{T}_3) = v(0)\\) immediately gives:
    $$ \\langle w \\rangle_3 = \\mathbf{\\frac{\\kappa \\langle u^2 \\rangle_3 - \\langle u \\rangle_3 - \\beta_d \\langle v \\rangle_3}{\\eta_{\\mathrm{dredge}}}} $$</li>
    <li><strong>Superstability Multiplier &amp; Verification Vector (0.6 pts):</strong><br>
    By the chain rule, \\(\\Lambda_3 = g_\\Lambda'(z_3^*) g_\\Lambda'(z_2^*) g_\\Lambda'(z_1^*) = \\mathbf{0}\\) since \\(g_\\Lambda'(z_1^*) = 0\\). The final verification vector to 5 significant figures is:
    $$ \\mathbf{V} = (\\mathbf{3.8319,\\; 0.95797,\\; 0.15429}) $$</li>
</ol>`
    },

    // Month 02 — 2026-12 (16.11.2026 – 13.12.2026)
    "2026-12": {
        type: "potm",
        monthKey: "2026-12",
        coversMonths: ["2026-12"],
        startDate: "2026-11-16",
        endDate: "2026-12-13",
        uniqueId: "potm_2026_m2",
        monthNumber: 2,
        scheduledDate: "16.11.2026 – 13.12.2026",
        points: 10.0,
        pointsRubric: "2.0 + 2.2 + 1.8 + 2.0 + 2.0",
        title: "Optimal Solar Collector Tilt: Singular Extinction Limits, Nonlinear Clipping Competition & Virtual Station Forensics",
        author: "Matei Butnaru",
        module: "T1 & T2 · Positional Astronomy, Radiative Transfer & Experimental Forensics",
        difficultyClass: "hard",
        difficultyText: "9.4 / 10.0",
        hasSolarLabSimulator: true,
        description: `
<div class="task-box" style="border-left-color: var(--accent-blue);">
    <div class="task-box-header">
        <span>Physical Preamble &amp; Coordinate Conventions</span>
        <span class="task-pts">Total Score: 10.0 Points (6.0 Analytical + 4.0 Virtual Lab)</span>
    </div>
    <p>Consider a flat, fixed, one-sided photovoltaic collector (receiving sunlight only on its front surface, \\(\\cos\\theta_i > 0\\)) mounted at northern latitude \\(\\phi \\in [0, \\pi/2)\\) on a planet with axial obliquity \\(\\varepsilon_0\\), orbital eccentricity \\(e \\in [0, 1)\\), and planetocentric perihelion solar longitude \\(\\varpi \\in [0, 2\\pi)\\) measured from the northern vernal equinox (\\(\\lambda = 0\\)).</p>
    <ul style="padding-left: 20px; line-height: 1.7;">
        <li><strong>Solar Geometry:</strong> At true solar longitude \\(\\lambda \\in [0, 2\\pi)\\), declination satisfies \\(\\sin\\delta(\\lambda) = \\sin\\varepsilon_0\\sin\\lambda\\). In local East–North–Up (ENU) coordinates at solar hour angle \\(\\omega \\in [-\\pi, \\pi]\\) (local solar time \\(t = 12 + \\frac{12}{\\pi}\\omega\\text{ h}\\)), the unit Sun vector is \\(\\hat{\\mathbf{s}} = (-\\cos\\delta\\sin\\omega,\\; \\cos\\phi\\sin\\delta - \\sin\\phi\\cos\\delta\\cos\\omega,\\; \\sin\\phi\\sin\\delta + \\cos\\phi\\cos\\delta\\cos\\omega)\\), with altitude \\(h_\\odot = \\arcsin s_U\\) and compass azimuth \\(A_\\odot = \\operatorname{atan2}(s_E, s_N) \\pmod{2\\pi}\\) clockwise from North (\\(0^\\circ=\\text{N},\\ 90^\\circ=\\text{E},\\ 180^\\circ=\\text{S},\\ 270^\\circ=\\text{W}\\)).</li>
        <li><strong>Panel Orientation:</strong> Tilt \\(\\beta \\in [0, \\pi/2]\\) from horizontal and azimuth \\(\\gamma_p \\in [-\\pi/2, \\pi/2]\\) from due South toward West (\\(\\gamma_p = 0\\): South; \\(\\gamma_p > 0\\): West; \\(\\gamma_p < 0\\): East), giving outward unit normal \\(\\hat{\\mathbf{n}} = (-\\sin\\beta\\sin\\gamma_p,\\; -\\sin\\beta\\cos\\gamma_p,\\; \\cos\\beta)\\) and \\(\\cos\\theta_i = \\hat{\\mathbf{n}}\\cdot\\hat{\\mathbf{s}}\\).</li>
        <li><strong>Beer–Lambert Irradiance &amp; Inverter Clipping:</strong> With top-of-atmosphere irradiance \\(I_{\\mathrm{TOA}}(\\lambda) = I_0(a/r(\\lambda))^2\\) (\\(I_0 = 1000\\ \\mathrm{W\\,m^{-2}}\\)), zenith optical depth \\(\\tau_0 \\ge 0\\), and dimensionless inverter rating \\(\\eta > 0\\):
        $$ I_{\\mathrm{inc}}(\\omega,\\lambda) = I_{\\mathrm{TOA}}(\\lambda)\\,e^{-\\tau_0/\\sin h_\\odot}\\max(0,\\cos\\theta_i) \\quad (h_\\odot > 0), \\qquad P(\\omega,\\lambda) = \\min\\!\\big(I_{\\mathrm{inc}}(\\omega,\\lambda),\\; \\eta I_0\\big) $$
        Daily and annual yields over \\(T_{\\mathrm{yr}} = 365\\text{ days}\\) are \\(E_{\\mathrm{day}}(\\lambda) = \\frac{12}{\\pi}\\int_{-\\pi}^{\\pi} (P/I_0)\\,d\\omega\\) (\\(\\mathrm{kWh\\,m^{-2}\\,day^{-1}}\\)) and \\(E_{\\mathrm{yr}} = \\frac{T_{\\mathrm{yr}}}{T_{\\mathrm{orb}}}\\int_0^{T_{\\mathrm{orb}}} E_{\\mathrm{day}}(\\lambda(t))\\,dt\\).</li>
    </ul>
</div>

<img src="assets/img/figures/rotations/potm_2026_m2_desc.svg" alt="Local ENU sky dome showing solar altitude, azimuth, tilted collector normal, and incidence angle" class="user-diagram" onclick="window.openImageModal(this)">

<h3>Analytical Theory (Parts 1–3 · 6.0 Points)</h3>

<div class="task-box">
    <div class="task-box-header"><span>Part 1. Equinox Invariance &amp; The Non-Commuting (\\(\\tau_0, \\varepsilon_0\\)) Singular Limit</span><span class="task-pts">2.0 pts</span></div>
    <p>Consider a circular orbit (\\(e = 0\\)), unobstructed horizon, and due-South orientation (\\(\\gamma_p = 0\\)).</p>
    <ol type="a" style="padding-left: 20px; line-height: 1.75;">
        <li><strong>Equinox Invariance (0.4 pts):</strong> Prove that on the equinox (\\(\\delta = 0\\)), \\(E_{\\mathrm{day}}(\\beta)\\) is uniquely maximized at \\(\\beta_{\\mathrm{opt}} = \\phi\\) identically for <em>all</em> optical depths \\(\\tau_0 \\ge 0\\) and <em>all</em> inverter clipping thresholds \\(\\eta > 0\\).</li>
        <li><strong>Vacuum Daylight-Asymmetry Shift &amp; Leibniz Curvature (0.7 pts):</strong> Set \\(\\tau_0 = 0\\) and \\(\\eta \\ge 1\\) with \\(\\varepsilon_0 > 0\\) (\\(\\phi + \\varepsilon_0 < \\pi/2\\)). Compute the exact annual slope \\(\\left.\\partial_\\beta E_{\\mathrm{yr}}\\right|_{\\beta=\\phi}\\) and prove \\(\\beta_{\\mathrm{opt}} < \\phi\\) even in vacuum. Differentiate a second time using Leibniz's rule at the moving backside cutoff \\(\\omega_c(\\delta,\\beta)\\) to isolate the non-vanishing boundary term in \\(E_{\\mathrm{yr}}''(\\phi)\\), and derive the leading small-\\(\\varepsilon_0\\) shift \\(\\beta_{\\mathrm{opt}} - \\phi\\) (stating truncation order and validity domain).</li>
        <li><strong>Fixed-\\(\\tau_0\\) Bessel Expansion &amp; Factor-of-2 Singular Limit (0.9 pts):</strong> Fix \\(\\tau_0 > 0\\) (\\(\\eta \\ge 1\\)) and define \\(u \\equiv \\tau_0\\sec\\phi\\) and \\(\\xi \\equiv \\tau_0/(\\varepsilon_0\\sin\\phi)\\). In the dual asymptotic regime \\(\\varepsilon_0 \\ll \\min(1, \\frac{\\pi}{2}-\\phi)\\) and \\(\\xi \\gg 1\\), prove that
        $$ \\beta_{\\mathrm{opt}} - \\phi = -\\frac{1}{2}\\varepsilon_0^2\\tan\\phi \\cdot \\frac{u\\,K_1(u)}{\\mathrm{Ki}_2(u)} + \\mathcal{O}(\\varepsilon_0^4) + \\mathcal{O}\\!\\big(\\varepsilon_0 e^{-\\xi}\\big) $$
        where \\(K_1(u) = \\int_0^{\\pi/2}\\sec^2\\omega\\,e^{-u\\sec\\omega}\\,d\\omega\\) and \\(\\mathrm{Ki}_2(u) = \\int_0^{\\pi/2}\\cos\\omega\\,e^{-u\\sec\\omega}\\,d\\omega\\). Evaluate both \\(u \\to 0^+\\) (fixed \\(\\xi \\gg 1\\)) and the optically thick Laplace limit \\(u \\gg 1\\) (to \\(\\mathcal{O}(u^0)\\)), and explain physically why \\(\\lim_{\\tau_0\\to 0^+}\\lim_{\\varepsilon_0\\to 0} \\neq \\lim_{\\varepsilon_0\\to 0}\\lim_{\\tau_0\\to 0^+}\\) by an exact factor of 2.</li>
    </ol>
</div>

<div class="task-box">
    <div class="task-box-header"><span>Part 2. Keplerian Eccentricity Invariance &amp; Two-Mechanism Clipping Competition</span><span class="task-pts">2.2 pts</span></div>
    <p>Allow arbitrary eccentricity \\(e \\in [0, 1)\\), perihelion longitude \\(\\varpi\\), and inverter clipping \\(\\eta > 0\\) (\\(\\gamma_p = 0\\), unobstructed horizon).</p>
    <ol type="a" style="padding-left: 20px; line-height: 1.75;">
        <li><strong>Keplerian Eccentricity Invariance Theorem (0.5 pts):</strong> Using Kepler's Second Law (\\(r^2\\dot{\\lambda} = h\\)), prove that for an unclipped linear Beer–Lambert panel (\\(\\eta \\ge (1-e)^{-2}\\)), \\(E_{\\mathrm{yr}}(\\beta; e, \\varpi) = (1-e^2)^{-1/2}E_{\\mathrm{yr}}(\\beta; 0, 0)\\) and \\(\\beta_{\\mathrm{opt}}\\) is identically independent of \\((e, \\varpi)\\).</li>
        <li><strong>Exact Clipping Crossover Condition at \\(\\beta_{\\mathrm{opt}} = \\phi\\) (0.8 pts):</strong> Activate clipping \\(P = \\min(I_{\\mathrm{inc}}, \\eta I_0)\\). Using Leibniz's rule across the clipping hour angle \\(\\omega_s(\\lambda,\\beta)\\), show that boundary terms cancel in \\(E'_{\\mathrm{yr}}\\) while \\(E''_{\\mathrm{yr}}\\) acquires a negative curvature jump \\(-2(\\partial_\\beta I_{\\mathrm{inc}})^2/|\\partial_\\omega I_{\\mathrm{inc}}|\\) at \\(\\omega_s\\). Prove that Beer–Lambert extinction and inverter clipping cancel exactly at \\(\\beta_{\\mathrm{opt}} = \\phi\\) when
        $$ \\int_0^{2\\pi} \\sin\\delta(\\lambda) \\left[\\int_{\\omega_s(\\lambda,\\phi)}^{\\omega_{\\mathrm{eff}}(\\lambda,\\phi)} e^{-\\tau_0/\\sin h_\\odot(\\omega,\\delta(\\lambda))}\\,d\\omega\\right] d\\lambda = 0 $$
        showing that \\((e, \\varpi)\\) enters <em>exclusively</em> through \\(\\omega_s(\\lambda,\\phi)\\).</li>
        <li><strong>Steep-Tilt Island, Deep-Clipping Collapse &amp; Non-Earth Benchmark (0.9 pts):</strong> Prove \\(\\beta_{\\mathrm{opt}}(\\eta) \\to 0^\\circ\\) as \\(\\eta \\to 0^+\\), and explain why summer perihelion (\\(\\sin\\varpi > 0\\)) creates two crossovers \\(0 < \\eta_- < \\eta_+\\) enclosing a steep-tilt island (\\(\\beta_{\\mathrm{opt}} > \\phi\\)). Using the Ideal Theoretical Model tab below for the eccentric benchmark (\\(\\phi = 42.0^\\circ\\text{ N},\\ \\varepsilon_0 = 25.0^\\circ,\\ \\tau_0 = 0.25,\\ e = 0.25,\\ \\varpi = 60^\\circ\\)), determine \\(\\beta_{\\mathrm{opt,lin}}\\), both crossovers \\(\\eta_-\\) and \\(\\eta_+\\), peak tilt \\(\\beta_{\\mathrm{opt,max}}\\), and \\(\\beta_{\\mathrm{opt}}\\) at \\(\\eta = 0.55\\) for \\(\\varpi = 60^\\circ\\) vs. \\(\\varpi = 240^\\circ\\).</li>
    </ol>
</div>

<div class="task-box">
    <div class="task-box-header"><span>Part 3. High-Obliquity Exoplanet Polar-Day Collapse</span><span class="task-pts">1.8 pts</span></div>
    <p>Consider a circular-orbit, unclipped (\\(\\eta \\ge 1, \\gamma_p = 0\\)) exoplanet with axial obliquity \\(\\varepsilon_0 = 55.0^\\circ\\).</p>
    <ol type="a" style="padding-left: 20px; line-height: 1.75;">
        <li><strong>Exact Polar-Day Vacuum Daily Yield (0.9 pts):</strong> At \\(\\phi = 45.0^\\circ\\text{ N}\\), derive the exact closed-form vacuum (\\(\\tau_0 = 0\\)) daily yield \\(E_{\\mathrm{rad}}(\\delta;\\beta)\\) during polar day (\\(\\delta > 45^\\circ, \\omega_0 = \\pi\\)) across both the 24-hour front-lit regime (\\(\\beta \\le \\phi + \\delta - \\frac{\\pi}{2}\\)) and backside-cutoff regime (\\(\\beta > \\phi + \\delta - \\frac{\\pi}{2}\\)), proving \\(\\partial_\\beta E_{\\mathrm{rad}} < 0\\) throughout the front-lit regime.</li>
        <li><strong>Horizontal Collapse (0.9 pts):</strong> Explain physically why polar-day midnight-sun losses combined with polar night shatter Earth heuristics (\\(\\beta_{\\mathrm{opt}} \\approx 0.8\\phi\\)). Verify numerically that \\(\\beta_{\\mathrm{opt}} = 0.0^\\circ\\) at \\(\\phi = 45.0^\\circ\\text{ N}\\) for both \\(\\tau_0 = 0\\) and \\(\\tau_0 = 0.25\\), and report \\(\\beta_{\\mathrm{opt}}\\) at \\(\\phi = 30.0^\\circ\\text{ N}\\).</li>
    </ol>
</div>

<h3>Virtual Observatory &amp; Experimental Diagnostics (Parts 4–5 · 4.0 Points)</h3>
<p>Switch to the <strong>Virtual Station Lab</strong> tab (Station <code>SNV-SOL-02</code>) in the workbench below. Disclosed nominal reference baseline: \\(\\phi = 42.0^\\circ\\text{ N}\\), \\(\\varepsilon_0 = 23.44^\\circ\\), 365-day circular calendar (vernal equinox \\(d = 80.00,\\ \\lambda = 0^\\circ\\)), \\(\\tau_{\\mathrm{ideal}} = 0.22\\), \\(\\eta_{\\mathrm{ideal}} = 1.00\\), \\(I_0 = 1000\\ \\mathrm{W\\,m^{-2}}\\), unobstructed flat horizon, due South (\\(\\gamma_p = 0^\\circ\\)). Real station telemetry \\(P_{\\mathrm{meas}}(t; d, \\beta, \\gamma_p)\\) contains <strong>two undisclosed physical anomalies</strong> that you must discover and quantify experimentally.</p>

<div class="task-box" style="border-left-color: var(--accent-gold);">
    <div class="task-box-header"><span>Part 4. Experimental Forensics &amp; Anomaly Identification</span><span class="task-pts">2.0 pts</span></div>
    <ol type="a" style="padding-left: 20px; line-height: 1.75;">
        <li><strong>Anomaly 1 — Mechanism Discrimination (1.0 pt):</strong> Probe the four cardinal dates (\\(d = 80.00, 171.25, 262.50, 353.75\\)) using diurnal curves, residuals \\(\\Delta P(t)\\), and the <strong>Airmass Diagnostic (Langley Plot)</strong> of \\(\\ln[P_{\\mathrm{meas}}/(I_0\\cos\\theta_i)]\\) vs. \\(m = \\csc h_\\odot\\). Use both zero-airmass intercept and slope to rule out competing physical causes (eccentricity, clipping, or atmospheric modulation) and extract the exact functional form and parameters of Anomaly 1.</li>
        <li><strong>Anomaly 2 — Geometric Feature Mapping (1.0 pt):</strong> Identify the sharp asymmetric diurnal feature. Explain why probing at \\(\\beta = 42^\\circ\\) masks part of this feature on Summer Solstice whereas a <strong>horizontal survey (\\(\\beta = 0^\\circ\\))</strong> reveals all boundaries, and transform transition times on cardinal days into \\((h_\\odot, A_\\odot)\\) to reconstruct the complete geometric parameters of Anomaly 2.</li>
    </ol>
</div>

<div class="task-box" style="border-left-color: var(--accent-gold);">
    <div class="task-box-header"><span>Part 5. Optimal Station Re-Orientation &amp; Predictive Verification</span><span class="task-pts">2.0 pts</span></div>
    <ol type="a" style="padding-left: 20px; line-height: 1.75;">
        <li><strong>Physical Direction &amp; Prediction (1.0 pt):</strong> Explain qualitatively and quantitatively how each deduced anomaly individually shifts the optimal orientation away from the Ideal Reference optimum \\((\\beta_{\\mathrm{ideal}}, 0^\\circ)\\).</li>
        <li><strong>2D Sweep &amp; Energy Recovery (1.0 pt):</strong> Use the station's <strong>Annual Energy Meter</strong> to execute and log a 2D sweep in \\((\\beta, \\gamma_p)\\), determining the true optimum \\((\\beta_{\\mathrm{opt}}, \\gamma_{p,\\mathrm{opt}})\\) to \\(\\pm 0.2^\\circ\\). Compare the station's annual yield at the naive Ideal orientation, best South-facing orientation, and true 2D optimum, and compute the percentage annual yield recovered.</li>
    </ol>
</div>
        `,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 16px;">Official Master Solution &amp; Grading Rubric — Author: Matei Butnaru · Total: 10.0 Points (Part 1: 2.0 · Part 2: 2.2 · Part 3: 1.8 · Part 4: 2.0 · Part 5: 2.0). Full standalone LaTeX file: <code>potm/potm_02_solar_tilt.tex</code>.</p>

<img src="assets/img/figures/rotations/potm_2026_m2_sol.svg" alt="Factor-of-2 singular Bessel limit u K_1(u)/Ki_2(u) and SNV-SOL-02 seasonal optical depth forensics" class="user-diagram" onclick="window.openImageModal(this)">

<h4>Part 1 Solution (2.0 Points)</h4>
<ol type="a" style="padding-left: 20px; line-height: 1.8;">
    <li><strong>Equinox Invariance (0.4 pts):</strong> At \\(\\delta = 0, \\gamma_p = 0\\), \\(\\cos\\theta_i = \\cos(\\beta - \\phi)\\cos\\omega \\ge 0\\) over \\((-\\pi/2, \\pi/2)\\), so \\(I_{\\mathrm{inc}} = \\cos(\\beta - \\phi)\\,f(\\omega)\\) with \\(f(\\omega) = I_0\\cos\\omega\\,e^{-\\tau_0/(\\cos\\phi\\cos\\omega)}\\). Since \\(\\min(c f(\\omega), \\eta I_0)\\) is non-decreasing in \\(c = \\cos(\\beta-\\phi)\\) pointwise and strictly increasing on the unclipped wings as \\(|\\omega| \\to \\pi/2\\), the unique global maximum is at \\(c = 1 \\implies \\mathbf{\\beta_{\\mathrm{opt}} = \\phi}\\) for all \\(\\tau_0 \\ge 0\\) and all \\(\\eta > 0\\).</li>
    <li><strong>Vacuum Shift &amp; Leibniz Curvature (0.7 pts):</strong> At \\(\\tau_0 = 0, \\beta = \\phi\\), \\(\\omega_{\\mathrm{eff}}(+\\delta) = \\pi/2\\) while \\(\\omega_{\\mathrm{eff}}(-\\delta) = \\frac{\\pi}{2} - \\arcsin(\\tan\\phi\\tan|\\delta|)\\). Pairing \\(+\\delta\\) and \\(-\\delta\\) gives \\(E'_{\\mathrm{yr,rad}}(\\phi) = -\\frac{2}{\\pi}\\int_0^{\\pi/2}\\sin\\delta\\arcsin(\\tan\\phi\\tan\\delta)\\,d\\lambda < 0\\), so \\(\\beta_{\\mathrm{opt}} < \\phi\\) even in vacuum. Differentiating a second time at \\(\\beta = \\phi\\) gives \\(E''_{\\mathrm{rad}}(\\delta;\\phi) = -2\\cos\\delta\\sin\\omega_{\\mathrm{eff}} + 2\\,\\mathbf{1}_{\\delta>0}\\,\\frac{\\sin^2\\delta}{\\cos\\delta}\\), where the positive Leibniz boundary term arises from \\(\\partial_\\beta\\omega_c|_{\\beta=\\phi} = -\\tan\\delta\\) (omitting it causes a 5.45% curvature error at \\(\\phi=45^\\circ, \\varepsilon_0=25^\\circ\\)). Expanding for \\(\\varepsilon_0 \\ll \\min(1, \\frac{\\pi}{2}-\\phi)\\) yields:
    $$ \\beta_{\\mathrm{opt}} - \\phi = -\\frac{1}{4}\\varepsilon_0^2\\tan\\phi + \\mathcal{O}(\\varepsilon_0^4) $$</li>
    <li><strong>Fixed-\\(\\tau_0\\) Bessel Law &amp; Factor-of-2 Singular Limit (0.9 pts):</strong> At fixed \\(\\tau_0 > 0\\) with \\(u = \\tau_0\\sec\\phi\\) and \\(\\xi = \\tau_0/(\\varepsilon_0\\sin\\phi) \\gg 1\\), the winter horizon deficit is exponentially suppressed (\\(\\mathcal{O}(\\varepsilon_0 e^{-\\xi})\\)), while expanding \\(e^{-\\tau_0/\\sin h_\\odot}\\) to \\(\\mathcal{O}(\\delta)\\) gives \\(E'_{\\mathrm{yr,rad}}(\\phi) = -\\varepsilon_0^2\\tan\\phi\\,u K_1(u)\\) and \\(E''_{\\mathrm{yr,rad}}(\\phi) = -2\\mathrm{Ki}_2(u)\\):
    $$ \\beta_{\\mathrm{opt}} - \\phi = -\\frac{1}{2}\\varepsilon_0^2\\tan\\phi \\cdot \\frac{u\\,K_1(u)}{\\mathrm{Ki}_2(u)} + \\mathcal{O}(\\varepsilon_0^4) + \\mathcal{O}(\\varepsilon_0 e^{-\\xi}) $$
    As \\(u \\to 0^+\\) (keeping \\(\\xi \\gg 1\\)), \\(uK_1(u)/\\mathrm{Ki}_2(u) \\to 1\\), giving coefficient \\(\\mathbf{-1/2}\\)—exactly <strong>twice</strong> the vacuum coefficient \\(\\mathbf{-1/4}\\)—because Beer–Lambert extinguishes the grazing wedge \\(y \\in [0, |\\delta|\\tan\\phi]\\) whenever \\(\\xi \\gg 1\\). For \\(u \\gg 1\\), Laplace's method gives \\(K_1(u) \\sim \\sqrt{\\frac{\\pi}{2u}}e^{-u}(1 + \\frac{3}{8u})\\) and \\(\\mathrm{Ki}_2(u) \\sim \\sqrt{\\frac{\\pi}{2u}}e^{-u}(1 - \\frac{9}{8u})\\), yielding \\(\\frac{uK_1(u)}{\\mathrm{Ki}_2(u)} = \\mathbf{u + \\frac{3}{2} + \\mathcal{O}(u^{-1})}\\).</li>
</ol>

<hr style="border:none; border-top:1px solid var(--border-subtle); margin:16px 0;">

<h4>Part 2 Solution (2.2 Points)</h4>
<ol type="a" style="padding-left: 20px; line-height: 1.8;">
    <li><strong>Keplerian Eccentricity Invariance (0.5 pts):</strong> Since \\(dt/T_{\\mathrm{orb}} = (r/a)^2 (1-e^2)^{-1/2}\\,d\\lambda/(2\\pi)\\) and \\(I_{\\mathrm{TOA}} = I_0(a/r)^2\\), the \\(r^2\\) factors cancel identically in the unclipped annual integral: \\(E_{\\mathrm{yr}}(\\beta; e, \\varpi) = (1-e^2)^{-1/2}E_{\\mathrm{yr}}(\\beta; 0, 0)\\), leaving \\(\\beta_{\\mathrm{opt}}\\) strictly independent of \\((e,\\varpi)\\).</li>
    <li><strong>Clipping Leibniz Rule &amp; Crossover Equation (0.8 pts):</strong> Continuity \\(I_{\\mathrm{inc}}(\\omega_s) = \\eta I_0\\) cancels boundary terms in \\(E'_{\\mathrm{yr}}\\), while implicit differentiation yields the negative second-derivative jump \\(\\Delta E''_{\\mathrm{rad,clip}} = -\\frac{2}{I_0}(\\partial_\\beta I_{\\mathrm{inc}})^2/|\\partial_\\omega I_{\\mathrm{inc}}|_{\\omega_s} < 0\\). At \\(\\beta = \\phi\\), \\((a/r)^2\\) still cancels in the unclipped integrand, so \\((e,\\varpi)\\) enters solely via \\(\\omega_s(\\lambda,\\phi)\\) in \\(\\int_0^{2\\pi}\\sin\\delta\\int_{\\omega_s}^{\\omega_{\\mathrm{eff}}} e^{-\\tau_0/\\sin h_\\odot}\\,d\\omega\\,d\\lambda = 0\\).</li>
    <li><strong>Double Crossover &amp; Benchmark Figures (0.9 pts):</strong> As \\(\\eta \\to 0^+\\), maximizing sunlit front-face hours drives \\(\\beta_{\\mathrm{opt}} \\to 0^\\circ\\). For the benchmark (\\(\\phi=42^\\circ,\\varepsilon_0=25^\\circ,\\tau_0=0.25,e=0.25,\\varpi=60^\\circ\\)):
    <ul>
        <li>Unclipped linear optimum: \\(\\mathbf{\\beta_{\\mathrm{opt,lin}} = 34.47^\\circ}\\) (\\(E_{\\mathrm{yr}} = 1616.91\\ \\mathrm{kWh\\,m^{-2}\\,yr^{-1}} = 1.03280 \\times E_{\\mathrm{circ}}\\)).</li>
        <li>Exact \\(\\beta_{\\mathrm{opt}} = \\phi = 42.0^\\circ\\) crossovers: \\(\\mathbf{\\eta_- = 0.2696}\\) and \\(\\mathbf{\\eta_+ = 0.7472}\\).</li>
        <li>Steep-tilt island peak: \\(\\mathbf{\\beta_{\\mathrm{opt,max}} = 47.53^\\circ}\\) (\\(+5.53^\\circ\\) above \\(\\phi\\)) at \\(\\mathbf{\\eta \\approx 0.386}\\).</li>
        <li>Perihelion reversal at \\(\\eta = 0.55\\): \\(\\varpi = 60^\\circ \\implies \\mathbf{45.50^\\circ}\\) vs. \\(\\varpi = 240^\\circ \\implies \\mathbf{25.97^\\circ}\\).</li>
    </ul></li>
</ol>

<hr style="border:none; border-top:1px solid var(--border-subtle); margin:16px 0;">

<h4>Part 3 Solution (1.8 Points)</h4>
<ol type="a" style="padding-left: 20px; line-height: 1.8;">
    <li><strong>Exact Polar-Day Vacuum Yield (0.9 pts):</strong> For \\(\\delta > \\frac{\\pi}{2}-\\phi\\) (\\(\\omega_0 = \\pi\\)):
    $$ E_{\\mathrm{rad}}(\\delta;\\beta) = \\begin{cases} 2\\pi\\sin\\delta\\sin(\\phi - \\beta), & 0 \\le \\beta \\le \\phi + \\delta - \\tfrac{\\pi}{2} \\text{ (24h front-lit, } \\partial_\\beta E < 0\\text{)}, \\\\[4pt] 2\\big[\\omega_c\\sin\\delta\\sin(\\phi-\\beta) + \\sin\\omega_c\\cos\\delta\\cos(\\phi-\\beta)\\big], & \\beta > \\phi + \\delta - \\tfrac{\\pi}{2}, \\end{cases} $$
    with \\(\\omega_c = \\arccos(-\\tan\\delta\\tan(\\phi-\\beta))\\).</li>
    <li><strong>Horizontal Collapse (0.9 pts):</strong> At \\(\\phi = 45^\\circ, \\varepsilon_0 = 55^\\circ\\), polar-day midnight-sun losses and winter polar night make \\(\\left.\\partial_\\beta E_{\\mathrm{yr}}\\right|_{0^+} = -211.71\\ \\mathrm{kWh\\,m^{-2}\\,yr^{-1}\\,rad^{-1}} < 0\\), collapsing \\(\\mathbf{\\beta_{\\mathrm{opt}} = 0.00^\\circ}\\) for both \\(\\tau_0 = 0\\) (\\(2149.20\\ \\mathrm{kWh\\,m^{-2}}\\)) and \\(\\tau_0 = 0.25\\) (\\(1395.57\\ \\mathrm{kWh\\,m^{-2}}\\)). At \\(\\phi = 30.0^\\circ\\text{ N}\\), \\(\\beta_{\\mathrm{opt}} = \\mathbf{12.15^\\circ}\\) (\\(\\tau_0=0\\)) and \\(\\mathbf{0.86^\\circ}\\) (\\(\\tau_0=0.25\\)).</li>
</ol>

<hr style="border:none; border-top:1px solid var(--border-subtle); margin:16px 0;">

<h4>Parts 4 &amp; 5 Solution: Virtual Station <code>SNV-SOL-02</code> Forensics &amp; Re-Orientation (4.0 Points)</h4>
<ol type="a" style="padding-left: 20px; line-height: 1.8;">
    <li><strong>Part 4(a) — Anomaly 1 (Seasonal Optical Depth, 1.0 pt):</strong> Afternoon Langley plots across the four cardinal dates are strictly linear with <strong>zero intercept \\(\\ln(a/r)^2 = 0.0000\\)</strong> (ruling out eccentricity) and smooth sub-\\(1000\\ \\mathrm{W\\,m^{-2}}\\) peaks (ruling out clipping), yielding slopes \\(-\\tau_0(\\lambda)\\): \\(\\tau_0(0^\\circ) = 0.1410\\), \\(\\tau_0(90^\\circ) = 0.3390\\), \\(\\tau_0(180^\\circ) = 0.3390\\), \\(\\tau_0(270^\\circ) = 0.1410\\). Discrete Fourier inversion recovers:
    $$ \\tau_0(\\lambda) = \\mathbf{0.240} + \\mathbf{0.140}\\cos(\\lambda - \\mathbf{135.0^\\circ}) $$</li>
    <li><strong>Part 4(b) — Anomaly 2 (Asymmetric Eastern Horizon Ridge, 1.0 pt):</strong> At \\(\\beta = 42^\\circ\\) on Summer Solstice, the panel's backside masks the early morning until \\(A_\\odot \\approx 75^\\circ\\). Switching to a <strong>horizontal survey (\\(\\beta = 0^\\circ\\))</strong> exposes: Summer Solstice occlusion at \\(t \\approx 5.97\\text{ h}\\) (\\(\\mathbf{A_{\\min} = 72.0^\\circ}\\)) and emergence at \\(t \\approx 6.63\\text{ h}\\) (\\(\\mathbf{h_{\\mathrm{obs}} = 22.0^\\circ}\\)); Equinox emergence at \\(t \\approx 8.03\\text{ h}\\) (\\(\\mathbf{h_{\\mathrm{obs}} = 22.0^\\circ}\\)); Winter Solstice emergence at \\(t \\approx 10.07\\text{ h}\\) (\\(h_\\odot = 19.3^\\circ < 22^\\circ,\\ \\mathbf{A_{\\max} = 152.0^\\circ}\\)). Thus Anomaly 2 is a vertical eastern ridge of elevation \\(\\mathbf{h_{\\mathrm{obs}} = 22.0^\\circ}\\) across \\(\\mathbf{A \\in [72.0^\\circ, 152.0^\\circ]}\\).</li>
    <li><strong>Part 5(a)–(b) — Re-Orientation &amp; Yield Recovery (2.0 pts):</strong> Late-summer haze shifts \\(\\beta_{\\mathrm{opt}}\\) upward (\\(+1.96^\\circ\\) even at \\(\\gamma_p = 0^\\circ\\)), while the eastern morning ridge pushes \\(\\gamma_{p,\\mathrm{opt}}\\) strictly Westward (\\(> 0^\\circ\\)) and couples into a slightly steeper tilt. Annual Energy Meter 2D sweep confirms:
    <ul>
        <li>Naive Ideal Model optimum \\((35.74^\\circ, 0.00^\\circ)\\): \\(1552.48\\ \\mathrm{kWh\\,m^{-2}\\,yr^{-1}}\\) on Real Station (vs. \\(1674.11\\) Ideal).</li>
        <li>Best South-facing orientation \\((37.70^\\circ, 0.00^\\circ)\\): \\(1553.39\\ \\mathrm{kWh\\,m^{-2}\\,yr^{-1}}\\) (\\(+0.06\\%\\)).</li>
        <li><strong>True 2D Station Optimum \\((\\mathbf{38.19^\\circ,\\; +11.74^\\circ\\text{ West}})\\):</strong> \\(\\mathbf{1565.41\\ \\mathrm{kWh\\,m^{-2}\\,yr^{-1}}}\\) (\\(\\mathbf{+12.93\\ \\mathrm{kWh\\,m^{-2}\\,yr^{-1}}}\\) or \\(\\mathbf{+0.83\\%}\\) recovery over naive Ideal orientation).</li>
    </ul></li>
</ol>`
    }
};

// ============================================================================
// 4. UNIFIED CALENDAR SCHEMA, BACKWARDS-COMPATIBLE ARRAYS & DATE HELPERS
// ============================================================================
export const rotationsCalendar = {
    potd: potdByDate,
    potw: potwByWeek,
    potm: potmByMonth
};

// Derived ordered arrays preserved for downstream modules (dashboard.html, js/quick_search.js)
export const potdProblems = Object.values(potdByDate).sort((a, b) => a.dayNumber - b.dayNumber);
export const potwProblems = Object.values(potwByWeek).sort((a, b) => a.weekNumber - b.weekNumber);
export const potmProblems = Object.values(potmByMonth).sort((a, b) => a.monthNumber - b.monthNumber);

const UTC_DAY_MS = 24 * 60 * 60 * 1000;

export function parseUtcDate(dateKey) {
    if (typeof dateKey !== 'string' || !/^\d{4}-\d{2}-\d{2}$/.test(dateKey)) return NaN;
    const [y, m, d] = dateKey.split('-').map(Number);
    return Date.UTC(y, m - 1, d, 0, 0, 0);
}

export function formatUtcDateKey(msOrDate) {
    const d = msOrDate instanceof Date ? msOrDate : new Date(msOrDate);
    if (Number.isNaN(d.getTime())) return '';
    const y = d.getUTCFullYear();
    const m = String(d.getUTCMonth() + 1).padStart(2, '0');
    const day = String(d.getUTCDate()).padStart(2, '0');
    return `${y}-${m}-${day}`;
}

export function getIsoWeekKey(dateKeyOrMs) {
    const ms = typeof dateKeyOrMs === 'string' ? parseUtcDate(dateKeyOrMs) : Number(dateKeyOrMs);
    if (!Number.isFinite(ms)) return '';
    const d = new Date(ms);
    const utcDate = new Date(Date.UTC(d.getUTCFullYear(), d.getUTCMonth(), d.getUTCDate()));
    const dayNum = utcDate.getUTCDay() || 7; // Mon=1 .. Sun=7
    utcDate.setUTCDate(utcDate.getUTCDate() + 4 - dayNum);
    const yearStart = new Date(Date.UTC(utcDate.getUTCFullYear(), 0, 1));
    const weekNo = Math.ceil((((utcDate - yearStart) / UTC_DAY_MS) + 1) / 7);
    return `${utcDate.getUTCFullYear()}-W${String(weekNo).padStart(2, '0')}`;
}

export function getRotationWindow(entry) {
    if (!entry) return { startMs: NaN, endMs: NaN };
    const startMs = parseUtcDate(entry.startDate || entry.date);
    const endInclusiveMs = parseUtcDate(entry.endDate || entry.startDate || entry.date);
    return {
        startMs,
        endMs: Number.isFinite(endInclusiveMs) ? endInclusiveMs + UTC_DAY_MS : NaN
    };
}

/**
 * Deterministic UTC lifecycle status for any rotation entry:
 *   - 'archived': nowMs >= endMs (window closed; collapsible solution unlocks for signed-in users)
 *   - 'active':   startMs <= nowMs < endMs (live window; solution hidden)
 *   - 'upcoming': nowMs < startMs (future scheduled date)
 */
export function getRotationStatus(entry, nowMs = Date.now()) {
    const { startMs, endMs } = getRotationWindow(entry);
    if (!Number.isFinite(startMs) || !Number.isFinite(endMs)) return 'upcoming';
    if (nowMs >= endMs) return 'archived';
    if (nowMs >= startMs) return 'active';
    return 'upcoming';
}

export function getPotdByDate(dateKey) {
    return potdByDate[dateKey] || null;
}

export function getPotwByIsoWeek(isoWeek) {
    return potwByWeek[isoWeek] || null;
}

export function getPotwForDate(dateKey) {
    const weekKey = getIsoWeekKey(dateKey);
    return weekKey ? (potwByWeek[weekKey] || null) : null;
}

export function getPotmForMonth(yearMonth) {
    if (!yearMonth) return null;
    if (potmByMonth[yearMonth]) return potmByMonth[yearMonth];
    for (const entry of potmProblems) {
        if (Array.isArray(entry.coversMonths) && entry.coversMonths.includes(yearMonth)) {
            return entry;
        }
        if (entry.startDate && entry.endDate) {
            const startYM = entry.startDate.slice(0, 7);
            const endYM = entry.endDate.slice(0, 7);
            if (yearMonth >= startYM && yearMonth <= endYM) return entry;
        }
    }
    return null;
}

export function getAvailableMonths() {
    const set = new Set();
    for (const p of potdProblems) {
        if (p.monthKey) set.add(p.monthKey);
    }
    for (const p of potwProblems) {
        if (p.startDate) set.add(p.startDate.slice(0, 7));
        if (p.endDate) set.add(p.endDate.slice(0, 7));
    }
    for (const p of potmProblems) {
        if (Array.isArray(p.coversMonths)) p.coversMonths.forEach((m) => set.add(m));
        else if (p.monthKey) set.add(p.monthKey);
    }
    return Array.from(set).sort();
}

export function findRotationById(uniqueId) {
    if (!uniqueId) return null;
    return potdProblems.find((p) => p.uniqueId === uniqueId)
        || potwProblems.find((p) => p.uniqueId === uniqueId)
        || potmProblems.find((p) => p.uniqueId === uniqueId)
        || null;
}

export function getActiveOrLatestRotation(type = 'potd', nowMs = Date.now()) {
    const list = type === 'potw' ? potwProblems : type === 'potm' ? potmProblems : potdProblems;
    if (!list.length) return null;
    const active = list.find((p) => getRotationStatus(p, nowMs) === 'active');
    if (active) return active;
    const archived = list.filter((p) => getRotationStatus(p, nowMs) === 'archived');
    if (archived.length) return archived[archived.length - 1];
    return list[0];
}

export function getNextRotationCountdownMs(type = 'potd', nowMs = Date.now()) {
    const interval = CYCLE_MS[type] || CYCLE_MS.potd;
    if (nowMs < EPOCH_UTC) {
        return EPOCH_UTC - nowMs;
    }
    const elapsed = nowMs - EPOCH_UTC;
    return interval - (elapsed % interval);
}
